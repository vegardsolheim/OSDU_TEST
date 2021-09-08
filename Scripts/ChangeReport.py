import os
import json
import pathlib
from typing import Union

from Scripts.Constants import Constants
from Scripts.CommunityRepo import CommunityRepo
from Scripts.Utility import Utility
from Scripts.Logger import Logger
from Scripts.EntityTypeToMarkdown import EntityTypeToMarkdown
from Scripts.BreakingChangeDetection import BreakingChangeDetection
from Scripts.SemanticVersionComparison import SemanticVersionComparison


class ChangeReport(object):
    COMMUNITY = ''
    LOAD_PATH = ['SchemaRegistrationResources', 'shared-schemas', 'osdu']
    LOAD_SEQUENCE = 'load_sequence.1.0.0.json'
    AUTHORITY_VARIABLE = '{{schema-authority}}'
    SCHEMA_STATUS_PATH = [Constants.GENERATED_FOLDER[0], 'SchemaStatus.json']
    TBL_HEADERS = ['Kind', 'Status', 'Status Local', 'Status Community']
    TBL_SEP = ['----', '----', '----', '----']
    TBL_FMT = '|{}|{}|{}|{}|'
    JSON_KEYS = ['description', 'title', 'pattern', 'example']
    SKIP = ['schema-namespace:source-context:entity-type:0.0.0', 'osdu:wks:Proposals--Proposals_Template:1.0.0']
    FIXED = '`{}`'
    CHANGE_REPORTS_FOLDER = '_ChangeReports'

    @staticmethod
    def get_change_report_path() -> str:
        path_parts = [Constants.ER_FOLDER[0], 'ChangeReport.md']
        return os.path.join(Constants.SCHEMA_ROOT, *path_parts)

    def __get_change_report_path_with_date(self):
        path_parts = [Constants.ER_FOLDER[0], self.CHANGE_REPORTS_FOLDER, 'ChangeReport-{}.md'.format(self.last_upd)]
        return os.path.join(Constants.SCHEMA_ROOT, *path_parts)

    def __init__(self, dependencies: dict):
        self.last_upd = ''
        self.dependencies = dependencies
        self.COMMUNITY = os.getenv('COMMUNITY_SCHEMA_REPO')
        self.report_dir = os.path.dirname(self.get_change_report_path())
        self.report_dir_w_date = os.path.dirname(self.__get_change_report_path_with_date())
        self.__count = 0
        self.__parent_key = ''
        self.baseline_schemas = dict()
        self.schema_status = self.__load_schema_status()
        self.local_schemas = dict()
        self.lines = ['[[_TOC_]]', '', '# Change Report']
        if self.COMMUNITY is not None:
            print('\nPreparing Change Report...')
            community_repo = CommunityRepo()
            if community_repo.ok:
                self.lines.extend(community_repo.report())
                self.last_upd = community_repo.last_update_date()
            self.__load_reference_schema_paths()
            self.__load_local_schema_paths()
            self.__save_report()
            self.__save_schema_status()

    def __load_reference_schema_paths(self):
        path = os.path.join(self.COMMUNITY, *self.LOAD_PATH, self.LOAD_SEQUENCE)
        load_seq = Utility.load_json(path)
        for item in load_seq:
            kind = item.get(Constants.SYS_KIND).replace(self.AUTHORITY_VARIABLE, Constants.DEFAULT_KIND_AUTHORITY)
            path = os.path.join(self.COMMUNITY, self.LOAD_PATH[0], item.get('relativePath'))
            if os.path.isfile(path):
                self.baseline_schemas[kind] = path

    def __load_local_schema_paths(self):
        all_files = Utility.find_files(Constants.GENERATED_FOLDER, Constants.SCHEMA_ROOT)
        e_to_md = EntityTypeToMarkdown()
        last_gty = ''
        older = ''
        summary_new = list()
        summary_chg = list()
        for file in sorted(all_files):
            if os.path.basename(os.path.dirname(file)) == Constants.GENERATED_FOLDER[0]:
                continue
            schema = Utility.load_json(file)
            kind = schema.get(Constants.X_SCHEMA_SOURCE)
            if kind in self.SKIP:
                continue
            if kind is not None and kind not in self.schema_status:
                self.schema_status[kind] = Constants.SCHEMA_STATUS_DEVELOPMENT  # default; status is set manually
            status_loc = self.schema_status.get(kind, Constants.SCHEMA_STATUS_DEVELOPMENT)
            sem_version_report = self.__check_semantic_version(older, file)
            older = file
            gty = os.path.basename(os.path.dirname(file))
            if gty != last_gty:
                self.lines.extend(['', '# `{}` Schemas'.format(gty), '',
                                   self.TBL_FMT.format(*self.TBL_HEADERS), self.TBL_FMT.format(*self.TBL_SEP)])
                last_gty = gty
            fixed_kind = self.__hyperlinked_kind(e_to_md, kind)
            if kind in self.baseline_schemas:
                status_cty = self.__get_community_status(kind)
                analysis = self.__analyse(kind, schema) + sem_version_report
                chg_schema = self.TBL_FMT.format(fixed_kind, analysis, status_loc, status_cty)
                if analysis.startswith('Changes: '):
                    summary_chg.append(chg_schema)
                self.lines.append(chg_schema)
            else:
                status_cty = '-'
                new_schema = self.TBL_FMT.format(fixed_kind, '**New schema**' + sem_version_report,
                                                 status_loc, status_cty)
                self.lines.append(new_schema)
                summary_new.append(new_schema)
        self.__add_summary_changed_and_new(summary_new, summary_chg)

    def __add_summary_changed_and_new(self, summary_new: list, summary_chg: list):
        if len(summary_chg) > 0:
            self.lines.extend([' ',
                               '# Summary of Changed Schemas',
                               '**Number of changed Schemas: {}**'.format(len(summary_chg)), ' ',
                               self.TBL_FMT.format(*self.TBL_HEADERS), self.TBL_FMT.format(*self.TBL_SEP)])
            self.lines.extend(summary_chg)
        if len(summary_new) > 0:
            self.lines.extend([' ',
                               '# Summary of New Schemas',
                               '**Number of new Schemas: {}**'.format(len(summary_new)), ' ',
                               self.TBL_FMT.format(*self.TBL_HEADERS), self.TBL_FMT.format(*self.TBL_SEP)])
            self.lines.extend(summary_new)

    def __hyperlinked_kind(self, e_to_md: EntityTypeToMarkdown, kind: str) -> str:
        fixed_kind = self.FIXED.format(kind)
        md = e_to_md.find_markdown_for_kind(kind)
        if md is not None:
            relative_md = pathlib.Path(os.path.relpath(md, self.report_dir_w_date)).as_posix()
            fixed_kind = '&rarr; [{}]({})'.format(fixed_kind, relative_md)
        return fixed_kind

    def __get_community_status(self, kind: str) -> str:
        status = 'Error'
        if kind in self.baseline_schemas:
            bls = Utility.load_json(self.baseline_schemas[kind])
            if isinstance(bls, dict):
                status = bls.get('schemaInfo', dict()).get('status', status)
        return status

    @staticmethod
    def __check_semantic_version(older: str, younger: str) -> str:
        result = ''
        comparer = SemanticVersionComparison(older, younger)
        if older != '' and comparer.is_versioned():
            print('Checking {}'.format(comparer.report_context()))
            errors = BreakingChangeDetection.execute_comparison(older, younger)
            if len(errors) > 0:
                result = 'Error: breaking change: {}'.format(comparer.report_context())
                Logger.log_error_or_warning(result)
                all_errors = '\n'.join(errors)
                Logger.log_error_or_warning(all_errors)
                result = '; {}<br />{}'.format(result.replace('->', '&rarr;'), all_errors.replace('\n', '<br />'))
            else:
                result = '; Conformal with semantic versioning'
        return result

    def __save_report(self):
        path = self.__get_change_report_path_with_date()
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding=Constants.UTF8) as text_file:
            text_file.writelines('\n'.join(self.lines))
        path = self.get_change_report_path()
        with open(path, encoding=Constants.UTF8) as f:
            content = f.readlines()
        search_hdr = '# Snapshot {}'.format(self.last_upd)
        search_lnk = 'Detailed report of changes _after_ ' \
                     '[{}](./{}/ChangeReport-{}.md).'.format(self.last_upd,
                                                             self.CHANGE_REPORTS_FOLDER,
                                                             self.last_upd)

        for i, line in enumerate(content):
            if line.startswith(search_hdr) and i + 1 < len(content) and content[i + 1].startswith(search_lnk):
                return  # we found a header already
        content.extend(
            ['\n', '\n', search_hdr + '\n', search_lnk + '\n'])  # add a header and link to the new change report
        with open(path, "w", encoding=Constants.UTF8) as text_file:
            text_file.writelines(''.join(content))

    def __load_schema_status(self) -> dict:
        path = os.path.join(Constants.SCHEMA_ROOT, *self.SCHEMA_STATUS_PATH)
        if os.path.exists(path):
            return Utility.load_json(path)
        else:
            return dict()

    def __save_schema_status(self):
        path = os.path.join(Constants.SCHEMA_ROOT, *self.SCHEMA_STATUS_PATH)
        Utility.save_json(self.schema_status, path, sort_keys=True)

    def __analyse(self, kind: str, schema: dict) -> str:
        b_schema = Utility.load_json(self.baseline_schemas[kind])
        self.__swap_file_with_kind_reference(schema)
        a_as_str = json.dumps(schema)
        b_as_str = json.dumps(b_schema)
        b_as_str = b_as_str.replace(self.AUTHORITY_VARIABLE, Constants.DEFAULT_KIND_AUTHORITY)
        b_schema = json.loads(b_as_str).get('schema')
        b_as_str = json.dumps(b_schema)
        str_equal = a_as_str == b_as_str
        report = list()
        self.__count = 0
        self.__recursively_compare(schema, b_schema, report)
        if len(report) > 0 or not str_equal:
            prefix = 'Changes: '
            if not str_equal:
                prefix += 'Differences: '
            result = prefix + '; <br />'.join(report)
        else:
            result = 'No Changes'
        return result

    def __swap_file_with_kind_reference(self, schema):
        if isinstance(schema, dict):
            for key, val in schema.items():
                if key == Constants.D_REF:
                    dep = self.dependencies.get(val.split('/')[-1].replace(Constants.JSON_EXTENSION, ''))
                    if dep is not None:
                        schema[key] = dep[Constants.SYS_KIND]
                elif isinstance(val, list) or isinstance(val, dict):
                    self.__swap_file_with_kind_reference(val)
        elif isinstance(schema, list):
            for item in schema:
                self.__swap_file_with_kind_reference(item)

    def __recursively_compare(self, c_schema: Union[dict, list], b_schema: Union[dict, list], report: list):
        if isinstance(b_schema, dict):
            keys = self.__merge_keys(c_schema, b_schema)
            for key in keys:
                if key not in c_schema or key not in b_schema:
                    if not key.startswith('x-osdu'):
                        if key not in c_schema:
                            which = 'current'
                            what = 'removed from'
                        else:
                            which = 'baseline'
                            what = 'added to'
                        if key in self.JSON_KEYS:
                            report.append(
                                '{} {} {} schema'.format(self.__key_in_context(self.__parent_key, key), what, which))
                        else:
                            report.append('{} {} {} schema'.format(key, what, which))
                else:
                    c = c_schema[key]
                    b = b_schema[key]
                    if isinstance(b, dict) or isinstance(b, list):
                        self.__parent_key = key
                        self.__recursively_compare(c, b, report)
                        self.__parent_key = ''  # reset
                    elif c != b:
                        report.append(
                            'Different values for {}'.format(self.__key_in_context(self.__parent_key, key)))
                    else:
                        self.__count += 1
        elif isinstance(b_schema, list):
            l_b = len(b_schema)
            l_c = len(c_schema)
            if l_c != l_b:
                report.append('Different array length; current schema {}, baseline {}'.format(l_c, l_b))
            for i in range(0, min(l_c, l_b)):
                c = c_schema[i]
                b = b_schema[i]
                if isinstance(c, dict) or isinstance(c, list):
                    self.__recursively_compare(c, b, report)
                elif c != b:
                    report.append('Different values for index {}: current "{}" versus baseline "{}"'.format(i, c, b))
                else:
                    self.__count += 1

    @staticmethod
    def __key_in_context(parent_key: str, key: str) -> str:
        parts = list()
        if len(parent_key) > 0:
            parts.append(parent_key)
        parts.append(key)
        return '.'.join(parts)

    @staticmethod
    def __merge_keys(c_schema: dict, b_schema: dict) -> list:
        keys = list(c_schema.keys())
        for key in b_schema.keys():
            if key not in keys:
                keys.append(key)
        return keys
