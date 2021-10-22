import os
import pathlib
import argparse
import functools

from Scripts.Constants import Constants
from Scripts.Utility import Utility
from Scripts.SchemaInfo import SchemaInfo
from Scripts.SemanticVersionComparison import SemanticVersionComparison
from Scripts.Logger import Logger


class SchemaServiceBootstrapper(object):
    TARGET_FOLDERS = ['SchemaServiceBootstrap', 'shared-schemas', 'osdu']
    OSDU_WKS = 'osdu:wks:'
    SKIP = ['AbstractSystemProperties.1.0.0.json', 'SchemaStatus.json', 'Proposal_Template.1.0.0.json']

    def __init__(self):
        parser = argparse.ArgumentParser(
            description="Given the generated schemas, create bootstrap records for the Schema Service.")
        parser.add_argument('-a', type=str,
                            help='The schema authority or data-partition, which becomes the first part of the kind.'
                                 ' no argument: {{schema-authority}} as variable',
                            default='{{schema-authority}}')
        parser.add_argument('-p', action='store_true', help='PUBLISHED Schema Status (default false=DEVELOPMENT)',
                            default=False)
        parser.add_argument('-l', type=str,
                            help='The name of the load_sequence file version (default 1.0.0)',
                            default='1.0.0')

        arguments = parser.parse_args()
        self.custom_wks = arguments.a + ':wks:'
        self.load_seq_path = os.path.join(Constants.SCHEMA_ROOT, *self.TARGET_FOLDERS,
                                          'load_sequence.{}.json'.format(arguments.l))
        SchemaInfo.STATUS = 'DEVELOPMENT'
        if arguments.p:
            SchemaInfo.STATUS = 'PUBLISHED'
        dp = os.path.join(Constants.SCHEMA_ROOT, *Constants.ER_FOLDER, Constants.DEPENDENCIES)
        self.dependencies = Utility.load_json(dp)

        paths = Utility.find_files(Constants.GENERATED_FOLDER, Constants.SCHEMA_ROOT)  # all .json
        for path in paths:
            if self.__do_not_skip_me(os.path.basename(path)):
                schema = Utility.load_json(path)
                self.__swap_file_reference_with_kind(schema)
                #  scs = SelfContainedSchema(schema, dict())
                #  schema = scs.create()
                schema_info = self.__make_schema_info(schema)
                self.__save_bootstrap_file(schema_info, schema, path)
        self.__build_dependency_list()
        Logger.report(False)

    def __make_schema_info(self, schema: dict) -> dict:
        kind = schema.get(Constants.X_SCHEMA_SOURCE)
        if kind is None:
            print('Could not find kind in schema.')
            exit(-1)
        kind = kind.replace(self.OSDU_WKS, self.custom_wks)
        return SchemaInfo(kind).get_info()

    def __build_dependency_list(self):
        done = []
        for key, dep_info in self.dependencies.items():
            if '*' not in key:  # no wildcard abstract types
                self.__insert_one_schema(dep_info, key, done)
        done = self.__reverse_order_incremental_schemas(done)
        done = self.__re_order_dependencies(done)
        self.__validate_incremental_sequence(done)
        load_sequence = self.__make_load_sequence(done)
        Utility.save_json(load_sequence, self.load_seq_path)

    @staticmethod
    def __validate_incremental_sequence(sequence: list):
        majors = SchemaServiceBootstrapper.__create_dictionary_by_major_versions(sequence)
        ok = True
        for value in majors.values():
            if len(value) > 1:
                for i in range(1,len(value)):
                    i1 = value[i - 1]
                    i2 = value[i]
                    cmp = SemanticVersionComparison.compare(i1, i2)
                    if cmp <= 0:
                        Logger.log_error_or_warning(
                            "Error: higher incremental versions should go first {}, {}".format(i1, i2))
                    ok = ok and cmp > 0

    @staticmethod
    def __reverse_order_incremental_schemas(sequence: list) -> list:
        majors = SchemaServiceBootstrapper.__create_dictionary_by_major_versions(sequence)
        result = []
        for key, value in majors.items():
            result.extend(value)
        return result

    @staticmethod
    def __create_dictionary_by_major_versions(sequence) -> dict:
        majors = {}
        for item in sequence:
            major = '.'.join(item.split('.')[:-2])
            incremental_versions = majors.get(major, [])
            if item not in incremental_versions:
                incremental_versions.append(item)
            if len(incremental_versions) > 1:
                incremental_versions = sorted(incremental_versions,
                                              key=functools.cmp_to_key(SemanticVersionComparison.compare))
                incremental_versions = list(reversed(incremental_versions))
            majors[major] = incremental_versions
        return majors

    @staticmethod
    def __insert_one_schema(dep_info: dict, key: str, done: list):
        idx = done.index(key) if key in done else len(done)
        for dep in dep_info["dependencies"]:
            if dep not in done or SchemaServiceBootstrapper.__do_not_skip_me(dep):
                done.insert(idx, dep)
                idx = idx + 1
        if key not in done:
            done.append(key)

    @staticmethod
    def __do_not_skip_me(file_name_wo_ext: str) -> bool:
        if file_name_wo_ext.endswith(Constants.JSON_EXTENSION):
            fn = file_name_wo_ext
        else:
            fn = file_name_wo_ext + Constants.JSON_EXTENSION
        return fn not in SchemaServiceBootstrapper.SKIP

    def __make_load_sequence(self, file_names: list) -> list:
        top = os.path.join(Constants.SCHEMA_ROOT, SchemaServiceBootstrapper.TARGET_FOLDERS[0])
        ext = Constants.JSON_EXTENSION
        load_sequence = []
        ftp = self.__file_to_path()
        for file_name in file_names:
            if self.__do_not_skip_me(file_name):
                path = ftp.get(file_name + ext)
                schema = Utility.load_json(path)
                kind = schema['schemaInfo']['schemaIdentity']['id']
                rel_path = pathlib.Path(Utility.get_relative_path(path, top)).as_posix()
                load_sequence.append({Constants.SYS_KIND: kind, "relativePath": rel_path})
        return load_sequence

    def __re_order_dependencies(self, done: list) -> list:
        n_done = []
        give_up = 0
        swap = True
        while swap and give_up < 5:
            swap = False
            give_up += 1
            for i, key in enumerate(done):
                dep_info = self.dependencies.get(key)
                for dep in dep_info["dependencies"]:
                    if dep not in done[0:i]:
                        n_done.append(dep)
                        swap = True
                if key not in n_done:
                    n_done.append(key)
            done = n_done
            n_done = []
        if give_up >= 5:
            Logger.log_error_or_warning('Error: the dependency sequence ordering did not converge.')
        return done

    @staticmethod
    def __file_to_path() -> dict:
        file_to_path = {}
        paths = Utility.find_files(SchemaServiceBootstrapper.TARGET_FOLDERS, Constants.SCHEMA_ROOT)  # all load files
        for path in paths:
            file_name = os.path.basename(path)
            file_to_path[file_name] = path
        return file_to_path

    @staticmethod
    def __save_bootstrap_file(schema_info: dict, schema: dict, path: str):
        bootstrap = {'schemaInfo': schema_info, 'schema': schema}
        ext = Constants.JSON_EXTENSION
        file_name = os.path.basename(path)
        file_name = file_name.replace(Constants.JSON_EXTENSION, ext)
        dir_name = os.path.basename(os.path.dirname(path))
        target = os.path.join(Constants.SCHEMA_ROOT, *SchemaServiceBootstrapper.TARGET_FOLDERS, dir_name, file_name)
        Utility.save_json(bootstrap, target)

    def __swap_file_reference_with_kind(self, schema: dict):
        for key, value in schema.items():
            if key == Constants.D_REF and Constants.HASH_DEFINITIONS not in value:
                dep = self.dependencies.get(value.split('/')[-1].replace(Constants.JSON_EXTENSION, ''))
                assert (dep is not None)
                kind = dep.get(Constants.SYS_KIND)
                assert (kind is not None)
                kind = kind.replace(self.OSDU_WKS, self.custom_wks)
                schema[key] = kind
            elif isinstance(value, dict):
                self.__swap_file_reference_with_kind(value)
            elif isinstance(value, list):
                self.__swap_file_reference_with_kind_in_list(value)

    def __swap_file_reference_with_kind_in_list(self, schema: list):
        for item in schema:
            if isinstance(item, dict):
                self.__swap_file_reference_with_kind(item)
            elif isinstance(item, list):
                self.__swap_file_reference_with_kind_in_list(item)
