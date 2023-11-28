import os
import warnings
import openpyxl
import datetime
import pytz
from datetime import datetime, timezone
import urllib.request
from typing import Tuple

from Scripts.Constants import Constants
from Scripts.Utility import Utility
from Scripts.Logger import Logger

import pathlib

class PPDMList(object):
    def __init__(self, workbook='', path='', last_update='', url=''):
        self.__workbook = workbook
        self.__path = path
        self.__last_update = last_update
        self.__url = url

    @property
    def workbook(self) -> str:
        return self.__workbook

    @property
    def path(self) -> str:
        return self.__path

    @property
    def last_update(self) -> str:
        return self.__last_update

    @property
    def last_update_datetime(self) -> datetime:
        lup = self.last_update if self.last_update else PPDMLists.VERY_OLD
        return datetime.fromisoformat(lup).astimezone(pytz.utc)

    @property
    def ppdm_url(self):
        return self.__url

    def __str__(self):
        return f'{self.workbook}: {self.last_update}'


class PPDMLists(object):
    __CACHE = 'Cache'
    __URLS = 'ReferenceValueListURLs'
    __PPDM = 'PPDM'
    __PPDM_LISTS = f'PPDM_ReferenceLists{Constants.JSON_EXTENSION}'
    __HDR = ['LIST_NAME', 'LIST_AUTHORITY', 'LIST_SHEET', 'OSDU_OBJECT', 'LAST_UPDATED']
    __PPDM_ASSOC = 'PPDM Association'
    __KEY_LUT = {'LIST_NAME': 'PPDM_Name',
                 'LIST_AUTHORITY': 'Authority',
                 'LIST_SHEET': 'URL',
                 'OSDU_OBJECT': 'EntityName',
                 'LAST_UPDATED': 'LastUpdate'}
    __ENTITY_TYPE = __KEY_LUT[__HDR[3]]
    __AUTHORITY = __KEY_LUT[__HDR[1]]
    __URL = __KEY_LUT[__HDR[2]]
    __LUP = __KEY_LUT[__HDR[4]]
    __WORKBOOK = 'Workbook'
    __PATH = 'Path'
    __OPEN_FILE = '~$'
    VERY_OLD = '2020-01-01T00:00:00'
    PPDM_CACHE_PATH = os.path.join(Constants.REFERENCE_VALUES, Constants.REFERENCE_VALUES_RESOURCES, __PPDM, __CACHE)

    def __init__(self):
        self.__ok = False
        self.__wb = None
        self.__cache_path = os.path.join(Constants.SCHEMA_ROOT, PPDMLists.PPDM_CACHE_PATH)
        list_dir = os.path.dirname(self.__cache_path)
        self.__inventory = {}
        ppdm_workbooks = []
        candidates = Utility.find_files(None, os.path.join(list_dir, self.__URLS), '*.xls*')
        self.__name_to_entity_version()
        for candidate in candidates:
            if not os.path.basename(candidate).startswith(self.__OPEN_FILE):
                ppdm_workbooks.append(candidate)
        self.__ok = ppdm_workbooks and len(ppdm_workbooks) == 1

        if not self.__ok and ppdm_workbooks:
            msg = '\n...'.join(ppdm_workbooks)
            msg = f'Error: Multiple PPDM lists found; only one should be present in {list_dir}' + '\n...' + msg
            Logger.log_error_or_warning(msg)
        if self.__ok:
            self.__parse_wb(ppdm_workbooks[0])
            self.__download()
            Utility.save_json(self.__inventory, os.path.join(list_dir, self.__URLS, self.__PPDM_LISTS))

    def __name_to_entity_version(self):
        path = os.path.join(Constants.SCHEMA_ROOT, Constants.REFERENCE_VALUES,
                            *Constants.MANIFESTS_FOLDER, Constants.TYPE)
        candidates = Utility.find_files(None, path)
        candidate = candidates[0]
        type_manifest = Utility.load_json(candidate)
        type_records = type_manifest.get(Constants.MANIFEST_REF_DATA, [])
        self.__ref_data_versions = {}
        for record in type_records:
            data = record.get(Constants.SYS_DATA, {})
            kind = data.get('SchemaKind')
            name = data.get('Name')
            entity = kind.split(':')[2].split(Constants.SEPARATOR_UNESCAPED)[-1]
            version = kind.split(':')[-1]
            if data.get(Constants.GROUP_TYPE_LABEL, '') == Constants.REFERENCE_DATA_GROUP_TYPE and kind and name:
                self.__ref_data_versions[name] = f'{entity}.{version}'

    def __entity_version(self, name: str) -> str:
        return self.__ref_data_versions.get(name, '')

    def __download(self):
        for name, row_dict in self.__inventory.items():
            url = row_dict.get(self.__URL)
            lup = row_dict.get(self.__LUP)
            entity_version = self.__entity_version(name)
            if url and entity_version and lup:
                workbook = f'{entity_version}{Constants.EXCEL_EXTENSION}'
                path = os.path.join(self.__cache_path, workbook)
                row_dict[PPDMLists.__WORKBOOK] = workbook
                row_dict[PPDMLists.__PATH] = path
                file_lup = os.path.getmtime(path) if os.path.isfile(path) \
                    else datetime.fromisoformat(PPDMLists.VERY_OLD).timestamp()
                file_dt = datetime.fromtimestamp(file_lup, timezone.utc)
                ppdm_dt = datetime.fromisoformat(lup).astimezone(pytz.utc)
                if not os.path.isfile(path) or ppdm_dt > file_dt:
                    print(f'PPDM Downloading {entity_version}')
                    os.makedirs(os.path.dirname(path), exist_ok=True)
                    urllib.request.urlretrieve(url, path)
                else:
                    print(f'PPDM (already up to date): {entity_version}')

    def __parse_wb(self, file_path: str):
        warnings.filterwarnings('ignore', category=UserWarning, module='openpyxl')
        self.__wb = openpyxl.load_workbook(filename=file_path, data_only=True)
        header_complete = False
        look_up = {}
        for i, row in enumerate(self.__wb.active):
            if i == 0 or not header_complete:
                header_complete = self.__create_columns_look_up(look_up, row)
            elif header_complete:
                key, row_dict = self.__read_one_row(look_up, row)
                if key and row_dict:
                    self.__inventory[key] = row_dict

    def ppdm_workbooks(self):
        workbooks = []
        for row_dict in self.__inventory.values():
            workbooks.append(row_dict.get(PPDMLists.__WORKBOOK))
        return workbooks

    def list_info(self, workbook) -> PPDMList:
        for row_dict in self.__inventory.values():
            if row_dict.get(PPDMLists.__WORKBOOK) == workbook:
                return PPDMList(row_dict.get(PPDMLists.__WORKBOOK), row_dict.get(PPDMLists.__PATH),
                                row_dict.get(PPDMLists.__LUP), row_dict.get(PPDMLists.__URL))
        return PPDMList()

    def list_infos(self) -> list[PPDMList]:
        result = []
        for row_dict in self.__inventory.values():
            result.append(PPDMList(row_dict.get(PPDMLists.__WORKBOOK), row_dict.get(PPDMLists.__PATH),
                                   row_dict.get(PPDMLists.__LUP), row_dict.get(PPDMLists.__URL)))
        return result

    @staticmethod
    def __create_columns_look_up(look_up: dict, row: tuple) -> bool:
        for cell in row:
            if cell.value is not None:
                value = str(cell.value).strip()
                look_up[value] = cell.column
                look_up[cell.column] = value
        ok = True
        for header in PPDMLists.__HDR:
            ok = ok and header in look_up
            if not ok:
                break
        return ok

    @staticmethod
    def __read_one_row(look_up: dict, row: tuple) -> Tuple[str, dict]:
        key = ''
        row_dict = {}
        for cell in row:
            if cell.value is not None:
                if isinstance(cell.value, datetime):
                    value = cell.value.isoformat()
                else:
                    value = str(cell.value).strip()
                hdr = look_up.get(cell.column, '')
                if hdr in PPDMLists.__KEY_LUT:
                    if hdr == PPDMLists.__HDR[3]:
                        key = value
                    row_dict[PPDMLists.__KEY_LUT[hdr]] = value
        if (row_dict.get(PPDMLists.__ENTITY_TYPE) and
                row_dict.get(PPDMLists.__AUTHORITY, '').startswith(PPDMLists.__PPDM_ASSOC)):
            return key, row_dict
        return '', {}

