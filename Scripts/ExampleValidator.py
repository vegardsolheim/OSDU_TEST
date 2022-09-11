import jsonschema
from Scripts.Logger import Logger


class ExampleValidator(object):
    def __init__(self, schema: dict, record: dict):
        self.schema = schema
        self.record = record

    def validate(self) -> bool:
        try:
            jsonschema.validate(self.record, self.schema)
            return True
        except jsonschema.ValidationError as err:
            msg = self.__fish_error_hints(str(err))
            if msg:
                print(msg)
                Logger.log_error_or_warning(msg)  # short enough to report here
            else:  # report all
                print(err)
            return False
        except jsonschema.exceptions.SchemaError as err:
            print('Schema error: {}'.format(err))
            return False

    @staticmethod
    def __fish_error_hints(error_list: str) -> str:
        messages = []
        next_line = False
        prefix = '...'
        for line in error_list.split('\n'):
            if line.startswith('Failed validating'):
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
