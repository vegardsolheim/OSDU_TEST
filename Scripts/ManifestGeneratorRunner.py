import sys
import os
import datetime
import subprocess
from time import sleep
from typing import Union
from Scripts.Constants import Constants
from Scripts.Utility import Utility


class ManifestGeneratorRunner(object):
    def __init__(self, command_args='-no_integrity_tests'):
        self.response = None
        self.errors = None
        scripts_folder = os.path.join(Constants.SCHEMA_ROOT, Constants.SCRIPTS)
        sys.path.append(Constants.SCHEMA_ROOT)
        sys.path.append(scripts_folder)
        sys.path.append(os.path.join(Constants.SCHEMA_ROOT, Constants.REFERENCE_VALUES,
                                     'Resources', 'OSDU', 'UnitOfMeasureConfiguration'))
        os.environ['PYTHONPATH'] = os.pathsep.join(sys.path)
        command = f'python ManifestGenerator.py {command_args}'
        self.process = subprocess.Popen(command,
                                        shell=True,
                                        env=os.environ,
                                        cwd=scripts_folder,
                                        stdout=subprocess.PIPE,
                                        stderr=subprocess.PIPE, universal_newlines=True)

    def is_still_running(self) -> bool:
        return self.process.poll() is None

    def get_response(self) -> Union[str, None]:
        if self.is_still_running():
            return None
        self.__communicate()
        return self.response

    def __communicate(self):
        if self.response is None and self.errors is None:
            self.response, self.errors = self.process.communicate()

    def get_errors(self) -> Union[str, None]:
        if self.is_still_running():
            return None
        self.__communicate()
        return self.errors


if __name__ == '__main__':
    runner = ManifestGeneratorRunner()
    while runner.is_still_running():
        sleep(1.0)
        n, total, last_message = Utility.read_log_file()
        partial = 100*n/total
        print(f'{datetime.datetime.now(datetime.timezone.utc)} - {partial:.2f}% {last_message}')
    print(f'Errors:\n{runner.get_errors()}')
    print(f'\nOutput:\n{runner.get_response()}')
