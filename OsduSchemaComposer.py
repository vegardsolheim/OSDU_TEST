import json
import os
import copy
import fnmatch
import argparse


class Constants(object):

    SCHEMA_ROOT = os.path.abspath(os.path.dirname(__file__))
    TEMPLATE = 'Template.json'
    TEMPLATES_FOLDER = ['Templates']
    GENERATED_FOLDER = ['Generated']
    AUTHORING_FOLDER = ['Authoring']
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
    EMPTY_OBJECT = {"type": "object",
                    "properties": {
                    }
                    }

    def __init__(self):
        pass


class Utility(object):
    """Utility methods find, load and write JSON files."""

    def __init__(self):
        pass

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
    def find_files(directory_parts=None, root=os.path.abspath(__file__)):
        """Find all JSON files in optional sub-path components and root"""
        wildcard = '*.json'
        found = list()
        if directory_parts is None:
            directory_parts = []
        path = Utility.__get_root_path(root)
        for part in directory_parts:
            path = os.path.join(path, part)
        for root, dirs, files in os.walk(path):
            for one_file in fnmatch.filter(files, wildcard):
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
            exit('Error loading JSON {}: {}'.format(path, str(err)))

    @staticmethod
    def save_json(schema, path):
        "Save a JSON schema to a file given as path"
        with open(path, "w") as text_file:
            json.dump(schema, text_file, sort_keys=False, indent=2)

    @staticmethod
    def get_relative_path(path, base_path=Constants.SCHEMA_ROOT):
        """Given a base_path, obtain a relative path"""
        return os.path.relpath(path, base_path)

    @staticmethod
    def get_target_path(path, top_path):
        rel_path = Utility.get_relative_path(path)
        parts = rel_path.split(os.sep)
        parts[0] = os.path.abspath(top_path)
        target = os.path.join(*parts)
        return target


class EntityInfo(object):
    def __init__(self):
        self.group_type_folder = None
        self.group_type = None
        self.entity_type = None
        self.version = None
        self.description = None
        self.title = None

    def is_ok(self):
        return self.group_type is not None and \
               self.group_type_folder is not None and \
               self.entity_type is not None and \
               self.version is not None and \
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
        # load template and abstract resources
        self.schema = Utility.load_json(self.__get_template_path(Constants.TEMPLATE))
        self.resources = Utility.load_json(self.__get_template_path(Constants.RESOURCES))

        if arguments.e is not None:
            path = self.__get_path(arguments.e)
            all_files = [path]
        else:
            all_files = Utility.find_files(Constants.AUTHORING_FOLDER, Constants.SCHEMA_ROOT)

        for path in all_files:
            self.raw_schema = Utility.load_json(path)
            self.entity_info = self.__get_entity_info(self.raw_schema, path)
            if not self.entity_info.is_ok():
                exit('Essential properties are missing in the schema.')
            self.__customize()
            self.__add_resources()
            self.__merge_data()

            target = Utility.get_target_path(path, Constants.GENERATED_FOLDER[0])
            os.makedirs(os.path.dirname(target), exist_ok=True)
            Utility.save_json(self.schema, target)
            print('Generated: {}'.format(Utility.get_relative_path(target)))
        pass

    def __customize(self):
        schema_as_string = json.dumps(self.schema)
        schema_as_string = schema_as_string.replace('$$group-type-folder$$', self.entity_info.group_type_folder)
        schema_as_string = schema_as_string.replace('$$EntityType$$', self.entity_info.entity_type)
        schema_as_string = schema_as_string.replace('$$version$$', str(self.entity_info.version))
        self.schema = json.loads(schema_as_string, encoding='utf-8')
        self.schema['description'] = self.entity_info.description

    def __add_resources(self):
        data = self.schema['properties']['Data']
        self.schema['properties'].pop('Data')

        for key, resource in self.resources['properties'].items():
            self.schema['properties'][key] = resource
        # take care of the required properties
        for required in self.resources['required']:
            self.schema['required'].append(required)

        # adjust group type and fix it
        self.schema['properties']['GroupType']['enum'] = [self.entity_info.group_type]
        self.schema['properties']['GroupType']['default'] = self.entity_info.group_type
        self.schema['properties']['Data'] = data
        pass

    def __merge_data(self):
        try:
            required_properties = []
            for group in ['GroupTypeProperties', 'IndividualTypeProperties', 'ExtensionProperties']:
                if group in self.raw_schema['properties']:
                    self.schema['properties']['Data']['properties'][group] = self.raw_schema['properties'][group]
                    required_properties.append(group)
                else:
                    self.schema['properties']['Data']['properties'][group] = Constants.EMPTY_OBJECT
            self.schema['properties']['Data']['required'] = required_properties
        except KeyError as err:
            exit('Unexpected schema error: {}'.format(str(err)))

    @staticmethod
    def __get_path(name):
        if not name.endswith('.json'):
            name += '.json'
        path = Utility.find_file(name, Constants.AUTHORING_FOLDER, Constants.SCHEMA_ROOT)
        if path is None:
            exit('Error no file for entity with name {} found.'.format(name))
        return path

    @staticmethod
    def __get_template_path(name):
        if not name.endswith('.json'):
            name += '.json'
        path = Utility.find_file(name, directory_parts=Constants.TEMPLATES_FOLDER, root=Constants.SCHEMA_ROOT)
        if path is None:
            exit('Error no file for entity with name {} found.'.format(name))
        return path

    @staticmethod
    def __get_entity_info(schema, path):
        if isinstance(schema, dict) and '$id' in schema:
            ei = EntityInfo()
            did = schema['$id']
            #   "$id": "https://schema.osdu.opengroup.org/json/smds/master-data/Wellbore/1",
            parts = did.split('/')
            l = len(parts)
            if l < 3:
                exit('Unexpected schema id: {}.'.format(did))
            ei.entity_type = parts[l-2]
            ei.group_type_folder = parts[l-3]
            ei.group_type = ei.group_type_folder
            version = parts[l-1]
            try:
                ei.version = int(version)
                if ei.group_type not in Constants.GROUP_TYPES:
                    exit('Invalid group-type {} for {}.'.format(ei.group_type, ei.entity_type))
            except ValueError as err:
                exit('Invalid version {} for {}.'.format(parts[l-1], ei.entity_type))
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
            exit('Invalid entity type schema in {}'.format(path))


if __name__ == '__main__':
    OsduSchemaComposer()