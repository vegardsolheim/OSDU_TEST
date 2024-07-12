import os
import re
import argparse
from Scripts.Constants import Constants
from Scripts.Utility import Utility
from Scripts.Logger import Logger
from Scripts.Report import Report
from Scripts.ItemsRequiringUpdates import ItemsRequiringUpdates
from Scripts.EntityDependencies import EntityDependencies
from Scripts.IndexerHintsReport import IndexerHintsReport
from Scripts.SupportedFormatsReport import SupportedFormatsReport
from Scripts.ReferenceValueManifestReader import ReferenceValueManifestReader
from Scripts.GenerateProposedReferenceValueWorkbooks import GenerateProposedReferenceValueWorkbooks
from Scripts.VirtualPropertiesReport import VirtualPropertiesReport
from Scripts.Progress import Progress
from Scripts.ProposalInventory import ProposalInventory
from Scripts.MigrationGuideInventory import MigrationGuideInventory
from Scripts.WorkedExamples import WorkedExamples
from Scripts.SchemaInfo import SchemaInfo
from Scripts.ErDiagram import SimpleErDiagram, ErDefinition
from Scripts.RelationshipCompositionChaser import AbstractSchemaFragments
from Scripts.EntityInfo import EntityInfo
from Scripts.LocalRepo import LocalRepo
from Scripts.ChangeReport import ChangeReport, MigrationGuide
from Scripts.ReferenceValueExamples import ReferenceValueExamples
from Scripts.CommunityRepo import CommunityRepo


class ErAnalyzerArguments(argparse.Namespace):
    SUPPRESS_V = 'AbstractCommonResources,AbstractFeatureCollection,AbstractAnyCrsFeatureCollection,AbstractMetaItem'

    def __init__(self):
        super().__init__()
        self.e = None
        self.priority = 'Published,Authoring'
        self.g = False
        self.skip = None
        self.ref_val_workbooks = False
        self.review_template = None
        self.suppress = self.SUPPRESS_V
        self.drop_diagrams = False
        self.only_milestone = False


class ErAnalyzer(object):
    def __init__(self, in_app=None):
        if in_app is None:
            parser = argparse.ArgumentParser(
                description="Analyze the entity relationships, create E-R diagrams (PlantUML) and markdown "
                            "documentation for each entity. PlantUML png images are created when the "
                            ".puml file changed on the local disk")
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
            parser.add_argument('-suppress', type=str,
                                help=f'suppress property expansion for this comma-separated type list. '
                                     f'Default: {ErAnalyzerArguments.SUPPRESS_V}',
                                default=ErAnalyzerArguments.SUPPRESS_V)
            parser.add_argument('-drop_diagrams', type=str, help='Drop the generation if diagrams.',
                                default=None)
            parser.add_argument('-only_milestone', type=str, help='Only update markdown for new entities in milestone.',
                                default=None)

            arguments = parser.parse_args()
        elif isinstance(in_app, ErAnalyzerArguments):
            arguments = in_app
        else:
            arguments = ErAnalyzerArguments()
        ProposalInventory.reset()
        EntityDependencies.reset()  # force Re-load
        Report.COMMUNITY_LINK = LocalRepo().branch_name == 'master'  # Proposal links from community to member GitLab
        self.entity_dependencies = EntityDependencies().ENTITY_DEPENDENCIES
        self.suppressed_items = arguments.suppress.split(',')
        self.skip_filter = None
        self.main_entity = None
        self.group_type = None
        self.abstract_type = False
        self.arguments = arguments
        self.pub_proposed_priority = arguments.priority.split(',')
        if arguments.skip:
            match = arguments.skip.replace('*', '.+')
            self.skip_filter = re.compile(match)
        else:
            self.skip_filter = re.compile('.+Type')  # drop all entities with Type in the name
        self.do_all = arguments.e is None
        entities = self.__all_entities() if self.do_all else arguments.e.split(',')
        multiplier = 1 if arguments.drop_diagrams else 2
        Progress.DOCUMENTATIONS_RANGE = multiplier * len(entities)
        # round 1, make e-r puml
        if not arguments.drop_diagrams:
            Logger.stage_info_push('E-R Diagrams')
            self.__create_e_r_diagrams(entities)
            Logger.stage_info_pop()
        Logger.stage_info_push('Markdown')
        self.__create_reports(entities)
        Logger.stage_info_pop()
        if arguments.ref_val_workbooks:
            GenerateProposedReferenceValueWorkbooks()
        supported_formats = SupportedFormatsReport()
        supported_formats.create_report()
        Logger.report(report_spelling=False, what='E-R Dependency Analysis and Reporting')
        MigrationGuide.milestone_readme()
        if Report.COMMUNITY_LINK:
            ReferenceValueExamples.reference_value_inventory()

    def __create_e_r_diagrams(self, entities: list):
        ErDefinition.reset()
        AbstractSchemaFragments.reset()
        asf = AbstractSchemaFragments()
        SimpleErDiagram.set_is_abstract_reference_data_relationship(
            AbstractSchemaFragments.is_abstract_reference_value_property  # dependency injection
        )
        for key, value in asf.fragment_relations.items():
            kind = Constants.kind_from_entity_version(key)
            sed = SimpleErDiagram.schema_fragments(kind, value)
            sed.save_puml()

        for entity in entities:
            print(f'Working on E-R for {entity}')
            self.abstract_type = entity.startswith('Abstract')
            if kind := self.entity_dependencies.get(entity, {}).get(Constants.SYS_KIND):
                SimpleErDiagram.related_entities(kind).save_puml()
                SimpleErDiagram.referencing_entities(kind).save_puml()
            else:
                gt = entity.split(Constants.SEPARATOR_UNESCAPED)[0]
                et = f'schema-{entity.split(Constants.SEPARATOR_UNESCAPED)[-1]}' \
                    if gt == Constants.REFERENCE_DATA_GROUP_TYPE \
                    else entity.split(Constants.SEPARATOR_UNESCAPED)[-1]
                path = os.path.join(Constants.SCHEMA_ROOT, *Constants.PROPOSALS_FOLDER,
                                    gt, f'{et}{Constants.EXCEL_EXTENSION}')
                ItemsRequiringUpdates.add_required_update(ItemsRequiringUpdates.SCHEMAS, str(path))
                Logger.log_error_or_warning(f'Error: could not find {entity} '
                                            f'in the E-R/DependenciesAndRelationships.json. '
                                            f'Did the schema generation fail?')
            Progress.increment_documentations()

    def __create_reports(self, entities: list):
        CommunityRepo.reset()  # reset, re-create cache
        WorkedExamples.reset()  # reset, re-create inventory
        do_reporting = True
        count = 0
        while do_reporting:
            IndexerHintsReport.reset()
            VirtualPropertiesReport.reset()
            MigrationGuideInventory.reset()
            SchemaInfo.reset()
            Report.reset()
            workbook_reader = ReferenceValueManifestReader(self.pub_proposed_priority)
            for entity in entities:
                if self.__do_reporting(entity):
                    print(f'Working on markdown for {entity}')
                    dependencies = self.entity_dependencies.get(entity, None)
                    Report(entity, dependencies, workbook_reader, self.suppressed_items)
                Progress.increment_documentations()
            if not self.arguments.only_milestone:
                IndexerHintsReport.save(Report.ENTITY_TYPE_TO_MD)
                VirtualPropertiesReport.save(Report.ENTITY_TYPE_TO_MD)
            do_reporting = Report.ENTITY_TYPE_TO_MD.re_run_flag and count < 2
            if do_reporting:
                Logger.report(report_spelling=False, what='E-R Report Generation')
                Progress.DOCUMENTATIONS_RANGE += len(entities)
                count += 1  # emergency break
        Report.create_e_r_readme()
        Report.check_missing_domain_assignments()
        ChangeReport.update_change_report_links()  # now that we have the md files, make the missing links

    def __do_reporting(self, entity_version: str) -> bool:
        if Constants.skip_this(entity_version):
            return False
        if self.arguments.only_milestone:
            if kind := self.entity_dependencies.get(entity_version, {}).get(Constants.SYS_KIND, ''):
                return not SchemaInfo.is_in_remote(kind)
        return True

    @staticmethod
    def __all_entities():
        paths = Utility.find_files(Constants.GENERATED_FOLDER, Constants.SCHEMA_ROOT)  # all .json
        entities = []
        for path in paths:
            if not Constants.skip_this(os.path.splitext(os.path.basename(path))[0]):
                ei = EntityInfo.from_path(path)
                entities.append(ei.entity_version())
        return sorted(entities)
