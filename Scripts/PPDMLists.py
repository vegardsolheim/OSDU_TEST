import os
import warnings
import openpyxl
import datetime
import urllib.request
from typing import Tuple

from Scripts.Constants import Constants
from Scripts.Utility import Utility
from Scripts.Logger import Logger


class PPDMLists(object):
    __CACHE = 'Cache'
    __URLS = 'ReferenceValueListURLs'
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
    __OPEN_FILE = '~$'

    def __init__(self, list_dir: str):
        self.__ok = False
        self.__wb = None
        self.__cache_path = os.path.join(list_dir, self.__CACHE)
        self.__inventory = {}
        ppdm_workbooks = []
        candidates = Utility.find_files(None, os.path.join(list_dir, self.__URLS), '*.xls*')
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

    def __download(self):
        for key, record in self.__inventory.items():
            if url := record.get(self.__URL):
                path = os.path.join(self.__cache_path, f'{key}{Constants.EXCEL_EXTENSION}')
                if not os.path.isfile(path):
                    print(f'PPDM Downloading {key}')
                    urllib.request.urlretrieve(url, path)
                else:
                    print(f'PPDM (already up to date): {key}')

    def __parse_wb(self, file_path: str):
        warnings.filterwarnings('ignore', category=UserWarning, module='openpyxl')
        self.__wb = openpyxl.load_workbook(filename=file_path, data_only=True)
        header_complete = False
        look_up = {}
        for i, row in enumerate(self.__wb.active):
            if i == 0 or not header_complete:
                header_complete = self.__create_columns_look_up(look_up, row)
            elif header_complete:
                key, record = self.__read_one_row(look_up, row)
                if key and record:
                    self.__inventory[key] = record

    @staticmethod
    def __create_columns_look_up(look_up: dict, row: tuple) -> bool:
        for cell in row:
            if cell.value is not None:
                value = str(cell.value).strip()
                if value in PPDMLists.__HDR:
                    i = PPDMLists.__HDR.index(value)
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
        record = {}
        for cell in row:
            if cell.value is not None:
                if isinstance(cell.value, datetime.datetime):
                    value = cell.value.isoformat() + 'Z'
                else:
                    value = str(cell.value).strip()
                hdr = look_up.get(cell.column, '')
                if hdr in PPDMLists.__KEY_LUT:
                    if hdr == PPDMLists.__HDR[3]:
                        key = value
                    record[PPDMLists.__KEY_LUT[hdr]] = value
        if (record.get(PPDMLists.__ENTITY_TYPE) and
                record.get(PPDMLists.__AUTHORITY, '').startswith(PPDMLists.__PPDM_ASSOC)):
            return key, record
        return '', {}


if __name__ == '__main__':
    PPDMLists(os.path.join(Constants.SCHEMA_ROOT, Constants.REFERENCE_VALUES, 'PPDM'))
