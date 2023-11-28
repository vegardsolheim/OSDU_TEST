import contextlib
import json
import os
import re
from git import Repo, IndexFile, Remote, GitCommandError
from typing import Tuple

from Scripts.Logger import Logger
from Scripts.LocalRepo import LocalRepo
from Scripts.Constants import Constants
from Scripts.Utility import Utility


class TagInfo(object):
    __TAG_PATTERN_RE = re.compile('^v([0-9]+)\\.([0-9]+)\\.([0-9]+)$')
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

    def __init__(self, tag_name: str, commit_sha: str, date: str):
        sem_vers = self.__TAG_PATTERN_RE.findall(tag_name)
        if sem_vers and len(sem_vers[0]) == 3:
            major, minor, patch = sem_vers[0]
            self.key = f'{major}.{minor}.{patch}'
            self.short_key = f'{major}.{minor}'
            self.tag_name = tag_name
            self.commit_sha = commit_sha
            self.major = int(major)
            self.minor = int(minor)
            self.patch = int(patch)
            self.milestone = f'M{self.minor - 3}'
            self.date = date
            self.sequence_file_name = f'{tag_name}{TagInfo.__FILE_SUFFIX}'
            self.ok = True
        else:
            self.ok = False

    def __str__(self):
        return f'{self.tag_name}, {self.date}, {self.commit_sha}' if self.ok else 'Invalid TagInfo'

    def __repr__(self):
        return f'TagInfo: {str(self)}'

    def next_version_tag_name(self) -> str:
        return f'v{self.major}.{self.minor+1}.0{TagInfo.__FILE_SUFFIX}'

    @classmethod
    def from_dict(cls, in_dict: dict):
        tag_name = in_dict.get(TagInfo.__TAG_NAME)
        commit_sha = in_dict.get(TagInfo.__COMMIT_SHA)
        date = in_dict.get(TagInfo.__DATE)
        return cls(tag_name, commit_sha, date)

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

    def __init__(self, path=None):
        self.ok = False
        self.url = 'No remote URL'
        if path is None:
            path = os.getenv('COMMUNITY_SCHEMA_REPO')
        if path is not None:
            Logger.stage_info_push('Pulling Community GitLab Repo')
            self.community_repo = Repo(path)
            self.master = self.community_repo.heads.master
            self.index = IndexFile(self.community_repo)
            self.master.checkout(force=True)
            self.remote = Remote(self.community_repo, 'origin')
            print('Pull from community schema repo')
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
                    str(self.commit.committed_datetime),
                    update_time,
                ),
                fmt.format(
                    'Last changed by', self.commit.author.name, update_author
                ),
                fmt.format('Commit SHA', self.commit.hexsha, update_sha),
                '\n',
            ),
        ]

    @staticmethod
    def __local_repo_info() -> Tuple[str, str, str]:
        repo = LocalRepo()
        if repo.branch_name == 'master':
            return str(repo.repo.active_branch.commit.committed_datetime), \
                repo.repo.active_branch.commit.committer.name, \
                repo.repo.active_branch.commit.hexsha
        upd = '_To be updated manually when publishing to the community repository._'
        return upd, upd, upd

    def last_update_date(self) -> str:
        if not self.ok:
            return ''
        last_upd = self.commit.committed_datetime
        return last_upd.date().isoformat()

    def next_milestone_tag(self, what: str) -> str:
        tags = self.__milestone_tags()
        latest = None
        major = -1
        minor = -1
        for tag in tags.values():
            if tag.major > major:
                major = tag.major
                minor = tag.minor
                latest = tag
            elif tag.major == major and tag.minor > minor:
                minor = tag.minor
                latest = tag
        if latest:
            if what == 'Milestone':
                prefix = 'M' if major == 0 else f'M{major}.'
                offset = -2 if major == 0 else 1
                return f'{prefix}{minor + offset}'
            return f'v{major}.{minor}.0'
        return ''

    def __milestone_tags(self) -> dict[str, TagInfo]:
        prepare = {}
        for tag in self.community_repo.tags:
            dt = str(tag.commit.committed_datetime.date())
            ti = TagInfo(tag.name, tag.commit.hexsha, dt)
            if ti.ok:
                prepare[ti.key] = ti
        keys = sorted(prepare.keys(), key=TagComparator)
        result = {}
        for key in keys:
            tag_info = prepare[key]
            result[tag_info.short_key] = tag_info
        return result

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


if __name__ == '__main__':
    cdd = '/Users/tomg/PycharmProjects/data-definitions'  # 'C:\\Users\\gehrmann\\git_repos\\PyCharm\\community_dd'
    cr = CommunityRepo(cdd)
    ss = cr.remote_schema_status()
    change_reports = cr.remote_change_report_paths()
    pass