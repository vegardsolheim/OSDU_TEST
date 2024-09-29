import json
import os
import shutil
import subprocess
import argparse
from typing import Union

from Scripts.Constants import Constants
from Scripts.Logger import Logger, FatalOsduComposerException
from Scripts.Utility import Utility
from Scripts.Progress import Progress
from Scripts.SchemaUpgradeConfiguration import SchemaUpgradeConfiguration, JoltConfiguration
from Scripts.MainExampleGenerator import MainExampleGenerator

class SchemaUpgradeConfigurationTester(object):
    __COMMAND_FMT = 'java -classpath "_jar/json-migration.jar" org.osdu.Migrate {} {}'
    __TEMP = SchemaUpgradeConfiguration.TEMP_PATH_NAME
    __VALIDATOR = None
    __KEEP_FILES = os.getenv('KEEP_UPGRADE_FILES')

    def __init__(self, entity_version: str):
        if SchemaUpgradeConfigurationTester.__VALIDATOR is None:
            SchemaUpgradeConfigurationTester.__VALIDATOR = MainExampleGenerator.multi_record_validator()
        self.__errors = len(Logger.ERRORS)
        search_for = entity_version.split(Constants.SEPARATOR_UNESCAPED)[-1]
        spec_files = Utility.find_files([SchemaUpgradeConfiguration.MIGRATION_RESOURCES], Constants.SCHEMA_ROOT,
                                        search_for + Constants.JSON_EXTENSION)
        for file in spec_files:
            group = os.path.basename(os.path.dirname(file))
            et = f'{group}{Constants.SEPARATOR_UNESCAPED}{os.path.basename(os.path.splitext(file)[0])}'
            if et == entity_version:
                self.__load_spec_and_validate(entity_version, file)

    def __load_spec_and_validate(self, entity_version: str, file: str):
        if configuration := Utility.load_json(file):
            group = os.path.basename(os.path.dirname(file))
            jolt_configuration = JoltConfiguration.from_dict(configuration, file)
            source_entity_version = Constants.entity_version_from_kind(jolt_configuration.source_kind)
            search_path = [*Constants.EXAMPLES_FOLDER, group]
            if records := Utility.find_files(search_path, Constants.SCHEMA_ROOT,
                                             source_entity_version + Constants.JSON_EXTENSION):
                record_path = records[0]
                Logger.stage_info_push(entity_version)
                self.__validate_one(entity_version, jolt_configuration, record_path)
                Logger.stage_info_pop()

    @staticmethod
    def reset():
        SchemaUpgradeConfigurationTester.__VALIDATOR = None

    def __validate_one(self, entity_version, jolt_configuration, record_path: str):
        spec_path = os.path.join(Constants.SCHEMA_ROOT, SchemaUpgradeConfiguration.MIGRATION_RESOURCES,
                                 self.__TEMP, 'spec.json')
        Utility.save_json(jolt_configuration.jolt_operations, spec_path)
        self.__errors = len(Logger.ERRORS)
        record = self.__run_tester(spec_path, record_path)
        self.__validate_dict(record, jolt_configuration.expected_results)
        if len(Logger.ERRORS) == self.__errors:
            self.__validate_against_schema(entity_version, record, record_path, spec_path)

    def __run_tester(self, spec_path: str, record_path: str) -> dict:
        # in case we need to include a java classpath, then separator = ';' if os.name == 'nt' else ':'
        command = self.__COMMAND_FMT.format(spec_path, record_path)
        process = subprocess.Popen(command, cwd=Constants.SCHEMA_ROOT, shell=True, stdout=subprocess.PIPE,
                                   stderr=subprocess.PIPE, universal_newlines=True)
        response, errors = process.communicate()
        if errors:
            raise FatalOsduComposerException(f'Schema upgrade failed.\n{errors}')
        try:
            return json.loads(response)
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
                Logger.log_error_or_warning(f'Upgrade error "{key}": expected: {expected_value}; '
                                            f'actual: {actual_value}')
        elif isinstance(expected_value, dict):
            self.__validate_dict(actual_value, expected_value)
        elif isinstance(expected_value, list):
            self.__validate_list(actual_value, expected_value)

    def __validate_against_schema(self, entity_version: str, record: dict, source_path: str, spec_path: str):
        record_path = os.path.join(Constants.SCHEMA_ROOT, SchemaUpgradeConfiguration.MIGRATION_RESOURCES,
                                   self.__TEMP, f'{entity_version}.upgrade_record{Constants.JSON_EXTENSION}')
        Utility.save_json(record, record_path, sort_keys=True)
        context = Utility.get_relative_path(record_path, Constants.SCHEMA_ROOT)
        SchemaUpgradeConfigurationTester.__VALIDATOR.validate_record_path(record_path, context)
        had_errors = SchemaUpgradeConfigurationTester.__VALIDATOR.had_validation_errors
        if had_errors or self.__KEEP_FILES is not None:
            source_record = Utility.load_json(source_path)
            source_path = str(os.path.join(Constants.SCHEMA_ROOT, SchemaUpgradeConfiguration.MIGRATION_RESOURCES,
                                           self.__TEMP, f'{entity_version}.source_record{Constants.JSON_EXTENSION}'))
            Utility.save_json(source_record, source_path, sort_keys=True)
            target_path = str(os.path.join(Constants.SCHEMA_ROOT, SchemaUpgradeConfiguration.MIGRATION_RESOURCES,
                                           self.__TEMP, f'{entity_version}.jolt_spec{Constants.JSON_EXTENSION}'))
            shutil.move(spec_path, target_path)
        else:  # remove the successful files
            os.remove(spec_path)
            os.remove(record_path)


class SchemaUpgradeTester(object):
    def __init__(self, configuration: SchemaUpgradeConfiguration, test_all=True):
        for entity_version in configuration.entity_versions_to_upgrade:
            if test_all or configuration.new_in_milestone(entity_version):
                SchemaUpgradeConfigurationTester(entity_version)
            Progress.increment_schema_upgrade()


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
            Logger.report(report_spelling=False, what='Schema Upgrade Configuration Testing')
        else:
            print('No target entity-name.version supplied, example: RockSampleAnalysis.1.1.0')


if __name__ == '__main__':
    SchemaUpgradeConfigurationTesterWrapper()
