import os
from typing import Tuple


class SemanticVersionComparison(object):

    def __init__(self, older_file: str, young_file: str):
        self.older_entity, self.older_versions, self.older_versions_s = self.__splitter(os.path.basename(older_file))
        self.young_entity, self.young_versions, self.young_versions_s = self.__splitter(os.path.basename(young_file))

    def is_versioned(self):
        return self.older_entity == self.young_entity

    def report_context(self) -> str:
        return '{}.{} -> {}'.format(self.older_entity, '.'.join(self.older_versions_s), '.'.join(self.young_versions_s))

    @staticmethod
    def __splitter(file_name: str) -> Tuple[str, list, list]:
        parts = file_name.split('.')
        if len(parts) < 5:
            return '', [0, 0, 0], ['0', '0', '0']
        versions = list()
        versions_s = list()
        for i in range(-4, -1):
            versions_s.append(parts[i])
            versions.append(int(parts[i]))
        entity_name = '.'.join(parts[0:-4])
        return entity_name, versions, versions_s
