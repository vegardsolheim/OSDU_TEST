import os

from Scripts.Constants import Constants
from Scripts.Utility import Utility
from Scripts.ProposalConstants import ProposalConstants
from Scripts.Logger import Logger
from Scripts.VirtualProperties import VirtualProperties


class ProposalSheet(object):
    NO_STATE = 'NOT APPROVED!'
    NO_VERSION = 'NoVersion'
    ACCEPTED = 'Accepted'
    PENDING = 'Pending'
    IGNORE_PROPERTY = [NO_STATE, 'Rejected', 'Deferred', 'Move', 'Remove']
    REJECTED = IGNORE_PROPERTY[1]
    DEFERRED = IGNORE_PROPERTY[2]
    ERRORS = ['#VALUE!', '#REF!', '#NUM', '#N/A', '#DIV/0!', '#NAME?']

    def __init__(self, sheet, sheet_name, group_type):
        self.has_errors = False
        self.sheet = sheet
        self.approval_state = self.NO_STATE
        if Utility.assert_semantic_version_number(sheet_name):
            self.sem_version = sheet_name
        else:
            self.sem_version = self.NO_VERSION
        self.entity_type = ''
        self.group_type = group_type
        self.headers_obj = {}
        self.header_obj_values = {}
        self.headers_prp = {}
        self.properties = []
        self.__read_sheet_header_and_properties()

    def __read_sheet_header_and_properties(self):
        self.__read_obj_headers()
        self.__read_prp_headers()
        self.__assert_headers()
        self.__read_entity_properties()

    def __read_obj_headers(self):
        for row in self.sheet.iter_rows():
            row_no = row[0].row
            if row_no == ProposalConstants.HDR_OBJ_ROW:
                for cell in row:
                    if cell.value in ProposalConstants.HDR_OBJ:
                        self.headers_obj[cell.value] = cell.column
            elif row_no == ProposalConstants.HDR_OBJ_ROW + 1:
                self.__get_obj_properties(row_no)
            else:
                return

    def __get_obj_properties(self, row_no):
        for name, column in self.headers_obj.items():
            value = self.__get_cell_value_cleaned(column, row_no)
            self.__check_and_set_value(name, self.header_obj_values, value)

    def __read_prp_headers(self):
        for row in self.sheet.iter_rows():
            row_no = row[0].row
            if row_no == ProposalConstants.HDR_PRP_ROW:
                for cell in row:
                    if cell.value in ProposalConstants.HDR_PRP:
                        self.headers_prp[cell.value] = cell.column
            elif row_no > ProposalConstants.HDR_PRP_ROW:
                if len(self.headers_prp) > 0:
                    self.approval_state = self.sheet.cell(ProposalConstants.HDR_OBJ_ROW + 1, self.headers_prp[
                        ProposalConstants.HDR_PRP[ProposalConstants.HDR_PRP_STS]]).value
                    if not self.approval_state:
                        self.approval_state = self.NO_STATE
                else:
                    Logger.log_error_or_warning('Error: Proposal workbook does not follow the template.')
                return

    def __read_entity_properties(self):
        for row in self.sheet.iter_rows():
            row_no = row[0].row
            if row_no > ProposalConstants.HDR_PRP_ROW:
                prp = {}
                for name, column in self.headers_prp.items():
                    value = self.__get_cell_value_cleaned(column, row_no)
                    self.__check_and_set_value(name, prp, value)
                if prp and ProposalConstants.HDR_PRP[0] in prp:
                    self.__assert_ro_group_type_set(prp)
                    if self.__add_this_property(prp):
                        self.properties.append(prp)

    def __add_this_property(self, prp):
        current_state = prp.get(ProposalConstants.STATE, self.NO_STATE)
        add = current_state == self.ACCEPTED or (
                    current_state in [self.PENDING, self.NO_STATE] and Constants.PROPOSAL_SPECULATIVE_PROPERTY_CREATION)
        if add:  # change was approved, now see whether it was removed/moved, then don't add
            add = prp.get(ProposalConstants.ACTION, self.NO_STATE) not in self.IGNORE_PROPERTY
        return add

    def __get_cell_value_cleaned(self, column, row_no):
        cell = self.sheet.cell(row_no, column)
        if cell.value in self.ERRORS:
            self.has_errors = True
            msg = f'Error (critical): {self.group_type} {self.entity_type}, in cell {str(cell)}: {cell.value}.'
            Logger.log_error_or_warning(msg, immediate=True)
            Logger.log_error_or_warning(msg)
        return cell.value

    @staticmethod
    def __check_and_set_value(name, prp, value):
        if isinstance(value, str) and len(value) > 0:
            prp[name] = value.strip().replace('_x000D_', '\n')
        elif isinstance(value, (int, float)):
            prp[name] = value

    @staticmethod
    def __assert_ro_group_type_set(prp):
        if ProposalConstants.HDR_PRP[ProposalConstants.HDR_PRP_GRP] not in prp:
            prp[ProposalConstants.HDR_PRP[ProposalConstants.HDR_PRP_GRP]] = 'n/a'

    def __assert_headers(self):
        message = []
        group_type = self.header_obj_values.get(ProposalConstants.HDR_OBJ[ProposalConstants.HDR_GROUP_TYPE], 'None')
        if group_type != Constants.NESTED and not self.__all_required_headers_present():
            message.append(f"Not all entity type headers found. Expected: {', '.join(ProposalConstants.HDR_OBJ)}")
        if len(ProposalConstants.HDR_PRP) != len(self.headers_prp):
            message.append(f"Not all property headers found. Expected: {', '.join(ProposalConstants.HDR_PRP)}")

        if not message:
            message = self.__assert_header_consistency(message)
            abort = False
        else:
            abort = True
        if len(message) > 0:
            if abort:
                Logger.error_abort('\n'.join(message))
            else:
                Logger.log_error_or_warning('\n'.join(message))

    def __all_required_headers_present(self) -> bool:
        ok = True
        required = ProposalConstants.HDR_OBJ[:ProposalConstants.HDR_OBJ_REQUIRED]
        headers = self.headers_obj.keys()
        for r in required:
            ok = ok and r in headers
        return ok

    def __assert_header_consistency(self, message):
        self.entity_type = self.header_obj_values.get(ProposalConstants.HDR_OBJ[ProposalConstants.HDR_ENTITY_TYPE],
                                                      None)
        if self.entity_type is None:
            et = 'Missing EntityName'
            message.append(et)
        elif not isinstance(self.entity_type, str):
            sheet = self.sheet.title
            message.append(f'Error extracting fundamental entity properties from sheet "{sheet}" - '
                           f'please open the workbook and save it to make computed values available.')

            return message
        else:
            self.entity_type = self.entity_type.strip()  # I got a \n once, not funny.
            et = self.entity_type
            self.authoring = os.path.join(Constants.SCHEMA_ROOT, *Constants.AUTHORING_FOLDER, self.group_type,
                                          Constants.SCHEMA_FILE_NAME.format(self.entity_type, self.sem_version))
        if self.sem_version != self.NO_VERSION:
            if self.header_obj_values.get(ProposalConstants.HDR_OBJ[ProposalConstants.HDR_VERSION],
                                          '-') != self.sem_version:
                message.append('Inconsistent version in Sheet name and Version property')
            sheet_group_type = self.header_obj_values.get(
                ProposalConstants.HDR_OBJ[ProposalConstants.HDR_GROUP_TYPE], 'None')
            if not isinstance(sheet_group_type, str) or sheet_group_type.split('/')[0] != self.group_type:
                f_path = os.path.join(self.group_type,
                                      f'{self.entity_type}.{self.sem_version}{Constants.EXCEL_EXTENSION}')
                message.append(f'Inconsistent group-type in {f_path} and Group Type cell: {str(sheet_group_type)}')

        elif self.header_obj_values.get(ProposalConstants.HDR_OBJ[ProposalConstants.HDR_GROUP_TYPE],
                                        'None') not in Constants.NESTED_OPTIONS:
            message.append(f'Unexpected group-type "{et}", expected "nested" because the sheet name does not contain a semantic version number.')

        return message

    @staticmethod
    def read_entity_properties(sheet) -> VirtualProperties:
        headers = []
        value_dict = {}
        col_lut = {}
        for row in sheet.iter_rows():
            if not headers:
                for cell in row:
                    headers.append(cell.value)
                    col_lut[cell.column] = cell.value
            else:
                key = None
                for cell in row:
                    if not key:
                        key = cell.value
                        value_dict[key] = {}
                    else:
                        col = col_lut[cell.column]
                        value_dict[key][col] = cell.value
        vp = VirtualProperties({})
        vp.set_headers_and_value_dict(headers, value_dict)
        return vp
