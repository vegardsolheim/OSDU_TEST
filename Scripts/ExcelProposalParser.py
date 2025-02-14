import contextlib
import os
import re
import copy
import json
import openpyxl
import warnings
from typing import Union, Tuple

from Scripts.Constants import Constants
from Scripts.CommunityRepo import CommunityRepo
from Scripts.Logger import Logger
from Scripts.Utility import Utility
from Scripts.LocalRepo import LocalRepo
from Scripts.ProposalSheet import ProposalSheet
from Scripts.OsduSpellChecker import OsduSpellChecker
from Scripts.ProposalConstants import ProposalConstants
from Scripts.DerivedPropertiesAndRelationships import DerivedPropertiesAndRelationships
from Scripts.EntityDependencies import EntityDependencies
from Scripts.IncludedSchemaFragments import IncludedSchemaFragments
from Scripts.Progress import Progress
from Scripts.ItemsRequiringUpdates import ItemsRequiringUpdates


class ExcelProposalParser(object):
    CONST_TYPE = 0.26  # add explicit "type" keyword for const properties
    __ENTITY_NAME_RE = re.compile(f'^{Constants.ANY_ENTITY_PATTERN}$')

    def __init__(self, spell_checker: OsduSpellChecker, parse_all=False):
        Logger.stage_info_push('Parsing Proposal')
        self.spell = spell_checker
        self.parse_all = parse_all
        self.current_workbook = ''
        self.current_xlsx = ''
        self.schema = {}
        self.array_prp = None
        self.rework = {}
        self.is_side_car = False
        self.context = ''
        self.properties = None
        self.virtual_properties = None
        self.include_fragments = None
        self.pps = None  # proposed property sheet, parsed
        if self.parse_all:
            all_files = Utility.find_files(Constants.PROPOSALS_FOLDER, Constants.SCHEMA_ROOT,
                                           search_expression='*.xlsx')
        else:
            repo = LocalRepo()
            all_files = repo.find_files_to_update(Constants.PROPOSALS_FOLDER[0], Constants.EXCEL_EXTENSION)
        Progress.SCHEMAS_RANGE += len(all_files)
        for file in all_files:
            self.current_xlsx = file
            if self.__parse_this_workbook(file):
                Logger.stage_info_push(os.path.basename(file))
                self.__parse_one_proposal_file()
                Logger.stage_info_pop()
            Progress.increment_schemas()
        self.__fix_un_versioned_references()
        self.spell.export()
        Logger.stage_info_pop()

    @staticmethod
    def __parse_this_workbook(file: str) -> bool:
        return (
                not os.path.basename(file).startswith('~')
                and ProposalConstants.PROPOSAL_TEMPLATE not in file
        )

    def __parse_one_proposal_file(self):
        if not os.path.isfile(self.current_xlsx):  # moved file
            return
        self.current_workbook = os.path.basename(self.current_xlsx)
        self.is_side_car = False  # reset
        print(f'Working with {self.current_workbook}')
        self.group_type = os.path.basename(os.path.dirname(self.current_xlsx))
        warnings.filterwarnings('ignore', category=UserWarning, module='openpyxl')
        try:
            wb = openpyxl.load_workbook(filename=self.current_xlsx, data_only=True)
        except ValueError as err:
            Logger.log_error_or_warning(f'Error reading {self.current_xlsx};\n   Exception: {str(err)}')
            return
        main_entities = []
        self.named_objects = {}
        has_errors = False
        sheets = self.__get_sheets_to_process(wb)
        for sheet in sheets:
            pps = ProposalSheet(wb[sheet], sheet, self.group_type)
            has_errors = has_errors or pps.has_errors
            if pps.sem_version == ProposalSheet.NO_VERSION:
                self.named_objects[pps.entity_type] = pps
            else:
                main_entities.append(pps)
        for pps in main_entities:
            if pps.approval_state == ProposalSheet.REJECTED:
                continue
            self.pps = pps
            self.spell.context = self.current_xlsx
            self.__create_main_entity()
            if not has_errors:
                ItemsRequiringUpdates.done_with_required_update(ItemsRequiringUpdates.SCHEMAS, self.current_xlsx)
                ItemsRequiringUpdates.add_required_update(ItemsRequiringUpdates.SCHEMAS,
                                                          Constants.get_generated_path(self.current_xlsx))
            else:
                ItemsRequiringUpdates.add_required_update(ItemsRequiringUpdates.SCHEMAS, self.current_xlsx)
        wb.close()

    def __get_sheets_to_process(self, wb):
        sheets = copy.deepcopy(wb.sheetnames)
        if ProposalConstants.VALIDATION_SHEET in sheets:
            sheets.remove(ProposalConstants.VALIDATION_SHEET)  # we don't process the hidden sheet
        else:
            Logger.log_error_or_warning(f'Warning: the workbook {self.current_workbook} does not contain the (hidden) '
                                        f'{ProposalConstants.VALIDATION_SHEET} sheet.')

        if ProposalConstants.VIRTUAL_PROPERTIES_SHEET in sheets:
            self.virtual_properties = ProposalSheet.read_entity_properties(
                wb[ProposalConstants.VIRTUAL_PROPERTIES_SHEET])
            sheets.remove(ProposalConstants.VIRTUAL_PROPERTIES_SHEET)
        else:
            self.virtual_properties = None
        if ProposalConstants.INCLUDED_FRAGMENTS_SHEET in sheets:
            self.include_fragments = IncludedSchemaFragments(wb[ProposalConstants.INCLUDED_FRAGMENTS_SHEET])
            sheets.remove(ProposalConstants.INCLUDED_FRAGMENTS_SHEET)
        else:
            self.include_fragments = IncludedSchemaFragments(None)
        return sheets

    def __create_main_entity(self):
        self.properties = []
        self.array_prp = []
        versions = self.pps.sem_version.split('.')
        self.sem_version = self.pps.sem_version
        self.major = versions[0]
        self.minor = versions[1]
        self.patch = versions[2]
        self.context = f'workbook {self.current_workbook}; sheet {self.pps.sheet.title}'
        if self.__create_schema():
            self.__validate_name_consistency(self.pps.authoring)
            self.__milestone_specific_corrections(self.pps.authoring)
            if Utility.save_json(self.schema, self.pps.authoring):
                ItemsRequiringUpdates.schema_changed(self.pps.authoring)
        else:
            Logger.log_error_or_warning(
                f'Error: workbook {self.current_workbook} has not been saved with computed cells.'
            )
            ItemsRequiringUpdates.add_required_update(ItemsRequiringUpdates.SCHEMAS, self.current_xlsx)

    def __milestone_specific_corrections(self, path: str):
        kind = Constants.path_to_kind(path)
        if milestone_tag := CommunityRepo.milestone_for_kind(kind):
            tag_as_float = CommunityRepo.milestone_tag_as_float(milestone_tag)
            if tag_as_float > self.CONST_TYPE:
                self.__set_const_type_explicitly(self.schema)

    @staticmethod
    def __set_const_type_explicitly(schema: Union[dict, list]):
        if isinstance(schema, dict):
            if Constants.CONST in schema:
                ExcelProposalParser.__set_const_type(schema)
            else:
                for key, value in schema.items():
                    ExcelProposalParser.__set_const_type_explicitly(value)
        elif isinstance(schema, list):
            for element in schema:
                ExcelProposalParser.__set_const_type_explicitly(element)

    @staticmethod
    def __set_const_type(schema: dict):
        value = schema[Constants.CONST]
        if type(value) is float or type(value) is int:
            schema[Constants.TYPE] = Constants.NUMBER
        elif type(value) is bool:
            schema[Constants.TYPE] = Constants.BOOLEAN
        else:
            schema[Constants.TYPE] = Constants.STRING

    def __validate_name_consistency(self, authoring_path: str):
        e_xls = os.path.basename(self.current_xlsx)[:-5].replace(Constants.REF_DATA_SCHEMA_WORKBOOK_PREFIX, '')
        e_jsn = os.path.basename(authoring_path)[:-5]
        g_xls = os.path.basename(os.path.dirname(self.current_xlsx))
        g_jsn = os.path.basename(os.path.dirname(authoring_path))
        redo = False
        if e_xls != e_jsn:
            Logger.log_error_or_warning(f'Warning: Mismatch in name {e_xls}.xlsx versus {e_jsn}.json .')
            redo = True
        if g_xls != g_jsn:
            Logger.log_error_or_warning(
                f'Warning: Mismatch in group-type/folder {g_xls} ({e_xls}.xlsx) versus {g_jsn} ({e_jsn}.json) .'
            )
            redo = True
        if redo:
            ItemsRequiringUpdates.add_required_update(ItemsRequiringUpdates.SCHEMAS, self.current_xlsx)

    def __fix_un_versioned_references(self):
        latest_version = {}
        for file in Utility.find_files(Constants.AUTHORING_FOLDER, Constants.SCHEMA_ROOT):
            entity_version = os.path.basename(file)
            entity = entity_version.split('.')[0]
            other = latest_version.get(entity)
            if other is None:
                other = entity_version
            if entity_version >= other:
                latest_version[entity] = entity_version
        for file, d_ref in self.rework.items():
            schema = Utility.load_json(file)
            self.__traverse_and_look_for_d_ref(schema, latest_version)
            Utility.save_json(schema, file)

    def __traverse_and_look_for_d_ref(self, schema, latest_version):
        if isinstance(schema, dict):
            for key, value in schema.items():
                if key == Constants.D_REF:
                    entity = value.split(Constants.SEPARATOR_UNESCAPED)[-1]
                    self.__fix_d_ref(entity, key, latest_version, schema, value)
                else:
                    self.__traverse_and_look_for_d_ref(value, latest_version)
        elif isinstance(schema, list):
            for item in schema:
                self.__traverse_and_look_for_d_ref(item, latest_version)

    @staticmethod
    def __fix_d_ref(entity, key, latest_version, schema, value):
        if entity in latest_version:
            if value.startswith('../'):
                group_type = value.split(Constants.SEPARATOR_UNESCAPED)[1]
            else:
                group_type = Constants.ABSTRACT
            schema[key] = Constants.create_dollar_ref(group_type, latest_version[entity])

    def __create_schema(self) -> bool:
        if not self.__create_entity_schema_header():
            return False
        sheet_group_type = self.pps.header_obj_values.get(ProposalConstants.HDR_OBJ[ProposalConstants.HDR_GROUP_TYPE],
                                                          'None')
        if self.virtual_properties and self.virtual_properties.get_virtual_property_as_json():
            self.schema[Constants.OSDU_VIRTUAL_PROPERTIES] = self.virtual_properties.get_virtual_property_as_json()
        if not isinstance(sheet_group_type, str):
            return False
        self.__set_common_resources_version(sheet_group_type)
        container = self.__find_one_of()
        if container is not None:
            self.schema[Constants.ONE_OF] = container
            return True
        container, obj_prp = self.__create_group_type_common_schema(sheet_group_type)
        required = self.__add_properties(obj_prp)
        if len(required) > 0:
            container[Constants.REQUIRED] = required
        self.__check_side_car()
        return True

    def __set_common_resources_version(self, group_type: str):
        if group_type not in Constants.NO_SYSTEM_PROPERTIES_GROUP_TYPES:
            common_resources_version = self.include_fragments.get_fragment_version(Constants.ABSTRACT_COMMON_RESOURCES)
            self.schema[Constants.X_COMMON_RESOURCES_VERSION] = common_resources_version

    def __check_side_car(self):
        sc = None
        if self.is_side_car:
            for p in self.pps.properties:
                rfo = p.get(ProposalConstants.HDR_PRP[ProposalConstants.HDR_PRP_RFO])
                grp = p.get(ProposalConstants.HDR_PRP[ProposalConstants.HDR_PRP_GRP])
                found = rfo is not None and grp is not None
                if found:
                    name = p.get(ProposalConstants.HDR_PRP[ProposalConstants.HDR_PRP_NAM])
                    sc = self.__side_car_from_gty_rfo(name, grp, rfo)
                    break
        if sc is not None:
            self.schema[Constants.X_SIDE_CAR] = sc

    @staticmethod
    def __side_car_from_gty_rfo(prp_name: str, group_type: str, entity_type: str) -> Union[list, None]:
        pattern = Constants.create_pattern(group_type, entity_type)
        if side_car_spec := Constants.create_relationship_decoration(pattern):
            side_car_spec[0][Constants.SIDE_CAR_TO_REF] = prp_name
        return side_car_spec

    def __add_properties(self, prp):
        required = []
        for p in self.pps.properties:
            proposal = ProposalRecord(p, self.__validate_inclusion, self.spell, self.context)
            if proposal.is_valid() and p.get('State', 'n/a') != ProposalSheet.REJECTED:
                schema = {}
                required.extend(proposal.set_record(self, schema))
                if proposal.name == Constants.ONE_OF:
                    Logger.log_error_or_warning(f'Error: using reserved keyword oneOf as property name in '
                                                f'{self.context}')
                prp[proposal.name] = schema
        return required

    def import_from_sheet(self, prp_dict: dict, rfo: str, is_all_of: bool):
        if rfo in self.named_objects:
            self.context = f'workbook {self.current_workbook}; sheet {rfo}'
            pps = self.named_objects[rfo]
            title = pps.header_obj_values.get(ProposalConstants.HDR_OBJ[ProposalConstants.HDR_TITLE])
            if title and len(title) > 0 and Constants.TITLE not in prp_dict:
                prp_dict[Constants.TITLE] = title

            description = pps.header_obj_values.get(ProposalConstants.HDR_OBJ[ProposalConstants.HDR_DESCRIPTION])
            if description and len(description) > 0 and Constants.DESCRIPTION not in prp_dict:
                prp_dict[Constants.DESCRIPTION] = description
            one_ofs = self.__find_one_of_in_nested(pps.properties)
            if one_ofs is not None:
                prp_dict[Constants.ONE_OF] = one_ofs
                return  # done here, no further properties expected
            if is_all_of:
                self.__import_all_of_from_sheet(prp_dict, pps)
            elif len(pps.properties) > 0:
                for p in pps.properties:
                    self.__add_nested_member(p, prp_dict)
            elif pps.approval_state != ProposalSheet.REJECTED:  # don't panic if Rejected anyway.
                Logger.log_error_or_warning(
                    f'Error: workbook {self.current_workbook}; forgot to set review State in sheet {rfo}?'
                )
        else:
            records = [f' Object Name: "{key}", in sheet: "{sheet.sheet.title}"'
                       for key, sheet in self.named_objects.items()]

            list_of_names = "\n----- ".join(records)
            Logger.log_error_or_warning(
                f'Error: '
                f'{self.current_workbook}: the nested "{rfo}" reference cannot be found in any sheet.'
                f'\n---The list of known object names and sheet names: {list_of_names}'
            )

    def __import_all_of_from_sheet(self, prp_dict, pps):
        d = {Constants.TYPE: Constants.OBJECT}
        if prp_dict.get(Constants.TITLE):
            d[Constants.TITLE] = prp_dict.get(Constants.TITLE)
        if Constants.ALL_OF not in prp_dict:
            prp_dict[Constants.ALL_OF] = []
        prp_dict[Constants.ALL_OF].append(d)
        for p in pps.properties:
            all_of = False
            if p[ProposalConstants.HDR_PRP[ProposalConstants.HDR_PRP_NAM]] == Constants.ALL_OF:
                all_of = True
                d = {Constants.TYPE: Constants.OBJECT}
            self.__add_nested_member(p, d)
            if all_of:
                fragment = d.get(Constants.PROPERTIES, {}).get(Constants.ALL_OF)
                if len(fragment) > 0:
                    prp_dict[Constants.ALL_OF].append(fragment)

    def __add_nested_member(self, p, prp_dict):
        self.spell.context = self.current_workbook
        proposal = ProposalRecord(p, self.__validate_inclusion, self.spell, self.context)
        properties = prp_dict.get(Constants.PROPERTIES, {})
        if proposal.is_valid() and proposal.name and p.get('State', 'n/a') != ProposalSheet.REJECTED:
            self.__create_nested_member(properties, proposal, prp_dict)

    def __create_nested_member(self, properties: dict, proposal, prp_dict: dict):
        if Constants.PATTERN_PROPERTIES in prp_dict:
            key = Constants.PATTERN_PROPERTIES
            prp_dict[key][proposal.name] = {}
            fill_in_dict = prp_dict[key][proposal.name]
        elif Constants.ADDITIONAL_PROPERTIES in prp_dict and \
                not isinstance(prp_dict[Constants.ADDITIONAL_PROPERTIES], bool):
            key = Constants.ADDITIONAL_PROPERTIES
            fill_in_dict = prp_dict[key]
        else:
            key = Constants.PROPERTIES
            prp_dict[key] = properties
            prp_dict[key][proposal.name] = {}
            fill_in_dict = prp_dict[key][proposal.name]
        required = prp_dict.get(Constants.REQUIRED, [])
        required.extend(proposal.set_record(self, fill_in_dict))
        if len(required) > 0:
            prp_dict[Constants.REQUIRED] = required

    def __validate_inclusion(self, name, entity_type):
        if '.' not in entity_type:
            Logger.log_error_or_warning(
                f'Warning {self.current_workbook}: no schema version defined for {entity_type}'
            )
            if entity_type.endswith(Constants.JSON_EXTENSION):
                entity_type = entity_type.replace(Constants.JSON_EXTENSION, '')
            self.__validate_inclusion_set_rework(entity_type, name)
        else:
            # do we have a version number?
            parts = entity_type.split('.')
            if len(parts) >= 3:
                if not entity_type.endswith(Constants.JSON_EXTENSION):
                    entity_type += Constants.JSON_EXTENSION
            else:
                Logger.log_error_or_warning(
                    f'Warning {self.current_workbook}: this schema version is unexpected: {entity_type}'
                )
                entity_type = entity_type.split('.')[0]
                self.__validate_inclusion_set_rework(entity_type, name)
        return entity_type

    def __validate_inclusion_set_rework(self, entity_type, name):
        to_rework = self.rework.get(self.pps.authoring, {})
        to_rework[name] = entity_type
        self.rework[self.pps.authoring] = to_rework

    def __create_entity_schema_header(self) -> bool:
        name = self.pps.header_obj_values.get(ProposalConstants.HDR_OBJ[ProposalConstants.HDR_ENTITY_TYPE])
        if not name or not ExcelProposalParser.__ENTITY_NAME_RE.search(name):
            Logger.error_abort(f'Fatal Error: "{name}" is invalid as entity name, check B2 in {self.context}')
            return False
        gov_model = self.pps.header_obj_values.get(
            ProposalConstants.HDR_OBJ[ProposalConstants.HDR_GOV_MODEL])
        gov_authorities = self.pps.header_obj_values.get(
            ProposalConstants.HDR_OBJ[ProposalConstants.HDR_GOV_AUTHORITIES])
        supported_formats = self.pps.header_obj_values.get(
            ProposalConstants.HDR_OBJ[ProposalConstants.HDR_SUPPORTED_FORMATS])
        superseding_kind = self.pps.header_obj_values.get(
            ProposalConstants.HDR_OBJ[ProposalConstants.HDR_SUPERSEDING_KIND])
        self.schema = {
            Constants.OSDU_REVIEW_STATUS: self.pps.approval_state,
            Constants.X_SUPPORTED_FORMATS: [],
            Constants.X_GOVERNANCE_MODEL: gov_model,
            Constants.X_GOVERNANCE_AUTHORITIES: gov_model,
            Constants.D_ID: Constants.DOLLAR_ID.format(
                self.group_type, self.pps.entity_type, self.sem_version
            ),
            Constants.D_SCHEMA: Constants.JSON_SCHEMA_VERSION,
            Constants.TITLE: self.pps.header_obj_values.get(
                ProposalConstants.HDR_OBJ[ProposalConstants.HDR_TITLE],
                self.pps.entity_type,
            ),
            Constants.DESCRIPTION: self.pps.header_obj_values.get(
                ProposalConstants.HDR_OBJ[ProposalConstants.HDR_DESCRIPTION],
                f'Missing description for {self.pps.entity_type}',
            ),
            Constants.TYPE: Constants.OBJECT,
        }
        self.__set_governance(gov_model, gov_authorities, supported_formats, superseding_kind)
        return True

    def __set_governance(self, gov_model, gov_authorities, supported_formats, superseding_kind):
        if gov_model is None:
            self.schema = self.__delete_schema_key(self.schema, Constants.X_GOVERNANCE_MODEL)
        elif isinstance(gov_model, str):
            self.schema[Constants.X_GOVERNANCE_MODEL] = gov_model.upper()
        if gov_authorities is None or not isinstance(gov_authorities, str):
            self.schema = self.__delete_schema_key(self.schema, Constants.X_GOVERNANCE_AUTHORITIES)
        else:
            org_codes = gov_authorities.split(Constants.WORKBOOK_ARRAY_SEPARATOR)
            self.schema[Constants.X_GOVERNANCE_AUTHORITIES] = org_codes
        if supported_formats is None or not isinstance(supported_formats, str):
            self.schema = self.__delete_schema_key(self.schema, Constants.X_SUPPORTED_FORMATS)
        else:
            formats = supported_formats.split(Constants.WORKBOOK_ARRAY_SEPARATOR)
            self.schema[Constants.X_SUPPORTED_FORMATS] = formats
        if superseding_kind:
            self.schema[Constants.X_OSDU_SUPERSEDING_KIND] = superseding_kind

    @staticmethod
    def __delete_schema_key(schema: dict, key: str) -> dict:
        scratch = schema
        del scratch[key]
        return scratch

    def __create_group_type_common_schema(self, sheet_group_type: str):
        all_of = self.__default_all_of(sheet_group_type)
        extra_all_of = self.__find_all_of()
        for extra in extra_all_of:
            if extra not in all_of:
                all_of.append(extra)
        # append the main property container
        if len(all_of) == 0:  # skip the 'allOf'
            self.schema[Constants.PROPERTIES] = {}
            return self.schema, self.schema[Constants.PROPERTIES]
        else:
            obj = {
                Constants.TYPE: Constants.OBJECT,
                Constants.PROPERTIES: {}
            }
            if sheet_group_type in [Constants.ABSTRACT, Constants.CONTENT]:
                obj[Constants.TITLE] = self.pps.entity_type  # no anonymous objects for abstracts, please
            all_of.append(obj)
            self.schema[Constants.ALL_OF] = all_of
            return self.schema[Constants.ALL_OF][-1], self.schema[Constants.ALL_OF][-1][Constants.PROPERTIES]

    def __default_all_of(self, sheet_group_type: str):
        group_type = sheet_group_type.split('/')[0]
        sub_type = sheet_group_type.split('/')[-1]
        self.is_side_car = sub_type == Constants.SIDE_CAR
        all_of = []
        if group_type == Constants.MASTER_DATA_GROUP_TYPE:
            if self.__must_add_abstract_master(self.current_workbook, sub_type):
                all_of.append({Constants.D_REF:
                                   self.include_fragments.set_fragment_version_path(Constants.ABSTRACT_MASTER)})
            if sub_type == 'Facility':
                all_of.append({Constants.D_REF:
                                   self.include_fragments.set_fragment_version_path(Constants.ABSTRACT_FACILITY)})
            elif sub_type == 'Project':
                all_of.append({Constants.D_REF:
                                   self.include_fragments.set_fragment_version_path(Constants.ABSTRACT_PROJECT)})
        elif group_type == Constants.REFERENCE_DATA_GROUP_TYPE:
            all_of.append({Constants.D_REF:
                               self.include_fragments.set_fragment_version_path(Constants.ABSTRACT_REFERENCE_DATA)})
        elif group_type == 'work-product-component':
            all_of.extend([
                {Constants.D_REF:
                     self.include_fragments.set_fragment_version_path(Constants.ABSTRACT_WPC_GROUP_TYPE)},
                {Constants.D_REF:
                     self.include_fragments.set_fragment_version_path(Constants.ABSTRACT_WORK_PRODUCT_COMPONENT)}
            ])
            if sub_type == 'Activity':
                all_of.append(
                    {Constants.D_REF:
                         self.include_fragments.set_fragment_version_path(Constants.ABSTRACT_WPC_ACTIVITY)})
        elif group_type == Constants.DATASET_DATA_GROUP_TYPE:
            all_of.append(
                {Constants.D_REF:
                     self.include_fragments.set_fragment_version_path(Constants.ABSTRACT_DATASET)})
            if sub_type == 'File':
                all_of.append(
                    {Constants.D_REF:
                         self.include_fragments.set_fragment_version_path(Constants.ABSTRACT_FILE)})
            elif sub_type == 'FileCollection':
                all_of.append(
                    {Constants.D_REF:
                         self.include_fragments.set_fragment_version_path(Constants.ABSTRACT_FILE_COLLECTION)})
        return all_of

    @staticmethod
    def __must_add_abstract_master(entity_name: str, sub_type: str) -> bool:
        if sub_type == Constants.SIDE_CAR:
            return False
        return not any(
            entity_name.startswith(slim) for slim in Constants.SLIM_MASTER_TYPES
        )

    def __find_all_of(self) -> list:
        all_of = []
        to_delete = []
        for value in self.pps.properties:
            target = value.get(ProposalConstants.HDR_PRP[ProposalConstants.HDR_PRP_RFO], None)
            g_type = value.get(ProposalConstants.HDR_PRP[ProposalConstants.HDR_PRP_GRP], None)
            _, version = ProposalRecord.is_defined(value, ProposalConstants.HDR_PRP_ROV)
            if value.get(ProposalConstants.HDR_PRP[ProposalConstants.HDR_PRP_NAM], '') == Constants.ALL_OF \
                    and target and version:
                one = {
                    Constants.D_REF: f'../abstract/{target}.{version}{Constants.JSON_EXTENSION}'
                }
                if example := value.get(ProposalConstants.HDR_PRP[ProposalConstants.HDR_PRP_EXP]):
                    one[Constants.EXAMPLE] = json.loads(example)
                all_of.append(one)
                to_delete.append(value)
            elif value.get(ProposalConstants.HDR_PRP[ProposalConstants.HDR_PRP_NAM], '').startswith(Constants.ALL_OF) \
                    and g_type == Constants.NESTED:
                one = {}
                self.import_from_sheet(one, target, False)
                all_of.append(one)
                to_delete.append(value)
        for record in to_delete:
            self.pps.properties.remove(record)
        return all_of

    def __find_one_of(self) -> Union[list, None]:
        one_of = []
        to_delete = []
        for value in self.pps.properties:
            target = value.get(ProposalConstants.HDR_PRP[ProposalConstants.HDR_PRP_RFO], None)
            g_type = value.get(ProposalConstants.HDR_PRP[ProposalConstants.HDR_PRP_GRP], None)
            _, version = ProposalRecord.is_defined(value, ProposalConstants.HDR_PRP_ROV)
            if value.get(ProposalConstants.HDR_PRP[ProposalConstants.HDR_PRP_NAM], '').startswith(Constants.ONE_OF):
                if target == Constants.ABSTRACT and version:
                    one = {Constants.D_REF: f'../abstract/{target}.{version}{Constants.JSON_EXTENSION}'}
                    one_of.append(one)
                    to_delete.append(value)
                elif g_type == Constants.NESTED:
                    one = {}
                    self.import_from_sheet(one, target, False)
                    one_of.append(one)
                    to_delete.append(value)
        for record in to_delete:
            self.pps.properties.remove(record)
        if not one_of:
            return None
        if len(self.pps.properties) != 0:
            Logger.log_error_or_warning(
                f'Error: {self.current_workbook} additional properties in a "oneOf" schema fragment are not permitted.'
            )

        return one_of

    def __find_one_of_in_nested(self, properties: list) -> Union[list, None]:
        one_of = []
        to_delete = []
        for value in properties:
            target = value.get(ProposalConstants.HDR_PRP[ProposalConstants.HDR_PRP_RFO], None)
            g_type = value.get(ProposalConstants.HDR_PRP[ProposalConstants.HDR_PRP_GRP], None)
            _, version = ProposalRecord.is_defined(value, ProposalConstants.HDR_PRP_ROV)
            if value.get(ProposalConstants.HDR_PRP[ProposalConstants.HDR_PRP_NAM], '').startswith(Constants.ONE_OF):
                if target == Constants.ABSTRACT and version:
                    one = {Constants.D_REF: f'../abstract/{target}.{version}{Constants.JSON_EXTENSION}'}

                    one_of.append(one)
                    to_delete.append(value)
                elif g_type == Constants.NESTED:
                    one = {}
                    self.import_from_sheet(one, target, False)
                    one_of.append(one)
                    to_delete.append(value)
        for record in to_delete:
            properties.remove(record)
        if not one_of:
            return None
        if properties:
            Logger.log_error_or_warning(f'Error: {self.current_workbook} '
                                        f'additional properties in a "oneOf" schema fragment are not permitted.')
        return one_of


class ProposalRecord(object):
    def __init__(self, prp: dict, inclusion_validator, spell: OsduSpellChecker, context: str):
        self.context = context
        self.spell = spell
        self.default = None
        self.additional_properties = None
        self.natural_key = None
        self.inclusion_validator = inclusion_validator
        self.prp = prp
        self.title = self.__set_string(ProposalConstants.HDR_PRP_TIT)
        self.name = self.__set_string(ProposalConstants.HDR_PRP_NAM)
        self.__validate_property_name(self.name)
        self.type = self.__set_string(ProposalConstants.HDR_PRP_TYP, Constants.NONE_TYPE).lower()
        if self.type == Constants.NONE_TYPE:
            Logger.log_error_or_warning(f'Error: {context} missing type for property {self.name}')

        self.description = self.__set_string(ProposalConstants.HDR_PRP_DSC)
        self.example = self.__set_string(ProposalConstants.HDR_PRP_EXP)
        self.pattern = None
        self.__decode_example()
        self.group_type = self.__set_string(ProposalConstants.HDR_PRP_GRP)
        if self.group_type:
            self.group_type = self.group_type.lower()
        self.referenced_obj = self.__set_string(ProposalConstants.HDR_PRP_RFO)
        self.referenced_obj_version = self.__set_version_number(ProposalConstants.HDR_PRP_ROV)
        self.referenced_obj_group_type = self.__set_string(ProposalConstants.HDR_PRP_GRP)
        self.constant = self.__set_string(ProposalConstants.HDR_PRP_CON)
        self.__decode_constant()
        self.is_derived = self.__set_string(ProposalConstants.HDR_PRP_DRV)
        self.format = self.__set_string(ProposalConstants.HDR_PRP_FMT)
        self.indexer_hint = self.__set_string(ProposalConstants.HDR_PRP_IDX, Constants.INDEXER_DEFAULT_HINT)
        self.frame_of_reference = self.__set_string(ProposalConstants.HDR_PRP_FOR)
        self.attribution_authority = self.__set_string(ProposalConstants.HDR_PRP_ATA)
        self.attribution_publication = self.__set_string(ProposalConstants.HDR_PRP_ATP)
        self.attribution_revision = self.__set_string(ProposalConstants.HDR_PRP_ATR)
        self.existing_standard = self.__set_string(ProposalConstants.HDR_PRP_EST)
        if self.__set_boolean(ProposalConstants.HDR_PRP_REQ):
            self.required = [self.name]
        else:
            self.required = []
        self.__check_spelling()

    @staticmethod
    def __validate_property_name(name):
        if name is None or not isinstance(name, str):
            if name == 0:
                Logger.error_abort('Error: workbook with unevaluated formulas: open in Excel and save the file.')
            else:
                Logger.error_abort('Error: empty property name.')
        elif name in Constants.RESERVED_PROPERTY_NAMES:
            Logger.error_abort(f'Error: {name} is a reserved name and cannot be used as property name.')

    def is_valid(self):
        end = 'End'
        return self.description != end and self.type != end

    def __decode_example(self):
        if self.example is None or not isinstance(self.example, str):
            return
        with contextlib.suppress(json.JSONDecodeError):
            js = json.loads(self.example)
            if isinstance(js, dict):
                self.pattern = js.get(Constants.PATTERN)
                self.additional_properties = js.get(Constants.ADDITIONAL_PROPERTIES)
                self.default = js.get(Constants.DEFAULT)
                if self.pattern is not None or self.default is not None or \
                        self.additional_properties is not None:  # only then change example
                    self.example = js.get(Constants.EXAMPLE)
                elif self.type != Constants.STRING:  # else if target is a string, leave it untouched as string
                    self.example = js
            elif isinstance(js, list):
                self.example = js

    def __decode_constant(self):
        if self.constant is not None and isinstance(self.constant, str):
            with contextlib.suppress(json.JSONDecodeError):
                js = json.loads(self.constant)
                if isinstance(js, dict):
                    self.natural_key = js.get(Constants.X_NATURAL_KEY)
                    self.constant = js.get(Constants.CONST)

    def __check_spelling(self):
        errors = self.spell.check_text(self.name)
        errors.update(self.spell.check_text(self.description))
        errors.update(self.spell.check_text(self.title))
        if len(errors) > 0:
            Logger.log_spelling(f"Proposal {self.spell.context} Spelling [{self.name}]: {', '.join(errors)}")

    def __set_boolean(self, idx, default=False):
        is_set, value = self.is_defined(self.prp, idx)
        return value.strip().lower() == 'y' if is_set else default

    def __set_string(self, idx, default=None):
        is_set, value = self.is_defined(self.prp, idx)
        return value if is_set else default

    def __set_version_number(self, idx, default=None):
        is_set, value = self.is_defined(self.prp, idx)
        if is_set and Utility.assert_semantic_version_number(value):
            return value
        return default

    def set_record(self, ctx: ExcelProposalParser, prp_dict: dict):
        if isinstance(prp_dict, dict):
            self.__set_record_json_schema_properties(prp_dict)
            if self.referenced_obj_group_type == Constants.NESTED:
                self.__add_nested_structure(ctx, prp_dict)
            elif self.referenced_obj_group_type == Constants.NESTED_ALL_OF:
                self.__add_nested_structure(ctx, prp_dict, True)
            elif self.type == Constants.ARRAY:
                self.__add_array_items(prp_dict)
            else:
                self.create_pattern_or_dollar_ref(schema=prp_dict)
            return self.required

    def __add_array_items(self, prp_dict: dict):
        if self.referenced_obj in ProposalConstants.PRIMITIVES:
            prp_dict[Constants.ITEMS] = {Constants.TYPE: self.referenced_obj}
        else:
            prp_dict[Constants.ITEMS] = {}
            self.create_pattern_or_dollar_ref(schema=prp_dict[Constants.ITEMS])
            if Constants.TYPE not in prp_dict[Constants.ITEMS] and Constants.D_REF not in prp_dict[Constants.ITEMS]:
                typ, item = self.__item_type_and_item_from_format(self.format)
                if item is not None:
                    prp_dict[Constants.ITEMS][Constants.TYPE] = typ
                    prp_dict[Constants.ITEMS][Constants.ITEMS] = item
                elif typ is not None:
                    prp_dict[Constants.ITEMS][Constants.TYPE] = self.format
                else:
                    Logger.error_abort('Error: Unable to derive the value type for the array property "{}"'.format(
                        self.prp.get(ProposalConstants.HDR_PRP[ProposalConstants.HDR_PRP_NAM],
                                     'No Property Name')))

    @staticmethod
    def __item_type_and_item_from_format(format_str: Union[str, None]) -> Tuple[Union[str, None], Union[dict, None]]:
        # This supports nested array(array(type)) which is not supported by the Proposal workbooks yet.
        if (
                format_str in ProposalConstants.PRIMITIVES
                or format_str is not None
                and not format_str.startswith(Constants.ARRAY)
        ):
            return format_str, None
        elif format_str is None:  # this is a hopeless situation
            return None, None
        else:
            typ = Constants.ARRAY
            item_typ = format_str[format_str.find("(") + 1:format_str.rfind(")")]
            item_typ, item_schema = ProposalRecord.__item_type_and_item_from_format(item_typ)
            if item_schema is not None:
                item = {Constants.TYPE: item_typ, Constants.ITEMS: item_schema}
            elif item_typ is not None:
                item = {Constants.TYPE: item_typ}
            else:
                typ = None
                item = None
            return typ, item

    def __add_nested_structure(self, excel_proposal_parser: ExcelProposalParser, prp_dict: dict, is_all_of=False):
        target = prp_dict
        if self.type == Constants.ARRAY:
            prp_dict[Constants.TYPE] = self.type
            if is_all_of:
                prp_dict[Constants.ITEMS] = {Constants.ALL_OF: []}
            else:
                prp_dict[Constants.ITEMS] = {Constants.TYPE: Constants.OBJECT}
            target = prp_dict[Constants.ITEMS]
        excel_proposal_parser.import_from_sheet(target, self.referenced_obj, is_all_of)

    def __is_dollar_ref(self) -> bool:
        return self.referenced_obj_group_type == Constants.ABSTRACT

    def __is_array(self) -> bool:
        return self.type == Constants.ARRAY

    def __set_record_json_schema_properties(self, prp_dict: dict):
        if self.constant:
            prp_dict[Constants.CONST] = self.constant
        elif not self.__is_array() and self.__is_dollar_ref():
            self.create_pattern_or_dollar_ref(schema=prp_dict)
        elif self.type == f'{Constants.OBJECT}/{Constants.PATTERN_PROPERTIES.lower()}':
            prp_dict[Constants.TYPE] = Constants.OBJECT
            prp_dict[Constants.PATTERN_PROPERTIES] = {}
            prp_dict[Constants.ADDITIONAL_PROPERTIES] = False
        elif self.type == f'{Constants.OBJECT}/{Constants.ADDITIONAL_PROPERTIES.lower()}':
            prp_dict[Constants.TYPE] = Constants.OBJECT
            prp_dict[Constants.ADDITIONAL_PROPERTIES] = {Constants.TYPE: Constants.OBJECT,
                                                         Constants.ADDITIONAL_PROPERTIES: False}
        else:
            prp_dict[Constants.TYPE] = self.type

        if self.title:
            prp_dict[Constants.TITLE] = self.title
        if self.description:
            prp_dict[Constants.DESCRIPTION] = self.description
        self.set_record_decorations(prp_dict)

    def set_record_decorations(self, prp_dict: dict):
        if self.format in Constants.STRING_FORMATS or \
                    (isinstance(self.format, str) and self.format.startswith('int')):  # not pure JSON
            prp_dict[Constants.FORMAT] = self.format
            if self.format.startswith('int'):
                prp_dict[Constants.PATTERN] = Constants.ANY_NUMBER_PATTERN
        if self.example is not None:
            self.__example_or_enum(prp_dict)
        if self.pattern is not None and not self.__is_array():
            prp_dict[Constants.PATTERN] = self.pattern
        if self.default is not None:
            prp_dict[Constants.DEFAULT] = self.default
        if self.additional_properties is not None:
            prp_dict[Constants.ADDITIONAL_PROPERTIES] = self.additional_properties
        derived = self.__is_derived_value_for_schema_definition()
        if derived is not None:
            prp_dict[Constants.OSDU_DERIVED_TAG] = derived
        if self.indexer_hint != Constants.INDEXER_DEFAULT_HINT:
            with contextlib.suppress(json.JSONDecodeError):
                js = json.loads(self.indexer_hint)
                prp_dict[Constants.OSDU_INDEXING_TAG] = js
        if self.frame_of_reference:
            prp_dict[Constants.OSDU_FOR_TAG] = self.frame_of_reference
        if self.natural_key is not None:
            prp_dict[Constants.X_NATURAL_KEY] = self.natural_key
        if self.attribution_authority:
            prp_dict[Constants.OSDU_ATTRIBUTION_AUTHORITY] = self.attribution_authority
        if self.attribution_publication:
            prp_dict[Constants.OSDU_ATTRIBUTION_PUBLICATION] = self.attribution_publication
        if self.attribution_revision:
            prp_dict[Constants.OSDU_ATTRIBUTION_REVISION] = self.attribution_revision
        if self.existing_standard:
            prp_dict[Constants.OSDU_EXISTING_STANDARD] = self.existing_standard

    def __is_derived_value_for_schema_definition(self) -> Union[dict, None]:
        return (
            DerivedPropertiesAndRelationships.proposal_cell_to_json_schema(self.is_derived)
            if self.is_derived is not None and self.is_derived.startswith('Y')
            else None
        )

    def __example_or_enum(self, prp_dict: dict):
        example = self.example
        typ = prp_dict.get(Constants.TYPE, 'string')
        if isinstance(example, str):
            if example.startswith(f'{Constants.ENUM}:'):  # exception for enum
                ens = example[5:].split('|')
                prp_dict[Constants.ENUM] = ens
                return
            elif typ != Constants.STRING:  # PersistableReference strings must stay string!
                try:
                    example = json.loads(self.example)
                except Exception:
                    example = self.example  # keep unchanged
        prp_dict[Constants.EXAMPLE] = example

    def create_pattern_or_dollar_ref(self, n=None, p=None, prp=None, schema=None):
        if schema is None:
            return
        if n is None:
            n = self.name
        if p is None:
            p = self.prp
        is_rfo_set, ref_obj = self.is_defined(p, ProposalConstants.HDR_PRP_RFO)
        is_gty_set, ref_gty = self.is_defined(p, ProposalConstants.HDR_PRP_GRP)
        _, ref_ver = self.is_defined(p, ProposalConstants.HDR_PRP_ROV)
        if is_rfo_set and is_gty_set:
            if ref_gty.lower() == Constants.ABSTRACT:
                if is_rfo_set:
                    ref_obj = f'{ref_obj}.{ref_ver}'
                ref_obj = self.inclusion_validator(n, ref_obj)
                schema[Constants.D_REF] = Constants.create_dollar_ref(ref_gty.lower(), ref_obj)
            else:
                self.__set_item_type_if_unset(schema)
                ref_gty = self.__demultiplex_group_type(ref_gty, ref_obj)
                schema[Constants.PATTERN] = Constants.create_pattern(ref_gty, ref_obj)
        elif is_rfo_set or is_gty_set:  # something is incomplete - wildcards are acceptable but not empty cells
            Logger.log_error_or_warning(
                f'Warning for {self.context}: Incomplete relationship, only one of "Related Object" and '
                f'"RO Group Type" is populated for {self.name}'
            )
        elif self.pattern is not None:
            schema[Constants.PATTERN] = self.pattern

        if prp is not None:
            prp[self.name] = schema

    @staticmethod
    def __demultiplex_group_type(ref_gty: str, ref_obj: str) -> str:
        if ref_gty == Constants.MIXED_GROUP_TYPES:
            gts = []
            entities = ref_obj.split(Constants.WORKBOOK_ARRAY_SEPARATOR)
            for en in entities:
                if gt := EntityDependencies.group_type_for_entity_name(en):
                    gts.extend(gt)
                else:
                    return Constants.WORKBOOK_ARRAY_SEPARATOR.join(['master-data', 'reference-data',
                                                                    'work-product-component', 'work-product',
                                                                    'dataset'])  # give up
            ref_gty = Constants.WORKBOOK_ARRAY_SEPARATOR.join(gts)
        return ref_gty

    @staticmethod
    def __set_item_type_if_unset(schema: dict):
        is_not_const = schema.get(Constants.CONST, '') == ''
        if is_not_const and Constants.TYPE not in schema:  # declare type as string
            schema[Constants.TYPE] = Constants.STRING

    @staticmethod
    def is_defined(prp, idx):
        value = prp.get(ProposalConstants.HDR_PRP[idx], None)
        if value is not None and str(value).lower() != 'n/a':
            return True, value
        return False, None
