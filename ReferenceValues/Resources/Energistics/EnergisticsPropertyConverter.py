import copy
import os
import openpyxl
import json
from operator import attrgetter
from openpyxl.worksheet.worksheet import Worksheet
from openpyxl.workbook import Workbook
from openpyxl.utils.cell import coordinate_from_string
import urllib
import math
from typing import Tuple, Union
import argparse
import re
from csv import reader, DictReader


class Utility(object):
    def __init__(self):
        pass  # nothing to do here

    @staticmethod
    def load_json(path):
        """Load a JSON file given as path"""
        try:
            with open(path, "r") as text_file:
                j_obj = json.load(text_file)
            return j_obj
        except json.decoder.JSONDecodeError as err:
            print(f'Error loading JSON {path}: {str(err)}.')
            exit(-1)

    @staticmethod
    def save_json(json_doc, path, sort_keys=False):
        """Save a JSON schema to a file given as path"""
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w") as text_file:
            json.dump(json_doc, text_file, sort_keys=sort_keys, indent=2)

    @staticmethod
    def get_repo_root() -> str:
        file_path = os.path.abspath(__file__)
        return os.path.dirname(os.path.dirname(os.path.dirname(file_path)))

    @staticmethod
    def get_current_root() -> str:
        return os.path.dirname(os.path.abspath(__file__))

    @staticmethod
    def almost_equal(x: float, y: float, epsilon: float) -> bool:
        rel_diff = abs(x - y) / (1.0 + 0.5 * (abs(x) + abs(y)))
        return rel_diff == 0 if epsilon == 0 else rel_diff < epsilon

    @staticmethod
    def camel_case_split(text):
        words = re.sub(r'((?<=[a-z])[A-Z]|(?<!\A)[A-Z](?=[a-z]))', r' \1', text)
        return words.title()

    @staticmethod
    def get_code_from_id(record_id: str) -> str:
        code = ':'.join(record_id[:-1].split(':')[2:])
        return urllib.parse.unquote(code)

    @staticmethod
    def id_from_code(p_type: str, pid: str) -> str:
        return f'{EnergisticsPropertyConverter.SRN_NAMESPACE_PREFIX}:reference-data--{p_type}:{pid}:'


class Constants(object):
    PARTITION = '{{NAMESPACE}}'
    RAW_E_UOM = 'EnergisticsUoM.json'
    POSC = 'Energistics.POSC'
    OPEN_SPIRIT = 'Energistics.OpenSpirit'
    OPEN_SPIRIT_JSON = 'OpenSpirit.json'
    EPSG = 'Energistics.EPSG'
    RP66_V1 = 'Energistics.RP66_V1'
    RP66_V2 = 'Energistics.RP66_V2'
    REPO_ROOT = Utility.get_repo_root()
    ENERGISTICS_ROOT = Utility.get_current_root()
    DISPLAY_NAME_TEMPLATE = 'DisplayNameAliasesTemplate.json'
    DISPLAY_NAME_MAPPING = 'DisplayNameAliasesMapping.json'
    STD_TRANSLATE = {'Name': 'Name',
                     'Description': 'Description',
                     'Code': 'Code',
                     'Source': 'Publication',
                     'AliasName_1': 'AliasName_1',
                     'AliasNameTypeID_1': 'AliasNameTypeID_1',
                     'DefinitionOrganisationID_1': 'DefinitionOrganisationID_1'
                     }
    SUCCESS = 'Reference value workbook {} was created successfully.'
    XLS_ERROR = 'Error: no permission to write {} - file opened in Excel?'
    FIXED = {'Authority': 'OSDU, Schlumberger',
             'Revision': '2021-03-05T12:00:00+00:00'}
    DATA = 'data'
    REFERENCE_DATA = 'ReferenceData'
    WARN = 'Error: no permission to write {} - file opened in Excel?'
    COMPANY_CODE_LUT = {}
    COMPANY_NAME_LUT = {}
    LOGGING_METHOD_LUT = {
        'Coiled_Tubing': 'CoiledTubing',
        'Distributed_Measurement': 'DistributedMeasurement',
        'Logging While Drilling': 'LoggingWhileDrilling',
        'Measurement While Drilling': 'LoggingWhileDrilling',
        'Measurement While Drilling / Logging While Drilling': 'LoggingWhileDrilling',
        'MWD': 'LoggingWhileDrilling',
        'Subsea_Sensor': 'SubseaSensor',
        'Surface_Sensor': 'SurfaceSensor',
        'Wireline': 'Wireline'
    }

    @staticmethod
    def create_id(fmt: str, codes: list):
        return Constants.PARTITION + fmt.format(*codes)


class GeneratorOptions(object):
    def __init__(self):
        parser = argparse.ArgumentParser(
            description="Convert Energistics resources into OSDU reference-value workbooks.")
        parser.add_argument('-c',
                            help='LogCurveType, ToolType, ToolClass parsing (PWLS 3), default false',
                            action='store_true', default=False)
        parser.add_argument('-f', help='MainFamilies and Families',
                            action='store_true', default=False)
        parser.add_argument('-p', help='PropertyType parsing (PWLS 3)',
                            action='store_true', default=False)
        parser.add_argument('-uq', help='UnitQuantity V1 parsing and workbook generation',
                            action='store_true', default=False)
        parser.add_argument('-uom', help='UnitOfMeasure V1 parsing and workbook generation',
                            action='store_true', default=False)
        parser.add_argument('-uom_symbols', help='UnitOfMeasure V1 parsing and symbol alias map generation',
                            action='store_true', default=False)
        parser.add_argument('-lis', help='LIS/LAS legacy unit csv parsing and symbol alias map generation',
                            action='store_true', default=False)
        parser.add_argument('-workbook', help='Transfer definitions to the workbook, default False.',
                            action='store_true', default=False)
        arguments = parser.parse_args()
        self.property_type = arguments.p
        self.families = arguments.f
        self.curve_type = arguments.c
        self.unit_quantity = arguments.uq
        self.unit_of_measure = arguments.uom
        self.unit_symbol_mapping = False
        self.lis = arguments.lis
        if arguments.uom_symbols:
            self.unit_of_measure = True
            self.unit_symbol_mapping = True


class UnitEssence(object):
    def __init__(self, code: str, scale: float, offset: float, dim: str):
        self.essence = {
            "scaleOffset": {
                "scale": scale,
                "offset": offset
            },
            "symbol": code,
            "baseMeasurement": {
                "ancestry": dim,
                "type": "UM"
            },
            "type": "USO"
        }

    def persistable_reference(self) -> str:
        return json.dumps(self.essence, separators=(',', ':'))


class UnitQuantityEssence(object):
    def __init__(self, dim: str):
        self.essence = {
            "baseMeasurement": {
                "ancestry": dim,
                "type": "UM"
            }}

    def persistable_reference(self) -> str:
        return json.dumps(self.essence, separators=(',', ':'))


class LisSymbolMapBuilder(object):
    EPS = 1e-15
    STANDARD_FORM = 'Standard Form'
    OVERRIDE_LIST = ['dB', 'dB/m', 'dB.W', 'V/dB']
    REL_PATH = ['EnergisticsMappings', 'OSDU']
    UOM_ID = ':reference-data--UnitOfMeasure:{}:'
    DIM_ID = ':reference-data--UnitQuantity:{}:'
    EX_UOM_ID = ':reference-data--ExternalUnitOfMeasure:{}::{}:'
    EX_DIM_ID = ':reference-data--ExternalUnitQuantity:{}::{}:'
    MAP_STATE_ID = ':reference-data--CatalogMapStateType:{}:'
    LIS_LAS = 'LIS-LAS'
    SLB_DIM = 'SLB-OSDD'
    EXT_NAMESPACE_ID = ':reference-data--ExternalCatalogNamespace:{}:'
    DEFAULT = {
        'Authority': 'Schlumberger',
        'Revision': '2021-10-08T12:00:00Z'
    }

    def __init__(self):
        self.lis_dictionary = {}
        self.lis_dim_dictionary = {}
        path = os.path.join(Utility.get_current_root(), *self.REL_PATH, 'Slb-UnitDimension.csv')
        self.__build_unit_dimension_dictionary(path)
        path = os.path.join(Utility.get_current_root(), *self.REL_PATH, 'LIS-Units-OSDD.csv')
        self.__build_unit_dictionary(path)
        self.summary = []
        self.units = {}
        self.unit_quantities = {}
        self.__load_energistcs_catalog()
        self.other_dim_maps = UnitQuantityAliasMappings()
        self.other_maps = UnitOfMeasureAliasMappings(
            sources=['EPSG.json', Constants.OPEN_SPIRIT_JSON, 'POSC.json', 'RP66_V1.json', 'RP66_V2.json'],
            def_organizations=[Constants.EPSG, Constants.OPEN_SPIRIT, Constants.POSC, Constants.RP66_V1,
                               Constants.RP66_V2]
        )
        self.__complete_external_unit_quantity()
        self.__create_mappings()
        self.__find_conversions()
        self.__find_conversions()
        for key, value in self.lis_dictionary.items():
            self.__add_summary_record(key, value)
        self.__save_summary()
        self.__save_external_unit_of_measure()
        self.__save_external_unit_quantity()

    def __find_conversions(self):
        for key, value in self.lis_dictionary.items():
            state = self.__state_from_relationship(value)
            if state in ['corrected', 'conversion', 'precision']:
                if base_of_conversion := self.__find_base_of_conversion(value):
                    value['CorrectToExternalUnitOfMeasureID'] = base_of_conversion
                else:
                    print(f"No conversion found: {key} ({value['Name']}) {state} - {value['Dimension']}")

    def __find_base_of_conversion(self, ref_value: dict) -> Union[str, None]:
        dim = ref_value.get('Dimension')
        ref_code = ref_value.get('Code')
        scale = ref_value.get('Scale')
        if not dim and not scale:
            return None
        result = None
        tn = 10000000
        for value in self.lis_dictionary.values():
            v_dim = value.get('Dimension', '')
            ctn = value.get('Create Trans', 10000000)
            state = self.__state_from_relationship(value)
            if v_dim == dim and value.get('Offset', -1.0) == 0.0 and value.get('Scale', 2.0) == 1.0 and \
                    state == 'identical' and ctn < tn:
                tn = ctn
                result = Constants.create_id(self.EX_UOM_ID,
                                             [self.LIS_LAS, urllib.parse.quote(value.get('ID', 'Error'), safe=':')])
        if result:
            return result
        s_ratio = 1e31
        for value in self.lis_dictionary.values():
            v_dim = value.get('Dimension', '')
            code = value.get('Code')
            ratio = value.get('Scale') / scale
            uom = value.get('UnitOfMeasureID')
            if not uom:
                continue
            if ratio < 1.0:
                ratio = 1.0 / ratio
            if v_dim == dim and ref_code != code and ratio < s_ratio:
                s_ratio = ratio
                result = Constants.create_id(self.EX_UOM_ID,
                                             [self.LIS_LAS, urllib.parse.quote(value.get('ID', 'Error'), safe=':')])
        return result

    @staticmethod
    def __state_from_relationship(value: dict) -> str:
        return value.get('MapStateID', ':::').split(':')[2]

    def __save_external_unit_of_measure(self):
        root = Utility.get_repo_root()
        target = os.path.join(root, 'Authoring', 'ExternalUnitOfMeasure.1.0.0.xlsx')
        columns = ["Name", "AliasName_1", "AliasNameTypeID_1", "DefinitionOrganisationID_1", "EffectiveDateTime_1",
                   "TerminationDateTime_1", "ID", "InactiveIndicator", "Description", "Code", "Authority",
                   "Publication", "Revision", "CoefficientA", "CoefficientB", "CoefficientC", "CoefficientD",
                   "ExistenceKind", "CorrectToExternalUnitOfMeasureID", "ExternalUnitQuantityID", "IsBaseUnit",
                   "MapStateID", "NamespaceID", "PersistableReference", "Source", "UnitDimensionCode",
                   "UnitDimensionName", "UnitOfMeasureID", "UnitQuantityID"]
        translate = {col: col for col in columns}
        translate['Remarks'] = 'Description'
        translate['Namespace'] = 'NamespaceID'
        if os.path.exists(target):
            wb = openpyxl.load_workbook(filename=target, data_only=True)
            ws = wb['ExternalUnitOfMeasure']
            ReferenceDataWorkBook.populate_worksheet(ws, translate, {}, self.lis_dictionary)
            try:
                wb.save(target)
                print(Constants.SUCCESS.format(target))
            except PermissionError:
                print(EnergisticsPropertyConverter.WARN.format(target))

    def __save_external_unit_quantity(self):
        root = Utility.get_repo_root()
        target = os.path.join(root, 'Authoring', 'ExternalUnitQuantity.1.0.0.xlsx')
        columns = ['Name', 'AliasName_1', 'AliasNameTypeID_1', 'DefinitionOrganisationID_1', 'EffectiveDateTime_1',
                   'TerminationDateTime_1', 'ID', 'InactiveIndicator', 'Description', 'Code', 'Authority',
                   'Publication', 'Revision', 'BaseForConversion', 'ExistenceKind', 'MemberUnits[]', 'MapStateID',
                   'NamespaceID', 'ParentUnitQuantity', 'PersistableReference', 'UnitDimension', 'UnitQuantityID']
        translate = {col: col for col in columns}
        translate['Remarks'] = 'Description'
        translate['Namespace'] = 'NamespaceID'
        translate['MemberUnits'] = 'MemberUnits[]'
        if os.path.exists(target):
            wb = openpyxl.load_workbook(filename=target, data_only=True)
            ws = wb['ExternalUnitQuantity']
            fixed = {
                'Authority': 'Schlumberger',
                'Revision': '2021-10-08T12:00:00Z'
            }
            ReferenceDataWorkBook.populate_worksheet(ws, translate, fixed, self.lis_dim_dictionary)
            try:
                wb.save(target)
                print(Constants.SUCCESS.format(target))
            except PermissionError:
                print(EnergisticsPropertyConverter.WARN.format(target))

    def __complete_external_unit_quantity(self):
        ns_id = Constants.create_id(self.EXT_NAMESPACE_ID, [self.SLB_DIM])
        for key, value in self.lis_dim_dictionary.items():
            energistics, map_state = self.other_dim_maps.find_map_to_energistics(key)
            value['Name'] = key
            value['PersistableReference'] = UnitQuantityEssence(key).persistable_reference()
            value['NamespaceID'] = ns_id
            value['ID'] = key
            value['Code'] = f'{self.SLB_DIM}::{key}'
            if energistics:
                value['UnitQuantityID'] = Constants.create_id(self.DIM_ID, [urllib.parse.quote(energistics, safe=':')])
                value['MapStateID'] = Constants.create_id(self.MAP_STATE_ID, [map_state])
            else:
                cf = value['Canonical Form']
                if eu := self.units.get(cf):
                    value['UnitQuantityID'] = Constants.create_id(self.DIM_ID,
                                                                  [urllib.parse.quote(eu['dimension'], safe=':')])
                    map_state = 'identical'
            eq = self.__code_from_id(value.get('UnitQuantityID'))
            if eq and eq in self.unit_quantities:
                value['UnitDimension'] = self.unit_quantities[eq]['dimension']
            value['MapStateID'] = Constants.create_id(self.MAP_STATE_ID, [map_state])

    @staticmethod
    def __code_from_id(record_id: Union[str, None]) -> Union[str, None]:
        if record_id:
            rid = record_id[:-1]  # strip trailing colon
            return urllib.parse.unquote(':'.join(rid.split(':')[2:]))
        return record_id

    def __create_mappings(self):
        mappings = {}
        for key, value in self.lis_dictionary.items():
            std = value.get(LisSymbolMapBuilder.STANDARD_FORM)
            if std is not None:
                if std in self.units:
                    mapping = self.__compare_to_energistics(key, std, value)
                    mappings[key] = mapping
                elif std in self.other_maps.look_up:
                    mapping = {'mapsTo': '', 'state': 'unsupported'}
                    other = self.other_maps.look_up[std]
                    if isinstance(other, str):
                        mapping = self.__compare_to_energistics(key, other, value)
                        mappings[key] = mapping
                    elif isinstance(other, list):
                        attempts = [self.__compare_to_energistics(key, one, value) for one in other]
                        for attempt in attempts:
                            if attempt['state'] == 'identical':
                                mapping = attempt
                                mappings[key] = attempt  # let the good one survive
                        if key not in mappings:
                            mapping = attempts[0]
                            mappings[key] = attempts[0]  # if no good mapping was found, assign at least one
                    else:
                        print('Oops')
                else:
                    dim = value.get('Dimension', '')
                    osdd_dim = self.lis_dim_dictionary.get(dim)
                    if osdd_dim and osdd_dim.get('UnitQuantityID'):
                        state = 'conversion'
                    else:
                        state = 'unsupported'
                    mapping = {'mapsFrom': key, 'mapsTo': '', 'state': state}
                    mappings[key] = mapping
                value['ID'] = key
                value['Code'] = f'{self.LIS_LAS}::{key}'
                value['Namespace'] = Constants.create_id(self.EXT_NAMESPACE_ID, [self.LIS_LAS])
                if mapping.get('state', 'unsupported') == 'identical':
                    value['UnitOfMeasureID'] = \
                        Constants.create_id(self.UOM_ID,
                                            [urllib.parse.quote(mapping.get('mapsTo', 'Error'), safe=':')])
                value['ExternalUnitQuantityID'] = \
                    Constants.create_id(self.EX_DIM_ID, [self.SLB_DIM, value.get('Dimension', 'Error')])
                value['MapStateID'] = \
                    Constants.create_id(self.MAP_STATE_ID, [mapping.get('state', 'unsupported')])
                value['PersistableReference'] = \
                    UnitEssence(key, value['Scale'], value['Offset'], value['Dimension']).persistable_reference()
                if value.get('Remarks', '').startswith('OSDU'):
                    value['Authority'] = 'OSDU'
                    value['Revision'] = '2021-10-15T12:00:00Z'
                else:
                    for k, v in self.DEFAULT.items():
                        value[k] = v

    def __compare_to_energistics(self, key: str, std: str, value: dict) -> dict:
        match = self.__compare_lis_to_energistics(value, self.units[std])
        state = 'identical' if match else 'corrected'
        return {'mapsFrom': key, 'mapsTo': std, 'state': state}

    @staticmethod
    def __compare_lis_to_energistics(lis: dict, e_uom: dict) -> bool:
        if lis.get(LisSymbolMapBuilder.STANDARD_FORM, '') in LisSymbolMapBuilder.OVERRIDE_LIST:  # exception
            # - the mapping is identical, but base of conversion is different
            return True
        sc = lis.get('Scale')
        of = lis.get('Offset')
        e_sc, e_of = LisSymbolMapBuilder.__energistics_scale_offset(e_uom)
        if sc is not None and of is not None:
            if of == 0:
                return Utility.almost_equal(sc, e_sc, LisSymbolMapBuilder.EPS)
            else:
                return Utility.almost_equal(of, e_of, LisSymbolMapBuilder.EPS) and \
                       Utility.almost_equal(sc, e_sc, LisSymbolMapBuilder.EPS)
        return False

    @staticmethod
    def __energistics_scale_offset(e_uom: dict) -> Tuple[float, float]:
        a_c = Unit.get_number(e_uom, 'A')
        b_c = Unit.get_number(e_uom, 'B')
        c_c = Unit.get_number(e_uom, 'C')
        sc = b_c / c_c
        of = -a_c / b_c
        return sc, of

    def __load_energistcs_catalog(self):
        path = os.path.join(Constants.ENERGISTICS_ROOT, Constants.RAW_E_UOM)
        catalog = EnergisticsUoMCatalog(Utility.load_json(path))
        uom = EnergisticsUoMCatalog(catalog.catalog)
        self.units = {u.get('symbol'): u for u in uom.get_units()}
        dims = {u.get('dimension'): u for u in uom.get_dimensions()}
        qs = {u.get('name'): u for u in uom.get_quantities()}
        self.unit_quantities = {**dims, **qs}

    def __build_unit_dictionary(self, path):
        standard_form_swap = {'m3/(m.s)': 'm2/s',
                              ' ': '----',
                              '""""': '"'}
        with open(path) as csv_file:
            for record in DictReader(csv_file):
                one = {}
                key = None
                for k, v in record.items():
                    if k == 'Code':
                        v = standard_form_swap.get(v, v)
                        key = v
                    elif k == 'Standard Form':
                        v = standard_form_swap.get(v, v)
                        one[k] = v
                    elif v is not None and v != '':
                        one[k] = float(v) if k in ['Scale', 'Offset', 'Create Trans'] else v
                if key:
                    of = one['Offset']
                    one['CoefficientA'] = 0.0 if of == 0.0 else -of
                    one['CoefficientB'] = one['Scale']
                    one['CoefficientC'] = 1.0
                    one['CoefficientD'] = 0.0
                    self.lis_dictionary[key] = one

    def __build_unit_dimension_dictionary(self, path):
        with open(path) as f:
            content = f.read()
        headers = []
        for record in content.split('\n'):
            if headers:
                one = {}
                key = None
                for i, v in enumerate(record.split(',')):
                    if i >= len(headers):
                        continue
                    if headers[i] == 'Code':
                        if v == '""""':
                            v = '"'
                        key = v
                    elif v is not None and v != '':
                        one[headers[i]] = v
                if key:
                    self.lis_dim_dictionary[key] = one
            else:
                headers = record.split(',')

    def __add_summary_record(self, key: str, value: dict):
        maps_to = self.__code_from_relationship(value, 'UnitOfMeasureID')
        maps_indirectly_to = self.__code_from_relationship(value, 'CorrectToExternalUnitOfMeasureID')
        if maps_to in self.units:
            e_sc, e_of = self.__energistics_scale_offset(self.units[maps_to])
        elif lu := maps_indirectly_to.split('::')[-1]:
            other_value = self.lis_dictionary[lu]
            maps_to = self.__code_from_relationship(other_value, 'UnitOfMeasureID')
            e_sc, e_of = self.__energistics_scale_offset(self.units[maps_to])
            maps_to = f'>> {maps_to}'
        else:
            e_sc = ''
            e_of = ''

        self.summary.append({'Key': key,
                             'Dimension': value.get('Dimension', ''),
                             'Name': value.get('Name', ''),
                             LisSymbolMapBuilder.STANDARD_FORM: value.get(LisSymbolMapBuilder.STANDARD_FORM, ''),
                             'Scale': value.get('Scale', ''),
                             'Offset': value.get('Offset,', ''),
                             'Energistics': maps_to,
                             'Energistics Scale': e_sc,
                             'Energistics Offset': e_of,
                             'UnitOfMeasureID': self.__code_from_relationship(value, 'UnitOfMeasureID'),
                             'MapState': self.__code_from_relationship(value, 'MapStateID'),
                             'ExternalUnitQuantityID': self.__code_from_relationship(value, 'ExternalUnitQuantityID'),
                             'CorrectToExternalUnitOfMeasureID':
                                 self.__code_from_relationship(value, 'CorrectToExternalUnitOfMeasureID')
                             })

    @staticmethod
    def __code_from_relationship(value: dict, key: str) -> str:
        code = ':'.join(value.get(key, ':::').split(':')[2:])[:-1]
        return urllib.parse.unquote(code)

    def __save_summary(self):
        xls_path = os.path.join(Utility.get_current_root(), *self.REL_PATH, 'LIS-Units-OSDD.xlsx')
        wb = openpyxl.Workbook()
        ws = wb.create_sheet('Legacy Unit Symbol Mapping', 0)
        for i, record in enumerate(self.summary):
            if i == 0:
                for c, header in enumerate(record.keys()):
                    ws.cell(i + 1, c + 1, header)
            for c, value in enumerate(record.values()):
                ws.cell(i + 2, c + 1, value)
        if wb is not None:
            try:
                wb.save(xls_path)
            except PermissionError:
                print(Constants.XLS_ERROR.format(xls_path))


class LogCurvesConverter(object):
    LOGS_XLSX = 'PWLS v3.0 Logs.xlsx'
    PROPERTY_KEY = 'UniqueKey'
    CURVE_MNEMONIC = 'Curve Mnemonic'
    PROPERTY_NAME = 'PWLS v3 Property'
    UNIT_QUANTITY = 'Curve Unit Quantity Class'
    CURVE_DESCRIPTION = 'Curve Description'
    DESCRIPTION = 'Description'
    COMPANY_CODE = 'Company Code'
    TOOL_CODE = 'Tool Code or Tool Model'
    TOOLS_SHEET = 'Tools'
    CURVES_IN_TOOLS = 'Curves Within Tools'
    TOOL_DESCRIPTION = 'Tool Description'
    LOGGING_METHOD = 'Tool Logging Method'
    GEN_TOOL_TYPE = 'Generic Tool Type'
    COMPANY_NAME = 'Company'
    LIS_CODE = 'LIS Curve Mnemonic'
    NAME = 'Name'
    CODE = 'Code'
    UNIT_QUANTITY_ID = 'UnitQuantityID'
    COMPANY_ID = 'AcquisitionCompanyID'
    PROPERTY_TYPE_NAME = 'PropertyType.Name'
    PROPERTY_TYPE_ID = 'PropertyType.PropertyTypeID'
    ACQUISITION_COMPANY_ID = 'AcquisitionCompanyID'
    SRN_NAMESPACE_PREFIX = '{{NAMESPACE}}'
    DATE = '2021-02-25T12:00:00Z'
    WARN = Constants.XLS_ERROR
    SYMBOLS = [',', '.', ';', '[', ']', '{', '}', '_', '°', '&', '@', '#', '/', '|', '\\', '!', '+', '$',
               "'", '"', '=', '<', '>', '?', ':', '%', '*', '“', '”', '…', '–', '~', '^', '’', '‘', '`']
    BRACKETS = ['(', ')']

    def __init__(self):
        self.curves_catalog = {}
        self.tools_catalog = {}
        self.tool_class_catalog = {}
        self.rx = '[' + re.escape(''.join(self.SYMBOLS)) + ']'
        self.bracket_rx = '[' + re.escape(''.join(self.BRACKETS)) + ']'
        self.property_type_lookup = PublishedPropertyType()
        self.company_lookup = PublishedStandardsOrganisation()
        self.unit_quantity_look_up = UnitQuantityFromManifest().unit_quantities
        self.wb, self.ws_property = self.__read_pwls_logs_properties()
        Constants.COMPANY_CODE_LUT, Constants.COMPANY_NAME_LUT = self.__read_company_codes_dict('Company Codes')
        self.log_classes = Catalog(self.wb['Well Log Tool Class'], [self.NAME])
        self.tools = Catalog(self.wb[self.TOOLS_SHEET], [self.COMPANY_CODE, self.TOOL_CODE])
        cit = Catalog(self.wb[self.CURVES_IN_TOOLS], [self.COMPANY_CODE, self.TOOL_CODE])
        self.properties = Catalog(self.ws_property, [self.COMPANY_CODE, self.CURVE_MNEMONIC])
        self.__make_tool_class_catalog()
        self.__make_curves_in_tools(cit)
        if self.wb:
            self.wb.close()
        self.__augment_curve_catalog()
        self.__save_to_log_tool_class_workbook()
        self.__save_to_log_tool_type_workbook()
        self.__save_to_log_curve_type_workbook()

    def __make_tool_class_catalog(self):
        for key, tool_class in self.log_classes.catalog_items.items():
            record = {self.NAME: key, self.CODE: key}
            for i, t_class in enumerate(tool_class):
                for k, v in t_class.record.items():
                    record[k] = v
            self.tool_class_catalog[key] = record

    def __make_curves_in_tools(self, cit):
        if isinstance(cit, Catalog):
            for key, cit_records in cit.catalog_items.items():
                cc = key.split(':')[0]
                if tool_items := self.tools.catalog_items.get(key):
                    if len(tool_items) != 1:
                        print(f'Warning: ambiguous tool code {key}: defined {len(tool_items)} times.')
                    tool_item = tool_items[0]
                    cit_array = tool_item.record.get(self.CURVES_IN_TOOLS, [])
                    for cit_record in cit_records:
                        if cuc := cit_record.record.get(self.CURVE_MNEMONIC):
                            curve_key = f'{cc}:{cuc}'
                            if curve_key not in self.properties.catalog_items:
                                print(f'Error: {curve_key} is missing in LogCurveType')
                            else:
                                if len(self.properties.catalog_items[curve_key]) > 1:
                                    for i, _ in enumerate(self.properties.catalog_items[curve_key]):
                                        cit_array.append(f'{curve_key}:{i+1}')
                                else:
                                   cit_array.append(curve_key)
                    tool_item.record[self.CURVES_IN_TOOLS] = cit_array
        for key, tool_records in self.tools.catalog_items.items():
            record = {self.NAME: key, self.CODE: key}
            for i, tool_record in enumerate(tool_records):
                if i == 0:
                    for k, v in tool_record.record.items():
                        if k == self.LOGGING_METHOD:
                            if nv := Constants.LOGGING_METHOD_LUT.get(v):
                                record[k] = nv
                                continue
                            else:
                                print(f'Error: {self.LOGGING_METHOD} code {v} '
                                      f'not found in Constants.LOGGING_METHOD_LUT.')
                        elif k == self.GEN_TOOL_TYPE:
                            if v not in self.log_classes.catalog_items:
                                continue  # broken link, keep empty
                        record[k] = v
                elif self.TOOL_DESCRIPTION in tool_record.record:
                    record[self.TOOL_DESCRIPTION] = \
                        f'{record[self.TOOL_DESCRIPTION]}; {tool_record.record[self.TOOL_DESCRIPTION]}'
            self.tools_catalog[key] = record

    def __augment_curve_catalog(self):
        pt_cnt = 0
        uq_cnt = 0
        al_cnt = 0
        for key, curve in self.properties.catalog_items.items():
            if key is None:
                continue
            n = 1
            append_counter = len(curve) > 1
            for c in curve:
                al_cnt += 1
                n_key = key
                if append_counter:
                    n_key = '{}:{}'.format(key, str(n))
                    n += 1
                in_record = c.record
                record = {}
                parts = []
                if self.CURVE_DESCRIPTION in in_record:
                    parts.append(in_record[self.CURVE_DESCRIPTION])
                if cc := in_record.get(self.COMPANY_CODE):
                    company_name = Constants.COMPANY_NAME_LUT.get(cc, 'No name')
                    company_code = Constants.COMPANY_CODE_LUT.get(cc, 'No code')
                    record[self.ACQUISITION_COMPANY_ID] = \
                        f'{Constants.PARTITION}:reference-data--StandardsOrganisation:{company_code}:'
                    parts.append(f'Company: {company_name} ({cc})')
                pn = in_record.get(self.PROPERTY_NAME)
                if pn:
                    parts.append('PropertyTypeName: {}'.format(pn))
                uq = in_record.get(self.UNIT_QUANTITY)
                if uq:
                    uq = 'none' if uq == 'unitless' else uq.lower()  # some are capitalised
                    parts.append('UnitQuantity: {}'.format(uq))
                    uq_id = self.unit_quantity_look_up.get(uq)
                    if uq_id:
                        record[self.UNIT_QUANTITY_ID] = uq_id + ':'  # relationship
                    else:
                        uq_cnt += 1
                        print(n_key + ' ' + '; '.join(parts))
                if uq and pn:
                    pt = self.property_type_lookup.look_up(uq.lower(), pn.lower(), n_key)
                    if pt:
                        pid = pt.get(PublishedPropertyType.RECORD_ID) + ':'  # relationship
                        record[self.PROPERTY_TYPE_NAME] = pn
                        record[self.PROPERTY_TYPE_ID] = pid
                    else:
                        pt_cnt += 1
                        print(n_key + ' ' + '; '.join(parts))
                the_key = str(n_key).strip()

                record[self.NAME] = the_key
                record[self.CODE] = the_key
                record[self.DESCRIPTION] = '; '.join(parts)
                if self.CURVE_MNEMONIC not in in_record:
                    print('trouble with ' + n_key)
                ana = [str(in_record.get(self.CURVE_MNEMONIC, 'NoMnemonic'))]
                ata = ['IndustryCode']
                doa = [the_key.split(':')[0]]
                if self.LIS_CODE in in_record:
                    ana.append(str(in_record[self.LIS_CODE]))
                    ata.append('IndustryCode')
                    doa.append('Schlumberger:LIS')  # LIS is a Schlumberger standard from 1979
                record['AliasName_1'] = '|'.join(ana)
                record['AliasNameTypeID_1'] = '|'.join(ata)
                record['DefinitionOrganisationID_1'] = '|'.join(doa)
                self.curves_catalog[n_key] = record
        print('Summary {} of {} have UnitQuantity unassigned, {} of {} have unassigned PropertyType.'.format(uq_cnt,
                                                                                                             al_cnt,
                                                                                                             pt_cnt,
                                                                                                             al_cnt))

    def __read_pwls_logs_properties(self) -> Tuple[Workbook, Worksheet]:
        print('Reading {}'.format(self.LOGS_XLSX))
        path = os.path.join(os.path.dirname(__file__), self.LOGS_XLSX)
        wb = openpyxl.load_workbook(filename=path, data_only=True)
        print('Loaded {}'.format(self.LOGS_XLSX))
        return wb, wb['Curves']

    def __read_company_codes_dict(self, sheet_name: str) -> Tuple[dict[int, str], dict[int, str]]:
        codes = {}
        names = {}
        if sheet_name in self.wb:
            ws = self.wb[sheet_name]
            for row in ws:
                for cell in row:
                    if isinstance(cell.value, int):
                        name = str(ws.cell(cell.row, cell.column+1).value)
                        names[int(cell.value)] = name
                        codes[int(cell.value)] = self.__codify_name(name)
        return codes, names

    def __codify_name(self, name: str) -> str:
        code = re.sub(self.bracket_rx, '-', name)
        parts = re.sub(self.rx, ' ', code).split()
        for i, part in enumerate(parts):
            if part.lower() in ['added', 'changed', '-added', '-changed', 'updated', '-updated']:
                break
            if part[0].islower():
                np = part[0].upper()
                if len(part) > 1:
                    np += part[1:]
                parts[i] = np
            code = ''.join(parts[:i+1])
        return code[:-1] if code.endswith('-') else code

    def __save_to_log_curve_type_workbook(self):
        translate = {
            self.NAME: 'Name',
            self.CODE: self.CODE,
            self.DESCRIPTION: self.DESCRIPTION,
            self.PROPERTY_TYPE_NAME: self.PROPERTY_TYPE_NAME,
            self.PROPERTY_TYPE_ID: self.PROPERTY_TYPE_ID,
            self.UNIT_QUANTITY_ID: self.UNIT_QUANTITY_ID,
            self.ACQUISITION_COMPANY_ID: self.ACQUISITION_COMPANY_ID,
            'AliasName_1': 'AliasName_1',
            'AliasNameTypeID_1': 'AliasNameTypeID_1',
            'DefinitionOrganisationID_1': 'DefinitionOrganisationID_1',
        }
        root = Utility.get_repo_root()
        ref_type = 'LogCurveType'
        target = os.path.join(root, 'Published', f'{ref_type}.1.1.0.xlsx')
        if os.path.exists(target):
            wb = openpyxl.load_workbook(filename=target, data_only=True)
            ws = wb[ref_type]
            fixed = {
                'Authority': 'Energistics PWLS-3',
                'Revision': EnergisticsPropertyConverter.DATE
            }
            ReferenceDataWorkBook.populate_worksheet(ws, translate, fixed, self.curves_catalog)
            try:
                wb.save(target)
                print(Constants.SUCCESS.format(target))
            except PermissionError:
                print(EnergisticsPropertyConverter.WARN.format(target))
        else:
            print(f'Template workbook {target} not pre-created.')

    def __save_to_log_tool_type_workbook(self):
        translate = {
            self.NAME: 'Name',
            self.CODE: self.CODE,
            self.TOOL_DESCRIPTION: self.DESCRIPTION,
            self.CURVES_IN_TOOLS: 'LogCurveTypeIDs[]',
            self.GEN_TOOL_TYPE: 'ToolClassID',
            'Tool Group or Tool Series': 'ToolGroupName',
            'Tool Marketing Name': 'MarketingName',
            self.LOGGING_METHOD: 'MethodID',
            'AliasName_1': 'AliasName_1',
            'AliasNameTypeID_1': 'AliasNameTypeID_1',
            'DefinitionOrganisationID_1': 'DefinitionOrganisationID_1',
        }
        root = Utility.get_repo_root()
        ref_type = 'WellLoggingToolType'
        target = os.path.join(root, 'Authoring', f'{ref_type}.1.0.0.xlsx')
        if os.path.exists(target):
            wb = openpyxl.load_workbook(filename=target, data_only=True)
            ws = wb[ref_type]
            fixed = {
                'Authority': 'Energistics PWLS-3',
                'Revision': EnergisticsPropertyConverter.DATE
            }
            ReferenceDataWorkBook.populate_worksheet(ws, translate, fixed, self.tools_catalog)
            try:
                wb.save(target)
                print(Constants.SUCCESS.format(target))
            except PermissionError:
                print(EnergisticsPropertyConverter.WARN.format(target))
        else:
            print(f'Template workbook {target} not pre-created.')

    def __save_to_log_tool_class_workbook(self):
        translate = {
            self.NAME: 'Name',
            self.CODE: self.CODE,
            self.DESCRIPTION: self.DESCRIPTION,
            'AliasName_1': 'AliasName_1',
            'AliasNameTypeID_1': 'AliasNameTypeID_1',
            'DefinitionOrganisationID_1': 'DefinitionOrganisationID_1',
        }
        root = Utility.get_repo_root()
        ref_type = 'WellLoggingToolClass'
        target = os.path.join(root, 'Authoring', f'{ref_type}.1.0.0.xlsx')
        if os.path.exists(target):
            wb = openpyxl.load_workbook(filename=target, data_only=True)
            ws = wb[ref_type]
            fixed = {
                'Authority': 'Energistics PWLS-3',
                'Revision': EnergisticsPropertyConverter.DATE
            }
            ReferenceDataWorkBook.populate_worksheet(ws, translate, fixed, self.tool_class_catalog)
            try:
                wb.save(target)
                print(Constants.SUCCESS.format(target))
            except PermissionError:
                print(EnergisticsPropertyConverter.WARN.format(target))
        else:
            print(f'Template workbook {target} not pre-created.')


class EnergisticsPropertyConverter(object):
    PROPERTIES_XLSX = 'PWLS v3.0 Properties.xlsx'
    PROPERTY_KEY = 'Property GUID'
    PROPERTY_NAME = 'PWLS 3 property'
    PARENT = 'Parent PWLS 3 Property'
    PARENT_GUID = 'Parent Property GUID'
    PRIMARY_QTY_CLASS = 'Primary QuantityClass'
    DIMENSION = 'Dimension'
    UNIT_QUANTITY = 'UnitQuantity'
    SRN_NAMESPACE_PREFIX = '{{NAMESPACE}}'
    DATE = '2021-02-25T12:00:00Z'
    WARN = Constants.XLS_ERROR
    NON_DIM = ['address', 'code', 'type', 'count', 'data mask', 'description',
               'formula', 'geometry', 'grade', 'identifier', 'flag', 'explicit index', 'name', 'ordinal number',
               'direction', 'remarks', 'response equation', 'source']

    def __init__(self, save=True):
        self.unit_quantities_not_found = {}
        self.unit_quantity_look_up = UnitQuantityFromManifest().unit_quantities
        self.ws_property = self.read_properties()
        self.title = self.ws_property.cell(row=1, column=1).value
        self.uom = EnergisticsUoM()
        self.properties = Catalog(self.ws_property, [self.PROPERTY_KEY])
        self.properties_catalog = {}
        self.__augment_properties_catalog()
        self.__unitless_treatment()
        self.__add_aliases()
        if save:
            self.__save_to_workbook()

    def read_properties(self) -> Worksheet:
        path = os.path.join(os.path.dirname(__file__), self.PROPERTIES_XLSX)
        wb = openpyxl.load_workbook(filename=path, data_only=True)
        return wb['Properties']

    def __unitless_treatment(self):
        for k, prp in self.properties_catalog.items():
            qty = prp.get(self.PRIMARY_QTY_CLASS)
            if qty is not None and qty == 'unitless':
                self.properties_catalog[k][self.PRIMARY_QTY_CLASS] = 'none'

    def __add_aliases(self):
        for key, prp in self.properties_catalog.items():
            nam = prp.get('Name')
            ana = []
            ata = []
            doa = []
            for k, v in prp.items():
                if v is not None and 'Matching' in k:
                    pk = k.replace('Matching ', '').replace(' Property', '')
                    if v != nam:
                        ana.append(v)
                        ata.append('IndustryCode')
                        doa.append('Energistics {}'.format(pk))
            prp['AliasName_1'] = '|'.join(ana)
            prp['AliasNameTypeID_1'] = '|'.join(ata)
            prp['DefinitionOrganisationID_1'] = '|'.join(doa)

    def __augment_properties_catalog(self):
        n = 0
        all_n = len(self.properties.catalog_items)
        for key, catalog_item in self.properties.catalog_items.items():
            if key is not None:
                one_property = self.properties_catalog.get(key, dict())
                self.__set_initial_record(one_property, catalog_item)
                self.__augment_unit_quantity(one_property)
                if 'UnitQuantity' in one_property:
                    n += 1
                    self.properties_catalog[key] = one_property
                else:
                    print('"{}" dropped because UnitQuantity "{}" reference found not be resolved'.format(
                        one_property.get(self.PROPERTY_NAME, '--'), one_property.get(self.PRIMARY_QTY_CLASS, '--')))
        print('Populated {} out of {} records with unit quantity information.'.format(n, all_n))

    def __augment_unit_quantity(self, one_property):
        if one_property.get(self.PRIMARY_QTY_CLASS) == 'unitless':
            one_property[self.PRIMARY_QTY_CLASS] = 'none'
        qty = self.__unit_quantity_by_name(one_property.get(self.PRIMARY_QTY_CLASS))
        qtn = self.__unit_quantity_by_name(one_property.get(self.PROPERTY_NAME))
        if isinstance(qtn, dict) and one_property.get(self.PRIMARY_QTY_CLASS) != one_property.get(self.PROPERTY_NAME):
            qty = qtn  # the name as quantity often resolves to the correct one, but not always

        if qty is not None:
            self.__fill_qty(one_property, qty)
        else:
            qty = self.__unit_quantity_by_name(one_property.get(self.PROPERTY_NAME))
            if qty is not None:
                self.__fill_qty(one_property, qty)

    @staticmethod
    def __fill_qty(one_property: dict, qty):
        if isinstance(qty, str):
            one_property['UnitQuantity'] = qty
            one_property['Dimension'] = qty
        elif isinstance(qty, dict):
            one_property['UnitQuantity'] = qty['quantity']
            one_property['Dimension'] = qty['dimension']

    def __unit_quantity_by_name(self, name: str):
        result = None
        if name is not None:
            if name == 'property':
                result = 'none'
            else:
                result = self.uom.look_up.get(name)
                if result is None:
                    n = self.unit_quantities_not_found.get(name, 0) + 1
                    self.unit_quantities_not_found[name] = n
        return result

    @staticmethod
    def __set_initial_record(one_property, catalog_item):
        if len(one_property) == 0:
            for k, v in catalog_item[0].record.items():
                one_property[k] = v

    def __save_to_workbook(self):
        translate = {'PWLS 3 property': 'Name',
                     self.PARENT: 'ParentName',
                     'Source': 'Publication',
                     'AliasName_1': 'AliasName_1',
                     'AliasNameTypeID_1': 'AliasNameTypeID_1',
                     'DefinitionOrganisationID_1': 'DefinitionOrganisationID_1',
                     self.PROPERTY_KEY: 'ID',
                     'Parent Property GUID': 'ParentPropertyTypeID',
                     'Property Description': 'Description',
                     'UnitQuantity': 'UnitQuantityID'
                     }
        root = Utility.get_repo_root()
        target = os.path.join(root, 'Published', 'PropertyType.1.0.0.xlsx')
        if os.path.exists(target):
            wb = openpyxl.load_workbook(filename=target, data_only=True)
            ws = wb['PropertyType']
            fixed = {
                'Authority': 'Energistics PWLS-3',
                'Revision': EnergisticsPropertyConverter.DATE
            }
            ReferenceDataWorkBook.populate_worksheet(ws, translate, fixed, self.properties_catalog)
            try:
                wb.save(target)
                print(Constants.SUCCESS.format(target))
            except PermissionError:
                print(EnergisticsPropertyConverter.WARN.format(target))


class ReferenceDataWorkBook(object):
    NAME = 'Name'
    def __init__(self):
        pass  # all static here

    @staticmethod
    def populate_worksheet(ws: Worksheet, translate: dict, fixed: dict, catalog: dict):
        #  ['Name', 'AliasName_1', 'AliasNameTypeID_1', 'DefinitionOrganisationID_1', 'EffectiveDateTime_1',
        #   'TerminationDateTime_1', 'ID', 'InactiveIndicator', 'Description', 'Code', 'Authority', 'Publication',
        #   'Revision', ParentName	ParentPropertyTypeID	UnitQuantityID 'Action', 'Comment',
        #   '(COMPANY: insert comment)', 'State']
        look_up, start_row = ReferenceDataWorkBook.__get_workbook_look_up(ws)
        for row, (code, item) in enumerate(catalog.items(), start=start_row):
            for k, v in item.items():
                key = translate.get(k, '')
                column = look_up.get(key)
                final_value = ReferenceDataWorkBook.__handle_relationships(key, v)
                if column is not None:
                    ws.cell(row, column, final_value)
            for k, v in fixed.items():
                column = look_up.get(k)
                if column is not None:
                    ws.cell(row, column, v)

    @staticmethod
    def __handle_relationships(column_name: str, raw_value: Union[str, list[str]]) -> str:
        if isinstance(raw_value, str) and raw_value.startswith(Constants.PARTITION):
            return raw_value
        elif isinstance(raw_value, list):
            return '|'.join(raw_value)
        if column_name == 'ParentPropertyTypeID':
            value = '{}:reference-data--PropertyType:{}:'.format(EnergisticsPropertyConverter.SRN_NAMESPACE_PREFIX,
                                                                 raw_value)
        elif column_name == 'UnitQuantityID':
            if raw_value is None:
                value = 'non-dimensional'
            else:
                value = urllib.parse.quote(raw_value, safe=':')
            value = '{}:reference-data--UnitQuantity:{}:'.format(EnergisticsPropertyConverter.SRN_NAMESPACE_PREFIX,
                                                                 value)
        else:
            value = raw_value
        return value

    @staticmethod
    def __get_workbook_look_up(ws: Worksheet) -> Tuple[dict, int]:
        look_up = {}
        data_row = 0
        for row in ws.rows:
            if row[0] and str(row[0].value) == ReferenceDataWorkBook.NAME:
                data_row = row[0].row + 1
                for cell in row:
                    if cell.value is not None:
                        value = cell.value
                        look_up[value] = cell.column
                        look_up[cell.column] = value
                break
        return look_up, data_row


class UnitQuantityFromManifest(object):
    def __init__(self):
        file_path = os.path.abspath(__file__)
        root = os.path.dirname(os.path.dirname(os.path.dirname(file_path)))
        path = os.path.join(root, 'Manifests', 'reference-data', 'OPEN', 'UnitQuantity.1.0.0.json')
        manifest = Utility.load_json(path)
        self.unit_quantities = {}
        for uq in manifest.get('ReferenceData'):
            uq_id = uq.get('id')
            uq_code = uq.get(Constants.DATA, dict()).get('Code')
            if uq_id and uq_code:
                self.unit_quantities[uq_code] = uq_id
                if uq_code != uq_code.lower():
                    self.unit_quantities[uq_code.lower()] = uq_id
                if '(' in uq_code:
                    c = uq_code.replace('(', '').replace(')', '')
                    self.unit_quantities[c] = uq_id


class EnergisticsUoM(object):
    UOM = Constants.RAW_E_UOM

    def __init__(self):
        print()
        print(os.path.join(Constants.ENERGISTICS_ROOT, self.UOM))
        self.energistics_uom = Utility.load_json(os.path.join(Constants.ENERGISTICS_ROOT, self.UOM))
        self.look_up = {}
        for dim in self.energistics_uom['uomDictionary']['unitDimensionSet']['unitDimension']:
            name = dim['name']
            dm = dim['dimension']
            qty = dm
            self.look_up[name] = {'name': name, 'dimension': dm, 'quantity': dm}
            self.look_up[dm] = {'name': name, 'dimension': dm, 'quantity': dm}
        for qty in self.energistics_uom['uomDictionary']['quantityClassSet']['quantityClass']:
            name = qty['name']
            dm = self.look_up[qty['dimension']]['dimension']
            self.look_up[name] = {'name': name, 'dimension': dm, 'quantity': name}
            if '(' in name:
                n = name.replace('(', '').replace(')', '')
                self.look_up[n] = {'name': name, 'dimension': dm, 'quantity': name}
            if name != name.lower():  # According to PWLS Usage guide
                self.look_up[name.lower()] = {'name': name, 'dimension': dm, 'quantity': name}


class PublishedStandardsOrganisation(object):
    def __init__(self):
        root = Utility.get_repo_root()
        m_path = os.path.join(root, 'Manifests', 'reference-data', 'OPEN', 'StandardsOrganisation.1.0.0.json')
        manifest = Utility.load_json(m_path)
        self.c_look_up = {}
        for record in manifest.get(Constants.REFERENCE_DATA, []):
            rid = record.get('id')
            data = record.get(Constants.DATA, {})
            for p in ['Name', 'Code']:
                if p in data:
                    self.c_look_up[data[p]] = rid
            for alias in data.get('NameAlias', []):
                a_n = alias.get('AliasName')
                if a_n:
                    self.c_look_up[a_n] = rid
                    if isinstance(a_n, str) and a_n.isnumeric():
                        a_n = int(a_n)
                    self.c_look_up[a_n] = rid
        pass

    def look_up(self, keys: list) -> Union[str, None]:
        for key in keys:
            if key in self.c_look_up:
                return self.c_look_up[key]
        return None


class PublishedPropertyType(object):
    KEY_FMT = '{}|{}'
    RECORD_ID = 'RecordID'
    UNIT_QUANTITY = 'UnitQuantity'
    PROPERTY_TYPE = 'PropertyType'

    def __init__(self):
        root = Utility.get_repo_root()
        m_path = os.path.join(root, 'Manifests', 'reference-data', 'OPEN', 'PropertyType.1.0.0.json')
        manifest = Utility.load_json(m_path)
        self.unit_quantity_property = {}
        for record in manifest.get(Constants.REFERENCE_DATA, []):
            data = record.get(Constants.DATA, {})
            uq = Utility.get_code_from_id(data.get('UnitQuantityID', ''))
            pc = data.get('Code', '')
            if len(uq) > 0 and len(pc) > 0:
                content = {
                    self.UNIT_QUANTITY: uq,
                    self.PROPERTY_TYPE: pc,
                    self.RECORD_ID: record.get('id')
                }
                for key in [uq, pc]:
                    earlier = self.unit_quantity_property.get(key, [])
                    earlier.append(content)
                    self.unit_quantity_property[key] = earlier
            else:
                print('Problematic {}|{}'.format(uq, pc))

    def look_up(self, uq: str, pn: str, curve: str) -> Union[dict, None]:
        candidates = self.unit_quantity_property.get(pn, [])
        for candidate in candidates:
            if candidate.get(self.UNIT_QUANTITY, '') == uq:
                return candidate
        if candidates:
            return candidates[0]
        return None


class Catalog(object):
    def __init__(self, work_sheet: Worksheet, keys: list[str]):
        self.ws = work_sheet
        self.catalog_item_records = []
        self.catalog_items = {}
        self.freeze_row = coordinate_from_string(self.ws.freeze_panes)[1]
        self.past_header = False
        self.look_up = {}
        for i, row in enumerate(self.ws):
            record = {}
            for cell in row:
                self.__process_header_or_record_cell(cell, record)
            if self.past_header:
                self.__add_record_to_catalog(keys, record)

    def __process_header_or_record_cell(self, cell, record):
        if cell.value is not None:
            value = cell.value.strip() if isinstance(cell.value, str) else cell.value
            self.past_header = self.past_header or cell.row >= self.freeze_row
            if not self.past_header:
                self.look_up[value] = cell.column
                self.look_up[cell.column] = value
            else:
                record[self.look_up[cell.column]] = cell.value

    def __add_record_to_catalog(self, keys: list[str], record: dict):
        if record is None or len(record) == 0:
            return  # empty, don't bother
        item = CatalogItem(record, keys)
        self.catalog_item_records.append(item)
        cs = self.catalog_items.get(item.get_key(), list())
        cs.append(item)
        self.catalog_items[item.get_key()] = cs


class CatalogItem(object):
    def __init__(self, record_dict: dict, keys: list[str]):
        self.__keys = keys
        self.record = record_dict

    def get_key(self):
        parts = []
        for key in self.__keys:
            kv = self.record.get(key, 'None')
            if isinstance(kv, int) and kv in Constants.COMPANY_CODE_LUT:
                parts.append(Constants.COMPANY_CODE_LUT[kv])
            else:
                parts.append(str(kv).strip())
        return ':'.join(parts)


class MainFamiliesAndFamilies(object):
    F_TO_MF = 'family_to_main_family_catalog.json'

    def __init__(self, properties: EnergisticsPropertyConverter):
        self.properties_catalog = properties.properties_catalog
        self.uom_dictionary = properties.uom.energistics_uom.get('uomDictionary')
        self.main_families = {}
        self.families = {}
        raw_catalog = Utility.load_json(os.path.join(Constants.ENERGISTICS_ROOT, self.F_TO_MF))
        log_infos = raw_catalog.get('LogFiles', dict()).get('loginfo')
        if log_infos:
            for item in log_infos:
                self.__process_one_family(item)
        self.__make_main_family_workbook()
        self.__make_family_workbook()
        print('Done')

    def __make_main_family_workbook(self):
        root = Utility.get_repo_root()
        target = os.path.join(root, 'Authoring', 'LogCurveMainFamily.1.0.0.xlsx')
        if os.path.exists(target):
            wb = openpyxl.load_workbook(filename=target, data_only=True)
            ws = wb['LogCurveMainFamily']
            ReferenceDataWorkBook.populate_worksheet(ws, Constants.STD_TRANSLATE, Constants.FIXED, self.main_families)
            if ws:
                return  # don't touch LogCurveMainFamily
            try:
                wb.save(target)
                print(Constants.SUCCESS.format(target))
            except PermissionError:
                print(EnergisticsPropertyConverter.WARN.format(target))

    def __make_family_workbook(self):
        root = Utility.get_repo_root()
        trl = copy.deepcopy(Constants.STD_TRANSLATE)
        for item in [LogCurvesConverter.PROPERTY_TYPE_NAME, LogCurvesConverter.PROPERTY_TYPE_ID,
                     LogCurvesConverter.UNIT_QUANTITY_ID]:
            trl[item] = item
        target = os.path.join(root, 'Published', 'LogCurveFamily.1.1.0.xlsx')
        if os.path.exists(target):
            wb = openpyxl.load_workbook(filename=target, data_only=True)
            ws = wb['LogCurveFamily']
            ReferenceDataWorkBook.populate_worksheet(ws, trl, Constants.FIXED, self.families)
            try:
                wb.save(target)
                print(Constants.SUCCESS.format(target))
            except PermissionError:
                print(EnergisticsPropertyConverter.WARN.format(target))

    def __process_one_family(self, main_family_to_family: dict):
        main_family = main_family_to_family.get('MainFamily')
        family = main_family_to_family.get('Family')
        if isinstance(main_family, str) and isinstance(family, str):
            mf = self.main_families.get(main_family, dict())
            measurement = main_family_to_family.get('Measurement')
            unit = main_family_to_family.get('Unit')
            mf['Members'] = mf.get('Members', list())
            mf['Members'].append(family)
            mf['Name'] = main_family
            mf['Code'] = main_family.replace(' ', '')
            mf['Description'] = 'This Main Family contains ' + ', '.join(mf['Members'])
            self.main_families[main_family] = mf
            pty, des, p_guid, qty, dim = self.__look_up_unit_property_and_unit_quantity(family, measurement, unit)
            if pty == '' and qty == '':
                return  # give up
            fmt = '{} PropertyType: {} UnitQuantity: {}; Dimension: {}; PropertyTypeID: {}'
            fam = {
                'Name': family,
                'Description': fmt.format(des, pty, qty, dim, p_guid),
                LogCurvesConverter.PROPERTY_TYPE_NAME: pty,
                LogCurvesConverter.UNIT_QUANTITY_ID: qty
            }
            if p_guid != '':
                fam[LogCurvesConverter.PROPERTY_TYPE_ID] = Utility.id_from_code('PropertyType', p_guid)
            if self.families.get(family) is not None:
                print(f'Non-Unique family {family}')
            self.families[family] = fam

    def __look_up_unit_property_and_unit_quantity(self, family_name: str, property_name: str,
                                                  unit: str) -> Tuple[str, str, str, str, str]:
        dml_pty = ''
        dml_des = ''
        dml_guid = ''
        dml_qty = ''
        dml_dim = ''
        try_me = [family_name, property_name]  # try family first, then property name (=Measurement)
        for attempt in try_me:
            lc_prp = attempt.lower()
            lc_pwu = lc_prp.replace('_', ' ')
            for prp in self.properties_catalog.values():
                pn = prp.get(EnergisticsPropertyConverter.PROPERTY_NAME)
                if pn in [attempt, lc_prp, lc_pwu]:
                    pty = prp.get(EnergisticsPropertyConverter.PROPERTY_NAME)
                    des = prp.get('Property Description')
                    p_guid = prp.get(EnergisticsPropertyConverter.PROPERTY_KEY)
                    qty = prp.get('UnitQuantity')
                    dim = prp.get('Dimension')
                    return pty, des, p_guid, qty, dim
        # try via unit
        for u in self.uom_dictionary.get('quantityClassSet', dict()).get('quantityClass'):
            if unit == '%':
                return 'dimensionless', 'A dimensionless quantity is the ratio of two alike dimensional quantities.', \
                       '13a742f9-296e-4b96-b3af-49eb373f0f87', 'dimensionless', '1'
            if unit in u.get('memberUnit', list()):
                dml_pty, dml_des, dml_guid, dml_qty, dml_dim = self.__find_property_type_by_unit_quantity(u)
                if dml_guid == '':
                    print(f'Error for Family: "{family_name}": Look-up of PropertyType failed: "{dml_qty}"')

                return dml_pty, dml_des, dml_guid, dml_qty, dml_dim
        for u in self.uom_dictionary.get('unitSet', dict()).get('unit'):
            if u.get('symbol', '') == unit:
                dml_dim = u.get('dimension', '1')
                dml_pty = dml_dim
                dml_qty = dml_dim
                dml_guid = ''
                dml_des = u.get('description')
                print(
                    f'Error for Family: "{family_name}": Look-up of PropertyType failed: "{dml_qty}"'
                )

                return dml_pty, dml_des, dml_guid, dml_qty, dml_dim
        print(f'Error for Family: "{family_name}": No association with unit symbol: "{unit}"')
        return dml_pty, dml_des, dml_guid, dml_qty, dml_dim

    def __find_property_type_by_unit_quantity(self, qty: dict) -> Tuple[str, str, str, str, str]:
        qty_name = qty.get('name')
        dml_pty = qty_name
        dml_des = qty.get('description')
        dml_dim = qty.get('dimension', '0')
        for gid, pty in self.properties_catalog.items():
            if pty.get('UnitQuantity', '') == qty_name:
                dml_pty = pty.get('PWLS 3 property', 'Error')
                dml_des = pty.get('Property Description', 'Error')
                dml_dim = qty.get('dimension', '0')
                return dml_pty, dml_des, gid, qty_name, dml_dim
        return dml_pty, dml_des, '', qty_name, dml_dim


class AliasMap(object):
    def __init__(self, src: str, def_org: str, a_t: str):
        self.src = src
        self.def_org = def_org
        self.a_t = a_t

    def __eq__(self, other) -> bool:
        if isinstance(other, AliasMap):
            return self.src == other.src and self.def_org == other.def_org and self.a_t == other.a_t
        return False

    def to_dict(self) -> dict:
        return {'AliasName': self.src, 'DefinitionOrganization': self.def_org, 'AliasNameType': self.a_t}

    def __str__(self):
        return 'AliasNameType: {}, DefinitionOrganization: {}, AliasName: {}'.format(self.a_t, self.def_org, self.src)

    @staticmethod
    def get_alias_properties_from_dict(alias_dict: dict,
                                       key: str) -> Tuple[Union[str, None], Union[str, None], Union[str, None]]:
        a_t = []
        def_org = []
        src = []
        if key in alias_dict:
            for alias in alias_dict[key]:
                a_t.append(alias.a_t)
                def_org.append(alias.def_org)
                src.append(alias.src)
        if src:
            return '|'.join(a_t), '|'.join(def_org), '|'.join(src)
        return None, None, None


class UnitQuantityAliasMappings(object):
    def __init__(self):
        self.alias_dict = {}
        sources = [Constants.OPEN_SPIRIT_JSON, 'POSC_QuantityClass.json', 'POSC_UnitDictionary.json']
        def_organizations = [Constants.OPEN_SPIRIT, Constants.POSC, Constants.POSC]
        for i, source in enumerate(sources):
            fn = os.path.join(Constants.ENERGISTICS_ROOT, 'EnergisticsMappings', 'UQ-Mappings', source)
            mapping_jsn = Utility.load_json(fn)
            def_org = def_organizations[i]
            for mapping in mapping_jsn['classMappingSet']['classMap']:
                target = mapping.get('mapsTo', '')
                src = mapping.get('mapsFrom', '')
                if len(target) > 0 and len(src) > 0:
                    aliases = self.alias_dict.get(target, [])
                    alias = AliasMap(src, def_org, 'IndustryCode')
                    if alias not in aliases:
                        aliases.append(alias)
                        n_aliases = sorted(aliases, key=attrgetter('a_t', 'def_org', 'src'))
                        self.alias_dict[target] = n_aliases

    def get_alias_properties(self, key: str) -> Tuple[Union[str, None], Union[str, None], Union[str, None]]:
        return AliasMap.get_alias_properties_from_dict(self.alias_dict, key)

    def find_map_to_energistics(self, external_code: str) -> Tuple[Union[str, None], Union[str, None]]:
        search = Utility.camel_case_split(external_code).lower()
        for key, aliases in self.alias_dict.items():
            for alias in aliases:
                if alias.src == search:
                    return key, 'identical'
        return None, 'unsupported'


class UnitOfMeasureAliasMappings(object):
    def __init__(self, sources=None, def_organizations=None):
        if sources is None:
            sources = ['EPSG.json', Constants.OPEN_SPIRIT_JSON, 'POSC.json', 'RP66_V1.json', 'RP66_V2.json']
        if def_organizations is None:
            def_organizations = [Constants.EPSG, Constants.OPEN_SPIRIT, Constants.POSC,
                                 Constants.RP66_V1, Constants.RP66_V2]
        self.alias_dict = {}
        self.look_up = {}
        for i, source in enumerate(sources):
            fn = os.path.join(Constants.ENERGISTICS_ROOT, 'EnergisticsMappings', 'UoM-Mappings', source)
            mapping_jsn = Utility.load_json(fn)
            def_org = def_organizations[i]
            for mapping in mapping_jsn['unitMappingSet']['unitMap']:
                target = mapping.get('mapsTo', '')
                src = mapping.get('mapsFrom', '')
                state = mapping.get('state', '')
                if state == 'identical' and len(target) > 0 and len(src) > 0:
                    self.__merge_look_op(src, target)
                    aliases = self.alias_dict.get(target, [])
                    alias = AliasMap(src, def_org, 'IndustryCode')
                    if alias not in aliases:
                        aliases.append(alias)
                        n_aliases = sorted(aliases, key=attrgetter('a_t', 'def_org', 'src'))
                        self.alias_dict[target] = n_aliases
        # add the display symbols
        fn = os.path.join(Constants.ENERGISTICS_ROOT, 'EnergisticsMappings', 'OSDU', Constants.DISPLAY_NAME_MAPPING)
        mapping_jsn = Utility.load_json(fn)
        def_org = 'OSDU'
        for target, alias in mapping_jsn['SymbolAliases'].items():
            aliases = self.alias_dict.get(target, [])
            alias = AliasMap(alias, def_org, 'DisplayName')
            if alias not in aliases:
                aliases.append(alias)
                n_aliases = sorted(aliases, key=attrgetter('a_t', 'def_org', 'src'))
                self.alias_dict[target] = n_aliases

    def __merge_look_op(self, src: str, target: str):
        if src not in self.look_up:
            self.look_up[src] = target
        else:
            existing_target = self.look_up[src]
            if isinstance(existing_target, list):
                if target not in existing_target:
                    existing_target.append(target)
            elif isinstance(existing_target, str) and existing_target != target:
                self.look_up[src] = [existing_target, target]

    def get_alias_properties(self, key: str) -> Tuple[Union[str, None], Union[str, None], Union[str, None]]:
        return AliasMap.get_alias_properties_from_dict(self.alias_dict, key)


class UnitOfMeasureConverter(object):
    AUTHORITY = ''
    PUBLICATION = ''
    VERSION = ''
    UQ = 'UQ'
    UOM = 'UOM'

    def __init__(self, options: GeneratorOptions):
        self.uq_mappings = UnitQuantityAliasMappings()
        self.uom_mappings = UnitOfMeasureAliasMappings()
        path = os.path.join(Constants.ENERGISTICS_ROOT, Constants.RAW_E_UOM)
        self.options = options
        self.units = []
        self.measurements = {}
        catalog = EnergisticsUoMCatalog(Utility.load_json(path))
        UnitOfMeasureConverter.AUTHORITY, UnitOfMeasureConverter.PUBLICATION, UnitOfMeasureConverter.VERSION = \
            catalog.get_authority_publication_revision()
        for item in catalog.get_units():
            self.units.append(Unit(item, catalog).to_dict())

        for m in catalog.get_dimensions():
            Measurement(self.measurements, m, True)
            Measurement(self.measurements, m, False)
        for m in catalog.get_quantities():
            Measurement(self.measurements, m, False)

        if self.options.unit_quantity:
            self.__add_uq_aliases()
            self.__save_to_workbook(self.UQ)
        if self.options.unit_symbol_mapping:
            self.__augment_unit_symbol_mapping()
        if self.options.unit_of_measure:
            self.__add_uom_aliases()
        if self.options.unit_of_measure:
            self.__save_to_workbook(self.UOM)

    def __augment_unit_symbol_mapping(self):
        tbl_fmt = '{}|{}|{}|{}'
        check = re.compile('^.*((2|3)\d|(\d2|\d3)).*$')
        path = os.path.join(Constants.ENERGISTICS_ROOT, 'EnergisticsMappings', 'OSDU',
                            Constants.DISPLAY_NAME_TEMPLATE)
        name_aliases = Utility.load_json(path)
        maps = name_aliases.get('Swap', {})
        name_aliases['SymbolAliases'] = {}
        aliases = name_aliases.get('SymbolAliases')
        print(tbl_fmt.format('UnitDimensionName', 'Unit Symbol', 'Display Symbol', 'State'))
        print(tbl_fmt.format('----', '----', '----', '----'))

        for item in self.units:
            symbol = item.get('Code')
            swapped_symbol = symbol
            for key, value in maps.items():
                found = check.match(swapped_symbol)
                if not bool(found) or key not in ['2', '3']:
                    swapped_symbol = swapped_symbol.replace(key, value)
            if swapped_symbol == 'in':
                swapped_symbol = '"'
            if swapped_symbol != symbol:
                aliases[symbol] = swapped_symbol
            state = 'kept' if swapped_symbol == symbol else 'beautified'
            print(tbl_fmt.format(item.get('UnitDimensionName'), symbol, swapped_symbol, state))
        path = os.path.join(Constants.ENERGISTICS_ROOT, 'EnergisticsMappings', 'OSDU',
                            Constants.DISPLAY_NAME_MAPPING)
        Utility.save_json(name_aliases, path)

    def __add_uq_aliases(self):
        for key, item in self.measurements.items():
            a_t, def_org, src = self.uq_mappings.get_alias_properties(key)
            # returns "AliasName_1", "AliasNameTypeID_1", "DefinitionOrganisationID_1"
            if a_t is not None:
                item['AliasNameTypeID_1'] = a_t
                item['DefinitionOrganisationID_1'] = def_org
                item['AliasName_1'] = src

    def __add_uom_aliases(self):
        for item in self.units:
            key = item.get('Code', '')
            a_t, def_org, src = self.uom_mappings.get_alias_properties(key)
            # returns "AliasName_1", "AliasNameTypeID_1", "DefinitionOrganisationID_1"
            if a_t is not None:
                item['AliasNameTypeID_1'] = a_t
                item['DefinitionOrganisationID_1'] = def_org
                item['AliasName_1'] = src

    def __determine_target_wb(self, what: str) -> Tuple[str, str, dict]:
        root = Utility.get_repo_root()
        if what == self.UQ:
            catalog = self.measurements
            return os.path.join(root, 'Published', 'UnitQuantity.1.0.0.xlsx'), 'UnitQuantity', catalog
        elif what == self.UOM:
            catalog = {item.get('Code'): item for item in self.units}
            return os.path.join(root, 'Published', 'UnitOfMeasure.1.0.0.xlsx'), 'UnitOfMeasure', catalog
        return '', '', {}

    def __save_to_workbook(self, what: str):
        translate = self.__get_translation(what)
        target, sheet, catalog = self.__determine_target_wb(what)
        if os.path.exists(target):
            wb = openpyxl.load_workbook(filename=target, data_only=True)
            ws = wb[sheet]
            ReferenceDataWorkBook.populate_worksheet(ws, translate, {}, catalog)
            try:
                wb.save(target)
                wb.close()
                print(Constants.SUCCESS.format(target))
            except PermissionError:
                print(EnergisticsPropertyConverter.WARN.format(target))
        else:
            print('Template workbook {} is not pre-created. '
                  'A file with the appropriate column(=property) names must exist.'.format(target))

    def __get_translation(self, what: str) -> dict:
        result = {}
        if what == self.UOM:
            columns = ["Name", "AliasName_1", "AliasNameTypeID_1", "DefinitionOrganisationID_1", "EffectiveDateTime_1",
                       "TerminationDateTime_1", "ID", "InactiveIndicator", "Description", "Code", "Authority",
                       "Publication", "Revision", "CoefficientA", "CoefficientB", "CoefficientC", "CoefficientD",
                       "IsBaseUnit", "PersistableReference", "UnitDimensionCode", "UnitDimensionName", "UnitQuantityID"]
        else:
            columns = ["Name", "AliasName_1", "AliasNameTypeID_1", "DefinitionOrganisationID_1", "EffectiveDateTime_1",
                       "TerminationDateTime_1", "ID", "InactiveIndicator", "Description", "Code", "Authority",
                       "Publication", "Revision", "BaseForConversion", "MemberUnits[]", "ParentUnitQuantity",
                       "PersistableReference", "UnitDimension"]
        for column in columns:
            key = column.replace('[', '').replace(']', '')
            result[key] = column
        return result

    @staticmethod
    def add_publication_info(record: dict):
        record['Authority'] = UnitOfMeasureConverter.AUTHORITY
        record['Publication'] = UnitOfMeasureConverter.PUBLICATION
        record['Revision'] = UnitOfMeasureConverter.VERSION


class EnergisticsUoMCatalog(object):
    def __init__(self, catalog: dict):
        self.catalog = catalog

    def get_dimension(self, dimension_code):
        for dim in self.get_dimensions():
            if dim['dimension'] == dimension_code:
                return dim
        return None

    def get_units(self):
        return self.catalog['uomDictionary']['unitSet']['unit']

    def get_dimensions(self):
        return self.catalog['uomDictionary']['unitDimensionSet']['unitDimension']

    def get_quantities(self):
        return self.catalog['uomDictionary']['quantityClassSet']['quantityClass']

    def get_authority_publication_revision(self) -> Tuple[str, str, str]:
        return self.catalog['uomDictionary']['originator'], self.catalog['uomDictionary']['title'], \
               self.catalog['uomDictionary']['@version']


class Measurement(object):
    def __init__(self, measurements: dict, energistics_um: dict, is_dim):
        code = energistics_um['name']
        name = code
        dim = energistics_um['dimension']
        code = dim if is_dim else name
        prp = measurements.get(code, dict())
        ancestry = dim if is_dim else '.'.join([dim, code])
        member_units = energistics_um.get('memberUnit')
        prp['Name'] = name
        prp['Code'] = code
        prp['ID'] = code
        prp['InactiveIndicator'] = False
        prp['UnitDimension'] = dim
        prp['BaseForConversion'] = energistics_um['baseForConversion']
        if member_units:
            prp['MemberUnits'] = '|'.join(member_units)
        prp['ParentUnitQuantity'] = dim
        prp['PersistableReference'] = self.__pr(ancestry)
        UnitOfMeasureConverter.add_publication_info(prp)
        measurements[code] = prp

    @staticmethod
    def __pr(ancestry: str):
        pr = {'ancestry': ancestry, 'type': 'UM'}
        return json.dumps(pr, separators=(',', ':'))


class Unit(object):
    def __init__(self, energistics_unit: dict, catalog: EnergisticsUoMCatalog):
        prp = {}
        sym = energistics_unit['symbol']
        prp['InactiveIndicator'] = False
        description = energistics_unit.get('description')
        if description:
            prp['Description'] = description
        prp['Code'] = sym
        prp['ID'] = sym
        uq_id = self.__get_unit_quantity_id(sym, energistics_unit['dimension'], catalog)
        prp['UnitQuantityID'] = uq_id
        prp['UnitOfMeasureSymbol'] = sym
        prp['UnitDimensionCode'] = energistics_unit['dimension']
        prp['Name'] = energistics_unit['name']
        prp['IsBaseUnit'] = 'isBase' in energistics_unit
        dim = catalog.get_dimension(energistics_unit['dimension'])
        prp['UnitDimensionName'] = dim['name']
        a = self.get_number(energistics_unit, 'A')
        b = self.get_number(energistics_unit, 'B')
        c = self.get_number(energistics_unit, 'C')
        d = self.get_number(energistics_unit, 'D')
        prp['CoefficientA'] = a
        prp['CoefficientB'] = b
        prp['CoefficientC'] = c
        prp['CoefficientD'] = d
        prp['PersistableReference'] = self.__pr(prp)
        UnitOfMeasureConverter.add_publication_info(prp)
        self.properties = prp

    @staticmethod
    def __pr(prp: dict):
        pr = {'abcd': {'a': prp['CoefficientA'], 'b': prp['CoefficientB'],
                       'c': prp['CoefficientC'], 'd': prp['CoefficientD']},
              'symbol': prp['Code'],
              'baseMeasurement': {'ancestry': prp['UnitDimensionCode'],
                                  'type': 'UM'},
              'type': 'UAD'
              }
        return json.dumps(pr, separators=(',', ':'))

    @staticmethod
    def get_number(energistics_unit: dict, coefficient: str):
        default = '0'
        if coefficient in {'B', 'C'}:
            default = '1'
        c = energistics_unit.get(coefficient, default)
        if 'PI' not in c:
            return float(c)
        v = 1.0
        for fac in c.split('*'):
            v *= math.pi if fac == 'PI' else float(fac)
        return v

    def to_dict(self):
        return self.properties

    @staticmethod
    def __get_unit_quantity_id(sym: str, dimension: str, catalog: EnergisticsUoMCatalog) -> str:
        if dimension == 'none':
            candidates = [
                uq['name']
                for uq in catalog.get_quantities()
                if sym in uq.get('memberUnit', [])
            ]
            if len(candidates) == 1:
                return candidates[0]
            elif len(candidates) <= 0:
                print('No UnitQuantity found for non-dimensional unit "{}"'.format(sym))
            else:
                print('More than one UnitQuantity found for non-dimensional unit "{}"'.format(sym))
                return candidates[0]
        return dimension


if __name__ == '__main__':
    generator_options = GeneratorOptions()
    if generator_options.lis:
        LisSymbolMapBuilder()
    if generator_options.property_type or generator_options.families:
        pc = EnergisticsPropertyConverter(generator_options.property_type)
    else:
        pc = None
    if generator_options.families:
        MainFamiliesAndFamilies(pc)
    if generator_options.curve_type:
        LogCurvesConverter()
    if generator_options.unit_quantity or generator_options.unit_of_measure:
        UnitOfMeasureConverter(generator_options)
