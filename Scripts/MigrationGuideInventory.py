import os
import re
import pathlib
from typing import Union

from Scripts.Constants import Constants
from Scripts.Utility import Utility
from Scripts.Logger import Logger
from Scripts.EntityDependencies import EntityDependencies
from Scripts.CommunityRepo import CommunityRepo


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
            self.__add_to_readme_to_dictionary_if_needed(kinds, file)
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
                    if milestone in parts:
                        elements = parts[milestone].split('\n')
                        elements.append(line)
                        parts[milestone] = '\n'.join(sorted(elements, reverse=True))
                    else:
                        parts[milestone] = line
            lines.extend(parts[key] for key in reversed(sorted(parts.keys())))
        return lines

    @staticmethod
    def __get_readme_referenced_kinds(md_path: str) -> dict:
        if not os.path.isfile(md_path):
            return {}
        entity_version = os.path.basename(md_path).replace('.md', '')
        name = Constants.entity_name_from_entity_version(entity_version)
        lines = Utility.load_md(md_path)
        for line in lines:
            if to_kind := MigrationGuideInventory.__extract_kind_from_md_header(line, name, os.path.basename(md_path)):
                from_kind = MigrationGuideInventory.__kind_from_md_path(md_path, to_kind)
                return {MigrationGuideInventory.FROM_SCHEMA: from_kind,
                        MigrationGuideInventory.TO_SCHEMA: to_kind,
                        MigrationGuideInventory.MIGRATION_MD: md_path}
        return {}

    @staticmethod
    def __kind_wo_version(kind: str) -> str:
        parts = kind.split(':')
        return ':'.join(parts[:3]) if len(parts) == 4 else ''

    @staticmethod
    def __kind_from_md_path(path: str, to_kind: str) -> Union[str, None]:
        kind_wo_version = MigrationGuideInventory.__kind_wo_version(to_kind)
        if candidates := EntityDependencies.entity_keys_given_file_name(path):
            for candidate in candidates:
                c_kind = EntityDependencies.ENTITY_DEPENDENCIES[candidate].get(Constants.SYS_KIND)
                c_kind_wo_version = MigrationGuideInventory.__kind_wo_version(c_kind)
                if c_kind_wo_version == kind_wo_version:
                    return c_kind
            # try name/group-type migration
            key = '.'.join(to_kind.split(':')[2:])
            if old_kind := EntityDependencies.ENTITY_DEPENDENCIES.get(key, {}).get(Constants.SUPERSEDING):
                return old_kind
        return None

    @staticmethod
    def __extract_kind_from_md_header(line: str, name_to_search: str, md_file: str) -> Union[str, None]:
        if name_to_search.startswith(f'{Constants.ABSTRACT}{Constants.SEPARATOR_UNESCAPED}'):
            name_to_search = name_to_search.split(Constants.SEPARATOR_UNESCAPED)[-1]  # hack for abstract pseudo group
        if line.startswith('# '):
            words = line.split()
            for word in words:
                if 'osdu:wks:' in word:
                    fragment = word.replace('`', '')  # if name_to_search in word else None
                    if fragment is not None:
                        links = list(MigrationGuideInventory.INLINE_LINK_RE.findall(fragment))
                        for key, value in links:
                            return key
                        return fragment
                    else:
                        Logger.log_error_or_warning(f'Suspected Migration Guide issue: '
                                                    f'{name_to_search} not in "{word}"; file name: {md_file}')
        return None

    def __add_to_readme_to_dictionary_if_needed(self, kinds_n_md: Union[dict, None], md: str):
        if not kinds_n_md or not md:
            return
        fr_kind = kinds_n_md.get(self.FROM_SCHEMA)
        to_kind = kinds_n_md.get(self.TO_SCHEMA)
        if fr_kind and to_kind and fr_kind == to_kind:
            self.__add_to_readme_to_dictionary(fr_kind, kinds_n_md)
            return
        if fr_kind:
            self.__add_to_readme_to_dictionary(fr_kind, kinds_n_md)
        if to_kind:
            self.__add_to_readme_to_dictionary(to_kind, kinds_n_md)

    def __add_to_readme_to_dictionary(self, to_kind: str, kinds_n_md: Union[dict, None]):
        list_of_migrations = self.kinds.get(to_kind, [])
        list_of_migrations.append(kinds_n_md)
        if len(list_of_migrations) > 1:  # we need to sort by Milestone number, bluntly by the migration guide file name
            temp_dict = {}
            for item in list_of_migrations:
                k = item.get(self.MIGRATION_MD, 'None')
                temp_dict[k] = item
            list_of_migrations = []
            for k in sorted(temp_dict.keys()):
                list_of_migrations.append(temp_dict[k])
        self.kinds[to_kind] = list_of_migrations

    @staticmethod
    def __milestone_from_md(path: str) -> Union[int, float]:
        dir_name = os.path.dirname(path)
        while dir_name:
            base_name = os.path.basename(dir_name)
            if base_name.startswith('M') and base_name[-1].isdigit():
                if '.' in base_name:
                    return float(base_name[1:])
                return int(base_name[1:])
            if dir_name == os.path.dirname(dir_name):
                return -1
            dir_name = os.path.dirname(dir_name)
        return -1

    @staticmethod
    def get_migration_info(entity_version: str) -> str:
        if kind := EntityDependencies.ENTITY_DEPENDENCIES.get(entity_version, {}).get(Constants.SYS_KIND):
            if migration_infos := MigrationGuideInventory.INVENTORY.get(kind):
                m_info = migration_infos[-1]  # only interested in the last one
                kind_fr = m_info.get(MigrationGuideInventory.FROM_SCHEMA, 'from kind error')
                kind_to = m_info.get(MigrationGuideInventory.TO_SCHEMA, 'to kind error')
                new_in_milestone = CommunityRepo.new_in_current_milestone(kind_to)
                if not new_in_milestone and Constants.REFERENCE_DATA_GROUP_TYPE in kind_to:
                    kind_fr = kind_to  # reference-data content change
                msg = MigrationGuideInventory.__check_group_type_migration(kind_fr, kind_to)
                return f'Content change in {kind_fr}' \
                    if kind_fr == kind_to and Constants.REFERENCE_DATA_GROUP_TYPE in kind_fr \
                    else f'Migration from {kind_fr} &rarr; {kind_to}{msg}'
        return 'Migration kind lookup failed'

    @staticmethod
    def __check_group_type_migration(kind_fr: str, kind_to: str) -> str:
        gt_fr = kind_fr.split(':')[2].split(Constants.SEPARATOR_UNESCAPED)[0]
        gt_to = kind_to.split(':')[2].split(Constants.SEPARATOR_UNESCAPED)[0]
        return ' — **_Note: group-type Migration!_**' if gt_fr != gt_to else ''


if __name__ == '__main__':
    MigrationGuideInventory()