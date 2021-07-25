import os
from Scripts.Constants import Constants
from Scripts.Utility import Utility
from Scripts.Logger import Logger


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

    def __create_self_contained_schema_dict(self, schema: dict, key='') -> dict:
        for key, value in schema.items():
            if isinstance(value, dict):
                self.__create_self_contained_schema_dict(value, key)
            elif isinstance(value, list):
                self.__create_self_contained_schema_array(value, key)
            elif isinstance(value, str) and key == Constants.D_REF:
                d_ref = value.split('/')[-1]
                self.__get_fragment(d_ref)
                schema[key] = self.__json_to_definition(d_ref)
        return schema

    def __create_self_contained_schema_array(self, schema: list, key):
        for item in schema:
            if isinstance(item, dict):
                self.__check_for_anonymous_objects(item, key)
                self.__create_self_contained_schema_dict(item)
            elif isinstance(item, list):
                self.__create_self_contained_schema_array(item, key)

    def __check_for_anonymous_objects(self, schema: dict, key: str):
        typ = schema.get(Constants.TYPE, '')
        title = schema.get(Constants.TITLE)
        all_any_one_of = key in ['allOf', 'anyOf', 'oneOf']
        if typ == Constants.OBJECT and title is None and all_any_one_of and len(schema) > 1:
            keys = list(schema.keys())
            keys.extend(schema.get(Constants.PROPERTIES, dict()).keys())
            kind = self.schema.get(Constants.X_SCHEMA_SOURCE, 'Kind Error')
            Logger.log_error_or_warning('Warning {}: Anonymous Object with properties: {}'.format(kind, ', '.join(keys)))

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
