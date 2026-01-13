import datetime
import json
import os
import urllib
import requests
from requests.exceptions import ProxyError, RequestException
import argparse
import sys
import copy
import warnings
from typing import Union, Tuple, List, Literal
import re
import openpyxl
import pytz
from EPSG import CoordinateReferenceSystem
from EPSG import CoordinateTransformation
from EPSG import PersistableReference
from EPSG import EsriWkt
from EsriWktDynamicGenerator import EsriWktDynamicGenerator, GeogTran
from SphericalBox import SphericalBox2, Point2
import logging
import colorlog
from MBadekasMapper import convert_mbadekas_to_helmert_wkt
from georepository_auth import cred
from dotenv import load_dotenv
load_dotenv(override=True)

# Module-level logger for use across all classes
logger = logging.getLogger('EpsgManifestGenerator')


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
    SRN_NAMESPACE_PREFIX_VALUE = os.getenv('SRN_NAMESPACE') if os.getenv('SRN_NAMESPACE') else SRN_NAMESPACE_PREFIX
    SCHEMA_AUTHORITY_SOURCE = 'osdu:wks'
    SCHEMA_AUTHORITY_SOURCE_VALUE = os.getenv('SCHEMA_AUTHORITY_SOURCE') if os.getenv('SCHEMA_AUTHORITY_SOURCE') else SCHEMA_AUTHORITY_SOURCE
    DATA_OWNERS_GROUP = '{{DATA_OWNERS_GROUP}}'
    DATA_OWNERS_GROUP_VALUE = os.getenv('DATA_OWNERS_GROUP') if os.getenv('DATA_OWNERS_GROUP') else DATA_OWNERS_GROUP
    DATA_VIEWERS_GROUP = '{{DATA_VIEWERS_GROUP}}'
    DATA_VIEWERS_GROUP_VALUE = os.getenv('DATA_VIEWERS_GROUP') if os.getenv('DATA_VIEWERS_GROUP') else DATA_VIEWERS_GROUP
    ISO_3166_ALPHA_2_CODE = '{{ISO_3166_ALPHA_2_CODE}}'
    ISO_3166_ALPHA_2_CODE_VALUE = os.getenv('ISO_3166_ALPHA_2_CODE') if os.getenv('ISO_3166_ALPHA_2_CODE') else ISO_3166_ALPHA_2_CODE
    LEGAL_TAG = '{{LEGAL_TAG}}'
    LEGAL_TAG_VALUE = os.getenv('LEGAL_TAG') if os.getenv('LEGAL_TAG') else LEGAL_TAG
    TAGS_TO_SWAP = [SRN_NAMESPACE_PREFIX, SCHEMA_AUTHORITY_SOURCE, DATA_OWNERS_GROUP,
                    DATA_VIEWERS_GROUP, ISO_3166_ALPHA_2_CODE, LEGAL_TAG]
    VALUES_FOR_TAGS = [SRN_NAMESPACE_PREFIX_VALUE, SCHEMA_AUTHORITY_SOURCE_VALUE, DATA_OWNERS_GROUP_VALUE,
                       DATA_VIEWERS_GROUP_VALUE, ISO_3166_ALPHA_2_CODE_VALUE, LEGAL_TAG_VALUE]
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

    @staticmethod
    def log_error_or_warning(text: str):
        logger.warning(text)
        Logger.ERRORS.append(text)

    @staticmethod
    def report():
        if len(Logger.ERRORS) > 0:
            logger.info('\nErrors and warnings (summary):')
            for error in Logger.ERRORS:
                logger.error(error)
        else:
            logger.info('Success: No Errors or Warnings.')

    @staticmethod
    def error_abort(error_message: str):
        Logger.log_error_or_warning(error_message)
        Logger.report()
        exit(-1)


class EpsgManifestGeneratorException(Exception):
    def __init__(self, message):
        super().__init__(message)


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
            warnings.filterwarnings('ignore', category=UserWarning, module='openpyxl')
            self.wb = openpyxl.load_workbook(filename=self.xls_path, data_only=True)
            self.headers = []
            self.header_set = set()
            self.table = []
            self.next_row = 1
            self.ws = self.wb.active
            for i, row in enumerate(self.wb.active):
                if i != 0:
                    return
                self.__create_columns_look_up(row)
                self.is_ok = True
        else:
            logger.info(f'Please copy an Excel workbook to {self.xls_path}')

    def __create_columns_look_up(self, row: tuple):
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
                logger.info(f'Saved to {self.xls_path}')
            except PermissionError:
                Logger.log_error_or_warning(f'Error: no permission to write {self.xls_path} - file opened in Excel?')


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
            logger.info(f'...Reading desired catalog {path}')
            warnings.filterwarnings('ignore', category=UserWarning, module='openpyxl')
            self.wb = openpyxl.load_workbook(filename=path, data_only=True)
            DesiredCatalog.LAST_MODIFIED = self.wb.properties.modified.astimezone(pytz.UTC)
            self.__parse()
            self.__augment_with_wkt()
            logger.info('Finished reading the desired catalog.')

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
                key = f'{last}_{cell.value}' if prefix_code and cell.value == 'CODE' else cell.value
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
        return self.__properties.get(EsriWkt.EsriWkt.WKT) if self.ok else None



class ProxyErrorException(Exception):
    """
    Exception raised for errors related to proxy connectivity.
    This exception will be raised if there is a failure to establish a connection
    through the configured proxy, typically due to a timeout or misconfiguration.
    It logs the error message as a critical error and raises an exception.
    """
    def __init__(self, message):
        logger.critical(message)
        super().__init__(message)



class GeoRepository(object):
    GEO_REPOSITORY_URL_ROOT = 'https://apps.epsg.org/api/v1/'
    QUERY_FMT = '?{}includeDeprecated=true&includeWorld=true&page=0&pageSize=20000'
    GEO_REPOSITORY_URL = GEO_REPOSITORY_URL_ROOT + '{}/{}'
    TOKEN = None
    CREDENTIAL = None  # Reference to GeoRepCredential for dynamic token refresh
    LOCAL_CACHE = os.path.join(os.path.dirname(__file__), '.http_cache')
    CRS = 'CoordRefSystem'
    CRS_WGS84 = 'CoordRefSystem.WGS84'
    EPSG4326 = 4326
    BOUND_CRS = 'BoundCoordRefSystem'
    CS = 'CoordSystem'
    TRF = 'Transformation'
    C_TRF = 'ConcatenatedOperation'
    DATA_SOURCE = 'DataSource'
    CRS_KIND = 'Kind'
    ESRI_WKT_CACHE = os.path.join(LOCAL_CACHE, "EsriWktCache" )
    CRS_ESRI_WKT_CACHE = os.path.join(ESRI_WKT_CACHE, "CrsWkt.json")
    CTS_ESRI_WKT_CACHE = os.path.join(ESRI_WKT_CACHE, "TrfWkt.json")
    OGC_WKT_CACHE = os.path.join(LOCAL_CACHE, "OgcWktCache")
    CRS_OGC_WKT_CACHE = os.path.join(OGC_WKT_CACHE, "CrsWkt2.json")
    CTS_OGC_WKT_CACHE = os.path.join(OGC_WKT_CACHE, "TrfWkt2.json")
    GENERIC = [CRS]
    INVENTORIES = [CRS, CRS_WGS84, BOUND_CRS, TRF, C_TRF]
    WGS84_BY_NAME = 'keywords=WGS%2084&sortField=code&'
    WILD_CARD_QUERIES = {CRS: '', CRS_WGS84: WGS84_BY_NAME, BOUND_CRS: '', TRF: '', C_TRF: ''}
    KEYWORD_QUERY = {CRS_WGS84: WGS84_BY_NAME}
    KEYWORD_QUERY_SUFFIX = '.keyword-query'
    GEO_REPOSITORY_INFO = {}
    UTF8 = 'utf-8'
    RESULTS = 'Results'
    CODE_KEY = Constants.CODE
    NAME = 'Name'
    REV_DATE = 'RevisionDate'
    BASE_CRS = 'BaseCoordRefSystem'
    ALIAS = 'Alias'
    NAMING_SYSTEM = 'NamingSystem'
    HEADERS = {
        'Accept': 'application/json'
    }
    GEO_CRS_2D = 'geographic 2D'
    GEO_CRS_3D = 'geographic 3D'
    TYPE_LOOKUP = {'projected': 'ProjectedCoordRefSystem',
                   GEO_CRS_2D: 'GeodeticCoordRefSystem',
                   GEO_CRS_3D: 'GeodeticCoordRefSystem',
                   'geocentric': 'GeodeticCoordRefSystem',
                   'vertical': 'VerticalCoordRefSystem',
                   BOUND_CRS: BOUND_CRS}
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
    def set_token(token: str):
        GeoRepository.TOKEN = token

    @staticmethod
    def set_credential(credential):
        """Set the credential object for dynamic token refresh."""
        GeoRepository.CREDENTIAL = credential

    @staticmethod
    def __refresh_auth_header():
        """Refresh the Authorization header using the credential object if available."""
        if GeoRepository.CREDENTIAL is not None:
            GeoRepository.TOKEN = GeoRepository.CREDENTIAL.get_token()
            GeoRepository.HEADERS['Authorization'] = f'Bearer {GeoRepository.TOKEN}'
        elif GeoRepository.TOKEN is not None:
            GeoRepository.HEADERS['Authorization'] = f'Bearer {GeoRepository.TOKEN}'

    @staticmethod
    def set_url(url: str):
        # Ensure URL ends with /
        if not url.endswith('/'):
            url = url + '/'
        GeoRepository.GEO_REPOSITORY_URL_ROOT = url
        GeoRepository.GEO_REPOSITORY_URL = url + '{}/{}'
        GeoRepository.__download_inventory()

    @staticmethod
    def __download_inventory():
        for inventory in GeoRepository.INVENTORIES:
            any_items = GeoRepository.WILD_CARD_QUERIES[inventory]
            queries = [any_items]
            suffix = ['']
            if any_items != GeoRepository.KEYWORD_QUERY[inventory]:
                queries.append(GeoRepository.KEYWORD_QUERY[inventory])
                suffix.append(GeoRepository.KEYWORD_QUERY_SUFFIX)
            for i, query in enumerate(queries):
                entity_type, query_new = GeoRepository.__entity_type_and_query_string(inventory, query)
                path = GeoRepository.create_path(inventory, inventory + suffix[i])
                query_old = GeoRepository.__read_query(path)
                if not os.path.exists(path) or query_old != query_new:
                    url = GeoRepository.GEO_REPOSITORY_URL.format(entity_type, query_new)
                    GeoRepository.__execute_query(inventory, path, url)
                else:
                    rep_info = Constants.load_json(path)
                    GeoRepository.GEO_REPOSITORY_INFO[inventory + suffix[i]] = rep_info

    @staticmethod
    def __make_get_request(url: str):
        try:
            GeoRepository.__refresh_auth_header()
            response = requests.request("GET", url, headers=GeoRepository.HEADERS, timeout=60)
            response.raise_for_status()  # Raises HTTPError for bad HTTP response status codes
            logger.debug(f"GET request to URL: '{url}' completed with Status Code: {response.status_code}")
            return response
        except ProxyError as e:
            proxy_host = e.args[0].pool.proxy.host
            error_msg = (
                f"Sorry, we experienced a timeout due to a ProxyError - maybe it is your http(s)_proxy environment variables? "
                f"ProxyError: Failed to establish a connection through the proxy at '{proxy_host}'. "
                f"Please check your proxy settings or try again later."
                )
            raise ProxyErrorException(error_msg)
        except RequestException as e:
            logger.error(f"RequestException: An error occurred while making the request to '{url}': {e}")
            raise


    @staticmethod
    def __execute_query(inventory: str, path: str, url: str):
        logger.info(f'Info: caching {inventory}')
        GeoRepository.__refresh_auth_header()
        response = GeoRepository.__make_get_request(url)
        if response.status_code in range(200, 300):
            GeoRepository.__extract_all_items(inventory, path, response)
            GeoRepository.__save_query(path, url)
        else:
            Logger.error_abort(GeoRepository.ERROR_MSG.format(url, str(response.text)))

    @staticmethod
    def __entity_type_and_query_string(inventory: str, keyword_query: str):
        entity_type = inventory.split('.')[0]
        query_all = GeoRepository.QUERY_FMT.format(keyword_query)
        return entity_type, query_all

    @staticmethod
    def create_path(geo_repository_type: str, code: str) -> str:
        return os.path.join(GeoRepository.LOCAL_CACHE, geo_repository_type, f'{code}.json')

    @staticmethod
    def create_url(geo_repository_type: str, code: str) -> str:
        return GeoRepository.GEO_REPOSITORY_URL.format(geo_repository_type,
                                                       f'?keywords=[code]='
                                                       f'{code}&page=0&includeDeprecated=true&includeWorld=true') \
            if geo_repository_type in GeoRepository.GENERIC \
            else GeoRepository.GEO_REPOSITORY_URL.format(geo_repository_type, code)

    @staticmethod
    def get_last_change() -> dict:
        records = GeoRepository.__get_last_change_records()
        kinds = ['IOGP', 'Local']
        keys = ['{} VersionHistory Code', '{} VersionHistory Name', '{} VersionHistory Date', '{} VersionHistory URL ']
        if not records:
            return {'Change Code': 'No Change Code',
                    'Change Name': 'No Change Name',
                    'Change Date': 'No Date',
                    'Change URL:': 'No Change URL'}
        result = {}
        last_code = None
        for k, record in enumerate(records):
            code = record.get(GeoRepository.CODE_KEY)
            code = str(code) if code is not None else ''
            if last_code and code == last_code:
                continue
            last_code = code
            items = [code,
                     record.get('Name', ''),
                     record.get('RevisionDate', ''),
                     record.get('Links', [{'href': ''}])[0].get('href', '')]
            for i, item in enumerate(items):
                result[keys[i].format(kinds[k])] = item
        return result

    @staticmethod
    def __get_last_change_records() -> list:
        changes = ['LastEpsgChange', 'LastLocalChange']
        kws = ['keywords=%5Bcode%5D%3C40000000&', '']  # 40000000+ is "Local" code range
        records = []
        for i, change in enumerate(changes):
            path = GeoRepository.create_path('LastChange', change)
            if os.path.isfile(path):
                records.append(Constants.load_json(path))
                continue
            query = f'?{kws[i]}sortField=-code&pageSize=1'
            url = GeoRepository.GEO_REPOSITORY_URL.format('VersionHistory', query)
            last_change = GeoRepository.__make_request(url, None)
            records = last_change.get(GeoRepository.RESULTS, [])
            record = records[0] if records else {}
            Constants.save_json(path, record)
            records.append(record)
        return records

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
                Logger.error_abort(f'Error loading JSON {path}: {str(err)}.')
        else:
            url = GeoRepository.create_url(geo_repository_type, code)
            return GeoRepository.__make_request(url, path)

    @staticmethod
    def __make_request(url: str, cache_path: Union[str, None]) -> Union[dict, list, None]:
        try:
            GeoRepository.__refresh_auth_header()
            response = requests.request("GET", url, headers=GeoRepository.HEADERS, timeout=60)
            if response.status_code in range(200, 300):
                logger.info(f'...Caching {url.replace(GeoRepository.GEO_REPOSITORY_URL_ROOT, "")}')
                return GeoRepository.__extract_one_item(cache_path, response)
            Logger.log_error_or_warning(GeoRepository.ERROR_MSG.format(url, str(response.text)))
            return None
        except requests.exceptions.RequestException as err:
            Logger.error_abort(GeoRepository.ERROR_MSG.format(url, str(err)))
        except json.decoder.JSONDecodeError as err:
            Logger.error_abort(f'Error decoding JSON {url}: {str(err)}.')

    @staticmethod
    def __extract_one_item(path: Union[str, None], response: requests.Response) -> Union[dict, list]:
        return GeoRepository.__update_cache(response, path)

    @staticmethod
    def __extract_all_items(inventory: str, path: Union[str, None], response: requests.Response) -> Union[dict, list]:
        j_obj = GeoRepository.__update_cache(response, path)
        key = inventory if GeoRepository.KEYWORD_QUERY_SUFFIX not in path \
            else inventory + GeoRepository.KEYWORD_QUERY_SUFFIX
        GeoRepository.GEO_REPOSITORY_INFO[key] = j_obj
        return j_obj

    @staticmethod
    def __update_cache(response: requests.Response, path: str) -> dict:
        j_obj = json.loads(response.text)
        if j_obj:
            GeoRepository.__save_json(path, j_obj)
        else:
            j_obj = {}
        return j_obj

    @staticmethod
    def __save_json(path: str, j_obj: dict):
        if path is None:
            return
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
    def get_eb_crs(code: str) -> dict:
        eb_crs = GeoRepository.get_item(GeoRepository.BOUND_CRS, code)
        if isinstance(eb_crs, dict):
            t = GeoRepository.BOUND_CRS
            if eb_crs.get(GeoRepository.CODE_KEY, -1) == int(code):
                return GeoRepository.get_item(t, code)
        return {}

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
            aliases = unit.get(GeoRepository.ALIAS, list())
            for alias in aliases:
                naming_system = alias.get(GeoRepository.NAMING_SYSTEM, dict()).get(GeoRepository.CODE_KEY, -1)
                if naming_system in [7302, 7306]:
                    priority[naming_system] = alias.get(GeoRepository.ALIAS)
                symbol = alias.get(GeoRepository.ALIAS)
            if priority:
                symbol = priority.get(7306, priority[7302])
        return symbol

    @staticmethod
    def load_all_bound_crs() -> Tuple[list, list]:
        all_crs = []
        wgs_84s = []
        keyword_search = GeoRepository.BOUND_CRS + GeoRepository.KEYWORD_QUERY_SUFFIX
        key = keyword_search if keyword_search in GeoRepository.GEO_REPOSITORY_INFO else GeoRepository.BOUND_CRS
        if inventory := GeoRepository.GEO_REPOSITORY_INFO[key]:
            for bound_crs in inventory.get(GeoRepository.RESULTS, []):
                if code := bound_crs.get(GeoRepository.CODE_KEY):
                    if eb_crs := GeoRepository.get_eb_crs(code):
                        if crs := eb_crs.get(GeoRepository.BASE_CRS):
                            if crs_code := crs.get(GeoRepository.CODE_KEY):
                                if lb_crs := GeoRepository.get_crs(str(crs_code)):
                                    if GeoRepository.__is_wgs84_based_or_wgs84(lb_crs):
                                        wgs_84s.append(str(crs_code))
                                    else:
                                        all_crs.append(eb_crs)
        return all_crs, wgs_84s

    @staticmethod
    def load_any_crs() -> list:
        all_crs = []
        keyword_search = GeoRepository.CRS + GeoRepository.KEYWORD_QUERY_SUFFIX
        key = keyword_search if keyword_search in GeoRepository.GEO_REPOSITORY_INFO else GeoRepository.CRS
        inventory = GeoRepository.GEO_REPOSITORY_INFO[key]
        for crs in inventory.get(GeoRepository.RESULTS, []):
            if code := crs.get(GeoRepository.CODE_KEY):
                all_crs.append(str(code))
        return all_crs

    @staticmethod
    def load_wgs84_crs() -> list:
        all_crs = []
        keyword_search = GeoRepository.CRS_WGS84 + GeoRepository.KEYWORD_QUERY_SUFFIX
        key = keyword_search if keyword_search in GeoRepository.GEO_REPOSITORY_INFO else GeoRepository.CRS_WGS84
        inventory = GeoRepository.GEO_REPOSITORY_INFO[key]
        for crs in inventory.get(GeoRepository.RESULTS, []):
            if code := crs.get(GeoRepository.CODE_KEY):
                if wgs84_crs := GeoRepository.get_crs(str(code)):
                    if GeoRepository.__is_wgs84_based_or_wgs84(wgs84_crs):
                        all_crs.append(str(code))
        return all_crs

    @staticmethod
    def load_any_cts() -> list:
        all_cts = []
        for name in [GeoRepository.TRF, GeoRepository.C_TRF]:
            key = name + GeoRepository.KEYWORD_QUERY_SUFFIX \
                if name + GeoRepository.KEYWORD_QUERY_SUFFIX in GeoRepository.GEO_REPOSITORY_INFO else name
            inventory = GeoRepository.GEO_REPOSITORY_INFO.get(key, {})
            for trf in inventory.get(GeoRepository.RESULTS, []):
                if code := trf.get(GeoRepository.CODE_KEY):
                    all_cts.append(str(code))
        return all_cts

    @staticmethod
    def __is_wgs84_based_or_wgs84(candidate: dict) -> bool:
        base_crs = candidate.get(GeoRepository.BASE_CRS)
        code = candidate.get(GeoRepository.CODE_KEY)
        if isinstance(code, int) and code == GeoRepository.EPSG4326:
            return True
        return base_crs and base_crs.get(GeoRepository.CODE_KEY, -1) == GeoRepository.EPSG4326 and \
               candidate.get(GeoRepository.CRS_KIND, '') == 'projected'

    @staticmethod
    def __save_query(inventory_path: str, url: str):
        path = inventory_path.replace(Constants.JSON, f'.query-url{Constants.JSON}')
        query = f'?{url.split("/?")[-1]}'
        Constants.save_json(path, {'url': query})

    @staticmethod
    def __read_query(inventory_path: str) -> str:
        path = inventory_path.replace(Constants.JSON, f'.query-url{Constants.JSON}')
        if os.path.isfile(path):
            query = Constants.load_json(path)
            return query.get('url')
        return ''


class Wgs84Coordinates(object):

    @staticmethod
    def generate_geo_json(extent: Union[CoordinateReferenceSystem.PreferredExtent,
                                        CoordinateTransformation.PreferredExtent]) -> Union[dict, None]:
        # Guard against None bounding box coordinates
        if (extent.bounding_box_west_bound_longitude is None or
            extent.bounding_box_south_bound_latitude is None or
            extent.bounding_box_east_bound_longitude is None or
            extent.bounding_box_north_bound_latitude is None):
            extent_code = getattr(getattr(extent, 'authority_code', None), 'code', 'unknown')
            logger.warning(f'Extent {extent_code} has missing bounding box coordinates, skipping GeoJSON generation.')
            return None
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
                 ], [
                [[-180.0, bbox.bottom_left.Y],
                 [bbox.top_right.X, bbox.bottom_left.Y],
                 [bbox.top_right.X, bbox.top_right.Y],
                 [-180.0, bbox.top_right.Y],
                 [-180.0, bbox.bottom_left.Y]]
            ]]
        }





class ManifestSortAndMerge(object):
    """
    This class is designed to handle the merging and sorting of Coordinate Reference System (CRS) and
    Coordinate Transformation (CT) manifest files into a single, organized manifest. It ensures that
    records are sorted in such way that the referential integrity is preserved.

    The class provides functionality to read CRS and CT manifest files, merge their contents, and then sort the combined data according to the "Kind" attribute of each record.

    The sorting order is roughly as follows:
        1. Base CRSs
        2. Coordinate transformations
        3. Bound CRSs

    The result is a ordered JSON file that can be ingested directly into the OSDU.

    Attributes:
    -----------
    kind_order : dict. A dictionary mapping the "Kind" attribute to its corresponding sort order.

    Methods:
    --------
     - sort_by_kind(record): Determines the sort order of a record based on its "Kind" attribute.

     - merge_and_sort_osdu_crs_ct_manifest(crs_manifest, ct_manifest, merged_manifest):
        Merges two manifest files (CRS and CT), sorts the resulting records, and writes the output to a new JSON file.
    """
    def __init__(self):

        self.kind_order = {
            "vertical": 1,
            "dynamic vertical": 2,
            "geocentric": 3,
            'dynamic geocentric': 4,
            "geographic 3D": 5,
            "dynamic geographic 3D": 6,
            "geographic 2D": 7,
            "dynamic geographic 2D": 8,
            "projected": 9,
            "dynamic projected": 10,
            "Transformation": 11,
            "ConcatenatedOperation": 12,
            "BoundGeographic2D": 13,
            "BoundProjected": 14
        }

    def sort_by_kind(self, record):
        """
        Sort key to sort a list of CRS and CT entities (dictionaries)
        by their "Kind" attribute. The order is defined by "kind_order" dict.
        In case of a "Kind" not defined, it will be placed in the end.
        """
        default_order = max(self.kind_order.values()) + 1 # default value for undefined kinds
        return self.kind_order.get(record["data"]["Kind"], default_order)

    def read_manifest(self, manifest_path):
        """
        Read a manifest file if it exists, otherwise return an empty list.
        """
        try:
            with open(manifest_path, 'r', encoding=Constants.UTF8) as json_file:
                data = json.load(json_file)
            return data["ReferenceData"]
        except FileNotFoundError:
            file_name = os.path.basename(manifest_path)
            logger.warning(f'Warning: "{file_name}" not found. Proceeding with an empty list.')
            return []

    def merge_and_sort_osdu_crs_ct_manifest(self, crs_manifest, ct_manifest, merged_manifest, include_deprecated=False):
        """
        Merge the CRS and CT manifests into a single record and
        run a merging and sorting process, such that the base CRSs come first,
        followed by the transformations, and finally the bound CRSs.
        The output is an ordered catalog that is ready to be ingested into OSDU.

        Input:
        -----
        crs_manifest: str. Path to "CoordinateReferenceSystem.1.json"
        ct_manifest: str. Path to "CoordinateTransformation.1.json"
        merged_manifest: str. Desired path for the "CRS_CT.json" file
        include_deprecated: bool. If True, include all records including deprecated ones.
                           If False (default), remove deprecated records except those
                           referenced by non-deprecated records.

        Output:
        -------
        CRS_CT.json
        """
        # Read manifest files, handling the case where one might be missing
        crs_data = self.read_manifest(crs_manifest)
        ct_data = self.read_manifest(ct_manifest)

        # Merge the records from the two files
        crs_ct_records = crs_data + ct_data

        # Filter out deprecated records if not including them
        removed_records = []
        if not include_deprecated:
            crs_ct_records, removed_records = self.__filter_deprecated_with_referential_integrity(crs_ct_records)

        # Sort the merged records if the list is not empty
        crs_data_sorted = sorted(crs_ct_records, key=self.sort_by_kind) if crs_ct_records else []

        # Prepare the final JSON structure
        crs_ct_json = {
            "kind": EpsgManifestGenerator.MANIFEST_KIND,
            "ReferenceData": crs_data_sorted
        }

        # Write the sorted and merged data to the output file
        with open(merged_manifest, "w", encoding=Constants.UTF8) as f:
            json.dump(crs_ct_json, f, indent=2)

        # Log the summary after merging
        self.__log_merge_summary(crs_data_sorted, removed_records, crs_manifest, ct_manifest, merged_manifest)

    def __log_merge_summary(self, records: list, removed_records: list, crs_manifest: str, ct_manifest: str, merged_manifest: str):
        """
        Log a summary of the merged manifest with counts by Kind and list of removed deprecated records.
        """
        logger.info("")
        logger.info("=" * 70)
        logger.info("MERGE COMPLETE - MANIFEST SUMMARY")
        logger.info("=" * 70)
        logger.info("")
        logger.info("Files Merged:")
        logger.info("-" * 40)
        logger.info(f"   [IN]  CRS:    {crs_manifest}")
        logger.info(f"   [IN]  CT:     {ct_manifest}")
        logger.info(f"   [OUT] Output: {merged_manifest}")
        logger.info("")
        
        # Count records by Kind and separate vertical/horizontal transformations
        kind_counts = {}
        vertical_ct_count = 0
        horizontal_ct_count = 0
        ct_kinds_set = {'Transformation', 'Conversion', 'ConcatenatedOperation'}
        
        for record in records:
            data = record.get('data', {})
            kind = data.get('Kind', 'Unknown')
            kind_counts[kind] = kind_counts.get(kind, 0) + 1
            
            # For transformations, check if it's vertical or horizontal
            if kind in ct_kinds_set:
                source_crs = data.get('SourceCRS', {}) or {}
                target_crs = data.get('TargetCRS', {}) or {}
                source_id = source_crs.get('SourceCRSID', '')
                target_id = target_crs.get('TargetCRSID', '')
                # Check if either source or target is a vertical CRS
                if 'vertical' in source_id.lower() or 'vertical' in target_id.lower():
                    vertical_ct_count += 1
                else:
                    horizontal_ct_count += 1
        
        # Define display order and emoji mappings
        # Note: Kind values come from GeoRepository with various casings
        crs_kinds = [
            'vertical',
            'dynamic vertical',
            'geocentric',
            'dynamic geocentric',
            'geographic 3D',
            'dynamic geographic 3D',
            'geographic 2D',
            'dynamic geographic 2D',
            'projected',
            'dynamic projected',
            'compound',
            'engineering',
            'BoundGeographic2D',
            'BoundGeographic3D',
            'BoundProjected',
            'BoundVertical',
            'BoundCompound',
            'BoundEngineering',
        ]
        ct_kinds = [
            'Transformation',
            'Conversion',
            'ConcatenatedOperation',
        ]
        
        total_crs = sum(kind_counts.get(k, 0) for k in crs_kinds)
        total_ct = sum(kind_counts.get(k, 0) for k in ct_kinds)
        total_records = len(records)
        
        logger.info(f"Total Records: {total_records}")
        logger.info("")
        
        # CRS Summary
        logger.info("Coordinate Reference Systems (CRS):")
        logger.info("-" * 40)
        for kind in crs_kinds:
            count = kind_counts.get(kind, 0)
            if count > 0:
                logger.info(f"   [+] {kind}: {count}")
        logger.info(f"   -------------------------")
        logger.info(f"   Total CRS: {total_crs}")
        logger.info("")
        
        # CT Summary
        logger.info("Coordinate Transformations (CT):")
        logger.info("-" * 40)
        for kind in ct_kinds:
            count = kind_counts.get(kind, 0)
            if count > 0:
                logger.info(f"   [+] {kind}: {count}")
        logger.info(f"   -------------------------")
        logger.info(f"   Total CT: {total_ct}")
        logger.info(f"      -> Horizontal: {horizontal_ct_count}")
        logger.info(f"      -> Vertical: {vertical_ct_count}")
        logger.info("")
        
        # Check for any unknown kinds
        known_kinds = set(crs_kinds + ct_kinds)
        unknown_kinds = {k: v for k, v in kind_counts.items() if k not in known_kinds}
        if unknown_kinds:
            logger.info("Other/Unknown Kinds:")
            logger.info("-" * 40)
            for kind, count in unknown_kinds.items():
                logger.info(f"   [?] {kind}: {count}")
            logger.info("")
        
        # Removed deprecated records
        if removed_records:
            logger.info("Deprecated Records Removed:")
            logger.info("-" * 40)
            logger.info(f"   Total removed: {len(removed_records)}")
            logger.info("")
            for record in removed_records:
                data = record.get('data', {})
                name = data.get('Name', 'Unknown')
                code_space = data.get('CodeSpace', 'EPSG')
                code = data.get('Code', 'Unknown')
                logger.info(f"   [-] {name} ({code_space}:{code})")
            logger.info("")
        else:
            logger.info("No deprecated records were removed.")
            logger.info("")
        
        logger.info("=" * 70)
        logger.info("Merge and sort completed successfully!")
        logger.info("=" * 70)

    def __filter_deprecated_with_referential_integrity(self, records: list) -> tuple:
        """
        Filter out deprecated records (InactiveIndicator=true) while preserving
        referential integrity. Records that are referenced by non-deprecated records
        will be kept even if they are deprecated.
        
        Parameters:
        -----------
        records: list
            List of CRS and CT records to filter
            
        Returns:
        --------
        tuple: (filtered_records, removed_records)
            - filtered_records: Records with deprecated items removed (except those needed for referential integrity)
            - removed_records: List of records that were removed due to deprecation
        """
        # Build a set of all record IDs for quick lookup
        all_record_ids = set()
        for record in records:
            record_id = record.get('id', '')
            all_record_ids.add(record_id)
        
        # First pass: identify all non-deprecated records and collect their references
        non_deprecated_records = []
        referenced_ids = set()
        
        for record in records:
            data = record.get('data', {})
            is_deprecated = data.get('InactiveIndicator', False)
            
            if not is_deprecated:
                non_deprecated_records.append(record)
                # Collect all referenced IDs from this non-deprecated record
                self.__collect_references(data, referenced_ids)
        
        # Second pass: collect deprecated records that are referenced by non-deprecated ones
        # We need to iterate until no new references are found (transitive dependencies)
        records_to_keep = {r.get('id', ''): r for r in non_deprecated_records}
        
        changed = True
        while changed:
            changed = False
            for record in records:
                record_id = record.get('id', '')
                if record_id in records_to_keep:
                    continue  # Already keeping this record
                
                # Check if this record's ID (with or without trailing colon) is referenced
                # IDs in references often have trailing colon, e.g., "...EPSG::4326:"
                if record_id in referenced_ids or f"{record_id}:" in referenced_ids or record_id.rstrip(':') in referenced_ids:
                    records_to_keep[record_id] = record
                    # This deprecated record is needed, so collect its references too
                    data = record.get('data', {})
                    old_size = len(referenced_ids)
                    self.__collect_references(data, referenced_ids)
                    if len(referenced_ids) > old_size:
                        changed = True  # New references found, need another pass
        
        # Identify removed records
        removed_records = []
        for record in records:
            record_id = record.get('id', '')
            if record_id not in records_to_keep:
                removed_records.append(record)
        
        return list(records_to_keep.values()), removed_records
    
    def __collect_references(self, data: dict, referenced_ids: set):
        """
        Recursively collect all referenced record IDs from a data dictionary.
        Looks for fields that end with 'ID' (like SourceCRSID, TransformationID, BaseCRSID, etc.)
        """
        if not isinstance(data, dict):
            return
        
        for key, value in data.items():
            if isinstance(value, str):
                # Check for ID reference fields (ending with 'ID' and containing namespace pattern)
                if key.endswith('ID') and '{{NAMESPACE}}' in value:
                    referenced_ids.add(value)
                    # Also add version without trailing colon if present
                    if value.endswith(':'):
                        referenced_ids.add(value.rstrip(':'))
            elif isinstance(value, dict):
                self.__collect_references(value, referenced_ids)
            elif isinstance(value, list):
                for item in value:
                    if isinstance(item, dict):
                        self.__collect_references(item, referenced_ids)


class EpsgManifestGenerator(object):
    #  Avoid conflict with the workbook-generated manifests - for the moment
    ROOT = os.path.dirname(__file__)
    REF_ROOT = os.path.dirname(os.path.dirname(ROOT))
    TOKEN = None
    MANIFEST_KIND = 'osdu:wks:Manifest:1.0.0'
    OSDU_CRS_CT_CATALOG_XLS = 'CRS_CT_EBCRS_list_OSDU.xlsx'
    CRS_WB = [REF_ROOT, 'Authoring', 'CoordinateReferenceSystem.1.1.0.xlsx']
    CRS_MANIFEST = [ROOT, 'Manifests', 'reference-data', 'CoordinateReferenceSystem.1.json']
    TRF_WB = [REF_ROOT, 'Authoring', 'CoordinateTransformation.1.1.0.xlsx']
    TRF_MANIFEST = [ROOT, 'Manifests', 'reference-data', 'CoordinateTransformation.1.json']
    CRS_CT_MANIFEST = [ROOT, 'Manifests', 'reference-data', 'CRS_CT.json']
    EPSG = 'EPSG'
    WKT_LOOKUP = [ROOT, EPSG, 'WKT_LookUp']
    OVERRIDE_CODE_SPACE = 'OSDU'  # default as in commandline default
    CRS_KIND = '{}:reference-data--CoordinateReferenceSystem:1.2.0'.format(Constants.SCHEMA_AUTHORITY_SOURCE)
    TRF_KIND = '{}:reference-data--CoordinateTransformation:1.2.0'.format(Constants.SCHEMA_AUTHORITY_SOURCE)
    SEP = '::'
    TXT_AND_CODE_FMT = '{} [{}]'
    ID_FMT = '{}:{}::{}'
    ID_TRF_FMT = '{}::{}'
    ID_EB_FMT = '{}:{}::{}_{}::{}'
    PR_VERSION = 'PE_10_9_1'
    NON_EPSG_RANGE = 32678
    # property names
    NAME_KEY = 'Name'
    CODE_KEY = GeoRepository.CODE_KEY
    LATEST_VERSION_ID = '{}:'
    LAST_MODIFIED = datetime.datetime.now(datetime.timezone.utc).replace(hour=0, minute=0, second=0, microsecond=0, tzinfo=None)
    USAGE_REPORT = {'FromCT': 0, 'FromCRS': 0, 'Intersection': 0, 'Identical': 0, 'NoOverlap': 0}
    CRS = 'crs'
    CT = 'ct'
    CT_METHODS_TO_MODIFY = [9636, 1063] # Molodensky-Badekas (CF geog2D domain) & Molodensky-Badekas (PV geog2D domain)

    def __init__(self):
        parser = argparse.ArgumentParser(
            description="The EpsgManifestGenerator creates or augments OSDU reference data manifests for "
                        "CoordinatedReferenceSystem (CRS) and CoordinateTransformation (CT) while retrieving from an "
                        "EPSG standard GeoRepository service. Different operational modes are available: "
                        "1) via keyword queries against CRSs, BoundCRSs and CTs; "
                        "2) via a workbook containing the CRS, CT and BoundCRS specifications for the "
                        "'desired catalog'; or "
                        "3) given individual EPSG code or codes, to create a late-bound CRS (only -crs defined) or "
                        "a transformation (only -trf defined) or an early-bound CRS, binding -trf to -crs."
                        "The GeoRepository url is defaulted to https://apps.epsg.org/api/v1/")
        parser.add_argument('-url', help='The url to the GeoRepository API (including a trailing "/").',
                            default='https://apps.epsg.org/api/v1/')
        parser.add_argument('-token', type=str,
                            help="Pre-generated authentication token for the GeoRepository API, obtained using a client ID and client secret.",
                            default=None)
        parser.add_argument('-doRequestToken', action='store_true',
                            help='If enabled, EpsgManifestGenerator will request an access token from the GeoRepository using an authentication class. '
                                'Requires "GEOREPOSITORY_URL", "GEOREPOSITORY_CLIENT_ID", and "GEOREPOSITORY_CLIENT_SECRET" '
                                'to be set as environment variables.',
                            default=False)
        parser.add_argument('-doAnyCRSs', type=str,
                            help='Create any CRSs as defined in the GeoRepository - '
                                 'requires a value "*" for all or a keyword search query value. '
                                 'Caution: this option creates a large number of records unless, '
                                 'e.g., a narrow code range is specified via the keyword query. '
                                 'An absent -doAnyCRSs argument does not alter the catalog result.',
                            default=None)
        parser.add_argument('-doWgs84CRSs', type=str,
                            help='Create WGS 84 based CRSs as defined in the GeoRepository - '
                                 'requires a value "*" for all or a keyword search query value.'
                                 'An absent -doWgs84CRSs argument does not alter the catalog result.',
                            default=None)
        parser.add_argument('-doCTs', type=str,
                            help='Create CoordinateTransformation (CT) as defined in the GeoRepository - '
                                 'requires a value "*" for "all" or a keyword search query value. '
                                 'An absent -doCTs argument does not alter the catalog result.',
                            default=None)
        parser.add_argument('-doBoundCRSs', type=str,
                            help='Create BoundCRSs as defined in the GeoRepository - '
                                 'requires a value "*" for "all" or a keyword search query value. '
                                 'An absent -doBoundCRSs argument does not alter the catalog result.',
                            default=None)
        parser.add_argument('-doDynamicWKT', '--doDynamicWKT',
                            action='store_true',
                            help='By default the EpsgManifestGenerator will use lookup tables to extract ESRI WKT for both CRS and CTs'
                                 'By adding the argument "-doDynamicWKT", Esri WKT gets generated dynamically for every CRS and CT. No use of lookup tables.',
                            default=None)
        parser.add_argument('-noMerge','--noMerge',
                            action='store_true',
                            help='By default, the EpsgManifestGenerator will merge the CRS and CT manifests into a single file, sorting'
                                'it in such a way that the base CRSs are ingested first, followed by the transformations, and finally the bound CRSs. By including the -noMerge argument, merging will not happen.',
                            default=None)
        parser.add_argument('-doNotReduceBadekas', action='store_true', default=False,
            help='If set, the EpsgManifestGenerator will keep the 10 parameter Molodensky-Badekas transformation. By default, compression to a 7 parameter Helmert transformation is enabled.')
        parser.add_argument('-lfn', type=str,
                            help='Set the path/file name of a logging file. If defined, a log file will be created.',
                            default=None)

        parser.add_argument('-lfl', type=str, choices=['DEBUG', 'INFO', 'WARNING', 'ERROR', 'CRITICAL'],
                            help='Set the logging level of the logfile. Default is "DEBUG."',
                            default='DEBUG')

        parser.add_argument('-lsl', type=str, choices=['DEBUG', 'INFO', 'WARNING', 'ERROR', 'CRITICAL'],
                            help='Set the logging level of the screen. Default is "INFO."',
                            default='INFO')

        parser.add_argument('-crs', type=str,
                            help='Single CRS catalog augmentation; the EPSG code of the CRS',
                            default=None)
        parser.add_argument('-trf', help='Single CT catalog augmentation; the EPSG Code of the Transformation',
                            default=None)
        parser.add_argument('-ebcrsname', help='Only meaningful with bot -crs and -trf defined. '
                                               'The name of the BoundCRS. Only meaningful if both -crs and -trf are '
                                               'set. Default: BoundCRS name is set according to EPSG recommendation.',
                            default=None)
        parser.add_argument('-code_space', help='The Code space for non-EPSG data, unless specified via GeoRepository',
                            default='OSDU')
        parser.add_argument('-source', help='the absolute path to the standard workbook with geospatial definitions. '
                                            'Only active without -crs and/or -trf options.'
                                            'Default: CRS_CT_EBCRS_list_OSDU.xlsx in the OSDU folder, '
                                            'which also defines the expected workbook format.',
                            default=self.OSDU_CRS_CT_CATALOG_XLS)
        parser.add_argument('-start_from', help='Only with used in combination with -source. Skip this number of rows '
                                                '(the count combines CRS, CT, BoundCRS sheet rows). Default 0.',
                            type=int, default=0)
        parser.add_argument('-save_after', help='Only with used in combination with -source. '
                                                'Records get merged; save after N created records. For large catalogs '
                                                'intermediate merge operations take some time. Default: 2500.',
                            type=int, default=2500)
        parser.add_argument('-check', help='Cross-check catalog content against the desired catalog. '
                                           'Only active with -source and without -crs and/or -trf options. '
                                           'Default False.',
                            action='store_true', default=False)
        parser.add_argument('-workbook', help='DEPRECATED: Transfer definitions to the workbook, default False.',
                            action='store_true', default=False)
        parser.add_argument('-doAddAliases', action='store_true', default=False,
                            help='Add aliases to CRS and CT records that are available in the GeoRepository. Default False.')
        parser.add_argument('-aliasNamingSystems', type=str, default=None,
                            help='Comma-separated list of alias naming systems to include. '
                                 'Can use names (e.g., "ESRI,EPSG alias") or codes (e.g., "90000000,7301") or a mix of both. '
                                 'If not specified, all available aliases in GeoRepository are included when -doAddAliases is set.')
        parser.add_argument('-includeDeprecated', action='store_true', default=False,
                            help='Include deprecated records (InactiveIndicator=true) in the output. '
                                 'By default, deprecated records are removed from the final manifest, '
                                 'except those referenced by non-deprecated records to preserve referential integrity.')
        self.total = 0
        self.count = 0
        self.processed_rows = 0
        self.chunk_count = 0
        self.desired_catalog = None
        arguments = parser.parse_args()
        self.doDynamicWKT = arguments.doDynamicWKT
        self.noMerge = arguments.noMerge
        self.doNotReduceBadekas  = arguments.doNotReduceBadekas
        self.doAddAliases = arguments.doAddAliases
        self.includeDeprecated = arguments.includeDeprecated
        # Parse comma-separated naming systems into a list, stripping whitespace
        self.aliasNamingSystems = (
            [ns.strip() for ns in arguments.aliasNamingSystems.split(',') if ns.strip()]
            if arguments.aliasNamingSystems else None
        )
        self.lfn = arguments.lfn # log file name
        self.lfl = arguments.lfl # file logging level
        self.lsl = arguments.lsl # screen logging level

        # Get the log level for the file
        log_level_file = getattr(logging, self.lfl.upper(), None) # get the numeric value of the logging level defined by text
        if log_level_file is None:
            raise ValueError(f'Invalid log level for file: {self.lfl}. Supported levels: [DEBUG, INFO, WARNING, ERROR, CRITICAL]')

        # Get the log level for the screen
        log_level_screen = getattr(logging, self.lsl.upper(), None) # get the numeric value of the logging level defined by text
        if log_level_screen is None:
            raise ValueError(f'Invalid log level for screen: {self.lsl}. Supported levels: [DEBUG, INFO, WARNING, ERROR, CRITICAL]')

        global logger
        logger = logging.getLogger('EpsgManifestGenerator')
        logger.setLevel(logging.DEBUG)
        sh = logging.StreamHandler(sys.stdout)
        sh.setLevel(log_level_screen)
        sh.setFormatter(colorlog.ColoredFormatter('%(log_color)s %(asctime)s - %(levelname)-4s: %(message)s',
                                              datefmt='%Y-%m-%d %H:%M:%S'))
        logger.addHandler(sh)
        if self.lfn:
            fh = logging.FileHandler(self.lfn, mode='a') # File handler
            fh.setLevel(log_level_file)
            formatter = logging.Formatter('%(asctime)s - %(levelname)-8s: [%(funcName)-32s] %(message)s', datefmt='%Y-%m-%d %H:%M:%S')
            fh.setFormatter(formatter)
            logger.addHandler(fh)

        self.eb_crs_name = arguments.ebcrsname

        # Initialize the cache files for ESRI WKT
        self.__initialize_cache_file(GeoRepository.CRS_ESRI_WKT_CACHE)
        self.__initialize_cache_file(GeoRepository.CTS_ESRI_WKT_CACHE)
        self.__initialize_cache_file(GeoRepository.CRS_OGC_WKT_CACHE)
        self.__initialize_cache_file(GeoRepository.CTS_OGC_WKT_CACHE)

        self.esri = EsriWkt.EsriWkt()
        if arguments.check:
            self.__parse_epsg_wkt_workbook()
            self.__create_validation_dataset()
        if self.__is_desired_catalog_required(arguments):
            self.desired_catalog = DesiredCatalog(self.__set_desired_catalog_path(arguments.source), self.esri)
        self.units = UnitOfMeasures()
        self.__set_url_and_keyword_query(arguments)
        # Token refresh is now handled dynamically via GeoRepository.__refresh_auth_header()
        EpsgManifestGenerator.OVERRIDE_CODE_SPACE = arguments.code_space
        self.crs_catalog = self.__load_crs_manifest()
        self.trf_catalog = self.__load_trf_manifest()
        self.save_after = arguments.save_after
        self.start_from = arguments.start_from
        if arguments.crs is None and arguments.trf is None:
            if arguments.check:
                self.__check_against_desired_catalog()
            elif arguments.doAnyCRSs or arguments.doWgs84CRSs or arguments.doCTs or arguments.doBoundCRSs:
                self.__catalog_from_geo_repository(arguments)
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
        # Merge and sort CRS and CT manifest into CRS_CT.json
        if not self.noMerge:
            self.__merge_crs_and_ct_manifests()

    @staticmethod
    def __set_url_and_keyword_query(arguments: argparse.Namespace):
        GeoRepository.KEYWORD_QUERY[GeoRepository.CRS] = \
            EpsgManifestGenerator.__encode_query(arguments.doAnyCRSs) \
                if arguments.doAnyCRSs and arguments.doAnyCRSs != '*' \
                else GeoRepository.WILD_CARD_QUERIES[GeoRepository.CRS]
        for inventory in [GeoRepository.TRF, GeoRepository.C_TRF]:
            GeoRepository.KEYWORD_QUERY[inventory] = \
                EpsgManifestGenerator.__encode_query(arguments.doCTs) \
                    if arguments.doCTs and arguments.doCTs != '*' \
                    else GeoRepository.WILD_CARD_QUERIES[inventory]
        GeoRepository.KEYWORD_QUERY[GeoRepository.CRS_WGS84] = \
            EpsgManifestGenerator.__encode_query(arguments.doWgs84CRSs) \
                if arguments.doWgs84CRSs and arguments.doWgs84CRSs != '*' \
                else GeoRepository.WILD_CARD_QUERIES[GeoRepository.CRS_WGS84]
        GeoRepository.KEYWORD_QUERY[GeoRepository.BOUND_CRS] = \
            EpsgManifestGenerator.__encode_query(arguments.doBoundCRSs) \
                if arguments.doBoundCRSs and arguments.doBoundCRSs != '*' \
                else GeoRepository.WILD_CARD_QUERIES[GeoRepository.BOUND_CRS]
        if not arguments.token is None:
            GeoRepository.set_token(arguments.token)
        elif arguments.doRequestToken:
            GeoRepository.set_credential(cred)
            GeoRepository.set_token(cred.get_token())
        GeoRepository.set_url(arguments.url)

    @staticmethod
    def __encode_query(query: str) -> str:
        encoded = urllib.parse.quote(query, safe=':')
        return f'keywords={encoded}&'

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
                logger.warning('ooops')
        internal_manifest_path = [EpsgManifestGenerator.ROOT, Constants.MANIFESTS,
                                  Constants.REF_DATA]
        path = os.path.join(*internal_manifest_path, 'CoordinateReferenceSystem.1.json')
        records = Constants.load_json(path).get(Constants.REFERENCE_DATA)
        path = os.path.join(*internal_manifest_path, 'CoordinateTransformation.1.json')
        records.extend(Constants.load_json(path).get(Constants.REFERENCE_DATA))
        results = Constants.load_json(r_path)
        for record in records:
            data = record[Constants.SYS_DATA]
            item_type = data.get('CoordinateReferenceSystemType', 'Transformation')
            code = data[Constants.CODE]
            kind = data.get(GeoRepository.CRS_KIND, '')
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
            logger.info(f"Anti-meridian box found for {extent.get('Name', '?')}")
            longitude = 0.5 * (extent['BoundingBoxEastBoundLongitude'] + 360 + extent['BoundingBoxWestBoundLongitude'])
            if longitude >= 360:
                longitude -= 360
        return longitude, latitude

    @staticmethod
    def __parse_epsg_wkt_workbook():
        path = os.path.join(*EpsgManifestGenerator.WKT_LOOKUP, 'CRS_CT_list.xlsx')
        items = []
        warnings.filterwarnings('ignore', category=UserWarning, module='openpyxl')
        wb = openpyxl.load_workbook(filename=path, data_only=True)
        for sheet_name in wb.sheetnames:
            sheet = wb[sheet_name]
            for row in sheet:
                code = ''
                wkt = ''
                for i, cell in enumerate(row):
                    v = str(cell.value).strip()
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
            logger.info(f'Created CRS {self.count} of {self.total}: "{self.__get_catalog_item_name(lb_crs)}"')
        if self.trf is not None and not self.__is_crs_based_on_wgs_84():
            self.count += 1
            trf = self.__create_trf(self.trf)
            logger.info(f'Created TRF {self.count} of {self.total}: "{self.__get_catalog_item_name(trf)}"')

        if self.crs is not None and self.trf is not None:
            self.count += 1
            eb = self.__create_bound_crs(override_name)
            logger.info(f'Created BoundCRS {self.count} of {self.total}: "{self.__get_catalog_item_name(eb)}"')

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
                crs = item.get(Constants.SYS_DATA)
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
                trf = item.get(Constants.SYS_DATA)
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
            if Constants.REFERENCE_DATA in j_obj:
                j_obj = j_obj[Constants.REFERENCE_DATA]
            for item in j_obj:
                record = item
                crs = CoordinateReferenceSystem.coordinate_reference_system_from_dict(item[Constants.SYS_DATA])
                record[Constants.SYS_DATA] = crs
                result[crs.id] = record
        return result

    @staticmethod
    def __load_trf_manifest() -> dict:
        result = {}
        path = os.path.join(*EpsgManifestGenerator.TRF_MANIFEST)
        if os.path.isfile(path):
            with open(path, "r", encoding=GeoRepository.UTF8) as text_file:
                j_obj = json.load(text_file)
            if Constants.REFERENCE_DATA in j_obj:
                j_obj = j_obj[Constants.REFERENCE_DATA]
            for item in j_obj:
                record = item
                trf = CoordinateTransformation.coordinate_transformation_from_dict(item[Constants.SYS_DATA])
                record[Constants.SYS_DATA] = trf
                result[trf.trf_id] = record
        return result

    def __save_crs_manifest(self):
        crs_list = []
        for catalog_item in self.crs_catalog.values():
            record = copy.deepcopy(catalog_item)
            crs = record[Constants.SYS_DATA] if \
                isinstance(record[Constants.SYS_DATA], dict) else \
                CoordinateReferenceSystem.coordinate_reference_system_to_dict(record[Constants.SYS_DATA])
            record[Constants.SYS_DATA] = crs
            crs_list.append(record)
        path = os.path.join(*EpsgManifestGenerator.CRS_MANIFEST)
        self.__clean_and_save_manifest(crs_list, path)

    def __save_trf_manifest(self):
        trf_list = []
        for catalog_item in self.trf_catalog.values():
            record = copy.deepcopy(catalog_item)
            trf = record[Constants.SYS_DATA] if isinstance(record[Constants.SYS_DATA], dict) \
                else CoordinateTransformation.coordinate_transformation_to_dict(record[Constants.SYS_DATA])
            record[Constants.SYS_DATA] = trf
            trf_list.append(record)
        path = os.path.join(*EpsgManifestGenerator.TRF_MANIFEST)
        self.__clean_and_save_manifest(trf_list, path)

    def __merge_crs_and_ct_manifests(self):
        crs_manifest_path = os.path.join(*EpsgManifestGenerator.CRS_MANIFEST)
        ct_manifest_path = os.path.join(*EpsgManifestGenerator.TRF_MANIFEST)
        crs_ct_manifest_path = os.path.join(*EpsgManifestGenerator.CRS_CT_MANIFEST)
        ManifestSortAndMerge().merge_and_sort_osdu_crs_ct_manifest(crs_manifest_path,
                                                                   ct_manifest_path,
                                                                   crs_ct_manifest_path,
                                                                   self.includeDeprecated)

    def __look_up_crs(self, code: str) -> Tuple[Union[CoordinateReferenceSystem.CoordinateReferenceSystem, None],
                                                Union[str, None]]:
        for key in self.crs_catalog.keys():
            if key.split(self.SEP)[-1] == code:
                record = self.crs_catalog[key]
                if isinstance(record.get(Constants.SYS_DATA, {}), CoordinateReferenceSystem.CoordinateReferenceSystem):
                    crs = record[Constants.SYS_DATA]
                else:
                    crs = CoordinateReferenceSystem.CoordinateReferenceSystem.from_dict(
                        record.get(Constants.SYS_DATA, {}))
                return crs, record.get('id')
        return None, None

    def __look_up_trf(self, code: str) -> Tuple[Union[CoordinateTransformation.CoordinateTransformation, None],
                                                Union[str, None]]:
        for key in self.trf_catalog.keys():
            if key and key.split(self.SEP)[-1] == code:
                record = self.trf_catalog[key]
                return record.get(Constants.SYS_DATA), record.get('id')
        return None, None

    def __look_up_eb_crs(self, c_code: str,
                         t_code: str) -> Tuple[Union[CoordinateReferenceSystem.CoordinateReferenceSystem, None],
                                               Union[str, None]]:
        for key, record in self.crs_catalog.items():
            if record[Constants.SYS_DATA].coordinate_reference_system_type.value == \
                    CoordinateReferenceSystem.CRSType.BOUND_CRS.value:
                c_c = str(record[Constants.SYS_DATA].source_crs.authority_code.code)
                t_c = str(record[Constants.SYS_DATA].transformation.authority_code.code)
                if c_c == c_code and t_c == t_code:
                    return record.get(Constants.SYS_DATA), record.get('id')
        crs, crs_id = self.__look_up_crs(c_code)
        if (crs
                and crs_id
                and (crs.code == '4326' or (crs.base_crs and str(crs.base_crs.authority_code.code) == '4326'))):
            return crs, crs_id
        return None, None

    @staticmethod
    def __swap_placeholders(records: list) -> list:
        serialized = json.dumps(records, indent=0)
        for idx, tag in enumerate(Constants.TAGS_TO_SWAP):
            swap = Constants.VALUES_FOR_TAGS[idx]
            if tag != swap:
                serialized = serialized.replace(tag, swap)
        return json.loads(serialized)

    @staticmethod
    def __clean_and_save_manifest(item_list: list, path: str):
        item_list = Cleaner.clean_nones(item_list)
        if len(item_list) > 0:
            item_list = EpsgManifestGenerator.__swap_placeholders(item_list)
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding=GeoRepository.UTF8) as text_file:
                j_obj = {'kind': EpsgManifestGenerator.MANIFEST_KIND, Constants.REFERENCE_DATA: item_list}
                json.dump(j_obj, text_file, indent=2, sort_keys=False)

    @staticmethod
    def __create_manifest_record(kind: str, identity: str,
                                 data: Union[CoordinateReferenceSystem.CoordinateReferenceSystem,
                                             CoordinateTransformation.CoordinateTransformation]) -> dict:
        et = kind.split(':')[2].split('.')[-1]
        return {'id': f'{Constants.SRN_NAMESPACE_PREFIX}:{et}:{identity}',
                'kind': kind, 'acl': Constants.ACL, 'legal': Constants.LEGAL, Constants.SYS_DATA: data}

    def __create_bound_crs_from_geo_repository(self, geo_repository_b_crs: dict):
        crs_code = geo_repository_b_crs.get(GeoRepository.BASE_CRS, {}).get(GeoRepository.CODE_KEY)
        trf_code = geo_repository_b_crs.get(GeoRepository.TRF, {}).get(GeoRepository.CODE_KEY)
        crs_code_s = str(crs_code)
        trf_code_s = str(trf_code)
        c_id = self.__create_lb_crs(crs_code_s)
        self.count += 1
        logger.info(f'Created CRS {self.count} of {self.total}: "{self.__get_catalog_item_name(c_id)}"')
        t_id = self.__create_trf(trf_code_s)
        self.count += 1
        logger.info(f'Created TRF {self.count} of {self.total}: "{self.__get_catalog_item_name(t_id)}"')
        crs, crs_id = self.__look_up_crs(crs_code_s)
        trf, trf_id = self.__look_up_trf(trf_code_s)
        if crs is None or trf is None:
            Logger.log_error_or_warning(f'Problems with BoundCRS {crs} {trf}')
            return 'No id'
        data = CoordinateReferenceSystem.CoordinateReferenceSystem()
        # Check the bound CRS's own deprecation status from GeoRepository (uses Deprecations array)
        b_crs_code = str(geo_repository_b_crs.get(GeoRepository.CODE_KEY, ''))
        data.inactive_indicator = self.__is_this_item_deprecated(b_crs_code, geo_repository_b_crs.get('Deprecations'), None)
        data.name = geo_repository_b_crs.get(GeoRepository.NAME)
        data.code_space = geo_repository_b_crs.get(GeoRepository.DATA_SOURCE, EpsgManifestGenerator.OVERRIDE_CODE_SPACE)
        code = geo_repository_b_crs.get(GeoRepository.CODE_KEY)
        record = self.__populate_common_bound_crs_properties(data, code, crs, crs_id, trf, trf_id)
        self.__attach_wkt2(data, "crs")
        # from repository record
        self.__extract_usage(geo_repository_b_crs, data)
        data.persistable_reference = self.__create_eb_pr(data)
        rd = geo_repository_b_crs.get(GeoRepository.REV_DATE)
        data.revision_date = datetime.datetime.fromisoformat(rd)
        # self.__extract_aliases(geo_repository_b_crs, data)  # not desired at the moment
        self.crs_catalog[data.id] = record
        self.count += 1
        logger.info(f'Created BoundCRS {self.count} of {self.total}: '
              f'"{self.__get_catalog_item_name(record.get(Constants.SYS_ID))}')
        return record.get('id')

    def __populate_common_bound_crs_properties(self,
                                               data: CoordinateReferenceSystem.CoordinateReferenceSystem,
                                               code: int,
                                               crs: CoordinateReferenceSystem.CoordinateReferenceSystem,
                                               crs_id: str,
                                               trf: CoordinateTransformation.CoordinateTransformation,
                                               trf_id: str) -> dict:
        data.code = str(code)
        data.code_as_number = code
        data.source_crs = self.__extract_crs(crs, CoordinateReferenceSystem.SourceCRS(), crs_id)
        data.transformation = self.__extract_b_crs_trf(trf, trf_id)
        data.kind = f'Bound{self.__kind_to_id(crs.kind)}'
        data.coordinate_reference_system_type = CoordinateReferenceSystem.CRSType.BOUND_CRS
        data.id = self.ID_EB_FMT.format(data.kind,
                                        data.source_crs.authority_code.authority,
                                        data.source_crs.authority_code.code,
                                        data.transformation.authority_code.authority,
                                        data.transformation.authority_code.code)
        record = self.__create_manifest_record(self.CRS_KIND, data.id, data)
        # borrow from crs:
        data.coordinate_system = crs.coordinate_system
        data.projection = crs.projection
        data.base_crs = crs.base_crs
        return record

    def __create_bound_crs(self, override_name: str):
        crs, crs_id = self.__look_up_crs(self.crs)
        trf, trf_id = self.__look_up_trf(self.trf)
        if crs is None or trf is None:
            Logger.log_error_or_warning(f'Problems with BoundCRS {self.crs} {self.trf}')
            return 'No id'
        data = CoordinateReferenceSystem.CoordinateReferenceSystem()
        # User-defined bound CRS: default to not deprecated
        data.inactive_indicator = False
        data.code_space = EpsgManifestGenerator.OVERRIDE_CODE_SPACE  # set via command line
        data.name = override_name if override_name is not None and override_name.strip() != '' \
            else self.__create_eb_name(crs, trf)
        code = crs.code_as_number * 1000 + trf.variant
        record = self.__populate_common_bound_crs_properties(data, code, crs, crs_id, trf, trf_id)
        self.__attach_wkt2(data, "crs")
        data.preferred_usage = self.__compute_preferred_usage(crs, trf)
        data.persistable_reference = self.__create_eb_pr(data)
        if data.preferred_usage:
            data.wgs84_coordinates = Wgs84Coordinates.generate_geo_json(data.preferred_usage.extent)
        data.revision_date = self.LAST_MODIFIED
        if data.preferred_usage:
            data.usages = self.__preferred_usage_to_usages(data.preferred_usage)
        self.__update_record(record)
        # self.crs_catalog[data.id] = record
        return record.get('id')

    def __update_record(self, cat_item: dict):
        if item := cat_item.get('data'):
            rid = item.id
            cat_dict = item.to_dict()
            upd = True
            if cat_other := self.crs_catalog.get(rid):
                other = cat_other['data'].to_dict()
                same = True
                for k, v in cat_dict.items():
                    if k == 'RevisionDate':
                        continue  # ignore RevisionDate changes
                    same = same and self.__is_record_same(v, other.get(k))
                upd = not same
            if upd:
                self.crs_catalog[rid] = cat_item

    def __is_record_same(self, value: Union[dict, list], o_value: Union[dict, list, None]) -> bool:
        if value and not o_value:
            return False
        same = True
        if isinstance(value, list) and isinstance(o_value, list):
            if len(value) != len(o_value):
                return False
            same = True
            for i, v in enumerate(value):
                same = same and self.__is_record_same(v, o_value[i])
        elif isinstance(value, dict) and isinstance(o_value, dict):
            for k, v in value.items():
                if k == 'RevisionDate':
                    continue  # ignore RevisionDate changes
                same = same and self.__is_record_same(v, o_value.get(k))
        else:
            same = value == o_value
        return  same

    def __create_eb_name(self,
                         crs: CoordinateReferenceSystem.CoordinateReferenceSystem,
                         trf: CoordinateTransformation.CoordinateTransformation) -> str:
        trf_version = trf.coord_tfm_version
        suffix = f' [{self.crs},{self.trf}]'
        if crs.coordinate_reference_system_type.value == 'ProjectedCRS':
            geo_name = crs.base_crs.name
            crs_name = crs.name  # e.g., 'ED50 / UTM zone 31N' or 'SWEREF99 TM'
            if '/' in crs_name:
                # First check if name contains a forward slash and use that.
                return crs_name.replace('/', f'* {trf_version} /', 1) + suffix
            # Else, check if name contains the base crs (it always should)
            # and replace that with the binding to the CT version.
            # I put this not as the always working first condition because this way we have the
            # option in OSDU to always add a slash after the base name :)
            if geo_name in crs_name:
                # return crs_name.replace(geo_name, geo_name + ' * ' + trf_version + ' /', 1)   # option to add a slash
                return crs_name.replace(geo_name, f'{geo_name} * {trf_version}', 1) + suffix
            else:  # else do your best constructing a bound name from the base geogCRS name and conversion name.
                op_name = crs.projection.name
                return f'{geo_name} * {trf_version} / {op_name}{suffix}'
        else:
            geo_name = crs.name
            return f'{geo_name} * {trf_version}{suffix}'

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
            Logger.log_error_or_warning(f'Error: Extent computation for BoundCRS failed {crs.id}')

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
            name = f'{u_2.name} (from bound transformation)'
            EpsgManifestGenerator.USAGE_REPORT['FromCT'] = EpsgManifestGenerator.USAGE_REPORT['FromCT'] + 1
        elif sb_2.includes_this(sb_1):  # sb_1 is enclosed in sb_2, no merge: take extent from u_1
            ext = EpsgManifestGenerator.__usage_ext_to_preferred_ext(e_1)
            name = f'{str(u_1.name)} (from coordinate reference system)'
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
            data.inactive_indicator = False
            data.code = code
            data.code_as_number = int(code)
            data.code_space = crs.get(GeoRepository.DATA_SOURCE, EpsgManifestGenerator.OVERRIDE_CODE_SPACE)
            t = GeoRepository.ENUM_LOOKUP[crs[GeoRepository.CRS_KIND]]
            id_part = self.__kind_to_id(crs[GeoRepository.CRS_KIND])
            data.coordinate_reference_system_type = t
            data.id = self.ID_FMT.format(id_part, data.code_space, code)
            data.name = crs.get(EpsgManifestGenerator.NAME_KEY)
            # Extract aliases if enabled
            if self.doAddAliases:
                self.extract_aliases(crs, data, self.aliasNamingSystems)
            data.datum = self.__extract_datum(crs.get('Datum'))
            data.kind = crs.get(GeoRepository.CRS_KIND)
            data.code_as_number = crs.get(Constants.CODE)
            data.base_crs = self.__extract_crs_from_dict(crs.get('BaseCoordRefSystem'),
                                                         CoordinateReferenceSystem.BaseCRS())
            data.projection = self.__extract_projection(crs.get('Projection'))
            rd = crs.get('RevisionDate')
            data.revision_date = datetime.datetime.fromisoformat(rd)
            data.description = crs.get('Remark')
            data.datum_ensemble = self.__extract_datum_ensemble(crs.get('DatumEnsemble'))
            self.__extract_usage(crs, data)
            data.coordinate_system = self.__extract_coordinate_system(crs.get('CoordSys'))
            cs_code = data.coordinate_system.authority_code.code
            horizontal_unit_symbol, vertical_unit_symbol = GeoRepository.get_unit_for_cs_axis(cs_code)
            data.coordinate_system.horizontal_axis_unit_id = self.__latest_version(
                self.units.look_up_id(horizontal_unit_symbol))
            data.coordinate_system.vertical_axis_unit_id = self.__latest_version(
                self.units.look_up_id(vertical_unit_symbol))
            self.__attach_wkt2(data, "crs")
            data.persistable_reference = self.__create_lb_pr(data.code_space, code, data.kind)
            if self.__is_this_item_deprecated(code, crs.get('Deprecations'), GeoRepository.CRS):
                data.inactive_indicator = True
            else:
                data.inactive_indicator = False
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
        if not deprecations:
            return False

        for dep in deprecations:
            if not isinstance(dep, dict):
                continue

            replaced_by = dep.get('ReplacedBy') or {}
            replaced_code = replaced_by.get(Constants.CODE)

            # Missing replacement info or replacement pointing to another code
            # means the item really is deprecated.
            if replaced_code is None:
                return True
            if str(replaced_code) != str(code):
                return True

        # All replacements refer back to the same code, effectively no-op
        return False

    def __create_trf(self, code: str) -> str:
        item_id = ''
        trf = GeoRepository.get_trf(code)
        if trf and len(trf) > 0:
            data = CoordinateTransformation.coordinate_transformation_from_dict(dict())
            data.inactive_indicator = False
            data.name = trf.get(self.NAME_KEY)
            # Extract aliases if enabled
            if self.doAddAliases:
                self.extract_aliases(trf, data, self.aliasNamingSystems)
            data.code = code
            data.code_as_number = int(code)
            data.variant = trf.get('Variant')
            data.code_space = trf.get(GeoRepository.DATA_SOURCE, EpsgManifestGenerator.OVERRIDE_CODE_SPACE)
            data.concatenated_transformations = self.__extract_concatenated_transformations(
                trf.get('CoordOperations'))
            t = CoordinateTransformation.CTType.TRANSFORMATION  # 'Transformation'
            if data.concatenated_transformations is not None:
                t = CoordinateTransformation.CTType.CONCATENATED_OPERATION  # 'ConcatenatedTransformation'
            data.coordinate_transformation_type = t
            data.trf_id = self.ID_TRF_FMT.format(data.code_space, code)
            rd = trf.get('RevisionDate')
            data.revision_date = datetime.datetime.fromisoformat(rd)
            data.source_crs = self.__extract_crs_from_dict(trf.get('SourceCrs'), CoordinateTransformation.SourceCRS())
            data.target_crs = self.__extract_crs_from_dict(trf.get('TargetCrs'), CoordinateTransformation.TargetCRS())
            self.__extract_usage(trf, data)
            if remark := trf.get('Remark'):
                data.description = remark
            data.coord_tfm_version = trf.get('CoordTfmVersion')
            data.method = self.__extract_trf_method(trf.get('Method'))
            data.accuracy = trf.get('Accuracy')
            data.kind = self.__determine_trf_kind(data)
            self.__attach_wkt2(data, "transformation")
            data.persistable_reference = self.__create_s_trf_pr(data.code_space, code, data)
            if self.__is_this_item_deprecated(code, trf.get('Deprecations'), None):
                data.inactive_indicator = True
            else:
                data.inactive_indicator = False
            record = self.__create_manifest_record(self.TRF_KIND, data.trf_id, data)
            self.trf_catalog[str(data.trf_id)] = record
            item_id = record.get('id')
        return item_id

    def __determine_trf_kind(self, data: CoordinateTransformation.CoordinateTransformation) -> Union[str, None]:
        code = str(data.source_crs.authority_code.code)
        crs = GeoRepository.get_crs(code)
        kind = crs.get(GeoRepository.CRS_KIND)
        if kind is not None and kind == 'vertical':
            return f'{kind.title()}{data.coordinate_transformation_type.value}'
        return str(data.coordinate_transformation_type.value)

    def __extract_concatenated_transformations(self, cts: Union[dict, None]) -> Union[list, None]:
        result = None
        if cts is not None:
            result = []
            for ct in cts:
                code = ct.get(Constants.CODE)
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
                      crs_id: Union[str, None]) -> Union[CoordinateReferenceSystem.BaseCRS,
                                                         CoordinateTransformation.SourceCRS,
                                                         CoordinateTransformation.TargetCRS, None]:
        crs = None
        if crs_in is not None and crs_id is not None:
            _crs_id = crs_id
            if not _crs_id.endswith(':'):
                _crs_id += ':'
            crs = target_type
            code = crs_in.code
            if isinstance(crs, CoordinateReferenceSystem.BaseCRS):
                family = CoordinateReferenceSystem
                ac_constructor = family.BaseCRSAuthorityCode
                crs.base_crsid = _crs_id
            elif isinstance(crs, CoordinateReferenceSystem.SourceCRS):
                family = CoordinateReferenceSystem
                ac_constructor = family.SourceCRSAuthorityCode
                crs.source_crsid = _crs_id
            elif isinstance(crs, CoordinateTransformation.SourceCRS):
                family = CoordinateTransformation
                ac_constructor = family.SourceCRSAuthorityCode
                crs.source_crsid = _crs_id
            else:
                family = CoordinateTransformation
                ac_constructor = family.TargetCRSAuthorityCode
                crs.target_crsid = _crs_id
            crs.authority_code = ac_constructor()
            crs.authority_code.code = int(code)
            crs.authority_code.authority = crs_in.code_space
            crs.name = crs_in.name
        return crs

    def __extract_b_crs_trf(self,
                            trf_in: CoordinateTransformation.CoordinateTransformation,
                            trf_id: Union[str, None]) -> \
            Union[CoordinateReferenceSystem.BoundTransformation, None]:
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
            geo_rep_crs = GeoRepository.get_crs(str(code))
            authority = geo_rep_crs.get(GeoRepository.DATA_SOURCE, EpsgManifestGenerator.OVERRIDE_CODE_SPACE) \
                if geo_rep_crs else EpsgManifestGenerator.OVERRIDE_CODE_SPACE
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
            crs.authority_code.authority = authority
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
            geo_rep_trf = GeoRepository.get_trf(str(code))
            authority = geo_rep_trf.get(GeoRepository.DATA_SOURCE, EpsgManifestGenerator.OVERRIDE_CODE_SPACE) \
                if geo_rep_trf else EpsgManifestGenerator.OVERRIDE_CODE_SPACE
            trf.authority_code.authority = authority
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
            prj.authority_code.authority = EpsgManifestGenerator.__authority_from_code(prj.authority_code.code)
            prj.name = prj_in.get(EpsgManifestGenerator.NAME_KEY)
        return prj

    def __extract_coordinate_system(self, cs: Union[dict, None]) -> \
            Union[CoordinateReferenceSystem.CoordinateSystem, None]:
        c_sys = None
        if cs is not None and len(cs) > 0:
            c_sys = CoordinateReferenceSystem.CoordinateSystem()
            c_sys.authority_code = CoordinateReferenceSystem.CoordinateSystemAuthorityCode()
            c_sys.authority_code.code = cs.get(EpsgManifestGenerator.CODE_KEY)
            c_sys.authority_code.authority = self.__authority_from_code(c_sys.authority_code.code)
            c_sys.name = cs.get(EpsgManifestGenerator.NAME_KEY)
        return c_sys

    def __extract_usage(self, geo_item: dict,
                        target_object: Union[
                            CoordinateReferenceSystem.CoordinateReferenceSystem,
                            CoordinateTransformation.CoordinateTransformation]):
        if isinstance(target_object, CoordinateReferenceSystem.CoordinateReferenceSystem):
            family = CoordinateReferenceSystem
        elif isinstance(target_object, CoordinateTransformation.CoordinateTransformation):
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
            usage.authority_code.authority = self.__authority_from_code(usage.authority_code.code)
            usage.scope = family.Scope()
            usage.scope.authority_code = family.ScopeAuthorityCode()
            usage.scope.authority_code.code = u.get('Scope', dict()).get(EpsgManifestGenerator.CODE_KEY)
            usage.scope.authority_code.authority = self.__authority_from_code(usage.scope.authority_code.code)
            usage.scope.name = u.get('Scope', dict()).get(EpsgManifestGenerator.NAME_KEY)
            usage.extent = self.__extract_extent(u.get('Extent'), family)
            if preferred is None:
                preferred = usage
            usages.append(usage)
        if usages:
            if len(usages) > 1:
                preferred = self.__merge_multi_usage(family, usages)
            target_object.usages = usages
            target_object.preferred_usage = family.PreferredUsage.from_dict(preferred.to_dict())
            target_object.wgs84_coordinates = Wgs84Coordinates.generate_geo_json(target_object.preferred_usage.extent)

    @staticmethod
    def extract_aliases(geo_item: dict,
                        target_object: Union[
                            CoordinateReferenceSystem.CoordinateReferenceSystem,
                            CoordinateTransformation.CoordinateTransformation],
                        naming_systems: Union[List[str], None] = None):
        """
        Extract aliases from GeoRepository response and populate the NameAlias property.
        
        Parameters:
        -----------
        geo_item: dict
            Dictionary created by the GeoRepository class (e.g., GeoRepository.get_crs(code))
        target_object: CoordinateReferenceSystem or CoordinateTransformation
            The data class object to populate with aliases
        naming_systems: List[str] or None
            List of naming systems to include. Can be names (e.g., ['ESRI', 'Equinor']) 
            or codes (e.g., ['90000000', '1000001']) or a mix of both.
            If None, all available aliases are included.
        """
        if isinstance(target_object, CoordinateReferenceSystem.CoordinateReferenceSystem):
            constructor = CoordinateReferenceSystem.AbstractAliasNames
        elif isinstance(target_object, CoordinateTransformation.CoordinateTransformation):
            constructor = CoordinateTransformation.AbstractAliasNames
        else:
            return
        aliases = []
        for geo_alias in geo_item.get(GeoRepository.ALIAS, []):
            naming_sys_info = geo_alias.get(GeoRepository.NAMING_SYSTEM, {})
            name_sys = naming_sys_info.get(GeoRepository.NAME)
            name_sys_code = str(naming_sys_info.get(GeoRepository.CODE_KEY, ''))
            # Filter by naming systems if specified (match by name OR code)
            if naming_systems is not None:
                if name_sys not in naming_systems and name_sys_code not in naming_systems:
                    continue
            rec_alias = constructor()
            rec_alias.alias_name = geo_alias.get(GeoRepository.ALIAS)
            if name_sys:
                rec_alias.naming_system = name_sys
            aliases.append(rec_alias)
        if aliases:
            target_object.name_alias = aliases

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
        extent_names_no_dupes = list(set(extent_names))
        if len(extent_names_no_dupes) == 1:
            # Remove duplicated extents from preferred if multiple usages have the same
            # (no need to do this check for scopes, only for extent)
            preferred.extent.name = extent_names_no_dupes[0]
            preferred.extent.description = descriptions[0]
        else:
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
                extent.authority_code.authority = self.__authority_from_code(e_code)
        return extent

    def __extract_datum(self, datum_in: Union[dict, None]) -> Union[CoordinateReferenceSystem.Datum, None]:
        datum = CoordinateReferenceSystem.Datum()
        if datum_in is not None:
            datum.authority_code = CoordinateReferenceSystem.DatumAuthorityCode()
            datum.authority_code.code = datum_in[EpsgManifestGenerator.CODE_KEY]
            datum.authority_code.authority = self.__authority_from_code(datum.authority_code.code)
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
                ensemble.authority_code.code = ac.get(Constants.CODE)
                ensemble.authority_code.authority = self.__authority_from_code(ensemble.authority_code.code)
        return ensemble

    @staticmethod
    def __extract_trf_method(method_in: Union[dict, None]) -> \
            Union[CoordinateTransformation.TransformationMethod, None]:
        method = None
        if method_in is not None:
            method = CoordinateTransformation.TransformationMethod()
            method.authority_code = CoordinateTransformation.MethodAuthorityCode()
            method.authority_code.code = method_in.get(EpsgManifestGenerator.CODE_KEY)
            method.authority_code.authority = EpsgManifestGenerator.__authority_from_code(method.authority_code.code)
            method.name = method_in.get(EpsgManifestGenerator.NAME_KEY)
        return method

    def __initialize_cache_file(self, file_path: str):
        directory = os.path.dirname(file_path)
        if not os.path.exists(directory):
            os.makedirs(directory)
        if not os.path.exists(file_path):
            with open(file_path, "w", encoding='utf-8') as f:
                json.dump({}, f, ensure_ascii=False, indent=4)

    def get_esri_wkt_from_local_cache(self, auth_code: str, entity_type: Literal["crs", "transformation"]) -> str:
        local_cache_file = GeoRepository.CRS_ESRI_WKT_CACHE if entity_type == "crs" else GeoRepository.CTS_ESRI_WKT_CACHE
        with open(local_cache_file, "r", encoding='utf-8') as f:
            cache_dict = json.load(f)
        return cache_dict.get(auth_code)

    def save_esri_wkt_cache(self, authority: str, code: str, esri_wkt: str, entity_type: Literal["crs", "transformation"], overwrite: bool = False):
        """Saves the ESRI WKT representation to the local cache file"""
        local_cache_file = GeoRepository.CRS_ESRI_WKT_CACHE if entity_type == "crs" else GeoRepository.CTS_ESRI_WKT_CACHE
        with open(local_cache_file, "r+", encoding='utf-8') as f:
            cache_dict = json.load(f)
            auth_code = f"{authority}:{code}"
            if auth_code not in cache_dict or cache_dict[auth_code] is None or overwrite:
                logger.info(f'...caching ESRI WKT for {auth_code}')
                cache_dict[auth_code] = esri_wkt
                f.seek(0)
                json.dump(cache_dict, f, ensure_ascii=False, indent=4)
                f.truncate()

    def __get_ogc_cache_file(self, entity_type: Literal["crs", "transformation"]) -> str:
        return GeoRepository.CRS_OGC_WKT_CACHE if entity_type == "crs" else GeoRepository.CTS_OGC_WKT_CACHE

    def get_ogc_wkt_from_local_cache(self, auth_code: str, entity_type: Literal["crs", "transformation"]) -> Union[str, None]:
        cache_path = self.__get_ogc_cache_file(entity_type)
        with open(cache_path, "r", encoding='utf-8') as f:
            cache_dict = json.load(f)
        return cache_dict.get(auth_code)

    def save_ogc_wkt_cache(self, authority: str, code: str, ogc_wkt: str, entity_type: Literal["crs", "transformation"], overwrite: bool = False):
        cache_path = self.__get_ogc_cache_file(entity_type)
        with open(cache_path, "r+", encoding='utf-8') as f:
            cache_dict = json.load(f)
            auth_code = f"{authority}:{code}"
            if overwrite or auth_code not in cache_dict or cache_dict[auth_code] is None:
                logger.info(f'...caching OGC WKT2 for {auth_code}')
                cache_dict[auth_code] = ogc_wkt
                f.seek(0)
                json.dump(cache_dict, f, ensure_ascii=False, indent=4)
                f.truncate()

    def __fetch_ogc_wkt2(self, authority: str, code: str, entity_type: Literal["crs", "transformation"], is_concatenated_operation: bool = False) -> Union[str, None]:
        try:
            # Refresh auth header before making request
            GeoRepository._GeoRepository__refresh_auth_header()
            if entity_type == "crs":
                return EsriWktDynamicGenerator.get_crs_wkt2_from_url(
                    GeoRepository.HEADERS,
                    GeoRepository.GEO_REPOSITORY_URL_ROOT,
                    code,
                    authority
                )
            if is_concatenated_operation:
                # Fetch OGC WKT2 for ConcatenatedOperation directly from GeoRepository
                concat_url = f"{GeoRepository.GEO_REPOSITORY_URL_ROOT}ConcatenatedOperation/{code}/export/?format=wkt&formatVersion=2"
                try:
                    response = requests.get(concat_url, headers=GeoRepository.HEADERS, timeout=60)
                    return response.text if response.ok else None
                except requests.exceptions.RequestException as err:
                    logger.error(f'Error on ConcatenatedOperation request {concat_url}: {err}.')
                    return None
            return EsriWktDynamicGenerator.get_ct_wkt2_from_url(
                GeoRepository.HEADERS,
                GeoRepository.GEO_REPOSITORY_URL_ROOT,
                code,
                authority
            )
        except Exception as err:
            logger.warning(f'Failed to download OGC WKT2 for {entity_type} code {code}: {err}')
            return None

    def get_or_fetch_ogc_wkt2(self, authority: Union[str, None], code: Union[str, None], entity_type: Literal["crs", "transformation"], is_concatenated_operation: bool = False) -> Union[str, None]:
        if not authority or not code:
            return None
        auth_code = f"{authority}:{code}"
        ogc_wkt = self.get_ogc_wkt_from_local_cache(auth_code, entity_type)
        if ogc_wkt:
            return ogc_wkt
        ogc_wkt = self.__fetch_ogc_wkt2(authority, code, entity_type, is_concatenated_operation)
        if ogc_wkt:
            self.save_ogc_wkt_cache(authority, code, ogc_wkt, entity_type)
        return ogc_wkt

    def __attach_wkt2(self, entity: Union[CoordinateReferenceSystem.CoordinateReferenceSystem, CoordinateTransformation.CoordinateTransformation], entity_type: Literal["crs", "transformation"]):
        if not hasattr(entity, 'ogc_well_known_text2'):
            return
        if getattr(entity, 'ogc_well_known_text2', None):
            return
        is_concatenated_operation = (
            entity_type == "transformation" and 
            hasattr(entity, 'coordinate_transformation_type') and 
            entity.coordinate_transformation_type == CoordinateTransformation.CTType.CONCATENATED_OPERATION
        )
        ogc_wkt = self.get_or_fetch_ogc_wkt2(getattr(entity, 'code_space', None), getattr(entity, 'code', None), entity_type, is_concatenated_operation)
        if ogc_wkt:
            entity.ogc_well_known_text2 = ogc_wkt

    def get_esri_wkt_crs(self, authority: str, code: str, entity_type: Literal["crs", "transformation"]) -> str:
        esri_wkt = self.get_esri_wkt_from_local_cache(f"{authority}:{code}", entity_type)
        if esri_wkt is None:
            ogc_wkt = self.get_or_fetch_ogc_wkt2(authority, code, entity_type)
            if ogc_wkt:
                auth_code = PersistableReference.AuthorityCode(authority, code)
                try:
                    esri_wkt = EsriWktDynamicGenerator.generate_esri_wkt_formatted_output_crs(ogc_wkt, auth_code)
                except Exception as err:
                    logger.warning(f'Failed to convert OGC WKT2 to ESRI WKT for {authority}:{code}: {err}')
                    esri_wkt = None
            if esri_wkt is None:
                auth_code = PersistableReference.AuthorityCode(authority, code)
                esri_wkt = EsriWktDynamicGenerator.get_esri_for_crs(
                    GeoRepository.HEADERS, 
                    GeoRepository.GEO_REPOSITORY_URL_ROOT, 
                    auth_code
                )
            if esri_wkt:
                self.save_esri_wkt_cache(authority, code, esri_wkt, entity_type)
        return esri_wkt
    
    def get_esri_wkt_trf(self, authority: str, code: str, accuracy: str, entity_type: Literal["crs", "transformation"]) -> str:
        esri_wkt = self.get_esri_wkt_from_local_cache(f"{authority}:{code}", entity_type)
        if esri_wkt is None:
            ogc_wkt = self.get_or_fetch_ogc_wkt2(authority, code, entity_type)
            if ogc_wkt:
                try:
                    esri_wkt = GeogTran(ogc_wkt).generate_esri_wkt_for_ct()
                except Exception as err:
                    logger.warning(f'Failed to convert OGC WKT2 to ESRI WKT for CT {authority}:{code}: {err}')
                    esri_wkt = None
            if esri_wkt is None:
                auth_code = PersistableReference.AuthorityCode(authority, code)
                esri_wkt = EsriWktDynamicGenerator.get_esri_for_ct(
                    GeoRepository.HEADERS,  
                    GeoRepository.GEO_REPOSITORY_URL_ROOT, 
                    auth_code
                )
            if esri_wkt:
                self.save_esri_wkt_cache(authority, code, esri_wkt, entity_type)
        return esri_wkt

    def __create_lb_pr(self, authority: str, code: str , kind: str) -> Union[str, None]:
        pr = None
        info = self.esri.LOOKUP_CRS.get(code)
        if self.doDynamicWKT is None and info is not None:
            wkt = info.get('wkt')
            name = info.get('name')
            if wkt is not None and name is not None:
                auth_code = PersistableReference.AuthorityCode(authority, code)
                lb = PersistableReference.LateBoundCRS(name, PersistableReference.HorzLateBoundCRSType.LBC, wkt,
                                                       auth_code, self.PR_VERSION)
                pr = json.dumps(lb.to_dict(), sort_keys=True, separators=(',', ':'))
        else:
            auth_code = PersistableReference.AuthorityCode(authority, code)
            if 'geocentric' not in kind:
                wkt = self.get_esri_wkt_crs(authority, code, "crs")
                if wkt is not None:
                    name = wkt.split(',')[0].split('"')[1].strip('\\')
                    lb = PersistableReference.LateBoundCRS(name, PersistableReference.HorzLateBoundCRSType.LBC, wkt,
                                                           auth_code, self.PR_VERSION)
                    pr = json.dumps(lb.to_dict(), sort_keys=True, separators=(',', ':'))
        return pr


    def __get_trf_accuracy(self, trf: Union[CoordinateTransformation.CoordinateTransformation]) -> str:
        accuracy = trf.accuracy
        if accuracy is not None:
            if accuracy.is_integer():
                accuracy = str(int(accuracy))  # Remove the decimal part if it's .0
            else:
                accuracy = str(accuracy)  # Keep the decimal part otherwise
        return accuracy


    def __create_s_trf_pr(self, authority: str, code: str,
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
            if self.doDynamicWKT is None and info is not None:
                wkt = info.get('wkt')
                name = info.get('name')
                if wkt is not None and name is not None:
                    auth_code = PersistableReference.AuthorityCode(authority, code)
                    pr = PersistableReference.SingleCT(name, PersistableReference.SingleCTType.ST, wkt,
                                                       auth_code, self.PR_VERSION)
            else:
                auth_code = PersistableReference.AuthorityCode(authority, code)
                trf_accuracy = self.__get_trf_accuracy(trf)
                wkt = self.get_esri_wkt_trf(authority, code, trf_accuracy, "transformation")
                if wkt is not None:
                    name = wkt.split(',')[0].split('"')[1].strip('\\')
                    pr = PersistableReference.SingleCT(name, PersistableReference.SingleCTType.ST, wkt,
                                                           auth_code, self.PR_VERSION)
                    
        # Check whether the transformation method is in the list of methods to modify
        pr_dict = pr.to_dict() if pr else None
        if (
            pr_dict 
            and trf.kind != 'ConcatenatedOperation' 
            and self.doNotReduceBadekas is False 
            and trf.method.authority_code.code in EpsgManifestGenerator.CT_METHODS_TO_MODIFY
        ):
            pr_dict["wkt"], need_to_update_cache = self.strip_down_mol_badekas_10_to_7_param(pr_dict, trf.method.authority_code.code)

            if need_to_update_cache:
                pr_dict["authCode"]["auth"] = EpsgManifestGenerator.OVERRIDE_CODE_SPACE
                self.save_esri_wkt_cache(authority, code, pr_dict["wkt"], "transformation", overwrite=True)
        
        if pr_dict:
            return json.dumps(pr_dict, sort_keys=True, separators=(',', ':'))
        return None

    def __create_eb_pr(self, crs: CoordinateReferenceSystem.CoordinateReferenceSystem) -> Union[str, None]:
        pr = None
        try:
            c_r = self.__catalog_look_up(crs.source_crs.source_crsid)
            if not c_r.persistable_reference:
                raise EpsgManifestGeneratorException(f'No PersistableReference for {crs.name} '
                                                     f'because {c_r.name} has no PersistableReference.')
            crs_pr = PersistableReference.LateBoundCRS.from_dict(json.loads(c_r.persistable_reference))
            t_r = self.__catalog_look_up(crs.transformation.transformation_id)
            if not t_r.persistable_reference:
                raise EpsgManifestGeneratorException(f'No PersistableReference for {crs.name} '
                                                     f'because {t_r.name} has no PersistableReference.')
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
            auth_code = PersistableReference.AuthorityCode(crs.code_space, crs.code)
            eb_pr.auth_code = auth_code
            eb_pr.ver = self.PR_VERSION
            pr_dict = Cleaner.clean_nones(eb_pr.to_dict())

            # Check wheter the transformation method is in the list of methods to modify
            if t_r.kind != 'ConcatenatedOperation' and t_r.method.authority_code.code in EpsgManifestGenerator.CT_METHODS_TO_MODIFY:
                dkey = "singleCT" if "singleCT" in pr_dict else "compoundCT"
                pr_trf_dict = json.loads(t_r.persistable_reference)
                # Replace the transformation with the modified one
                pr_dict[dkey] = pr_trf_dict  # Transformation is already fixed on this stage


            # Dump the PersistableReference dict to a string
            pr = json.dumps(pr_dict, sort_keys=True, separators=(',', ':'))

        except EpsgManifestGeneratorException as e:
            logger.warning(e)
        except json.JSONDecodeError as e:
            logger.warning(f'Warning: No persistableReference string created: {str(e)}')
        return pr
    
    @staticmethod
    def get_geogtran_method(ct_wkt: str) -> str:
        """Extract CT method from ESRI WKT"""
        ct_method = ct_wkt.split('METHOD')[1].split(',')[0].replace('[', '').replace('"', '').replace(']','')
        return ct_method
    
    @staticmethod
    def strip_down_mol_badekas_10_to_7_param(trf_pr_ref: dict, ct_method_code: int) -> Union[str, bool]:
        """Strips down a Molodensky-Badekas transformation from 10 parameters to 7 parameters"""
        ct_esri_wkt = trf_pr_ref["wkt"]
        need_to_update_cache = True
        if EpsgManifestGenerator.get_geogtran_method(ct_esri_wkt) != 'Molodensky_Badekas':
            authcode = f"{trf_pr_ref['authCode']['auth']}:{trf_pr_ref['authCode']['code']}"
            logger.info(f'Transformation {authcode} is alredy compressed. Using the ESRI WKT from cache.')
            return ct_esri_wkt, False
        modified_esri_wkt = convert_mbadekas_to_helmert_wkt(ct_esri_wkt, ct_method_code)
        return modified_esri_wkt, need_to_update_cache
   
    @staticmethod
    def __latest_version(item_id: Union[str, None]) -> Union[str, None]:
        if item_id is not None and len(item_id) > 0:
            item_id = EpsgManifestGenerator.LATEST_VERSION_ID.format(item_id)
            return item_id
        return None

    def __catalog_look_up(self, cat_id: str) -> Union[CoordinateReferenceSystem.CoordinateReferenceSystem,
                                                      CoordinateTransformation.CoordinateTransformation, None]:
        result = None
        cat_id = cat_id.removesuffix(':')
        if cat_id.startswith(Constants.SRN_NAMESPACE_PREFIX):
            if 'CoordinateReferenceSystem' in cat_id:
                cat_id = cat_id.split('reference-data--CoordinateReferenceSystem:')[-1]
                catalog_item = self.crs_catalog.get(cat_id)
            else:
                cat_id = cat_id.split('reference-data--CoordinateTransformation:')[-1]
                catalog_item = self.trf_catalog.get(cat_id)
            result = catalog_item.get(Constants.SYS_DATA)
        return result

    @staticmethod
    def __set_desired_catalog_path(source: str) -> Union[str, None]:
        if os.path.isfile(source) and os.path.exists(source):
            logger.info(os.path.abspath(source))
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
                Logger.log_error_or_warning(f'No matching CRS found: {str(crs_spc)} - name: {crs_spc.name()}')
            elif pr is None:
                Logger.log_error_or_warning(no_pr_fmt.format(str(crs_spc), crs_spc.name()))
        for trf_spc in self.desired_catalog.trf_s:
            code = trf_spc.code()
            trf, trf_id = self.__look_up_trf(code)
            ok = self.__compare_trf_ids(str(trf_spc), trf_id)
            pr = trf.persistable_reference if trf is not None else None
            if not ok:
                Logger.log_error_or_warning(f'No matching TRF found: {str(trf_spc)} - name: {trf_spc.name()}')
            elif pr is None:
                Logger.log_error_or_warning(no_pr_fmt.format(str(trf_spc), trf_spc.name()))
        for crs_spc in self.desired_catalog.ebc_s:
            c_code = crs_spc.eb_crs_code()
            t_code = crs_spc.eb_trf_code()
            crs, crs_id = self.__look_up_eb_crs(c_code, t_code)
            if crs is None or crs_id is None:
                Logger.log_error_or_warning(f'No matching BoundCRS found: {str(crs_spc)} - name: {crs_spc.name()}')

            elif crs.persistable_reference is None:
                Logger.log_error_or_warning(no_pr_fmt.format(str(crs_spc), crs_spc.name()))

    @staticmethod
    def __report_last_change():
        change = GeoRepository.get_last_change()
        logger.info('IOGP Revision status as per last VersionHistory record:')
        for key, value in change.items():
            logger.info(f'  {key}: {value}')

    @staticmethod
    def __compare_ids(expected: str, actual: str) -> bool:
        return expected == actual

    @staticmethod
    def __compare_trf_ids(expected: str, actual: str) -> bool:
        return expected == actual

    @staticmethod
    def __is_desired_catalog_required(arguments: argparse.Namespace):
        return arguments.crs is None and arguments.trf is None and \
               arguments.doBoundCRSs is None and arguments.doWgs84CRSs is None

    def __catalog_from_geo_repository(self, arguments: argparse.Namespace):
        crs_items = []
        eb_items = []
        trf_items = []
        logger.info(f"Arguments: doAnyCRSs={arguments.doAnyCRSs}, doBoundCRSs={arguments.doBoundCRSs}, doCTs={arguments.doCTs}")
        if arguments.doAnyCRSs:
            logger.info("Loading CRS from GeoRepository (doAnyCRSs)...")
            crs_items.extend(GeoRepository.load_any_crs())
            logger.info(f"Loaded {len(crs_items)} CRS items from doAnyCRSs")
        if arguments.doWgs84CRSs:
            crs_items.extend(GeoRepository.load_wgs84_crs())
        if arguments.doCTs:
            trf_items.extend(GeoRepository.load_any_cts())
        if arguments.doBoundCRSs:
            logger.info("Loading BoundCRS from GeoRepository (doBoundCRSs)...")
            ebs, wgs = GeoRepository.load_all_bound_crs()
            eb_items.extend(ebs)
            crs_items.extend(wgs)
            logger.info(f"Loaded {len(ebs)} BoundCRS and {len(wgs)} WGS items from doBoundCRSs")
        self.total = len(crs_items) + len(trf_items) + len(eb_items) * 3
        logger.info(f"Total items to process: {self.total} (CRS: {len(crs_items)}, TRF: {len(trf_items)}, BoundCRS: {len(eb_items)})")
        for item in crs_items:
            lb_crs = self.__create_lb_crs(item)
            self.count += 1
            logger.info(f'Created CRS {self.count} of {self.total}: "{self.__get_catalog_item_name(lb_crs)}"')
        for item in trf_items:
            trf = self.__create_trf(item)
            self.count += 1
            logger.info(f'Created TRF {self.count} of {self.total}: "{self.__get_catalog_item_name(trf)}"')
        for item in eb_items:
            self.__create_bound_crs_from_geo_repository(item)
        self.__save_crs_manifest()  # save any cached changes
        self.__save_trf_manifest()  # save any cached changes

    @staticmethod
    def __authority_from_code(code: Union[str, int]) -> str:
        code_as_number = code if isinstance(code, int) else int(code)
        if code_as_number > EpsgManifestGenerator.NON_EPSG_RANGE:
            return EpsgManifestGenerator.OVERRIDE_CODE_SPACE
        return EpsgManifestGenerator.EPSG


class UnitOfMeasures(object):
    PATH = [os.path.dirname(os.path.dirname(os.path.dirname(__file__))), 'Manifests', 'reference-data',
            'OPEN', 'UnitOfMeasure.1.json']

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
            items = j_obj.get(Constants.REFERENCE_DATA, list())
            result = {}
            for item in items:
                key = item.get(Constants.SYS_DATA, dict()).get(Constants.CODE)
                if key is not None:
                    result[key] = item
            return result
        except json.decoder.JSONDecodeError as err:
            Logger.error_abort(f'Error loading JSON {path}: {str(err)}.')


if __name__ == '__main__':
    EpsgManifestGenerator()
