import os
import openpyxl
from openpyxl.worksheet.worksheet import Worksheet
from openpyxl.utils.cell import coordinate_from_string


class ISOResourceConverter(object):
    CURRENCY = 'ISO_4217_Currency.xlsx'
    COUNTRY = 'ISO_3166_Country.xlsx'
    CURRENCY_KEY = 'Alphabetic Code'
    CURRENCY_SYMBOL_KEY = 'ISO 4217'
    COUNTRY_KEY = 'Alpha-3 code'

    def __init__(self):
        self.ws_currency = self.read_currency()
        self.title = self.ws_currency.cell(row=1, column=1).value
        self.date = '{} {}'.format(self.ws_currency.cell(row=2, column=1).value,
                                   self.ws_currency.cell(row=3, column=1).value)
        self.ws_currency_symbols = self.read_currency_symbols()
        self.ws_country = self.read_country()
        self.currencies = Catalog(self.ws_currency, self.CURRENCY_KEY)
        self.currencies_symbols = Catalog(self.ws_currency_symbols, self.CURRENCY_SYMBOL_KEY)
        self.countries = Catalog(self.ws_country, self.COUNTRY_KEY)
        currency_catalog = dict()
        self.__augment_currency_catalog(currency_catalog)
        self.__save_to_workbook(currency_catalog)

    def read_currency(self) -> Worksheet:
        path = os.path.join(os.path.dirname(__file__), self.CURRENCY)
        wb = openpyxl.load_workbook(filename=path, data_only=True)
        return wb['Active']

    def read_currency_symbols(self) -> Worksheet:
        path = os.path.join(os.path.dirname(__file__), self.CURRENCY)
        wb = openpyxl.load_workbook(filename=path, data_only=True)
        return wb['CurrencySymbols']

    def read_country(self) -> Worksheet:
        path = os.path.join(os.path.dirname(__file__), self.COUNTRY)
        wb = openpyxl.load_workbook(filename=path, data_only=True)
        return wb['Countries']

    def __augment_currency_catalog(self, currency_catalog):
        for key, catalog_item in self.currencies.catalog_items.items():
            if key is not None:
                currency = currency_catalog.get(key, dict())
                self.__set_initial_record(currency, catalog_item)
                currency['CurrencySymbol'] = self.__get_currency_symbol(key)
                self.__augment_country_list(currency, catalog_item)
                currency_catalog[key] = currency
        for key, catalog_item in currency_catalog.items():
            catalog_item['Description'] = 'Currency used in {}.'.format(
                ', '.join(catalog_item.get('CountryNameArray', '')))

    def __get_currency_symbol(self, key: str) -> str:
        symbol = self.currencies_symbols.catalog_items.get(key)
        if symbol is not None:
            return symbol[0].record['SYMBOL']
        return ''

    def __augment_country_list(self, currency, catalog_item):
        for item in catalog_item:
            country_lookup = item.record.get('ENTITY', 'None').lower()
            for c_item in self.countries.catalog_item_records:
                country_name = c_item.record.get('English short name', 'None')
                cn = country_name.lower()
                if cn == country_lookup:
                    countries = currency.get('CountryNameArray', list())
                    countries.append(country_name)
                    currency['CountryNameArray'] = countries
                    break

    @staticmethod
    def __set_initial_record(currency, catalog_item):
        if len(currency) == 0:
            for k, v in catalog_item[0].record.items():
                currency[k] = v

    def __save_to_workbook(self, currency_catalog: dict):
        file_path = os.path.abspath(__file__)
        root = os.path.dirname(os.path.dirname(os.path.dirname(file_path)))
        target = os.path.join(root, 'Authoring', 'Currency.1.0.0.xlsx')
        if os.path.exists(target):
            wb = openpyxl.load_workbook(filename=target, data_only=True)
            ws = wb['Currency']
            self.__populate_worksheet(ws, currency_catalog)
            try:
                wb.save(target)
            except PermissionError:
                print('Error: no permission to write {} - file opened in Excel?'.format(target))

    def __populate_worksheet(self, ws: Worksheet, currency_catalog: dict):
        #  ['Name', 'AliasName_1', 'AliasNameTypeID_1', 'DefinitionOrganisationID_1', 'EffectiveDateTime_1',
        #   'TerminationDateTime_1', 'ID', 'InactiveIndicator', 'Description', 'Code', 'Authority', 'Publication',
        #   'Revision', 'CurrencyCodeNumericNumber', 'CurrencySymbolText', 'Action', 'Comment',
        #   '(COMPANY: insert comment)', 'State']
        translate = {'Currency': 'Name',
                     'Alphabetic Code': 'Code',
                     'Numeric Code': 'CurrencyCodeNumericNumber',
                     'CurrencySymbol': 'CurrencySymbolText',
                     'Description': 'Description'
                     }
        fixed = {
            'Authority': 'ISO',
            'Publication': self.title,
            'Revision': self.date
        }
        look_up = self.__get_workbook_look_up(ws)
        row = 2
        for code, item in currency_catalog.items():
            for k, v in item.items():
                key = translate.get(k, '')
                column = look_up.get(key)
                if column is not None:
                    ws.cell(row, column, v)
            for k, v in fixed.items():
                column = look_up.get(k)
                if column is not None:
                    ws.cell(row, column, v)
            row += 1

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
                elif past_header:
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
    ISOResourceConverter()
