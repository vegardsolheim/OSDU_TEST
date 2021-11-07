import os
from git import Repo, IndexFile, Remote, GitCommandError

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
                print(str(err))
            self.commit = self.master.object
            for item in self.remote.urls:
                self.url = LocalRepo.remove_credentials(item)
                break
            self.ok = True

    def report(self) -> list:
        lines = list()
        if self.ok:
            upd = '_To be updated manually when publishing to the community repository._'
            fmt = '|{}|{}|{}|'
            link = '[{}]({})'
            lines.append('\n')
            dd_url = LocalRepo().remote_url
            community = 'url: {}'.format(link.format(self.url, self.url))
            local = 'Data Definitions : {}</br>url: {}'.format(LocalRepo().branch_name, link.format(dd_url, dd_url))
            lines.append(fmt.format('Reference Information', 'Community Repository', 'Branch'))
            lines.append(fmt.format('----', '----', '----'))
            lines.append(fmt.format('Repository', community, local))
            lines.append(fmt.format('Last updated', str(self.commit.committed_datetime), upd))
            lines.append(fmt.format('Last changed by', self.commit.author.name, upd))
            lines.append(fmt.format('Commit SHA', self.commit.hexsha, upd))
            lines.append('\n')
        return lines

    def last_update_date(self) -> str:
        last_upd = self.commit.committed_datetime
        return last_upd.date().isoformat()
