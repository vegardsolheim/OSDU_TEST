import json
import os
import subprocess
import argparse
from typing import Union

from Scripts.Constants import Constants
from Scripts.Logger import Logger, FatalOsduComposerException
from Scripts.Utility import Utility
from Scripts.SchemaUpgradeConfiguration import SchemaUpgradeConfiguration, JoltConfiguration
from Scripts.MainExampleGenerator import MainExampleGenerator, ExampleGeneratorArguments


class SchemaUpgradeConfigurationTester(object):
    COMMAND_FMT = 'java -classpath "_jar/json-migration.jar" org.osdu.Migrate {} {}'
    TEMP = '_temp'

    def __init__(self, entity_version: str):
        self.__errors = []
        spec_files = Utility.find_files([SchemaUpgradeConfiguration.MIGRATION_RESOURCES], Constants.SCHEMA_ROOT,
                                        entity_version + Constants.JSON_EXTENSION)
        if spec_files:
            if configuration := Utility.load_json(spec_files[0]):
                jolt_configuration = JoltConfiguration.from_dict(configuration)
                source_entity_version = Constants.entity_version_from_kind(jolt_configuration.source_kind)
                records = Utility.find_files(Constants.EXAMPLES_FOLDER, Constants.SCHEMA_ROOT,
                                             source_entity_version + Constants.JSON_EXTENSION)
                if records:
                    record = records[0]
                    self.__validate_one(source_entity_version, entity_version, jolt_configuration, record)

    def __validate_one(self, source_entity_version, entity_version, jolt_configuration, record):
        spec_path = os.path.join(Constants.SCHEMA_ROOT, SchemaUpgradeConfiguration.MIGRATION_RESOURCES,
                                 self.TEMP, 'spec.json')
        Utility.save_json(jolt_configuration.jolt_operations, spec_path)
        record = self.__run_tester(spec_path, record)
        self.__validate_dict(record, jolt_configuration.expected_results)
        if not self.__errors:
            self.__validate_against_schema(entity_version, record)
        if self.__errors:
            errors = '\n  '.join(self.__errors)
            Logger.log_error_or_warning(f'Error migrating {source_entity_version}: \n  {errors}')
        if not self.__errors:
            os.remove(spec_path)

    def __run_tester(self, spec_path: str, record_path: str) -> dict:
        sep = ';' if os.name == 'nt' else ':'
        command = self.COMMAND_FMT.format(sep, spec_path, record_path)
        command = self.COMMAND_FMT.format(spec_path, record_path)
        process = subprocess.Popen(command, cwd=Constants.SCHEMA_ROOT, shell=True, stdout=subprocess.PIPE,
                                   stderr=subprocess.PIPE, universal_newlines=True)
        response, errors = process.communicate()
        if errors:
            raise FatalOsduComposerException(f'Migration failed.\n{errors}')

        try:
            record = json.loads(response)
            return record
        except json.decoder.JSONDecodeError as err:
            Logger.log_error_or_warning(f'Error org.osdu.Migrate response is not a JSON record: {str(err)}')
        return {}

    def __validate_dict(self, record: dict, expected_results: dict):
        for key, expected_value in expected_results.items():
            actual_value = record.get(key)
            self.__validate_json_element(key, expected_value, actual_value)

    def __validate_list(self, record: list, expected_results: list):
        for i, expected_value in enumerate(expected_results):
            actual_value = record[i]
            self.__validate_json_element(i, expected_value, actual_value)

    def __validate_json_element(self, key: Union[str, int], expected_value, actual_value):
        if isinstance(expected_value, (str, bool, int, float)):
            if expected_value != actual_value:
                self.__errors.append(f'Error "{key}": expected: {expected_value}; actual: {actual_value}')
        elif isinstance(expected_value, dict):
            self.__validate_dict(actual_value, expected_value)
        elif isinstance(expected_value, list):
            self.__validate_list(actual_value, expected_value)

    def __validate_against_schema(self, entity_version: str, record: dict):
        record_path = os.path.join(Constants.SCHEMA_ROOT, SchemaUpgradeConfiguration.MIGRATION_RESOURCES,
                                   self.TEMP, f'{entity_version}.{Constants.JSON_EXTENSION}')
        Utility.save_json(record, record_path)
        args = ExampleGeneratorArguments()
        args.v = record_path
        errors = MainExampleGenerator(args).get_errors
        if not errors:
            os.remove(record_path)
        else:
            self.__errors.extend(errors)


class SchemaUpgradeConfigurationTesterWrapper(object):
    def __init__(self):
        parser = argparse.ArgumentParser(
            description="Test Schema Upgrade Configurations")
        parser.add_argument('-e', type=str,
                            help='The entity name and version test (must match a file name with the same name).',
                            default=None)
        arguments = parser.parse_args()
        if entity_version := arguments.e:
            SchemaUpgradeConfigurationTester(entity_version)
        else:
            print('No target entity-name.version supplied, example: RockSampleAnalysis.1.1.0')


if __name__ == '__main__':
    SchemaUpgradeConfigurationTesterWrapper()
