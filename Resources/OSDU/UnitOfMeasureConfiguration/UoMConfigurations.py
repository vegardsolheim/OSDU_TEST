import copy
import urllib.parse

import openpyxl
import os
import json
import urllib3
from typing import Union, Tuple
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

    @staticmethod
    def save_json(path, records, sort_keys=False):
        """Save a JSON schema to a file given as path"""
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding=Utility.UTF8) as text_file:
            json.dump(records, text_file, sort_keys=sort_keys, indent=2)

    @staticmethod
    def manifest_record(identity: str, data: UnitOfMeasureConfigurationData):
        records = Cleaner.clean_nones(data.to_dict())
        return {
            'id': '{{NAMESPACE}}:reference-data--UnitOfMeasureConfiguration:' + urllib.parse.quote(identity, safe=':'),
            'kind': 'osdu:wks:reference-data--UnitOfMeasureConfiguration:1.0.0',
            'acl': {'owners': ['{{DATA_OWNERS_GROUP}}'], 'viewers': ['{{DATA_VIEWERS_GROUP}}']},
            'legal': {'legaltags': ['{{LEGAL_TAG}}'], 'otherRelevantDataCountries': ['{{ISO_3166_ALPHA_2_CODE}}']},
            'data': records,
        }


class Cleaner(object):
    def __init__(self):
        # static
        pass

    @staticmethod
    def clean_nones(value):
        """
        Recursively remove all None values from dictionaries and lists, and returns
        the result as a new dictionary or list.
        """
        if isinstance(value, list):
            return [Cleaner.clean_nones(x) for x in value if x is not None]
        elif isinstance(value, dict):
            return {
                key: Cleaner.clean_nones(val)
                for key, val in value.items()
                if val is not None
            }
        else:
            return value


class UoM(object):
    def __init__(self):
        directory = os.path.join(Utility.ROOT, 'Manifests', 'reference-data', 'OPEN')
        records = Utility.load_json(os.path.join(directory, 'UnitQuantity.1.0.0.json')).get('ReferenceData', [])
        self.unit_quantity = self.__create_dictionary(records)
        records = Utility.load_json(os.path.join(directory, 'UnitOfMeasure.1.0.0.json')).get('ReferenceData', [])
        self.unit_of_measure = self.__create_dictionary(records)
        records = Utility.load_json(os.path.join(directory, 'PropertyType.1.0.0.json')).get('ReferenceData', [])
        self.property_type = self.__create_dictionary(records)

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
                      c: Union[int, float], d: Union[int, float]) -> Tuple[bool, str]:
        if code not in self.unit_of_measure:
            return False, 'Unit symbol not found'
        uom = self.unit_of_measure[code]
        msg = []
        ea = float(uom['CoefficientA']) == float(a)
        if not ea:
            msg.append('a-coefficient {}|{}'.format(uom['CoefficientA'], a))
        eb = float(uom['CoefficientB']) == float(b)
        if not eb:
            msg.append('b-coefficient mismatch')
            msg.append('b-coefficient {}|{}'.format(uom['CoefficientB'], b))
        ec = float(uom['CoefficientC']) == float(c)
        if not ec:
            msg.append('c-coefficient {}|{}'.format(uom['CoefficientC'], c))
        ed = float(uom['CoefficientD']) == float(d)
        return ea and eb and ec and ed, 'Coefficient issues:' + '; '.join(msg)


class ExxonMobilConfiguration(object):
    US_C_NAMES = ['Quantity', 'Unit System', 'Unit']
    US = US_C_NAMES[1]
    US_U = US_C_NAMES[2]
    UC_C_NAMES = ['Collection Name', 'Quantity', 'Unit Name', 'Unit Abbreviation']
    UC_NAME = UC_C_NAMES[0]
    UC_QTY = UC_C_NAMES[1]
    UC_SYM = UC_C_NAMES[3]
    QT_C_NAMES = ['Quantity', 'Unit Name', 'Abbreviation', 'Base Unit?', 'A factor', 'B factor', 'C factor', 'D factor']
    QTY = QT_C_NAMES[0]
    USY = QT_C_NAMES[2]
    A_C = QT_C_NAMES[4]
    B_C = QT_C_NAMES[5]
    C_C = QT_C_NAMES[6]
    D_C = QT_C_NAMES[7]
    QTY_ID = 'QuantityID'
    UNIT_ID = 'UnitID'
    SYS_ID = 'id'

    def __init__(self, uom: UoM):
        self.configurations = {}
        self.uom = uom
        self.publication = os.path.join(*Utility.REL_PATH, 'ExxonMobil.xlsx')
        path = os.path.join(Utility.ROOT, *Utility.REL_PATH, 'ExxonMobil.xlsx')
        self.wb = openpyxl.load_workbook(filename=path, data_only=True)
        required = ['Quantities', 'unitSystems', 'Unit Collections']
        ok = True
        for r in required:
            ok = ok and r in self.wb.sheetnames
        sheet = self.wb[required[0]]
        self.qty_and_unit = self.__read_table(sheet, self.QT_C_NAMES)
        sheet = self.wb[required[1]]
        self.unit_system = self.__make_unit_system(self.__read_table(sheet, self.US_C_NAMES))
        sheet = self.wb[required[2]]
        self.unit_collection = self.__read_table(sheet, self.UC_C_NAMES)
        self.__validate_units()
        records = self.__create_configurations()
        manifest = {
            "kind": "osdu:wks:Manifest:1.0.0",
            "ReferenceData": records
        }
        Utility.save_json(path.replace('.xlsx', '.json'), manifest)

    def __make_unit_system(self, tbl: list) -> dict:
        result = {}
        for item in tbl:
            qty = item[self.QTY]
            us = item[self.US]
            sym = item[self.US_U]
            u_system = result.get(us, {})
            u_system[qty] = sym
            result[us] = u_system
        return result

    def __create_configurations(self) -> list:
        for item in self.unit_collection:
            self.__augment_configuration(item)
        records = []
        configurations = [
            self.configurations[k] for k in sorted(self.configurations.keys())
        ]
        for us, uqs in self.unit_system.items():
            cfg_s = copy.deepcopy(configurations)
            self.__set_default_units(uqs, cfg_s)
            uom_cfg = UnitOfMeasureConfigurationData(attribution_authority='ExxonMobil',
                                                     attribution_publication=self.publication,
                                                     attribution_revision='1.0',
                                                     configurations=configurations,
                                                     name=us
                                                     )
            identity = 'ExxonMobil-{}'.format(us)
            records.append(Utility.manifest_record(identity, uom_cfg))
        return records

    def __set_default_units(self, uqs: dict, configurations: list):
        for cfg in configurations:
            if isinstance(cfg, Configuration):
                name = cfg.name
                unit_sym = uqs.get(name)
                if unit_sym is not None:
                    unit_id, qty_id = self.__find_unit(unit_sym)
                    if unit_id is not None:
                        cfg.default_unit_id = unit_id + ':'

    def __augment_configuration(self, unit_collection: dict):
        name = unit_collection[self.UC_NAME]
        qty_id = self.__find_qty(name)
        uni_id, uqt_id = self.__find_unit(unit_collection[self.UC_SYM])
        if qty_id and uni_id:
            self.__configuration(name, qty_id, uni_id)
        elif uni_id:
            self.__configuration(name, uqt_id, uni_id)

    def __configuration(self, name: str, qty_id: str, uni_id: str):
        cfg = self.configurations.get(name)
        if cfg is None:
            cfg = Configuration(name=name, unit_quantity_id=qty_id + ':',
                                preferred_unit_i_ds=[])
        pu = cfg.preferred_unit_i_ds
        pu.append(uni_id + ':')
        cfg.preferred_unit_i_ds = pu
        pty = self.uom.property_type.get(name)
        # this brings some weird associations
        # if pty is None:
        #     p_name = urllib.parse.unquote(qty_id.split(':')[-1])
        #     pty = self.uom.property_type.get(p_name)
        if pty is not None:
            pty_name = pty['Name']
            pty_id = pty[self.SYS_ID]
            cfg.property_type = AbstractPropertyType(name=pty_name, property_type_id=pty_id + ':')
        self.configurations[name] = cfg

    def __find_qty(self, qty: str) -> Union[str, None]:
        for item in self.qty_and_unit:
            if item[self.QTY] == qty and item.get(self.QTY_ID, '') != '':
                return item[self.QTY_ID][self.SYS_ID]
        return None

    def __find_unit(self, sym: str) -> Tuple[Union[str, None], Union[str, None]]:
        for item in self.qty_and_unit:
            if item[self.USY] == sym and item.get(self.UNIT_ID, '') != '':
                uq_id = item[self.UNIT_ID]['UnitQuantityID'][:-1]
                for uq in self.uom.unit_quantity.values():
                    if sym in uq.get('MemberUnits', []):
                        uq_id = uq[self.SYS_ID]
                        break
                return item[self.UNIT_ID][self.SYS_ID], uq_id
        return None, None

    def __validate_units(self):
        n = 0
        for item in self.qty_and_unit:
            qty_ok = item[self.QTY] in self.uom.unit_quantity
            ok, msg = self.uom.validate_unit(item[self.USY], item[self.A_C], item[self.B_C],
                                             item[self.C_C], item[self.D_C])
            if not ok:
                print('Mismatching unit definition {} {}: {}'.format(item[self.QTY], item[self.USY], msg))
                continue
            if not qty_ok and item[self.QTY] not in self.uom.property_type:
                print('Quantity not found: {}'.format(item[self.QTY]))
                continue
            if qty_ok:
                item[self.QTY_ID] = self.uom.unit_quantity[item[self.QTY]]
            if ok:
                item[self.UNIT_ID] = self.uom.unit_of_measure[item[self.USY]]
            n += 1
        print('{} successfully matched UnitQuantity and units'.format(n))

    @staticmethod
    def __read_table(ws: Worksheet, c_names: list) -> list:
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
        ExxonMobilConfiguration(uom)


if __name__ == '__main__':
    UoMConfigurations()
