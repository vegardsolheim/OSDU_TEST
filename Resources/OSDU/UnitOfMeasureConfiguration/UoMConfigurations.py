import openpyxl
import os
import json
from typing import Union
from openpyxl.worksheet.worksheet import Worksheet
from UnitOfMeasureConfigurationData import UnitOfMeasureConfigurationData, Configuration, AbstractPropertyType


class Utility(object):
    ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
    REL_PATH = ['Resources', 'OSDU', 'UnitOfMeasureConfiguration']
    UTF8 = 'utf-8'

    @staticmethod
    def load_json(file_path: str) -> Union[dict, list, None]:
        result = None
        if os.path.isfile(file_path):
            with open(file_path, "r", encoding=Utility.UTF8) as text_file:
                result = json.load(text_file)
        return result


class UoM(object):
    def __init__(self):
        directory = os.path.join(Utility.ROOT, 'Manifests', 'reference-data', 'OPEN')
        records = Utility.load_json(os.path.join(directory, 'UnitQuantity.1.0.0.json')).get('ReferenceData', [])
        self.unit_quantity = self.__create_dictionary(records)
        records = Utility.load_json(os.path.join(directory, 'UnitOfMeasure.1.0.0.json')).get('ReferenceData', [])
        self.unit_of_measure = self.__create_dictionary(records)

    @staticmethod
    def __create_dictionary(records) -> dict:
        the_dict = {}
        for uq in records:
            data = uq.get('data', {})
            code = data.get('Code')
            if code:
                rid = uq.get('id')
                the_dict[code] = data
                the_dict[code]['id'] = rid
        return the_dict

    def validate_unit(self, code: str,
                      a: Union[int, float], b: Union[int, float],
                      c: Union[int, float], d: Union[int, float]) -> bool:
        if code not in self.unit_of_measure:
            return False
        uom = self.unit_of_measure[code]
        ea = float(uom['CoefficientA'])
        eb = float(uom['CoefficientB'])
        ec = float(uom['CoefficientC'])
        ed = float(uom['CoefficientD'])
        return ea == float(a) and eb == float(b) and ec == float(c) and ed == float(d)


class ExxonMobilConfiguration(object):
    US_C_NAMES = ['Quantity', 'Unit System', 'Unit']
    QT_C_NAMES = ['Quantity', 'Unit Name', 'Abbreviation', 'Base Unit?', 'A factor', 'B factor', 'C factor', 'D factor']
    QTY = QT_C_NAMES[0]
    USY = QT_C_NAMES[2]
    A_C = QT_C_NAMES[4]
    B_C = QT_C_NAMES[5]
    C_C = QT_C_NAMES[6]
    D_C = QT_C_NAMES[7]

    def __init__(self, uom: UoM):
        self.uom = uom
        path = os.path.join(Utility.ROOT, *Utility.REL_PATH, 'ExxonMobil.xlsx')
        self.wb = openpyxl.load_workbook(filename=path, data_only=True)
        required = ['Quantities', 'unitSystems']
        ok = True
        for r in required:
            ok = ok and r in self.wb.sheetnames
        sheet = self.wb[required[0]]
        self.qty_and_unit = self.__read_table(sheet, self.QT_C_NAMES)
        sheet = self.wb[required[1]]
        self.unit_system = self.__read_table(sheet, self.US_C_NAMES)
        self.__validate_units()

    def __validate_units(self):
        n = 0
        for item in self.qty_and_unit:
            if item[self.QTY] not in self.uom.unit_quantity:
                print('Quantity not found: {}'.format(item[self.QTY]))
                continue
            ok = self.uom.validate_unit(item[self.USY], item[self.A_C], item[self.B_C], item[self.C_C], item[self.D_C])
            if not ok:
                print('Mismatching unit definition {} {}'.format(item[self.QTY], item[self.USY]))
                continue
            n += 1
        print('{} successfully matched UnitQuantity and units'.format(n))

    def __read_table(self, ws: Worksheet, c_names: list) -> list:
        lut = {}
        header = False
        result = []
        for row in ws:
            if not header:
                header = True
                hds = list(row)
                for hc in hds:
                    h = hc.value
                    i = hc.column
                    if h is not None and h in c_names:
                        lut[i] = h.strip()
                        lut[h.strip()] = i
                    header = header and h is not None and h in c_names
            else:
                record = {}
                for cell in row:
                    value = None
                    i = cell.column
                    if isinstance(cell.value, str):
                        value = cell.value.strip()
                    elif cell.value is not None:
                        value = cell.value
                    if value is not None and i in lut:
                        record[lut[i]] = value
                if record:
                    result.append(record)
        return result


class UoMConfigurations(object):
    def __init__(self):
        uom = UoM()
        xom = ExxonMobilConfiguration(uom)


if __name__ == '__main__':
    UoMConfigurations()
