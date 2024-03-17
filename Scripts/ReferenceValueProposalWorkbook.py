import json
import os
import openpyxl
from openpyxl.styles import NamedStyle, Font, Border, Side
import warnings
from Scripts.Constants import Constants
from Scripts.Logger import Logger
from Scripts.RelationshipCompositionChaser import RelationshipCompositionChaser
from Scripts.TypeCatalog import TypeCatalog


class ReferenceValueProposalWorkbook(object):
    """Given a reference entity type name/version like XyzType.1.0.0 create an empty reference value
    proposal workbook in the reference-values repo path (via environment REFERENCE_VALUES_REPO)."""
    XLS = Constants.EXCEL_EXTENSION
    NAME = 'Name'
    DESCRIPTION = 'Description'
    CODE = 'Code'
    REVIEW_HDR = ['Action', 'Comment', '(COMPANY: insert comment)', 'State']
    STR_ARRAY = f'{Constants.STRING}[]'
    DEFAULT_HDR = [NAME, 'AliasName_1', 'AliasNameTypeID_1', 'DefinitionOrganisationID_1',
                   'EffectiveDateTime_1', 'TerminationDateTime_1', 'ID',
                   'InactiveIndicator', DESCRIPTION, CODE, 'Authority', 'Publication', 'Revision']
    DEFAULT_TYP = [Constants.STRING, STR_ARRAY, STR_ARRAY, STR_ARRAY,
                   STR_ARRAY, STR_ARRAY, Constants.STRING,
                   Constants.BOOLEAN, Constants.STRING, Constants.STRING, Constants.STRING, Constants.STRING,
                   Constants.STRING]
    DEFAULT_PRP = [NAME, 'AliasName', 'AliasNameTypeID', 'DefinitionOrganisationID',
                   'EffectiveDateTime', 'TerminationDateTime', 'ID',
                   'InactiveIndicator', DESCRIPTION, CODE, 'AttributionAuthority', 'AttributionPublication',
                   'AttributionRevision']
    UNPACK_JSON = 'UNPACK_JSON:'
    __DATA = f'{Constants.SYS_DATA}.'

    def __init__(self, entity: str, overwrite=False):
        self.wb = None
        rcc = RelationshipCompositionChaser.from_entity_name(entity)
        if Constants.REFERENCE_VALUES_REPO is not None and rcc.path is not None and rcc.schema_properties:
            base_name = TypeCatalog.entity_major(rcc.path)
            entity_name = TypeCatalog.extract_name(base_name)
            self.xls_path = self.__get_file_path(base_name, overwrite)
            if os.path.isfile(self.xls_path) and not overwrite:
                print(f'Existing   {self.xls_path}')
                return
            else:
                print(f'Generating {self.xls_path}')
            self.wb = openpyxl.Workbook()
            active = self.wb.sheetnames[0]
            self.ws = self.wb.create_sheet(entity_name, 0)
            self.wb.remove(self.wb[active])
            self.lut = {}
            header = self.__header_style()
            last_col = 0
            self.last_row = 4  # when using add_record, this is where the next row to be populated is
            for i, hdr in enumerate(self.DEFAULT_HDR):
                self.ws.cell(1, i + 1, self.DEFAULT_TYP[i])
                self.ws.cell(3, i + 1, hdr).style = header
                last_col = i
                self.lut[hdr] = i + 1
            for p_path in sorted(rcc.schema_properties.property_list.keys()):
                d_prp = rcc.schema_properties.property_list[p_path]
                if p_path.startswith(self.__DATA) and Constants.EXTENSION_PROPERTIES not in p_path:
                    prp = p_path[5:]
                    rel = d_prp.related_reference_data_type
                    typ = d_prp.value_type
                    if prp not in self.DEFAULT_PRP and not prp.startswith('NameAlias[]'):
                        last_col += 1
                        self.ws.cell(1, last_col + 1, typ)
                        self.ws.cell(2, last_col + 1, rel)
                        self.ws.cell(3, last_col + 1, prp).style = header
                        self.lut[prp] = last_col + 1
            for hdr in self.REVIEW_HDR:
                last_col += 1
                self.ws.cell(1, last_col + 1, 'None')
                self.ws.cell(3, last_col + 1, hdr).style = header
            self.__adjust_column_width()

    @staticmethod
    def __get_file_path(file_root: str, overwrite: bool) -> str:
        wb_name = file_root + Constants.EXCEL_EXTENSION
        xls_path = str(os.path.join(Constants.REFERENCE_VALUES_REPO, 'Authoring', wb_name))
        if overwrite:
            try_path = str(os.path.join(Constants.REFERENCE_VALUES_REPO, 'Published', wb_name))
            if os.path.isfile(try_path):
                xls_path = try_path
        return xls_path

    def __adjust_column_width(self):
        dims = {}
        for row in self.ws.rows:
            for cell in row:
                if cell.value:
                    dims[cell.column_letter] = max((dims.get(cell.column_letter, 0), len(str(cell.value)) + 1))
        for col, value in dims.items():
            self.ws.column_dimensions[col].width = value + 1
        self.ws.freeze_panes = 'B4'

    def __header_style(self) -> NamedStyle:
        header = NamedStyle(name="header_set")
        header.font = Font(bold=True)
        bd = Side(style='thin', color="000000")
        header.border = Border(left=bd, top=bd, right=bd, bottom=bd)
        self.wb.add_named_style(header)
        return header

    def save_wb(self) -> str:
        """save the reference value template workbook if the path is valid and save was successful.
        :returns the workbook path or an empty string on error"""
        if self.wb is not None:
            try:
                self.wb.save(self.xls_path)
                return self.xls_path
            except PermissionError:
                Logger.log_error_or_warning(f'Error: no permission to write {self.xls_path} - file opened in Excel?')
        return ''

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

    @staticmethod
    def get_record_codes(entity_version: str) -> list[str]:
        manifest_key = TypeCatalog.manifest_key(entity_version.replace(Constants.SEPARATOR_UNESCAPED, os.path.sep))
        path = ReferenceValueProposalWorkbook.__get_file_path(manifest_key, overwrite=True)
        if not os.path.isfile(path):
            return []
        warnings.filterwarnings('ignore', category=UserWarning, module='openpyxl')
        wb = openpyxl.load_workbook(filename=path, data_only=True)
        code_col = None
        codes = []
        for sheet in wb.sheetnames:
            for i, row in enumerate(wb[sheet]):
                if code_col is None:
                    for cell in row:
                        if cell.value is not None and cell.value == 'Code':
                            code_col = cell.column
                else:
                    cell = wb[sheet].cell(row=i+1, column=code_col)
                    if cell.value is not None:
                        codes.append(cell.value)
            if code_col is not None:
                break
        return codes
