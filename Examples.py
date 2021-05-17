import argparse
import os
import fnmatch
import json
import jsonschema
import copy
import pathlib
from typing import Union, Tuple
from OsduSchemaComposer import Constants, Utility


class MainExampleGenerator(object):
    MANIFEST_REF_DATA = Constants.MANIFEST_REF_DATA
    VAL_ERROR = 'Error: {} failed validation.'

    def __init__(self):
        parser = argparse.ArgumentParser(
            description="Given the generated schemas, create example records, or validate records.")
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
        parser.add_argument('-q', action='store_true', help='Quick, skip reference-value validation (default false)',
                            default=False)
        arguments = parser.parse_args()
        self.fragments = dict()
        we = WorkedExamples()
        for file in we.get_jsons_to_validate():
            record = Utility.load_json(file)
            self.__validate_one_json_record(record)
        if arguments.e is None:
            entities = self.__all_entities()
        else:
            entities = self.__selected_entities(arguments.e)
        if arguments.v is not None:
            self.__validate(arguments)
        else:
            if len(entities) == 0:
                print('Error: no schema found.')
            for entity in entities:
                print('Working with {}'.format(os.path.basename(entity).replace(Constants.JSON_EXTENSION, '')))
                scs = SelfContainedSchema(Utility.load_json(entity), dict())
                schema = scs.create()
                p = entity.replace('Generated', 'SelfContainedSchemas')
                if arguments.s:
                    Utility.save_json(schema, p)
                generator = ExampleGenerator(schema, entity)
                example = generator.generate()
                p = entity.replace('Generated', 'Examples')
                Utility.save_json(example, p)
                validator = ExampleValidator(schema, example)
                is_ok = validator.validate()
                if not is_ok:
                    print(MainExampleGenerator.VAL_ERROR.format(entity))
                self.__validate_reference_manifests(entity, schema, arguments)
                self.__validate_spatial_catalogs(entity, schema, arguments)

    @staticmethod
    def __validate(arguments: argparse.Namespace):
        records = MainExampleGenerator.__extract_records(arguments)
        for record in records:
            kind = record.get(Constants.SYS_KIND)
            if kind is None:
                print('Error: kind not found in record.')
                continue
            try:
                entity = MainExampleGenerator.__extract_entity_name(arguments, kind)
                paths = Utility.find_files(Constants.GENERATED_FOLDER, Constants.SCHEMA_ROOT, entity + '.*')
                if len(paths) > 0:
                    MainExampleGenerator.__validate_one(paths[0], record)
                else:
                    print('Error: kind {} did not resolve to a schema definition.'.format(kind))
            except IndexError:
                print('Error: invalid kind format, must be {namespace}:{context}:{entity}:{semantic-version}')

    @staticmethod
    def __validate_one_json_record(record: dict):
        kind = record.get(Constants.SYS_KIND)
        if kind is None:
            print('Error: kind not found in record.')
            return
        entity = kind.split(':')[2].split(Constants.SEPARATOR_UNESCAPED)[-1]
        paths = Utility.find_files(Constants.GENERATED_FOLDER, Constants.SCHEMA_ROOT, entity + '.*')
        if len(paths) > 0:
            MainExampleGenerator.__validate_one(paths[0], record)
        else:
            print('Error: kind {} did not resolve to a schema definition.'.format(kind))

    @staticmethod
    def __extract_records(arguments: argparse.Namespace) -> list:
        if not os.path.isfile(arguments.v):
            print('Error: invalid record path.')
            exit(-1)
        record = Utility.load_json(arguments.v)
        if isinstance(record, list):
            records = record
        else:
            records = [record]
        return records

    @staticmethod
    def __validate_one(path, record):
        scs = SelfContainedSchema(Utility.load_json(path), dict())
        schema = scs.create()
        record = MainExampleGenerator.__replace_curly_variables(record)
        validator = ExampleValidator(schema, record)
        is_ok = validator.validate()
        if is_ok:
            if 'wks:Manifest' in record.get(Constants.SYS_KIND):
                print('Manifest schema validation passed, analysing manifest components.')
                MainExampleGenerator.__validate_manifest(record)
            else:
                print('The record {} was successfully validated against schema {}.'.format(
                    os.path.basename(record.get(Constants.SYS_ID, 'no id')),
                    os.path.basename(path)
                ))
        else:
            print('Failed record id: {}'.format(record.get(Constants.SYS_ID, 'No id found')))

    @staticmethod
    def __validate_manifest(manifest: dict):
        for record in manifest.get(Constants.MANIFEST_REF_DATA, list()):
            kind = record.get(Constants.SYS_KIND)
            path = MainExampleGenerator.__get_schema_path(kind)
            MainExampleGenerator.__validate_one(path, record)
        for record in manifest.get("MasterData", list()):
            kind = record.get(Constants.SYS_KIND)
            path = MainExampleGenerator.__get_schema_path(kind)
            MainExampleGenerator.__validate_one(path, record)
        data = manifest.get('Data')
        if data is not None:
            MainExampleGenerator.__validate_manifest_wpc(data)

    @staticmethod
    def __validate_manifest_wpc(data: dict):
        record = data.get('WorkProduct')
        if record is not None:
            kind = record.get(Constants.SYS_KIND)
            path = MainExampleGenerator.__get_schema_path(kind)
            MainExampleGenerator.__validate_one(path, record)
        for record in data.get('WorkProductComponents', list()):
            kind = record.get(Constants.SYS_KIND)
            path = MainExampleGenerator.__get_schema_path(kind)
            MainExampleGenerator.__validate_one(path, record)
        for record in data.get('Datasets', list()):
            kind = record.get(Constants.SYS_KIND)
            path = MainExampleGenerator.__get_schema_path(kind)
            MainExampleGenerator.__validate_one(path, record)

    @staticmethod
    def __get_schema_path(kind: str) -> str:
        entity = kind.split(':')[2].split(Constants.SEPARATOR_UNESCAPED)[-1]
        paths = Utility.find_files(Constants.GENERATED_FOLDER, Constants.SCHEMA_ROOT, entity + '.*')
        if len(paths) > 0:
            return paths[0]
        else:
            exit('Error: kind {} did not resolve into an OSDU canonical kind.'.format(kind))

    @staticmethod
    def __extract_entity_name(arguments, kind):
        if arguments.e is not None:
            entity = arguments.e.split('.')[0]
        else:
            entity = kind.split(':')[2].split(Constants.SEPARATOR_UNESCAPED)[-1]
        return entity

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
            for record in manifest.get(MainExampleGenerator.MANIFEST_REF_DATA, list()):
                cleaned = self.__replace_curly_variables(record)
                validator = ExampleValidator(schema, cleaned)
                is_ok = validator.validate()
                if not is_ok:
                    print(MainExampleGenerator.VAL_ERROR.format(entity))

    @staticmethod
    def __replace_curly_variables(schema: dict) -> dict:
        as_string = json.dumps(schema)
        as_string = as_string.replace('{{NAMESPACE}}', Constants.SRN_NAMESPACE_PREFIX)
        as_string = as_string.replace('{{LEGAL_TAG}}', 'SomeLegalTag')
        as_string = as_string.replace('{{DATA_OWNERS_GROUP}}', 'data-owners@osdu.com')
        as_string = as_string.replace('{{DATA_VIEWERS_GROUP}}', 'everybody@osdu.com')
        as_string = as_string.replace('{{ISO_3166_ALPHA_2_CODE}}', 'US')
        result = json.loads(as_string)
        # now handle surrogate-key
        MainExampleGenerator.__handle_surrogate_keys_dict(result)
        return result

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
        if key == 'Datasets':
            et = 'dataset--AnyDataset'
            sid = ':'.join([Constants.SRN_NAMESPACE_PREFIX, et, relation, ''])
            result = sid
        elif key == 'Components':
            et = 'work-product-component--AnyWorkProductComponent'
            sid = ':'.join([Constants.SRN_NAMESPACE_PREFIX, et, relation, ''])
            result = sid
        return result

    @staticmethod
    def __all_entities():
        paths = Utility.find_files(Constants.GENERATED_FOLDER, Constants.SCHEMA_ROOT)  # all .json
        entities = list()
        for path in paths:
            schema = Utility.load_json(path)
            if isinstance(schema, dict):
                if schema.get(Constants.PROPERTIES, dict()).get(Constants.SYS_ID) is not None:
                    entities.append(path)
                else:
                    kind = schema.get(Constants.X_SCHEMA_SOURCE, '')
                    if kind.startswith('osdu:wks:Manifest'):
                        entities.append(path)
        return sorted(entities)

    @staticmethod
    def __selected_entities(csv: str) -> list:
        es = csv.split(',')
        result = list()
        for entity in es:
            paths = Utility.find_files(Constants.GENERATED_FOLDER, Constants.SCHEMA_ROOT, entity + '.*')
            if len(paths) > 0:
                result.extend(paths)
            else:
                paths = Utility.find_files(Constants.GENERATED_FOLDER, Constants.SCHEMA_ROOT, entity + '*')
                result.extend(paths)
        return result


class SelfContainedSchema(object):
    DEF = 'definitions'
    TO_BE_CLEANED = ['$id', Constants.LICENSE_KEY]

    def __init__(self, schema: dict, fragments: dict):
        dp = os.path.join(Constants.SCHEMA_ROOT, *Constants.ER_FOLDER, Constants.DEPENDENCIES)
        self.dependencies = Utility.load_json(dp)
        self.fragments = fragments
        self.schema = schema
        self.definitions = dict()

    def create(self) -> dict:
        schema = self.__clean(self.schema, is_main=True)
        schema = self.__create_self_contained_schema_dict(schema)
        definitions = schema.get(self.DEF, dict())
        for name, fragment in self.definitions.items():
            definitions[name] = fragment
        if len(definitions) > 0:
            schema[self.DEF] = definitions
        return schema

    def __create_self_contained_schema_dict(self, schema: dict) -> dict:
        for key, value in schema.items():
            if isinstance(value, dict):
                self.__create_self_contained_schema_dict(value)
            elif isinstance(value, list):
                self.__create_self_contained_schema_array(value)
            elif isinstance(value, str) and key == Constants.D_REF:
                d_ref = value.split('/')[-1]
                self.__get_fragment(d_ref)
                schema[key] = self.__json_to_definition(d_ref)
        return schema

    def __create_self_contained_schema_array(self, schema: list):
        for item in schema:
            if isinstance(item, dict):
                self.__create_self_contained_schema_dict(item)
            elif isinstance(item, list):
                self.__create_self_contained_schema_array(item)

    def __json_to_definition(self, d_ref: str) -> str:
        fragment = self.__key_to_kind(d_ref)
        return Constants.HASH_DEFINITIONS + fragment

    def __get_fragment(self, d_ref):
        key = self.__key_to_kind(d_ref)
        fragment = self.fragments.get(key)
        if fragment is None:  # not yet cached
            paths = Utility.find_files(Constants.GENERATED_FOLDER, Constants.SCHEMA_ROOT, d_ref.split('/')[-1])
            if len(paths) > 0:
                fragment = Utility.load_json(paths[0])
                fragment = self.__clean(fragment)
                self.fragments[key] = fragment
                self.__create_self_contained_schema_dict(fragment)
            else:
                fragment = self.schema.get(self.DEF, dict()).get(key)
                assert (fragment is not None)
                return
        self.definitions[key] = fragment

    @staticmethod
    def __clean(schema: dict, is_main=False) -> dict:
        scratch = schema
        for key in SelfContainedSchema.TO_BE_CLEANED:
            if key in scratch:
                del scratch[key]
        if not is_main:
            del scratch['$schema']
        return scratch

    def __key_to_kind(self, d_ref: str) -> str:
        key = d_ref.split('/')[-1]
        key = key.replace(Constants.JSON_EXTENSION, '')
        dep = self.dependencies.get(key)
        if dep is not None:
            return dep[Constants.SYS_KIND]
        return d_ref


class ReferenceValueExamples(object):
    INITIALIZED = False
    EXAMPLE = dict()
    UOM = dict()

    def __init__(self):
        pass  # static

    @staticmethod
    def initialize():
        if not ReferenceValueExamples.INITIALIZED and Constants.REFERENCE_VALUES_REPO:
            folder = 'Manifests/reference-data'.split('/')
            path = os.path.join(Constants.REFERENCE_VALUES_REPO, *folder)
            files = Utility.find_files(directory_parts=None, root=path, search_expression='*.json')
            for file in files:
                ReferenceValueExamples.__parse_one_file(file)
        ReferenceValueExamples.INITIALIZED = True

    @staticmethod
    def __parse_one_file(file: str):
        et = os.path.basename(file).split('.')[0]
        manifest = Utility.load_json(file)
        if manifest:
            items = manifest.get(MainExampleGenerator.MANIFEST_REF_DATA, list())
            for item in items:
                iid = item.get(Constants.SYS_ID).replace(Constants.MANIFEST_SRN_NAMESPACE,
                                                         Constants.SRN_NAMESPACE_PREFIX)
                if et not in ReferenceValueExamples.EXAMPLE:
                    ReferenceValueExamples.EXAMPLE[et] = dict()
                if et != 'UnitOfMeasure':
                    ReferenceValueExamples.EXAMPLE[et]['default'] = iid
                    break
                else:
                    ReferenceValueExamples.__built_uom_references(et, item, iid)

    @staticmethod
    def __built_uom_references(et: str, item: dict, iid: str):
        um = item.get('data', dict()).get('UnitDimensionName')
        if um and um not in ReferenceValueExamples.EXAMPLE[et]:
            ReferenceValueExamples.EXAMPLE[et][um] = iid
            pr = item.get(Constants.SYS_DATA, dict()).get('PersistableReference')
            name = item.get(Constants.SYS_DATA, dict()).get('Code')
            ReferenceValueExamples.UOM[um] = {Constants.SYS_ID: iid,
                                              'persistableReference': pr,
                                              'name': name}
            if 'default' not in ReferenceValueExamples.EXAMPLE[et] and um == 'length':
                ReferenceValueExamples.EXAMPLE[et]['default'] = iid


class ExampleGenerator(object):
    basic_types = ['number', Constants.STRING, 'integer', 'boolean']
    EMAIL_PATTERN = '^[a-zA-Z0-9_+&*-]+(?:\\.[a-zA-Z0-9_+&*-]+)*@(?:[a-zA-Z0-9-]+\\.)+[a-zA-Z]{2,7}$'
    ALPHA2_PATTERN = '^[A-Z]{2}$'
    CHECKSUM_PATTERN = '^[0-9a-fA-F]{32}$'

    def __init__(self, schema, schema_id, all_properties=None, sub_schema_stack=None):
        self.meta_items = list()
        ReferenceValueExamples.initialize()
        if all_properties:
            self.all_properties = all_properties
        else:
            self.all_properties = list()
        if sub_schema_stack:
            self.sub_schema_stack = sub_schema_stack
        else:
            self.sub_schema_stack = list()
        self.__where_we_have_been = list()
        self.__schema = schema
        self.__schema_id = schema_id
        self.__definitions = dict()
        self.__make_definitions_dictionary()

    def __make_definitions_dictionary(self):
        if isinstance(self.__schema, dict) and SelfContainedSchema.DEF in self.__schema:
            for key, definition in self.__schema[SelfContainedSchema.DEF].items():
                self.__definitions[key] = definition

    def generate(self):
        example = dict()
        schema = self.__schema.get(Constants.PROPERTIES)
        if schema is not None:
            self.__generate_recursive(example, '', schema)
        self.__adjust_kind(example)
        self.__update_meta(example)
        if 'Manifest' in example.get(Constants.SYS_KIND, ''):
            self.__post_process_manifest(example)
        return example

    def __update_meta(self, example: dict):
        if 'meta' in example:
            example['meta'] = self.meta_items

    def __adjust_kind(self, example: dict):
        entity = self.__schema_id.split(os.path.sep)[-1]
        parts = entity.split('.')
        if len(parts) >= 4:
            sem_version = '.'.join(parts[-4:-1])  # .json removed
            kind_parts = example[Constants.SYS_KIND].split(':')
            kind_parts[-1] = sem_version
            example[Constants.SYS_KIND] = ':'.join(kind_parts)

    def de_schema(self):
        schema = list()
        for prp in self.all_properties:
            if 'kind' in prp and 'path' in prp and (prp['key'].startswith('.data.') or prp['key'].startswith('.Data.')):
                schema.append({'kind': prp['kind'], 'path': prp['key'][6:]})
        return {'kind': self.__schema_id, 'schema': schema}

    def property_list(self):
        p_l = list()
        last_sub_schema = ''
        for prp in self.all_properties:
            typ = prp[Constants.TYPE]
            if 'subSchema' in prp:
                ss = prp['subSchema']
            else:
                ss = ''
            if ss != last_sub_schema and ss != '':
                k = self.__strip_last_property(prp['key'])
                l_i = '\t'.join([k, ss, ''])
                if l_i not in p_l:
                    p_l.append(l_i)
                last_sub_schema = ss
            k = self.__keep_last_property(prp['key'])
            if ss == '':
                ss = [k]
            else:
                ss = [ss, k]
            ss = '|'.join(ss)
            p_l.append('\t'.join([prp['key'], typ, ss]))
        return p_l

    @staticmethod
    def __strip_last_property(key):
        parts = key.split('.')
        stripped = '.'.join(parts[0:len(parts) - 1])
        return stripped

    @staticmethod
    def __keep_last_property(key):
        parts = key.split('.')
        stripped = parts[len(parts) - 1]
        return stripped

    @staticmethod
    def __get_typed_example(d_ref, p_type, p_example):
        if isinstance(p_type, dict) and Constants.TYPE in p_type:
            p_type = p_type[Constants.TYPE]
        if p_type == Constants.STRING:
            if isinstance(p_example, str):
                return p_example
            elif isinstance(p_example, list) and isinstance(p_example[0], str):
                return p_example[0]
        elif p_type == 'number':
            if isinstance(p_example, list):
                v = p_example[0]
            else:
                v = p_example
            try:
                v = float(v)
            except ValueError as err:
                print('Error converting example value: {}'.format(err))
                v = -123.0
            return v
        elif p_type == 'integer':
            return int(p_example)
        elif p_type == 'boolean':
            return bool(p_example)
        if d_ref and (isinstance(p_example, dict) or isinstance(p_example, list)):
            return p_example
        return p_example  # for single type $ref

    def __get_definition_by_ref(self, reference):
        ref = reference.replace('#/definitions/', '')
        if ref in self.__definitions:
            return self.__definitions[ref]
        else:
            return None

    @staticmethod
    def __reference_from_pattern(pattern: str, uom_hint: Union[str, None]):
        if pattern.startswith(Constants.SRN_NAMESPACE_PREFIX_P) and pattern.endswith('$'):
            reference = ExampleGenerator.__reference_from_relationship_pattern(pattern, uom_hint)
        elif pattern == ExampleGenerator.EMAIL_PATTERN:
            reference = 'someone@company.com'
        elif pattern == ExampleGenerator.ALPHA2_PATTERN:
            reference = 'US'
        elif pattern == ExampleGenerator.CHECKSUM_PATTERN:
            reference = 'd41d8cd98f00b204e9800998ecf8427e'
        elif '|' in pattern and pattern.startswith('^') and pattern.endswith('$'):
            pattern = pattern.replace('^(', '').replace(')$', '').replace('^', '').replace('$', '')
            reference = pattern.split('|')[0]
        else:
            reference = 'pattern {}'.format(pattern)
        return reference

    @staticmethod
    def __reference_from_relationship_pattern(pattern: str, relationship_hint: Union[list, None]) -> str:
        if pattern == Constants.ANY_KIND_PATTERN:
            return '{}:{}:{}:0.0.0'.format(Constants.SRN_NAMESPACE_PREFIX, 'source_name',
                                           'group_type' + Constants.SEPARATOR_UNESCAPED + 'IndividualType')
        gt, ty = ExampleGenerator.__handle_pattern_wildcards(relationship_hint)
        reference = ExampleGenerator.__try_find_a_reference_value(gt, ty)
        if reference is None:
            entity = 'SomeUnique{}ID'.format(ty)
            if 'work-product' in gt or 'file' in gt:
                entity = ty + '-911bb71f-06ab-4deb-8e68-b8c9229dc76b'
            reference = '{}:{}{}{}:{}:'.format(Constants.SRN_NAMESPACE_PREFIX,
                                               gt, Constants.SEPARATOR_UNESCAPED, ty, entity)
        return reference

    @staticmethod
    def __handle_pattern_wildcards(relationship_hint: Union[list, None]) -> Tuple[str, str]:
        gt = 'any-group-type'
        ty = 'AnyIndividualType'
        if relationship_hint is not None and len(relationship_hint) > 0:
            for rel in relationship_hint:
                if Constants.GROUP_TYPE_LABEL in rel:
                    gt = rel.get(Constants.GROUP_TYPE_LABEL)
                    gt = gt.replace('*', 'Any')
                if Constants.ENTITY_TYPE_LABEL in rel:
                    ty = rel.get(Constants.ENTITY_TYPE_LABEL)
                    ty = ty.replace('*', 'Any')
                    if ty.count('Any') > 1 and ty.endswith('Any'):
                        ty = ty[:-3]
            ty = ExampleGenerator.__improve_type_name(gt, ty)
        return gt, ty

    @staticmethod
    def __improve_type_name(gt, ty):
        if ty == 'AnyIndividualType' and gt != 'any-group-type':
            ty = 'Any'
            for p in gt.split('-'):
                ty += p.title()
        return ty

    def __auto_generate_simple_property(self, schema_fragment, key):
        if 'oneOf' in schema_fragment:
            idx = min(len(schema_fragment['oneOf']), 1)
            s_fragment = schema_fragment['oneOf'][idx]
        else:
            s_fragment = schema_fragment
        if Constants.TYPE in s_fragment:
            typ = s_fragment[Constants.TYPE]
        else:
            return ''
        # is there an example in the schema?
        if Constants.EXAMPLE in s_fragment:
            drf = Constants.D_REF in s_fragment
            simple = self.__get_typed_example(drf, typ, s_fragment[Constants.EXAMPLE])
        elif 'default' in s_fragment:
            simple = s_fragment['default']
        else:
            if typ == 'number':
                simple = 12345.6
                self.__handle_meta_candidates(key, s_fragment.get(Constants.OSDU_FOR_TAG))
            elif typ == 'integer':
                simple = 2
            elif typ == 'boolean':
                simple = True
            elif typ == Constants.ARRAY:
                no = s_fragment.get('minItems', 1)
                sv = self.__auto_generate_simple_property(s_fragment[Constants.ITEMS], key)
                simple = [sv] * no
            elif typ == Constants.OBJECT:
                simple = {'Object': 'Object Value'}
            else:  # string
                simple = self.__auto_generate_simple_string_property(key, s_fragment)

        return simple

    def __auto_generate_simple_string_property(self, key, s_fragment):
        if Constants.PATTERN in s_fragment:
            pattern = s_fragment[Constants.PATTERN]
            relationship_hints = s_fragment.get(Constants.OSDU_RELATIONSHIP)
            simple = self.__reference_from_pattern(pattern, relationship_hints)
        elif Constants.ENUM in s_fragment:
            simple = s_fragment[Constants.ENUM][0]
        elif Constants.TITLE in s_fragment:
            simple = 'Example ' + s_fragment[Constants.TITLE]
        elif Constants.FORMAT in s_fragment:
            fmt = s_fragment[Constants.FORMAT]
            if fmt == 'date-time':
                simple = '2020-02-13T09:13:15.55Z'
            else:
                simple = '2020-02-13'
        else:
            kps = key.split('.')
            k = kps[len(kps) - 1].replace('[]', '')
            simple = 'Example ' + k
        return simple

    @staticmethod
    def __is_base_type_array_item(schema_fragment):
        if isinstance(schema_fragment, dict) and \
                Constants.TYPE in schema_fragment and Constants.ITEMS in schema_fragment and \
                schema_fragment[Constants.TYPE] == Constants.ARRAY and Constants.TYPE in \
                schema_fragment[Constants.ITEMS] and schema_fragment[Constants.ITEMS][Constants.TYPE] in \
                ExampleGenerator.basic_types:
            return True
        return False

    @staticmethod
    def __is_array_array_item(schema_fragment) -> bool:
        if isinstance(schema_fragment, dict) and \
                Constants.TYPE in schema_fragment and Constants.ITEMS in schema_fragment and \
                schema_fragment[Constants.TYPE] == Constants.ARRAY and Constants.TYPE in \
                schema_fragment[Constants.ITEMS] and Constants.ARRAY in \
                schema_fragment[Constants.ITEMS][Constants.TYPE]:
            return True
        return False

    @staticmethod
    def __is_object_type_array_item(schema_fragment) -> bool:
        if isinstance(schema_fragment, dict) and \
                Constants.TYPE in schema_fragment and Constants.ITEMS in schema_fragment and \
                schema_fragment[Constants.TYPE] == Constants.ARRAY and \
                Constants.TYPE in schema_fragment[Constants.ITEMS] and \
                schema_fragment[Constants.ITEMS][Constants.TYPE] == 'object':
            if Constants.PROPERTIES in schema_fragment[Constants.ITEMS]:
                return isinstance(schema_fragment[Constants.ITEMS][Constants.PROPERTIES], dict)
            else:
                print('Error: missing array item object properties {}'.format(schema_fragment.get(Constants.TITLE,
                                                                                                  'Untitled property')))
        return False

    @staticmethod
    def __is_object_type_array_all_of_item(schema_fragment) -> bool:
        if isinstance(schema_fragment, dict) and Constants.ITEMS in schema_fragment and \
                Constants.ALL_OF in schema_fragment[Constants.ITEMS]:
            return True
        return False

    @staticmethod
    def __get_value_type_format(schema_fragment):
        v_t = ''
        if isinstance(schema_fragment, dict):
            fmt = ''
            if Constants.TYPE in schema_fragment:
                v_t = schema_fragment[Constants.TYPE]
            if Constants.FORMAT in schema_fragment:
                fmt = schema_fragment[Constants.FORMAT]
            if fmt == 'int64' and (v_t == 'integer' or v_t == 'number'):
                v_t = 'long'
            elif fmt.startswith('date') and v_t == Constants.STRING:
                v_t = 'datetime'
        return v_t

    def __generate_recursive(self, example: dict, key: str, schema_fragment):
        if isinstance(schema_fragment, str) and schema_fragment == 'object':
            self.__merge_example(example, key.replace('.type', ''), {}, schema_fragment)
        elif isinstance(schema_fragment, dict):
            done, val = self.__try_extract_example(example, key, schema_fragment)
            if done:  # do not pollute with further dump defaults
                return
            self.__generate_recursive_example(example, key, schema_fragment, val)

    @staticmethod
    def __is_deprecated(schema_fragment) -> bool:
        if isinstance(schema_fragment, dict):
            description = schema_fragment.get(Constants.DESCRIPTION)
            if description is not None and description.startswith('DEPRECATED'):
                return True
        return False

    def __generate_recursive_example(self, example: dict, key: str, schema_fragment, val):
        if self.__is_deprecated(schema_fragment):
            return
        if 'allOf' in schema_fragment or 'oneOf' in schema_fragment or 'anyOf' in schema_fragment:
            self.__generate_all_any_one_of(example, key, schema_fragment)
        elif 'const' in schema_fragment:
            val = schema_fragment['const']
            self.__merge_example(example, key, val, Constants.STRING)
        elif Constants.PROPERTIES in schema_fragment:
            for p_k, value in schema_fragment[Constants.PROPERTIES].items():
                self.__generate_recursive(example, key + '.' + p_k, value)
        elif Constants.TYPE in schema_fragment and schema_fragment[Constants.TYPE] in self.basic_types:
            val = self.__auto_generate_simple_property(schema_fragment, key)
            v_type = self.__get_value_type_format(schema_fragment)
            self.__merge_example(example, key, val, v_type)
        elif self.__is_base_type_array_item(schema_fragment):
            self.__generate_simple_array(example, key, schema_fragment, val)
        elif self.__is_array_array_item(schema_fragment):
            for p_k, value in schema_fragment.items():
                self.__generate_recursive(example, key + '[]', value)
        elif self.__is_object_type_array_item(schema_fragment):
            self.__generate_array(example, key, schema_fragment)
        elif self.__is_object_type_array_all_of_item(schema_fragment):
            self.__generate_all_any_one_of(example, key + '[]', schema_fragment.get(Constants.ITEMS, dict()))
        else:
            self.__generate_process_dictionary(example, key, schema_fragment)

    def __generate_all_any_one_of(self, example, key: str, schema_fragment):
        if 'allOf' in schema_fragment:
            for part in schema_fragment['allOf']:
                self.__generate_recursive(example, key, part)
        elif 'oneOf' in schema_fragment or 'anyOf' in schema_fragment:
            if 'oneOf' in schema_fragment:
                what = 'oneOf'
            else:
                what = 'anyOf'
            idx = min(len(schema_fragment[what]), 1)
            self.__generate_recursive(example, key, schema_fragment[what][idx])

    def __try_extract_example(self, example: dict, key: str, schema_fragment):
        done = False
        if Constants.EXAMPLE in schema_fragment:
            val = schema_fragment[Constants.EXAMPLE]
            is_d_ref = Constants.D_REF in schema_fragment or (Constants.ITEMS in schema_fragment
                                                              and Constants.D_REF in schema_fragment[Constants.ITEMS])
            val = self.__get_typed_example(is_d_ref, schema_fragment, val)
            if val is not None:
                v_type = self.__get_value_type_format(schema_fragment)
                self.__merge_example(example, key, val, v_type)
                done = True  # do not pollute with further dump defaults
        else:
            val = None
        return done, val

    def __generate_process_dictionary(self, example: dict, key: str, schema_fragment):
        for p_k, value in schema_fragment.items():
            if p_k == Constants.D_REF:
                if value not in self.__where_we_have_been:
                    self.__generate_d_ref(example, key, value)
            elif p_k == Constants.ITEMS:  # array
                if Constants.D_REF in value:
                    v = value[Constants.D_REF]
                    if v not in self.__where_we_have_been:
                        self.__generate_d_ref(example, key + '[]', v)
            else:
                self.__generate_recursive(example, key + '.' + p_k, value)

    def __generate_array(self, example: dict, key: str, schema_fragment):
        if Constants.PROPERTIES not in schema_fragment[Constants.ITEMS]:  # this is an empty object
            self.__generate_simple_array(example, key, schema_fragment, [dict()])
            return
        for p_k, value in schema_fragment[Constants.ITEMS][Constants.PROPERTIES].items():
            v_type = self.__get_value_type_format(value)
            k = '{}[].{}'.format(key, p_k)
            if v_type == '':
                self.__generate_recursive(example, key + '.' + p_k, value)
            elif v_type == Constants.OBJECT:
                self.__generate_recursive(example, k, value)
            elif v_type == Constants.ARRAY and \
                    value.get(Constants.ITEMS, dict()).get(Constants.TYPE, '') == Constants.OBJECT:
                self.__generate_array(example, k, value)
            elif v_type == Constants.ARRAY and \
                    value.get(Constants.ITEMS, dict()).get(Constants.D_REF, '') != '':
                self.__generate_d_ref(example, k + '[]', value.get(Constants.ITEMS, dict()).get(Constants.D_REF, ''))
            else:
                val = self.__auto_generate_simple_property(schema_fragment[Constants.ITEMS][Constants.PROPERTIES][p_k],
                                                           k)
                self.__merge_example(example, k, val, v_type)

    def __generate_simple_array(self, example: dict, key: str, schema_fragment, val):
        v_type = ''
        if Constants.TYPE in schema_fragment[Constants.ITEMS]:
            v_type = self.__get_value_type_format(schema_fragment[Constants.ITEMS])
            val = self.__get_typed_example(Constants.D_REF in schema_fragment[Constants.ITEMS], schema_fragment, val)
        if val is None:
            min_items = schema_fragment.get('minItems', 1)
            val = self.__auto_generate_simple_property(schema_fragment[Constants.ITEMS], key + '[]')
            val = [val] * min_items
        self.__merge_example(example, key, val, v_type)

    @staticmethod
    def __get_sub_schema(value):
        parts = value.split('/')
        if len(parts) == 3:
            return parts[len(parts) - 1]
        else:
            return None

    def __generate_d_ref(self, example: dict, key: str, value):
        self.__where_we_have_been.append(value)
        s_f = self.__get_definition_by_ref(value)
        ss = self.__get_sub_schema(value)
        if ss:
            self.sub_schema_stack.append(ss)
        self.__generate_recursive(example, key, s_f)
        self.__where_we_have_been.pop()
        if ss:
            self.sub_schema_stack.pop()

    def __make_de_schema(self, v_type, key_string):
        item = dict()
        item['key'] = key_string
        item[Constants.TYPE] = v_type
        k = key_string.replace('.Data.', '')
        if k.endswith('[]'):
            if k.count('[]') == 1:
                item['kind'] = '[]' + v_type
                item['path'] = k.replace('[]', '')
            # else  ignore, nexted arrays are not supported
        elif '[]' not in k:
            item['kind'] = v_type
            item['path'] = k
        if len(self.sub_schema_stack) > 0:
            item['subSchema'] = self.sub_schema_stack[len(self.sub_schema_stack) - 1]
        self.all_properties.append(item)

    def __merge_example(self, example: dict, key_string: str, in_value, v_type=''):
        self.__make_de_schema(v_type, key_string)
        value = in_value
        if v_type is not None and v_type == 'string' and not isinstance(in_value, list):
            value = str(in_value)
        d = example
        keys = key_string.split('.')
        for i in range(1, len(keys)):
            key = keys[i]
            if len(key) > 0:
                if key.endswith('[]'):
                    nested = key.count('[]')
                    k = key.replace('[]', '')
                    if i < len(keys) - 1:
                        d = self.__add_an_array_if_required(k, d)
                    else:
                        self.__merge_nested_array(d, k, nested, value)
                    continue
                elif key not in d:
                    d = self.__merge_add_dict(keys, key, i, d, value)
                d = d[key]

    @staticmethod
    def __add_an_array_if_required(k, d):
        if k not in d:
            d[k] = list()
            d[k].append(dict())
        d = d[k][0]
        return d

    @staticmethod
    def __merge_nested_array(d: dict, k: str, nested: int, value):
        arr = [value] * nested
        if k not in d or len(d[k]) == 0:
            d[k] = arr

    @staticmethod
    def __merge_add_dict(keys, key, i, d, value):
        if i == len(keys) - 1:
            if key.endswith('[]'):
                k = key.replace('[]', '')
                d[k] = [value]
            else:
                if isinstance(d, list):
                    d = d[0]
                d[key] = value
        elif isinstance(d, list):
            d = d[0]
            if key not in d:
                d[key] = dict()
        else:
            d[key] = dict()
        return d

    @classmethod
    def __try_find_a_reference_value(cls, gt: str, ty: str) -> Union[str, None]:
        if gt == Constants.REFERENCE_DATA_GROUP_TYPE and ty in ReferenceValueExamples.EXAMPLE and \
                'default' in ReferenceValueExamples.EXAMPLE[ty]:
            return ReferenceValueExamples.EXAMPLE[ty]['default'] + ':'
        return None

    def __handle_meta_candidates(self, key: str, for_hint: str):
        if for_hint is not None and for_hint.startswith('UOM:'):
            key = key.replace('.data.', '')
            um = for_hint.split(':')[-1]
            uom = ReferenceValueExamples.UOM.get(um, ReferenceValueExamples.UOM.get('length'))
            if uom:
                found = False
                for m_item in self.meta_items:
                    if m_item['persistableReference'] == uom['persistableReference']:
                        m_item['propertyNames'].append(key)
                        found = True
                        break
                if not found:
                    self.meta_items.append({Constants.SYS_KIND: 'Unit',
                                            'name': uom['name'],
                                            'persistableReference': uom['persistableReference'],
                                            'unitOfMeasureID': uom[Constants.SYS_ID] + ':',
                                            'propertyNames': [key]})

    @staticmethod
    def __post_process_manifest(example: dict):
        wpc_key = 'surrogate-key:wpc-id-1'
        file_key = 'surrogate-key:file-1'
        artefact_key = 'surrogate-key:file-2'
        example['Data']['WorkProduct'][Constants.SYS_ID] = 'surrogate-key:wp-id-1'
        example['Data']['WorkProduct'][Constants.SYS_DATA]['Components'] = [wpc_key]
        example['Data']['WorkProductComponents'][0][Constants.SYS_ID] = wpc_key
        example['Data']['WorkProductComponents'][0][Constants.SYS_DATA]['DatasetIDs'] = [file_key]
        example['Data']['WorkProductComponents'][0][Constants.SYS_DATA]['Artefacts'][0]['ResourceID'] = artefact_key
        example['Data']['Datasets'][0][Constants.SYS_ID] = file_key
        example['Data']['Datasets'].append(copy.deepcopy(example['Data']['Datasets'][0]))
        example['Data']['Datasets'][1][Constants.SYS_ID] = artefact_key


class WorkedExamples(object):
    """This class is responsible to create an inventory of example records and README.md.
    The records are then subject to validation"""
    INVENTORY_JSON = 'WorkedExamplesInventory.json'
    README = 'README.md'
    RECORDS = 'records'
    READMES = 'readmes'
    INVENTORY = None
    INVENTORY_PATH = os.path.join(*Constants.WORKED_EXAMPLES_FOLDER, INVENTORY_JSON)

    def __init__(self):
        self.kinds = dict()
        self.mds = list()
        self.__get_all_mds()
        self.__get_all_json()
        Utility.save_json(self.kinds, self.INVENTORY_PATH, sort_keys=True)

    def __get_all_mds(self):
        files = Utility.find_files(Constants.WORKED_EXAMPLES_FOLDER, Constants.SCHEMA_ROOT, self.README)  # all README
        self.mds = files

    def __get_all_json(self):
        files = Utility.find_files(Constants.WORKED_EXAMPLES_FOLDER, Constants.SCHEMA_ROOT)  # all .json
        for file in files:
            js = Utility.load_json(file)
            if isinstance(js, dict):
                kind = js.get(Constants.SYS_KIND)
                self.__add_to_kind_dictionary(kind, file)

    def __add_to_kind_dictionary(self, kind: Union[str, None], file: str):
        if kind is not None:
            if kind not in self.kinds:
                self.kinds[kind] = {self.RECORDS: [], self.READMES: []}
            md = self.__find_md_for_file(file)
            self.kinds[kind][self.RECORDS].append(file)
            if md is not None and md not in self.kinds[kind][self.READMES]:
                self.kinds[kind][self.READMES].append(md)

    def __find_md_for_file(self, file: str) -> Union[str, None]:
        result = None
        path = os.path.dirname(file)
        while path is not None:
            md = os.path.join(path, self.README)
            if md in self.mds:
                return md
            path = os.path.dirname(path)
        return result

    def get_jsons_to_validate(self) -> list:
        result = list()
        for k, v in self.kinds.items():
            result.extend(v[self.RECORDS])
        return result

    @staticmethod
    def get_worked_examples(kind: str, ref_path: str) -> list:
        result = list()
        if WorkedExamples.INVENTORY is None:
            if not os.path.isfile(WorkedExamples.INVENTORY_PATH):
                WorkedExamples()
            WorkedExamples.INVENTORY = Utility.load_json(WorkedExamples.INVENTORY_PATH)
        if kind in WorkedExamples.INVENTORY:
            readmes = WorkedExamples.INVENTORY[kind].get(WorkedExamples.READMES)
            for r in readmes:
                title = WorkedExamples.__get_readme_title(r)
                to_wex = pathlib.Path(os.path.relpath(r, os.path.dirname(ref_path))).as_posix()
                l = '* Link to worked examples in context &rarr; [Topic: {}]({})'.format(title, to_wex)
                result.append(l)
        return result

    @staticmethod
    def __get_readme_title(md_path: str) -> str:
        with open(md_path) as f:
            content = f.readlines()
        for line in content:
            if line.startswith('#'):
                return line[1:].strip()
        return ''


class ExampleValidator(object):
    def __init__(self, schema: dict, record: dict):
        self.schema = schema
        self.record = record

    def validate(self) -> bool:
        try:
            jsonschema.validate(self.record, self.schema)
            return True
        except jsonschema.ValidationError as err:
            print(err)
            return False
        except jsonschema.exceptions.SchemaError as err:
            print('Schema error: {}'.format(err))
            return False


if __name__ == '__main__':
    MainExampleGenerator()
