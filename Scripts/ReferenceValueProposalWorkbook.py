import json
import os
import openpyxl
from openpyxl.styles import NamedStyle, Font, Border, Side

from Scripts.Constants import Constants
from Scripts.Logger import Logger
from Scripts.ExtractPropertyList import ExtractPropertyList


class ReferenceValueProposalWorkbook(object):
    """Given a reference entity type name/version like XyzType.1.0.0 create an empty reference value
    proposal workbook in the reference-values repo path (via environment REFERENCE_VALUES_REPO)."""
    XLS = Constants.EXCEL_EXTENSION
    NAME = 'Name'
    DESCRIPTION = 'Description'
    CODE = 'Code'
    REVIEW_HDR = ['Action', 'Comment', '(COMPANY: insert comment)', 'State']
    DEFAULT_HDR = [NAME, 'AliasName_1', 'AliasNameTypeID_1', 'DefinitionOrganisationID_1',
                   'EffectiveDateTime_1', 'TerminationDateTime_1', 'ID',
                   'InactiveIndicator', DESCRIPTION, CODE, 'Authority', 'Publication', 'Revision']
    DEFAULT_PRP = [NAME, 'AliasName', 'AliasNameTypeID', 'DefinitionOrganisationID',
                   'EffectiveDateTime', 'TerminationDateTime', 'ID',
                   'InactiveIndicator', DESCRIPTION, CODE, 'AttributionAuthority', 'AttributionPublication',
                   'AttributionRevision']
    UNPACK_JSON = 'UNPACK_JSON:'

    def __init__(self, entity: str, overwrite=False):
        self.wb = None
        pl = ExtractPropertyList(entity)
        data_prp = pl.property_data_list()
        if Constants.REFERENCE_VALUES_REPO is not None and pl.path is not None and len(data_prp) > 0:
            file_root = os.path.splitext(os.path.basename(pl.path))[0]
            entity_name = file_root.split('.')[0]
            self.xls_path = os.path.join(Constants.REFERENCE_VALUES_REPO, 'Authoring', file_root + self.XLS)
            if overwrite:
                try_path = os.path.join(Constants.REFERENCE_VALUES_REPO, 'Published', file_root + self.XLS)
                if os.path.isfile(try_path):
                    self.xls_path = try_path
            if os.path.isfile(self.xls_path) and not overwrite:
                print('Existing   {}'.format(self.xls_path))
                return
            else:
                print('Generating {}'.format(self.xls_path))
            self.wb = openpyxl.Workbook()
            active = self.wb.sheetnames[0]
            self.ws = self.wb.create_sheet(entity_name, 0)
            self.wb.remove(self.wb[active])
            self.lut = {}
            header = self.__header_style()
            last_col = 0
            self.last_row = 2  # when using add_record, this is where the next row to be populated is
            for i, hdr in enumerate(self.DEFAULT_HDR):
                self.ws.cell(1, i + 1, hdr).style = header
                last_col = i
                self.lut[hdr] = i + 1
            for d_prp in data_prp:
                prp = d_prp.split('.', 1)[-1]
                if prp not in self.DEFAULT_PRP and not prp.startswith('NameAlias[]'):
                    last_col += 1
                    self.ws.cell(1, last_col + 1, prp).style = header
                    self.lut[prp] = last_col + 1
            for hdr in self.REVIEW_HDR:
                last_col += 1
                self.ws.cell(1, last_col + 1, hdr).style = header
            self.__adjust_column_width()

    def __adjust_column_width(self):
        dims = {}
        for row in self.ws.rows:
            for cell in row:
                if cell.value:
                    dims[cell.column_letter] = max((dims.get(cell.column_letter, 0), len(str(cell.value)) + 1))
        for col, value in dims.items():
            self.ws.column_dimensions[col].width = value + 1
        self.ws.freeze_panes = 'B2'

    def __header_style(self) -> NamedStyle:
        header = NamedStyle(name="header_set")
        header.font = Font(bold=True)
        bd = Side(style='thin', color="000000")
        header.border = Border(left=bd, top=bd, right=bd, bottom=bd)
        self.wb.add_named_style(header)
        return header

    def save_wb(self):
        if self.wb is not None:
            try:
                self.wb.save(self.xls_path)
            except PermissionError:
                Logger.log_error_or_warning(
                    'Error: no permission to write {} - file opened in Excel?'.format(self.xls_path))

    def add_record(self, code: str, name: str, description: str, data_block: dict):
        if self.wb is not None:
            add_row = False
            if col := self.lut.get(self.CODE):
                self.ws.cell(self.last_row, col, code)
                add_row = True
            if col := self.lut.get(self.NAME):
                self.ws.cell(self.last_row, col, name)
                add_row = True
            if col := self.lut.get(self.DESCRIPTION):
                self.ws.cell(self.last_row, col, description)
                add_row = True
            if add_row:
                self.__add_data_block_content(data_block)
                self.last_row += 1

    def __add_data_block_content(self, data_block: dict):
        for key, value in data_block.items():
            column_name = f'{key}[]' if isinstance(value, list) else key
            if col := self.lut.get(column_name):
                if isinstance(value, (list, dict)):
                    try:
                        cell_value = json.dumps(value)
                        if isinstance(value, dict):
                            cell_value = f'{self.UNPACK_JSON}{cell_value}'
                    except json.decoder.JSONDecodeError:
                        cell_value = value
                else:
                    cell_value = value
                self.ws.cell(self.last_row, col, cell_value)
