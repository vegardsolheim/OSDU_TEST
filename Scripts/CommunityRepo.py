import os
from git import Repo, IndexFile, Remote, GitCommandError
from typing import Tuple

from Scripts.Logger import Logger
from Scripts.LocalRepo import LocalRepo


class CommunityRepo(object):
    def __init__(self, path=None):
        self.ok = False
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
