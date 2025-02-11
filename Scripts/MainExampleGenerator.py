import argparse
import os
import fnmatch
import json
import copy
from typing import Union, Tuple

from Scripts.Constants import Constants
from Scripts.Utility import Utility
from Scripts.SchemaInfo import SchemaInfo
from Scripts.SelfContainedSchema import SelfContainedSchema
from Scripts.WorkedExamples import WorkedExamples
from Scripts.ReferenceValueExamples import ReferenceValueExamples
from Scripts.ExampleGenerator import ExampleGenerator
from Scripts.ExampleValidator import ExampleValidator
from Scripts.Logger import Logger
from Scripts.AllSchemaProperties import AllSchemaProperties
from Scripts.Progress import Progress
from Scripts.EntityDependencies import EntityDependencies
from Scripts.ItemsRequiringUpdates import ItemsRequiringUpdates


class ExampleGeneratorArguments(argparse.Namespace):
    def __init__(self):
        super().__init__()
        self.e = None
        self.v = None
        self.q = True
        self.s = True
        self.file = False
        self.just_initialize = False
        self.validate_worked_examples = False
        self.auto_generate_examples = True


class MainExampleGenerator(object):
    VAL_ERROR = 'Error: {} failed validation.'
    DO_NOT_LOG = [  # these are invented schemas in the worked examples.
        '{}:{}:{}{}File.Generic'.format(Constants.DEFAULT_KIND_AUTHORITY, Constants.WKS,
                                        Constants.DATASET_DATA_GROUP_TYPE, Constants.SEPARATOR_UNESCAPED),
        '{}:{}:{}{}FileCollection.Generic'.format(Constants.DEFAULT_KIND_AUTHORITY, Constants.WKS,
                                                  Constants.DATASET_DATA_GROUP_TYPE, Constants.SEPARATOR_UNESCAPED)]
    RECORD_IN_CONTEXT = ''

    def __init__(self, in_app=None):
        just_initialize = False
        self.__suppress_known_errors = False
        if in_app is None:
            parser = argparse.ArgumentParser(
                description="Given the generated schemas, create example records, or validate records. "
                            "If neither -v nor -e is specified all worked example records are validated as well.")
            parser.add_argument('-e', type=str,
                                help='The entity name to analyze (must match a file name with the same name); '
                                     'no argument: create examples for all concrete entities in the Generated folder.',
                                default=None)
            parser.add_argument('-v', type=str,
                                help='Validate the given record. The record kind is used to determine the '
                                     'schema to validate against unless -e defines a schema.',
                                default=None)
            parser.add_argument('-s', action='store_true', help='Save self-contained schemas (default false)',
                                default=False)
            parser.add_argument('-q', action='store_true',
                                help='Quick, skip reference-value validation (default false)',
                                default=False)
            parser.add_argument('-file', action='store_true',
                                help='print file name prior to validation (default false)',
                                default=False)
            parser.add_argument('-validate_worked_examples', action='store_true',
                                help='Validate WorkedExample records against OSDU schemas (default false)',
                                default=False)
            parser.add_argument('-auto_generate_examples', action='store_true',
                                help='Auto-generated example records for OSDU schemas (default false)',
                                default=False)
            arguments = parser.parse_args()
        elif isinstance(in_app, ExampleGeneratorArguments):
            arguments = in_app
            just_initialize = in_app.just_initialize
            self.__suppress_known_errors = True
        else:
            arguments = ExampleGeneratorArguments()
        ExampleValidator.load_known_errors()  # refresh/reload
        self.__cache_geo_json_properties_schemas()
        AllSchemaProperties.reset()
        ReferenceValueExamples.reset()
        ReferenceValueExamples.initialize()
        self.__errors = len(Logger.ERRORS)
        if just_initialize:
            return
        all_entities = self.__all_example_entities()
        Progress.EXAMPLES_RANGE = len(all_entities) if arguments.auto_generate_examples else 0
        if arguments.v is None and arguments.e is None and arguments.validate_worked_examples:
            Logger.stage_info_push('Schema-validate')
            we = WorkedExamples()
            all_jsons = we.get_jsons_to_validate()
            all_jsons.extend(self.__get_standard_records())
            Progress.EXAMPLES_RANGE += len(all_jsons)
            for file in all_jsons:
                if arguments.file:
                    print(f'...validating file File {file}')
                what = 'OSDU Standard Record' if Constants.OSDU_STANDARD_RECORDS in file else 'Worked Example'
                record = Utility.load_json(file)
                context = Utility.get_relative_path(file, Constants.SCHEMA_ROOT)
                Logger.stage_info_push(f'{what} {os.path.basename(file)}')
                MainExampleGenerator.RECORD_IN_CONTEXT = file
                self.__validate_one_json_record(record, context)
                Progress.increment_examples()
                Logger.stage_info_pop()
            Logger.stage_info_pop()
        if arguments.e is None:
            entities = all_entities
        else:
            entities = self.__selected_entities(arguments.e)
        if arguments.v is not None:
            if arguments.file:
                print(f'...validating file File {arguments.v}')
            self.__validate(arguments)
        else:
            if len(entities) == 0:
                Logger.log_error_or_warning('Error: no schema found.')
            if arguments.auto_generate_examples:
                self.__auto_generate_entities(arguments, entities)
        ExampleValidator.validate_all_activity_templates()
        AllSchemaProperties.report()
        Logger.report(report_spelling=False, what='Example Generation')

    @staticmethod
    def __get_standard_records() -> list[str]:
        records = []
        if files := Utility.find_files([Constants.OSDU_STANDARD_RECORDS], Constants.SCHEMA_ROOT):
            records = sorted(files)
        return records

    def __auto_generate_entities(self, arguments, entities):
        Logger.stage_info_push('Auto-generated example')
        skip = not (arguments.auto_generate_examples and arguments.validate_worked_examples)  # thorough if both flags
        for entity in entities:
            kind = Constants.path_to_kind(entity)
            if SchemaInfo.is_in_remote(kind) and skip:
                Progress.increment_examples()
                continue
            print(f"Working with {os.path.basename(entity).replace(Constants.JSON_EXTENSION, '')}")
            Logger.stage_info_push(str(os.path.basename(entity).replace(Constants.JSON_EXTENSION, '')))
            scs = SelfContainedSchema(Utility.load_json(entity), {})
            schema = scs.create()
            p = entity.replace('Generated', 'SelfContainedSchemas')
            if arguments.s:
                Utility.save_json(schema, p)
            app = AllSchemaProperties(schema)
            generator = self.__setup_generator(schema, entity)
            generator.generate()
            p = entity.replace('Generated', 'Examples')
            p = os.path.splitext(p)[0]
            for key, example in generator.example.items():
                path = f'{p}.{key}{Constants.JSON_EXTENSION}' if key else f'{p}{Constants.JSON_EXTENSION}'
                context = Utility.get_relative_path(path, Constants.SCHEMA_ROOT)
                example = self.__replace_curly_variables(example)
                Utility.save_json(example, path)
                app.scan_record(example, path)
                validator = ExampleValidator(schema, example, context=context)
                if validator.validate(context):
                    ItemsRequiringUpdates.done_with_required_update(ItemsRequiringUpdates.GENERATED_EXAMPLES,
                                                                    p + Constants.JSON_EXTENSION)
                else:
                    msg = MainExampleGenerator.VAL_ERROR.format(entity)
                    Logger.log_error_or_warning(msg)
            self.__validate_reference_manifests(entity, schema, arguments)
            self.__validate_spatial_catalogs(entity, schema, arguments)
            Progress.increment_examples()
            Logger.stage_info_pop()
        Logger.stage_info_pop()

    @staticmethod
    def __setup_generator(schema, schema_id: str) -> ExampleGenerator:
        suppress = False
        if dependency := EntityDependencies().dependency_by_kind(Constants.get_kind(schema)):
            suppress = Constants.SUPERSEDED_BY in dependency
        generator = ExampleGenerator(schema, schema_id)
        generator.suppress_warnings(suppress)
        return generator

    @classmethod
    def multi_record_validator(cls):
        arguments = ExampleGeneratorArguments()
        arguments.just_initialize = True
        return cls(arguments)

    def validate_record_path(self, record_path: str, context: str):
        self.__errors = len(Logger.ERRORS)
        context = context if context else Utility.get_relative_path(record_path, Constants.SCHEMA_ROOT)
        record = Utility.load_json(record_path)
        self.__validate_one_json_record(record, context)

    @property
    def had_validation_errors(self) -> bool:
        return len(Logger.ERRORS) > self.__errors

    @staticmethod
    def __log_resolution_error_for_kind(kind: str):
        for ignore_this in MainExampleGenerator.DO_NOT_LOG:
            if kind.startswith(ignore_this):
                return
        Logger.log_error_or_warning(f'Warning: kind {kind} did not resolve to a schema definition.')

    def __validate(self, arguments: argparse.Namespace):
        records = self.__extract_records(arguments)
        context = Utility.get_relative_path(arguments.v, Constants.SCHEMA_ROOT)
        for record in records:
            kind = EntityDependencies.determine_kind_from_json_record(record)
            if kind is None:
                Logger.log_error_or_warning('Error: kind not found in record.')
                continue
            try:
                entity, version = self.__extract_entity_name(arguments, kind)
                search = f'{entity}.{version}.*'
                paths = Utility.find_files(Constants.GENERATED_FOLDER, Constants.SCHEMA_ROOT, search)
                if len(paths) > 0:
                    self.__validate_one(paths[0], record, context)
                else:
                    self.__log_resolution_error_for_kind(kind)
            except IndexError:
                msg = 'Error: invalid kind format, must be {namespace}:{context}:{entity}:{semantic-version}'
                Logger.log_error_or_warning(msg)

    def __validate_one_json_record(self, record: dict, context: str):
        kind = EntityDependencies.determine_kind_from_json_record(record)
        if kind is None:
            Logger.log_error_or_warning('Error: kind not found in record.')
            return
        schema_path = self.__get_schema_path(kind)
        if schema_path is not None:
            self.__validate_one(schema_path, record, context)
        else:
            self.__log_resolution_error_for_kind(kind)

    @staticmethod
    def __extract_records(arguments: argparse.Namespace) -> list:
        if not os.path.isfile(arguments.v):
            Logger.error_abort(f'Error: invalid record path: {str(arguments.v)}')
        record = Utility.load_json(arguments.v)
        MainExampleGenerator.RECORD_IN_CONTEXT = arguments.v
        return record if isinstance(record, list) else [record]

    def __validate_one(self, schema_path: str, record: dict, context: str):
        scs = SelfContainedSchema(Utility.load_json(schema_path), {})
        schema = scs.create()
        record = self.__replace_curly_variables(record)
        self.__handle_surrogate_keys_dict(record)
        self.__match_generic_kind(schema, record)
        validator = ExampleValidator(schema, record, suppress_known_errors=self.__suppress_known_errors,
                                     context=context)
        if validator.validate(context):
            kind = EntityDependencies.determine_kind_from_json_record(record)
            kind = kind or ''
            if 'wks:Manifest' in kind:
                print('Manifest schema validation passed, analysing manifest components.')
                self.__validate_manifest(record, context)
            else:
                self.__scan_for_gratuitous_properties(validator, schema, record, schema_path)
        else:
            rel_path = Utility.get_relative_path(schema_path, Constants.SCHEMA_ROOT)
            msg = f"Error validating schema {rel_path}; record id: {record.get(Constants.SYS_ID, 'No id found')}"
            Logger.log_error_or_warning(msg)

    @staticmethod
    def __scan_for_gratuitous_properties(validator: ExampleValidator, schema: dict, record, path: str):
        app = AllSchemaProperties(schema)
        app.scan_record(record, MainExampleGenerator.RECORD_IN_CONTEXT)
        for kind, fragments in validator.geo_json_properties_fragments().items():
            if sub_schema := validator.geo_json_properties_schemas().get(kind):
                app = AllSchemaProperties(sub_schema)
                for fragment in fragments:
                    app.scan_record(fragment, MainExampleGenerator.RECORD_IN_CONTEXT + ' {AnyCrs}GeoJSON')
        print(f"The record {os.path.basename(record.get(Constants.SYS_ID, '(with no id)'))}"
              f" was successfully validated against schema {os.path.basename(path)}.")

    @staticmethod
    def __match_generic_kind(schema: dict, record: dict):
        kind = EntityDependencies.determine_kind_from_json_record(record)
        record_kind = kind if kind is not None else ''
        schema_kind = Constants.get_kind(schema)
        if record_kind != schema_kind:
            parts = [Constants.SRN_NAMESPACE_PREFIX_P, record_kind.split(':')[2], Constants.ANY_PATTERN]
            if Constants.PROPERTIES in schema:
               schema[Constants.PROPERTIES][Constants.SYS_ID][Constants.PATTERN] = ':'.join(parts) + '$'

    def __validate_manifest(self, manifest: dict, context: str):
        for i, record in enumerate(manifest.get(Constants.MANIFEST_REF_DATA, [])):
            kind = record.get(Constants.SYS_KIND)
            path = self.__get_schema_path(kind)
            self.__validate_one(path, record, f'{context} {Constants.MANIFEST_REF_DATA}[{i}]')
        for i, record in enumerate(manifest.get("MasterData", [])):
            kind = record.get(Constants.SYS_KIND)
            path = self.__get_schema_path(kind)
            self.__validate_one(path, record, f'{context} MasterData[{i}]')
        data = manifest.get('Data')
        if data is not None:
            self.__validate_manifest_wpc(data, context)

    def __validate_manifest_wpc(self, data: dict, context: str):
        record = data.get('WorkProduct')
        if record is not None:
            kind = record.get(Constants.SYS_KIND)
            path = self.__get_schema_path(kind)
            self.__validate_one(path, record, f'{context} WorkProduct')
        for i, record in enumerate(data.get('WorkProductComponents', [])):
            kind = record.get(Constants.SYS_KIND)
            path = self.__get_schema_path(kind)
            self.__validate_one(path, record, f'{context} WorkProductComponents[{i}]')
        for i, record in enumerate(data.get('Datasets', [])):
            kind = record.get(Constants.SYS_KIND)
            path = self.__get_schema_path(kind)
            self.__validate_one(path, record, f'{context} Datasets[{i}]')

    @staticmethod
    def __get_schema_path(kind: str) -> Union[str, None]:
        entity = kind.split(':')[2].split(Constants.SEPARATOR_UNESCAPED)[-1] + '.' + kind.split(':')[-1]
        paths = Utility.find_files(Constants.GENERATED_FOLDER, Constants.SCHEMA_ROOT, f'{entity}.*')
        if len(paths) > 0:
            return paths[0]
        group = kind.split(':')[2].split(Constants.SEPARATOR_UNESCAPED)[0]
        if group == Constants.DATASET_DATA_GROUP_TYPE and entity.startswith(
                'FileCollection'
        ):
            entity = 'FileCollection.Generic*.*'
        elif (
                group == Constants.DATASET_DATA_GROUP_TYPE
                and not entity.startswith('FileCollection')
                and entity.startswith('File')
        ):
            entity = 'File.Generic*.*'
        else:
            entity = f'{Constants.get_generic_entity_name_for_group_type(group)}*.*'
        paths = Utility.find_files(Constants.GENERATED_FOLDER, Constants.SCHEMA_ROOT, entity)
        if len(paths) > 0:
            return paths[0]
        Logger.log_error_or_warning(f'Warning: kind {kind} did not resolve into an OSDU canonical kind.')
        return None

    @staticmethod
    def __extract_entity_name(arguments, kind: str) -> Tuple[str, str]:
        if arguments.e is not None:
            en = '.'.join(arguments.e.split('.')[:-3])
            sv = '.'.join(arguments.e.split('.')[-3:])
        else:
            en = kind.split(':')[2].split(Constants.SEPARATOR_UNESCAPED)[-1]
            sv = kind.split(':')[-1]
        return en, sv

    def __validate_reference_manifests(self, entity, schema, arguments: argparse.Namespace):
        if arguments.q:
            return  # skip, quick option
        if Constants.REFERENCE_VALUES_REPO is not None:
            p = os.path.join(Constants.REFERENCE_VALUES_REPO, 'Manifests', 'reference-data')
            search_expression = os.path.basename(entity)
            for root, dirs, files in os.walk(p):
                for one_file in fnmatch.filter(files, search_expression):
                    manifest = os.path.join(root, one_file)
                    self.__validate_a_manifest(manifest, entity, schema)

    def __validate_spatial_catalogs(self, entity, schema, arguments: argparse.Namespace):
        if arguments.q:
            return  # skip, quick option
        if Constants.REFERENCE_VALUES_REPO is not None and 'Coordinate' in os.path.basename(entity):
            els = 'Resources/IOGP/Manifests/reference-data'.split(Constants.SEPARATOR_UNESCAPED)
            els.append(os.path.basename(entity))
            p = os.path.join(Constants.REFERENCE_VALUES_REPO, *els)
            self.__validate_a_manifest(p, entity, schema)

    def __validate_a_manifest(self, p, entity, schema):
        if os.path.isfile(p):
            manifest = Utility.load_json(p)
            rel_path = Utility.get_relative_path(p, Constants.SCHEMA_ROOT)
            for i, record in enumerate(manifest.get(Constants.MANIFEST_REF_DATA, [])):
                cleaned = self.__replace_curly_variables(record)
                MainExampleGenerator.__handle_surrogate_keys_dict(cleaned)
                validator = ExampleValidator(schema, cleaned, context=rel_path)
                code = str(cleaned.get(Constants.SYS_DATA, {}).get('Code', f'[{i}]'))
                is_ok = validator.validate(f'{rel_path}:{code}')
                if not is_ok:
                    Logger.log_error_or_warning(MainExampleGenerator.VAL_ERROR.format(entity))

    @staticmethod
    def __replace_curly_variables(schema: dict) -> dict:
        as_string = json.dumps(schema)
        as_string = as_string.replace('{{NAMESPACE}}', Constants.SRN_NAMESPACE_PREFIX)
        as_string = as_string.replace('{{LEGAL_TAG}}', 'SomeLegalTag')
        as_string = as_string.replace('{{DATA_OWNERS_GROUP}}', 'data-owners@osdu.com')
        as_string = as_string.replace('{{DATA_VIEWERS_GROUP}}', 'everybody@osdu.com')
        as_string = as_string.replace('{{ISO_3166_ALPHA_2_CODE}}', 'US')
        return json.loads(as_string)

    @staticmethod
    def __handle_surrogate_keys_dict(result: dict):
        sid = result.get(Constants.SYS_ID, '')
        if 'surrogate-key:' in sid:
            kind = result.get(Constants.SYS_KIND, '')
            et = kind.split(':')[2]
            sid = ':'.join([Constants.SRN_NAMESPACE_PREFIX, et, sid])
            result[Constants.SYS_ID] = sid
        for key, value in result.items():
            if key != Constants.SYS_ID and isinstance(value, str) and 'surrogate-key:' in value:
                sid = MainExampleGenerator.__fix_surrogate_relationship(key, value)
                result[key] = sid
            elif isinstance(value, list):
                MainExampleGenerator.__handle_surrogate_keys_list(key, value)
            elif isinstance(value, dict):
                MainExampleGenerator.__handle_surrogate_keys_dict(value)

    @staticmethod
    def __handle_surrogate_keys_list(key: str, result: list):
        for i, item in enumerate(copy.deepcopy(result)):
            if isinstance(item, str):
                sid = MainExampleGenerator.__fix_surrogate_relationship(key, item)
                if sid is not None:
                    result[i] = sid
            if isinstance(item, dict):
                MainExampleGenerator.__handle_surrogate_keys_dict(item)
            elif isinstance(item, list):
                MainExampleGenerator.__handle_surrogate_keys_list(key, item)

    @staticmethod
    def __fix_surrogate_relationship(key: str, relation: str) -> Union[str, None]:
        result = None
        if key == 'Components':
            et = 'work-product-component--AnyWorkProductComponent'
            result = ':'.join([Constants.SRN_NAMESPACE_PREFIX, et, relation, ''])
        elif key == 'Datasets':
            et = 'dataset--AnyDataset'
            result = ':'.join([Constants.SRN_NAMESPACE_PREFIX, et, relation, ''])
        return result

    @staticmethod
    def __all_example_entities():
        paths = Utility.find_files(Constants.GENERATED_FOLDER, Constants.SCHEMA_ROOT)  # all .json
        entities = []
        for path in paths:
            schema = Utility.load_json(path)
            if isinstance(schema, dict) and \
                    schema.get(Constants.PROPERTIES, {}).get(Constants.SYS_ID) is not None or \
                    MainExampleGenerator.__other_example_candidate(schema.get(Constants.X_SCHEMA_SOURCE, '')):
                entities.append(path)
        return sorted(entities)

    @staticmethod
    def __other_example_candidate(kind: str) -> bool:
        parts = kind.split(':')
        if len(parts) != 4:
            return False
        gt = parts[2].split(Constants.SEPARATOR_UNESCAPED)[0]
        return gt in Constants.EXCEPTIONAL_GROUP_TYPES

    @staticmethod
    def __selected_entities(csv: str) -> list:
        es = csv.split(',')
        result = []
        for entity in es:
            paths = Utility.find_files(Constants.GENERATED_FOLDER, Constants.SCHEMA_ROOT, f'{entity}.*')
            if len(paths) <= 0:
                paths = Utility.find_files(Constants.GENERATED_FOLDER, Constants.SCHEMA_ROOT, f'{entity}*')
            result.extend(paths)
        return result

    @staticmethod
    def __cache_geo_json_properties_schemas():
        gj_dict = {}
        for path in Utility.find_files([*Constants.GENERATED_FOLDER, Constants.ABSTRACT],
                                       Constants.SCHEMA_ROOT, 'AbstractGeoJson.Properties*'):
            schema = Utility.load_json(path)
            if kind := schema.get(Constants.X_SCHEMA_SOURCE):
                gj_dict[kind] = SelfContainedSchema.clean(schema, True)
        ExampleValidator.initialize_geo_json_property_schemas(gj_dict)
