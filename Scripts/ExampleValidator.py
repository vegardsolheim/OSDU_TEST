import jsonschema
from Scripts.Logger import Logger


class ExampleValidator(object):
    __KNOWN_ERRORS = [
        "Failed validating 'pattern' in schema['properties']['data']['allOf'][3]['properties']['TubularComponentMaterialTypeID']:",
        "Failed validating 'pattern' in schema['properties']['data']['allOf'][3]['properties']['SurveyToolTypeID']:"
    ]

    def __init__(self, schema: dict, record: dict, suppress_known_errors=False):
        self.schema = schema
        self.record = record
        self.__suppress_known_errors = suppress_known_errors

    def validate(self) -> bool:
        try:
            jsonschema.validate(self.record, self.schema)
            return True
        except jsonschema.ValidationError as err:
            if msg := self.__fish_error_hints(str(err)):
                Logger.log_error_or_warning(msg) # short enough to report here
            elif self.__suppress_known_errors:
                return True  # msg is empty, suppress is on, ignore
            else:  # report all
                print(err)
            return False
        except jsonschema.exceptions.SchemaError as err:
            print(f'Schema error: {err}')
            return False

    def __fish_error_hints(self, error_list: str) -> str:
        messages = []
        next_line = False
        prefix = '...'
        for line in error_list.split('\n'):
            if line.startswith('Failed validating'):
                if self.__suppress_known_errors  and line in self.__KNOWN_ERRORS:
                    return ''  # suppress
                messages.append(prefix + line)
            elif line.startswith('On instance:'):
                next_line = True
            elif next_line:
                next_line = False
                messages.append(f'{prefix}On instance: {line}')
        if messages:
            msg = "\n".join(messages)
            return f'...Schema validation errors\n{msg}'
        return ''
