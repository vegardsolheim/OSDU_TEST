import os
import json
import urllib
import openpyxl
from openpyxl.styles import NamedStyle, Font, Border, Side
import warnings
from typing import Tuple


class Utility(object):
    def __init__(self):
        pass

    @staticmethod
    def load_manifest(file_name: str) -> dict:
        cwd = os.path.dirname(os.path.abspath(__file__))
        root = os.path.dirname(os.path.dirname(os.path.dirname(cwd)))
        path = os.path.join(root, 'Manifests', 'reference-data', 'OPEN', file_name)
        with open(path, "r", encoding='utf-8') as text_file:
            manifest = json.load(text_file)
        result = {}
        for record in manifest.get('ReferenceData', []):
            data_block = record.get('data', {})
            if rid := data_block.get('Code'):
                result[rid] = data_block
        return result


class UnitQuantity(object):
    __HEADERS = ['Name', 'AliasName_1', 'AliasNameTypeID_1', 'DefinitionOrganisationID_1', 'EffectiveDateTime_1',
                 'TerminationDateTime_1', 'ID', 'InactiveIndicator', 'Description', 'Code', 'Authority', 'Publication',
                 'Revision', 'BaseForConversion', 'MemberUnits[]', 'ParentUnitQuantity', 'PersistableReference',
                 'UnitDimension', 'Action', 'Comment', '(COMPANY: insert comment)', 'State']

    def __init__(self, items: list):
        self.__uq = {self.__HEADERS[i]: value for i, value in enumerate(items)}

    def as_dict(self) -> dict:
        return self.__uq

    def __str__(self):
        parts = [self.__uq.get(key, '') for key in self.__HEADERS]
        return '|'.join(parts)

    @staticmethod
    def headers():
        return '|'.join(UnitQuantity.__HEADERS)


class Currencies(object):
    def __init__(self):
        self.__currencies = Utility.load_manifest('Currency.1.0.0.json')
        self.__codes = ['ARS', 'AUD', 'BRL', 'CAD', 'DKK', 'EUR', 'GBP', 'NOK', 'RUB', 'USD']
        self.__names = [self.__currencies.get(code, {}).get('Name', 'Error') for code in self.__codes]

    @property
    def currency_codes(self) -> list[str]:
        return self.__codes

    @property
    def currency_names(self) -> list[str]:
        return self.__names

    def name_for_code(self, code: str) -> str:
        idx = self.__codes.index(code)
        return self.__names[idx]

    def symbol_for_code(self, code: str) -> str:
        return self.__currencies.get(code, {}).get('CurrencySymbolText', 'Symbol Error')


class UnitQuantityGenerator(object):
    def __init__(self):
        currency_list = Currencies()
        currencies = ['', *currency_list.currency_codes]
        c_names = ['', *currency_list.currency_names]
        base_quantities = ['cost', 'alternate cost', 'large cost', 'cost per volume', 'cost per standard volume',
                           '(cost per volume) per time', 'cost per energy', 'cost per time', 'cost per length',
                           'cost per power', 'cost per mass']
        dimensions = ['cost', 'cost', 'cost', 'cost/L3', 'cost/L3', 'cost/L3T', 'costT2/L2M', 'cost/T', 'cost/L',
                      'costT3/L2M', 'cost/M']
        parent_quantities = ['cost', 'cost', 'cost', 'cost/L3', 'cost/L3.cost per volume', 'cost/L3T', 'costT2/L2M',
                             'cost/T', 'cost/L', 'costT3/L2M', 'cost/M']
        base_units = ['{cur}', '{cur}', '{cur}', '{cur}/m3', '{cur}/Sm3', '{cur}/(m3.s)', '{cur}/J', '{cur}/s',
                      '{cur}/m', '{cur}/W', '{cur}/s', '{cur}/kg']
        aliases = ['Cost', 'Alternate Cost', 'Large Cost', 'Volumetric Cost', 'Cost per Standard Volume',
                   'Volumetric Cost per Time', 'Energy Cost', 'Cost per Time', 'Cost per Length', 'Power Cost',
                   'Cost per Mass']
        uqs = []
        for currency in currencies:
            cib = '{' + currency + '}'
            for i, bq in enumerate(base_quantities):
                name = bq.replace('cost', f'cost in {currency}') if currency else bq
                bq = f'{currency} {bq}' if currency else bq
                d = dimensions[i].replace("cost", cib) if currency else dimensions[i]
                pq = parent_quantities[i]  # .replace('cost', cib) if currency else parent_quantities[i]
                bu = base_units[i].replace('cur', currency) if currency else 'none'
                ac = bq if bq == pq else f'{pq}.{bq}'
                pro = {'ancestry': ac, 'type': 'UM'}
                pr = json.dumps(pro, separators=(',', ':'))
                alias = aliases[i].replace('Cost', f'Cost in {currency}') if currency else aliases[i]
                description = alias.replace(currency, f'{c_names[i]} ({currency})') if currency else alias
                parts = [name, alias, 'DisplayName', 'OSDU', '', '', bq, '', description, bq, '', '', '', bu, bu, pq,
                         pr, d]
                uqs.append(UnitQuantity(parts))
        print(UnitQuantity.headers())
        for uq in uqs:
            print(uq)


class CostUnitSpreadsheet(object):
    COST_UNITS = 'UnitsOfMeasure.CostUnits'
    COST_QTY_S = 'UnitQuantity.CostUnits'
    ENERGISTICS = 'InverseEnergistics'
    NAMESPACE = '{{NAMESPACE}}'
    STRING = 'string'
    STRING_ARRAY = '[string]'
    U_COLUMNS = ['Name', 'AliasName_1', 'AliasNameTypeID_1', 'DefinitionOrganisationID_1', 'EffectiveDateTime_1',
                 'TerminationDateTime_1', 'ID', 'InactiveIndicator', 'Description', 'Code', 'Authority', 'Publication',
                 'Revision', 'CoefficientA', 'CoefficientB', 'CoefficientC', 'CoefficientD', 'IsBaseUnit',
                 'PersistableReference', 'UnitDimensionCode', 'UnitDimensionName', 'UnitQuantityID', 'Action',
                 'Comment', '(COMPANY: insert comment)', 'State']
    U_V_TYPES = [STRING, STRING_ARRAY, STRING_ARRAY, STRING_ARRAY, STRING_ARRAY,
                 STRING_ARRAY, STRING, 'boolean', STRING, STRING, STRING, STRING,
                 STRING, 'number', 'number', 'number', 'number', 'boolean',
                 STRING, STRING, STRING, STRING, STRING,
                 STRING, STRING, STRING]
    Q_COLUMNS = ['Name', 'AliasName_1', 'AliasNameTypeID_1', 'DefinitionOrganisationID_1', 'EffectiveDateTime_1',
                 'TerminationDateTime_1', 'ID', 'InactiveIndicator', 'Description', 'Code', 'Authority',
                 'Publication', 'Revision', 'BaseForConversion', 'MemberUnits[]', 'ParentUnitQuantity',
                 'PersistableReference', 'UnitDimension']
    Q_V_TYPES = [STRING, STRING_ARRAY, STRING_ARRAY, STRING_ARRAY, STRING_ARRAY,
                 STRING_ARRAY, STRING, 'boolean', STRING, STRING, STRING,
                 STRING, STRING, STRING, STRING_ARRAY, STRING,
                 STRING, STRING]

    def __init__(self):
        self.__dims = {}
        self.__currencies = Currencies()
        self.__uom = Utility.load_manifest('UnitOfMeasure.1.0.0.json')
        file_path = 'CostUnitsOfMeasure.xlsx'
        warnings.filterwarnings('ignore', category=UserWarning, module='openpyxl')
        wb = openpyxl.load_workbook(filename=file_path, data_only=True)
        self.__unit_quantities = self.__load_unit_quantities(wb['UnitQuantity'])
        self.__unit_template = self.__load_unit_template(wb['CostUnitsTemplate'])
        wb, ws = self.__create_workbook()
        self.__populate_cost_units(ws)
        o_path = f'{self.COST_UNITS}.xlsx'
        self.__save_wb(o_path, wb)
        pass

    def __save_wb(self, o_path: str, wb: openpyxl.workbook.workbook.Workbook):
        if wb is not None:
            try:
                wb.save(o_path)
            except PermissionError:
                print(f'Error: no permission to write {o_path} - file opened in Excel?')

    def __create_workbook(self) -> Tuple[openpyxl.workbook.workbook.Workbook, openpyxl.workbook.workbook.Worksheet]:
        wb = openpyxl.Workbook()
        self.__header = self.__header_style(wb)
        active = wb.sheetnames[0]
        ws = wb.create_sheet(self.COST_UNITS, 0)
        wb.remove(wb[active])
        return wb, ws

    @staticmethod
    def __header_style(wb: openpyxl.workbook.workbook.Workbook) -> NamedStyle:
        header = NamedStyle(name="header_set")
        header.font = Font(bold=True)
        bd = Side(style='thin', color="000000")
        header.border = Border(left=bd, top=bd, right=bd, bottom=bd)
        wb.add_named_style(header)
        return header

    def __load_unit_quantities(self, ws: openpyxl.workbook.workbook.Worksheet) -> dict:
        lut = dict(enumerate(self.Q_COLUMNS, start=1))
        quantities = {}
        for i, row in enumerate(ws):
            if i > 0:
                item = {lut[cell.column]: cell.value for cell in row if cell.value and cell.column < len(lut)}
                if item and item.get('Code'):
                    quantities[item['Code']] = item
        return quantities

    def __load_unit_template(self, ws: openpyxl.workbook.workbook.Worksheet) -> dict:
        lut = {1: 'Symbol', 2: self.ENERGISTICS, 3: 'A', 4: 'B', 5: 'C', 6: 'D', 7: 'UnitQuantity'}
        units = {}
        for i, row in enumerate(ws):
            if i > 0:
                item = {}
                for cell in row:
                    if key := lut.get(cell.column):
                        item[key] = cell.value
                unit = {'Code': item['Symbol'],
                        'AliasName_1': item['Symbol'],
                        'AliasNameTypeID_1': 'DisplayName',
                        'DefinitionOrganisationID_1': 'OSDU'}
                if item[self.ENERGISTICS] in self.__uom:
                    uom = self.__uom[item[self.ENERGISTICS]]
                    if uom['CoefficientB'] != float(item['C']):
                        print(f'Error {item[self.ENERGISTICS]}:\n B: {uom["CoefficientB"]} != \n C: {item["C"]}')
                    unit['Name'] = '{cur}' + f' per {uom["Name"]}'
                    unit['CoefficientA'] = 0.0
                    unit['CoefficientB'] = 1.0
                    unit['CoefficientC'] = uom['CoefficientB']
                elif item[self.ENERGISTICS] and '.' in item[self.ENERGISTICS]:
                    factor = 1.0
                    name = '{cur}'
                    for sym in item[self.ENERGISTICS].split('.'):
                        if sym == 'mo':
                            uom = self.__uom['a']
                            factor = factor * uom['CoefficientB'] / 12
                            name += ' per month'
                        else:
                            uom = self.__uom[sym]
                            factor = factor * uom['CoefficientB']
                            name += f' per {uom["Name"]}'
                    unit['Name'] = name
                    if factor != item['C']:
                        print(f'Error {item[self.ENERGISTICS]}:\n B: {factor} != \n C: {item["C"]}')
                    unit['CoefficientA'] = 0.0
                    unit['CoefficientB'] = 1.0
                    unit['CoefficientC'] = factor
                else:
                    unit['Code'] = item['Symbol']
                    unit['Name'] = item['Symbol'].replace('1000', 'thousand').replace('1E6', 'million')
                    unit['CoefficientA'] = 0.0
                    unit['CoefficientB'] = item['B']
                    unit['CoefficientC'] = item['C']
                unit['CoefficientD'] = 0.0
                if '[@' in unit['Code']:
                    condition = '[@' + unit['Code'].split('[@')[-1]
                    unit['Name'] = f'{unit["Name"]} at standard condition {condition}'
                unit['IsBaseUnit'] = unit['CoefficientB'] == 1 and unit['CoefficientC'] == 1
                rid, dim_name, dim_code, uq_pr = self.__get_unit_quantity_rid_dim_name_dim_code(item['UnitQuantity'])
                unit['UnitQuantityID'] = rid
                unit['UnitDimensionCode'] = dim_code
                unit['UnitDimensionName'] = dim_name
                unit['PersistableReference'] = uq_pr
                unit['Description'] = unit['Name']  # later replace the name of the currency instead of currency code
                units[item['Symbol']] = unit
        return units

    def __get_unit_quantity_rid_dim_name_dim_code(self, in_code: str) -> Tuple[str, str, str, str]:
        code = in_code.replace('{cur}', 'USD')
        rid = f'Error: undefined UnitQuantity "{in_code}"'
        dim_name = 'Error'
        dim_code = 'Error'
        uq_pr = '{"Error": "Error"}'
        if code in self.__unit_quantities:
            rid = f'{self.NAMESPACE}:reference-data--UnitQuantity:{urllib.parse.quote(code)}:'
            rid = rid.replace('USD', 'cur')
            uq_pr = self.__unit_quantities[code]['PersistableReference']
            essence = json.loads(uq_pr)
            uq_pr = uq_pr.replace('USD', '{cur}')
            dim_code = essence['ancestry'].split('.')[0]
            dim_name = essence['ancestry'].split('.')[-1].replace('USD', '{cur}')
        return rid, dim_name, dim_code, uq_pr

    def __populate_cost_units(self, ws: openpyxl.workbook.workbook.Worksheet):
        lut = {col: i for i, col in enumerate(self.U_COLUMNS, start=1)}
        for i, hdr in enumerate(self.U_COLUMNS):
            v_type = self.U_V_TYPES[i]
            ws.cell(1, i + 1, v_type).style = self.__header
            ws.cell(2, i + 1, hdr).style = self.__header
        row = 3
        currencies = Currencies()
        for c_code in currencies.currency_codes:
            c_name = currencies.name_for_code(c_code)
            units = self.__make_cost_units_for_currency(c_code, c_name)
            for unit in units.values():
                for column_name, value in unit.items():
                    if col := lut.get(column_name):
                        cell = ws.cell(row, col, value)
                        self.__dims[cell.column_letter] = max((self.__dims.get(cell.column_letter, 0),
                                                               len(str(cell.value)) + 1))
                row = row + 1
        for col, value in self.__dims.items():
            ws.column_dimensions[col].width = value + 1
        ws.freeze_panes = 'B3'

    def __make_cost_units_for_currency(self, code: str, name: str) -> dict:
        result = {}
        c_sym = self.__currencies.symbol_for_code(code)
        for u_key, unit in self.__unit_template.items():
            u_key = u_key.replace('{cur}', code)
            one_unit = {}
            for key, value in unit.items():
                if isinstance(value, str):
                    to_replace = 'cur' if key == 'UnitQuantityID' else '{cur}'
                    if key == 'Description':
                        v = name
                    elif key == 'AliasName_1':
                        v = c_sym
                    else:
                        v = code
                    one_unit[key] = value.replace(to_replace, v)
                else:
                    one_unit[key] = value
            result[u_key] = one_unit
        return result


if __name__ == '__main__':
    # UnitQuantityGenerator()
    CostUnitSpreadsheet()
