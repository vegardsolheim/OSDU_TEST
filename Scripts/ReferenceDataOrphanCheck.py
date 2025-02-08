import os
from typing import Tuple, Union
from Scripts.Constants import Constants
from Scripts.Utility import Utility
from Scripts.PPDMLists import PPDMLists
from Scripts.EntityDependencies import EntityDependencies
from Scripts.TypeCatalog import TypeCatalog


class ReferenceDataOrphanCheck(object):
    MISSING = 'missing'

    def __init__(self):
        if Constants.REFERENCE_VALUES_REPO is None:
            return
        manifests = Utility.find_files(['Manifests', 'reference-data', 'LOCAL'], Constants.REFERENCE_VALUES_REPO,
                                       search_expression=f'*{Constants.JSON_EXTENSION}')
        manifests.extend(Utility.find_files(['Manifests', 'reference-data', 'OPEN'], Constants.REFERENCE_VALUES_REPO,
                                            search_expression=f'*{Constants.JSON_EXTENSION}'))
        manifests.extend(Utility.find_files(['Manifests', 'reference-data', 'FIXED'], Constants.REFERENCE_VALUES_REPO,
                                            search_expression=f'*{Constants.JSON_EXTENSION}'))
        manifests.extend(Utility.find_files(['Manifests', 'reference-data', 'Missing'], Constants.REFERENCE_VALUES_REPO,
                                            search_expression=f'*{Constants.JSON_EXTENSION}'))
        self.manifests = manifests
        workbooks = Utility.find_files(['Authoring'], Constants.REFERENCE_VALUES_REPO,
                                       search_expression=f'*{Constants.EXCEL_EXTENSION}')
        workbooks.extend(Utility.find_files(['Published'], Constants.REFERENCE_VALUES_REPO,
                                            search_expression=f'*{Constants.EXCEL_EXTENSION}'))
        for list in PPDMLists.ppdm_list_info_dict().values():
            workbooks.append(list.path)
        self.workbooks = workbooks
        self.reference_schema_kinds = self.__get_reference_schema_kinds()
        self.merged_manifests = self.__get_merged_manifests()

    def reset(self):
        self.workbooks = None
        self.reference_schema_kinds = []
        self.manifests = None
        self.merged_manifests = None

    def analyse(self) -> list:
        lines = []
        _, duplicate_manifests = self.__get_duplicates(self.manifests)
        _, duplicate_workbooks = self.__get_duplicates(self.workbooks)
        all_entities = {}
        for kind in self.reference_schema_kinds:
            et = TypeCatalog.manifest_major_for_kind(kind)
            findings = all_entities.get(et, {})
            findings['schema'] = 'schema defined'
            all_entities[et] = findings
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
        self.__process_anomalies(all_entities, lines)
        if len(duplicate_manifests) > 0:
            self.__duplicate_summary(lines, 'Duplicate Manifest Files:', duplicate_manifests)
        if len(duplicate_workbooks) > 0:
            self.__duplicate_summary(lines, 'Duplicate Reference Value Workbook Files:', duplicate_workbooks)
        return lines

    def __process_anomalies(self, all_entities: dict, lines: list[str]):
        for entity in all_entities.keys():
            self.__process_anomaly(all_entities, entity, lines)

    def __process_anomaly(self, all_entities: dict, entity: str,  lines: list[str]):
        findings = all_entities.get(entity, {})
        if len(findings) != 3 and entity not in self.merged_manifests:
            schema = findings.get('schema', self.MISSING)
            manifest = findings.get('manifest', self.MISSING)
            if schema == self.MISSING and manifest != self.MISSING:
                if js_manifest := Utility.load_json(manifest):
                    records = js_manifest.get(Constants.MANIFEST_REF_DATA, [])
                    if records and Constants.SYS_KIND in records[0]:
                        kind = records[0][Constants.SYS_KIND]
                        if rel_def := EntityDependencies.dependency_by_kind(kind):
                            latest_kind = rel_def.get(Constants.SUPERSEDED_BY_LATEST)
                            if latest_kind is None or kind == latest_kind:
                                return  # exceptional manifest, which is an extension like CostUnits
                            findings['schema'] = f'Schema superseded by {latest_kind}'
            lines.append(entity)
            lines.extend(
                f"...{key}: {findings.get(key, self.MISSING)}" for key in ['schema', 'workbook', 'manifest'])

    @staticmethod
    def __duplicate_summary(lines: list[str], header: str, duplicates: list[str]):
        if lines:
            lines.append('')
        lines.append(header)
        lines.extend(duplicates)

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
    def __get_reference_schema_kinds() -> list[str]:
        entities = []
        EntityDependencies.reset()
        EntityDependencies()
        for entity, dep in EntityDependencies.ENTITY_DEPENDENCIES.items():
            if Constants.SEPARATOR_UNESCAPED not in entity:
                continue
            reference_data = dep.get('group', '') == Constants.REFERENCE_DATA_GROUP_TYPE and \
                             ReferenceDataOrphanCheck.__is_reference_type(dep)
            superseded = dep.get(Constants.SUPERSEDED_BY, entity)
            superseded_major = superseded.split('.')[-3]
            current_major = entity.split('.')[-3]
            is_active = superseded == entity or current_major != superseded_major
            if dep.get(EntityDependencies.ENTITY_NAME, '') in Constants.REFERENCE_DATA_WITHOUT_VALUES:
                continue
            if reference_data and is_active:
                entities.append(dep.get(Constants.SYS_KIND, 'NoKind'))
        return entities

    @staticmethod
    def __is_reference_type(dep: dict) -> bool:
        return any(
            Constants.ABSTRACT_REFERENCE_DATA in dependency
            for dependency in dep.get(EntityDependencies.ED_DEPENDENCIES, [])
        )


if __name__ == '__main__':
    os.environ['REFERENCE_VALUES_REPO'] = Constants.REFERENCE_VALUES_REPO
    print('\n'.join(ReferenceDataOrphanCheck().analyse()))
