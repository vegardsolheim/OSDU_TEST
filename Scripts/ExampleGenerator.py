import os
import copy
import json
from typing import Union, Tuple

from Scripts.Constants import Constants
from Scripts.Logger import Logger
from Scripts.ReferenceValueExamples import ReferenceValueExamples
from Scripts.SelfContainedSchema import SelfContainedSchema


class ExampleGenerator(object):
    basic_types = ['number', Constants.STRING, 'integer', 'boolean']
    EMAIL_PATTERN = '^[a-zA-Z0-9_+&*-]+(?:\\.[a-zA-Z0-9_+&*-]+)*@(?:[a-zA-Z0-9-]+\\.)+[a-zA-Z]{2,7}$'
    ALPHA2_PATTERN = '^[A-Z]{2}$'
    CHECKSUM_PATTERN = '^[0-9a-fA-F]{32}$'
    __DATA = '.data.'
    __GEO_CONTEXT_KIND = 'osdu:wks:AbstractGeoContext:'
    __ONE_OF_EXCEPTIONS = ['AbstractMetaItem', 'AbstractAnyCrsFeatureCollection', 'AbstractFeatureCollection',
                           'AbstractGeoContext', 'AbstractPersistableReference']
    __EMPTY_OBJECTS = [f'data.{Constants.EXTENSION_PROPERTIES}', 'data.DatasetProperties',
                       'data.ReferenceValueMappings', 'data.JoltConfigurations[]', 'data.ExpectedResults',
                       'data.Addresses[].PrimaryContact',  # real mistake
                       ]
    __EXTENSION_PROPERTIES = [Constants.EXTENSION_PROPERTIES,
                              f'.{Constants.EXTENSION_PROPERTIES}', 'features[].properties']
    __WELL_KNOWN_KIND_EXCEPTIONS = ['osdu:wks:master-data--BusinessAssociate:1.0.0',
                                    'osdu:wks:master-data--ConnectedSourceRegistryEntry:',
                                    'osdu:wks:dataset--GenericDataset',
                                    'osdu:wks:reference-data--SchemaUpgradeSpecification:']
    __SUPPRESS_EXAMPLES = ['.data.ResourceSecurityClassification']

    def __init__(self, schema, schema_id, all_properties=None, sub_schema_stack=None):
        self.__schema_kind = schema.get(Constants.X_SCHEMA_SOURCE, '')
        self.__report_warnings = True
        self.one_ofs = []
        self.__get_all_one_ofs(schema, '')
        self.__remove_unnecessary_one_of_examples()
        self.meta_items = {}
        self.example = {}
        for one_of in self.one_ofs:
            self.meta_items[one_of] = []
            self.example[one_of] = {}
        self.__current_one_of = ''
        ReferenceValueExamples.initialize()
        self.all_properties = all_properties or []
        self.sub_schema_stack = sub_schema_stack or []
        self.__where_we_have_been = []
        self.__schema = schema
        self.__schema_id = schema_id
        self.__definitions = {}
        self.__make_definitions_dictionary()

    def __make_definitions_dictionary(self):
        if isinstance(self.__schema, dict) and SelfContainedSchema.DEF in self.__schema:
            for key, definition in self.__schema[SelfContainedSchema.DEF].items():
                self.__definitions[key] = definition

    def generate(self):
        schemas = [self.__schema.get(Constants.PROPERTIES)] \
            if Constants.PROPERTIES in self.__schema \
            else self.__schema.get(Constants.ALL_OF, [])
        for schema in schemas:
            for one_of in self.one_ofs:
                self.__current_one_of = one_of
                example = self.example[self.__current_one_of]
                if schema is not None:
                    self.__generate_recursive(example, '', schema)
                self.__adjust_kind(example)
                self.__update_meta(example)
                self.__current_one_of = ''
                if 'Manifest' in example.get(Constants.SYS_KIND, ''):
                    self.__post_process_manifest(example)
                self.__check_for_empty_objects(example, '')

    def suppress_warnings(self, suppress: bool):
        self.__report_warnings = not suppress

    def __update_meta(self, example: dict):
        if Constants.SYS_META in example:
            example[Constants.SYS_META] = self.meta_items[self.__current_one_of]

    def __adjust_kind(self, example: dict):
        if Constants.SYS_KIND in example:
            entity = self.__schema_id.split(os.path.sep)[-1]
            parts = entity.split('.')
            if len(parts) >= 4:
                sem_version = '.'.join(parts[-4:-1])  # .json removed
                kind_parts = example[Constants.SYS_KIND].split(':')
                kind_parts[-1] = sem_version
                example[Constants.SYS_KIND] = ':'.join(kind_parts)

    def de_schema(self):
        schema = [
            {'kind': prp['kind'], 'path': prp['key'][6:]}
            for prp in self.all_properties
            if 'kind' in prp
               and 'path' in prp
               and (
                       prp['key'].startswith(self.__DATA) or prp['key'].startswith('.Data.')
               )
        ]

        return {'kind': self.__schema_id, 'schema': schema}

    def property_list(self):
        p_l = []
        last_sub_schema = ''
        for prp in self.all_properties:
            typ = prp[Constants.TYPE]
            ss = prp['subSchema'] if 'subSchema' in prp else ''
            if ss not in [last_sub_schema, '']:
                k = self.__strip_last_property(prp['key'])
                l_i = '\t'.join([k, ss, ''])
                if l_i not in p_l:
                    p_l.append(l_i)
                last_sub_schema = ss
            k = self.__keep_last_property(prp['key'])
            ss = [k] if ss == '' else [ss, k]
            ss = '|'.join(ss)
            p_l.append('\t'.join([prp['key'], typ, ss]))
        return p_l

    @staticmethod
    def __keep_last_property(key):
        parts = key.split('.')
        return parts[len(parts) - 1]

    def __get_typed_example(self, key: str, d_ref, p_type, p_example):
        entity = os.path.splitext(os.path.basename(self.__schema_id))[0]
        if isinstance(p_type, dict) and Constants.TYPE in p_type:
            p_type = p_type[Constants.TYPE]
        if p_type == Constants.STRING:
            if isinstance(p_example, str):
                return p_example
            elif isinstance(p_example, list) and isinstance(p_example[0], str):
                return p_example[0]
        elif p_type == 'number':
            v = p_example[0] if isinstance(p_example, list) else p_example
            try:
                unit = ''
                if isinstance(v, str):
                    unit = v.strip().split(' ')[-1]
                    v = v.strip().split(' ')[0]
                v = float(v)
                self.__handle_meta_candidates(key, unit)
            except ValueError as err:
                if self.__report_warnings:
                    Logger.log_error_or_warning(f'Error in {entity}: converting example value: {err}')
                v = -123.0
            return v
        elif p_type == 'integer':
            try:
                return int(p_example)
            except ValueError as err:
                if self.__report_warnings:
                    Logger.log_error_or_warning(f'Error in {entity}: converting example value: {err}')
                return -999
        elif p_type == 'boolean':
            try:
                return bool(p_example)
            except ValueError as err:
                if self.__report_warnings:
                    Logger.log_error_or_warning(f'Error in {entity}: converting example value: {err}')
                return False
        return p_example

    def __get_definition_by_ref(self, reference):
        ref = reference.replace('#/definitions/', '')
        return self.__definitions[ref] if ref in self.__definitions else None

    @staticmethod
    def __reference_from_pattern(pattern: str, uom_hint: Union[str, None]):
        if pattern.startswith(Constants.SRN_NAMESPACE_PREFIX_P) and pattern.endswith('$'):
            return ExampleGenerator.__reference_from_relationship_pattern(
                pattern, uom_hint
            )
        elif pattern == ExampleGenerator.EMAIL_PATTERN:
            return 'someone@company.com'
        elif pattern == ExampleGenerator.ALPHA2_PATTERN:
            return 'US'
        elif pattern == ExampleGenerator.CHECKSUM_PATTERN:
            return 'd41d8cd98f00b204e9800998ecf8427e'
        elif '|' in pattern and pattern.startswith('^') and pattern.endswith('$'):
            pattern = pattern.replace('^(', '').replace(')$', '').replace('^', '').replace('$', '')
            return pattern.split('|')[0]
        else:
            return f'pattern {pattern}'

    @staticmethod
    def __reference_from_relationship_pattern(pattern: str, relationship_hint: Union[list, None]) -> str:
        if pattern == Constants.ANY_KIND_PATTERN:
            return f'{Constants.SRN_NAMESPACE_PREFIX}:source_name:group_type' \
                   f'{Constants.SEPARATOR_UNESCAPED}IndividualType:0.0.0'

        gt, ty = ExampleGenerator.__handle_pattern_wildcards(relationship_hint)
        reference = ExampleGenerator.__try_find_a_reference_value(gt, ty)
        if reference is None:
            entity = f'SomeUnique{ty}ID'
            if 'work-product' in gt or 'file' in gt:
                entity = f'{ty}-911bb71f-06ab-4deb-8e68-b8c9229dc76b'
            reference = f'{Constants.SRN_NAMESPACE_PREFIX}:{gt}{Constants.SEPARATOR_UNESCAPED}{ty}:{entity}:'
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
        if Constants.ONE_OF in schema_fragment:
            idx = min(len(schema_fragment[Constants.ONE_OF]), 1)
            s_fragment = schema_fragment[Constants.ONE_OF][idx]
        else:
            s_fragment = schema_fragment
        if Constants.TYPE in s_fragment:
            typ = s_fragment[Constants.TYPE]
        else:
            return ''
        # is there an example in the schema?
        if Constants.EXAMPLE in s_fragment:
            drf = Constants.D_REF in s_fragment
            simple = self.__get_typed_example(key, drf, typ, s_fragment[Constants.EXAMPLE])
        elif 'default' in s_fragment:
            simple = s_fragment['default']
        elif typ == 'number':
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
            return self.__reference_from_pattern(pattern, relationship_hints)
        elif Constants.ENUM in s_fragment:
            return s_fragment[Constants.ENUM][0]
        elif Constants.FORMAT in s_fragment:
            fmt = s_fragment[Constants.FORMAT]
            return self.__create_example_for_format(fmt)
        elif Constants.TITLE in s_fragment:
            return f'Example {s_fragment[Constants.TITLE]}'
        else:
            kps = key.split('.')
            k = kps[len(kps) - 1].replace('[]', '')
            return f'Example {k}'


    @staticmethod
    def __create_example_for_format(fmt: str) -> str:
        if fmt == 'date-time':
            return '2020-02-13T09:13:15.55Z'
        elif fmt == 'date':
            return '2020-02-13'
        elif fmt == 'time':
            return '11:13:15.55+02:00'
        elif 'email' in fmt:
            return 'James.Jackson@company.com'
        elif 'host' in fmt or fmt == 'ipv4':
            return '192.168.123.132'
        elif fmt == 'ipv6':
            return '2001:0db8:85a3:0000:0000:8a2e:0370:7334'
        elif fmt == 'uri' or fmt == 'iri':
            return 'http://www.ietf.org/rfc/rfc2396.txt'
        elif 'ri-reference' in fmt:
            return 'http://www.example.org/D%C3%BCrst'
        elif 'template' in fmt:
            return 'http://www.example.com/foo{?query,number}'
        elif fmt == 'regex':
            return '^[0-9a-fA-F]{32}'
        return f'Example {fmt}'

    @staticmethod
    def __is_base_type_array_item(schema_fragment):
        return (
                isinstance(schema_fragment, dict)
                and Constants.TYPE in schema_fragment
                and Constants.ITEMS in schema_fragment
                and schema_fragment[Constants.TYPE] == Constants.ARRAY
                and Constants.TYPE in schema_fragment[Constants.ITEMS]
                and schema_fragment[Constants.ITEMS][Constants.TYPE]
                in ExampleGenerator.basic_types
        )

    @staticmethod
    def __is_array_array_item(schema_fragment) -> bool:
        return (
                isinstance(schema_fragment, dict)
                and Constants.TYPE in schema_fragment
                and Constants.ITEMS in schema_fragment
                and schema_fragment[Constants.TYPE] == Constants.ARRAY
                and Constants.TYPE in schema_fragment[Constants.ITEMS]
        )

    def __is_object_type_array_item(self, schema_fragment) -> bool:
        if isinstance(schema_fragment, dict) and \
                Constants.TYPE in schema_fragment and Constants.ITEMS in schema_fragment and \
                schema_fragment[Constants.TYPE] == Constants.ARRAY and \
                Constants.TYPE in schema_fragment[Constants.ITEMS] and \
                schema_fragment[Constants.ITEMS][Constants.TYPE] == 'object':
            if Constants.PROPERTIES in schema_fragment[Constants.ITEMS]:
                return isinstance(schema_fragment[Constants.ITEMS][Constants.PROPERTIES], dict)
            elif self.__report_warnings:
                Logger.log_error_or_warning(
                    'Error: missing array item object properties {}'.format(schema_fragment.get(Constants.TITLE,
                                                                                                'Untitled property')))
        return False

    @staticmethod
    def __is_object_type_array_all_of_item(schema_fragment) -> bool:
        return (
                isinstance(schema_fragment, dict)
                and Constants.ITEMS in schema_fragment
                and Constants.ALL_OF in schema_fragment[Constants.ITEMS]
        )

    @staticmethod
    def __get_value_type_format(schema_fragment):
        v_t = ''
        if isinstance(schema_fragment, dict):
            fmt = ''
            if Constants.TYPE in schema_fragment:
                v_t = schema_fragment[Constants.TYPE]
            if Constants.FORMAT in schema_fragment:
                fmt = schema_fragment[Constants.FORMAT]
            if fmt == 'int64' and v_t in ['integer', 'number']:
                v_t = 'long'
            elif fmt.startswith('date') and v_t == Constants.STRING:
                v_t = 'datetime'
        return v_t

    def __generate_recursive(self, example: dict, key: str, schema_fragment):
        if key in ExampleGenerator.__SUPPRESS_EXAMPLES or self.__is_deprecated(schema_fragment):
            return  # do not populate 'bad guidance' examples or deprecated properties
        if isinstance(schema_fragment, str) and schema_fragment == 'object':
            self.__merge_example(example, key.replace('.type', ''), {}, schema_fragment)
        elif isinstance(schema_fragment, dict):
            done, val = self.__try_extract_example(example, key, schema_fragment)
            if done:  # do not pollute with further auto-generated defaults
                return
            self.__generate_recursive_example(example, key, schema_fragment, val)

    @staticmethod
    def __is_deprecated(schema_fragment) -> bool:
        if isinstance(schema_fragment, dict):
            description = schema_fragment.get(Constants.DESCRIPTION)
            if description is not None and description.startswith(Constants.DEPRECATED):
                return True
        return False

    def __generate_recursive_example(self, example: dict, key: str, schema_fragment, val):
        if self.__is_deprecated(schema_fragment):
            return
        if 'allOf' in schema_fragment or Constants.ONE_OF in schema_fragment or 'anyOf' in schema_fragment:
            self.__generate_all_any_one_of(example, key, schema_fragment)
        elif 'const' in schema_fragment:
            val = schema_fragment['const']
            self.__merge_example(example, key, val, Constants.STRING)
        elif Constants.PROPERTIES in schema_fragment:
            for p_k, value in schema_fragment[Constants.PROPERTIES].items():
                self.__generate_recursive(example, f'{key}.{p_k}', value)
        elif Constants.TYPE in schema_fragment and schema_fragment[Constants.TYPE] in self.basic_types:
            val = self.__auto_generate_simple_property(schema_fragment, key)
            v_type = self.__get_value_type_format(schema_fragment)
            self.__merge_example(example, key, val, v_type)
        elif self.__is_base_type_array_item(schema_fragment):
            self.__generate_simple_array(example, key, schema_fragment, val)
        elif self.__is_array_array_item(schema_fragment):
            for p_k, value in schema_fragment.items():
                self.__generate_recursive(example, f'{key}[]', value)
        elif self.__is_object_type_array_item(schema_fragment):
            self.__generate_array(example, key, schema_fragment)
        elif self.__is_object_type_array_all_of_item(schema_fragment):
            self.__generate_all_any_one_of(example, f'{key}[]', schema_fragment.get(Constants.ITEMS, {}))

        else:
            self.__generate_process_dictionary(example, key, schema_fragment)

    def __generate_all_any_one_of(self, example, key: str, schema_fragment):
        if 'allOf' in schema_fragment:
            for part in schema_fragment['allOf']:
                self.__generate_recursive(example, key, part)
        elif Constants.ONE_OF in schema_fragment or 'anyOf' in schema_fragment:
            what = Constants.ONE_OF if Constants.ONE_OF in schema_fragment else 'anyOf'
            if what == Constants.ONE_OF:
                self.__generate_one_of_varieties(example, key, schema_fragment)
            else:
                idx = min(len(schema_fragment[what]) - 1, 1)
                self.__generate_recursive(example, key, schema_fragment[what][idx])

    def __generate_one_of_varieties(self, example, key: str, schema_fragment: dict):
        if schema_fragment.get(Constants.X_SCHEMA_SOURCE, '').startswith(self.__GEO_CONTEXT_KIND):
            example_list = []
            for one in schema_fragment.get(Constants.ONE_OF, []):
                self.__generate_recursive(example, key, one)
                self.__fish_example(example, key, example_list)
            self.__set_obj_array_example(example, key, example_list)
        else:
            for k, f in self.__one_of_to_pick_one(schema_fragment, key).items():
                self.__generate_recursive(example, key, f)

    @staticmethod
    def __fish_example(example, key: str, example_list: list):
        keys = key.split('.')[1:]
        for k in keys:
            example = example[k.replace('[]', '')] if k.endswith('[]') else example[k]
        example_list.append(copy.deepcopy(example[0]))
        example.clear()
        example.append({})

    @staticmethod
    def __set_obj_array_example(example, key: str, values: list):
        keys = key.split('.')[1:]
        for k in keys:
            example = example[k.replace('[]', '')] if k.endswith('[]') else example[k]
        if isinstance(example, list):
            example.clear()
            example.extend(values)

    @staticmethod
    def __exceptional_one_of(schema_fragment) -> str:
        fragment_kind = schema_fragment.get(Constants.X_SCHEMA_SOURCE, '')
        return next((one for one in ExampleGenerator.__ONE_OF_EXCEPTIONS if one in fragment_kind), '')

    def __one_of_to_pick_one(self, schema_fragment: dict, key: str) -> dict:
        result = {}
        if self.__exceptional_one_of(schema_fragment):
            return self.__pick_fixed_one_of(schema_fragment)
        for one in schema_fragment.get(Constants.ONE_OF, []):
            search_for = self.__current_one_of.split('.')
            if fragment_title := one.get(Constants.TITLE, ''):
                if fragment_title.startswith('GeoJSON ') or fragment_title.startswith('AnyCrsGeoJSON '):
                    return self.__pick_fixed_one_of(schema_fragment)
                if fragment_title in search_for:
                    return one
        return self.__pick_fixed_one_of(schema_fragment)

    @staticmethod
    def __pick_fixed_one_of(schema_fragment: dict) -> dict:
        idx = min(len(schema_fragment[Constants.ONE_OF]) - 1, 1)
        return {'': schema_fragment[Constants.ONE_OF][idx]}

    def __try_extract_example(self, example: dict, key: str, schema_fragment):
        done = False
        if Constants.EXAMPLE in schema_fragment:
            val = schema_fragment[Constants.EXAMPLE]
            is_d_ref = Constants.D_REF in schema_fragment or (Constants.ITEMS in schema_fragment
                                                              and Constants.D_REF in schema_fragment[Constants.ITEMS])
            val = self.__get_typed_example(key, is_d_ref, schema_fragment, val)
            if val is not None:
                self.__handle_meta_candidates(key, schema_fragment.get(Constants.OSDU_FOR_TAG))
                v_type = self.__get_value_type_format(schema_fragment)
                self.__merge_example(example, key, val, v_type)
                done = True  # do not pollute with further dumb defaults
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
                        self.__generate_d_ref(example, f'{key}[]', v)
            else:
                self.__generate_recursive(example, f'{key}.{p_k}', value)

    def __generate_array(self, example: dict, key: str, schema_fragment):
        if Constants.PROPERTIES not in schema_fragment[Constants.ITEMS]:  # this is an empty object
            self.__generate_simple_array(example, key, schema_fragment, [{}])
            return
        for p_k, value in schema_fragment[Constants.ITEMS][Constants.PROPERTIES].items():
            if self.__is_deprecated(value):
                continue
            v_type = self.__get_value_type_format(value)
            k = f'{key}[].{p_k}'
            if v_type == '':
                self.__generate_recursive(example, f'{key}.{p_k}', value)
            elif v_type == Constants.OBJECT:
                self.__generate_recursive(example, k, value)
            elif v_type == Constants.ARRAY and value.get(Constants.ITEMS, {}).get(Constants.TYPE, '') == \
                    Constants.OBJECT:
                self.__generate_array(example, k, value)
            elif v_type == Constants.ARRAY and value.get(Constants.ITEMS, {}).get(Constants.D_REF, '') != '':
                self.__generate_d_ref(example, f'{k}[]', value.get(Constants.ITEMS, {}).get(Constants.D_REF, ''))
            else:
                val = self.__auto_generate_simple_property(schema_fragment[Constants.ITEMS][Constants.PROPERTIES][p_k],
                                                           k)
                self.__merge_example(example, k, val, v_type)

    def __generate_simple_array(self, example: dict, key: str, schema_fragment, val):
        v_type = ''
        if Constants.TYPE in schema_fragment[Constants.ITEMS]:
            v_type = self.__get_value_type_format(schema_fragment[Constants.ITEMS])
            val = self.__get_typed_example(key, Constants.D_REF in schema_fragment[Constants.ITEMS], schema_fragment,
                                           val)
        if val is None:
            min_items = schema_fragment.get('minItems', 1)
            val = self.__auto_generate_simple_property(schema_fragment[Constants.ITEMS], f'{key}[]')
            val = [val] * min_items
        self.__merge_example(example, key, val, v_type)

    @staticmethod
    def __get_sub_schema(value):
        parts = value.split('/')
        return parts[len(parts) - 1] if len(parts) == 3 else None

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
        item = {'key': key_string, Constants.TYPE: v_type}
        k = key_string.replace('.Data.', '')
        if k.endswith('[]'):
            if k.count('[]') == 1:
                item['kind'] = f'[]{v_type}'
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
        if not key_string and isinstance(in_value, dict):
            for k, v in in_value.items():
                d[k] = v
            return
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
                elif i + 1 == len(keys) and isinstance(value, str):
                    # Override values typically initially added by an Abstract fragment (i.e. relationship)
                    # This may not be entirely stable since this is based on the assumption that the abstract
                    # definitions come first and are replaced by the narrower, more detailed example of the
                    # concrete schema.
                    d[key] = value
                d = d[key]

    @staticmethod
    def __add_an_array_if_required(k, d):
        if k not in d:
            d[k] = [{}]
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
                d[key] = {}
        else:
            d[key] = {}
        return d

    @classmethod
    def __try_find_a_reference_value(cls, gt: str, ty: str) -> Union[str, None]:
        if gt == Constants.REFERENCE_DATA_GROUP_TYPE and ty in ReferenceValueExamples.EXAMPLE and \
                'default' in ReferenceValueExamples.EXAMPLE[ty]:
            return ReferenceValueExamples.EXAMPLE[ty]['default'] + ':'
        return None

    def __handle_meta_candidates(self, key: str, for_hint: str):
        if for_hint is not None:
            if for_hint.startswith('UOM:'):
                self.__meta_with_unit_quantity_hint(key, for_hint)
            elif for_hint.startswith('UOM_via_property:'):
                self.__meta_with_unit_relationship(key, for_hint)
            else:
                self.__meta_with_unit_hint(key, for_hint)

    def __meta_with_unit_relationship(self, key: str, for_hint: str):
        key = key.replace(self.__DATA, '').replace('[]', '[0]')
        if 'area' in for_hint.lower():
            uq = 'area'
        elif 'angle' in for_hint.lower():
            uq = 'plane angle'
        else:
            uq = 'length'
        if uom := ReferenceValueExamples.UOM.get(uq):
            self.__add_property_reference_to_meta(key, uom)

    def __add_property_reference_to_meta(self, key: str, uom: dict):
        found = False
        for m_item in self.meta_items[self.__current_one_of]:  # is it already registered ?
            if key in m_item['propertyNames']:
                self.__validate_dimension(key, m_item['persistableReference'], uom['persistableReference'])
                return  # we are done
        for m_item in self.meta_items[self.__current_one_of]:
            if m_item['persistableReference'] == uom['persistableReference']:  # is the unit already in meta?
                m_item['propertyNames'].append(key)
                found = True
                break
        if not found:  # add it to meta[]
            self.meta_items[self.__current_one_of].append(
                {Constants.SYS_KIND: 'Unit', 'name': uom['name'], 'persistableReference': uom['persistableReference'],
                 'unitOfMeasureID': f'{uom[Constants.SYS_ID]}:', 'propertyNames': [key]})

    def __validate_dimension(self, key: str, pr1: str, pr2: str):
        dm1 = json.loads(pr1).get('baseMeasurement', {}).get('ancestry', 'a1')
        dm2 = json.loads(pr2).get('baseMeasurement', {}).get('ancestry', 'a2')
        if dm1 != dm2 and self.__report_warnings:
            entity = os.path.splitext(os.path.basename(self.__schema_id))[0]
            Logger.log_error_or_warning(f'Error in {entity}: property {key}: inconsistent dimensions {pr1}, {pr2}')

    def __meta_with_unit_quantity_hint(self, key, for_hint):
        key = key.replace(self.__DATA, '')
        um = for_hint.split(':')[-1]
        uom = ReferenceValueExamples.UOM.get(um)
        if uom is None:
            entity = os.path.splitext(os.path.basename(self.__schema_id))[0]
            if len(um) > 0 and self.__report_warnings:
                Logger.log_error_or_warning(f'Error in {entity}: {key} uses an x-osdu-frame-of-reference "UOM:{um}"'
                                            f' - no match in UnitQuantity')

            um = 'dimensionless'
            uom = ReferenceValueExamples.UOM.get(um)
        if uom:
            self.__add_property_reference_to_meta(key, uom)

    def __meta_with_unit_hint(self, key, unit_symbol: str):
        key = key.replace(self.__DATA, '')
        if uom := ReferenceValueExamples.UNITS.get(unit_symbol):
            self.__add_property_reference_to_meta(key, uom)

    @staticmethod
    def __post_process_manifest(example: dict):
        wpc_key = 'surrogate-key:wpc-id-1'
        file_key = 'surrogate-key:file-1'
        artefact_key = 'surrogate-key:file-2'
        example['Data']['WorkProduct'][Constants.SYS_ID] = 'surrogate-key:wp-id-1'
        example['Data']['WorkProduct'][Constants.SYS_DATA]['Components'] = [wpc_key]
        example['Data']['WorkProductComponents'][0][Constants.SYS_ID] = wpc_key
        example['Data']['WorkProductComponents'][0][Constants.SYS_DATA]['Datasets'] = [file_key]
        example['Data']['WorkProductComponents'][0][Constants.SYS_DATA]['Artefacts'][0]['ResourceID'] = artefact_key
        example['Data']['Datasets'][0][Constants.SYS_ID] = file_key
        example['Data']['Datasets'].append(copy.deepcopy(example['Data']['Datasets'][0]))
        example['Data']['Datasets'][1][Constants.SYS_ID] = artefact_key

    @staticmethod
    def __strip_last_property(key):
        parts = key.split('.')
        return '.'.join(parts[:-1])

    def __get_all_one_ofs(self, schema_fragment, level: str):
        if isinstance(schema_fragment, dict):
            if ExampleGenerator.__exceptional_one_of(schema_fragment):
                return
            for key, value in schema_fragment.items():
                if key == Constants.ONE_OF:
                    if isinstance(value, list):
                        for one in value:
                            if fragment_title := one.get(Constants.TITLE, ''):
                                if fragment_title.startswith('GeoJSON ') or fragment_title.startswith('AnyCrsGeoJSON '):
                                    return
                                levels = level.split('.') if level else []
                                levels.append(fragment_title)
                                this_level = '.'.join(levels)
                                self.one_ofs.append(this_level)
                                self.__get_all_one_ofs(one, this_level)
                    else:
                        Logger.log_error_or_warning(f'Error: oneOf keyword used as property name {self.__schema_kind}')
                else:
                    self.__get_all_one_ofs(value, level)
        elif isinstance(schema_fragment, list):
            for one in schema_fragment:
                self.__get_all_one_ofs(one, level)

    def __remove_unnecessary_one_of_examples(self):
        if self.one_ofs:
            result = copy.deepcopy(self.one_ofs)
            for one in self.one_ofs:
                for other in self.one_ofs:
                    if other.startswith(one) and one != other and one in result:
                        result.remove(one)
            self.one_ofs = result
        else:
            self.one_ofs = ['']

    def __check_for_empty_objects(self, example: Union[list, dict], prefix: str):
        if isinstance(example, dict):
            pfx = f'{prefix}.' if prefix else prefix
            if example:
                for key, value in example.items():
                    self.__check_for_empty_objects(value, f'{pfx}{key}')
            else:
                if self.__is_this_a_well_known_empty_object(prefix, self.__schema_kind):
                    return
                Logger.log_error_or_warning(f'Error (likely): Empty object in property {prefix}, '
                                            f'kind: {self.__schema_kind}')
        elif isinstance(example, list):
            for item in example:
                self.__check_for_empty_objects(item, f'{prefix}[]')

    @staticmethod
    def __is_this_a_well_known_empty_object(prefix, kind) -> bool:
        if ExampleGenerator.__standard_extensions(prefix):
            return True
        if prefix in ExampleGenerator.__EMPTY_OBJECTS:
            return ExampleGenerator.__well_known_types_with_issues(kind)
        return False

    @staticmethod
    def __standard_extensions(property_prefix: str) -> bool:
        for test in ExampleGenerator.__EXTENSION_PROPERTIES:
            if property_prefix.endswith(test):
                return True
        return False

    @staticmethod
    def __well_known_types_with_issues(kind: str) -> bool:
        for test in ExampleGenerator.__WELL_KNOWN_KIND_EXCEPTIONS:
            if kind.startswith(test):
                return True
        return False
