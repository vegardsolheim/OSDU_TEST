import os.path

import jsonschema
from Scripts.Constants import Constants
from Scripts.Logger import Logger
from Scripts.Utility import Utility


class ExampleValidator(object):
    __KNOWN_ERRORS = []
    __GJ_FEATURES = ['AnyCrsFeatureCollection', 'FeatureCollection']
    __FRAGMENT_KIND = 'Kind'
    __KIND_SCHEMA_DICT = {}
    __ACT_ID = 'ActivityTemplateID'
    __PARAMS = 'Parameters'
    __KNOWN_ERROR_CONFIG_PATH = str(os.path.join(Constants.SCHEMA_UPGRADE_RESOURCES_FOLDER,
                                                 Constants.SCHEMA_UPGRADE_KNOWN_ERRORS))

    @staticmethod
    def load_known_errors():
        path = ExampleValidator.__KNOWN_ERROR_CONFIG_PATH
        ExampleValidator.__KNOWN_ERRORS = []
        if content := Utility.load_json(path):
            err_dict = content.get('KnownErrors', {})
            for record_path, error_message in err_dict.items():
                ExampleValidator.__KNOWN_ERRORS.append((record_path, error_message))
        else:
            Logger.log_error_or_warning(f'Error: loading of {Utility.get_relative_path(path, Constants.SCHEMA_ROOT)}'
                                        f'failed. Please check that the file exists and '
                                        f'that the JSON syntax is correct.')

    def __init__(self, schema: dict, record: dict, suppress_known_errors=False, context=''):
        self.schema = schema
        self.record = record
        self.__fragments = {}
        self.__context = context
        self.__suppress_known_errors = suppress_known_errors
        self.__scan_for_geo_json_extensions(self.record)

    def validate(self, context: str) -> bool:
        validator = jsonschema.Draft7Validator(self.schema)
        messages = []
        self.__context = context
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
            for k, v in item.items():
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

    @staticmethod
    def validate_all_activity_templates() -> int:
        """Check Title value consistency between activity parameters and associated ActivityTemplate in the
        Examples/WorkedExamples folders. Returns the number of folders where activities were found.
        Findings are reported as warnings."""
        count = 0
        directories = Utility.find_directories(Constants.WORKED_EXAMPLES_FOLDER, Constants.SCHEMA_ROOT)
        for dir_name in directories:
            path = str(os.path.join(Constants.SCHEMA_ROOT, *Constants.WORKED_EXAMPLES_FOLDER, dir_name))
            count += ExampleValidator.validate_activity_templates(path)
        return count

    @staticmethod
    def validate_activity_templates(path: str) -> int:
        """Check Title value consistency between activity parameters and associated ActivityTemplate in one
        folder. If material to validate was found, return 1, else 0. Findings are reported as warnings."""
        templates = {}
        activities = {}
        for file in Utility.find_files([], path):
            record = Utility.load_json(file)
            if not isinstance(record, dict):
                continue
            kind = record.get(Constants.SYS_KIND, '')
            rid = record.get(Constants.SYS_ID, '')
            parameters = record.get(Constants.SYS_DATA, {}).get('Parameters', [])
            if 'master-data--ActivityTemplate' in kind:
                templates[f'{rid}:'] = parameters  # relationships have a trailing :
            elif parameters:
                if template := record.get(Constants.SYS_DATA, {}).get(ExampleValidator.__ACT_ID):
                    activities[rid] = {ExampleValidator.__ACT_ID: template, ExampleValidator.__PARAMS: parameters}
        for activity, reference in activities.items():
            act_id = reference.get(ExampleValidator.__ACT_ID, '')
            template_parameters = templates.get(act_id, [])
            parameters = reference.get(ExampleValidator.__PARAMS, [])
            context = f'Folder {os.path.basename(path)}, Activity: {activity}, ActivityTemplate: {act_id}'
            ExampleValidator.__check_parameter_consistency(template_parameters, parameters, context)
        return 1 if len(templates) > 0 and len(activities) > 0 else 0

    @staticmethod
    def __check_parameter_consistency(template_parameters: list[dict], parameters: list[dict], context: str):
        if len(template_parameters) == 0:
            return  # template does not exist or is empty - cont do anything sensible with that.
        title_key = Constants.TITLE.title()
        all_t_title_set = set()
        for parameter in parameters:
            if title := parameter.get(title_key):
                found = False
                for t_parameter in template_parameters:
                    if t_title := t_parameter.get(title_key):
                        found = title == t_title or found
                        all_t_title_set.add(t_title)
                ExampleValidator.__report_warning_if_not_found(found, title, list(all_t_title_set), context)

    @staticmethod
    def __report_warning_if_not_found(found, title, all_t_titles, context):
        if not found:
            msg = '\n    ...defined            '.join(all_t_titles)
            Logger.log_error_or_warning(f'Warning: Parameter Title "{title}" '
                                        f'not found in template id: "{context}"'
                                        f'{msg}')
