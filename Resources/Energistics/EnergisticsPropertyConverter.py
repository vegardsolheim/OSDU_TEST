import copy
import os
import openpyxl
import json
from openpyxl.worksheet.worksheet import Worksheet
from openpyxl.workbook import Workbook
from openpyxl.utils.cell import coordinate_from_string
import urllib
from typing import Tuple, Union
import argparse


class Constants(object):
    TRANSLATION = {'Name': 'Name',
                   'Description': 'Description',
                   'Code': 'Code',
                   'Source': 'Publication',
                   'AliasName_1': 'AliasName_1',
                   'AliasNameTypeID_1': 'AliasNameTypeID_1',
                   'DefinitionOrganisationID_1': 'DefinitionOrganisationID_1'}
    FIXED = {'Authority': 'OSDU, Schlumberger',
             'Revision': '2021-03-05T12:00:00+00:00'}
    DATA = 'data'
    REFERENCE_DATA = 'ReferenceData'


class LogCurvesConverter(object):
    LOGS_XLSX = 'PWLS v3.0 Logs.xlsx'
    PROPERTY_KEY = 'UniqueKey'
    CURVE_MNEMONIC = 'Curve Mnemonic'
    PROPERTY_NAME = 'PWLS v3 Property'
    UNIT_QUANTITY = 'Curve Unit Quantity Class'
    CURVE_DESCRIPTION = 'Curve Description'
    DESCRIPTION = 'Description'
    COMPANY_CODE = 'Company Code'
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
    WARN = 'Error: no permission to write {} - file opened in Excel?'

    def __init__(self):
        self.property_type_lookup = PublishedPropertyType()
        self.company_lookup = PublishedStandardsOrganisation()
        self.wb, self.ws_property = self.__read_pwls_logs_properties()
        self.properties = Catalog(self.ws_property, self.PROPERTY_KEY)
        self.wb.close()
        self.properties_catalog = {}
        self.__augment_catalog()
        self.__save_to_workbook()

    def __augment_catalog(self):
        er_cnt = 0
        wr_cnt = 0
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
                company = in_record.get(self.COMPANY_NAME)
                parts = []
                if self.CURVE_DESCRIPTION in in_record:
                    parts.append(in_record[self.CURVE_DESCRIPTION])
                cc = in_record.get(self.COMPANY_CODE)
                if cc:
                    cc_id = self.company_lookup.look_up([cc, company])
                    if cc_id:
                        record[self.ACQUISITION_COMPANY_ID] = cc_id + ':'
                    parts.append('Company: {} ({})'.format(company, cc))
                pn = in_record.get(self.PROPERTY_NAME)
                if pn:
                    parts.append('PropertyTypeName: {}'.format(pn))
                uq = in_record.get(self.UNIT_QUANTITY)
                if uq:
                    parts.append('UnitQuantity: {}'.format(uq))
                if uq and pn:
                    pt, warning = self.property_type_lookup.look_up(uq.lower(), pn.lower(), n_key)
                    if len(warning) > 0:
                        wr_cnt += 1
                        parts.append(warning)
                        if 'Error:' in warning:
                            er_cnt += 1
                    if pt:
                        pid = pt.get(PublishedPropertyType.RECORD_ID) + ':'
                        record[self.PROPERTY_TYPE_NAME] = pn
                        record[self.PROPERTY_TYPE_ID] = pid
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
                self.properties_catalog[n_key] = record
        print('Summary {} of {} have UnitQuantity/PropertyType problems, {} errors.'.format(wr_cnt, al_cnt, er_cnt))

    def __read_pwls_logs_properties(self) -> Tuple[Workbook, Worksheet]:
        print('Reading {}'.format(self.LOGS_XLSX))
        path = os.path.join(os.path.dirname(__file__), self.LOGS_XLSX)
        wb = openpyxl.load_workbook(filename=path, data_only=True)
        print('Loaded {}'.format(self.LOGS_XLSX))
        return wb, wb['Curves']

    def __save_to_workbook(self):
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
            'DefinitionOrganisationID_1': 'DefinitionOrganisationID_1'
        }
        root = Utility.get_authoring_root()
        target = os.path.join(root, 'Authoring', 'LogCurveType.1.1.0.xlsx')
        if os.path.exists(target):
            wb = openpyxl.load_workbook(filename=target, data_only=True)
            ws = wb['LogCurveType']
            fixed = {
                'Authority': 'Energistics PWLS-3',
                'Revision': EnergisticsPropertyConverter.DATE
            }
            ReferenceDataWorkBook.populate_worksheet(ws, translate, fixed, self.properties_catalog)
            try:
                wb.save(target)
            except PermissionError:
                print(EnergisticsPropertyConverter.WARN.format(target))
        else:
            print('Template workbook {} not pre-created.'.format(target))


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
    WARN = 'Error: no permission to write {} - file opened in Excel?'
    NON_DIM = ['address', 'code', 'type', 'count', 'data mask', 'description',
               'formula', 'geometry', 'grade', 'identifier', 'flag', 'explicit index', 'name', 'ordinal number',
               'direction', 'remarks', 'response equation', 'source']

    def __init__(self):
        self.unit_quantities_not_found = {}
        self.unit_quantity_look_up = UnitQuantity().unit_quantities
        self.ws_property = self.read_properties()
        self.title = self.ws_property.cell(row=1, column=1).value
        self.uom = UnitOfMeasure()
        self.properties = Catalog(self.ws_property, self.PROPERTY_KEY)
        self.properties_catalog = {}
        self.__augment_properties_catalog()
        self.__unitless_treatment()
        self.__add_aliases()
        self.__save_to_workbook()

    def read_properties(self) -> Worksheet:
        path = os.path.join(os.path.dirname(__file__), self.PROPERTIES_XLSX)
        wb = openpyxl.load_workbook(filename=path, data_only=True)
        return wb['Properties']

    def __unitless_treatment(self):
        for k, prp in self.properties_catalog.items():
            qty = prp.get(self.PRIMARY_QTY_CLASS)
            if qty is not None and qty == 'unitless':
                parent_names = self.__get_ancestries(prp)
                for p in parent_names:
                    if p in self.NON_DIM:
                        prp[self.PRIMARY_QTY_CLASS] = 'non-dimensional'
                        self.properties_catalog[k][self.DIMENSION] = 'non-dimensional'
                        self.properties_catalog[k][self.UNIT_QUANTITY] = 'non-dimensional'
                        break
                    else:
                        prp[self.PRIMARY_QTY_CLASS] = 'dimensionless'
                        self.properties_catalog[k][self.DIMENSION] = 'dimensionless'
                        self.properties_catalog[k][self.UNIT_QUANTITY] = 'dimensionless'

    def __get_ancestries(self, prp: dict) -> list:
        result = [prp.get(self.PROPERTY_NAME)]
        code = ''
        while code not in ['N/A', 'property']:
            guid = prp.get(self.PARENT_GUID)
            prp = self.properties_catalog.get(guid)
            code = prp.get(self.PROPERTY_NAME)
            result.append(code)
        return result

    def __add_aliases(self):
        for key, prp in self.properties_catalog.items():
            nam = prp.get('Name')
            ana = []
            ata = []
            doa = list()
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
        qty = self.__unit_quantity_by_name(one_property.get(self.PRIMARY_QTY_CLASS))
        if qty is None and one_property.get(self.PRIMARY_QTY_CLASS) == 'unitless':
            self.__fill_qty(one_property, 'unitless')
            return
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
            one_property['UnitQuantity'] = qty['name']
            one_property['Dimension'] = qty['dimension']

    def __unit_quantity_by_name(self, name: str):
        result = None
        if name is not None:
            if name == 'property':
                result = '1'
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
        root = Utility.get_authoring_root()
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
            except PermissionError:
                print(EnergisticsPropertyConverter.WARN.format(target))


class ReferenceDataWorkBook(object):
    def __init__(self):
        pass  # all static here

    @staticmethod
    def populate_worksheet(ws: Worksheet, translate: dict, fixed: dict, catalog: dict):
        #  ['Name', 'AliasName_1', 'AliasNameTypeID_1', 'DefinitionOrganisationID_1', 'EffectiveDateTime_1',
        #   'TerminationDateTime_1', 'ID', 'InactiveIndicator', 'Description', 'Code', 'Authority', 'Publication',
        #   'Revision', ParentName	ParentPropertyTypeID	UnitQuantityID 'Action', 'Comment',
        #   '(COMPANY: insert comment)', 'State']
        look_up = ReferenceDataWorkBook.__get_workbook_look_up(ws)
        for row, (code, item) in enumerate(catalog.items(), start=2):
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
    def __handle_relationships(column_name: str, raw_value: str) -> str:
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
    def __get_workbook_look_up(ws: Worksheet) -> dict:
        look_up = {}
        for row in ws.rows:
            for cell in row:
                if cell.value is not None:
                    value = cell.value
                    look_up[value] = cell.column
                    look_up[cell.column] = value
            break
        return look_up


class UnitQuantity(object):
    def __init__(self):
        file_path = os.path.abspath(__file__)
        root = os.path.dirname(os.path.dirname(os.path.dirname(file_path)))
        path = os.path.join(root, 'Manifests', 'reference-data', 'OPEN', 'UnitQuantity.1.0.0.json')
        manifest = Utility.load_json(path)
        self.unit_quantities = {}
        for uq in manifest.get(Constants.REFERENCE_DATA, []):
            uq_id = uq.get('id')
            uq_code = uq.get(Constants.DATA, dict()).get('Code')
            if uq_id and uq_code:
                self.unit_quantities[uq_code] = uq_id
                if '(' in uq_code:
                    c = uq_code.replace('(', '').replace(')', '')
                    self.unit_quantities[c] = uq_id


class UnitOfMeasure(object):
    UOM = 'EnergisticsUoM.json'

    def __init__(self):
        self.energistics_uom = Utility.load_json(self.UOM)
        self.look_up = {}
        for dim in self.energistics_uom['uomDictionary']['unitDimensionSet']['unitDimension']:
            name = dim['dimension']
            self.look_up[name] = {'name': name, 'dimension': dim['dimension']}
            name = dim['name']
            self.look_up[name] = {'name': name, 'dimension': dim['dimension']}
        for qty in self.energistics_uom['uomDictionary']['quantityClassSet']['quantityClass']:
            name = qty['name']
            dm = self.look_up[qty['dimension']]['dimension']
            self.look_up[name] = {'name': name, 'dimension': dm}
            if '(' in name:
                n = name.replace('(', '').replace(')', '')
                self.look_up[n] = {'name': name, 'dimension': dm}


class PublishedStandardsOrganisation(object):
    def __init__(self):
        root = Utility.get_authoring_root()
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
    WARNING = 'Warning: Curve {}: {}'

    def __init__(self):
        root = Utility.get_authoring_root()
        m_path = os.path.join(root, 'Manifests', 'reference-data', 'OPEN', 'PropertyType.1.0.0.json')
        manifest = Utility.load_json(m_path)
        self.unit_quantity_property = {}
        count = 0
        for record in manifest.get(Constants.REFERENCE_DATA, []):
            data = record.get(Constants.DATA, {})
            uq = Utility.get_code_from_id(data.get('UnitQuantityID', ''))
            prc = data.get('Code', '')
            if len(uq) > 0 and len(prc) > 0:
                key = self.KEY_FMT.format(uq, prc)
                if key in self.unit_quantity_property:
                    parent = Utility.get_code_from_id(data.get('ParentPropertyTypeID', ''))
                    print('Non-unique key :{} (parent: {})'.format(key, parent))
                    count += 1
                else:
                    self.unit_quantity_property[key] = {
                        self.UNIT_QUANTITY: uq,
                        self.PROPERTY_TYPE: prc,
                        self.RECORD_ID: record.get('id')
                    }
            else:
                print('Problematic {}|{}'.format(uq, prc))
        print('Number of duplicates: {}'.format(count))

    def look_up(self, uq: str, pn: str, curve: str) -> Tuple[Union[dict, None], str]:
        o_key = self.KEY_FMT.format(uq, pn)
        unit_quantity_name = uq if uq != 'unitless' else 'dimensionless'
        property_name = uq if pn == 'none' else pn
        key = self.KEY_FMT.format(unit_quantity_name, property_name)
        warning = ''
        if key not in self.unit_quantity_property:
            if property_name == 'none':
                n_key = self.KEY_FMT.format(unit_quantity_name, unit_quantity_name)  # try to find the base property
                if n_key in self.unit_quantity_property:
                    return self.unit_quantity_property[n_key], warning
                property_name = unit_quantity_name  # try nevertheless
            candidates = self.__scan_for_candidates(unit_quantity_name, property_name)
            if unit_quantity_name == 'dimensionless':
                priorities = [self.PROPERTY_TYPE, self.UNIT_QUANTITY]
                compare_to = [property_name, unit_quantity_name]
            else:
                priorities = [self.UNIT_QUANTITY, self.PROPERTY_TYPE]
                compare_to = [unit_quantity_name, property_name]
            for i, priority in enumerate(priorities):
                for item in candidates:
                    if item[priority] == compare_to[i]:
                        warn = self.__warning(priority, o_key, item)
                        return item, warn
            warning = 'Error: nothing found for {}|{}'.format(unit_quantity_name, property_name)
        return self.unit_quantity_property.get(key), warning

    def __scan_for_candidates(self, uq: str, pn: str) -> list:
        uqp_s = uq.split(' ')
        pnp_s = pn.split(' ')
        candidates = [
            item
            for item in self.unit_quantity_property.values()
            if item.get(self.UNIT_QUANTITY) == uq
               or item.get(self.PROPERTY_TYPE) == pn
        ]
        weighted_candidate = {}
        for i, item in enumerate(candidates):
            n = 0
            a = 0
            for uqp in uqp_s:
                a += 1
                if uqp in item.get(self.UNIT_QUANTITY):
                    n += 1
            for pnp in pnp_s:
                a += 1
                if pnp in item.get(self.PROPERTY_TYPE):
                    n += 1
            weight = n / a
            key = '{:1.6f}-{:05d}'.format(weight, len(candidates) - i)
            weighted_candidate[key] = item
        return [
            weighted_candidate[k]
            for k in reversed(list(weighted_candidate.keys()))
        ]

    @staticmethod
    def __warning(priority: str, key: str, item: dict) -> str:
        fmt = 'Warning: No exact UnitQuantity|PropertyType match; priority: {}; defined as {} but related to {}|{}'
        return fmt.format(priority, key,
                          item.get(PublishedPropertyType.UNIT_QUANTITY),
                          item.get(PublishedPropertyType.PROPERTY_TYPE))


class Utility(object):
    def __init__(self):
        pass  # nothing to do here

    @staticmethod
    def load_json(path):
        """Load a JSON file given as path"""
        try:
            with open(path, "r", encoding='utf-8') as text_file:
                j_obj = json.load(text_file)
            return j_obj
        except json.decoder.JSONDecodeError as err:
            print('Error loading JSON {}: {}.'.format(path, str(err)))
            exit(-1)

    @staticmethod
    def get_authoring_root() -> str:
        file_path = os.path.abspath(__file__)
        return os.path.dirname(os.path.dirname(os.path.dirname(file_path)))

    @staticmethod
    def get_code_from_id(record_id: str) -> str:
        code = ':'.join(record_id[:-1].split(':')[2:])
        return urllib.parse.unquote(code)

    @staticmethod
    def id_from_code(p_type: str, pid: str) -> str:
        return '{}:reference-data--{}:{}:'.format(EnergisticsPropertyConverter.SRN_NAMESPACE_PREFIX, p_type, pid)


class Catalog(object):
    def __init__(self, work_sheet: Worksheet, key: str):
        self.ws = work_sheet
        self.catalog_item_records = []
        self.catalog_items = dict()
        self.freeze_row = coordinate_from_string(self.ws.freeze_panes)[1]
        self.past_header = False
        self.look_up = {}
        for i, row in enumerate(self.ws):
            record = {}
            for cell in row:
                self.__process_header_or_record_cell(cell, record)
            if self.past_header:
                self.__add_record_to_catalog(key, record)

    def __process_header_or_record_cell(self, cell, record):
        if cell.value is not None:
            value = cell.value
            self.past_header = self.past_header or cell.row >= self.freeze_row
            if not self.past_header:
                self.look_up[value] = cell.column
                self.look_up[cell.column] = value
            else:
                record[self.look_up[cell.column]] = cell.value

    def __add_record_to_catalog(self, key, record):
        item = CatalogItem(record, key)
        self.catalog_item_records.append(item)
        cs = self.catalog_items.get(item.get_key(), list())
        cs.append(item)
        self.catalog_items[item.get_key()] = cs


class CatalogItem(object):
    def __init__(self, record_dict: dict, key: str):
        self.__key = key
        self.record = record_dict

    def get_key(self):
        return self.record.get(self.__key, 'None').strip()


class MainFamiliesAndFamilies(object):
    F_TO_MF = 'family_to_main_family_catalog.json'

    def __init__(self, properties: EnergisticsPropertyConverter):
        self.properties_catalog = properties.properties_catalog
        self.uom_dictionary = properties.uom.energistics_uom.get('uomDictionary')
        self.main_families = {}
        self.families = {}
        raw_catalog = Utility.load_json(self.F_TO_MF)
        log_infos = raw_catalog.get('LogFiles', dict()).get('loginfo')
        if log_infos:
            for item in log_infos:
                self.__process_one_family(item)
        self.__make_main_family_workbook()
        self.__make_family_workbook()
        print('Done')

    def __make_main_family_workbook(self):
        root = Utility.get_authoring_root()
        target = os.path.join(root, 'Authoring', 'LogCurveMainFamily.1.0.0.xlsx')
        if os.path.exists(target):
            wb = openpyxl.load_workbook(filename=target, data_only=True)
            ws = wb['LogCurveMainFamily']
            ReferenceDataWorkBook.populate_worksheet(ws, Constants.TRANSLATION, Constants.FIXED, self.main_families)
            if ws:
                return  # don't touch LogCurveMainFamily
            try:
                wb.save(target)
            except PermissionError:
                print(EnergisticsPropertyConverter.WARN.format(target))

    def __make_family_workbook(self):
        root = Utility.get_authoring_root()
        trl = copy.deepcopy(Constants.TRANSLATION)
        for item in ['PropertyType.Name', 'PropertyType.PropertyTypeID', 'UnitQuantityID']:
            trl[item] = item
        target = os.path.join(root, 'Authoring', 'LogCurveFamily.1.1.0.xlsx')
        if os.path.exists(target):
            wb = openpyxl.load_workbook(filename=target, data_only=True)
            ws = wb['LogCurveFamily']
            ReferenceDataWorkBook.populate_worksheet(ws, trl, Constants.FIXED, self.families)
            try:
                wb.save(target)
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
            pty, des, p_guid, qty, dim = self.__look_up_unit_property_and_unit_quantity(measurement, unit)
            if pty == '' and qty == '':
                return  # give up
            fmt = '{} PropertyType: {} UnitQuantity: {}; Dimension: {}; PropertyTypeID: {}'
            fam = {
                'Name': family,
                'Description': fmt.format(des, pty, qty, dim, p_guid),
                'PropertyType.Name': pty,
                'UnitQuantityID': qty
            }
            if p_guid != '':
                fam['PropertyType.PropertyTypeID'] = Utility.id_from_code('PropertyType', p_guid)
            if self.families.get(family) is not None:
                print('Non-Unique family {}'.format(family))
            self.families[family] = fam

    def __look_up_unit_property_and_unit_quantity(self, property_name: str, unit: str) -> \
            Tuple[str, str, str, str, str]:
        dml_pty = ''
        dml_des = ''
        dml_guid = ''
        dml_qty = ''
        dml_dim = ''
        lc_prp = property_name.lower()
        lc_pwu = lc_prp.replace('_', ' ')
        for prp in self.properties_catalog.values():
            pn = prp.get(EnergisticsPropertyConverter.PROPERTY_NAME)
            if pn in [property_name, lc_prp, lc_pwu]:
                pty = prp.get(EnergisticsPropertyConverter.PROPERTY_NAME)
                des = prp.get('Property Description')
                p_guid = prp.get(EnergisticsPropertyConverter.PROPERTY_KEY)
                qty = prp.get('UnitQuantity')
                dim = prp.get('Property Dimension')
                return pty, des, p_guid, qty, dim
        # try via unit
        for u in self.uom_dictionary.get('quantityClassSet', dict()).get('quantityClass'):
            if unit == '%':
                return 'dimensionless', 'A dimensionless quantity is the ratio of two alike dimensional quantities.', \
                       '13a742f9-296e-4b96-b3af-49eb373f0f87', 'dimensionless', '1'
            if unit in u.get('memberUnit', list()):
                dml_pty = u.get('name')
                dml_des = u.get('description', 'Derived via unit from UnitQuantity.')
                dml_dim = u.get('dimension')
                dml_qty = u.get('name')
                return dml_pty, dml_des, dml_guid, dml_qty, dml_dim
        for u in self.uom_dictionary.get('unitSet', dict()).get('unit'):
            if u.get('symbol', '') == unit:
                dml_dim = u.get('dimension', '1')
                dml_pty = dml_dim
                dml_qty = dml_dim
                dml_guid = ''
                dml_des = u.get('description')
                return dml_pty, dml_des, dml_guid, dml_qty, dml_dim
        print('Property {} - no association; unit {}'.format(property_name, unit))
        return dml_pty, dml_des, dml_guid, dml_qty, dml_dim


class GeneratorOptions(object):
    def __init__(self):
        parser = argparse.ArgumentParser(
            description="Convert Energistics resources into OSDU reference-value workbooks.")
        parser.add_argument('-c',
                            help='LogCurveType parsing (PWLS 3), default false',
                            action='store_true', default=False)
        parser.add_argument('-f', help='MainFamilies and Families',
                            action='store_true', default=False)
        parser.add_argument('-p', help='PropertyType parsing (PWLS 3)',
                            action='store_true', default=False)
        parser.add_argument('-workbook', help='Transfer definitions to the workbook, default False.',
                            action='store_true', default=False)
        arguments = parser.parse_args()
        self.property_type = arguments.p
        self.families = arguments.f
        self.curve_type = arguments.c


if __name__ == '__main__':
    options = GeneratorOptions()
    pc = None
    if options.property_type or options.families:
        pc = EnergisticsPropertyConverter()
    if options.families:
        MainFamiliesAndFamilies(pc)
    if options.curve_type:
        LogCurvesConverter()
