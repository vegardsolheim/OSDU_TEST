import os
import json
import argparse
import warnings
from typing import Union, Tuple
# noinspection PyPep8Naming
import xlsxwriter.worksheet as WS
import openpyxl
from openpyxl.worksheet.worksheet import Worksheet

from Scripts.Constants import Constants
from Scripts.Utility import Utility
from Scripts.Logger import Logger
from Scripts.OsduProposalTemplate import OsduProposalTemplate
from Scripts.ProposalConstants import ProposalConstants as Pc
from Scripts.ProposalGeneratorConstants import ProposalGeneratorConstants as Pgc
from Scripts.DerivedPropertiesAndRelationships import DerivedPropertiesAndRelationships
from Scripts.VirtualProperties import VirtualProperties
from Scripts.IncludedSchemaFragments import IncludedSchemaFragments


class Arguments(argparse.Namespace):
    def __init__(self):
        super().__init__()
        self.g = None
        self.e = None
        self.v = None
        self.overwrite = False
        self.update = False
        self.update_no_override = False
        self.status = OsduProposalTemplate.PENDING
        self.description = None
        self.governance = None


class ProposalGenerator(object):
    UPDATE_MESSAGE = '\n\nUpdated/Upgraded the {} proposal to\n{}\n\n' \
                     'Please open the updated/upgraded proposal workbook in Excel and save it.\n' \
                     'This will evaluate the formulae in the sheets, which would otherwise not\n' \
                     'be populated and the OsduSchemaComposer would throw errors on it.\n' \
                     'If everything appears correct, save the ".upd.xlsx" as the original proposal workbook.'

    def __init__(self, arguments=None):
        if arguments is None:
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
            parser.add_argument('-update', action='store_true',
                                help='Update the proposal to latest proposal version; no update.',
                                default=False)
            parser.add_argument('-update_no_override', action='store_true',
                                help='Do not override the final values, use formula only. Default: keep overrides, '
                                     'but mark them with red cell background for easy spotting.',
                                default=False)
            parser.add_argument('-status', type=str,
                                help=f'The schema review status; default "{OsduProposalTemplate.PENDING}".',
                                default=OsduProposalTemplate.PENDING)
            parser.add_argument('-description', type=str,
                                help='The main description for the (new) entity.',
                                default=None)
            parser.add_argument('-governance', type=str,
                                help='The governance mode for the new reference-data entity.',
                                default=None)
            arguments = parser.parse_args()
        self.arguments = arguments
        self.overwrite = arguments.overwrite
        self.folder = '<group-type>'
        self.entity_prp = None
        self.workbook = None
        self.workbook_path = None
        self.generated = None
        self.virtual_properties = None
        self.included_fragments = None
        self.hdr_lookup = {}
        self.rec_lookup = {}
        self.wb = None
        self.sheets = {}
        self.nested_sheet_template = None
        self.sem_version, self.new_version = self.__set_version_and_new_or_not(arguments)
        self.update = arguments.update or arguments.update_no_override
        self.status = arguments.status
        self.no_override = arguments.update_no_override  # only used with __update_proposal

        if isinstance(arguments.e, str):
            if self.update:
                self.__update_proposal(arguments.g, arguments.e)
                return  # done
            et = f'{arguments.g}{Constants.SEPARATOR_UNESCAPED}{arguments.e}' if arguments.g else arguments.e
            source = Utility.get_generated_path(et, False)
            if source is not None and os.path.isfile(source):
                self.workbook_path = source
                self.generated = Utility.load_json(source)
                print(f'Generating proposal based on {arguments.e}.')
                self.__generate(source)
            elif arguments.g in [*Constants.GROUP_TYPES, Constants.ABSTRACT] and \
                    arguments.g not in Constants.NESTED_OPTIONS:
                wb = f'{arguments.e}{Constants.EXCEL_EXTENSION}'
                wb = f'{Constants.REF_DATA_SCHEMA_WORKBOOK_PREFIX}{wb}' \
                    if arguments.g == Constants.REFERENCE_DATA_GROUP_TYPE else wb
                wb_path = str(os.path.join(Constants.SCHEMA_ROOT, *Constants.PROPOSALS_FOLDER, arguments.g, wb))
                self.__create_new(wb_path, arguments.g)
            else:
                gt = arguments.g
                if gt is None:
                    gt = 'missing group-type/folder name'
                Logger.error_abort(
                    f'Error: Cannot find {arguments.e} source in Generated folder or invalid folder/group-type {gt}.'
                )

        else:
            Logger.error_abort('Error: no argument(s) supplied')

    @staticmethod
    def __set_version_and_new_or_not(arguments: argparse.Namespace) -> Tuple[Union[str, None], bool]:
        old_version = '.'.join(arguments.e.split('.')[-3:])
        if arguments.e and arguments.v and arguments.e.endswith(arguments.v):
            return None, False
        new_version = arguments.v if arguments.v is not None else old_version
        return new_version, old_version != new_version

    def __create_new(self, workbook: str, group_type: str):
        print(f'Creating {workbook}')
        self.workbook = OsduProposalTemplate(workbook)
        self.workbook_path = workbook
        self.entity_prp = self.__create_entity_properties(group_type)
        self.__default_properties(group_type)
        self.__setup_main_sheet(self.generated)
        if group_type not in [Constants.ABSTRACT, 'data-collection', 'manifests', 'type']:
            self.__set_included_fragment_defaults(self.entity_prp)
            self.workbook.add_fragment_version_sheet(self.included_fragments)
            self.workbook.add_virtual_properties_sheet(self.virtual_properties)
        os.makedirs(os.path.dirname(self.workbook_path), exist_ok=True)
        self.workbook.save()

    def __default_properties(self, group_type: str):
        self.generated = {Constants.PROPERTIES: {}}
        if group_type == Constants.CONTENT:
            self.generated = {Constants.ALL_OF: [{Constants.D_REF: '../abstract/AbstractContent.1.0.0.json'}]}

    def __setup_main_sheet(self, schema=None) -> Worksheet:
        ws = self.workbook.add_main_sheet(self.entity_prp)
        self.__scan_properties(ws, schema)
        self.workbook.validation.hide()
        self.__set_auto_filters()
        return ws

    def __setup_nested_sheet(self) -> Worksheet:
        return self.workbook.add_nested_sheet(self.entity_prp)

    def __set_auto_filters(self):
        self.workbook.set_auto_filters_and_add_empty_records()

    def __generate(self, source: str):
        wb_path = self.__create_workbook_path_and_check(source)
        self.workbook_path = wb_path
        self.workbook = OsduProposalTemplate(wb_path, status=self.status)
        self.entity_prp = self.__extract_entity_properties()
        self.__setup_main_sheet()
        if self.folder != Constants.ABSTRACT:
            self.included_fragments = IncludedSchemaFragments(self.generated, self.new_version)
            self.workbook.add_fragment_version_sheet(self.included_fragments)
            self.workbook.add_virtual_properties_sheet(self.virtual_properties)
        elif self.virtual_properties.value_dict:  # preserve virtual properties although not needed
            self.workbook.add_virtual_properties_sheet(self.virtual_properties)
        self.workbook.save()

    def __scan_properties(self, ws: WS, schema=None, start_idx=0):
        if schema is None:
            schema = self.generated
            if self.entity_prp[Pgc.HDR_GTY] not in [Constants.ABSTRACT, Constants.DATA_COLLECTION,
                                                    Constants.MANIFEST, Constants.CONTENT]:
                schema = schema.get(Constants.PROPERTIES, {}).get(Constants.SYS_DATA, {})
                if len(schema) == 0:  # try SDU
                    schema = self.generated.get(Constants.PROPERTIES, {}).get(Constants.SYS_DATA.title(), {})

        prp = self.__get_properties_dictionary(schema)
        if prp is None:
            if 'oneOf' in schema:
                Logger.error_abort('Error: Proposals do not support "oneOf" JSON keywords. '
                                   'Please edit JSON in Authoring manually.')
            elif Constants.D_REF in schema:
                start_idx = self.__add_all_of_d_ref_record(ws, schema, start_idx)
            for one_of in schema.get(Constants.ALL_OF, []):
                start_idx = self.__scan_properties(ws, one_of, start_idx=start_idx)
        elif not self.__is_extension(schema):
            required = schema.get(Constants.REQUIRED, [])
            for k, p in prp.items():
                if isinstance(p, bool) and k == Constants.ADDITIONAL_PROPERTIES:
                    continue  # skip this, it will have been added in the Example column
                record = self.__make_property_record_start(k, p, required)
                self.workbook.add_record_to_sheet(ws, record, start_idx)
                start_idx += 1
        return start_idx

    @staticmethod
    def __get_properties_dictionary(schema: dict) -> Union[dict, None]:
        return next((schema[p] for p in [Constants.PROPERTIES, Constants.PATTERN_PROPERTIES] if p in schema),
                    {Constants.ADDITIONAL_PROPERTIES: schema[Constants.ADDITIONAL_PROPERTIES]} if
                    Constants.ADDITIONAL_PROPERTIES in schema else None)

    def __add_all_of_d_ref_record(self, ws: WS, schema: dict, start_idx: int) -> int:
        ref = schema[Constants.D_REF]
        is_abstraction = False
        for test in Pgc.ABSTRACTIONS:
            is_abstraction = is_abstraction or test in ref
        if not is_abstraction:
            record = self.__make_property_record_start('allOf', schema, [])
            self.workbook.add_record_to_sheet(ws, record, start_idx)
            start_idx += 1
        return start_idx

    @staticmethod
    def __is_extension(schema: dict) -> bool:
        result = False
        if isinstance(schema, dict):
            properties = schema.get(Constants.PROPERTIES, {})
            e_prp = properties.get(Constants.EXTENSION_PROPERTIES, {})
            result = len(properties) == 1 and schema.get(Constants.TYPE) == Constants.OBJECT and e_prp.get(
                Constants.TYPE) == Constants.OBJECT
        return result

    def __make_property_record_start(self, name: str, prp: dict, required: list) -> dict:
        result = {Pgc.REC_NAM: name}
        if isinstance(prp, dict) and 'oneOf' in prp:
            Logger.error_abort('Error: Proposals do not support "oneOf" JSON keywords. '
                               'Please edit JSON in Authoring manually.')
        else:
            self.__make_property_record(prp, result, name, required)
        return result

    def __make_property_record(self, prp, result, name, required):
        result[Pgc.REC_TIT] = prp.get(Constants.TITLE, '')
        result[Pgc.REC_DSC] = prp.get(Constants.DESCRIPTION, '')
        example = self.__prepare_example(prp)
        result[Pgc.REC_EXA] = example
        if 'enum' in prp:
            result[Pgc.REC_EXA] = f"{Constants.ENUM}:{'|'.join(prp.get(Constants.ENUM, []))}"
        result[Pgc.REC_ACT] = OsduProposalTemplate.NO_CHANGE  # this is default
        if not self.update:
            result[Pgc.REC_STS] = OsduProposalTemplate.ACCEPTED  # new version should use Accepted for No Change
        self.__set_flags(name, required, prp, result)
        self.__set_attribution_and_standard(prp, result)
        is_const = self.__make_constant(prp, result)
        if not is_const:
            self.__make_non_const_property_record(prp, result, name)

    def __make_non_const_property_record(self, prp, result, name):
        t = ''
        if Constants.D_REF in prp or Constants.ALL_OF in prp:
            t = Constants.OBJECT  # default for $ref is object
        result[Pgc.REC_TYP] = prp.get(Constants.TYPE, t)
        result[Pgc.REC_TYP] = self.__get_dictionary_type(prp, result[Pgc.REC_TYP])
        t = result[Pgc.REC_TYP]
        if t == Constants.ARRAY:
            self.__make_array(prp, result, name)
        else:
            self.__make_simple_property(prp, result)

    @staticmethod
    def __get_dictionary_type(schema: dict, default_type: str) -> str:
        pattern_properties = schema.get(Constants.PATTERN_PROPERTIES)
        additional_properties = schema.get(Constants.ADDITIONAL_PROPERTIES)
        if isinstance(pattern_properties, dict):
            return f'{default_type}/{Constants.PATTERN_PROPERTIES}'
        elif isinstance(additional_properties, dict):
            return f'{default_type}/{Constants.ADDITIONAL_PROPERTIES}'
        return default_type

    @staticmethod
    def __prepare_example(prp: dict) -> str:
        example = prp.get(Constants.EXAMPLE, '')
        relations = (prp.get(Constants.OSDU_RELATIONSHIP) or
                     prp.get(Constants.ITEMS, {}).get(Constants.OSDU_RELATIONSHIP))
        if relations is None:  # this is not a relationship, pattern needs to be merged with example
            pattern = prp.get(Constants.PATTERN) or prp.get(Constants.ITEMS, {}).get(Constants.PATTERN)
            default = prp.get(Constants.DEFAULT)
            additional_properties = prp.get(Constants.ADDITIONAL_PROPERTIES)
            ex = {}
            if pattern is not None:
                ex[Constants.PATTERN] = pattern
            if default is not None:
                ex[Constants.DEFAULT] = default
            if additional_properties is not None and not additional_properties:
                ex[Constants.ADDITIONAL_PROPERTIES] = False
            if ex:
                if example != '':
                    ex[Constants.EXAMPLE] = example
                example = ex
        if isinstance(example, (dict, list)):
            example = json.dumps(example)
        return example

    @staticmethod
    def __set_attribution_and_standard(prp: dict, result: dict):
        if Constants.OSDU_ATTRIBUTION_AUTHORITY in prp:
            result[Pgc.REC_AUT] = prp[Constants.OSDU_ATTRIBUTION_AUTHORITY]
        if Constants.OSDU_ATTRIBUTION_PUBLICATION in prp:
            result[Pgc.REC_PUB] = prp[Constants.OSDU_ATTRIBUTION_PUBLICATION]
        if Constants.OSDU_ATTRIBUTION_REVISION in prp:
            result[Pgc.REC_REV] = prp[Constants.OSDU_ATTRIBUTION_REVISION]
        if Constants.OSDU_EXISTING_STANDARD in prp:
            result[Pgc.REC_STD] = prp[Constants.OSDU_EXISTING_STANDARD]

    @staticmethod
    def __set_flags(name: str, required: list, prp: dict, result: dict):
        result[Pgc.REC_IRQ] = 'Y' if name in required else 'N'
        indexing_hint = prp.get(Constants.OSDU_INDEXING_TAG)
        if indexing_hint is None:
            result[Pgc.REC_IDX] = 'Y'  # default is Yes
        else:
            result[Pgc.REC_IDX] = json.dumps(indexing_hint, separators=(",", ":"))
        derived = prp.get(Constants.OSDU_DERIVED_TAG)
        result[Pgc.REC_IDR] = DerivedPropertiesAndRelationships.json_schema_to_proposal_cell(derived)

    def __make_array(self, prp: dict, result: dict, parent_name: str):
        item = prp.get(Constants.ITEMS, {})
        typ = self.__get_array_type_from_item(item)
        result[Pgc.REC_FMT] = typ
        self.__make_relationship(item, result)
        sheet_name = self.__create_sheet_name(result, item)
        if Constants.PROPERTIES in item:
            self.__duplicate_decorations_in_item(prp, item)
            self.__set_up_nested_sheet(result, item, sheet_name, parent_name, Constants.NESTED)
        elif Constants.ALL_OF in item:
            self.__set_up_nested_sheet(result, item, sheet_name, parent_name, Constants.NESTED_ALL_OF)
        if Constants.D_REF in item:
            self.__make_d_ref(item, result)

    @staticmethod
    def __get_array_type_from_item(item: dict) -> str:
        typ = item.get(Constants.TYPE, '')
        if typ == Constants.ARRAY:
            inner_item = item.get(Constants.ITEMS, {})
            typ = ProposalGenerator.__get_array_type_from_item(inner_item)
            typ = f'array({typ})'
        return typ

    def __set_up_nested_sheet(self, result: dict, item: dict, sheet_name: str, prp_name: str, group_type: str,
                              array=True):
        name = self.__singularise(sheet_name) if array else sheet_name
        result[Pgc.REC_RFO] = name
        result[Pgc.REC_RGT] = group_type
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
        if name.endswith('s') and not name.endswith('Status') and not name.endswith('Properties'):  # R2 style schemas
            name = name[:-1]
        return name

    def __make_simple_property(self, prp: dict, result: dict):
        result[Pgc.REC_FMT] = prp.get(Constants.FORMAT, '')
        result[Pgc.REC_FOR] = prp.get(Constants.OSDU_FOR_TAG, '')
        if Constants.D_REF in prp:
            self.__make_d_ref(prp, result)
        self.__make_relationship(prp, result)
        prp_name = result.get(Pgc.REC_NAM)
        sheet_name = self.__create_sheet_name(result)
        if Constants.PROPERTIES in prp or Constants.PATTERN_PROPERTIES in prp or Constants.ADDITIONAL_PROPERTIES in prp:
            self.__set_up_nested_sheet(result, prp, sheet_name, prp_name, Constants.NESTED, False)
        elif Constants.ALL_OF in prp:
            self.__set_up_nested_sheet(result, prp, sheet_name, prp_name, Constants.NESTED_ALL_OF)

    @staticmethod
    def __create_sheet_name(result: dict, item=None) -> str:
        if isinstance(item, dict) and Constants.TITLE in item:
            name = item.get(Constants.TITLE)
        else:
            name = result.get(Pgc.REC_TIT, '')
            if len(name) == 0:
                name = result.get(Pgc.REC_NAM, 'UnknownStructure')
        name = name.replace(' ', '')
        if len(name) > 31:  # Excel limitation
            name = name[:30]
        return name

    @staticmethod
    def __make_relationship(prp: dict, result: dict):
        relations = prp.get(Constants.OSDU_RELATIONSHIP)
        if relations is not None:
            grp = []
            ent = []
            for rel in relations:
                if Constants.GROUP_TYPE_LABEL in rel:
                    grp.append(rel[Constants.GROUP_TYPE_LABEL])
                if Constants.ENTITY_TYPE_LABEL in rel:
                    ent.append(rel[Constants.ENTITY_TYPE_LABEL])
            if not ent:  # for totally open relationships
                ent.append('*')
            if not grp:  # for totally open relationships
                grp.append('*')

            result[Pgc.REC_RFO] = '|'.join(ent)
            gts = ProposalGenerator.__set_group_type_relationship(grp)
            if gts == Constants.MIXED_GROUP_TYPES:
                ets = []
                for et in ent:
                    if et not in ets:
                        ets.append(et)
                ent = ets
            result[Pgc.REC_RFO] = '|'.join(ent)
            result[Pgc.REC_RGT] = gts

    @staticmethod
    def __set_group_type_relationship(grp: list) -> str:
        if len(grp) == 1:
            return grp[0]
        first_grp = grp[0]
        #  return the homogeneous group-type or a constant Pc.MIXED_GROUP_TYPES if mixed.
        return next(
            (Constants.MIXED_GROUP_TYPES for o_grp in grp[1:] if first_grp != o_grp),
            first_grp,
        )

    def __make_d_ref(self, prp: dict, result: dict):
        if result[Pgc.REC_TYP] == Constants.ARRAY:
            result[Pgc.REC_FMT] = Constants.OBJECT
        ref = prp[Constants.D_REF]
        if ref.startswith('http'):
            self.__sdu_decode_d_ref(ref, result)
        else:
            result[Pgc.REC_RFO] = ref.split('/')[-1].split('.')[0]
            if '/' not in ref:
                result[Pgc.REC_RGT] = self.entity_prp[Pgc.HDR_GTY]
            else:
                result[Pgc.REC_RGT] = ref.split('/')[1]
            result[Pgc.REC_ROV], comment = self.__object_version_from_d_ref(ref)
            if comment:
                result[Pgc.REC_ACM] = comment
                result[Pgc.REC_ACT] = OsduProposalTemplate.UPDATE

    def __object_version_from_d_ref(self, d_ref: str) -> Tuple[str, Union[str, None]]:
        gt = d_ref.split('/')[1] if '/' in d_ref else Constants.ABSTRACT
        comment = None
        current_version = '.'.join(d_ref.split('/')[-1].split('.')[-4:-1])
        if gt == Constants.ABSTRACT and self.new_version:  # no change unless a new version is requested
            fragment = '.'.join(d_ref.split('/')[-1].split('.')[:-4])
            latest_version = self.included_fragments.get_latest_fragment_version(fragment)
            if latest_version != current_version:
                comment = f'Abstract schema fragment version updated from {current_version} to {latest_version}'
                current_version = latest_version
        return current_version, comment

    @staticmethod
    def __sdu_decode_d_ref(ref: str, result: dict):
        parts = ref.split('/')
        result[Pgc.REC_RFO] = parts[-2]
        if result[Pgc.REC_RFO].startswith('Abstract'):
            result[Pgc.REC_RGT] = 'abstract'
        else:
            result[Pgc.REC_RGT] = parts[-3]
        result[Pgc.REC_ROV] = '1.0.0'

    @staticmethod
    def __make_constant(prp: dict, result: dict) -> bool:
        constant = prp.get(Constants.CONST)
        is_const = constant is not None
        natural_key = prp.get(Constants.X_NATURAL_KEY)
        if isinstance(constant, str):
            t = 'string'
        elif isinstance(constant, int):
            t = 'integer'
        elif isinstance(constant, float):
            t = 'number'
        else:
            t = ''
        if is_const:
            result[Pgc.REC_TYP] = t
            result[Pgc.REC_DSC] = prp.get(Constants.DESCRIPTION, '')
            if natural_key is not None:
                result[Pgc.REC_CON] = json.dumps({Constants.CONST: constant, Constants.X_NATURAL_KEY: natural_key})
            else:
                result[Pgc.REC_CON] = constant
        elif natural_key is not None:
            result[Pgc.REC_CON] = json.dumps({Constants.X_NATURAL_KEY: natural_key})
        return is_const

    def __create_workbook_path_and_check(self, source: str) -> str:
        source = self.__adjust_sem_version_number_in_path(source)
        entity = os.path.basename(source).replace(Constants.JSON_EXTENSION, Constants.EXCEL_EXTENSION)
        self.folder = os.path.basename(os.path.dirname(source))
        fn = f'{Constants.REF_DATA_SCHEMA_WORKBOOK_PREFIX}{entity}' \
            if self.folder == Constants.REFERENCE_DATA_GROUP_TYPE else entity
        wb_path = str(os.path.join(Constants.SCHEMA_ROOT, *Constants.PROPOSALS_FOLDER, self.folder, fn))
        if os.path.isfile(wb_path):
            if self.overwrite:
                print(f'Warning: overwrite existing {wb_path}')
            else:
                Logger.error_abort(f'Error: Proposal already exists {wb_path}')
        return wb_path

    def __create_entity_properties(self, group_type: str) -> dict:
        fn = os.path.basename(self.workbook_path).replace(Constants.EXCEL_EXTENSION, '')
        parts = fn.split('.')
        if len(parts) < 4:
            Logger.error_abort(
                f"Incorrect entity.version structure {fn.replace(Constants.EXCEL_EXTENSION, '')}"
                f" - it should be SomeEntity.2.3.4")
        version = '.'.join(parts[-3:])  # with xlsx extension
        en = fn.replace(f'.{version}', '').replace(Constants.REF_DATA_SCHEMA_WORKBOOK_PREFIX, '')
        description = self.arguments.description or f'Enter a meaningful description for {en}.'
        result = {
            Pgc.HDR_VER: version,
            Pgc.HDR_NAM: en,
            Pgc.HDR_TIT: en,
            Pgc.HDR_DSC: description,
            Pgc.HDR_GTY: group_type,
            Pgc.HDR_SSK: '',
            Pgc.HDR_SNS: Pgc.DEFAULT_NAMESPACE  # Use new constant from the ProposalGeneratorConstants "osdu:wks"
        }

        if group_type == 'reference-data':
            result[Pgc.HDR_GOV] = self.arguments.governance or 'Local'
            result[Pgc.HDR_AUT] = 'OSDU'  # let's be brave and claim that
        else:
            result[Pgc.HDR_GOV] = ''
            result[Pgc.HDR_AUT] = ''
        self.generated = {}
        self.__set_virtual_property_defaults(result)
        return result

    def __extract_entity_properties(self) -> dict:
        title = Constants.kind_to_entity_name(Constants.path_to_kind(self.workbook_path))  # default title from file
        default_kind = 'ns:wks:<Group Type>--NoObjectName:NoVersion'
        kind = self.generated.get(Constants.X_SCHEMA_SOURCE, default_kind)
        side_car = self.generated.get(Constants.X_SIDE_CAR)

        # Extract namespace from existing kind or use default
        if kind != default_kind:
            existing_namespace = kind.split(':')[0]
        else:
            existing_namespace = Pgc.DEFAULT_NAMESPACE

        result = {Pgc.HDR_VER: self.__get_sem_version_number(kind),
                  Pgc.HDR_TIT: self.generated.get(Constants.TITLE, title),
                  Pgc.HDR_DSC: self.generated.get(Constants.DESCRIPTION, 'No Description'),
                  Pgc.HDR_GOV: self.generated.get(Constants.X_GOVERNANCE_MODEL, ''),
                  Pgc.HDR_AUT: self.generated.get(Constants.X_GOVERNANCE_AUTHORITIES, ''),
                  Pgc.HDR_SFT: '|'.join(self.generated.get(Constants.X_SUPPORTED_FORMATS, [])),
                  Pgc.HDR_SCH_NS: existing_namespace}
        if kind == default_kind:
            result[Pgc.HDR_GTY] = self.folder
            result[Pgc.HDR_NAM] = result[Pgc.HDR_TIT]
        else:
            result[Pgc.HDR_NAM] = kind.split(':')[-2].split(Constants.SEPARATOR_UNESCAPED)[-1]
            result[Pgc.HDR_GTY] = kind.split(':')[-2].split(Constants.SEPARATOR_UNESCAPED)[0]
        if result[Pgc.HDR_GTY] == result[Pgc.HDR_NAM]:  # this is not a real group-type
            result[Pgc.HDR_GTY] = self.folder  # derive pseudo group-type from path
        if result[Pgc.HDR_GTY] == Constants.MASTER_DATA_GROUP_TYPE:  # 'master-data'
            self.__set_master_sub_type(result, side_car)
        elif result[Pgc.HDR_GTY] == Constants.WPC_GROUP_TYPE:  # 'work-product-component'
            self.__set_wpc_sub_type(result, side_car)
        self.__set_included_fragment_defaults(result)
        self.__set_virtual_property_defaults(result)
        return result

    def __set_virtual_property_defaults(self, result: dict):
        vp = self.generated.get(Constants.OSDU_VIRTUAL_PROPERTIES, {})
        group_type = result[Pgc.HDR_GTY]
        if not vp and group_type not in [Constants.ABSTRACT, Constants.CONTENT]:
            if group_type == Constants.MASTER_DATA_FACILITY:
                priorities = [{Constants.PATH: 'data.FacilityName'}]
            elif group_type == Constants.MASTER_DATA_PROJECT:
                priorities = [{Constants.PATH: 'data.ProjectName'}]
            else:
                priorities = [{Constants.PATH: 'data.Name'}]  # default
            if priorities:
                vp[Constants.VIRTUAL_DEFAULT_NAME] = \
                    Constants.create_virtual_property_structure(Constants.STRING, priorities)
            priorities = None
            if group_type.startswith('master-data'):
                priorities = [{Constants.PATH: 'data.SpatialLocation'}]
            elif group_type.startswith(Constants.WPC_GROUP_TYPE):
                priorities = [{Constants.PATH: 'data.SpatialArea'},
                              {Constants.PATH: 'data.SpatialPoint'}]
            if priorities:
                vp[Constants.VIRTUAL_DEFAULT_LOCATION] = \
                    Constants.create_virtual_property_structure(Constants.OBJECT, priorities)
        self.virtual_properties = VirtualProperties(vp)

    def __set_included_fragment_defaults(self, result: dict):
        self.included_fragments = IncludedSchemaFragments(result[Pgc.HDR_GTY])

    def __set_master_sub_type(self, result: dict, side_car: Union[list, None]):
        if side_car is not None:
            result[Pgc.HDR_GTY] = Constants.MASTER_DATA_SIDE_CAR
        else:
            prp = self.generated.get(Constants.PROPERTIES, {}).get(Constants.SYS_DATA, {}).get(Constants.ALL_OF, {})

            for one in prp:
                d_ref = one.get(Constants.D_REF, '')
                if Constants.ABSTRACT_PROJECT in d_ref:
                    result[Pgc.HDR_GTY] = Constants.MASTER_DATA_PROJECT
                elif Constants.ABSTRACT_FACILITY in d_ref:
                    result[Pgc.HDR_GTY] = Constants.MASTER_DATA_FACILITY

    def __set_wpc_sub_type(self, result: dict, side_car: Union[list, None]):
        if side_car is not None:
            result[Pgc.HDR_GTY] = 'work-product-component/SideCar'
        else:
            result[Pgc.HDR_GTY] = self.__wpc_abstraction()

    def __wpc_abstraction(self) -> str:
        result = 'work-product-component'
        all_of = self.generated.get(Constants.PROPERTIES, {}).get(Constants.SYS_DATA, {}).get(Constants.ALL_OF, [])
        for one in all_of:
            d_ref = one.get(Constants.D_REF) if isinstance(one, dict) else None
            if d_ref is not None and Constants.ABSTRACT_WPC_ACTIVITY in d_ref:
                return f'{result}/Activity'
        return result

    def __get_sem_version_number(self, kind: str) -> str:
        sm = self.sem_version if self.sem_version is not None else kind.split(':')[-1]
        parts = sm.split('.')
        if len(parts) == 3:
            for v in parts:
                try:
                    int(v)
                except ValueError:
                    Logger.log_error_or_warning(f'Error: invalid semantic version number "{sm}"; expected: 2.3.1')

        else:
            Logger.log_error_or_warning(f'Error: invalid semantic version number "{sm}"; expected: 2.3.1')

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

    @staticmethod
    def __extract_nested_structure_info(schema: dict, name: str, group_type: str, parent_name='') -> dict:
        # special stunt to recover the title of the first object in any allOf
        if Constants.ALL_OF in schema and Constants.OBJECT == schema[Constants.ALL_OF][0].get(Constants.TYPE, ''):
            if candidate := schema[Constants.ALL_OF][0].get(Constants.TITLE):
                parent_name = candidate
        return {
            Pgc.HDR_NAM: name,
            Pgc.HDR_TIT: schema.get(Constants.TITLE, parent_name),
            Pgc.HDR_DSC: schema.get(Constants.DESCRIPTION, ''),
            Pgc.HDR_GTY: group_type,
            Pgc.HDR_VER: '0.0.0' if parent_name == '' else parent_name,
        }

    def __update_proposal(self, group_type: str, entity_name: str):
        if not entity_name:
            exit('Error: no proposal to update.')
        et = entity_name if Constants.SEPARATOR_UNESCAPED in entity_name \
            else f'{group_type}{Constants.SEPARATOR_UNESCAPED}{entity_name}'
        proposal_source = Utility.get_proposal_path(et, False)
        if not proposal_source:
            exit('Error: no proposal to update.')
        schema_source = Utility.get_generated_path(entity_name, False)
        self.generated = Utility.load_json(schema_source)
        vp = self.generated.get(Constants.OSDU_VIRTUAL_PROPERTIES, {})
        self.virtual_properties = VirtualProperties(vp)
        fn = os.path.splitext(os.path.basename(proposal_source))[0]
        self.sem_version = '.'.join(fn.split('.')[-3:])
        self.workbook_path = proposal_source.replace(Constants.EXCEL_EXTENSION, f'.upd{Constants.EXCEL_EXTENSION}')

        self.workbook = OsduProposalTemplate(self.workbook_path, self.status)
        self.included_fragments = IncludedSchemaFragments(self.generated, None)
        self.__read_workbook(proposal_source)
        self.workbook.add_fragment_version_sheet(self.included_fragments)
        os.makedirs(os.path.dirname(self.workbook_path), exist_ok=True)
        self.workbook.save()
        print(self.UPDATE_MESSAGE.format(fn, self.workbook_path))

    def __read_workbook(self, source):
        warnings.filterwarnings('ignore', category=UserWarning, module='openpyxl')
        wb = openpyxl.load_workbook(filename=source, data_only=True)
        sheets = wb.sheetnames
        for sheet in sheets:
            if sheet != Pc.VALIDATION_SHEET:
                self.__update_sheet(wb[sheet], sheet)
        if Pc.VIRTUAL_PROPERTIES_SHEET not in sheets and \
                self.entity_prp.get(Pc.HDR_OBJ[Pc.HDR_GROUP_TYPE], '') in Constants.GROUP_TYPES:
            self.workbook.add_virtual_properties_sheet(self.virtual_properties)
        wb.close()

    def __update_sheet(self, sheet: Worksheet, sheet_name: str):
        self.entity_prp = self.__extract_header_properties_from_sheet(sheet)
        if sheet_name == Pc.VIRTUAL_PROPERTIES_SHEET:
            self.workbook.add_virtual_properties_sheet(self.virtual_properties)
            return
        if sheet_name == self.sem_version:
            ws = self.__setup_main_sheet({})
        else:
            ws = self.__setup_nested_sheet()
        headers, properties, override = self.__extract_properties_from_sheet(sheet)
        self.__copy_sheet_values(ws, headers, properties, override)

    def __copy_sheet_values(self, sheet: Worksheet, headers: dict, properties: list,
                            override: bool):
        for start_idx, row in enumerate(properties):
            record = {col: row[col] for col in Pc.HDR_PRP if col in headers and col in row}
            for col in Pc.HDR_REVIEW:
                if col in headers and col in row:
                    record[col] = row[col]
            self.workbook.add_record_to_sheet(sheet, record, start_idx)
            if override and not self.no_override:
                for k, v in row.items():
                    if isinstance(k, int):
                        self.workbook.override_cell(sheet, start_idx, k, v)
                        print(f'Override: {headers[k]}: {v}')
        self.workbook.set_auto_filters_and_add_empty_records()

    @staticmethod
    def __extract_header_properties_from_sheet(sheet: Worksheet) -> dict:
        result = {}
        headers = {}
        for row in sheet.iter_rows():
            row_no = row[0].row
            if row_no == Pc.HDR_OBJ_ROW:
                ProposalGenerator.__read_sheet_header(row, headers)
            elif row_no == Pc.HDR_OBJ_ROW + 1:
                for cell in row:
                    col = headers.get(cell.column)
                    if col is not None:
                        if col not in result:
                            result[col] = cell.value
                        elif result[col] != cell.value:
                            print('Overridden value?')
            else:
                # Set default namespace if not specified
                if Pgc.HDR_SCH_NS not in result:
                    result[Pgc.HDR_SCH_NS] = Constants.DEFAULT_SCHEMA_NAMESPACE
                return result
        # Set default namespace if not specified
        if Pgc.HDR_SCH_NS not in result:
            result[Pgc.HDR_SCH_NS] = Constants.DEFAULT_SCHEMA_NAMESPACE
        return result

    def __extract_properties_from_sheet(self, sheet: Worksheet) -> Tuple[dict, list, bool]:
        override = False
        rows = []
        headers = {}
        for row in sheet.iter_rows():
            row_no = row[0].row
            if row_no == Pc.HDR_PRP_ROW:
                self.__read_sheet_header(row, headers)
            elif row_no > Pc.HDR_PRP_ROW:
                result, override = self.__read_and_detect_overrides_in_row(row, headers, override)
                if result:
                    rows.append(result)
        return headers, rows, override

    def __read_and_detect_overrides_in_row(self, row, headers, override) -> Tuple[dict, bool]:
        result = {}
        for cell in row:
            col = headers.get(cell.column)
            if col is not None and cell.value is not None:
                if col not in result:
                    result[col] = cell.value
                elif result[col] != cell.value:
                    result[cell.column] = cell.value
                    override = True
                    if self.no_override:
                        action = 'Overrides removed'
                    else:
                        action = 'Overrides kept and highlighted.'
                    Logger.log_error_or_warning(
                        f'Warning: final values were overridden: {result[col]} -> {cell.value}. '
                        f'Action: {action}'
                    )
        return result, override

    @staticmethod
    def __read_sheet_header(row, headers: dict):
        for cell in row:
            if cell.value is not None:
                headers[cell.column] = cell.value
                if cell.value not in headers:
                    headers[cell.value] = cell.column