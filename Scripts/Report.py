import os
import re
import html
import json
import parse
import pathlib
from typing import Tuple

from Scripts.Constants import Constants
from Scripts.Logger import Logger
from Scripts.Utility import Utility
from Scripts.EntityTypeToMarkdown import EntityTypeToMarkdown
from Scripts.WorkedExamples import WorkedExamples
from Scripts.ChangeReport import ChangeReport
from Scripts.EntityDependencies import EntityDependencies
from Scripts.ReferenceValueManifestReader import ReferenceValueManifestReader
from Scripts.IndexerHintsReport import IndexerHintsReport
from Scripts.VirtualProperties import VirtualProperties
from Scripts.VirtualPropertiesReport import VirtualPropertiesReport
from Scripts.SupportedFormatsReport import SupportedFormatsReport
from Scripts.ProposalInventory import ProposalInventory
from Scripts.MigrationGuideInventory import MigrationGuideInventory


class Report(object):
    ENTITY_TYPE_TO_MD = EntityTypeToMarkdown()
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
    COLUMNS = ['cumulativeName', 'parentType', Constants.TYPE, 'required', 'title', 'description',
               Constants.PATTERN, 'format',
               Constants.OSDU_FOR_TAG, Constants.OSDU_INDEXING_TAG, Constants.OSDU_DERIVED_TAG,
               Constants.X_NATURAL_KEY, Constants.EXAMPLE]
    COLUMN_HS = ['Cumulative Name', 'Parent Type', 'Value Type', 'Required?', 'Title', 'Description',
                 'Pattern',
                 'Format', 'Frame of Reference', 'Indexing hint', 'Derived', 'Natural key', 'Example']
    RIGHT_ARROW_SEPARATOR = ' &rarr; '
    RELATIONSHIP = '{}' + RIGHT_ARROW_SEPARATOR + '[{}]({})'
    RV_COLUMNS = ['Name', 'Code', 'Description', 'Authority', 'Publication']
    CONTEXT = ''
    NA = 'n/a'
    COL_SEP = '|'

    def __init__(self, entity: str, dependencies: dict, workbook_reader: ReferenceValueManifestReader,
                 generate_review_proposal: str, suppressed_items: list):
        self.group_type = ''
        self.generate_review_proposal = generate_review_proposal
        self.workbook_reader = workbook_reader
        self.dependencies = dependencies
        self.suppressed_items = suppressed_items
        self.entity = entity
        self.definitions = None
        self.is_deprecated = False
        self.is_deprecated_prefix = 'None'
        IndexerHintsReport.reset()
        self.description_in_context = []
        all_properties = []
        path = Utility.get_generated_path(entity)
        self.md_path = Utility.make_md_path(path)
        if not os.path.isfile(path):
            Logger.log_error_or_warning('The entity {} does not exist: {}'.format(entity, path))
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
        if self.__need_review_proposal():
            self.__process_schema_proposal(schema, cumulative_name, entity)
            proposal_path = self.md_path + '.csv'
            print('Creating Review Proposal csv: {}'.format(proposal_path))
            with open(proposal_path, "w", encoding=Constants.UTF8) as text_file:
                for key, value in self.all_structures_as_sheets.items():
                    text_file.write('Sheet: {}\n'.format(key))
                    for item in value:
                        text_file.write('\t'.join(item) + '\n')
        self.__create_report(entity, schema, all_properties, path)

    def __create_report(self, entity, schema, all_properties, path):
        md_path = Utility.make_md_path(path)
        self.group_type = os.path.basename(os.path.dirname(path))
        lines = []
        parts = entity.split('.')
        version = '.'.join(parts[1:])
        title, schema_status = self.__get_title_and_status(entity, schema)
        lines.append('<a name="TOC"></a>\n### Table of Contents\n\n[[_TOC_]]\n')
        lines.append('# {} {}'.format(title, schema_status))
        if 'description' in schema:
            lines.append(schema['description'])
        self.__report_side_car_info(schema, lines)
        kind = schema.get(Constants.X_SCHEMA_SOURCE, 'Not defined')
        lines.append('* Source `kind` (`{}`): `{}`'.format(Constants.X_SCHEMA_SOURCE, kind))
        lines.extend(self.__report_type_meta(schema))
        self.__links_to_json_schemas(kind, entity, path, md_path, lines)
        self.__back_to_overview(lines)
        cn, n = self.__count_number_of_headers(all_properties)
        lines.append(
            '## {}Table of {}{} Properties (Version {})'.format(cn, title,
                                                                self.__system_or_not_system_properties(schema),
                                                                version))
        lines.append(' ')
        self.__add_table_header(lines, Report.COLUMN_HS)
        for item in all_properties:
            if isinstance(item, str):  # new table
                self.__back_to_overview(lines)
                n += 1
                lines.append('\n## {}. Table of {} Data Properties, Section {}\n'.format(n, title, item))
                self.__add_table_header(lines, Report.COLUMN_HS)
            else:
                parts = []
                for p in Report.COLUMNS:
                    parts.append(item[p])
                lines.append(self.COL_SEP + self.COL_SEP.join(parts) + self.COL_SEP)

        self.__reference_values(lines)
        self.__used_by_table(lines)
        png = Report.__get_e_r_png(path, md_path)
        self.__back_to_overview(lines)
        if png:
            lines.append(' ')
            lines.append('# E-R Diagram {}'.format(title))
            lines.append(' ')
            lines.append('![{}]({})'.format(entity, png))
            lines.append(' ')
            self.__back_to_overview(lines)
        self.__report_notes(lines)
        self.__back_to_overview(lines)
        lines.append('# Copyright Notice')
        license_text = schema.get(Constants.LICENSE_KEY, 'Error retrieving license text.').split('\\n')
        lines.append('_**{}**_ <br/>'.format(license_text[0].strip()))
        lines.append('_{}_'.format(license_text[-1].strip()))
        Utility.save_md(lines, md_path)

    def __need_review_proposal(self) -> bool:
        return self.generate_review_proposal and self.generate_review_proposal in self.entity

    @staticmethod
    def __count_number_of_headers(all_properties: list) -> Tuple[str, int]:
        ch = ''
        n = sum(isinstance(item, str) for item in all_properties)
        if n > 0:
            ch = '1. '
            n = 1
        return ch, n

    @staticmethod
    def __report_proposal(entity: str, path: str, md_path: str, lines: list):
        folder = os.path.basename(os.path.dirname(path))
        generated_schema = os.path.basename(path)
        xls = ProposalInventory.get_proposal(folder, generated_schema)
        if xls is not None:
            proposal = pathlib.Path(os.path.relpath(xls, os.path.dirname(md_path))).as_posix()
            lines.append('* Link to &rarr; [Proposal workbook {}{}]({})'.format(entity, Constants.EXCEL_EXTENSION,
                                                                                proposal))

    def __report_side_car_info(self, schema: dict, lines: list):
        side_car = schema.get(Constants.X_SIDE_CAR)
        if isinstance(side_car, list):
            lines.append('* **This is a side-car object**, which delivers bounded context for the domain, extending:')
            for sc in side_car:
                entity = sc.get(Constants.ENTITY_TYPE_LABEL, Constants.ANY_OBJECT)
                group_type = sc.get(Constants.GROUP_TYPE_LABEL, Constants.ANY_GROUP)
                sc_name = '{}:{}:{}{}{}:*.*.*'.format(Constants.DEFAULT_KIND_AUTHORITY, Constants.WKS, group_type,
                                                      Constants.SEPARATOR_UNESCAPED, entity)
                if entity != Constants.ANY_OBJECT:
                    md_file = self.ENTITY_TYPE_TO_MD.find_markdown_for_entity(entity)
                    md_file = pathlib.Path(Utility.get_relative_path(md_file, os.path.dirname(self.md_path))).as_posix()
                    lines.append('   * `{}` &rarr; [{}]({})'.format(sc_name, entity, md_file))
                else:
                    lines.append('   * `{}`'.format(sc_name))
            if len(side_car) == 0:  # to any type
                sc_name = '{}:{}:{}{}{}:*.*.*'.format(Constants.DEFAULT_KIND_AUTHORITY, Constants.WKS,
                                                      Constants.ANY_GROUP,
                                                      Constants.SEPARATOR_UNESCAPED, Constants.ANY_OBJECT)
                lines.append('   * `{}`'.format(sc_name))

    @staticmethod
    def __report_notes(lines: list):
        lines.append(' ')
        lines.append('# About the Report')
        lines.append(' ')
        lines.append('The report presents the un-wrapped schema, i.e. any schema fragment inclusions are '
                     'chased and included. The nested structure of the schema is represented by a "." notation. '
                     'Example:')
        lines.append('```\n{\n  "PropertyBlock": {\n    "NestedProperty": "Value"\n  }\n}\n```')
        lines.append('This results into the "Cumulative Name" `PropertyBlock.NestedProperty`.')
        lines.append('The documentation of the `PropertyBlock` object will appear in _italic_.')
        lines.append(' ')
        lines.append('DEPRECATED properties or sub-structures are marked with ~~strike through text~~.')
        lines.append(' ')
        lines.append('Arrays are indicated in "Cumulative Name" by `[]`.')
        lines.append(' ')
        lines.append('In some places the schema uses the `oneOf` JSON schema keyword. The array '
                     'members represent schema options or alternatives. Only one option is realized '
                     'in a specific record. For the documentation the alternatives are listed in '
                     'the "Parent Type" column with the `oneOf[n]` label; "n" represents the running '
                     'number of the option in the `oneOf` array.')
        lines.append(' ')

    @staticmethod
    def __system_or_not_system_properties(schema: dict) -> str:
        return (
            ' System'
            if schema.get(Constants.PROPERTIES, {}).get(Constants.SYS_ID)
               is not None
            else ""
        )

    def __reference_object_from_pattern(self, schema: dict, name: str):
        ref_obj = 'n/a'
        ref_obj_ver = 'n/a'
        ref_obj_gt = 'n/a'
        pattern = schema.get(Constants.PATTERN)
        child_type = schema.get(Constants.ITEMS, {}).get(Constants.TYPE, None)
        d_ref = schema.get(Constants.D_REF)
        entity_type = None
        typ = schema.get(Constants.TYPE)
        if pattern is not None and '/' in pattern:
            entity_type = self.__extract_entity_types_from_pattern(pattern)[0]
        elif typ == Constants.ARRAY and child_type == Constants.OBJECT:
            ref_obj = name
            ref_obj_gt = 'nested'
        elif d_ref is not None:
            entity_type = d_ref.split('/')[-1].replace(Constants.JSON_EXTENSION, '')
        if entity_type is not None:
            file_name = self.ENTITY_TYPE_TO_MD.find_markdown_for_entity(entity_type)
            if file_name:
                fmt = '{}.{}.{}.{}.{}'
                parts = parse.parse(fmt, os.path.basename(file_name))
                ref_obj = parts[0]
                ref_obj_ver = '.'.join(list(parts)[1:4])
                ref_obj_gt = os.path.basename(os.path.dirname(file_name))
        return ref_obj, ref_obj_ver, ref_obj_gt

    @staticmethod
    def __report_type_meta(schema: dict) -> list:
        lines = []
        governance_model = Constants.get_governance_model(schema)
        governance_authorities = Constants.get_governance_authorities(schema)
        ref_val = Constants.is_schema_a_reference_data_type(schema)
        if len(governance_authorities) > 0:
            lines.append('* Governance Authorities: {}'.format(', '.join(governance_authorities)))
        if ref_val:
            lines.append('* Reference value type, governance model: {}'.format(governance_model))
        if Constants.X_SUPPORTED_FORMATS in schema:
            formats = Constants.formatted_comma_separated_list(schema)
            lines.append('* Supported formats: {}'.format(formats))
        return lines

    @staticmethod
    def __get_title_and_status(entity: str, schema: dict):
        title = schema.get(Constants.TITLE, entity)
        schema_status = schema.get(Constants.OSDU_REVIEW_STATUS, '')
        if len(schema_status) > 0:
            schema_status = '[Status: {}]'.format(schema_status)
        return title, schema_status

    @staticmethod
    def __add_table_header(lines, headers):
        lines.append(Report.COL_SEP + Report.COL_SEP.join(headers) + Report.COL_SEP)
        sep = ['-----']
        for _ in range(1, len(headers)):
            sep.append(sep[0])
        lines.append(Report.COL_SEP + Report.COL_SEP.join(sep) + Report.COL_SEP)

    def __reference_values(self, lines: list):
        # self.workbook_reader.read_by_entity_name(self.entity)
        self.workbook_reader.read_manifest(self.entity)
        if self.workbook_reader.is_ok():
            self.__back_to_overview(lines)
            lines.extend(self.workbook_reader.create_markdown())

    def __used_by_table(self, lines: list):
        entity_version = self.entity
        entity = entity_version.split('.')[0]
        usage = []
        for key, dep in EntityDependencies().ENTITY_DEPENDENCIES.items():
            relations = dep.get('relations', [])
            if key != entity_version:
                for item in relations:
                    self.__used_by_records(key, entity_version, entity, item, usage)
        if usage:
            self.__usage_table_header(lines)
            lines.extend(usage)

    def __used_by_records(self, other_entity: str, entity_version: str, entity_name: str, dependency: dict,
                          lines: list):
        target = dependency.get('targetEntity', '')
        target_group = dependency.get('targetGroup', '')
        cardinality = dependency.get('cardinality', '')
        name = dependency.get('name', '')
        is_deprecated = dependency.get('isDeprecated', False)
        notes = ['Deprecated'] if is_deprecated else []
        how = None
        if entity_version == target:
            how = 'Included by'
        elif entity_name == target or (target == Constants.ANY_OBJECT and target_group == self.group_type):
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
            lines.append('| {} | [{}]({}) | {} | {} | {} |'.format(how, other_entity, rel_path, name, what,
                                                                   '; '.join(notes)))

    def __usage_table_header(self, lines: list):
        self.__back_to_overview(lines)
        lines.append('\n# {} Usage\n'.format(self.entity))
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
            elif Constants.TYPE in schema or 'const' in schema:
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
        if isinstance(parent_schema, dict) and parent_schema.get(Constants.TYPE, '') == Constants.ARRAY:
            items = parent_schema.get(Constants.ITEMS, {})
            if items.get(Constants.TYPE, '') == Constants.OBJECT or \
                    items.get(Constants.ALL_OF) is not None or \
                    items.get(Constants.ONE_OF) is not None or \
                    items.get(Constants.D_REF) is not None:
                hint = parent_schema.get(Constants.OSDU_INDEXING_TAG)
                comments = []
                if self.is_deprecated:
                    comments.append('Deprecated')
                if 'FeatureCollection' in self.entity:
                    comments.append('FeatureCollection-like structure indexed as GeoJSON')
                if 'Manifest' in self.entity:
                    comments.append('Not persisted, thus not indexed')
                IndexerHintsReport.add_indexer_hint(self.kind, cumulative_name, hint, ', '.join(comments))

    def __record_virtual_property(self, cumulative_name: str, schema):
        if cumulative_name == ' ':
            VirtualPropertiesReport.add_virtual_from_schema(self.kind, schema)
        if isinstance(schema, dict) and Constants.ABSTRACT_SPATIAL_LOCATION in schema.get(Constants.D_REF, ''):
            idx = len(self.spatial_priority_actual)
            comment = 'Not in list'
            if isinstance(self.spatial_priority, list) and cumulative_name in self.spatial_priority:
                idx = self.spatial_priority.index(cumulative_name)
                comment = 'Spatial priority as per schema'
            if idx in self.spatial_priority_actual:
                comment += ' conflict with ' + self.spatial_priority_actual[idx]
            self.spatial_priority_actual[idx] = {VirtualPropertiesReport.NAME: cumulative_name,
                                                 VirtualPropertiesReport.COMMENT: comment}
            VirtualPropertiesReport.add_virtual_location(self.kind, cumulative_name,
                                                         self.spatial_priority_actual)
        elif cumulative_name in self.name_priority:
            VirtualPropertiesReport.add_virtual_name(self.kind, cumulative_name, self.name_priority)

    def __watch_deprecation(self, cumulative_name, schema):
        description = schema.get(Constants.DESCRIPTION, '')
        if Constants.DEPRECATED in description or Constants.DEPRECATED in '; '.join(self.description_in_context):
            self.is_deprecated = cumulative_name
            self.is_deprecated_prefix = cumulative_name
        self.is_deprecated = cumulative_name.startswith(self.is_deprecated_prefix)

    def __add_object_description(self, schema: dict, cumulative_name: str, all_properties: list, parent_type,
                                 parent_schema, required):
        typ = schema.get(Constants.TYPE, 'None')
        description = schema.get(Constants.DESCRIPTION, '')
        self.__description_in_context_push(description)
        worth_it = self.__is_worth_it(schema)
        if cumulative_name != ' ' and typ == Constants.OBJECT and worth_it:
            self.__add_property_info(all_properties, cumulative_name, parent_schema, parent_type, required, schema,
                                     is_italic=True)

    def __is_worth_it(self, schema: dict) -> bool:
        title = schema.get(Constants.TITLE)
        if isinstance(title, str) and title == Constants.EXTENSION_PROPERTIES:
            title = None  # ignore ExtensionProperties
        description = schema.get(Constants.DESCRIPTION, '')
        #  -------description not empty----- title not empty ------------- description in context not empty
        return len(description) > 0 or title is not None or len(self.__description_in_context_cleaned()) > 0

    def __process_referenced_schema_fragment(self, all_properties: list, cumulative_name: str, ref_schema: dict,
                                             p_type, required, schema: dict):
        parent_type = '{} {}'.format(p_type, self.__get_referenced_entity(schema[Constants.D_REF])).strip()
        if self.__should_be_suppressed(parent_type):
            parent_type = '{} (nested structure, follow link for details)'.format(parent_type)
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
                        pt = '{}[{}]'.format(' '.join(parts), str(i))
                    self.__add_table_break_if_necessary(all_properties, cumulative_name, item)
                    self.__process_schema(item, cumulative_name, all_properties, pt, required=required)

    @staticmethod
    def __add_table_break_if_necessary(all_properties: list, cumulative_name: str, schema):
        if isinstance(schema, dict):
            d_ref = schema.get(Constants.D_REF)
            title = schema.get(Constants.TITLE)
            if cumulative_name == Constants.SYS_DATA:
                if d_ref is not None:
                    title = '.'.join(d_ref.split('/')[-1].split('.')[:-4])
                if title is not None:
                    all_properties.append(title)
            elif title is not None:
                all_properties.append(title)

    def __process_schema_type(self, all_properties, cumulative_name, parent_schema, parent_type, required, schema):
        typ = schema.get(Constants.TYPE, None)
        if typ in Constants.BASE_TYPES or 'const' in schema:
            self.__add_property_info(all_properties, cumulative_name, parent_schema, parent_type, required, schema)
        elif typ == 'array':
            if 'items' not in schema:
                Logger.log_error_or_warning('Error {} No schema defined {}.'.format(self.CONTEXT, cumulative_name))
            else:
                items = schema[Constants.ITEMS]
                if Constants.DESCRIPTION not in items:
                    items[Constants.DESCRIPTION] = schema.get(Constants.DESCRIPTION, '-')
                cumulative_name = '{}[]'.format(cumulative_name).strip()
                self.__process_schema(items, cumulative_name, all_properties, parent_type, schema,
                                      required=required)
        elif 'oneOf' in schema or 'anyOf' in schema:
            self.__process_schema_of(all_properties, cumulative_name, parent_type, required, schema)
        elif typ == Constants.OBJECT:
            self.__add_property_info(all_properties, cumulative_name, parent_schema, parent_type, required, schema)

    def __add_property_info(self, all_properties, cumulative_name, parent_schema, parent_type, required, schema,
                            is_italic=False):
        info = self.__compose_info(cumulative_name, parent_type, schema, parent_schema, required)
        fmt = '_{}_' if is_italic else '{}'
        if self.is_deprecated:
            fmt = '~~' + fmt + '~~'
        if fmt != '{}':
            for key in info.keys():
                if info[key] != ' ':
                    info[key] = fmt.format(info[key])
        all_properties.append(info)

    def __process_schema_properties(self, all_properties, cumulative_name, parent_type, schema):
        required = schema.get('required', None)
        self.description_in_context = []  # reset, this is a new object
        for key, value in schema[Constants.PROPERTIES].items():
            p_name = self.__make_cumulative_name(cumulative_name, key)
            self.__process_schema(value, p_name, all_properties, parent_type, required=required)
            self.__description_in_context_pop()

    def __process_schema_proposal(self, schema, cumulative_name, parent_type, parent_schema=None,
                                  required=None, counter=0):
        if isinstance(schema, dict):
            if Constants.PROPERTIES in schema:
                self.__process_schema_proposal_properties(cumulative_name, schema)
            elif Constants.TYPE in schema or 'const' in schema:
                self.__process_schema_proposal_type(cumulative_name, parent_schema, parent_type,
                                                    required, schema, counter)
            elif 'allOf' in schema or 'oneOf' in schema or 'anyOf' in schema:
                self.__process_schema_proposal_of(cumulative_name, parent_type, required, schema)
            elif Constants.D_REF in schema:
                ref_schema = self.__get_referenced_schema(schema[Constants.D_REF])
                if ref_schema is not None:
                    parent_type = self.__get_referenced_entity(schema[Constants.D_REF])
                    self.__add_proposal_row(counter, cumulative_name, parent_schema, parent_type, required, schema)

    def __process_schema_proposal_of(self, cumulative_name, parent_type, required, schema):
        for what_of in ['allOf', 'anyOf', 'oneOf']:
            if what_of in schema:
                for item in schema[what_of]:
                    self.__process_schema_proposal(item, cumulative_name, parent_type,
                                                   required=required)

    def __process_schema_proposal_type(self, cumulative_name, parent_schema, parent_type, required,
                                       schema, counter):
        typ = schema.get(Constants.TYPE, None)
        if typ in Constants.BASE_TYPES or 'const' in schema:
            self.__add_proposal_row(counter, cumulative_name, parent_schema, parent_type, required, schema)
        elif typ == 'array':
            if 'items' not in schema:
                Logger.log_error_or_warning('Error {} No schema defined {}.'.format(self.CONTEXT, cumulative_name))
            else:
                self.__add_proposal_row(counter, cumulative_name, parent_schema, parent_type, required, schema)
                items = schema['items']
                self.__process_schema_proposal(items, cumulative_name + '[]', parent_type, schema,
                                               required=required)
        elif 'oneOf' in schema or 'anyOf' in schema:
            self.__process_schema_proposal_of(cumulative_name, parent_type, required, schema)

    def __add_proposal_row(self, counter, cumulative_name, parent_schema, parent_type, required, schema):
        if self.__need_review_proposal():
            proposal = self.__compose_proposal_row(cumulative_name, parent_type, schema, parent_schema, required,
                                                   counter)
            target = self.all_structures_as_sheets.get(parent_type, list())
            if len(proposal) > 0:
                target.append(proposal)
                self.all_structures_as_sheets[parent_type] = target

    def __process_schema_proposal_properties(self, cumulative_name, schema):
        required = schema.get('required', None)
        parts = cumulative_name.split('.')
        parent_type = self.CONTEXT if len(parts) < 2 else parts[-1].replace('[]', '')
        for counter, (key, value) in enumerate(schema[Constants.PROPERTIES].items(), start=1):
            p_name = self.__make_cumulative_name(cumulative_name, key)
            self.__process_schema_proposal(value, p_name, parent_type,
                                           required=required, counter=counter)

    def __compose_proposal_row(self, cumulative_name, parent_type, schema, parent_schema, required, counter) -> list:
        if not cumulative_name.startswith(Constants.SYS_DATA):
            return []
        name = cumulative_name.split('.')[-1].replace('[]', '')
        ref_obj, ref_obj_ver, ref_obj_gt = self.__reference_object_from_pattern(schema, name)
        p_type = schema.get(Constants.TYPE, Constants.OBJECT)  # Default for $ref is object
        return [
            str(counter),
            name,  # name - leaf node name = name_components[-1]
            schema.get(Constants.TITLE, self.__camel_case_split(name)),  # title
            schema.get(Constants.DESCRIPTION, '-'),  # description
            p_type,  # Type
            schema.get(Constants.FORMAT, 'n/a'),  # Format
            schema.get('const', 'n/a'),  # Constant
            schema.get(Constants.EXAMPLE, 'n/a'),  # Example
            'The Open Group',  # Attribution Authority
            'The OSDU Data Platform',  # Publication
            'Evergreen',  # Revision
            ref_obj,
            ref_obj_ver,
            ref_obj_gt,
            'n/a',  # Existing standard
            self.__boolean_to_y_n(self.__is_required(required, name)),  # is required
            self.__boolean_to_y_n(schema.get(Constants.OSDU_DERIVED_TAG, False)),  # is derived
            self.__boolean_to_y_n(not schema.get(Constants.OSDU_INDEXING_TAG, False)),  # indexing
            'No Change',  # Proposal action
            'High',  # Priority
            '',  # Proposal
            'OSDU Data Definition']  # Operators

    @staticmethod
    def __boolean_to_y_n(flag: bool) -> str:
        if flag:
            return 'Y'
        else:
            return 'N'

    def __compose_info(self, cumulative_name: str, parent_type: str, schema: dict, parent_schema: str,
                       required) -> dict:
        title = cumulative_name.split('.')[-1].replace('[]', '')
        is_required = self.__is_required(required, title)
        title = Report.__camel_case_split(title)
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
            elif pp == Constants.TYPE and 'const' in schema:
                self.__set_info_const(info, schema)
            elif pp == Constants.TYPE and 'enum' in schema:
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
        return '(No{} {})'.format(t, Report.COLUMN_HS[i].lower())

    def __post_process_info_column(self, i, info, pp):
        if info[pp] == '':
            info[pp] = ' '
        if i == self.PATTERN:
            info[pp] = self.__set_info_pattern_link(info, pp)
        elif i in [self.EXAMPLE, self.SKIP_IDX]:
            info[pp] = html.escape(info[pp]).replace('&quot;', '\\"')
        info[pp] = info[pp].replace('\n', ' ').replace('\t', ' ').replace('|', '&#124;')

    def __set_info_pattern_link(self, info, pp):
        pattern = info[pp]
        if pattern.startswith('^'):
            pattern = '<code>{}</code>'.format(html.escape(pattern))  # html.escape(pattern)
            if info[self.COLUMNS[self.CUM_NAME]] != Constants.SYS_ID:
                entity_types, md_paths = self.__find_relations_by_pattern(pattern)
                for i in range(len(entity_types)):
                    pattern += self.RELATIONSHIP.format('', entity_types[i], md_paths[i])
        elif 'No pattern' not in pattern:
            return '<code>{}</code>'.format(html.escape(pattern))  # html.escape(pattern)   #
        return pattern

    @staticmethod
    def __extract_entity_types_from_pattern(pattern: str) -> list:
        last_part = pattern.replace(Constants.SRN_NAMESPACE_PREFIX_P + ':', '').split(Constants.SLASH_SEPARATOR)[-1]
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
        elif pp == Constants.TYPE and 'enum' in schema:
            Report.__set_info_enum(info, schema)
        elif pp == Constants.DESCRIPTION:  # and len(self.description_in_context) > 0:
            info[pp] = ' Fragment Description: '.join(self.__description_in_context_cleaned())
        else:
            info[pp] = schema[pp]

    @staticmethod
    def __set_info_const(info: dict, schema: dict):
        const = schema.get('const')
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
        enumerations = schema.get('enum')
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
        other_entities, paths = self.__find_relations_by_cumulative(info[self.COLUMNS[self.CUM_NAME]])
        if other_entities and paths:
            info[self.COLUMNS[self.CUM_NAME]] = self.__make_links_for_cumulative(info[self.COLUMNS[self.CUM_NAME]],
                                                                                 other_entities, paths)
        elif pattern is not None:
            other_entities, paths = self.__find_relations_by_pattern(pattern)
            info[self.COLUMNS[self.CUM_NAME]] = self.__make_links_for_cumulative(info[self.COLUMNS[self.CUM_NAME]],
                                                                                 other_entities, paths)
        parent_type = info[self.COLUMNS[self.PARENT_TYPE]].split(' ')  # there may be oneOf/anyOf comments to preserve
        final = []
        for p_t in parent_type:
            md_file = self.ENTITY_TYPE_TO_MD.find_markdown_for_entity(p_t)
            if md_file is not None:
                ref = pathlib.Path(os.path.relpath(md_file, dir_path)).as_posix()
                final.append('[{}]({})'.format(p_t, ref))
            else:
                final.append(p_t)
        if final:
            info[self.COLUMNS[self.PARENT_TYPE]] = ' '.join(final)

    def __make_links_for_cumulative(self, cumulative, other_entities, paths):
        result = cumulative
        if cumulative != Constants.SYS_ID:
            for i in range(len(paths)):
                result += self.RELATIONSHIP.format('', other_entities[i], paths[i])
        return result

    def __back_to_overview(self, lines):
        dir_path = os.path.dirname(self.md_path)
        overview_path = Constants.get_overview_readme_path()
        ref = pathlib.Path(os.path.relpath(overview_path, dir_path)).as_posix()
        lines.append(' ')
        lines.append('[Back to Overview README]({}) --- {}'.format(ref, Constants.BACK_TO_TOC))
        lines.append(' ')

    @staticmethod
    def __links_to_json_schemas(kind: str, entity: str, path: str, md_path: str, lines: list):
        Report.__add_superseded_note(entity, md_path, lines)
        Report.__add_migration_note(kind, md_path, lines)
        authoring = Report.__get_authoring_schema(path, md_path)
        generated = pathlib.Path(os.path.relpath(path, os.path.dirname(md_path))).as_posix()
        example_p = Report.__get_example_record_path(path, md_path)
        Report.__report_proposal(entity, path, md_path, lines)
        lines.append('* Link to &rarr; [Authoring Schema {}{}]({})'.format(entity, Constants.JSON_EXTENSION, authoring))
        lines.append('* Link to &rarr; [Generated Schema {}{}]({})'.format(entity, Constants.JSON_EXTENSION, generated))
        if example_p is not None:
            lines.append('* Link to &rarr; [Example Record {}{}]({}) **Note:** this is auto-generated and '
                         'not intended to be meaningful from a domain perspective.'.format(entity,
                                                                                           Constants.JSON_EXTENSION,
                                                                                           example_p))
        wex = WorkedExamples.get_worked_examples(kind, md_path)
        lines.extend(wex)

    @staticmethod
    def __add_migration_note(kind, md_path, lines):
        what, migration_guide = MigrationGuideInventory.get_migration_guide(kind, md_path)
        if what and migration_guide:
            rel_g_md = pathlib.Path(os.path.relpath(migration_guide, os.path.dirname(md_path))).as_posix()
            lines.append(
                '* **Migration Guide** {} [`{}`]({})'.format(what, kind, rel_g_md))

    @staticmethod
    def __add_superseded_note(entity, md_path, lines):
        superseded = EntityDependencies.ENTITY_DEPENDENCIES[entity].get(Constants.SUPERSEDED_BY)
        if superseded and superseded != entity and superseded in EntityDependencies.ENTITY_DEPENDENCIES:
            s_md = md_path.replace(entity, superseded)
            rel_s_md = pathlib.Path(os.path.relpath(s_md, os.path.dirname(md_path))).as_posix()
            s_kd = EntityDependencies.ENTITY_DEPENDENCIES[superseded].get(Constants.SYS_KIND, 'Error')
            lines.append(
                '* **Superseded by** &rarr; [`{}`]({})'.format(s_kd, rel_s_md))

    def __find_relations_by_cumulative(self, cumulative):
        dependencies = []
        md_files = []
        parts = cumulative.split('.')
        prp = parts[-1].replace('[]', '')  # remove the array marker of the last element of cumulative
        if self.dependencies is not None and 'relations' in self.dependencies:
            for dep in self.dependencies['relations']:
                if dep['name'] == prp and dep[Constants.TYPE] == 'relation' and dep['targetEntity'] is not None:
                    md_file = self.ENTITY_TYPE_TO_MD.find_markdown_for_entity(dep['targetEntity'])
                    if md_file is not None:
                        dependencies.append(dep['targetEntity'])
                        md_files.append(pathlib.Path(
                            Utility.get_relative_path(md_file, os.path.dirname(self.md_path))).as_posix())
        if not md_files:
            return None, None
        return dependencies, md_files

    def __find_relations_by_pattern(self, pattern: str):
        ets = self.__extract_entity_types_from_pattern(pattern)
        md_paths = []
        entity_types = []
        for entity_type in ets:
            target_file = self.ENTITY_TYPE_TO_MD.find_markdown_for_entity(entity_type)
            if target_file is not None:
                md_paths.append(pathlib.Path(
                    Utility.get_relative_path(target_file, os.path.dirname(self.md_path))).as_posix())
                entity_types.append(entity_type)
        return entity_types, md_paths

    @staticmethod
    def __get_referenced_entity(ref):
        parts = ref.split('/')
        if ref.startswith(Constants.HASH_DEFINITIONS):
            return parts[-1]
        else:
            return parts[-1].replace(Constants.JSON_EXTENSION, '')

    def __get_referenced_schema(self, ref: str):
        schema = None
        is_definition = ref.startswith(Constants.HASH_DEFINITIONS)
        file = ref.split('/')[-1]
        if is_definition:
            schema = self.definitions.get(file)
        else:
            path = Utility.get_generated_path(file)
            if path:
                schema = Utility.load_json(path)
        return schema

    @staticmethod
    def __make_cumulative_name(prefix, name):
        if prefix == ' ':
            return name
        return '.'.join([prefix, name])

    @staticmethod
    def __camel_case_split(text):
        words = re.sub(r'((?<=[a-z])[A-Z]|(?<!\A)[A-Z](?=[a-z]))', r' \1', text)
        return words.title()

    @staticmethod
    def __get_e_r_png(path, md_path):
        path = Utility.get_target_path(path, Constants.ER_FOLDER[0], Constants.DIAGRAMS_FOLDER)
        path = path.replace(Constants.JSON_EXTENSION, '.png')
        if os.path.isfile(path):
            return pathlib.Path(os.path.relpath(path, os.path.dirname(md_path))).as_posix()
        return None

    @staticmethod
    def __get_authoring_schema(path, md_path):
        path = Utility.get_target_path(path, Constants.AUTHORING_FOLDER[0])
        if os.path.isfile(path):
            return pathlib.Path(os.path.relpath(path, os.path.dirname(md_path))).as_posix()
        else:
            Logger.log_error_or_warning('Error: no schema at {}.'.format(path))
        return None

    @staticmethod
    def __get_example_record_path(path, md_path):
        path = Utility.get_target_path(path, Constants.EXAMPLES_FOLDER[0])
        if os.path.isfile(path):
            return pathlib.Path(os.path.relpath(path, os.path.dirname(md_path))).as_posix()
        return None

    @staticmethod
    def create_e_r_readme():
        fmt = '* [{}]({})'
        files = Utility.find_files(Constants.ER_FOLDER, Constants.SCHEMA_ROOT, '*.md')
        path = Constants.get_overview_readme_path()
        dir_path = os.path.dirname(path)
        e_r = os.path.basename(dir_path)
        lines = [Constants.TOC_ANCHOR, '### Table of Contents', ' ', '[[_TOC_]]', ' ', '# List of Documented Entities',
                 ' ', '* Link to entity type documentation &mdash; _Schema description_', ' ']
        group = ''
        for file in sorted(files):
            if Report.__skip_it(file, e_r):  # Constants.PROPOSAL_TEMPLATE.split('.')[0] in file:
                continue
            if os.path.basename(os.path.dirname(file)) != e_r and \
                    os.path.basename(file) != os.path.basename(path):  # ignore the README.md and siblings
                ref = pathlib.Path(os.path.relpath(file, dir_path)).as_posix()
                entity = os.path.basename(os.path.splitext(file)[0])
                description = Report.__get_description(entity)
                new_group = os.path.basename(os.path.dirname(file))
                if new_group != group:
                    lines.append('## "{}" Schemas'.format(new_group))
                    group = new_group
                lines.append(fmt.format(entity, ref) + description)
        lines.append('# Other Reports')
        lines.append('### Supported File Formats')
        ref = pathlib.Path(os.path.relpath(SupportedFormatsReport.SUPPORTED_FORMATS_REPORT_PATH, dir_path)).as_posix()
        lines.append(fmt.format('Table of `work-product-component` types with supported bulk file formats',
                                ref))
        lines.append('### Indexer Hints Summary')
        ref = pathlib.Path(os.path.relpath(IndexerHintsReport.path(), dir_path)).as_posix()
        lines.append(fmt.format('Table of schemas with arrays of objects and hints for the indexer.',
                                ref))
        lines.append('### Summary of Virtual Properties')
        ref = pathlib.Path(os.path.relpath(VirtualPropertiesReport.path(), dir_path)).as_posix()
        lines.append(fmt.format('Table of schemas and their selected default map location priority and default name.',
                                ref))

        lines.append('### Changes compared to Community Mirror Site')
        ref = pathlib.Path(os.path.relpath(ChangeReport.get_change_report_path(), dir_path)).as_posix()
        lines.append(fmt.format('Table of changes/additions of objects',
                                ref))
        lines.extend(['', Constants.BACK_TO_TOC])

        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding=Constants.UTF8) as text_file:
            text_file.writelines('\n'.join(lines))

    @staticmethod
    def __skip_it(path: str, e_r: str) -> bool:
        skip = Constants.PROPOSAL_TEMPLATE.split('.')[0] in path or ChangeReport.CHANGE_REPORTS_FOLDER in path
        skip = skip or os.path.basename(os.path.dirname(path)) == e_r
        skip = skip or os.path.basename(path) == os.path.basename(Constants.get_overview_readme_path())
        return skip

    def __get_description(entity: str) -> str:
        file = Report.ENTITY_TYPE_TO_MD.entity_json.get(entity)
        if file is None:
            return ''
        schema = Utility.load_json(file)
        description = schema.get(Constants.DESCRIPTION)
        if description is None:
            return ''
        return ' &mdash; _{}_'.format(description.replace('\n', ''))