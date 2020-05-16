import argparse
from OsduSchemaComposer import Utility, Constants
import json
import os


class CustomizeTemplate(object):
    ENTITIES = ['ReferenceData', 'Facility', 'Project', 'GenericEntity', 'WorkProductComponent']
    TAGS = ['<ToBeSpecified>Type', '<ToBeSpecified>Project', '<Some>Facility', '<Some>GenericEntity',
            '<ToBeSpecified>']

    def __init__(self):
        parser = argparse.ArgumentParser(
            description="Create a customized schema from a template ready to be authored.")
        parser.add_argument('-e', type=str,
                            help='The template entity name; one of [{}]'.format(', '.join(self.ENTITIES)),
                            default=None)
        parser.add_argument('-n', help='The name of the new entity in the Authoring folder.', default=None)
        arguments = parser.parse_args()
        if not (arguments.e in self.ENTITIES and arguments.n is not None):
            print('Error: -e must be one of [{}] and -n must not be empty.'.format(
                ', '.join(self.ENTITIES)
            ))
            exit(-1)
        template = arguments.e
        name = arguments.n
        path = Utility.get_template_path(template)
        print(path)
        schema = Utility.load_json(path)
        text = json.dumps(schema, indent=2)
        for tag in self.TAGS:
            text = text.replace(tag, name)
        schema_path = path.replace(template + '.json', name + '.json')
        schema_path = schema_path.replace(Constants.TEMPLATES_FOLDER[0], Constants.AUTHORING_FOLDER[0])
        if os.path.isfile(schema_path):
            exit('Error: Schema {} already exists.'.format(schema_path))
        schema = json.loads(text, encoding='utf-8')
        Utility.save_json(schema, schema_path)
        print('Created customized schema {} for authoring here: {}'.format(name, schema_path))


if __name__ == '__main__':
    CustomizeTemplate()