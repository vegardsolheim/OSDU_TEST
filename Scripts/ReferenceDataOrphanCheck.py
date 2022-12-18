import os
from typing import Tuple
from Scripts.Constants import Constants
from Scripts.Utility import Utility
from Scripts.EntityDependencies import EntityDependencies


class ReferenceDataOrphanCheck(object):
    def __init__(self):
        if Constants.REFERENCE_VALUES_REPO is not None:
            manifests = Utility.find_files(['Manifests', 'reference-data', 'LOCAL'], Constants.REFERENCE_VALUES_REPO,
                                           search_expression='*' + Constants.JSON_EXTENSION)
            manifests.extend(
                Utility.find_files(['Manifests', 'reference-data', 'OPEN'], Constants.REFERENCE_VALUES_REPO,
                                   search_expression='*' + Constants.JSON_EXTENSION))

            manifests.extend(
                Utility.find_files(['Manifests', 'reference-data', 'FIXED'], Constants.REFERENCE_VALUES_REPO,
                                   search_expression='*' + Constants.JSON_EXTENSION))
            manifests.extend(
                Utility.find_files(['Manifests', 'reference-data', 'Missing'], Constants.REFERENCE_VALUES_REPO,
                                   search_expression='*' + Constants.JSON_EXTENSION))
            self.manifests = manifests
            workbooks = Utility.find_files(['Authoring'], Constants.REFERENCE_VALUES_REPO,
                                           search_expression='*' + Constants.EXCEL_EXTENSION)
            workbooks.extend(Utility.find_files(['Published'], Constants.REFERENCE_VALUES_REPO,
                                                search_expression='*' + Constants.EXCEL_EXTENSION))
            self.workbooks = workbooks
            self.reference_schemas = self.__get_reference_schemas()
            self.merged_manifests = self.__get_merged_manifests()

    def reset(self):
        self.workbooks = None
        self.reference_schemas = None
        self.manifests = None
        self.merged_manifests = None

    def analyse(self) -> list:
        lines = []
        unique_manifests, duplicate_manifests = self.__get_duplicates(self.manifests)
        unique_workbooks, duplicate_workbooks = self.__get_duplicates(self.workbooks)
        all_entities = {}
        for entity in self.reference_schemas:
            findings = all_entities.get(entity, {})
            findings['schema'] = 'schema'
            all_entities[entity] = findings
        for workbook in self.workbooks:
            et = os.path.splitext(os.path.basename(workbook))[0]
            findings = all_entities.get(et, {})
            findings['workbook'] = workbook
            all_entities[et] = findings
        for manifest in self.manifests:
            et = os.path.splitext(os.path.basename(manifest))[0]
            findings = all_entities.get(et, {})
            findings['manifest'] = manifest
            all_entities[et] = findings
        for entity, findings in all_entities.items():
            if len(findings) != 3 and entity not in self.merged_manifests:
                lines.append(entity)
                for key in ['schema', 'workbook', 'manifest']:
                    lines.append('...{}: {}'.format(key, findings.get(key, '-')))
        if len(duplicate_manifests) > 0:
            if lines:
                lines.append('')
            lines.append('Duplicate Manifest Files:')
            lines.extend(duplicate_manifests)
        if len(duplicate_workbooks) > 0:
            if lines:
                lines.append('')
            lines.append('Duplicate Reference Value Workbook Files:')
            lines.extend(duplicate_workbooks)
        return lines

    @staticmethod
    def __get_merged_manifests() -> list:
        path = os.path.join(Constants.REFERENCE_VALUES_REPO, *Constants.MANIFESTS_FOLDER,
                            Constants.REFERENCE_DATA_GROUP_TYPE, Constants.REF_VALUE_INGESTION_SEQUENCE)
        dependencies = Utility.load_json(path)
        result = []
        for entity, merge_info in dependencies.get(Constants.MERGED_MANIFESTS, {}).items():
            merged = merge_info.get(Constants.MERGED_MANIFEST)
            if merged is not None and merged not in result:
                result.append(merged)
        return result

    @staticmethod
    def __get_duplicates(filenames: list) -> Tuple[list, list]:
        uniques = []
        duplicates = []
        for filename in filenames:
            et = os.path.splitext(os.path.basename(filename))[0]
            if et not in uniques:
                uniques.append(et)
            else:
                duplicates.append(et)
        return uniques, duplicates

    @staticmethod
    def __get_reference_schemas() -> list:
        entities = []
        EntityDependencies.reset()
        EntityDependencies()
        for entity, dep in EntityDependencies.ENTITY_DEPENDENCIES.items():
            reference_data = dep.get('group', '') == Constants.REFERENCE_DATA_GROUP_TYPE and \
                             ReferenceDataOrphanCheck.__is_reference_type(dep)
            is_active = dep.get(Constants.SUPERSEDED_BY) is None or dep.get(Constants.SUPERSEDED_BY) == entity
            if reference_data and is_active:
                entities.append(entity)
        return entities

    @staticmethod
    def __is_reference_type(dep: dict) -> bool:
        return any(
            'AbstractReferenceType' in dependency
            for dependency in dep.get('dependencies', [])
        )


if __name__ == '__main__':
    os.environ['REFERENCE_VALUES_REPO'] = '/Users/admin/Public/PyCharm/osdu-ref-values'
    Constants.REFERENCE_VALUES_REPO = '/Users/admin/Public/PyCharm/osdu-ref-values'
    print('\n'.join(ReferenceDataOrphanCheck().analyse()))
