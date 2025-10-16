import os
import json
import urllib
import datetime
import openpyxl
import contextlib
import warnings

from Scripts.Logger import Logger
from Scripts.Utility import Utility
from Scripts.Constants import Constants
from Scripts.TypeCatalog import TypeCatalog
from Scripts.ItemsRequiringUpdates import ItemsRequiringUpdates


class PPDMUtility(object):
    RESOURCES = 'Resources'
    PPDM_URL_MAPPINGS_PATH = 'PPDM-URL-Mappings.json'
    TYPE_MAPPINGS_PATH = 'TypeMappings.json'
    __PPDM_URL_NOTE = 'PPDM Association URL<br>_(Requires a PPDM member or guest account)_'
    __PPDM_URL_EXT = 'External Reference'
    __MAPPING_CACHE = {}

    def __init__(self):
        pass  # all static

    @staticmethod
    def add_url_mapping(mapping: dict):
        path = str(os.path.join(Constants.SCHEMA_ROOT, Constants.REFERENCE_VALUES,
                                PPDMUtility.RESOURCES, PPDMUtility.PPDM_URL_MAPPINGS_PATH))
        mappings = Utility.load_json(path) if os.path.exists(path) else {}
        for key, value in mapping.items():
            mappings[key] = value
        Utility.save_json(mappings, path, sort_keys=True)
        PPDMUtility.__MAPPING_CACHE = mappings

    @staticmethod
    def add_type_mapping(mapping: dict):
        path = str(os.path.join(Constants.SCHEMA_ROOT, Constants.REFERENCE_VALUES,
                                PPDMUtility.RESOURCES, PPDMUtility.TYPE_MAPPINGS_PATH))
        mappings = Utility.load_json(path) if os.path.exists(path) else {}
        for key in mapping:
            if key != 'No PPDM Table':
                PPDMUtility.__merge_one_mapping_into_mappings(mapping, mappings)
        Utility.save_json(mappings, path, sort_keys=True)
        PPDMUtility.__MAPPING_CACHE = mappings

    @staticmethod
    def get_url_mappings() -> dict:
        if not PPDMUtility.__MAPPING_CACHE:
            path = str(os.path.join(Constants.SCHEMA_ROOT, Constants.REFERENCE_VALUES,
                                    PPDMUtility.RESOURCES, PPDMUtility.PPDM_URL_MAPPINGS_PATH))
            PPDMUtility.__MAPPING_CACHE = Utility.load_json(path) if os.path.exists(path) else {}
        return PPDMUtility.__MAPPING_CACHE

    @staticmethod
    def base_type(path: str) -> str:
        if name := TypeCatalog.extract_name(path):
            return name
        return os.path.splitext(os.path.basename(path))[0]

    @staticmethod
    def __merge_one_mapping_into_mappings(one_mapping: dict, mappings: dict):
        for in_key, mapping in one_mapping.items():
            keys = in_key.split(',')
            for key in keys:
                key = key.strip()
                existing = mappings.get(key, {})
                if existing:
                    for k, v in mapping.items():
                        if ev := existing.get(k):
                            parts = ev.split('|')
                            if v not in parts:
                                parts.append(v)
                        else:
                            parts = [v]
                        existing[k] = '|'.join(sorted(parts, key=str.casefold))
                else:
                    existing = mapping
                mappings[key] = existing

    @staticmethod
    def url_links_by_wb_name(wb_name: str) -> list[str]:
        result = []
        key = wb_name.replace(Constants.EXCEL_EXTENSION, '') if wb_name.endswith(Constants.EXCEL_EXTENSION) else wb_name
        if key in PPDMUtility.__MAPPING_CACHE:
            for link in PPDMUtility.__MAPPING_CACHE.get(key, []):
                if 'ppdm.org' in link:  # only these URLs require the note
                    result.append(Constants.ARROW_LINK.format(PPDMUtility.__PPDM_URL_NOTE, link.replace(' ', '%20')))
                else:  # external reference URL
                    result.append(Constants.ARROW_LINK.format(PPDMUtility.__PPDM_URL_EXT, link.replace(' ', '%20')))
        return result


class PPDMWorkbook(object):
    SUPERSEDED_BY = 'SUPERSEDED BY'
    HDR = ['NAME1', 'NAME2', 'NAME3', 'ALIAS', 'NAME4', 'PARENT REFERENCE LIST VALUE', 'HIERARCHY_PARENT', 'REMARK',
           'SOURCE', 'RESOURCE', 'UPDATED ON\n(YYYYMMDD)', 'UPDATE TYPE', 'VALUE_STATUS', 'DEFINITION', 'COMMENT',
           'SORT', SUPERSEDED_BY]
    METADATA = 'Metadata'
    DATA_SHEET_1 = 'List values'
    DATA_SHEET_2 = 'All Values'
    PPDM_NAME = 'List Name'
    ALTERNATE_NAME = 'Alias/Alternate Name'
    TYPE_DESCRIPTION = ['Description', 'Definition']
    OSDU_TYPE_NAME = 'OSDU Name'
    OSDU_RESOURCE_NAME = 'OSDU Resource'
    OSDU_OBJECT_NAME = 'OSDU Object'
    PPDM_TBL_NAME = 'PPDM Table Name'
    LIST_AUTHORITY_INFO = 'List Authority'
    PARENT_PROPERTY_KEY = 'OSDU Parent Property Name'
    META_KEYS = [*TYPE_DESCRIPTION, OSDU_TYPE_NAME, LIST_AUTHORITY_INFO, PARENT_PROPERTY_KEY, PPDM_NAME, PPDM_TBL_NAME,
                 ALTERNATE_NAME, OSDU_RESOURCE_NAME, OSDU_OBJECT_NAME]
    PPDM_CONTEXT = {PPDM_NAME: 'PPDM ' + PPDM_NAME, PPDM_TBL_NAME: PPDM_TBL_NAME,
                    ALTERNATE_NAME: 'PPDM ' + ALTERNATE_NAME}
    ADMIN_ONLY = 'ADMIN ONLY'
    VST_REJECTED = 'Rejected'
    VST_DEPRECATED = 'Deprecated'
    VST_DUPLICATE = 'Duplicate/Alias'
    ALIAS_SPLIT_DEFAULT = '|'
    ALIAS_WITH_COMMAS = ['BitType']
    NAME1 = HDR[0]
    NAME2 = HDR[1]
    NAME3 = HDR[2]
    ALIAS = HDR[3]
    NAME4 = HDR[4]
    PARENT = HDR[6]
    DESCRIPTION = 'Description'
    SOURCE = HDR[8]
    RESOURCE = HDR[9]
    LAST_UPDATED = HDR[10]
    UPDATED_NOTE = HDR[11]
    VALUE_STATUS = HDR[12]
    DEFINITION = HDR[13]
    COMMENT = HDR[14]
    #
    ALIAS_NAME = 'AliasName'
    OSDU = 'OSDU'
    CODE = 'Code'
    NAME = 'Name'
    CHANGE_LOG = 'ChangeLog'
    SYS_LAST_UPDATED = 'LastUpdated'
    SYS_UPDATE_MESSAGE = 'UpdateMessage'
    SYS_SUPERSEDED_BY = 'SupersededBy'
    SYS_MIGRATE_TO = 'MigrateToKind'

    def __init__(self, wb: openpyxl.workbook.Workbook, osdu_entity_file_name: str, osdu_entity_description: str):
        self.ppdm_data_sheet_name = ''
        self.wb = wb
        self.ok = self.is_ppdm()
        self.osdu_entity_file_name = osdu_entity_file_name
        key = f'{osdu_entity_file_name}{Constants.EXCEL_EXTENSION}'
        osdu_entity_type_name = TypeCatalog.extract_name(key)
        self.alias_split = ',' if osdu_entity_type_name in self.ALIAS_WITH_COMMAS else self.ALIAS_SPLIT_DEFAULT
        self.osdu_entity_type_name = osdu_entity_type_name
        self.entity_type_name = ''
        self.entity_description = ''
        self.parent_property = ''
        self.parent_property_set = False
        self.list_authority = ''
        self.look_up = {}
        if self.ok:
            self.first_data_row = self.__first_data_row() + 1
            if osdu_entity_type_name != self.entity_type_name:
                Logger.log_error_or_warning(
                    f'Warning: Mismatch in entity names OSDU: {osdu_entity_type_name}, PPDM: {self.entity_type_name}'
                )

            if osdu_entity_description != self.entity_description:
                Logger.log_error_or_warning(
                    f'Warning: Mismatch in entity descriptions for {osdu_entity_type_name}:'
                    f'\n  OSDU: {osdu_entity_description}\n  PPDM: {self.entity_description}'
                )

    def is_ppdm(self) -> bool:
        ppdm = self.METADATA in self.wb.sheetnames
        ppdm = ppdm and (self.DATA_SHEET_1 in self.wb.sheetnames or self.DATA_SHEET_2 in self.wb.sheetnames)
        if ppdm:
            self.ppdm_data_sheet_name = self.DATA_SHEET_1 if self.DATA_SHEET_1 in self.wb.sheetnames \
                else self.DATA_SHEET_2
        return ppdm

    def __first_data_row(self) -> int:
        self.__read_metadata_sheet()
        for i, row in enumerate(self.wb[self.ppdm_data_sheet_name]):
            is_header = True
            for cell in row:
                if isinstance(cell.value, str):
                    value = cell.value.strip().replace('_x000D_', '\n')  # sometimes line breaks come like this
                    if value.startswith(self.LAST_UPDATED[:9]):
                        value = value.replace('-', '')  # this must match self.LAST_UPDATED
                    elif value == 'SUPERCEDED BY':  # a persistent misspelling
                        value = 'SUPERSEDED BY'
                    is_header = self.__is_header_row(is_header, value)  # is_header and value in self.HDR
                    if is_header:
                        self.look_up[value] = cell.column
                        self.look_up[cell.column] = value
            if is_header and self.look_up:
                return i
        return -1

    def __is_header_row(self, is_header:bool, value: str) -> bool:
        if not is_header:
            return False
        for hdr in self.HDR:
            if value.startswith(hdr):
                return True
        return False

    def __read_metadata_sheet(self):
        mapping = {}
        urls = []
        for row in self.wb[self.METADATA]:
            key = None
            for cell in row:
                if isinstance(cell.value, str):
                    value = cell.value.strip()
                    if value == self.ADMIN_ONLY:
                        break
                    if value.startswith('https://'):
                        candidates = value.split('\n')
                        for candidate in candidates:
                            if candidate not in urls:
                                urls.append(candidate)
                    if value in self.META_KEYS:
                        key = value
                    elif key is not None and value != '':
                        if key in self.TYPE_DESCRIPTION:
                            self.entity_description = value
                        elif key == self.LIST_AUTHORITY_INFO:
                            self.list_authority = value
                        elif key in [self.OSDU_TYPE_NAME, self.OSDU_RESOURCE_NAME, self.OSDU_OBJECT_NAME]:
                            self.entity_type_name = value
                        elif key == self.PARENT_PROPERTY_KEY:
                            self.parent_property = value
                            self.parent_property_set = True
                        elif key in [self.PPDM_NAME, self.PPDM_TBL_NAME, self.ALTERNATE_NAME]:
                            mapping[value] = {PPDMWorkbook.ALIAS_NAME: self.PPDM_CONTEXT[key],
                                              PPDMWorkbook.OSDU: self.osdu_entity_type_name}
                        break
        self.parent_property = (
            f'{self.entity_type_name}ID'
            if self.parent_property == ''
            else self.parent_property
        )

        PPDMUtility.add_type_mapping(mapping)
        if urls:
            PPDMUtility.add_url_mapping({self.osdu_entity_file_name: urls})

    def parse_workbook(self) -> list:
        if not self.is_ppdm():
            return []
        table = []
        for i, row in enumerate(self.wb[self.ppdm_data_sheet_name]):
            if i >= self.first_data_row:
                self.__add_record(row, table)
        self.__post_process_table(table)
        return table

    @staticmethod
    def __post_process_table(table: list):
        for record in table:
            dsc = record.get(PPDMWorkbook.DESCRIPTION, '')
            if superseded := record.get(PPDMWorkbook.CHANGE_LOG, {}).get(PPDMWorkbook.SYS_SUPERSEDED_BY):
                if ':' in superseded:
                    name = superseded.split(':', maxsplit=1)[-1]
                    record[PPDMWorkbook.DESCRIPTION] = f'DEPRECATED: Please use Code="{superseded}" with ' \
                                                       f'Name="{name}" instead. {dsc}'
                else:
                    for replacement in table:
                        if superseded in [replacement.get(PPDMWorkbook.NAME), replacement.get(PPDMWorkbook.CODE)]:
                            code = replacement.get(PPDMWorkbook.CODE)
                            name = replacement.get(PPDMWorkbook.NAME, superseded)
                            record[PPDMWorkbook.DESCRIPTION] = f'DEPRECATED: Please use Code="{code}" with ' \
                                                               f'Name="{name}" instead. {dsc}'
                            break  # stop here, assuming that the non-deprecated values are at the top of the table

    def __add_record(self, row: tuple, table: list):
        record = {}
        hierarchy_parent = None
        name1 = None
        for cell in row:
            if cell.value is None:
                continue
            value = cell.value.strip() if isinstance(cell.value, str) else cell.value
            header_label = self.__safe_header_look_up(cell.column)
            if header_label == self.NAME1:
                record[WorkbookReader.DEFAULT_PRP[WorkbookReader.NAME]] = value
                name1 = value
            elif header_label == self.NAME2:
                self.__add_alias_name(record.get(WorkbookReader.DEFAULT_PRP[WorkbookReader.NAME]), 'ShortName', record)
                record[WorkbookReader.DEFAULT_PRP[WorkbookReader.NAME]] = value  # use long name instead
            elif header_label == self.NAME3:
                self.__add_alias_name(value, 'Abbreviation', record)
            elif header_label == self.ALIAS:
                self.__add_alias_name(value, 'IndustryName', record)
            elif header_label == self.NAME4:
                record[WorkbookReader.DEFAULT_PRP[WorkbookReader.CODE]] = value
            elif header_label == self.PARENT:
                hierarchy_parent = value
                if self.parent_property_set:
                    record[self.parent_property] = value
            elif header_label in [self.DESCRIPTION, self.DEFINITION]:
                record[WorkbookReader.DEFAULT_PRP[WorkbookReader.DESCRIPTION]] = value
            elif header_label == self.VALUE_STATUS:
                if value in [self.VST_REJECTED, self.VST_DUPLICATE]:
                    record = {}
                    break
                elif value == self.VST_DEPRECATED:
                    record[WorkbookReader.INACTIVE_INDICATOR] = True
                # else leave it - default is INACTIVE_INDICATOR = False
            elif header_label == self.RESOURCE:
                record[WorkbookReader.DEFAULT_PRP[WorkbookReader.ATTRIBUTION_PUBLICATION]] = value
            elif header_label == self.LAST_UPDATED:
                self.__add_change_log(value, PPDMWorkbook.SYS_LAST_UPDATED, record)
            elif header_label == self.UPDATED_NOTE:
                self.__add_change_log(value, PPDMWorkbook.SYS_UPDATE_MESSAGE, record)
            elif header_label == self.SUPERSEDED_BY:
                self.__add_change_log(value, PPDMWorkbook.SYS_SUPERSEDED_BY, record)
        if record:
            # ATTRIBUTION_AUTHORITY is constant for PPDM, derived from self.list_authority
            record[WorkbookReader.DEFAULT_PRP[WorkbookReader.ATTRIBUTION_AUTHORITY]] = self.list_authority
            if hierarchy_parent is not None:
                record[
                    WorkbookReader.DEFAULT_PRP[WorkbookReader.NAME]
                ] = f'{hierarchy_parent}.{name1}'

            table.append(record)

    def __safe_header_look_up(self, cell_column: int) -> str:
        if cell_column in self.look_up:
            return self.look_up[cell_column]
        if cell_column == 16:  # sometimes the header label is missing :(
            return PPDMWorkbook.SUPERSEDED_BY
        return ''

    def __add_alias_name(self, value: str, alias_type: str, record: dict):
        splitter = self.alias_split
        alias_names = [] if WorkbookReader.ALIAS_NAMES not in record else \
            record[WorkbookReader.ALIAS_NAMES].split(splitter)
        alias_name_types = [] if WorkbookReader.ALIAS_NAME_TYPES not in record else \
            record[WorkbookReader.ALIAS_NAME_TYPES].split(splitter)
        definition_org = [] if WorkbookReader.DEFINITION_ORG not in record else \
            record[WorkbookReader.DEFINITION_ORG].split(splitter)
        n = len(value.split(splitter))
        alias_names.extend(value.split(splitter))
        if n > len(alias_type.split(splitter)):
            for _ in range(n):
                alias_name_types.append(alias_type)
        else:
            alias_name_types.extend(alias_type.split(splitter))
        for _ in range(n):
            definition_org.append('PPDM')
        record[WorkbookReader.ALIAS_NAMES] = self.ALIAS_SPLIT_DEFAULT.join(
            PPDMWorkbook.__strip_string_values_in_array(alias_names))
        record[WorkbookReader.ALIAS_NAME_TYPES] = self.ALIAS_SPLIT_DEFAULT.join(
            PPDMWorkbook.__strip_string_values_in_array(alias_name_types))
        record[WorkbookReader.DEFINITION_ORG] = self.ALIAS_SPLIT_DEFAULT.join(
            PPDMWorkbook.__strip_string_values_in_array(definition_org))

    @staticmethod
    def __strip_string_values_in_array(values: list) -> list:
        result = []
        for value in values:
            if isinstance(value, str):
                result.append(value.strip())
            else:
                result.append(value)
        return result

    @staticmethod
    def __add_change_log(value, key: str, record: dict):
        upd = record.get(PPDMWorkbook.CHANGE_LOG, {})
        value = value.date().isoformat() if isinstance(value, datetime.datetime) else value
        if isinstance(value, str):
            value = value.replace('\n', '<br>')
            upd[Constants.SYS_ID] = record.get(PPDMWorkbook.CODE)
            upd[key] = value
            record[PPDMWorkbook.CHANGE_LOG] = upd
        else:
            print(f'Error in date parsing: {key}')


class WorkbookReader(object):
    DEFAULT_HDR = ['Name', 'AliasName_1', 'AliasNameTypeID_1', 'DefinitionOrganisationID_1',
                   'EffectiveDateTime_1', 'TerminationDateTime_1', 'ID',
                   'InactiveIndicator', 'Description', 'Code', 'Authority', 'Publication', 'Revision', 'Action']
    DEFAULT_PRP = ['Name', 'AliasName', 'AliasNameTypeID', 'DefinitionOrganisationID',
                   'EffectiveDateTime', 'TerminationDateTime', 'ID',
                   'InactiveIndicator', 'Description', 'Code', 'AttributionAuthority', 'AttributionPublication',
                   'AttributionRevision', 'Action']
    WORKBOOK_ROW_NUMBER = 'WorkbookRowNumber'
    NAME = 0
    ALIAS_NAMES = DEFAULT_PRP[1]
    ALIAS_NAME_TYPES = DEFAULT_PRP[2]
    DEFINITION_ORG = DEFAULT_PRP[3]
    ID = 6
    INACTIVE_INDICATOR = DEFAULT_PRP[7]
    DESCRIPTION = 8
    CODE = 9
    ATTRIBUTION_AUTHORITY = 10
    ATTRIBUTION_PUBLICATION = 11
    ARRAY_LIST_SEPARATOR = '|'
    UNPACK_JSON = 'UNPACK_JSON:'

    def __init__(self, file_path: str, entity_description: str):
        self.path = file_path
        self.entity_description = entity_description
        self.wb = None
        self.entity = None
        self.entity_major = None
        self.state = None
        self.headers = None
        self.header_set = None
        self.table = None
        self.header_rows = 0
        self.read_by_file_path(file_path)

    def read_by_file_path(self, file_path: str):
        if not os.path.isfile(file_path):
            return
        warnings.filterwarnings('ignore', category=UserWarning, module='openpyxl')
        self.wb = openpyxl.load_workbook(filename=file_path, data_only=True)
        self.entity = PPDMUtility.base_type(file_path)
        self.entity_major = TypeCatalog.entity_major(file_path)
        self.state = os.path.basename(os.path.dirname(file_path))
        self.headers = []
        self.header_set = set()
        self.table = []
        ppdm = PPDMWorkbook(self.wb, self.entity_major, self.entity_description)
        if ppdm.is_ppdm():
            self.table = ppdm.parse_workbook()
        else:
            self.__parse_osdu_workbook()

    def __parse_osdu_workbook(self):
        header_complete = False
        look_up = {}
        v_types = {}
        t_types = {}
        for i, row in enumerate(self.wb.active):
            if i == 0 or not header_complete:
                header_complete = self.__create_columns_look_up(look_up, v_types, t_types, row)
            else:
                record = {}
                row_no = 'No row number'
                for cell in row:
                    row_no = str(cell.row)
                    if cell.value is not None:
                        col_name = look_up[cell.column].strip()
                        self.header_set.add(col_name)
                        val = self.__adjust_type_and_handle_relationships(cell, v_types, t_types)
                        final_value = self.__make_default_properties_schema_compliant(col_name, val)
                        if final_value is not None:
                            record[col_name] = final_value
                if record:
                    record[WorkbookReader.WORKBOOK_ROW_NUMBER] = row_no
                    self.table.append(record)
        if not header_complete:
            self.__report_header_problem(look_up)

    def __report_header_problem(self, look_up: dict):
        file_name = os.path.basename(self.path)
        if file_name == Constants.OSDU_CRS_CT_CATALOG_XLS:
            return
        missing = []
        for header in WorkbookReader.DEFAULT_PRP:
            if header not in look_up:
                missing.append(header)
        msg = (f'Error: Missing mandatory columns in workbook {file_name} '
               f'sheet {self.wb.active.title}: {", ".join(missing)}')
        Logger.log_error_or_warning(msg)
        ItemsRequiringUpdates.add_required_update(ItemsRequiringUpdates.REFERENCE_VALUE_WORKBOOKS, self.path)

    @staticmethod
    def __adjust_type_and_handle_relationships(cell, v_types: dict, t_types: dict):
        val = cell.value
        if isinstance(val, datetime.datetime):
            val = str(val)
        v_type = v_types.get(cell.column) or Constants.STRING
        if v_type == Constants.NUMBER:
            val = float(val)
        elif v_type == Constants.INTEGER:
            val = int(val)
        elif v_type == Constants.BOOLEAN:
            val = bool(val)
        elif v_type == 'None':
            return val
        if t_type := t_types.get(cell.column):
            vals = WorkbookReader.__handle_relation_or_relations(t_type, val)
            val = WorkbookReader.ARRAY_LIST_SEPARATOR.join(vals)
        return val

    @staticmethod
    def __handle_relation_or_relations(t_type: str, value) -> list[str]:
        with contextlib.suppress(json.JSONDecodeError):
            actual = json.loads(value.replace(WorkbookReader.UNPACK_JSON, ''))
            return actual if isinstance(actual, list) else [actual]
        vals = value.split(WorkbookReader.ARRAY_LIST_SEPARATOR)  # assuming v_type is string[]
        for i, v in enumerate(vals):
            # Decode first to handle already-encoded values, then encode cleanly
            rid = urllib.parse.quote(urllib.parse.unquote(v.strip()), safe=':')
            vals[i] = f'{Constants.MANIFEST_SRN_NAMESPACE}:' \
                      f'{Constants.REFERENCE_DATA_GROUP_TYPE}{Constants.SEPARATOR_UNESCAPED}{t_type}:{rid}:'
        return vals

    def is_ok(self) -> bool:
        return self.table is not None and len(self.table) > 0

    def __create_columns_look_up(self, look_up: dict, v_types: dict, t_types: dict, row: tuple) -> bool:
        for cell in row:
            hdr_row = cell.row
            if cell.value is not None:
                value = str(cell.value).strip()
                if value in WorkbookReader.DEFAULT_HDR:
                    i = WorkbookReader.DEFAULT_HDR.index(value)
                    value = WorkbookReader.DEFAULT_PRP[i]
                look_up[value] = cell.column
                look_up[cell.column] = value
                rn = cell.row
                if rn > 2:
                    sheet = self.wb.active
                    if cvl := sheet.cell(rn-2, cell.column).value:
                        v_types[cell.column] = str(cvl).strip()
                    if cvl := sheet.cell(rn-1, cell.column).value:
                        t_types[cell.column] = str(cvl).strip()
        ok = True
        for header in WorkbookReader.DEFAULT_PRP:
            ok = ok and header in look_up
            if not ok:
                break
        self.header_rows = hdr_row
        return ok

    def __make_default_properties_schema_compliant(self, col_name: str, val):
        result = val
        if col_name in self.DEFAULT_PRP:
            if col_name == self.INACTIVE_INDICATOR:
                result = bool(val)
            elif not isinstance(val, str):
                result = str(val)
        return result
