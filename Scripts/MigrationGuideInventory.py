import os
import re
import pathlib
import functools
from typing import Union, Tuple

from Scripts.Constants import Constants
from Scripts.Utility import Utility
from Scripts.EntityTypeToMarkdown import EntityTypeToMarkdown
from Scripts.SemanticVersionComparison import SemanticVersionComparison


class MigrationGuideInventory(object):
    """This class is responsible to create an inventory of migration guide markdowns."""
    README = '*.md'
    FROM_SCHEMA = 'from schema kind'
    TO_SCHEMA = 'to schema kind'
    INVENTORY = None
    INLINE_LINK_RE = re.compile(r'\[([^\]]+)\]\(([^)]+)\)')
    NUMBER = '\d+'

    def __init__(self):
        self.kinds = {}
        self.mds = []
        self.__get_all_mds()

    def __get_all_mds(self):
        files = Utility.find_files(Constants.MIGRATION_FOLDER, Constants.SCHEMA_ROOT, self.README)  # all README
        self.mds = files
        for file in files:
            kinds = self.__get_readme_referenced_kinds(file)
            self.__add_to_readme_to_dictionary(kinds, file)
        MigrationGuideInventory.INVENTORY = self.kinds

    @staticmethod
    def reset():
        MigrationGuideInventory.INVENTORY = None

    @staticmethod
    def get_migration_guide(in_kind: str) -> Tuple[Union[str, None], Union[str, None]]:
        kind = in_kind
        if kind == Constants.SYSTEM_PROPERTIES_KIND:
            kind = 'osdu:wks:AbstractSystemProperties:1.0.0'
        if MigrationGuideInventory.INVENTORY is None:
            MigrationGuideInventory()
        if guide := MigrationGuideInventory.INVENTORY.get(kind):
            for key, guide_md in guide.items():
                return key, guide_md
        return None, None

    @staticmethod
    def __get_readme_referenced_kinds(md_path: str) -> list:
        result = []
        if os.path.isfile(md_path):
            entity_version = os.path.basename(md_path).replace('.md', '')
            name = Constants.entity_name_from_entity_version(entity_version)
            with open(md_path, encoding=Constants.UTF8) as f:
                content = f.read()
            links = dict(MigrationGuideInventory.INLINE_LINK_RE.findall(content))
            for key, value in links.items():
                if Constants.ER_FOLDER[0] in value:
                    kind = MigrationGuideInventory.__kind_from_rel_path(value)
                    e_name = kind.split(':')[2].split(Constants.SEPARATOR_UNESCAPED)[-1]
                    if kind not in result and e_name == name:
                        result.append(kind)
            if result:
                if len(result) == 1:  # add the file version (source
                    one = result[0]
                    sem_ver_new = one.split(':')[-1]
                    sem_ver_old = '.'.join(entity_version.split('.')[-3:])
                    old = one.replace(sem_ver_new, sem_ver_old)
                    if old != one:
                        result.append(old)
                result = sorted(result, key=functools.cmp_to_key(SemanticVersionComparison.compare))
        return result

    @staticmethod
    def __kind_from_rel_path(rel_path: str) -> str:
        without_line = rel_path.split('#')[0]
        parts = without_line.split('/')
        group = parts[-2]
        entity = parts[-1][:-3]  # strip .md
        versions = entity.split('.')
        entity = '.'.join(versions[:-3])
        sem_ver = '.'.join(versions[-3:])
        k_part = [Constants.DEFAULT_KIND_AUTHORITY, Constants.WKS]
        if group not in Constants.NO_SYSTEM_PROPERTIES_GROUP_TYPES:
            entity = f'{group}{Constants.SEPARATOR_UNESCAPED}{entity}'
        k_part.extend([entity, sem_ver])
        return ':'.join(k_part)

    def __add_to_readme_to_dictionary(self, kinds: Union[list, None], md: str):
        if kinds and md:
            if len(kinds) == 1:
                kinds = [None, kinds[0]]
            for i, kind in enumerate(kinds):
                key = self.FROM_SCHEMA if i == 0 else self.TO_SCHEMA
                if kind is not None:
                    if kind not in self.kinds:
                        self.kinds[kind] = {}
                    elif key in self.kinds[kind]:
                        md = self.__find_highest_milestone(self.kinds[kind][key], md)
                    self.kinds[kind][key] = md

    @staticmethod
    def __find_highest_milestone(md1: str, md2: str) -> str:
        d1 = os.path.basename(os.path.dirname(md1))
        d2 = os.path.basename(os.path.dirname(md2))
        if re.findall(MigrationGuideInventory.NUMBER, d1) > re.findall(MigrationGuideInventory.NUMBER, d2):
            return md1
        return md2


if __name__ == '__main__':
    MigrationGuideInventory()
    s_f, md = MigrationGuideInventory.get_migration_guide('osdu:wks:AbstractCommonResources:1.0.0')