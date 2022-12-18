import contextlib
import os
from typing import Union, Tuple

from Scripts.Constants import Constants
from Scripts.Utility import Utility
from Scripts.EntityInfo import EntityInfo


class EntityTypeToMarkdown(object):
    GT = 'gt'
    EQ = 'eq'
    LT = 'lt'

    def __init__(self):
        self.re_run_flag = False
        self.entity_md = {}
        self.entity_json = {}
        self.__build_dictionaries(self.entity_md, '*.md')
        self.__build_dictionaries(self.entity_json, '*.json')

    @staticmethod
    def __build_dictionaries(target_dict: dict, mode: str):
        folder = Constants.ER_FOLDER if mode == '*.md' else Constants.GENERATED_FOLDER
        for file in Utility.find_files(folder, Constants.SCHEMA_ROOT, mode):
            name, entity_version = EntityTypeToMarkdown.__get_name_and_entity_version(file)
            target_dict[entity_version] = file
            if EntityTypeToMarkdown.__is_md_version_higher_or_equal(file, target_dict.get(name, file)):
                target_dict[name] = file

    @staticmethod
    def __get_name_and_entity_version(path: str) -> Tuple[str, str]:
        parts = os.path.splitext(os.path.basename(path))[0].split('.')
        gt = os.path.basename(os.path.dirname(path))
        parts[0] = f'{gt}{Constants.SEPARATOR_UNESCAPED}{parts[0]}'
        name = '.'.join(parts[:-3]) if len(parts) > 3 else path
        entity_version = '.'.join(parts)
        return name, entity_version

    @staticmethod
    def __is_md_version_higher_or_equal(this_version: str, reference_version: str):
        t_parts = this_version.split('.')
        r_parts = reference_version.split('.')
        if len(t_parts) > 4 and len(r_parts) > 4:
            pvs = t_parts[-4:-1]
            rvs = r_parts[-4:-1]
            return EntityTypeToMarkdown.__compare_vs(pvs, rvs)
        else:
            return True

    @staticmethod
    def __compare_vs(t_parts: list, r_parts: list) -> bool:
        for i, t in enumerate(t_parts):
            r = r_parts[i]
            c = EntityTypeToMarkdown.__compare(t, r)
            if c == EntityTypeToMarkdown.GT:
                return True
            elif c==EntityTypeToMarkdown.LT:
                return False
        return True

    @staticmethod
    def __compare(s1: str, s2: str) -> str:
        with contextlib.suppress(ValueError):
            i1 = int(s1)
            i2 = int(s2)
            if i1 > i2:
                return EntityTypeToMarkdown.GT
            elif i1 < i2:
                return EntityTypeToMarkdown.LT
        return EntityTypeToMarkdown.EQ

    def find_markdown_for_entity(self, entity: str) -> Union[str, None]:
        if entity in self.entity_md:
            return self.entity_md.get(entity)
        if entity.startswith(Constants.ABSTRACT.title()):
            return self.entity_md.get(f'{Constants.ABSTRACT}{Constants.SEPARATOR_UNESCAPED}{entity}')
        return None # self.entity_md.get(entity)

    def find_markdown_for_kind(self, kind: str) -> Union[str, None]:
        if isinstance(kind, str) and len(kind.split(':')) == 4:
            ei = EntityInfo.from_kind(kind)
            entity_version = f'{ei.kind_entity_type()}.{ei.major_version}.{ei.minor_version}.{ei.patch_version}'
            return self.entity_md.get(entity_version)
        return None

    def find_generated_for_entity(self, entity: str) -> Union[str, None]:
        return self.entity_json.get(entity)

    def set_re_run_flag(self):
        self.re_run_flag = True
