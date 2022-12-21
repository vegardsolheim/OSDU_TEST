import os
import json
import urllib
import openpyxl
from openpyxl.cell.cell import Cell
from openpyxl.workbook.workbook import Workbook
from openpyxl.worksheet.worksheet import Worksheet
from openpyxl.styles import NamedStyle, Font, Border, Side
import warnings
from typing import Tuple, Union


class Utility(object):
    def __init__(self):
        # entirely static helper class
        pass

    @staticmethod
    def save_json(json_doc: Union[dict, list], path: str, sort_keys=False):
        with open(path, "w") as text_file:
            json.dump(json_doc, text_file, sort_keys=sort_keys, indent=2)

    @staticmethod
    def load_json(path: str) -> Union[dict, list]:
        with open(path, "r", encoding='utf8') as text_file:
            return json.load(text_file)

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

    @staticmethod
    def equal(x, y):
        if x is not None and y is not None:
            try:
                x = float(x)
                y = float(y)
                return Utility.__almost_equal(x, y, 1e-15)
            except ValueError:  # ok, it is not a number
                return str(x) == str(y)
        return not x and not y

    @staticmethod
    def __almost_equal(x: float, y: float, epsilon: float) -> bool:
        rel_diff = abs(x - y) / (1.0 + 0.5 * (abs(x) + abs(y)))
        return rel_diff == 0 if epsilon == 0 else rel_diff < epsilon


class UnitQuantity(object):
    MEMBER_UNITS = 'MemberUnits[]'
    __HEADERS = ['Name', 'AliasName_1', 'AliasNameTypeID_1', 'DefinitionOrganisationID_1', 'EffectiveDateTime_1',
                 'TerminationDateTime_1', 'ID', 'InactiveIndicator', 'Description', 'Code', 'Authority', 'Publication',
                 'Revision', 'BaseForConversion', MEMBER_UNITS, 'ParentUnitQuantity', 'PersistableReference',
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
        if not code or code == 'CURRENCY':
            return ''
        idx = self.__codes.index(code)
        return self.__names[idx]

    def symbol_for_code(self, code: str) -> str:
        return self.__currencies.get(code, {}).get('CurrencySymbolText', 'Symbol Error')


class SubUnitQuantity(object):
    SPEC = {"alternate cost": {
        "Code": "alternate cost",
        "Name": "alternate cost in {cur}",
        "AliasName_1": "Alternate Cost",
        "AliasNameTypeID_1": "DisplayName",
        "DefinitionOrganisationID_1": "OSDU",
        "UnitDimension": "cost",
        "Ancestry": "cost.alternate cost",
        "ParentUnitQuantity": "cost",
        "BaseForConversion": "{cur}"
    },
        "large cost": {
            "Code": "large cost",
            "Name": "large cost in {cur}",
            "AliasName_1": "Large Cost",
            "AliasNameTypeID_1": "DisplayName",
            "DefinitionOrganisationID_1": "OSDU",
            "UnitDimension": "cost",
            "Ancestry": "cost.large cost",
            "ParentUnitQuantity": "cost",
            "BaseForConversion": "{cur}"
        }
    }

class UnitQuantityGenerator(object):
    CUR = '{cur}'
    CL3 = 'cost/L3'
    SPEC_FILE = 'CostUnitQuantitySpec.json'
    TEMPLATE = 'CostUnitsOfMeasure.xlsx'
    __CUR = 'CURRENCY'

    def __init__(self):
        self.__must_write = False
        spec = Utility.load_json(self.SPEC_FILE)
        currencies = [self.__CUR, *spec['CurrencyCodes']]  # first code: create the base UnitQuantity items

        uqs = []
        currencies_class = Currencies()
        for currency in currencies:
            currency_name = currencies_class.name_for_code(currency)
            for base_q, uq_proto in spec['CostQuantities'].items():
                name = uq_proto['Name'].replace(self.CUR, currency)
                bq = base_q.replace('cost', currency)
                d = uq_proto['UnitDimension']
                pq = uq_proto['Ancestry'].split('.')[-1]
                bu = '0' if currency == self.__CUR else uq_proto['BaseForConversion'].replace(self.CUR, currency)
                ancestry = f'{uq_proto["Ancestry"]}.{bq}'
                pro = {'ancestry': ancestry, 'type': 'UM'}
                pr = json.dumps(pro, separators=(',', ':'))
                alias = uq_proto['AliasName_1'] if currency == self.__CUR else uq_proto['AliasName_1'].replace('Cost',
                                                                                                               f'Cost in {currency}')
                description = alias.replace(currency, f'{currency_name} ({currency})') if currency else alias
                if currency == self.__CUR:  # create the root dimension/quantity
                    pro = {'ancestry': uq_proto['Ancestry'], 'type': 'UM'}
                    pr_b = json.dumps(pro, separators=(',', ':'))
                    parts = [name, alias, 'DisplayName', 'OSDU', '', '', d, '', description, d, '', '', '',
                             bu, bu, pq, pr_b, d]
                else:
                    parts = [name, alias, 'DisplayName', 'OSDU', '', '', bq, '', description, bq, '', '', '',
                             bu, bu, pq, pr, d]
                uqs.append(UnitQuantity(parts))
        self.__save_if_needed(UnitQuantity.headers().split('|'), uqs)

    def __save_if_needed(self, headers: list[str], uqs: list[UnitQuantity]):
        warnings.filterwarnings('ignore', category=UserWarning, module='openpyxl')
        file_path = self.TEMPLATE
        wb = openpyxl.load_workbook(filename=file_path, data_only=True)
        ws = wb['UnitQuantity']
        lut = {}
        for ws_row in ws:
            for cell in ws_row:
                if cell.value and cell.value in headers:
                    lut[cell.value] = cell.column
            break
        for row, uq in enumerate(uqs, start=2):
            for key, value in uq.as_dict().items():
                if col := lut.get(key):
                    self.__set_cell_value(ws, row, col, value)
        if self.__must_write:
            try:
                wb.save(file_path)
                print(f'Updated {file_path}')
            except PermissionError:
                print(f'Error: no permission to write {file_path} - file opened in Excel?')

    def __set_cell_value(self, ws: Worksheet, row: int, col: int, value) -> Cell:
        cell = ws.cell(row, col)
        old_value = cell.value
        if not Utility.equal(old_value, value):
            cell = ws.cell(row, col, value)
            if not self.__must_write:
                print(f'First difference in row={row}, column={col}; old={str(old_value)}, new={str(value)}')
            self.__must_write = True
        return cell


class CostUnitSpreadsheet(object):
    COST_UNITS = 'UnitOfMeasure.1.0.0.CostUnits'
    COST_QTY_S = 'UnitQuantity.1.0.0.CostUnits'
    ENERGISTICS = 'InverseEnergistics'
    NAMESPACE = '{{NAMESPACE}}'
    STRING = 'string'
    STRING_ARRAY = '[string]'
    CUR = '{cur}'
    REVIEW_PRP = ['Action', 'Comment', '(COMPANY: insert comment)', 'State']
    REVIEW_TYP = [STRING, STRING, STRING, STRING]
    U_COLUMNS = ['Name', 'AliasName_1', 'AliasNameTypeID_1', 'DefinitionOrganisationID_1', 'EffectiveDateTime_1',
                 'TerminationDateTime_1', 'ID', 'InactiveIndicator', 'Description', 'Code', 'Authority', 'Publication',
                 'Revision', 'CoefficientA', 'CoefficientB', 'CoefficientC', 'CoefficientD', 'IsBaseUnit',
                 'PersistableReference', 'UnitDimensionCode', 'UnitDimensionName', 'UnitQuantityID', *REVIEW_PRP]
    U_V_TYPES = [STRING, STRING_ARRAY, STRING_ARRAY, STRING_ARRAY, STRING_ARRAY,
                 STRING_ARRAY, STRING, 'boolean', STRING, STRING, STRING, STRING,
                 STRING, 'number', 'number', 'number', 'number', 'boolean',
                 STRING, STRING, STRING, STRING, *REVIEW_TYP]
    Q_COLUMNS = ['Name', 'AliasName_1', 'AliasNameTypeID_1', 'DefinitionOrganisationID_1', 'EffectiveDateTime_1',
                 'TerminationDateTime_1', 'ID', 'InactiveIndicator', 'Description', 'Code', 'Authority',
                 'Publication', 'Revision', 'BaseForConversion', UnitQuantity.MEMBER_UNITS, 'ParentUnitQuantity',
                 'PersistableReference', 'UnitDimension', *REVIEW_PRP]
    Q_V_TYPES = [STRING, STRING_ARRAY, STRING_ARRAY, STRING_ARRAY, STRING_ARRAY,
                 STRING_ARRAY, STRING, 'boolean', STRING, STRING, STRING,
                 STRING, STRING, STRING, STRING_ARRAY, STRING,
                 STRING, STRING, *REVIEW_TYP]
    AUTHORITY = 'OSDU'
    PUBLICATION = 'OSDU Data Definitions, Reference Data Work Stream'
    REVISION = 'M16 v0.19'
    CWD = os.path.dirname(os.path.abspath(__file__))
    ROOT = os.path.dirname(os.path.dirname(os.path.dirname(CWD)))
    PUBLISHED = os.path.join(ROOT, 'Published')

    def __init__(self):
        self.__must_write = False
        self.__dims = {}
        self.__currencies = Currencies()
        self.__uom = Utility.load_manifest('UnitOfMeasure.1.0.0.json')
        file_path = 'CostUnitsOfMeasure.xlsx'
        warnings.filterwarnings('ignore', category=UserWarning, module='openpyxl')
        wb = openpyxl.load_workbook(filename=file_path, data_only=True)
        self.__unit_quantities = self.__load_unit_quantities(wb['UnitQuantity'])
        self.__unit_template = self.__load_unit_template(wb['CostUnitsTemplate'])
        wb, ws = self.__create_workbook(self.COST_UNITS)
        members = self.__populate_cost_units(ws)
        o_path = os.path.join(self.PUBLISHED, f'{self.COST_UNITS}.xlsx')
        self.__save_wb(o_path, wb)
        wb, ws = self.__create_workbook(self.COST_QTY_S)
        self.__populate_cost_quantities(ws, members)
        o_path = os.path.join(self.PUBLISHED, f'{self.COST_QTY_S}.xlsx')
        self.__save_wb(o_path, wb)

    def __set_cell_value(self, ws: Worksheet, row: int, col: int, value) -> Cell:
        cell = ws.cell(row, col)
        old_value = cell.value
        if not Utility.equal(old_value, value):
            cell = ws.cell(row, col, value)
            if not self.__must_write:
                print(f'First difference in row={row}, column={col}; old={str(old_value)}, new={str(value)}')
            self.__must_write = True
        return cell

    def __save_wb(self, o_path: str, wb: Workbook):
        if wb is not None and self.__must_write:
            try:
                wb.save(o_path)
                print(f'Updated {o_path}. Please re-run the ManifestGenerator')
            except PermissionError:
                print(f'Error: no permission to write {o_path} - file opened in Excel?')

    def __create_workbook(self, name: str) -> Tuple[Workbook, Worksheet]:
        file_path = os.path.join(self.PUBLISHED, f'{name}.xlsx')
        self.__must_write = not os.path.exists(file_path)
        if self.__must_write:
            wb = openpyxl.Workbook()
            active = wb.sheetnames[0]
            ws = wb.create_sheet(name, 0)
            wb.remove(wb[active])
        else:
            wb = openpyxl.load_workbook(filename=file_path, data_only=True)
            ws = wb[name]
        self.__header = self.__header_style(wb)
        return wb, ws

    def __header_style(self, wb: Workbook) -> str:
        name = 'header_set'
        header = NamedStyle(name=name)
        header.font = Font(bold=True)
        bd = Side(style='thin', color="000000")
        header.border = Border(left=bd, top=bd, right=bd, bottom=bd)
        if self.__must_write:
            wb.add_named_style(header)
        return name

    def __load_unit_quantities(self, ws: Worksheet) -> dict:
        lut = dict(enumerate(self.Q_COLUMNS, start=1))
        quantities = {}
        for i, row in enumerate(ws):
            if i > 0:
                item = {lut[cell.column]: cell.value for cell in row if cell.value and cell.column < len(lut)}
                self.__set_authority_etc(item)
                if item and item.get('Code'):
                    quantities[item['Code']] = item
        return quantities

    def __load_unit_template(self, ws: Worksheet) -> dict:
        lut = {1: 'Symbol', 2: self.ENERGISTICS, 3: 'A', 4: 'B', 5: 'C', 6: 'D', 7: 'UnitQuantity', 8: 'DisplayName'}
        units = {}
        for i, row in enumerate(ws):
            if i > 0:
                item = {}
                for cell in row:
                    if key := lut.get(cell.column):
                        item[key] = cell.value
                unit = {'Code': item['Symbol'],
                        'AliasName_1': item['DisplayName'],
                        'AliasNameTypeID_1': 'DisplayName',
                        'DefinitionOrganisationID_1': 'OSDU'}
                if item[self.ENERGISTICS] in self.__uom:
                    uom = self.__uom[item[self.ENERGISTICS]]
                    if not Utility.equal(float(uom['CoefficientB']), float(item['C'])):
                        print(f'Error {item[self.ENERGISTICS]}:\n B: {uom["CoefficientB"]} != \n C: {item["C"]}')
                    unit['Name'] = f'{self.CUR} per {uom["Name"]}'
                    unit['CoefficientA'] = 0.0
                    unit['CoefficientB'] = 1.0
                    unit['CoefficientC'] = uom['CoefficientB']
                elif item[self.ENERGISTICS] and '.' in item[self.ENERGISTICS]:
                    factor = 1.0
                    name = self.CUR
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
                    if not Utility.equal(float(factor), float(item['C'])):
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
                    which_condition = 'normal' if condition.startswith('[@0deg') \
                else 'standard'  # distinguish name like in symbol: S/standard versus N/normal
                    unit['Name'] = f'{unit["Name"]} at {which_condition} condition {condition}'
                unit['IsBaseUnit'] = unit['CoefficientB'] == 1 and unit['CoefficientC'] == 1
                rid, dim_name, dim_code, uq_pr = self.__get_unit_quantity_rid_dim_name_dim_code(item['UnitQuantity'])
                unit['UnitQuantityID'] = rid
                unit['UnitDimensionCode'] = dim_code
                unit['UnitDimensionName'] = dim_name
                unit['PersistableReference'] = self.__unit_of_measure_persistable_reference(unit, uq_pr)
                unit['Description'] = unit['Name']  # later replace the name of the currency instead of currency code
                self.__set_authority_etc(unit)
                units[item['Symbol']] = unit
        return units

    def __get_unit_quantity_rid_dim_name_dim_code(self, in_code: str) -> Tuple[str, str, str, str]:
        code = in_code.replace(self.CUR, 'USD')
        rid = f'Error: undefined UnitQuantity "{in_code}"'
        dim_name = 'Error'
        dim_code = 'Error'
        uq_pr = '{"Error": "Error"}'
        if code in self.__unit_quantities:
            rid = f'{self.NAMESPACE}:reference-data--UnitQuantity:{urllib.parse.quote(code)}:'
            rid = rid.replace('USD', 'cur')
            uq_pr = self.__unit_quantities[code]['PersistableReference']
            essence = json.loads(uq_pr)
            uq_pr = uq_pr.replace('USD', self.CUR)
            dim_code = essence['ancestry'].split('.')[0]
            dim_name = essence['ancestry'].split('.')[-1].replace('USD', self.CUR)
        return rid, dim_name, dim_code, uq_pr

    @staticmethod
    def __unit_of_measure_persistable_reference(unit: dict, unit_quantity_pr: str) -> str:
        uq_essence = json.loads(unit_quantity_pr)
        essence = {'abcd': {'a': unit.get('CoefficientA', 0.0),
                            'b': unit.get('CoefficientB'),
                            'c': unit.get('CoefficientC'),
                            'd': unit.get('CoefficientD', 0.0)},
                   'symbol': unit.get('Code'),
                   'baseMeasurement': uq_essence,
                   'type': 'UAD'}
        return json.dumps(essence, separators=(',', ':'))

    def __populate_cost_units(self, ws: Worksheet) -> dict:
        members = {}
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
                        cell = self.__set_cell_value(ws, row, col, value)
                        self.__dims[cell.column_letter] = max((self.__dims.get(cell.column_letter, 0),
                                                               len(str(cell.value)) + 1))
                        if column_name == 'UnitDimensionName':
                            ul = members.get(value, [])
                            ul.append(unit['Code'])
                            members[value] = ul
                            if value.endswith('cost'):
                                members[value.replace('cost', 'alternate cost')] = ul
                                members[value.replace('cost', 'large cost')] = ul
                row = row + 1
        if self.__must_write:
            for col, value in self.__dims.items():
                ws.column_dimensions[col].width = min(value + 1, 50)
            ws.freeze_panes = 'B3'
        return members

    def __populate_cost_quantities(self, ws: Worksheet, members: dict):
        self.__dims = {}
        lut = {col: i for i, col in enumerate(self.Q_COLUMNS, start=1)}
        for i, hdr in enumerate(self.Q_COLUMNS):
            v_type = self.Q_V_TYPES[i]
            ws.cell(1, i + 1, v_type).style = self.__header
            ws.cell(2, i + 1, hdr).style = self.__header
        row = 3
        for key, properties in self.__unit_quantities.items():
            for column_name, value in properties.items():
                if col := lut.get(column_name):
                    if column_name == UnitQuantity.MEMBER_UNITS:
                        value = '|'.join(sorted(members.get(key, [])))
                    cell = self.__set_cell_value(ws, row, col, value)
                    self.__dims[cell.column_letter] = max((self.__dims.get(cell.column_letter, 0),
                                                           len(str(cell.value)) + 1))
            row = row + 1
        if self.__must_write:
            for col, value in self.__dims.items():
                ws.column_dimensions[col].width = min(value + 1, 50)
            ws.freeze_panes = 'B3'

    def __make_cost_units_for_currency(self, code: str, name: str) -> dict:
        result = {}
        c_sym = self.__currencies.symbol_for_code(code)
        for u_key, unit in self.__unit_template.items():
            u_key = u_key.replace(self.CUR, code)
            one_unit = {}
            for key, value in unit.items():
                if isinstance(value, str):
                    to_replace = 'cur' if key == 'UnitQuantityID' else self.CUR
                    if key == 'Description':
                        v = name
                    elif key == 'AliasName_1':
                        v = c_sym
                    else:
                        v = code
                    one_unit[key] = value.replace(to_replace, v)
                    if key == 'AliasName_1':
                        one_unit[key] = self.__prettify_symbol(one_unit[key])
                else:
                    one_unit[key] = value
            result[u_key] = one_unit
        return result

    @staticmethod
    def __prettify_symbol(symbol: str) -> str:
        swap = {
            "2": "\u00b2",
            "3": "\u00b3",
            "degC": "\u00b0C",
            "degF": "\u00b0F"
        }
        for to_swap, swap_with in swap.items():
            symbol = symbol.replace(to_swap, swap_with)
        return symbol

    @staticmethod
    def __set_authority_etc(the_dict: dict):
        the_dict['Authority'] = CostUnitSpreadsheet.AUTHORITY
        the_dict['Publication'] = CostUnitSpreadsheet.PUBLICATION
        the_dict['Revision'] = CostUnitSpreadsheet.REVISION


if __name__ == '__main__':
    UnitQuantityGenerator()
    CostUnitSpreadsheet()
