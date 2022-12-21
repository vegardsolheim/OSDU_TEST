import os
import json
import fnmatch
import openpyxl
from openpyxl.styles import Alignment
import warnings
from typing import Union


class CreateReferenceValueUpgradeResources(object):
    ROOT = os.path.abspath(os.path.dirname(__file__))
    REPO_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(ROOT)))
    __WORKBOOK = 'ReferenceValueUpgradeLookUp.1.0.0.xlsx'
    __CANDIDATES = ['Published', 'Authoring']  # prioritizing any published workbook
    __MIGRATE_TO_KIND = 'MigrateToKind'
    VALUE_UPGRADE_RESOURCES = 'ValueUpgradeResources'
    CONFIGURATIONS = 'Configurations'
    REFERENCE_DATA_USAGE = 'ReferenceDataUsage'
    # Column Names
    NAME = 'Name'
    CODE = 'Code'
    DESCRIPTION = 'Description'
    LOOK_UP = 'LookUp'
    USING_KINDS = 'UsingKinds'
    IS_COMPLEX = 'IsComplexUpgrade'
    HAS_MAPPINGS = 'HasUpgradeMappings'
    UNPACK_JSON = 'UNPACK_JSON:'

    def __init__(self):
        warnings.filterwarnings('ignore', category=UserWarning, module='openpyxl')
        self.__header_row = -1
        self.__header_lut = {}
        self.__sheet = None
        self.__alignment = Alignment(wrap_text=True, vertical='top')
        self.__wb_path = self.__workbook_path()
        self.__regenerate = Regenerate().must_regenerate
        if not self.__regenerate:
            print(f'Regeneration of {self.__WORKBOOK} is not required')
            return
        self.__usage = Utility.load_json(os.path.join(self.ROOT, self.REFERENCE_DATA_USAGE,
                                                      f'{self.REFERENCE_DATA_USAGE}.json'))
        print(f'Regenerating {self.__WORKBOOK}...')
        if os.path.isfile(self.__wb_path):
            self.__wb = openpyxl.load_workbook(filename=self.__wb_path, data_only=True)
            if self.__read_header():
                self.__populate()
                self.__save_wb()

    def __read_header(self) -> bool:
        must_find = {'Name': False, 'Code': False, 'LookUp': False, 'UsingKinds': False}
        sheet = None
        for sheet in self.__wb.sheetnames:
            if sheet.startswith(self.__WORKBOOK.split('.')[0]):
                break
        self.__sheet = self.__wb[sheet]
        for row in self.__wb[sheet]:
            for cell in row:
                column_name = str(cell.value)
                if column_name in must_find:
                    must_find[column_name] = True
                    self.__header_row = cell.row
            if self.__header_row != -1:
                all_there = True
                for value in must_find.values():
                    all_there = all_there and value
                if not all_there:
                    print('Having trouble finding the headers.')
                    return False
            for cell in row:
                self.__header_lut[cell.column] = str(cell.value)
                self.__header_lut[str(cell.value)] = cell.column
        return self.__header_row != -1

    @staticmethod
    def __workbook_path() -> str:
        for attempt in CreateReferenceValueUpgradeResources.__CANDIDATES:
            path = os.path.join(CreateReferenceValueUpgradeResources.REPO_ROOT, attempt,
                                CreateReferenceValueUpgradeResources.__WORKBOOK)
            if os.path.exists(path):
                return path
        return ''

    def __populate(self):
        all_kinds = []
        done_kinds = []
        files = self.__find_configurations()
        for path in files:
            entity = os.path.basename(path)[:-5]  # strip .json
            look_up = Utility.load_json(path)
            is_complex, other_kinds = self.__is_complex_lookup(look_up)
            all_kinds.extend(other_kinds)
            usage = self.__usage.get(entity)
            if look_up and usage:
                done_kinds.append(entity)
                self.__add_one_row(entity, look_up, usage, is_complex)
        for kind in all_kinds:
            if kind not in done_kinds:
                if usage := self.__usage.get(kind):
                    self.__add_one_row(kind, None, usage, False)

    def __add_one_row(self, entity, look_up, usage, is_complex):
        print(f'Updating configuration for {entity}')
        row = self.__header_row + 1
        self.__header_row = row
        col = self.__header_lut[self.USING_KINDS]
        cell = self.__sheet.cell(row, col, f'{self.UNPACK_JSON}\n{json.dumps(usage, indent=1)}')
        cell.alignment = self.__alignment
        self.__sheet.column_dimensions[cell.column_letter].width = 50.0
        if look_up:
            col = self.__header_lut[self.LOOK_UP]
            cell = self.__sheet.cell(row, col, f'{self.UNPACK_JSON}\n{json.dumps(look_up, indent=1)}')
            cell.alignment = self.__alignment
            self.__sheet.column_dimensions[cell.column_letter].width = 50.0
        col = self.__header_lut[self.NAME]
        cell = self.__sheet.cell(row, col, entity)
        cell.alignment = self.__alignment
        col = self.__header_lut[self.CODE]
        cell = self.__sheet.cell(row, col, entity)
        cell.alignment = self.__alignment
        col = self.__header_lut[self.DESCRIPTION]
        cell = self.__sheet.cell(row, col,
                                 f'Reference value upgrade look-up table and usage references for {entity}.')
        cell.alignment = self.__alignment
        self.__sheet.column_dimensions[cell.column_letter].width = 25.0
        col = self.__header_lut[self.IS_COMPLEX]
        cell = self.__sheet.cell(row, col, is_complex)
        cell.alignment = self.__alignment

    def __find_configurations(self):
        found = []
        root = os.path.join(self.ROOT, self.VALUE_UPGRADE_RESOURCES, self.CONFIGURATIONS)
        for root, dirs, files in os.walk(root):
            found.extend(
                os.path.join(root, one_file)
                for one_file in fnmatch.filter(files, '*.json')
            )
        return found

    def __save_wb(self):
        if self.__wb is not None:
            try:
                self.__wb.save(self.__wb_path)
            except PermissionError:
                print(f'Error: no permission to write {self.__wb_path} - file opened in Excel?')

    @staticmethod
    def __is_complex_lookup(look_up: dict) -> [bool, list[str]]:
        other_kinds = []
        is_complex = False
        for lut in look_up.values():
            is_complex = CreateReferenceValueUpgradeResources.__MIGRATE_TO_KIND in lut
            if ok := lut.get(CreateReferenceValueUpgradeResources.__MIGRATE_TO_KIND):
                is_complex = True
                other_kind = ok.split(':')[2].split('--')[-1]
                if other_kind not in other_kinds:
                    other_kinds.append(other_kind)
        return is_complex, other_kinds


class Regenerate(object):
    __REGENERATE_KEY = 'Regenerate'

    def __init__(self):
        self.__path = os.path.join(os.path.abspath(os.path.dirname(__file__)),
                                   CreateReferenceValueUpgradeResources.VALUE_UPGRADE_RESOURCES,
                                   f'{self.__REGENERATE_KEY}.json')
        self.__regenerate = {self.__REGENERATE_KEY: True}
        if load := Utility.load_json(self.__path):
            self.__regenerate = load

    @property
    def must_regenerate(self) -> bool:
        return self.__regenerate.get(self.__REGENERATE_KEY, True)

    def set_regenerate(self, regenerate: bool):
        self.__regenerate[self.__REGENERATE_KEY] = regenerate

    def save(self):
        Utility.save_json(self.__path, self.__regenerate)


class Utility(object):
    __UTF8 = 'utf-8'

    @staticmethod
    def load_json(path: str) -> Union[dict, list, None]:
        if os.path.isfile(path):
            with open(path, "r", encoding=Utility.__UTF8) as text_file:
                return json.load(text_file)
        return None

    @staticmethod
    def save_json(path: str, record: Union[dict, list, None]):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding=Utility.__UTF8) as text_file:
            json.dump(record, text_file, indent=2)


if __name__ == '__main__':
    CreateReferenceValueUpgradeResources()
