from Scripts.Constants import Constants
from Scripts.Utility import Utility
from Scripts.Logger import Logger


class AllSchemaProperties(object):
    ALL_REPORTS = {}

    @staticmethod
    def reset():
        AllSchemaProperties.ALL_REPORTS = {}

    def __init__(self, schema: dict):
        self.definitions = schema.get('definitions', {})
        self.all_properties = []
        self.all_dictionaries = []
        self.suspicious_properties = []
        self.__traverse_dict(schema, '')

    def __traverse_dict(self, schema: dict, prefix):
        if self.__traverse_properties(schema, prefix):
            return
        items = schema.get(Constants.ITEMS)  # this catches arrays
        if items and isinstance(items, dict):
            n_pfx = f'{prefix}[]'
            self.__traverse_dict(items, n_pfx)
            return
        typ = schema.get(Constants.TYPE)
        if typ and prefix not in self.all_properties:
            self.all_properties.append(prefix)
        cns = schema.get(Constants.CONST)
        if cns and prefix not in self.all_properties:
            self.all_properties.append(prefix)
        if d_ref := schema.get(Constants.D_REF):
            d_schema = self.definitions.get(d_ref.replace(Constants.HASH_DEFINITIONS, ''))
            self.__traverse_dict(d_schema, prefix)
        if all_of := schema.get(Constants.ALL_OF):
            for one in all_of:
                self.__traverse_dict(one, prefix)
        if all_of := schema.get(Constants.ONE_OF):
            for one in all_of:
                self.__traverse_dict(one, prefix)
        if all_of := schema.get('anyOf'):
            for one in all_of:
                self.__traverse_dict(one, prefix)

    def __traverse_properties(self, schema: dict, prefix: str) -> bool:
        prp = schema.get(Constants.PROPERTIES)
        if prp and isinstance(prp, dict):
            for k, v in prp.items():
                n_pfx = f'{prefix}.{k}'
                if isinstance(v, dict):
                    self.__traverse_dict(v, n_pfx)
            return True
        for property_key in [Constants.PATTERN_PROPERTIES, Constants.ADDITIONAL_PROPERTIES]:
            prp = schema.get(property_key)
            if prp and isinstance(prp, dict):
                if prefix not in self.all_dictionaries:
                    self.all_dictionaries.append(prefix)
                return True
        return False

    def scan_record(self, record: dict, path: str):
        self.suspicious_properties = []
        self.__traverse_record(record, '')
        if self.suspicious_properties:
            AllSchemaProperties.ALL_REPORTS[path] = self.suspicious_properties

    def __traverse_record(self, record, prefix: str):
        if isinstance(record, dict):
            for k, v in record.items():
                pfx = f'{prefix}.{k}'
                self.__traverse_record(v, pfx)
        elif isinstance(record, list):
            pfx = f'{prefix}[]'
            for one in record:
                self.__traverse_record(one, pfx)
        elif isinstance(record, int) or isinstance(record, float) or isinstance(record, str) or isinstance(record,
                                                                                                           bool):
            if prefix in self.all_properties or \
                    '.tags.' in prefix or \
                    'data.ExpectedResults' in prefix or \
                    'data.JoltConfigurations' in prefix or \
                    'data.ExtensionProperties' in prefix or \
                    prefix.startswith('.ExtensionProperties') or \
                    'Wgs84Coordinates.features[].properties' in prefix or \
                    'AsIngestedCoordinates.features[].properties' in prefix:
                return
            for dictionary in self.all_dictionaries:
                if prefix.startswith(dictionary):
                    return
            if prefix not in self.suspicious_properties:
                self.suspicious_properties.append(prefix)

    @staticmethod
    def report():
        if AllSchemaProperties.ALL_REPORTS:
            Logger.log_error_or_warning('\nSummary of example records with gratuitous properties:')
            for key in sorted(AllSchemaProperties.ALL_REPORTS.keys()):
                path = key if key == '' else Utility.get_relative_path(key)
                items = [
                    f'Example file with gratuitous properties: {path}',
                    *AllSchemaProperties.ALL_REPORTS[key],
                ]
                Logger.log_error_or_warning('\n...'.join(items))
