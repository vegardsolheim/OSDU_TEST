from Scripts.Constants import Constants
from Scripts.TypeCatalog import TypeCatalog
from ManifestGenerator import ReferenceCatalogs


class SchemaUtilityUnitTest(object):
    def __init__(self):
        self.__methods_in_constants()
        self.__methods_in_type_catalog()
        self.__methods_in_manifest_generator_reference_catalogs()

    @staticmethod
    def __methods_in_constants():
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
            'E-R/master-data/Wellbore.1.5.1.md') == 'osdu:wks:master-data--Wellbore:1.5.1')
        assert (Constants.path_to_kind(
            'E-R/Wellbore.1.5.1.md') == '')
        assert (Constants.get_proposal_path(
            'E-R/master-data/Wellbore.1.1.0.md').endswith('Proposals/master-data/Wellbore.1.1.0.xlsx'))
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

    @staticmethod
    def __methods_in_manifest_generator_reference_catalogs():
        catalog = ReferenceCatalogs()
        value = catalog.look_up('FlowTestMeasurementTypeID', 'AnnulusPressure')
        assert '{{NAMESPACE}}:reference-data--FlowTestMeasurementType:AnnulusPressure:' == value


if __name__ == '__main__':
    SchemaUtilityUnitTest()
