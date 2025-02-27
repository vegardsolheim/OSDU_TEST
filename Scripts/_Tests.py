import unittest
import os
from Scripts.Constants import Constants
from Scripts.Utility import Utility
from Scripts.Logger import Logger
from Scripts.TypeCatalog import TypeCatalog
from Scripts.ManifestGenerator import ReferenceCatalogs
from Scripts.ReferenceValueProposalWorkbook import ReferenceValueProposalWorkbook
from Scripts.SchemaUpgradeConfiguration import (CreateReferenceValueUpgradeResources, ReferenceValueUsage,
                                                SchemaUpgradeConfiguration)
from Scripts.IndexerHintsReport import IndexerHintsReport
from Scripts.RelationshipCompositionChaser import (RelationshipCompositionChaser, AbstractSchemaFragments,
                                                   AllEntitiesProperties)
from Scripts.ReferenceValueExamples import ReferenceValueExamples
from Scripts.ErDiagram import SimpleErDiagram, PumlHelper
from Scripts.PPDMLists import PPDMLists
from Scripts.GenerateProposedReferenceValueWorkbooks import GenerateProposedReferenceValueWorkbooks
from Scripts.ExampleValidator import ExampleValidator
from Scripts.UserGuide import ValidateHyperLinks
from Scripts.SchemaToIndexSchema import SchemaToIndexSchema
from Scripts.CommunityRepo import MilestoneSyncRepo
from Scripts.PreferredSchemaVersion import PreferredSchemaVersion
from Scripts.ReferenceValueManifestReader import ReferenceValueManifestReader
from Scripts.DdmsFootprint import DdmsFootprintInventory


class SchemaUtilityUnitTest(unittest.TestCase):

    @staticmethod
    def __path(path: str) -> str:
        if os.name == 'nt':
            return path.replace('/', os.path.sep)
        return path

    def test_methods_in_constants(self):
        title = Constants.camel_case_split_title('TryThisOne')
        self.assertEqual(title, 'Try This One')
        one_kind = 'osdu:wks:master-data--Wellbore:1.5.1'
        self.assertEqual(Constants.kind_to_entity_dependency_key(
            'osdu:wks:AbstractAnyCrs:1.2.3'), 'abstract--AbstractAnyCrs.1.2.3')
        self.assertEqual(Constants.kind_to_entity_dependency_key(
            'osdu:wks:master-data--Master:2.3.4'), 'master-data--Master.2.3.4')
        self.assertEqual(Constants.kind_to_entity_dependency_key(
            'osdu:wks:master-data--Master.Sub:2.3.4'), 'master-data--Master.Sub.2.3.4')
        self.assertEqual(Constants.kind_to_entity_dependency_key(
            'osdu:wks:master-data--Master:2.3.4.x'), '')
        self.assertEqual(Constants.path_to_entity_dependency_key(
            'E-R/abstract/AbstractAccessControlList.1.0.0.md'), 'abstract--AbstractAccessControlList.1.0.0')
        self.assertEqual(Constants.path_to_entity_dependency_key(
            'E-R/master-data/Wellbore.1.5.3.md'), 'master-data--Wellbore.1.5.3')
        self.assertEqual(Constants.path_to_entity_dependency_key(
            'E-R/Wellbore.1.5.2.md'), '')
        self.assertEqual(Constants.path_to_kind(
            'E-R/abstract/AbstractAccessControlList.1.0.0.md'), 'osdu:wks:AbstractAccessControlList:1.0.0')
        self.assertEqual(Constants.path_to_kind(
            'E-R/master-data/Wellbore.1.5.1.md'), one_kind)
        self.assertEqual(Constants.path_to_kind(
            'E-R/Wellbore.1.5.1.md'), '')
        self.assertEqual(Constants.entity_name_from_entity_version('Wellbore.1.5.1'), 'Wellbore')
        self.assertEqual(Constants.entity_name_from_entity_version('master-data--Wellbore.1.5.1'), 'Wellbore')
        self.assertEqual(Constants.entity_version_from_kind(one_kind), 'Wellbore.1.5.1')
        _, _, gt_et, _, minor, _ = Constants.kind_to_parts(one_kind)
        self.assertEqual(gt_et, 'master-data--Wellbore')
        self.assertEqual(minor, '5')
        self.assertTrue(Constants.get_proposal_path(
            'E-R/master-data/Wellbore.1.1.0.md').endswith(
            SchemaUtilityUnitTest.__path('Proposals/master-data/Wellbore.1.1.0.xlsx')))
        self.assertIsNone(Constants.get_proposal_path('E-R/master-data/Wellbore.0.0.0.md'))

    def test_methods_in_type_catalog(self):
        self.assertEqual(TypeCatalog.manifest_key('OPEN/SomeReferenceValue.1.0.4.json'), 'SomeReferenceValue.1')
        self.assertEqual(TypeCatalog.manifest_key('OPEN/SomeReferenceValue.2.json'), 'SomeReferenceValue.2')
        self.assertEqual(TypeCatalog.manifest_key('OPEN/SomeReferenceValue.1.0.4.xlsx'), 'SomeReferenceValue.1')
        self.assertEqual(TypeCatalog.manifest_key('OPEN/SomeReferenceValue.2.xlsx'), 'SomeReferenceValue.2')
        self.assertEqual(TypeCatalog.manifest_key('OPEN/SomeReferenceValue.1.0.4'), 'SomeReferenceValue.1')
        self.assertEqual(TypeCatalog.manifest_key('OPEN/SomeReferenceValue.2'), 'SomeReferenceValue.2')
        self.assertEqual(TypeCatalog.manifest_key('OPEN/SomeNonStandard.json'), 'SomeNonStandard.json')
        self.assertEqual(TypeCatalog.extract_name('SomeReferenceValue.1.Cost'), 'SomeReferenceValue')
        tc = TypeCatalog()
        ts = tc.reference_types
        self.assertGreater(len(ts), 0)
        tn = tc.reference_type_names
        self.assertGreater(len(tn), 0)
        self.assertGreaterEqual(len(ts), len(tn))  # different major versions increase the ts
        self.assertEqual(tc.governance_model('osdu:wks:reference-data--ActivityLevel:1.0.0'), 'FIXED')
        self.assertEqual(tc.governance_model('osdu:wks:reference-data--DoesNotExist:1.0.0'), 'Missing')
        self.assertTrue(TypeCatalog.kind_for_manifest('CoordinateReferenceSystem.1.json').startswith(
            'osdu:wks:reference-data--CoordinateReferenceSystem:1'))
        self.assertTrue(TypeCatalog.kind_for_manifest('reference-data/CoordinateReferenceSystem.1.json').startswith(
            'osdu:wks:reference-data--CoordinateReferenceSystem:1'))
        self.assertTrue(TypeCatalog.kind_for_manifest('LOCAL/CoordinateReferenceSystem.1.json').startswith(
            'osdu:wks:reference-data--CoordinateReferenceSystem:1'))
        self.assertEqual(TypeCatalog.kind_for_manifest('DoesNotExist.1.json'), '')
        self.assertEqual(TypeCatalog.entity_major('OPEN/UnitQuantity.1.0.0.Cost.json'), 'UnitQuantity.1')
        self.assertEqual(TypeCatalog.entity_major('OPEN/UnitQuantity.1.Cost.json'), 'UnitQuantity.1')
        self.assertNotEqual(
            tc.reference_entity_description('osdu:wks:reference-data--CoordinateReferenceSystem:1.0.0'), '')
        self.assertEqual(TypeCatalog.manifest_major_for_kind('osdu:wks:reference-data--ActivityCode:1.0.0'),
                         'ActivityCode.1')

    def test_methods_in_manifest_generator_reference_catalogs(self):
        catalog = ReferenceCatalogs()
        value = catalog.look_up('FlowTestMeasurementTypeID', 'AnnulusPressure')
        self.assertEqual('{{NAMESPACE}}:reference-data--FlowTestMeasurementType:AnnulusPressure:', value)

    def test_ref_value_proposal_wb(self):
        codes = ReferenceValueProposalWorkbook.get_record_codes('reference-data--ChronoStratigraphy.1.1.0')
        self.assertGreater(len(codes), 0)
        et = 'ChronoStratigraphy.1'
        rcc = RelationshipCompositionChaser.from_entity_name(et)
        self.assertIsNotNone(rcc.schema_properties)
        rvp = ReferenceValueProposalWorkbook(et)
        path = rvp.save_wb()
        self.assertNotEqual(path, '')
        os.remove(path)

    def test_reference_value_inventory(self):
        updated = ReferenceValueExamples.reference_value_inventory(write=False)
        if updated:
            ReferenceValueExamples.reference_value_inventory(write=True)
            print(f'Warning: the workbook was updated {ReferenceValueExamples.MESSAGE}')
            updated = ReferenceValueExamples.reference_value_inventory()
        self.assertFalse(updated)

    def test_all_entities_properties(self):
        aep = AllEntitiesProperties(write_file=False)
        if aep.updated:
            AllEntitiesProperties(write_file=True)
            print(f'Warning: the workbook was updated {aep.save_message}')
            aep = AllEntitiesProperties()  # second time there should not be any updates
        self.assertFalse(aep.updated)

    def test_methods_in_utility(self):
        path = CreateReferenceValueUpgradeResources.REFERENCE_VALUE_UPGRADE_LOOKUP_JSON
        label = Utility.json_pack_lookup_label(path=path, entity_key='ProspectType',
                                               key=CreateReferenceValueUpgradeResources.LOOK_UP)
        self.assertIsNotNone(label)
        obj = Utility.json_unpack_lookup_label(label)
        assert obj
        path = os.path.join(Constants.SCHEMA_ROOT, 'SchemaUpgradeResources/ReferenceDataUsageBroken.json')
        label = Utility.json_pack_lookup_label(path=path, entity_key='ProspectType',
                                               key=CreateReferenceValueUpgradeResources.LOOK_UP)
        self.assertEqual(label, '')

    def test_utility_url_retrieve_file(self):
        url = 'https://refval.ppdm.org/dist/reflists/sheets/Contract_Type_NM_20231019.xlsx'
        target_path = str(os.path.join(Constants.SCHEMA_ROOT, 'ContractType.1.xlsx'))
        self.assertFalse(os.path.isfile(target_path))
        Utility.url_retrieve_file(url, target_path)
        self.assertTrue(os.path.isfile(target_path))
        os.remove(target_path)
        self.assertFalse(os.path.isfile(target_path))
        url = 'https://community.opengroup.org/osdu/platform/domain-data-mgmt-services/rock-and-fluid-sample/rafs-ddms-services/-/raw/main/docs/rafs_ddms_footprint_v0.28.json'
        target_path = os.path.basename(url)
        Utility.url_retrieve_file(url, target_path)
        self.assertTrue(os.path.isfile(target_path))
        os.remove(target_path)
        self.assertFalse(os.path.isfile(target_path))

    def test_find_files_in_utility(self):
        files = Utility.find_files(Constants.AUTHORING_FOLDER, Constants.SCHEMA_ROOT)
        self.assertIsNotNone(files)
        self.assertGreater(len(files), 0)
        files = Utility.find_files(['FolderDoesNotExists'], Constants.SCHEMA_ROOT)
        self.assertIsNotNone(files)
        self.assertEqual(len(files), 0)

    def test_ref_value_upgrade(self):
        usage = ReferenceValueUsage(SchemaUpgradeConfiguration.REF_USAGE_FILE)
        self.assertIsNotNone(usage)
        resources = CreateReferenceValueUpgradeResources()
        self.assertIsNotNone(resources)

    def test_indexer_hints(self):
        kind = 'osdu:wks:master-data--Basin:1.2.0'
        cumulative = 'data.TechnicalAssurances[].AcceptableUsage[].QualityDataRuleSetID'
        mode = IndexerHintsReport.get_indexing_mode(kind, cumulative)
        self.assertEqual(mode, 'flattened')
        modes = IndexerHintsReport.get_indexing_modes(kind, cumulative)
        self.assertEqual(modes, ['nested', 'flattened'])

    def test_extract_property_list(self):
        nvs = ['GenericReferenceData.1.0.0', 'Manifest.1.0.0', 'AbstractReferenceValueUpgrade.1.0.0', 'Well.1.1.0',
               'DataCollection.1.0.0', 'GeoLabelSet.1.0.0', 'RockSampleAnalysis.1.3.0']
        gts = [Constants.MANIFEST, Constants.MANIFEST, Constants.ABSTRACT, Constants.MASTER_DATA_GROUP_TYPE,
               Constants.DATA_COLLECTION, Constants.WPC_GROUP_TYPE, Constants.WPC_GROUP_TYPE]
        for i, nv in enumerate(nvs):
            path = str(os.path.join(Constants.SCHEMA_ROOT, *Constants.AUTHORING_FOLDER, gts[i],
                                    nv + Constants.JSON_EXTENSION))
            rc = RelationshipCompositionChaser(path)
            rc_l = rc.schema_properties.property_list
            rc_r = rc.direct_relationships
            self.assertIsNotNone(rc_l)
            rc2 = RelationshipCompositionChaser(Utility.load_json(path))
            rc2_r = rc2.direct_relationships
            self.assertListEqual(rc_r, rc2_r)

    def test_extract_shared_abstract_relationships(self):
        asf = AbstractSchemaFragments()
        self.assertTrue(asf.fragment_relations)
        ts = []
        for t in asf.fragment_relations.keys():
            if t.split('.')[0] not in ts:
                ts.append(t.split('.')[0])
        self.assertEqual(len(ts), len(Constants.doc_abstractions()) + 1)

    def test_methods_in_er_diagram(self):
        PumlHelper.create_legend()
        PumlHelper.set_is_abstract_reference_data_relationship(
            AbstractSchemaFragments.is_abstract_reference_value_property
        )
        kind = 'osdu:wks:work-product-component--CementJob:1.1.0'
        sed = SimpleErDiagram.related_entities(kind)
        self.assertTrue(sed.is_ok())
        self.assertIsNone(sed.save_puml())
        #  kind = 'osdu:wks:AbstractTechnicalAssurance:1.2.0'
        p = 'CementJob.1.1.0'
        sed = SimpleErDiagram.related_entities(kind)
        self.assertTrue(sed.is_ok())
        self.assertIsNone(sed.save_puml())
        js_path = str(os.path.join(Constants.SCHEMA_ROOT, *Constants.GENERATED_FOLDER, Constants.WPC_GROUP_TYPE,
                                  p + Constants.JSON_EXTENSION))
        md_path = str(os.path.join(Constants.SCHEMA_ROOT, *Constants.ER_FOLDER, Constants.WPC_GROUP_TYPE,
                                  p + '.md'))
        sections = sed.get_image_references(sed.title, js_path, md_path)
        # self.assertTrue(sections)
        lines = []
        for section in sections:
            lines.extend(section)
        print('\n'.join(lines))
        fragments = AbstractSchemaFragments()
        asf = fragments
        for key, value in asf.fragment_relations.items():
            kind = Constants.kind_from_entity_version(key)
            sed = SimpleErDiagram.schema_fragments(kind, value)
            self.assertTrue(sed.is_ok())
            self.assertIsNone(sed.save_puml())
        kind = f'{Constants.MANIFEST_KIND}:1.0.0'
        sed = SimpleErDiagram.referencing_entities(kind)
        self.assertTrue(sed.is_ok())
        self.assertIsNone(sed.save_puml())
        sed = SimpleErDiagram.related_entities(kind)
        self.assertTrue(sed.is_ok())
        self.assertIsNone(sed.save_puml())
        sed = SimpleErDiagram.related_entities('fail')
        self.assertFalse(sed.is_ok())

    def test_generate_reference_value_workbooks(self):
        gpr = GenerateProposedReferenceValueWorkbooks()
        self.assertIsNotNone(gpr)

    def test_ppdm_list(self):
        pls = PPDMLists(False)
        self.assertIsNotNone(pls)

    def test_example_validator(self):
        path = str(os.path.join(Constants.SCHEMA_ROOT, 'Examples', 'WorkedExamples', 'SeismicWellTie', 'records'))
        action = ExampleValidator.validate_activity_templates(path)
        self.assertEqual(action, 1)
        count = ExampleValidator.validate_all_activity_templates()
        self.assertGreater(count, 0)

    def test_validate_links(self):
        validator = ValidateHyperLinks()
        self.assertIsNotNone(validator)
        validator.validate_internal_links()
        validator.validate_external_urls()
        self.assertIsNotNone(Logger.ERRORS)

    def test_schema_to_index_schema(self):
        et = 'ReferenceDataIndexTemplate'
        self.assertIn(et, SchemaToIndexSchema.index_schema_template_kind(), msg=f'No {et} schema found')
        SchemaToIndexSchema.generate_resource()
        self.assertTrue(os.path.isfile(SchemaToIndexSchema.JSON_PATH))

    def test_preferred_schema_version(self):
        psv = PreferredSchemaVersion(write=False)
        print(f'Update of PreferredSchemaVersion required? {psv.update_required}')
        self.assertIsNotNone(psv)

    def test_reference_value_manifest_reader(self):
        reader = ReferenceValueManifestReader(['Published', 'Authoring'])
        self.assertIsNotNone(reader)
        rp = os.path.join(Constants.SCHEMA_ROOT,*Constants.ER_FOLDER, Constants.REFERENCE_DATA_GROUP_TYPE,
                          'ReferenceValueUpgradeLookUp.2.0.0.md')
        reader.read_manifest(str(rp), f'{Constants.REFERENCE_DATA_GROUP_TYPE}'
                                 f'{Constants.SEPARATOR_UNESCAPED}ReferenceValueUpgradeLookUp.2.0.0')
        lines = reader.create_markdown()
        self.assertIsNotNone(lines)
        self.assertGreater(len(lines), 10, 'too few lines')
        for line in lines:
            print(line)

    def test_ddms_footprint_inventory(self):
        inventory = DdmsFootprintInventory()
        self.assertIsNotNone(inventory)
        wks_s = ['osdu:wks:work-product-component--Activity:1.2.0', 'osdu:wks:work-product-component--GenericProperty:1.0.0', 'osdu:wks:work-product-component--SamplesAnalysis:1.0.0', 'osdu:wks:reference-data--ElementalMeasurementMethod:1.0.0']
        for wks in wks_s:
            lines = DdmsFootprintInventory.wks_covered_by_ddms_report(wks)
            self.assertIsNotNone(lines)
            self.assertGreater(len(lines), 0)
            Utility.save_md(lines, os.path.join(Constants.SCHEMA_ROOT, *Constants.DDMS_FOOTPRINT_CACHE_FOLDER, wks+'.md'))
            ddms_name = DdmsFootprintInventory.wks_covered_by_ddms_info(wks)
            self.assertGreater(len(ddms_name), 0)
