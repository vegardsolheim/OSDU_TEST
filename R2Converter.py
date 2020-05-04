import json
import argparse
from OsduSchemaComposer import Constants, Utility


class R2Converter(object):
    """Convert R2 schema definitions and strip them of shared resources."""
    R2 = ['R2']
    STD = [
        "ResourceID",
        "ResourceTypeID",
        "ResourceHomeRegionID",
        "ResourceHostRegionIDs",
        "ResourceObjectCreationDateTime",
        "ResourceVersionCreationDateTime",
        "ResourceCurationStatus",
        "ResourceLifecycleStatus",
        "ResourceSecurityClassification",
        "Data"
    ]
    SKIP = ['required', 'additionalProperties']
    FLATTEN = ['GroupTypeProperties', 'IndividualTypeProperties']  # ExtensionProperties are added back in composition

    def __init__(self):
        parser = argparse.ArgumentParser(
            description="Convert.")
        parser.add_argument('-e', type=str,
                            help='The entity name to compose (must match a file name with the same name); '
                                 'no argument: generate all schemas',
                            default=None)
        arguments = parser.parse_args()
        if arguments.e:
            files = Utility.find_files(self.R2, Constants.SCHEMA_ROOT, '{}.json'.format(arguments.e))
        else:
            files = Utility.find_files(self.R2, Constants.SCHEMA_ROOT)
        for file in files:
            schema = Utility.load_json(file)
            concrete = self.__is_concrete(schema)
            if concrete:
                t = 'Concrete'
                schema = self.__strip_common(schema)
            else:
                t = 'Abstract'
            if schema is None:
                print('{} not converted.'.format(file))
            else:
                target = Utility.get_target_path(file, Constants.AUTHORING_FOLDER[0])
                print('{}: {}\n          {}'.format(t, file, target))
                Utility.save_json(schema, target)
        pass

    @staticmethod
    def __strip_common(schema):
        result = dict()
        for key, value in schema.items():
            if key == 'properties':
                result[key] = dict()
                if 'Data' in schema[key]:
                    composed = list() # the existing compositions via "allOf"
                    properties = dict() # individual properties
                    required = list() # any required items in properties
                    if 'properties' not in schema[key]['Data']:
                        print('Error: no properties in Data block.')
                        return None
                    data = schema[key]['Data']['properties']
                    keys = data.keys()
                    for group in R2Converter.FLATTEN:
                        if group in keys:
                            # loop over all properties in the group
                            if 'properties' in schema[key]['Data']['properties'][group]:
                                if 'required' in schema[key]['Data']['properties'][group]:
                                    required.extend(schema[key]['Data']['properties'][group]['required'])
                                for k, v in data[group]['properties'].items():
                                    properties[k] = v
                            elif 'allOf'in schema[key]['Data']['properties'][group]:
                                for part in schema[key]['Data']['properties'][group]['allOf']:
                                    if '$ref' in part:
                                        composed.append(part)
                                    elif 'type' in part and part['type'] == 'object' and 'properties' in part:
                                        for k, v in part['properties'].items():
                                            properties[k] = v
                                    elif 'type' in part and part['type'] == 'array' and 'items' in part:
                                        composed.append(part)
                                    else:
                                        print('Error: unexpected allOf member: {}'.format(json.dumps(part)))
                    if len(composed) > 0: # add "allOf" only if necessary
                        result.pop(key)  # delete properties
                        if len(properties) > 0:
                            properties_block = {'type': 'object', 'properties': properties}
                            if len(required) > 0:
                                properties_block['required'] = required
                            composed.append(properties_block)
                        result['allOf'] = composed
                    else:
                        result[key] = properties
                        if len(required) > 0:
                            result['required'] = required
            else:
                if key not in R2Converter.SKIP:
                    result[key] = value
        return result

    @staticmethod
    def __is_concrete(schema):
        if isinstance(schema, dict) and 'properties' in schema:
            prp = schema['properties']
            concrete = True
            keys = prp.keys()
            for expected in R2Converter.STD:
                concrete = concrete and expected in keys
                if not concrete:  # give up
                    return False
            return concrete
        return False


if __name__ == '__main__':
    R2Converter()
