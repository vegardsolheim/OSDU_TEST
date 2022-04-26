import os
from git import Repo, IndexFile, Remote, GitCommandError
from typing import Tuple

from Scripts.LocalRepo import LocalRepo


class CommunityRepo(object):
    def __init__(self):
        self.ok = False
        path = os.getenv('COMMUNITY_SCHEMA_REPO')
        if path is not None:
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

    def report(self) -> list:
        lines = []
        if self.ok:
            fmt = '|{}|{}|{}|'
            link = '[{}]({})'
            lines.append('\n')
            dd_url = LocalRepo().remote_url
            community = f'url: {link.format(self.url, self.url)}'
            local = f'Data Definitions : {LocalRepo().branch_name}</br>url: {link.format(dd_url, dd_url)}'

            update_time, update_author, update_sha = self.__local_repo_info()
            lines.extend((
                fmt.format('Reference Information', 'Community Repository', 'Branch'),
                fmt.format('----', '----', '----'),
                fmt.format('Repository', community, local),
                fmt.format('Last updated', str(self.commit.committed_datetime), update_time, ),
                fmt.format('Last changed by', self.commit.author.name, update_author),
                fmt.format('Commit SHA', self.commit.hexsha, update_sha),
                '\n'))

        return lines

    @staticmethod
    def __local_repo_info() -> Tuple[str, str, str]:
        upd = '_To be updated manually when publishing to the community repository._'
        repo = LocalRepo()
        if repo.branch_name == 'master':
            return str(repo.repo.active_branch.commit.committed_datetime), \
                   repo.repo.active_branch.commit.committer.name, \
                   repo.repo.active_branch.commit.hexsha
        return upd, upd, upd

    def last_update_date(self) -> str:
        last_upd = self.commit.committed_datetime
        return last_upd.date().isoformat()
