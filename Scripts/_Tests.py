import os
from Scripts.Constants import Constants
from Scripts.Utility import Utility
from Scripts.TypeCatalog import TypeCatalog
from Scripts.ManifestGenerator import ReferenceCatalogs
from Scripts.ReferenceValueProposalWorkbook import ReferenceValueProposalWorkbook
from Scripts.SchemaUpgradeConfiguration import (CreateReferenceValueUpgradeResources, ReferenceValueUsage,
                                                SchemaUpgradeConfiguration)
from Scripts.IndexerHintsReport import IndexerHintsReport
from Scripts.ExtractPropertyList import ExtractPropertyList, RelationshipCompositionChaser


class SchemaUtilityUnitTest(object):
    def __init__(self):
        self.__methods_in_constants()
        self.__methods_in_type_catalog()
        self.__methods_in_manifest_generator_reference_catalogs()
        self.__methods_in_utility()
        self.__extract_property_list()
        self.__ref_value_proposal_wb()
        self.__indexer_hints()
        self.__test_ref_value_upgrade()
        print('Tests passed')

    @staticmethod
    def __path(path: str) -> str:
        if os.name == 'nt':
            return path.replace('/', os.path.sep)
        return path

    @staticmethod
    def __methods_in_constants():
        one_kind = 'osdu:wks:master-data--Wellbore:1.5.1'
        assert (Constants.kind_to_entity_dependency_key(
            'osdu:wks:AbstractAnyCrs:1.2.3') == 'abstract--AbstractAnyCrs.1.2.3')
        assert (Constants.kind_to_entity_dependency_key(
            'osdu:wks:master-data--Master:2.3.4') == 'master-data--Master.2.3.4')
        assert (Constants.kind_to_entity_dependency_key(
            'osdu:wks:master-data--Master.Sub:2.3.4') == 'master-data--Master.Sub.2.3.4')
        assert (Constants.kind_to_entity_dependency_key(
            'osdu:wks:master-data--Master:2.3.4.x') == '')
        assert (Constants.path_to_entity_dependency_key(
            'E-R/abstract/AbstractAccessControlList.1.0.0.md') == 'abstract--AbstractAccessControlList.1.0.0')
        assert (Constants.path_to_entity_dependency_key(
            'E-R/master-data/Wellbore.1.5.3.md') == 'master-data--Wellbore.1.5.3')
        assert (Constants.path_to_entity_dependency_key(
            'E-R/Wellbore.1.5.2.md') == '')
        assert (Constants.path_to_kind(
            'E-R/abstract/AbstractAccessControlList.1.0.0.md') == 'osdu:wks:AbstractAccessControlList:1.0.0')
        assert (Constants.path_to_kind(
            'E-R/master-data/Wellbore.1.5.1.md') == one_kind)
        assert (Constants.path_to_kind(
            'E-R/Wellbore.1.5.1.md') == '')
        assert Constants.entity_name_from_entity_version('Wellbore.1.5.1') == 'Wellbore'
        assert Constants.entity_name_from_entity_version('master-data--Wellbore.1.5.1') == 'Wellbore'
        assert Constants.entity_version_from_kind(one_kind) == 'Wellbore.1.5.1'
        _, _, gt_et, _, minor, _ = Constants.kind_to_parts(one_kind)
        assert gt_et == 'master-data--Wellbore'
        assert minor == '5'
        assert (Constants.get_proposal_path(
            'E-R/master-data/Wellbore.1.1.0.md').endswith(
            SchemaUtilityUnitTest.__path('Proposals/master-data/Wellbore.1.1.0.xlsx')))
        assert (Constants.get_proposal_path('E-R/master-data/Wellbore.0.0.0.md') is None)

    @staticmethod
    def __methods_in_type_catalog():
        assert TypeCatalog.manifest_key('OPEN/SomeReferenceValue.1.0.4.json') == 'SomeReferenceValue.1'
        assert TypeCatalog.manifest_key('OPEN/SomeReferenceValue.2.json') == 'SomeReferenceValue.2'
        assert TypeCatalog.manifest_key('OPEN/SomeReferenceValue.1.0.4.xlsx') == 'SomeReferenceValue.1'
        assert TypeCatalog.manifest_key('OPEN/SomeReferenceValue.2.xlsx') == 'SomeReferenceValue.2'
        assert TypeCatalog.manifest_key('OPEN/SomeReferenceValue.1.0.4') == 'SomeReferenceValue.1'
        assert TypeCatalog.manifest_key('OPEN/SomeReferenceValue.2') == 'SomeReferenceValue.2'
        assert TypeCatalog.manifest_key('OPEN/SomeNonStandard.json') == 'SomeNonStandard.json'
        assert TypeCatalog.extract_name('SomeReferenceValue.1.Cost') == 'SomeReferenceValue'
        tc = TypeCatalog()
        ts = tc.reference_types
        assert len(ts) > 0
        tn = tc.reference_type_names
        assert len(tn) > 0
        assert len(ts) >= len(tn)  # different major versions increase the ts
        assert tc.governance_model('osdu:wks:reference-data--ActivityLevel:1.0.0') == 'FIXED'
        assert tc.governance_model('osdu:wks:reference-data--DoesNotExist:1.0.0') == 'Missing'
        assert TypeCatalog.kind_for_manifest('CoordinateReferenceSystem.1.json').startswith(
            'osdu:wks:reference-data--CoordinateReferenceSystem:1')
        assert TypeCatalog.kind_for_manifest('reference-data/CoordinateReferenceSystem.1.json').startswith(
            'osdu:wks:reference-data--CoordinateReferenceSystem:1')
        assert TypeCatalog.kind_for_manifest('LOCAL/CoordinateReferenceSystem.1.json').startswith(
            'osdu:wks:reference-data--CoordinateReferenceSystem:1')
        assert TypeCatalog.kind_for_manifest('DoesNotExist.1.json') == ''
        assert TypeCatalog.entity_major('OPEN/UnitQuantity.1.0.0.Cost.json') == 'UnitQuantity.1'
        assert TypeCatalog.entity_major('OPEN/UnitQuantity.1.Cost.json') == 'UnitQuantity.1'
        assert tc.reference_entity_description('osdu:wks:reference-data--CoordinateReferenceSystem:1.0.0')
        assert TypeCatalog.manifest_major_for_kind('osdu:wks:reference-data--ActivityCode:1.0.0') == 'ActivityCode.1'

    @staticmethod
    def __methods_in_manifest_generator_reference_catalogs():
        catalog = ReferenceCatalogs()
        value = catalog.look_up('FlowTestMeasurementTypeID', 'AnnulusPressure')
        assert '{{NAMESPACE}}:reference-data--FlowTestMeasurementType:AnnulusPressure:' == value

    @staticmethod
    def __ref_value_proposal_wb():
        properties = ReferenceValueProposalWorkbook.get_record_codes('reference-data--ChronoStratigraphy.1.1.0')
        assert len(properties) > 0

    @staticmethod
    def __methods_in_utility():
        path = str(os.path.join(Constants.SCHEMA_ROOT, Constants.REFERENCE_VALUES, Constants.REFERENCE_VALUES_RESOURCES,
                                'OSDU', 'SchemaAndValueUpgrade',
                                'ReferenceValueUpgradeLookUp.1.json'))
        label = Utility.json_pack_lookup_label(path=path, entity_key='ProspectType',
                                               key=CreateReferenceValueUpgradeResources.LOOK_UP)
        assert label
        obj = Utility.json_unpack_lookup_label(label)
        assert obj
        path = os.path.join(Constants.SCHEMA_ROOT, 'SchemaUpgradeResources/ReferenceDataUsageBroken.json')
        label = Utility.json_pack_lookup_label(path=path, entity_key='ProspectType',
                                               key=CreateReferenceValueUpgradeResources.LOOK_UP)
        assert label == ''

    @staticmethod
    def __test_ref_value_upgrade():
        usage = ReferenceValueUsage(SchemaUpgradeConfiguration.REF_USAGE_FILE)
        assert usage
        resources = CreateReferenceValueUpgradeResources()
        assert resources

    @staticmethod
    def __indexer_hints():
        kind = 'osdu:wks:master-data--Basin:1.2.0'
        cumulative = 'data.TechnicalAssurances[].AcceptableUsage[].QualityDataRuleSetID'
        mode = IndexerHintsReport.get_indexing_mode(kind, cumulative)
        assert mode == 'flattened'
        modes = IndexerHintsReport.get_indexing_modes(kind, cumulative)
        assert modes == ['nested', 'flattened']

    @staticmethod
    def __extract_property_list():
        nvs = ['AbstractReferenceValueUpgrade.1.0.0', 'Well.1.1.0', 'DataCollection.1.0.0', 'GeoLabelSet.1.0.0', 'RockSampleAnalysis.1.3.0']
        gts = [Constants.ABSTRACT, Constants.MASTER_DATA_GROUP_TYPE, Constants.DATA_COLLECTION, Constants.WPC_GROUP_TYPE, Constants.WPC_GROUP_TYPE]
        for i, nv in enumerate(nvs):
            path = str(os.path.join(Constants.SCHEMA_ROOT, *Constants.AUTHORING_FOLDER, gts[i],
                                    nv+Constants.JSON_EXTENSION))
            rc = RelationshipCompositionChaser(path)
            rc_l = rc.property_list()
            rc_r = rc.direct_relationships
            assert rc_l
            rc2 = RelationshipCompositionChaser(Utility.load_json(path))
            rc2_r = rc2.direct_relationships
            assert rc_r == rc2_r
            pl = ExtractPropertyList(path)
            pl_l = pl.property_list()
            assert pl_l
            # for j, v in enumerate(rc_l):
            #     assert v == pl_l[j]
        path = str(os.path.join(Constants.SCHEMA_ROOT, *Constants.AUTHORING_FOLDER, Constants.ABSTRACT,
                                'AbstractBinGrid.1.1.0.json'))
        pl = ExtractPropertyList(path)
        assert pl.property_list()
        pl = ExtractPropertyList.from_entity_name('CoordinateReferenceSystem.1.1.0')
        assert pl.property_data_list()
        pl = ExtractPropertyList('')
        assert not pl.property_data_list()


if __name__ == '__main__':
    SchemaUtilityUnitTest()
