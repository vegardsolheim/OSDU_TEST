import os
import html
import openpyxl

from Scripts.ReferenceValueRepoScanner import ReferenceValueRepoScanner
from Scripts.ReferenceValueProposalWorkbook import ReferenceValueProposalWorkbook


class ReferenceValueWorkbookReader(object):
    """given a filepath to a reference value workbook, read the workbook and prepare a in-memory table."""
    COL_SEP = '|'

    def __init__(self, published_proposed_priority: list):
        self.wb = None
        self.scanner = ReferenceValueRepoScanner(published_proposed_priority)
        self.entity = ''
        self.headers = list()
        self.header_set = set()
        self.table = list()
        self.state = ''

    def read_by_entity_name(self, entity: str):
        self.header_set.clear()
        self.table.clear()
        file_path = self.scanner.find_reference_value_workbook(entity)
        if os.path.isfile(file_path):
            self.read_by_file_path(file_path)

    def read_by_file_path(self, file_path: str):
        self.wb = openpyxl.load_workbook(filename=file_path, data_only=True)
        self.entity = os.path.splitext(os.path.basename(file_path))[0]
        self.state = os.path.basename(os.path.dirname(file_path))
        self.headers = list()
        self.header_set = set()
        self.table = list()
        look_up = dict()
        for i, row in enumerate(self.wb.active):
            if i == 0:
                self.__create_columns_look_up(look_up, row)
            else:
                record = dict()
                for cell in row:
                    if cell.value is not None:
                        col_name = look_up[cell.column].strip()
                        self.header_set.add(col_name)
                        record[col_name] = html.escape(str(cell.value).replace('\n', ' '))
                if len(record) > 0:
                    self.table.append(record)

    def is_ok(self) -> bool:
        return len(self.header_set) > 0 and len(self.table) > 0

    def create_markdown(self) -> list:
        lines = list()
        if self.is_ok():
            last = '\n'
            n = 0
            lines.append('\n# Reference Values for {}\n'.format(self.entity))
            lines.append('\nStatus: {}'.format(self.state))
            lines.extend(self.__add_table_header())
            ref_records = list()
            for item in self.table:
                elements = list()
                for key in self.headers:
                    value = item.get(key, '-')
                    if '[]' in key or self.COL_SEP in value:  # these are encoded array elements
                        value = ', '.join(value.split(self.COL_SEP))
                    elements.append(value)
                ref_records.append(self.COL_SEP + self.COL_SEP.join(elements) + self.COL_SEP)
                n += 1
                if n > 100:
                    last = '\n**_This reference value type contains more than 100 entries and is therefore ' \
                           'truncated. See the reference-values repository for the complete list._**\n'
                    break
            lines.extend(sorted(ref_records))
            lines.append(last)
        return lines

    def __add_table_header(self) -> list:
        for hdr in ReferenceValueProposalWorkbook.DEFAULT_PRP:
            if hdr in self.header_set:
                self.headers.append(hdr)
        for hdr in sorted(self.header_set):
            if hdr not in self.headers:
                self.headers.append(hdr)
        lines = ['\n', self.COL_SEP + self.COL_SEP.join(self.headers) + self.COL_SEP]
        sep = ['-----' for _ in range(len(self.headers))]
        lines.append(self.COL_SEP + self.COL_SEP.join(sep) + self.COL_SEP)
        return lines

    @staticmethod
    def __create_columns_look_up(look_up: dict, row: tuple):
        for cell in row:
            if cell.value is not None:
                value = cell.value
                if value in ReferenceValueProposalWorkbook.DEFAULT_HDR:
                    i = ReferenceValueProposalWorkbook.DEFAULT_HDR.index(cell.value)
                    value = ReferenceValueProposalWorkbook.DEFAULT_PRP[i]
                look_up[value] = cell.column
                look_up[cell.column] = value
