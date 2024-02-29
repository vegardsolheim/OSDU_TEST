import os
import re
import copy
import json
import uuid
import pathlib
import datetime
import argparse
import functools
from typing import Union, Any

from Scripts.Constants import Constants
from Scripts.Logger import Logger
from Scripts.EntityInfo import EntityInfo
from Scripts.Utility import Utility
from Scripts.ChangeReport import ChangeReport
from Scripts.ExcelProposalParser import ExcelProposalParser
from Scripts.OsduSpellChecker import OsduSpellChecker
from Scripts.EntityDependencies import EntityDependencies
from Scripts.DerivedPropertiesAndRelationships import DerivedPropertiesAndRelationships
from Scripts.VirtualProperties import VirtualProperties
from Scripts.SemanticVersionComparison import SemanticVersionComparison
from Scripts.Progress import Progress
from Scripts.ItemsRequiringUpdates import ItemsRequiringUpdates
from Scripts.SchemaInfo import SchemaInfo
from Scripts.TypeCatalog import TypeCatalog


class OsduSchemaComposer(object):
    """Scan proposals, transform them to Authoring schemas then compose them to Generated,
    complete OSDU compliant production schema."""
    KIND_FMT = '{}:{}:{}:{}.{}.{}'

    @staticmethod
    def arguments():
        parser = argparse.ArgumentParser(
            description="Compose complete OSDU compliant production schema(s).")
        parser.add_argument('-app', action='store_true',
                            help='Run the OsduComposer via a User Interface.',
                            default=False)
        parser.add_argument('-crs_manifest', action='store_true',
                            help='Merge and order the EpsgManifestGenerator output into the CRS_CT.json manifest.',
                            default=False)
        parser.add_argument('-e', type=str,
                            help='The entity name to compose (must match a file name with the same name); '
                                 'no argument: generate all schemas',
                            default=None)
        parser.add_argument('-speculative', action='store_true',
                            help='Create speculative schema definitions from proposals, independent of review status.',
                            default=False)
        parser.add_argument('-force', action='store_true',
                            help='Force the re-parsing of all proposal workbooks, independent of timestamps.',
                            default=False)
        parser.add_argument('-orphans', action='store_true',
                            help='Report types, which are not referenced by others (potential orphans).',
                            default=False)
        return parser.parse_args()

    def __init__(self, arguments=None):
        if arguments is None:
            arguments = self.arguments()
        self.__force = arguments.force
        ItemsRequiringUpdates.clear_required_update_category(ItemsRequiringUpdates.SCHEMA_SPELLING)
        self.recursion_level = 0
        self.__current_ref_type = None
        self.current_authoring_path = ''
        self.current_schema_source = ''
        # create schema properties independent of review state?
        Constants.PROPOSAL_SPECULATIVE_PROPERTY_CREATION = arguments.speculative
        self.spell = OsduSpellChecker()
        all_files = Utility.find_files(Constants.AUTHORING_FOLDER, Constants.SCHEMA_ROOT)
        self.__nof_schemas = len(all_files)
        Progress.SCHEMAS_RANGE = 3 * self.__nof_schemas if arguments.speculative else 4 * self.__nof_schemas
        ExcelProposalParser(self.spell, arguments.force)
        self.entity_dependencies = {}
        self.example_matches = self.__get_fixed_example_matches()
        self.license_text = 'Error: License text not loaded'
        # load template and abstract resources
        self.side_car_targets = None
        self.side_car_type = ''
        self.side_car_gty = ''
        self.schema = {}
        self.type_repo = {}
        self.type_manifests = []
        self.depend_on_all_reference_data = []
        self.template_schema = Utility.load_json(Utility.get_template_path(Constants.TEMPLATE, True))
        self.resources = Utility.load_json(Utility.get_authoring_path(Constants.RESOURCES, True))
        self.__set_license_text()
        self.__create_authoring_manifest_records()
        self.do_one = arguments.e is not None
        if self.do_one:
            all_files = [
                Utility.get_authoring_path(item) for item in arguments.e.split(',')
            ]
        else:
            all_files = Utility.find_files(Constants.AUTHORING_FOLDER, Constants.SCHEMA_ROOT)
        self.__add_super_classes()
        Logger.stage_info_push('Generated JSON')
        for path in all_files:
            self.__set_current_paths(path)
            self.inherited_from = []
            self.raw_schema = Utility.load_json(path)
            self.__augment_raw_schema(path)
            self.schema = copy.deepcopy(self.template_schema)
            self.entity_info = self.__get_entity_info(self.raw_schema, path)
            target = Utility.get_target_path(path, Constants.GENERATED_FOLDER[0])
            print(f'Processing {Utility.get_relative_path(target)}')
            kind = Constants.path_to_kind(target)
            skip = SchemaInfo.is_in_remote(kind) and not self.__force  # force means not skipping
            if not self.entity_info.is_ok():
                Logger.error_abort(f'Essential properties are missing in the schema: {path}')
            if skip:
                status = 'Skipped   '
                self.__register_type(target)
            else:
                if self.__chase_dependencies():
                    Logger.stage_info_push(self.entity_info.entity_version())
                    if self.__must_treat_as_abstract():
                        self.__customize_abstract()
                    else:
                        self.__customize()
                        self.__add_resources()
                        self.__merge_data()
                    self.__validate_property_names()
                    self.__test_patterns()
                    self.__test_uom_hints()
                    self.__test_derived_properties()
                    self.__check_spelling()
                    self.__decorate_relationships(self.schema)
                    self.__set_virtual_properties_default(self.schema)
                    os.makedirs(os.path.dirname(target), exist_ok=True)
                    inherited = self.schema.get(Constants.X_INHERITING_FROM, [])
                    inherited.extend(self.inherited_from)
                    self.schema[Constants.X_INHERITING_FROM] = inherited
                    status = 'Generated '
                    if Utility.save_json(self.schema, target):
                        ItemsRequiringUpdates.schema_changed(target)
                    dep_entry = self.entity_dependencies.get(self.entity_info.entity_version(), {})
                    register = len(dep_entry) > 0
                    sc = self.schema.get(Constants.X_SIDE_CAR)
                    if sc is not None:
                        dep_entry[Constants.X_SIDE_CAR] = sc
                    dep_entry[Constants.SYS_KIND] = self.schema[Constants.X_SCHEMA_SOURCE]
                    if register:
                        self.__register_type(target)
                    Progress.increment_schemas()
                    Logger.stage_info_pop()
                else:
                    status = 'Failed:   '
                    Logger.log_error_or_warning(f'{status} {Utility.get_relative_path(target)}')
            print(f'{status} {Utility.get_relative_path(target)}')
        Logger.stage_info_pop()
        self.__save_dependencies()
        self.__check_and_record_reference_value_dependencies()
        self.__save_type_repo()
        if arguments.orphans:
            self.__check_for_orphans()
        ChangeReport(self.entity_dependencies, self.__force)
        if not arguments.speculative:
            EntityDependencies.report_non_approved_schemas(Progress.increment_schemas)
        Logger.report()
        self.spell.export()
        for file_path in ItemsRequiringUpdates.get_required_updates(ItemsRequiringUpdates.SCHEMA_SPELLING):
            #  redo this workbook/authoring JSON
            ItemsRequiringUpdates.add_required_update(ItemsRequiringUpdates.SCHEMAS, file_path)

    def __set_current_paths(self, path: str):
        self.current_authoring_path = path
        base_name = os.path.splitext(os.path.basename(path))[0]
        group_type = os.path.basename(os.path.dirname(path))
        xls_path = os.path.join(Constants.SCHEMA_ROOT, *Constants.PROPOSALS_FOLDER, group_type,
                                f'{base_name}{Constants.EXCEL_EXTENSION}')
        self.current_schema_source = xls_path if os.path.isfile(xls_path) else self.current_authoring_path

    def __must_treat_as_abstract(self) -> bool:
        if self.entity_info.group_type in Constants.NO_SYSTEM_PROPERTIES_GROUP_TYPES:
            return True
        generic = self.__make_generic_name(self.entity_info.group_type)
        return generic == self.entity_info.entity_type

    def __customize_abstract(self):
        self.schema = {Constants.LICENSE_KEY: self.license_text}
        for k, v in self.raw_schema.items():  # leave it untouched
            self.schema[k] = v
            if k == Constants.D_SCHEMA:
                self.schema[Constants.X_SCHEMA_SOURCE] = self.entity_info.kind()

    def __set_license_text(self):
        license_txt = Utility.get_template_path(Constants.LICENSE_TEXT, True, ignore_extension=True)
        with open(license_txt, "r", encoding=Constants.UTF8) as text_file:
            license_text = text_file.readlines()
        year = str(datetime.date.today().year)
        self.license_text = license_text[0].replace('YYYY', year)
        self.template_schema[Constants.LICENSE_KEY] = self.license_text

    def __register_type(self, target):
        if self.entity_info.group_type != Constants.ABSTRACT:
            # create type records for both the name and the name.major version
            keys = [self.entity_info.entity_type, self.entity_info.entity_type_major()]
            for entity in keys:
                ref_target = self.type_repo.get(entity, target)
                if target != ref_target:
                    ein = EntityInfo.from_path(target)
                    eir = EntityInfo.from_path(ref_target)
                    if ein > eir:
                        self.type_repo[entity] = target
                elif entity not in self.type_repo:
                    self.type_repo[entity] = target

    def __save_type_repo(self):
        if self.do_one:
            return  # incomplete, don't
        Logger.stage_info_push('Create Type manifest')
        grp_type_constant = 'GroupType'
        type_version = pathlib.Path(self.type_repo.get('Type', '')).as_posix().split('/')[-1].replace(
            Constants.JSON_EXTENSION, '')
        record_kind = f"{Constants.DEFAULT_KIND_AUTHORITY}:{Constants.WKS}:type.{type_version.replace('.', ':', 1)}"

        print(f'\nGenerating {Constants.TYPE_MANIFESTS.format(type_version)}')
        if len(type_version) == 0:
            Logger.error_abort('Error: no Type schema found.')
        for entity, path in self.type_repo.items():
            if Constants.skip_this(entity):
                continue
            schema = Utility.load_json(path)
            schema_kind = schema.get(Constants.X_SCHEMA_SOURCE)
            if schema_kind is None:
                Logger.log_error_or_warning(f'Error: unexpected file name {path}')
                continue
            description = schema.get(Constants.DESCRIPTION, 'No description provided.')
            schema_id = schema.get(Constants.D_ID, 'Not specified')
            schema_version = schema.get(Constants.D_SCHEMA, 'http://json-schema.org/draft-07/schema#')
            governance_model = Constants.get_governance_model(schema)
            governance_authorities = Constants.get_governance_authorities(schema)
            group_type = str(OsduSchemaComposer.__get_group_from_entity(path))
            data_record = {
                'Name': entity,
                'Description': description,
                'Schema': schema_version,
                'SchemaID': schema_id,
                'SchemaKind': schema_kind,
                'GroupType': group_type,
                'IsReferenceValueType': Constants.is_schema_a_reference_data_type(schema),
                'GovernanceAuthorities': governance_authorities
            }
            self.__customize_type_record(schema, data_record, governance_model, governance_authorities)
            manifest = self.__make_manifest(data_record, record_kind)
            self.type_manifests.append(manifest)
        path = os.path.join(Constants.REFERENCE_VALUES_REPO, *Constants.MANIFESTS_FOLDER, Constants.TYPE_GROUP_TYPE,
                            Constants.TYPE_MANIFESTS.format(type_version))
        # provide a decent sorting in the array by group-type and name
        self.type_manifests = sorted(self.type_manifests,
                                     key=lambda x: x[Constants.SYS_DATA][grp_type_constant] + x[Constants.SYS_DATA][
                                         'Name'])
        manifest = {Constants.SYS_KIND: 'osdu:wks:Manifest:1.0.0', Constants.MANIFEST_REF_DATA: self.type_manifests}
        if Utility.save_json(manifest, path):
            TypeCatalog.reset()  # make sure it is re-loaded
        print(f'Generated {path}')
        Logger.stage_info_pop()

    def __customize_type_record(self, schema: dict, data_record: dict,
                                governance_model: str, governance_authorities: list):
        natural_keys_dict = {}
        natural_keys = []
        self.__extract_natural_keys(schema, natural_keys_dict)
        if natural_keys_dict:
            natural_keys.extend(natural_keys_dict[key] for key in sorted(natural_keys_dict.keys()))

        self.__customize_governance_authorities(governance_authorities)
        if natural_keys:
            data_record['NaturalKeys'] = natural_keys
        if governance_model != '' and (
                Constants.is_schema_a_reference_data_type(schema)
                or governance_model != 'LOCAL'):
            data_record['GovernanceModel'] = governance_model

    @staticmethod
    def __kind_from_entity_file_name(entity: str, path: str):
        fnp = path.split(os.sep)[-1].split('.')
        if len(fnp) < 5:
            return None, None
        entity_type_parts = []
        folder = OsduSchemaComposer.__get_group_from_entity(path)
        if folder not in Constants.NO_SYSTEM_PROPERTIES_GROUP_TYPES:
            entity_type_parts.append(folder)
            group_type = folder
        else:
            group_type = 'None'
        entity_type_parts.append(entity)
        entity_type = Constants.SEPARATOR_UNESCAPED.join(entity_type_parts)
        schema_kind = OsduSchemaComposer.KIND_FMT.format(Constants.DEFAULT_KIND_AUTHORITY, Constants.WKS,
                                                         entity_type, fnp[-4], fnp[-3], fnp[-2])
        return group_type, schema_kind

    @staticmethod
    def __customize_governance_authorities(governance_authorities):
        for i, aut in enumerate(governance_authorities):
            governance_authorities[i] = aut.replace(Constants.DEFAULT_SRN_NAMESPACE,
                                                    Constants.MANIFEST_SRN_NAMESPACE).replace(
                Constants.SRN_NAMESPACE_PREFIX, Constants.MANIFEST_SRN_NAMESPACE)

    def __extract_natural_keys(self, schema: Union[dict, list, str], natural_keys: dict, nested_path=None):
        if nested_path is None:
            nested_path = []
        if isinstance(schema, dict):
            self.__iterate_dict_and_extract(natural_keys, nested_path, schema)
        elif isinstance(schema, list):
            for item in schema:
                self.__extract_natural_keys(item, natural_keys, nested_path)

    def __iterate_dict_and_extract(self, natural_keys: dict, nested_path: list, schema: dict):
        if Constants.X_NATURAL_KEY in schema:
            priority = schema[Constants.X_NATURAL_KEY]
            natural_keys[priority] = '.'.join(nested_path)
        else:
            for key, value in schema.items():
                if key == '$ref':
                    self.__load_schema_and_iterate(natural_keys, nested_path, value)
                else:
                    self.__iterate_to_extract(key, natural_keys, nested_path, value)

    def __iterate_to_extract(self, key: str, natural_keys: dict, nested_path: list, schema: Union[dict, list, str]):
        real_key = key not in ['properties', 'allOf', 'oneOf']
        if real_key:
            nested_path.append(key)
        self.__extract_natural_keys(schema, natural_keys, nested_path)
        if real_key:
            nested_path.pop()

    def __load_schema_and_iterate(self, natural_keys: dict, nested_path: list, schema_id: str):
        if schema_id.startswith(Constants.HASH_DEFINITIONS):
            fragment = schema_id.split('/')[-1]
            n_schema = self.schema.get('definitions', {}).get(fragment, {})
        else:
            path = Utility.find_file(schema_id.split('/')[-1], Constants.GENERATED_FOLDER,
                                     root=Constants.SCHEMA_ROOT)
            if path is not None:
                n_schema = Utility.load_json(path)
            else:
                Logger.log_error_or_warning(f'Error: could not resolve schema reference {schema_id}')

                return
        self.__extract_natural_keys(n_schema, natural_keys, nested_path)

    @staticmethod
    def __make_manifest(record, record_kind):
        type_id = f"{Constants.MANIFEST_SRN_NAMESPACE}:type{Constants.SEPARATOR_UNESCAPED}Type:{record['Name']}"

        return {
            Constants.SYS_ID: type_id,
            Constants.SYS_KIND: record_kind,
            Constants.SYS_ACL: {
                'owners': [Constants.DATA_OWNERS_GROUP],
                'viewers': [Constants.DATA_VIEWERS_GROUP],
            },
            Constants.SYS_LEGAL: {
                'legaltags': Constants.LEGAL_TAGS,
                'otherRelevantDataCountries': Constants.OTHER_RELEVANT_COUNTRIES,
            },
            Constants.SYS_DATA: record,
        }

    def __save_dependencies(self):
        path = EntityDependencies.ENTITY_DEPENDENCIES_PATH
        if not self.__force and os.path.exists(path):  # file exists, merge
            dependencies = self.entity_dependencies  # park
            self.entity_dependencies = Utility.load_json(path)  # load all
            for key, value in dependencies.items():
                self.entity_dependencies[key] = value  # merge freshly processed
        self.__mark_superseded_types()
        EntityDependencies.save_dependencies(self.entity_dependencies)

    def __mark_superseded_types(self):
        names = {}
        for entity in self.entity_dependencies.keys():
            name = Constants.entity_name_from_entity_version(entity)
            item = names.get(name, [])
            item.append(entity)
            names[name] = item
        for name, entities in names.items():
            if len(entities) <= 1:
                names[name] = []
            else:
                incremental_versions = sorted(entities,
                                              key=functools.cmp_to_key(SemanticVersionComparison.compare))
                incremental_versions = list(reversed(incremental_versions))
                names[name] = incremental_versions
        # Next, the group-type migrations
        self.__group_type_migrations(names)
        for entity, item in self.entity_dependencies.items():
            name = Constants.entity_name_from_entity_version(entity)
            if versions := names.get(name, []):
                superseded = EntityDependencies.kind_by_entity_key(versions[0])
                if superseded and superseded != item.get(Constants.SYS_KIND, ''):
                    item[Constants.SUPERSEDED_BY_LATEST] = versions[0]
                    if idx := versions.index(entity) if entity in versions else None:
                        item[Constants.SUPERSEDED_BY] = versions[max(idx - 1, 0)]

    def __group_type_migrations(self, names):
        for entity, dep in self.entity_dependencies.items():
            if superseding := dep.get(Constants.SUPERSEDING):
                old_name = superseding.split(':')[2].split(Constants.SEPARATOR_UNESCAPED)[-1]
                items = names.get(old_name)
                new_name = dep.get(Constants.SYS_KIND)
                if items and new_name:
                    entity_version = '.'.join(new_name.split(':')[2:])
                    if entity_version not in items:
                        items.insert(0, entity_version)  # happens with group-type migration
                    names[old_name] = items
                else:
                    Logger.log_error_or_warning(f'Error superseding {old_name} with {new_name}')

    @staticmethod
    def __get_group_from_entity(entity: str):
        if os.path.isfile(entity):
            return os.path.basename(os.path.dirname(entity))
        elif not entity.endswith(Constants.JSON_EXTENSION):
            entity = Utility.make_json_extension(entity)
        path = Utility.find_file(entity, Constants.AUTHORING_FOLDER, Constants.SCHEMA_ROOT)
        return os.path.basename(os.path.dirname(path)) if path is not None else None

    def __add_super_classes(self):
        for value in Constants.ABSTRACTIONS.values():
            key = Constants.WILDCARD + value + Constants.WILDCARD
            self.entity_dependencies[key] = {EntityDependencies.ED_DEPENDENCIES: [],
                                             'inherited_from': [],
                                             EntityDependencies.RELATIONS: [],
                                             'entity_name': value,
                                             'group': Constants.ABSTRACT}

    def __chase_dependencies(self) -> bool:
        if Constants.skip_this(self.entity_info.entity_version()) or \
                self.entity_info.entity_type.startswith(Constants.PROPOSAL_TEMPLATE.split('.')[0]):
            return True
        my_dependencies = []
        my_relations = []
        self.__extract_side_car_info()
        self.__process(self.raw_schema, my_dependencies, my_relations, self.entity_info.entity_type)
        deprecated = self.raw_schema.get(Constants.DESCRIPTION, '').startswith(Constants.DEPRECATED)
        superseding = self.raw_schema.get(Constants.X_OSDU_SUPERSEDING_KIND)
        self.entity_dependencies[self.entity_info.entity_version()] = {EntityDependencies.ED_DEPENDENCIES: my_dependencies,
                                                                       'inherited_from': self.inherited_from,
                                                                       EntityDependencies.RELATIONS: my_relations,
                                                                       'entity_name': self.entity_info.entity_type,
                                                                       'group': self.entity_info.group_type}
        if deprecated:
            self.entity_dependencies[self.entity_info.entity_version()][Constants.DEPRECATED] = True
        if superseding:
            self.entity_dependencies[self.entity_info.entity_version()][Constants.SUPERSEDING] = superseding
        for dep in my_dependencies:
            path = Utility.get_authoring_path(dep)
            if not os.path.isfile(path):
                Logger.log_error_or_warning(f'Error: referencing a non existing schema fragment: {dep}')
                return False
        return True

    def __extract_side_car_info(self):
        self.side_car_gty = ''
        self.side_car_type = ''
        self.side_car_targets = None
        sc = self.raw_schema.get(Constants.X_SIDE_CAR)
        if isinstance(sc, list):
            self.side_car_targets = sc
            for sci in self.side_car_targets:
                if Constants.GROUP_TYPE_LABEL not in sci:
                    sci[Constants.GROUP_TYPE_LABEL] = Constants.ANY_GROUP
                if Constants.ENTITY_TYPE_LABEL not in sci:
                    sci[Constants.ENTITY_TYPE_LABEL] = Constants.ANY_OBJECT
        elif isinstance(sc, str) and sc.count(':') >= 3:
            side_car_type = sc.split(':')[2].split(Constants.SEPARATOR_UNESCAPED)[-1]
            side_car_gty = sc.split(':')[2].split(Constants.SEPARATOR_UNESCAPED)[0]
            element = {Constants.GROUP_TYPE_LABEL: side_car_gty}
            if side_car_type != Constants.ANY_OBJECT:
                element[Constants.ENTITY_TYPE_LABEL] = side_car_type
            self.side_car_targets = [element]

    def __process(self, raw, my_dependencies, my_relations, root='root', array=False, is_deprecated=False):
        cardinality = '1'
        if array:
            cardinality = Constants.CARDINALITY_MANY
            if isinstance(raw, dict) and raw.get(Constants.TYPE, '') == Constants.ARRAY:
                root += '[]'
        if isinstance(raw, dict):
            if Constants.D_REF in raw:
                self.__process_d_ref(cardinality, my_dependencies, my_relations, raw, root, is_deprecated)
            elif self.__is_relationship_pattern(raw) and root != Constants.SYS_ID:
                # This reports relationships without ID or IDs
                # if not (root.endswith('ID') or root.endswith('IDs')):
                #     Logger.log_error_or_warning(
                #         'Warning: Non OSDU standard, property should end with ID: {}'.format(root))
                self.__process_pattern(cardinality, my_relations, raw, root)
            else:
                self.__process_items_and_properties(array, my_dependencies, my_relations, raw, root, is_deprecated)
        elif isinstance(raw, list):
            for item in raw:
                self.__process(item, my_dependencies, my_relations, root, array=array and root == 'oneOf',
                               is_deprecated=is_deprecated)

    @staticmethod
    def __is_relationship_pattern(raw):
        is_relationship = False
        if isinstance(raw, dict):
            pattern = raw.get(Constants.PATTERN, 'None')
            if pattern != Constants.ANY_KIND_PATTERN and pattern.startswith(Constants.SRN_NAMESPACE_PREFIX_P):
                is_relationship = True
        return is_relationship

    def __process_items_and_properties(self, array, my_dependencies, my_relations, raw, root, is_deprecated=False):
        is_deprecated = is_deprecated or raw.get(Constants.DESCRIPTION, '').startswith(Constants.DEPRECATED)
        for key, value in raw.items():
            if array and key in [Constants.ITEMS,
                                 Constants.PROPERTIES]:  # not interested in sub-structure (JSON schema artefact)
                k = root
            elif array and key == 'oneOf' or not array:
                k = key
            else:
                k = f'{root}.{key}'
            self.__process(value, my_dependencies, my_relations, k,
                           array or self.__is_array(value) or key == Constants.ITEMS, is_deprecated)

    def __process_pattern(self, cardinality, my_relations, raw, root):
        typ = raw.get(Constants.TYPE)
        if typ is None or typ != Constants.STRING:
            Logger.log_error_or_warning(f'Error: missing or non-string type for entity {self.entity_info.entity_type}'
                                        f', relation property {root}.')
        groups, entities = Constants.unpack_pattern(raw[Constants.PATTERN])
        if len(groups) == 0 and len(entities) == 0 and \
                raw[Constants.PATTERN] not in [Constants.ANY_KIND_PATTERN,
                                               Constants.ANY_REFERENCE_DATA_KIND,
                                               Constants.ANY_KIND_PATTERN_OPT_SEMVER,
                                               Constants.ANY_KIND_PATTERN_MAJ_SEMVER]:
            Logger.log_error_or_warning(
                f'Error: relationship pattern for {root} does not resolve: {raw[Constants.PATTERN]}')

        for i in range(len(entities)):
            entity = entities[i]
            group = groups[i]
            path_check = Utility.get_authoring_path(entity, False)
            if path_check is None and (entity != Constants.ANY_OBJECT and Constants.ANY_PATTERN not in entity and
                                       Constants.ANY_ENTITY_PATTERN not in entity):
                Logger.log_error_or_warning(
                    f'Error on entity {self.entity_info.entity_type}, '
                    f'property {root}: target entity {entity} is not defined as schema.')
                #  register as spelling, then the schema gets marked for re-do (otherwise it is set to done)
                ItemsRequiringUpdates.add_required_update(ItemsRequiringUpdates.SCHEMAS, self.current_schema_source)
            r = {'name': root, EntityDependencies.TARGET_GROUP: group, EntityDependencies.TARGET_ENTITY: entity,
                 Constants.TYPE: EntityDependencies.RELATION,
                 'cardinality': cardinality}
            self.__set_side_car_relation_flag(entity, group, r)
            my_relations.append(r)

    def __set_side_car_relation_flag(self, entity: str, group_type: str, r: dict):
        if isinstance(self.side_car_targets, list):
            for sc in self.side_car_targets:
                if sc.get(Constants.GROUP_TYPE_LABEL, '') == group_type and \
                        sc.get(Constants.ENTITY_TYPE_LABEL, '') == entity:
                    r[Constants.X_SIDE_CAR] = True

    def __process_d_ref(self, cardinality, my_dependencies, my_relations, raw, root, is_deprecated=False):
        value = raw[Constants.D_REF]
        if not value.startswith('#/definitions/'):  # ignore internal references
            parts = value.split('/')
            entity = parts[-1].replace(Constants.JSON_EXTENSION, '')
            group = self.__get_group_from_entity(parts[-1])
            if group is not None:
                if entity not in my_dependencies:
                    my_dependencies.append(entity)
                    self.__update_inherited_from(entity)
                name = root
                relation = {'name': name, EntityDependencies.TARGET_GROUP: group,
                            EntityDependencies.TARGET_ENTITY: entity, Constants.TYPE: EntityDependencies.COMPOSITION,
                            'cardinality': cardinality}
                if is_deprecated:
                    relation['isDeprecated'] = True
                my_relations.append(relation)
            else:
                Logger.error_abort(f'Error: incorrect schema inclusion reference format: {value}.')

    def __update_inherited_from(self, entity: str):
        et = entity.split('.')[0]
        version = entity.replace(f'{et}.', '')
        inherited = Constants.ABSTRACTIONS.get(et)
        if inherited and inherited not in self.inherited_from:
            kind = f'{Constants.DEFAULT_KIND_AUTHORITY}:{Constants.WKS}:{et}:{version}'
            self.inherited_from.append({'name': inherited, 'kind': kind})

    @staticmethod
    def __is_array(value):
        if isinstance(value, dict):
            return Constants.TYPE in value and value[Constants.TYPE] == Constants.ARRAY
        return False

    def __customize(self):
        self.schema[Constants.X_SCHEMA_SOURCE] = self.entity_info.kind()
        schema_as_string = json.dumps(self.schema)
        schema_as_string = schema_as_string.replace('$$group-type-folder$$', self.entity_info.group_type_folder)
        schema_as_string = schema_as_string.replace('$$EntityType$$', self.entity_info.entity_type)
        schema_as_string = schema_as_string.replace('$$version$$', str(self.entity_info.version()))
        self.schema = json.loads(schema_as_string)
        self.schema[Constants.DESCRIPTION] = self.entity_info.description
        if self.raw_schema and Constants.OSDU_REVIEW_STATUS in self.raw_schema:
            self.schema[Constants.OSDU_REVIEW_STATUS] = self.raw_schema[Constants.OSDU_REVIEW_STATUS]

    def __add_resources(self):
        data = self.schema[Constants.PROPERTIES].get(Constants.SYS_DATA)
        if data is None:
            data = Constants.DUMMY_DATA_BLOCK
        else:
            self.schema[Constants.PROPERTIES].pop(Constants.SYS_DATA)

        for key, resource in self.resources[Constants.PROPERTIES].items():
            self.schema[Constants.PROPERTIES][key] = resource
        # take care of the required properties
        for required_item in self.resources[Constants.REQUIRED]:
            if required_item not in self.schema[Constants.REQUIRED]:
                self.schema[Constants.REQUIRED].append(required_item)
        # adjust group type and fix it
        self.schema[Constants.PROPERTIES][Constants.SYS_ID][Constants.PATTERN] = self.__set_id_pattern()
        self.schema[Constants.PROPERTIES][Constants.SYS_ID][Constants.EXAMPLE] = self.__set_id_example()
        self.schema[Constants.PROPERTIES][Constants.SYS_KIND][Constants.EXAMPLE] = self.entity_info.kind()
        self.schema[Constants.PROPERTIES][Constants.SYS_DATA] = data

    def __merge_data(self):
        try:
            self.schema[Constants.PROPERTIES][Constants.SYS_DATA][Constants.ALL_OF].append(Constants.COMMON_RESOURCES)
            if Constants.ALL_OF in self.raw_schema:  # simple, just copy
                self.schema[Constants.PROPERTIES][Constants.SYS_DATA][Constants.ALL_OF].extend(self.raw_schema[
                                                                                                   Constants.ALL_OF])
            else:  # flattened structure - to enable ExtensionProperties, we need to inject an "allOf"
                individuals = {Constants.TYPE: Constants.OBJECT,
                               Constants.PROPERTIES: self.raw_schema[Constants.PROPERTIES]}
                if Constants.REQUIRED in self.raw_schema:
                    individuals[Constants.REQUIRED] = self.raw_schema[Constants.REQUIRED]
                self.schema[Constants.PROPERTIES][Constants.SYS_DATA][Constants.ALL_OF].append(individuals)
            extensions = {Constants.TYPE: Constants.OBJECT,
                          Constants.PROPERTIES: {Constants.EXTENSION_PROPERTIES: Constants.EMPTY_OBJECT}}
            self.schema[Constants.PROPERTIES][Constants.SYS_DATA][Constants.ALL_OF].append(extensions)
            self.__name_anonymous_objects(self.schema[Constants.PROPERTIES][Constants.SYS_DATA][Constants.ALL_OF])
            self.__copy_definitions()
            # copy x-osdu tags
            for tag, prp in self.raw_schema.items():
                if tag.startswith('x-osdu-'):
                    self.schema[tag] = prp
        except KeyError as err:
            Logger.error_abort(f'Unexpected schema error: {str(err)}.')

    @staticmethod
    def __name_anonymous_objects(all_of: list):
        count = 0
        for one in all_of:
            t = one.get(Constants.TYPE)
            title = one.get(Constants.TITLE)
            if one.get(Constants.PROPERTIES, {}).get(Constants.EXTENSION_PROPERTIES) is not None:
                new_title = Constants.EXTENSION_PROPERTIES
            else:
                new_title = 'IndividualProperties'
            if t is not None and title is None:
                if new_title != Constants.EXTENSION_PROPERTIES:
                    if count > 0:
                        new_title += f'{new_title}_{count}'
                    count += 1
                one[Constants.TITLE] = new_title

    def __copy_definitions(self):
        if source := self.raw_schema.get('definitions'):
            definitions = self.schema.get('definitions', {})
            for key, value in source.items():
                definitions[key] = value
            self.schema['definitions'] = definitions

    def __set_id_pattern(self):
        if self.entity_info.entity_type.startswith('Abstract'):  # special case for manifest record types
            e_name = Constants.ANY_ENTITY_PATTERN
        else:
            e_name = self.entity_info.entity_type
        return f'{Constants.SRN_NAMESPACE_PREFIX_P}:{self.entity_info.group_type}{Constants.SLASH_SEPARATOR}{e_name}:{Constants.ANY_PATTERN}$'

    def __set_id_example(self):
        # deterministic guid
        guid = uuid.uuid5(uuid.NAMESPACE_URL, f'Unique{self.entity_info.group_type}{Constants.SEPARATOR_UNESCAPED}'
                                              f'{self.entity_info.entity_type}')

        return f'{Constants.SRN_NAMESPACE_PREFIX}:{self.entity_info.group_type}{Constants.SEPARATOR_UNESCAPED}' \
               f'{self.entity_info.entity_type}:{guid}'

    def __test_patterns(self):
        patterns = {}
        self.__find_patterns(self.schema, patterns)
        for pattern, value in patterns.items():
            f = re.compile(pattern)
            n_matches = 0
            n_mismatches = 0
            if ex := value.get(Constants.EXAMPLE):
                matches = f.search(str(ex))
                if matches:
                    n_matches += 1
            for ex in self.example_matches:
                matches = f.search(ex)
                if matches:
                    n_matches += 1
                else:
                    n_mismatches += 1
            if n_mismatches == 0 or n_matches == 0:
                Logger.log_error_or_warning(f'Warning: no examples matching this pattern: {pattern}')
                ItemsRequiringUpdates.add_required_update(ItemsRequiringUpdates.SCHEMAS, self.current_schema_source)

    def __test_derived_properties(self):
        derived_properties = DerivedPropertiesAndRelationships()
        self.__find_derived_property_info(self.schema, '', derived_properties)
        for rel_name, infos in derived_properties.derived_property_info.items():
            for info in infos:
                pattern = derived_properties.name_to_pattern.get(rel_name)
                groups, entities = Constants.unpack_pattern(pattern)
                for entity in entities:
                    self.__check_that_property_exists_in_target(entity, info)
                if len(entities) == 0:
                    prp = info.get(DerivedPropertiesAndRelationships.DERIVE_PROPERTY_NAME).split('.')[-1]
                    Logger.log_error_or_warning(f'Error in derived property for entity {self.entity_info.entity_type} '
                                                f'{prp}; target could not be found via pattern {pattern}.')

    def __check_that_property_exists_in_target(self, entity, info):
        search_for = f'{entity}.*{Constants.JSON_EXTENSION}'
        paths = Utility.find_files(Constants.GENERATED_FOLDER, Constants.SCHEMA_ROOT, search_for)
        if len(paths) > 0:
            target_schema = Utility.load_json(paths[0])
            prp_list = {}
            self.__create_property_list(target_schema, '', prp_list)
            check = f".data.{info.get(DerivedPropertiesAndRelationships.TARGET_PROPERTY, '')}.{Constants.TYPE}"

            if check not in prp_list.keys():
                Logger.log_error_or_warning(f"Error in derived property definition: entity "
                                            f"{self.entity_info.entity_type}, derived property "
                                            f"{info.get('sourceProperty')}.")

            elif prp_list[check] != info[DerivedPropertiesAndRelationships.EXPECTED_TYPE]:
                Logger.log_error_or_warning(f"Error in derived property, mismatching value types: entity "
                                            f"{self.entity_info.entity_type}, derived property "
                                            f"{info.get('sourceProperty')}.")

    def __find_derived_property_info(self, schema: Any, cumulative_key: str,
                                     derived_properties: DerivedPropertiesAndRelationships):
        if isinstance(schema, dict):
            self.__find_derived_property_info_in_dict(schema, cumulative_key, derived_properties)
        elif isinstance(schema, list):
            for fragment in schema:
                self.__find_derived_property_info(fragment, cumulative_key, derived_properties)

    def __find_derived_property_info_in_dict(self, schema: dict, cumulative_key: str,
                                             derived_properties: DerivedPropertiesAndRelationships):
        for key, fragment in schema.items():
            derived = schema.get(Constants.OSDU_DERIVED_TAG)
            pattern = schema.get(Constants.PATTERN)
            p_type = schema.get(Constants.TYPE, '')
            if derived is not None and key == Constants.TYPE:
                relation = derived.get(DerivedPropertiesAndRelationships.DERIVE_PROPERTY_NAME)
                target_property = derived.get(DerivedPropertiesAndRelationships.TARGET_PROPERTY)
                derived_properties.add_derived_info(cumulative_key, relation, target_property, p_type)
            elif pattern is not None and key == Constants.TYPE:
                derived_properties.add_property_name_to_pattern_lookup(cumulative_key.split('.')[-1], pattern)
            else:
                k = self.__filter_json_artefacts(schema, cumulative_key, key)
                self.__find_derived_property_info(fragment, k, derived_properties)

    @staticmethod
    def __create_property_list(schema: Any, cumulative_key: str, prp_list: dict):
        if isinstance(schema, dict):
            if Constants.D_REF in schema:
                trg = schema[Constants.D_REF].split('/')[-1]
                paths = Utility.find_files(Constants.GENERATED_FOLDER, Constants.SCHEMA_ROOT, trg)
                if len(paths) > 0:
                    schema = Utility.load_json(paths[0])

            p_type = schema.get(Constants.TYPE)
            for key, fragment in schema.items():
                k = OsduSchemaComposer.__filter_json_artefacts(schema, cumulative_key, key)
                if p_type is not None:
                    prp_list[k] = p_type
                OsduSchemaComposer.__create_property_list(fragment, k, prp_list)
        elif isinstance(schema, list):
            for fragment in schema:
                OsduSchemaComposer.__create_property_list(fragment, cumulative_key, prp_list)

    @staticmethod
    def __filter_json_artefacts(schema: Any, cumulative_key: str, key: str) -> str:
        if isinstance(schema, dict) and \
                schema.get(Constants.TYPE, '') == Constants.OBJECT and key == Constants.PROPERTIES or \
                key == Constants.ALL_OF or key == Constants.ONE_OF or key == Constants.D_REF:
            return cumulative_key
        elif isinstance(schema, dict) and \
                schema.get(Constants.TYPE, '') == Constants.ARRAY and key == Constants.ITEMS:
            return f'{cumulative_key}[]'
        else:
            return f'{cumulative_key}.{key}'

    def __test_uom_hints(self):
        uom_hints = {Constants.PROPERTIES: [], 'unitReferences': []}
        self.__find_uom_hints(self.schema, '', uom_hints)
        for uom_spec in uom_hints['unitReferences']:
            for prp, uom in uom_spec.items():
                found = self.__search_referenced_uom_property(prp, uom, uom_hints[Constants.PROPERTIES])
                if not found:
                    Logger.log_error_or_warning(f"""Error: {self.entity_info.entity_type} has "{prp.split('.')[-1]}" 
                    with UOM_via_property, which refers to property "{uom}", which is not found in the schema.""")

    def __search_referenced_uom_property(self, prp, uom, property_candidates):
        found = False
        for p in property_candidates:
            if p.endswith(uom):
                double_check = prp.replace(prp.split('.')[-1], uom) == p
                if double_check:
                    found = True
        if not found:
            Logger.log_error_or_warning(f'Warning: {self.entity_info.entity_type}: '
                                        f'UOM_via_property reference not same level for "{prp}" "{uom}". '
                                        f'The normalizer may not support that.')

        return found

    def __check_spelling(self):
        self.spell.context = self.current_authoring_path  # set the context for spelling error reports
        group_folder = os.path.basename(os.path.dirname(self.current_authoring_path))
        xls_name = os.path.splitext(os.path.basename(self.current_authoring_path))[0] + Constants.EXCEL_EXTENSION
        if group_folder == Constants.REFERENCE_DATA_GROUP_TYPE:
            xls_name = f'{Constants.REF_DATA_SCHEMA_WORKBOOK_PREFIX}{xls_name}'
        proposal_path = os.path.join(Constants.SCHEMA_ROOT, *Constants.PROPOSALS_FOLDER, group_folder, xls_name)
        self.spell.context = proposal_path if os.path.isfile(proposal_path) else self.current_authoring_path
        self.__traverse_schema_for_spelling(self.spell, self.schema, self.entity_info.entity_type, 'Root')

    @staticmethod
    def __traverse_schema_for_spelling(spell: OsduSpellChecker, schema, entity: str, key: str):
        if isinstance(schema, dict):
            title = schema.get(Constants.TITLE, None)
            description = schema.get(Constants.DESCRIPTION, None)
            errors = spell.check_text(key)
            errors.update(spell.check_text(description))
            errors.update(spell.check_text(title))
            if len(errors) > 0:
                OsduSchemaComposer.__record_spelling_issue(entity, spell, key, errors)
            for key, value in schema.items():
                OsduSchemaComposer.__traverse_schema_for_spelling(spell, value, entity, key)
        elif isinstance(schema, list):
            for value in schema:
                OsduSchemaComposer.__traverse_schema_for_spelling(spell, value, entity, key)

    @staticmethod
    def __record_spelling_issue(entity: str, spell: OsduSpellChecker, key: str, errors: list[str]):
        fn = os.path.basename(spell.context)
        Logger.log_spelling(f"Generated {fn} Spelling [{entity} {key}]: {', '.join(errors)}")
        ItemsRequiringUpdates.add_required_update(ItemsRequiringUpdates.SCHEMA_SPELLING, spell.context)

    @staticmethod
    def __find_patterns(schema, patterns):
        if isinstance(schema, dict):
            if Constants.PATTERN in schema:
                pattern = schema[Constants.PATTERN]
                patterns[pattern] = {'old': pattern}
                if example := schema.get(Constants.EXAMPLE):
                    patterns[pattern][Constants.EXAMPLE] = example
            else:
                for key, value in schema.items():
                    OsduSchemaComposer.__find_patterns(value, patterns)
        elif isinstance(schema, list):
            for item in schema:
                OsduSchemaComposer.__find_patterns(item, patterns)

    @staticmethod
    def __find_uom_hints(schema, cumulative_key: str, uom_hints):
        if isinstance(schema, dict):
            OsduSchemaComposer.__find_uom_hints_in_dict(schema, cumulative_key, uom_hints)
        elif isinstance(schema, list):
            for item in schema:
                OsduSchemaComposer.__find_uom_hints(item, cumulative_key, uom_hints)

    def __validate_property_names(self):
        names = []
        self.__scan_property_names(self.schema, names)
        for name in names:
            if name in Constants.RESERVED_PROPERTY_NAMES:
                Logger.error_abort(f'Error: {name} is a reserved name and cannot be used as property name.')

    @staticmethod
    def __scan_property_names(schema, names: list[str]):
        if isinstance(schema, dict):
            OsduSchemaComposer.__scan_property_names_in_dict(schema, names)
        elif isinstance(schema, list):
            for item in schema:
                OsduSchemaComposer.__scan_property_names(item, names)

    @staticmethod
    def __scan_property_names_in_dict(schema, names: list[str]):
        for key, value in schema.items():
            if OsduSchemaComposer.__is_a_relation_candidate(value):  # type string
                names.append(key)
            OsduSchemaComposer.__scan_property_names(value, names)

    @staticmethod
    def __find_uom_hints_in_dict(schema: dict, cumulative_key: str, uom_hints: dict):
        if Constants.OSDU_FOR_TAG in schema:
            uom_hint = schema[Constants.OSDU_FOR_TAG]
            if uom_hint.startswith('UOM_via_property'):
                uom_hint = uom_hint.split(':')[-1]
                element = {cumulative_key: uom_hint}
                uom_hints['unitReferences'].append(element)
        else:
            for key, value in schema.items():
                k = f'{cumulative_key}.{key}'
                if OsduSchemaComposer.__is_a_relation_candidate(value):
                    uom_hints[Constants.PROPERTIES].append(k)
                OsduSchemaComposer.__find_uom_hints(value, k, uom_hints)

    @staticmethod
    def __is_a_relation_candidate(schema) -> bool:
        if isinstance(schema, dict):
            p_type = schema.get(Constants.TYPE)
            if p_type and p_type == Constants.STRING:
                return True
        return False

    @staticmethod
    def __get_fixed_example_matches():
        examples = ['40dDEB359BF82F91b5d647AdBF4A8CA7',
                    f'namespace:workspace{Constants.SEPARATOR_UNESCAPED}Workspace:UniqueName-'
                    f'7a7584f2-9a23-5109-b9cd-fa6817d00aa7:911338',
                    f'namespace:master-data{Constants.SEPARATOR_UNESCAPED}SomeProject:UniqueName$%&:',
                    f'namespace:master-data{Constants.SEPARATOR_UNESCAPED}SomeSurvey:UniqueName$%&:',
                    f'namespace:work-product-component{Constants.SEPARATOR_UNESCAPED}SomeActivity:UniqueName$%&:',
                    'authority:namespace:SomeEntity:2.7.112',
                    f'authority:namespace:some-group{Constants.SEPARATOR_UNESCAPED}SomeEntity:2.7.112', 'YES', 'NO',
                    'PLANNED', 'ACTUAL', 'TOPDOWN', 'BOTTOMUP', 'OPENHOLE', 'CASEDHOLE', 'CEMENTEDHOLE', 'REGULAR',
                    'DISCRETE', 'SOURCE', 'some.body@organisation.net', 'XX', 'compliant', 'XXX',
                    '2476492310478788247734784', '24764923104787x8824773474',
                    'foo://example.com:8042/over/there?name=ferret#nose',  # URI mandating an authority
                    # (modified from https://www.rfc-editor.org/rfc/rfc3986#page-50)
                    'osdu:wks:reference-data--SomeType:1.0.0',  # kind
                    'osdu:wks:reference-data--SomeType:'  # record id reference
                    ]
        Logger.stage_info_push('Regex examples')
        all_files = Utility.find_files(Constants.AUTHORING_FOLDER, Constants.SCHEMA_ROOT)
        for file in all_files:
            examples.extend(OsduSchemaComposer.__create_entity_ref_examples(file))
        Logger.stage_info_pop()
        return examples

    @staticmethod
    def __create_entity_ref_examples(file_name):
        entity = OsduSchemaComposer.__extract_entity_name_from_path(os.path.basename(file_name))
        group = os.path.basename(os.path.dirname(file_name))
        guid = uuid.uuid5(uuid.NAMESPACE_URL, f'{group}/{entity}')
        example = f'{Constants.SRN_NAMESPACE_PREFIX}:{group}{Constants.SEPARATOR_UNESCAPED}{entity}:UniqueName-{guid}'
        return [example, f'{example}:123456', f'_invalid_{example}', f'_invalid{example}:123456']

    @staticmethod
    def __extract_entity_name_from_path(path: str) -> str:
        entity_path = path.split('/')[-1].replace(Constants.JSON_EXTENSION, '')
        versions = entity_path.split('.')
        try:
            sem_version = '.' + '.'.join(versions[-3:])
            return entity_path.replace(sem_version, '')
        except (ValueError, IndexError) as err:
            Logger.error_abort(f'Error: Invalid version {entity_path} for schema in {path}. {str(err)}')

    @staticmethod
    def __get_entity_info(schema, path):
        if isinstance(schema, dict) and Constants.D_ID in schema:
            path = pathlib.Path(path).as_posix()
            ei = EntityInfo.from_path(path)
            # title
            if Constants.TITLE in schema:
                ei.title = schema[Constants.TITLE]
            else:
                ei.title = ei.entity_type
                Logger.log_error_or_warning(f'Warning: The title property is missing in the schema: {ei.entity_type}')

            # description
            if Constants.DESCRIPTION in schema:
                ei.description = schema[Constants.DESCRIPTION]
            else:
                ei.description = f'The {ei.entity_type} entity. TODO: improve.'
                Logger.log_error_or_warning(f"Warning: The entity's description is missing: {ei.entity_type}")

            return ei
        else:
            Logger.error_abort(f'Invalid entity type schema in {path}.')

    @staticmethod
    def _report_inconsistencies(group_id, group_path, entity_id, entity_path):
        if entity_id != entity_path:
            Logger.log_error_or_warning(f'Warning: inconsistent entity name in $id ({entity_id}) and file name '
                                        f'({entity_path}). The generated schema will use the file name derived entity.')

        if group_id != group_path and not entity_id.startswith(Constants.GENERIC):
            Logger.log_error_or_warning(f'Warning: inconsistent group name in $id ({group_id}) and file name'
                                        f'({group_path}). The generated schema will use the file name derived group.')


    def __decorate_relationships(self, schema):
        if isinstance(schema, dict):
            for key, value in schema.items():
                if self.__is_relationship_candidate(key, value):
                    decoration = self.__create_relationship_decoration(value[Constants.PATTERN])
                    if decoration is not None:
                        value[Constants.OSDU_RELATIONSHIP] = decoration
                else:
                    self.__decorate_relationships(value)
        elif isinstance(schema, list):
            for fragment in schema:
                self.__decorate_relationships(fragment)

    @staticmethod
    def __set_virtual_properties_default(schema: dict):
        vp = schema.get(Constants.OSDU_VIRTUAL_PROPERTIES)
        if not vp:
            if vp := VirtualProperties.default_virtual_properties(schema):
                schema[Constants.OSDU_VIRTUAL_PROPERTIES] = vp

    @staticmethod
    def __is_relationship_candidate(key, value):
        return (isinstance(value, dict) and key != Constants.SYS_ID) and Constants.PATTERN in value

    @staticmethod
    def __create_relationship_decoration(pattern: str) -> Union[list, None]:
        return Constants.create_relationship_decoration(pattern)

    def __create_authoring_manifest_records(self):
        group_type_names = ['master-data', 'reference-data', 'dataset', 'work-product', 'work-product-component']
        for group_type in group_type_names:
            self.raw_schema = {}
            self.schema = copy.deepcopy(self.resources)
            self.entity_info = self.__get_manifest_entity_info(group_type)
            self.__customize()
            self.__customize_manifest_component_headers()
            self.__add_resources()
            self.__add_common_resources()
            if group_type == 'work-product':
                self.__customize_work_product()
            elif group_type == 'work-product-component':
                self.__customize_work_product_component()
            elif group_type == 'dataset':
                self.__customize_dataset()
            self.__set_alternative_surrogate_key_pattern(self.schema)
            pattern = self.schema[Constants.PROPERTIES][Constants.SYS_ID][Constants.PATTERN]
            pattern = pattern.replace(self.entity_info.entity_type, Constants.ANY_ENTITY_PATTERN)
            self.schema[Constants.PROPERTIES][Constants.SYS_ID][Constants.PATTERN] = pattern
            target = self.__create_authoring_manifest_record_path(self.entity_info)
            os.makedirs(os.path.dirname(target), exist_ok=True)
            if Utility.save_json(self.schema, target):
                ItemsRequiringUpdates.schema_changed(target)

    def __add_common_resources(self):
        target = self.schema.get(Constants.PROPERTIES)
        if target is not None:
            target[Constants.SYS_DATA] = {Constants.ALL_OF: [Constants.COMMON_RESOURCES]}

    @staticmethod
    def __authoring_folder_path(folder: str) -> list:
        return [
            Constants.SCHEMA_ROOT,
            *copy.deepcopy(Constants.AUTHORING_FOLDER),
            folder,
        ]

    def __customize_dataset(self):
        wp_path = self.__authoring_folder_path('abstract')
        candidate = Utility.find_file('AbstractDataset.1.0.0.json', directory_parts=wp_path)
        if candidate is not None:
            wp = Utility.load_json(candidate)
            self.__copy_properties_block(wp)

    def __customize_work_product_component(self):
        wp_path = self.__authoring_folder_path('abstract')
        candidate = Utility.find_file('AbstractWPCGroupType.1.0.0.json', directory_parts=wp_path)
        if candidate is not None:
            wp = Utility.load_json(candidate)
            self.__copy_properties_block(wp)

    def __customize_work_product(self):
        wp_path = self.__authoring_folder_path('work-product')
        candidates = sorted(Utility.find_files(wp_path, Constants.SCHEMA_ROOT), reverse=True)
        if len(candidates) > 0:
            wp = Utility.load_json(candidates[0])
            self.__copy_properties_block(wp)

    @staticmethod
    def __set_alternative_surrogate_key_pattern(schema):
        if isinstance(schema, dict):
            candidate_keys = ['id', 'Datasets', 'ResourceID', 'Components']
            for k, v in schema.items():
                if k in candidate_keys:
                    OsduSchemaComposer.__enable_surrogate_key_in_pattern(v)
                else:
                    OsduSchemaComposer.__set_alternative_surrogate_key_pattern(v)
        elif isinstance(schema, list):
            for item in schema:
                OsduSchemaComposer.__set_alternative_surrogate_key_pattern(item)

    @staticmethod
    def __enable_surrogate_key_in_pattern(s: dict):
        pattern = None
        target = None
        if Constants.PATTERN in s:
            target = s
            pattern = s.get(Constants.PATTERN)
        elif Constants.ITEMS in s:
            target = s.get(Constants.ITEMS, {})
            pattern = target.get(Constants.PATTERN)
        if pattern is not None and target is not None:
            pattern = pattern[1:-1]
            pattern = f'^{Constants.SURROGATE_KEY}{pattern})$'
            target[Constants.PATTERN] = pattern

    def __copy_properties_block(self, authoring_schema):
        target_data = self.schema.get(Constants.PROPERTIES, {}).get(Constants.SYS_DATA)
        if isinstance(target_data, dict):
            all_of = target_data.get(Constants.ALL_OF)
            keys = [Constants.TYPE, Constants.TITLE, Constants.DESCRIPTION, Constants.PROPERTIES]
            item = {key: value for key, value in authoring_schema.items() if key in keys}
            all_of.append(item)

    @staticmethod
    def __get_manifest_entity_info(group_type: str) -> EntityInfo:
        ei = EntityInfo()
        ei.entity_type = OsduSchemaComposer.__make_generic_name(group_type)
        ei.group_type = group_type
        ei.group_type_folder = group_type
        ei.major_version = '1'
        ei.minor_version = '0'
        ei.patch_version = '0'
        ei.description = f'An auto-generated placeholder schema representing {ei.group_type} group-type records in data loading/ingestion/creation manifests. Do not use this kind for actual records.'

        return ei

    @staticmethod
    def __make_generic_name(group_type: str) -> str:
        return Constants.make_generic_group_type_entity_name(group_type)

    @staticmethod
    def __create_authoring_manifest_record_path(entity_info: EntityInfo) -> str:
        f_name = f'{entity_info.entity_version().split(Constants.SEPARATOR_UNESCAPED)[-1]}{Constants.JSON_EXTENSION}'
        return os.path.join(
            Constants.SCHEMA_ROOT, *Constants.AUTHORING_FOLDER, 'manifest', f_name
        )

    def __customize_manifest_component_headers(self):
        self.schema[Constants.D_ID] = Constants.DOLLAR_ID.format(self.entity_info.group_type,
                                                                 self.entity_info.entity_type,
                                                                 self.entity_info.version())
        self.schema[Constants.DESCRIPTION] = self.entity_info.description
        self.schema[Constants.TITLE] = self.entity_info.entity_type
        if self.entity_info.group_type in ['master-data', 'reference-data']:
            self.schema[Constants.REQUIRED].insert(0, 'id')  # add mandatory id for master and reference data

    @staticmethod
    def __is_reference_data_type(dependency: dict) -> bool:
        dep = dependency.get(EntityDependencies.ED_DEPENDENCIES, [])
        return any(d.startswith('AbstractReferenceType') for d in dep)

    def __check_and_record_reference_value_dependencies(self):
        Logger.stage_info_push('Reference Value Dependencies')
        ref_value_types = [
            fn
            for fn, dep in self.entity_dependencies.items()
            if dep.get('group', '') == Constants.REFERENCE_DATA_GROUP_TYPE
               and self.__is_reference_data_type(dep)
               and self.__is_highest_version_in_major(dep, fn)  # only use the latest major semantic version
        ]
        increment = self.__nof_schemas / (5 * len(ref_value_types))
        ref_value_types = sorted(ref_value_types)  # deterministic start sequence
        n_done = []
        recursive_types = []
        give_up = 0
        swap = True
        nof_tries = 5
        cumulative = 0
        last_count = 0
        while swap and give_up < nof_tries:
            recursive_types.clear()
            swap = False
            give_up += 1
            for i, key in enumerate(ref_value_types):
                cumulative = cumulative + increment
                if last_count != int(cumulative):
                    last_count = int(cumulative)
                    Progress.increment_schemas()
                related_types = self.__get_reference_value_relations(key)
                if key in self.depend_on_all_reference_data and key not in n_done:
                    continue  # we add this later at the end
                for dep in related_types:
                    if (
                            dep not in ref_value_types[:i]
                            and dep not in n_done
                            and key != dep
                    ):
                        n_done.append(dep)
                        recursive_types.append([key, dep])
                        swap = True
                if key not in n_done:
                    n_done.append(key)
            ref_value_types = n_done
            n_done = []
        if give_up >= nof_tries:
            msg = ''.join(f"\n  {' - '.join(rt)}" for rt in recursive_types)
            print(f'Information: There are cyclic dependencies for there following reference value types: {msg}')

        if self.depend_on_all_reference_data:
            ref_value_types.extend(self.depend_on_all_reference_data)
        for _ in range(last_count, self.__nof_schemas):
            Progress.increment_schemas()
        self.__save_reference_value_sequence(ref_value_types, recursive_types)
        Logger.stage_info_pop()

    @staticmethod
    def __is_highest_version_in_major(dep: dict, fn: str) -> bool:
        superseded = dep.get(Constants.SUPERSEDED_BY, fn)
        current_kind = EntityDependencies.kind_by_entity_key(fn)
        superseded_kind = EntityDependencies.kind_by_entity_key(superseded)
        if current_kind == superseded_kind:
            return True  # simple case
        _, _, _, c_mj, _, _ = Constants.kind_to_parts(current_kind)
        _, _, _, s_mj, _, _ = Constants.kind_to_parts(superseded_kind)
        if c_mj != s_mj:
            return True  # the next version is a new major version; this is the highest
        return superseded == fn  # am I the superseded version?

    def __get_reference_value_relations(self, key: str) -> list:
        self.__current_ref_type = key
        rel_info = self.entity_dependencies.get(key).get(EntityDependencies.RELATIONS, [])
        related_types = []
        self.__related_types(rel_info, related_types, [])
        self.__current_ref_type = None
        return related_types

    def __related_types(self, rel_info: list, related_types: list, visited: list):
        self.recursion_level += 1
        for rel in rel_info:
            gt = rel.get(EntityDependencies.TARGET_GROUP)
            et = rel.get(EntityDependencies.TARGET_ENTITY)
            et = f'{gt}{Constants.SEPARATOR_UNESCAPED}{et}' if gt == Constants.ABSTRACT else et
            self.__search_related_types(et, related_types, visited)
        self.recursion_level -= 1

    def __search_related_types(self, target: str, related_ones: list, visited: list):
        if target in visited:
            return  # no recursion, please
        visited.append(target)
        if target in self.entity_dependencies:
            grp = self.entity_dependencies.get(target).get('group', '')
            dep = self.entity_dependencies.get(target).get(EntityDependencies.RELATIONS, [])
            if (
                    grp == Constants.REFERENCE_DATA_GROUP_TYPE
                    and target in related_ones
            ):
                return
            self.__related_types(dep, related_ones, visited)
        else:
            if (self.__current_ref_type and
                    Constants.ANY_OBJECT in target and
                    self.__current_ref_type not in self.depend_on_all_reference_data):
                self.depend_on_all_reference_data.append(self.__current_ref_type)
                return
            for fn, dep in self.entity_dependencies.items():
                en = Constants.entity_name_from_entity_version(fn)
                if en == target and dep.get('group', '') == Constants.REFERENCE_DATA_GROUP_TYPE and \
                        self.__is_highest_version_in_major(dep, fn):  # only use the latest semantic version
                    if fn not in related_ones:
                        related_ones.insert(0, fn)
                    else:
                        break
                    self.__related_types(dep.get(EntityDependencies.RELATIONS, []), related_ones, visited)

    @staticmethod
    def __merged_manifest_name(components: list) -> str:
        elements = []
        for gt_name in sorted(components):
            name = gt_name.split(Constants.SEPARATOR_UNESCAPED)[-1]
            words = re.sub('([A-Z][a-z]+)', r' \1', re.sub('([A-Z]+)', r' \1', name)).split()
            n = ''.join(word[0] for word in words if len(word) > 1)
            elements.append(n)
        return '_'.join(elements)

    def __save_reference_value_sequence(self, ref_value_types: list, recursive_types: list):
        merge = self.__create_dictionary_to_merge_recursive_manifests(recursive_types)
        merged_manifests = {}
        in_sequence = {}
        merged_types = []
        must_be_ordered = []
        for key, values in merge.items():
            name = self.__merged_manifest_name(values)
            ets = [value.split(Constants.SEPARATOR_UNESCAPED)[-1] for value in values]
            merged_manifests[key.split(Constants.SEPARATOR_UNESCAPED)[-1]] = {Constants.COMPONENTS: sorted(ets),
                                                                              Constants.MERGED_MANIFEST: name}
            for val in values:
                if val not in merged_types:
                    merged_types.append(val)
            in_sequence[name] = False
        sequence = []
        for vt in ref_value_types:
            et = OsduSchemaComposer.__versioned_entity_to_major_versioned_entity(vt)
            et = et.split(Constants.SEPARATOR_UNESCAPED)[-1]
            if et in merged_manifests:
                mm = merged_manifests[et][Constants.MERGED_MANIFEST]
                if not in_sequence[mm]:
                    sequence.append(mm)
                    if mm not in must_be_ordered:
                        must_be_ordered.append(mm)
                    in_sequence[mm] = True
            else:
                if self.__must_be_sorted_for_internal_references(vt):
                    must_be_ordered.append(et)
                sequence.append(et)
        dsc = 'This ManifestSequence template is generated by the schema repo\'s OsduSchemaComposer script.'
        final = {'Description': dsc, Constants.MERGED_MANIFESTS: merged_manifests,
                 'IngestionSequence': self.__versioned_entity_type_to_manifest_majors(sequence),
                 'ManifestsToBeInternallyOrdered': self.__versioned_entity_type_to_manifest_majors(must_be_ordered)}
        path = os.path.join(Constants.REFERENCE_VALUES_REPO, *Constants.MANIFESTS_FOLDER,
                            Constants.REFERENCE_DATA_GROUP_TYPE, Constants.REF_VALUE_INGESTION_SEQUENCE)
        Utility.save_json(final, path)
        print(f'Generated {path}')

    @staticmethod
    def __versioned_entity_type_to_manifest_majors(sequence: list[str]) -> list[str]:
        result = []
        for item in sequence:
            result.append(OsduSchemaComposer.__versioned_entity_to_major_versioned_entity(item))
        return result

    def __must_be_sorted_for_internal_references(self, vt: str) -> bool:
        related_ones = []
        self.__search_related_types(vt, related_ones, [])
        #  we are interested in self-references, external relationships are taken care of by the ingestion sequence.
        return vt in related_ones

    @staticmethod
    def __create_dictionary_to_merge_recursive_manifests(recursive_types: list) -> dict:
        merge = {}
        for rt in recursive_types:  # recursive_types are semantically versioned
            t0 = OsduSchemaComposer.__versioned_entity_to_major_versioned_entity(rt[0])
            t1 = OsduSchemaComposer.__versioned_entity_to_major_versioned_entity(rt[1])
            cyc = merge.get(t1, [])
            if t0 not in cyc:
                cyc.append(t0)
            if t1 not in cyc:
                cyc.append(t1)
            merge[t1] = cyc
            cyc = merge.get(t0, [])
            if t1 not in cyc:
                cyc.append(t1)
            if t0 not in cyc:
                cyc.append(t0)
            merge[t0] = cyc
        initial_merge = merge
        for key, recursions in initial_merge.items():
            cyc = recursions
            for other_values in initial_merge.values():
                if key in other_values:
                    for other in other_values:
                        if other not in cyc:
                            cyc.append(other)
        return merge

    @staticmethod
    def __versioned_entity_to_major_versioned_entity(versioned_entity: str) -> str:
        matches = SemanticVersionComparison.PATTERN_RE.findall(versioned_entity)
        if matches and len(matches[0]) > 2:
            en = matches[0][0].split(Constants.SEPARATOR_UNESCAPED)[-1]
            return f'{en}.{matches[0][2]}'
        return versioned_entity

    @staticmethod
    def __check_for_orphans():
        EntityDependencies.report_orphans()

    def __augment_raw_schema(self, path: str):
        """Check for special types, which need on-demand, on-the-fly extensions like GeoJSON with OSDU properties"""
        if Constants.GEO_JSON_OSDU_PROPERTIES in path or Constants.ANY_CRS_GEO_JSON_OSDU_PROPERTIES in path:
            properties_block = self.raw_schema.get(Constants.PROPERTIES, {}). \
                get(Constants.GEO_JSON_FEATURES, {}). \
                get(Constants.ITEMS, {}). \
                get(Constants.PROPERTIES, {}). \
                get(Constants.PROPERTIES, {}). \
                get(Constants.ONE_OF, [])[-1]. \
                get(Constants.ITEMS, {}).get(Constants.ANY_OF)
            if properties_block is not None:
                fragments = self.__find_geo_json_fragments(os.path.dirname(path))
                self.raw_schema[Constants.PROPERTIES][Constants.GEO_JSON_FEATURES][Constants.ITEMS][
                    Constants.PROPERTIES][Constants.PROPERTIES][Constants.ONE_OF][-1][Constants.ITEMS][
                    Constants.ANY_OF] = fragments

    @staticmethod
    def __find_geo_json_fragments(target_path: str) -> list:
        search = 'AbstractGeoJson.*.json'
        files = Utility.find_files([*Constants.AUTHORING_FOLDER, Constants.ABSTRACT], Constants.SCHEMA_ROOT,
                                   search_expression=search)
        latest_versions = {}
        dir_name = ''
        for file in files:
            dir_name = os.path.dirname(file)
            base_name = os.path.basename(file)
            entity_name = '.'.join(os.path.basename(file).split('.')[:-4])
            if latest_version := latest_versions.get(entity_name):
                if SemanticVersionComparison.compare(base_name, latest_version) > 0:
                    latest_versions[entity_name] = base_name
            else:
                latest_versions[entity_name] = base_name
        result = []
        for file in sorted(latest_versions.keys()):
            fragment = os.path.join(dir_name, latest_versions[file])
            ref_path = Utility.get_relative_path(fragment, target_path)
            result.append({Constants.D_REF: ref_path})
        return result
