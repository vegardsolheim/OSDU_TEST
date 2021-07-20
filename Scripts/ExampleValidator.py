import jsonschema


class ExampleValidator(object):
    def __init__(self, schema: dict, record: dict):
        self.schema = schema
        self.record = record

    def validate(self) -> bool:
        try:
            jsonschema.validate(self.record, self.schema)
            return True
        except jsonschema.ValidationError as err:
            print(err)
            return False
        except jsonschema.exceptions.SchemaError as err:
            print('Schema error: {}'.format(err))
            return False
