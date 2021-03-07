import os
import openpyxl
import json
from openpyxl.worksheet.worksheet import Worksheet
from openpyxl.utils.cell import coordinate_from_string
import urllib


class EnergisticsPropertyConverter(object):
    PROPERTIES_XLSX = 'PWLS v3.0 Properties.xlsx'
    PROPERTY_KEY = 'Property GUID'
    PROPERTY_NAME = 'PWLS 3 property'
    PARENT = 'Parent PWLS 3 Property'
    PRIMARY_QTY_CLASS = 'Primary QuantityClass'
    SRN_NAMESPACE_PREFIX = '{{NAMESPACE}}'

    def __init__(self):
        self.unit_quantity_look_up = UnitQuantity().unit_quantities
        self.ws_property = self.read_properties()
        self.title = self.ws_property.cell(row=1, column=1).value
        self.date = '2021-02-25T12:00:00Z'
        self.uom = UnitOfMeasure()
        self.properties = Catalog(self.ws_property, self.PROPERTY_KEY)
        properties_catalog = dict()
        self.__augment_properties_catalog(properties_catalog)
        self.__add_aliases(properties_catalog)
        self.__save_to_workbook(properties_catalog)

    def read_properties(self) -> Worksheet:
        path = os.path.join(os.path.dirname(__file__), self.PROPERTIES_XLSX)
        wb = openpyxl.load_workbook(filename=path, data_only=True)
        return wb['Properties']

    @staticmethod
    def __add_aliases(properties_catalog):
        for key, prp in properties_catalog.items():
            nam = prp.get('Name')
            ana = list()
            ata = list()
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

    def __augment_properties_catalog(self, properties_catalog):
        n = 0
        all_n = len(self.properties.catalog_items)
        for key, catalog_item in self.properties.catalog_items.items():
            if key is not None:
                one_property = properties_catalog.get(key, dict())
                self.__set_initial_record(one_property, catalog_item)
                self.__augment_unit_quantity(one_property)
                if 'UnitQuantity' in one_property:
                    n += 1
                properties_catalog[key] = one_property
        last_n = 0
        print('Populated {} out of {} records with unit quantity information.'.format(n, all_n))
        while last_n < n != all_n:
            last_n = n
            n = self.__scan_parents_for_unit_quantity(properties_catalog)
            print('Populated {} out of {} records with unit quantity information.'.format(n, all_n))

    def __scan_parents_for_unit_quantity(self, properties_catalog):
        n = 0
        for one_property in properties_catalog.values():
            if isinstance(one_property, dict) and 'UnitQuantity' not in one_property:
                parent = self.__search_record_by_parent(properties_catalog, one_property)
                if parent:
                    one_property['UnitQuantity'] = parent.get('UnitQuantity')
            if 'UnitQuantity' in one_property:
                n += 1
        return n

    @staticmethod
    def __no_unit_exceptions() -> list:
        return ['address']

    def __search_record_by_parent(self, properties_catalog: dict, one_property: dict):
        parent = one_property.get(self.PARENT)
        name = one_property.get(self.PROPERTY_NAME)
        if parent == 'property' and name in self.__no_unit_exceptions():  # unreliable root
            qty = self.uom.look_up.get('non-dimensional')
            self.__fill_qty(one_property, qty)
            return None
        elif parent == 'property':
            qty = self.uom.look_up.get('dimensionless')
            self.__fill_qty(one_property, qty)
            return None

        for item in properties_catalog.values():
            if isinstance(item, dict) and item.get(self.PARENT) == parent:
                return item
        return None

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
                    print('{} not found.'.format(name))
        return result

    @staticmethod
    def __set_initial_record(one_property, catalog_item):
        if len(one_property) == 0:
            for k, v in catalog_item[0].record.items():
                one_property[k] = v

    def __save_to_workbook(self, properties_catalog: dict):
        file_path = os.path.abspath(__file__)
        root = os.path.dirname(os.path.dirname(os.path.dirname(file_path)))
        target = os.path.join(root, 'Authoring', 'PropertyType.1.0.0.xlsx')
        if os.path.exists(target):
            wb = openpyxl.load_workbook(filename=target, data_only=True)
            ws = wb['PropertyType']
            self.__populate_worksheet(ws, properties_catalog)
            try:
                wb.save(target)
            except PermissionError:
                print('Error: no permission to write {} - file opened in Excel?'.format(target))

    def __populate_worksheet(self, ws: Worksheet, catalog: dict):
        #  ['Name', 'AliasName_1', 'AliasNameTypeID_1', 'DefinitionOrganisationID_1', 'EffectiveDateTime_1',
        #   'TerminationDateTime_1', 'ID', 'InactiveIndicator', 'Description', 'Code', 'Authority', 'Publication',
        #   'Revision', ParentName	ParentPropertyTypeID	UnitQuantityID 'Action', 'Comment',
        #   '(COMPANY: insert comment)', 'State']
        translate = {'PWLS 3 property': 'Name',
                     self.PARENT: 'ParentName',
                     'Source': 'Publication',
                     'AliasName_1': 'AliasName_1',
                     'AliasNameTypeID_1': 'AliasNameTypeID_1',
                     'DefinitionOrganisationID_1': 'DefinitionOrganisationID_1',
                     'Property GUID': 'ID',
                     'Parent Property GUID': 'ParentPropertyTypeID',
                     'Description': 'Description',
                     'UnitQuantity': 'UnitQuantityID'
                     }
        fixed = {
            'Authority': 'Energistics PWLS-3',
            'Revision': self.date
        }
        look_up = self.__get_workbook_look_up(ws)
        row = 2
        for code, item in catalog.items():
            for k, v in item.items():
                key = translate.get(k, '')
                column = look_up.get(key)
                final_value = self.__handle_relationships(key, v)
                if column is not None:
                    ws.cell(row, column, final_value)
            for k, v in fixed.items():
                column = look_up.get(k)
                if column is not None:
                    ws.cell(row, column, v)
            row += 1

    def __handle_relationships(self, column_name: str, raw_value: str) -> str:

        if column_name == 'ParentPropertyTypeID':
            value = '{}:reference-data--PropertyType:{}:'.format(self.SRN_NAMESPACE_PREFIX, raw_value)
        elif column_name == 'UnitQuantityID':
            if raw_value is None:
                value = 'non-dimensional'
            else:
                value = urllib.parse.quote(raw_value)
            value = '{}:reference-data--UnitQuantity:{}:'.format(self.SRN_NAMESPACE_PREFIX, value)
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
        manifest = UnitOfMeasure.load_json(path)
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
        self.energistics_uom = self.load_json(self.UOM)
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


class Catalog(object):
    def __init__(self, work_sheet: Worksheet, key: str):
        self.ws = work_sheet
        self.catalog_item_records = list()
        self.catalog_items = dict()
        freeze_row = coordinate_from_string(self.ws.freeze_panes)[1]
        past_header = False
        look_up = dict()
        for i, row in enumerate(self.ws):
            record = dict()
            for cell in row:
                if cell.value is not None:
                    value = cell.value
                    past_header = past_header or cell.row >= freeze_row
                    if not past_header:
                        look_up[value] = cell.column
                        look_up[cell.column] = value
                    else:
                        record[look_up[cell.column]] = cell.value
                elif past_header and cell.value is not None:
                    record[look_up[cell.column]] = cell.value
            if past_header:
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
        return self.record.get(self.__key, 'None')


if __name__ == '__main__':
    EnergisticsPropertyConverter()
