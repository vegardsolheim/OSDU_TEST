### Table of Contents
 
[[_TOC_]]
 
# Indexer Hints per Kind
 


## abstract
|Kind|Cumulative Name|Indexer Hint|
|----|----|----|
|&rarr; [osdu:wks:AbstractAnyCrsFeatureCollection:1.0.0](../../IndexerHintsReport.md)|features[]|object (default)|
|&rarr; [osdu:wks:AbstractBinGrid:1.0.0](../../IndexerHintsReport.md)|ABCDBinGridLocalCoordinates[]|object (default)|
|&rarr; [osdu:wks:AbstractBusinessRule:1.0.0](../../IndexerHintsReport.md)|DataRuleSets[]|object (default)|
|&rarr; [osdu:wks:AbstractBusinessRule:1.0.0](../../IndexerHintsReport.md)|DataRules[]|object (default)|
|&rarr; [osdu:wks:AbstractFacility:1.0.0](../../IndexerHintsReport.md)|FacilityOperators[]|nested|
|&rarr; [osdu:wks:AbstractFacility:1.0.0](../../IndexerHintsReport.md)|FacilityNameAliases[]|flattened|
|&rarr; [osdu:wks:AbstractFacility:1.0.0](../../IndexerHintsReport.md)|FacilityStates[]|flattened|
|&rarr; [osdu:wks:AbstractFacility:1.0.0](../../IndexerHintsReport.md)|FacilityEvents[]|flattened|
|&rarr; [osdu:wks:AbstractFacility:1.0.0](../../IndexerHintsReport.md)|FacilitySpecifications[]|flattened|
|&rarr; [osdu:wks:AbstractFeatureCollection:1.0.0](../../IndexerHintsReport.md)|features[]|object (default)|
|&rarr; [osdu:wks:AbstractFileCollection:1.0.0](../../IndexerHintsReport.md)|DatasetProperties.FileSourceInfos[]|object (default)|
|&rarr; [osdu:wks:AbstractMaster:1.0.0](../../IndexerHintsReport.md)|NameAliases[]|flattened|
|&rarr; [osdu:wks:AbstractMaster:1.0.0](../../IndexerHintsReport.md)|GeoContexts[]|flattened|
|&rarr; [osdu:wks:AbstractPersistableReference:1.0.0](../../IndexerHintsReport.md)|compoundCT.cts[]|object (default)|
|&rarr; [osdu:wks:AbstractPersistableReference:1.0.0](../../IndexerHintsReport.md)|horzEarlyBoundCRS.compoundCT.cts[]|object (default)|
|&rarr; [osdu:wks:AbstractPersistableReference:1.0.0](../../IndexerHintsReport.md)|vertEarlyBoundCRS.compoundCT.cts[]|object (default)|
|&rarr; [osdu:wks:AbstractProject:1.0.0](../../IndexerHintsReport.md)|ProjectNames[]|flattened|
|&rarr; [osdu:wks:AbstractProject:1.0.0](../../IndexerHintsReport.md)|FundsAuthorizations[]|nested|
|&rarr; [osdu:wks:AbstractProject:1.0.0](../../IndexerHintsReport.md)|Contractors[]|flattened|
|&rarr; [osdu:wks:AbstractProject:1.0.0](../../IndexerHintsReport.md)|Personnel[]|flattened|
|&rarr; [osdu:wks:AbstractProject:1.0.0](../../IndexerHintsReport.md)|ProjectSpecifications[]|flattened|
|&rarr; [osdu:wks:AbstractProject:1.0.0](../../IndexerHintsReport.md)|ProjectStates[]|flattened|
|&rarr; [osdu:wks:AbstractReferenceType:1.0.0](../../IndexerHintsReport.md)|NameAlias[]|flattened|
|&rarr; [osdu:wks:AbstractVectorHeaderMapping:1.0.0](../../IndexerHintsReport.md)|VectorHeaderMapping[]|object (default)|
|&rarr; [osdu:wks:AbstractWPCGroupType:1.0.0](../../IndexerHintsReport.md)|Artefacts[]|flattened|
|&rarr; [osdu:wks:AbstractWorkProductComponent:1.0.0](../../IndexerHintsReport.md)|GeoContexts[]|flattened|
|&rarr; [osdu:wks:AbstractWorkProductComponent:1.0.0](../../IndexerHintsReport.md)|LineageAssertions[]|flattened|


## Manifest
|Kind|Cumulative Name|Indexer Hint|
|----|----|----|
|&rarr; [osdu:wks:Manifest:1.0.0](../../IndexerHintsReport.md)|ReferenceData[]|object (default)|
|&rarr; [osdu:wks:Manifest:1.0.0](../../IndexerHintsReport.md)|MasterData[]|object (default)|
|&rarr; [osdu:wks:Manifest:1.0.0](../../IndexerHintsReport.md)|Data.WorkProduct.data.LineageAssertions[]|object (default)|
|&rarr; [osdu:wks:Manifest:1.0.0](../../IndexerHintsReport.md)|Data.WorkProductComponents[]|object (default)|
|&rarr; [osdu:wks:Manifest:1.0.0](../../IndexerHintsReport.md)|Data.WorkProductComponents[].data.Artefacts[]|flattened|
|&rarr; [osdu:wks:Manifest:1.0.0](../../IndexerHintsReport.md)|Data.Datasets[]|object (default)|


## dataset
|Kind|Cumulative Name|Indexer Hint|
|----|----|----|
|&rarr; [osdu:wks:dataset--File.CompressedVectorHeaders:1.0.0](../../IndexerHintsReport.md)|data.VectorHeaderMapping[]|object (default)|
|&rarr; [osdu:wks:dataset--FileCollection.Bluware.OpenVDS:1.0.0](../../IndexerHintsReport.md)|data.DatasetProperties.FileSourceInfos[]|object (default)|
|&rarr; [osdu:wks:dataset--FileCollection.Generic:1.0.0](../../IndexerHintsReport.md)|data.DatasetProperties.FileSourceInfos[]|object (default)|
|&rarr; [osdu:wks:dataset--FileCollection.SEGY:1.0.0](../../IndexerHintsReport.md)|data.DatasetProperties.FileSourceInfos[]|object (default)|
|&rarr; [osdu:wks:dataset--FileCollection.SEGY:1.0.0](../../IndexerHintsReport.md)|data.VectorHeaderMapping[]|object (default)|
|&rarr; [osdu:wks:dataset--FileCollection.Slb.OpenZGY:1.0.0](../../IndexerHintsReport.md)|data.DatasetProperties.FileSourceInfos[]|object (default)|


## master-data
|Kind|Cumulative Name|Indexer Hint|
|----|----|----|
|&rarr; [osdu:wks:master-data--Agreement:1.0.0](../../IndexerHintsReport.md)|data.NameAliases[]|flattened|
|&rarr; [osdu:wks:master-data--Agreement:1.0.0](../../IndexerHintsReport.md)|data.GeoContexts[]|flattened|
|&rarr; [osdu:wks:master-data--Agreement:1.0.0](../../IndexerHintsReport.md)|data.Terms[]|object (default)|
|&rarr; [osdu:wks:master-data--Agreement:1.0.0](../../IndexerHintsReport.md)|data.RestrictedResources[]|object (default)|
|&rarr; [osdu:wks:master-data--Basin:1.0.0](../../IndexerHintsReport.md)|data.NameAliases[]|flattened|
|&rarr; [osdu:wks:master-data--Basin:1.0.0](../../IndexerHintsReport.md)|data.GeoContexts[]|flattened|
|&rarr; [osdu:wks:master-data--Basin:1.0.0](../../IndexerHintsReport.md)|data.BasinNameAliases[]|object (default)|
|&rarr; [osdu:wks:master-data--Field:1.0.0](../../IndexerHintsReport.md)|data.NameAliases[]|flattened|
|&rarr; [osdu:wks:master-data--Field:1.0.0](../../IndexerHintsReport.md)|data.GeoContexts[]|flattened|
|&rarr; [osdu:wks:master-data--Field:1.0.0](../../IndexerHintsReport.md)|data.FieldNameAliases[]|object (default)|
|&rarr; [osdu:wks:master-data--GeoPoliticalEntity:1.0.0](../../IndexerHintsReport.md)|data.NameAliases[]|flattened|
|&rarr; [osdu:wks:master-data--GeoPoliticalEntity:1.0.0](../../IndexerHintsReport.md)|data.GeoContexts[]|flattened|
|&rarr; [osdu:wks:master-data--GeoPoliticalEntity:1.0.0](../../IndexerHintsReport.md)|data.GeoPoliticalEntityNameAliases[]|object (default)|
|&rarr; [osdu:wks:master-data--Organisation:1.0.0](../../IndexerHintsReport.md)|data.NameAliases[]|flattened|
|&rarr; [osdu:wks:master-data--Organisation:1.0.0](../../IndexerHintsReport.md)|data.GeoContexts[]|flattened|
|&rarr; [osdu:wks:master-data--Organisation:1.0.0](../../IndexerHintsReport.md)|data.OrganisationNameAliases[]|object (default)|
|&rarr; [osdu:wks:master-data--Play:1.0.0](../../IndexerHintsReport.md)|data.NameAliases[]|flattened|
|&rarr; [osdu:wks:master-data--Play:1.0.0](../../IndexerHintsReport.md)|data.GeoContexts[]|flattened|
|&rarr; [osdu:wks:master-data--Play:1.0.0](../../IndexerHintsReport.md)|data.PlayNameAliases[]|object (default)|
|&rarr; [osdu:wks:master-data--Prospect:1.0.0](../../IndexerHintsReport.md)|data.NameAliases[]|flattened|
|&rarr; [osdu:wks:master-data--Prospect:1.0.0](../../IndexerHintsReport.md)|data.GeoContexts[]|flattened|
|&rarr; [osdu:wks:master-data--Prospect:1.0.0](../../IndexerHintsReport.md)|data.ProspectNameAliases[]|object (default)|
|&rarr; [osdu:wks:master-data--Seismic2DInterpretationSet:1.0.0](../../IndexerHintsReport.md)|data.NameAliases[]|flattened|
|&rarr; [osdu:wks:master-data--Seismic2DInterpretationSet:1.0.0](../../IndexerHintsReport.md)|data.GeoContexts[]|flattened|
|&rarr; [osdu:wks:master-data--Seismic2DInterpretationSet:1.0.0](../../IndexerHintsReport.md)|data.ProjectNames[]|flattened|
|&rarr; [osdu:wks:master-data--Seismic2DInterpretationSet:1.0.0](../../IndexerHintsReport.md)|data.FundsAuthorizations[]|nested|
|&rarr; [osdu:wks:master-data--Seismic2DInterpretationSet:1.0.0](../../IndexerHintsReport.md)|data.Contractors[]|flattened|
|&rarr; [osdu:wks:master-data--Seismic2DInterpretationSet:1.0.0](../../IndexerHintsReport.md)|data.Personnel[]|flattened|
|&rarr; [osdu:wks:master-data--Seismic2DInterpretationSet:1.0.0](../../IndexerHintsReport.md)|data.ProjectSpecifications[]|flattened|
|&rarr; [osdu:wks:master-data--Seismic2DInterpretationSet:1.0.0](../../IndexerHintsReport.md)|data.ProjectStates[]|flattened|
|&rarr; [osdu:wks:master-data--Seismic2DInterpretationSet:1.0.0](../../IndexerHintsReport.md)|data.SeismicLineGeometries[]|flattened|
|&rarr; [osdu:wks:master-data--Seismic3DInterpretationSet:1.0.0](../../IndexerHintsReport.md)|data.NameAliases[]|flattened|
|&rarr; [osdu:wks:master-data--Seismic3DInterpretationSet:1.0.0](../../IndexerHintsReport.md)|data.GeoContexts[]|flattened|
|&rarr; [osdu:wks:master-data--Seismic3DInterpretationSet:1.0.0](../../IndexerHintsReport.md)|data.ProjectNames[]|flattened|
|&rarr; [osdu:wks:master-data--Seismic3DInterpretationSet:1.0.0](../../IndexerHintsReport.md)|data.FundsAuthorizations[]|nested|
|&rarr; [osdu:wks:master-data--Seismic3DInterpretationSet:1.0.0](../../IndexerHintsReport.md)|data.Contractors[]|flattened|
|&rarr; [osdu:wks:master-data--Seismic3DInterpretationSet:1.0.0](../../IndexerHintsReport.md)|data.Personnel[]|flattened|
|&rarr; [osdu:wks:master-data--Seismic3DInterpretationSet:1.0.0](../../IndexerHintsReport.md)|data.ProjectSpecifications[]|flattened|
|&rarr; [osdu:wks:master-data--Seismic3DInterpretationSet:1.0.0](../../IndexerHintsReport.md)|data.ProjectStates[]|flattened|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.0.0](../../IndexerHintsReport.md)|data.NameAliases[]|flattened|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.0.0](../../IndexerHintsReport.md)|data.GeoContexts[]|flattened|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.0.0](../../IndexerHintsReport.md)|data.ProjectNames[]|flattened|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.0.0](../../IndexerHintsReport.md)|data.FundsAuthorizations[]|nested|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.0.0](../../IndexerHintsReport.md)|data.Contractors[]|flattened|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.0.0](../../IndexerHintsReport.md)|data.Personnel[]|flattened|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.0.0](../../IndexerHintsReport.md)|data.ProjectSpecifications[]|flattened|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.0.0](../../IndexerHintsReport.md)|data.ProjectStates[]|flattened|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.0.0](../../IndexerHintsReport.md)|data.NameAliases[]|flattened|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.0.0](../../IndexerHintsReport.md)|data.GeoContexts[]|flattened|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.0.0](../../IndexerHintsReport.md)|data.ProjectNames[]|flattened|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.0.0](../../IndexerHintsReport.md)|data.FundsAuthorizations[]|nested|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.0.0](../../IndexerHintsReport.md)|data.Contractors[]|flattened|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.0.0](../../IndexerHintsReport.md)|data.Personnel[]|flattened|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.0.0](../../IndexerHintsReport.md)|data.ProjectSpecifications[]|flattened|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.0.0](../../IndexerHintsReport.md)|data.ProjectStates[]|flattened|
|&rarr; [osdu:wks:master-data--Well:1.0.0](../../IndexerHintsReport.md)|data.NameAliases[]|flattened|
|&rarr; [osdu:wks:master-data--Well:1.0.0](../../IndexerHintsReport.md)|data.GeoContexts[]|flattened|
|&rarr; [osdu:wks:master-data--Well:1.0.0](../../IndexerHintsReport.md)|data.FacilityOperators[]|nested|
|&rarr; [osdu:wks:master-data--Well:1.0.0](../../IndexerHintsReport.md)|data.FacilityNameAliases[]|flattened|
|&rarr; [osdu:wks:master-data--Well:1.0.0](../../IndexerHintsReport.md)|data.FacilityStates[]|flattened|
|&rarr; [osdu:wks:master-data--Well:1.0.0](../../IndexerHintsReport.md)|data.FacilityEvents[]|flattened|
|&rarr; [osdu:wks:master-data--Well:1.0.0](../../IndexerHintsReport.md)|data.FacilitySpecifications[]|flattened|
|&rarr; [osdu:wks:master-data--Wellbore:1.0.0](../../IndexerHintsReport.md)|data.NameAliases[]|flattened|
|&rarr; [osdu:wks:master-data--Wellbore:1.0.0](../../IndexerHintsReport.md)|data.GeoContexts[]|flattened|
|&rarr; [osdu:wks:master-data--Wellbore:1.0.0](../../IndexerHintsReport.md)|data.FacilityOperators[]|nested|
|&rarr; [osdu:wks:master-data--Wellbore:1.0.0](../../IndexerHintsReport.md)|data.FacilityNameAliases[]|flattened|
|&rarr; [osdu:wks:master-data--Wellbore:1.0.0](../../IndexerHintsReport.md)|data.FacilityStates[]|flattened|
|&rarr; [osdu:wks:master-data--Wellbore:1.0.0](../../IndexerHintsReport.md)|data.FacilityEvents[]|flattened|
|&rarr; [osdu:wks:master-data--Wellbore:1.0.0](../../IndexerHintsReport.md)|data.FacilitySpecifications[]|flattened|
|&rarr; [osdu:wks:master-data--Wellbore:1.0.0](../../IndexerHintsReport.md)|data.DrillingReasons[]|object (default)|


## reference-data
|Kind|Cumulative Name|Indexer Hint|
|----|----|----|
|&rarr; [osdu:wks:reference-data--ActivityType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--ActualIndicatorType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--AgreementType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--AliasNameType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--AliasNameTypeClass:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--AnisotropyType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--ArtefactRole:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--ArtificialLiftType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--AzimuthReferenceType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--BasinType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--BinGridDefinitionMethodType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--CalculationMethodType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--CompressionMethodType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--ContractorType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--CoordinateReferenceSystem:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--CoordinateReferenceSystem:1.0.0](../../IndexerHintsReport.md)|data.Usages[]|object (default)|
|&rarr; [osdu:wks:reference-data--CoordinateTransformation:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--CoordinateTransformation:1.0.0](../../IndexerHintsReport.md)|data.ConcatenatedTransformations[]|object (default)|
|&rarr; [osdu:wks:reference-data--CoordinateTransformation:1.0.0](../../IndexerHintsReport.md)|data.Usages[]|object (default)|
|&rarr; [osdu:wks:reference-data--Currency:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--CurveIndexDimensionType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--DataRulePurposeType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--DimensionType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--DiscretisationSchemeType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--DocumentType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--DrillingReasonType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--EncodingFormatType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--ExistenceKind:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--FacilityEventType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--FacilityStateType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--FacilityType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--FeatureType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--GeoPoliticalEntityType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--GeologicalFormation:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--HeaderKeyName:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--InterpolationMethod:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--LegalStatus:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--LicenseState:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--LineageRelationshipType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--LinerType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--LogCurveBusinessValue:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--LogCurveFamily:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--LogCurveMainFamily:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--LogCurveType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--LogType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--MarkerType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--MaterialType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--OSDUJsonExtensions:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--OSDURegion:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--ObjectiveType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--ObligationType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--OperatingEnvironment:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--OrganisationType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--PPFGContextType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--PPFGCurveFamily:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--PPFGCurveLithoType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--PPFGCurveMainFamily:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--PPFGCurveMnemonic:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--PPFGCurveProbability:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--PPFGCurveProcessingType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--PPFGCurveTransformModelType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--ParameterType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--PetroleumSystemElementType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--PlayType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--ProcessingParameterType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--ProjectRole:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--ProjectStateType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--PropertyFieldRepresentationType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--PropertyNameType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--ProspectType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--QualitativeSpatialAccuracyType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--QualityDataRule:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--QualityDataRuleSet:1.0.0](../../IndexerHintsReport.md)|data.DataRules[]|object (default)|
|&rarr; [osdu:wks:reference-data--QuantitativeAccuracyBand:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--ResourceCurationStatus:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--ResourceLifecycleStatus:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--ResourceSecurityClassification:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--SchemaFormatType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--SectionType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--SeismicAttributeType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--SeismicBinGridType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--SeismicDomainType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--SeismicEnergySourceType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--SeismicFaultType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--SeismicFilteringType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--SeismicGeometryType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--SeismicHorizonType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--SeismicMigrationType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--SeismicPickingType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--SeismicProcessingStageType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--SeismicStackingType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--SeismicTraceDataDimensionalityType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--SeismicWaveType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--SpatialGeometryType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--SpatialParameterType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--StandardsOrganisation:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--StringClass:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--TectonicSettingType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--TubularAssemblyStatusType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--TubularAssemblyType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--TubularComponentConnectionType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--TubularComponentGrade:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--TubularComponentPinBoxType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--TubularComponentType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--TubularUmbilicalServiceType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--TubularUmbilicalType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--UnitOfMeasure:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--UnitQuantity:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--VelocityAnalysisMethod:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--VelocityDirectionType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--VelocityType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--VerticalMeasurementPath:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--VerticalMeasurementSource:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--VerticalMeasurementType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--WellInterestType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--WellboreTrajectoryType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|
|&rarr; [osdu:wks:reference-data--WordFormatType:1.0.0](../../IndexerHintsReport.md)|data.NameAlias[]|flattened|


## work-product
|Kind|Cumulative Name|Indexer Hint|
|----|----|----|
|&rarr; [osdu:wks:work-product--GenericWorkProduct:1.0.0](../../IndexerHintsReport.md)|data.LineageAssertions[]|object (default)|
|&rarr; [osdu:wks:work-product--WorkProduct:1.0.0](../../IndexerHintsReport.md)|data.LineageAssertions[]|object (default)|


## work-product-component
|Kind|Cumulative Name|Indexer Hint|
|----|----|----|
|&rarr; [osdu:wks:work-product-component--DataQuality:1.0.0](../../IndexerHintsReport.md)|data.Artefacts[]|flattened|
|&rarr; [osdu:wks:work-product-component--DataQuality:1.0.0](../../IndexerHintsReport.md)|data.GeoContexts[]|flattened|
|&rarr; [osdu:wks:work-product-component--DataQuality:1.0.0](../../IndexerHintsReport.md)|data.LineageAssertions[]|flattened|
|&rarr; [osdu:wks:work-product-component--DataQuality:1.0.0](../../IndexerHintsReport.md)|data.BusinessRules.DataRuleSets[]|object (default)|
|&rarr; [osdu:wks:work-product-component--DataQuality:1.0.0](../../IndexerHintsReport.md)|data.BusinessRules.DataRules[]|object (default)|
|&rarr; [osdu:wks:work-product-component--Document:1.0.0](../../IndexerHintsReport.md)|data.Artefacts[]|flattened|
|&rarr; [osdu:wks:work-product-component--Document:1.0.0](../../IndexerHintsReport.md)|data.GeoContexts[]|flattened|
|&rarr; [osdu:wks:work-product-component--Document:1.0.0](../../IndexerHintsReport.md)|data.LineageAssertions[]|flattened|
|&rarr; [osdu:wks:work-product-component--FaultSystem:1.0.0](../../IndexerHintsReport.md)|data.Artefacts[]|flattened|
|&rarr; [osdu:wks:work-product-component--FaultSystem:1.0.0](../../IndexerHintsReport.md)|data.GeoContexts[]|flattened|
|&rarr; [osdu:wks:work-product-component--FaultSystem:1.0.0](../../IndexerHintsReport.md)|data.LineageAssertions[]|flattened|
|&rarr; [osdu:wks:work-product-component--FaultSystem:1.0.0](../../IndexerHintsReport.md)|data.Faults[]|nested|
|&rarr; [osdu:wks:work-product-component--GenericWorkProductComponent:1.0.0](../../IndexerHintsReport.md)|data.Artefacts[]|flattened|
|&rarr; [osdu:wks:work-product-component--NotionalSeismicLine:1.0.0](../../IndexerHintsReport.md)|data.Artefacts[]|flattened|
|&rarr; [osdu:wks:work-product-component--NotionalSeismicLine:1.0.0](../../IndexerHintsReport.md)|data.GeoContexts[]|flattened|
|&rarr; [osdu:wks:work-product-component--NotionalSeismicLine:1.0.0](../../IndexerHintsReport.md)|data.LineageAssertions[]|flattened|
|&rarr; [osdu:wks:work-product-component--PPFGDataset:1.0.0](../../IndexerHintsReport.md)|data.Artefacts[]|flattened|
|&rarr; [osdu:wks:work-product-component--PPFGDataset:1.0.0](../../IndexerHintsReport.md)|data.GeoContexts[]|flattened|
|&rarr; [osdu:wks:work-product-component--PPFGDataset:1.0.0](../../IndexerHintsReport.md)|data.LineageAssertions[]|flattened|
|&rarr; [osdu:wks:work-product-component--PPFGDataset:1.0.0](../../IndexerHintsReport.md)|data.Curves[]|nested|
|&rarr; [osdu:wks:work-product-component--SeismicBinGrid:1.0.0](../../IndexerHintsReport.md)|data.Artefacts[]|flattened|
|&rarr; [osdu:wks:work-product-component--SeismicBinGrid:1.0.0](../../IndexerHintsReport.md)|data.GeoContexts[]|flattened|
|&rarr; [osdu:wks:work-product-component--SeismicBinGrid:1.0.0](../../IndexerHintsReport.md)|data.LineageAssertions[]|flattened|
|&rarr; [osdu:wks:work-product-component--SeismicBinGrid:1.0.0](../../IndexerHintsReport.md)|data.ABCDBinGridLocalCoordinates[]|object (default)|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:1.0.0](../../IndexerHintsReport.md)|data.Artefacts[]|flattened|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:1.0.0](../../IndexerHintsReport.md)|data.GeoContexts[]|flattened|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:1.0.0](../../IndexerHintsReport.md)|data.LineageAssertions[]|flattened|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:1.0.0](../../IndexerHintsReport.md)|data.SeismicAttributes[]|flattened|
|&rarr; [osdu:wks:work-product-component--SeismicLineGeometry:1.0.0](../../IndexerHintsReport.md)|data.Artefacts[]|flattened|
|&rarr; [osdu:wks:work-product-component--SeismicLineGeometry:1.0.0](../../IndexerHintsReport.md)|data.GeoContexts[]|flattened|
|&rarr; [osdu:wks:work-product-component--SeismicLineGeometry:1.0.0](../../IndexerHintsReport.md)|data.LineageAssertions[]|flattened|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.0.0](../../IndexerHintsReport.md)|data.Artefacts[]|flattened|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.0.0](../../IndexerHintsReport.md)|data.GeoContexts[]|flattened|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.0.0](../../IndexerHintsReport.md)|data.LineageAssertions[]|flattened|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.0.0](../../IndexerHintsReport.md)|data.ProcessingParameters[]|flattened|
|&rarr; [osdu:wks:work-product-component--TubularAssembly:1.0.0](../../IndexerHintsReport.md)|data.Artefacts[]|flattened|
|&rarr; [osdu:wks:work-product-component--TubularAssembly:1.0.0](../../IndexerHintsReport.md)|data.GeoContexts[]|flattened|
|&rarr; [osdu:wks:work-product-component--TubularAssembly:1.0.0](../../IndexerHintsReport.md)|data.LineageAssertions[]|flattened|
|&rarr; [osdu:wks:work-product-component--TubularComponent:1.0.0](../../IndexerHintsReport.md)|data.Artefacts[]|flattened|
|&rarr; [osdu:wks:work-product-component--TubularComponent:1.0.0](../../IndexerHintsReport.md)|data.GeoContexts[]|flattened|
|&rarr; [osdu:wks:work-product-component--TubularComponent:1.0.0](../../IndexerHintsReport.md)|data.LineageAssertions[]|flattened|
|&rarr; [osdu:wks:work-product-component--TubularUmbilical:1.0.0](../../IndexerHintsReport.md)|data.Artefacts[]|flattened|
|&rarr; [osdu:wks:work-product-component--TubularUmbilical:1.0.0](../../IndexerHintsReport.md)|data.GeoContexts[]|flattened|
|&rarr; [osdu:wks:work-product-component--TubularUmbilical:1.0.0](../../IndexerHintsReport.md)|data.LineageAssertions[]|flattened|
|&rarr; [osdu:wks:work-product-component--VelocityModeling:1.0.0](../../IndexerHintsReport.md)|data.Artefacts[]|flattened|
|&rarr; [osdu:wks:work-product-component--VelocityModeling:1.0.0](../../IndexerHintsReport.md)|data.GeoContexts[]|flattened|
|&rarr; [osdu:wks:work-product-component--VelocityModeling:1.0.0](../../IndexerHintsReport.md)|data.LineageAssertions[]|flattened|
|&rarr; [osdu:wks:work-product-component--WellLog:1.0.0](../../IndexerHintsReport.md)|data.Artefacts[]|flattened|
|&rarr; [osdu:wks:work-product-component--WellLog:1.0.0](../../IndexerHintsReport.md)|data.GeoContexts[]|flattened|
|&rarr; [osdu:wks:work-product-component--WellLog:1.0.0](../../IndexerHintsReport.md)|data.LineageAssertions[]|flattened|
|&rarr; [osdu:wks:work-product-component--WellLog:1.0.0](../../IndexerHintsReport.md)|data.Curves[]|nested|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.0.0](../../IndexerHintsReport.md)|data.Artefacts[]|flattened|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.0.0](../../IndexerHintsReport.md)|data.GeoContexts[]|flattened|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.0.0](../../IndexerHintsReport.md)|data.LineageAssertions[]|flattened|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.0.0](../../IndexerHintsReport.md)|data.Markers[]|nested|
|&rarr; [osdu:wks:work-product-component--WellboreTrajectory:1.0.0](../../IndexerHintsReport.md)|data.Artefacts[]|flattened|
|&rarr; [osdu:wks:work-product-component--WellboreTrajectory:1.0.0](../../IndexerHintsReport.md)|data.GeoContexts[]|flattened|
|&rarr; [osdu:wks:work-product-component--WellboreTrajectory:1.0.0](../../IndexerHintsReport.md)|data.LineageAssertions[]|flattened|