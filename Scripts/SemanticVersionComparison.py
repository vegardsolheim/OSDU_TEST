import os
from typing import Tuple
from Scripts.Constants import Constants


class SemanticVersionComparison(object):

    def __init__(self, older_file: str, young_file: str):
        self.older_entity, self.older_versions, self.older_versions_s = self.__splitter(os.path.basename(older_file))
        self.young_entity, self.young_versions, self.young_versions_s = self.__splitter(os.path.basename(young_file))

    def is_versioned(self):
        return self.older_entity == self.young_entity

    def report_context(self) -> str:
        return '{}.{} -> {}'.format(self.older_entity, '.'.join(self.older_versions_s), '.'.join(self.young_versions_s))

    @staticmethod
    def compare(item1, item2) -> int:
        """Compares two type strings or filenames in format Name.0.0.0 or Name.0.0.0.json by semantic version number"""
        if isinstance(item1, str) and not item1.endswith(Constants.JSON_EXTENSION):
            fn1 = item1 + Constants.JSON_EXTENSION
        else:
            fn1 = item1
        if isinstance(item2, str) and not item2.endswith(Constants.JSON_EXTENSION):
            fn2 = item2 + Constants.JSON_EXTENSION
        else:
            fn2 = item2
        _, sv1, _ = SemanticVersionComparison.__splitter(fn1)
        _, sv2, _ = SemanticVersionComparison.__splitter(fn2)
        if sv1[0] < sv2[0]:
            return -1
        elif sv1[0] > sv2[0]:
            return 1
        else:
            if sv1[1] < sv2[1]:
                return -1
            elif sv1[1] > sv2[1]:
                return 1
            else:
                if sv1[2] < sv2[2]:
                    return -1
                elif sv1[2] > sv2[2]:
                    return 1
                else:
                    return 0

    @staticmethod
    def __splitter(file_name: str) -> Tuple[str, list, list]:
        parts = file_name.split('.')
        if len(parts) < 5:
            return '', [0, 0, 0], ['0', '0', '0']
        versions = []
        versions_s = []
        for i in range(-4, -1):
            versions_s.append(parts[i])
            versions.append(int(parts[i]))
        entity_name = '.'.join(parts[0:-4])
        return entity_name, versions, versions_s
