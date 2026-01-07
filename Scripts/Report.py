import html
import json
import os
import pathlib
from typing import Tuple

from Scripts.ChangeReport import ChangeReport, MigrationGuide
from Scripts.CommunityRepo import CommunityRepo
from Scripts.Constants import Constants
from Scripts.DdmsFootprint import DdmsFootprintInventory
from Scripts.DomainManagement import DomainDescriptions, EntityDomainAssignments, DomainAssignment
from Scripts.EntityDependencies import EntityDependencies
from Scripts.EntityInfo import EntityInfo
from Scripts.EntityTypeToMarkdown import EntityTypeToMarkdown
from Scripts.ErDiagram import SimpleErDiagram
from Scripts.IndexerHintsReport import IndexerHintsReport
from Scripts.ItemsRequiringUpdates import ItemsRequiringUpdates
from Scripts.Logger import Logger
from Scripts.MigrationGuideInventory import MigrationGuideInventory
from Scripts.PPDMLists import PPDMLists
from Scripts.ProposalInventory import ProposalInventory
from Scripts.ReferenceValueManifestReader import ReferenceValueManifestReader
from Scripts.SchemaInfo import SchemaInfo
from Scripts.SupportedFormatsReport import SupportedFormatsReport
from Scripts.TypeCatalog import TypeCatalog
from Scripts.UserGuide import UsageGuide
from Scripts.Utility import Utility
from Scripts.VirtualProperties import VirtualProperties
from Scripts.VirtualPropertiesReport import VirtualPropertiesReport
from Scripts.WorkedExamples import WorkedExamples


class Report(object):
    ENTITY_TYPE_TO_MD = EntityTypeToMarkdown()
    __DOMAIN_ASSOC = EntityDomainAssignments()
    __PPDM_INVENTORY = None
    CUM_NAME = 0
    PARENT_TYPE = 1
    VALUE_TYPE = 2
    REQUIRED = 3
    TITLE = 4
    DESCRIPTION = 5
    PATTERN = 6
    FORMAT = 7
    FOR = 8
    SKIP_IDX = 9
    DERIVED = 10
    EXAMPLE = 11
    HDR_2 = '##'
    HDR_3 = '###'
    CUMULATIVE_NAME = 'cumulativeName'
    COLUMNS = [CUMULATIVE_NAME, 'parentType', Constants.TYPE, 'required', 'title', 'description',
               Constants.PATTERN, 'format',
               Constants.OSDU_FOR_TAG, Constants.OSDU_INDEXING_TAG, Constants.OSDU_DERIVED_TAG,
               Constants.X_NATURAL_KEY, Constants.EXAMPLE]
    RIGHT_ARROW_SEPARATOR = ' &rarr; '
    RELATIONSHIP = '{}' + RIGHT_ARROW_SEPARATOR + '[{}]({})'
    RV_COLUMNS = ['Name', 'Code', 'Description', 'Authority', 'Publication']
    CONTEXT = ''
    NA = 'n/a'
    COL_SEP = '|'
    FMT = '* [{}]({})'
    HDR_FMT = '* {}: [{}]({})'
    COMMUNITY_LINK = True
    TOTAL_COUNT = 'Total number of schemas in this group-type: {}'
    TITLE_OVERVIEW = 'List of the Latest Entity Versions'
    TITLE_SUPERSEDED = 'List of all Superseded Entity Versions'
    GROUP_TYPE_GUIDE = {}  # Usage Guide documentation look-up

    def __init__(self, entity: str, dependencies: dict, workbook_reader: ReferenceValueManifestReader,
                 suppressed_items: list):
        self.group_type = ''
        self.workbook_reader = workbook_reader
        self.dependencies = dependencies
        self.suppressed_items = suppressed_items
        self.entity = entity
        self.entity_wo_group = entity.split(Constants.SEPARATOR_UNESCAPED)[-1]
        self.definitions = None
        self.is_deprecated = False
        self.is_deprecated_prefix = 'None'
        self.description_in_context = []
        all_properties = []
        path = Utility.get_generated_path(entity)
        self.md_path = Utility.make_md_path(path)
        if not os.path.isfile(path):
            Logger.log_error_or_warning(f'The entity {entity} does not exist: {path}')
            return
        schema = Utility.load_json(path)
        self.CONTEXT = entity
        self.all_structures_as_sheets = {entity: []}
        self.current_structure = entity
        self.kind = schema.get(Constants.X_SCHEMA_SOURCE, 'ns:wks:None:0.0.0')
        cumulative_name = ' '
        self.spatial_priority = VirtualProperties.get_default_priority_from_schema(schema,
                                                                                   Constants.VIRTUAL_DEFAULT_LOCATION)
        self.name_priority = VirtualProperties.get_default_priority_from_schema(schema, Constants.VIRTUAL_DEFAULT_NAME)
        self.spatial_priority_actual = {}
        self.definitions = schema.get('definitions')
        self.__process_schema(schema, cumulative_name, all_properties, ' ')
        VirtualPropertiesReport.finalize(self.kind)
        all_properties = self.__inject_individual_properties_sub_headers(all_properties)
        self.__create_report(entity, schema, all_properties, path)

    def __create_report(self, entity, schema, all_properties, path):
        md_path = Utility.make_md_path(path)
        self.group_type = os.path.basename(os.path.dirname(path))
        kind = schema.get(Constants.X_SCHEMA_SOURCE, 'Not defined')
        version = '1.0.0' if kind == Constants.SYSTEM_PROPERTIES_KIND else kind.split(':')[-1]

        title, schema_status = self.__get_title_and_status(entity, schema)
        lines = [
            '<a name="TOC"></a>', '', '### Table of Contents', '', '[[_TOC_]]', '',
            f'# {title} {schema_status}',
        ]

        if Constants.DESCRIPTION in schema:
            lines.extend(schema[Constants.DESCRIPTION].split('\n'))
        self.__report_side_car_info(schema, lines)
        if Constants.DEPRECATED in schema.get(Constants.DESCRIPTION):
            lines.append('* **_Warning: Stop using this entity._**')
        lines.append(f'* Source `kind` (`{Constants.X_SCHEMA_SOURCE}`): `{kind}`')
        lines.extend(self.__report_type_meta(schema, md_path))
        self.__links_to_json_schemas(kind, entity, path, md_path, lines)
        self.__back_to_overview(lines)
        lines.extend(self.__domain_report(kind))
        self.__add_diagrams(title, path, md_path, lines)
        lines.extend(['', f'# {title} Properties', ''])
        cn, n = self.__is_there_more_than_one_header(all_properties)  # start chapter number (or not) (h2)
        lines.extend(
            [f'## {cn}Table of {title}{self.__system_or_not_system_properties(schema)} Properties (Version {version})',
             ' ', ]
        )

        self.__add_table_header(lines, Constants.REPORT_COLUMNS)
        n_properties = len(all_properties)
        n2 = 0  # chapter count for second level IndividualProperties chapters (h3)
        for idx, item in enumerate(all_properties):
            if isinstance(item, str):  # new table
                skip_table_header = idx + 1 < n_properties and isinstance(all_properties[idx+1], str)
                if lines[-1].strip() != '':  # another header was added already, skip link
                    self.__back_to_overview(lines)
                n = n if item.startswith(Report.HDR_3) else n + 1  # h2 number
                n2 = n2 + 1 if item.startswith(Report.HDR_3) else n2  # h3 number
                level = Report.HDR_3 if item.startswith(Report.HDR_3) else Report.HDR_2
                h_num = f'{n}.{n2}' if item.startswith(Report.HDR_3) else str(n)
                item_title = item.replace(Report.HDR_3, '')  # remove the hack from the title
                item_title = item_title + self.__determine_header_suffix(all_properties, idx)  # only one group?
                lines.extend(['', f'{level} {h_num}. Table of {title} Data Properties, Section {item_title}', ''])
                if skip_table_header:  # jump into next subsection, no properties to list
                    continue
                self.__add_table_header(lines, Constants.REPORT_COLUMNS)
            else:
                parts = [item[p] for p in Report.COLUMNS]
                lines.append(self.COL_SEP + self.COL_SEP.join(parts) + self.COL_SEP)

        self.__reference_values(lines)
        self.__used_by_table(lines)
        self.__back_to_overview(lines)
        self.__report_notes(lines)
        self.__back_to_overview(lines)
        lines.append('# Copyright Notice')
        license_text = schema.get(Constants.LICENSE_KEY, 'Error retrieving license text.').split('\\n')
        lines.append(f'_**{license_text[0].strip()}**_ <br/>')
        lines.append(f'_{license_text[-1].strip()}_')
        Utility.save_md(lines, md_path)
        MigrationGuide.update_guide(entity, md_path)
        ItemsRequiringUpdates.done_with_required_update(ItemsRequiringUpdates.DOCUMENTATION_MDS, md_path)

    @staticmethod
    def __determine_header_suffix(all_properties: list, idx: int) -> str:
        """if a section contains more than one 'object', add ' and Properties following', else blank."""
        previous_second_level = Report.__extract_second_level(all_properties[idx+1])
        for i in range(idx+1, len(all_properties)):
            item = all_properties[i]
            if isinstance(item, dict):
                second_level = Report.__extract_second_level(item)
                if second_level !=  previous_second_level and previous_second_level != Constants.SYS_DATA:
                    return ' and Properties following'
            elif isinstance(item, str):  # done with this second level
                return ''
        return ''

    def __add_diagrams(self, title: str, generated_json_path: str, md_path: str, lines: list):
        sections = SimpleErDiagram.get_image_references(title, generated_json_path, md_path)
        for section in sections:
            lines.extend(section)
            self.__back_to_overview(lines)

    @staticmethod
    def __is_there_more_than_one_header(all_properties: list) -> Tuple[str, int]:
        """method to determine whether a header numbering is required - only one header, then no numbering"""
        ch = ''
        n = sum(isinstance(item, str) for item in all_properties)
        if n > 0:
            ch = '1. '
            n = 1
        return ch, n

    @staticmethod
    def __report_proposal(path: str, md_path: str, lines: list):
        folder = os.path.basename(os.path.dirname(path))
        generated_schema = os.path.basename(path)
        if xls := ProposalInventory.get_proposal(folder, generated_schema):
            folder, file_name = Report.__proposal_dir_and_file_name(xls)
            proposal = f'{Constants.MEMBER_PROPOSALS_URL}{folder}/{file_name}' if Report.COMMUNITY_LINK \
                else pathlib.Path(os.path.relpath(xls, os.path.dirname(md_path))).as_posix()
            lines.append(
                f'* Link to &rarr; Proposal workbook [{file_name}]({proposal})'
                f' — (the link refers to a resource in the OSDU Member GitLab)'
            )

    @staticmethod
    def __proposal_dir_and_file_name(xls_path: str) -> Tuple[str, str]:
        return os.path.basename(os.path.dirname(xls_path)), os.path.basename(xls_path)

    def __report_side_car_info(self, schema: dict, lines: list):
        side_car = schema.get(Constants.X_SIDE_CAR)
        if isinstance(side_car, list):
            lines.append('* **This is a side-car object**, which delivers bounded context for the domain, extending:')
            for sc in side_car:
                entity = sc.get(Constants.ENTITY_TYPE_LABEL, Constants.ANY_OBJECT)
                group_type = sc.get(Constants.GROUP_TYPE_LABEL, Constants.ANY_GROUP)
                sc_name = f'{Constants.DEFAULT_KIND_AUTHORITY}:{Constants.WKS}:' \
                          f'{group_type}{Constants.SEPARATOR_UNESCAPED}{entity}:*.*.*'
                prp_name = sc.get(Constants.SIDE_CAR_TO_REF, '')
                entity_type = f'{group_type}{Constants.SEPARATOR_UNESCAPED}{entity}'
                if entity != Constants.ANY_OBJECT:
                    md_file = self.ENTITY_TYPE_TO_MD.find_markdown_for_entity(entity_type)
                    md_file = pathlib.Path(Utility.get_relative_path(md_file, os.path.dirname(self.md_path))).as_posix()
                    lines.append(f'   * `{sc_name}` &rarr; [{entity}]({md_file}) '
                                 f'via relationship property `{prp_name}`')
                else:
                    lines.append(f'   * `{sc_name}`')
            if len(side_car) == 0:  # to any type
                sc_name = f'{Constants.DEFAULT_KIND_AUTHORITY}:{Constants.WKS}:{Constants.ANY_GROUP}' \
                          f'{Constants.SEPARATOR_UNESCAPED}{Constants.ANY_OBJECT}:*.*.*'
                lines.append(f'   * `{sc_name}`')

    @staticmethod
    def __report_notes(lines: list):
        lines.extend(
            (
                '',
                '# About the Report',
                '',
                'The report presents the un-wrapped schema, i.e. any schema fragment inclusions are '
                'chased and included. The nested structure of the schema is represented by a "." notation. '
                'Example:',
                '```',
                '{',
                '  "PropertyBlock": {',
                '    "NestedProperty": "Value"',
                '  }',
                '}',
                '```',
                'This results into the "Cumulative Name" `PropertyBlock.NestedProperty`.',
                'The documentation of the `PropertyBlock` object will appear in _italic_.',
                '',
                'DEPRECATED properties or sub-structures are marked with ~~strike through text~~.',
                '',
                'Arrays are indicated in "Cumulative Name" by `[]`.',
                '',
                'In some places the schema uses the `oneOf` JSON schema keyword. The array '
                'members represent schema options or alternatives. Only one option is realized '
                'in a specific record. For the documentation the alternatives are listed in '
                'the "Parent Type" column with the `oneOf[n]` label; "n" represents the running '
                'number of the option in the `oneOf` array.',
                ''
            )
        )

    @staticmethod
    def __system_or_not_system_properties(schema: dict) -> str:
        return (
            ' System'
            if schema.get(Constants.PROPERTIES, {}).get(Constants.SYS_ID) is not None
            else ""
        )

    @staticmethod
    def __report_type_meta(schema: dict, md_path: str) -> list:
        lines = []
        if kind := schema.get(Constants.X_SCHEMA_SOURCE):
            status = 'Never bootstrapped (not deployed)' \
                if kind == Constants.SYSTEM_PROPERTIES_KIND \
                else SchemaInfo.get_schema_status(kind)
            major = Constants.major_version_from_kind(kind)
            experimental = ' - Experimental schema, which will be updated in place and require re-indexing of data.' \
                if major == "0" else ''
            lines.append(f'* Schema status: {status}{experimental}')
            milestone, tag = CommunityRepo.milestone_for_kind(kind)
            if milestone and tag and kind != Constants.SYSTEM_PROPERTIES_KIND:
                lines.append(f'* First deployed with milestone {milestone}, tag {tag}')
        governance_model = Constants.get_governance_model(schema)
        governance_authorities = Constants.get_governance_authorities(schema)
        ref_val = Constants.is_schema_a_reference_data_type(schema)
        if len(governance_authorities) > 0:
            lines.append(f"* Governance Authorities: {', '.join(governance_authorities)}")
        if ref_val:
            Report.__reference_value_links(kind, governance_model, md_path, lines)
        if Constants.X_SUPPORTED_FORMATS in schema:
            formats = Constants.formatted_comma_separated_list(schema)
            lines.append(f'* Supported formats: {formats}')
        return lines

    def __domain_report(self, kind: str) -> list[str]:
        if domain_association := Report.__DOMAIN_ASSOC.domain_assignment(kind):
            link = DomainAssignment.domain_hyperlink(domain_association.data_domain(), self.md_path)
            result = ['', f'## Data Domain for {domain_association.group_type__entity_type()}', '',
                      f'* Governing Domain: {link}']
            if consuming := domain_association.consuming_domains():
                header = '* Consuming Domains: '
                if len(consuming) > 1:
                    indent = '  * '
                    result.append(header)
                else:
                    indent = header
                for one in consuming:
                    result.append(f'{indent}{DomainAssignment.domain_hyperlink(one, self.md_path)}')
            result.append(DomainDescriptions.BACK_TO_DOMAIN_OVERVIEW)
            result.append(DomainDescriptions.BACK_TO_GETTING_STARTED)
            self.__back_to_overview(result)
            return result
        return []

    @staticmethod
    def __reference_value_links(kind: str, model: str, md_path: str, lines: list[str]):
        if model:
            lines.append(f'* Reference value type, governance model: {model}')

        search_for = f'{TypeCatalog.manifest_key(Constants.entity_version_from_kind(kind))}{Constants.EXCEL_EXTENSION}'
        if xls := Utility.find_file(
                search_for,
                [Constants.REFERENCE_VALUES, *Constants.PUBLISHED_FOLDER],
                Constants.SCHEMA_ROOT,
        ) or Utility.find_file(
            search_for,
            [Constants.REFERENCE_VALUES, *Constants.AUTHORING_FOLDER],
            Constants.SCHEMA_ROOT,
        ):
            rel_path = pathlib.Path(Utility.get_relative_path(xls, os.path.dirname(md_path))).as_posix()
            lines.append(f'* Reference value workbook [{search_for}]({rel_path})')

    @staticmethod
    def __get_title_and_status(entity: str, schema: dict):
        title = schema.get(Constants.TITLE, entity)
        kind = schema.get(Constants.X_SCHEMA_SOURCE, 'Not defined')
        major = Constants.major_version_from_kind(kind)
        is_experimental = ', Experimental' if major == "0" else ''
        deprecated = Constants.DEPRECATED if schema.get(Constants.DESCRIPTION).startswith(Constants.DEPRECATED) else ''
        schema_status = schema.get(Constants.OSDU_REVIEW_STATUS, deprecated)
        if len(schema_status) > 0:
            schema_status = f'[Status: {schema_status}{is_experimental}]'
        elif is_experimental:
            schema_status = f'[Status: {is_experimental[2:]}]'
        elif deprecated:
            schema_status = f'[Status: {deprecated}]'
        return title, schema_status

    @staticmethod
    def __add_table_header(lines, headers):
        lines.append(Report.COL_SEP + Report.COL_SEP.join(headers) + Report.COL_SEP)
        sep = ['-----']
        sep.extend(sep[0] for _ in range(1, len(headers)))
        lines.append(Report.COL_SEP + Report.COL_SEP.join(sep) + Report.COL_SEP)

    def __reference_values(self, lines: list):
        self.workbook_reader.read_manifest(self.md_path, self.entity)
        if self.workbook_reader.is_ok():
            self.__back_to_overview(lines)
            lines.extend(self.workbook_reader.create_markdown())

    def __used_by_table(self, lines: list):
        if ddms_lines := DdmsFootprintInventory.wks_covered_by_ddms_report(self.kind):
            lines.extend(['', f'# {self.entity_wo_group} DDMS Coverage', '', *ddms_lines])
        entity_version = self.entity
        entity = entity_version.split('.')[0]
        usage = {}
        for key, dep in EntityDependencies().ENTITY_DEPENDENCIES.items():
            relations = dep.get(EntityDependencies.RELATIONS, [])
            if key != entity_version:
                for item in relations:
                    self.__used_by_records(key, entity_version, entity, item, usage)
        if usage:
            typed_usage, untyped_usage = self.__typed_and_untyped_usage(usage)
            if typed_usage:
                self.__usage_table_header(lines)
                lines.extend(typed_usage)
            if untyped_usage:
                self.__usage_table_header(lines, '(Untyped References)')
                lines.extend(untyped_usage)

    @staticmethod
    def __typed_and_untyped_usage(usage: dict) -> Tuple[list, list]:
        typed_usage = []
        untyped_usage = []
        for key in sorted(usage.keys(), key=str.casefold):
            for record in usage[key]:
                if record.split('|')[-2].strip() == 'Untyped relationship':
                    untyped_usage.append(record)
                else:
                    typed_usage.append(record)
        return typed_usage, untyped_usage

    def __used_by_records(self, other_entity: str, entity_version: str, entity_name: str, dependency: dict,
                          lines: dict):
        target = dependency.get(EntityDependencies.TARGET_ENTITY, '')
        target_group = dependency.get(EntityDependencies.TARGET_GROUP, '')
        target_entity_type = f'{target_group}{Constants.SEPARATOR_UNESCAPED}{target}'
        cardinality = dependency.get('cardinality', '')
        name = dependency.get('name', '')
        is_deprecated = dependency.get('isDeprecated', False)
        notes = ['Deprecated'] if is_deprecated else []
        how = None
        if entity_version == target_entity_type:  # this includes versions, never happens with relationships.
            how = 'Included by'
        elif entity_name == target_entity_type or \
                (target == Constants.ANY_OBJECT and target_group == self.group_type):
            if dependency.get(Constants.X_SIDE_CAR, False):
                how = 'Side-Car extension'
            else:
                how = 'Referred to by'
                if target == Constants.ANY_OBJECT:
                    notes.append('Untyped relationship')
        md_file = self.ENTITY_TYPE_TO_MD.find_markdown_for_entity(other_entity)
        if how is not None and md_file is not None:
            rel_path = pathlib.Path(Utility.get_relative_path(md_file, os.path.dirname(self.md_path))).as_posix()
            what = 'many (as array)' if cardinality == '*' else 'one'
            other_entity_name = other_entity.split(Constants.SEPARATOR_UNESCAPED)[-1]
            items = lines.get(other_entity_name, [])
            items.append(f"| {how} | [{other_entity_name}]({rel_path}) | {name} | {what} | {'; '.join(notes)} |")
            lines[other_entity_name] = items

    def __usage_table_header(self, lines: list, title=''):
        self.__back_to_overview(lines)
        usage = f'Usage {title}' if title else 'Usage'
        lines.extend(['', f'# {self.entity_wo_group} {usage}', ''])
        headers = ['Usage Kind', 'Target Entity', 'Target Property', 'Cardinality', 'Note']
        Report.__add_table_header(lines, headers)

    def __should_be_suppressed(self, candidate: str) -> bool:
        suppress = False
        for item in self.suppressed_items:
            suppress = suppress or item in candidate
        return suppress

    def __process_schema(self, schema, cumulative_name, all_properties, parent_type, parent_schema=None, required=None):
        if isinstance(schema, dict):
            self.__record_indexer_hints(cumulative_name, parent_schema)
            self.__record_virtual_property(cumulative_name, schema)
            self.__add_object_description(schema, cumulative_name, all_properties, parent_type, parent_schema, required)
            if Constants.PROPERTIES in schema:
                self.__process_schema_properties(all_properties, cumulative_name, parent_type, schema)
            elif 'allOf' in schema or 'oneOf' in schema or 'anyOf' in schema:
                self.__process_schema_of(all_properties, cumulative_name, parent_type, required, schema)
            elif Constants.TYPE in schema or Constants.CONST in schema:
                self.__watch_deprecation(cumulative_name, schema)
                self.__process_schema_type(all_properties, cumulative_name, parent_schema, parent_type, required,
                                           schema)
                self.__description_in_context_pop()  # reset
                self.is_deprecated = False  # reset
            elif Constants.D_REF in schema:
                self.__watch_deprecation(cumulative_name, schema)
                ref_schema = self.__get_referenced_schema(schema[Constants.D_REF])
                if ref_schema is not None:
                    self.__process_referenced_schema_fragment(all_properties, cumulative_name, ref_schema,
                                                              parent_type, required, schema)

    def __description_in_context_pop(self):
        if len(self.description_in_context) > 0:
            self.description_in_context.pop()
        else:
            self.description_in_context.clear()

    def __description_in_context_push(self, description: str):
        self.description_in_context.append(description)

    def __description_in_context_cleaned(self) -> list:
        non_blanks = []
        previous = ''
        for d in self.description_in_context:
            if len(d) > 0 and d != previous:
                non_blanks.append(d)
                previous = d
        return non_blanks

    def __record_indexer_hints(self, cumulative_name: str, parent_schema):
        if not isinstance(parent_schema, dict) or parent_schema.get(Constants.TYPE, '') != Constants.ARRAY:
            return
        items = parent_schema.get(Constants.ITEMS, {})
        if items.get(Constants.TYPE, '') == Constants.OBJECT or \
                items.get(Constants.ALL_OF) is not None or \
                items.get(Constants.ONE_OF) is not None or \
                items.get(Constants.D_REF) is not None:
            self.___record_indexer_hints_with_comments(parent_schema, cumulative_name)

    def ___record_indexer_hints_with_comments(self, parent_schema, cumulative_name):
        hint = parent_schema.get(Constants.OSDU_INDEXING_TAG)
        comments = []
        if self.is_deprecated:
            comments.append('Deprecated')
        if 'FeatureCollection' in self.entity:
            comments.append('FeatureCollection-like structure indexed as GeoJSON')
        if Constants.MANIFEST.title() in self.entity:
            comments.append('Not persisted, thus not indexed')
        IndexerHintsReport.add_indexer_hint(self.kind, cumulative_name, hint, ', '.join(comments))

    def __record_virtual_property(self, cumulative_name: str, schema):
        if cumulative_name == ' ':
            VirtualPropertiesReport.add_virtual_from_schema(self.kind, schema)
        if isinstance(schema, dict) and Constants.ABSTRACT_SPATIAL_LOCATION in schema.get(Constants.D_REF, ''):
            self.__record_virtual_spatial_property(cumulative_name)
        elif cumulative_name in self.name_priority:
            VirtualPropertiesReport.add_virtual_name(self.kind, cumulative_name, self.name_priority)

    def __record_virtual_spatial_property(self, cumulative_name: str):
        idx = len(self.spatial_priority_actual)
        comment = 'Not in list'
        if isinstance(self.spatial_priority, list) and cumulative_name in self.spatial_priority:
            idx = self.spatial_priority.index(cumulative_name)
            comment = 'Spatial priority as per schema'
        if idx in self.spatial_priority_actual:
            comment += f' conflict with {self.spatial_priority_actual[idx]}'
        self.spatial_priority_actual[idx] = {VirtualPropertiesReport.NAME: cumulative_name,
                                             VirtualPropertiesReport.COMMENT: comment}
        VirtualPropertiesReport.add_virtual_location(self.kind, cumulative_name,
                                                     self.spatial_priority_actual)

    def __watch_deprecation(self, cumulative_name, schema):
        description = schema.get(Constants.DESCRIPTION, '')
        deprecated = False
        if Constants.DEPRECATED in description or Constants.DEPRECATED in '; '.join(self.description_in_context):
            deprecated = True
            self.is_deprecated = cumulative_name
            self.is_deprecated_prefix = f'{cumulative_name}.'
        self.is_deprecated = cumulative_name.startswith(self.is_deprecated_prefix) or deprecated

    def __add_object_description(self, schema: dict, cumulative_name: str, all_properties: list, parent_type,
                                 parent_schema, required):
        typ = schema.get(Constants.TYPE, 'None')
        self.__patch_property_info(cumulative_name, schema)  # patch the schema;
        # we cannot patch it in reality as it is published
        description = schema.get(Constants.DESCRIPTION, '')
        self.__description_in_context_push(description)
        worth_it = self.__is_worth_it(schema)
        if cumulative_name != ' ' and typ == Constants.OBJECT and worth_it:
            self.__add_property_info(all_properties, cumulative_name, parent_schema, parent_type, required, schema,
                                     is_italic=True)

    def __is_worth_it(self, schema: dict) -> bool:
        title = schema.get(Constants.TITLE)
        ext_prp_split = Constants.camel_case_split_title(Constants.EXTENSION_PROPERTIES)
        if isinstance(title, str) and title in [Constants.EXTENSION_PROPERTIES, ext_prp_split]:
            title = None  # ignore "ExtensionProperties" or "Extension Properties"
            if schema.get(Constants.TYPE, '') == Constants.OBJECT:
                return False
        description = schema.get(Constants.DESCRIPTION, '')
        #  -------description not empty----- title not empty ------------- description in context not empty
        return len(description) > 0 or title is not None or len(self.__description_in_context_cleaned()) > 0

    def __process_referenced_schema_fragment(self, all_properties: list, cumulative_name: str, ref_schema: dict,
                                             p_type, required, schema: dict):
        parent_type = f'{p_type} {self.__get_referenced_entity(schema[Constants.D_REF])}'.strip()

        if self.__should_be_suppressed(parent_type):
            parent_type = f'{parent_type} (nested structure, follow link for details)'
            self.__description_in_context_push(ref_schema.get(Constants.DESCRIPTION, ''))
            self.__add_property_info(all_properties, cumulative_name, parent_type, parent_type, required, ref_schema,
                                     is_italic=True)
        else:
            self.__process_schema(ref_schema, cumulative_name, all_properties, parent_type, required=required)
        self.__description_in_context_pop()

    def __process_schema_of(self, all_properties, cumulative_name, parent_type, required, schema):
        for what_of in ['allOf', 'anyOf', 'oneOf']:
            if what_of in schema:
                for i, item in enumerate(schema[what_of]):
                    pt = parent_type
                    if what_of in ['anyOf', 'oneOf']:
                        parts = []
                        if len(pt) > 1:
                            parts.append(pt)
                        parts.append(what_of)
                        pt = f"{' '.join(parts)}[{str(i)}]"
                    self.__add_table_break_if_necessary(all_properties, cumulative_name, item)
                    self.__process_schema(item, cumulative_name, all_properties, pt, required=required)

    @staticmethod
    def __add_table_break_if_necessary(all_properties: list, cumulative_name: str, schema):
        """Create a coarse structure for top level property tables. Later, this will be completed by the
        method __inject_individual_properties_sub_headers."""
        if isinstance(schema, dict):
            d_ref = schema.get(Constants.D_REF)
            title = schema.get(Constants.TITLE)
            if cumulative_name == Constants.SYS_DATA:
                # create table breaks for Storage record types with data block and allOf $ref
                if d_ref is not None:
                    # derive the title as main file name from the $ref expression
                    title = '.'.join(d_ref.split('/')[-1].split('.')[:-4])
                if title is not None:
                    # only add a table, if we have a decent title
                    all_properties.append(title)
            elif title is not None and not cumulative_name.startswith(Constants.SYS_DATA):
                # this creates groupings for non-Storage record types like abstract, manifest, etc.
                all_properties.append(title)

    def __process_schema_type(self, all_properties, cumulative_name, parent_schema, parent_type, required, schema):
        typ = schema.get(Constants.TYPE, None)
        if typ in Constants.BASE_TYPES or Constants.CONST in schema:
            self.__add_property_info(all_properties, cumulative_name, parent_schema, parent_type, required, schema)
        elif typ == 'array':
            if 'items' not in schema:
                Logger.log_error_or_warning(f'Error {self.CONTEXT} No schema defined {cumulative_name}.')
            else:
                items = schema[Constants.ITEMS]
                if Constants.DESCRIPTION not in items:
                    items[Constants.DESCRIPTION] = schema.get(Constants.DESCRIPTION, '-')
                cumulative_name = f'{cumulative_name}[]'.strip()
                self.__process_schema(items, cumulative_name, all_properties, parent_type, schema,
                                      required=required)
        elif 'oneOf' in schema or 'anyOf' in schema:
            self.__process_schema_of(all_properties, cumulative_name, parent_type, required, schema)
        elif typ == Constants.OBJECT:
            self.__add_property_info(all_properties, cumulative_name, parent_schema, parent_type, required, schema)

    def __add_property_info(self, all_properties, cumulative_name, parent_schema, parent_type, required, schema,
                            is_italic=False):
        self.__patch_property_info(cumulative_name, schema)
        info = self.__compose_info(cumulative_name, parent_type, schema, parent_schema, required)
        fmt = '_{}_' if is_italic else '{}'
        if self.is_deprecated:
            fmt = Constants.STRIKE + fmt + Constants.STRIKE
        if fmt != '{}':
            for key in info.keys():
                if info[key] != ' ':
                    info[key] = fmt.format(info[key])
        all_properties.append(info)

    def __patch_property_info(self, cumulative_name: str, schema: dict):
        if doc_ex := Constants.DOCUMENTATION_EXCEPTIONS.get(self.entity_wo_group):
            if prp_ex := doc_ex.get(cumulative_name):
                for key, value in prp_ex.items():
                    schema[key] = value
                    if isinstance(value, str) and value.startswith(Constants.DEPRECATED):
                        self.is_deprecated = True

    def __process_schema_properties(self, all_properties, cumulative_name, parent_type, schema):
        required = schema.get('required', None)
        self.description_in_context = []  # reset, this is a new object
        for key, value in schema[Constants.PROPERTIES].items():
            p_name = self.__make_cumulative_name(cumulative_name, key)
            self.__process_schema(value, p_name, all_properties, parent_type, required=required)
            self.__description_in_context_pop()

    def __compose_info(self, cumulative_name: str, parent_type: str, schema: dict, parent_schema: str,
                       required) -> dict:
        title = cumulative_name.split('.')[-1].replace('[]', '')
        is_required = self.__is_required(required, title)
        title = Constants.camel_case_split_title(title)
        info = {
            Report.COLUMNS[Report.CUM_NAME]: cumulative_name,
            Report.COLUMNS[Report.PARENT_TYPE]: parent_type,
            Report.COLUMNS[Report.TITLE]: title,
            Report.COLUMNS[Report.REQUIRED]: 'required'
            if is_required
            else 'optional',
        }
        self.__set_indexing_info(info, cumulative_name)
        for i in range(2, len(Report.COLUMNS)):
            pp = Report.COLUMNS[i]
            if pp == Constants.OSDU_INDEXING_TAG:  # this was evaluated already by self.__set_indexing_info
                continue
            if pp in schema:
                self.__set_info(info, pp, schema)
            elif parent_schema and pp in parent_schema:
                self.__set_info_from_parent(info, parent_schema, pp)
            elif pp == Constants.TYPE and Constants.CONST in schema:
                self.__set_info_const(info, schema)
            elif pp == Constants.TYPE and Constants.ENUM in schema:
                self.__set_info_enum(info, schema)
            elif pp not in info:
                info[pp] = Report.__there_is_nothing_here(pp, i)
            self.__post_process_info_column(i, info, pp)
        self.__make_links(info, schema.get(Constants.PATTERN))
        return info

    def __set_indexing_info(self, info: dict, cumulative_name: str):
        hint = IndexerHintsReport.hint_per_kind_and_cumulative(self.kind, cumulative_name)
        if len(hint) == 0:
            hint = Report.__there_is_nothing_here(Constants.OSDU_INDEXING_TAG, self.SKIP_IDX)
        info[Constants.OSDU_INDEXING_TAG] = hint

    @staticmethod
    def __there_is_nothing_here(pp: str, i: int) -> str:
        t = ''
        if pp == Constants.OSDU_DERIVED_TAG:
            t = 't'
        elif pp == Constants.TYPE:
            return Constants.OBJECT  # this kicks in for suppressed items having oneOf, ...
        return f'(No{t} {Constants.REPORT_COLUMNS[i].lower()})'

    def __post_process_info_column(self, i, info, pp):
        if info[pp] == '':
            info[pp] = ' '
        if i == self.PATTERN:
            info[pp] = self.__set_info_pattern_link(info, pp)
        elif i in [self.EXAMPLE, self.SKIP_IDX]:
            info[pp] = html.escape(info[pp]).replace('&quot;', '\\"')
        info[pp] = info[pp].replace('\n', ' ').replace('\t', ' ').replace('|', '&#124;')

    def __set_info_pattern_link(self, info, pp):
        raw_pattern = info[pp]
        pattern = raw_pattern if 'No pattern' in raw_pattern else f'<code>{html.escape(raw_pattern)}</code>'
        if raw_pattern.startswith('^') and info[self.COLUMNS[self.CUM_NAME]] != Constants.SYS_ID:
            entity_types, md_paths = self.__find_relations_by_pattern(raw_pattern)
            if entity_types:
                for i in range(len(entity_types)):
                    pattern += self.RELATIONSHIP.format('', entity_types[i], md_paths[i])
        return pattern

    @staticmethod
    def __extract_entity_types_from_pattern(pattern: str) -> list:
        last_part = pattern.replace(f'{Constants.SRN_NAMESPACE_PREFIX_P}:', ''). \
            replace(Constants.SLASH_SEPARATOR, Constants.SEPARATOR_UNESCAPED)
        if '|' in last_part:
            return last_part.split(':')[0].replace('(', '').replace(')', '').split('|')
        else:
            return [last_part.split(':')[0]]

    @staticmethod
    def __set_info_from_parent(info, parent_schema, pp):
        if isinstance(parent_schema[pp], list) and parent_schema[Constants.TYPE] != 'array':
            info[pp] = parent_schema[pp][0]
        elif isinstance(parent_schema[pp], dict):
            info[pp] = json.dumps(parent_schema[pp])
        elif not isinstance(parent_schema[pp], str):
            info[pp] = json.dumps(parent_schema[pp])
        else:
            info[pp] = parent_schema[pp]

    def __set_info(self, info: dict, pp: str, schema: dict):
        if isinstance(schema[pp], list):
            if pp != Constants.REQUIRED:
                info[pp] = schema[pp][0]
        elif isinstance(schema[pp], dict):
            info[pp] = json.dumps(schema[pp])
        elif isinstance(schema[pp], bool):
            info[pp] = 'Yes' if schema[pp] else 'No'
        elif not isinstance(schema[pp], str):
            info[pp] = json.dumps(schema[pp])
        elif pp == Constants.TYPE and Constants.ENUM in schema:
            Report.__set_info_enum(info, schema)
        elif pp == Constants.DESCRIPTION:  # and len(self.description_in_context) > 0:
            info[pp] = ' Fragment Description: '.join(self.__description_in_context_cleaned())
        else:
            info[pp] = schema[pp]
        if Constants.CONST in schema:
            self.__set_info_const(info, schema)

    @staticmethod
    def __set_info_const(info: dict, schema: dict):
        const = schema.get(Constants.CONST)
        if isinstance(const, str):
            info[Constants.TYPE] = 'const string'
        elif isinstance(const, int):
            info[Constants.TYPE] = 'const integer'
        elif isinstance(const, float):
            info[Constants.TYPE] = 'const number'
        elif isinstance(const, bool):
            info[Constants.TYPE] = 'const boolean'
        info[Constants.EXAMPLE] = str(const)
        info[Constants.PATTERN] = str(const)

    @staticmethod
    def __set_info_enum(info: dict, schema: dict):
        enumerations = schema.get(Constants.ENUM)
        if isinstance(enumerations, list):
            example = enumerations[0]
        else:
            example = []
            info[Constants.TYPE] = 'Error in enumeration'
            Logger.log_error_or_warning(info[Constants.TYPE])
        if isinstance(example, str):
            info[Constants.TYPE] = 'enum string'
        elif isinstance(example, int):
            info[Constants.TYPE] = 'enum integer'
        elif isinstance(example, float):
            info[Constants.TYPE] = 'enum number'
        elif isinstance(example, bool):
            info[Constants.TYPE] = 'enum boolean'
        info[Constants.PATTERN] = '|'.join(str(element) for element in enumerations)
        info[Constants.EXAMPLE] = str(example)

    @staticmethod
    def __is_required(required, title):
        return title in required if isinstance(required, list) else False

    def __make_links(self, info, pattern):
        dir_path = os.path.dirname(self.md_path)
        if pattern:
            other_entities, paths = self.__find_relations_by_pattern(pattern)
            info[self.COLUMNS[self.CUM_NAME]] = self.__make_links_for_cumulative(info[self.COLUMNS[self.CUM_NAME]],
                                                                                 other_entities, paths)
        parent_type = info[self.COLUMNS[self.PARENT_TYPE]].split(' ')  # there may be oneOf/anyOf comments to preserve
        final = []
        for p_t in parent_type:
            pt = EntityInfo.complete_entity_type_given_name(p_t)
            md_file = self.ENTITY_TYPE_TO_MD.find_markdown_for_entity(pt)
            if md_file is not None:
                ref = pathlib.Path(os.path.relpath(md_file, dir_path)).as_posix()
                final.append(f'[{p_t}]({ref})')
            else:
                final.append(p_t)
        if final:
            info[self.COLUMNS[self.PARENT_TYPE]] = ' '.join(final)

    def __make_links_for_cumulative(self, cumulative, other_entities, paths):
        result = cumulative
        if result != Constants.SYS_ID:
            for i in range(len(paths)):
                result += self.RELATIONSHIP.format('<br>', other_entities[i], paths[i])
        return result

    def __back_to_overview(self, lines):
        dir_path = os.path.dirname(self.md_path)
        overview_path = Constants.get_overview_readme_path()
        ref = pathlib.Path(str(os.path.relpath(overview_path, dir_path))).as_posix()
        lines.append(' ')
        lines.append(f'[Back to Overview README]({ref}) --- {Constants.BACK_TO_TOC}')
        lines.append(' ')

    @staticmethod
    def __links_to_json_schemas(kind: str, entity: str, path: str, md_path: str, lines: list[str]):
        Report.__add_superseded_note(entity, md_path, lines)
        Report.__add_migration_note(kind, md_path, lines)
        authoring = Report.__get_authoring_schema(path, md_path)
        generated = pathlib.Path(os.path.relpath(path, os.path.dirname(md_path))).as_posix()
        example_ps = sorted(Report.__get_example_record_path(path, md_path), key=str)
        entity_file = EntityInfo.from_path(path).name_with_version()
        Report.__report_proposal(path, md_path, lines)
        lines.append(f'* Link to &rarr; [Authoring Schema {entity_file}{Constants.JSON_EXTENSION}]({authoring})')
        lines.append(f'* Link to &rarr; [Generated Schema {entity_file}{Constants.JSON_EXTENSION}]({generated})')
        Report.__set_schema_registration_resource_link(entity_file, generated, lines)
        lines.extend(
            f'* Link to &rarr; [Example Record {os.path.basename(example_p)}]({example_p}) '
            f'**Note:** this is auto-generated and not intended to be meaningful from a domain perspective.'
            for example_p in example_ps
        )
        wex = WorkedExamples.get_worked_examples(kind, md_path)
        lines.extend(wex)

    @staticmethod
    def __set_schema_registration_resource_link(entity_file: str, generated: str, lines: list[str]):
        if entity_file.startswith(Constants.SYSTEM_PROPERTIES_KIND_SCHEMA.split(':')[2]):
            return  # We do not publish Constants.SYSTEM_PROPERTIES_KIND_SCHEMA
        community_resource = generated.replace('../../Generated/', Constants.COMMUNITY_RESOURCES_RELATIVE) \
            if Report.COMMUNITY_LINK else f'{Constants.COMMUNITY_RESOURCES}{generated.replace("../../Generated/", "")}'
        lines.append(f'* Link to &rarr; [Community Schema Registration Resource '
                     f'{entity_file}{Constants.JSON_EXTENSION}]({community_resource})')

    @staticmethod
    def __add_migration_note(kind, md_path, lines):
        lines.extend(MigrationGuideInventory.get_migration_guides(kind, md_path))

    @staticmethod
    def __add_superseded_note(entity, md_path, lines):
        superseded = EntityDependencies.ENTITY_DEPENDENCIES.get(entity, {}).get(Constants.SUPERSEDED_BY)
        latest_superseded = EntityDependencies.ENTITY_DEPENDENCIES.get(entity, {}).get(Constants.SUPERSEDED_BY_LATEST)
        if superseded and superseded != entity and superseded in EntityDependencies.ENTITY_DEPENDENCIES:
            rel_s_md, s_kd = Report.__get_superseded_md_and_kind(superseded, md_path)
            line = f'* **Superseded by** &rarr; [`{s_kd}`]({rel_s_md})'
            if latest_superseded and latest_superseded != superseded:
                rel_s_md, s_kd = Report.__get_superseded_md_and_kind(latest_superseded, md_path)
                line = f'{line}; **latest version**  &rarr; [`{s_kd}`]({rel_s_md})'
            lines.append(line)

    @staticmethod
    def __get_superseded_md_and_kind(superseded, md_path):
        superseded_gt = superseded.split(Constants.SEPARATOR_UNESCAPED)[0]
        superseded_en = superseded.split(Constants.SEPARATOR_UNESCAPED)[-1]
        root = os.path.dirname(os.path.dirname(md_path))
        s_md = str(os.path.join(root, superseded_gt, superseded_en + '.md'))
        rel_s_md = pathlib.Path(str(os.path.relpath(s_md, str(os.path.dirname(md_path))))).as_posix()
        s_kd = EntityDependencies.ENTITY_DEPENDENCIES[superseded].get(Constants.SYS_KIND, 'Error')
        return rel_s_md, s_kd

    def __find_relations_by_pattern(self, pattern: str):
        previous_gt = ''
        ets = self.__extract_entity_types_from_pattern(pattern)
        md_paths = []
        entity_types = []
        group_types = []
        add_gt = False
        for i, entity_type in enumerate(ets):
            target_file = self.ENTITY_TYPE_TO_MD.find_markdown_for_entity(entity_type)
            if target_file is not None:
                md_paths.append(pathlib.Path(
                    Utility.get_relative_path(target_file, os.path.dirname(self.md_path))).as_posix())
                entity_types.append(entity_type.split(Constants.SEPARATOR_UNESCAPED)[-1])
                gt = entity_type.split(Constants.SEPARATOR_UNESCAPED)[0]
                group_types.append(gt)
                previous_gt = gt if i == 0 else previous_gt
                add_gt = add_gt or previous_gt != gt
        if add_gt:
            for i, gt in enumerate(group_types):
                entity_types[i] = f'{group_types[i]}{Constants.SEPARATOR_UNESCAPED}{entity_types[i]}'
        return entity_types, md_paths

    @staticmethod
    def __get_referenced_entity(ref):
        parts = ref.split('/')
        if ref.startswith(Constants.HASH_DEFINITIONS):
            return parts[-1]
        else:
            return parts[-1].replace(Constants.JSON_EXTENSION, '')

    def __get_referenced_schema(self, ref: str):
        path = ref.split('/')[-1]
        schema = None
        if ref.startswith(Constants.HASH_DEFINITIONS):
            schema = self.definitions.get(path)
        elif path := Utility.get_generated_path(path):
            schema = Utility.load_json(path)
        return schema

    @staticmethod
    def __make_cumulative_name(prefix, name):
        return name if prefix == ' ' else '.'.join([prefix, name])

    @staticmethod
    def __get_authoring_schema(path, md_path):
        path = Utility.get_target_path(path, Constants.AUTHORING_FOLDER[0])
        if os.path.isfile(path):
            return pathlib.Path(os.path.relpath(path, os.path.dirname(md_path))).as_posix()
        else:
            Logger.log_error_or_warning(f'Error: no schema at {path}.')
        return None

    @staticmethod
    def __get_example_record_path(in_path: str, md_path: str) -> list[str]:
        root = Utility.get_target_path(in_path, Constants.EXAMPLES_FOLDER[0])
        search_exp = f'{os.path.splitext(os.path.basename(root))[0]}*{Constants.JSON_EXTENSION}'
        return [
            pathlib.Path(os.path.relpath(path, os.path.dirname(md_path))).as_posix()
            for path in Utility.find_files(
                None, os.path.dirname(root), search_exp
            )
            if os.path.isfile(path)
        ]

    @staticmethod
    def create_e_r_readme():
        EntityDependencies()
        Report.__PPDM_INVENTORY = PPDMLists.ppdm_list_info_dict()
        path = Constants.get_overview_readme_path()
        dir_path = os.path.dirname(path)
        Report.__create_usage_guide_documentation_lookup(dir_path)
        files = Utility.find_files(Constants.ER_FOLDER, Constants.SCHEMA_ROOT, '*.md')
        er_dep = EntityDependencies().ENTITY_DEPENDENCIES
        e_r = os.path.basename(dir_path)
        lines = Report.__add_report_header(dir_path, Report.TITLE_OVERVIEW)
        superseded_lines = Report.__add_report_header(dir_path, Report.TITLE_SUPERSEDED)
        group = ''
        group_lines = []
        group_count = 0
        deprecated_group = ''
        deprecated_group_lines = []
        deprecated_group_count = 0
        ppdm_lines = []
        for file in sorted(files, key=str.casefold):
            if Report.__skip_it(file, e_r):
                continue
            if os.path.basename(os.path.dirname(file)) != e_r and \
                    os.path.basename(file) != os.path.basename(path):  # ignore the README.md and siblings
                ref = pathlib.Path(str(os.path.relpath(file, dir_path))).as_posix()
                entity_version = EntityInfo.from_path(ref).entity_version()
                entity = os.path.basename(os.path.splitext(file)[0])
                description = Report.__get_description(entity_version)
                new_group = os.path.basename(os.path.dirname(file))
                if new_group != group:
                    usage = Report.GROUP_TYPE_GUIDE.get(new_group)
                    gt_label = 'Group-Type ' if usage else ''
                    group_count, group_lines = Report.__add_group_type_section(lines, group_lines, group_count)
                    group_lines.extend(['', f'## "{new_group}" {gt_label}Schemas', '',
                                        Report.TOTAL_COUNT])
                    if usage:
                        group_lines.extend(['', usage, ''])
                    group = new_group
                line = Report.FMT.format(entity, ref) + description
                superseded = er_dep.get(entity_version, {}).get(Constants.SUPERSEDED_BY)
                if superseded:
                    superseded = superseded != entity
                if superseded:
                    if deprecated_group != new_group:
                        usage = Report.GROUP_TYPE_GUIDE.get(new_group)
                        gt_label = 'Group-Type ' if usage else ''
                        deprecated_group_count, deprecated_group_lines = Report.__add_group_type_section(
                            superseded_lines, deprecated_group_lines, deprecated_group_count)
                        deprecated_group_lines.extend(['', f'## "{new_group}" {gt_label}Schemas', '',
                                                       Report.TOTAL_COUNT])
                        if usage:
                            deprecated_group_lines.extend(['', usage, ''])
                        deprecated_group = new_group
                    deprecated_group_count += 1
                    deprecated_group_lines.append(line)
                else:
                    group_count += 1
                    ppdm_suffix = ''
                    key = TypeCatalog.manifest_key(entity)
                    if Report.__PPDM_INVENTORY.get(key):
                        ppdm_lines.append(line)
                        ppdm_suffix = ' **(PPDM governed)**'
                    group_lines.append(line + ppdm_suffix)
        Report.__add_group_type_section(lines, group_lines, group_count)
        Report.__add_group_type_section(superseded_lines, deprecated_group_lines, deprecated_group_count)
        lines.extend(['', '---', '', Constants.BACK_TO_TOC])
        superseded_lines.extend(['', '---', '', Constants.BACK_TO_TOC])
        Utility.save_md(lines, path)
        Utility.save_md(superseded_lines, Constants.get_superseded_readme_path())
        ppdm_lines = [Constants.TOC_ANCHOR, '', '# List of PPDM Governed Reference Value Lists', '',
                      f'Total number of PPDM governed reference value lists: {len(ppdm_lines)}.', '',
                      *ppdm_lines, '', '---', '', Constants.BACK_TO_TOC]
        Utility.save_md(ppdm_lines, Constants.get_ppdm_lists_report_path())

    @staticmethod
    def __add_group_type_section(lines: list[str], group_lines: list[str], group_count: int) -> Tuple[int, list[str]]:
        if len(group_lines) > 3:
            group_lines[3] = Report.TOTAL_COUNT.format(group_count)
            if not lines[-2].startswith('Legend'):
                lines.extend(['', '---', '', Constants.BACK_TO_TOC])
            lines.extend(group_lines)
            group_count = 0
            group_lines = []
        return group_count, group_lines

    @staticmethod
    def __add_report_header(dir_path: str, report_title: str) -> list[str]:
        lines = [Constants.TOC_ANCHOR, '', '**Table of Contents**', '', '[[_TOC_]]', '']
        Report.__make_other_reports_section(dir_path, report_title, lines)
        lines.extend(['',
                      f'# {report_title}',  # the header
                      '', 'Legend: each bullet links to the entity type documentation &mdash; '
                          'followed by the _Entity type description as defined in the schema._', ''])
        return lines

    @staticmethod
    def __make_other_reports_section(dir_path: str, report_title: str, lines: list[str]):
        if report_title == Report.TITLE_OVERVIEW:
            md_name = Report.TITLE_SUPERSEDED
            md_description = 'Superseded Entity Version Documentation'
            md_path = Constants.get_superseded_readme_path()
        else:
            md_name = Report.TITLE_OVERVIEW
            md_path = Constants.get_overview_readme_path()
            md_description = 'Latest Entity Version Documentation'
        lines.extend(['', '# Other Reports', ''])
        ref = pathlib.Path(os.path.relpath(md_path, dir_path)).as_posix()
        lines.append(Report.HDR_FMT.format(md_name, md_description, ref))
        ref = pathlib.Path(os.path.relpath(Constants.get_manifest_report(), dir_path)).as_posix()
        lines.append(Report.HDR_FMT.format('Reference Value Lists Manifests',
                                           'Report of all reference value list manifests and, '
                                           'if available, source workbooks.', ref))
        ref = pathlib.Path(os.path.relpath(Constants.get_ppdm_lists_report_path(), dir_path)).as_posix()
        lines.append(Report.HDR_FMT.format('PPDM Reference Value Lists', 'PPDM Governed List Report', ref))
        ref = pathlib.Path(os.path.relpath(SupportedFormatsReport.SUPPORTED_FORMATS_REPORT_PATH, dir_path)).as_posix()
        lines.append(Report.HDR_FMT.format('Example File Formats',
                                           '`work-product-component` types with example bulk file formats', ref))
        ref = pathlib.Path(os.path.relpath(IndexerHintsReport.path(), dir_path)).as_posix()
        lines.append(Report.HDR_FMT.format('Indexer Hints Summary',
                                           'schemas with arrays of objects and hints for the indexer', ref))
        ref = pathlib.Path(os.path.relpath(VirtualPropertiesReport.path(), dir_path)).as_posix()
        lines.append(Report.HDR_FMT.format('Summary of Virtual Properties',
                                           'Schemas and their selected default map location priority and default name',
                                           ref))
        ref = pathlib.Path(os.path.relpath(ChangeReport.get_change_report_path(), dir_path)).as_posix()
        lines.extend([Report.HDR_FMT.format('Table of Changes/Additions of Entities', 'Changes by OSDU milestone',
                                            ref), '', '---', ' ', Constants.BACK_TO_TOC])
        lines.extend(['', '# Spreadsheets to "Discover OSDU"', '',
                      'The following workbooks can be used to discover content and domain coverage both in schema and '
                      'reference values:', ''])
        ref = pathlib.Path(os.path.relpath(Constants.ALL_ENTITIES_PROPERTIES_WB_PATH, dir_path)).as_posix()
        title = Constants.camel_case_split_title(os.path.splitext(Constants.ALL_ENTITIES_PROPERTIES_WB)[0])
        lines.append(Report.HDR_FMT.format(title,
                                           'A workbook listing all active schemas with all their properties.', ref))
        title = Constants.camel_case_split_title(os.path.splitext(Constants.ALL_REFERENCE_VALUES_WB)[0])
        ref = pathlib.Path(os.path.relpath(Constants.ALL_REFERENCE_VALUES_WB_PATH, dir_path)).as_posix()
        lines.append(Report.HDR_FMT.format(title,
                                           'A workbook listing all active reference-data entities and their values '
                                           'with descriptions.', ref))
        lines.extend(['', '---', ' ', Constants.BACK_TO_TOC])

    @staticmethod
    def __skip_it(path: str, e_r: str) -> bool:
        skip = Constants.PROPOSAL_TEMPLATE.split('.')[0] in path or \
               Constants.CHANGE_REPORTS_FOLDER in path or \
               DomainDescriptions.DOMAIN_FOLDER in path or DomainDescriptions.ROOT_PATH == path
        skip = skip or os.path.basename(os.path.dirname(path)) == e_r
        return skip or os.path.basename(path) == os.path.basename(Constants.get_overview_readme_path())

    @staticmethod
    def __get_description(entity: str) -> str:
        path = Report.ENTITY_TYPE_TO_MD.entity_json.get(entity)
        if path is None:
            return ''
        schema = Utility.load_json(path)
        description = schema.get(Constants.DESCRIPTION)
        if description is None:
            return ''
        elif description.startswith(Constants.DEPRECATED):
            description = f'{Constants.STRIKE}{description}{Constants.STRIKE}'
        return ' &mdash; _{}_'.format(description.replace('\n', ''))

    @staticmethod
    def __create_usage_guide_documentation_lookup(dir_path: str):
        base_path = os.path.dirname(UsageGuide.GUIDE_TOC)
        if usage_guide_toc := Utility.load_md(UsageGuide.GUIDE_TOC):
            links = list(UsageGuide.INLINE_LINK_RE.findall('\n'.join(usage_guide_toc)))
            for gt in Constants.GROUP_TYPES:
                for name, link in links:
                    if '#' in link:
                        label = link.split("#")[-1]
                        if str(label[0]).isdigit():
                            parts = label.split('-')
                            gtc = '-'.join(parts[1:])
                            if gtc == gt:
                                lbl = f'Usage Guide documentation for group type `{gt}`, Chapter {name}'
                                ref = pathlib.Path(str(os.path.relpath(str(os.path.join(base_path, link)),
                                                                       dir_path))).as_posix()
                                Report.GROUP_TYPE_GUIDE[gt] = Constants.ARROW_LINK.format(lbl, ref)
                                break

    @staticmethod
    def reset():
        Report.ENTITY_TYPE_TO_MD = EntityTypeToMarkdown()
        Report.__DOMAIN_ASSOC = EntityDomainAssignments()

    @staticmethod
    def check_missing_domain_assignments():
        if message := Report.__DOMAIN_ASSOC.report_entities_missing_domain_assignments():
            Logger.log_error_or_warning(message)

    @staticmethod
    def __inject_individual_properties_sub_headers(all_items: list) -> list:
        """ Add additional table breaks for the IndividualProperties section, which can grow extremely large."""
        all_property_lines = []
        is_individual = False
        previous_second_level = ''
        for i, item in enumerate(all_items):
            if isinstance(item, str) and item == 'IndividualProperties':
                is_individual = True  # enforce a sub-structure
            if isinstance(item, str) and item == 'ExtensionProperties':
                is_individual = False  # no sub headers for the one-liner anyway
            if is_individual and isinstance(item, dict):
                if Constants.OBJECT in item.get(Constants.TYPE, ''):
                    second_level = Report.__extract_second_level(item)
                    if second_level != previous_second_level:
                        previous_second_level = second_level
                        # section or table headers are hacked with a ### prefix to distinguish them from main sections
                        all_property_lines.append(Report.HDR_3 + previous_second_level.split('.')[-1])
            all_property_lines.append(item)
        return all_property_lines

    @staticmethod
    def __extract_second_level(item: dict) -> str:
        """Extract a (potentially) second level object name or blank. Remove italic/strike-through decorators."""
        if not isinstance(item, dict):
            return ''
        second_level = item.get(Report.CUMULATIVE_NAME, '')
        second_level = second_level.replace(Constants.STRIKE, '')  # remove strike-through decorators
        if second_level.startswith('_'):
            second_level = second_level[1:len(second_level) - 1]  # remove italic formatting
        second_level = second_level.split('<br>')[0]
        second_levels = second_level.split('.')
        if len(second_levels) >= 2:
            second_level = '.'.join(second_levels[:2])
        return second_level
