import jsonschema
from Scripts.Constants import Constants
from Scripts.Logger import Logger


class ExampleValidator(object):
    __KNOWN_ERRORS = [ # __KNOWN_ERRORS are tuples of record_path and startswith error message
        ("data.TubularComponentMaterialTypeID", "'namespace:reference-data--MaterialType:Water:' does not match"),
        ("data.SurveyToolTypeID", "'Example Type of the Survey Tool' does not match")
    ]
    __GJ_FEATURES = ['AnyCrsFeatureCollection', 'FeatureCollection']
    __FRAGMENT_KIND = 'Kind'
    __KIND_SCHEMA_DICT = {}

    def __init__(self, schema: dict, record: dict, suppress_known_errors=False, context=''):
        self.schema = schema
        self.record = record
        self.__fragments = {}
        self.__context = context
        self.__suppress_known_errors = suppress_known_errors
        self.__scan_for_geo_json_extensions(self.record)

    def validate(self) -> bool:
        validator = jsonschema.Draft7Validator(self.schema)
        messages = []
        for err in validator.iter_errors(self.record):
            self.__process_error(err, messages)
        for kind, fragments in self.__fragments.items():
            if schema := ExampleValidator.__KIND_SCHEMA_DICT.get(kind):
                validator = jsonschema.Draft7Validator(schema)
                for fragment in fragments:
                    for err in validator.iter_errors(fragment):
                        self.__process_error(err, messages)

        for msg in messages:
            Logger.log_error_or_warning(msg)
        return len(messages) == 0

    def __process_error(self, err: jsonschema.ValidationError, messages: list[str]):
        msg = err.message
        path = []
        for part in err.path:
            path.append(f'[{part}]' if isinstance(part, int) else str(part))
        record_path = '.'.join(path).replace('.[', '[')
        if self.__add_message(msg, record_path):
            messages.append(f'{self.__context}... problem: {msg} path:{record_path}')

    def __add_message(self, msg: str, record_path: str) -> bool:
        if not self.__suppress_known_errors:
            return True  # always add
        for known_path, known_problem in ExampleValidator.__KNOWN_ERRORS:
            if msg.startswith(known_problem) and known_path == record_path:
                return False
        return True

    def __scan_for_geo_json_extensions(self, item):
        if isinstance(item, dict):
            for k,v in item.items():
                if k == Constants.TYPE and v in self.__GJ_FEATURES:
                    self.__fish_geo_json_properties(item)
                else:
                    self.__scan_for_geo_json_extensions(v)
        elif isinstance(item, list):
            for one in item:
                self.__scan_for_geo_json_extensions(one)

    def __fish_geo_json_properties(self, geo_gson: dict):
        for feature in geo_gson.get(Constants.GEO_JSON_FEATURES, []):
            if kind := feature.get(Constants.PROPERTIES, {}).get(ExampleValidator.__FRAGMENT_KIND):
                fragments = self.__fragments.get(kind, [])
                fragments.append(feature.get(Constants.PROPERTIES))
                self.__fragments[kind] = fragments

    def geo_json_properties_fragments(self) -> dict:
        return self.__fragments

    @staticmethod
    def geo_json_properties_schemas() -> dict:
        return ExampleValidator.__KIND_SCHEMA_DICT

    @staticmethod
    def initialize_geo_json_property_schemas(kind_schema_dict: dict):
        ExampleValidator.__KIND_SCHEMA_DICT = kind_schema_dict