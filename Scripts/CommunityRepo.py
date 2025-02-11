import contextlib
import json
import os
import re
import shutil
from git import Repo, IndexFile, Remote, Commit, GitCommandError, Head
from typing import Tuple, Union

from Scripts.Logger import Logger
from Scripts.LocalRepo import LocalRepo, GitRepoClone
from Scripts.Constants import Constants
from Scripts.Utility import Utility


class LocalRepoSetup(object):
    DD_SCHEMA = 'Local DD Repo'
    SYS_SCHEMA = 'System Schema Service'
    DD_MIRROR_MASTER = 'Community DD Master'
    DD_MIRROR_BRANCH = 'Community DD Milestone Branch'

    def __init__(self, clones: dict[str, GitRepoClone]):
        if len(clones) > 0:
            self.__clones = clones
        else:
            self.__clones = {
                self.DD_SCHEMA: GitRepoClone(self.DD_SCHEMA, Constants.SCHEMA_ROOT),
                self.SYS_SCHEMA: GitRepoClone(self.SYS_SCHEMA),
                self.DD_MIRROR_MASTER: GitRepoClone(self.DD_MIRROR_MASTER),
                self.DD_MIRROR_BRANCH: GitRepoClone(self.DD_MIRROR_BRANCH)
            }
            if community := os.getenv('COMMUNITY_SCHEMA_REPO'):
                self.__clones[self.DD_MIRROR_MASTER].set_path(community)

    @property
    def clones(self) -> dict[str, GitRepoClone]:
        return self.__clones

    @staticmethod
    def issue_and_branch_name(repo_name: str) -> Tuple[str, str, str]:
        Utility.milestone_status()
        m_name = Constants.MILESTONE_NEXT_NAME.replace('.', '-').lower()
        m_tag = Constants.MILESTONE_NEXT_TAG.replace('.', '-').lower()
        if repo_name == LocalRepoSetup.SYS_SCHEMA:
            branch_name = f'osdu-dd-delivery-{m_name}-{m_tag}'
            issue_name = f'OSDU-DD-Delivery-{Constants.MILESTONE_NEXT_NAME} ({Constants.MILESTONE_NEXT_TAG})'
            issue_description = (f'- [ ] Update to the {Constants.MILESTONE_NEXT_NAME}'
                                 f' deliverables from OSDU Data Definitions.')
        else:
            branch_name = f'publish-dd-{m_name}-{m_tag}'
            issue_name = f'Publish DD-{Constants.MILESTONE_NEXT_NAME} ({Constants.MILESTONE_NEXT_TAG})'
            issue_description = (f'- [ ] publish the {Constants.MILESTONE_NEXT_NAME}'
                                 f' content delivered by OSDU Data Definition.')
        return issue_name, issue_description, branch_name


class TagInfo(object):
    __TAG_PATTERN_RE = re.compile('^v([0-9]+)\\.([0-9]+)\\.([0-9]+\\.?[0-9]?)$')
    __TAG_NAME = 'TagName'
    __KEY = 'Key'
    __SHORT_KEY = 'ShortKey'
    __DATE = 'Date'
    __COMMIT_SHA = 'CommitSHA'
    __MAJOR = 'Major'
    __MINOR = 'Minor'
    __PATCH = 'Patch'
    __MILESTONE = 'Milestone'
    __SEQUENCE_FILE_NAME = 'SequenceFileName'
    __FILE_SUFFIX = '_load_sequence.json'

    def __init__(self, tag_name: str, commit: Commit):
        sem_vers = self.__TAG_PATTERN_RE.findall(tag_name)
        if sem_vers and len(sem_vers[0]) == 3:
            commit_user = commit.author.name
            commit_sha = commit.hexsha
            self.date = commit.committed_datetime.date().isoformat()
            self.commit_date_time = commit.committed_datetime.isoformat()
            major, minor, patch = sem_vers[0]
            self.patch = float(patch)
            self.key = f'{major}.{minor}.{self.patch}'
            self.major = int(major)
            self.minor = int(minor)
            self.tag_no = f'{major}.{minor}.{int(self.patch)}'
            self.tag_name = f'v{self.tag_no}'
            self.commit_user = commit_user
            self.commit_sha = commit_sha
            m_prefix = '' if self.major == 0 else f'{self.major}.'
            if self.minor < 26:  # starting with incremental M23.0/v0.26.0
                self.short_key = f'{major}.{minor}'
                self.milestone = f'M{m_prefix}{self.minor - 3}'
                self.sequence_file_name = f'{tag_name}{TagInfo.__FILE_SUFFIX}'
            else:
                self.short_key = self.tag_no
                self.milestone = f'M{m_prefix}{self.minor - 3}.{int(self.patch)}'
                self.sequence_file_name = f'{self.tag_name}{TagInfo.__FILE_SUFFIX}'
            self.ok = True
        else:
            self.ok = False

    def __str__(self):
        return f'{self.tag_name}, {self.date}, {self.commit_sha}' if self.ok else 'Invalid TagInfo'

    def __repr__(self):
        return f'TagInfo: {str(self)}'

    @staticmethod
    def next_load_sequence_tag_file_name() -> str:
        """Create the next incremental load_sequence file name for the next milestone tag using the configuration in
        Constants.MILESTONE_STATE_FILE, like v0.26.1_load_sequence.json."""
        if Utility.milestone_status():
            return f'{Constants.MILESTONE_NEXT_TAG}{TagInfo.__FILE_SUFFIX}'
        return ''

    def to_dict(self) -> dict:
        result = {}
        if self.ok:
            result[TagInfo.__TAG_NAME] = self.tag_name
            result[TagInfo.__KEY] = self.key
            result[TagInfo.__SHORT_KEY] = self.short_key
            result[TagInfo.__COMMIT_SHA] = self.commit_sha
            result[TagInfo.__MILESTONE] = self.milestone
            result[TagInfo.__DATE] = self.date
            result[TagInfo.__MAJOR] = self.major
            result[TagInfo.__MINOR] = self.minor
            result[TagInfo.__PATCH] = self.patch
            result[TagInfo.__SEQUENCE_FILE_NAME] = self.sequence_file_name
        return result


class CommunityRepo(object):
    __COMMUNITY_LOAD_SEQUENCE_PATH = 'SchemaRegistrationResources/shared-schemas/osdu/load_sequence.1.0.0.json'
    __INCREMENTAL_LOAD_SEQUENCES = 'SchemaRegistrationResources/shared-schemas/osdu/_IncrementalLoadSequences'
    __KIND_TO_MILESTONE = {}
    MASTER_BRANCH_NAME = 'master'

    def __init__(self, path=None):
        self.__m_tags = {}
        self.__latest_m_tag = None
        self.ok = False
        self.url = 'No remote URL'
        self.path = path
        if self.path is None:
            self.path = os.getenv('COMMUNITY_SCHEMA_REPO')
        if self.path is not None:
            msg = 'Fetching Community GitLab Repo master branch - this can take a long time, please be patient!'
            Logger.stage_info_push(msg)
            self.community_repo = Repo(self.path)
            self.master = self.community_repo.heads.master
            self.index = IndexFile(self.community_repo)
            self.master.checkout(force=True)
            self.remote = Remote(self.community_repo, 'origin')
            print(msg)
            try:
                self.remote.pull()
            except GitCommandError as err:
                print(err)
            self.commit = self.master.object
            for item in self.remote.urls:
                self.url = LocalRepo.remove_credentials(item)
                break
            self.ok = True
            Logger.stage_info_pop()

    def remote_schema_status(self) -> dict[str, str]:
        if not self.ok:
            return {}
        path = os.path.join(self.community_repo.working_dir, *Constants.GENERATED_FOLDER,
                            Constants.SCHEMA_STATUS_SETTINGS)
        if os.path.isfile(path):
            return Utility.load_json(path)
        return {}

    def remote_change_report_paths(self) -> dict[str, str]:
        result = {}
        if not self.ok:
            return result
        path = os.path.join(self.community_repo.working_dir, *Constants.ER_FOLDER,
                            Constants.CHANGE_REPORTS_FOLDER)
        candidates = Utility.find_files([], path, '*.md')
        for candidate in candidates:
            if os.path.basename(candidate).startswith(Constants.CHANGE_REPORT_PREFIX):
                result[os.path.basename(candidate)] = candidate
        return result

    def report(self) -> list:
        if not self.ok:
            return []
        fmt = '|{}|{}|{}|'
        link = '[{}]({})'
        repo = LocalRepo()
        dd_url = repo.remote_url
        community = f'url: {link.format(self.url, self.url)}'
        local = f'Data Definitions : {repo.branch_name}</br>url: {link.format(dd_url, dd_url)}'

        update_time, update_author, update_sha = self.__local_repo_info()
        ti = self.last_milestone_tag()
        commit_user = ti.commit_user if ti else ''
        commit_sha = ti.commit_sha if ti else ''
        commit_time = ti.commit_date_time if ti else ''
        return [
            '\n',
            *(
                fmt.format(
                    'Reference Information', 'Community Repository', 'Branch'
                ),
                fmt.format('----', '----', '----'),
                fmt.format('Repository', community, local),
                fmt.format(
                    'Last updated',
                    commit_time,
                    update_time,
                ),
                fmt.format(
                    'Last changed by', commit_user, update_author
                ),
                fmt.format('Commit SHA', commit_sha, update_sha),
                '\n',
            ),
        ]

    @staticmethod
    def __local_repo_info() -> Tuple[str, str, str]:
        repo = LocalRepo()
        if repo.branch_name == CommunityRepo.MASTER_BRANCH_NAME:
            return repo.repo.active_branch.commit.committed_datetime.isoformat(), \
                repo.repo.active_branch.commit.committer.name, \
                repo.repo.active_branch.commit.hexsha
        upd = '_To be updated manually when publishing to the community repository._'
        return upd, upd, upd

    def last_update_date(self) -> str:
        self.last_milestone_tag()
        return Constants.MILESTONE_LAST_DATE

    def last_milestone_tag(self) -> Union[TagInfo, None]:
        if self.__milestone_tags():
            return self.__latest_m_tag
        return None

    def next_milestone_default(self, milestone_type: Union[str, None]) -> Tuple[str, str]:
        milestone_type = milestone_type if milestone_type else Constants.MILESTONE_TYPES[0]
        if not self.ok:
            return '', ''
        if latest := self.last_milestone_tag():
            incremental = milestone_type == Constants.MILESTONE_TYPES[0]
            major = latest.major
            minor = latest.minor if incremental else latest.minor + 1
            patch = int(latest.patch) + 1 if incremental else 0
            prefix = 'M' if major == 0 else f'M{major}.'
            name = f'{prefix}{minor-3}.{patch}'
            tag = f'v{major}.{minor}.{patch}'
            return name, tag
        return '', ''

    def next_milestone_tag(self, what: str) -> str:
        latest = self.last_milestone_tag()
        if latest:
            major = latest.major
            minor = latest.minor
            if what == 'Milestone':
                prefix = 'M' if major == 0 else f'M{major}.'
                offset = -2 if major == 0 else 1
                return f'{prefix}{minor + offset}'
            return f'v{major}.{minor+1}.0'
        return ''

    def __milestone_tags(self) -> dict[str, TagInfo]:
        if not self.__m_tags:
            prepare = {}
            for tag in self.community_repo.tags:
                ti = TagInfo(tag.name, tag.commit)
                if ti.ok:
                    prepare[ti.key] = ti
            last_key = ''
            keys = sorted(prepare.keys(), key=TagComparator)
            result = {}
            for key in keys:
                tag_info = prepare[key]
                if tag_info.short_key in result:
                    first_date = result[tag_info.short_key].date
                else:
                    first_date = ''
                result[tag_info.short_key] = tag_info
                if first_date:
                    result[tag_info.short_key].date = first_date
                last_key = tag_info.short_key
            self.__m_tags = result
            if keys:
                self.__latest_m_tag = result.get(last_key)
                Constants.MILESTONE_LAST_DATE = self.__latest_m_tag.date
        return self.__m_tags

    def __get_tag_info(self, tag: str) -> Union[TagInfo, None]:
        tag_infos = self.__milestone_tags()
        if tag_infos:
            for tag_info in tag_infos.values():
                if tag_info.tag_name == tag:
                    return tag_info
            for tag_info in tag_infos.values():
                if tag_info.short_key in tag:
                    return tag_info
        return None

    def copy_load_sequences(self, dir_path: str) -> list[TagInfo]:
        result = []
        for key, tag_info in self.__milestone_tags().items():
            with contextlib.suppress(GitCommandError):
                file_contents = self.community_repo.git.show(
                    f'{tag_info.commit_sha}:{self.__COMMUNITY_LOAD_SEQUENCE_PATH}'
                )
                sequence = json.loads(file_contents)
                os.makedirs(os.path.dirname(dir_path), exist_ok=True)
                path = os.path.join(dir_path, tag_info.sequence_file_name)
                Utility.save_json(sequence, path)
                result.append(tag_info)
        return result

    @staticmethod
    def reset():
        CommunityRepo.__KIND_TO_MILESTONE = {}

    @classmethod
    def milestone_for_kind(cls, kind: str) -> Tuple[str, str]:
        if not CommunityRepo.__KIND_TO_MILESTONE:
            me = cls()
            if not me.ok:
                return '', ''
            CommunityRepo.__KIND_TO_MILESTONE = me.__kind_to_milestone_lup()
        if CommunityRepo.__KIND_TO_MILESTONE:
            if kind in CommunityRepo.__KIND_TO_MILESTONE:
                ms = CommunityRepo.__KIND_TO_MILESTONE[kind]
                return ms.get('Milestone', ''), ms.get('Tag', '')
            else:
                return Constants.MILESTONE_NEXT_NAME, Constants.MILESTONE_NEXT_TAG
        return '', ''

    def __kind_to_milestone_lup(self) -> dict[str: dict[str, str]]:
        # if not CommunityRepo.__KIND_TO_MILESTONE:
        result = {}
        if tag_info := self.last_milestone_tag():
            with contextlib.suppress(GitCommandError):
                tree_contents = self.community_repo.git.show(
                    f'{tag_info.commit_sha}:{self.__INCREMENTAL_LOAD_SEQUENCES}'
                )
                for file in tree_contents.split('\n')[2:]:
                    tag = file.replace('_load_sequence.json', '')
                    if ti := self.__get_tag_info(tag):
                        file_path = f'{self.__INCREMENTAL_LOAD_SEQUENCES}/{file}'
                        self.__augment_kind_to_milestone(file_path, result, tag_info, ti)
                file_path = self.__COMMUNITY_LOAD_SEQUENCE_PATH
                self.__augment_kind_to_milestone(file_path, result, tag_info, None)
        return result

    def __augment_kind_to_milestone(self, file_path, result, last_tag_info: TagInfo,
                                    milestone_tag: Union[TagInfo, None]):
        milestone_info = {'Milestone': milestone_tag.milestone, 'Tag': milestone_tag.tag_name} if milestone_tag else {
            'Milestone': 'Initial R3', 'Tag': 'v0.5.0'}
        file_contents = self.community_repo.git.show(
            f'{last_tag_info.commit_sha}:{file_path}'
        )
        sequence = json.loads(file_contents.replace(Constants.AUTHORITY_VARIABLE,
                                                    Constants.DEFAULT_KIND_AUTHORITY))
        for item in sequence:
            if kind := item.get(Constants.SYS_KIND):
                if kind not in result:
                    result[kind] = milestone_info

    @staticmethod
    def new_in_current_milestone(kind: str) -> bool:
        ms, _ = CommunityRepo.milestone_for_kind(kind)
        if ms:
            return Constants.MILESTONE_NEXT_NAME == ms
        return True

    @staticmethod
    def milestone_tag_as_float(milestone_tag: Tuple[str, str]) -> float:
        if milestone_tag[1]:
            tag = milestone_tag[1]
        else:  # likely no community repo clone defined, take the latest tag
            tag = Constants.MILESTONE_NEXT_TAG
        parts = tag[1:].split('.')
        major = parts[0]
        fraction = ''.join(parts[1:])
        tag_as_float = float(f'{major}.{fraction}')
        return tag_as_float


class TagComparator(object):
    def __init__(self, tag_key: str):
        self.__versioned_entity = tag_key

    def __lt__(self, other) -> bool:
        if isinstance(other, TagComparator):
            return self.__compare(self.__versioned_entity, other.__versioned_entity) < 0
        return False

    def __gt__(self, other) -> bool:
        if isinstance(other, TagComparator):
            return self.__compare(self.__versioned_entity, other.__versioned_entity) > 0
        return False

    def __eq__(self, other):
        if isinstance(other, TagComparator):
            return self.__compare(self.__versioned_entity, other.__versioned_entity) == 0
        return False

    @staticmethod
    def __compare(version1, version2) -> int:
        sv1 = version1.split('.')
        sv2 = version2.split('.')
        for i, sv in enumerate(sv1):
            sv1[i] = int(sv)
        for i, sv in enumerate(sv2):
            sv2[i] = int(sv)
        return Utility.compare_sem_ver_arrays(sv1, sv2)


class MilestoneSyncRepo(object):
    SCHEMA_REG_RESOURCES = 'Schema Registration Resources'

    def __init__(self, repo_name: str, dir_path: str, branch_name: str):
        """Initialize the milestone synchronization, connect to a git repo and create a branch."""
        Utility.milestone_status()
        self.__is_schema_service = repo_name == LocalRepoSetup.SYS_SCHEMA
        self.__dir_path = dir_path
        self.url = None
        self.repo = None
        self.ok = os.path.isdir(dir_path)
        self.branch = None
        self.previous_local_branch_name = ''
        if self.ok:
            self.repo = Repo(dir_path)
            remote = Remote(self.repo, 'origin')
            try:
                Logger.log_error_or_warning(f'Fetching {dir_path}', immediate=True)
                remote.fetch()
                Logger.log_error_or_warning(f'Fetching {dir_path} finished.', immediate=True)
            except GitCommandError as err:
                print(err)
            for item in remote.urls:
                self.url = LocalRepo.remove_credentials(item)
                break
            self.branch = self.__activate_branch(self.repo, branch_name)
        else:
            Logger.error_abort(f'Fatal error: {dir_path} is not connected to git.')

    @staticmethod
    def __all_actions() -> dict[str, list[list[str]]]:
        """The constant dictionary of 'what' with folder groups - all the items to synchronize."""
        actions = {'Schema Registration Resources':  [['SchemaRegistrationResources', 'shared-schemas', 'osdu']],
                   'Authoring Schemas':[Constants.AUTHORING_FOLDER],
                   'Generated Schemas':[Constants.GENERATED_FOLDER],
                   'Examples, WorkedExamples': [Constants.EXAMPLES_FOLDER],
                   'E-R and Documentation': [Constants.ER_FOLDER],
                   'Reference Data': [[Constants.REFERENCE_VALUES, Constants.AUTHORING_FOLDER[0]],
                                      [Constants.REFERENCE_VALUES, Constants.CHANGE_LOGS],
                                      [Constants.REFERENCE_VALUES, Constants.MANIFESTS_FOLDER[0]],
                                      [Constants.REFERENCE_VALUES, Constants.PUBLISHED_FOLDER[0]]],
                   'Usage Guide': [[Constants.GUIDES]],
                   'OSDU Standard Records': [[Constants.OSDU_STANDARD_RECORDS]]
                   }
        return actions

    def checkout_master_locally(self) -> Union[LocalRepo, None]:
        local_repo = LocalRepo()
        if local_repo.repo.active_branch.name != CommunityRepo.MASTER_BRANCH_NAME and self.repo.is_dirty():
            Logger.log_error_or_warning(f'Error: the milestone publish branch must be prepared on the schema repo '
                                        f'master branch. The current branch {local_repo.repo.active_branch.name} '
                                        f'contains uncommitted changes')
            return None
        elif local_repo.repo.active_branch.name != CommunityRepo.MASTER_BRANCH_NAME:
            self.previous_local_branch_name = local_repo.repo.active_branch.name
            self.__activate_branch(local_repo.repo, CommunityRepo.MASTER_BRANCH_NAME)
        return local_repo

    def checkout_previous_local_branch(self, local_repo: LocalRepo):
        if self.previous_local_branch_name:
            self.__activate_branch(local_repo.repo, self.previous_local_branch_name)

    def synchronize_all(self):
        if self.__is_schema_service:
            self.__synchronize_all_schema_service()
        else:
            self.__synchronize_all_dd_mirror()

    def __synchronize_all_schema_service(self):
        """Perform a milestone synchronization from local schema (master) to schema service branch with 1 commit."""
        local_repo = self.checkout_master_locally()
        commit_id = local_repo.repo.active_branch.commit.hexsha
        commit_msg = f'{self.SCHEMA_REG_RESOURCES} {Constants.MILESTONE_NEXT_NAME} DD schema repo commit {commit_id}'
        src_path_set = self.__all_actions().get(self.SCHEMA_REG_RESOURCES, [[]])[0]
        trg_path_set = ['deployments', 'shared-schemas', 'osdu']
        self.__synchronize(src_path_set, trg_path_set)
        if self.repo.is_dirty():
            self.repo.git.commit(m=commit_msg)

    def __synchronize_all_dd_mirror(self):
        """Perform a milestone synchronization from local schema (master) to community branch with 7 commits."""
        local_repo = self.checkout_master_locally()
        all_actions = self.__all_actions()
        commit_id = local_repo.repo.active_branch.commit.hexsha
        for label, path_sets in all_actions.items():
            commit_msg = f'{label} {Constants.MILESTONE_NEXT_NAME} DD schema repo commit {commit_id}'
            print(commit_msg)
            for path_set in path_sets:
                self.__synchronize(path_set)
            if self.repo.is_dirty():
                self.repo.git.commit(m=commit_msg)

    def __synchronize(self, src_dir_parts: list[str], trg_parts=None) -> Tuple[int, int]:
        n_added = 0
        n_removed = 0
        to_commit = []
        trg_dir_parts = trg_parts if isinstance(trg_parts, list) else src_dir_parts
        src_root = str(os.path.join(Constants.SCHEMA_ROOT, *src_dir_parts))
        trg_root = str(os.path.join(self.__dir_path, *trg_dir_parts))
        local_files = Utility.find_files(src_dir_parts, Constants.SCHEMA_ROOT, '*')
        community_files = Utility.find_files(trg_dir_parts, self.__dir_path, '*')
        for file in local_files:
            if self.__copy_a_file(file, src_root, trg_root, to_commit):
                n_added += 1
        for file in community_files:
            if self.__check_if_needs_removing(file, src_root, trg_root):
                n_removed += 1
        self.repo.index.add(to_commit)
        return n_added, n_removed

    def __copy_a_file(self, path: str, src_root: str, trg_root: str, to_commit: list[str]) -> bool:
        rel_path = Utility.get_relative_path(path, src_root)
        target_path = os.path.join(trg_root, rel_path)
        if self.__is_ignored(target_path):
            return False
        add = not os.path.isfile(target_path)
        what = 'add' if add else 'update'
        if path.endswith(Constants.JSON_EXTENSION):
            wrote = Utility.save_json(Utility.load_json(path), target_path)
            if wrote:
                to_commit.append(target_path)
        elif path.endswith('.md') or path.endswith('.puml'):
            wrote = Utility.save_md(Utility.load_md(path), target_path)
            if wrote:
                to_commit.append(target_path)
        else:
            if not os.path.isdir(os.path.dirname(target_path)):
                os.makedirs(os.path.dirname(target_path))
            shutil.copy2(path, target_path)
            to_commit.append(target_path)  # add, we don't know whether it changed
            wrote = True
        if wrote:
            print(f'Milestone {Constants.MILESTONE_NEXT_NAME}: {what} {rel_path}')
        return add

    def __check_if_needs_removing(self, community_path: str, src_root: str, trg_root: str) -> bool:
        rel_path = Utility.get_relative_path(community_path, trg_root)
        target_path = os.path.join(src_root, rel_path)
        if target_path.endswith('.DS_Store'):  # MacOS artefact
            return False
        remove = not os.path.isfile(target_path)
        if remove:
            self.repo.index.remove(community_path)
            os.remove(community_path)
            print(f'removing {community_path}')
        return remove

    @staticmethod
    def __is_ignored(path: str) -> bool:
        return path.endswith('.DS_Store') or path.endswith('.bkp') or os.path.basename(path).startswith('~$')

    @staticmethod
    def __activate_branch(repo: Repo, branch_name: str) -> Union[Head, None]:
        remote_branch = False
        branch = None
        print(f'...Looking for branch with "{branch_name}" as part of the name...')
        for b in repo.branches:
            if (branch_name == CommunityRepo.MASTER_BRANCH_NAME and b.name == branch_name) or (
                    branch_name != CommunityRepo.MASTER_BRANCH_NAME and b.name.endswith(branch_name)):
                branch = b
                break
        if not branch:
            for remote in repo.remotes:
                for b in remote.refs:
                    if (branch_name == CommunityRepo.MASTER_BRANCH_NAME and b.name == branch_name) or (
                            branch_name != CommunityRepo.MASTER_BRANCH_NAME and b.name.endswith(branch_name)):
                        branch = b
                        branch_name = b.name.split('/')[-1]
                        remote_branch = True
                        break
                if branch:
                    break
        local_or_remote = 'remote' if remote_branch else 'local'
        b_name = f'existing {local_or_remote} "{branch_name}"' if branch is not None else f'new "{branch_name}"'
        msg = f'On {repo.working_dir}: Checking out {b_name}, previously: "{repo.active_branch.name}"'
        Logger.log_error_or_warning(msg, immediate=True)
        if not branch and branch_name != CommunityRepo.MASTER_BRANCH_NAME:
            msg = f'Created new branch "{branch_name}"'
            Logger.log_error_or_warning(msg, immediate=True)
            # local branch didn't exist, checkout remote master
            branch = MilestoneSyncRepo.__checkout_a_named_branch(repo, branch_name, 'origin/master')
        elif repo.is_dirty() and repo.active_branch.name != branch_name:
            Logger.error_abort(f'Error: The branch "{repo.active_branch.name}" has uncommitted changes.\n'
                               f'Please commit or shelve the changes.')
            return None
        if branch:
            if remote_branch:
                # local branch didn't exist, checkout remote
                branch = MilestoneSyncRepo.__checkout_a_named_branch(repo, branch_name, branch.name)
            else:
                branch.checkout()  # local branch, just checkout
        return branch

    @staticmethod
    def __checkout_a_named_branch(repo: Repo, new_branch_name: str, source_branch_name: str) -> Union[Head, None]:
        try:
            repo.git.checkout('-b', new_branch_name, source_branch_name)
            branch = repo.active_branch  # take the local one
            return branch
        except GitCommandError as err:
            Logger.error_abort(f'Error: The branch checkout "{new_branch_name}" failed.\n'
                               f'{str(err)}')
            return None
