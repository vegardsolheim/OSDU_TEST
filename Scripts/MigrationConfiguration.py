import os
from typing import Union
from Scripts.Utility import Utility
from Scripts.Constants import Constants
from Scripts.EntityDependencies import EntityDependencies
from Scripts.SemanticVersionComparison import SemanticVersionComparison


class VersionComparator(object):
    def __init__(self, versioned_entity: str):
        self.__versioned_entity = versioned_entity

    def __lt__(self, other) -> bool:
        return SemanticVersionComparison.compare(self.__versioned_entity, other) < 0 if isinstance(other, str) \
            else False

    def __eq__(self, other):
        return SemanticVersionComparison.compare(self.__versioned_entity, other) == 0 if isinstance(other, str) \
            else False


class JoltConfiguration(object):
    def __init__(self, source_kind: str, target_kind: str):
        self.__source_kind = source_kind
        self.__target_kind = target_kind
        self.__configuration = self.__set_default()

    def __set_default(self) -> Union[dict, None]:
        if not self.__source_kind or not self.__target_kind:
            return None
        target = self.__target_kind.replace('.', '\\.')
        target = f"#{target}"
        return {"SourceKind": self.__source_kind,
                "TargetKind": self.__target_kind,
                "JoltConfigurations": [
                    {"operation": "remove", "spec": {"kind": ""}},
                    {"operation": "shift", "spec": {"*": "&", target: "kind"}}],
                "ExpectedResults": {Constants.SYS_KIND: self.__target_kind}}

    def default_configuration(self) -> dict:
        return self.__configuration


class MigrationConfiguration(object):
    MIGRATION_RESOURCES = 'MigrationResources'
    RESOURCE_PATH = os.path.join(Constants.SCHEMA_ROOT, MIGRATION_RESOURCES)
    CONFIGURATION_FILE = os.path.join(RESOURCE_PATH, 'MigrationConfiguration.json')
    READ_ME_FILE = os.path.join(RESOURCE_PATH, 'README.md')

    def __init__(self):
        self.__dependencies = EntityDependencies().ENTITY_DEPENDENCIES
        self.__report_items = {}
        self.__preliminary_configuration = {}
        self.__version_configuration = {}
        self.__create_configuration()
        self.__sort_configuration()

    def __create_configuration(self):
        for old_version, dep in self.__dependencies.items():
            if Constants.SUPERSEDED_BY in dep:
                next_version = dep.get(Constants.SUPERSEDED_BY)
                self.__append_version(next_version, old_version)
                self.__set_default_configuration(next_version, old_version)

    def __append_version(self, next_version: str, old_version: str):
        previous_list = self.__preliminary_configuration.get(next_version, [])
        previous_list.append(old_version)
        self.__preliminary_configuration[next_version] = previous_list
        if next_version_after := self.__dependencies.get(next_version, {}).get(Constants.SUPERSEDED_BY):
            self.__append_version(next_version_after, old_version)

    def __sort_configuration(self):
        for next_version, sorted_versions in self.__preliminary_configuration.items():
            sorted_versions.sort(key=VersionComparator)
            if new_kind := self.__dependencies.get(next_version, {}).get(Constants.SYS_KIND):
                final_list = []
                for version in sorted_versions:
                    if old_kind := self.__dependencies.get(version, {}).get(Constants.SYS_KIND):
                        final_list.append(old_kind)
                self.__version_configuration[new_kind] = final_list

    def __entity_version_to_kind(self, entity_version: str) -> Union[str, None]:
        return self.__dependencies.get(entity_version, {}).get(Constants.SYS_KIND)

    def __entity_version_to_group_type(self, entity_version: str) -> Union[str, None]:
        return self.__dependencies.get(entity_version, {}).get(EntityDependencies.ENTITY_GROUP)

    def save(self):
        Utility.save_json(self.__version_configuration, self.CONFIGURATION_FILE)
        self.__save_report()

    def __set_default_configuration(self, target_version: str, source_version: str):
        source_kind = self.__entity_version_to_kind(source_version)
        target_kind = self.__entity_version_to_kind(target_version)
        if source_kind and target_kind:
            if group_type := self.__entity_version_to_group_type(target_version):
                if group_type == Constants.ABSTRACT:
                    return  # the including actual types will be versioned to include new fragment versions
                path = os.path.join(self.RESOURCE_PATH, group_type, f'{target_version}{Constants.JSON_EXTENSION}')
                if configuration := JoltConfiguration(source_kind, target_kind).default_configuration():
                    self.__create_report_item(target_kind, path, configuration)
                    if os.path.exists(path):
                        return  # do not overwrite existing configuration, which may contain custom content
                    Utility.save_json(configuration, path)

    def __create_report_item(self, kind: str, configuration_path: str, new_configuration: str):
        status = '_Default_'
        if os.path.exists(configuration_path):
            existing = Utility.load_json(configuration_path)
            if existing != new_configuration:
                status = '**Customized**'
        rel_path = Utility.get_relative_path(configuration_path, self.RESOURCE_PATH)
        self.__report_items[kind] = '|'.join(['', f'[{kind}]({rel_path})', status, ''])

    def __save_report(self):
        cfg = os.path.basename(self.CONFIGURATION_FILE)
        lines = ['# Schema Migration Configuration Resources', '',
                 f'List of [migration target `kind`s and their sources]({cfg}).',
                 'The table below is also organized by Target `kind`.'
                 'The source `kind` is identified inside the configuration, '
                 'followed by the JOLT migration configurations.', '',
                 f'There are {len(self.__report_items)} configurations defined.', '',
                 '| Target `kind` | Configuration State |',
                 '|---|---|', *sorted(self.__report_items.values())]
        Utility.save_md(lines, self.READ_ME_FILE)


if __name__ == '__main__':
    MigrationConfiguration().save()
