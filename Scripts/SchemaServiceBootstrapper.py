import os
import pathlib
import argparse
import functools
import shutil

from Scripts.Constants import Constants
from Scripts.Utility import Utility
from Scripts.CommunityRepo import CommunityRepo
from Scripts.SchemaInfo import SchemaInfo
from Scripts.SemanticVersionComparison import SemanticVersionComparison
from Scripts.EntityDependencies import EntityDependencies
from Scripts.Logger import Logger


class SchemaServiceBootstrapper(object):
    PUBLISHED_SEQUENCES = [*Constants.LOAD_PATH[:2], '_PublishedLoadSequences']
    INCREMENTAL_SEQUENCES = [*Constants.LOAD_PATH, '_IncrementalLoadSequences']
    SKIP = ['abstract--AbstractSystemProperties.1.0.0.json',
            'AbstractSystemProperties.1.0.0.json',
            *Constants.TO_SKIP_IN_GENERATED,
            'Proposal_Template.1.0.0.json']
    __LOCAL_RESOURCES = str(os.path.join(Constants.SCHEMA_ROOT, Constants.LOAD_PATH[0]))
    __COMMUNITY_RESOURCES = ''

    def __init__(self, arguments=None):
        if arguments is None:
            parser = argparse.ArgumentParser(
                description="Given the generated schemas, create bootstrap records for the Schema Service.")
            parser.add_argument('-a', type=str,
                                help='The schema authority or data-partition, which becomes the first part of the kind.'
                                     ' no argument: {{schema-authority}} as variable',
                                default='{{schema-authority}}')
            parser.add_argument('-l', type=str,
                                help='The name of the load_sequence file version (default 1.0.0)',
                                default='1.0.0')

            arguments = parser.parse_args()
        SchemaInfo.reset()
        SchemaInfo.set_schema_authority(arguments.a)
        self.community_repo = CommunityRepo()
        if not self.community_repo.ok:
            Logger.error_abort(f'Fatal error: {self.community_repo.url}')
        SchemaServiceBootstrapper.__COMMUNITY_RESOURCES = str(
            os.path.join(self.community_repo.path, Constants.LOAD_PATH[0]))
        self.custom_wks = f'{arguments.a}:wks:'
        root = os.path.join(Constants.SCHEMA_ROOT, *Constants.LOAD_PATH)
        if os.path.isdir(root):
            shutil.rmtree(root)  # this folder is not tracked, clean all files before re-creating
        self.load_seq_path = os.path.join(Constants.SCHEMA_ROOT, *Constants.LOAD_PATH,
                                          f'load_sequence.{arguments.l}.json')

        dp = str(os.path.join(Constants.SCHEMA_ROOT, *Constants.ER_FOLDER, Constants.DEPENDENCIES))
        self.dependencies = Utility.load_json(dp)

        Logger.stage_info_push('Creating Schema Bootstrap Registration Resources')
        paths = Utility.find_files(Constants.GENERATED_FOLDER, Constants.SCHEMA_ROOT)  # all .json
        for path in paths:
            self.__process_one_generated_schema(path)
        Logger.stage_info_pop()
        Logger.stage_info_push('Creating Schema Bootstrap dependency list')
        self.__build_dependency_list()
        Logger.stage_info_pop()
        Logger.stage_info_push('Creating incremental Schema Bootstrap Registration Resources')
        self.__build_incremental_bootstrap_sequences()
        Logger.stage_info_pop()
        Logger.report(False, what='Schema Service Bootstrap Resource Generation')

    def __process_one_generated_schema(self, path):
        """Process one generated schema given as path; special handling of Generic types,
        which need to stay unchanged."""
        if self.__do_not_skip_me(os.path.basename(path)):
            schema = Utility.load_json(path)
            kind = schema.get(Constants.X_SCHEMA_SOURCE, '')
            if Constants.is_generic_entity_type(kind):
                self.__copy_bootstrap_file_from_community(path)
            else:
                self.__swap_file_reference_with_kind(schema)
                schema_info = self.__make_schema_info(schema)
                self.__save_bootstrap_file(schema_info, schema, path)

    def __copy_bootstrap_file_from_community(self, path: str):
        gt = os.path.basename(os.path.dirname(path))
        en = os.path.basename(path)
        source = str(os.path.join(self.community_repo.path, *Constants.LOAD_PATH, gt, en))
        target = str(os.path.join(Constants.SCHEMA_ROOT, *Constants.LOAD_PATH, gt, en))
        if os.path.isfile(source):
            content = Utility.load_json(source)
            Utility.save_json(content, target)

    @staticmethod
    def external_arguments() -> argparse.Namespace:
        controls = {'a': '{{schema-authority}}', 'l': '1.0.0'}
        return argparse.Namespace(**controls)

    def __make_schema_info(self, schema: dict) -> dict:
        kind = schema.get(Constants.X_SCHEMA_SOURCE)
        if kind is None:
            print('Could not find kind in schema.')
            exit(-1)
        kind = kind.replace(Constants.OSDU_WKS, self.custom_wks)
        return SchemaInfo(kind).get_info()

    def __build_dependency_list(self):
        Logger.stage_info_push('Compute Registration Sequence', flush=True)
        done = []
        for key, dep_info in self.dependencies.items():
            if '*' not in key:  # no wildcard abstract types
                self.__insert_one_schema(dep_info, key, done)
        done = self.__restore_old_order(done)
        done = self.__re_order_dependencies(done)  # coarse order by dependencies
        done = self.__order_incremental_schemas(done)  # have lower versions first, potentially breaking dependency
        done = self.__re_order_dependencies(done)  # reorder by dependencies, this time higher versions may be early.
        # --- up to M23, the sequence was reversed, higher versions first; changed with M23 patch (DD M23.1.1)
        self.__validate_incremental_sequence(done)
        load_sequence = self.__make_load_sequence(done)
        Utility.save_json(load_sequence, self.load_seq_path)
        Logger.stage_info_pop()

    def __build_incremental_bootstrap_sequences(self):
        published_dir = str(os.path.join(Constants.SCHEMA_ROOT, *SchemaServiceBootstrapper.PUBLISHED_SEQUENCES))
        if self.community_repo.ok:
            tag_infos = self.community_repo.copy_load_sequences(published_dir)
            previous = None
            for tag_info in tag_infos:
                if previous:
                    self.__save_incremental_sequence(previous.sequence_file_name, tag_info.sequence_file_name)
                previous = tag_info
            if previous and Utility.milestone_status():
                current_path = str(os.path.join(Constants.SCHEMA_ROOT, *Constants.LOAD_PATH, Constants.LOAD_SEQUENCE))
                self.__save_incremental_sequence(previous.sequence_file_name, current_path,
                                                 next_milestone=previous.next_load_sequence_tag_file_name())
        else:
            Logger.log_error_or_warning('Error: No access to local Community Mirror clone.')

    def __save_incremental_sequence(self, pre_file: str, nex_file: str, next_milestone=''):
        pre_path = str(os.path.join(Constants.SCHEMA_ROOT,
                                    *SchemaServiceBootstrapper.PUBLISHED_SEQUENCES, pre_file))
        check_for_inplace_changes = next_milestone != ''
        fn = next_milestone or nex_file
        nex_path = str(os.path.join(Constants.SCHEMA_ROOT,
                                    *SchemaServiceBootstrapper.PUBLISHED_SEQUENCES, nex_file))
        if os.path.isfile(pre_path) and os.path.isfile(nex_path):
            pre_seq_list = Utility.load_json(pre_path)
            nex_seq_list = Utility.load_json(nex_path)
            if incremental_list := self.__remove_legacy_items(pre_seq_list, nex_seq_list, check_for_inplace_changes):
                inc_path = os.path.join(Constants.SCHEMA_ROOT,
                                        *SchemaServiceBootstrapper.INCREMENTAL_SEQUENCES, fn)
                Utility.save_json(incremental_list, inc_path)

    @staticmethod
    def __remove_legacy_items(pre_seq: list[dict], nex_seq: list[dict], check_for_inplace_changes: bool) -> list[dict]:
        result = []
        pre_kinds = []
        for pre in pre_seq:
            if kind := pre.get(Constants.SYS_KIND):
                pre_kinds.append(kind)
        for item in nex_seq:
            if kind := item.get(Constants.SYS_KIND):
                if kind not in pre_kinds:
                    result.append(item)
                elif check_for_inplace_changes:
                    if SchemaServiceBootstrapper.__deep_compare_resources_are_different(
                            item.get(Constants.LOAD_RELATIVE_PATH, '')):
                        result.append(item)  # content has changed, e.g. DEVELOPMENT to PUBLISHED
        return result

    @staticmethod
    def __deep_compare_resources_are_different(rel_path: str) -> bool:
        cmt = str(os.path.join(SchemaServiceBootstrapper.__COMMUNITY_RESOURCES, rel_path))
        loc = str(os.path.join(SchemaServiceBootstrapper.__LOCAL_RESOURCES, rel_path))
        if os.path.isfile(cmt) and os.path.isfile(loc):
            cmt_lines = '\n'.join(Utility.load_md(cmt))  # load as text
            loc_lines = '\n'.join(Utility.load_md(loc))  # load as text
            return cmt_lines != loc_lines
        return False  # ignore

    @staticmethod
    def __validate_incremental_sequence(sequence: list):
        majors = SchemaServiceBootstrapper.__create_dictionary_by_major_versions(sequence)
        ok = True
        for value in majors.values():
            if len(value) > 1:
                for i in range(1, len(value)):
                    i1 = value[i - 1]
                    i2 = value[i]
                    compare = SemanticVersionComparison.compare(i1, i2)
                    if compare >= 0:
                        Logger.log_error_or_warning(f"Error: lower incremental versions should go first {i1}, {i2}")
                    ok = ok and compare > 0

    @staticmethod
    def __order_incremental_schemas(sequence: list) -> list:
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
            majors[major] = incremental_versions
        return majors

    @staticmethod
    def __insert_one_schema(dep_info: dict, key: str, done: list):
        etv = SchemaServiceBootstrapper.__make_entity_type_name_version(key)
        idx = done.index(etv) if etv in done else len(done)
        for dep in dep_info.get(EntityDependencies.ED_DEPENDENCIES, []):
            if SchemaServiceBootstrapper.__is_internal_dependency(dep_info, dep):
                continue
            d_etv = SchemaServiceBootstrapper.__make_entity_type_name_version(dep)
            if d_etv not in done and SchemaServiceBootstrapper.__do_not_skip_me(d_etv):
                done.insert(idx, d_etv)
                idx = idx + 1
        if etv not in done:
            done.append(etv)

    @staticmethod
    def __is_internal_dependency(dep_info: dict, dep: str) -> bool:
        for rel in dep_info.get(EntityDependencies.RELATIONS, []):
            if (rel.get(EntityDependencies.TARGET_ENTITY, '') == dep and
                    rel.get(EntityDependencies.TARGET_GROUP, 'None') == ''):
                return True
        return False

    @staticmethod
    def __do_not_skip_me(file_name_wo_ext: str) -> bool:
        if file_name_wo_ext.endswith(Constants.JSON_EXTENSION):
            fn = file_name_wo_ext
        else:
            fn = file_name_wo_ext + Constants.JSON_EXTENSION
        return fn not in SchemaServiceBootstrapper.SKIP

    def __make_load_sequence(self, entity_type_name_versions: list) -> list:
        top = os.path.join(Constants.SCHEMA_ROOT, Constants.LOAD_PATH[0])
        ext = Constants.JSON_EXTENSION
        load_sequence = []
        ftp = self.__file_to_path()
        for file_name in entity_type_name_versions:
            if self.__do_not_skip_me(file_name):
                path = ftp.get(file_name + ext)
                schema = Utility.load_json(path)
                kind = schema['schemaInfo']['schemaIdentity']['id']
                rel_path = pathlib.Path(Utility.get_relative_path(path, top)).as_posix()
                load_sequence.append({Constants.SYS_KIND: kind, Constants.LOAD_RELATIVE_PATH: rel_path})
        return load_sequence

    def __re_order_dependencies(self, done: list) -> list:
        n_done = []
        give_up = 0
        swap = True
        while swap and give_up < 5:
            swap = False
            give_up += 1
            for i, key in enumerate(done):
                etv = SchemaServiceBootstrapper.__make_entity_type_name_version(key)
                dep_info = self.dependencies.get(etv, {})
                for dep in dep_info.get(EntityDependencies.ED_DEPENDENCIES, []):
                    if SchemaServiceBootstrapper.__is_internal_dependency(dep_info, dep):
                        continue
                    d_etv = SchemaServiceBootstrapper.__make_entity_type_name_version(dep)
                    if d_etv not in done[:i]:
                        n_done.append(d_etv)
                        swap = True
                if etv not in n_done:
                    n_done.append(etv)
            done = n_done
            n_done = []
        if give_up >= 5:
            Logger.log_error_or_warning('Error: the dependency sequence ordering did not converge.')
        return done

    @staticmethod
    def __file_to_path() -> dict:
        file_to_path = {}
        paths = Utility.find_files(Constants.LOAD_PATH, Constants.SCHEMA_ROOT)  # all load files
        for path in paths:
            file_name = os.path.basename(path)
            gt = os.path.basename(os.path.dirname(path))
            etv = f'{gt}{Constants.SEPARATOR_UNESCAPED}{file_name}'
            file_to_path[etv] = path
        return file_to_path

    @staticmethod
    def __save_bootstrap_file(schema_info: dict, schema: dict, path: str):
        bootstrap = {'schemaInfo': schema_info, 'schema': schema}
        ext = Constants.JSON_EXTENSION
        file_name = os.path.basename(path)
        file_name = file_name.replace(Constants.JSON_EXTENSION, ext)
        dir_name = os.path.basename(os.path.dirname(path))
        target = os.path.join(Constants.SCHEMA_ROOT, *Constants.LOAD_PATH, dir_name, file_name)
        Utility.save_json(bootstrap, target)

    def __swap_file_reference_with_kind(self, schema: dict):
        for key, value in schema.items():
            if key == Constants.D_REF and Constants.HASH_DEFINITIONS not in value:
                etv = self.__make_entity_type_name_version(value)
                dep = self.dependencies.get(etv)
                assert (dep is not None)
                kind = dep.get(Constants.SYS_KIND)
                assert (kind is not None)
                kind = kind.replace(Constants.OSDU_WKS, self.custom_wks)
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

    @staticmethod
    def __make_entity_type_name_version(file_reference: str) -> str:
        if Constants.SEPARATOR_UNESCAPED in file_reference:
            return file_reference  # this is not a file reference
        fn = file_reference.split('/')[-1].replace(Constants.JSON_EXTENSION, '')
        gt = Constants.MANIFEST if fn.startswith(Constants.GENERIC) else Constants.ABSTRACT
        return f'{gt}{Constants.SEPARATOR_UNESCAPED}{fn}'

    @staticmethod
    def __restore_old_order(new_order: list[str]) -> list[str]:
        old_order = []
        etv_dict = {}
        for etv in new_order:
            key = etv.split(Constants.SEPARATOR_UNESCAPED)[-1]
            etv_s = etv_dict.get(key, [])
            etv_s.append(etv)
            etv_dict[key] = etv_s
        for key in sorted(etv_dict.keys()):
            etv_s = etv_dict[key]
            old_order.extend(etv_s)
        return old_order


if __name__ == '__main__':
    SchemaServiceBootstrapper()
