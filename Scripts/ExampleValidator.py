import jsonschema
from Scripts.Logger import Logger


class ExampleValidator(object):
    __KNOWN_ERRORS = [ # __KNOWN_ERRORS are tuples of record_path and startswith error message
        ("data.TubularComponentMaterialTypeID", "'namespace:reference-data--MaterialType:Water:' does not match"),
        ("data.SurveyToolTypeID", "'Example Type of the Survey Tool' does not match")
    ]

    def __init__(self, schema: dict, record: dict, suppress_known_errors=False, context=''):
        self.schema = schema
        self.record = record
        self.__context = context
        self.__suppress_known_errors = suppress_known_errors

    def validate(self) -> bool:
        validator = jsonschema.Draft7Validator(self.schema)
        messages = []
        for err in validator.iter_errors(self.record):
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
