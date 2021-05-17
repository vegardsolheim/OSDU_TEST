from typing import Union, Tuple
import os
import pathlib
import argparse
import json
import re
import sys
import subprocess
import html
import copy
import parse
import openpyxl
from openpyxl.styles import NamedStyle, Font, Border, Side
from OsduSchemaComposer import Constants, Utility, Logger, ChangeReport, EntityTypeToMarkdown
from Examples import WorkedExamples


class ErAnalyzer(object):
    def __init__(self):
        parser = argparse.ArgumentParser(
            description="Analyze the entity relationships, create E-R diagrams (PlantUML) and markdown "
                        "documentation for each entity.")
        parser.add_argument('-e', type=str,
                            help='The entity name to analyze (must match a file name with the same name); '
                                 'no argument: create E-R diagrams for all entities in the Generated folder.',
                            default=None)
        parser.add_argument('-priority', type=str,
                            help='prioritize proposed over published reference values, e.g. "Published,Authoring"',
                            default='Published,Authoring')
        parser.add_argument('-g', action='store_true', help='generate png images from PlantUML files', default=False)
        parser.add_argument('-ref_val_workbooks', action='store_true',
                            help='Create not yet existing reference value workbooks for reference value types',
                            default=False)
        parser.add_argument('-skip', type=str, help='include reference type relationships in E-R diagram',
                            default=None)
        parser.add_argument('-review_template', type=str, help='create a property list for review proposal workbooks. '
                                                               'The value is an entity name.',
                            default=None)
        suppress = 'AbstractCommonResources,AbstractFeatureCollection,AbstractAnyCrsFeatureCollection,AbstractMetaItem'
        parser.add_argument('-suppress', type=str,
                            help='suppress property expansion for this comma-separated type list. Default: ' + suppress,
                            default=suppress)
        arguments = parser.parse_args()
        self.entity_dependencies = EntityDependencies().ENTITY_DEPENDENCIES
        self.dependency_file = EntityDependencies().ENTITY_DEPENDENCIES_PATH
        self.generate_review_proposal = arguments.review_template
        self.suppressed_items = arguments.suppress.split(',')
        self.skip_filter = None
        self.main_entity = None
        self.group_type = None
        self.pub_proposed_priority = arguments.priority.split(',')
        if arguments.skip:
            match = arguments.skip.replace('*', '.+')
            self.skip_filter = re.compile(match)
        else:
            self.skip_filter = re.compile('.+Type')  # drop all entities with Type in the name
        self.do_all = arguments.e is None
        if self.do_all:
            entities = self.__all_entities()
        else:
            entities = arguments.e.split(',')
        # round 1, make e-r puml
        for entity in entities:
            print('Working on E-R for {}'.format(entity))
            self.__create_single_e_r(entity)

        if arguments.g:
            self.__generate_plant_uml_png()

        self.__create_reports(entities)
        if arguments.ref_val_workbooks:
            GenerateProposedReferenceValueWorkbooks()
        supported_formats = SupportedFormatsReport()
        supported_formats.create_report()
        Logger.report(report_spelling=False)

    def __create_reports(self, entities):
        workbook_reader = ReferenceValueWorkbookReader(self.pub_proposed_priority)
        for entity in entities:
            if not Constants.skip_this(entity):
                print('Working on markdown for {}'.format(entity))
                dependencies = self.entity_dependencies.get(entity, None)
                Report(entity, dependencies, workbook_reader, self.generate_review_proposal, self.suppressed_items)
        IndexerHintsReport.save()
        Report.create_e_r_readme()

    @staticmethod
    def __generate_plant_uml_png():
        j_path = os.path.join('_jar', 'plantuml.jar')
        command = 'java -jar {} -DPLANTUML_LIMIT_SIZE=8192 "{}/{}/*/*.puml"'.format(j_path, Constants.ER_FOLDER[0],
                                                                                    Constants.DIAGRAMS_FOLDER)
        print('Creating image files with command {}'.format(command))
        result = []
        process = subprocess.Popen(command,
                                   shell=True,
                                   stdout=subprocess.PIPE,
                                   stderr=subprocess.PIPE)
        errcode = process.returncode
        for line in process.stderr:
            sys.stdout.write(line.decode('utf-8'))
            errcode = 'Something went wrong'
        sys.stdout.flush()
        for line in process.stdout:
            sys.stdout.write(line.decode('utf-8'))
            result.append(line.decode('utf-8'))
        sys.stdout.flush()

        if errcode is not None:
            raise subprocess.CalledProcessError(returncode=-1,
                                                cmd='Command {} failed, see above for details'.format(command))
        print('Creating image files finished')

    def __do_expand(self, entity):
        if self.skip_filter is None:
            return entity not in ['AbstractSpatialLocation']
        else:
            if self.group_type == 'reference-data' and 'Abstract' in entity:
                #  if 'Type' in self.main_entity and 'Abstract' in entity:
                return True
            return (entity.startswith('AbstractWPCGroupType')) or (not self.skip_filter.match(entity))

    @staticmethod
    def __all_entities():
        paths = Utility.find_files(Constants.GENERATED_FOLDER, Constants.SCHEMA_ROOT)  # all .json
        entities = list()
        for path in paths:
            entity = os.path.basename(path).replace(Constants.JSON_EXTENSION, '')
            if not Constants.skip_this(entity):
                entities.append(entity)
        return sorted(entities)

    def __create_single_e_r(self, entity):
        if Constants.skip_this(entity) or entity.startswith((Constants.PROPOSAL_TEMPLATE.split('.')[0])):
            return
        if entity not in self.entity_dependencies:
            exit('Entity {} not found in {}'.format(entity, Utility.get_relative_path(self.dependency_file)))
        self.main_entity = entity
        self.group_type = self.entity_dependencies[entity]['group']
        skip_filter = self.skip_filter
        if entity.split('.')[0] == 'Manifest':
            match = "*Type|Resource*|AbstractMetaItem|OSDURegion|AbstractLegalParentList|ExistenceKind"
            match = match.replace('*', '.+')
            self.skip_filter = re.compile(match)

        diagram = self.__puml_prelude(entity, self.entity_dependencies[entity]['entity_name'])

        self.__add_compositions(diagram, entity)
        self.__add_relations(diagram, entity)

        diagram.extend(self.__puml_postlude())

        e_path = Utility.get_authoring_path(entity)
        path = Utility.get_target_path(e_path, Constants.ER_FOLDER[0], Constants.DIAGRAMS_FOLDER)
        path = path.replace(Constants.JSON_EXTENSION, '.puml')
        self.__save_puml(diagram, path)
        self.skip_filter = skip_filter

    def __puml_prelude(self, entity_version, entity_name):
        colors = self.__background_colors()
        generalization = self.__generalization(entity_version, entity_name)
        class_def, class_name = self.__class_definition(entity_name, main_class=True)
        return ['@startuml',
                'skinparam class {',
                *colors,
                '    packageStyle rectangle',
                '}',
                'package "{} Entity" <<rectangle>>'.format(entity_version),
                '{',
                *generalization,
                '   note top of "{}" : Class evaluated\\nin this E-R diagram'.format(class_name)
                ]

    @staticmethod
    def __background_colors() -> list:
        lines = ['    BackgroundColor<<master-data>> LightSalmon',
                 '    BackgroundColor<<work-product-component>> Gold',
                 '    BackgroundColor<<abstract>> LightSteelBlue',
                 '    BackgroundColor<<reference-data>> Turquoise',
                 '    BackgroundColor<<Abstraction>> LightSkyBlue',
                 '    BackgroundColor<<error>> Red']
        for abstraction in Constants.ABSTRACTIONS.values():
            lines.append('    BackgroundColor<<{}>> LightSkyBlue'.format(abstraction))
        return lines

    def __generalization(self, entity_version: str, entity_name: str) -> list:
        prefix = 'Abstraction of '
        lines = list()
        class_def, class_name = self.__class_definition(entity_name, main_class=True)
        item = self.entity_dependencies.get(entity_version)
        if item is not None:
            for abstraction in item.get('inherited_from', list()):
                name = abstraction.get('name', 'No name')
                cd = 'abstract class "{}" <<{}>>'.format(prefix + name, name)
                lines.append('{}'.format(cd))
                # swap . with : to prevent hiccups in puml
                cd = '"{}" <|-- "{}"'.format(prefix + name, self.__swap_dots_remove_version_no(entity_name))
                lines.append('{}'.format(cd))
        lines.append('{}'.format(class_def))
        return lines

    @staticmethod
    def __puml_postlude():
        return [
            '}',
            'package "Legend"  <<rectangle>> #EEEEEE {',
            '   abstract class "Super Type" <<Abstraction>>',
            '   class MasterDataEntity <<master-data>>',
            '   class WorkProductComponent <<work-product-component>>',
            '   abstract class AbstractEntity <<abstract>>',
            '   "Super Type" <|-- MasterDataEntity',
            '   MasterDataEntity *- "1" AbstractEntity : MasterDataEntity\\nis composed of one\\nAbstractEntity',
            '   WorkProductComponent *- "*" AbstractEntity : ' +
            'WorkProductComponent\\nis composed of many\\nAbstractEntities',
            '   MasterDataEntity "1" <-- WorkProductComponent : Relationship\\nto one',
            '   class UnspecifiedEntity <<any-group-type>>',
            '   WorkProductComponent --> "*" UnspecifiedEntity: Named relationship\\nto many',
            '   class ReferenceEntity << reference-data >>',
            '   WorkProductComponent --> "1" ReferenceEntity: Named relationship\\nto one',
            '}',
            '@enduml'
        ]

    def __add_compositions(self, diagram, entity):
        for dep in self.entity_dependencies[entity]['dependencies']:
            class_def, class_name = self.__class_definition(dep)
            diagram.append(class_def)
            self.__add_compositions(diagram, dep)
            if self.__do_expand(dep):
                self.__add_relations(diagram, dep)

    def __add_relations(self, diagram, entity, expand=True):
        if entity == Constants.ANY_OBJECT:
            return  # we cannot chase unspecified object relations
        entity_version, entity_def = self.__try_find_entity_name_in_dependencies(entity)
        entity_name = entity_def['entity_name']

        for relationship in self.entity_dependencies[entity_version]['relations']:
            try:
                target_entity = relationship['targetEntity']
                group_type = relationship['targetGroup']
                if target_entity is None:
                    continue  # give up
                if self.skip_filter is not None and not self.__do_expand(target_entity):
                    continue  # give up
                name = relationship['name']
                if relationship.get(Constants.X_SIDE_CAR, False):
                    name = '[Side-Car relationship via]\\n{}'.format(name)
                cardinality = relationship['cardinality']
                rel_type = relationship[Constants.TYPE]
                class_def, class_name = self.__class_definition(target_entity, group_type=group_type)
                relation_def = self.__relation(entity_name, class_name, name, cardinality, rel_type)
                self.__add_to_diagram(class_def, diagram, expand, rel_type, relation_def, target_entity)
            except KeyError as err:
                Logger.log_error_or_warning('Error for entity {}: {}'.format(entity, str(err)))

    def __add_to_diagram(self, class_def, diagram, expand, rel_type, relation_def, target_entity):
        add = (class_def not in diagram or relation_def not in diagram) and (rel_type == 'composition' or expand)
        if add:
            if class_def not in diagram:
                diagram.append(class_def)
            if relation_def not in diagram:
                diagram.append(relation_def)
            if expand:
                self.__add_relations(diagram, target_entity, self.__do_expand(target_entity))

    def __try_find_entity_name_in_dependencies(self, entity):
        entity_version = entity
        if entity not in self.entity_dependencies:
            entity_def = None
            for key, value in self.entity_dependencies.items():
                if value['entity_name'] == entity:
                    entity_def = value
                    entity_version = key
            if entity_def is None:
                exit('Error: entity {} not found as target definition.'.format(entity))
        else:
            entity_def = self.entity_dependencies[entity]
            entity_version = entity
        return entity_version, entity_def

    @staticmethod
    def __save_puml(lines, path):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding='utf-8') as text_file:
            text_file.writelines('\n'.join(lines))

    @staticmethod
    def __relation(entity, relation, name, cardinality=None, rel_type=None):
        arrow = '-->'
        if rel_type is not None and rel_type == 'composition':
            arrow = '*--'
        crd = ''
        if '.' in relation:
            relation = relation.split('.')[0]
        if cardinality is not None:
            crd = '"{}"'.format(cardinality)
        entity = ErAnalyzer.__swap_dots_remove_version_no(entity)  # swap . with : to prevent hiccups in puml
        # relationship name can stay as is
        return '   "{}" {} {} "{}" : "{}"'.format(entity, arrow, crd, relation, name)

    @staticmethod
    def __class_definition(name: str, group_type=None, main_class=False) -> Tuple[str, str]:
        if group_type is None:
            group_type = ErAnalyzer.__get_group_type(name)
        entity = ErAnalyzer.__swap_dots_remove_version_no(name)  # swap . with : to prevent hiccups in puml
        prefix = '   '
        if main_class:
            prefix = ''
        if name.startswith('Abstract') or group_type == 'abstract':
            prefix += 'abstract '
        stereotype = group_type
        if entity == Constants.ANY_OBJECT:
            entity = '{}/{}'.format(group_type, entity)
        return '{}class "{}" <<{}>>'.format(prefix, entity, stereotype), entity

    @staticmethod
    def __swap_dots_remove_version_no(name: str) -> str:
        parts = name.split('.')
        if len(parts) >= 4:
            name = ':'.join(parts[:len(parts) - 3])
        else:
            name = ':'.join(parts)
        return name

    @staticmethod
    def __get_group_type(entity):
        if entity == Constants.ANY_OBJECT:
            return 'any-group-type'
        path = Utility.get_authoring_path(entity, False)
        if path is None:
            return 'error'
        else:
            group_type = os.path.dirname(path)
            group_type = os.path.basename(group_type)
            return group_type


class EntityDependencies(object):
    ENTITY_DEPENDENCIES = None
    ENTITY_DEPENDENCIES_PATH = None

    def __init__(self):
        if self.ENTITY_DEPENDENCIES is None:
            path = os.path.join(Constants.SCHEMA_ROOT, *Constants.ER_FOLDER, Constants.DEPENDENCIES)
            if not os.path.exists(path):
                exit('Error dependency and relationship resource not found: {}'.format(path))
            self.ENTITY_DEPENDENCIES_PATH = path
            raw = Utility.load_json(path)
            self.ENTITY_DEPENDENCIES = dict(sorted(raw.items()))  # order by schema names, alphabetically

    @staticmethod
    def dependency_file():
        return EntityDependencies.ENTITY_DEPENDENCIES_PATH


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
        sep = ['-----']
        for _ in range(1, len(self.headers)):
            sep.append(sep[0])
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


class SupportedFormatsReport(object):
    WPC = 'work-product-component'
    GENERATED_WPC = [Constants.GENERATED_FOLDER[0], WPC]
    SUPPORTED_FORMATS_REPORT_PATH = os.path.join(Constants.SCHEMA_ROOT, Constants.ER_FOLDER[0], WPC, 'README.md')

    def __init__(self):
        self.generated = sorted(Utility.find_files(self.GENERATED_WPC, Constants.SCHEMA_ROOT))
        self.report_path = self.SUPPORTED_FORMATS_REPORT_PATH
        self.lines = ['# Supported Bulk Standards']
        self.__link_to_overview_md()
        self.lines.extend([
            '| Schema ID (kind) | Description | Supported File Formats / Standards|',
            '|----|----|----|'])

    def create_report(self):
        for item in self.generated:
            schema = Utility.load_json(item)
            elements = list()
            kind = schema.get(Constants.X_SCHEMA_SOURCE, '')
            kind_link = self.__link_to_md(kind, item)
            elements.append(kind_link)
            description = schema.get(Constants.DESCRIPTION, '-')
            if description == "":
                description = '-'
            elements.append(description)
            elements.append(Report.formatted_comma_separated_list(schema))
            self.lines.append(Report.COL_SEP + Report.COL_SEP.join(elements) + Report.COL_SEP)
        self.__link_to_overview_md()
        Report.save_md(self.lines, self.report_path)

    def __link_to_md(self, kind: str, path: str) -> str:
        lnk = Report.make_md_path(path)
        ref = pathlib.Path(os.path.relpath(self.report_path, lnk)).as_posix()
        result = '&rarr; [{}]({})'.format(kind, ref)
        return result

    def __link_to_overview_md(self):
        self.overview = Report.get_overview_readme_path()
        ref = pathlib.Path(os.path.relpath(self.overview, self.report_path)).as_posix()
        self.lines.append(' ')
        self.lines.append('[Back to Overview README]({})'.format(ref))
        self.lines.append(' ')


class IndexerHintsReport(object):
    __FMT = '|{}|'
    HINTS = dict()

    def __init__(self):
        pass  # all static

    @staticmethod
    def add_indexer_hint(kind: str, ck: str, indexer_hint: Union[dict, None], comment: str):
        if ck.endswith('meta[]'):
            return
        if indexer_hint is None:
            ih = 'object (default)'
        else:
            ih = indexer_hint.get(Constants.TYPE, 'Incorrect indexer hint')
        if len(comment) == 0:
            comment = '-'
        record = IndexerHintsReport.__FMT.format('|'.join([kind, ck, ih, comment]))
        if kind not in IndexerHintsReport.HINTS:
            IndexerHintsReport.HINTS[kind] = list()
        IndexerHintsReport.HINTS[kind].append(record)

    @staticmethod
    def hint_per_kind_and_cumulative(kind: str, cumulative: str) -> str:
        if kind in IndexerHintsReport.HINTS:
            for item in IndexerHintsReport.HINTS[kind]:
                parts = item.split('|')
                if parts[2].startswith(cumulative):
                    return parts[3]
        return ''

    @staticmethod
    def __header() -> list:
        return [IndexerHintsReport.__FMT.format('|'.join(['Kind', 'Cumulative Name', 'Indexer Hint', 'Comment'])),
                IndexerHintsReport.__FMT.format('|'.join(['----', '----', '----', '----']))]

    @staticmethod
    def report() -> list:
        lines = ['### Table of Contents', ' ', '[[_TOC_]]', ' ',
                 '# About Indexer Hints ', ' ',
                 'OSDU Data Definitions decorates arrays of objects with hints to the (Elastic) indexer. The hints '
                 'refer to Elastic terminology. Further documentation is available via the following links:',
                 '* **object** (which is also the default), see [Elastic documentation for `object`]'
                 '(https://www.elastic.co/guide/en/elasticsearch/reference/master/object.html#object)',
                 '* **flattened**, see [Elastic documentation for `flattened`]'
                 '(https://www.elastic.co/guide/en/elasticsearch/reference/master/flattened.html#flattened)',
                 '* **nested**, see [Elastic documentation for `nested`]'
                 '(https://www.elastic.co/guide/en/elasticsearch/reference/master/nested.html#nested)', ' ',
                 '# Indexer Hints per Kind', ' ']
        last_gt = ''
        et_to_md = Report.ENTITY_TYPE_TO_MD
        e_r_path = os.path.dirname(IndexerHintsReport.path())
        for k in sorted(IndexerHintsReport.HINTS.keys()):
            gt_it = k.split(':')[2]
            et = gt_it.split(Constants.SEPARATOR_UNESCAPED)[-1] + '.' + k.split(':')[-1]
            md = et_to_md.find_markdown_for_entity(et)
            if Constants.SEPARATOR_UNESCAPED in k:
                gt = gt_it.split(Constants.SEPARATOR_UNESCAPED)[0]
            else:
                if 'Abstract' in k:
                    gt = 'abstract'
                elif gt_it == 'Manifest':
                    gt = gt_it
                else:
                    gt = 'unknown group-type'
            if gt != last_gt:
                lines.append('\n')
                lines.append('## {}'.format(gt))
                last_gt = gt
                lines.extend(IndexerHintsReport.__header())
            if md is not None:
                ref = pathlib.Path(os.path.relpath(md, e_r_path)).as_posix()
                link = '&rarr; [{}]({})'.format(k, ref)
                for r in IndexerHintsReport.HINTS[k]:
                    r = r.replace(k, link)
                    lines.append(r)
            else:
                Logger.log_error_or_warning('Warning: md-file for {} does not yet exist. Re-run.'.format(k))
        return lines

    @staticmethod
    def path() -> str:
        return os.path.join(Constants.SCHEMA_ROOT, *Constants.ER_FOLDER, 'IndexerHintsReport.md')

    @staticmethod
    def save():
        path = IndexerHintsReport.path()
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding='utf-8') as text_file:
            text_file.writelines('\n'.join(IndexerHintsReport.report()))


class Report(object):
    ENTITY_TYPE_TO_MD = EntityTypeToMarkdown()
    BASE_TYPES = ['string', 'integer', 'number', 'boolean']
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

    def __init__(self, entity: str, dependencies: dict, workbook_reader: ReferenceValueWorkbookReader,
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
        self.description_in_context = None
        all_properties = list()
        path = Utility.get_generated_path(entity)
        self.md_path = self.make_md_path(path)
        if not os.path.isfile(path):
            Logger.log_error_or_warning('The entity {} does not exist: {}'.format(entity, path))
            return
        schema = Utility.load_json(path)
        self.CONTEXT = entity
        self.all_structures_as_sheets = {entity: []}
        self.current_structure = entity
        self.kind = schema.get(Constants.X_SCHEMA_SOURCE, 'ns:wks:None:0.0.0')
        cumulative_name = ' '
        self.definitions = schema.get('definitions')
        self.__process_schema(schema, cumulative_name, all_properties, ' ')
        if self.__need_review_proposal():
            self.__process_schema_proposal(schema, cumulative_name, entity)
            proposal_path = self.md_path + '.csv'
            print('Creating Review Proposal csv: {}'.format(proposal_path))
            with open(proposal_path, "w", encoding='utf-8') as text_file:
                for key, value in self.all_structures_as_sheets.items():
                    text_file.write('Sheet: {}\n'.format(key))
                    for item in value:
                        text_file.write('\t'.join(item) + '\n')
        self.__create_report(entity, schema, all_properties, path)

    def __create_report(self, entity, schema, all_properties, path):
        md_path = Report.make_md_path(path)
        self.group_type = os.path.basename(os.path.dirname(path))
        lines = list()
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
        lines.append(
            '## Table of {}{} Properties (Version {})'.format(title, self.__system_or_not_system_properties(schema),
                                                              version))
        lines.append(' ')
        self.__add_table_header(lines, Report.COLUMN_HS)
        prev = ''
        for item in all_properties:
            cum_name = item[self.COLUMNS[self.CUM_NAME]]
            parts = list()
            for p in Report.COLUMNS:
                parts.append(item[p])
            if self.__data_block_begins(prev, cum_name):
                self.__back_to_overview(lines)
                lines.append('\n## Table of {} Data Properties (Version {})\n'.format(title, version))
                self.__add_table_header(lines, Report.COLUMN_HS)
            lines.append(self.COL_SEP + self.COL_SEP.join(parts) + self.COL_SEP)
            prev = cum_name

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
        Report.save_md(lines, md_path)

    def __need_review_proposal(self) -> bool:
        return self.generate_review_proposal and self.generate_review_proposal in self.entity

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
        result = ""
        if schema.get(Constants.PROPERTIES, dict()).get(Constants.SYS_ID) is not None:
            result = ' System'
        return result

    def __reference_object_from_pattern(self, schema: dict, name: str):
        ref_obj = 'n/a'
        ref_obj_ver = 'n/a'
        ref_obj_gt = 'n/a'
        pattern = schema.get(Constants.PATTERN, None)
        child_type = schema.get(Constants.ITEMS, dict()).get(Constants.TYPE, None)
        d_ref = schema.get(Constants.D_REF, None)
        entity_type = None
        typ = schema.get(Constants.TYPE, None)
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

    def __report_type_meta(self, schema: dict) -> list:
        lines = list()
        catalog = self.workbook_reader.scanner.find_type_catalog_entry(self.kind)
        if len(catalog) > 0:
            lines.append('* Governance Authorities: {}'.format(', '.join(catalog.get('GovernanceAuthorities', []))))
            ref_val = catalog.get('IsReferenceValueType', False)
            if ref_val:
                lines.append(
                    '* Reference value type, governance model: {}'.format(catalog.get('GovernanceModel', 'Unknown')))
        if Constants.X_SUPPORTED_FORMATS in schema:
            formats = self.formatted_comma_separated_list(schema)
            lines.append('* Supported formats: {}'.format(formats))
        return lines

    @staticmethod
    def formatted_comma_separated_list(schema: dict) -> str:
        if Constants.X_SUPPORTED_FORMATS in schema:
            formats = list()
            for fmt in schema[Constants.X_SUPPORTED_FORMATS]:
                formats.append('`{}`'.format(fmt))
            return ', '.join(formats)
        return ''

    @staticmethod
    def __get_title_and_status(entity: str, schema: dict):
        title = schema.get(Constants.TITLE, entity)
        schema_status = schema.get(Constants.OSDU_REVIEW_STATUS, '')
        if len(schema_status) > 0:
            schema_status = '[Status: {}]'.format(schema_status)
        return title, schema_status

    @staticmethod
    def __data_block_begins(prev_cum_id: str, current_cum_id: str) -> bool:
        p = prev_cum_id.replace('_', '', 1).replace('~~', '')
        c = current_cum_id.replace('_', '', 1).replace('~~', '')
        return not p.startswith(Constants.SYS_DATA) and c.startswith(Constants.SYS_DATA)

    @staticmethod
    def __add_table_header(lines, headers):
        lines.append(Report.COL_SEP + Report.COL_SEP.join(headers) + Report.COL_SEP)
        sep = ['-----']
        for _ in range(1, len(headers)):
            sep.append(sep[0])
        lines.append(Report.COL_SEP + Report.COL_SEP.join(sep) + Report.COL_SEP)

    def __reference_values(self, lines: list):
        self.workbook_reader.read_by_entity_name(self.entity)
        if self.workbook_reader.is_ok():
            self.__back_to_overview(lines)
            lines.extend(self.workbook_reader.create_markdown())

    def __used_by_table(self, lines: list):
        entity_version = self.entity
        entity = entity_version.split('.')[0]
        usage = list()
        for key, dep in EntityDependencies().ENTITY_DEPENDENCIES.items():
            relations = dep.get('relations', [])
            if key != entity_version:
                for item in relations:
                    self.__used_by_records(key, entity_version, entity, item, usage)
        if len(usage) > 0:
            self.__usage_table_header(lines)
            lines.extend(usage)

    def __used_by_records(self, other_entity: str, entity_version: str, entity_name: str, dependency: dict,
                          lines: list):
        target = dependency.get('targetEntity', '')
        target_group = dependency.get('targetGroup', '')
        cardinality = dependency.get('cardinality', '')
        name = dependency.get('name', '')
        how = None
        if entity_version == target:
            how = 'Included by'
        elif entity_name == target or (target == Constants.ANY_OBJECT and target_group == self.group_type):
            if dependency.get(Constants.X_SIDE_CAR, False):
                how = 'Side-Car extension'
            else:
                how = 'Referred to by'
        md_file = self.ENTITY_TYPE_TO_MD.find_markdown_for_entity(other_entity)
        if how is not None and md_file is not None:
            rel_path = pathlib.Path(Utility.get_relative_path(md_file, os.path.dirname(self.md_path))).as_posix()
            if cardinality == '*':
                what = 'many (as array)'
            else:
                what = 'one'
            lines.append('| {} | [{}]({}) | {} | {} |'.format(how, other_entity, rel_path, name, what))

    def __usage_table_header(self, lines: list):
        self.__back_to_overview(lines)
        lines.append('\n# {} Usage\n'.format(self.entity))
        headers = ['Usage Kind', 'Target Entity', 'Target Property', 'Cardinality']
        Report.__add_table_header(lines, headers)

    def __should_be_suppressed(self, candidate: str) -> bool:
        suppress = False
        for item in self.suppressed_items:
            suppress = suppress or item in candidate
        return suppress

    def __process_schema(self, schema, cumulative_name, all_properties, parent_type, parent_schema=None, required=None):
        if isinstance(schema, dict):
            self.__record_indexer_hints(cumulative_name, parent_schema)
            self.__add_object_description(schema, cumulative_name, all_properties, parent_type, parent_schema, required)
            if 'properties' in schema:
                self.__process_schema_properties(all_properties, cumulative_name, parent_type, schema)
            elif Constants.TYPE in schema or 'const' in schema:
                self.__watch_deprecation(cumulative_name, schema)
                self.__process_schema_type(all_properties, cumulative_name, parent_schema, parent_type, required,
                                           schema)
                self.description_in_context = None  # reset
                self.is_deprecated = False  # reset
            elif 'allOf' in schema or 'oneOf' in schema or 'anyOf' in schema:
                self.__process_schema_of(all_properties, cumulative_name, parent_type, required, schema)
            elif '$ref' in schema:
                self.__watch_deprecation(cumulative_name, schema)
                ref_schema = self.__get_referenced_schema(schema['$ref'])
                if ref_schema is not None:
                    self.__process_referenced_schema_fragment(all_properties, cumulative_name, ref_schema,
                                                              parent_type, required, schema)

    def __record_indexer_hints(self, cumulative_name: str, parent_schema):
        if isinstance(parent_schema, dict) and parent_schema.get(Constants.TYPE, '') == Constants.ARRAY:
            items = parent_schema.get(Constants.ITEMS, dict())
            if items.get(Constants.TYPE, '') == Constants.OBJECT or items.get(Constants.D_REF) is not None:
                hint = parent_schema.get(Constants.OSDU_INDEXING_TAG)
                comments = list()
                if self.is_deprecated:
                    comments.append('Deprecated')
                if 'FeatureCollection' in self.entity:
                    comments.append('FeatureCollection-like structure indexed as GeoJSON')
                if 'Manifest' in self.entity:
                    comments.append('Not persisted, thus not indexed')
                IndexerHintsReport.add_indexer_hint(self.kind, cumulative_name, hint, ', '.join(comments))

    def __watch_deprecation(self, cumulative_name, schema):
        description = schema.get(Constants.DESCRIPTION, '')
        if 'DEPRECATED' in description or \
                (self.description_in_context is not None and 'DEPRECATED' in self.description_in_context):
            self.is_deprecated = cumulative_name
            self.is_deprecated_prefix = cumulative_name
        self.is_deprecated = cumulative_name.startswith(self.is_deprecated_prefix)

    def __add_object_description(self, schema: dict, cumulative_name: str, all_properties: list, parent_type,
                                 parent_schema, required):
        typ = schema.get(Constants.TYPE, 'None')
        parts = list()
        if self.description_in_context is not None and self.description_in_context != '':
            parts.append(self.description_in_context)
        description = schema.get(Constants.DESCRIPTION)
        if description is not None:
            parts.append(description)
        if len(parts) > 0:
            description = ' Fragment Description: '.join(parts)
            self.description_in_context = description
        title = schema.get(Constants.TITLE)
        worth_it = description is not None or title is not None
        if cumulative_name != ' ' and typ == Constants.OBJECT and worth_it:  # and description is not None:
            self.__add_property_info(all_properties, cumulative_name, parent_schema, parent_type, required, schema,
                                     is_italic=True)

    def __process_referenced_schema_fragment(self, all_properties: list, cumulative_name: str, ref_schema: dict,
                                             p_type, required, schema: dict):
        parent_type = '{} {}'.format(p_type, self.__get_referenced_entity(schema['$ref'])).strip()
        if self.__should_be_suppressed(parent_type):
            parent_type = '{} (nested structure, follow link for details)'.format(parent_type)
            self.__add_property_info(all_properties, cumulative_name, parent_type, parent_type, required, ref_schema,
                                     is_italic=True)
        else:
            self.__process_schema(ref_schema, cumulative_name, all_properties, parent_type, required=required)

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
                    self.__process_schema(item, cumulative_name, all_properties, pt, required=required)

    def __process_schema_type(self, all_properties, cumulative_name, parent_schema, parent_type, required, schema):
        typ = schema.get(Constants.TYPE, None)
        if typ in self.BASE_TYPES or 'const' in schema:
            self.__add_property_info(all_properties, cumulative_name, parent_schema, parent_type, required, schema)
        elif 'array' == typ:
            if 'items' not in schema:
                Logger.log_error_or_warning('Error {} No schema defined {}.'.format(self.CONTEXT, cumulative_name))
            else:
                items = schema[Constants.ITEMS]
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
        fmt = '{}'
        if is_italic:
            fmt = '_{}_'
        if self.is_deprecated:
            fmt = '~~' + fmt + '~~'
        if fmt != '{}':
            for key in info.keys():
                if info[key] != ' ':
                    info[key] = fmt.format(info[key])
        all_properties.append(info)

    def __process_schema_properties(self, all_properties, cumulative_name, parent_type, schema):
        required = schema.get('required', None)
        self.description_in_context = None  # reset, this is a new object
        for key, value in schema['properties'].items():
            p_name = self.__make_cumulative_name(cumulative_name, key)
            self.__process_schema(value, p_name, all_properties, parent_type, required=required)

    def __process_schema_proposal(self, schema, cumulative_name, parent_type, parent_schema=None,
                                  required=None, counter=0):
        if isinstance(schema, dict):
            if 'properties' in schema:
                self.__process_schema_proposal_properties(cumulative_name, schema)
            elif Constants.TYPE in schema or 'const' in schema:
                self.__process_schema_proposal_type(cumulative_name, parent_schema, parent_type,
                                                    required, schema, counter)
            elif 'allOf' in schema or 'oneOf' in schema or 'anyOf' in schema:
                self.__process_schema_proposal_of(cumulative_name, parent_type, required, schema)
            elif '$ref' in schema:
                ref_schema = self.__get_referenced_schema(schema['$ref'])
                if ref_schema is not None:
                    parent_type = self.__get_referenced_entity(schema['$ref'])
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
        if typ in self.BASE_TYPES or 'const' in schema:
            self.__add_proposal_row(counter, cumulative_name, parent_schema, parent_type, required, schema)
        elif 'array' == typ:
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
        counter = 0
        parts = cumulative_name.split('.')
        if len(parts) < 2:
            parent_type = self.CONTEXT
        else:
            parent_type = parts[-1].replace('[]', '')
        for key, value in schema['properties'].items():
            p_name = self.__make_cumulative_name(cumulative_name, key)
            counter += 1
            self.__process_schema_proposal(value, p_name, parent_type,
                                           required=required, counter=counter)

    def __compose_proposal_row(self, cumulative_name, parent_type, schema, parent_schema, required, counter) -> list:
        if not cumulative_name.startswith(Constants.SYS_DATA):
            return []
        name = cumulative_name.split('.')[-1].replace('[]', '')
        ref_obj, ref_obj_ver, ref_obj_gt = self.__reference_object_from_pattern(schema, name)
        p_type = schema.get(Constants.TYPE, Constants.OBJECT)  # Default for $ref is object
        parts = list()
        parts.append(str(counter))
        parts.append(name)  # name - leaf node name = name_components[-1]
        parts.append(schema.get(Constants.TITLE, self.__camel_case_split(name)))  # title
        parts.append(schema.get(Constants.DESCRIPTION, '-'))  # description
        parts.append(p_type)  # Type
        parts.append(schema.get(Constants.FORMAT, 'n/a'))  # Format
        parts.append(schema.get('const', 'n/a'))  # Constant
        parts.append(schema.get(Constants.EXAMPLE, 'n/a'))  # Example
        parts.append('The Open Group')  # Attribution Authority
        parts.append('The OSDU Data Platform')  # Publication
        parts.append('Evergreen')  # Revision
        parts.append(ref_obj)
        parts.append(ref_obj_ver)
        parts.append(ref_obj_gt)
        parts.append('n/a')  # Existing standard
        parts.append(self.__boolean_to_y_n(self.__is_required(required, name)))  # is required
        parts.append(self.__boolean_to_y_n(schema.get(Constants.OSDU_DERIVED_TAG, False)))  # is derived
        parts.append(self.__boolean_to_y_n(not schema.get(Constants.OSDU_INDEXING_TAG, False)))  # indexing
        parts.append('No Change')  # Proposal action
        parts.append('High')  # Priority
        parts.append('')  # Proposal
        parts.append('OSDU Data Definition')  # Operators
        return parts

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
        info = {Report.COLUMNS[Report.CUM_NAME]: cumulative_name,
                Report.COLUMNS[Report.PARENT_TYPE]: parent_type,
                Report.COLUMNS[Report.TITLE]: title}
        if is_required:
            info[Report.COLUMNS[Report.REQUIRED]] = 'required'
        else:
            info[Report.COLUMNS[Report.REQUIRED]] = 'optional'
        self.__set_indexing_info(info, cumulative_name)
        for i in range(2, len(Report.COLUMNS)):
            pp = Report.COLUMNS[i]
            if pp == Constants.OSDU_INDEXING_TAG:  # this was evaluated already by self.__set_indexing_info
                continue
            if pp in schema:
                self.__set_info(info, pp, schema)
            elif parent_schema and pp in parent_schema:
                self.__set_info_from_parent(info, parent_schema, pp)
            else:
                if pp == Constants.TYPE and 'const' in schema:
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
        elif i == self.EXAMPLE or i == self.SKIP_IDX:
            info[pp] = html.escape(info[pp]).replace('&quot;', '\\"')
        info[pp] = info[pp].replace('\n', ' ').replace('\t', ' ').replace('|', '&#124;')

    def __set_info_pattern_link(self, info, pp):
        pattern = info[pp]
        if pattern.startswith('^'):
            pattern = '<code>{}</code>'.format(html.escape(pattern))  # html.escape(pattern)
            if info[self.COLUMNS[self.CUM_NAME]] != Constants.SYS_ID:
                entity_types, md_paths = self.__find_relations_by_pattern(pattern)
                for i in range(0, len(entity_types)):
                    pattern += self.RELATIONSHIP.format('', entity_types[i], md_paths[i])
        elif 'No pattern' not in pattern:
            return '<code>{}</code>'.format(html.escape(pattern))  # html.escape(pattern)   #
        return pattern

    @staticmethod
    def __extract_entity_types_from_pattern(pattern: str) -> list:
        last_part = pattern.replace(Constants.SRN_NAMESPACE_PREFIX_P + ':', '').split(Constants.SLASH_SEPARATOR)[-1]
        if '|' in last_part:
            entities = last_part.split(':')[0].replace('(', '').replace(')', '').split('|')
        else:
            entities = [last_part.split(':')[0]]
        return entities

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
            if schema[pp]:
                info[pp] = 'Yes'
            else:
                info[pp] = 'No'
        elif not isinstance(schema[pp], str):
            info[pp] = json.dumps(schema[pp])
        elif pp == Constants.TYPE and 'enum' in schema:
            Report.__set_info_enum(info, schema)
        elif pp == Constants.DESCRIPTION and self.description_in_context is not None:
            info[pp] = self.description_in_context
        else:
            info[pp] = schema[pp]

    @staticmethod
    def __set_info_const(info: dict, schema: dict):
        const = schema.get('const', None)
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
        info[Constants.PATTERN] = '|'.join([str(element) for element in enumerations])
        info[Constants.EXAMPLE] = str(example)

    @staticmethod
    def __is_required(required, title):
        if isinstance(required, list):
            is_required = title in required
        else:
            is_required = False
        return is_required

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
        final = list()
        for p_t in parent_type:
            md_file = self.ENTITY_TYPE_TO_MD.find_markdown_for_entity(p_t)
            if md_file is not None:
                ref = pathlib.Path(os.path.relpath(md_file, dir_path)).as_posix()
                final.append('[{}]({})'.format(p_t, ref))
            else:
                final.append(p_t)
        if len(final) > 0:
            info[self.COLUMNS[self.PARENT_TYPE]] = ' '.join(final)

    def __make_links_for_cumulative(self, cumulative, other_entities, paths):
        result = cumulative
        if cumulative != Constants.SYS_ID:
            for i in range(0, len(paths)):
                result += self.RELATIONSHIP.format('', other_entities[i], paths[i])
        return result

    def __back_to_overview(self, lines):
        dir_path = os.path.dirname(self.md_path)
        overview_path = Report.get_overview_readme_path()
        ref = pathlib.Path(os.path.relpath(overview_path, dir_path)).as_posix()
        lines.append(' ')
        lines.append('[Back to Overview README]({}) --- [Back to TOC](#TOC)'.format(ref))
        lines.append(' ')

    @staticmethod
    def __links_to_json_schemas(kind: str, entity: str, path: str, md_path: str, lines: list):
        authoring = Report.__get_authoring_schema(path, md_path)
        generated = pathlib.Path(os.path.relpath(path, os.path.dirname(md_path))).as_posix()
        example_p = Report.__get_example_record_path(path, md_path)
        lines.append('* Link to &rarr; [Authoring Schema {}]({})'.format(entity, authoring))
        lines.append('* Link to &rarr; [Generated Schema {}]({})'.format(entity, generated))
        if example_p is not None:
            lines.append('* Link to &rarr; [Example Record {}]({}) **Note:** this is auto-generated and '
                         'not intended to be meaningful from a domain perspective.'.format(entity, example_p))
        wex = WorkedExamples.get_worked_examples(kind, md_path)
        lines.extend(wex)

    def __find_relations_by_cumulative(self, cumulative):
        dependencies = list()
        md_files = list()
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
        if len(md_files) == 0:
            return None, None
        return dependencies, md_files

    def __find_relations_by_pattern(self, pattern: str):
        ets = self.__extract_entity_types_from_pattern(pattern)
        md_paths = list()
        entity_types = list()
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
        result = words.title()
        return result

    @staticmethod
    def make_md_path(path):
        path = Utility.get_target_path(path, Constants.ER_FOLDER[0])
        path = path.replace(Constants.JSON_EXTENSION, '.md')
        return path

    @staticmethod
    def save_md(lines, path):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding='utf-8') as text_file:
            text_file.writelines('\n'.join(lines))

    @staticmethod
    def __get_e_r_png(path, md_path):
        path = Utility.get_target_path(path, Constants.ER_FOLDER[0], Constants.DIAGRAMS_FOLDER)
        path = path.replace(Constants.JSON_EXTENSION, '.png')
        if os.path.isfile(path):
            rel_path = pathlib.Path(os.path.relpath(path, os.path.dirname(md_path))).as_posix()
            return rel_path
        return None

    @staticmethod
    def __get_authoring_schema(path, md_path):
        path = Utility.get_target_path(path, Constants.AUTHORING_FOLDER[0])
        if os.path.isfile(path):
            rel_path = pathlib.Path(os.path.relpath(path, os.path.dirname(md_path))).as_posix()
            return rel_path
        else:
            Logger.log_error_or_warning('Error: no schema at {}.'.format(path))
        return None

    @staticmethod
    def __get_example_record_path(path, md_path):
        path = Utility.get_target_path(path, Constants.EXAMPLES_FOLDER[0])
        if os.path.isfile(path):
            rel_path = pathlib.Path(os.path.relpath(path, os.path.dirname(md_path))).as_posix()
            return rel_path
        return None

    @staticmethod
    def get_overview_readme_path():
        return os.path.join(Constants.SCHEMA_ROOT, *Constants.ER_FOLDER, 'README.md')

    @staticmethod
    def create_e_r_readme():
        fmt = '* [{}]({})'
        files = Utility.find_files(Constants.ER_FOLDER, Constants.SCHEMA_ROOT, '*.md')
        path = Report.get_overview_readme_path()
        dir_path = os.path.dirname(path)
        e_r = os.path.basename(dir_path)
        lines = ['### Table of Contents', ' ', '[[_TOC_]]', ' ', '# List of Documented Entities', ' ']
        group = ''
        for file in sorted(files):
            if Constants.PROPOSAL_TEMPLATE.split('.')[0] in file:
                continue
            if os.path.basename(os.path.dirname(file)) != e_r and \
                    os.path.basename(file) != os.path.basename(path):  # ignore the README.md and siblings
                ref = pathlib.Path(os.path.relpath(file, dir_path)).as_posix()
                entity = os.path.basename(os.path.splitext(file)[0])
                new_group = os.path.basename(os.path.dirname(file))
                if new_group != group:
                    lines.append('## "{}" Schemas'.format(new_group))
                    group = new_group
                lines.append(fmt.format(entity, ref))
        lines.append('## Supported File Formats')
        ref = pathlib.Path(os.path.relpath(SupportedFormatsReport.SUPPORTED_FORMATS_REPORT_PATH, dir_path)).as_posix()
        lines.append(fmt.format('Table of `work-product-component` types with supported bulk file formats',
                                ref))
        lines.append('## Indexer Hints Summary')
        ref = pathlib.Path(os.path.relpath(IndexerHintsReport.path(), dir_path)).as_posix()
        lines.append(fmt.format('Table of schemas with arrays of objects and hints for the indexer',
                                ref))
        lines.append('## Changes compared to Community Mirror Site')
        ref = pathlib.Path(os.path.relpath(ChangeReport.get_change_report_path(), dir_path)).as_posix()
        lines.append(fmt.format('Table of changes/additions of objects',
                                ref))

        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding='utf-8') as text_file:
            text_file.writelines('\n'.join(lines))


class ExtractPropertyList(object):
    """Given a reference entity type name/version like XyzType.1.0.0 extract the list of properties
    as defined by the schema. Main deliverable property_data_list."""

    def __init__(self, entity: str):
        self.property_set = set()
        self.path = None
        path = Utility.find_files(Constants.GENERATED_FOLDER, Constants.SCHEMA_ROOT, search_expression=entity + '*')
        if path is not None and len(path) > 0:
            self.path = path[0]
            self.schema = Utility.load_json(self.path)
            cumulative_name = ' '
            self.__process_schema(self.schema, cumulative_name, ' ')

    def __process_schema(self, schema: dict, cumulative_name: str, parent_type: str):
        if isinstance(schema, dict):
            if 'properties' in schema:
                self.__process_schema_properties(cumulative_name, parent_type, schema)
            elif Constants.TYPE in schema or 'const' in schema:
                self.__process_schema_type(cumulative_name, parent_type, schema)
            elif 'allOf' in schema or 'oneOf' in schema or 'anyOf' in schema:
                self.__process_schema_of(cumulative_name, parent_type, schema)
            elif '$ref' in schema:
                ref_schema = self.__get_referenced_schema(schema['$ref'])
                if len(ref_schema) > 0:
                    parent_type = self.__get_referenced_entity(schema['$ref'])
                    self.__process_schema(ref_schema, cumulative_name, parent_type)

    def __process_schema_of(self, cumulative_name: str, parent_type: str, schema: dict):
        for what_of in ['allOf', 'anyOf', 'oneOf']:
            if what_of in schema:
                for item in schema[what_of]:
                    self.__process_schema(item, cumulative_name, parent_type)

    def __process_schema_type(self, cumulative_name: str, parent_type: str, schema: dict):
        typ = schema.get(Constants.TYPE, None)
        if typ in Report.BASE_TYPES or 'const' in schema:
            self.property_set.add(cumulative_name)
        elif 'array' == typ:
            items = schema['items']
            self.__process_schema(items, cumulative_name + '[]', parent_type)
        elif 'oneOf' in schema or 'anyOf' in schema:
            self.__process_schema_of(cumulative_name, parent_type, schema)

    def __process_schema_properties(self, cumulative_name: str, parent_type: str, schema: dict):
        for key, value in schema['properties'].items():
            p_name = self.__make_cumulative_name(cumulative_name, key)
            self.__process_schema(value, p_name, parent_type)

    @staticmethod
    def __get_referenced_entity(ref: str) -> str:
        parts = ref.split('/')
        if ref.startswith(Constants.HASH_DEFINITIONS):
            return parts[-1]
        else:
            return parts[-1].replace(Constants.JSON_EXTENSION, '')

    def __get_referenced_schema(self, ref: str) -> dict:
        schema = None
        is_definition = ref.startswith(Constants.HASH_DEFINITIONS)
        schema_fragment = ref.split('/')[-1]
        if is_definition:
            schema = self.schema.get('definitions', dict()).get(schema_fragment)
        else:
            path = Utility.get_generated_path(schema_fragment)
            if path:
                schema = Utility.load_json(path)
        if schema is None:
            schema = dict()
        return schema

    @staticmethod
    def __make_cumulative_name(prefix: str, name: str) -> str:
        if prefix == ' ':
            return name
        return '.'.join([prefix, name])

    def property_list(self) -> list:
        return sorted(list(self.property_set))

    def property_data_list(self) -> list:
        data_only = [x for x in self.property_set if x.startswith(Constants.SYS_DATA)]
        return sorted(data_only)


class ReferenceValueProposalWorkbook(object):
    """Given a reference entity type name/version like XyzType.1.0.0 create an empty reference value
    proposal workbook in the reference-values repo path (via environment REFERENCE_VALUES_REPO)."""
    XLS = '.xlsx'
    REVIEW_HDR = ['Action', 'Comment', '(COMPANY: insert comment)', 'State']
    DEFAULT_HDR = ['Name', 'AliasName_1', 'AliasNameTypeID_1', 'DefinitionOrganisationID_1',
                   'EffectiveDateTime_1', 'TerminationDateTime_1', 'ID',
                   'InactiveIndicator', 'Description', 'Code', 'Authority', 'Publication', 'Revision']
    DEFAULT_PRP = ['Name', 'AliasName', 'AliasNameTypeID', 'DefinitionOrganisationID',
                   'EffectiveDateTime', 'TerminationDateTime', 'ID',
                   'InactiveIndicator', 'Description', 'Code', 'AttributionAuthority', 'AttributionPublication',
                   'AttributionRevision']

    def __init__(self, entity: str):
        self.wb = None
        pl = ExtractPropertyList(entity)
        data_prp = pl.property_data_list()
        if Constants.REFERENCE_VALUES_REPO is not None and pl.path is not None and len(data_prp) > 0:
            file_root = os.path.splitext(os.path.basename(pl.path))[0]
            entity_name = file_root.split('.')[0]
            self.xls_path = os.path.join(Constants.REFERENCE_VALUES_REPO, 'Authoring', file_root + self.XLS)
            if os.path.isfile(self.xls_path):
                print('Existing   {}'.format(self.xls_path))
                return
            else:
                print('Generating {}'.format(self.xls_path))
            self.wb = openpyxl.Workbook()
            active = self.wb.sheetnames[0]
            self.ws = self.wb.create_sheet(entity_name, 0)
            self.wb.remove(self.wb[active])
            header = self.__header_style()
            last_col = 0
            for i, hdr in enumerate(self.DEFAULT_HDR):
                self.ws.cell(1, i + 1, hdr).style = header
                last_col = i
            for d_prp in data_prp:
                prp = d_prp.split('.', 1)[-1]
                if prp not in self.DEFAULT_PRP and not prp.startswith('NameAlias[]'):
                    last_col += 1
                    self.ws.cell(1, last_col + 1, prp).style = header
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


class GenerateProposedReferenceValueWorkbooks(object):
    """Scan all Generated/reference-data schema definitions, which include AbstractReferenceType.1.0.0.json
    and check whether a proposal workbook in the reference-values repo path (via environment REFERENCE_VALUES_REPO)
    exists. If not, create an empty workbook with the schema's properties."""

    def __init__(self):
        if Constants.REFERENCE_VALUES_REPO is None:
            Logger.log_error_or_warning('Warning: Environment setting "REFERENCE_VALUES_REPO" to connect to the '
                                        'reference-data repository is missing.')
            return
        existing = set()
        defined = set()
        paths = copy.deepcopy(Constants.GENERATED_FOLDER)
        paths.append('reference-data')
        schema_files = Utility.find_files(paths, Constants.SCHEMA_ROOT)
        for file in schema_files:
            if self.__is_reference(file):
                entity = os.path.splitext(os.path.basename(file))[0]
                defined.add(entity)
        files = Utility.find_files(['Published'], Constants.REFERENCE_VALUES_REPO,
                                   search_expression='*' + ReferenceValueProposalWorkbook.XLS)
        for file in files:
            entity = os.path.splitext(os.path.basename(file))[0]
            existing.add(entity)
        files = Utility.find_files(['Authoring'], Constants.REFERENCE_VALUES_REPO,
                                   search_expression='*' + ReferenceValueProposalWorkbook.XLS)
        for file in files:
            entity = os.path.splitext(os.path.basename(file))[0]
            existing.add(entity)
        for entity in defined:
            if entity not in existing:
                book = ReferenceValueProposalWorkbook(entity)
                book.save_wb()

    @staticmethod
    def __is_reference(path: str) -> bool:
        ref_type = False
        schema = Utility.load_json(path)
        if schema is not None:
            ref_type = GenerateProposedReferenceValueWorkbooks.__process(schema)
        return ref_type

    @staticmethod
    def __process(schema: Union[list, dict, str]) -> bool:
        if isinstance(schema, dict):
            is_ref = GenerateProposedReferenceValueWorkbooks.__process_dict(schema)
            if is_ref:
                return is_ref
        elif isinstance(schema, list):
            for item in schema:
                is_ref = GenerateProposedReferenceValueWorkbooks.__process(item)
                if is_ref:
                    return is_ref
        elif GenerateProposedReferenceValueWorkbooks.__is_abstract_reference_type(schema):
            return True
        return False

    @staticmethod
    def __is_abstract_reference_type(value: Union[list, dict, str]) -> bool:
        return isinstance(value, str) and '/AbstractReferenceType.1.0.0.json' in value

    @staticmethod
    def __process_dict(schema: dict) -> bool:
        assert isinstance(schema, dict)
        for value in schema.values():
            if GenerateProposedReferenceValueWorkbooks.__is_abstract_reference_type(value):
                return True
            else:
                is_ref = GenerateProposedReferenceValueWorkbooks.__process(value)
                if is_ref:
                    return is_ref
        return False


class ReferenceValueRepoScanner(object):
    def __init__(self, priority_list: list):
        self.books = dict()
        self.type_catalog = dict()
        if Constants.REFERENCE_VALUES_REPO is not None:
            self.type_catalog = self.__load_type_catalog()
            folders = list()
            for item in priority_list:
                folders.append([item.strip()])
            for folder in reversed(folders):
                files = Utility.find_files(folder, Constants.REFERENCE_VALUES_REPO,
                                           search_expression='*' + ReferenceValueProposalWorkbook.XLS)
                for file in files:
                    entity = os.path.splitext(os.path.basename(file))[0]
                    self.books[entity] = file
        else:
            Logger.log_error_or_warning('Warning: Environment setting "REFERENCE_VALUES_REPO" to connect to the '
                                        'reference-data repository is missing ')

    @staticmethod
    def __load_type_catalog() -> dict:
        folders = copy.deepcopy(Constants.MANIFESTS_FOLDER)
        folders.append(Constants.TYPE)
        search = Constants.TYPE_MANIFESTS.format('Type*')
        result = Utility.find_files(Constants.MANIFESTS_FOLDER, Constants.REFERENCE_VALUES_REPO, search)
        catalog = dict()
        if len(result) > 0:
            path = list(reversed(result))[0]
            catalog = dict()
            raw_catalog = Utility.load_json(path)
            for item in raw_catalog.get(Constants.MANIFEST_REF_DATA):
                data = item.get(Constants.SYS_DATA, dict())
                name = data.get('Name', '')
                if Constants.skip_this(name):
                    continue
                key = data.get('SchemaKind', None)
                if key:
                    g_a = data.get('GovernanceAuthorities', [])
                    for i, aut in enumerate(g_a):
                        g_a[i] = aut.replace(Constants.MANIFEST_SRN_NAMESPACE,
                                             Constants.DEFAULT_SRN_NAMESPACE)
                    catalog[key] = data
        return catalog

    def find_reference_value_workbook(self, entity: str) -> str:
        if entity in self.books:
            return self.books[entity]
        return ''

    def find_type_catalog_entry(self, kind: str) -> dict:
        if kind == 'ns:wks:None:0.0.0':
            return dict()
        catalog_item = self.type_catalog.get(kind)
        if catalog_item is not None:
            return catalog_item
        search = ':'.join(kind.split(':')[:3])
        for k, item in self.type_catalog.items():
            if k.startswith(search):
                return item
        return dict()


if __name__ == '__main__':
    ErAnalyzer()
