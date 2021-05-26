import os

from Scripts.Constants import Constants
from Scripts.Utility import Utility


class EntityDependencies(object):
    ENTITY_DEPENDENCIES = None
    ENTITY_DEPENDENCIES_PATH = None

    def __init__(self):
        if self.ENTITY_DEPENDENCIES is None:
            path = os.path.join(Constants.SCHEMA_ROOT, *Constants.ER_FOLDER, Constants.DEPENDENCIES)
            if not os.path.exists(path):
                exit('Error dependency and relationship resource not found: {}'.format(path))
            self.ENTITY_DEPENDENCIES_PATH = path
            raw = Utility.load_json(path)
            self.ENTITY_DEPENDENCIES = dict(sorted(raw.items()))  # order by schema names, alphabetically

    @staticmethod
    def dependency_file():
        return EntityDependencies.ENTITY_DEPENDENCIES_PATH
