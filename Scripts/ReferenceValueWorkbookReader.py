import os
import html
import datetime
import openpyxl

from Scripts.Utility import Utility
from Scripts.Constants import Constants
from Scripts.ReferenceValueRepoScanner import ReferenceValueRepoScanner
from Scripts.ReferenceValueProposalWorkbook import ReferenceValueProposalWorkbook


class ReferenceValueWorkbookReader(object):
    """given a filepath to a reference value workbook, read the workbook and prepare a in-memory table."""
    DEFAULT_HDR = ['Name', 'AliasName_1', 'AliasNameTypeID_1', 'DefinitionOrganisationID_1',
                   'EffectiveDateTime_1', 'TerminationDateTime_1', 'ID',
                   'InactiveIndicator', 'Description', 'Code', 'Authority', 'Publication', 'Revision', 'Action']
    DEFAULT_PRP = ['Name', 'AliasName', 'AliasNameTypeID', 'DefinitionOrganisationID',
                   'EffectiveDateTime', 'TerminationDateTime', 'ID',
                   'InactiveIndicator', 'Description', 'Code', 'AttributionAuthority', 'AttributionPublication',
                   'AttributionRevision', 'Action']
    COL_SEP = '|'

    def __init__(self, published_proposed_priority: list):
        self.truncated = False
        self.wb = None
        self.scanner = ReferenceValueRepoScanner(published_proposed_priority)
        self.entity = ''
        self.headers = list()
        self.header_set = set()
        self.table = list()
        self.state = ''
        self.governance = ''
        self.manifest_records = list()

    def read_manifest(self, entity: str):
        if entity in self.scanner.manifests:
            self.truncated = False
            self.entity = entity
            file_path = self.scanner.manifests[entity]
            self.state, self.governance = self.scanner.get_state__and_governance_for_entity(entity)
            self.manifest_records = list()
            id_name = '`id` with prefix `namespace:reference-data--{}:`'.format(
                Constants.entity_name_from_entity_version(entity))
            self.headers = [id_name]
            self.header_set = set()
            self.table = list()
            if os.path.isfile(file_path):
                manifest = Utility.load_json(file_path)
                self.manifest_records = manifest.get(Constants.MANIFEST_REF_DATA)
                n = 0
                for manifest_record in self.manifest_records:
                    record = dict()
                    id_code = manifest_record.get(Constants.SYS_ID).split(':', 2)[-1]
                    record[id_name] = id_code
                    for k, v in manifest_record.get(Constants.SYS_DATA, dict()).items():
                        self.__flatten_manifest_record(record, k, v)
                    self.table.append(record)
                    n = n + 1
                    if n > 100:
                        self.truncated = True
                        break

    def __flatten_manifest_record(self, record: dict, key: str, value):
        if isinstance(value, dict):
            for k, v in value.items():
                self.__flatten_manifest_record(record, key + '.' + k, v)
        elif isinstance(value, list):
            for v in value:
                self.__flatten_manifest_record(record, key + '[]', v)
        else:
            if not isinstance(value, str):
                v = str(value)
            else:
                v = value
            v = html.escape(v.replace('\n', ' ')).replace('\\&quot;', '&bsol;&quot;')
            if '[]' in key:
                previous = record.get(key, list())
                previous.append(v)
                record[key] = previous
            else:
                record[key] = v
            if key not in self.headers:
                self.headers.append(key)
            self.header_set.add(key)

    def is_ok(self) -> bool:
        return len(self.headers) > 0 and len(self.table) > 0

    def create_markdown(self) -> list:
        lines = list()
        if self.is_ok():
            last = '\n'
            lines.append('\n# Reference Values for {}\n'.format(self.entity))
            lines.append('* Status: {}'.format(self.state))
            lines.append('* Governance: {}'.format(self.governance))
            lines.extend(self.__add_table_header())
            ref_records = list()
            for item in self.table:
                elements = list()
                for key in self.headers:
                    value = item.get(key)
                    if '[]' in key or isinstance(value, list):  # encoded array elements
                        if isinstance(value, list):
                            value = ', <br>'.join(value)
                        else:
                            value = ', <br>'.join(str(value).split(self.COL_SEP))
                    elif value is not None:
                        value = str(value)
                    else:
                        value = '-'
                    elements.append(value)
                ref_records.append(self.COL_SEP + self.COL_SEP.join(elements) + self.COL_SEP)
            if self.truncated:
                last = '\n**_This reference value type contains more than 100 entries and is therefore ' \
                       'truncated. See the reference-values repository for the complete list._**\n'
            lines.extend(sorted(ref_records))
            lines.append(last)
        return lines

    def __add_table_header(self) -> list:
        lines = ['\n', self.COL_SEP + self.COL_SEP.join(self.headers) + self.COL_SEP]
        sep = ['-----' for _ in range(len(self.headers))]
        lines.append(self.COL_SEP + self.COL_SEP.join(sep) + self.COL_SEP)
        return lines
