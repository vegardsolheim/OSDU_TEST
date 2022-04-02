import datetime
import json
import os
import requests
import argparse
import copy
from typing import Union, Tuple, List
import re
import openpyxl
import pytz
from EPSG import CoordinateReferenceSystem
from EPSG import CoordinateTransformation
from EPSG import PersistableReference
from EPSG import EsriWkt
from SphericalBox import SphericalBox2, Point2


class Constants(object):
    COMMIT = 'commit'
    DATE = 'date'
    DATA_SOURCE = 'Source'
    DATA_SOURCE_FMT = 'Workbook {}; commit SHA {}.'
    COMMIT_DATE = 'CommitDate'
    SHA = 'sha'
    PATH = 'path'
    MANIFEST = 'manifest'
    NO_OF_RECORDS = 'numberOfRecords'
    # relevant folders
    AUTHORING = 'Authoring'
    PUBLISHED = 'Published'
    MANIFESTS = 'Manifests'
    RESOURCES = 'Resources'
    COMPARE_TO_AREA = 'CompareToArea'
    ROOT = os.path.abspath(os.path.dirname(__file__))
    MANIFEST_KIND = 'osdu:wks:Manifest:1.0.0'  # the schema version of the Manifest
    REFERENCE_DATA = 'ReferenceData'
    REF_DATA = 'reference-data'
    README = 'README.md'
    JSON = '.json'
    DEPENDENCIES = 'ReferenceValueTypeDependencies'
    INGESTION = 'IngestionSequence'
    TO_ORDER = 'ManifestsToBeInternallyOrdered'
    # dictionary
    DICTIONARY_EXT = '.dictionary'
    DICTIONARY = 'osdu-spelling' + DICTIONARY_EXT
    DICTIONARY_NEW_WORDS_EXT = '.new' + DICTIONARY_EXT
    SPELLING_ERROR_REPORT = 'osdu-spelling-error-report.txt'
    # schema symbols
    ARRAY = '[]'
    NESTED = '.'
    GROUP_TYPE_SEPARATOR = '--'
    ARRAY_LIST_SEPARATOR = '|'
    GOV_CODES = ['FIXED', 'OPEN', 'LOCAL']
    # constants to be replaced
    SRN_NAMESPACE_PREFIX = '{{NAMESPACE}}'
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
    # composed, fixed values
    ACL = {'owners': [DATA_OWNERS_GROUP], 'viewers': [DATA_VIEWERS_GROUP]}
    LEGAL = {'legaltags': [LEGAL_TAG], 'otherRelevantDataCountries': [ISO_3166_ALPHA_2_CODE]}
    UTF8 = 'utf-8'
    # exclusions
    EXCLUDED_COLUMNS = ['Action', 'Comment (COMPANY: insert comment)', 'State', '(COMMENTS: insert comment)']
    EXCEPTION_WORKBOOKS = ['UnitOfMeasureConfiguration.1.0.0.xlsx']
    UOM_CONFIG = EXCEPTION_WORKBOOKS[0]
    EXCLUDED_WORKBOOKS = ['Validation.1.0.0.xlsx', *EXCEPTION_WORKBOOKS]
    OSDU_CRS_CT_CATALOG_XLS = 'CRS_CT_EBCRS_list_OSDU.xlsx'
    ACTION = EXCLUDED_COLUMNS[0]
    STATE = EXCLUDED_COLUMNS[2]
    DO_NOT_ADD = ['Rejected', 'Deferred', 'Skip', 'Remove']
    #
    CODE = 'Code'
    NAME = 'Name'
    UNIT = 'Unit'
    ID = 'ID'
    SYS_ID = 'id'
    SYS_KIND = 'kind'
    SYS_DATA = 'data'
    ARROW_LINK = '&rarr; [{}]({})'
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
    TYPE_MAPPINGS_PATH = 'TypeMappings.json'
    CHANGE_LOG = 'ChangeLog'
    SYS_LAST_UPDATED = 'LastUpdated'
    SYS_UPDATE_MESSAGE = 'UpdateMessage'
    CHANGES_SINCE = 'Changes since:'

    def __init__(self):
        value = os.getenv('SRN_NAMESPACE')
        if value is not None:
            Constants.SRN_NAMESPACE_PREFIX_VALUE = value
        value = os.getenv('SCHEMA_AUTHORITY_SOURCE')
        if value is not None:
            Constants.SCHEMA_AUTHORITY_SOURCE_VALUE = value
        value = os.getenv('DATA_OWNERS_GROUP')
        if value is not None:
            Constants.DATA_OWNERS_GROUP_VALUE = value
        value = os.getenv('DATA_VIEWERS_GROUP')
        if value is not None:
            Constants.DATA_VIEWERS_GROUP_VALUE = value
        value = os.getenv('ISO_3166_ALPHA_2_CODE')
        if value is not None:
            Constants.ISO_3166_ALPHA_2_CODE_VALUE = value
        value = os.getenv('LEGAL_TAG')
        if value is not None:
            Constants.LEGAL_TAG_VALUE = value
        Constants.VALUES_FOR_TAGS = [Constants.SRN_NAMESPACE_PREFIX_VALUE, Constants.SCHEMA_AUTHORITY_SOURCE_VALUE,
                                     Constants.DATA_OWNERS_GROUP_VALUE, Constants.DATA_VIEWERS_GROUP_VALUE,
                                     Constants.ISO_3166_ALPHA_2_CODE_VALUE, Constants.LEGAL_TAG_VALUE]

    @staticmethod
    def load_json(file_path: str):
        result = None
        if os.path.isfile(file_path):
            with open(file_path, "r", encoding=Constants.UTF8) as text_file:
                result = json.load(text_file)
        return result

    @staticmethod
    def save_json(path, records, sort_keys=False):
        """Save a JSON schema to a file given as path"""
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding=Constants.UTF8) as text_file:
            json.dump(records, text_file, sort_keys=sort_keys, indent=2)


class Logger(object):
    ERRORS = list()

    def __init__(self):
        """Static class, no init required"""
        pass

    @staticmethod
    def log_error_or_warning(text: str):
        print(text)
        Logger.ERRORS.append(text)

    @staticmethod
    def report():
        print('\n')
        if len(Logger.ERRORS) > 0:
            print('\nErrors and warnings (summary):')
            print('\n'.join(Logger.ERRORS))
        else:
            print('Success: No Errors or Warnings.')

    @staticmethod
    def error_abort(error_message: str):
        Logger.log_error_or_warning(error_message)
        Logger.report()
        exit(-1)


class Cleaner(object):
    def __init__(self):
        # static
        pass

    @staticmethod
    def clean_nones(value):
        """
        Recursively remove all None values from dictionaries and lists, and returns
        the result as a new dictionary or list.
        """
        if isinstance(value, list):
            return [Cleaner.clean_nones(x) for x in value if x is not None]
        elif isinstance(value, dict):
            return {
                key: Cleaner.clean_nones(val)
                for key, val in value.items()
                if val is not None
            }
        else:
            return value


class WorkbookReaderWriter(object):
    DEFAULT_HDR = ['Name', 'AliasName_1', 'AliasNameTypeID_1', 'DefinitionOrganisationID_1',
                   'EffectiveDateTime_1', 'TerminationDateTime_1', 'ID',
                   'InactiveIndicator', 'Description', 'Code', 'Authority', 'Publication', 'Revision']
    DEFAULT_PRP = ['Name', 'AliasName', 'AliasNameTypeID', 'DefinitionOrganisationID',
                   'EffectiveDateTime', 'TerminationDateTime', 'ID',
                   'InactiveIndicator', 'Description', 'Code', 'AttributionAuthority', 'AttributionPublication',
                   'AttributionRevision']
    CODE = 9
    ID = 6
    NAME = 0

    def __init__(self, file_path: str):
        self.path = file_path
        self.next_row = 1
        self.wb = None
        self.look_up = {}
        self.ws = None
        self.headers = None
        self.header_set = None
        self.table = None
        self.xls_path = file_path
        self.is_ok = False
        self.read_by_file_path()

    def read_by_file_path(self):
        if os.path.isfile(self.xls_path):
            self.wb = openpyxl.load_workbook(filename=self.xls_path, data_only=True)
            self.headers = []
            self.header_set = set()
            self.table = []
            self.next_row = 1
            look_up = {}
            self.ws = self.wb.active
            for i, row in enumerate(self.wb.active):
                if i == 0:
                    self.__create_columns_look_up(look_up, row)
                    self.is_ok = True
                else:
                    return
        else:
            print('Please copy an Excel workbook to {}'.format(self.xls_path))

    def __create_columns_look_up(self, look_up: dict, row: tuple):
        for cell in row:
            if cell.value is not None:
                value = cell.value
                if value in WorkbookReaderWriter.DEFAULT_HDR:
                    i = WorkbookReaderWriter.DEFAULT_HDR.index(cell.value)
                    value = WorkbookReaderWriter.DEFAULT_PRP[i]
                self.look_up[value] = cell.column
                self.look_up[cell.column] = value

    def add_record(self, record: dict):
        row = self.next_row
        for key, value in record.items():
            col = self.look_up.get(key)
            if col is not None:
                self.ws.cell(row + 1, col, value)
        self.next_row += 1

    def save_wb(self):
        if self.wb is not None:
            try:
                self.wb.save(self.xls_path)
                print('Saved to {}'.format(self.xls_path))
            except PermissionError:
                Logger.log_error_or_warning(
                    'Error: no permission to write {} - file opened in Excel?'.format(self.xls_path))


class DesiredCatalog(object):
    C_HEADERS = ['CODESPACE', 'CODE', 'NAME', 'TYPE', 'KIND', 'OSDU "Id"']
    B_HEADERS = ['CRS', 'CODE', 'CT', 'CODE', 'CRS NAME (LOOKED UP)', 'CT NAME (LOOKED UP)', 'TYPE', 'KIND',
                 'OSDU "Id"', 'LOOKUP STATUS', 'EB CRS NAME (optional)']
    LAST_MODIFIED = datetime.datetime.min.replace(tzinfo=pytz.UTC)

    def __init__(self, path: Union[str, None], wkt_look_up: EsriWkt.EsriWkt):
        self.ok = path is not None
        self.crs_s = None
        self.trf_s = None
        self.ebc_s = None
        self.total_count = 0
        self.wkt_look_up = wkt_look_up
        if self.ok:
            print('...Reading desired catalog {}'.format(path))
            self.wb = openpyxl.load_workbook(filename=path, data_only=True)
            DesiredCatalog.LAST_MODIFIED = self.wb.properties.modified.astimezone(pytz.UTC)
            self.__parse()
            self.__augment_with_wkt()
            print('Finished reading the desired catalog.')

    def __parse(self):
        relevant = ['CRS', 'CT', 'BoundCRS']
        for sheet in self.wb.sheetnames:
            if sheet not in relevant:
                continue
            if sheet == relevant[0]:
                self.crs_s = self.__parse_crs_ct_eb(self.wb[sheet], self.C_HEADERS)
            elif sheet == relevant[1]:
                self.trf_s = self.__parse_crs_ct_eb(self.wb[sheet], self.C_HEADERS)
            else:
                self.ebc_s = self.__parse_crs_ct_eb(self.wb[sheet], self.B_HEADERS)

    def __parse_crs_ct_eb(self, sheet: openpyxl.workbook.workbook.Worksheet, headers: list) -> list:
        got_header = False
        ebc = headers == self.B_HEADERS
        already_done = []
        look_up = {}
        items = []
        for row in sheet:
            if not got_header:
                got_header = self.__extract_header(row, headers, look_up, ebc)
            else:
                item = DesiredCatalogItem(row, look_up)
                if item.ok:
                    if not ebc and item.code() not in already_done:
                        items.append(item)
                        already_done.append(item.code())
                        self.total_count += item.count()
                    elif ebc:
                        c_code = '-'.join([item.eb_crs_code(), item.eb_trf_code()])
                        if c_code not in already_done:
                            items.append(item)
                            already_done.append(c_code)
                            self.total_count += item.count()
        return items

    @staticmethod
    def __extract_header(row: tuple, headers: list, look_up: dict, prefix_code) -> bool:
        last = ''
        for cell in row:
            if cell.value in headers:
                key = '{}_{}'.format(last, cell.value) if prefix_code and cell.value == 'CODE' else cell.value
                look_up[cell.column] = key
                look_up[key] = cell.column
                last = cell.value
        return len(look_up) == len(headers) * 2

    def __augment_with_wkt(self):
        for crs in self.crs_s:
            cid = crs.code()
            if cid is not None:
                if wkt := self.wkt_look_up.look_up_crs(cid).get(
                        EsriWkt.EsriWkt.WKT
                ):
                    crs.set_wkt(wkt)
        for trf in self.trf_s:
            cid = trf.code()
            if cid is not None:
                if wkt := self.wkt_look_up.look_up_trf(cid).get(
                        EsriWkt.EsriWkt.WKT
                ):
                    trf.set_wkt(wkt)


class DesiredCatalogItem(object):
    __CODESPACE = DesiredCatalog.C_HEADERS[0]
    __CODE = DesiredCatalog.C_HEADERS[1]
    __CRS_CODE = 'CRS_' + DesiredCatalog.C_HEADERS[1]
    __TRF_CODE = 'CT_' + DesiredCatalog.C_HEADERS[1]
    __NAME = DesiredCatalog.C_HEADERS[2]
    __TYPE = DesiredCatalog.C_HEADERS[3]
    __KIND = DesiredCatalog.C_HEADERS[4]
    __SYS_ID = DesiredCatalog.C_HEADERS[5]
    __TRF_NAME = DesiredCatalog.B_HEADERS[5]
    __EB_CRS_NAME = DesiredCatalog.B_HEADERS[10]

    def __init__(self, row: tuple, look_up: dict):
        self.__properties = {}
        for cell in row:
            if cell.column in look_up and cell.value is not None:
                self.__properties[look_up[cell.column]] = cell.value[1:-1] if \
                    look_up[cell.column] == self.__SYS_ID else cell.value
        self.ok = len(self.__properties) >= len(look_up) / 2 - 2

    def __str__(self):
        if self.ok:
            return self.__properties.get(DesiredCatalog.C_HEADERS[5], 'Error in OSDU Id')
        else:
            return 'Invalid Desired Catalog Item'

    def kind(self) -> Union[str, None]:
        return self.__properties.get(self.__KIND)

    def count(self) -> int:
        if self.ok:
            return 3 if self.__properties.get(self.__TYPE, '') == 'Bound CRS' else 1
        else:
            return 0

    def code(self) -> Union[str, None]:
        return str(self.__properties.get(self.__CODE))

    def eb_crs_code(self) -> Union[str, None]:
        return str(self.__properties.get(self.__CRS_CODE))

    def eb_crs_name(self) -> Union[str, None]:
        return self.__properties.get(self.__EB_CRS_NAME)

    def eb_trf_code(self) -> Union[str, None]:
        return str(self.__properties.get(self.__TRF_CODE))

    def eb_trf_name(self) -> Union[str, None]:
        return self.__properties.get(self.__TRF_NAME)

    def item_type(self) -> Union[str, None]:
        return self.__properties.get(self.__TYPE)

    def sys_id(self) -> Union[str, None]:
        return self.__properties.get(self.__SYS_ID)

    def name(self) -> Union[str, None]:
        if self.__NAME in self.__properties:
            return self.__properties.get(self.__NAME)
        return self.__properties.get('CRS NAME (LOOKED UP)')

    def codespace(self) -> Union[str, None]:
        return self.__properties.get(self.__CODESPACE)

    def set_wkt(self, wkt: str):
        if self.ok:
            self.__properties[EsriWkt.EsriWkt.WKT] = wkt

    def wkt(self) -> Union[str, None]:
        return None if not self.ok else self.__properties.get(EsriWkt.EsriWkt.WKT)


class GeoRepository(object):
    GEO_REPOSITORY_URL = 'https://apps.epsg.org/api/v1/{}/{}'
    LOCAL_CACHE = os.path.join(os.path.dirname(__file__), '.http_cache')
    CRS = 'CoordRefSystem'
    BOUND_CRS = 'BoundCoordRefSystem'
    CS = 'CoordSystem'
    TRF = 'Transformation'
    C_TRF = 'ConcatenatedOperation'
    GENERIC = [CRS]
    INVENTORIES = [CRS, BOUND_CRS, TRF, C_TRF]
    GEO_REPOSITORY_INFO = {}
    UTF8 = 'utf-8'
    RESULTS = 'Results'
    CODE_KEY = 'Code'
    HEADERS = {
        'Accept': 'application/json'
    }
    GEO_CRS_2D = 'geographic 2D'
    GEO_CRS_3D = 'geographic 3D'
    TYPE_LOOKUP = {'projected': 'ProjectedCoordRefSystem',
                   GEO_CRS_2D: 'GeodeticCoordRefSystem',
                   GEO_CRS_3D: 'GeodeticCoordRefSystem',
                   'geocentric': 'GeodeticCoordRefSystem',
                   'vertical': 'VerticalCoordRefSystem'}
    ENUM_LOOKUP = {'projected': CoordinateReferenceSystem.CRSType.PROJECTED_CRS,
                   'dynamic projected': CoordinateReferenceSystem.CRSType.PROJECTED_CRS,
                   GEO_CRS_2D: CoordinateReferenceSystem.CRSType.GEODETIC_CRS,
                   'dynamic geographic 2D': CoordinateReferenceSystem.CRSType.GEODETIC_CRS,
                   GEO_CRS_3D: CoordinateReferenceSystem.CRSType.GEODETIC_CRS,
                   'dynamic geographic 3D': CoordinateReferenceSystem.CRSType.GEODETIC_CRS,
                   'geocentric': CoordinateReferenceSystem.CRSType.GEODETIC_CRS,
                   'dynamic geocentric': CoordinateReferenceSystem.CRSType.GEODETIC_CRS,
                   'bound CRS': CoordinateReferenceSystem.CRSType.BOUND_CRS,
                   'vertical': CoordinateReferenceSystem.CRSType.VERTICAL_CRS}
    ERROR_MSG = 'Error on request {}: {}.'

    @staticmethod
    def set_url(url: str):
        GeoRepository.GEO_REPOSITORY_URL = url + '{}/{}'
        GeoRepository.__download_inventory()

    @staticmethod
    def __download_inventory():
        for inventory in GeoRepository.INVENTORIES:
            path = GeoRepository.create_path(inventory, inventory)
            if not os.path.exists(path):
                query_all = '?includeDeprecated=true&includeWorld=true&page=0&pageSize=20000'
                url = GeoRepository.GEO_REPOSITORY_URL.format(inventory, query_all)
                print('Info: caching {}'.format(inventory))
                response = requests.request("GET", url, headers=GeoRepository.HEADERS, timeout=30)
                if response.status_code in range(200, 300):
                    GeoRepository.__extract_all_items(inventory, path, response)
                else:
                    Logger.error_abort(GeoRepository.ERROR_MSG.format(url, str(response.text)))
            else:
                GeoRepository.GEO_REPOSITORY_INFO[inventory] = Constants.load_json(path)

    @staticmethod
    def create_path(geo_repository_type: str, code: str) -> str:
        return os.path.join(
            GeoRepository.LOCAL_CACHE, geo_repository_type, '{}.json'.format(code)
        )

    @staticmethod
    def create_url(geo_repository_type: str, code: str) -> str:
        return (
            GeoRepository.GEO_REPOSITORY_URL.format(
                geo_repository_type,
                '?keywords=[code]={}&page=0'
                '&includeDeprecated=true&includeWorld=true'.format(code),
            )
            if geo_repository_type in GeoRepository.GENERIC
            else GeoRepository.GEO_REPOSITORY_URL.format(geo_repository_type, code)
        )

    @staticmethod
    def get_last_change() -> dict:
        record = GeoRepository.__get_last_change_record()
        if not record:
            return {'Change Code': 'No Change Code',
                    'Change Name': 'No Change Name',
                    'Change Date': 'No Date',
                    'Change URL: ': 'No Change URL'}
        url = record.get('Links', [{'href': ''}])[0].get('href', '')
        code = record.get(GeoRepository.CODE_KEY)
        code = str(code) if code is not None else ''
        name = record.get('Name', '')
        date = record.get('RevisionDate', '')
        return {'Change Code': code,
                'Change Name': name,
                'Change Date': date,
                'Change URL ': url}

    @staticmethod
    def __get_last_change_record() -> dict:
        path = GeoRepository.create_path('LastChange', 'LastChange')
        if os.path.isfile(path):
            return Constants.load_json(path)
        # get first one to get the number of pages, pagesize=1
        # https://apps.epsg.org/api/v1/Change/?page=0&pageSize=1
        url = GeoRepository.GEO_REPOSITORY_URL.format('Change', '?page=0&pageSize=1')
        # get last one https://apps.epsg.org/api/v1/Change/?page={{TotalResults-1}}&pageSize=1
        guess = GeoRepository.__make_request(url, None)
        last_page = guess.get('TotalResults', 1) - 1  # first page is 0
        url = GeoRepository.GEO_REPOSITORY_URL.format('Change', '?page={}&pageSize=1'.format(last_page))
        last_change = GeoRepository.__make_request(url, None)
        records = last_change.get(GeoRepository.RESULTS, [])
        record = records[0] if records else {}
        Constants.save_json(path, record)
        return record

    @staticmethod
    def get_item(geo_repository_type: str, code: str) -> Union[dict, list, None]:
        if geo_repository_type in GeoRepository.GENERIC:
            for item in GeoRepository.GEO_REPOSITORY_INFO[geo_repository_type].get(GeoRepository.RESULTS, []):
                if str(item.get(GeoRepository.CODE_KEY)) == code:
                    return {GeoRepository.RESULTS: [item]}
        path = GeoRepository.create_path(geo_repository_type, code)
        if os.path.isfile(path):
            try:
                with open(path, "r", encoding=GeoRepository.UTF8) as text_file:
                    j_obj = json.load(text_file)
                return j_obj
            except json.decoder.JSONDecodeError as err:
                Logger.error_abort('Error loading JSON {}: {}.'.format(path, str(err)))
        else:
            url = GeoRepository.create_url(geo_repository_type, code)
            return GeoRepository.__make_request(url, path)

    @staticmethod
    def __make_request(url: str, cache_path: Union[str, None]) -> Union[dict, list, None]:
        try:
            response = requests.request("GET", url, headers=GeoRepository.HEADERS, timeout=20)
            if response.status_code in range(200, 300):
                return GeoRepository.__extract_one_item(cache_path, response)
            Logger.log_error_or_warning(GeoRepository.ERROR_MSG.format(url, str(response.text)))
            return None
        except requests.exceptions.RequestException as err:
            Logger.error_abort(GeoRepository.ERROR_MSG.format(url, str(err)))
        except json.decoder.JSONDecodeError as err:
            Logger.error_abort('Error decoding JSON {}: {}.'.format(url, str(err)))

    @staticmethod
    def __extract_one_item(path: Union[str, None], response: requests.Response) -> Union[dict, list]:
        j_obj = json.loads(response.text)
        if len(j_obj) > 0:
            if (
                    GeoRepository.RESULTS in j_obj
                    and len(j_obj[GeoRepository.RESULTS]) > 0
                    or GeoRepository.RESULTS not in j_obj
            ):
                GeoRepository.__save_json(path, j_obj)
            else:
                j_obj = {}
        return j_obj

    @staticmethod
    def __extract_all_items(inventory: str, path: Union[str, None], response: requests.Response) -> Union[dict, list]:
        j_obj = json.loads(response.text)
        if len(j_obj) > 0:
            if (
                    GeoRepository.RESULTS in j_obj
                    and len(j_obj[GeoRepository.RESULTS]) > 0
                    or GeoRepository.RESULTS not in j_obj
            ):
                GeoRepository.__save_json(path, j_obj)
            else:
                j_obj = {}
        GeoRepository.GEO_REPOSITORY_INFO[inventory] = j_obj
        return j_obj

    @staticmethod
    def __save_json(path: str, j_obj: dict):
        if path is None:
            return
        geo_repository_type = os.path.basename(os.path.dirname(path))
        if geo_repository_type == GeoRepository.CRS and not path.endswith(geo_repository_type + Constants.JSON):
            # this is a mystery: some items are not returned as part of the "get all" and need to be appended.
            GeoRepository.GEO_REPOSITORY_INFO[GeoRepository.CRS][GeoRepository.RESULTS].extend(
                j_obj[GeoRepository.RESULTS])
            path = os.path.join(os.path.dirname(path), geo_repository_type + Constants.JSON)
            j_obj = GeoRepository.GEO_REPOSITORY_INFO[GeoRepository.CRS]
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding=GeoRepository.UTF8) as text_file:
            json.dump(j_obj, text_file, indent=2)

    @staticmethod
    def get_crs(code: str) -> dict:
        generic = GeoRepository.get_item(GeoRepository.CRS, code)
        results = generic.get("Results", [])
        if len(results) > 0 and isinstance(results[0], dict):
            for result in results:  # there can be many results not matching the code we look for
                t = result.get('Type', None)
                if t in GeoRepository.TYPE_LOOKUP and result.get(GeoRepository.CODE_KEY, -1) == int(code):
                    t = GeoRepository.TYPE_LOOKUP[t]
                    return GeoRepository.get_item(t, code)
        return dict()

    @staticmethod
    def __determine_transformation_type(code: str) -> Union[str, None]:
        ct_types = [GeoRepository.TRF, GeoRepository.C_TRF]
        for ct_type in ct_types:
            for item in GeoRepository.GEO_REPOSITORY_INFO[ct_type].get(GeoRepository.RESULTS, []):
                if isinstance(item, dict) and (str(item.get(GeoRepository.CODE_KEY))) == code:
                    return ct_type
        return None

    @staticmethod
    def get_trf(code: str) -> dict:
        ct_type = GeoRepository.__determine_transformation_type(code)
        if ct_type is not None:
            return GeoRepository.get_item(ct_type, code)
        trf_item = GeoRepository.get_item(GeoRepository.TRF, code)
        if trf_item is None or len(trf_item) <= 0:
            trf_item = GeoRepository.get_item(GeoRepository.C_TRF, code)
        return trf_item

    @staticmethod
    def get_unit_for_cs_axis(cs_code: int) -> Tuple[Union[str, None], Union[str, None]]:
        h_symbol = None
        v_symbol = None
        coordinate_system = GeoRepository.get_item(GeoRepository.CS, str(cs_code))
        if isinstance(coordinate_system, dict):
            axes = coordinate_system.get('Axis')
            if len(axes) > 0:
                if len(axes) == 1:
                    v_symbol = GeoRepository.__get_axis_unit(axes[0])
                elif len(axes) == 2:
                    h_symbol = GeoRepository.__get_axis_unit(axes[0])
                elif len(axes) == 3:
                    h_symbol = GeoRepository.__get_axis_unit(axes[0])
                    v_symbol = GeoRepository.__get_axis_unit(axes[-1])
        return h_symbol, v_symbol

    @staticmethod
    def __get_axis_unit(axis: dict) -> Union[str, None]:
        symbol = None
        u = axis.get('Unit', dict()).get(GeoRepository.CODE_KEY)
        if u is not None:
            unit = GeoRepository.get_item('Unit', u)
            priority = {}
            aliases = unit.get('Alias', list())
            for alias in aliases:
                naming_system = alias.get('NamingSystem', dict()).get(GeoRepository.CODE_KEY, -1)
                if naming_system in [7302, 7306]:
                    priority[naming_system] = alias.get('Alias')
                symbol = alias.get('Alias')
            if priority:
                symbol = priority.get(7306, priority[7302])
        return symbol


class Wgs84Coordinates(object):

    @staticmethod
    def generate_geo_json(extent: Union[CoordinateReferenceSystem.PreferredExtent,
                                        CoordinateTransformation.PreferredExtent]) -> dict:
        geometry = Wgs84Coordinates.__polygon_from_extent(extent)
        return {
            "type": "FeatureCollection",
            "features": [
                {
                    "type": "Feature",
                    "properties": {},
                    "geometry": geometry
                }
            ]
        }

    @staticmethod
    def __polygon_from_extent(extent: Union[CoordinateReferenceSystem.PreferredExtent,
                                            CoordinateTransformation.PreferredExtent]) -> dict:
        bbox = SphericalBox2(
            Point2(extent.bounding_box_west_bound_longitude, extent.bounding_box_south_bound_latitude),
            Point2(extent.bounding_box_east_bound_longitude, extent.bounding_box_north_bound_latitude))
        return (
            Wgs84Coordinates.__multi_polygon(bbox)
            if bbox.wraps_right_left
            else Wgs84Coordinates.__polygon(bbox)
        )

    @staticmethod
    def __polygon(bbox: SphericalBox2) -> dict:
        return {
            "type": "Polygon",
            "coordinates": [
                [[bbox.bottom_left.X, bbox.bottom_left.Y],
                 [bbox.top_right.X, bbox.bottom_left.Y],
                 [bbox.top_right.X, bbox.top_right.Y],
                 [bbox.bottom_left.X, bbox.top_right.Y],
                 [bbox.bottom_left.X, bbox.bottom_left.Y]]
            ]
        }

    @staticmethod
    def __multi_polygon(bbox: SphericalBox2) -> dict:
        return {
            "type": "MultiPolygon",
            "coordinates": [[
                [[bbox.bottom_left.X, bbox.bottom_left.Y],
                 [180.0, bbox.bottom_left.Y],
                 [180.0, bbox.top_right.Y],
                 [bbox.bottom_left.X, bbox.top_right.Y],
                 [bbox.bottom_left.X, bbox.bottom_left.Y]],
                [[-180.0, bbox.bottom_left.Y],
                 [bbox.top_right.X, bbox.bottom_left.Y],
                 [bbox.top_right.X, bbox.top_right.Y],
                 [-180.0, bbox.top_right.Y],
                 [-180.0, bbox.bottom_left.Y]]
            ]]
        }


class EpsgManifestGenerator(object):
    #  Avoid conflict with the workbook-generated manifests - for the moment
    ROOT = os.path.dirname(__file__)
    REF_ROOT = os.path.dirname(os.path.dirname(ROOT))
    MANIFEST_KIND = 'osdu:wks:Manifest:1.0.0'
    OSDU_CRS_CT_CATALOG_XLS = 'CRS_CT_EBCRS_list_OSDU.xlsx'
    CRS_WB = [REF_ROOT, 'Authoring', 'CoordinateReferenceSystem.1.1.0.xlsx']
    CRS_MANIFEST = [ROOT, 'Manifests', 'reference-data', 'CoordinateReferenceSystem.1.1.0.json']
    TRF_WB = [REF_ROOT, 'Authoring', 'CoordinateTransformation.1.1.0.xlsx']
    TRF_MANIFEST = [ROOT, 'Manifests', 'reference-data', 'CoordinateTransformation.1.1.0.json']
    WKT_LOOKUP = [ROOT, 'EPSG', 'WKT_LookUp']
    CODE_SPACE = 'EPSG'
    CRS_KIND = '{}:reference-data--CoordinateReferenceSystem:1.1.0'.format(Constants.SCHEMA_AUTHORITY_SOURCE)
    TRF_KIND = '{}:reference-data--CoordinateTransformation:1.1.0'.format(Constants.SCHEMA_AUTHORITY_SOURCE)
    SEP = '::'
    TXT_AND_CODE_FMT = '{} [{}]'
    ID_FMT = '{}:{}::{}'
    ID_TRF_FMT = '{}::{}'
    ID_EB_FMT = '{}:{}::{}_{}::{}'
    PR_VERSION = 'PE_10_9_1'
    # property names
    NAME_KEY = 'Name'
    CODE_KEY = GeoRepository.CODE_KEY
    LATEST_VERSION_ID = '{}:'
    LAST_MODIFIED = datetime.datetime.utcnow().replace(hour=0, minute=0, second=0, microsecond=0)
    USAGE_REPORT = {'FromCT': 0, 'FromCRS': 0, 'Intersection': 0, 'Identical': 0, 'NoOverlap': 0}

    def __init__(self):
        parser = argparse.ArgumentParser(
            description="Given a an EPSG code or codes, create a late-bound CRS (only -crs defined) or "
                        "a transformation (only -trf defined) or an early-bound CRS, binding -trf to -crs."
                        "The GeoRepository url is defaulted to https://apps.epsg.org/api/v1/")
        parser.add_argument('-crs', type=str,
                            help='The EPSG code of the CRS',
                            default=None)
        parser.add_argument('-trf', help='The EPSG Code of the Transformation',
                            default=None)
        parser.add_argument('-ebcrsname', help='The name of the BoundCRS. Only meaningful if both -crs and -trf are '
                                               'set. Default: BoundCRS name is set according to EPSG recommendation.',
                            default=None)
        parser.add_argument('-code_space', help='The Code space for non-EPSG data',
                            default='OSDU')
        parser.add_argument('-url', help='The url to the GeoRepository API (including a trailing "/").',
                            default='https://apps.epsg.org/api/v1/')
        parser.add_argument('-source', help='the absolute path to the standard workbook with geospatial definitions. '
                                            'Only active without -crs and/or -trf options.'
                                            'Default: CRS_CT_EBCRS_list_OSDU.xlsx',
                            default=self.OSDU_CRS_CT_CATALOG_XLS)
        parser.add_argument('-check', help='Cross-check catalog content against the desired catalog. '
                                           'Only active without -crs and/or -trf options. Default False.',
                            action='store_true', default=False)
        parser.add_argument('-workbook', help='Transfer definitions to the workbook, default False.',
                            action='store_true', default=False)
        parser.add_argument('-start_from', help='Skip this number of rows '
                                                '(the count combines CRS, CT, BoundCRS sheet rows).',
                            type=int, default=0)
        parser.add_argument('-save_after', help='Records get merged; save after N created records.',
                            type=int, default=25)
        self.total = 0
        self.count = 0
        self.processed_rows = 0
        self.chunk_count = 0
        arguments = parser.parse_args()
        self.eb_crs_name = arguments.ebcrsname
        self.esri = EsriWkt.EsriWkt()
        if arguments.check:
            self.__parse_epsg_wkt_workbook()
            self.__create_validation_dataset()
        self.desired_catalog = DesiredCatalog(self.__set_crs_list(arguments.source), self.esri)
        self.units = UnitOfMeasures()
        GeoRepository.set_url(arguments.url)
        self.non_std_code_space = arguments.code_space
        self.crs_catalog = self.__load_crs_manifest()
        self.trf_catalog = self.__load_trf_manifest()
        self.save_after = arguments.save_after
        self.start_from = arguments.start_from
        if arguments.crs is None and arguments.trf is None:
            if arguments.check:
                self.__check_against_desired_catalog()
            else:
                self.LAST_MODIFIED = DesiredCatalog.LAST_MODIFIED
                self.__process_desired_catalog()
        else:
            self.crs = arguments.crs
            self.trf = arguments.trf
            if self.crs:
                self.total += 1
            if self.trf:
                self.total += 1
            if self.crs and self.trf:
                self.total += 1
            self.__process_one_crs_or_ct(self.eb_crs_name)
            self.__save_crs_manifest()  # save any unsaved changes
            self.__save_trf_manifest()  # save any unsaved changes
        if arguments.workbook:
            self.__transfer_to_crs_workbook()
            self.__transfer_to_trf_workbook()
        self.__report_last_change()
        # print(json.dumps(self.USAGE_REPORT, indent=2))

    def __create_validation_dataset(self):
        r_path = os.path.join(*EpsgManifestGenerator.WKT_LOOKUP, 'ExpectedResults.json')
        path = os.path.join(*EpsgManifestGenerator.WKT_LOOKUP, 'CRS_CT_list.json')
        validation_info = []
        epsg_wkts = {}
        for item in Constants.load_json(path):
            code = item['code']
            if code not in epsg_wkts:
                epsg_wkts[code] = item
            else:
                print('ooops')
        internal_manifest_path = [EpsgManifestGenerator.ROOT, Constants.MANIFESTS,
                                  Constants.REF_DATA]
        path = os.path.join(*internal_manifest_path, 'CoordinateReferenceSystem.1.1.0.json')
        records = Constants.load_json(path).get(Constants.REFERENCE_DATA)
        path = os.path.join(*internal_manifest_path, 'CoordinateTransformation.1.1.0.json')
        records.extend(Constants.load_json(path).get(Constants.REFERENCE_DATA))
        results = Constants.load_json(r_path)
        for record in records:
            data = record['data']
            item_type = data.get('CoordinateReferenceSystemType', 'Transformation')
            code = data['Code']
            kind = data.get('Kind', '')
            name = data['Name']
            if item_type == 'BoundCRS' or code not in epsg_wkts or kind in ['geocentric', 'geographic 3D']:
                continue
            longitude, latitude = self.__center_point(data['PreferredUsage']['Extent'])
            epsg_wkt = epsg_wkts[code]
            esri_wkt = self.__get_esri_wkt(item_type, code)
            one = {'code': code, 'name': name,
                   'epsg_wkt': epsg_wkt['wkt'], 'esri_wkt': esri_wkt,
                   'longitude': longitude, 'latitude': latitude}
            if code in results:
                x = results[code][0]
                y = results[code][1]
                if esri_wkt.startswith('GEOGTRAN'):
                    one['to_longitude'] = x
                    one['to_latitude'] = y
                else:
                    one['to_x'] = x
                    one['to_y'] = y
            validation_info.append(one)
        Constants.save_json(os.path.join(*EpsgManifestGenerator.WKT_LOOKUP, 'Validation.json'), validation_info)

    def __get_esri_wkt(self, item_type: str, code: str) -> Union[str, None]:
        if item_type == 'Transformation':
            return self.esri.LOOKUP_TRF.get(code, {}).get('wkt')
        return self.esri.LOOKUP_CRS.get(code, {}).get('wkt')

    @staticmethod
    def __center_point(extent: dict) -> Tuple[float, float]:
        longitude = 0.5 * (extent['BoundingBoxEastBoundLongitude'] + extent['BoundingBoxWestBoundLongitude'])
        latitude = 0.5 * (extent['BoundingBoxNorthBoundLatitude'] + extent['BoundingBoxSouthBoundLatitude'])
        if extent['BoundingBoxEastBoundLongitude'] < extent['BoundingBoxWestBoundLongitude']:
            print('Anti-meridian box found for {}'.format(extent.get('Name', '?')))
            longitude = 0.5 * (extent['BoundingBoxEastBoundLongitude'] + 360 + extent['BoundingBoxWestBoundLongitude'])
            if longitude >= 360:
                longitude -= 360
        return longitude, latitude

    def __parse_epsg_wkt_workbook(self):
        path = os.path.join(*EpsgManifestGenerator.WKT_LOOKUP, 'CRS_CT_list.xlsx')
        items = []
        wb = openpyxl.load_workbook(filename=path, data_only=True)
        for sheet_name in wb.sheetnames:
            sheet = wb[sheet_name]
            for row in sheet:
                code = ''
                wkt = ''
                for i, cell in enumerate(row):
                    v = str(str(cell.value).strip())
                    if i == 0:
                        code = v
                    elif i == 1:
                        wkt = v
                    else:
                        break
                if wkt != '' and code != '':
                    items.append({'code': code, 'wkt': wkt})
        Constants.save_json(os.path.join(*EpsgManifestGenerator.WKT_LOOKUP, 'CRS_CT_list.json'), items)

    def __process_desired_catalog(self):
        self.total = self.desired_catalog.total_count
        self.__create_desired_crs_s(GeoRepository.GEO_CRS_2D)
        self.__create_desired_crs_s()
        self.__create_desired_trf_s()
        self.__create_desired_eb_crs_s()
        self.__save_crs_manifest()  # save any cached changes'
        self.__save_trf_manifest()  # save any cached changes

    def __create_desired_crs_s(self, kind=''):
        self.trf = None
        for item in self.desired_catalog.crs_s:
            if self.__skip_this():
                continue
            if item.kind() is not None and item.code() is not None:
                self.crs = None
                if item.kind() == kind or item.kind() != kind == '':
                    self.crs = item.code()
                    self.__process_one_crs_or_ct()

    def __create_desired_trf_s(self):
        self.crs = None
        for item in self.desired_catalog.trf_s:
            if self.__skip_this():
                continue
            if item.code() is not None:
                self.trf = item.code()
                self.__process_one_crs_or_ct()

    def __create_desired_eb_crs_s(self):
        self.crs = None
        for item in self.desired_catalog.ebc_s:
            if self.__skip_this():
                continue
            if item.eb_crs_code() is not None and item.eb_trf_code() is not None:
                self.crs = item.eb_crs_code()
                self.trf = item.eb_trf_code()
                self.__process_one_crs_or_ct(item.eb_crs_name())

    def __is_crs_based_on_wgs_84(self) -> bool:
        crs, crs_id = self.__look_up_crs(self.crs)
        if crs:
            return crs.base_crs is not None and crs.base_crs.authority_code.code == 4326
        return False

    def __skip_this(self) -> bool:
        self.processed_rows += 1
        return self.processed_rows <= self.start_from

    def __process_one_crs_or_ct(self, override_name=None):
        lb_crs = ''
        if self.crs is not None:
            lb_crs = self.__create_lb_crs(self.crs)
            self.count += 1
            print('Created CRS {} of {}: "{}"'.format(self.count, self.total, self.__get_catalog_item_name(lb_crs)))
        if self.trf is not None and not self.__is_crs_based_on_wgs_84():
            self.count += 1
            trf = self.__create_trf(self.trf)
            print('Created TRF {} of {}: "{}"'.format(self.count, self.total, self.__get_catalog_item_name(trf)))
        if self.crs is not None and self.trf is not None:
            self.count += 1
            eb = self.__create_bound_crs(override_name)
            print('Created BoundCRS {} of {}: "{}'.format(self.count, self.total, self.__get_catalog_item_name(eb)))
        if self.crs is not None or self.trf is not None:
            self.chunk_count += 1
            if self.chunk_count >= self.save_after:
                self.chunk_count = 0
                self.__save_crs_manifest()
                self.__save_trf_manifest()

    def __transfer_to_crs_workbook(self):
        path = os.path.join(*self.CRS_WB)
        wrw = WorkbookReaderWriter(path)
        if wrw.is_ok:
            for item in self.crs_catalog.values():
                crs = item.get('data')
                if isinstance(crs, CoordinateReferenceSystem.CoordinateReferenceSystem):
                    crs = CoordinateReferenceSystem.coordinate_reference_system_to_dict(crs)
                context = []
                record = {}
                self.__fill_one_record(context, crs, record)
                wrw.add_record(record)
            wrw.save_wb()

    def __transfer_to_trf_workbook(self):
        path = os.path.join(*self.TRF_WB)
        wrw = WorkbookReaderWriter(path)
        if wrw.is_ok:
            for item in self.trf_catalog.values():
                trf = item.get('data')
                if isinstance(trf, CoordinateTransformation.CoordinateTransformation):
                    trf = CoordinateTransformation.coordinate_transformation_to_dict(trf)
                context = []
                record = {}
                self.__fill_one_record(context, trf, record)
                wrw.add_record(record)
            wrw.save_wb()

    @staticmethod
    def __fill_one_record(context: list, data: Union[list, dict], record: dict):
        if isinstance(data, dict):
            for key, value in data.items():
                ctx = copy.deepcopy(context)
                if isinstance(value, list):
                    ctx.append(f'{key}[]')
                else:
                    ctx.append(key)
                EpsgManifestGenerator.__fill_one_record(ctx, value, record)
        elif isinstance(data, list):
            for one in data:
                EpsgManifestGenerator.__fill_one_record(context, one, record)
        elif data is not None:
            k = '.'.join(context)
            EpsgManifestGenerator.__set_record_value(record, k, data)

    @staticmethod
    def __set_record_value(record: dict, key: str, value):
        if '[]' in key:  # this is an array, add values
            prv = record.get(key)
            to_append = list() if prv is None else json.loads(prv)
            to_append.append(value)
            record[key] = json.dumps(to_append)
        else:
            record[key] = value

    def __get_catalog_item_name(self, cat_id: str) -> str:
        return record.name if (record := self.__catalog_look_up(cat_id)) else 'error'

    @staticmethod
    def __load_crs_manifest() -> dict:
        result = {}
        path = os.path.join(*EpsgManifestGenerator.CRS_MANIFEST)
        if os.path.isfile(path):
            with open(path, "r", encoding=GeoRepository.UTF8) as text_file:
                j_obj = json.load(text_file)
            if 'ReferenceData' in j_obj:
                j_obj = j_obj['ReferenceData']
            for item in j_obj:
                record = item
                crs = CoordinateReferenceSystem.coordinate_reference_system_from_dict(item['data'])
                record['data'] = crs
                result[crs.id] = record
        return result

    @staticmethod
    def __load_trf_manifest() -> dict:
        result = {}
        path = os.path.join(*EpsgManifestGenerator.TRF_MANIFEST)
        if os.path.isfile(path):
            with open(path, "r", encoding=GeoRepository.UTF8) as text_file:
                j_obj = json.load(text_file)
            if 'ReferenceData' in j_obj:
                j_obj = j_obj['ReferenceData']
            for item in j_obj:
                record = item
                trf = CoordinateTransformation.coordinate_transformation_from_dict(item['data'])
                record['data'] = trf
                result[trf.trf_id] = record
        return result

    def __save_crs_manifest(self):
        crs_list = []
        for key in self.crs_catalog.keys():
            record = self.crs_catalog[key]
            if not isinstance(record['data'], dict):
                crs = CoordinateReferenceSystem.coordinate_reference_system_to_dict(record['data'])
            else:
                crs = record['data']
            record['data'] = crs
            crs_list.append(record)
        path = os.path.join(*EpsgManifestGenerator.CRS_MANIFEST)
        self.__clean_and_save_manifest(crs_list, path)

    def __save_trf_manifest(self):
        trf_list = []
        for key in self.trf_catalog.keys():
            record = self.trf_catalog[str(key)]
            if not isinstance(record['data'], dict):
                trf = CoordinateTransformation.coordinate_transformation_to_dict(record['data'])
            else:
                trf = record['data']
            record['data'] = trf
            trf_list.append(record)
        path = os.path.join(*EpsgManifestGenerator.TRF_MANIFEST)
        self.__clean_and_save_manifest(trf_list, path)

    def __look_up_crs(self, code: str) -> Tuple[Union[CoordinateReferenceSystem.CoordinateReferenceSystem, None],
                                                Union[str, None]]:
        for key in self.crs_catalog.keys():
            if key.split(self.SEP)[-1] == code:
                record = self.crs_catalog[key]
                return record.get('data'), record.get('id')
        return None, None

    def __look_up_trf(self, code: str) -> Tuple[Union[CoordinateTransformation.CoordinateTransformation,
                                                      CoordinateTransformation.ConcatenatedTransformation, None],
                                                Union[str, None]]:
        for key in self.trf_catalog.keys():
            if key.split(self.SEP)[-1] == code:
                record = self.trf_catalog[key]
                return record.get('data'), record.get('id')
        return None, None

    def __look_up_eb_crs(self, c_code: str,
                         t_code: str) -> Tuple[Union[CoordinateReferenceSystem.CoordinateReferenceSystem, None],
                                               Union[str, None]]:
        for key, record in self.crs_catalog.items():
            if record['data'].coordinate_reference_system_type.value == \
                    CoordinateReferenceSystem.CRSType.BOUND_CRS.value:
                c_c = str(record['data'].source_crs.authority_code.code)
                t_c = str(record['data'].transformation.authority_code.code)
                if c_c == c_code and t_c == t_code:
                    return record.get('data'), record.get('id')
        crs, crs_id = self.__look_up_crs(c_code)
        if (
                crs
                and crs_id
                and (
                crs.code == '4326'
                or (
                        crs.base_crs
                        and str(crs.base_crs.authority_code.code) == '4326'
                )
        )
        ):
            return crs, crs_id
        return None, None

    @staticmethod
    def __clean_and_save_manifest(item_list: list, path: str):
        item_list = Cleaner.clean_nones(item_list)
        if len(item_list) > 0:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding=GeoRepository.UTF8) as text_file:
                j_obj = {'kind': EpsgManifestGenerator.MANIFEST_KIND, 'ReferenceData': item_list}
                json.dump(j_obj, text_file, indent=2, sort_keys=False)

    @staticmethod
    def __create_manifest_record(kind: str, identity: str, data: CoordinateReferenceSystem) -> dict:
        et = kind.split(':')[2].split('.')[-1]
        return {
            'id': '{}:{}:{}'.format(Constants.SRN_NAMESPACE_PREFIX, et, identity),
            'kind': kind,
            'acl': Constants.ACL,
            'legal': Constants.LEGAL,
            'data': data
        }

    def __create_bound_crs(self, override_name: str):
        crs, crs_id = self.__look_up_crs(self.crs)
        trf, trf_id = self.__look_up_trf(self.trf)
        if crs is None or trf is None:
            Logger.log_error_or_warning('Problems with BoundCRS {} {}'.format(self.crs, self.trf))
            return 'No id'
        data = CoordinateReferenceSystem.CoordinateReferenceSystem()
        code = crs.code_as_number * 1000 + trf.variant
        data.code = str(code)
        data.code_as_number = code
        data.source_crs = self.__extract_crs(crs, CoordinateReferenceSystem.SourceCRS(), crs_id)
        data.transformation = self.__extract_b_crs_trf(trf, trf_id)
        data.kind = 'Bound{}'.format(self.__kind_to_id(crs.kind))
        data.coordinate_reference_system_type = CoordinateReferenceSystem.CRSType.BOUND_CRS
        data.id = self.ID_EB_FMT.format(data.kind,
                                        data.source_crs.authority_code.authority,
                                        data.source_crs.authority_code.code,
                                        data.transformation.authority_code.authority,
                                        data.transformation.authority_code.code)
        data.name = override_name if override_name is not None and \
                                     len(override_name.strip()) > 0 else self.__create_eb_name(crs, trf)
        record = self.__create_manifest_record(self.CRS_KIND, data.id, data)
        # borrow from crs:
        data.coordinate_system = crs.coordinate_system
        data.projection = crs.projection
        data.base_crs = crs.base_crs
        data.preferred_usage = self.__compute_preferred_usage(crs, trf)
        data.persistable_reference = self.__create_eb_pr(data)
        if data.preferred_usage:
            data.wgs84_coordinates = Wgs84Coordinates.generate_geo_json(data.preferred_usage.extent)
        data.revision_date = self.LAST_MODIFIED
        if data.preferred_usage:
            data.usages = self.__preferred_usage_to_usages(data.preferred_usage)
        self.crs_catalog[data.id] = record
        return record.get('id')

    def __create_eb_name(self,
                         crs: CoordinateReferenceSystem.CoordinateReferenceSystem,
                         trf: CoordinateTransformation.CoordinateTransformation) -> str:
        trf_version = trf.coord_tfm_version
        if crs.coordinate_reference_system_type.value == 'ProjectedCRS':
            geo_name = crs.base_crs.name
            op_name = crs.projection.name
            return '{} * {} / {} [{},{}]'.format(
                geo_name, trf_version, op_name, self.crs, self.trf
            )
        else:
            geo_name = crs.name
            return '{} * {} [{},{}]'.format(geo_name, trf_version, self.crs, self.trf)

    @staticmethod
    def __preferred_usage_to_usages(pu: CoordinateReferenceSystem.PreferredUsage) -> \
            List[CoordinateReferenceSystem.Usage]:
        as_dict = pu.to_dict()
        usage = CoordinateReferenceSystem.Usage.from_dict(as_dict)
        return [usage]

    @staticmethod
    def __compute_preferred_usage(crs: CoordinateReferenceSystem.CoordinateReferenceSystem,
                                  trf: CoordinateTransformation.CoordinateTransformation) -> \
            Union[CoordinateReferenceSystem.PreferredUsage, None]:
        result = None
        u_1 = crs.preferred_usage
        u_2 = trf.preferred_usage
        try:
            e_1 = u_1.extent
            e_2 = u_2.extent
            sb_1 = SphericalBox2(Point2(e_1.bounding_box_west_bound_longitude, e_1.bounding_box_south_bound_latitude),
                                 Point2(e_1.bounding_box_east_bound_longitude, e_1.bounding_box_north_bound_latitude))
            sb_2 = SphericalBox2(Point2(e_2.bounding_box_west_bound_longitude, e_2.bounding_box_south_bound_latitude),
                                 Point2(e_2.bounding_box_east_bound_longitude, e_2.bounding_box_north_bound_latitude))
            bb = sb_1.intersect(sb_2)
            result = EpsgManifestGenerator.__merged_usage_bound_crs(u_1, u_2, sb_1, sb_2, bb)
        except Exception:
            Logger.log_error_or_warning('Error: Extent computation for BoundCRS failed {}'.format(crs.id))
        return result

    @staticmethod
    def __usage_ext_to_preferred_ext(ext: CoordinateReferenceSystem.Extent) -> \
            CoordinateReferenceSystem.PreferredExtent:
        return CoordinateReferenceSystem.PreferredExtent.from_dict(ext.to_dict())

    @staticmethod
    def __merged_usage_bound_crs(u_1, u_2, sb_1: SphericalBox2, sb_2: SphericalBox2, bb: SphericalBox2):
        e_1 = u_1.extent
        e_2 = u_2.extent
        if bb is None or bb.is_degenerate():
            ext = EpsgManifestGenerator.__usage_ext_to_preferred_ext(e_1)
            name = str(u_1.name) + ' (from coordinate reference system, no overlap with transformation)'
            EpsgManifestGenerator.USAGE_REPORT['NoOverlap'] = EpsgManifestGenerator.USAGE_REPORT['NoOverlap'] + 1
        elif sb_1.includes_this(sb_2) and sb_2.includes_this(sb_1):
            ext = EpsgManifestGenerator.__usage_ext_to_preferred_ext(e_1)
            name = str(u_1.name) + ' (from coordinate reference system (same extent as transformation))'
            EpsgManifestGenerator.USAGE_REPORT['Identical'] = EpsgManifestGenerator.USAGE_REPORT['Identical'] + 1
        elif sb_1.includes_this(sb_2):  # sb_2 is enclosed in sb_1, no merge: take extent from u_2
            ext = EpsgManifestGenerator.__usage_ext_to_preferred_ext(e_2)
            name = u_2.name + ' (from bound transformation)'
            EpsgManifestGenerator.USAGE_REPORT['FromCT'] = EpsgManifestGenerator.USAGE_REPORT['FromCT'] + 1
        elif sb_2.includes_this(sb_1):  # sb_1 is enclosed in sb_2, no merge: take extent from u_1
            ext = EpsgManifestGenerator.__usage_ext_to_preferred_ext(e_1)
            name = str(u_1.name) + ' (from coordinate reference system)'
            EpsgManifestGenerator.USAGE_REPORT['FromCRS'] = EpsgManifestGenerator.USAGE_REPORT['FromCRS'] + 1
        else:  # take the intersection and create merged data.
            EpsgManifestGenerator.USAGE_REPORT['Intersection'] = EpsgManifestGenerator.USAGE_REPORT['Intersection'] + 1
            ext = CoordinateReferenceSystem.PreferredExtent()
            ext.bounding_box_west_bound_longitude = bb.bottom_left.X
            ext.bounding_box_south_bound_latitude = bb.bottom_left.Y
            ext.bounding_box_east_bound_longitude = bb.top_right.X
            ext.bounding_box_north_bound_latitude = bb.top_right.Y
            intersection = "{} intersection between CRS and CT '{}' (CRS) and '{}' (CT) [{},{}]"
            ext.name = intersection.format('Extent',
                                           str(e_1.name), str(e_2.name),
                                           e_1.authority_code.code, e_2.authority_code.code)
            ext.description = intersection.format('Description',
                                                  str(e_1.description), str(e_2.description),
                                                  e_1.authority_code.code, e_2.authority_code.code)
            name = intersection.format('Usage', str(u_1.name), str(u_2.name),
                                       u_1.authority_code.code, u_2.authority_code.code)
        result = CoordinateReferenceSystem.PreferredUsage()
        result.extent = ext
        result.name = name
        result.scope = u_1.scope  # always take the scope from the CRS
        return result

    @staticmethod
    def __kind_to_id(kind: str) -> str:
        n_parts = [part.title() for part in kind.split(' ')]
        return ''.join(n_parts).replace('Dynamic', '')  # skip Dynamic prefix

    def __create_lb_crs(self, code: str) -> str:
        item_id = ''
        crs = GeoRepository.get_crs(code)
        if len(crs) > 0:
            data = CoordinateReferenceSystem.coordinate_reference_system_from_dict(dict())
            data.code = code
            data.code_as_number = int(code)
            data.code_space = crs.get('DataSource', self.CODE_SPACE)
            t = GeoRepository.ENUM_LOOKUP[crs['Kind']]
            id_part = self.__kind_to_id(crs['Kind'])
            data.coordinate_reference_system_type = t
            data.id = self.ID_FMT.format(id_part, self.CODE_SPACE, code)
            data.name = crs.get(EpsgManifestGenerator.NAME_KEY)
            data.datum = self.__extract_datum(crs.get('Datum'))
            data.kind = crs.get('Kind')
            data.code_as_number = crs.get('Code')
            data.base_crs = self.__extract_crs_from_dict(crs.get('BaseCoordRefSystem'),
                                                         CoordinateReferenceSystem.BaseCRS())
            data.projection = self.__extract_projection(crs.get('Projection'))
            rd = crs.get('RevisionDate')
            data.revision_date = datetime.datetime.fromisoformat(rd)
            data.description = crs.get('Remark')
            data.datum_ensemble = self.__extract_datum_ensemble(crs.get('DatumEnsemble'))
            if 'Usage' in crs:
                self.__extract_usage(crs, data)
            data.coordinate_system = self.__extract_coordinate_system(crs.get('CoordSys'))
            cs_code = data.coordinate_system.authority_code.code
            horizontal_unit_symbol, vertical_unit_symbol = GeoRepository.get_unit_for_cs_axis(cs_code)
            data.coordinate_system.horizontal_axis_unit_id = self.__latest_version(
                self.units.look_up_id(horizontal_unit_symbol))
            data.coordinate_system.vertical_axis_unit_id = self.__latest_version(
                self.units.look_up_id(vertical_unit_symbol))
            data.persistable_reference = self.__create_lb_pr(code)
            if self.__is_this_item_deprecated(code, crs.get('Deprecations'), GeoRepository.CRS):
                data.inactive_indicator = True
            record = self.__create_manifest_record(self.CRS_KIND, data.id, data)
            self.crs_catalog[data.id] = record
            item_id = record.get('id')
        return item_id

    @staticmethod
    def __is_this_item_deprecated(code: str, deprecations: list, item_type: Union[str, None]) -> bool:
        """CRSs have a common query (via item_type==CoordRefSystem)
        while Transformation and ConcatenatedOperation have not."""
        if item_type is not None:  # The CoordRefSystem case
            generic = GeoRepository.get_item(item_type, code).get(GeoRepository.RESULTS, [{'Deprecated': True}])[0]
            return generic.get('Deprecated', True)
        return len(deprecations) > 0 and all(
            str(dep.get('ReplacedBy', {}).get('Code', -1)) != code
            for dep in deprecations
        )

    def __create_trf(self, code: str) -> str:
        item_id = ''
        trf = GeoRepository.get_trf(code)
        if trf and len(trf) > 0:
            data = CoordinateTransformation.coordinate_transformation_from_dict(dict())
            data.name = trf.get(self.NAME_KEY)
            data.code = code
            data.code_as_number = int(code)
            data.variant = trf.get('Variant')
            data.code_space = trf.get('DataSource', self.CODE_SPACE)
            data.concatenated_transformations = self.__extract_concatenated_transformations(
                trf.get('CoordOperations'))
            data.method = self.__extract_trf_method(trf.get('TransformationMethod'))
            t = CoordinateTransformation.CTType.TRANSFORMATION  # 'Transformation'
            if data.concatenated_transformations is not None:
                t = CoordinateTransformation.CTType.CONCATENATED_OPERATION  # 'ConcatenatedTransformation'
            data.coordinate_transformation_type = t
            data.trf_id = self.ID_TRF_FMT.format(self.CODE_SPACE, code)
            rd = trf.get('RevisionDate')
            data.revision_date = datetime.datetime.fromisoformat(rd)
            data.source_crs = self.__extract_crs_from_dict(trf.get('SourceCrs'), CoordinateTransformation.SourceCRS())
            data.target_crs = self.__extract_crs_from_dict(trf.get('TargetCrs'), CoordinateTransformation.TargetCRS())
            if 'Usage' in trf:
                self.__extract_usage(trf, data)
            data.coord_tfm_version = trf.get('CoordTfmVersion')
            data.method = self.__extract_trf_method(trf.get('Method'))
            data.accuracy = trf.get('Accuracy')
            data.persistable_reference = self.__create_s_trf_pr(code, data)
            if self.__is_this_item_deprecated(code, trf.get('Deprecations'), None):
                data.inactive_indicator = True
            record = self.__create_manifest_record(self.TRF_KIND, data.trf_id, data)
            self.trf_catalog[str(data.trf_id)] = record
            item_id = record.get('id')
        return item_id

    def __extract_concatenated_transformations(self, cts: Union[dict, None]) -> Union[list, None]:
        result = None
        if cts is not None:
            result = []
            for ct in cts:
                code = ct.get('Code')
                if code is not None:
                    t = self.__extract_trf_from_dict(ct)
                    if t is not None:
                        result.append(t)
        return result

    @staticmethod
    def __extract_crs(crs_in: Union[CoordinateReferenceSystem.CoordinateReferenceSystem, None],
                      target_type: Union[CoordinateReferenceSystem.BaseCRS,
                                         CoordinateTransformation.SourceCRS,
                                         CoordinateTransformation.TargetCRS],
                      crs_id: Union[str, None]) \
            -> Union[CoordinateReferenceSystem.BaseCRS,
                     CoordinateTransformation.SourceCRS,
                     CoordinateTransformation.TargetCRS, None]:
        crs = None
        if crs_in is not None and crs_id is not None:
            _crs_id = crs_id
            if not _crs_id.endswith(':'):
                _crs_id += ':'
            crs = target_type
            code = crs_in.code
            if isinstance(target_type, CoordinateReferenceSystem.BaseCRS):
                family = CoordinateReferenceSystem
                ac_constructor = family.BaseCRSAuthorityCode
                crs.base_crsid = _crs_id
            elif isinstance(target_type, CoordinateReferenceSystem.SourceCRS):
                family = CoordinateReferenceSystem
                ac_constructor = family.SourceCRSAuthorityCode
                crs.source_crsid = _crs_id
            elif isinstance(target_type, CoordinateTransformation.SourceCRS):
                family = CoordinateTransformation
                ac_constructor = family.SourceCRSAuthorityCode
                crs.source_crsid = _crs_id
            else:
                family = CoordinateTransformation
                ac_constructor = family.TargetCRSAuthorityCode
                crs.target_crsid = _crs_id
            crs.authority_code = ac_constructor()
            crs.authority_code.code = int(code)
            crs.authority_code.authority = EpsgManifestGenerator.CODE_SPACE
            crs.name = crs_in.name
        return crs

    def __extract_b_crs_trf(self,
                            trf_in: Union[CoordinateTransformation.CoordinateTransformation,
                                          CoordinateTransformation.ConcatenatedTransformation],
                            trf_id: Union[str, None]) -> \
            Union[CoordinateTransformation.ConcatenatedTransformation, None]:
        trf = None
        if trf_in is not None and trf_id is not None:
            trf = CoordinateReferenceSystem.BoundTransformation()
            trf.authority_code = CoordinateReferenceSystem.TransformationAuthorityCode()
            trf.authority_code.code = int(trf_in.code)
            trf.authority_code.authority = trf_in.code_space
            trf.name = trf_in.name
            if trf_id is not None:
                trf.transformation_id = self.__latest_version(trf_id)
        return trf

    def __extract_crs_from_dict(
            self, crs_in: Union[dict, None], target_type: Union[CoordinateReferenceSystem.BaseCRS,
                                                                CoordinateTransformation.SourceCRS,
                                                                CoordinateTransformation.TargetCRS]) \
            -> Union[CoordinateReferenceSystem.BaseCRS,
                     CoordinateTransformation.SourceCRS,
                     CoordinateTransformation.TargetCRS, None]:
        crs = None
        if crs_in is not None:
            crs = target_type
            code = crs_in.get(EpsgManifestGenerator.CODE_KEY)
            crs_id = self.__latest_version(self.__create_lb_crs(str(code)))
            if isinstance(target_type, CoordinateReferenceSystem.BaseCRS):
                family = CoordinateReferenceSystem
                ac_constructor = family.BaseCRSAuthorityCode
                crs.base_crsid = crs_id
            elif isinstance(target_type, CoordinateTransformation.SourceCRS):
                family = CoordinateTransformation
                ac_constructor = family.SourceCRSAuthorityCode
                crs.source_crsid = crs_id
            else:
                family = CoordinateTransformation
                ac_constructor = family.TargetCRSAuthorityCode
                crs.target_crsid = crs_id
            crs.authority_code = ac_constructor()
            crs.authority_code.code = code
            crs.authority_code.authority = EpsgManifestGenerator.CODE_SPACE
            crs.name = crs_in.get(EpsgManifestGenerator.NAME_KEY)
        return crs

    def __extract_trf_from_dict(self, trf_in: Union[dict, None]) -> \
            Union[CoordinateTransformation.ConcatenatedTransformation, None]:
        trf = None
        if trf_in is not None:
            trf = CoordinateTransformation.ConcatenatedTransformation()
            trf.authority_code = CoordinateTransformation.ConcatenatedTransformationAuthorityCode()
            code = trf_in.get(EpsgManifestGenerator.CODE_KEY)
            trf.authority_code.code = code
            trf.authority_code.authority = EpsgManifestGenerator.CODE_SPACE
            trf.name = trf_in.get(EpsgManifestGenerator.NAME_KEY)
            if code is not None:
                trf.transformation_id = self.__latest_version(self.__create_trf(str(code)))
        return trf

    @staticmethod
    def __extract_projection(prj_in: Union[dict, None]) -> Union[CoordinateReferenceSystem.Projection, None]:
        prj = None
        if prj_in is not None:
            prj = CoordinateReferenceSystem.Projection()
            prj.authority_code = CoordinateReferenceSystem.ProjectionOperationAuthorityCode()
            prj.authority_code.code = prj_in.get(EpsgManifestGenerator.CODE_KEY)
            prj.authority_code.authority = EpsgManifestGenerator.CODE_SPACE
            prj.name = prj_in.get(EpsgManifestGenerator.NAME_KEY)
        return prj

    def __extract_coordinate_system(self, cs: Union[dict, None]) -> \
            Union[CoordinateReferenceSystem.CoordinateSystem, None]:
        c_sys = None
        if cs is not None and len(cs) > 0:
            c_sys = CoordinateReferenceSystem.CoordinateSystem()
            c_sys.authority_code = CoordinateReferenceSystem.CoordinateSystemAuthorityCode()
            c_sys.authority_code.code = cs.get(EpsgManifestGenerator.CODE_KEY)
            c_sys.authority_code.authority = self.CODE_SPACE
            c_sys.name = cs.get(EpsgManifestGenerator.NAME_KEY)
        return c_sys

    def __extract_usage(self, geo_item: dict,
                        target_object: Union[
                            CoordinateReferenceSystem.CoordinateReferenceSystem,
                            CoordinateTransformation.CoordinateTransformation,
                            CoordinateTransformation.ConcatenatedTransformation]):
        if isinstance(target_object, CoordinateReferenceSystem.CoordinateReferenceSystem):
            family = CoordinateReferenceSystem
        elif isinstance(
                target_object,
                (
                        CoordinateTransformation.CoordinateTransformation,
                        CoordinateTransformation.ConcatenatedTransformation,
                ),
        ):
            family = CoordinateTransformation
        else:
            return
        preferred = None
        usages = []
        for u in geo_item.get('Usage', list()):
            usage = family.Usage()
            usage.name = u.get(EpsgManifestGenerator.NAME_KEY)
            usage.authority_code = family.UsageAuthorityCode()
            usage.authority_code.code = u.get(EpsgManifestGenerator.CODE_KEY)
            usage.authority_code.authority = self.CODE_SPACE
            usage.scope = family.Scope()
            usage.scope.authority_code = family.ScopeAuthorityCode()
            usage.scope.authority_code.code = u.get('Scope', dict()).get(EpsgManifestGenerator.CODE_KEY)
            usage.scope.authority_code.authority = self.CODE_SPACE
            usage.scope.name = u.get('Scope', dict()).get(EpsgManifestGenerator.NAME_KEY)
            usage.extent = self.__extract_extent(u.get('Extent'), family)
            if preferred is None:
                preferred = usage
            usages.append(usage)
        if usages:
            if len(usages) > 1:
                print(f'Multi-Usage {family} {len(usages)}')
                preferred = self.__merge_multi_usage(family, usages)
            target_object.usages = usages
            target_object.preferred_usage = family.PreferredUsage.from_dict(preferred.to_dict())
            target_object.wgs84_coordinates = Wgs84Coordinates.generate_geo_json(target_object.preferred_usage.extent)

    def __merge_multi_usage(self, family, usages):
        names = []
        extent_names = []
        descriptions = []
        scopes = []
        sb = None
        for usage in usages:
            ext = usage.extent
            sb1 = SphericalBox2(Point2(ext.bounding_box_west_bound_longitude, ext.bounding_box_south_bound_latitude),
                                Point2(ext.bounding_box_east_bound_longitude, ext.bounding_box_north_bound_latitude))
            self.__append_usage_infos(usage, names, extent_names, descriptions, scopes)
            sb = sb.extend_box(sb1) if sb else sb1
        fmt = 'Multiple usages/extents merged [({})]'
        joiner = '), ('
        preferred = family.PreferredUsage()
        preferred.name = fmt.format(joiner.join(extent_names))
        preferred.extent = family.PreferredExtent()
        preferred.extent.name = fmt.format(joiner.join(extent_names))
        preferred.extent.description = fmt.format(joiner.join(descriptions))
        if sb:
            preferred.extent.bounding_box_east_bound_longitude = sb.top_right.X
            preferred.extent.bounding_box_west_bound_longitude = sb.bottom_left.X
            preferred.extent.bounding_box_south_bound_latitude = sb.bottom_left.Y
            preferred.extent.bounding_box_north_bound_latitude = sb.top_right.Y
        preferred.scope = family.PreferredScope()
        preferred.scope.name = fmt.format(joiner.join(scopes))
        return preferred

    @staticmethod
    def __append_usage_infos(usage, names: list, extent_names: list, extent_descriptions: list, scopes: list):
        txt = usage.name
        if usage.authority_code and usage.authority_code.code:
            txt = EpsgManifestGenerator.TXT_AND_CODE_FMT.format(txt, usage.authority_code.code)
        names.append(txt)
        if usage.extent:
            code = None
            txt = usage.extent.name
            if usage.extent.authority_code and usage.extent.authority_code.code:
                code = usage.extent.authority_code.code
                txt = EpsgManifestGenerator.TXT_AND_CODE_FMT.format(txt, code)
            extent_names.append(txt)
            txt = usage.extent.description
            if code:
                txt = EpsgManifestGenerator.TXT_AND_CODE_FMT.format(txt, code)
            extent_descriptions.append(txt)
        if usage.scope:
            txt = usage.scope.name
            if usage.scope.authority_code and usage.scope.authority_code.code:
                txt = EpsgManifestGenerator.TXT_AND_CODE_FMT.format(txt, usage.scope.authority_code.code)
            scopes.append(txt)

    def __extract_extent(self, xt: Union[dict, None], family) -> Union[
        CoordinateTransformation.Extent, CoordinateReferenceSystem.Extent, None]:
        extent = None
        hrf = xt.get('href', '')
        parts = hrf.split('/')
        if len(parts) > 2:
            extent = family.Extent()
            t = parts[-2]
            c = parts[-1]
            ext = GeoRepository.get_item(t, c)
            extent.bounding_box_east_bound_longitude = ext.get('BoundingBoxEastBoundLongitude')
            extent.bounding_box_west_bound_longitude = ext.get('BoundingBoxWestBoundLongitude')
            extent.bounding_box_south_bound_latitude = ext.get('BoundingBoxSouthBoundLatitude')
            extent.bounding_box_north_bound_latitude = ext.get('BoundingBoxNorthBoundLatitude')
            extent.description = ext.get('Description')
            extent.name = ext.get(EpsgManifestGenerator.NAME_KEY)
            e_code = ext.get(EpsgManifestGenerator.CODE_KEY)
            if e_code is not None:
                extent.authority_code = family.ExtentAuthorityCode()
                extent.authority_code.code = e_code
                extent.authority_code.authority = self.CODE_SPACE
        return extent

    def __extract_datum(self, datum_in: Union[dict, None]) -> Union[CoordinateReferenceSystem.Datum, None]:
        datum = CoordinateReferenceSystem.Datum()
        if datum_in is not None:
            datum.authority_code = CoordinateReferenceSystem.DatumAuthorityCode()
            datum.authority_code.code = datum_in[EpsgManifestGenerator.CODE_KEY]
            datum.authority_code.authority = self.CODE_SPACE
            datum.name = datum_in.get(EpsgManifestGenerator.NAME_KEY)
        return datum

    def __extract_datum_ensemble(self, ensemble_in: Union[dict, None]) -> \
            Union[CoordinateReferenceSystem.DatumEnsemble, None]:
        ensemble = None
        if ensemble_in is not None:
            ensemble = CoordinateReferenceSystem.DatumEnsemble()
            ensemble.name = ensemble_in.get(EpsgManifestGenerator.NAME_KEY)
            ac = ensemble_in.get('AuthorityCode')
            if ac is not None:
                ensemble.authority_code = CoordinateReferenceSystem.DatumEnsembleAuthorityCode()
                ensemble.authority_code.code = ac.get('Code')
                ensemble.authority_code.authority = self.CODE_SPACE
        return ensemble

    @staticmethod
    def __extract_trf_method(method_in: Union[dict, None]) -> \
            Union[CoordinateTransformation.TransformationMethod, None]:
        method = None
        if method_in is not None:
            method = CoordinateTransformation.TransformationMethod()
            method.authority_code = CoordinateTransformation.MethodAuthorityCode()
            method.authority_code.code = method_in.get(EpsgManifestGenerator.CODE_KEY)
            method.authority_code.authority = EpsgManifestGenerator.CODE_SPACE
            method.name = method_in.get(EpsgManifestGenerator.NAME_KEY)
        return method

    def __create_lb_pr(self, code: str) -> Union[str, None]:
        pr = None
        info = self.esri.LOOKUP_CRS.get(code)
        if info is not None:
            wkt = info.get('wkt')
            name = info.get('name')
            if wkt is not None and name is not None:
                auth_code = PersistableReference.AuthorityCode(self.CODE_SPACE, code)
                lb = PersistableReference.LateBoundCRS(name, PersistableReference.HorzLateBoundCRSType.LBC, wkt,
                                                       auth_code, self.PR_VERSION)
                pr = json.dumps(lb.to_dict(), sort_keys=True, separators=(',', ':'))
        return pr

    def __create_s_trf_pr(self, code: str,
                          trf: Union[CoordinateTransformation.CoordinateTransformation]) -> Union[str, None]:
        pr = None
        if trf.coordinate_transformation_type == CoordinateTransformation.CTType.CONCATENATED_OPERATION:
            cts = []
            for st in trf.concatenated_transformations:
                record = self.__catalog_look_up(st.transformation_id)
                if record.persistable_reference:
                    st_d = json.loads(record.persistable_reference)
                    st_r = PersistableReference.SingleCT.from_dict(st_d)
                else:
                    st_r = PersistableReference.SingleCT(record.name, PersistableReference.SingleCTType.ST,
                                                         'No_WKT')
                cts.append(st_r)
            pr = PersistableReference.CompoundCT(cts, trf.name,
                                                 PersistableReference.Policy.CONCATENATED,
                                                 PersistableReference.CompoundCTType.CT)
            ac = PersistableReference.AuthorityCode(trf.code_space, trf.code)
            pr.auth_code = ac
            pr.ver = self.PR_VERSION
        else:
            info = self.esri.LOOKUP_TRF.get(code)
            if info is not None:
                wkt = info.get('wkt')
                name = info.get('name')
                if wkt is not None and name is not None:
                    auth_code = PersistableReference.AuthorityCode(self.CODE_SPACE, code)
                    pr = PersistableReference.SingleCT(name, PersistableReference.SingleCTType.ST, wkt,
                                                       auth_code, self.PR_VERSION)
        if pr:
            return json.dumps(pr.to_dict(), sort_keys=True, separators=(',', ':'))
        return None

    def __create_eb_pr(self, crs: CoordinateReferenceSystem.CoordinateReferenceSystem) -> Union[str, None]:
        pr = None
        try:
            c_r = self.__catalog_look_up(crs.source_crs.source_crsid)
            crs_pr = PersistableReference.LateBoundCRS.from_dict(json.loads(c_r.persistable_reference))
            t_r = self.__catalog_look_up(crs.transformation.transformation_id)
            d_t = json.loads(t_r.persistable_reference)
            pro = {'lateBoundCRS': crs_pr.to_dict(), 'type': PersistableReference.PersistableReferenceType.EBC.value,
                   'name': crs.name}
            eb_pr = PersistableReference.EarlyBoundCRS.from_dict(pro)
            eb_pr.late_bound_crs = crs_pr
            if d_t.get('type') == 'ST':
                trf_pr = PersistableReference.SingleCT.from_dict(d_t)
                eb_pr.single_ct = trf_pr
            else:
                trf_pr = PersistableReference.CompoundCT.from_dict(d_t)
                eb_pr.compound_ct = trf_pr
            auth_code = PersistableReference.AuthorityCode(self.non_std_code_space, crs.code)
            eb_pr.auth_code = auth_code
            eb_pr.ver = self.PR_VERSION
            d = Cleaner.clean_nones(eb_pr.to_dict())
            pr = json.dumps(d, sort_keys=True, separators=(',', ':'))
        except Exception as e:  # any failure returns None
            print('Warning: No persistableReference string created: {}'.format(str(e)))
        return pr

    @staticmethod
    def __latest_version(item_id: Union[str, None]) -> Union[str, None]:
        if item_id is not None and len(item_id) > 0:
            item_id = EpsgManifestGenerator.LATEST_VERSION_ID.format(item_id)
            return item_id
        return None

    def __catalog_look_up(self, cat_id: str) -> Union[CoordinateReferenceSystem.CoordinateReferenceSystem,
                                                      CoordinateTransformation.CoordinateTransformation,
                                                      CoordinateTransformation.ConcatenatedTransformation, None]:
        result = None
        cat_id = cat_id.removesuffix(':')
        if cat_id.startswith(Constants.SRN_NAMESPACE_PREFIX):
            if 'CoordinateReferenceSystem' in cat_id:
                cat_id = cat_id.split('reference-data--CoordinateReferenceSystem:')[-1]
                manifest = self.crs_catalog.get(cat_id)
            else:
                cat_id = cat_id.split('reference-data--CoordinateTransformation:')[-1]
                manifest = self.trf_catalog.get(cat_id)
            result = manifest.get('data')
        return result

    @staticmethod
    def __set_crs_list(source: str) -> Union[str, None]:
        if os.path.isfile(source) and os.path.exists(source):
            print(os.path.abspath(source))
            return os.path.abspath(source)
        else:
            path = os.path.join(os.path.dirname(__file__), 'OSDU', source)
            if os.path.isfile(path) and os.path.exists(path):
                return os.path.abspath(path)
        return None

    def __check_against_desired_catalog(self):
        no_pr_fmt = 'No PersistableReference for {} - name: {}'
        for crs_spc in self.desired_catalog.crs_s:
            code = crs_spc.code()
            crs, crs_id = self.__look_up_crs(code)
            ok = self.__compare_ids(str(crs_spc), crs_id)
            pr = crs.persistable_reference if crs is not None else None
            if not ok:
                Logger.log_error_or_warning('No matching CRS found: {} - name: {}'.format(str(crs_spc), crs_spc.name()))
            elif pr is None:
                Logger.log_error_or_warning(no_pr_fmt.format(str(crs_spc), crs_spc.name()))
        for trf_spc in self.desired_catalog.trf_s:
            code = trf_spc.code()
            trf, trf_id = self.__look_up_trf(code)
            ok = self.__compare_trf_ids(str(trf_spc), trf_id)
            pr = trf.persistable_reference if trf is not None else None
            if not ok:
                Logger.log_error_or_warning('No matching TRF found: {} - name: {}'.format(str(trf_spc), trf_spc.name()))
            elif pr is None:
                Logger.log_error_or_warning(no_pr_fmt.format(str(trf_spc), trf_spc.name()))
        for crs_spc in self.desired_catalog.ebc_s:
            c_code = crs_spc.eb_crs_code()
            t_code = crs_spc.eb_trf_code()
            crs, crs_id = self.__look_up_eb_crs(c_code, t_code)
            if crs is None or crs_id is None:
                Logger.log_error_or_warning(
                    'No matching BoundCRS found: {} - name: {}'.format(str(crs_spc), crs_spc.name()))
            elif crs.persistable_reference is None:
                Logger.log_error_or_warning(no_pr_fmt.format(str(crs_spc), crs_spc.name()))

    @staticmethod
    def __report_last_change():
        change = GeoRepository.get_last_change()
        print('\nIOGP Revision status as per last Change record:')
        for key, value in change.items():
            print('  {}: {}'.format(key, value))

    @staticmethod
    def __compare_ids(expected: str, actual: str) -> bool:
        return expected == actual

    @staticmethod
    def __compare_trf_ids(expected: str, actual: str) -> bool:
        return expected == actual


class UnitOfMeasures(object):
    PATH = [os.path.dirname(os.path.dirname(os.path.dirname(__file__))), 'Manifests', 'reference-data',
            'OPEN', 'UnitOfMeasure.1.0.0.json']

    def __init__(self):
        manifest = os.path.join(*self.PATH)
        self.unit_catalog = self.__load_manifest(manifest)

    def look_up_id(self, code: Union[str, None]) -> Union[str, None]:
        if code is not None:
            try_me = self.unit_catalog.get(code)
            if try_me is None:
                try_me = self.unit_catalog.get(f'{code}a')
            if try_me is not None:
                return try_me.get('id')
        return None

    @staticmethod
    def __load_manifest(path: str) -> dict:
        try:
            with open(path, "r", encoding=GeoRepository.UTF8) as text_file:
                j_obj = json.load(text_file)
            items = j_obj.get('ReferenceData', list())
            result = {}
            for item in items:
                key = item.get('data', dict()).get('Code')
                if key is not None:
                    result[key] = item
            return result
        except json.decoder.JSONDecodeError as err:
            Logger.error_abort('Error loading JSON {}: {}.'.format(path, str(err)))


if __name__ == '__main__':
    EpsgManifestGenerator()
