import os
import sys
import subprocess

from Scripts.Constants import Constants
from Scripts.Logger import Logger
from Scripts.Utility import Utility
from Scripts.Logger import FatalOsduComposerException
from Scripts.SemanticVersionComparison import SemanticVersionComparison


class BreakingChangeDetection(object):

    def __init__(self):
        self.files = sorted(Utility.find_files(Constants.GENERATED_FOLDER, Constants.SCHEMA_ROOT))
        self.__check_all()

    def __check_all(self):
        print('\nScanning for breaking changes...')
        older = ''
        for file in self.files:
            comparer = SemanticVersionComparison(older, file)
            if older != '' and comparer.is_versioned():
                print(f'Checking {comparer.report_context()}')
                errors = self.execute_comparison(older, file)
                if len(errors) > 0:
                    Logger.log_error_or_warning(
                        f'Error: breaking change: {comparer.report_context()}'
                    )
                    Logger.log_error_or_warning('\n'.join(errors))
            older = file

    @staticmethod
    def execute_comparison(older: str, young: str) -> list:
        j_path = os.path.join(Constants.SCHEMA_ROOT, '_jar', 'schema-validator.jar')
        command = f'java -jar "{j_path}" -p "{older}" -c "{young}"'
        # print('Checking breaking changes {}'.format(command))
        result = []
        process = subprocess.Popen(command,
                                   shell=True,
                                   stdout=subprocess.PIPE,
                                   stderr=subprocess.PIPE)
        for line in process.stderr:
            sys.stdout.write(line.decode('utf-8'))
            raise FatalOsduComposerException(
                f"Something went seriously wrong.\n{line.decode('utf-8')}"
            )
        sys.stdout.flush()
        for line in process.stdout:
            response = line.decode('utf-8').strip()
            if not response.startswith('Success'):
                item = line.decode('utf-8').strip()
                sys.stdout.write(item + '\n')
                result.append(item)
        sys.stdout.flush()
        return result
