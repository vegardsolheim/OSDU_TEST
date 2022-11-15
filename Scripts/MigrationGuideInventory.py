import os
import re
import pathlib
from typing import Union

from Scripts.Constants import Constants
from Scripts.Utility import Utility
from Scripts.Logger import Logger
from Scripts.EntityDependencies import EntityDependencies


class MigrationGuideInventory(object):
    """This class is responsible to create an inventory of migration guide markdowns."""
    README = '*.md'
    FROM_SCHEMA = 'from schema kind'
    TO_SCHEMA = 'to schema kind'
    MIGRATION_MD = 'md'
    INVENTORY = None
    INLINE_LINK_RE = re.compile(r'\[([^\]]+)\]\(([^)]+)\)')

    def __init__(self):
        EntityDependencies()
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
    def get_migration_guides(kind: str, reference_path: str) -> list:
        lines = []
        if kind == Constants.SYSTEM_PROPERTIES_KIND:
            kind = 'osdu:wks:AbstractSystemProperties:1.0.0'
        if MigrationGuideInventory.INVENTORY is None:
            MigrationGuideInventory()
        if guides := MigrationGuideInventory.INVENTORY.get(kind):
            parts = {}
            for guide in guides:
                fr_kind = guide.get(MigrationGuideInventory.FROM_SCHEMA)
                to_kind = guide.get(MigrationGuideInventory.TO_SCHEMA)
                guide_md = guide.get(MigrationGuideInventory.MIGRATION_MD)
                if fr_kind and to_kind and guide_md:
                    milestone = MigrationGuideInventory.__milestone_from_md(guide_md)
                    rel_g_md = pathlib.Path(os.path.relpath(guide_md, os.path.dirname(reference_path))).as_posix()
                    if fr_kind == to_kind:
                        line = f'* **Migration Guide (M{milestone})** [`{fr_kind}`]({rel_g_md})'
                    else:
                        line = f'* **Migration Guide (M{milestone})** [`{fr_kind}` &rarr; `{to_kind}`]({rel_g_md})'
                    parts[milestone] = line
            lines.extend(parts[key] for key in reversed(sorted(parts.keys())))
        return lines

    @staticmethod
    def __get_readme_referenced_kinds(md_path: str) -> dict:
        if not os.path.isfile(md_path):
            return {}
        entity_version = os.path.basename(md_path).replace('.md', '')
        name = Constants.entity_name_from_entity_version(entity_version)
        with open(md_path, encoding=Constants.UTF8) as f:
            content = f.read()
        for line in content.split('\n'):
            if to_kind := MigrationGuideInventory.__extract_kind_from_md_header(line, name, os.path.basename(md_path)):
                from_kind = MigrationGuideInventory.__kind_from_md_path(md_path)
                return {MigrationGuideInventory.FROM_SCHEMA: from_kind,
                        MigrationGuideInventory.TO_SCHEMA: to_kind,
                        MigrationGuideInventory.MIGRATION_MD: md_path}
        return {}

    @staticmethod
    def __kind_from_md_path(path: str) -> str:
        entity = os.path.splitext(os.path.basename(path))[0]
        return EntityDependencies.ENTITY_DEPENDENCIES[entity].get(Constants.SYS_KIND)

    @staticmethod
    def __extract_kind_from_md_header(line: str, name_to_search: str, md_file: str) -> Union[str, None]:
        if line.startswith('# '):
            words = line.split()
            for word in words:
                if 'osdu:wks:' in word:
                    fragment = word.replace('`', '') if name_to_search in word else None
                    if fragment is not None:
                        links = list(MigrationGuideInventory.INLINE_LINK_RE.findall(fragment))
                        for key, value in links:
                            return key
                        return fragment
                    else:
                        Logger.log_error_or_warning(f'Suspected Migration Guide issue: '
                                                    f'{name_to_search} not in "{word}"; file name: {md_file}')
        return None

    def __add_to_readme_to_dictionary(self, kinds_n_md: Union[dict, None], md: str):
        if kinds_n_md and md:
            fr_kind = kinds_n_md.get(self.FROM_SCHEMA)
            to_kind = kinds_n_md.get(self.TO_SCHEMA)
            if fr_kind and to_kind and fr_kind == to_kind:
                lst = self.kinds.get(fr_kind, [])
                lst.append(kinds_n_md)
                self.kinds[fr_kind] = lst
                return
            if fr_kind:
                lst = self.kinds.get(fr_kind, [])
                lst.append(kinds_n_md)
                self.kinds[fr_kind] = lst
            if to_kind:
                lst = self.kinds.get(to_kind, [])
                lst.append(kinds_n_md)
                self.kinds[to_kind] = lst

    @staticmethod
    def __milestone_from_md(path: str) -> int:
        dir_name = os.path.dirname(path)
        while dir_name:
            base_name = os.path.basename(dir_name)
            if base_name.startswith('M') and base_name[-1].isdigit():
                return int(base_name[1:])
            if dir_name == os.path.dirname(dir_name):
                return -1
            dir_name = os.path.dirname(dir_name)
        return -1


if __name__ == '__main__':
    MigrationGuideInventory()