import os
import re
import sys
import argparse
import subprocess
from typing import Tuple

from Scripts.Constants import Constants
from Scripts.Utility import Utility
from Scripts.Logger import Logger, FatalOsduComposerException
from Scripts.Report import Report
from Scripts.EntityDependencies import EntityDependencies
from Scripts.IndexerHintsReport import IndexerHintsReport
from Scripts.SupportedFormatsReport import SupportedFormatsReport
from Scripts.ReferenceValueManifestReader import ReferenceValueManifestReader
from Scripts.GenerateProposedReferenceValueWorkbooks import GenerateProposedReferenceValueWorkbooks
from Scripts.VirtualPropertiesReport import VirtualPropertiesReport
from Scripts.Progress import Progress
from Scripts.EntityTypeToMarkdown import EntityTypeToMarkdown
from Scripts.ProposalInventory import ProposalInventory
from Scripts.MigrationGuideInventory import MigrationGuideInventory
from Scripts.WorkedExamples import WorkedExamples


class ErAnalyzerArguments(object):
    SUPPRESS_V = 'AbstractCommonResources,AbstractFeatureCollection,AbstractAnyCrsFeatureCollection,AbstractMetaItem'

    def __init__(self):
        self.e = None
        self.priority = 'Published,Authoring'
        self.g = False
        self.skip = None
        self.ref_val_workbooks = False
        self.review_template = None
        self.suppress = self.SUPPRESS_V


class ErAnalyzer(object):
    def __init__(self, in_app=None):
        if in_app is None:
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
            parser.add_argument('-g', action='store_true', help='generate png images from PlantUML files',
                                default=False)
            parser.add_argument('-ref_val_workbooks', action='store_true',
                                help='Create not yet existing reference value workbooks for reference value types',
                                default=False)
            parser.add_argument('-skip', type=str, help='include reference type relationships in E-R diagram',
                                default=None)
            parser.add_argument('-review_template', type=str,
                                help='create a property list for review proposal workbooks. '
                                     'The value is an entity name.',
                                default=None)
            parser.add_argument('-suppress', type=str,
                                help='suppress property expansion for this comma-separated type list. Default: ' +
                                     ErAnalyzerArguments.SUPPRESS_V,
                                default=ErAnalyzerArguments.SUPPRESS_V)
            arguments = parser.parse_args()
        elif isinstance(in_app, ErAnalyzerArguments):
            arguments = in_app
        else:
            arguments = ErAnalyzerArguments()
        ProposalInventory.reset()
        EntityDependencies.reset()  # force Re-load
        e_dep = EntityDependencies()
        self.entity_dependencies = e_dep.ENTITY_DEPENDENCIES
        self.dependency_file = e_dep.ENTITY_DEPENDENCIES_PATH
        self.generate_review_proposal = arguments.review_template
        self.suppressed_items = arguments.suppress.split(',')
        self.skip_filter = None
        self.main_entity = None
        self.group_type = None
        self.abstract_type = False
        self.pub_proposed_priority = arguments.priority.split(',')
        if arguments.skip:
            match = arguments.skip.replace('*', '.+')
            self.skip_filter = re.compile(match)
        else:
            self.skip_filter = re.compile('.+Type')  # drop all entities with Type in the name
        self.do_all = arguments.e is None
        entities = self.__all_entities() if self.do_all else arguments.e.split(',')
        Progress.DOCUMENTATION_RANGE = 2 * len(entities)
        # round 1, make e-r puml
        for entity in entities:
            print('Working on E-R for {}'.format(entity))
            self.abstract_type = entity.startswith('Abstract')
            self.__create_single_e_r(entity)
            Progress.increment_documentations()

        if arguments.g:
            self.__generate_plant_uml_png()

        self.__create_reports(entities)
        if arguments.ref_val_workbooks:
            GenerateProposedReferenceValueWorkbooks()
        supported_formats = SupportedFormatsReport()
        supported_formats.create_report()
        Logger.report(report_spelling=False)

    def __create_reports(self, entities):
        WorkedExamples.reset()  # reset, re-create inventory
        do_reporting = True
        count = 0
        while do_reporting:
            IndexerHintsReport.reset()
            VirtualPropertiesReport.reset()
            MigrationGuideInventory.reset()
            Report.ENTITY_TYPE_TO_MD = EntityTypeToMarkdown()
            workbook_reader = ReferenceValueManifestReader(self.pub_proposed_priority)
            for entity in entities:
                if not Constants.skip_this(entity):
                    print('Working on markdown for {}'.format(entity))
                    dependencies = self.entity_dependencies.get(entity, None)
                    Report(entity, dependencies, workbook_reader, self.generate_review_proposal, self.suppressed_items)
                Progress.increment_documentations()
            IndexerHintsReport.save(Report.ENTITY_TYPE_TO_MD)
            VirtualPropertiesReport.save(Report.ENTITY_TYPE_TO_MD)
            do_reporting = Report.ENTITY_TYPE_TO_MD.re_run_flag and count < 2
            if do_reporting:
                Logger.report(report_spelling=False)
                Progress.DOCUMENTATION_RANGE += len(entities)
                count += 1  # emergency break
        Report.create_e_r_readme()

    @staticmethod
    def __generate_plant_uml_png():
        j_path = os.path.join('_jar', 'plantuml.jar')
        command = 'java -jar "{}" -DPLANTUML_LIMIT_SIZE=8192 "{}/{}/*/*.puml"'.format(j_path, Constants.ER_FOLDER[0],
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
        if self.group_type == 'reference-data' and 'Abstract' in entity:
            #  if 'Type' in self.main_entity and 'Abstract' in entity:
            return True
        return (entity.startswith('AbstractWPCGroupType')) or (not self.skip_filter.match(entity))

    @staticmethod
    def __all_entities():
        paths = Utility.find_files(Constants.GENERATED_FOLDER, Constants.SCHEMA_ROOT)  # all .json
        entities = []
        for path in paths:
            entity = os.path.basename(path).replace(Constants.JSON_EXTENSION, '')
            if not Constants.skip_this(entity):
                entities.append(entity)
        return sorted(entities)

    def __create_single_e_r(self, entity):
        if Constants.skip_this(entity) or entity.startswith((Constants.PROPOSAL_TEMPLATE.split('.')[0])):
            return
        if entity not in self.entity_dependencies:
            raise FatalOsduComposerException(
                'Entity {} not found in {}'.format(entity, Utility.get_relative_path(self.dependency_file)))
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
            line = '    BackgroundColor<<{}>> LightSkyBlue'.format(abstraction)
            if line not in lines:
                lines.append(line)
        return lines

    def __generalization(self, entity_version: str, entity_name: str) -> list:
        lines = []
        class_def, class_name = self.__class_definition(entity_name, main_class=True)
        item = self.entity_dependencies.get(entity_version)
        if item is not None:
            prefix = 'Abstraction of '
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
                rel_type = relationship[Constants.TYPE]
                if target_entity is None:
                    continue  # give up
                if (
                        self.skip_filter is not None
                        and not self.__do_expand(target_entity)
                        and not self.abstract_type
                ):
                    continue  # give up
                name = relationship['name']
                if relationship.get(Constants.X_SIDE_CAR, False):
                    name = '[Side-Car relationship via]\\n{}'.format(name)
                cardinality = relationship['cardinality']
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
                raise FatalOsduComposerException('Error: entity {} not found as target definition.'.format(entity))
        else:
            entity_def = self.entity_dependencies[entity]
            entity_version = entity
        return entity_version, entity_def

    @staticmethod
    def __save_puml(lines, path):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding=Constants.UTF8) as text_file:
            text_file.writelines('\n'.join(lines))

    @staticmethod
    def __relation(entity, relation, name, cardinality=None, rel_type=None):
        arrow = '-->'
        if rel_type is not None and rel_type == 'composition':
            arrow = '*--'
        if '.' in relation:
            relation = relation.split('.')[0]
        crd = '"{}"'.format(cardinality) if cardinality is not None else ''
        entity = ErAnalyzer.__swap_dots_remove_version_no(entity)  # swap . with : to prevent hiccups in puml
        # relationship name can stay as is
        return '   "{}" {} {} "{}" : "{}"'.format(entity, arrow, crd, relation, name)

    @staticmethod
    def __class_definition(name: str, group_type=None, main_class=False) -> Tuple[str, str]:
        if group_type is None:
            group_type = ErAnalyzer.__get_group_type(name)
        entity = ErAnalyzer.__swap_dots_remove_version_no(name)  # swap . with : to prevent hiccups in puml
        prefix = '' if main_class else '   '
        if name.startswith('Abstract') or group_type == 'abstract':
            prefix += 'abstract '
        stereotype = group_type
        if entity == Constants.ANY_OBJECT:
            entity = '{}/{}'.format(group_type, entity)
        return '{}class "{}" <<{}>>'.format(prefix, entity, stereotype), entity

    @staticmethod
    def __swap_dots_remove_version_no(name: str) -> str:
        parts = name.split('.')
        return ':'.join(parts[:len(parts) - 3]) if len(parts) >= 4 else ':'.join(parts)

    @staticmethod
    def __get_group_type(entity):
        if entity == Constants.ANY_OBJECT:
            return 'any-group-type'
        path = Utility.get_authoring_path(entity, False)
        if path is None:
            return 'error'
        group_type = os.path.dirname(path)
        group_type = os.path.basename(group_type)
        return group_type
