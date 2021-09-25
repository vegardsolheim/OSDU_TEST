from git import Repo


class LocalRepo(object):
    def __init__(self):
        self.repo = Repo()
        self.branch_name = self.repo.active_branch.name
        for remote in self.repo.remotes:
            for url in remote.urls:
                self.remote_url = self.remove_credentials(url)

    def find_files_to_update(self, extension: str) -> list:
        result = list()
        for item in self.repo.untracked_files:  # new files
            if item.endswith(extension):
                result.append(item)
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