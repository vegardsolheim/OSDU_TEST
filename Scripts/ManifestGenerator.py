import contextlib
import copy
import datetime
from datetime import timezone

import pytz
import json
import os
import re
import pathlib
import urllib
import fnmatch
import argparse
import warnings
from typing import Union, Tuple, Any
import git.exc
import gitdb.exc
from git import Repo

from Scripts.Constants import Constants
from Scripts.Utility import Utility
from Scripts.Logger import Logger
from Scripts.Progress import Progress
from Scripts.UoMConfigurations import UoMConfigurations
from Scripts.ItemsRequiringUpdates import ItemsRequiringUpdates
from Scripts.WorkbookReader import WorkbookReader, PPDMUtility
from Scripts.ChangeReport import MigrationGuide
from Scripts.PPDMLists import PPDMLists
from Scripts.OsduSpellChecker import OsduSpellChecker
from Scripts.TypeCatalog import TypeCatalog


class RvConstants(object):
    COMMIT = 'commit'
    DATE = 'date'
    DATA_SOURCE = 'Source'
    DATA_SOURCE_FMT = 'Workbook {}; commit SHA {}.'
    COMMIT_DATE = 'CommitDate'
    SHA = 'sha'
    BRANCH = 'branch'
    SHA_DICT = 'sha_dictionary'
    PATH = 'path'
    MANIFEST = 'manifest'
    NO_OF_RECORDS = 'numberOfRecords'
    # relevant folders
    AUTHORING = 'Authoring'
    PUBLISHED = 'Published'
    CACHE = 'Cache'
    RESOURCES = 'Resources'
    IOGP = 'IOGP'
    CRS_CT = 'CRS_CT'
    CHANGE_LOGS = 'ChangeLogs'
    COMPARE_TO_AREA = 'CompareToArea'
    ROOT = Constants.SCHEMA_ROOT
    MANIFEST_KIND = 'osdu:wks:Manifest:1.0.0'  # the schema version of the Manifest
    REFERENCE_DATA = 'ReferenceData'
    JSON = '.json'
    UNPACK_JSON = 'UNPACK_JSON:'
    DEPENDENCIES = 'ReferenceValueTypeDependencies'
    INGESTION = 'IngestionSequence'
    TO_ORDER = 'ManifestsToBeInternallyOrdered'
    # schema symbols
    ARRAY = '[]'
    NESTED = '.'
    ARRAY_LIST_SEPARATOR = '|'
    GOV_CODES = ['FIXED', 'OPEN', 'LOCAL']
    # constants to be replaced
    SRN_NAMESPACE_PREFIX = Constants.MANIFEST_SRN_NAMESPACE
    SRN_NAMESPACE_PREFIX_VALUE = SRN_NAMESPACE_PREFIX
    SCHEMA_AUTHORITY_SOURCE = 'osdu:wks'
    SCHEMA_AUTHORITY_SOURCE_VALUE = SCHEMA_AUTHORITY_SOURCE
    DATA_OWNERS_GROUP = '{{DATA_OWNERS_GROUP}}'
    DATA_OWNERS_GROUP_VALUE = DATA_OWNERS_GROUP
    DATA_VIEWERS_GROUP = '{{DATA_VIEWERS_GROUP}}'
    DATA_VIEWERS_GROUP_VALUE = DATA_VIEWERS_GROUP
    ISO_3166_ALPHA_2_CODE = '{{ISO_3166_ALPHA_2_CODE}}'
    ISO_3166_ALPHA_2_CODE_VALUE = ISO_3166_ALPHA_2_CODE
    LEGAL_TAG = '{{LEGAL_TAG}}'
    LEGAL_TAG_VALUE = LEGAL_TAG
    TAGS_TO_SWAP = [SRN_NAMESPACE_PREFIX, SCHEMA_AUTHORITY_SOURCE, DATA_OWNERS_GROUP, DATA_VIEWERS_GROUP,
                    ISO_3166_ALPHA_2_CODE, LEGAL_TAG]
    VALUES_FOR_TAGS = []
    META_KEY = 'meta[]'
    # composed, fixed values
    ACL = {'owners': [DATA_OWNERS_GROUP], 'viewers': [DATA_VIEWERS_GROUP]}
    LEGAL = {'legaltags': [LEGAL_TAG], 'otherRelevantDataCountries': [ISO_3166_ALPHA_2_CODE]}
    UTF8 = 'utf-8'
    # exclusions
    EXCLUDED_COLUMNS = ['Action', 'Comment (COMPANY: insert comment)', 'State', '(COMMENTS: insert comment)',
                        META_KEY, 'Comment', WorkbookReader.WORKBOOK_ROW_NUMBER]
    EXCEPTION_WORKBOOKS = ['UnitOfMeasureConfiguration.1.xlsx']
    UOM_CONFIG = EXCEPTION_WORKBOOKS[0]
    EXCLUDED_WORKBOOKS = [Constants.ALL_REFERENCE_VALUES_WB,
                          'Issues-' + Constants.OSDU_CRS_CT_CATALOG_XLS, *EXCEPTION_WORKBOOKS]
    ACTION = EXCLUDED_COLUMNS[0]
    STATE = EXCLUDED_COLUMNS[2]
    DO_NOT_ADD = ['Rejected', 'Deferred', 'Skip', 'Remove']
    #
    CODE = 'Code'
    NAME = 'Name'
    DESCRIPTION = 'Description'
    UNIT = 'Unit'
    ID = 'ID'
    SYMBOLS = [',', ';', '[', ']', '{', '}', '(', ')', '°', '&', '@', '#', '/', '|', '\\', '!', '+', '$',
               "'", '"', '=', '<', '>', '?', ':', '%', '*', '“', '”', '…', '~']
    RX = '[' + re.escape(''.join(SYMBOLS)) + ']'
    OSDU_R3_DATE = datetime.datetime(year=2020, month=9, day=1, hour=12, minute=0, second=0, tzinfo=pytz.UTC)
    KEEP_ORIGINAL_ID = True
    FANCY_ID = False
    ADD_ENERGISTICS_PREFIX = False
    # context
    CURRENT_ENTITY = ''
    SPELL = None
    YOUNGEST_COMMIT = 'youngest_commit'
    TYPE_MAPPINGS_PATH = 'TypeMappings.json'
    OSDU = 'OSDU'
    ALIAS_NAME = 'AliasName'
    CHANGE_LOG = 'ChangeLog'
    SYS_LAST_UPDATED = 'LastUpdated'
    SYS_UPDATE_MESSAGE = 'UpdateMessage'
    SYS_SUPERSEDED_BY = 'SupersededBy'
    SYS_MIGRATE_TO = 'MigrateToKind'
    REGENERATE = 'Regenerate'
    CHANGES_SINCE = 'Changes since:'
    PPDM_URL_NOTE = 'PPDM Association URL<br>_(Requires a PPDM member or guest account)_'
    PPDM_URL_NOTE_FMT = 'PPDM Association "{}" URL _(Requires a PPDM member or guest account)_'
    PPDM_URL_EXT = 'PPDM Reference'
    __LAST_UPD = datetime.datetime.now(timezone.utc)

    def __init__(self):
        value = os.getenv('SRN_NAMESPACE')
        if value is not None:
            RvConstants.SRN_NAMESPACE_PREFIX_VALUE = value
        value = os.getenv('SCHEMA_AUTHORITY_SOURCE')
        if value is not None:
            RvConstants.SCHEMA_AUTHORITY_SOURCE_VALUE = value
        value = os.getenv('DATA_OWNERS_GROUP')
        if value is not None:
            RvConstants.DATA_OWNERS_GROUP_VALUE = value
        value = os.getenv('DATA_VIEWERS_GROUP')
        if value is not None:
            RvConstants.DATA_VIEWERS_GROUP_VALUE = value
        value = os.getenv('ISO_3166_ALPHA_2_CODE')
        if value is not None:
            RvConstants.ISO_3166_ALPHA_2_CODE_VALUE = value
        value = os.getenv('LEGAL_TAG')
        if value is not None:
            RvConstants.LEGAL_TAG_VALUE = value
        RvConstants.VALUES_FOR_TAGS = [RvConstants.SRN_NAMESPACE_PREFIX_VALUE,
                                       RvConstants.SCHEMA_AUTHORITY_SOURCE_VALUE,
                                       RvConstants.DATA_OWNERS_GROUP_VALUE, RvConstants.DATA_VIEWERS_GROUP_VALUE,
                                       RvConstants.ISO_3166_ALPHA_2_CODE_VALUE, RvConstants.LEGAL_TAG_VALUE]
        RvConstants.SPELL = OsduSpellChecker()

    @staticmethod
    def base_type(path: str) -> str:
        name = os.path.splitext(os.path.basename(path))[0]
        if not name.split('.')[-1].isdigit():
            name = '.'.join(name.split('.')[:-1])
        return name

    @staticmethod
    def kind_to_id_prefix(kind: str) -> str:
        e_name = ':'.join(kind.split(':')[:-1])
        return e_name.replace(RvConstants.SCHEMA_AUTHORITY_SOURCE, RvConstants.SRN_NAMESPACE_PREFIX)

    @staticmethod
    def prn(message: str, no_count=False):
        if message:
            print(message)
        if message.endswith('Completed'):
            Progress.REF_VALUES = Progress.REF_VALUES_RANGE
        elif not no_count:
            Progress.REF_VALUES += 1
        else:
            current = datetime.datetime.now(timezone.utc)
            delta = current - RvConstants.__LAST_UPD
            if delta.total_seconds() < 2.0:
                return  # skip all to frequent updates of the GUI, takes too much time.
            RvConstants.__LAST_UPD = current
        Progress.set_gauge_reference_values_gauge_values(Progress.REF_VALUES, Progress.REF_VALUES_RANGE)

    @staticmethod
    def get_relative_path(path: str, root=None) -> str:
        root = RvConstants.ROOT if root is None else root
        base_path = os.path.abspath(root)
        rel_path = os.path.relpath(path, base_path)
        return pathlib.Path(rel_path).as_posix()

    @staticmethod
    def is_under_ppdm_governance(list_name: str) -> list[str]:
        response = []
        path = str(os.path.join(Constants.SCHEMA_ROOT, Constants.REFERENCE_VALUES,
                                RvConstants.RESOURCES, RvConstants.TYPE_MAPPINGS_PATH))
        mappings = Utility.load_json(path) if os.path.exists(path) else {}
        url_mappings = PPDMUtility.get_url_mappings()
        ppdm_urls = []
        ppdm_names = []
        for ppdm_list_name, val_dict in mappings.items():
            names = val_dict.get(RvConstants.OSDU, '').split('|')
            alias = val_dict.get(RvConstants.ALIAS_NAME, '')
            if list_name in names and alias:
                ppdm_names.append(f'{alias} "**{ppdm_list_name}**"')
                for entity_version, urls in url_mappings.items():
                    if Constants.entity_name_from_entity_version(entity_version) == list_name:
                        for url in urls:
                            if url not in ppdm_urls:
                                if '=' in url:
                                    name = url.split('=')[-1]
                                else:
                                    name = url.split('/')[-1].replace('.aspx', '')
                                if 'ppdm.org' in url:
                                    note = RvConstants.PPDM_URL_NOTE_FMT.format(name)
                                else:
                                    note = f'Additional External Reference {name}'
                                link = f'[{note}]({url})'
                                if link not in ppdm_urls:
                                    ppdm_urls.append(link)
        if ppdm_names:
            names = ', '.join(sorted(ppdm_names, key=str.casefold))
            response.append(f'* This list is curated and governed by PPDM under the name(s): {names}')
            response.extend(f'  * {link}' for link in ppdm_urls)
        return response

    @staticmethod
    def create_id(in_code: str) -> str:
        # First decode to handle already-encoded values (e.g., Mud%20Filtrate),
        # then encode cleanly to prevent double-encoding
        decoded = urllib.parse.unquote(in_code)
        return urllib.parse.quote(decoded, safe=':', encoding=Constants.UTF8)


class ReferenceValueTypeDependencies(object):
    def __init__(self):
        Logger.stage_info_push('ReferenceValueTypeDependencies')
        path = str(os.path.join(RvConstants.ROOT, Constants.REFERENCE_VALUES, *Constants.MANIFESTS_FOLDER,
                                Constants.REFERENCE_DATA_GROUP_TYPE,
                                RvConstants.DEPENDENCIES + RvConstants.JSON))
        self.__dependencies = Utility.load_json(path)
        self.__merged_manifests = self.__dependencies.get(Constants.MERGED_MANIFESTS, {})
        self.__ingestion_sequence = self.__dependencies.get(RvConstants.INGESTION, [])
        self.__manifests_to_be_ordered = self.__dependencies.get(RvConstants.TO_ORDER, [])
        self.merged_manifests = {}
        self.__merged_manifest_components = []
        for key, value in self.__merged_manifests.items():
            mm = value.get(Constants.MERGED_MANIFEST)
            if mm is not None and mm not in self.merged_manifests:
                self.merged_manifests[mm] = value.get(Constants.COMPONENTS, [])
            self.__merged_manifest_components.append(key)
        Logger.stage_info_pop()

    def ingestion_sequence(self) -> list:
        return self.__ingestion_sequence

    def manifests_to_be_ordered(self) -> list:
        return self.__manifests_to_be_ordered

    def is_component_of_merged_manifest(self, path_or_manifest_name: str) -> bool:
        if os.path.isfile(path_or_manifest_name):
            name = os.path.splitext(os.path.basename(path_or_manifest_name))[0]
        else:
            name = path_or_manifest_name.replace(Constants.JSON_EXTENSION, '')
        return name in self.__merged_manifest_components

    def get_merged_manifest(self, value_type) -> Union[str, None]:
        return self.__merged_manifests.get(value_type, {}).get(Constants.MERGED_MANIFEST)

    def all_merged_manifests(self) -> list[str]:
        results = []
        for k, mm in self.__merged_manifests.items():
            if m_name := mm.get(Constants.MERGED_MANIFEST):
                if m_name not in results:
                    results.append(m_name)
        return results


class JsonManifests(object):
    def __init__(self, repo: Repo):
        self.fixed = {}
        self.open = {}
        self.local = {}
        self.all = {}
        look_up = [self.fixed, self.open, self.local]
        self.preferred = {}
        gov_dicts = [self.fixed, self.open, self.local]
        if repo:
            ref_values_manifests = f'{Constants.REFERENCE_VALUES}/{Constants.MANIFESTS_FOLDER[0]}'
            for (_path, _stage) in repo.index.entries.keys():
                if _path.startswith(ref_values_manifests):
                    for i, gov in enumerate(RvConstants.GOV_CODES):
                        if gov in _path:
                            fn = os.path.basename(os.path.splitext(_path)[0])
                            d = gov_dicts[i]
                            d[fn] = _path
                            self.all[fn] = _path
        else:
            self.__local_manifests()
        for i in range(len(RvConstants.GOV_CODES)):
            for vt, fn in look_up[i].items():
                if vt not in self.preferred:
                    self.preferred[vt] = fn

    def manifests_per_kind(self, kind: str) -> list[str]:
        kind_as_file = kind.split(Constants.SEPARATOR_UNESCAPED)[-1].replace(':', '.')
        scratch = {len(fn): fn for key, fn in self.all.items() if key.startswith(kind_as_file)}
        return [scratch[key] for key in sorted(scratch.keys())]

    def manifest_for_value_type(self, value_type: str) -> Union[str, None]:
        return self.preferred.get(value_type)

    def __local_manifests(self):
        lut = {RvConstants.GOV_CODES[0]: self.fixed, RvConstants.GOV_CODES[1]: self.open,
               RvConstants.GOV_CODES[2]: self.local}
        for gov in RvConstants.GOV_CODES:
            target = lut[gov]
            paths = Utility.find_files([Constants.REFERENCE_VALUES, *Constants.MANIFESTS_FOLDER,
                                        Constants.REFERENCE_DATA_GROUP_TYPE, gov],
                                       Constants.SCHEMA_ROOT)
            for path in paths:
                rel_path = RvConstants.get_relative_path(path, Constants.SCHEMA_ROOT)
                fn = os.path.basename(os.path.splitext(path)[0])
                target[fn] = rel_path
                self.all[fn] = path

    @staticmethod
    def file_name_to_kind(file_name: str) -> str:
        if name := TypeCatalog.extract_name(f'{file_name}{Constants.JSON_EXTENSION}'):
            return f'{Constants.REFERENCE_DATA_GROUP_TYPE}{Constants.SEPARATOR_UNESCAPED}{name}'
        return file_name

    @staticmethod
    def file_name_to_id_match(file_name: str) -> str:
        kind = TypeCatalog.kind_for_manifest(file_name)
        if kind.startswith(Constants.OSDU_WKS):
            kind = kind.split(':')[2]
        return kind.replace('.', '\\.')


class OrderManifestForReferentialIntegrity(object):
    def __init__(self, dependencies: ReferenceValueTypeDependencies, look_up: JsonManifests):
        self.__dependencies = dependencies
        self.__manifest_look_up = look_up

    def order_manifest(self, value_type: str):
        fn = os.path.join(Constants.SCHEMA_ROOT, self.__manifest_look_up.manifest_for_value_type(value_type))
        if os.path.isfile(fn):
            manifest = Utility.load_json(fn)
            types_to_watch = self.__types_to_watch(value_type)
            records = manifest.get(RvConstants.REFERENCE_DATA, [])
            rewrite, values = self.__sort_manifest(records, types_to_watch)
            if rewrite:
                jm = {Constants.SYS_KIND: RvConstants.MANIFEST_KIND, RvConstants.REFERENCE_DATA: values}
                path = fn
                if len(values) != len(records):
                    path = f'{fn}.truncated{RvConstants.JSON}'
                    Logger.log_error_or_warning(f'Error: {value_type} contains unresolved references.\n'
                                                f'   Original# {len(records)}, valid# {len(values)}\n'
                                                f'   Scratch manifest: {path}')
                Utility.save_json(jm, path)

    def __types_to_watch(self, value_type: str) -> re.Pattern:
        to_watch = self.__dependencies.merged_manifests.get(value_type)
        if to_watch is None:
            to_watch = [value_type]
        kinds = [JsonManifests.file_name_to_id_match(vt) for vt in to_watch]
        match = f"^.+:({'|'.join(kinds)}):.+$"
        return re.compile(match)

    def __sort_manifest(self, records: list, types_to_watch: re.Pattern) -> Tuple[bool, list]:
        already_done_ids = []
        do_records_later = []
        final_records = []
        self.__sort_one_cycle(records, types_to_watch, already_done_ids, do_records_later, final_records)
        to_do = len(do_records_later)
        limit = 100
        n = 0
        while to_do > 0:
            to_do_records = do_records_later
            do_records_later = []
            self.__sort_one_cycle(to_do_records, types_to_watch, already_done_ids, do_records_later, final_records,
                                  n == limit)
            to_do = len(do_records_later)
            n += 1
            if n > limit:
                break
        result = final_records
        return n > 0, result

    def __sort_one_cycle(self, records: list, types_to_watch: re.Pattern,
                         already_done_ids: list, do_records_later: list, final_records: list, report=False):
        for record in records:
            msg = []
            rid = record['id']
            all_referenced_ids = []
            self.__get_all_relationship_ids(record[Constants.SYS_DATA], types_to_watch, all_referenced_ids)
            ok = True
            for ref_id in all_referenced_ids:
                if ref_id[:-1] == rid:
                    pass  # self-references must be tolerated (PropertyType)
                elif ref_id[:-1] not in already_done_ids:
                    ok = False
                    if report:
                        msg.append(ref_id)
            if ok:
                already_done_ids.append(rid)
                final_records.append(record)
            else:
                do_records_later.append(record)
            if report:
                Logger.log_error_or_warning('Unresolved Reference(s) in record id {}:\n{}'.format(rid, '\n'.join(msg)))

    @staticmethod
    def __get_all_relationship_ids(data: dict, types_to_watch: re.Pattern, all_relationships: list):
        for value in data.values():
            OrderManifestForReferentialIntegrity.__get_all_relationship_ids_any(value, types_to_watch,
                                                                                all_relationships)

    @staticmethod
    def __get_all_relationship_ids_any(value, types_to_watch: re.Pattern, all_relationships: list):
        if isinstance(value, str) and types_to_watch.match(value):
            if value not in all_relationships:
                all_relationships.append(value)
        elif isinstance(value, list):
            OrderManifestForReferentialIntegrity.__get_all_relationship_ids_list(value, types_to_watch,
                                                                                 all_relationships)
        elif isinstance(value, dict):
            OrderManifestForReferentialIntegrity.__get_all_relationship_ids(value, types_to_watch,
                                                                            all_relationships)

    @staticmethod
    def __get_all_relationship_ids_list(data: list, types_to_watch: re.Pattern, all_relationships: list):
        for value in data:
            OrderManifestForReferentialIntegrity.__get_all_relationship_ids_any(value, types_to_watch,
                                                                                all_relationships)


class ChangesSince(object):
    def __init__(self):
        self.since_date, self.md_path, self.details_md_path = self.__changes_since()
        self.change_dict = {}
        kind = None
        if os.path.exists(self.details_md_path):
            lines = Utility.load_md(self.details_md_path)
            for line in lines:
                if line.startswith('## '):
                    kind = line.split('`')[1]
                    self.change_dict[kind] = {}

                if not kind:
                    continue
                if change := self.__change_log_record(line.strip()):
                    rid = f'{RvConstants.kind_to_id_prefix(kind)}:{change[Constants.SYS_ID]}'
                    change[Constants.SYS_ID] = rid  # update the id
                    self.change_dict[kind][rid] = change

    @staticmethod
    def __change_log_record(line: str) -> Union[dict, None]:
        parts = line.split('|')
        if len(parts) > 4 and 'Record `id`' not in parts[1] and '---' not in parts[1]:
            return {Constants.SYS_ID: parts[1],
                    RvConstants.SYS_LAST_UPDATED: parts[2],
                    RvConstants.SYS_UPDATE_MESSAGE: parts[3],
                    RvConstants.SYS_SUPERSEDED_BY: parts[4]}
        return None

    def add_one_change_log_record(self, kind: str, rid: str, changes: dict):
        changes_per_kind = self.change_dict.get(kind, {})
        changes_per_kind[rid] = changes
        self.change_dict[kind] = changes_per_kind

    @staticmethod
    def __changes_since() -> Tuple[datetime.date, str, str]:
        read_mes = ReferenceCatalogs.find_files([Constants.REFERENCE_VALUES_REPO, RvConstants.CHANGE_LOGS],
                                                search_expression=Constants.README_MD)
        prev_dt = datetime.date.min
        path = ''
        changes_since_path = ''
        for read_me in read_mes:
            dt = ChangesSince.__read_changes_since(read_me)
            if dt > prev_dt:
                prev_dt = dt
                path = read_me
                changes_since_path = os.path.join(os.path.dirname(path), f'ChangesAfter-{str(prev_dt)}.md')
        return prev_dt, path, changes_since_path

    @staticmethod
    def __read_changes_since(md_path: str) -> datetime.date:
        if os.path.isfile(md_path):
            lines = Utility.load_md(md_path)
            for line in lines:
                if line.startswith(RvConstants.CHANGES_SINCE):
                    dts = line.replace(RvConstants.CHANGES_SINCE, '').strip().split(' ')[0]
                    return datetime.date.fromisoformat(dts)
        return datetime.date.min

    @staticmethod
    def __changes_with_supersedes(changes: dict) -> bool:
        any_superseded = False
        for change in changes.values():
            any_superseded = any_superseded or change.get(RvConstants.SYS_SUPERSEDED_BY)
            if any_superseded:
                return any_superseded
        return any_superseded

    @staticmethod
    def __create_table(kind: str, changes: dict, lines: list, since: datetime.date):
        add_header = True
        add_link = False
        any_superseded = ChangesSince.__changes_with_supersedes(changes)
        hdr1 = '|Record `id` | Date | Change Note |'
        hdr2 = '|---|---|---|'
        fmt = '|{}|{}|{}|'
        if any_superseded:
            hdr1 += ' Superseded by Name |'
            hdr2 += '---|'
            fmt += '{}|'
        for rid, change in changes.items():
            chg_str = change.get(RvConstants.SYS_LAST_UPDATED, '1900-01-01')
            chg_date = datetime.date.fromisoformat(chg_str)
            if chg_date >= since:
                if add_header:
                    add_header = False
                    add_link = True
                    lines.extend(['', f'## `{kind}`', '', hdr1, hdr2])
                columns = [rid.split(':', 2)[-1],
                           change.get(RvConstants.SYS_LAST_UPDATED, '-'),
                           change.get(RvConstants.SYS_UPDATE_MESSAGE, '-')]
                if any_superseded:
                    columns.append(change.get(RvConstants.SYS_SUPERSEDED_BY, ' '))
                lines.append(fmt.format(*columns))
        if add_link:
            lines.extend(['', '[Back to TOC](#TOC)'])

    def __update_milestone_readme(self):
        if not os.path.isfile(self.md_path):
            return
        lines = Utility.load_md(self.md_path)
        found = any(line.startswith('* [Detailed Change Log') for line in lines)
        if not found:
            idx = next((i + 1 for i, line in enumerate(lines) if line.startswith(RvConstants.CHANGES_SINCE)), None)
            info = f'* [Detailed Change Log]({os.path.basename(self.details_md_path)}) for reference values.'
            lines.insert(idx + 1, '')
            lines.insert(idx + 1, info)
            Utility.save_md(lines, self.md_path)

    def save(self):
        if self.since_date == datetime.date.min:
            return  # give up
        lines = ['<a name="TOC"></a>', '', '[[_TOC_]]', '', '# Reference Value Changes']
        for kind, changes in self.change_dict.items():
            self.__create_table(kind, changes, lines, self.since_date)
        Utility.save_md(lines, self.details_md_path)
        self.__update_milestone_readme()


class MigrationResources(object):
    UPGRADE_FOLDER = 'SchemaAndValueUpgrade'
    UPGRADE_RESOURCES = 'ValueUpgradeResources'
    CONFIGURATIONS = 'Configurations'
    DEPRECATED_RE = re.compile('DEPRECATED: Please use Code=\"([^\]]+)\" with Name=\"([^\]]+)\" instead.')
    PARTITION_ID = RvConstants.SRN_NAMESPACE_PREFIX  # use the same variable as in the rest of the system.
    RESOURCES_PATH = str(os.path.join(Constants.SCHEMA_ROOT, Constants.REFERENCE_VALUES,
                                      RvConstants.RESOURCES, 'OSDU', UPGRADE_FOLDER,
                                      UPGRADE_RESOURCES))
    CONFIGURATION_PATH = os.path.join(RESOURCES_PATH, CONFIGURATIONS)

    def __init__(self, dependencies: ReferenceValueTypeDependencies):
        self.__dependencies = dependencies
        self.__type_inventory = TypeCatalog().reference_type_names
        self.__migration_resources = {}
        for folder in ['FIXED', 'OPEN', 'LOCAL']:
            files = ReferenceCatalogs.find_files([Constants.SCHEMA_ROOT, Constants.REFERENCE_VALUES,
                                                  *Constants.MANIFESTS_FOLDER, Constants.REFERENCE_DATA_GROUP_TYPE,
                                                  folder],
                                                 RvConstants.ROOT,
                                                 search_expression='*.json')
            for file in files:
                if self.__dependencies.is_component_of_merged_manifest(file):
                    continue  # skip, we get all records via the merged manifest
                manifest = Utility.load_json(file)
                for record in manifest.get(RvConstants.REFERENCE_DATA, []):
                    self.__scan(record)
        self.__save()

    def __scan(self, record: dict):
        rid = record.get(Constants.SYS_ID)
        description = record.get(Constants.SYS_DATA, {}).get(RvConstants.DESCRIPTION)
        if rid and description:
            if result := self.DEPRECATED_RE.findall(description):
                code, _ = result[0]
                target_type, code = self.__fish_target_type_from_superseded_code(code)
                with contextlib.suppress(IndexError):
                    self.__scan_for_superseded(rid, code, target_type)

    def __scan_for_superseded(self, rid: str, code: str, target_type: str):
        parts = rid.split(':', maxsplit=2)
        if len(parts) < 3:
            return
        parts[2] = code
        if target_type:
            parts[1] = target_type
        deprecated = rid
        superseded = ':'.join(parts)
        source_kind = f'{RvConstants.SCHEMA_AUTHORITY_SOURCE}:{deprecated.split(":")[1]}'
        target_kind = f'{RvConstants.SCHEMA_AUTHORITY_SOURCE}:{superseded.split(":")[1]}:' \
            if target_type else None
        deprecated = self.__handle_partition(deprecated)
        superseded = self.__handle_partition(superseded)
        self.__add_one_mapping(source_kind, target_kind, deprecated, superseded)

    def __fish_target_type_from_superseded_code(self, code: str) -> Tuple[Union[str, None], str]:
        code_out = code
        target_type = None
        if ':' in code:
            target_type = code.split(':')[0]
            if target_type in self.__type_inventory:
                target_type = f'{Constants.REFERENCE_DATA_GROUP_TYPE}{Constants.SEPARATOR_UNESCAPED}{target_type}'
                code_out = code.split(':', 1)[-1]
            else:
                target_type = None
        return target_type, code_out

    def __add_one_mapping(self, source_kind: str, target_kind: Union[str, None], deprecated: str, superseded: str):
        source_kind_config = self.__migration_resources.get(source_kind, {})
        if deprecated in source_kind_config:
            Logger.log_error_or_warning(f'Warning: duplicate deprecation for {deprecated}')
        source_kind_config[deprecated] = {RvConstants.SYS_SUPERSEDED_BY: superseded}
        if target_kind:
            source_kind_config[deprecated][RvConstants.SYS_MIGRATE_TO] = target_kind
        self.__migration_resources[source_kind] = source_kind_config

    def __save(self):
        md_path = os.path.join(Constants.SCHEMA_ROOT, Constants.REFERENCE_VALUES,
                               self.RESOURCES_PATH, Constants.README_MD)
        lines = []
        for source_kind, configuration in self.__migration_resources.items():
            file_name = f'{source_kind.split(Constants.SEPARATOR_UNESCAPED)[1]}{RvConstants.JSON}'
            path = os.path.join(self.CONFIGURATION_PATH, file_name)
            rel_path = RvConstants.get_relative_path(path, os.path.dirname(md_path))
            Utility.save_json(configuration, path, sort_keys=True)
            lines.append(f'| [{source_kind}]({rel_path}) | {len(configuration)} |')
        lines = sorted(lines, key=str.casefold)
        lines = ['# Reference Value Migration Resources', '',
                 f'In total {len(self.__migration_resources)} reference-value lists provide migration configurations:',
                 '',
                 '| `kind` with Migration Configurations | Number of Configurations |',
                 '|---|---:|',
                 *lines]
        Utility.save_md(lines, md_path)

    @staticmethod
    def __handle_partition(record_id: str) -> str:
        parts = record_id.split(':')
        parts[0] = MigrationResources.PARTITION_ID
        return ':'.join(parts) + ':'


class IntegrityTest(object):
    def __init__(self, ingestion_sequence_path: str):
        Logger.stage_info_push('Integrity Test')
        self.known_ids = []
        ingestion_sequence = Utility.load_json(ingestion_sequence_path)
        self.current_record_id = None
        print('Starting referential integrity test...')
        self.missing_references = []
        for item in ingestion_sequence:
            vt = item.get('Key')
            Logger.stage_info_push(vt)
            rp = str(os.path.join(Constants.SCHEMA_ROOT, item.get('FileName')))
            self.current_kind = item.get(Constants.SYS_KIND, 'Error in kind')
            if vt is not None and os.path.isfile(rp):
                if rp == 'Missing':
                    continue
                RvConstants.prn(f'...{self.current_kind}')
                catalog = Utility.load_json(rp)
                unique_ids = []
                for n, member in enumerate(catalog.get(RvConstants.REFERENCE_DATA, [])):
                    mid = member.get(Constants.SYS_ID)
                    self.current_record_id = mid
                    rps = rp.replace(Constants.SCHEMA_ROOT, '')
                    if mid is None:
                        Logger.log_error_or_warning(f'Error: missing record id in {rps}')
                        continue
                    elif mid.endswith('.'):  # See issue #658; other Storage limitations are already prevented.
                        Logger.log_error_or_warning(f'Error: record id ending with a dot {rps} id="{mid}"')
                    elif mid not in unique_ids:
                        unique_ids.append(mid)
                        if mid not in self.known_ids:
                            self.known_ids.append(mid)
                    else:
                        Logger.log_error_or_warning(f'Error: duplicate record id {mid} in {rps}')
                    RvConstants.prn('', True)  # GUI refresh at some intervals
                    self.__check_referential_integrity_dict(member)
            Logger.stage_info_pop()
        if self.missing_references:
            Logger.log_error_or_warning(
                'Summary of missing record ids:\n{}'.format('\n   '.join(sorted(self.missing_references))))
        RvConstants.prn('Finished Referential Integrity Test', True)
        Logger.stage_info_pop()

    def __check_referential_integrity_dict(self, record: dict):
        for key, value in record.items():
            if key not in [Constants.SYS_ID, Constants.SYS_KIND, RvConstants.DESCRIPTION, 'RelationshipTargetKind']:
                self.__scan_external_references(value)

    def __scan_external_references(self, value):
        if isinstance(value, dict):
            self.__check_referential_integrity_dict(value)
        elif isinstance(value, list):
            self.__check_referential_integrity_list(value)
        elif (isinstance(value, str) and Constants.REFERENCE_DATA_GROUP_TYPE in value
              and Constants.SEPARATOR_UNESCAPED in value
              and not value.startswith(RvConstants.SCHEMA_AUTHORITY_SOURCE) and value.endswith(':')):
            sid = value[:-1]  # strip the colon
            if sid not in self.known_ids:
                Logger.log_error_or_warning(
                    f'Error: Catalog {self.current_kind} member {self.current_record_id} refers to non-existing {sid}'
                )
                if sid not in self.missing_references:
                    self.missing_references.append(sid)

    def __check_referential_integrity_list(self, record: list):
        for value in record:
            self.__scan_external_references(value)


class ReferenceCatalogs(object):
    FILES = {}
    COMMUNITY_FILES = {}
    #         "Source": "Workbook Published/BitDullCode.1.0.0.xlsx; commit SHA f5dc1f98.",
    SOURCE_RE = re.compile('Workbook ([^\]]+); commit SHA ([^\]]+).')
    __KNOWN_ISSUES_FILE = str(os.path.join(Constants.REFERENCE_VALUES_REPO, RvConstants.CHANGE_LOGS,
                                           'KnownIssues.json'))
    VALUES = 'Values'
    DROPPED = 'Dropped Items'
    CHANGED = "Changed Items"
    NEW_ONE = 'New Items'
    COUNT = 'Count'
    __IGNORE_PTY = ['ID', 'AliasNameTypeID']
    __CATALOG_CACHE = {}
    __NAME_2_MANIFEST_KEYS = {}
    __KNOWN_ISSUES = {
        'FlowTestType.1': {
            VALUES: [
                "{{NAMESPACE}}:reference-data--FlowTestType:Multirate%20Test",
                "{{NAMESPACE}}:reference-data--FlowTestType:Production%20test",
                "{{NAMESPACE}}:reference-data--FlowTestType:Injection%20flow%20test"
            ]
        },
        'SchemaUpgradeSpecification': {
            VALUES: [
                "{{NAMESPACE}}:reference-data--SchemaUpgradeSpecification:osdu:wks:master-data--TubularAssembly:1.0.0",
                "{{NAMESPACE}}:reference-data--SchemaUpgradeSpecification:osdu:wks:master-data--TubularComponent:1.0.0",
                "{{NAMESPACE}}:reference-data--SchemaUpgradeSpecification:osdu:wks:master-data--TubularExternalComponent:1.0.0",
                "{{NAMESPACE}}:reference-data--SchemaUpgradeSpecification:osdu:wks:master-data--TubularUmbilical:1.0.0",
                "{{NAMESPACE}}:reference-data--SchemaUpgradeSpecification:osdu:wks:work-product-component--WellFluidsReport:1.0.0",
                "{{NAMESPACE}}:reference-data--SchemaUpgradeSpecification:osdu:wks:work-product-component--WellOperationsReport:1.0.0"
            ]
        }
    }

    def __init__(self, root=os.path.join(Constants.SCHEMA_ROOT, Constants.REFERENCE_VALUES)):
        self.__load_known_issues()
        self.__dependencies = ReferenceValueTypeDependencies()
        Logger.stage_info_push('Loading ReferenceCatalogs')
        self.community = {}
        all_files = self.find_files([*Constants.MANIFESTS_FOLDER, Constants.REFERENCE_DATA_GROUP_TYPE], root)
        file_dict = {}
        for one in reversed(all_files):
            t = TypeCatalog.manifest_key(one)
            self.__add_highest_version(file_dict, t, one)
        if root == os.path.join(Constants.SCHEMA_ROOT, Constants.REFERENCE_VALUES):
            ReferenceCatalogs.FILES = file_dict
        else:
            self.community = file_dict
        Logger.stage_info_pop()

    def __load_known_issues(self):
        if os.path.isfile(self.__KNOWN_ISSUES_FILE):
            known_issues = Utility.load_json(self.__KNOWN_ISSUES_FILE)
            if known_issues:
                self.__KNOWN_ISSUES = known_issues
        else:
            Utility.save_json(self.__KNOWN_ISSUES, self.__KNOWN_ISSUES_FILE)
        
    @staticmethod
    def __add_highest_version(file_dict: dict, manifest_key: str, path: str):
        manifest_name = TypeCatalog.extract_name(manifest_key)
        so_far = ReferenceCatalogs.__NAME_2_MANIFEST_KEYS.get(manifest_name, [])
        so_far.append(path)
        ReferenceCatalogs.__NAME_2_MANIFEST_KEYS[manifest_name] = list(reversed(sorted(so_far)))
        file_dict[manifest_key] = path

    def scan_and_compare(self):
        MigrationGuide.reset()
        merged = self.__dependencies.all_merged_manifests()
        values = 'Values'
        changes = {}
        for catalog, c_path in self.community.items():
            if catalog in merged:
                continue
            l_path = ReferenceCatalogs.FILES.get(catalog)
            if l_path is not None:
                Logger.stage_info_push(os.path.basename(l_path))
                old_kind, c_records = self.__load_catalog(c_path)
                new_kind, l_records = self.__load_catalog(l_path)
                one_catalog = {}
                for sys_id_c, c_record in c_records.items():
                    # Storage in Azure doesn't permit trailing dots; in M23.0 we removed them
                    sys_id = sys_id_c[:-1] if sys_id_c.endswith('.') else sys_id_c
                    if sys_id not in l_records:
                        missing = one_catalog.get(self.DROPPED, {self.COUNT: 0, values: []})
                        missing[self.COUNT] += 1
                        missing[values].append(sys_id)
                        one_catalog[self.DROPPED] = missing
                    elif not ManifestGenerator.compare_records(l_records[sys_id], c_record):
                        chg = one_catalog.get(self.CHANGED, {self.COUNT: 0, values: []})
                        chg[self.COUNT] += 1
                        chg[values].append(sys_id)
                        one_catalog[self.CHANGED] = chg
                for sys_id, l_record in l_records.items():
                    if sys_id not in c_records:
                        added = one_catalog.get(self.NEW_ONE, {self.COUNT: 0, values: []})
                        added[self.COUNT] += 1
                        added[values].append(sys_id)
                        one_catalog[self.NEW_ONE] = added
                if catalog and one_catalog:
                    changes[catalog] = one_catalog
                    self.__update_migration_guides(new_kind, l_path, old_kind)
                Logger.stage_info_pop()
        self.__report(changes)
        Utility.save_json(changes, ManifestGenerator.CHANGE_DETAILS_PATH, sort_keys=True)

    def __report(self, changes: dict[str, dict]):
        lines = []
        for key in sorted((list(changes.keys()))):
            value = changes[key]
            if self.DROPPED in value and value[self.DROPPED].get(self.COUNT, 0) > 0 and self.__not_known(key, value):
                lines.append(f'   {key}, {value[self.DROPPED][self.COUNT]} dropped items')
        if lines:
            msg = 'Warning: Dropped reference values (consider deprecations)\n' + '\n'.join(lines) + \
                   f'\nDetails in {ManifestGenerator.CHANGE_DETAILS_PATH}'
            Logger.log_error_or_warning(msg)

    def __not_known(self, key: str, value: dict[str, dict]) -> bool:
        if key in self.__KNOWN_ISSUES:
            known = self.__KNOWN_ISSUES[key]
            if value[self.DROPPED][self.COUNT] == len(known.get(self.VALUES, [])):
                current = value[self.DROPPED].get(self.VALUES, [])
                community = known.get(self.VALUES, [])
                ok = True
                for i, _ in enumerate(current):
                    ok = ok and current[i] == community[i]
                return not ok
        return True

    @staticmethod
    def __update_migration_guides(new_kind: str, local_path: str, old_kind: str):
        if RvConstants.CRS_CT in local_path:
            return   # skip the merged file.
        entity = Constants.kind_to_entity_dependency_key(new_kind)
        MigrationGuide(old_kind, new_kind)
        gt = old_kind.split(':')[2].split(Constants.SEPARATOR_UNESCAPED)[0]
        en = old_kind.split(':')[2].split(Constants.SEPARATOR_UNESCAPED)[-1]
        sv = old_kind.split(':')[3] if len(old_kind.split(':')) == 4 else ''
        fn = f'{en}.{sv}' if sv else en
        md_path = str(os.path.join(Constants.SCHEMA_ROOT, *Constants.ER_FOLDER, gt, f'{fn}.md'))
        MigrationGuide.update_guide(entity, md_path, force=True)

    @staticmethod
    def look_up(property_name: str, value: str) -> str:
        """given the property name, check whether value is a catalog relationship and complete.
        In modern reference value workbooks the relationship is already completed by the reader
        because the reader has the proper target type in the workbook header"""
        result = value
        if isinstance(value, str):
            relationship = value.replace(RvConstants.SRN_NAMESPACE_PREFIX_VALUE, 'partition-id')
            if Constants.ANY_RECORD_ID_COMPILED.match(relationship):  # this is already a relationship, don't touch
                return value
        if (isinstance(value, str) and
                property_name not in ReferenceCatalogs.__IGNORE_PTY and property_name.endswith('ID') and
                '|' not in value):
            catalog = property_name.split('.')[-1][:-2]  # guess catalog name from property name like CatalogNameID
            if catalog in ReferenceCatalogs.__NAME_2_MANIFEST_KEYS:
                if catalog not in ReferenceCatalogs.__CATALOG_CACHE:
                    for cat in ReferenceCatalogs.__NAME_2_MANIFEST_KEYS[catalog]:
                        so_far = ReferenceCatalogs.__CATALOG_CACHE.get(catalog, [])
                        so_far.extend(ReferenceCatalogs.load_manifest_records(cat))
                        ReferenceCatalogs.__CATALOG_CACHE[catalog] = so_far
                identifier = 'ID' if catalog == 'PropertyType' else 'Code'  # Energistics PWLS exception
                identity = ReferenceCatalogs.__look_up(ReferenceCatalogs.__CATALOG_CACHE[catalog], value, identifier)
                if identity != '':  # look up success
                    result = f'{identity}:'
        return result

    @staticmethod
    def __look_up(records: list, value: str, identifier: str) -> str:
        for item in records:
            the_id = item.get(Constants.SYS_DATA, {}).get(identifier, '')
            if the_id == value:
                return item.get('id', '')
        return ''

    @staticmethod
    def load_manifest_records(path: str) -> list:
        if os.path.isfile(path):
            try:
                j_obj = Utility.load_json(path)
                return j_obj.get(RvConstants.REFERENCE_DATA) if isinstance(j_obj, dict) else []
            except json.decoder.JSONDecodeError as err:
                print(f'Error loading JSON {path}: {str(err)}.')
        return []

    @staticmethod
    def __load_catalog(path: str) -> Tuple[str, dict]:
        if os.path.isfile(path):
            try:
                j_obj = Utility.load_json(path)
                if j_obj is None or not isinstance(j_obj, dict) or RvConstants.REFERENCE_DATA not in j_obj:
                    return '', {}  # not a manifest
                kind = j_obj.get(RvConstants.REFERENCE_DATA, [{}])[0].get(Constants.SYS_KIND, '')
                return (kind,
                        {
                            record.get(Constants.SYS_ID): record
                            for record in j_obj.get(RvConstants.REFERENCE_DATA)
                        })
            except json.decoder.JSONDecodeError as err:
                print(f'Error loading JSON {path}: {str(err)}.')
        return '', {}

    @staticmethod
    def find_files(directory_parts=None, root=os.path.join(Constants.SCHEMA_ROOT, Constants.REFERENCE_VALUES),
                   search_expression='*.json'):
        """Find all JSON files in optional sub-path components and root"""
        found = []
        if directory_parts is None:
            directory_parts = []
        path = os.path.join(os.path.abspath(root), *directory_parts)
        for root, dirs, files in os.walk(path):
            found.extend(
                os.path.join(root, one_file)
                for one_file in fnmatch.filter(files, search_expression)
            )
        return found


class ManifestGenerator(object):
    ALIAS_PRP = ['AliasName', 'AliasNameTypeID', 'DefinitionOrganisationID', 'EffectiveDateTime', 'TerminationDateTime']
    NAME_ALIAS = 'NameAlias'
    CHANGE_DETAILS_PATH = os.path.join(Constants.SCHEMA_ROOT, Constants.REFERENCE_VALUES,
                                       RvConstants.COMPARE_TO_AREA, 'ChangeDetails.json')
    SKIPPED = 'skipped'
    __COMMUNITY_MIRROR = ''
    __ID_CHECK = re.compile(r'^[\w\-\.\:\%]+$')

    def __init__(self, arguments=None):
        arguments = self.__cli_arguments() if arguments is None else arguments
        self.ingestion_seq_path = str(os.path.join(Constants.SCHEMA_ROOT, Constants.REFERENCE_VALUES,
                                                   *Constants.MANIFESTS_FOLDER, Constants.REFERENCE_DATA_GROUP_TYPE,
                                                   RvConstants.INGESTION + RvConstants.JSON))
        self.n = self.__count_workbooks()
        ItemsRequiringUpdates.clear_required_update_category(ItemsRequiringUpdates.REFERENCE_VALUES_SPELLING)
        Progress.REF_VALUES = 0  # reset
        Progress.REF_VALUES_RANGE = 0
        self.force = arguments.force
        self.to_process = arguments.r
        ManifestGenerator.__COMMUNITY_MIRROR = arguments.community_repo_path
        if arguments.r is not None and isinstance(arguments.r, str):
            items = arguments.r.split(',')
            self.to_process = [Constants.MERGED_MANIFESTS]  # merge anyway
            self.to_process.extend(item.strip() for item in items)
        RvConstants()  # initialize constants using the environment
        self.last_commit_date = RvConstants.OSDU_R3_DATE
        self.dependencies = ReferenceValueTypeDependencies()
        ReferenceCatalogs()
        if arguments.report_community is not None:
            if arguments.report_community.startswith('..'):
                folder = os.path.abspath(os.path.join(Constants.SCHEMA_ROOT, arguments.report_community))
            else:
                folder = arguments.report_community
            community_folder = folder if folder.endswith(Constants.REFERENCE_VALUES) \
                else os.path.join(folder, Constants.REFERENCE_VALUES)
            print(f'Community report/compare: {community_folder}')
            community = ReferenceCatalogs(community_folder)
            community.scan_and_compare()
            return
        rng = len(self.dependencies.manifests_to_be_ordered())
        Progress.REF_VALUES_RANGE = rng + self.__compute_amount_of_work(arguments)
        ppdm_lists = PPDMLists(self.force)
        self.entity = None
        self.scanner = GitScanner(ppdm_lists)  # this deletes remaining PPDM lists from the repo
        self.data = self.__scanner_or_non_git_data(self.scanner)
        self.type_catalog = TypeCatalog()
        self.change_report_dict = ChangesSince()
        if not arguments.no_manifests or arguments.r is not None:
            self.process()
        _, self.__last_modified_sha_dict = GitScanner.make_sha_look_up()
        self.sequence_look_up = self.__create_ingestion_sequence()
        if not arguments.no_integrity_tests:
            IntegrityTest(self.ingestion_seq_path)
        self.report()
        MigrationResources(self.dependencies)  # update the migration resources based on the ChangeLog information.
        if self.scanner.untracked_or_uncommitted:
            list_of_wb = '\n- '.join(self.scanner.to_be_committed)
            warn = f'Warning: one or more reference value workbooks contain uncommitted changes.\n' \
                   f'- Please commit changed workbooks:\n' \
                   f'- {list_of_wb}\n' \
                   f'Then check "Reference Values", run "Schema Generation"\n' \
                   f'- and commit the updated manifests and ReferenceValues/Manifests/README.md.'
            Logger.log_error_or_warning(warn)
        community_ref_path = os.getenv('COMMUNITY_SCHEMA_REPO')
        community_ref_path = os.path.join(community_ref_path, Constants.REFERENCE_VALUES) if community_ref_path \
            else None
        if community_ref_path:  # only if community repo is defined
            community = ReferenceCatalogs(community_ref_path)
            community.scan_and_compare()
        Logger.report(what='Reference Value Manifest Generation')
        RvConstants.SPELL.export()
        RvConstants.prn('Reference Value Manifest Generation Completed')

    @staticmethod
    def __scanner_or_non_git_data(scanner) -> Union[dict[str, Union[dict[str, dict[str, str]]]], Any]:
        if scanner.data:
            return scanner.data
        data = {
            'CoordinateReferenceSystem.1.1.0.xlsx': {
                'Published': {'commit': 'Committed', 'date': '2023-06-15T06:14:30+00:00',
                              'path': 'ReferenceValues/Published/CoordinateReferenceSystem.1.1.0.xlsx',
                              'sha': '13de5568'}},
            'CoordinateTransformation.1.1.0.xlsx': {
                'Published': {'commit': 'Committed', 'date': '2023-06-15T06:14:30+00:00',
                              'path': 'ReferenceValues/Published/CoordinateTransformation.1.1.0.xlsx',
                              'sha': '13de5568'}}}
        return data

    @staticmethod
    def __cli_arguments() -> argparse.Namespace:
        parser = argparse.ArgumentParser(
            description="Given Authoring and Published workbooks, create reference value load manifests.")
        parser.add_argument('-r', type=str,
                            help='The reference value type name to parse the workbook(s) and '
                                 'generate the manifest(s) for (comma-separated filenames without extension); '
                                 'no argument: generate all manifests.',
                            default=None)
        parser.add_argument('-force', help='Force the re-generation of manifests, ignoring dates.',
                            action='store_true', default=False)
        parser.add_argument('-report_community', type=str,
                            help='Analyse the current local manifests for dropped/changed value records '
                                 'against the supplied path to the cloned community repo path.',
                            default=None)
        parser.add_argument('-no_manifests', help='Do not generate manifests, just update the README.md',
                            action='store_true', default=False)
        parser.add_argument('-no_integrity_tests', help='Do not run the referential integrity tests',
                            action='store_true', default=False)
        parser.add_argument('-community_repo_path', type=str, help='Path to community repo clone',
                            default=None)
        return parser.parse_args()

    @staticmethod
    def external_arguments() -> argparse.Namespace:
        controls = {'r': None, 'force': False,
                    'report_community': None, 'no_manifests': False, 'no_integrity_tests': True,
                    'community_repo_path': None}
        return argparse.Namespace(**controls)

    @staticmethod
    def __count_workbooks() -> int:
        search = f'*{Constants.EXCEL_EXTENSION}'
        fs = Utility.find_files([Constants.REFERENCE_VALUES, RvConstants.AUTHORING], Constants.SCHEMA_ROOT, search)
        n = len(fs)
        fs = Utility.find_files([Constants.REFERENCE_VALUES, RvConstants.PUBLISHED], Constants.SCHEMA_ROOT, search)
        n += len(fs)
        fs = Utility.find_files([Constants.REFERENCE_VALUES, RvConstants.RESOURCES], Constants.SCHEMA_ROOT, search)
        n += len(fs)
        n += PPDMLists.number_of_ppdm_lists() + 1
        return n

    @staticmethod
    def __compute_amount_of_work(arguments: argparse.Namespace) -> int:
        n = ManifestGenerator.__count_workbooks()
        total = 2 * n
        if not arguments.no_integrity_tests:
            total += n
        if not arguments.no_manifests:
            total += n
        return total

    def process(self):
        warnings.filterwarnings('ignore', category=UserWarning, module='openpyxl')
        for key, data in self.data.items():
            d, folder = self.__get_folder_and_record(data)
            if not self.__process_this_one(key):
                if d is None or folder is None:
                    continue
                self.__handle_exceptions(key)
                m_file = self.__determine_manifest_path(key)
                d[RvConstants.MANIFEST] = m_file
                continue
            if d and RvConstants.PATH in d:
                path = str(os.path.join(Constants.SCHEMA_ROOT, d[RvConstants.PATH]).replace('/', os.sep))
                if not self.__must_parse(key, d):
                    RvConstants.prn(f'Skipped {key}, - already up to date.')
                    m_path = self.__determine_manifest_path(key)
                    records = ReferenceCatalogs.load_manifest_records(m_path)
                    kind = records[0].get(Constants.SYS_KIND, '') if records else ''
                    self.__handle_item_required(path, self.SKIPPED, kind, False)
                    continue
                RvConstants.prn(f'Reading {os.path.basename(d[RvConstants.PATH])}...')
                reader = WorkbookReader(path,
                                        self.type_catalog.reference_entity_description(
                                            TypeCatalog.file_to_kind(d[RvConstants.PATH])))
                if reader.is_ok():
                    Logger.stage_info_push(f'Parsing {reader.entity}', True)
                    self.entity = reader.entity
                    RvConstants.CURRENT_ENTITY = reader.entity
                    RvConstants.SPELL.context = path.replace('/', os.sep)
                    m_file = self.__determine_manifest_path(os.path.basename(path))
                    self.__create_manifest_records(reader, m_file, d[RvConstants.SHA])
                    print(f'Generated {os.path.basename(m_file)}.')
                    Logger.stage_info_pop()
                elif Constants.OSDU_CRS_CT_CATALOG_XLS.replace(Constants.EXCEL_EXTENSION, '') in path or \
                        'Coordinate' in path:
                    Logger.stage_info_push('Copying CRS Catalog')
                    print('Copying CRS Catalog')
                    self.entity = key.replace(Constants.EXCEL_EXTENSION, '')
                    m_file = self.__set_up_manifest_file_path(data)
                    self.__copy_from_iogp_resources(m_file)
                    print(f'Copied {os.path.basename(m_file)}.')
                    Logger.stage_info_pop()
                else:
                    print('No manifest created - empty workbook.')
        if self.to_process is None or Constants.MERGED_MANIFESTS in self.to_process:
            self.__merge_manifests()

        self.change_report_dict.save()
        self.__order_manifests()

    def __must_parse(self, key: str, d: dict) -> bool:
        path = os.path.join(Constants.SCHEMA_ROOT, d[RvConstants.PATH]).replace('/', os.sep)
        manifest_date = self.__manifest_last_modified(key)
        source_date = self.__source_file_date(d)
        is_ppdm = d.get(RvConstants.PATH, '').startswith(PPDMLists.PPDM_CACHE_PATH_POSIX)  # for now, always parse
        stale = source_date > manifest_date
        issue = path in ItemsRequiringUpdates.get_required_updates(ItemsRequiringUpdates.REFERENCE_VALUE_WORKBOOKS)
        return self.force or stale or issue or is_ppdm

    @staticmethod
    def __source_file_date(source_info: dict) -> datetime.datetime:
        date_string = source_info.get(RvConstants.DATE, '-')
        if source_info.get(RvConstants.SHA, GitScanner.NO_SHA) == GitScanner.NO_SHA:
            return datetime.datetime.now(timezone.utc)  # make it always re-generate
        return datetime.datetime.fromisoformat(source_info[RvConstants.DATE]).astimezone(pytz.utc) \
            if date_string != '-' \
            else datetime.datetime.now(timezone.utc)

    def __manifest_last_modified(self, ref_value_workbook: str) -> datetime.datetime:
        m_file = self.__determine_manifest_path(ref_value_workbook)
        return datetime.datetime.fromtimestamp(os.path.getmtime(m_file), timezone.utc) if \
            os.path.exists(m_file) else \
            datetime.datetime(year=datetime.MINYEAR, month=1, day=1, hour=00, minute=0, second=0, tzinfo=pytz.UTC)

    def __determine_manifest_path(self, ref_value_workbook: str) -> str:
        fn = f"{ref_value_workbook.replace(Constants.EXCEL_EXTENSION, '')}{RvConstants.JSON}"
        full_type = TypeCatalog.kind_for_manifest(fn)
        gov = self.type_catalog.governance_model(full_type)
        if (gov == 'Missing' and full_type == '' and
                fn.replace(Constants.JSON_EXTENSION, Constants.EXCEL_EXTENSION) != Constants.OSDU_CRS_CT_CATALOG_XLS):
            Logger.log_error_or_warning(f'Error: There is no schema defined for manifest {fn}')
        return str(os.path.join(Constants.SCHEMA_ROOT, Constants.REFERENCE_VALUES,
                                *Constants.MANIFESTS_FOLDER, Constants.REFERENCE_DATA_GROUP_TYPE, gov, fn))

    @staticmethod
    def __handle_exceptions(ref_value_workbook: str):
        if ref_value_workbook == RvConstants.UOM_CONFIG:
            UoMConfigurations()

    def __set_up_manifest_file_path(self, d: dict) -> str:
        RvConstants.CURRENT_ENTITY = self.entity
        RvConstants.SPELL.context = self.entity
        for folder in d.values():
            if ctx := folder.get(RvConstants.PATH):
                RvConstants.SPELL.context = os.path.join(Constants.SCHEMA_ROOT, ctx.replace('/', os.sep))
                break
        fn = f'{self.entity}{RvConstants.JSON}'
        versioned_type = self.__kind_fragment_from_file_name(fn)
        full_type = (
            f'{Constants.REFERENCE_DATA_GROUP_TYPE}{Constants.SEPARATOR_UNESCAPED}{versioned_type}'
        )

        gov = self.type_catalog.governance_model(full_type)
        m_file = str(os.path.join(Constants.REFERENCE_VALUES, *Constants.MANIFESTS_FOLDER,
                              Constants.REFERENCE_DATA_GROUP_TYPE, gov, fn))
        d[RvConstants.MANIFEST] = m_file
        return m_file

    def __copy_from_iogp_resources(self, path: str):
        if Constants.OSDU_CRS_CT_CATALOG_XLS.replace(Constants.EXCEL_EXTENSION, '') in path:
            return
        fn = os.path.basename(path)
        src = str(os.path.join(Constants.SCHEMA_ROOT, Constants.REFERENCE_VALUES,
                               RvConstants.RESOURCES, RvConstants.IOGP, *Constants.MANIFESTS_FOLDER,
                               Constants.REFERENCE_DATA_GROUP_TYPE, fn))
        trg = os.path.join(RvConstants.ROOT, path)
        if os.path.exists(src) and os.path.exists(trg):
            self.__copy_and_update_crs_manifests(src, trg)
        else:
            Logger.log_error_or_warning(f'Error: one or both of the files do not exist: \n\t{src}\n\t{trg}')

    def __copy_and_update_crs_manifests(self, src: str, trg: str):
        all_records = []
        src_sha, _ = GitScanner.last_commit(src)
        look_up, previous_records = self.__read_previous_manifest_records(trg)
        src_m = Utility.load_json(src)
        for item in src_m.get(RvConstants.REFERENCE_DATA):
            record = self.__check_record_for_change(look_up, previous_records, item, src, src_sha, False)
            all_records.append(record)
        manifest = {Constants.SYS_KIND: RvConstants.MANIFEST_KIND, RvConstants.REFERENCE_DATA: all_records}
        Utility.save_json(manifest, trg)

    def __process_this_one(self, ref_value_workbook: str) -> bool:
        if self.to_process is None:
            return ref_value_workbook not in RvConstants.EXCEPTION_WORKBOOKS
        if ref_value_workbook not in RvConstants.EXCEPTION_WORKBOOKS:
            t = ref_value_workbook.replace(Constants.EXCEL_EXTENSION, '')
            return t in self.to_process
        return False

    def __create_manifest_records(self, reader: WorkbookReader, file_path: str, sha: str):
        look_up, previous_records = self.__read_previous_manifest_records(file_path)
        previous_count = len(previous_records)
        records = []
        ids = []
        kind = None
        has_errors = False
        for row in reader.table:
            identity, id_error = self.__make_id(reader, row)
            has_errors = has_errors or id_error
            if identity is not None:
                Logger.CONTEXT = identity
                data, add_me = self.__create_data_block(row)
                if add_me:
                    kind = TypeCatalog.kind_for_manifest(reader.entity_major)
                    new_record = self.__create_manifest_record(kind, identity, data, reader.path, sha)
                    self.__populate_meta(row, new_record)
                    new_record = self.__check_record_for_change(look_up, previous_records, new_record, reader.path, sha)
                    self.__report_changes(new_record, data)
                    records.append(new_record)
                    if identity in ids:
                        has_errors = True
                        row_no = row.get(WorkbookReader.WORKBOOK_ROW_NUMBER, 'Unknown row number')
                        Logger.log_error_or_warning(f'Error: duplicate id: {identity} in row {row_no}')
                    else:
                        ids.append(identity)
                    kind = new_record.get(Constants.SYS_KIND)
        records = self.__swap_placeholders(records)
        if len(records) < previous_count:
            wbn = os.path.basename(file_path).replace(RvConstants.JSON, '')
            Logger.log_error_or_warning(
                f'Error (likely): the current workbook {wbn} produced less records ({len(records)}) '
                f'than earlier {previous_count}.'
            )
        wrote = Utility.save_json({Constants.SYS_KIND: RvConstants.MANIFEST_KIND,
                                   RvConstants.REFERENCE_DATA: records},
                                  file_path)
        if wrote or sha == GitScanner.NO_SHA or ManifestGenerator.__has_spelling_issues(reader.path) or has_errors:
            self.__handle_item_required(reader.path, sha, kind, has_errors)
        else:
            ItemsRequiringUpdates.done_with_required_update(ItemsRequiringUpdates.REFERENCE_VALUE_WORKBOOKS,
                                                            reader.path)
        Logger.CONTEXT = ''

    @staticmethod
    def __populate_meta(row: dict, new_record: dict):
        meta_block = []
        if RvConstants.META_KEY in row:
            value = row.get(RvConstants.META_KEY, '[]')
            try:
                meta_block = json.loads(value)
                if not isinstance(meta_block, list):
                    Logger.log_error_or_warning(f'Error: meta[] is expected to be a JSON array:\n"{value}".')
                    meta_block = []
            except json.decoder.JSONDecodeError as e:
                Logger.log_error_or_warning(f'Error: JSON format error in:\n"{value}"\n{str(e)}')
        if meta_block:
            new_record['meta'] = meta_block

    @staticmethod
    def __read_previous_manifest_records(local_repo_file_path: str) -> Tuple[dict, list]:
        community_repo_file_path = ManifestGenerator.__community_repo_file_path(local_repo_file_path)
        file_path = community_repo_file_path if community_repo_file_path else local_repo_file_path
        records = ReferenceCatalogs.load_manifest_records(file_path)
        look_up = {}
        for i, record in enumerate(records):
            record_id = record.get(Constants.SYS_ID)
            if record_id is not None:
                look_up[record_id] = i
        return look_up, records

    @staticmethod
    def __community_repo_file_path(local_repo_file_path: str) -> str:
        parts = [os.path.basename(local_repo_file_path)]
        p = os.path.dirname(local_repo_file_path)
        while 1:
            part = os.path.basename(p)
            parts.insert(0, part)
            if part == Constants.REFERENCE_VALUES:
                break
            p = os.path.dirname(p)
        try_this = str(os.path.join(ManifestGenerator.__COMMUNITY_MIRROR, *parts))
        return try_this if os.path.isfile(try_this) else ''

    @staticmethod
    def __create_data_block(row: dict) -> Tuple[dict, bool]:
        result = {}
        add_me = True
        for key, value in row.items():
            if key not in RvConstants.EXCLUDED_COLUMNS:
                value = ReferenceCatalogs.look_up(key, value)
                if RvConstants.ARRAY in key:
                    elements = ManifestGenerator.__extract_array_elements(value)
                    ManifestGenerator.__add_array_structure(result, key, elements)
                elif key in ManifestGenerator.ALIAS_PRP:
                    aliases = ManifestGenerator.__build_name_alias(key, value, result)
                    result[ManifestGenerator.NAME_ALIAS] = aliases
                else:
                    ManifestGenerator.__add_nested_value(result, key, value)
            elif key == RvConstants.ACTION and value in RvConstants.DO_NOT_ADD:
                add_me = False
            elif key == RvConstants.STATE and value in RvConstants.DO_NOT_ADD:
                add_me = False
        ManifestGenerator.__consolidate(result)
        ManifestGenerator.__check_spelling(result)
        return result, add_me

    @staticmethod
    def __add_nested_value(result: dict, key: str, value):
        r = result
        if '.' in key:
            for ky in key.split('.')[:-1]:
                ky = ky.replace('[]', '')
                if ky not in r:
                    r[ky] = {}
                r = r[ky]
            k = key.split('.')[-1].replace('[]', '')
        else:
            k = key.replace('[]', '', 1)
        if str(value) and str(value) != 'null' and str(
                value) != 'None':  # only add the property if not empty, but accept 0 and 0.0
            if (isinstance(value, str) and
                    (value.startswith(RvConstants.UNPACK_JSON) or value.startswith(Utility.UNPACK_LOOKUP_JSON))):
                actual = ManifestGenerator.__extract_json(value)
            else:
                actual = value
            r[k] = actual

    @staticmethod
    def __extract_json(value):
        if value.startswith(RvConstants.UNPACK_JSON):
            try:
                actual = json.loads(value.replace(RvConstants.UNPACK_JSON, ''))
            except json.JSONDecodeError:
                actual = value
            return actual
        else:
            return Utility.json_unpack_lookup_label(value)

    @staticmethod
    def __add_array_structure(result: dict, key: str, values: list):
        parts = key.split(f'{RvConstants.ARRAY}.')
        part = parts[0]
        if len(parts) > 1:
            part1 = parts[1]
        else:
            result[key.replace(RvConstants.ARRAY, '')] = values  # simple case
            return
        if '.' in part:
            part, result = ManifestGenerator.__create_nested_structure(part, result)
        elif part not in result:
            result[part] = []
        for i, val in enumerate(values):
            if i >= len(result[part]):
                result[part].append({})
            ManifestGenerator.__add_nested_value(result[part][i], part1, val)

    @staticmethod
    def __create_nested_structure(part, result):
        d_parts = part.split('.')
        for d_part in d_parts[:-1]:
            if d_part not in result:
                result[d_part] = {}
            result = result[d_part]
        if d_parts[-1] not in result:
            result[d_parts[-1]] = []
        part = d_parts[-1]
        return part, result

    @staticmethod
    def __build_name_alias(key, value, result):
        aliases = result.get(ManifestGenerator.NAME_ALIAS, [])
        values = ManifestGenerator.__extract_array_elements(value)
        for i, v in enumerate(values):
            val = RvConstants.create_id(v)
            if i + 1 > len(aliases):
                aliases.append({})
            alias = aliases[i]
            if key == 'AliasNameTypeID':
                alias[key] = (f'{RvConstants.SRN_NAMESPACE_PREFIX}:reference-data'
                              f'{Constants.SEPARATOR_UNESCAPED}AliasNameType:{val}:')

            elif key == 'DefinitionOrganisationID':
                alias[key] = (f'{RvConstants.SRN_NAMESPACE_PREFIX}:reference-data'
                              f'{Constants.SEPARATOR_UNESCAPED}StandardsOrganisation:{val}:')
            else:
                alias[key] = v
        return aliases

    @staticmethod
    def __consolidate(data: dict):
        code = data.get(RvConstants.CODE)
        name = data.get(RvConstants.NAME)
        internal_id = data.get(RvConstants.ID)
        if internal_id is not None:
            data[RvConstants.ID] = internal_id
        if code is None and name is not None:
            data[RvConstants.CODE] = name
        if name is None and code is not None:
            data[RvConstants.NAME] = code

    @staticmethod
    def __check_spelling(data: dict):
        errors = set()
        for key, value in data.items():
            if isinstance(value, str) and key != RvConstants.ID:
                errors.update(RvConstants.SPELL.check_text(value))
        if errors:
            record_id = data.get(RvConstants.CODE, 'No record Code found')
            record_id = urllib.parse.unquote(record_id)
            fn = os.path.basename(RvConstants.SPELL.context)
            message = f"Reference Workbook {fn} Spelling [{record_id}]: {', '.join(errors)}"
            Logger.log_spelling(message)
            ItemsRequiringUpdates.add_required_update(ItemsRequiringUpdates.REFERENCE_VALUES_SPELLING,
                                                      RvConstants.SPELL.context)

    @staticmethod
    def __extract_array_elements(value: Union[str, int, float]) -> list:
        if isinstance(value, (int, float)):
            return [value]
        trimmed = value.strip()
        if trimmed.startswith('[') and trimmed.endswith(']') or trimmed.startswith('{') and trimmed.endswith('}'):
            # json array or dictionary
            try:
                return json.loads(value)
            except json.decoder.JSONDecodeError as e:
                Logger.log_error_or_warning(f'Error: JSON format error in:\n"{value}"\n{str(e)}')
                return []
        else:
            result = []
            parts = trimmed.split(RvConstants.ARRAY_LIST_SEPARATOR)
            for part in parts:
                if not_empty := part.strip():
                    result.append(not_empty)
            return result

    @staticmethod
    def __create_manifest_record(kind: str,  identity: str, data: dict, path: str, sha: str) -> dict:
        # date is not used - Storage will record the actual record creation/version dates
        rel_path = pathlib.Path(Utility.get_relative_path(path, Constants.SCHEMA_ROOT)).as_posix()
        data_block = copy.deepcopy(data)
        if RvConstants.CHANGE_LOG in data_block:
            del data_block[RvConstants.CHANGE_LOG]
        data_block[RvConstants.DATA_SOURCE] = f'Workbook {rel_path}; commit SHA {sha}.'
        return {Constants.SYS_ID: identity, Constants.SYS_KIND: kind,
                'acl': RvConstants.ACL, 'legal': RvConstants.LEGAL, Constants.SYS_DATA: data_block}

    @staticmethod
    def __make_id(reader: WorkbookReader, row: dict) -> Tuple[Union[str, None], bool]:
        row_no = row.get(WorkbookReader.WORKBOOK_ROW_NUMBER, 'Unknown row number')
        column = reader.DEFAULT_PRP[reader.ID]
        is_unit = RvConstants.UNIT in reader.entity
        id_candidate = row.get(column, row.get(column.lower()))
        if id_candidate is None or is_unit:  # if is_unit take the code
            id_candidate = row.get(
                reader.DEFAULT_PRP[reader.CODE],
                row.get(reader.DEFAULT_PRP[reader.NAME]),
            )

        if id_candidate is None:
            print(f'Warning: workbook row {row_no} row did not yield an id: {reader.entity}')
            return None, False
        else:
            proposed = id_candidate
            id_candidate = ManifestGenerator.__make_id_make_storage_compliant(id_candidate, is_unit,
                                                                              row.get('AttributionAuthority', ''))
            id_candidate = RvConstants.create_id(id_candidate)
            matches = ManifestGenerator.__ID_CHECK.search(str(id_candidate)) is not None
            if not matches:
                msg = (f'Error: Entity: {reader.entity} invalid id; code: "{proposed}" '
                       f'generated id: "{id_candidate}" in row {row_no}')
                Logger.log_error_or_warning(msg)
                return None, True
        en = ManifestGenerator.__strip_version_from_entity_version(reader.entity)
        return (f'{RvConstants.SRN_NAMESPACE_PREFIX}:{Constants.REFERENCE_DATA_GROUP_TYPE}'
                f'{Constants.SEPARATOR_UNESCAPED}{en}:{id_candidate}'), False

    @staticmethod
    def __strip_version_from_entity_version(entity_version: str) -> str:
        if '.' in entity_version:
            return TypeCatalog.extract_name(entity_version)
        return entity_version

    @staticmethod
    def __make_id_make_storage_compliant(candidate: str, is_unit: bool, attr_auth: str) -> str:
        value = candidate.strip()
        if is_unit and RvConstants.ADD_ENERGISTICS_PREFIX:
            value = f'{attr_auth}:{value}'
        if not RvConstants.KEEP_ORIGINAL_ID:
            value = RvConstants.create_id(value)
        elif RvConstants.FANCY_ID:
            value = re.sub(RvConstants.RX, ' ', value)  # replace fancy symbols with blanks
            value = value.replace('–', '-')  # pretty dash to simple dash
            parts = value.split(' ')
            for i, part in enumerate(parts):
                parts[i] = part.title()
            value = ''.join(parts)
        if value != candidate:
            print(f'Modified "{candidate}" -> "{value}"')
        return value

    @staticmethod
    def __has_spelling_issues(file_path: str) -> bool:
        file_path = file_path.replace('/', os.sep)
        return file_path in ItemsRequiringUpdates.get_required_updates(ItemsRequiringUpdates.REFERENCE_VALUES_SPELLING)

    @staticmethod
    def __handle_item_required(file_path: str, sha: str, kind: Union[str, None], has_errors: bool):
        file_path = file_path.replace('/', os.sep)  # standardise to git path
        bn = os.path.basename(os.path.splitext(file_path)[0])
        if kind is not None:
            entity_major = TypeCatalog.manifest_major_for_kind(kind)
            if entity_major != bn:  # this ignores all special files (Cost units CRS catalog helpers,...)
                return  # example base_name='UnitOfMeasure.1.0.0', bn='UnitOfMeasure.1.0.0.CostUnits' => ignore
        if ManifestGenerator.__has_spelling_issues(file_path) or has_errors:
            #  redo this workbook
            ItemsRequiringUpdates.add_required_update(ItemsRequiringUpdates.REFERENCE_VALUE_WORKBOOKS, file_path)
            return  # get the reference-value list fixed first
        if sha != GitScanner.NO_SHA:
            ItemsRequiringUpdates.done_with_required_update(ItemsRequiringUpdates.REFERENCE_VALUE_WORKBOOKS, file_path)
            return  # assume still done
        fp = f'{Constants.entity_version_from_kind(kind)}{Constants.JSON_EXTENSION}'
        path = str(os.path.join(Constants.SCHEMA_ROOT, *Constants.GENERATED_FOLDER,
                                Constants.REFERENCE_DATA_GROUP_TYPE, os.path.basename(fp)))
        ItemsRequiringUpdates.schema_changed(path)  # same as schema changed: update examples and documentation

    def report(self):
        Logger.stage_info_push('Creating Manifest Report')
        url_lookup = PPDMUtility.get_url_mappings()
        tbl = '|{}|'
        print('Updating the report...')
        lcd = self.last_commit_date.astimezone(pytz.UTC).isoformat()
        r_p = self.__get_relative_path(os.path.abspath(self.ingestion_seq_path))
        lines = ['# List of Reference Value Workbooks and Manifests', '',
                 f'The workbook '
                 f'{Constants.ARROW_LINK.format(Constants.ALL_REFERENCE_VALUES_WB, Constants.ALL_REFERENCE_VALUES_WB)}'
                 f' contains all reference values of all reference value lists and enables filtering and search by '
                 f'name, code or id.', '',
                 'Please use the arrow keys on your keyboard or the scrollbar below the table to scroll horizontally. '
                 'Some columns may not fit on the screen.', '',
                 f'There are some interdependencies between different reference value types, which require a specific '
                 f'manifest processing/loading sequence. This sequence is published in '
                 f'{Constants.ARROW_LINK.format(RvConstants.INGESTION, r_p)}.', ' ',
                 f'**Youngest commit date for all manifests: {lcd} UTC**', ' ']

        header = ['Reference Value Type (Schema Version)', 'Governance Model', 'Source Folder', 'Value Count',
                  'Commit SHA', 'Status', 'Workbook', 'Manifest<br>[Sequence No.]', 'Last Commit Date (UTC)']
        lines.extend((tbl.format('|'.join(header)), tbl.format('|'.join('-----' for _ in range(len(header))))))

        sorted_keys = sorted(self.data.keys())
        for key in sorted_keys:
            if key in RvConstants.EXCLUDED_WORKBOOKS:
                continue
            data = self.data.get(key)
            versioned_type = self.__kind_fragment_from_file_name(key)
            full_type = f'{Constants.REFERENCE_DATA_GROUP_TYPE}{Constants.SEPARATOR_UNESCAPED}{versioned_type}'

            gov_model = self.type_catalog.governance_model(full_type)
            description = self.type_catalog.reference_entity_description(full_type)
            deprecated = description.startswith('DEPRECATED:')
            d, folder = self.__get_folder_and_record(data)
            if d is not None:
                self.__augment_record_data_existing_manifest(d)
                if RvConstants.PATH in d:
                    wb_link = self.__get_workbook_link_and_urls(d, key, url_lookup)
                else:
                    wb_link = 'Workbook path not found'
                if RvConstants.MANIFEST in d:
                    mf_link = self.__get_json_manifests_links(d)
                else:
                    mf_link = 'Empty workbook, no manifest file.'
                n_records = d.get(RvConstants.NO_OF_RECORDS, 'None')
                file_name = d.get('manifest', '-')
                if file_name in self.__last_modified_sha_dict:
                    lup, _ = self.__last_modified_sha_dict[file_name]
                    lup = lup.astimezone(pytz.utc).isoformat()
                else:
                    lup = d.get(RvConstants.DATE, '-')
                last_committed = lup.replace('+00:00', '').replace('-', '&#8209;')
                versioned_type = f'{Constants.STRIKE}{versioned_type}{Constants.STRIKE}' if deprecated \
                    else versioned_type
                gov_model = f'{Constants.STRIKE}{gov_model} (DEPRECATED){Constants.STRIKE}' if deprecated \
                    else gov_model
                folder = f'{Constants.STRIKE}{folder}{Constants.STRIKE}' if deprecated else folder
                sha = d.get(RvConstants.SHA, 'SHA not found')
                sha = f'`{sha}`' if sha else '-'
                parts = [versioned_type, gov_model, folder, n_records, sha,
                         d.get(RvConstants.COMMIT, 'commit status not found'),
                         wb_link, mf_link, f'<tt>{last_committed}</tt>']
                RvConstants.prn(f'Reporting {versioned_type}')
                lines.append(tbl.format('|'.join(parts)))
        path = os.path.join(Constants.SCHEMA_ROOT, Constants.REFERENCE_VALUES,
                            *Constants.MANIFESTS_FOLDER, Constants.README_MD)
        Utility.save_md(lines, path)
        Logger.stage_info_pop()

    def __get_workbook_link_and_urls(self, d: dict, wb_name: str, url_lookup: dict) -> str:
        path = str(os.path.join(Constants.SCHEMA_ROOT, d[RvConstants.PATH]))
        is_cache = (d[RvConstants.PATH]).startswith(PPDMLists.PPDM_CACHE_PATH_POSIX)
        r_p = self.__get_relative_path(path)
        wb_link = [] if is_cache else [Constants.ARROW_LINK.format(wb_name, r_p)]
        key = wb_name.replace(Constants.EXCEL_EXTENSION, '')
        if key in url_lookup:
            for link in url_lookup.get(key, []):
                if 'ppdm.org' in link:  # only these URLs require the note
                    wb_link.append(Constants.ARROW_LINK.format(RvConstants.PPDM_URL_NOTE, link.replace(' ', '%20')))
                else:  # external reference URL
                    wb_link.append(Constants.ARROW_LINK.format(RvConstants.PPDM_URL_EXT, link.replace(' ', '%20')))
        return '<br>&nbsp;&nbsp;&nbsp;&nbsp;'.join(wb_link)

    def __get_json_manifests_links(self, d: dict) -> str:
        r_p = self.__get_relative_path(os.path.abspath(d[RvConstants.MANIFEST]))
        make_link = os.path.isfile(d[RvConstants.MANIFEST])
        k = os.path.basename(d[RvConstants.MANIFEST])
        bn = os.path.splitext(os.path.basename(d[RvConstants.MANIFEST]))[0]
        sn = self.sequence_look_up.get(bn)
        sn = f' [{sn}]' if sn is not None else ''
        mf_link = f'&rarr; [{k}]({r_p}){sn}' if make_link else d[RvConstants.MANIFEST]
        merged = self.dependencies.get_merged_manifest(bn)
        if merged is not None and (found := ReferenceCatalogs.find_files(search_expression=merged + RvConstants.JSON)):
            sn = self.sequence_look_up.get(merged)
            sn = f' [{sn}]' if sn is not None else ''
            r_p = self.__get_relative_path(found[0])
            mmf_link = f'&rarr; [{merged + RvConstants.JSON}]({r_p}){sn}'
            mf_link = f'{mf_link}<br>merged into<br>{mmf_link}'
        return mf_link

    def __augment_record_data_existing_manifest(self, data: dict):
        manifests = self.__find_manifest(data.get(RvConstants.PATH, ''))
        if RvConstants.MANIFEST not in data or not os.path.exists(data[RvConstants.MANIFEST]):
            for candidate in manifests:
                data[RvConstants.MANIFEST] = candidate
                break
        if RvConstants.NO_OF_RECORDS not in data and data.get(RvConstants.MANIFEST) is not None and \
                os.path.isfile(data.get(RvConstants.MANIFEST)):
            manifest = Utility.load_json(data[RvConstants.MANIFEST])
            if manifest is not None:
                data[RvConstants.NO_OF_RECORDS] = str(len(manifest.get(RvConstants.REFERENCE_DATA, [])))
        if len(manifests) > 1:
            Logger.log_error_or_warning(f"Warning: multiple manifests for same type: {', '.join(manifests)}")

    @staticmethod
    def __find_manifest(search: str) -> list:
        found = []
        if Constants.OSDU_CRS_CT_CATALOG_XLS in search:
            return ['See CoordinateReferenceSystem,<br>see CoordinateTransformation']
        path = str(os.path.join(Constants.REFERENCE_VALUES_REPO, *Constants.MANIFESTS_FOLDER))
        search_for = os.path.basename(search)
        search_for = search_for.rsplit(Constants.EXCEL_EXTENSION, 1)[0] + RvConstants.JSON
        for root, dirs, files in os.walk(path):
            for one_file in fnmatch.filter(files, search_for):
                path = os.path.join(root, one_file)
                if RvConstants.RESOURCES not in path:  # There may be interim, similar JSONs in the Resources folder
                    found.append(path)
        return found

    @staticmethod
    def __kind_fragment_from_file_name(file_name: str) -> str:
        if kind := TypeCatalog.file_to_kind(file_name):
            return kind.split(Constants.SEPARATOR_UNESCAPED)[-1]
        return os.path.basename(os.path.splitext(file_name)[0])

    @staticmethod
    def __get_relative_path(path: str, root=None) -> str:
        root = os.path.join(Constants.SCHEMA_ROOT, Constants.REFERENCE_VALUES, *Constants.MANIFESTS_FOLDER) \
            if root is None else root
        base_path = os.path.abspath(root)
        rel_path = os.path.relpath(path, base_path)
        return pathlib.Path(rel_path).as_posix()

    def __get_folder_and_record(self, data) -> Tuple[Union[dict, None], Union[str, None]]:
        exceptional, d, folder = self.__check_exceptional_types(data)
        if exceptional:
            return d, folder
        if RvConstants.PUBLISHED in data:
            d = data[RvConstants.PUBLISHED]
            folder = RvConstants.PUBLISHED
        elif RvConstants.AUTHORING in data:
            d = data[RvConstants.AUTHORING]
            folder = RvConstants.AUTHORING
        if folder.startswith(PPDMLists.PPDM_CACHE_PATH_POSIX):
            folder = '-'
        return d, folder

    def __check_exceptional_types(self, data: dict) -> Tuple[bool, Union[dict, None], Union[str, None]]:
        exceptional = False
        folder = RvConstants.PUBLISHED
        d = data.get(folder)
        if not d:
            folder = RvConstants.AUTHORING
            d = data.get(folder)
            if not d:
                d = data.get(RvConstants.CACHE)
        if not d:
            return self.__desired_osdu_crs_catalog_exception(data)
        if 'Coordinate' in d.get(RvConstants.PATH, ''):
            return self.__coordinate_catalog_exceptions(d, folder)
        folder = d.get(RvConstants.PATH)
        return exceptional, d, folder

    def __desired_osdu_crs_catalog_exception(self, data: dict) -> Tuple[bool, Union[dict, None], Union[str, None]]:
        exceptional = True
        d = None
        folder = None
        for k, v in data.items():
            if Constants.OSDU_CRS_CT_CATALOG_XLS in v.get(RvConstants.PATH, ''):
                d = v
                folder = k
                break
        if d is not None:  # overwrite the date by the CRS_CT.json last change
            seq = Utility.load_json(self.ingestion_seq_path)
            for one_type in seq:
                if one_type.get(Constants.SYS_KIND, '') == RvConstants.CRS_CT:
                    if lcd := one_type.get('LastCommitDate'):
                        d['date'] = datetime.datetime.fromisoformat(lcd).astimezone(pytz.utc).isoformat()
        return exceptional, d, folder

    def __coordinate_catalog_exceptions(self, d: dict, folder: str) -> Tuple[bool, Union[dict, None], Union[str, None]]:
        path = d.get(RvConstants.PATH, '')
        exceptional = True
        for k, v in self.data.get(Constants.OSDU_CRS_CT_CATALOG_XLS, {}).items():
            d = copy.deepcopy(v)
            folder = k
            if manifests := self.__find_manifest(path):
                d[RvConstants.MANIFEST] = manifests[0]
            break
        return exceptional, d, folder

    @staticmethod
    def __swap_placeholders(records: list) -> list:
        serialized = json.dumps(records, indent=0)
        for idx, tag in enumerate(RvConstants.TAGS_TO_SWAP):
            swap = RvConstants.VALUES_FOR_TAGS[idx]
            if tag != swap:
                serialized = serialized.replace(tag, swap)
        return json.loads(serialized)

    def __check_record_for_change(self, look_up: dict, previous_records: list, new_record: dict, path: str,
                                  sha: str, always_set_source=False) -> dict:
        result = new_record
        rid = new_record.get('id')
        if rid in look_up:
            record = previous_records[look_up[rid]]
            if ManifestGenerator.__compare_records(new_record, record):
                result = record
                always_set_source = False
        self.__patch_commit_date(result, path, sha, always_set_source)
        return result

    @staticmethod
    def compare_records(new_record: dict, old_record: dict) -> bool:
        return ManifestGenerator.__compare_records(new_record, old_record)

    def __patch_commit_date(self, record: dict, current_path: str, workbook_sha: str, always_set_source: bool):
        src = record.get(Constants.SYS_DATA, {}).get(RvConstants.DATA_SOURCE, f'{GitScanner.NO_SHA}.')
        if src.startswith(GitScanner.NO_SHA):
            always_set_source = True
        committed_path = src.split(';')[0].split(' ')[-1]
        cdt = None
        old_rel_path, new_rel_path = self.__get_relative_paths(current_path)
        if new_rel_path.startswith(PPDMLists.PPDM_CACHE_PATH_POSIX):  # special handling for PPDM cached workbooks
            record[Constants.SYS_DATA][RvConstants.DATA_SOURCE] = RvConstants.DATA_SOURCE_FMT.format(
                'curated by PPDM', '- No SHA (Workbook not committed)')
            xlsx_name = os.path.basename(new_rel_path)
            record[Constants.SYS_DATA][RvConstants.COMMIT_DATE] = PPDMLists.get_last_update_date(xlsx_name)
        elif not src[:-1].endswith(GitScanner.NO_SHA) or always_set_source:
            if self.__moving_authoring_to_published(committed_path, old_rel_path, new_rel_path):
                sha = workbook_sha  # take workbook sha, update RvConstants.DATA_SOURCE
                record[Constants.SYS_DATA][RvConstants.DATA_SOURCE] = (
                    RvConstants.DATA_SOURCE_FMT.format(old_rel_path, workbook_sha))
            elif always_set_source:
                record[Constants.SYS_DATA][RvConstants.DATA_SOURCE] = (
                    RvConstants.DATA_SOURCE_FMT.format(old_rel_path, workbook_sha))
                sha = workbook_sha
            else:
                sha = src[:-1].split(' ')[-1]
            cdt = self.scanner.commit_lut.get(sha)
            if not cdt and self.scanner.ok:
                with contextlib.suppress(gitdb.exc.BadName):
                    if commit := self.scanner.repo.commit(sha):
                        cdt = commit.committed_datetime.astimezone(pytz.UTC)
        if cdt is not None:
            record[Constants.SYS_DATA][RvConstants.COMMIT_DATE] = cdt.isoformat()

    @staticmethod
    def __get_relative_paths(current_path: str) -> Tuple[str, str]:
        new_reference_values_path = os.path.join(Constants.SCHEMA_ROOT)
        old_reference_values_path = os.path.join(Constants.SCHEMA_ROOT, Constants.REFERENCE_VALUES)
        new_rel_path = Utility.get_relative_path(current_path, new_reference_values_path)
        old_rel_path = Utility.get_relative_path(current_path, old_reference_values_path)
        new_rel_path = pathlib.Path(new_rel_path).as_posix()
        old_rel_path = pathlib.Path(old_rel_path).as_posix()
        return old_rel_path, new_rel_path

    @staticmethod
    def __compare_records(new_record, old_record):
        if isinstance(new_record, dict) and isinstance(old_record, dict):
            if not ManifestGenerator.__compare_significant_properties(new_record, old_record):
                return False
            for key, value in new_record.items():
                if key == RvConstants.DATA_SOURCE:
                    o_value = old_record.get(key, '')
                    if o_value[:-1].endswith(GitScanner.NO_SHA):
                        return False  # This needs updating due to earlier uncommitted changes
                    continue
                elif key == RvConstants.COMMIT_DATE:  # skip in comparison, not significant
                    continue
                if not ManifestGenerator.__compare_records(value, old_record.get(key)):
                    return False
            return True
        elif isinstance(new_record, list) and isinstance(old_record, list):
            if len(new_record) != len(old_record):
                return False
            else:
                return all(
                    ManifestGenerator.__compare_records(
                        new_record[i], old_record[i]
                    )
                    for i in range(len(new_record))
                )

        elif isinstance(new_record, str) and isinstance(old_record, str):
            return new_record == old_record
        elif isinstance(new_record, int) and isinstance(old_record, int):
            return new_record == old_record
        elif isinstance(new_record, float) and isinstance(old_record, float):
            return new_record == old_record
        else:
            return False

    @staticmethod
    def __compare_significant_properties(new_record: dict, old_record: dict) -> bool:
        new_keys = list(new_record.keys())
        old_keys = list(old_record.keys())
        if RvConstants.COMMIT_DATE in new_keys:
            new_keys.remove(RvConstants.COMMIT_DATE)
        if RvConstants.DATA_SOURCE in new_keys:
            new_keys.remove(RvConstants.DATA_SOURCE)
        if RvConstants.COMMIT_DATE in old_keys:
            old_keys.remove(RvConstants.COMMIT_DATE)
        if RvConstants.DATA_SOURCE in old_keys:
            old_keys.remove(RvConstants.DATA_SOURCE)
        return len(new_keys) == len(old_keys)

    def __create_ingestion_sequence(self) -> dict:
        result = []
        look_up = {}
        lcd = RvConstants.OSDU_R3_DATE
        i = 0
        for key in self.dependencies.ingestion_sequence():
            for fn in self.scanner.json_manifests.manifests_per_kind(key):
                if kind := TypeCatalog.file_to_kind(fn):
                    kind = kind.replace(Constants.OSDU_WKS, '')
                else:
                    kind = 'Multiple kinds merged in this file'
                full_path = os.path.join(Constants.SCHEMA_ROOT, fn)
                if full_path in self.__last_modified_sha_dict:
                    last_commit_date, _ = self.__last_modified_sha_dict[full_path]
                else:
                    last_commit_date = self.__get_last_commit_from_manifest(fn)
                lcd = max(last_commit_date, lcd)
                ky = TypeCatalog.manifest_key(fn)
                result.append({Constants.SYS_KIND: kind, 'Key': ky, 'FileName': fn,
                               'LastCommitDate': last_commit_date.isoformat()})
                key_fn = os.path.basename(os.path.splitext(fn)[0])
                look_up[key_fn] = i
                i += 1
        Utility.save_json(result, self.ingestion_seq_path)
        self.last_commit_date = lcd
        print(f'Youngest commit date of all manifests: {lcd.isoformat()}')
        return look_up

    @staticmethod
    def __get_last_commit_from_manifest(path: str) -> datetime:
        full_path = os.path.join(Constants.SCHEMA_ROOT, path)
        last_commit = RvConstants.OSDU_R3_DATE
        if os.path.isfile(full_path):
            records = Utility.load_json(full_path).get(RvConstants.REFERENCE_DATA, [])
            for record in records:
                if cdt_string := record.get(Constants.SYS_DATA, {}).get(RvConstants.COMMIT_DATE):
                    cdt = datetime.datetime.fromisoformat(cdt_string)
                    if cdt > last_commit:
                        last_commit = cdt
        return last_commit

    def __merge_manifests(self):
        look_ups = [self.scanner.json_manifests.fixed,
                    self.scanner.json_manifests.open,
                    self.scanner.json_manifests.local]
        Logger.stage_info_push('Merging interdependent Manifests')
        for manifest, to_merge in self.dependencies.merged_manifests.items():
            counts = [0, 0, 0]
            for one in to_merge:
                for i, look_up in enumerate(look_ups):
                    if look_up.get(one) is not None:
                        counts[i] += 1
            gov = self.__determine_merged_governance(counts)
            m_file = os.path.join(Constants.SCHEMA_ROOT, Constants.REFERENCE_VALUES,
                                  *Constants.MANIFESTS_FOLDER, Constants.REFERENCE_DATA_GROUP_TYPE, gov,
                                  manifest + RvConstants.JSON)
            records = []
            for one in to_merge:
                for look_up in look_ups:
                    m_path = look_up.get(one)
                    if m_path is not None:
                        to_merge_manifest = Utility.load_json(str(os.path.join(Constants.SCHEMA_ROOT, m_path)))
                        records.extend(to_merge_manifest.get(RvConstants.REFERENCE_DATA, []))
                        break
            Utility.save_json({Constants.SYS_KIND: RvConstants.MANIFEST_KIND, RvConstants.REFERENCE_DATA: records},
                              m_file)
        Logger.stage_info_pop()

    @staticmethod
    def __determine_merged_governance(counts: list) -> str:
        last_count = 0
        last_gov = ''
        for i, count in enumerate(counts):
            if count > 0 and count > last_count:
                last_count += 1
                last_gov = RvConstants.GOV_CODES[i]
        return last_gov

    def __order_manifests(self):
        Logger.stage_info_push('Ordering Manifests')
        order = OrderManifestForReferentialIntegrity(self.dependencies, self.scanner.json_manifests)
        for manifest in self.dependencies.manifests_to_be_ordered():
            file_name = self.__find_merged_manifest_path(manifest)
            if file_name is not None:
                order.order_manifest(manifest)
                print(f'ordering {file_name}')
        Logger.stage_info_pop()

    def __find_merged_manifest_path(self, manifest: str) -> str:
        file_name = self.scanner.json_manifests.preferred.get(manifest)
        if not file_name:  # the merged manifest file did not exist when we scanned the repository first
            contributor = self.scanner.json_manifests.preferred.get(self.dependencies.merged_manifests.get(manifest)[0])
            file_name = os.path.join(os.path.dirname(contributor), f'{manifest}{Constants.JSON_EXTENSION}')
            file_name = pathlib.Path(file_name).as_posix()  # stay git style
            self.scanner.json_manifests.preferred[manifest] = file_name  # add the manifest to the preferred list
        return file_name

    def __report_changes(self, record: dict, data: dict):
        change = data.get(RvConstants.CHANGE_LOG)
        kind = record.get(Constants.SYS_KIND)
        rid = record.get(Constants.SYS_ID)
        if change and kind and rid:
            self.change_report_dict.add_one_change_log_record(kind, rid, change)

    @staticmethod
    def __moving_authoring_to_published(committed_path: str,
                                        old_rel_path: str,
                                        new_rel_path: str) -> bool:
        new_rel_path_f = ManifestGenerator.__get_workbook_folder(new_rel_path)
        if new_rel_path_f and new_rel_path_f == RvConstants.IOGP:
            return False  # IOGP resources are exceptions
        old_rel_path_f = ManifestGenerator.__get_workbook_folder(old_rel_path)
        committed_path_f = ManifestGenerator.__get_workbook_folder(committed_path)
        if not committed_path_f or not old_rel_path_f or not new_rel_path_f:
            return True  # update
        return (committed_path_f != old_rel_path_f or committed_path_f != new_rel_path_f) and \
            committed_path_f == RvConstants.AUTHORING

    @staticmethod
    def __get_workbook_folder(repo_path: str) -> Union[str, None]:
        path = os.path.split(repo_path)[0]
        while path:
            parts = os.path.split(path)
            if parts[-1] in [RvConstants.AUTHORING, RvConstants.PUBLISHED, RvConstants.IOGP]:
                return parts[-1]
            path = parts[0]
        return None


class GitScanner(object):
    UNCOMMITTED_CHANGES = 'Uncommitted changes'
    NO_SHA = 'No SHA yet'

    def __init__(self, ppdm_lists: PPDMLists):
        self.untracked_or_uncommitted = False
        self.commit_lut = {}
        self.to_be_committed = []
        self.data = {}
        self.repo = None
        self.ok = False
        with contextlib.suppress(git.exc.InvalidGitRepositoryError):
            self.repo = Repo(Constants.SCHEMA_ROOT)
            self.ok = self.repo is not None
        if not self.ok:
            self.json_manifests = JsonManifests(self.repo)
            return
        ppdm_workbooks = ppdm_lists.ppdm_workbooks()
        self.commit_lut, self.last_modified = self.make_sha_look_up()
        Logger.stage_info_push('Scanning commit state')
        self.last_commit_sha = self.repo.git.rev_parse(self.repo.head.object.hexsha, short=8)
        self.active_branch = self.repo.active_branch
        self.uncommitted = [item.a_path for item in self.repo.index.diff(None)]
        for (_path, _stage), entry in self.repo.index.entries.items():
            folder, workbook = self.__get_folder_and_workbook(_path)
            if folder and workbook:
                Logger.stage_info_push(workbook)
                if workbook in ppdm_workbooks:
                    Logger.log_error_or_warning(f'Info: Deleting workbook {workbook} as it is under PPDM governance.')
                    self.repo.index.remove([_path], working_tree=True)
                elif workbook not in RvConstants.EXCLUDED_WORKBOOKS:
                    data = self.data.get(workbook, {})
                    data[folder] = {}
                    status = self.UNCOMMITTED_CHANGES if _path in self.uncommitted else 'Committed'
                    data[folder][RvConstants.COMMIT] = status
                    with contextlib.suppress(git.exc.GitCommandError):
                        log = self.repo.git.log(_path)
                    if len(log) > 0:
                        commit_id = log.splitlines()[0].split(' ')[-1]
                        commit = self.repo.commit(commit_id)
                        cdt = commit.committed_datetime.astimezone(pytz.UTC)
                        data[folder][RvConstants.DATE] = cdt.isoformat()
                        if status == self.UNCOMMITTED_CHANGES:
                            sha = self.NO_SHA
                            self.untracked_or_uncommitted = True
                            self.to_be_committed.append(os.path.join(folder, workbook))
                            ItemsRequiringUpdates.add_required_update(ItemsRequiringUpdates.REFERENCE_VALUE_WORKBOOKS,
                                                                      str(os.path.join(Constants.SCHEMA_ROOT, _path)))
                        else:
                            sha = self.repo.git.rev_parse(commit_id, short=8)
                            if sha not in self.commit_lut:
                                self.commit_lut[sha] = cdt
                        data[folder][RvConstants.SHA] = sha
                    else:  # new or renamed
                        data[folder][RvConstants.DATE] = '-'
                        data[folder][RvConstants.SHA] = self.NO_SHA
                        self.untracked_or_uncommitted = True
                        self.to_be_committed.append(os.path.join(folder, workbook))
                        ItemsRequiringUpdates.add_required_update(ItemsRequiringUpdates.REFERENCE_VALUE_WORKBOOKS,
                                                                  str(os.path.join(Constants.SCHEMA_ROOT, _path)))
                    data[folder][RvConstants.PATH] = _path
                    self.data[workbook] = data
                elif workbook == RvConstants.UOM_CONFIG:
                    l_cdt = UoMConfigurations.get_commit_date()
                    l_sha = next((sha for sha, cdt in self.commit_lut.items() if cdt == l_cdt), '-')
                    data = self.data.get(workbook, {})
                    data[folder] = {}
                    data[folder][RvConstants.DATE] = l_cdt.astimezone(pytz.UTC).isoformat()
                    data[folder][RvConstants.SHA] = l_sha
                    data[folder][RvConstants.COMMIT] = 'Multiple input workbooks'
                    data[folder][RvConstants.PATH] = _path
                    self.data[workbook] = data
                elif workbook in RvConstants.EXCEPTION_WORKBOOKS:
                    data = self.data.get(workbook, {})
                    data[folder] = {
                        RvConstants.DATE: '-',
                        RvConstants.SHA: 'No content in workbook',
                        RvConstants.COMMIT: 'Content only in manifest',
                    }
                    data[folder][RvConstants.PATH] = _path
                    self.data[workbook] = data
                RvConstants.prn(f'Repo commit state: {workbook}')
                Logger.stage_info_pop()
        self.__add_ppdm_list_cache(ppdm_lists)
        self.json_manifests = JsonManifests(self.repo)
        print('Finished scanning the repository.')
        Logger.stage_info_pop()

    def __add_ppdm_list_cache(self, ppdm_lists: PPDMLists):
        for ppdm_list in ppdm_lists.list_infos():
            if path := ppdm_list.path:
                folder = os.path.basename(os.path.dirname(path))
                data = self.data.get(ppdm_list.workbook, {})
                data[folder] = {}
                data[folder][RvConstants.COMMIT] = 'Committed'
                data[folder][RvConstants.DATE] = ppdm_list.last_update
                data[folder][RvConstants.SHA] = ''
                rel_path = Utility.get_relative_path(ppdm_list.path, Constants.SCHEMA_ROOT)
                data[folder][RvConstants.PATH] = pathlib.Path(rel_path).as_posix()
                self.data[ppdm_list.workbook] = data
            else:
                Logger.log_error_or_warning(f'Error, PPDM list not found in OSDU: {ppdm_list.ppdm_url}')

    @staticmethod
    def make_sha_look_up() -> Tuple[dict, dict]:
        Logger.stage_info_push('Scanning manifests for SHA')
        commit_dict = {}
        last_modified = {}
        for file in ReferenceCatalogs.find_files([Constants.SCHEMA_ROOT, Constants.REFERENCE_VALUES,
                                                  *Constants.MANIFESTS_FOLDER, Constants.REFERENCE_DATA_GROUP_TYPE]):
            if records := ReferenceCatalogs.load_manifest_records(file):
                for record in records:
                    src = record.get(Constants.SYS_DATA, {}).get(RvConstants.DATA_SOURCE)
                    lud = record.get(Constants.SYS_DATA, {}).get(RvConstants.COMMIT_DATE)
                    if src and lud:
                        match = ReferenceCatalogs.SOURCE_RE.findall(src)
                        if not match:
                            continue  # give up
                        _, sha = match[0]
                        sha = sha.strip()
                        dt = datetime.datetime.fromisoformat(lud)
                        if sha not in commit_dict:
                            commit_dict[sha] = dt
                        elif str(dt) != str(commit_dict[sha]):
                            commit_dict[sha] = min(dt, commit_dict[sha])
                        last_update, dummy = last_modified.get(file, (RvConstants.OSDU_R3_DATE, GitScanner.NO_SHA))
                        if dt > last_update:
                            last_modified[file] = (dt, sha)
        Logger.stage_info_pop()
        return commit_dict, last_modified

    @staticmethod
    def __get_folder_and_workbook(rel_path):
        folder = None
        workbook = None
        if rel_path.endswith(Constants.EXCEL_EXTENSION) and rel_path.startswith(Constants.REFERENCE_VALUES):
            folder = os.path.basename(os.path.dirname(rel_path))
            workbook = os.path.basename(rel_path)
        return folder, workbook

    @staticmethod
    def last_commit(path: str) -> Tuple[Union[str, None], Union[datetime.datetime, None]]:
        with contextlib.suppress(ValueError, git.exc.InvalidGitRepositoryError):
            repo = Repo(Constants.SCHEMA_ROOT)
            commits = repo.iter_commits(paths=path)
            for commit in commits:
                return repo.git.rev_parse(commit, short=8), commit.committed_datetime
        if 'Coordinates' in path and os.path.isfile(path):
            return 'No GitLab remote', datetime.datetime.fromtimestamp(os.path.getmtime(path), timezone.utc)
        return None, None


if __name__ == '__main__':
    ManifestGenerator()
