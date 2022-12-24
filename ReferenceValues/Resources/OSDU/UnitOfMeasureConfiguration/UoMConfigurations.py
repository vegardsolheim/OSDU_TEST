import copy
import datetime
import pytz
import urllib.parse
import pathlib
import openpyxl
import os
import json
from git import Repo
from typing import Union, Tuple
from openpyxl.worksheet.worksheet import Worksheet
from ReferenceValues.Resources.OSDU.UnitOfMeasureConfiguration.UnitOfMeasureConfigurationData \
    import UnitOfMeasureConfigurationData, Configuration, AbstractPropertyType
from Scripts.Constants import Constants


class Utility(object):
    EPSILON = 1e-07
    ROOT = os.path.dirname(
        os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))))
    REL_PATH = ['ReferenceValues', 'Resources', 'OSDU', 'UnitOfMeasureConfiguration']
    ENERGISTICS_MAPPING_PATH = ['ReferenceValues', 'Resources', 'Energistics', 'EnergisticsMappings', 'UoM-Mappings']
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
    def manifest_record(identity: str, data: UnitOfMeasureConfigurationData, source: str, date: datetime.datetime):
        records = Cleaner.clean_nones(data.to_dict())
        records['Source'] = source
        records['CommitDate'] = date.isoformat()
        return {
            'id': '{{NAMESPACE}}:reference-data--UnitOfMeasureConfiguration:' + urllib.parse.quote(identity, safe=':'),
            'kind': 'osdu:wks:reference-data--UnitOfMeasureConfiguration:1.0.0',
            'acl': {'owners': ['{{DATA_OWNERS_GROUP}}'], 'viewers': ['{{DATA_VIEWERS_GROUP}}']},
            'legal': {'legaltags': ['{{LEGAL_TAG}}'], 'otherRelevantDataCountries': ['{{ISO_3166_ALPHA_2_CODE}}']},
            'data': records,
        }

    @staticmethod
    def almost_equal(x: float, y: float, epsilon=EPSILON) -> bool:
        rel_diff = abs(x - y) / (1.0 + 0.5 * (abs(x) + abs(y)))
        if epsilon == 0:
            return rel_diff == 0
        else:
            return rel_diff < epsilon


class GitRepo(object):
    def __init__(self):
        self.repo = Repo(path=Utility.ROOT)

    def last_commit(self, path: str) -> Tuple[str, datetime.datetime]:
        commits = self.repo.iter_commits(paths=path)
        for commit in commits:
            return self.repo.git.rev_parse(commit, short=8), commit.committed_datetime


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
    ACCEPT_ANY_MAPPING = True
    NAMESPACE_PRIORITY = ['OpenSpirit', 'POSC', 'RP66_V2', 'RP66_V1']

    def __init__(self):
        self.mappings = AllEnergisticsMaps()
        directory = os.path.join(Utility.ROOT, 'ReferenceValues', 'Manifests', 'reference-data', 'OPEN')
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
                      c: Union[int, float], d: Union[int, float]) -> Tuple[Union[str, None], str]:
        o_code = code
        if code not in self.unit_of_measure:
            # search in mappings
            n_code = None
            for namespace in self.NAMESPACE_PRIORITY:
                n_code = self.mappings.look_up(code, namespace)
                if n_code is not None:
                    code = n_code
                    break
            if n_code is None:
                return n_code, 'Unit symbol not found'
        uom = self.unit_of_measure[code]
        msg = []
        if o_code not in self.unit_of_measure:
            msg.append("'{}' mapped to Energistics '{}'".format(o_code, code))
        ea = Utility.almost_equal(float(uom['CoefficientA']), float(a))
        if not ea:
            msg.append('a-coefficient Energistics:{} XOM:{}'.format(uom['CoefficientA'], a))
        eb = Utility.almost_equal(float(uom['CoefficientB']), float(b))
        if not eb:
            msg.append('b-coefficient Energistics:{} XOM:{}'.format(uom['CoefficientB'], b))
        ec = Utility.almost_equal(float(uom['CoefficientC']), float(c))
        if not ec:
            msg.append('c-coefficient Energistics:{} XOM:{}'.format(uom['CoefficientC'], c))
        ed = float(uom['CoefficientD']) == float(d)
        if not eb and not ec and c != 0:
            # try ratio
            e_ratio = float(uom['CoefficientB']) / float(uom['CoefficientC'])
            c_ratio = float(b) / float(c)
            if Utility.almost_equal(e_ratio, c_ratio):
                eb = True
                ec = True
        if ea and eb and ec and ed:
            msg_r = msg[0] if msg else ''
            return code, msg_r
        r_code = code if self.ACCEPT_ANY_MAPPING else None
        return r_code, 'Coefficient issues:' + '; '.join(msg)


class AllEnergisticsMaps(object):
    PRINT_OUTS = False

    def __init__(self):
        self.__simple_mappings = {}
        self.__all_mappings = {}
        files = ['EPSG', 'OpenSpirit', 'POSC', 'RP66_V1', 'RP66_V2']
        folder_path = os.path.join(Utility.ROOT, *Utility.ENERGISTICS_MAPPING_PATH)
        all_states = []
        warnings = []
        for file in files:
            js = Utility.load_json(os.path.join(folder_path, file + '.json'))
            for item in js.get('unitMappingSet', {}).get('unitMap', []):
                m_from = item.get('mapsFrom')
                m_to = item.get('mapsTo')
                m_state = item.get('state')
                if m_from and m_to and m_state and m_to != '' and m_state != 'unsupported':
                    if m_state not in all_states:
                        all_states.append(m_state)
                    item = self.__all_mappings.get(m_from, [])
                    item.append({'namespace': file, 'mapsTo': m_to, 'state': m_state})
                    self.__all_mappings[m_from] = item
                    if m_from not in self.__simple_mappings:
                        self.__simple_mappings[m_from] = m_to
                    elif m_to != self.__simple_mappings[m_from] and m_from not in warnings:
                        warnings.append(m_from)
        if warnings and AllEnergisticsMaps.PRINT_OUTS:
            print('{} ambiguous mappings:'.format(len(warnings)))
            for warning in warnings:
                for mapping in self.__all_mappings[warning]:
                    print('"{}" --> "{}" {} {}'.format(warning, mapping['mapsTo'], mapping['namespace'],
                                                       mapping['state']))
        if AllEnergisticsMaps.PRINT_OUTS:
            print('{}{}'.format('Accepted mapping qualities: ', ', '.join(all_states)))

    def look_up(self, symbol: str, namespace: str) -> Union[str, None]:
        if symbol in self.__simple_mappings:
            for mapping in self.__all_mappings[symbol]:
                if mapping['namespace'] == namespace:
                    return mapping['mapsTo']
        return None


class RootConfiguration(object):
    REFERENCE_DATA = 'ReferenceData'
    MANIFEST = {
        "kind": "osdu:wks:Manifest:1.0.0",
        REFERENCE_DATA: []
    }
    SYS_ID = 'id'
    DATA_SOURCE = 'Source'
    DATA_SOURCE_FMT = 'Workbook {}; commit SHA {}.'
    COMMIT_DATE = 'CommitDate'

    def __init__(self, path: str, uom: UoM):
        self.path = path
        self.repo = GitRepo()
        self.configurations = {}
        self.uom = uom
        self.wb = openpyxl.load_workbook(filename=path, data_only=True)
        fn = os.path.basename(path)
        self.publication = pathlib.Path(os.path.join(*Utility.REL_PATH, fn)).as_posix()
        sha, self.commit = self.repo.last_commit(self.publication)
        self.source = self.DATA_SOURCE_FMT.format(self.publication, sha)

    def _augment_property_type(self, name: str, cfg: Configuration) -> bool:
        pty = self.uom.property_type.get(name)
        if pty is not None:
            pty_name = pty['Name']
            pty_id = pty[self.SYS_ID]
            cfg.property_type = AbstractPropertyType(name=pty_name, property_type_id=f'{pty_id}:')
            return True
        return False

    def _save_manifest(self, records: list):
        manifest = copy.deepcopy(self.MANIFEST)
        manifest[self.REFERENCE_DATA] = records
        Utility.save_json(self.get_path(), manifest, sort_keys=False)

    def get_path(self) -> str:
        return self.path.replace('.xlsx', '.json')

    @staticmethod
    def _read_table(ws: Worksheet, c_names: list) -> list:
        lut = {}
        header = False
        result = []
        for row in ws:
            if not header:
                hds = list(row)
                for hc in hds:
                    h = hc.value
                    i = hc.column
                    if h is not None and h in c_names:
                        lut[i] = h.strip()
                        lut[h.strip()] = i
                header = True
                for c_n in c_names:
                    header = header and c_n in lut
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


class ShellConfiguration(RootConfiguration):
    TBL_NAMES = ['Name (UI UnitQuantity subset)', 'UnitQuantityID(Energistics)', 'DefaultUnitID (Energistics)',
                 'PreferredUnitIDs(Energistics)']
    C_NAME = TBL_NAMES[0]
    C_UQ = TBL_NAMES[1]
    C_DEFAULT = TBL_NAMES[2]
    C_P_UOM = TBL_NAMES[3]
    SHEET_NAME = 'Shell UoM Config'
    PRINT_OUTS = False

    def __init__(self, uom: UoM):
        self.publication = os.path.join(*Utility.REL_PATH, 'Shell.xlsx')
        path = os.path.join(Utility.ROOT, self.publication)
        RootConfiguration.__init__(self, path, uom)
        if self.SHEET_NAME in self.wb:
            sheet = self.wb[self.SHEET_NAME]
            self.specification = self._read_table(sheet, self.TBL_NAMES)
            self.__create_configurations()
            self.__create_manifest()

    def __create_manifest(self):
        name = self.SHEET_NAME
        configurations = [self.configurations[k] for k in sorted(self.configurations.keys())]
        uom_cfg = UnitOfMeasureConfigurationData(attribution_authority='Shell',
                                                 attribution_publication=self.publication,
                                                 attribution_revision='1.0',
                                                 configurations=configurations,
                                                 name=name
                                                 )
        identity = 'Shell-{}'.format(name.replace(' ', ''))
        records = [Utility.manifest_record(identity, uom_cfg, self.source, self.commit)]
        self._save_manifest(records)

    def __create_configurations(self):
        warnings = {}
        for spec in self.specification:
            name = spec.get(self.C_NAME)
            n_qty = spec.get(self.C_UQ)
            p_uom = self.__look_up_unit_symbol(spec.get(self.C_P_UOM))
            d_uom = self.__look_up_unit_symbol(spec.get(self.C_DEFAULT)) if spec.get(self.C_DEFAULT) != 'NA' else p_uom
            if name is not None and n_qty is not None and d_uom is not None and p_uom is not None:
                self.__configuration(name, n_qty, d_uom, p_uom)
            else:
                items = warnings.get(name, [])
                items.append(spec)
                warnings[name] = items
        self.__report_warnings(warnings)

    def __report_warnings(self, warnings: dict):
        if len(warnings) <= 0 or not ShellConfiguration.PRINT_OUTS:
            return
        n_warnings = sum(len(values) for values in warnings.values())
        print('\n{} out of total {} configurations did not succeed.\n'.format(n_warnings, len(self.specification)))
        for name, specs in warnings.items():
            for spec in specs:
                n_qty = spec.get(self.C_UQ)
                p_uom = self.__look_up_unit_symbol(spec.get(self.C_P_UOM))
                d_uom = self.__look_up_unit_symbol(spec.get(self.C_DEFAULT)) if spec.get(
                    self.C_DEFAULT) != 'NA' else p_uom
                print('No match {}: UnitQuantity={} Default={} Preferred={}'.format(
                    name, spec.get(self.C_UQ), spec.get(self.C_DEFAULT), spec.get(self.C_P_UOM)))
                print('         {}: UnitQuantity={} Default={} Preferred={}'.format(
                    name, str(n_qty), str(d_uom), str(p_uom)))

    def __look_up_unit_symbol(self, symbol: str) -> Union[str, None]:
        found = self.uom.unit_of_measure.get(symbol)
        if found is not None:
            return found.get(self.SYS_ID)
        for namespace in self.uom.NAMESPACE_PRIORITY:
            found = self.uom.mappings.look_up(symbol, namespace)
            if found is not None:
                return found
        return found

    def __configuration(self, name: str, qty_name: str, default_uni_id: str, preferred_uno_id):
        qty_id = self.uom.unit_quantity.get(qty_name, {}).get(self.SYS_ID) + ':'
        cfg = self.configurations.get(name)
        if cfg is None:
            cfg = Configuration(name=name, unit_quantity_id=qty_id, preferred_unit_i_ds=[])
        pu = cfg.preferred_unit_i_ds
        pu.append(preferred_uno_id + ':')
        cfg.preferred_unit_i_ds = pu
        cfg.default_unit_id = default_uni_id + ':'
        if not self._augment_property_type(qty_name, cfg):
            for pty in self.uom.property_type.values():
                if pty.get('UnitQuantityID', '') == qty_id:
                    self._augment_property_type(pty.get('Name'), cfg)
                    break
        self.configurations[name] = cfg


class ExxonMobilConfiguration(RootConfiguration):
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
    MATCH_STATUS = 'MatchStatus'
    MATCHED_SYM = 'MatchedSymbol'
    PRINT_OUTS = False

    def __init__(self, uom: UoM):
        path = os.path.join(Utility.ROOT, *Utility.REL_PATH, 'ExxonMobil.xlsx')
        RootConfiguration.__init__(self, path, uom)
        required = ['Quantities', 'unitSystems', 'Unit Collections']
        ok = True
        for r in required:
            ok = ok and r in self.wb.sheetnames
        sheet = self.wb[required[0]]
        self.qty_and_unit = self._read_table(sheet, self.QT_C_NAMES)
        sheet = self.wb[required[1]]
        self.unit_system = self.__make_unit_system(self._read_table(sheet, self.US_C_NAMES))
        sheet = self.wb[required[2]]
        self.unit_collection = self._read_table(sheet, self.UC_C_NAMES)
        self.__link_to_energistics_uom()
        records = self.__create_configurations()
        self._save_manifest(records)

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
        self.__report_skipped()
        records = []
        configurations = [self.configurations[k] for k in sorted(self.configurations.keys())]
        for us, uqs in self.unit_system.items():
            cfg_s = copy.deepcopy(configurations)
            self.__set_default_units(uqs, cfg_s)
            uom_cfg = UnitOfMeasureConfigurationData(attribution_authority='ExxonMobil',
                                                     attribution_publication=self.publication,
                                                     attribution_revision='1.0',
                                                     configurations=cfg_s,
                                                     name=us
                                                     )
            identity = 'ExxonMobil-{}'.format(us)
            records.append(Utility.manifest_record(identity, uom_cfg, self.source, self.commit))
        return records

    def __set_default_units(self, uqs: dict, configurations: list):
        for cfg in configurations:
            if isinstance(cfg, Configuration):
                name = cfg.name
                unit_sym = uqs.get(name)
                if unit_sym is not None:
                    unit_id, qty_id, msg = self.__find_unit(unit_sym)
                    if unit_id is not None:
                        cfg.default_unit_id = unit_id + ':'

    def __report_skipped(self):
        skipped_uc = []
        skipped_un = []
        unit_issues = []
        for uc in self.unit_collection:
            name = uc[self.UC_NAME]
            uni_id, uqt_id, msg = self.__find_unit(uc[self.UC_SYM])
            if name not in self.configurations and name not in skipped_uc:
                skipped_uc.append(name)
            uc_us = '"{}" "{}"'.format(name, uc[self.UC_SYM]) \
                if msg == '' else '"{}" "{}" Reason: {}'.format(name, uc[self.UC_SYM], msg)
            uni_msg = '"{}","{}"'.format(uc[self.UC_SYM], msg)
            if uni_id is None and uc_us not in skipped_un:
                skipped_un.append(uc_us)
            if (uni_id is None and uni_msg not in unit_issues) or \
                    (uni_id is not None and msg != '' and uni_msg not in unit_issues):
                unit_issues.append(uni_msg)
        if ExxonMobilConfiguration.PRINT_OUTS:
            print('\nThe following {} unit collections did not match an energistics code:'
                  '\n  {}'.format(len(skipped_uc), '\n  '.join(skipped_uc)))
            print('\nThe following {} unit units did not resolve to an energistics unit:'
                  '\n  {}'.format(len(skipped_un), '\n  '.join(skipped_un)))
        unit_issues.insert(0, '"ExxonMobil Unit Symbol","Problem Description"')
        path = os.path.join(Utility.ROOT, *Utility.REL_PATH, 'ExxonMobilUnitIssues.csv')
        with open(path, "w", encoding='utf-8') as text_file:
            text_file.writelines('\n'.join(unit_issues))

    def __augment_configuration(self, unit_collection: dict):
        name = unit_collection[self.UC_NAME]
        qty_id = self.__find_qty(name)
        uni_id, uqt_id, msg = self.__find_unit(unit_collection[self.UC_SYM])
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
        self._augment_property_type(name, cfg)
        self.configurations[name] = cfg

    def __find_qty(self, qty: str) -> Union[str, None]:
        for item in self.qty_and_unit:
            if item[self.QTY] == qty and item.get(self.QTY_ID, '') != '':
                return item[self.QTY_ID][self.SYS_ID]
        return None

    def __find_unit(self, sym: str) -> Tuple[Union[str, None], Union[str, None], str]:
        msg = 'Unit symbol not found'
        for item in self.qty_and_unit:
            if item[self.USY] == sym:
                if item.get(self.UNIT_ID, '') != '':
                    uq_id = item[self.UNIT_ID]['UnitQuantityID'][:-1]
                    for uq in self.uom.unit_quantity.values():
                        if sym in uq.get('MemberUnits', []):
                            uq_id = uq[self.SYS_ID]
                            break
                    return item[self.UNIT_ID][self.SYS_ID], uq_id, item[self.MATCH_STATUS]
                else:
                    msg = item[self.MATCH_STATUS]
        return None, None, msg

    def __link_to_energistics_uom(self):
        for item in self.qty_and_unit:
            qty_ok = item[self.QTY] in self.uom.unit_quantity
            actual_code, msg = self.uom.validate_unit(item[self.USY], item[self.A_C], item[self.B_C],
                                                      item[self.C_C], item[self.D_C])
            item[self.MATCHED_SYM] = actual_code
            item[self.MATCH_STATUS] = msg
            if qty_ok:
                item[self.QTY_ID] = self.uom.unit_quantity[item[self.QTY]]
            if actual_code is not None:
                item[self.UNIT_ID] = self.uom.unit_of_measure[actual_code]


class UoMConfigurations(object):
    PATH = ['ReferenceValues', 'Manifests', 'reference-data', 'LOCAL', 'UnitOfMeasureConfiguration.1.0.0.json']

    def __init__(self):
        uom = UoM()
        shl_cfg = ShellConfiguration(uom)
        xom_cfg = ExxonMobilConfiguration(uom)
        records = Utility.load_json(shl_cfg.get_path()).get(RootConfiguration.REFERENCE_DATA, [])
        records.extend(Utility.load_json(xom_cfg.get_path()).get(RootConfiguration.REFERENCE_DATA, []))
        manifest = copy.deepcopy(RootConfiguration.MANIFEST)
        manifest[RootConfiguration.REFERENCE_DATA] = records
        path = os.path.join(Utility.ROOT, *self.PATH)
        Utility.save_json(path, manifest)

    @staticmethod
    def get_commit_date() -> datetime:
        path = os.path.join(Utility.ROOT, *UoMConfigurations.PATH)
        min_dt = datetime.datetime.min.replace(tzinfo=pytz.UTC)
        ref_dt = min_dt
        for record in Utility.load_json(path).get(RootConfiguration.REFERENCE_DATA, []):
            cd = datetime.datetime.fromisoformat(record.get('data', {}).get('CommitDate', min_dt))
            if cd > ref_dt:
                ref_dt = cd
        return ref_dt


if __name__ == '__main__':
    UoMConfigurations()
