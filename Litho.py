import os
from typing import Tuple
import warnings

import openpyxl
from Scripts.Constants import Constants


class LithologyTypeRecord(object):
    def __init__(self, prp: dict, version: str):
        self.prp = prp
        self.code = ''
        self.ok = False
        if name := self.prp['Name']:
            name = ' '.join(name.split('-')).title()
            name = name.replace(' ', '')
            name = ' '.join(name.split('.'))
            if cat := self.__get_category():
                cat = cat.title().split('.')
                nmp = name.split(' ')
                if nmp[0] == cat[-1]:
                    nmp = nmp[1:]
                cat.extend(nmp)
                nmp = cat
            else:
                nmp = name.split(' ')
            self.code = '.'.join(nmp)
            self.ok = True

    def __get_category(self) -> str:
        try_these = ['LithologyCategory', 'QualifierCategory']
        for try_one in try_these:
            if cat := self.prp.get(try_one):
                return cat
        return ''

    def record_id(self):
        return self.code

    def __str__(self):
        return self.record_id()


class LithoElement(object):
    def __init__(self, row: tuple, lut: dict, version: str):
        self.__row = row
        self.prp = {}
        self.version = version
        for cell in row:
            value = cell.value.strip() if isinstance(cell.value, str) else cell.value
            self.prp[lut[cell.column]] = value
        self.rid, self.record = self.get_record()

    def __str__(self):
        return str(self.record.record_id())

    def get_record(self) -> Tuple[str, LithologyTypeRecord]:
        litho_record = LithologyTypeRecord(self.prp, self.version)
        return litho_record.record_id(), litho_record


class Excelreader(object):
    __STD = ['Description', 'Authority', 'Publication', 'Action', 'State']
    __CAT = {'LithologyType': 'LithologyCategory',
             'LithologyQualifier': 'QualifierCategory',
             'DepositionalEnvironment': 'DepositionalGrossEnvironmentID',
             'DepositionalSubEnvironment': 'DepositionalGrossEnvironmentID'}

    def __init__(self, path: str, sheet_name: str):
        self.__category = self.__CAT[sheet_name]
        warnings.filterwarnings('ignore', category=UserWarning, module='openpyxl')
        self.__xls_path = path
        self.__header_row = 0
        self.__table = []
        self.lut = {}
        self.sheet_name = sheet_name
        self.__workbook = openpyxl.load_workbook(filename=path, data_only=True)
        self.sheet = self.__workbook[sheet_name]

        for i, row in enumerate(self.sheet):
            if not self.lut:
                for c, cell in enumerate(row):
                    value = cell.value.strip() if isinstance(cell.value, str) else cell.value
                    if c == 0 and value == 'Name':
                        self.__create_header_lut(row)
                        break
            else:
                if self.__is_not_empty(row):
                    self.__parse_one_row(row)

    @staticmethod
    def __is_not_empty(row: tuple):
        for cell in row:
            if cell:
                return True
        return False

    def __create_header_lut(self, row: tuple):
        for cell in row:
            value = cell.value.strip() if isinstance(cell.value, str) else cell.value
            self.lut[cell.column] = value
            self.lut[value] = cell.column
            self.__header_row = cell.row

    def __parse_one_row(self, row: tuple):
        self.__table.append(LithoElement(row, self.lut, self.sheet_name))

    def elements(self) -> list[LithoElement]:
        return self.__table

    def populate(self, source):
        if not isinstance(source, Excelreader):
            return
        for i, row in enumerate(source.elements()):
            self.__fill_row(i, row)
            pass
        try:
            self.__workbook.save(self.__xls_path)
        except PermissionError:
            print(
                f'Error: no permission to write {self.__xls_path} - file opened in Excel?')

    def __fill_row(self, i: int, row: LithoElement):
        x_row = self.__header_row + 1 + i
        id_col = self.lut.get('Code')
        nm_col = self.lut.get('Name')
        lc_col = self.lut.get(self.__category)
        ds_col = self.lut.get('Description')
        ac_col = self.lut.get('AliasName_1')
        at_col = self.lut.get('AliasNameTypeID_1')
        rid, l_record = row.get_record()
        if rid:
            alias = '|'.join([str(row.prp.get('Code')), row.prp.get('Name')])
            self.sheet.cell(x_row, id_col, rid)
            self.sheet.cell(x_row, nm_col, rid.replace('.', ' '))
            self.sheet.cell(x_row, lc_col, row.prp[self.__category].title().replace(' ', ''))
            self.sheet.cell(x_row, ds_col, row.prp['Description'].title())
            self.sheet.cell(x_row, ac_col, alias)
            self.sheet.cell(x_row, at_col, 'IntegerCode|IndustryCode')
            for c_name in self.__STD:
                col = self.lut.get(c_name)
                if value := row.prp.get(c_name):
                    self.sheet.cell(x_row, col, value)
        pass


class Litho(object):
    def __init__(self):
        path = '/Users/tomg/Downloads/inDepositionalEnvironment.1.0.0.xlsx'
        source = Excelreader(path, 'DepositionalEnvironment')
        n_path = os.path.join(Constants.SCHEMA_ROOT, Constants.REFERENCE_VALUES, 'Authoring', 'DepositionalEnvironment.1.0.0.xlsx')
        new_litho = Excelreader(n_path, 'DepositionalEnvironment')
        new_litho.populate(source)
        path = '/Users/tomg/Downloads/inDepositionalSubEnvironment.1.0.0.xlsx'
        source = Excelreader(path, 'DepositionalSubEnvironment')
        n_path = os.path.join(Constants.SCHEMA_ROOT, Constants.REFERENCE_VALUES, 'Authoring', 'DepositionalSubEnvironment.1.0.0.xlsx')
        new_litho = Excelreader(n_path, 'DepositionalSubEnvironment')
        new_litho.populate(source)
        # path = '/Users/tomg/Downloads/inLithologyType.1.1.0.xlsx'
        # source = Excelreader(path, 'LithologyType')
        # n_path = os.path.join(Constants.SCHEMA_ROOT, Constants.REFERENCE_VALUES, 'Authoring', 'LithologyType.1.1.0.xlsx')
        # new_litho = Excelreader(n_path, 'LithologyType')
        # new_litho.populate(source)
        # path = '/Users/tomg/Downloads/inLithologyQualifier.1.0.0.xlsx'
        # source = Excelreader(path, 'LithologyQualifier')
        # n_path = os.path.join(Constants.SCHEMA_ROOT, Constants.REFERENCE_VALUES, 'Authoring', 'LithologyQualifier.1.0.0.xlsx')
        # new_litho = Excelreader(n_path, 'LithologyQualifier')
        # new_litho.populate(source)
        pass


if __name__ == '__main__':
    Litho()