import html
import os
import openpyxl
import json
from openpyxl.worksheet.worksheet import Worksheet
from openpyxl.utils.cell import coordinate_from_string
import urllib
from typing import Tuple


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
    SRN_NAMESPACE_PREFIX = '{{NAMESPACE}}'
    DATE = '2021-02-25T12:00:00Z'
    WARN = 'Error: no permission to write {} - file opened in Excel?'

    def __init__(self):
        self.wb = None
        self.ws_property = self.read_properties()
        self.properties = Catalog(self.ws_property, self.PROPERTY_KEY)
        self.wb.close()
        self.properties_catalog = dict()
        self.__augment_catalog()
        self.__save_to_workbook()

    def __augment_catalog(self):
        for key, curve in self.properties.catalog_items.items():
            if key is None:
                continue
            n = 1
            append_counter = len(curve) > 1
            for c in curve:
                n_key = key
                if append_counter:
                    n_key = '{}:{}'.format(key, str(n))
                    n = n + 1
                in_record = c.record
                record = dict()
                company = in_record.get(self.COMPANY_NAME)
                parts = list()
                if self.CURVE_DESCRIPTION in in_record:
                    parts.append(in_record[self.CURVE_DESCRIPTION])
                parts.append('Company: {} ({})'.format(company, in_record.get(self.COMPANY_CODE, '---')))
                if self.PROPERTY_NAME in in_record:
                    parts.append('PropertyTypeName: {}'.format(in_record[self.PROPERTY_NAME]))
                if self.UNIT_QUANTITY in in_record:
                    parts.append('UnitQuantity: {}'.format(in_record[self.UNIT_QUANTITY]))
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

    def read_properties(self) -> Worksheet:
        print('Reading {}'.format(self.LOGS_XLSX))
        path = os.path.join(os.path.dirname(__file__), self.LOGS_XLSX)
        self.wb = openpyxl.load_workbook(filename=path, data_only=True)
        print('Loaded {}'.format(self.LOGS_XLSX))
        return self.wb['Curves']

    def __save_to_workbook(self):
        translate = {
            self.NAME: 'Name',
            self.CODE: self.CODE,
            self.DESCRIPTION: self.DESCRIPTION,
            'AliasName_1': 'AliasName_1',
            'AliasNameTypeID_1': 'AliasNameTypeID_1',
            'DefinitionOrganisationID_1': 'DefinitionOrganisationID_1',
        }
        fixed = {
            'Authority': 'Energistics PWLS-3',
            'Revision': EnergisticsPropertyConverter.DATE
        }
        root = Utility.get_authoring_root()
        target = os.path.join(root, 'Published', 'LogCurveType.1.0.0.xlsx')
        if os.path.exists(target):
            wb = openpyxl.load_workbook(filename=target, data_only=True)
            ws = wb['LogCurveType']
            ReferenceDataWorkBook.populate_worksheet(ws, translate, fixed, self.properties_catalog)
            try:
                wb.save(target)
            except PermissionError:
                print(EnergisticsPropertyConverter.WARN.format(target))
        else:
            print('Template workbook {} not pre-created.'.format(target))


class EnergisticsPropertyConverter(object):
    SAVE_PROPERTY = True
    PROPERTIES_XLSX = 'PWLS v3.0 Properties.xlsx'
    PROPERTY_KEY = 'Property GUID'
    PROPERTY_NAME = 'PWLS 3 property'
    PARENT = 'Parent PWLS 3 Property'
    PRIMARY_QTY_CLASS = 'Primary QuantityClass'
    SRN_NAMESPACE_PREFIX = '{{NAMESPACE}}'
    DATE = '2021-02-25T12:00:00Z'
    WARN = 'Error: no permission to write {} - file opened in Excel?'
    UNITLESS = 'unitless'
    DIMENSIONLESS = 'dimensionless'

    def __init__(self):
        self.unit_quantities_not_found = dict()
        self.unit_quantity_look_up = UnitQuantity().unit_quantities
        self.ws_property = self.read_properties()
        self.title = self.ws_property.cell(row=1, column=1).value
        self.uom = UnitOfMeasure()
        self.unitless = self.__unit_quantity_by_name(self.DIMENSIONLESS)
        self.properties = Catalog(self.ws_property, self.PROPERTY_KEY)
        self.properties_catalog = dict()
        self.__augment_properties_catalog()
        self.__add_aliases()
        if len(self.unit_quantities_not_found) > 0:
            print('Warning: The following properties and unit quantities could not be associated '
                  'with a formal UnitQuantity')
            n = 0
            for k, v in self.unit_quantities_not_found.items():
                n += 1
                print('{:4d} "{}", references {} times'.format(n, k, v))
        if not self.SAVE_PROPERTY:
            return
        self.__save_to_workbook()

    def read_properties(self) -> Worksheet:
        path = os.path.join(os.path.dirname(__file__), self.PROPERTIES_XLSX)
        wb = openpyxl.load_workbook(filename=path, data_only=True)
        return wb['Properties']

    def __add_aliases(self):
        for key, prp in self.properties_catalog.items():
            if len(prp) == 0:
                continue
            nam = prp.get('Name')
            ana = [prp['Property GUID']]
            ata = ['UniqueIdentifier']
            doa = ['Energistics PWLS 3']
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
                self.__create_unique_id(one_property)
                if 'UnitQuantity' in one_property:
                    n += 1
                self.properties_catalog[key] = one_property

        # last_n = 0
        # print('Populated {} out of {} records with unit quantity information.'.format(n, all_n))
        # while last_n < n != all_n:
        #     last_n = n
        #     n = self.__scan_parents_for_unit_quantity()
        #     print('Populated {} out of {} records with unit quantity information.'.format(n, all_n))

    @staticmethod
    def __create_unique_id( one_property: dict):
        name = one_property.get('PWLS 3 property')
        if name is not None:
            one_property['UniqueID'] = urllib.parse.quote(name)

    # def __scan_parents_for_unit_quantity(self):
    #     n = 0
    #     for one_property in self.properties_catalog.values():
    #         if isinstance(one_property, dict) and 'UnitQuantity' not in one_property:
    #             parent = self.__search_record_by_parent(one_property)
    #             if parent:
    #                 one_property['UnitQuantity'] = parent.get('UnitQuantity')
    #         if 'UnitQuantity' in one_property:
    #             n += 1
    #     return n

    # @staticmethod
    # def __no_unit_exceptions() -> list:
    #     return ['address']

    # def __search_record_by_parent(self, one_property: dict):
    #     parent = one_property.get(self.PARENT)
    #     name = one_property.get(self.PROPERTY_NAME)
    #     if parent == 'property' and name in self.__no_unit_exceptions():  # unreliable root
    #         qty = self.uom.look_up.get('non-dimensional')
    #         self.__fill_qty(one_property, qty)
    #         return None
    #     elif parent == 'property':
    #         qty = self.uom.look_up.get('dimensionless')
    #         self.__fill_qty(one_property, qty)
    #         return None
    #
    #     for item in self.properties_catalog.values():
    #         if isinstance(item, dict) and item.get(self.PARENT) == parent:
    #             return item
    #     return None

    def __augment_unit_quantity(self, one_property):
        qty = self.__unit_quantity_by_name(one_property.get(self.PRIMARY_QTY_CLASS))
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
                    if name == self.UNITLESS:
                        return self.unitless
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
        fixed = {
            'Authority': 'Energistics PWLS-3',
            'Revision': EnergisticsPropertyConverter.DATE
        }
        root = Utility.get_authoring_root()
        target = os.path.join(root, 'Authoring', 'PropertyType.1.0.0.xlsx')
        if os.path.exists(target):
            wb = openpyxl.load_workbook(filename=target, data_only=True)
            ws = wb['PropertyType']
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
        unique_names = list()
        row = 2
        for code, item in catalog.items():
            one_value_at_least = False
            name = item.get('PWLS 3 property')
            if name is not None and name not in unique_names:
                unique_names.append(item['PWLS 3 property'])
            elif name is not None:
                print('Error: duplicate name {} {}'.format(item['Hierarchy Sort Order'], item['PWLS 3 property']))
                item['UnitQuantity'] = None
            uq = item.get('UnitQuantity')
            if uq is not None:  # only let values with UnitQuantity relationship pass
                for k, v in item.items():
                    key = translate.get(k, '')
                    column = look_up.get(key)
                    final_value = ReferenceDataWorkBook.__handle_relationships(key, v, item, catalog)
                    if column is not None:
                        one_value_at_least = True
                        ws.cell(row, column, final_value)
            if one_value_at_least:
                for k, v in fixed.items():
                    column = look_up.get(k)
                    if column is not None:
                        ws.cell(row, column, v)
                row += 1

    @staticmethod
    def __handle_relationships(column_name: str, raw_value: str, item: dict, catalog: dict) -> str:
        if column_name == 'ParentPropertyTypeID':
            parent = catalog.get(raw_value, dict())
            identity = parent.get('UniqueID', 'Error')
            value = '{}:reference-data--PropertyType:{}:'.format(EnergisticsPropertyConverter.SRN_NAMESPACE_PREFIX,
                                                                 identity)
        elif column_name == 'UnitQuantityID':
            if raw_value is None:
                value = 'non-dimensional'
            else:
                value = urllib.parse.quote(raw_value, safe=':')
            value = '{}:reference-data--UnitQuantity:{}:'.format(EnergisticsPropertyConverter.SRN_NAMESPACE_PREFIX,
                                                                 value)
        elif column_name == 'ID':
            value = item.get('UniqueID')
        else:
            value = raw_value
        return value

    @staticmethod
    def __get_workbook_look_up(ws: Worksheet) -> dict:
        look_up = dict()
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
        self.unit_quantities = dict()
        for uq in manifest.get('ReferenceData'):
            uq_id = uq.get('id')
            uq_code = uq.get('data', dict()).get('Code')
            if uq_id and uq_code:
                self.unit_quantities[uq_code] = uq_id
                if '(' in uq_code:
                    c = uq_code.replace('(', '').replace(')', '')
                    self.unit_quantities[c] = uq_id


class UnitOfMeasure(object):
    UOM = 'EnergisticsUoM.json'

    def __init__(self):
        self.energistics_uom = Utility.load_json(self.UOM)
        self.look_up = dict()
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
        root = os.path.dirname(os.path.dirname(os.path.dirname(file_path)))
        return root


class Catalog(object):
    def __init__(self, work_sheet: Worksheet, key: str):
        self.ws = work_sheet
        self.catalog_item_records = list()
        self.catalog_items = dict()
        self.freeze_row = coordinate_from_string(self.ws.freeze_panes)[1]
        self.past_header = False
        self.look_up = dict()
        for i, row in enumerate(self.ws):
            record = dict()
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
        elif self.past_header and cell.value is not None:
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
        self.main_families = dict()
        self.families = dict()
        raw_catalog = Utility.load_json(self.F_TO_MF)
        log_infos = raw_catalog.get('LogFiles', dict()).get('loginfo')
        if log_infos:
            for item in log_infos:
                self.__process_one_family(item)
        self.__make_main_family_workbook()
        self.__make_family_workbook()
        print('Done')

    def __make_main_family_workbook(self):
        translate = {'Name': 'Name',
                     'Description': 'Description',
                     'Code': 'Code',
                     'Source': 'Publication',
                     'AliasName_1': 'AliasName_1',
                     'AliasNameTypeID_1': 'AliasNameTypeID_1',
                     'DefinitionOrganisationID_1': 'DefinitionOrganisationID_1'
                     }
        fixed = {
            'Authority': 'OSDU, Schlumberger',
            'Revision': '2021-03-05T12:00:00Z'
        }
        root = Utility.get_authoring_root()
        target = os.path.join(root, 'Authoring', 'LogCurveMainFamily.1.0.0.xlsx')
        if os.path.exists(target):
            wb = openpyxl.load_workbook(filename=target, data_only=True)
            ws = wb['LogCurveMainFamily']
            ReferenceDataWorkBook.populate_worksheet(ws, translate, fixed, self.main_families)
            try:
                wb.save(target)
            except PermissionError:
                print(EnergisticsPropertyConverter.WARN.format(target))

    def __make_family_workbook(self):
        translate = {'Name': 'Name',
                     'Description': 'Description',
                     'Code': 'Code',
                     'Source': 'Publication',
                     'AliasName_1': 'AliasName_1',
                     'AliasNameTypeID_1': 'AliasNameTypeID_1',
                     'DefinitionOrganisationID_1': 'DefinitionOrganisationID_1'
                     }
        fixed = {
            'Authority': 'OSDU, Schlumberger',
            'Revision': '2021-03-05T12:00:00Z'
        }
        root = Utility.get_authoring_root()
        target = os.path.join(root, 'Authoring', 'LogCurveFamily.1.0.0.xlsx')
        if os.path.exists(target):
            wb = openpyxl.load_workbook(filename=target, data_only=True)
            ws = wb['LogCurveFamily']
            ReferenceDataWorkBook.populate_worksheet(ws, translate, fixed, self.families)
            try:
                wb.save(target)
            except PermissionError:
                print(EnergisticsPropertyConverter.WARN.format(target))

    def __process_one_family(self, main_family_to_family: dict):
        fmt = '{} PropertyType: {} UnitQuantity: {}; Dimension: {}; PropertyTypeID: {}'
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
            fam = dict()
            fam['Name'] = family
            fam['Description'] = fmt.format(des, pty, qty, dim, p_guid)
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
            if pn == property_name or pn == lc_prp or pn == lc_pwu:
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


if __name__ == '__main__':
    pc = EnergisticsPropertyConverter()
    # MainFamiliesAndFamilies(pc)
    # LogCurvesConverter()
