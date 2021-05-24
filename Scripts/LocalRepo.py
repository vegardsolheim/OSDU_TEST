from git import Repo


class LocalRepo(object):
    def __init__(self):
        self.repo = Repo()
        self.branch_name = self.repo.active_branch.name
        for remote in self.repo.remotes:
            for url in remote.urls:
                self.remote_url = url.replace('.git', '')

    def find_files_to_update(self, extension: str) -> list:
        result = list()
        for item in self.repo.untracked_files:  # new files
            if item.endswith(extension):
                result.append(item)
        for item in self.repo.index.diff(None):  # inplace changes, normal edits
            if item.b_path.endswith(extension):
                result.append(item.b_path)
        for item in self.repo.index.diff('HEAD'):  # renames
            if item.b_path.endswith(extension):
                result.append(item.b_path)
        return result
