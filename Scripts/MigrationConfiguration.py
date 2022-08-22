import os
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


class MigrationConfiguration(object):
    CONFIGURATION = os.path.join(Constants.SCHEMA_ROOT, *Constants.GENERATED_FOLDER, 'MigrationConfiguration.json')

    def __init__(self):
        self.__dependencies = EntityDependencies().ENTITY_DEPENDENCIES
        self.__preliminary_configuration = {}
        self.__version_configuration = {}
        self.__create_configuration()
        self.__sort_configuration()

    def __create_configuration(self):
        for old_version, dep in self.__dependencies.items():
            if Constants.SUPERSEDED_BY in dep:
                next_version = dep.get(Constants.SUPERSEDED_BY)
                self.__append_version(next_version, old_version)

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

    def save(self):
        Utility.save_json(self.__version_configuration, self.CONFIGURATION)


if __name__ == '__main__':
    MigrationConfiguration().save()