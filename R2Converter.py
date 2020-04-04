import os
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

    def __init__(self):
        parser = argparse.ArgumentParser(
            description="Convert.")
        parser.add_argument('-e', type=str,
                            help='The entity name to compose (must match a file name with the same name); '
                                 'no argument: generate all schemas',
                            default=None)
        arguments = parser.parse_args()
        files = Utility.find_files(self.R2, Constants.SCHEMA_ROOT)
        for file in files:
            schema = Utility.load_json(file)
            concrete = self.__is_concrete(schema)
            if concrete:
                t = 'Concrete'
                schema = self.__strip_common(schema)
            else:
                t = 'Abstract'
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
                    if 'properties' not in schema[key]['Data']:
                        print('oh shit')
                    data = schema[key]['Data']['properties']
                    for k, v in data.items():
                        if k != 'ExtensionProperties':
                            result[key][k] = v
                pass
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
