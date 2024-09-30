import os
import copy
import pathlib
import openpyxl
import warnings
from openpyxl.styles import Alignment
from typing import Union
from Scripts.Utility import Utility
from Scripts.Logger import Logger
from Scripts.Constants import Constants
from Scripts.Progress import Progress
from Scripts.EntityInfo import EntityInfo
from Scripts.EntityDependencies import EntityDependencies
from Scripts.Logger import FatalOsduComposerException
from Scripts.SchemaInfo import SchemaInfo
from Scripts.SemanticVersionComparison import SemanticVersionComparison
from Scripts.ReferenceValueProposalWorkbook import ReferenceValueProposalWorkbook
from Scripts.ReferenceValueRepoScanner import ReferenceValueRepoScanner
from Scripts.IndexerHintsReport import IndexerHintsReport
from Scripts.ItemsRequiringUpdates import ItemsRequiringUpdates


class VersionComparator(object):
    def __init__(self, versioned_entity: str):
        self.__versioned_entity = versioned_entity

    def __lt__(self, other) -> bool:
        if isinstance(other, VersionComparator):
            return SemanticVersionComparison.compare(self.__versioned_entity, other.__versioned_entity) < 0
        return False

    def __gt__(self, other) -> bool:
        if isinstance(other, VersionComparator):
            return SemanticVersionComparison.compare(self.__versioned_entity, other.__versioned_entity) > 0
        return False

    def __eq__(self, other):
        if isinstance(other, VersionComparator):
            return SemanticVersionComparison.compare(self.__versioned_entity, other.__versioned_entity) == 0
        return False


class JoltConfiguration(object):
    SOURCE_KIND_KEY = 'SourceKind'
    TARGET_KIND_KEY = 'TargetKind'

    def __init__(self, source_kind: str, target_kind: str, jolt_operations=None, expected_results=None):
        self.__source_kind = source_kind
        self.__target_kind = target_kind
        self.__major_upgrade = EntityInfo.from_kind(source_kind).major_version != \
                               EntityInfo.from_kind(target_kind).major_version
        if jolt_operations:
            self.__jolt_operations = jolt_operations
        else:
            self.__set_default_jolt_operations()
        self.__expected_results = expected_results or {Constants.SYS_KIND: self.__target_kind}

    @classmethod
    def from_dict(cls, resource_as_dict: dict, file: str):
        source_kind = ''
        target_kind = ''
        operations = None
        expected = None
        for key, value in resource_as_dict.items():
            if key == JoltConfiguration.SOURCE_KIND_KEY:
                source_kind = value
            elif key == JoltConfiguration.TARGET_KIND_KEY:
                target_kind = value
            elif key == Constants.JOLT_CONFIGURATIONS:
                operations = value
            elif key == Constants.EXPECTED:
                expected = value
        if not source_kind or not target_kind:
            raise FatalOsduComposerException(f'Fatal error in JoltConfiguration: '
                                             f'could not extract source or target kind: {file}.')
        return cls(source_kind, target_kind, operations, expected)

    def __to_json(self) -> dict:
        return {self.SOURCE_KIND_KEY: self.__source_kind,
                self.TARGET_KIND_KEY: self.__target_kind,
                Constants.JOLT_CONFIGURATIONS: self.__jolt_operations,
                Constants.EXPECTED: self.__expected_results}

    def __set_default_jolt_operations(self):
        target = self.__target_kind.replace('.', '\\.')
        target = f"#{target}"
        if self.__major_upgrade:
            self.__jolt_operations = [{"operation": "remove", "spec": {"kind": ""}},
                                      {"operation": "shift",
                                       "spec": {"data": {"*": "&1.ExtensionProperties.&"},
                                                "*": "&", target: "kind"}}]
        else:
            self.__jolt_operations = [{"operation": "remove", "spec": {"kind": ""}},
                                      {"operation": "shift", "spec": {"*": "&", target: "kind"}}]

    def to_json(self) -> dict:
        return self.__to_json()

    @property
    def source_kind(self) -> str:
        return self.__source_kind

    @property
    def target_kind(self) -> str:
        return self.__target_kind

    @property
    def jolt_operations(self) -> list:
        return self.__jolt_operations

    @property
    def expected_results(self) -> dict:
        return self.__expected_results


class UpgradeSpecCompare(object):
    def __init__(self, spec: dict, record: dict):
        self.__same = True
        self.__compare_spec_content(spec, record)

    def __compare_spec_content(self, spec, record):
        if not self.__same:
            return
        if isinstance(spec, dict):
            for key, value in spec.items():
                other_value = record.get(key)
                if other_value is not None:
                    self.__compare_spec_content(value, other_value)
                elif value:
                    self.__same = False
        elif isinstance(spec, list):
            for i, value in enumerate(spec):
                if isinstance(record, list) and i < len(record):
                    self.__compare_spec_content(value, record[i])
                else:
                    self.__same = False
        elif isinstance(spec, (str, int, float, bool)):
            self.__same = type(spec) is type(record) and spec == record

    @property
    def is_different(self):
        return not self.__same


class SchemaUpgradeConfiguration(object):
    TEMP_PATH_NAME = '_temp'
    TEMP_PATH = str(os.path.join(Constants.SCHEMA_UPGRADE_RESOURCES_FOLDER, TEMP_PATH_NAME))
    CONFIGURATION_FILE = str(os.path.join(Constants.SCHEMA_UPGRADE_RESOURCES_FOLDER, 'SchemaUpgradeConfiguration.json'))
    REF_USAGE_FILE = str(os.path.join(Constants.SCHEMA_UPGRADE_RESOURCES_FOLDER, 'ReferenceDataUsage.json'))
    __READ_ME_FILE = str(os.path.join(Constants.SCHEMA_UPGRADE_RESOURCES_FOLDER, Constants.README_MD))

    def __init__(self):
        self.__incrementer_func = Progress.increment_schema_upgrade
        self.__dependencies = EntityDependencies().ENTITY_DEPENDENCIES
        ReferenceValueUsage(self.REF_USAGE_FILE)
        self.__report_items = {}
        self.__preliminary_configuration = {}
        self.__version_configuration = {}
        self.__nof_configurations = 0
        self.__how_much_to_do()
        Progress.SCHEMA_UPGRADE_RANGE = 2 * self.__nof_configurations
        self.__create_configuration()
        self.__sort_configuration()

    @property
    def nof_configuration(self):
        return self.__nof_configurations

    @property
    def entity_versions_to_upgrade(self) -> list:
        return list(self.__preliminary_configuration.keys())

    def __how_much_to_do(self):
        n = 0
        for old_version, dep in self.__dependencies.items():
            if dep.get(EntityDependencies.ENTITY_GROUP) == Constants.ABSTRACT:
                continue  # ignore abstract group-type
            if Constants.SUPERSEDED_BY in dep:
                n += 1
        self.__nof_configurations = n

    def new_in_milestone(self, entity_version: str) -> bool:
        if kind := self.__dependencies.get(entity_version, {}).get(Constants.SYS_KIND):
            return not SchemaInfo.is_in_remote(kind)
        return False  # won't work anyway

    def __create_configuration(self):
        for old_version, dep in self.__dependencies.items():
            if dep.get(EntityDependencies.ENTITY_GROUP) == Constants.ABSTRACT:
                continue  # ignore abstract group-type
            if Constants.SUPERSEDED_BY in dep:
                next_version = dep.get(Constants.SUPERSEDED_BY)
                self.__append_version(next_version, old_version)
                self.__set_default_configuration(next_version, old_version)
                self.__incrementer_func()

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
        Utility.save_json(self.__version_configuration, self.CONFIGURATION_FILE, sort_keys=True)
        self.__save_report()

    def __set_default_configuration(self, target_version: str, source_version: str):
        source_kind = self.__entity_version_to_kind(source_version)
        target_kind = self.__entity_version_to_kind(target_version)
        if source_kind and target_kind:
            if group_type := self.__entity_version_to_group_type(target_version):
                if group_type == Constants.ABSTRACT:
                    return  # the including actual types will be versioned to include new fragment versions
                fn = target_version.split(Constants.SEPARATOR_UNESCAPED)[-1]
                path = str(os.path.join(Constants.SCHEMA_UPGRADE_RESOURCES_FOLDER, group_type,
                                    f'{fn}{Constants.JSON_EXTENSION}'))
                if configuration := JoltConfiguration(source_kind, target_kind).to_json():
                    self.__create_report_item(target_kind, path, configuration)
                    if os.path.exists(path):
                        return  # do not overwrite existing configuration, which may contain custom content
                    Utility.save_json(configuration, path)

    def __create_report_item(self, kind: str, configuration_path: str, new_configuration: dict):
        status = '_Default_'
        if os.path.exists(configuration_path):
            existing = Utility.load_json(configuration_path)
            if existing != new_configuration:
                status = '**Customized**'
        rel_path = pathlib.Path(Utility.get_relative_path(configuration_path,
                                                          Constants.SCHEMA_UPGRADE_RESOURCES_FOLDER)).as_posix()
        self.__report_items[kind] = '|'.join(['', f'[{kind}]({rel_path})', status, ''])

    def __save_report(self):
        cfg = os.path.basename(SchemaUpgradeConfiguration.CONFIGURATION_FILE)
        lines = ['# Schema Upgrade Configuration Resources', '',
                 '**Notes:**',
                 '1. This content is auto-generated by SchemaUpgradeConfiguration.py __save_report()',
                 f'2. Auto-generated example records are used to test the JOLT upgrade transformations and '
                 f'validate the result against the upgraded schema version. '
                 f'Some of these example records are sub-optimal and generate validation errors, '
                 f'which can be ignored/suppressed. '
                 f'The known validation errors to be suppressed are managed via the file '
                 f'[{Constants.SCHEMA_UPGRADE_KNOWN_ERRORS}](./{Constants.SCHEMA_UPGRADE_KNOWN_ERRORS})',
                 '',
                 f'List of [upgrade target `kind`s and their sources]({cfg}).',
                 'The table below is also organized by Target `kind`.'
                 'The source `kind` is identified inside the configuration, '
                 'followed by the JOLT upgrade configurations.', '',
                 f'There are {len(self.__report_items)} configurations defined.', '',
                 '| Target `kind` | Configuration State |',
                 '|---|---|', *sorted(self.__report_items.values(), key=str.casefold)]
        Utility.save_md(lines, self.__READ_ME_FILE)


class ReferenceValueUsage(object):
    __MODES = {'simple': '{{NAMESPACE}}:reference-data--DiscoverabilityBySearch:QuerySimple:',
               'nested': '{{NAMESPACE}}:reference-data--DiscoverabilityBySearch:QueryNested:',
               'flattened': '{{NAMESPACE}}:reference-data--DiscoverabilityBySearch:QueryFlattened:',
               'object': '{{NAMESPACE}}:reference-data--DiscoverabilityBySearch:None:'}
    PATH = 'Path'
    MODES = 'SearchModeIDs'
    MODE = 'SearchModeID'  # V1 single value, only in use in version 1 manifests

    def __init__(self, path: str):
        self.__dependencies = EntityDependencies().ENTITY_DEPENDENCIES
        reference_data_types = self.__find_reference_data_types()
        reference_data_types_usage = self.__scan_usage(reference_data_types)
        Utility.save_json(reference_data_types_usage, path, sort_keys=True)

    def __find_reference_data_types(self) -> list:
        result = []
        for entity_version, dep in self.__dependencies.items():
            if et := dep.get(EntityDependencies.ENTITY_NAME):
                if dep.get(EntityDependencies.ENTITY_GROUP, '') == Constants.REFERENCE_DATA_GROUP_TYPE and \
                        et not in result:
                    result.append(et)
        return result

    def __scan_usage(self, reference_data_types: list) -> dict:
        result = {}
        for reference_data_type in reference_data_types:
            all_references = {}
            result[reference_data_type] = self.__find_all_usages(reference_data_type, 'data', all_references)
        return result

    def __find_all_usages(self, reference_data_type: str, prefix: str, all_references: dict) -> dict:
        for entity_version, dep in self.__dependencies.items():
            if dep.get(EntityDependencies.ENTITY_GROUP, '') == Constants.ABSTRACT:
                continue  # we reach them wherever included by composition
            if Constants.is_generic_entity_type(dep.get(Constants.SYS_KIND, '')):
                continue  # no instances will be created for these
            self.__scan_dependencies('', reference_data_type, prefix, dep, all_references)
        return all_references

    def __scan_dependencies(self, kind: str, reference_data_type: str, prefix: str, dep: dict, all_references: dict):
        if relations := dep.get(EntityDependencies.RELATIONS):
            for relation in relations:
                if kind == '':
                    kind = dep.get(Constants.SYS_KIND)
                name = relation.get(Constants.NAME, '')
                typ = relation.get(Constants.TYPE)
                if typ == EntityDependencies.RELATION and \
                        relation.get(EntityDependencies.TARGET_GROUP, '') == Constants.REFERENCE_DATA_GROUP_TYPE and \
                        relation.get(EntityDependencies.TARGET_ENTITY, '') == reference_data_type and kind and name:
                    self.__augment_usages_v2(kind, name, prefix, all_references)
                elif typ == EntityDependencies.COMPOSITION:
                    n_prefix = self.__cumulative_name(prefix, name)
                    self.__recursive_find_composition_usage(kind, reference_data_type, n_prefix,
                                                            relation, all_references)

    def __augment_usages_v2(self, kind: str, name: str, prefix: str, all_references: dict):
        value = self.__cumulative_name(prefix, name)
        modes = []
        for mode in IndexerHintsReport.get_indexing_modes(kind, value):
            modes.append(self.__MODES.get(mode, [self.__MODES['object']]))
        usages = all_references.get(kind, [])
        found = False
        if not modes and value.endswith('[]'):
            modes.append(self.__MODES['simple'])  # this is a simple array reference-data references (string[])
        elif not modes:
            Logger.log_error_or_warning(f'Error: Could not find search kind for {value}, kind {kind}')
        for usage in usages:
            found = usage.get(self.PATH) == value and usage.get(self.MODES) == modes
            if found:
                break  # avoid duplicates
        if not found:
            usages.append({self.PATH: value, self.MODES: modes})
        all_references[kind] = usages

    @staticmethod
    def __cumulative_name(prefix: str, name: str) -> str:
        result = []
        for part in [prefix, name]:
            if part:
                for one in [Constants.ALL_OF, Constants.ONE_OF, Constants.ANY_OF]:
                    if one in part:
                        part = part.replace(one, '').replace('..', '.')
                        part = part[:-1] if part.endswith('.') else part
            if part:
                result.append(part)
        return '.'.join(result)

    def __recursive_find_composition_usage(self, kind: str, reference_data_type: str, prefix: str,
                                           relation: dict, all_references: dict):
        abstract_et = f'{Constants.ABSTRACT}{Constants.SEPARATOR_UNESCAPED}' \
                      f'{relation.get(EntityDependencies.TARGET_ENTITY, "")}'
        if other_def := self.__dependencies.get(abstract_et):
            name = other_def.get(Constants.NAME)
            n_prefix = prefix if (name in [Constants.ALL_OF, Constants.ONE_OF, Constants.ANY_OF] or name is None) \
                else f'{prefix}.{name}'
            self.__scan_dependencies(kind, reference_data_type, n_prefix, other_def, all_references)


class SchemaUpgradeReferenceCatalog(object):
    __UPGRADE_SPEC = 'SchemaUpgradeSpecification.1'
    __UPGRADE_SPEC_CHAIN = 'SchemaUpgradeChain.1'
    __SOURCE_KINDS = 'SourceKinds'
    __UPGRADE_SPEC_IDS = 'SchemaUpgradeSpecificationIDs'
    __UPGRADE_SPEC_KIND = (Constants.REFERENCE_DATA_GROUP_TYPE +
                           Constants.SEPARATOR_UNESCAPED +
                           __UPGRADE_SPEC.split('.')[0])
    __CONFIGURATION_FILE = str(os.path.join(Constants.SCHEMA_UPGRADE_RESOURCES_FOLDER, 'SchemaUpgradeConfiguration.json'))
    __REF_USAGE_FILE = str(os.path.join(Constants.SCHEMA_UPGRADE_RESOURCES_FOLDER, 'ReferenceDataUsage.json'))
    __KNOWN_ERRORS = str(os.path.join(Constants.SCHEMA_UPGRADE_RESOURCES_FOLDER, Constants.SCHEMA_UPGRADE_KNOWN_ERRORS))
    __IGNORE_JSONS = [__CONFIGURATION_FILE, __REF_USAGE_FILE, __KNOWN_ERRORS]

    def __init__(self):
        self.__write_the_wb = False
        self.__scanner = ReferenceValueRepoScanner(['Published', 'Authoring'])
        self.__reference_records = {}
        previous_codes = ReferenceValueProposalWorkbook.get_record_codes(self.__UPGRADE_SPEC)
        self.__wb = ReferenceValueProposalWorkbook(self.__UPGRADE_SPEC, overwrite=True)
        self.__process_upgrade_resources(previous_codes)
        self.__save_wb()
        self.__write_the_wb = False
        previous_codes = ReferenceValueProposalWorkbook.get_record_codes(self.__UPGRADE_SPEC_CHAIN)
        self.__wb = ReferenceValueProposalWorkbook(self.__UPGRADE_SPEC_CHAIN, overwrite=True)
        self.__process_upgrade_chain_resources(previous_codes)
        self.__save_wb()
        CreateReferenceValueUpgradeResources()

    def __process_upgrade_resources(self, previous_codes: list[str]):
        self.__reference_records = self.__get_manifest_file(self.__UPGRADE_SPEC)
        resource_files = Utility.find_files([], Constants.SCHEMA_UPGRADE_RESOURCES_FOLDER)
        for file in sorted(resource_files):
            if file in SchemaUpgradeReferenceCatalog.__IGNORE_JSONS \
                    or file.startswith(SchemaUpgradeConfiguration.TEMP_PATH):
                continue
            resource = JoltConfiguration.from_dict(Utility.load_json(file), file)
            if isinstance(resource, JoltConfiguration):
                self.__add_one_upgrade_resource(resource, previous_codes)

    def __add_one_upgrade_resource(self, resource: JoltConfiguration, previous_codes: list[str]):
        code = resource.target_kind
        name = resource.target_kind
        description = f'Schema upgrade instructions for Storage records from kind ' \
                      f'{resource.source_kind} to {resource.target_kind}'
        resource_as_dict = resource.to_json()
        self.__compare_to_manifest(self.__UPGRADE_SPEC, resource.target_kind, resource_as_dict)
        self.__wb.add_record(code, name, description, resource_as_dict)
        self.__write_the_wb = self.__write_the_wb or code not in previous_codes

    def __process_upgrade_chain_resources(self, previous_codes: list[str]):
        self.__reference_records = self.__get_manifest_file(self.__UPGRADE_SPEC_CHAIN)
        resource = Utility.load_json(SchemaUpgradeConfiguration.CONFIGURATION_FILE)
        result = {target_kind: {self.__SOURCE_KINDS: old_kinds, self.__UPGRADE_SPEC_IDS: []}
                  for target_kind, old_kinds in resource.items()}

        for target_kind, old_kinds in resource.items():
            upgrade_id = self.__relationship_to(target_kind)
            for kind in old_kinds:
                item = result.get(kind, {})
                spec_ids = item.get(self.__UPGRADE_SPEC_IDS, [])
                spec_ids.append(upgrade_id)
                item[self.__UPGRADE_SPEC_IDS] = spec_ids
                result[kind] = item
        for target_kind, spec in result.items():
            self.__add_one_upgrade_chain_resource(target_kind, spec, previous_codes)

    @staticmethod
    def __relationship_to(kind) -> str:
        return f'{Constants.MANIFEST_SRN_NAMESPACE}:' \
               f'{SchemaUpgradeReferenceCatalog.__UPGRADE_SPEC_KIND}:{kind}:'

    def __add_one_upgrade_chain_resource(self, target_kind: str, resource: dict, previous_codes: list[str]):
        description = f'Schema upgrade chain(s) for Storage records from and to kind {target_kind}. ' \
                      f'{self.__SOURCE_KINDS} specify the sourced, from which upgrades are possible ' \
                      f'(empty for initial versions). {self.__UPGRADE_SPEC_IDS} specify the upgrade ' \
                      f'record IDs, wo which upgrade specifications are available (empty for latest ' \
                      f'schema versions).'
        self.__compare_to_manifest(self.__UPGRADE_SPEC_CHAIN, target_kind, resource)
        self.__wb.add_record(target_kind, target_kind, description, resource)
        self.__write_the_wb = self.__write_the_wb or target_kind not in previous_codes

    def __get_manifest_file(self, entity_version) -> list:
        if path := self.__scanner.manifests.get(entity_version):
            manifest = Utility.load_json(path)
            return manifest.get(Constants.MANIFEST_REF_DATA)
        return []

    def __compare_to_manifest(self, reference_data_type: str, target_kind: str, resource_as_dict: dict):
        if self.__write_the_wb:
            return  # no need to spend the effort, need to write anyway
        et = f'{Constants.REFERENCE_DATA_GROUP_TYPE}{Constants.SEPARATOR_UNESCAPED}{reference_data_type.split(".")[0]}'
        rid = f'{Constants.MANIFEST_SRN_NAMESPACE}:{et}:{target_kind}'
        found = {}
        for record in self.__reference_records:
            if m_rid := record.get(Constants.SYS_ID):
                if m_rid == rid:
                    found = record.get(Constants.SYS_DATA, {})
                    break
        self.__write_the_wb = UpgradeSpecCompare(resource_as_dict, found).is_different

    def __save_wb(self):
        if self.__write_the_wb:
            self.__wb.save_wb()
            Logger.log_error_or_warning(f'\nAttention: Please run the ManifestGenerator after committing '
                                        f'{self.__wb.xls_path}.\n')
            ItemsRequiringUpdates.add_required_update(ItemsRequiringUpdates.REFERENCE_VALUE_WORKBOOKS,
                                                      self.__wb.xls_path)
        else:
            Logger.log_error_or_warning(f'\nNo manifest update required for {self.__wb.xls_path}.\n')


class CreateReferenceValueUpgradeResources(object):
    REPO_ROOT = str(os.path.join(Constants.SCHEMA_ROOT, Constants.REFERENCE_VALUES))
    ROOT = str(os.path.join(REPO_ROOT, Constants.REFERENCE_VALUES_RESOURCES, 'OSDU', 'SchemaAndValueUpgrade'))
    VERSION = '2'  # we only create resources for the latest major version - otherwise we run the risk to overwrite
    # the records (the record ids are the same).
    REFERENCE_VALUE_UPGRADE_LOOKUP_JSON = str(os.path.join(ROOT, f'ReferenceValueUpgradeLookUp.{VERSION}.json'))
    __CANDIDATES = ['Published', 'Authoring']  # prioritizing any published workbook
    __MIGRATE_TO_KIND = 'MigrateToKind'
    VALUE_UPGRADE_RESOURCES = 'ValueUpgradeResources'
    CONFIGURATIONS = 'Configurations'
    # Column Names
    NAME = 'Name'
    CODE = 'Code'
    DESCRIPTION = 'Description'
    LOOK_UP = 'LookUp'
    USING_KINDS = 'UsingKinds'
    IS_COMPLEX = 'IsComplexUpgrade'
    HAS_MAPPINGS = 'HasUpgradeMappings'
    UNPACK_JSON = 'UNPACK_JSON:'

    def __init__(self):
        warnings.filterwarnings('ignore', category=UserWarning, module='openpyxl')
        self.__usage = Utility.load_json(SchemaUpgradeConfiguration.REF_USAGE_FILE)
        self.__write_wb = False
        self.__write_js = False
        self.__header_row = -1
        self.__header_lut = {}
        self.__sheet = None
        self.__alignment = Alignment(wrap_text=True, vertical='top')
        self.__wb_name = f'ReferenceValueUpgradeLookUp.{self.VERSION}.xlsx'
        self.__json_path = str(os.path.join(self.ROOT, f'ReferenceValueUpgradeLookUp.{self.VERSION}.json'))
        self.__wb_path = self.__workbook_path(self.__wb_name)
        if os.path.isfile(self.__wb_path):
            self.__wb = openpyxl.load_workbook(filename=self.__wb_path, data_only=True)
            if self.__read_header():
                lookup = self.__populate_json()
                self.__populate_wb(lookup)
                self.__save_wb()

    def __read_header(self) -> bool:
        must_find = {'Name': False, 'Code': False, 'LookUp': False, 'UsingKinds': False}
        sheet = None
        for sheet in self.__wb.sheetnames:
            if sheet.startswith(self.__wb_name):
                break
        self.__sheet = self.__wb[sheet]
        for row in self.__wb[sheet]:
            for cell in row:
                column_name = str(cell.value)
                if column_name in must_find:
                    must_find[column_name] = True
                    self.__header_row = cell.row
            if self.__header_row != -1:
                all_there = True
                for value in must_find.values():
                    all_there = all_there and value
                if not all_there:
                    print('Having trouble finding the headers.')
                    return False
            for cell in row:
                self.__header_lut[cell.column] = str(cell.value)
                self.__header_lut[str(cell.value)] = cell.column
        return self.__header_row != -1

    @staticmethod
    def __workbook_path(wb_name: str) -> str:
        for attempt in CreateReferenceValueUpgradeResources.__CANDIDATES:
            path = os.path.join(CreateReferenceValueUpgradeResources.REPO_ROOT, attempt, wb_name)
            if os.path.exists(path):
                return path
        return ''

    def __populate_wb(self, data_blocks: dict):
        for kind, data in data_blocks.items():
            data = data_blocks.get(kind, {})
            self.__add_one_row(data)

    def __populate_json(self) -> dict:
        all_kinds = []
        done_kinds = []
        files = self.__find_configurations()
        data_blocks = {}
        for path in sorted(files, key=str.casefold):
            entity = os.path.splitext(os.path.basename(path))[0]  # strip .json
            look_up = Utility.load_json(path)
            is_complex, other_kinds = self.__is_complex_lookup(look_up)
            all_kinds.extend(other_kinds)
            usage = self.__usage.get(entity)
            if look_up and usage:
                done_kinds.append(entity)
                data = {}
                self.__add_one_json(entity, look_up, usage, is_complex, data)
                data_blocks[entity] = data
        for kind in sorted(all_kinds, key=str.casefold):
            if kind not in done_kinds:
                if usage := self.__usage.get(kind):
                    data = {}
                    self.__add_one_json(kind, None, usage, False, data)
                    data_blocks[kind] = data
        self.__write_js = Utility.save_json(data_blocks, self.__json_path, sort_keys=True)
        return data_blocks

    def __add_one_row(self, data: dict):
        entity = data.get(self.CODE, '')
        name = data.get(self.NAME, '')
        text = data.get(self.DESCRIPTION, '')
        is_complex = data.get(self.IS_COMPLEX, False)
        look_up = data.get(self.LOOK_UP, {})
        row = self.__header_row + 1
        self.__header_row = row
        sheet = self.__sheet
        previous_row = copy.deepcopy(sheet[row])
        col = self.__header_lut[self.NAME]
        cell = self.__sheet.cell(row, col, name)
        cell.alignment = self.__alignment
        col = self.__header_lut[self.CODE]
        cell = self.__sheet.cell(row, col, entity)
        cell.alignment = self.__alignment
        col = self.__header_lut[self.DESCRIPTION]
        cell = self.__sheet.cell(row, col, text)
        cell.alignment = self.__alignment
        self.__sheet.column_dimensions[cell.column_letter].width = 25.0
        col = self.__header_lut[self.IS_COMPLEX]
        cell = self.__sheet.cell(row, col, is_complex)
        cell.alignment = self.__alignment
        self.__add_json_pack_lookup_label(entity, self.USING_KINDS, row)
        if look_up:
            self.__add_json_pack_lookup_label(entity, self.LOOK_UP, row)
        self.__write_wb = self.__write_wb or self.__rows_are_different(self.__sheet[row], previous_row)

    def __add_one_json(self, entity: str, look_up: Union[dict, None], usage: dict, is_complex: bool, data: dict):
        print(f'Working on configuration for {entity}')
        data[self.NAME] = entity
        data[self.CODE] = entity
        data[self.DESCRIPTION] = f'Reference value upgrade look-up table and usage references for {entity}.'
        data[self.IS_COMPLEX] = is_complex
        data[self.USING_KINDS] = usage
        if look_up:
            data[self.LOOK_UP] = look_up

    def __add_json_pack_lookup_label(self, entity_key: str, key: str, row: int):
        col = self.__header_lut[key]
        label = Utility.json_pack_lookup_label(self.__json_path,
                                               entity_key=entity_key,
                                               key=key)
        cell = self.__sheet.cell(row, col, label)
        cell.alignment = self.__alignment
        self.__sheet.column_dimensions[cell.column_letter].width = 50.0

    @staticmethod
    def __rows_are_different(current_row: tuple, previous_row: tuple) -> bool:
        same = True
        for i, current_cell in enumerate(current_row):
            previous_cell = previous_row[i]
            if current_cell.value is not None and previous_cell.value is not None:
                same = CreateReferenceValueUpgradeResources.__compare_cell_values(str(current_cell.value),
                                                                                  str(previous_cell.value))
            elif current_cell.value is not None or previous_cell.value is not None:
                same = False
            if not same:
                break
        return not same

    @staticmethod
    def __compare_cell_values(current: str, previous: str) -> bool:
        if current.startswith(Constants.UNPACK_LOOK_UP_JSON) and previous.startswith(Constants.UNPACK_LOOK_UP_JSON):
            # standardise on Unix/GitLab relative file paths with / instead of \\ for Windows
            current_path = current.replace('\\', '/')
            previous_path = previous.replace('\\', '/')
            return current_path == previous_path
        return current == previous

    def __find_configurations(self) -> list[str]:
        return Utility.find_files([self.VALUE_UPGRADE_RESOURCES, self.CONFIGURATIONS], self.ROOT)

    def __save_wb(self):
        if (self.__write_wb or self.__write_js) and self.__wb is not None:
            try:
                self.__wb.save(self.__wb_path)
                Logger.log_error_or_warning(f'Updated {self.__wb_path}\n'
                                            f'Please run "Reference Values" manifest regeneration.')
                ItemsRequiringUpdates.add_required_update(ItemsRequiringUpdates.REFERENCE_VALUE_WORKBOOKS,
                                                          self.__wb_path)
            except PermissionError:
                Logger.log_error_or_warning(f'Error: no permission to write {self.__wb_path} - file opened in Excel?')
        else:
            Logger.log_error_or_warning(f'No update to {self.__wb_path} required.')

    @staticmethod
    def __is_complex_lookup(look_up: dict) -> [bool, list[str]]:
        other_kinds = []
        is_complex = False
        for lut in look_up.values():
            is_complex = CreateReferenceValueUpgradeResources.__MIGRATE_TO_KIND in lut
            if ok := lut.get(CreateReferenceValueUpgradeResources.__MIGRATE_TO_KIND):
                is_complex = True
                other_kind = ok.split(':')[2].split('--')[-1]
                if other_kind not in other_kinds:
                    other_kinds.append(other_kind)
        return is_complex, other_kinds
