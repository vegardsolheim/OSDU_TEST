import os
import argparse
import json
import xlsxwriter
# noinspection PyPep8Naming
import xlsxwriter.worksheet as WS
import xlsxwriter.utility as xls_utility
from typing import Union
from OsduSchemaComposer import Utility, Constants, Logger, DerivedPropertiesAndRelationships


class ProposalGenerator(object):
    DEFAULT_SHEET = '1.0.0'
    HDR_NAMES = ['Version', 'Object Name', 'Title', 'Description', 'Group Type',
                 'Governance Model', 'Governance Authorities', 'Supported File Formats']
    HDR_ROW = 1
    HDR_VER = HDR_NAMES[0]
    HDR_NAM = HDR_NAMES[1]
    HDR_TIT = HDR_NAMES[2]
    HDR_DSC = HDR_NAMES[3]
    HDR_GTY = HDR_NAMES[4]
    HDR_GOV = HDR_NAMES[5]
    HDR_AUT = HDR_NAMES[6]
    HDR_SFT = HDR_NAMES[7]
    REC_NAMES = ['Name', 'Title', 'Description', 'Type', 'Format', 'Frame of Reference', 'Constant', 'Example',
                 'Authority', 'Publication', 'Revision', 'Referenced Object', 'RO Version', 'RO Group Type',
                 'Existing Standard', 'Is Required?', 'Is Derived?', 'Is Indexed?', 'Action', 'State',
                 'Additional Comments']
    REC_ROW = 4
    REC_NAM = REC_NAMES[0]
    REC_TIT = REC_NAMES[1]
    REC_DSC = REC_NAMES[2]
    REC_TYP = REC_NAMES[3]
    REC_FMT = REC_NAMES[4]
    REC_FOR = REC_NAMES[5]
    REC_CON = REC_NAMES[6]
    REC_EXA = REC_NAMES[7]
    REC_AUT = REC_NAMES[8]
    REC_PUB = REC_NAMES[9]
    REC_REV = REC_NAMES[10]
    REC_RFO = REC_NAMES[11]
    REC_ROV = REC_NAMES[12]
    REC_RGT = REC_NAMES[13]
    REC_STD = REC_NAMES[14]
    REC_IRQ = REC_NAMES[15]
    REC_IDR = REC_NAMES[16]
    REC_IDX = REC_NAMES[17]
    REC_ACT = REC_NAMES[18]
    REC_STS = REC_NAMES[19]
    REC_ACM = REC_NAMES[20]
    ABSTRACTIONS = ['abstract/AbstractFacility.', 'abstract/AbstractProject.', 'abstract/AbstractWorkProductComponent.',
                    'abstract/AbstractWPCGroupType.', 'abstract/AbstractReferenceType.',
                    'abstract/AbstractCommonResources']
    GROUP_TYPES = ['master-data', 'master-data/Facility', 'master-data/Project', 'master-data/SideCar',
                   'reference-data', 'abstract', 'work-product',
                   'work-product-component', 'work-product-component/SideCar',
                   'data-collection', 'dataset', 'dataset/File', 'dataset/FileCollection',
                   'type', 'nested', 'nested-allOf', '<Group Type>']

    def __init__(self):
        parser = argparse.ArgumentParser(
            description="Create a Schema Review Proposal workbook.")
        parser.add_argument('-e', type=str,
                            help='The entity name to generate the proposal for '
                                 '(without -g it must match an existing schema file name); ',
                            default=None)
        parser.add_argument('-g', type=str,
                            help='The group type or folder to create the new proposal for.',
                            default=None)
        parser.add_argument('-v', type=str,
                            help='The semantic version number for the new proposal; default "1.0.0".',
                            default=None)
        parser.add_argument('-overwrite', action='store_true',
                            help='Overwrite the proposal file; default: fail on overwrite.',
                            default=False)
        arguments = parser.parse_args()
        self.overwrite = arguments.overwrite
        self.folder = '<group-type>'
        self.entity_prp = None
        self.workbook = None
        self.workbook_path = None
        self.generated = None
        self.hdr_lookup = dict()
        self.rec_lookup = dict()
        self.wb = None
        self.sheets = dict()
        self.nested_sheet_template = None
        self.sem_version = arguments.v

        if isinstance(arguments.e, str):
            source = Utility.get_generated_path(arguments.e, False)
            if source is not None and os.path.isfile(source):
                self.workbook_path = source
                self.generated = Utility.load_json(source)
                print('Generating proposal based on {}.'.format(arguments.e))
                self.__generate(source)
            elif arguments.g in self.GROUP_TYPES:
                js = Utility.make_json_extension(arguments.e)
                wb = js.replace(Constants.JSON_EXTENSION, Constants.EXCEL_EXTENSION)
                g_folder = arguments.g.split('/')[0]
                wb_path = os.path.join(Constants.SCHEMA_ROOT, *Constants.PROPOSALS_FOLDER, g_folder, wb)
                self.__create_new(wb_path, arguments.g)
            else:
                gt = arguments.g
                if gt is None:
                    gt = 'missing group-type/folder name'
                Logger.error_abort('Error: Cannot find {} source in Generated folder'
                                   ' or invalid folder/group-type {}.'.format(arguments.e, gt))
        else:
            Logger.error_abort('Error: no argument(s) supplied')

    def __create_new(self, workbook: str, group_type: str):
        print('Creating {}'.format(workbook))
        self.workbook = OsduTemplate(workbook)
        self.workbook_path = workbook
        self.entity_prp = self.__create_entity_properties(group_type)
        self.generated = {Constants.PROPERTIES: {Constants.SYS_DATA: {Constants.PROPERTIES: {
            'OneProperty': {Constants.TYPE: Constants.STRING,
                            Constants.TITLE: 'One Property',
                            Constants.DESCRIPTION: 'A description of OneProperty.',
                            Constants.EXAMPLE: 'ExampleValue'}}}}}
        self.__setup_main_sheet()
        os.makedirs(os.path.dirname(self.workbook_path), exist_ok=True)
        self.workbook.save()

    def __setup_main_sheet(self):
        ws = self.workbook.add_main_sheet(self.entity_prp)
        self.__scan_properties(ws)
        self.workbook.validation.hide()
        self.__set_auto_filters()
        return ws

    def __set_auto_filters(self):
        self.workbook.set_auto_filters_and_add_empty_records()

    def __generate(self, source: str):
        wb_path = self.__create_workbook_path_and_check(source)
        self.workbook = OsduTemplate(wb_path)
        self.entity_prp = self.__extract_entity_properties()
        self.__setup_main_sheet()
        self.workbook.save()

    def __scan_properties(self, ws: WS, schema=None, start_idx=0):
        if schema is None:
            schema = self.generated
            if self.entity_prp[self.HDR_GTY] not in ['abstract', 'data-collection', 'manifest']:
                schema = schema.get(Constants.PROPERTIES, dict()).get(Constants.SYS_DATA, dict())
                if len(schema) == 0:  # try SDU
                    schema = self.generated.get(Constants.PROPERTIES, dict()).get(Constants.SYS_DATA.title(), dict())
        prp = schema.get(Constants.PROPERTIES)
        if prp is None:
            if Constants.ONE_OF in schema:
                for one in schema[Constants.ONE_OF]:
                    start_idx = self.__add_one_of_definition(ws, one, start_idx=start_idx)
            elif Constants.D_REF in schema:
                start_idx = self.__add_all_of_d_ref_record(ws, schema, start_idx)
            for one in schema.get(Constants.ALL_OF, list()):
                start_idx = self.__scan_properties(ws, one, start_idx=start_idx)
        elif not self.__is_extension(schema):
            required = schema.get(Constants.REQUIRED, list())
            for k, p in prp.items():
                record = self.__make_property_record(k, p, required)
                self.workbook.add_record_to_sheet(ws, record, start_idx)
                start_idx += 1
        return start_idx

    def __add_one_of_definition(self, ws: WS, schema: dict, start_idx: int) -> int:
        prp_name = '{}[{}]'.format(Constants.ONE_OF, start_idx)
        sheet_name = schema.get(Constants.TITLE, 'oneOf_{}'.format(start_idx))
        record = self.__make_property_record(prp_name, schema, list())
        self.workbook.add_record_to_sheet(ws, record, start_idx)
        result = dict()
        self.__set_up_nested_sheet(result, schema, sheet_name, prp_name, Constants.NESTED)
        start_idx += 1
        return start_idx

    def __add_all_of_d_ref_record(self, ws: WS, schema: dict, start_idx: int) -> int:
        ref = schema[Constants.D_REF]
        is_abstraction = False
        for test in self.ABSTRACTIONS:
            is_abstraction = is_abstraction or test in ref
        if not is_abstraction:
            record = self.__make_property_record('allOf', schema, list())
            self.workbook.add_record_to_sheet(ws, record, start_idx)
            start_idx += 1
        return start_idx

    @staticmethod
    def __is_extension(schema: dict) -> bool:
        result = False
        if isinstance(schema, dict):
            properties = schema.get(Constants.PROPERTIES, dict())
            e_prp = properties.get('ExtensionProperties', dict())
            result = len(properties) == 1 and \
                     schema.get(Constants.TYPE) == Constants.OBJECT and e_prp.get(Constants.TYPE) == Constants.OBJECT
        return result

    def __make_property_record(self, name: str, prp: dict, required: list) -> dict:
        result = dict()
        result[self.REC_NAM] = name
        if Constants.ONE_OF in prp:
            Logger.error_abort('Error: Proposals do not support interleaved "oneOf" JSON keywords. ')
        else:
            result[self.REC_TIT] = prp.get(Constants.TITLE, '')
            result[self.REC_DSC] = prp.get(Constants.DESCRIPTION, '')
            example = self.__prepare_example(prp)
            result[self.REC_EXA] = example
            if 'enum' in prp:
                result[self.REC_EXA] = '{}:{}'.format(Constants.ENUM, '|'.join(prp.get(Constants.ENUM, list())))
            result[self.REC_ACT] = 'No change'  # this is default
            self.__set_flags(name, required, prp, result)
            self.__set_attribution_and_standard(prp, result)
            if Constants.CONST in prp:
                self.__make_constant(prp, result)
            else:
                t = ''
                if Constants.D_REF in prp or Constants.ALL_OF in prp:
                    t = Constants.OBJECT  # default for $ref is object
                result[self.REC_TYP] = prp.get(Constants.TYPE, t)
                t = result[self.REC_TYP]
                if t == Constants.ARRAY:
                    self.__make_array(prp, result, name)
                else:
                    self.__make_simple_property(prp, result)
        return result

    @staticmethod
    def __prepare_example(prp: dict) -> str:
        example = prp.get(Constants.EXAMPLE, '')
        relations = prp.get(Constants.OSDU_RELATIONSHIP)
        if relations is None:  # this is not a relationship, pattern needs to be merged with example
            pattern = prp.get(Constants.PATTERN)
            if pattern is not None and example != '':
                example = {Constants.PATTERN: pattern,
                           Constants.EXAMPLE: example}
            elif pattern is not None:
                example = {Constants.PATTERN: pattern}

        if isinstance(example, dict) or isinstance(example, list):
            example = json.dumps(example)
        return example

    def __set_attribution_and_standard(self, prp: dict, result: dict):
        if Constants.OSDU_ATTRIBUTION_AUTHORITY in prp:
            result[self.REC_AUT] = prp[Constants.OSDU_ATTRIBUTION_AUTHORITY]
        if Constants.OSDU_ATTRIBUTION_PUBLICATION in prp:
            result[self.REC_PUB] = prp[Constants.OSDU_ATTRIBUTION_PUBLICATION]
        if Constants.OSDU_ATTRIBUTION_REVISION in prp:
            result[self.REC_REV] = prp[Constants.OSDU_ATTRIBUTION_REVISION]
        if Constants.OSDU_EXISTING_STANDARD in prp:
            result[self.REC_STD] = prp[Constants.OSDU_EXISTING_STANDARD]

    def __set_flags(self, name: str, required: list, prp: dict, result: dict):
        if name in required:
            result[self.REC_IRQ] = 'Y'
        else:
            result[self.REC_IRQ] = 'N'
        if not prp.get(Constants.OSDU_SKIP_INDEXING_TAG, False):
            result[self.REC_IDX] = 'Y'
        else:
            result[self.REC_IDX] = 'N'
        derived = prp.get(Constants.OSDU_DERIVED_TAG)
        result[self.REC_IDR] = DerivedPropertiesAndRelationships.json_schema_to_proposal_cell(derived)

    def __make_array(self, prp: dict, result: dict, parent_name: str):
        item = prp.get(Constants.ITEMS, dict())
        result[self.REC_FMT] = item.get(Constants.TYPE, '')
        self.__make_relationship(item, result)
        sheet_name = self.__create_sheet_name(result)
        if Constants.PROPERTIES in item:
            self.__duplicate_decorations_in_item(prp, item)
            self.__set_up_nested_sheet(result, item, sheet_name, parent_name, Constants.NESTED)
        elif Constants.ALL_OF in item:
            self.__set_up_nested_sheet(result, item, sheet_name, parent_name, Constants.NESTED_ALL_OF)
        if Constants.D_REF in item:
            self.__make_d_ref(item, result)

    def __set_up_nested_sheet(self, result: dict, item: dict, sheet_name: str, prp_name: str, group_type: str,
                              array=True):
        if array:
            name = self.__singularise(sheet_name)
        else:
            name = sheet_name
        result[self.REC_RFO] = name
        result[self.REC_RGT] = group_type
        info = self.__extract_nested_structure_info(item, name, group_type, prp_name)
        if name not in self.sheets:
            ws = self.workbook.add_nested_sheet(info)
            self.__scan_properties(ws, item)
            self.sheets[name] = {'sheet': ws, 'schema': item}

    @staticmethod
    def __duplicate_decorations_in_item(prp: dict, item: dict):
        title = prp.get(Constants.TITLE)
        description = prp.get(Constants.DESCRIPTION)
        if title is not None and Constants.TITLE not in item:
            item[Constants.TITLE] = title
        if description is not None and Constants.DESCRIPTION not in item:
            item[Constants.DESCRIPTION] = description

    @staticmethod
    def __singularise(name: str) -> str:
        if name.endswith('s') and not name.endswith('Properties'):  # R2 style schemas
            name = name[:-1]
        return name

    def __make_simple_property(self, prp: dict, result: dict):
        result[self.REC_FMT] = prp.get(Constants.FORMAT, '')
        result[self.REC_FOR] = prp.get(Constants.OSDU_FOR_TAG, '')
        if Constants.D_REF in prp:
            self.__make_d_ref(prp, result)
        self.__make_relationship(prp, result)
        prp_name = result.get(self.REC_NAM)
        sheet_name = self.__create_sheet_name(result)
        if Constants.PROPERTIES in prp:
            self.__set_up_nested_sheet(result, prp, sheet_name, prp_name, Constants.NESTED, False)
        elif Constants.ALL_OF in prp:
            self.__set_up_nested_sheet(result, prp, sheet_name, prp_name, Constants.NESTED_ALL_OF)

    def __create_sheet_name(self, result: dict) -> str:
        name = result.get(self.REC_TIT, '')
        if len(name) == 0:
            name = result.get(self.REC_NAM, 'UnknownStructure')
        name = name.replace(' ', '')
        if len(name) > 31:  # Excel limitation
            name = name[:30]
        return name

    def __make_relationship(self, prp: dict, result: dict):
        relations = prp.get(Constants.OSDU_RELATIONSHIP)
        if relations is not None:
            grp = list()
            ent = list()
            for rel in relations:
                if Constants.GROUP_TYPE_LABEL in rel:
                    grp.append(rel[Constants.GROUP_TYPE_LABEL])
                if Constants.ENTITY_TYPE_LABEL in rel:
                    ent.append(rel[Constants.ENTITY_TYPE_LABEL])
            if len(ent) == 0:  # for totally open relationships
                ent.append('*')
            if len(grp) == 0:  # for totally open relationships
                grp.append('*')
            result[self.REC_RFO] = '|'.join(ent)
            result[self.REC_RGT] = '|'.join(grp)

    def __make_d_ref(self, prp: dict, result: dict):
        if result[self.REC_TYP] == Constants.ARRAY:
            result[self.REC_FMT] = Constants.OBJECT
        ref = prp[Constants.D_REF]
        if ref.startswith('http'):
            self.__sdu_decode_d_ref(ref, result)
        else:
            result[self.REC_RFO] = ref.split('/')[-1].split('.')[0]
            if '/' not in ref:
                result[self.REC_RGT] = self.entity_prp[self.HDR_GTY]
            else:
                result[self.REC_RGT] = ref.split('/')[1]
            result[self.REC_ROV] = '.'.join(ref.split('/')[-1].split('.')[1:4])

    def __sdu_decode_d_ref(self, ref: str, result: dict):
        parts = ref.split('/')
        result[self.REC_RFO] = parts[-2]
        if result[self.REC_RFO].startswith('Abstract'):
            result[self.REC_RGT] = 'abstract'
        else:
            result[self.REC_RGT] = parts[-3]
        result[self.REC_ROV] = '1.0.0'

    def __make_constant(self, prp: dict, result: dict):
        constant = prp[Constants.CONST]
        if isinstance(constant, str):
            t = 'string'
        elif isinstance(constant, int):
            t = 'integer'
        elif isinstance(constant, float):
            t = 'number'
        else:
            t = ''
        result[self.REC_TYP] = t
        result[self.REC_DSC] = prp.get(Constants.DESCRIPTION, '')
        result[self.REC_CON] = constant

    def __create_workbook_path_and_check(self, source: str) -> str:
        source = self.__adjust_sem_version_number_in_path(source)
        entity = os.path.basename(source).replace(Constants.JSON_EXTENSION, Constants.EXCEL_EXTENSION)
        self.folder = os.path.basename(os.path.dirname(source))
        wb_path = os.path.join(Constants.SCHEMA_ROOT, *Constants.PROPOSALS_FOLDER, self.folder, entity)
        if os.path.isfile(wb_path):
            if self.overwrite:
                print('Warning: overwrite existing {}'.format(wb_path))
            else:
                Logger.error_abort('Error: Proposal already exists {}'.format(wb_path))
        return wb_path

    def __create_entity_properties(self, group_type: str) -> dict:
        fn = os.path.basename(self.workbook_path).replace(Constants.EXCEL_EXTENSION, '')
        parts = fn.split('.')
        if len(parts) < 4:
            Logger.error_abort('Incorrect entity.version structure {} - it should be SomeEntity.2.3.4'.format(
                fn.replace(Constants.EXCEL_EXTENSION, '')))
        version = '.'.join(parts[-3:])  # with xlsx extension
        en = fn.replace('.' + version, '')  # strip version
        result = dict()
        result[self.HDR_VER] = version
        result[self.HDR_NAM] = en
        result[self.HDR_TIT] = en
        result[self.HDR_DSC] = 'Enter a meaningful description for {}.'.format(en)
        result[self.HDR_GTY] = group_type
        if group_type == 'reference-data':
            result[self.HDR_GOV] = 'Local'
            result[self.HDR_AUT] = 'SomeAuthority'
        else:
            result[self.HDR_GOV] = ''
            result[self.HDR_AUT] = ''
        return result

    def __extract_entity_properties(self) -> dict:
        result = dict()
        default_kind = 'ns:wks:<Group Type>--NoObjectName:NoVersion'
        kind = self.generated.get(Constants.X_SCHEMA_SOURCE, default_kind)
        side_car = self.generated.get(Constants.X_SIDE_CAR)
        result[self.HDR_VER] = self.__get_sem_version_number(kind)
        result[self.HDR_TIT] = self.generated.get(Constants.TITLE, 'No Title')
        result[self.HDR_DSC] = self.generated.get(Constants.DESCRIPTION, 'No Description')
        result[self.HDR_GOV] = self.generated.get(Constants.X_GOVERNANCE_MODEL, '')
        result[self.HDR_AUT] = self.generated.get(Constants.X_GOVERNANCE_AUTHORITIES, '')
        result[self.HDR_SFT] = '|'.join(self.generated.get(Constants.X_SUPPORTED_FORMATS, []))
        if kind == default_kind:
            result[self.HDR_GTY] = self.folder
            result[self.HDR_NAM] = result[self.HDR_TIT]
        else:
            result[self.HDR_NAM] = kind.split(':')[-2].split(Constants.SEPARATOR_UNESCAPED)[-1]
            result[self.HDR_GTY] = kind.split(':')[-2].split(Constants.SEPARATOR_UNESCAPED)[0]
        if result[self.HDR_GTY] == result[self.HDR_NAM]:  # this is not a real group-type
                result[self.HDR_GTY] = self.folder  # derive pseudo group-type from path
        if result[self.HDR_GTY] == 'master-data':
            self.__set_master_sub_type(result, side_car)
        elif result[self.HDR_GTY] == 'work-product-component':
            self.__set_wpc_sub_type(result, side_car)
        return result

    def __set_master_sub_type(self, result: dict, side_car: Union[list, None]):
        if side_car is not None:
            result[self.HDR_GTY] = 'master-data/SideCar'
        else:
            prp = self.generated.get(Constants.PROPERTIES,
                                     dict()).get(Constants.SYS_DATA, dict()).get(Constants.ALL_OF, dict())
            for one in prp:
                d_ref = one.get(Constants.D_REF, '')
                if 'AbstractProject' in d_ref:
                    result[self.HDR_GTY] = 'master-data/Project'
                elif 'AbstractFacility' in d_ref:
                    result[self.HDR_GTY] = 'master-data/Facility'

    def __set_wpc_sub_type(self, result: dict, side_car: Union[list, None]):
        if side_car is not None:
            result[self.HDR_GTY] = 'work-product-component/SideCar'
        else:
            result[self.HDR_GTY] = 'work-product-component'

    def __get_sem_version_number(self, kind: str) -> str:
        if self.sem_version is not None:
            sm = self.sem_version
        else:
            sm = kind.split(':')[-1]
        parts = sm.split('.')
        if len(parts) == 3:
            for v in parts:
                try:
                    int(v)
                except ValueError:
                    Logger.log_error_or_warning('Error: invalid semantic version number "{}"; '
                                                'expected: 2.3.1'.format(sm))
        else:
            Logger.log_error_or_warning('Error: invalid semantic version number "{}"; expected: 2.3.1'.format(sm))
        return sm

    def __adjust_sem_version_number_in_path(self, path: str) -> str:
        if self.sem_version is not None:
            sm = self.sem_version.split('.')
            ps = path.replace(Constants.JSON_EXTENSION, '').split('.')
            if len(ps) >= 3:
                for i in range(-3, 0):
                    ps[i] = sm[i]
            else:
                ps.extend(sm)
            path = '.'.join(ps) + Constants.JSON_EXTENSION
        return path

    def __extract_nested_structure_info(self, schema: dict, name: str, group_type: str, parent_name='') -> dict:
        result = dict()
        result[self.HDR_NAM] = name
        result[self.HDR_TIT] = schema.get(Constants.TITLE, '')
        result[self.HDR_DSC] = schema.get(Constants.DESCRIPTION, '')
        result[self.HDR_GTY] = group_type
        if parent_name == '':
            result[self.HDR_VER] = '0.0.0'
        else:
            result[self.HDR_VER] = parent_name
        return result


class OsduTemplate(object):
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
    DERIVED_C_NO = 25  # this is column Z, where the formula should be in the cell instead of the value
    ADDITIONAL_EMPTY_ROWS = 100

    def __init__(self, path: str):
        self.start_row = 4
        self.min_col = 100
        self.max_col = 0
        self.sheets = dict()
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
        self.ty_hdr_fmt = self.wb.add_format({'bold': True, 'bg_color': '#d9d9d9', 'border': 1})
        self.r_hdr_blu = self.wb.add_format({'bold': True, 'bg_color': '#ddebf7', 'border': 1})
        self.r_hdr_grn = self.wb.add_format({'bold': True, 'bg_color': '#e2efda', 'border': 1})
        self.r_hdr_red = self.wb.add_format({'bold': True, 'bg_color': '#ffcccc', 'border': 1})
        self.r_hdr_lrd = self.wb.add_format({'bold': True, 'bg_color': '#fce4d6', 'border': 1})
        self.r_hdr_yel = self.wb.add_format({'bold': True, 'bg_color': '#fff2cc', 'border': 1})
        self.r_row_std = self.wb.add_format({'bold': False, 'bg_color': '#ffffff', 'border': 1, 'text_wrap': True})
        self.r_row_gry = self.wb.add_format({'bold': False, 'bg_color': '#e8e8e8', 'border': 1})
        self.r_row_sta = self.wb.add_format({'bold': False, 'bg_color': '#f0e8e8', 'border': 1})

    def __set_header_validations(self, ws: WS.Worksheet):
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
            formula = '=IF(E{}="array",IndexerHints,YesNo)'.format(i + 1)
            cell = 'S{}'.format(i + 1)
            ws.data_validation(cell, {'validate': 'list',
                                      'input_title': 'Is property indexed?',
                                      'source': formula,
                                      'error_type': 'warning',
                                      'error_title': 'Unexpected, please check',
                                      'error_message': 'Unexpected choice'})
        for i in range(sr, sr + nr + 1):
            formula = '=IF(E{}="string",Format,IF(E{}="array",Type,))'.format(i + 1, i + 1)
            cell = 'F{}'.format(i + 1)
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
        sheet_name = entity_prp.get(ProposalGenerator.HDR_VER, 'NoVersion')
        ws = self.wb.add_worksheet(name=sheet_name)
        self.__set_up_sheet(entity_prp, ws, sheet_name)
        ws.activate()
        return ws

    def add_nested_sheet(self, entity_prp: dict) -> WS.Worksheet:
        sheet_name = entity_prp.get(ProposalGenerator.HDR_NAM, 'NoName')
        ws = self.wb.add_worksheet(name=sheet_name)
        self.__set_up_sheet(entity_prp, ws, sheet_name)
        return ws

    def __set_up_sheet(self, entity_prp, ws: WS, sheet_name: str):
        self.sheets[sheet_name] = {self.SHEET: ws,
                                   self.RECORDS: list(),
                                   self.LAST_ROW: self.ADDITIONAL_EMPTY_ROWS}
        for key, item in self.headers.items():
            c_no = item['no']
            ws.write(0, c_no, item[self.T_HDR_NAM], item[self.T_HDR_FMT])
            if c_no >= self.DERIVED_C_NO:  # insert formula
                v = None
            else:
                v = entity_prp.get(item[self.T_HDR_NAM])
            if v is None:
                v = item.get(self.T_XPR, '')
            elif isinstance(v, list):
                v = '|'.join(v)
            ws.write(1, c_no, v, item[self.T_HDR_FMT])
            ws.write(2, c_no, item.get(self.R_HDR_TIT, ''), item[self.R_HDR_FMT])
            ws.write(3, c_no, item[self.R_HDR_NAM], item[self.R_HDR_FMT])
        ws.freeze_panes(4, 2)
        self.__set_header_validations(ws)
        self.__set_property_validations(ws)
        self.__set_column_widths(ws)
        col = self.__look_up_record_column_no(ProposalGenerator.REC_STS)
        ws.write(1, col, 'Pending', self.ty_hdr_fmt)

    def __make_named_ranges(self):
        named_ranges = {
            'Action': {'options': ['Add', 'Update', 'Remove', 'Move', 'No Change'], 'column': 0},
            'Priority': {'options': ['High', 'Medium', 'Low'], 'column': 2},
            'State': {'options': ['Accepted', 'Rejected', 'Deferred', 'Pending'], 'column': 4},
            'GroupType': {'options': ProposalGenerator.GROUP_TYPES, 'column': 6},
            'Type': {'options': ['array', 'boolean', 'integer', 'number', 'object', 'string', 'None'], 'column': 8},
            'TypeFormat': {'options': ['array', 'na', 'na', 'na', 'na', 'string', 'na'], 'column': 8, 'num_column': 2},
            'Format': {'options': ['n/a', 'object', 'items', 'string', 'number', 'integer', 'boolean', 'date-time',
                                   'date', 'time', 'email', 'idn-email', 'hostname', 'idn-hostname', 'ipv4', 'ipv6',
                                   'uri', 'uri-reference', 'iri', 'iri-reference', 'uri-template', 'json-pointer',
                                   'relative-json-pointer', 'regex'], 'column': 11},
            'ROGroupType': {'options': ['nested', 'abstract', 'master-data', 'reference-data',
                                        'work-product-component', 'nested-allOf', 'reference-data|master-data',
                                        'master-data|work-product-component',
                                        'master-data|work-product|work-product-component', '*'],
                            'column': 13},
            'FoR': {'options': ['UOM', 'UOM:<UnitQuantity>', 'UOM_via_property:<PropertyName>', 'CRS', 'DateTime',
                                'AzimuthReference'], 'column': 15},
            'Governance': {'options': ['Fixed', 'Open', 'Local'], 'column': 17},
            'IndexerHints': {'options': ['Y', '{"type":"object"}', '{"type":"nested"}', '{"type":"flattened"}'],
                             'column': 19},
            'YesNo': {'options': ['Y'], 'column': 21}
        }
        for name, definition in named_ranges.items():
            col = definition.get('column', 0)
            n_c = definition.get('num_column', 1)
            ops = definition.get('options', list())
            t_c = col + n_c - 1
            self.validation.write(0, t_c, name, self.bold)
            self.validation.write_column(1, t_c, ops)
            xls_utility.xl_rowcol_to_cell(1, 0)
            rng = '=Validation!{}'.format(xls_utility.xl_range_abs(1, col, 1 + len(ops) - 1, t_c))
            self.wb.define_name(name, rng)

    def set_auto_filters_and_add_empty_records(self):
        for item in self.sheets.values():
            last_row = item.get(self.LAST_ROW, self.ADDITIONAL_EMPTY_ROWS)
            sheet = item.get(self.SHEET)
            if sheet:
                last_row = self.add_empty_records_to_sheet(sheet, last_row - 3)
                sheet.autofilter(self.start_row - 1, self.min_col, last_row, self.max_col)

    def __header_names_and_formats(self) -> dict:
        result = {
            "A": {"no": 0, self.T_HDR_NAM: "Version", self.T_HDR_FMT: self.ty_hdr_fmt, self.R_HDR_NAM: "No",
                  self.R_HDR_FMT: self.ty_hdr_fmt, self.T_XPR: None},
            "B": {"no": 1, self.T_HDR_NAM: "Object Name", self.T_HDR_FMT: self.ty_hdr_fmt, self.R_HDR_TIT: "Properties",
                  self.R_HDR_NAM: "Name", self.R_HDR_FMT: self.r_hdr_blu, self.T_XPR: None},
            "C": {"no": 2, self.T_HDR_NAM: "Title", self.T_HDR_FMT: self.ty_hdr_fmt, self.R_HDR_NAM: "Title",
                  self.R_HDR_FMT: self.r_hdr_blu, self.T_XPR: None},
            "D": {"no": 3, self.T_HDR_NAM: "Description", self.T_HDR_FMT: self.ty_hdr_fmt,
                  self.R_HDR_NAM: "Description", self.R_HDR_FMT: self.r_hdr_blu, self.T_XPR: None},
            "E": {"no": 4, self.T_HDR_NAM: "Group Type", self.T_HDR_FMT: self.ty_hdr_fmt, self.R_HDR_NAM: "Type",
                  self.R_HDR_FMT: self.r_hdr_blu, self.T_XPR: None, self.R_REC_FMT: self.r_row_gry},
            "F": {"no": 5, self.T_HDR_NAM: "Governance Model", self.T_HDR_FMT: self.ty_hdr_fmt,
                  self.R_HDR_NAM: "Format",
                  self.R_HDR_FMT: self.r_hdr_blu, self.T_XPR: None, self.R_REC_FMT: self.r_row_gry},
            "G": {"no": 6, self.T_HDR_NAM: "Governance Authorities", self.T_HDR_FMT: self.ty_hdr_fmt,
                  self.R_HDR_NAM: "Frame of Reference", self.R_HDR_FMT: self.r_hdr_blu, self.T_XPR: None,
                  self.R_REC_FMT: self.r_row_gry},
            "H": {"no": 7, self.T_HDR_NAM: "Supported File Formats", self.T_HDR_FMT: self.ty_hdr_fmt,
                  self.R_HDR_NAM: "Constant", self.R_HDR_FMT: self.r_hdr_blu, self.T_XPR: None},
            "I": {"no": 8, self.T_HDR_NAM: "", self.T_HDR_FMT: self.ty_hdr_fmt, self.R_HDR_NAM: "Example",
                  self.R_HDR_FMT: self.r_hdr_blu, self.T_XPR: None},
            "J": {"no": 9, self.T_HDR_NAM: "", self.T_HDR_FMT: self.ty_hdr_fmt, self.R_HDR_TIT: "Attribution",
                  self.R_HDR_NAM: "Authority", self.R_HDR_FMT: self.r_hdr_grn, self.T_XPR: None},
            "K": {"no": 10, self.T_HDR_NAM: "", self.T_HDR_FMT: self.ty_hdr_fmt, self.R_HDR_NAM: "Publication",
                  self.R_HDR_FMT: self.r_hdr_grn, self.T_XPR: None},
            "L": {"no": 11, self.T_HDR_NAM: "", self.T_HDR_FMT: self.ty_hdr_fmt, self.R_HDR_NAM: "Revision",
                  self.R_HDR_FMT: self.r_hdr_grn, self.T_XPR: None},
            "M": {"no": 12, self.T_HDR_NAM: "", self.T_HDR_FMT: self.ty_hdr_fmt, self.R_HDR_TIT: "References",
                  self.R_HDR_NAM: "Referenced Object", self.R_HDR_FMT: self.r_hdr_red, self.T_XPR: None},
            "N": {"no": 13, self.T_HDR_NAM: "", self.T_HDR_FMT: self.ty_hdr_fmt, self.R_HDR_NAM: "RO Version",
                  self.R_HDR_FMT: self.r_hdr_red, self.T_XPR: None},
            "O": {"no": 14, self.T_HDR_NAM: "", self.T_HDR_FMT: self.ty_hdr_fmt, self.R_HDR_NAM: "RO Group Type",
                  self.R_HDR_FMT: self.r_hdr_red, self.T_XPR: None, self.R_REC_FMT: self.r_row_gry},
            "P": {"no": 15, self.T_HDR_NAM: "", self.T_HDR_FMT: self.ty_hdr_fmt, self.R_HDR_NAM: "Existing Standard",
                  self.R_HDR_FMT: self.r_hdr_red, self.T_XPR: None},
            "Q": {"no": 16, self.T_HDR_NAM: "", self.T_HDR_FMT: self.ty_hdr_fmt, self.R_HDR_TIT: "Behaviors",
                  self.R_HDR_NAM: "Is Required?", self.R_HDR_FMT: self.r_hdr_yel, self.T_XPR: None,
                  self.R_REC_FMT: self.r_row_gry},
            "R": {"no": 17, self.T_HDR_NAM: "", self.T_HDR_FMT: self.ty_hdr_fmt, self.R_HDR_NAM: "Is Derived?",
                  self.R_HDR_FMT: self.r_hdr_yel, self.T_XPR: None, self.R_REC_FMT: self.r_row_gry},
            "S": {"no": 18, self.T_HDR_NAM: "", self.T_HDR_FMT: self.ty_hdr_fmt, self.R_HDR_NAM: "Is Indexed?",
                  self.R_HDR_FMT: self.r_hdr_yel, self.T_XPR: None, self.R_REC_FMT: self.r_row_gry},
            "T": {"no": 19, self.T_HDR_NAM: "Action", self.T_HDR_FMT: self.ty_hdr_fmt, self.R_HDR_TIT: "Proposals",
                  self.R_HDR_NAM: "Action", self.R_HDR_FMT: self.r_hdr_lrd, self.T_XPR: None,
                  self.R_REC_FMT: self.r_row_gry},
            "U": {"no": 20, self.T_HDR_NAM: "Priority", self.T_HDR_FMT: self.ty_hdr_fmt, self.R_HDR_NAM: "Priority",
                  self.R_HDR_FMT: self.r_hdr_lrd, self.T_XPR: None, self.R_REC_FMT: self.r_row_gry},
            "V": {"no": 21, self.T_HDR_NAM: "", self.T_HDR_FMT: self.ty_hdr_fmt, self.R_HDR_NAM: "Proposal",
                  self.R_HDR_FMT: self.r_hdr_lrd, self.T_XPR: None},
            "W": {"no": 22, self.T_HDR_NAM: "", self.T_HDR_FMT: self.ty_hdr_fmt, self.R_HDR_NAM: "Operators",
                  self.R_HDR_FMT: self.r_hdr_lrd, self.T_XPR: None},
            "X": {"no": 23, self.T_HDR_NAM: "", self.T_HDR_FMT: self.ty_hdr_fmt, self.R_HDR_NAM: "Additional Comments",
                  self.R_HDR_FMT: self.r_hdr_lrd, self.T_XPR: None},
            "Y": {"no": 24, self.T_HDR_NAM: "State", self.T_HDR_FMT: self.ty_hdr_fmt, self.R_HDR_NAM: "State",
                  self.R_HDR_FMT: self.r_hdr_lrd, self.T_XPR: None, self.R_REC_FMT: self.r_row_sta},
            "Z": {"no": 25, self.T_HDR_NAM: "Object Name", self.T_HDR_FMT: self.ty_hdr_fmt,
                  self.R_HDR_TIT: "Final Output", self.R_HDR_NAM: "Name", self.R_HDR_FMT: self.ty_hdr_fmt,
                  self.T_XPR: '=IF(ISBLANK(B2),"",B2)', self.R_XPR: '=IF(ISBLANK(B{}),"",B{})',
                  self.R_REC_FMT: self.r_row_gry},
            "AA": {"no": 26, self.T_HDR_NAM: "Title", self.T_HDR_FMT: self.ty_hdr_fmt, self.R_HDR_NAM: "Title",
                   self.R_HDR_FMT: self.ty_hdr_fmt, self.T_XPR: '=IF(ISBLANK(C2),"",C2)',
                   self.R_XPR: '=IF(ISBLANK(C{}),"",C{})', self.R_REC_FMT: self.r_row_gry},
            "AB": {"no": 27, self.T_HDR_NAM: "Description", self.T_HDR_FMT: self.ty_hdr_fmt,
                   self.R_HDR_NAM: "Description", self.R_HDR_FMT: self.ty_hdr_fmt, self.T_XPR: '=IF(ISBLANK(D2),"",D2)',
                   self.R_XPR: '=IF(ISBLANK(D{}),"",D{})', self.R_REC_FMT: self.r_row_gry},
            "AC": {"no": 28, self.T_HDR_NAM: "Group Type", self.T_HDR_FMT: self.ty_hdr_fmt, self.R_HDR_NAM: "Type",
                   self.R_HDR_FMT: self.ty_hdr_fmt, self.T_XPR: '=IF(ISBLANK(E2),"",E2)',
                   self.R_XPR: '=IF(ISBLANK(E{}),"",E{})', self.R_REC_FMT: self.r_row_gry},
            "AD": {"no": 29, self.T_HDR_NAM: "Governance Model", self.T_HDR_FMT: self.ty_hdr_fmt,
                   self.R_HDR_NAM: "Format", self.R_HDR_FMT: self.ty_hdr_fmt, self.T_XPR: '=IF(ISBLANK(F2),"",F2)',
                   self.R_XPR: '=IF(ISBLANK(F{}),"",F{})', self.R_REC_FMT: self.r_row_gry},
            "AE": {"no": 30, self.T_HDR_NAM: "Governance Authorities", self.T_HDR_FMT: self.ty_hdr_fmt,
                   self.R_HDR_NAM: "Frame of Reference", self.R_HDR_FMT: self.ty_hdr_fmt,
                   self.T_XPR: '=IF(ISBLANK(G2),"",G2)', self.R_XPR: '=IF(ISBLANK(G{}),"",G{})',
                   self.R_REC_FMT: self.r_row_gry},
            "AF": {"no": 31, self.T_HDR_NAM: "Supported File Formats", self.T_HDR_FMT: self.ty_hdr_fmt,
                   self.R_HDR_NAM: "Constant", self.R_HDR_FMT: self.ty_hdr_fmt, self.T_XPR: '=IF(ISBLANK(H2),"",H2)',
                   self.R_XPR: '=IF(ISBLANK(H{}),"",H{})',
                   self.R_REC_FMT: self.r_row_gry},
            "AG": {"no": 32, self.T_HDR_NAM: "", self.T_HDR_FMT: self.ty_hdr_fmt, self.R_HDR_NAM: "Example",
                   self.R_HDR_FMT: self.ty_hdr_fmt, self.T_XPR: None, self.R_XPR: '=IF(ISBLANK(I{}),"",I{})',
                   self.R_REC_FMT: self.r_row_gry},
            "AH": {"no": 33, self.T_HDR_NAM: "", self.T_HDR_FMT: self.ty_hdr_fmt, self.R_HDR_NAM: "Referenced Object",
                   self.R_HDR_FMT: self.ty_hdr_fmt, self.T_XPR: None, self.R_XPR: '=IF(ISBLANK(M{}),"",M{})',
                   self.R_REC_FMT: self.r_row_gry},
            "AI": {"no": 34, self.T_HDR_NAM: "", self.T_HDR_FMT: self.ty_hdr_fmt, self.R_HDR_NAM: "RO Version",
                   self.R_HDR_FMT: self.ty_hdr_fmt, self.T_XPR: None, self.R_XPR: '=IF(ISBLANK(N{}),"",N{})',
                   self.R_REC_FMT: self.r_row_gry},
            "AJ": {"no": 35, self.T_HDR_NAM: "", self.T_HDR_FMT: self.ty_hdr_fmt, self.R_HDR_NAM: "RO Group Type",
                   self.R_HDR_FMT: self.ty_hdr_fmt, self.T_XPR: None, self.R_XPR: '=IF(ISBLANK(O{}),"",O{})',
                   self.R_REC_FMT: self.r_row_gry},
            "AK": {"no": 36, self.T_HDR_NAM: "", self.T_HDR_FMT: self.ty_hdr_fmt, self.R_HDR_NAM: "Is Required?",
                   self.R_HDR_FMT: self.ty_hdr_fmt, self.T_XPR: None, self.R_XPR: '=IF(ISBLANK(Q{}),"",Q{})',
                   self.R_REC_FMT: self.r_row_gry},
            "AL": {"no": 37, self.T_HDR_NAM: "", self.T_HDR_FMT: self.ty_hdr_fmt, self.R_HDR_NAM: "Is Derived?",
                   self.R_HDR_FMT: self.ty_hdr_fmt, self.T_XPR: None, self.R_XPR: '=IF(ISBLANK(R{}),"",R{})',
                   self.R_REC_FMT: self.r_row_gry},
            "AM": {"no": 38, self.T_HDR_NAM: "", self.T_HDR_FMT: self.ty_hdr_fmt, self.R_HDR_NAM: "Is Indexed?",
                   self.R_HDR_FMT: self.ty_hdr_fmt, self.T_XPR: None, self.R_XPR: '=IF(ISBLANK(S{}),"",S{})',
                   self.R_REC_FMT: self.r_row_gry}}
        return result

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
        for i in range(0, self.ADDITIONAL_EMPTY_ROWS):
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


if __name__ == '__main__':
    ProposalGenerator()
