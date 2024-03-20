import os
from typing import Union
from openpyxl.workbook import Workbook
from openpyxl.worksheet.table import Table, TableStyleInfo
from openpyxl.utils import get_column_letter
from Scripts.Constants import Constants
from Scripts.Utility import Utility
from Scripts.Logger import Logger
from Scripts.EntityDependencies import EntityDependencies
from Scripts.TypeCatalog import TypeCatalog


class ReferenceValueExamples(object):
    INITIALIZED = False
    EXAMPLE = {}
    UOM = {}
    UQ = {}
    UNITS = {}
    __DEFAULT_HDR = ['List_kind', 'Value_id', 'Value_Name', 'Value_Code']
    __COL_WIDTH = [40, 80, 50, 50]
    MERGED_LISTS = []

    def __init__(self):
        pass  # static

    @staticmethod
    def __controlled_value(ref_value_type: str) -> Union[str, None]:
        look_up = {'AzimuthReferenceType': 'TrueNorth',
                   'OperatingEnvironment': 'Onshore',
                   'CoordinateReferenceSystem': '32021079'}
        return look_up.get(ref_value_type)

    @staticmethod
    def __extract_sample_id(ref_value_type: str, values: list) -> Union[str, None]:
        if not values:
            return None
        deterministic = ReferenceValueExamples.__controlled_value(ref_value_type)
        if deterministic is not None:
            for item in values:
                if item.get(Constants.SYS_DATA, {}).get('Code', '') == deterministic:
                    return ReferenceValueExamples.__treat_id(item)
        for i, item in enumerate(values):
            if not item.get(Constants.SYS_DATA, {}).get(Constants.INACTIVE_INDICATOR, False):
                return ReferenceValueExamples.__treat_id(values[i])
        return ReferenceValueExamples.__treat_id(values[0])  # take the first

    @staticmethod
    def __get_merged_lists():
        if not ReferenceValueExamples.MERGED_LISTS:
            if dependencies := Utility.load_json(str(os.path.join(Constants.REFERENCE_VALUES_REPO,
                                                                  *Constants.MANIFESTS_FOLDER,
                                                                  Constants.REFERENCE_DATA_GROUP_TYPE,
                                                                  Constants.REF_VALUE_INGESTION_SEQUENCE))):
                merged = dependencies.get(Constants.MERGED_MANIFESTS, {})
                for item in merged.values():
                    ml = item.get(Constants.MERGED_MANIFEST)
                    if ml and ml not in ReferenceValueExamples.MERGED_LISTS:
                        ReferenceValueExamples.MERGED_LISTS.append(ml)

    @staticmethod
    def reference_value_inventory():
        if not EntityDependencies.ENTITY_DEPENDENCIES:
            EntityDependencies()
        ReferenceValueExamples.__get_merged_lists()
        all_records = []
        path = str(os.path.join(Constants.SCHEMA_ROOT, Constants.REFERENCE_VALUES,
                                *Constants.MANIFESTS_FOLDER, Constants.REFERENCE_DATA_GROUP_TYPE))
        files = ReferenceValueExamples.__find_manifest_files(path)
        for file in files:
            list_name = os.path.splitext(os.path.basename(file))[0]
            if list_name in ReferenceValueExamples.MERGED_LISTS:
                continue
            if records := ReferenceValueExamples.__scan_one_file(file):
                all_records.extend(records)
        ReferenceValueExamples.__save_workbook(all_records)

    @staticmethod
    def __scan_one_file(file: str) -> list[list[str]]:
        if not file:  # if the expected UnitQuantity.i.j.k.json or UnitOfMeasure.i.j.k.json are not found
            return []  # give up
        records = []
        manifest = Utility.load_json(file)
        kind_cached = ''
        if manifest and Constants.MANIFEST_REF_DATA in manifest:
            items = manifest.get(Constants.MANIFEST_REF_DATA)
            for item in items:
                parts = item.get(Constants.SYS_ID).split(':')
                if len(parts) < 3:
                    continue
                rid = ':'.join(parts[2:])
                kind = item.get(Constants.SYS_KIND)
                if kind != kind_cached:
                    dep = EntityDependencies.dependency_by_kind(kind)
                    deprecated = dep.get(Constants.DEPRECATED, False) if dep else True
                    if deprecated:
                        continue
                    kind_cached = kind
                if item.get(Constants.SYS_DATA, {}).get('InactiveIndicator', False):  # deprecated value
                    continue
                kind = kind.split(Constants.SEPARATOR_UNESCAPED)[-1]
                name = item.get(Constants.SYS_DATA, {}).get('Name', '')
                code = item.get(Constants.SYS_DATA, {}).get('Code', '')
                records.append([kind, rid, name, code])
        return records

    @staticmethod
    def __save_workbook(records: list[list[str]]):
        xls_path = str(os.path.join(Constants.SCHEMA_ROOT, Constants.REFERENCE_VALUES, *Constants.MANIFESTS_FOLDER,
                                    Constants.ALL_REFERENCE_VALUES_WB))
        wb = Workbook()
        active = wb.sheetnames[0]
        ws = wb.create_sheet('OSDU_ReferenceValues', 0)
        wb.remove(wb[active])
        ws.freeze_panes = 'B2'
        row = 1
        for i, hdr in enumerate(ReferenceValueExamples.__DEFAULT_HDR):
            ws.cell(row, i + 1, ReferenceValueExamples.__DEFAULT_HDR[i])
        for record in records:
            row += 1
            for i, cell_value in enumerate(record, 1):  # ,1 to start at 1
                ws.cell(row, i, cell_value)
        rng = f'A1:{get_column_letter(ws.max_column)}{str(ws.max_row)}'
        table = Table(displayName='OSDU_ReferenceValues', ref=rng)
        style = TableStyleInfo(name="TableStyleMedium16", showFirstColumn=False,
                               showLastColumn=False, showRowStripes=True, showColumnStripes=False)
        table.tableStyleInfo = style
        for i, column_width in enumerate(ReferenceValueExamples.__COL_WIDTH, 1):  # ,1 to start at 1
            ws.column_dimensions[get_column_letter(i)].width = column_width
        ws.add_table(table)
        try:
            wb.save(xls_path)
        except PermissionError:
            Logger.log_error_or_warning(
                f'Error: no permission to write {xls_path} - file opened in Excel?')

    @staticmethod
    def initialize():
        if not ReferenceValueExamples.INITIALIZED and Constants.REFERENCE_VALUES_REPO:
            path = str(os.path.join(Constants.SCHEMA_ROOT, Constants.REFERENCE_VALUES,
                                    *Constants.MANIFESTS_FOLDER, Constants.REFERENCE_DATA_GROUP_TYPE))
            files = ReferenceValueExamples.__find_manifest_files(path)
            for file in files:
                ReferenceValueExamples.__parse_one_file(file)
        ReferenceValueExamples.INITIALIZED = True

    @staticmethod
    def reset():
        ReferenceValueExamples.INITIALIZED = False

    @staticmethod
    def __find_manifest_files(path: str) -> list:
        all_files = Utility.find_files(directory_parts=None, root=path, search_expression='*.json')
        uqs = ['']
        ums = ['']
        others = []
        for file in all_files:
            base_name = os.path.basename(file)
            entity_major = TypeCatalog.entity_major(file)
            name = TypeCatalog.extract_name(file)
            if name == 'UnitQuantity':
                if f'{entity_major}{Constants.JSON_EXTENSION}' == base_name:  # e.g. UnitQuantity.1.json
                    uqs[0] = file
                else:
                    uqs.append(file)
            elif name == 'UnitOfMeasure':
                if f'{entity_major}{Constants.JSON_EXTENSION}' == base_name:
                    ums[0] = file  # e.g. UnitOfMeasure.3.json must be first in the list
                elif base_name.startswith(entity_major):
                    ums.append(file)
                else:
                    others.append(file)
            else:
                others.append(file)
        files = uqs  # first UnitQuantity
        files.extend(ums)  # second UnitOfMeasure
        files.extend(others)  # add the rest
        return files

    @staticmethod
    def __treat_id(item: dict) -> str:
        return item.get(Constants.SYS_ID).replace(Constants.MANIFEST_SRN_NAMESPACE,
                                                  Constants.SRN_NAMESPACE_PREFIX)

    @staticmethod
    def __parse_one_file(file: str):
        if not file:  # if the expected UnitQuantity.i.j.k.json or UnitOfMeasure.i.j.k.json are not found
            return  # give up
        et = os.path.basename(file).split('.')[0]
        manifest = Utility.load_json(file)  # this might fail because the file is written by the ManifestGenerator
        if manifest and Constants.MANIFEST_REF_DATA in manifest:
            items = manifest.get(Constants.MANIFEST_REF_DATA)
            for item in items:
                if et not in ReferenceValueExamples.EXAMPLE:
                    ReferenceValueExamples.EXAMPLE[et] = {}
                if et not in ['UnitOfMeasure', 'UnitQuantity']:
                    iid = ReferenceValueExamples.__extract_sample_id(et, items)
                    if iid is not None:
                        ReferenceValueExamples.EXAMPLE[et]['default'] = iid
                    break
                elif et == 'UnitQuantity':
                    iid = ReferenceValueExamples.__treat_id(item)
                    ReferenceValueExamples.__built_uq_references(et, item, iid)
            if et == 'UnitOfMeasure':
                ReferenceValueExamples.__built_uom_references(items)

    @staticmethod
    def __built_uq_references(et: str, item: dict, iid: str):
        if et == 'UnitQuantity':
            code = item.get(Constants.SYS_DATA, {}).get('Code', 'Error')
            if 'default' not in ReferenceValueExamples.EXAMPLE[et] and code == 'length':
                ReferenceValueExamples.EXAMPLE[et]['default'] = iid
            dim = item.get(Constants.SYS_DATA, {}).get('UnitDimension')
            uqs = ReferenceValueExamples.UQ.get(dim, {})
            name = item.get(Constants.SYS_DATA, {}).get('Name', 'Error')
            unit_name = item.get(Constants.SYS_DATA, {}).get('BaseForConversion')
            if name not in uqs and unit_name is not None:
                uqs[name] = unit_name
                uqs[code] = unit_name
                if 'USD' in code:
                    base_code = code.replace('USD', 'CURRENCY')  # pseudo base UnitQuantity
                    uqs[base_code] = unit_name  # default to USD currency
                    base_code = name.replace('USD', 'CURRENCY')  # pseudo base UnitQuantity
                    uqs[base_code] = unit_name  # default to USD currency
                    uqs[dim] = unit_name  # default to USD currency
            ReferenceValueExamples.UQ[dim] = uqs

    @staticmethod
    def __built_uom_references(items: list):
        et = 'UnitOfMeasure'
        for dim, uqs in ReferenceValueExamples.UQ.items():
            for uq, unit_code in uqs.items():
                for item in items:
                    code = item.get(Constants.SYS_DATA, {}).get('Code')
                    iid = item.get(Constants.SYS_ID).replace(Constants.MANIFEST_SRN_NAMESPACE,
                                                             Constants.SRN_NAMESPACE_PREFIX)
                    pr = item.get(Constants.SYS_DATA, {}).get('PersistableReference')
                    meta = {Constants.SYS_ID: iid, 'persistableReference': pr, 'name': code}
                    ReferenceValueExamples.UNITS[code] = meta
                    if code == unit_code:
                        ReferenceValueExamples.UOM[uq] = meta
                        if 'default' not in ReferenceValueExamples.EXAMPLE[et] and uq == 'length':
                            ReferenceValueExamples.EXAMPLE[et]['default'] = iid


if __name__ == '__main__':
    ReferenceValueExamples.reference_value_inventory()
