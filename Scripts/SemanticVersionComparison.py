import os
import re
from typing import Tuple
from Scripts.Constants import Constants
from Scripts.Utility import Utility


class SemanticVersionComparison(object):
    PATTERN_RE = re.compile(r'([\w\-\.]+)(:|\.)([0-9]+)\.([0-9]+)\.([0-9]+)(\.json)?$')
    KIND_RE = re.compile(Constants.ANY_KIND_PATTERN)

    def __init__(self, older_file: str, young_file: str):
        if not self.KIND_RE.search(older_file):  # kind do work as is
            older_file = os.path.basename(older_file)  # just leave entity-name.major.minor.patch
        if not self.KIND_RE.search(young_file):  # kind do work as is
            young_file = os.path.basename(young_file)  # just leave entity-name.major.minor.patch
        self.older_entity, self.older_versions, self.older_versions_s = self.__splitter(older_file)
        self.young_entity, self.young_versions, self.young_versions_s = self.__splitter(young_file)

    def is_versioned(self):
        return self.older_entity != '' and self.young_entity != ''

    def report_context(self) -> str:
        return (f"{self.older_entity}.{'.'.join(self.older_versions_s)} -> "
                f"{self.young_entity}.{'.'.join(self.young_versions_s)}")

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
        return Utility.compare_sem_ver_arrays(sv1, sv2)

    @staticmethod
    def __splitter(file_name: str) -> Tuple[str, list, list]:
        base_name = os.path.basename(file_name)
        if sem_vers := SemanticVersionComparison.PATTERN_RE.findall(base_name):
            matches = list(sem_vers[0])
            if len(matches) >= 5:
                entity_name = matches[0]
                versions = []
                versions_s = []
                for i in range(2,5):
                    versions_s.append(matches[i])
                    versions.append(int(matches[i]))
                return entity_name, versions, versions_s
        return '', [0, 0, 0], ['0', '0', '0']
