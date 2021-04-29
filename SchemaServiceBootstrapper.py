import os
import argparse
from OsduSchemaComposer import Constants, Utility
import pathlib
from Examples import SelfContainedSchema


class SchemaInfo(object):
    STATUS = 'DEVELOPMENT'

    def __init__(self, kind: str):
        self.kind = kind
        parts = kind.split(':')
        self.authority = parts[0]
        self.source = parts[1]
        self.entity = parts[2]
        versions = parts[3].split('.')
        self.major = int(versions[0])
        self.minor = int(versions[1])
        self.patch = int(versions[2])

    def get_info(self) -> dict:
        si = {
            "schemaIdentity": {
                "authority": self.authority,
                "source": self.source,
                "entityType": self.entity,
                "schemaVersionMajor": self.major,
                "schemaVersionMinor": self.minor,
                "schemaVersionPatch": self.patch,
                "id": self.kind
            },
            "createdBy": "OSDU Data Definition Group",
            "scope": "SHARED",
            "status": self.STATUS
        }
        return si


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

    def __make_schema_info(self, schema: dict) -> dict:
        kind = schema.get(Constants.X_SCHEMA_SOURCE)
        if kind is None:
            print('Could not find kind in schema.')
            exit(-1)
        kind = kind.replace(self.OSDU_WKS, self.custom_wks)
        si = SchemaInfo(kind).get_info()
        return si

    def __build_dependency_list(self):
        done = list()
        for key, dep_info in self.dependencies.items():
            if '*' not in key:  # no wildcard abstract types
                self.__insert_one_schema(dep_info, key, done)
        done = self.__re_order_dependencies(done)
        load_sequence = self.__make_load_sequence(done)
        Utility.save_json(load_sequence, self.load_seq_path)

    @staticmethod
    def __insert_one_schema(dep_info: dict, key: str, done: list):
        if key in done:
            idx = done.index(key)
        else:
            idx = len(done)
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
            fn = file_name_wo_ext+Constants.JSON_EXTENSION
        return fn not in SchemaServiceBootstrapper.SKIP

    def __make_load_sequence(self, file_names: list) -> list:
        top = os.path.join(Constants.SCHEMA_ROOT, SchemaServiceBootstrapper.TARGET_FOLDERS[0])
        ext = Constants.JSON_EXTENSION
        load_sequence = list()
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
        n_done = list()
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
            n_done = list()
        return done

    @staticmethod
    def __file_to_path() -> dict:
        file_to_path = dict()
        paths = Utility.find_files(SchemaServiceBootstrapper.TARGET_FOLDERS, Constants.SCHEMA_ROOT)  # all load files
        for path in paths:
            file_name = os.path.basename(path)
            file_to_path[file_name] = path
        return file_to_path

    def __save_bootstrap_file(self, schema_info: dict, schema: dict, path: str):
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
            else:
                if isinstance(value, dict):
                    self.__swap_file_reference_with_kind(value)
                elif isinstance(value, list):
                    self.__swap_file_reference_with_kind_in_list(value)

    def __swap_file_reference_with_kind_in_list(self, schema: list):
        for item in schema:
            if isinstance(item, dict):
                self.__swap_file_reference_with_kind(item)
            elif isinstance(item, list):
                self.__swap_file_reference_with_kind_in_list(item)


if __name__ == '__main__':
    SchemaServiceBootstrapper()
