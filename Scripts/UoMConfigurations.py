import copy
import datetime
import pytz
import urllib.parse
import pathlib
import openpyxl
import os
import warnings
from git import Repo
from typing import Union, Tuple
from openpyxl.worksheet.worksheet import Worksheet
from Scripts.Constants import Constants
from Scripts.Utility import Utility
from Scripts.UnitOfMeasureConfigurationData import UnitOfMeasureConfigurationData, Configuration, AbstractPropertyType


class GitRepo(object):
    NO_SHA = 'No SHA yet'

    def __init__(self):
        self.repo = Repo(path=Constants.SCHEMA_ROOT)

    def last_commit(self, path: str) -> Tuple[str, datetime.datetime]:
        commits = self.repo.iter_commits(paths=path)
        if commits:
            for commit in commits:
                return self.repo.git.rev_parse(commit, short=8), commit.committed_datetime
        else:
            return self.NO_SHA, datetime.datetime.now(datetime.timezone.utc)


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
        directory = os.path.join(Constants.SCHEMA_ROOT, 'ReferenceValues', 'Manifests', 'reference-data', 'OPEN')
        records = Utility.load_json(os.path.join(directory, 'UnitQuantity.1.json')).get('ReferenceData', [])
        self.unit_quantity = self.__create_dictionary(records)
        records = Utility.load_json(os.path.join(directory, 'UnitOfMeasure.1.json')).get('ReferenceData', [])
        self.unit_of_measure = self.__create_dictionary(records)
        records = Utility.load_json(os.path.join(directory, 'PropertyType.1.json')).get('ReferenceData', [])
        self.property_type = self.__create_dictionary(records)

    @staticmethod
    def __create_dictionary(records) -> dict:
        the_dict = {}
        for uq in records:
            data = uq.get('data', {})
            if code := data.get('Code'):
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
            msg.append(f"'{o_code}' mapped to Energistics '{code}'")
        ea = Utility.almost_equal(float(uom['CoefficientA']), float(a))
        if not ea:
            msg.append(f"a-coefficient Energistics:{uom['CoefficientA']} XOM:{a}")
        eb = Utility.almost_equal(float(uom['CoefficientB']), float(b))
        if not eb:
            msg.append(f"b-coefficient Energistics:{uom['CoefficientB']} XOM:{b}")
        ec = Utility.almost_equal(float(uom['CoefficientC']), float(c))
        if not ec:
            msg.append(f"c-coefficient Energistics:{uom['CoefficientC']} XOM:{c}")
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
    ENERGISTICS_MAPPING_PATH = [Constants.REFERENCE_VALUES, Constants.REFERENCE_VALUES_RESOURCES,
                                'Energistics', 'EnergisticsMappings', 'UoM-Mappings']
    PRINT_OUTS = False

    def __init__(self):
        self.__simple_mappings = {}
        self.__all_mappings = {}
        files = ['EPSG', 'OpenSpirit', 'POSC', 'RP66_V1', 'RP66_V2']
        folder_path = os.path.join(Constants.SCHEMA_ROOT, *self.ENERGISTICS_MAPPING_PATH)
        all_states = []
        warnings = []
        for file in files:
            js = Utility.load_json(os.path.join(folder_path, f'{file}.json'))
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
            print(f'{len(warnings)} ambiguous mappings:')
            for warning in warnings:
                for mapping in self.__all_mappings[warning]:
                    print(
                        f""""{warning}" --> "{mapping['mapsTo']}" {mapping['namespace']} {mapping['state']}"""
                    )
        if AllEnergisticsMaps.PRINT_OUTS:
            print(f"Accepted mapping qualities: {', '.join(all_states)}")

    def look_up(self, symbol: str, namespace: str) -> Union[str, None]:
        if symbol in self.__simple_mappings:
            for mapping in self.__all_mappings[symbol]:
                if mapping['namespace'] == namespace:
                    return mapping['mapsTo']
        return None


class RootConfiguration(object):
    REL_PATH = [Constants.REFERENCE_VALUES, Constants.REFERENCE_VALUES_RESOURCES,
                'OSDU', 'UnitOfMeasureConfiguration']
    MANIFEST = {
        "kind": "osdu:wks:Manifest:1.0.0",
        Constants.MANIFEST_REF_DATA: []
    }
    DATA_SOURCE = 'Source'
    DATA_SOURCE_FMT = 'Workbook {}; commit SHA {}.'
    COMMIT_DATE = 'CommitDate'

    def __init__(self, path: str, uom: UoM):
        warnings.filterwarnings('ignore', category=UserWarning, module='openpyxl')
        self.path = path
        self.repo = GitRepo()
        self.configurations = {}
        self.uom = uom
        self.wb = openpyxl.load_workbook(filename=path, data_only=True)
        fn = os.path.basename(path)
        self.publication = pathlib.Path(os.path.join(*RootConfiguration.REL_PATH, fn)).as_posix()
        sha = GitRepo.NO_SHA
        self.commit = datetime.datetime.now(datetime.timezone.utc)
        src = 'Not found in GitLab'
        if self.repo:
            try:
                sha, self.commit = self.repo.last_commit(self.publication)
                src = self.DATA_SOURCE_FMT.format(self.publication, sha)
            except TypeError:
                pass
        self.source = src

    def _augment_property_type(self, name: str, cfg: Configuration) -> bool:
        pty = self.uom.property_type.get(name)
        if pty is not None:
            pty_name = pty['Name']
            pty_id = pty[Constants.SYS_ID]
            cfg.property_type = AbstractPropertyType(name=pty_name, property_type_id=f'{pty_id}:')
            return True
        return False

    def _save_manifest(self, records: list):
        manifest = copy.deepcopy(self.MANIFEST)
        manifest[Constants.MANIFEST_REF_DATA] = records
        Utility.save_json(manifest, self.get_path(), sort_keys=False)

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
        self.publication = os.path.join(*RootConfiguration.REL_PATH, 'Shell.xlsx')
        path = os.path.join(Constants.SCHEMA_ROOT, self.publication)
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
        identity = f"Shell-{name.replace(' ', '')}"
        records = [RootConfiguration.manifest_record(identity, uom_cfg, self.source, self.commit)]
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
        print(
            f'\n{n_warnings} out of total {len(self.specification)} configurations did not succeed.\n'
        )
        for name, specs in warnings.items():
            for spec in specs:
                n_qty = spec.get(self.C_UQ)
                p_uom = self.__look_up_unit_symbol(spec.get(self.C_P_UOM))
                d_uom = self.__look_up_unit_symbol(spec.get(self.C_DEFAULT)) if spec.get(
                    self.C_DEFAULT) != 'NA' else p_uom
                print(
                    f'No match {name}: UnitQuantity={spec.get(self.C_UQ)} Default={spec.get(self.C_DEFAULT)} Preferred={spec.get(self.C_P_UOM)}'
                )
                print(
                    f'         {name}: UnitQuantity={str(n_qty)} Default={str(d_uom)} Preferred={str(p_uom)}'
                )

    def __look_up_unit_symbol(self, symbol: str) -> Union[str, None]:
        found = self.uom.unit_of_measure.get(symbol)
        if found is not None:
            return found.get(Constants.SYS_ID)
        for namespace in self.uom.NAMESPACE_PRIORITY:
            found = self.uom.mappings.look_up(symbol, namespace)
            if found is not None:
                return found
        return found

    def __configuration(self, name: str, qty_name: str, default_uni_id: str, preferred_uno_id):
        qty_id = f'{self.uom.unit_quantity.get(qty_name, {}).get(Constants.SYS_ID)}:'
        cfg = self.configurations.get(name)
        if cfg is None:
            cfg = Configuration(name=name, unit_quantity_id=qty_id, preferred_unit_i_ds=[])
        pu = cfg.preferred_unit_i_ds
        pu.append(f'{preferred_uno_id}:')
        cfg.preferred_unit_i_ds = pu
        cfg.default_unit_id = f'{default_uni_id}:'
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
        path = os.path.join(Constants.SCHEMA_ROOT, *RootConfiguration.REL_PATH, 'ExxonMobil.xlsx')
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
            identity = f'ExxonMobil-{us}'
            records.append(RootConfiguration.manifest_record(identity, uom_cfg, self.source, self.commit))
        return records

    def __set_default_units(self, uqs: dict, configurations: list):
        for cfg in configurations:
            if isinstance(cfg, Configuration):
                name = cfg.name
                unit_sym = uqs.get(name)
                if unit_sym is not None:
                    unit_id, qty_id, msg = self.__find_unit(unit_sym)
                    if unit_id is not None:
                        cfg.default_unit_id = f'{unit_id}:'

    def __report_skipped(self):
        skipped_uc = []
        skipped_un = []
        unit_issues = []
        for uc in self.unit_collection:
            name = uc[self.UC_NAME]
            uni_id, uqt_id, msg = self.__find_unit(uc[self.UC_SYM])
            if name not in self.configurations and name not in skipped_uc:
                skipped_uc.append(name)
            uc_us = (
                f'"{name}" "{uc[self.UC_SYM]}"'
                if msg == ''
                else f'"{name}" "{uc[self.UC_SYM]}" Reason: {msg}'
            )
            uni_msg = f'"{uc[self.UC_SYM]}","{msg}"'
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
        path = os.path.join(Constants.SCHEMA_ROOT, *RootConfiguration.REL_PATH, 'ExxonMobilUnitIssues.csv')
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
            cfg = Configuration(
                name=name, unit_quantity_id=f'{qty_id}:', preferred_unit_i_ds=[]
            )
        pu = cfg.preferred_unit_i_ds
        pu.append(f'{uni_id}:')
        cfg.preferred_unit_i_ds = pu
        self._augment_property_type(name, cfg)
        self.configurations[name] = cfg

    def __find_qty(self, qty: str) -> Union[str, None]:
        return next(
            (
                item[self.QTY_ID][Constants.SYS_ID]
                for item in self.qty_and_unit
                if item[self.QTY] == qty and item.get(self.QTY_ID, '') != ''
            ),
            None,
        )

    def __find_unit(self, sym: str) -> Tuple[Union[str, None], Union[str, None], str]:
        msg = 'Unit symbol not found'
        for item in self.qty_and_unit:
            if item[self.USY] == sym:
                if item.get(self.UNIT_ID, '') != '':
                    uq_id = next(
                        (
                            uq[Constants.SYS_ID]
                            for uq in self.uom.unit_quantity.values()
                            if sym in uq.get('MemberUnits', [])
                        ),
                        item[self.UNIT_ID]['UnitQuantityID'][:-1],
                    )
                    return item[self.UNIT_ID][Constants.SYS_ID], uq_id, item[self.MATCH_STATUS]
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
    MANIFEST_PATH = ['ReferenceValues', 'Manifests', 'reference-data', 'LOCAL', 'UnitOfMeasureConfiguration.1.json']

    def __init__(self):
        uom = UoM()
        shl_cfg = ShellConfiguration(uom)
        xom_cfg = ExxonMobilConfiguration(uom)
        records = Utility.load_json(shl_cfg.get_path()).get(Constants.MANIFEST_REF_DATA, [])
        records.extend(Utility.load_json(xom_cfg.get_path()).get(Constants.MANIFEST_REF_DATA, []))
        manifest = copy.deepcopy(RootConfiguration.MANIFEST)
        manifest[Constants.MANIFEST_REF_DATA] = records
        path = os.path.join(Constants.SCHEMA_ROOT, *self.MANIFEST_PATH)
        Utility.save_json(manifest, path,)

    @staticmethod
    def get_commit_date() -> datetime:
        path = os.path.join(Constants.SCHEMA_ROOT, *UoMConfigurations.MANIFEST_PATH)
        min_dt = datetime.datetime.min.replace(tzinfo=pytz.UTC)
        ref_dt = min_dt
        for record in Utility.load_json(path).get(Constants.MANIFEST_REF_DATA, []):
            cd = datetime.datetime.fromisoformat(record.get('data', {}).get('CommitDate', min_dt))
            if cd > ref_dt:
                ref_dt = cd
        return ref_dt


if __name__ == '__main__':
    UoMConfigurations()
