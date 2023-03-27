from Scripts.Constants import Constants
from Scripts.Utility import Utility


class ExtractPropertyList(object):
    """Given a reference entity type name/version like XyzType.1.0.0 extract the list of properties
    as defined by the schema. Main deliverable property_data_list."""

    def __init__(self, entity: str):
        self.property_set = set()
        self.path = None
        folders = [*Constants.GENERATED_FOLDER, Constants.REFERENCE_DATA_GROUP_TYPE]
        path = Utility.find_files(folders, Constants.SCHEMA_ROOT, search_expression=f'{entity}*')
        if path is not None and len(path) > 0:
            self.path = path[0]
            self.schema = Utility.load_json(self.path)
            cumulative_name = ' '
            self.__process_schema(self.schema, cumulative_name, ' ')

    def __process_schema(self, schema: dict, cumulative_name: str, parent_type: str):
        if isinstance(schema, dict):
            if 'properties' in schema:
                self.__process_schema_properties(cumulative_name, parent_type, schema)
            elif Constants.TYPE in schema or 'const' in schema:
                self.__process_schema_type(cumulative_name, parent_type, schema)
            elif 'allOf' in schema or 'oneOf' in schema or 'anyOf' in schema:
                self.__process_schema_of(cumulative_name, parent_type, schema)
            elif '$ref' in schema:
                ref_schema = self.__get_referenced_schema(schema['$ref'])
                if len(ref_schema) > 0:
                    parent_type = self.__get_referenced_entity(schema['$ref'])
                    self.__process_schema(ref_schema, cumulative_name, parent_type)

    def __process_schema_of(self, cumulative_name: str, parent_type: str, schema: dict):
        for what_of in ['allOf', 'anyOf', 'oneOf']:
            if what_of in schema:
                for item in schema[what_of]:
                    self.__process_schema(item, cumulative_name, parent_type)

    def __process_schema_type(self, cumulative_name: str, parent_type: str, schema: dict):
        typ = schema.get(Constants.TYPE)
        if typ in Constants.BASE_TYPES or 'const' in schema:
            rel = schema.get(Constants.OSDU_RELATIONSHIP)[0].get(Constants.ENTITY_TYPE_LABEL, "") if \
                schema.get(Constants.OSDU_RELATIONSHIP) else ''
            to_add = f'{cumulative_name}|{typ}|{rel}'
            self.property_set.add(to_add)
        elif typ == 'array':
            items = schema['items']
            self.__process_schema(items, f'{cumulative_name}[]', parent_type)
        elif 'oneOf' in schema or 'anyOf' in schema or 'allOf' in schema:
            self.__process_schema_of(cumulative_name, parent_type, schema)
        elif typ == 'object' and \
                    cumulative_name.startswith(Constants.SYS_DATA) and \
                    cumulative_name != f'{Constants.SYS_DATA}.{Constants.EXTENSION_PROPERTIES}':
            self.property_set.add(f'{cumulative_name}||')

    def __process_schema_properties(self, cumulative_name: str, parent_type: str, schema: dict):
        for key, value in schema['properties'].items():
            p_name = self.__make_cumulative_name(cumulative_name, key)
            self.__process_schema(value, p_name, parent_type)

    @staticmethod
    def __get_referenced_entity(ref: str) -> str:
        parts = ref.split('/')
        if ref.startswith(Constants.HASH_DEFINITIONS):
            return parts[-1]
        else:
            return parts[-1].replace(Constants.JSON_EXTENSION, '')

    def __get_referenced_schema(self, ref: str) -> dict:
        schema = None
        is_definition = ref.startswith(Constants.HASH_DEFINITIONS)
        schema_fragment = ref.split('/')[-1]
        if is_definition:
            schema = self.schema.get('definitions', {}).get(schema_fragment)
        elif path := Utility.get_generated_path(schema_fragment):
            schema = Utility.load_json(path)
        if schema is None:
            schema = {}
        return schema

    @staticmethod
    def __make_cumulative_name(prefix: str, name: str) -> str:
        return name if prefix == ' ' else '.'.join([prefix, name])

    def property_list(self) -> list:
        return sorted(list(self.property_set))

    def property_data_list(self) -> list:
        data_only = [x for x in self.property_set if x.startswith(Constants.SYS_DATA)]
        return sorted(data_only)
