import os
import warnings
import openpyxl
import xlrd
from datetime import datetime
import pytz
from typing import Tuple

from Scripts.Constants import Constants
from Scripts.Utility import Utility
from Scripts.Logger import Logger
from Scripts.Progress import Progress

import pathlib


class PPDMList(object):
    __PPDM_TZ = pytz.timezone('America/Edmonton')  # picking arbitrarily Alberta as PPDM time zone

    def __init__(self, workbook='', path='', last_update='', url=''):
        self.__workbook = workbook
        self.__path = path
        self.__last_update_date_time = PPDMList.ppdm_time_as_utc(last_update)
        self.__last_update = self.__last_update_date_time.isoformat()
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
        return self.__last_update_date_time

    @property
    def ppdm_url(self):
        return self.__url

    def __str__(self):
        return f'{self.workbook}: {self.last_update}'

    @staticmethod
    def ppdm_time_as_utc(ppdm_time: str) -> datetime:
        """Take an incoming ISO date string in Alberta time and convert it to UTC"""
        try:
            dt = datetime.fromisoformat(ppdm_time)
            if not dt.tzinfo:
                dt = PPDMList.__PPDM_TZ.localize(dt)  # from string to PPDM time
            return dt.astimezone(pytz.utc)
        except ValueError as err:
            value = float(ppdm_time)
            dt = xlrd.xldate_as_datetime(value, 0)
            if not dt.tzinfo:
                dt = PPDMList.__PPDM_TZ.localize(dt)  # from string to PPDM time
            return dt.astimezone(pytz.utc)

    @classmethod
    def from_dict(cls, item: dict[str, str]):
        workbook = item.get('Workbook', '')
        path = item.get('Path', '')
        last_update = item.get('LastUpdate', '')
        url = item.get('URL', '')
        return cls(workbook, path, last_update, url)


class PPDMLists(object):
    __CACHE = 'Cache'
    __URLS = 'ReferenceValueListURLs'
    __INVENTORY_XLS = 'InventoryOfLists'
    __PPDM = 'PPDM'
    __PPDM_LISTS = f'PPDM_ReferenceLists{Constants.JSON_EXTENSION}'
    __PPDM_TIME_STAMP = 'ReferenceLists_LastUpdate.json'
    __HDR = ['LIST_NAME', 'LIST_AUTHORITY', 'LIST_SHEET_NM', 'OSDU_OBJECT', 'LAST_UPDATED']
    __PPDM_ASSOC = 'PPDM Association'
    __KEY_LUT = {'LIST_NAME': 'PPDM_Name',
                 'LIST_AUTHORITY': 'Authority',
                 'LIST_SHEET_NM': 'URL',
                 'OSDU_OBJECT': 'EntityName',
                 'LAST_UPDATED': 'LastUpdate'}
    __ENTITY_TYPE = __KEY_LUT[__HDR[3]]
    __AUTHORITY = __KEY_LUT[__HDR[1]]
    __URL = __KEY_LUT[__HDR[2]]
    __LUP = __KEY_LUT[__HDR[4]]
    __WORKBOOK = 'Workbook'
    __PATH = 'Path'
    __OPEN_FILE = '~$'
    __PPDM_XLSX_LOOKUP = {}
    __PPDM_INVENTORY = {}
    VERY_OLD = '2020-01-01T00:00:00+00:00'
    PPDM_CACHE_PATH = str(os.path.join(Constants.REFERENCE_VALUES, Constants.REFERENCE_VALUES_RESOURCES,
                                       __PPDM, __CACHE))  # relative path
    PPDM_CACHE_PATH_POSIX = pathlib.Path(PPDM_CACHE_PATH).as_posix()
    PPDM_LIST_JSON_PATH = str(os.path.join(Constants.SCHEMA_ROOT, Constants.REFERENCE_VALUES,  # absolute path
                                           Constants.REFERENCE_VALUES_RESOURCES, __PPDM, __URLS, __PPDM_LISTS))
    PPDM_TIME_JSON_PATH = str(os.path.join(Constants.SCHEMA_ROOT, Constants.REFERENCE_VALUES,  # absolute path
                                           Constants.REFERENCE_VALUES_RESOURCES, __PPDM, __INVENTORY_XLS,
                                           __PPDM_TIME_STAMP))

    def __init__(self, force: bool):
        self.__last_update = self.__load_time_stamp()
        self.__ok = False
        self.__wb = None
        self.__force = force
        PPDMLists.__PPDM_XLSX_LOOKUP = {}  # reset
        self.__cache_path = os.path.join(Constants.SCHEMA_ROOT, PPDMLists.PPDM_CACHE_PATH)
        list_dir = os.path.dirname(self.__cache_path)
        self.__inventory = {}
        candidates = Utility.find_files(None, os.path.join(list_dir, self.__INVENTORY_XLS), '*.xls*')
        self.__name_to_entity_version()
        ppdm_workbook = ''
        lup = datetime.fromisoformat(PPDMLists.VERY_OLD).timestamp()
        for candidate in candidates:
            if not os.path.basename(candidate).startswith(self.__OPEN_FILE) and os.path.getmtime(candidate) > lup:
                lup = os.path.getmtime(candidate)
                ppdm_workbook = candidate
                self.__ok = True

        if self.__ok:
            Logger.stage_info_push('PPDM workbook download', True)
            print(f'PPDM Inventory: {ppdm_workbook} ({datetime.fromtimestamp(lup)})')
            self.__clean_cache(self.__force)
            last_update = self.__parse_wb(ppdm_workbook)
            self.__download()
            Utility.save_json(self.__inventory, PPDMLists.PPDM_LIST_JSON_PATH)
            self.__save_time_stamp(last_update)
            PPDMLists.__PPDM_INVENTORY = self.__inventory
            Logger.stage_info_pop()

    def __clean_cache(self, force: bool):
        if force:
            print('Cleaning PPDM workbook cache...')
            for candidate in Utility.find_files(None, self.__cache_path, '*.xls*'):
                os.remove(candidate)
        Progress.REF_VALUES += 1
        Progress.set_gauge_reference_values_gauge_values(Progress.REF_VALUES, Progress.REF_VALUES_RANGE)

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
            version = kind.split(':')[-1].split('.')[0]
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
                ppdm_dt = PPDMList.ppdm_time_as_utc(lup)
                if not os.path.isfile(path) or ppdm_dt > self.__last_update:
                    print(f'PPDM Downloading {entity_version}')
                    os.makedirs(os.path.dirname(path), exist_ok=True)
                    Logger.stage_info_push(f'{os.path.basename(path)}', True)
                    # urllib.request.urlretrieve(url, path)
                    Utility.url_retrieve_file(url, path)
                    Logger.stage_info_pop()
                else:
                    print(f'PPDM (already up to date): {entity_version}')
                PPDMLists.__PPDM_XLSX_LOOKUP[os.path.basename(path)] = ppdm_dt.isoformat()
                Progress.REF_VALUES += 1
                Progress.set_gauge_reference_values_gauge_values(Progress.REF_VALUES, Progress.REF_VALUES_RANGE)

    def __parse_wb(self, file_path: str) -> datetime:
        warnings.filterwarnings('ignore', category=UserWarning, module='openpyxl')
        try:
            self.__wb = openpyxl.load_workbook(filename=file_path, data_only=True)
        except ValueError as err:
            Logger.error_abort(f'{os.path.basename(file_path)} read error: {str(err)}\n\n'
                               f'Rollback to the previous version and copy the new content '
                               f'into the previous version of the file.')
            return PPDMList.ppdm_time_as_utc(PPDMLists.VERY_OLD)
        header_complete = False
        look_up = {}
        latest_update = PPDMList.ppdm_time_as_utc(PPDMLists.VERY_OLD)
        for i, row in enumerate(self.__wb.active):
            if i == 0 or not header_complete:
                header_complete = self.__create_columns_look_up(look_up, row)
            elif header_complete:
                key, row_dict = self.__read_one_row(look_up, row)
                url = row_dict.get(PPDMLists.__URL)
                if key and row_dict and url:
                    self.__inventory[key] = row_dict
                    if lup := row_dict.get(PPDMLists.__LUP):
                        dt = PPDMList.ppdm_time_as_utc(lup)
                        if dt > latest_update:
                            latest_update = dt
        if not header_complete:
            Logger.log_error_or_warning(f'Error: The required column headers in {os.path.basename(file_path)} could not be found. The PPDM list inventory could not be parsed successfully.')
        return latest_update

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

    @staticmethod
    def get_last_update_date(xlsx_workbook: str) -> str:
        if PPDMLists.__PPDM_XLSX_LOOKUP:
            return PPDMLists.__PPDM_XLSX_LOOKUP.get(xlsx_workbook, PPDMLists.VERY_OLD)
        inventory = Utility.load_json(PPDMLists.PPDM_LIST_JSON_PATH)
        for item in inventory.values():
            info = PPDMList.from_dict(item)
            if info.workbook == xlsx_workbook:
                return PPDMList.ppdm_time_as_utc(info.last_update).isoformat()
        return PPDMLists.VERY_OLD

    @staticmethod
    def __load_inventory() -> dict[str, dict]:
        if PPDMLists.__PPDM_INVENTORY:
            return PPDMLists.__PPDM_INVENTORY
        if os.path.isfile(PPDMLists.PPDM_LIST_JSON_PATH):
            PPDMLists.__PPDM_INVENTORY = Utility.load_json(PPDMLists.PPDM_LIST_JSON_PATH)
            return PPDMLists.__PPDM_INVENTORY
        return {}

    @staticmethod
    def number_of_ppdm_lists() -> int:
        if inventory := PPDMLists.__load_inventory():
            return len(inventory)
        return 100  # guess a number

    @staticmethod
    def ppdm_list_info_dict() -> dict[str, PPDMList]:
        result = {}
        inventory = PPDMLists.__load_inventory()
        for row_dict in inventory.values():
            if wb := row_dict.get(PPDMLists.__WORKBOOK):
                info = PPDMList(row_dict.get(PPDMLists.__WORKBOOK), row_dict.get(PPDMLists.__PATH),
                                row_dict.get(PPDMLists.__LUP), row_dict.get(PPDMLists.__URL))
                result[wb.replace(Constants.EXCEL_EXTENSION, '')] = info
        return result

    def __load_time_stamp(self) -> datetime:
        lup = PPDMLists.VERY_OLD
        if os.path.isfile(self.PPDM_TIME_JSON_PATH):
            time_stamp = Utility.load_json(self.PPDM_TIME_JSON_PATH)
            if time_stamp and time_stamp.get(PPDMLists.__LUP):
                lup = time_stamp.get(PPDMLists.__LUP)
        return PPDMList.ppdm_time_as_utc(lup)

    def __save_time_stamp(self, latest_update: datetime):
        js = {PPDMLists.__LUP: latest_update.isoformat()}
        Utility.save_json(js, self.PPDM_TIME_JSON_PATH)
