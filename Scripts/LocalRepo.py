import contextlib
import os
import datetime
import csv
from typing import Tuple, Union
from git import Repo
from Scripts.Constants import Constants
from Scripts.Utility import Utility
from Scripts.Logger import Logger
from Scripts.ItemsRequiringUpdates import ItemsRequiringUpdates


class CsvReader(object):
    def __init__(self):
        self.__path = None
        self.__header = None
        self.__data = None

    def read(self, file_name: str, keys: list) -> dict:
        result = {}
        path = os.path.join(Constants.SCHEMA_ROOT, *['_doc', 'GitLabBranches', file_name])
        self.__path = path
        with open(path, newline='', encoding="latin-1", errors="surrogateescape") as csvfile:
            csv_reader = csv.reader(csvfile)
            header = []
            for row in csv_reader:
                if not header:
                    header = row
                    self.__header = row
                else:
                    record = {header[i]: v for i, v in enumerate(row)}
                    kvs = [record.get(key) for key in keys]
                    key = '.'.join(kvs)
                    result[key] = record
        self.__data = result
        return result

    def get_report_date(self) -> str:
        return os.path.splitext(os.path.basename(self.__path))[0][-10:]

    def save(self):
        path = self.__path
        with open(path, 'w', newline='') as csv_file:
            writer = csv.writer(csv_file, delimiter=',',
                                quotechar='"', quoting=csv.QUOTE_MINIMAL)
            writer.writerow(self.__header)
            for row in self.__data.values():
                writer.writerow(row.values())

    def set_value(self, row_key: str, key: str, value: str):
        if row_key in self.__data and key in self.__data[row_key]:
            self.__data[row_key][key] = value

    def add_row(self, row_key: str) -> dict:
        keys = row_key.split('.')
        default = 'Protected Branch' if keys[-1] == 'master' else '-'
        record = {key: default for key in self.__header}
        for i, value in enumerate(keys):
            record[self.__header[i]] = value
        return record


class IssuesReport(CsvReader):
    def __init__(self, rep_name: str):
        super().__init__()
        search = f'osdu-subcommittees-data-def-work-products-{rep_name}_issues_*.csv'
        files = Utility.find_files(['_doc', 'GitLabBranches'], Constants.SCHEMA_ROOT, search)
        if not files:
            Logger.error_abort('No issue reports found.\n'
                               'Create the reports via the web interface "All, Export as csv".')
            return
        files = sorted(files)
        path = files[-1]
        self.issues = self.read(path, ['Issue ID'])

    def get_info(self, issue_no: str) -> Tuple[str, str, str]:
        issue = self.issues.get(issue_no)
        if issue is None:
            return '-', '-', '-'
        status = issue.get('State', '-')
        author = issue.get('Author', '-')
        title = issue.get('Title', '-')
        return title, status, author


class BranchResponsibilities(CsvReader):
    def __init__(self):
        super().__init__()
        path = os.path.join(Constants.SCHEMA_ROOT, *['_doc', 'GitLabBranches', 'BranchResponsibilities.csv'])
        if os.path.isfile(path):
            self.responsibilities = self.read(path, ['Repo', 'Branch'])
        else:
            Logger.error_abort(f'Expected BranchResponsibilities.csv is missing: {path}')

    def get_info(self, repo_name: str, branch: str):
        key = '.'.join([repo_name, branch])
        info = self.responsibilities.get(key)
        if info is None:
            info = self.add_row(key)
            self.responsibilities[key] = info
        return info.get('Owner', '-'), info.get('Purpose', '-'), info.get('Action', '-')

    def set_branch_deleted_state(self, repo_name: str, branch: str, state: str):
        row_key = '.'.join([repo_name, branch])
        key = 'Deleted?'
        self.set_value(row_key, key, state)


class ProgressInterface(object):
    WIDGET = None
    COUNT = 0

    @staticmethod
    def set_widget(progress, max_count: int):
        ProgressInterface.WIDGET = progress
        ProgressInterface.WIDGET.SetRange(max_count)

    @staticmethod
    def increment() -> bool:
        ProgressInterface.COUNT += 1
        if ProgressInterface.COUNT <= ProgressInterface.WIDGET.GetRange():
            ProgressInterface.WIDGET.Update(ProgressInterface.COUNT)
        return ProgressInterface.WIDGET.WasCancelled()

    @staticmethod
    def was_cancelled():
        return ProgressInterface.WIDGET.WasCancelled()


class GitRepoClone(object):
    """A data object, which holds a local git repo clone path, and returns the active branch, remote git."""
    def __init__(self, name: str, path=''):
        """Create an instance with name and optional path."""
        self.__name = name
        self.__repo = None
        self.__path = path
        self.__branch = ''
        if self.__path:
            self.__repo = Repo(path)
            self.__branch = self.__repo.active_branch.name

    def set_path(self, path: str):
        if path and isinstance(path, str):
            self.__path = path
            self.__repo = Repo(path)
            self.__branch = self.__repo.active_branch.name

    @property
    def label(self) -> str:
        if self.defined:
            return f'Local path: "{self.path}"\nCurrent active branch: {self.active_branch}\nRemote url: {self.remote_git}.'
        else:
            return 'Unspecified, select a local clone of the repo.'

    @property
    def path(self) -> str:
        return self.__path

    @property
    def name(self) -> str:
        return self.__name

    @property
    def repo(self) -> Repo:
        return self.__repo

    @property
    def active_branch(self) -> str:
        return self.__branch

    @property
    def defined(self) -> bool:
        return self.__repo is not None

    @property
    def remote_git(self) -> str:
        if self.defined:
            for remote in self.repo.remotes:
                for url in remote.urls:
                    return LocalRepo.remove_credentials(url)
        return ''

    def __str__(self) -> str:
        return f'{self.__name}: {self.__path}, branch {self.__branch}'


class LocalRepo(object):
    QUICK = False

    def __init__(self, path=None):
        self.remote_url = 'No remote URL'
        if path is None:
            path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        self.repo = Repo(path=path)
        self.branch_name = self.repo.active_branch.name
        for remote in self.repo.remotes:
            for url in remote.urls:
                self.remote_url = self.remove_credentials(url)

    def find_files_to_update(self, top_folder: str, extension: str) -> list:
        result = [
            item for item in self.repo.untracked_files if item.startswith(top_folder) and item.endswith(extension)
        ]

        for item in self.repo.index.diff(None):  # inplace changes, normal edits
            if item.b_path.startswith(top_folder) and item.b_path.endswith(extension):
                result.append(os.path.join(Constants.SCHEMA_ROOT, item.b_path.replace('/', os.sep)))
        if len(self.repo.heads) > 0:  # started from a new, empty repo?
            for item in self.repo.index.diff('HEAD'):  # renames
                if item.b_path.startswith(top_folder) and item.b_path.endswith(extension):
                    result.append(os.path.join(Constants.SCHEMA_ROOT, item.b_path.replace('/', os.sep)))
        #  add the items required to update for other reasons
        for path in ItemsRequiringUpdates.get_required_updates(ItemsRequiringUpdates.SCHEMAS):
            path = Constants.get_proposal_path(path) if extension == Constants.EXCEL_EXTENSION else path
            if path and path not in result:
                result.append(path)
        return result

    @staticmethod
    def remove_credentials(git_url: str) -> str:
        result = git_url
        if '@' in result:  # this is to filter username:personal_access_token:
            # https://username:personal_access_token@gitlab.opengroup...
            result = f"https://{'@'.join(result.split('@')[1:])}"
        return result

    def last_commit(self, path: str) -> Tuple[Union[str, None], Union[datetime.datetime, None]]:
        with contextlib.suppress(ValueError):
            commits = self.repo.iter_commits(paths=path)
            for commit in commits:
                return self.repo.git.rev_parse(commit, short=8), commit.committed_datetime
        return None, None

    @staticmethod
    def __get_issue(issues: IssuesReport, repo_name: str, branch_name: str) -> Tuple[str, str, str, str]:
        prefix = branch_name.split('-')[0]
        if prefix.isnumeric() and prefix in issues.issues:
            a, b, c = issues.get_info(prefix)
            return prefix, a, b, c
        return '-', '-', '-', '-'

    @staticmethod
    def report_columns() -> list:
        return ['Repo', 'Branch', 'Branch Status', 'Last Author', 'Last Commit', 'Issue', 'Issue Status',
                'Issue Author', 'Owner', 'Purpose', 'Action']

    def remote_branch_count(self) -> int:
        n = 0
        for remote in self.repo.remotes:
            master_commit = None
            for branch in remote.refs:
                if branch.name.split('/')[-1] == 'master':
                    master_commit = branch.commit
            for branch in remote.refs:
                n += self.__compute_number_of_commits_to_test(branch.commit, master_commit)
        return n

    def report_remote_branches(self, responsibilities: BranchResponsibilities, issues: IssuesReport):
        columns = self.report_columns()
        all_branches = {}
        repo_name = self.remote_url.split('/')[-1].split('.')[0]
        for remote in self.repo.remotes:
            master_commit = None
            for branch in remote.refs:
                if branch.name.split('/')[-1] == 'master':
                    master_commit = branch.commit
            for branch in remote.refs:
                name = branch.name.split('/')[-1]
                if name == 'HEAD':
                    continue
                commit_date = branch.commit.committed_datetime.isoformat()
                committer = str(branch.commit.committer)
                issue_no, title, status, author = self.__get_issue(issues, repo_name, name)
                owner, purpose, action = responsibilities.get_info(repo_name, name)
                responsibilities.set_branch_deleted_state(repo_name, name, 'Existing')
                stl = self.__compute_staleness(branch.commit, master_commit, name)
                all_branches[name] = {columns[0]: repo_name,
                                      columns[1]: self.__branch_link(repo_name, name),
                                      columns[2]: stl, columns[3]: committer, columns[4]: commit_date,
                                      columns[5]: self.__issue_link(repo_name, issue_no),
                                      columns[6]: status, columns[7]: author, columns[8]: owner, columns[9]: purpose,
                                      columns[10]: action}
        for row_key, value in responsibilities.responsibilities.items():
            branch = row_key.split('.')[-1]
            if branch not in all_branches.keys():
                responsibilities.set_branch_deleted_state(repo_name, branch, 'Deleted')
        lines = [
            f'# "{repo_name}" Repository Branch Status',
            '',
            f'* Issues Report date {issues.get_report_date()}',
            f'* Branch Report date {datetime.datetime.now(datetime.timezone.utc).isoformat()}',
            '',
            self.__format_row(columns),
            self.__format_row(['---' for _ in range(len(columns))]),
        ]
        for key in sorted(all_branches.keys(), key=str.casefold):
            branch = all_branches[key]
            elements = [branch.get(key) for key in columns]
            lines.append(self.__format_row(elements))
        responsibilities.save()
        return lines

    @staticmethod
    def __branch_link(repo_name: str, branch_name) -> str:
        url = f'https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/{repo_name}/-/tree/{branch_name}'
        return LocalRepo.__link_fmt().format(branch_name, url)

    @staticmethod
    def __issue_link(repo_name: str, issue) -> str:
        if issue == '-':
            return issue
        url = f'https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/{repo_name}/-/issues/{issue}'
        return LocalRepo.__link_fmt().format(issue, url)

    @staticmethod
    def __link_fmt() -> str:
        return '[{}]({})'

    def __compute_number_of_commits_to_test(self, b_commit, m_commit) -> int:
        commit_range = f"{b_commit}...{m_commit}"
        return len(list(self.repo.iter_commits(commit_range)))

    def __compute_staleness(self, b_commit, m_commit, branch_name):
        commit_range = f"{b_commit}...{m_commit}"
        results = list(self.repo.iter_commits(commit_range))
        ahead = 0
        behind = 0
        print(f'Branch {branch_name} has {len(results)} commits differences')
        if LocalRepo.QUICK:
            return str(len(results))
        for commit in results:
            nrv = str(commit.name_rev).split(' ')[-1].split('/')[-1].split('~')[0]
            if ProgressInterface.increment():
                break
            if branch_name == nrv:
                ahead += 1
            else:
                behind += 1
        return f'-{behind} +{ahead}'

    @staticmethod
    def __format_row(elements: list) -> str:
        return f"| {' | '.join(elements)} |"

    def delete_schema(self, entity_version: str):
        group_type = entity_version.split(Constants.SEPARATOR_UNESCAPED)[0]
        base_name = entity_version.split(Constants.SEPARATOR_UNESCAPED)[-1]
        all_items = Utility.find_files(root=Constants.SCHEMA_ROOT, search_expression=f'{base_name}.*')
        if group_type == Constants.REFERENCE_DATA_GROUP_TYPE:
            wb_name = '.'.join(base_name.split('.')[:-2])
            all_items.extend(Utility.find_files(root=Constants.SCHEMA_ROOT,
                                                search_expression=f'{wb_name}{Constants.EXCEL_EXTENSION}'))
            all_items.extend(Utility.find_files(root=Constants.SCHEMA_ROOT,
                                                search_expression=f'{wb_name}{Constants.JSON_EXTENSION}'))
            s_name = f'{Constants.REF_DATA_SCHEMA_WORKBOOK_PREFIX}{base_name}'
            all_items.extend(Utility.find_files(root=Constants.SCHEMA_ROOT,
                                                search_expression=f'{s_name}.*'))
        for item in all_items:
            self.__remove_from_git_or_delete(item)

    def rename_schema(self, from_entity_version: str, to_entity_version: str):
        pass

    def __remove_from_git_or_delete(self, path: str):
        rel_path = Utility.get_relative_path(path, Constants.SCHEMA_ROOT)
        for item in self.repo.index.entries.values():
            if item.path == rel_path:
                print(f'git remove {rel_path}')
                self.repo.index.remove([rel_path])
                os.remove(path)
                return
        print(f'file deletion: {path}')
        os.remove(path)


    def delete_schema(self, entity_version: str) -> str:
        all_items, _ = self.__get_all_files_to_delete_or_rename(entity_version)
        for item in all_items:
            self.__remove_from_git_or_delete(item)
        return 'Please re-run the complete schema generation.'

    def __get_all_files_to_delete_or_rename(self, entity_version: str, rename_to='') -> Tuple[list[str], list[str]]:
        group_type = entity_version.split(Constants.SEPARATOR_UNESCAPED)[0]
        base_name = entity_version.split(Constants.SEPARATOR_UNESCAPED)[-1]
        all_items = Utility.find_files(root=Constants.SCHEMA_ROOT, search_expression=f'{base_name}.*')
        rename_tos = []
        self.__get_all_from_to_arrays(all_items, rename_to, rename_tos)
        if group_type == Constants.REFERENCE_DATA_GROUP_TYPE:
            wb_name = '.'.join(base_name.split('.')[:-2])
            wb_to = '.'.join((rename_to.split(Constants.SEPARATOR_UNESCAPED)[-1]).split('.')[:-2])
            wbs = Utility.find_files(root=Constants.SCHEMA_ROOT,
                                     search_expression=f'{wb_name}{Constants.EXCEL_EXTENSION}')
            wbs.extend(Utility.find_files(root=Constants.SCHEMA_ROOT,
                                          search_expression=f'{wb_name}{Constants.JSON_EXTENSION}'))
            self.__get_all_from_to_arrays(wbs, wb_to, rename_tos)
            all_items.extend(wbs)
            s_name = f'{Constants.REF_DATA_SCHEMA_WORKBOOK_PREFIX}{base_name}'
            schemas = Utility.find_files(root=Constants.SCHEMA_ROOT, search_expression=f'{s_name}.*')
            s_name = f'{Constants.REF_DATA_SCHEMA_WORKBOOK_PREFIX}{rename_to.split(Constants.SEPARATOR_UNESCAPED)[-1]}'
            self.__get_all_from_to_arrays(schemas, s_name, rename_tos)
            all_items.extend(schemas)
        return all_items, rename_tos

    def rename_schema(self, from_entity_version: str, to_entity_version: str) -> str:
        info = ''
        all_items, all_rename_tos = self.__get_all_files_to_delete_or_rename(from_entity_version, to_entity_version)
        for i, item in enumerate(all_items):
            if msg := self.__rename_in_git_or_move(item, all_rename_tos[i]):
                info += f'\n{msg}'
        if info:
            info = (f'Manual adjustments are required.\n\n{info}\n\n'
                    f'After completion of these tasks, please re-run the complete schema generation.')
        return info

    @staticmethod
    def __get_all_from_to_arrays(candidates: list[str], to_entity_name: str, rename_tos: list[str]):
        if to_entity_name:
            to_name_version = to_entity_name.split(Constants.SEPARATOR_UNESCAPED)[-1]
            for candidate in candidates:
                base_name = os.path.basename(candidate)
                extension = os.path.splitext(base_name)[1]
                dir_name = os.path.dirname(candidate)
                rename_tos.append(str(os.path.join(dir_name, to_name_version + extension)))

    def __remove_from_git_or_delete(self, path: str):
        rel_path = Utility.get_relative_path(path, Constants.SCHEMA_ROOT)
        for item in self.repo.index.entries.values():
            if item.path == rel_path:
                print(f'git remove {rel_path}')
                self.repo.index.remove([rel_path])
                os.remove(path)
                return
        print(f'file deletion: {path}')
        os.remove(path)

    def __rename_in_git_or_move(self, old_path: str, new_path: str) -> str:
        old_rel_path = Utility.get_relative_path(old_path, Constants.SCHEMA_ROOT)
        new_rel_path = Utility.get_relative_path(new_path, Constants.SCHEMA_ROOT)
        for item in self.repo.index.entries.values():
            if item.path == old_rel_path:
                print(f'git mv {old_rel_path} to {new_rel_path}')
                self.repo.index.remove([old_rel_path])
                os.rename(old_path, new_path)
                self.repo.index.add([new_path])
                return self.__create_message(old_rel_path, new_rel_path)
        print(f'file rename: {old_rel_path} to {new_rel_path}')
        os.rename(old_path, new_path)
        return ''

    @staticmethod
    def __create_message(old_rel_path: str, new_rel_path: str) -> str:
        msg = ''
        if new_rel_path.startswith(Constants.PROPOSALS_FOLDER[0]):
            version = '.'.join(os.path.basename(os.path.splitext(new_rel_path)[0]).split('.')[-3:])
            name = ('.'.join(os.path.basename(os.path.splitext(new_rel_path)[0]).split('.')[:-3])
                    .replace(Constants.REF_DATA_SCHEMA_WORKBOOK_PREFIX, ''))
            old_name = ('.'.join(os.path.basename(os.path.splitext(old_rel_path)[0]).split('.')[:-3])
                    .replace(Constants.REF_DATA_SCHEMA_WORKBOOK_PREFIX, ''))
            msg = (f'Please open the {new_rel_path} workbook and\n'
                   f'1. update the main sheet with "{version}",\n'
                   f'2. update cell A2 with "{version}",\n'
                   f'3. update cell B2 with "{name}",\n'
                   f'4. update cell C2 with "{Constants.camel_case_split_title(name)}",\n'
                   f'5. check whether descriptions contain references to the old "{old_name}"')
        elif new_rel_path.startswith(Constants.REFERENCE_VALUES) and new_rel_path.endswith(Constants.EXCEL_EXTENSION):
            name = ('.'.join(os.path.basename(os.path.splitext(new_rel_path)[0]).split('.')[:-1])
                    .replace(Constants.REF_DATA_SCHEMA_WORKBOOK_PREFIX, ''))
            msg = (f'Please open the {new_rel_path} reference value workbook and\n'
                   f'1. update the main sheet with "{name}"')
        return msg


class BranchStatusReport(object):
    def __init__(self, schema_repo_path: Union[str, None], ref_values_repo_path: str):
        self.schema_repo_path = schema_repo_path
        self.ref_values_repo_path = ref_values_repo_path

    def report(self, progress):
        responsibilities = BranchResponsibilities()
        issues = IssuesReport('schema')
        schema_repo = LocalRepo(self.schema_repo_path)
        ref_values_repo = LocalRepo(self.ref_values_repo_path)
        max_branches = schema_repo.remote_branch_count() + ref_values_repo.remote_branch_count()
        ProgressInterface.set_widget(progress, max_branches)
        lines = schema_repo.report_remote_branches(responsibilities, issues)
        lines.extend(['', ''])
        issues = IssuesReport('schema')
        lines.extend(ref_values_repo.report_remote_branches(responsibilities, issues))
        md_path = os.path.join(Constants.SCHEMA_ROOT, '_doc', 'GitLabBranches', Constants.README_MD)
        Utility.save_md(lines, md_path)


if __name__ == '__main__':
    bsr = BranchStatusReport(None, '/Users/admin/Public/PyCharm/osdu-ref-values')
    bsr.report()
