import json
import os
import copy
import fnmatch
import argparse
import uuid
import re
import pathlib


class Constants(object):
    JSON_EXTENSION = '.json'
    SCHEMA_ROOT = os.path.abspath(os.path.dirname(__file__))
    TEMPLATE = 'Template.json'
    TEMPLATES_FOLDER = ['Templates']
    SCRIPTS_TEMPLATES_FOLDER = ['Templates', '_TemplatesUsedByScripts']
    GENERATED_FOLDER = ['Generated']
    AUTHORING_FOLDER = ['Authoring']
    ER_FOLDER = ['E-R']
    DIAGRAMS_FOLDER = '_diagrams'
    RESOURCES = 'AbstractResource.json'
    GROUP_TYPES = [
        "master-data",
        "work-product",
        "work-product-component",
        "reference-data",
        "data-collection",
        "file",
        "type"
    ]
    ANY_OBJECT = 'AnyObject'
    ANY_GROUP = 'AnyGroupType'
    EMPTY_OBJECT = {"type": "object",
                    "properties": {
                    }
                    }
    DEPENDENCIES = 'DependenciesAndRelationships.json'
    # Pattern related
    PATTERN = 'pattern'
    SRN_NAMESPACE_PREFIX = 'srn:<namespace>:'
    SRN_NAMESPACE_PREFIX_P = '^srn:<namespace>:'
    SLASH_SEPARATOR = '\\/'
    ANY_PATTERN = '[^:]+'
    ANY_GROUP_PATTERN = '[A-Za-z-]+'
    ANY_ENTITY_PATTERN = '[A-Za-z0-9]+'


class Utility(object):
    """Utility methods find, load and write JSON files."""

    @staticmethod
    def find_file(file_name, directory_parts=None, root=os.path.abspath(__file__)):
        """Find a file with a given name in optional sub-path components and root"""
        if directory_parts is None:
            directory_parts = []
        path = Utility.__get_root_path(root)
        for part in directory_parts:
            path = os.path.join(path, part)
        for root, dirs, files in os.walk(path):
            for one_file in fnmatch.filter(files, file_name):
                return os.path.join(root, one_file)
        return None

    @staticmethod
    def find_files(directory_parts=None, root=os.path.abspath(__file__), search_expression='*.json'):
        """Find all JSON files in optional sub-path components and root"""
        found = list()
        if directory_parts is None:
            directory_parts = []
        path = Utility.__get_root_path(root)
        for part in directory_parts:
            path = os.path.join(path, part)
        for root, dirs, files in os.walk(path):
            for one_file in fnmatch.filter(files, search_expression):
                found.append(os.path.join(root, one_file))
        return found

    @staticmethod
    def __get_root_path(root):
        if os.path.isfile(root):
            path = os.path.abspath(os.path.dirname(root))
        else:
            path = root
        return path

    @staticmethod
    def load_json(path):
        """Load a JSON file given as path"""
        try:
            with open(path, "r", encoding='utf-8') as text_file:
                j_obj = json.load(text_file)
            return j_obj
        except json.decoder.JSONDecodeError as err:
            exit('Error loading JSON {}: {}.'.format(path, str(err)))

    @staticmethod
    def save_json(schema, path, sort_keys=False):
        "Save a JSON schema to a file given as path"
        with open(path, "w") as text_file:
            json.dump(schema, text_file, sort_keys=sort_keys, indent=2)

    @staticmethod
    def get_relative_path(path, base_path=Constants.SCHEMA_ROOT):
        """Given a base_path, obtain a relative path"""
        return os.path.relpath(path, base_path)

    @staticmethod
    def get_target_path(path, top_path, sub_folder=None):
        rel_path = Utility.get_relative_path(path)
        parts = rel_path.split(os.sep)
        parts[0] = os.path.abspath(top_path)
        if sub_folder is not None:
            parts[0] = os.path.join(parts[0], sub_folder)
        target = os.path.join(*parts)
        return target

    @staticmethod
    def get_authoring_path(name, exit_on_error=True):
        if name is None:
            return None
        name = Utility.__make_json_extension(name)
        path = Utility.find_file(name, Constants.AUTHORING_FOLDER, Constants.SCHEMA_ROOT)
        if path is None and exit_on_error:
            exit('Error no file for entity with name {} found.'.format(name))
        return path

    @staticmethod
    def get_generated_path(name, exit_on_error=True):
        if name is None:
            return None
        name = Utility.__make_json_extension(name)
        path = Utility.find_file(name, Constants.GENERATED_FOLDER, Constants.SCHEMA_ROOT)
        if path is None and exit_on_error:
            exit('Error no file for entity with name {} found.'.format(name))
        return path

    @staticmethod
    def __make_json_extension(name):
        if name.endswith('[]'):
            name = name.replace('[]', '')
        if not name.endswith(Constants.JSON_EXTENSION):
            if '.' in name:
                name += Constants.JSON_EXTENSION
            else:
                name += '.*' + Constants.JSON_EXTENSION
        return name

    @staticmethod
    def get_template_path(name, script=False):
        if not name.endswith(Constants.JSON_EXTENSION):
            name += Constants.JSON_EXTENSION
        if script:
            dir_parts = Constants.SCRIPTS_TEMPLATES_FOLDER
        else:
            dir_parts = Constants.TEMPLATES_FOLDER
        path = Utility.find_file(name, directory_parts=dir_parts, root=Constants.SCHEMA_ROOT)
        if path is None:
            exit('Error no file for template {} found.'.format(name))
        return path


class EntityInfo(object):
    def __init__(self):
        self.group_type_folder = None
        self.group_type = None
        self.entity_type = None
        self.major_version = None
        self.minor_version = None
        self.patch_version = None
        self.description = None
        self.title = None

    def version(self):
        return '{}.{}.{}'.format(self.major_version, self.minor_version, self.patch_version)

    def entity_version(self):
        return '{}.{}'.format(self.entity_type, self.version())

    def is_ok(self):
        return self.group_type is not None and \
               self.group_type_folder is not None and \
               self.entity_type is not None and \
               self.major_version is not None and \
               self.minor_version is not None and \
               self.patch_version is not None and \
               self.description is not None and \
               self.title is not None


class OsduSchemaComposer(object):
    """Given an entity name, compose a complete OSDU compliant production schema."""

    def __init__(self):
        parser = argparse.ArgumentParser(
            description="Compose a complete OSDU compliant production schema(s).")
        parser.add_argument('-e', type=str,
                            help='The entity name to compose (must match a file name with the same name); '
                                 'no argument: generate all schemas',
                            default=None)
        arguments = parser.parse_args()
        self.assert_file_name_uniqueness()
        self.entity_dependencies = dict()
        self.example_matches = self.__get_fixed_example_matches()
        # load template and abstract resources
        self.schema = dict()
        self.template_schema = Utility.load_json(Utility.get_template_path(Constants.TEMPLATE, True))
        self.resources = Utility.load_json(Utility.get_template_path(Constants.RESOURCES, True))

        self.do_one = arguments.e is not None
        if self.do_one:
            all_files = list()
            for item in arguments.e.split(','):
                all_files.append(Utility.get_authoring_path(item))
        else:
            all_files = Utility.find_files(Constants.AUTHORING_FOLDER, Constants.SCHEMA_ROOT)

        for path in all_files:
            self.raw_schema = Utility.load_json(path)
            self.schema = copy.deepcopy(self.template_schema)
            self.entity_info = self.__get_entity_info(self.raw_schema, path)
            target = Utility.get_target_path(path, Constants.GENERATED_FOLDER[0])
            if not self.entity_info.is_ok():
                exit('Essential properties are missing in the schema: {}'.format(path))
            if self.__chase_dependencies():
                if self.entity_info.entity_type.startswith('Abstract'):
                    self.schema = self.raw_schema  # leave it untouched
                else:
                    self.__customize()
                    self.__add_resources()
                    self.__merge_data()
                self.__test_patterns()
                os.makedirs(os.path.dirname(target), exist_ok=True)
                status = 'Generated'
                Utility.save_json(self.schema, target)
            else:
                status = 'Failed:  '
            print('{} {}'.format(status, Utility.get_relative_path(target)))
        self.__save_dependencies()

    def __save_dependencies(self):
        path = os.path.join(Constants.SCHEMA_ROOT, *Constants.ER_FOLDER, Constants.DEPENDENCIES)
        if self.do_one and os.path.exists(path):  # file exists, merge
            dependencies = self.entity_dependencies  # park
            self.entity_dependencies = Utility.load_json(path)  # load all
            for key, value in dependencies.items():
                self.entity_dependencies[key] = value  # merge freshly processed
        Utility.save_json(self.entity_dependencies, path, sort_keys=True)  # save

    @staticmethod
    def __entity_from_pattern(pattern):
        parts = pattern.replace(Constants.SRN_NAMESPACE_PREFIX_P, '').split(Constants.SLASH_SEPARATOR)
        if len(parts) >= 2:
            group = parts[0]
            if group in [Constants.ANY_GROUP_PATTERN, Constants.ANY_PATTERN]:
                group = Constants.ANY_GROUP
            entity = parts[1]
            if '|' in entity:
                entity = entity.split(':')[0].replace('(', '').replace(')', '').split('|')
            elif entity.startswith(Constants.ANY_ENTITY_PATTERN):
                entity = Constants.ANY_OBJECT
            elif ':' in entity:
                entity = entity.split(':')[0]
            return group, entity
        return None, None

    @staticmethod
    def __get_group_from_entity(entity):
        if not entity.endswith(Constants.JSON_EXTENSION): entity = OsduSchemaComposer.__make_json_extension(entity)
        path = Utility.find_file(entity, Constants.AUTHORING_FOLDER, Constants.SCHEMA_ROOT)
        if path is not None:
            return os.path.basename(os.path.dirname(path))
        return None

    def __chase_dependencies(self):
        my_dependencies = list()
        my_relations = list()
        self.__process(self.raw_schema, my_dependencies, my_relations, self.entity_info.entity_type)
        self.entity_dependencies[self.entity_info.entity_version()] = {'dependencies': my_dependencies,
                                                                       'relations': my_relations,
                                                                       'entity_name': self.entity_info.entity_type,
                                                                       'group': self.entity_info.group_type}
        for dep in my_dependencies:
            path = Utility.get_authoring_path(dep)
            if not os.path.isfile(path):
                print('Error: referencing a non existing schema fragment: {}'.format(dep))
                return False
        return True

    def __process(self, raw, my_dependencies, my_relations, root='root', array=False):
        cardinality = '1'
        if array: cardinality = '*'
        if isinstance(raw, dict):
            if '$ref' in raw:
                self.__process_d_ref(cardinality, my_dependencies, my_relations, raw, root)
            elif Constants.PATTERN in raw and root.endswith('ID'):
                self.__process_pattern(cardinality, my_relations, raw, root)
            else:
                self.__process_items_and_properties(array, my_dependencies, my_relations, raw, root)
        elif isinstance(raw, list):
            for item in raw:
                self.__process(item, my_dependencies, my_relations, root, array=array and root == 'oneOf')

    def __process_items_and_properties(self, array, my_dependencies, my_relations, raw, root):
        for key, value in raw.items():
            if array:
                if key in ['items', 'properties']:  # not interesting sub-structure (JSON schema artefact)
                    k = root
                elif key == 'oneOf':
                    k = key
                else:
                    k = '{}.{}'.format(root, key)  # keep the context
            else:
                k = key
            self.__process(value, my_dependencies, my_relations, k,
                           array or self.__is_array(value) or key == 'items')

    def __process_pattern(self, cardinality, my_relations, raw, root):
        group, entities = self.__entity_from_pattern(raw[Constants.PATTERN])
        if group is None and entities is None:
            exit('Error: pattern for {} does not resolve: {}'.format(root, raw[Constants.PATTERN]))
        if not isinstance(entities, list):
            if entities is None:
                entities = []
            else:
                entities = [entities]
        for entity in entities:
            path_check = Utility.get_authoring_path(entity, False)
            if path_check is None and entity != Constants.ANY_OBJECT:
                print('Error on entity {}, property {}: target entity {} is not defined as schema.'.format(
                    self.entity_info.entity_type, root, entity))
            my_relations.append(
                {'name': root, 'targetGroup': group, 'targetEntity': entity, 'type': 'relation',
                 'cardinality': cardinality})

    def __process_d_ref(self, cardinality, my_dependencies, my_relations, raw, root):
        value = raw['$ref']
        if not value.startswith('#/definitions/'):  # ignore internal references
            parts = value.split('/')
            entity = parts[-1].replace(Constants.JSON_EXTENSION, '')
            group = self.__get_group_from_entity(parts[-1])
            if group is not None:
                if entity not in my_dependencies:
                    my_dependencies.append(entity)
                name = root
                my_relations.append(
                    {'name': name, 'targetGroup': group, 'targetEntity': entity, 'type': 'composition',
                     'cardinality': cardinality})
            else:
                exit('Incorrect schema inclusion reference format: {}.'.format(value))

    @staticmethod
    def __is_array(value):
        if isinstance(value, dict):
            return 'type' in value and value['type'] == 'array'
        return False

    def __customize(self):
        schema_as_string = json.dumps(self.schema)
        schema_as_string = schema_as_string.replace('$$group-type-folder$$', self.entity_info.group_type_folder)
        schema_as_string = schema_as_string.replace('$$EntityType$$', self.entity_info.entity_type)
        schema_as_string = schema_as_string.replace('$$version$$', str(self.entity_info.version()))
        self.schema = json.loads(schema_as_string, encoding='utf-8')
        self.schema['description'] = self.entity_info.description

    def __add_resources(self):
        data = self.schema['properties']['Data']
        self.schema['properties'].pop('Data')

        for key, resource in self.resources['properties'].items():
            self.schema['properties'][key] = resource
        # take care of the required properties
        self.schema['required'] = self.resources['required']
        # adjust group type and fix it
        self.schema['properties']['GroupType']['const'] = self.entity_info.group_type
        self.schema['properties']['ID'][Constants.PATTERN] = self.__set_id_pattern()
        self.schema['properties']['ID']['example'] = self.__set_id_example()
        self.schema['properties']['Kind']['example'] = self.__set_kind_example()
        self.schema['properties']['Data'] = data

    def __merge_data(self):
        try:
            if 'allOf' in self.raw_schema:  # simple, just copy
                self.schema['properties']['Data']['allOf'] = self.raw_schema['allOf']
            else:  # flattened structure - to enable ExtensionProperties, we need to inject an "allOf"
                individuals = {'type': 'object', 'properties': self.raw_schema['properties']}
                if 'required' in self.raw_schema:
                    individuals['required'] = self.raw_schema['required']
                self.schema['properties']['Data']['allOf'].append(individuals)
            extensions = {'type': 'object', 'properties': {'ExtensionProperties': Constants.EMPTY_OBJECT}}
            self.schema['properties']['Data']['allOf'].append(extensions)
        except KeyError as err:
            exit('Unexpected schema error: {}.'.format(str(err)))

    def __set_id_pattern(self):
        return '{}{}\\/{}:{}$'.format(Constants.SRN_NAMESPACE_PREFIX_P, self.entity_info.group_type,
                                      self.entity_info.entity_type, Constants.ANY_PATTERN)

    def __set_id_example(self):
        guid = uuid.uuid5(uuid.NAMESPACE_URL, 'Unique{}/{}'.format(self.entity_info.group_type,
                                                                   self.entity_info.entity_type))  # deterministic guid
        return '{}{}/{}:{}'.format(Constants.SRN_NAMESPACE_PREFIX, self.entity_info.group_type,
                                   self.entity_info.entity_type, guid)

    def __set_kind_example(self):
        return 'authority:namespace:{}:2.7.112'.format(self.entity_info.entity_type)

    def __test_patterns(self):
        patterns = dict()
        self.__find_patterns(self.schema, patterns)
        for pattern, value in patterns.items():
            f = re.compile(pattern)
            n_matches = 0
            n_mismatches = 0
            for ex in self.example_matches:
                matches = f.search(ex)
                if matches:
                    n_matches += 1
                else:
                    n_mismatches += 1
            if n_mismatches == 0 or n_matches == 0:
                print('Warning: no examples matching this pattern: {}'.format(pattern))

    @staticmethod
    def __find_patterns(schema, patterns):
        if isinstance(schema, dict):
            if Constants.PATTERN in schema:
                pattern = schema[Constants.PATTERN]
                patterns[pattern] = {'old': pattern}
            else:
                for key, value in schema.items():
                    OsduSchemaComposer.__find_patterns(value, patterns)
        elif isinstance(schema, list):
            for item in schema:
                OsduSchemaComposer.__find_patterns(item, patterns)

    @staticmethod
    def __get_fixed_example_matches():
        examples = [
            '40dDEB359BF82F91b5d647AdBF4A8CA7',  # MD5 checksum
            'srn:<namespace>:workspace/Workspace:UniqueName-7a7584f2-9a23-5109-b9cd-fa6817d00aa7:911338',
            'authority:namespace:SomeEntity:2.7.112',  # Kind
            'YES', 'NO', 'PLANNED', 'ACTUAL', 'TOPDOWN', 'BOTTOMUP', 'OPENHOLE', 'CASEDHOLE', 'CEMENTEDHOLE',
            'REGULAR', 'DISCRETE', 'SOURCE',
            'XXX'  # matches nothing
        ]
        all_files = Utility.find_files(Constants.AUTHORING_FOLDER, Constants.SCHEMA_ROOT)
        for file in all_files:
            examples.extend(OsduSchemaComposer.__create_entity_ref_examples(file))
        return examples

    @staticmethod
    def __create_entity_ref_examples(file_name):
        entity = os.path.basename(file_name).replace('.json', '').split('.')[0]
        group = os.path.basename(os.path.dirname(file_name))
        guid = uuid.uuid5(uuid.NAMESPACE_URL, '{}/{}'.format(group, entity))  # deterministic guid
        example = '{}{}/{}:UniqueName-{}'.format(Constants.SRN_NAMESPACE_PREFIX, group, entity, guid)
        return [example, example + ':123456', '_invalid_' + example, '_invalid' + example + ':123456']

    @staticmethod
    def __get_entity_info(schema, path):
        if isinstance(schema, dict) and '$id' in schema:
            path = pathlib.Path(path).as_posix()
            ei = EntityInfo()
            did = schema['$id'].replace(Constants.JSON_EXTENSION, '')  # strip extension
            #   "$id": "https://schema.osdu.opengroup.org/json/smds/master-data/Wellbore.1.0.0.json",
            entity_id = did.split('/')[-1]
            group_id = did.split('/')[-2]
            entity_path = path.split('/')[-1].replace(Constants.JSON_EXTENSION, '')
            group_path = path.split('/')[-2]
            if entity_id != entity_path:
                print('Warning: inconsistent entity name in $id ({}) and file name ({}). '
                      'The generated schema will use the file name derived entity.'.format(entity_id, entity_path))
            ei.entity_type = entity_path.split('.')[0]
            if group_id != group_path:
                print('Warning: inconsistent group name in $id ({}) and file name({}). '
                      'The generated schema will use the file name derived group.'.format(group_id, group_path))
            ei.group_type = group_path
            ei.group_type_folder = group_path
            versions = entity_path.split('.')
            try:
                ei.major_version = int(versions[-3])
                ei.minor_version = int(versions[-2])
                ei.patch_version = int(versions[-1])
            except (ValueError, IndexError) as err:
                exit('Error: Invalid version {} for schema in {}. {}'.format(entity_path, path, str(err)))

            # title
            if 'title' in schema:
                ei.title = schema['title']
            else:
                ei.title = ei.entity_type
                print('The title property is missing in the schema: {}'.format(ei.entity_type))
            # description
            if 'description' in schema:
                ei.description = schema['description']
            else:
                ei.description = 'The {} entity. TODO: improve.'.format(ei.entity_type)
                print("The entity's description is missing: {}".format(ei.entity_type))
            return ei
        else:
            exit('Invalid entity type schema in {}.'.format(path))

    @staticmethod
    def assert_file_name_uniqueness():
        all_files = Utility.find_files(Constants.AUTHORING_FOLDER, Constants.SCHEMA_ROOT)
        unique_names = dict()
        for file in all_files:
            entity = os.path.basename(file).split('.')[0]
            if entity not in unique_names:
                unique_names[entity] = list()
            unique_names[entity].append(file)
        unique = True
        for key, value in unique_names.items():
            unique = unique and len(value) == 1
            if len(value) > 1:
                print('Error: {} in {}'.format(key, ', '.join(value)))
        if not unique:
            exit('Error: entities must not exist in multiple folders.')


if __name__ == '__main__':
    OsduSchemaComposer()
