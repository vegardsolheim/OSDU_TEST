import json
import os
import html
import copy
import pathlib
from typing import Union

from Scripts.Utility import Utility
from Scripts.Constants import Constants
from Scripts.ManifestGenerator import RvConstants
from Scripts.ReferenceValueRepoScanner import ReferenceValueRepoScanner
from Scripts.TypeCatalog import TypeCatalog


class ReferenceValueManifestReader(object):
    """given a filepath to a reference value manifest, read the workbook and prepare an in-memory table."""
    COL_SEP = '|'
    __MAX_NO_BYTES_IN_TBL = 100000
    __MAX_RECORDS_TO_SHOW = 100

    def __init__(self, published_proposed_priority: list):
        self.truncated = False
        self.wb = None
        self.scanner = ReferenceValueRepoScanner(published_proposed_priority)
        self.__manifest_major = ''
        self.entity_name = ''
        self.original_entity = ''
        self.headers = []
        self.table = []
        self.state = ''
        self.governance = ''
        self.manifest_records = []
        self.file_path = ''
        self.report_path = ''
        self.report_kind = ''
        self.manifest_kind = ''
        self.__record_size = 0

    def read_manifest(self, report_path: str, original_entity: str):
        self.report_path = report_path
        self.report_kind = Constants.path_to_kind(report_path)
        self.manifest_kind = TypeCatalog.file_to_kind(report_path.replace('.md', Constants.JSON_EXTENSION))
        self.table.clear()
        self.headers.clear()
        group_type = original_entity.split(Constants.SEPARATOR_UNESCAPED)[0]
        if group_type != Constants.REFERENCE_DATA_GROUP_TYPE:
            return  # irrelevant
        self.__read_manifest_file(original_entity)

    def __read_manifest_file(self, original_entity):
        self.__record_size = 0
        self.truncated = False
        self.__manifest_major = TypeCatalog.manifest_major_for_kind(self.report_kind)
        self.original_entity = original_entity
        self.file_path = self.scanner.manifests.get(self.__manifest_major)
        if not self.file_path:
            return  # no data
        self.state, self.governance = self.scanner.get_state__and_governance_for_entity(self.original_entity)
        self.manifest_records = []
        self.entity_name = Constants.entity_name_from_entity_version(original_entity)
        id_name = f'`id` with prefix `namespace:reference-data--{self.entity_name}:`'
        self.headers = [id_name, 'Code', 'Name', 'NameAlias', 'Description']
        if os.path.isfile(self.file_path):
            manifest = Utility.load_json(self.file_path)
            self.manifest_records = manifest.get(Constants.MANIFEST_REF_DATA)
            n = 0
            for manifest_record in self.manifest_records:
                id_code = manifest_record.get(Constants.SYS_ID).split(':', 2)[-1]
                record = {id_name: id_code}
                if self.entity_name == 'UnitOfMeasureConfiguration':
                    n = self.__uom_configuration_reference_value(manifest_record, record, n)
                elif self.entity_name in ['CoordinateReferenceSystem', 'CoordinateTransformation']:
                    n = self.__geomatics_items(manifest_record, record, n)
                else:
                    n = self.__default_reference_value(manifest_record, record, n)
                if self.truncated:
                    break

    def __default_reference_value(self, manifest_record, record: dict, n: int) -> int:
        for k, v in manifest_record.get(Constants.SYS_DATA, {}).items():
            self.__flatten_manifest_record(record, k, v)
        self.table.append(record)
        self.__record_size += len(json.dumps(record))
        n += 1
        if n >= self.__MAX_RECORDS_TO_SHOW or self.__record_size > self.__MAX_NO_BYTES_IN_TBL:
            self.truncated = True
        return n

    def __geomatics_items(self, manifest_record, record, n) -> int:
        if record.get('Kind', '') in ['geocentric', 'geographic 3D']:  # don't show these, not relevant
            return n
        to_report = ['Code', 'Kind', 'Name', 'CoordinateReferenceSystemType',
                     'CoordinateTransformationType', 'PreferredUsage']
        for k, v in manifest_record.get(Constants.SYS_DATA, {}).items():
            if k in to_report:
                self.__flatten_manifest_record(record, k, v)

        self.table.append(record)
        n += 1
        if n >= self.__MAX_RECORDS_TO_SHOW:
            self.truncated = True
        return n

    def __uom_configuration_reference_value(self, manifest_record, record: dict, n: int) -> int:
        config = 'Configurations'
        for k, v in manifest_record.get(Constants.SYS_DATA, {}).items():
            if k != config:
                self.__flatten_manifest_record(record, k, v)
        proto_record = copy.deepcopy(record)
        i = 0
        for item in manifest_record.get(Constants.SYS_DATA, {}).get(config):
            i_record = copy.deepcopy(proto_record)
            self.__flatten_manifest_record(i_record, config, item)
            self.table.append(i_record)
            n += 1
            i += 1
            if n >= self.__MAX_RECORDS_TO_SHOW:
                self.truncated = True
                break
            if i > 20:
                break
        return n

    def __flatten_manifest_record(self, record: dict, key: str, value):
        if key in [Constants.JOLT_CONFIGURATIONS, Constants.EXPECTED]:
            self.__format_as_json(key, value, record)
        elif isinstance(value, dict):
            self.__format_as_json(key, value, record)
        elif value and isinstance(value, list) and isinstance(value[0], (str, int, float, bool)):
            for v in value:
                self.__flatten_manifest_record(record, f'{key}[]', v)
        elif isinstance(value, list):
            self.__format_as_json(key, value, record)
        else:
            v = value if isinstance(value, str) else str(value)
            v = html.escape(v.replace('\n', ' ').replace('\r', ' ')).replace('\\&quot;', '&bsol;&quot;')
            if '[]' in key:
                previous = record.get(key, [])
                previous.append(v)
                record[key] = previous
            else:
                record[key] = v
            if key not in self.headers:
                self.headers.append(key)

    def __format_as_json(self, key: str, value: Union[list, dict], record: dict):
        record[key] = json.dumps(value, indent=2).replace('\n', '<br>').replace(' ', '&nbsp;')
        if key not in self.headers:
            self.headers.append(key)

    def is_ok(self) -> bool:
        return len(self.headers) > 0 and len(self.table) > 0

    def __note_about_table(self) -> str:
        n_all = len(self.manifest_records)
        if self.__manifest_major.startswith('UnitOfMeasureConfiguration'):
            return f'* The table below shows _flattened_ configuration elements of the first few configurations ' \
                   f'of in total {n_all} configurations.'

        n_shw = len(self.table)
        wrn = '' if n_shw == n_all else '**is truncated** and shows only '
        alr = 'shows all' if n_shw == n_all else f'{n_shw} of total'
        return f"* The table below {wrn}{alr} {n_all} values in the reference-values repository's manifest."

    def __link_to_manifest(self) -> str:
        if not self.manifest_records or not self.file_path:
            return f'* No manifest found for {self.entity_name}'
        rel_path = pathlib.Path(Utility.get_relative_path(self.file_path,
                                                          os.path.dirname(self.report_path))).as_posix()
        link = Constants.ARROW_LINK.format(self.entity_name, rel_path)
        return f'* Link to the full reference value manifest for {link}.'

    def __link_to_reference_value_workbook(self) -> str:
        search_for = f'{self.__manifest_major}{Constants.EXCEL_EXTENSION}'
        if xls := Utility.find_file(
            search_for,
            [Constants.REFERENCE_VALUES, 'Published'],
            Constants.SCHEMA_ROOT,
        ) or Utility.find_file(
            search_for,
            [Constants.REFERENCE_VALUES, *Constants.AUTHORING_FOLDER],
            Constants.SCHEMA_ROOT,
        ):
            rel_path = pathlib.Path(Utility.get_relative_path(xls,
                                                              os.path.dirname(self.report_path))).as_posix()
            link = Constants.ARROW_LINK.format(search_for, rel_path)
            return f'* Link to the reference value workbook for {link}.'
        return ''

    def create_markdown(self) -> list:
        lines = []
        if self.is_ok():
            last = ['']
            lines.extend(['', f'# Reference Values for {self.entity_name}', ''])
            if self.report_kind != self.manifest_kind:
                lines.append(f'* **Note:** The example records refer to a newer schema version `{self.manifest_kind}`.')
            lines.extend((f'* Status: {self.state}', f'* Governance: {self.governance}'))
            if ppdm_gov := RvConstants.is_under_ppdm_governance(self.entity_name):
                lines.extend(ppdm_gov)
            if self.manifest_records:
                lines.append(self.__note_about_table())
            lines.append(self.__link_to_manifest())
            if xls_link := self.__link_to_reference_value_workbook():
                lines.append(xls_link)
            lines.extend(self.__add_table_header())
            ref_records = []
            for item in self.table:
                elements = self.__create_table_cell_strings(item)
                line = self.COL_SEP + self.COL_SEP.join(elements) + self.COL_SEP
                ref_records.append(line.replace('{{NAMESPACE}}:reference-data--', ''))  # declutter
            if self.truncated:
                n = len(ref_records)
                last.extend([f'**_This reference value type contains more than {n} entries and is therefore '
                             f'truncated. See the reference-values repository for the complete list._**', ''])
            lines.extend(sorted(ref_records, key=str.casefold))
            lines.extend(last)
        return lines

    def __create_table_cell_strings(self, item: dict) -> list[str]:
        elements = []
        deprecated = item.get('InactiveIndicator', 'False') == 'True'
        for key in self.headers:
            value = item.get(key)
            if (
                    '[]' in key
                    and isinstance(value, list)
                    or '[]' not in key
                    and isinstance(value, list)
            ):
                value = ', <br>'.join(value)
            elif '[]' in key:
                value = ', <br>'.join(str(value).split(self.COL_SEP))
            elif value is not None:
                value = str(value)
            else:
                value = '-'
            decorator = '' if key == self.headers[0] or not deprecated else Constants.STRIKE
            elements.append(f'{decorator}{value.strip()}{decorator}')
        return elements

    def __add_table_header(self) -> list:
        lines = ['', self.COL_SEP + self.COL_SEP.join(self.headers) + self.COL_SEP]
        sep = ['-----' for _ in range(len(self.headers))]
        lines.append(self.COL_SEP + self.COL_SEP.join(sep) + self.COL_SEP)
        return lines
