import xlsxwriter
# noinspection PyPep8Naming
import xlsxwriter.worksheet as WS
import xlsxwriter.utility as xls_utility
from Scripts.Constants import Constants
from Scripts.ProposalConstants import ProposalConstants as Pc
from Scripts.ProposalGeneratorConstants import ProposalGeneratorConstants as Pgc
from Scripts.VirtualProperties import VirtualProperties
from Scripts.IncludedSchemaFragments import IncludedSchemaFragments


class OsduProposalTemplate(object):
    SELECT_Y_N = 'Select Y or N.'
    INVALID_CHOICE = 'Invalid choice!'
    T_HDR_NAM = 't_hdr_nam'
    T_HDR_FMT = 'ty_hdr_fmt'
    R_HDR_NAM = 'r_hdr_nam'
    R_HDR_FMT = 'r_hdr_fmt'
    R_HDR_TIT = 'r_hdr_tit'
    R_REC_FMT = 'r_rec_fmt'
    T_XPR = 't_expression'
    R_XPR = 'r_expression'
    LAST_ROW = 'last_row'
    SHEET = 'sheet'
    RECORDS = 'records'
    ACTIONS = ['Add', 'Update', 'Remove', 'Move', 'No Change']
    STATES = ['Accepted', 'Rejected', 'Deferred', 'Pending']
    UPDATE = ACTIONS[1]
    NO_CHANGE = ACTIONS[4]
    ACCEPTED = STATES[0]
    PENDING = STATES[3]
    DERIVED_C_NO = 25  # this is column Z, where the formula should be in the cell instead of the value
    ADDITIONAL_EMPTY_ROWS = 100

    def __init__(self, path: str, status='Pending'):
        self.status = status
        self.start_row = 4
        self.min_col = 100
        self.max_col = 0
        self.sheets = {}
        self.path = path
        self.wb = xlsxwriter.Workbook(filename=path)
        self.validation = self.wb.add_worksheet(name='Validation')
        self.__make_formats()
        self.headers = self.__header_names_and_formats()
        for item in self.headers.values():
            self.min_col = min(self.min_col, item['no'])
            self.max_col = max(self.max_col, item['no'])
        self.__make_named_ranges()

    def __make_formats(self):
        self.bold = self.wb.add_format({'bold': True})
        self.ty_hdr_fmt = self.wb.add_format({'bold': True, 'bg_color': '#d9d9d9', 'border': 1, 'text_wrap': True})
        self.r_hdr_blu = self.wb.add_format({'bold': True, 'bg_color': '#ddebf7', 'border': 1})
        self.r_hdr_grn = self.wb.add_format({'bold': True, 'bg_color': '#e2efda', 'border': 1})
        self.r_hdr_red = self.wb.add_format({'bold': True, 'bg_color': '#ffcccc', 'border': 1})
        self.r_hdr_lrd = self.wb.add_format({'bold': True, 'bg_color': '#fce4d6', 'border': 1})
        self.r_hdr_yel = self.wb.add_format({'bold': True, 'bg_color': '#fff2cc', 'border': 1})
        self.r_row_std = self.wb.add_format({'bold': False, 'bg_color': '#ffffff', 'border': 1, 'text_wrap': True})
        self.r_row_gry = self.wb.add_format({'bold': False, 'bg_color': '#e8e8e8', 'border': 1})
        self.r_row_sta = self.wb.add_format({'bold': False, 'bg_color': '#f0e8e8', 'border': 1})

    def __set_header_validations(self, ws: WS.Worksheet, is_main_sheet: bool):
        row = 1
        col = self.__look_up_header_column_no('Group Type')
        cell = xls_utility.xl_rowcol_to_cell(row, col)
        ws.data_validation(cell, {'validate': 'list',
                                  'input_title': 'Group Type:',
                                  'source': '=GroupType',
                                  'error_type': 'stop',
                                  'error_title': 'Invalid Group Type!',
                                  'error_message': 'Group Type is not in list.',
                                  'input_message': 'Specify OSDU group-type for this structure: use '
                                                   'nested/nested-allOf for nested structures or OSDU group-type '
                                                   'for main types.'})
        col = self.__look_up_header_column_no('Governance Model')
        cell = xls_utility.xl_rowcol_to_cell(row, col)
        formula = '=IF(E2="reference-data",Governance,)'
        ws.data_validation(cell, {'validate': 'list',
                                  'input_title': 'Governance Model:',
                                  'source': formula,
                                  'error_type': 'stop',
                                  'error_title': 'Invalid Governance Model!',
                                  'error_message': 'Governance Model is not in list.',
                                  'input_message': 'Applies only to group-type reference-data.'})
        'Add valid, registered Organisation IDs, separated by a vertical line |.'
        col = self.__look_up_header_column_no('Governance Authorities')
        cell = xls_utility.xl_rowcol_to_cell(row, col)
        ws.data_validation(cell, {'validate': 'custom',
                                  'input_title': 'Governance Authorities:',
                                  'source': 'TRUE',
                                  'error_type': 'information',
                                  'input_message': 'Add valid, registered Organisation IDs, '
                                                   'separated by a vertical line |.'})
        col = self.__look_up_header_column_no('Supported File Formats')
        cell = xls_utility.xl_rowcol_to_cell(row, col)
        ws.data_validation(cell, {'validate': 'custom',
                                  'input_title': 'Supported File Formats:',
                                  'source': 'TRUE',
                                  'error_type': 'information',
                                  'input_message': 'Add valid, registered file formats (e.g. LAS-2|LAS-3) '
                                                   'separated by a vertical line |. Only relevant '
                                                   'for work-product-component group-types.'})

        # Add validation for Schema Namespace
        col = self.__look_up_header_column_no('Schema Namespace')
        cell = xls_utility.xl_rowcol_to_cell(row, col)
        ws.data_validation(cell, {'validate': 'list',
                                  'input_title': 'Schema Namespace:',
                                  'source': '=SchemaNamespace',
                                  'error_type': 'warning',
                                  'error_title': 'Custom Schema Namespace',
                                  'error_message': 'You are using a custom namespace not in the predefined list. This is allowed but please ensure it follows the correct format (e.g., company:wks).',
                                  'input_message': 'Select from predefined namespaces or enter a custom one (e.g., osdu:wks, mining:wks, company:wks, etc.)'})

        col = self.__look_up_record_column_no('Action')
        cell = xls_utility.xl_rowcol_to_cell(row, col)
        ws.data_validation(cell, {'validate': 'list',
                                  'input_title': 'Action',
                                  'source': '=Action',
                                  'error_title': self.INVALID_CHOICE,
                                  'error_message': 'Action not in list.'})
        col = self.__look_up_record_column_no('Priority')
        cell = xls_utility.xl_rowcol_to_cell(row, col)
        ws.data_validation(cell, {'validate': 'list',
                                  'input_title': 'Priority',
                                  'source': '=Priority',
                                  'error_title': self.INVALID_CHOICE,
                                  'error_message': 'Priority not in list.'})
        col = self.__look_up_record_column_no('State')
        cell = xls_utility.xl_rowcol_to_cell(row, col)
        ws.data_validation(cell, {'validate': 'list',
                                  'input_title': 'Review State',
                                  'source': '=State',
                                  'error_title': self.INVALID_CHOICE,
                                  'error_message': 'State not in list.'})
        if is_main_sheet:
            col = self.__look_up_header_column_no(Pgc.HDR_SSK)
            cell = xls_utility.xl_rowcol_to_cell(row, col)
            ws.data_validation(cell, {'validate': 'custom',
                                      'input_title': f'{Pgc.HDR_SSK}:',
                                      'source': 'TRUE',
                                      'error_type': 'information',
                                      'input_message': 'Only required for renamed entities or entities, which changed '
                                                       'group-type. Enter the full kind, which is superseded by this '
                                                       'new proposal, for example '
                                                       'osdu:wks:group-type--EntityName:1.2.3'})

    @staticmethod
    def __set_column_widths(ws: WS.Worksheet):
        ws.set_column('A:A', 10)
        ws.set_column('B:C', 30)
        ws.set_column('D:D', 40)
        ws.set_column('E:P', 25)
        ws.set_column('Q:U', 10)
        ws.set_column('V:V', 30)
        ws.set_column('W:W', 10)
        ws.set_column('X:X', 30)
        ws.set_column('Y:Y', 10)
        ws.set_column('Z:AM', 25)

    def __set_property_validations(self, ws: WS.Worksheet):
        col = self.__look_up_record_column_no('Type')
        nr = 2 * self.ADDITIONAL_EMPTY_ROWS  # to be safe
        sr = 4
        ws.data_validation(sr, col, sr + nr, col, {'validate': 'list',
                                                   'input_title': 'Select a Property Type:',
                                                   'source': '=Type',
                                                   'error_title': 'Invalid Property Type!',
                                                   'error_message': 'Property type is not in list.'})
        col = self.__look_up_record_column_no('Frame of Reference')
        ws.data_validation(sr, col, sr + nr, col, {'validate': 'list',
                                                   'input_title': 'Select a FoR Style:',
                                                   'source': '=FoR',
                                                   'error_type': 'warning',
                                                   'error_title': 'Special FoR Style!',
                                                   'error_message': 'Frame of Reference style is not in list. Check '
                                                                    'that the referenced UnitQuantity or PropertyName '
                                                                    'exist. The workbook does not validate this.',
                                                   'input_message': 'Allowed are additional instructions with colon : '
                                                                    'separator after the following keywords: UOM'
                                                                    'or UOM:<UnitQuantity>'
                                                                    'or UOM_via_property:<PropertyName> or CRS'
                                                                    'or DateTime or AzimuthReference or <empty>'})
        col = self.__look_up_record_column_no('Example')
        ws.data_validation(sr, col, sr + nr, col, {'validate': 'custom',
                                                   'input_title': 'Example Hints:',
                                                   'source': 'TRUE',
                                                   'error_type': 'warning',
                                                   'error_title': 'Example variants',
                                                   'input_message': 'Allowed are simple example values, '
                                                                    'JSON structures containing schema-matching '
                                                                    'examples, and regular expression matching '
                                                                    'patterns enclosed as JSON; e.g.'
                                                                    '{"pattern": "^regex-pattern$",'
                                                                    '"example": "example value"}'})
        col = self.__look_up_record_column_no('RO Group Type')
        ws.data_validation(sr, col, sr + nr, col, {'validate': 'list',
                                                   'input_title': 'Select a group-type:',
                                                   'source': '=ROGroupType',
                                                   'error_title': 'Invalid group-type!',
                                                   'error_message': 'Related object group-type is not in list.'})
        col = self.__look_up_record_column_no('Is Required?')
        ws.data_validation(sr, col, sr + nr, col, {'validate': 'list',
                                                   'input_title': 'Is property mandatory?',
                                                   'source': ['Y', 'N'],
                                                   'error_title': self.INVALID_CHOICE,
                                                   'error_message': self.SELECT_Y_N})
        col = self.__look_up_record_column_no('Is Derived?')
        ws.data_validation(sr, col, sr + nr, col, {'validate': 'list',
                                                   'input_title': 'Is property derived?',
                                                   'error_type': 'warning',
                                                   'source': ['N', 'Y:which-relationID:which-property'],
                                                   'error_title': 'Check your choice',
                                                   'input_message': 'Default N - or Y:which-relationID:which-property '
                                                                    'indicating the source property holding the '
                                                                    'which-relationID to the target object to extract '
                                                                    'the which-property name.',
                                                   'error_message': 'N or Y:which-entity:which-property to derive from'}
                           )
        for i in range(sr, sr + nr + 1):
            formula = (f'=IF(AND(E{i + 1}="array",'
                       f'OR(F{i + 1}="object",F{i + 1}="array(integer)",'
                       f'F{i + 1}="array(number)",F{i + 1}="array(string)")),IndexerHints,YesNo)')
            cell = f'S{i + 1}'
            ws.data_validation(cell, {'validate': 'list',
                                      'input_title': 'Is property indexed?',
                                      'source': formula,
                                      'error_type': 'warning',
                                      'error_title': 'Unexpected, please check',
                                      'error_message': 'Unexpected choice'})
        for i in range(sr, sr + nr + 1):
            formula = f'=IF(E{i + 1}="string",Format,IF(E{i + 1}="array",ArrayTypeInFormat,))'

            cell = f'F{i + 1}'
            ws.data_validation(cell, {'validate': 'list',
                                      'input_title': 'Select a format:',
                                      'source': formula,
                                      'error_title': 'Invalid format!',
                                      'error_message': 'Format type is not in list.',
                                      'error_type': 'stop'})
        col = self.__look_up_record_column_no('Action')
        ws.data_validation(sr, col, sr + nr, col, {'validate': 'list',
                                                   'input_title': 'Action',
                                                   'source': '=Action',
                                                   'error_title': self.INVALID_CHOICE,
                                                   'error_message': 'Action not in list.'})
        col = self.__look_up_record_column_no('Priority')
        ws.data_validation(sr, col, sr + nr, col, {'validate': 'list',
                                                   'input_title': 'Priority',
                                                   'source': '=Priority',
                                                   'error_title': self.INVALID_CHOICE,
                                                   'error_message': 'Priority not in list.'})
        col = self.__look_up_record_column_no('State')
        ws.data_validation(sr, col, sr + nr, col, {'validate': 'list',
                                                   'input_title': 'Review State',
                                                   'source': '=State',
                                                   'error_title': self.INVALID_CHOICE,
                                                   'error_message': 'State not in list.'})

    def __look_up_record_column_no(self, name: str) -> int:
        for item in self.headers.values():
            if item.get(self.R_HDR_NAM, '') == name:
                return item.get('no', -1)

    def __look_up_header_column_no(self, name: str) -> int:
        for item in self.headers.values():
            if item.get(self.T_HDR_NAM, '') == name:
                return item.get('no', -1)

    def add_main_sheet(self, entity_prp: dict) -> WS.Worksheet:
        sheet_name = entity_prp.get(Pgc.HDR_VER, 'NoVersion')
        ws = self.wb.add_worksheet(name=sheet_name)
        self.__set_up_sheet(entity_prp, ws, sheet_name, True)
        ws.activate()
        return ws

    def add_nested_sheet(self, entity_prp: dict) -> WS.Worksheet:
        sheet_name = entity_prp.get(Pgc.HDR_NAM, 'NoName')
        ws = self.wb.add_worksheet(name=sheet_name)
        self.__set_up_sheet(entity_prp, ws, sheet_name, False)
        return ws

    def __set_up_sheet(self, entity_prp, ws: WS, sheet_name: str, is_main_sheet: bool):
        self.sheets[sheet_name] = {self.SHEET: ws, self.RECORDS: [], self.LAST_ROW: self.start_row}

        for key, item in self.headers.items():
            if not is_main_sheet and item[self.T_HDR_NAM] == Pgc.HDR_SSK:
                continue
            c_no = item['no']
            ws.write(0, c_no, item[self.T_HDR_NAM], item[self.T_HDR_FMT])
            v = None if c_no >= self.DERIVED_C_NO else entity_prp.get(item[self.T_HDR_NAM])
            if v is None:
                v = item.get(self.T_XPR, '')
            elif isinstance(v, list):
                v = '|'.join(v)
            ws.write(1, c_no, v, item[self.T_HDR_FMT])
            ws.write(2, c_no, item.get(self.R_HDR_TIT, ''), item[self.R_HDR_FMT])
            ws.write(3, c_no, item[self.R_HDR_NAM], item[self.R_HDR_FMT])
        ws.freeze_panes(4, 5)  # keep the description and type visible
        self.__set_header_validations(ws, is_main_sheet)
        self.__set_property_validations(ws)
        self.__set_column_widths(ws)
        col = self.__look_up_record_column_no(Pgc.REC_STS)
        ws.write(1, col, self.status, self.ty_hdr_fmt)

    def __make_named_ranges(self):
        named_ranges = {
            'Action': {'options': self.ACTIONS, 'column': 0},
            'Priority': {'options': ['High', 'Medium', 'Low'], 'column': 2},
            'State': {'options': self.STATES, 'column': 4},
            'GroupType': {'options': Pgc.GROUP_TYPES, 'column': 6},
            'Type': {'options': ['array', 'boolean', 'integer', 'number', 'object', 'string', 'None',
                                 'object/patternProperties', 'object/additionalProperties'], 'column': 8},
            'TypeFormat': {'options': ['array', 'na', 'na', 'na', 'na', 'string', 'na'], 'column': 8, 'num_column': 2},
            'Format': {
                'options': ['n/a', 'object', 'items', 'string', 'number', 'int64', 'integer', 'boolean', 'date-time',
                            'date', 'time', 'email', 'idn-email', 'hostname', 'idn-hostname', 'ipv4', 'ipv6', 'uri',
                            'uri-reference', 'iri', 'iri-reference', 'uri-template', 'json-pointer',
                            'relative-json-pointer', 'regex'], 'column': 11},
            'ROGroupType': {'options': ['nested', 'abstract', 'master-data', 'reference-data', 'work-product-component',
                                        'dataset', Constants.MIXED_GROUP_TYPES, '*', 'nested-allOf'], 'column': 13},
            'FoR': {'options': ['UOM', 'UOM:<UnitQuantity>', 'UOM_via_property:<PropertyName>', 'CRS', 'DateTime',
                                'AzimuthReference'], 'column': 15},
            'Governance': {'options': ['Fixed', 'Open', 'Local'], 'column': 17},
            'SchemaNamespace': {'options': ['osdu:wks', 'mining:wks', 'energistics:wks', 'opf:wks', 'custom:wks'],
                                'column': 19},
            'IndexerHints': {'options': ['Y', '{"type":"object"}', '{"type":"nested"}', '{"type":"flattened"}'],
                             'column': 21},
            'YesNo': {'options': ['Y'], 'column': 23},
            'ArrayTypeInFormat': {
                'options': ['boolean', 'integer', 'number', 'object', 'string', 'None',
                            'array(integer)', 'array(number)', 'array(string)'],
                'column': 25}
        }
        for name, definition in named_ranges.items():
            col = definition.get('column', 0)
            n_c = definition.get('num_column', 1)
            ops = definition.get('options', [])
            t_c = col + n_c - 1
            self.validation.write(0, t_c, name, self.bold)
            self.validation.write_column(1, t_c, ops)
            xls_utility.xl_rowcol_to_cell(1, 0)
            rng = f'=Validation!{xls_utility.xl_range_abs(1, col, 1 + len(ops) - 1, t_c)}'
            self.wb.define_name(name, rng)

    def set_auto_filters_and_add_empty_records(self):
        for item in self.sheets.values():
            last_row = item.get(self.LAST_ROW, self.ADDITIONAL_EMPTY_ROWS)
            empty = -1 if len(item.get(self.RECORDS, [])) == 0 else 0  # this is weird, subtract one if empty sheet
            if sheet := item.get(self.SHEET):
                last_row = self.add_empty_records_to_sheet(sheet, last_row - 3 + empty)
                sheet.autofilter(self.start_row - 1, self.min_col, last_row, self.max_col)

    def __header_names_and_formats(self) -> dict:
        return {
            "A": {
                "no": 0,
                self.T_HDR_NAM: "Version",
                self.T_HDR_FMT: self.ty_hdr_fmt,
                self.R_HDR_NAM: "No",
                self.R_HDR_FMT: self.ty_hdr_fmt,
                self.T_XPR: None,
            },
            "B": {
                "no": 1,
                self.T_HDR_NAM: "Object Name",
                self.T_HDR_FMT: self.ty_hdr_fmt,
                self.R_HDR_TIT: "Properties",
                self.R_HDR_NAM: "Name",
                self.R_HDR_FMT: self.r_hdr_blu,
                self.T_XPR: None,
            },
            "C": {
                "no": 2,
                self.T_HDR_NAM: "Title",
                self.T_HDR_FMT: self.ty_hdr_fmt,
                self.R_HDR_NAM: "Title",
                self.R_HDR_FMT: self.r_hdr_blu,
                self.T_XPR: None,
            },
            "D": {
                "no": 3,
                self.T_HDR_NAM: "Description",
                self.T_HDR_FMT: self.ty_hdr_fmt,
                self.R_HDR_NAM: "Description",
                self.R_HDR_FMT: self.r_hdr_blu,
                self.T_XPR: None,
            },
            "E": {
                "no": 4,
                self.T_HDR_NAM: "Group Type",
                self.T_HDR_FMT: self.ty_hdr_fmt,
                self.R_HDR_NAM: "Type",
                self.R_HDR_FMT: self.r_hdr_blu,
                self.T_XPR: None,
                self.R_REC_FMT: self.r_row_gry,
            },
            "F": {
                "no": 5,
                self.T_HDR_NAM: "Governance Model",
                self.T_HDR_FMT: self.ty_hdr_fmt,
                self.R_HDR_NAM: "Format",
                self.R_HDR_FMT: self.r_hdr_blu,
                self.T_XPR: None,
                self.R_REC_FMT: self.r_row_gry,
            },
            "G": {
                "no": 6,
                self.T_HDR_NAM: "Governance Authorities",
                self.T_HDR_FMT: self.ty_hdr_fmt,
                self.R_HDR_NAM: "Frame of Reference",
                self.R_HDR_FMT: self.r_hdr_blu,
                self.T_XPR: None,
                self.R_REC_FMT: self.r_row_gry,
            },
            "H": {
                "no": 7,
                self.T_HDR_NAM: "Supported File Formats",
                self.T_HDR_FMT: self.ty_hdr_fmt,
                self.R_HDR_NAM: "Constant",
                self.R_HDR_FMT: self.r_hdr_blu,
                self.T_XPR: None,
            },
            "I": {
                "no": 8,
                self.T_HDR_NAM: Pc.HDR_OBJ[Pc.HDR_SUPERSEDING_KIND],
                self.T_HDR_FMT: self.ty_hdr_fmt,
                self.R_HDR_NAM: "Example",
                self.R_HDR_FMT: self.r_hdr_blu,
                self.T_XPR: None,
            },
            "J": {
                "no": 9,
                self.T_HDR_NAM: "Schema Namespace",
                self.T_HDR_FMT: self.ty_hdr_fmt,
                self.R_HDR_TIT: "Attribution",
                self.R_HDR_NAM: "Authority",
                self.R_HDR_FMT: self.r_hdr_grn,
                self.T_XPR: "osdu:wks",  # Default namespace
            },
            "K": {
                "no": 10,
                self.T_HDR_NAM: "",
                self.T_HDR_FMT: self.ty_hdr_fmt,
                self.R_HDR_NAM: "Publication",
                self.R_HDR_FMT: self.r_hdr_grn,
                self.T_XPR: None,
            },
            "L": {
                "no": 11,
                self.T_HDR_NAM: "",
                self.T_HDR_FMT: self.ty_hdr_fmt,
                self.R_HDR_NAM: "Revision",
                self.R_HDR_FMT: self.r_hdr_grn,
                self.T_XPR: None,
            },
            "M": {
                "no": 12,
                self.T_HDR_NAM: "",
                self.T_HDR_FMT: self.ty_hdr_fmt,
                self.R_HDR_TIT: "References",
                self.R_HDR_NAM: "Referenced Object",
                self.R_HDR_FMT: self.r_hdr_red,
                self.T_XPR: None,
            },
            "N": {
                "no": 13,
                self.T_HDR_NAM: "",
                self.T_HDR_FMT: self.ty_hdr_fmt,
                self.R_HDR_NAM: "RO Version",
                self.R_HDR_FMT: self.r_hdr_red,
                self.T_XPR: None,
            },
            "O": {
                "no": 14,
                self.T_HDR_NAM: "",
                self.T_HDR_FMT: self.ty_hdr_fmt,
                self.R_HDR_NAM: "RO Group Type",
                self.R_HDR_FMT: self.r_hdr_red,
                self.T_XPR: None,
                self.R_REC_FMT: self.r_row_gry,
            },
            "P": {
                "no": 15,
                self.T_HDR_NAM: "",
                self.T_HDR_FMT: self.ty_hdr_fmt,
                self.R_HDR_NAM: "Existing Standard",
                self.R_HDR_FMT: self.r_hdr_red,
                self.T_XPR: None,
            },
            "Q": {
                "no": 16,
                self.T_HDR_NAM: "",
                self.T_HDR_FMT: self.ty_hdr_fmt,
                self.R_HDR_TIT: "Behaviors",
                self.R_HDR_NAM: "Is Required?",
                self.R_HDR_FMT: self.r_hdr_yel,
                self.T_XPR: None,
                self.R_REC_FMT: self.r_row_gry,
            },
            "R": {
                "no": 17,
                self.T_HDR_NAM: "",
                self.T_HDR_FMT: self.ty_hdr_fmt,
                self.R_HDR_NAM: "Is Derived?",
                self.R_HDR_FMT: self.r_hdr_yel,
                self.T_XPR: None,
                self.R_REC_FMT: self.r_row_gry,
            },
            "S": {
                "no": 18,
                self.T_HDR_NAM: "",
                self.T_HDR_FMT: self.ty_hdr_fmt,
                self.R_HDR_NAM: "Is Indexed?",
                self.R_HDR_FMT: self.r_hdr_yel,
                self.T_XPR: None,
                self.R_REC_FMT: self.r_row_gry,
            },
            "T": {
                "no": 19,
                self.T_HDR_NAM: "Action",
                self.T_HDR_FMT: self.ty_hdr_fmt,
                self.R_HDR_TIT: "Proposals",
                self.R_HDR_NAM: "Action",
                self.R_HDR_FMT: self.r_hdr_lrd,
                self.T_XPR: None,
                self.R_REC_FMT: self.r_row_gry,
            },
            "U": {
                "no": 20,
                self.T_HDR_NAM: "Priority",
                self.T_HDR_FMT: self.ty_hdr_fmt,
                self.R_HDR_NAM: "Priority",
                self.R_HDR_FMT: self.r_hdr_lrd,
                self.T_XPR: None,
                self.R_REC_FMT: self.r_row_gry,
            },
            "V": {
                "no": 21,
                self.T_HDR_NAM: "",
                self.T_HDR_FMT: self.ty_hdr_fmt,
                self.R_HDR_NAM: "Proposal",
                self.R_HDR_FMT: self.r_hdr_lrd,
                self.T_XPR: None,
            },
            "W": {
                "no": 22,
                self.T_HDR_NAM: "",
                self.T_HDR_FMT: self.ty_hdr_fmt,
                self.R_HDR_NAM: "Operators",
                self.R_HDR_FMT: self.r_hdr_lrd,
                self.T_XPR: None,
            },
            "X": {
                "no": 23,
                self.T_HDR_NAM: "",
                self.T_HDR_FMT: self.ty_hdr_fmt,
                self.R_HDR_NAM: "Additional Comments",
                self.R_HDR_FMT: self.r_hdr_lrd,
                self.T_XPR: None,
            },
            "Y": {
                "no": 24,
                self.T_HDR_NAM: "State",
                self.T_HDR_FMT: self.ty_hdr_fmt,
                self.R_HDR_NAM: "State",
                self.R_HDR_FMT: self.r_hdr_lrd,
                self.T_XPR: None,
                self.R_REC_FMT: self.r_row_sta,
            },
            "Z": {
                "no": 25,
                self.T_HDR_NAM: "Object Name",
                self.T_HDR_FMT: self.ty_hdr_fmt,
                self.R_HDR_TIT: "Final Output",
                self.R_HDR_NAM: "Name",
                self.R_HDR_FMT: self.ty_hdr_fmt,
                self.T_XPR: '=IF(ISBLANK(B2),"",B2)',
                self.R_XPR: '=IF(ISBLANK(B{}),"",B{})',
                self.R_REC_FMT: self.r_row_gry,
            },
            "AA": {
                "no": 26,
                self.T_HDR_NAM: "Title",
                self.T_HDR_FMT: self.ty_hdr_fmt,
                self.R_HDR_NAM: "Title",
                self.R_HDR_FMT: self.ty_hdr_fmt,
                self.T_XPR: '=IF(ISBLANK(C2),"",C2)',
                self.R_XPR: '=IF(ISBLANK(C{}),"",C{})',
                self.R_REC_FMT: self.r_row_gry,
            },
            "AB": {
                "no": 27,
                self.T_HDR_NAM: "Description",
                self.T_HDR_FMT: self.ty_hdr_fmt,
                self.R_HDR_NAM: "Description",
                self.R_HDR_FMT: self.ty_hdr_fmt,
                self.T_XPR: '=IF(ISBLANK(D2),"",D2)',
                self.R_XPR: '=IF(ISBLANK(D{}),"",D{})',
                self.R_REC_FMT: self.r_row_gry,
            },
            "AC": {
                "no": 28,
                self.T_HDR_NAM: "Group Type",
                self.T_HDR_FMT: self.ty_hdr_fmt,
                self.R_HDR_NAM: "Type",
                self.R_HDR_FMT: self.ty_hdr_fmt,
                self.T_XPR: '=IF(ISBLANK(E2),"",E2)',
                self.R_XPR: '=IF(ISBLANK(E{}),"",E{})',
                self.R_REC_FMT: self.r_row_gry,
            },
            "AD": {
                "no": 29,
                self.T_HDR_NAM: "Governance Model",
                self.T_HDR_FMT: self.ty_hdr_fmt,
                self.R_HDR_NAM: "Format",
                self.R_HDR_FMT: self.ty_hdr_fmt,
                self.T_XPR: '=IF(ISBLANK(F2),"",F2)',
                self.R_XPR: '=IF(ISBLANK(F{}),"",F{})',
                self.R_REC_FMT: self.r_row_gry,
            },
            "AE": {
                "no": 30,
                self.T_HDR_NAM: "Governance Authorities",
                self.T_HDR_FMT: self.ty_hdr_fmt,
                self.R_HDR_NAM: "Frame of Reference",
                self.R_HDR_FMT: self.ty_hdr_fmt,
                self.T_XPR: '=IF(ISBLANK(G2),"",G2)',
                self.R_XPR: '=IF(ISBLANK(G{}),"",G{})',
                self.R_REC_FMT: self.r_row_gry,
            },
            "AF": {
                "no": 31,
                self.T_HDR_NAM: "Supported File Formats",
                self.T_HDR_FMT: self.ty_hdr_fmt,
                self.R_HDR_NAM: "Constant",
                self.R_HDR_FMT: self.ty_hdr_fmt,
                self.T_XPR: '=IF(ISBLANK(H2),"",H2)',
                self.R_XPR: '=IF(ISBLANK(H{}),"",H{})',
                self.R_REC_FMT: self.r_row_gry,
            },
            "AG": {
                "no": 32,
                self.T_HDR_NAM: "Schema Namespace",
                self.T_HDR_FMT: self.ty_hdr_fmt,
                self.R_HDR_NAM: "Example",
                self.R_HDR_FMT: self.ty_hdr_fmt,
                self.T_XPR: '=IF(ISBLANK(J2),"",J2)',
                self.R_XPR: '=IF(ISBLANK(I{}),"",I{})',
                self.R_REC_FMT: self.r_row_gry,
            },
            "AH": {
                "no": 33,
                self.T_HDR_NAM: "",
                self.T_HDR_FMT: self.ty_hdr_fmt,
                self.R_HDR_NAM: "Referenced Object",
                self.R_HDR_FMT: self.ty_hdr_fmt,
                self.T_XPR: None,
                self.R_XPR: '=IF(ISBLANK(M{}),"",M{})',
                self.R_REC_FMT: self.r_row_gry,
            },
            "AI": {
                "no": 34,
                self.T_HDR_NAM: "",
                self.T_HDR_FMT: self.ty_hdr_fmt,
                self.R_HDR_NAM: "RO Version",
                self.R_HDR_FMT: self.ty_hdr_fmt,
                self.T_XPR: None,
                self.R_XPR: '=IF(ISBLANK(N{}),"",N{})',
                self.R_REC_FMT: self.r_row_gry,
            },
            "AJ": {
                "no": 35,
                self.T_HDR_NAM: "",
                self.T_HDR_FMT: self.ty_hdr_fmt,
                self.R_HDR_NAM: "RO Group Type",
                self.R_HDR_FMT: self.ty_hdr_fmt,
                self.T_XPR: None,
                self.R_XPR: '=IF(ISBLANK(O{}),"",O{})',
                self.R_REC_FMT: self.r_row_gry,
            },
            "AK": {
                "no": 36,
                self.T_HDR_NAM: "",
                self.T_HDR_FMT: self.ty_hdr_fmt,
                self.R_HDR_NAM: "Is Required?",
                self.R_HDR_FMT: self.ty_hdr_fmt,
                self.T_XPR: None,
                self.R_XPR: '=IF(ISBLANK(Q{}),"",Q{})',
                self.R_REC_FMT: self.r_row_gry,
            },
            "AL": {
                "no": 37,
                self.T_HDR_NAM: "",
                self.T_HDR_FMT: self.ty_hdr_fmt,
                self.R_HDR_NAM: "Is Derived?",
                self.R_HDR_FMT: self.ty_hdr_fmt,
                self.T_XPR: None,
                self.R_XPR: '=IF(ISBLANK(R{}),"",R{})',
                self.R_REC_FMT: self.r_row_gry,
            },
            "AM": {
                "no": 38,
                self.T_HDR_NAM: "",
                self.T_HDR_FMT: self.ty_hdr_fmt,
                self.R_HDR_NAM: "Is Indexed?",
                self.R_HDR_FMT: self.ty_hdr_fmt,
                self.T_XPR: None,
                self.R_XPR: '=IF(ISBLANK(S{}),"",S{})',
                self.R_REC_FMT: self.r_row_gry,
            },
        }

    def save(self):
        try:
            self.wb.close()
        except xlsxwriter.exceptions.FileCreateError:
            exit('Error: File is in use.')

    def add_record_to_sheet(self, ws: WS, record: dict, idx: int):
        row = self.start_row + idx
        sheet_item = self.__find_item_in_sheets(ws)
        for key, item in self.headers.items():
            col = item['no']
            v = record.get(item[self.R_HDR_NAM])
            if v is None or col >= self.DERIVED_C_NO:  # insert formula
                v = item.get(self.R_XPR)
                if v is not None:
                    v = v.format(row + 1, row + 1)
                elif key == 'A':
                    v = idx + 1
                else:
                    v = ''
            ws.write(row, col, v, item.get('r_rec_fmt', self.r_row_std))
        if sheet_item:
            sheet_item['records'].append(record)
            sheet_item[self.LAST_ROW] = row

    def override_cell(self, ws: WS, idx: int, col: int, override_value):
        col -= 1
        for item in self.headers.values():
            if item.get('no', -1) == col:
                row = self.start_row + idx
                ws.write(row, col, override_value, self.r_hdr_red)

    def __find_item_in_sheets(self, ws: WS) -> dict:
        sheet_item = None
        for name, item in self.sheets.items():
            sheet = item[self.SHEET]
            if sheet == ws:
                sheet_item = item
                break
        return sheet_item

    def add_empty_records_to_sheet(self, ws: WS, idx: int) -> int:
        sheet_item = self.__find_item_in_sheets(ws)
        row = self.start_row + idx
        for i in range(self.ADDITIONAL_EMPTY_ROWS):
            for key, item in self.headers.items():
                col = item['no']
                row = self.start_row + idx + i
                v = ''
                if col >= self.DERIVED_C_NO:  # insert formula
                    v = item.get(self.R_XPR)
                    if v is not None:
                        v = v.format(row + 1, row + 1)
                    elif key == 'A':
                        v = idx + 1
                ws.write(row, col, v, item.get('r_rec_fmt', self.r_row_std))
        if sheet_item:
            sheet_item[self.LAST_ROW] = row
        return row

    def add_virtual_properties_sheet(self, virtual_properties: VirtualProperties):
        headers = virtual_properties.get_headers()
        ws = self.wb.add_worksheet(name=Pc.VIRTUAL_PROPERTIES_SHEET)
        ws.set_column('A:A', 40)
        ws.set_column('B:B', 15)
        ws.set_column('C:Z', 40)
        row = 0
        col_lut = {}
        for i, h in enumerate(headers):
            ws.write(row, i, h, self.r_hdr_blu)
            col_lut[h] = i

        ws.freeze_panes(1, 2)
        for key, value in virtual_properties.value_dict.items():
            row += 1
            ws.write(row, 0, key, self.r_row_std)
            for c_key, v in value.items():
                jv = '|'.join(v)
                col = col_lut[c_key]
                ws.write(row, col, jv, self.r_row_std)

    def add_fragment_version_sheet(self, fragments: IncludedSchemaFragments):
        headers = fragments.get_headers()
        keys = fragments.get_keys()
        ws = self.wb.add_worksheet(name=Pc.INCLUDED_FRAGMENTS_SHEET)
        ws.set_column('A:A', 40)
        ws.set_column('B:Z', 20)
        row = 0
        col_lut = {}
        for i, h in enumerate(headers):
            ws.write(row, i, h, self.r_hdr_blu)
            col_lut[keys[i]] = i
        ws.freeze_panes(1, 2)
        for key, value in fragments.fragments.items():
            row += 1
            ws.write(row, 0, key.split(Constants.SEPARATOR_UNESCAPED)[-1], self.r_row_std)
            for c_key, v in value.items():
                if col := col_lut.get(c_key):
                    ws.write(row, col, v, self.r_row_std)