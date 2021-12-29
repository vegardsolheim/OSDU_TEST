import os
import datetime
from typing import Tuple, Union
from git import Repo


class LocalRepo(object):
    def __init__(self, path=None):
        if path is None:
            path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        self.repo = Repo(path=path)
        self.branch_name = self.repo.active_branch.name
        for remote in self.repo.remotes:
            for url in remote.urls:
                self.remote_url = self.remove_credentials(url)

    def find_files_to_update(self, extension: str) -> list:
        result = [
            item for item in self.repo.untracked_files if item.endswith(extension)
        ]

        for item in self.repo.index.diff(None):  # inplace changes, normal edits
            if item.b_path.endswith(extension):
                result.append(item.b_path)
        if len(self.repo.heads) > 0:  # started from a new, empty repo?
            for item in self.repo.index.diff('HEAD'):  # renames
                if item.b_path.endswith(extension):
                    result.append(item.b_path)
        return result

    @staticmethod
    def remove_credentials(git_url: str) -> str:
        result = git_url
        if result.startswith('https://oauth2'):
            result = 'https://{}'.format('@'.join(result.split('@')[1:]))
        return result

    def last_commit(self, path: str) -> Tuple[Union[str, None], Union[datetime.datetime, None]]:
        try:
            commits = self.repo.iter_commits(paths=path)
            for commit in commits:
                return self.repo.git.rev_parse(commit, short=8), commit.committed_datetime
        except ValueError:
            pass
        return None, None