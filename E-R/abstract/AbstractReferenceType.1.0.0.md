<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# AbstractReferenceType 
Generic reference object containing the universal properties of reference data, especially the ones commonly thought of as Types
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractReferenceType:1.0.0`
* Link to &rarr; [Authoring Schema AbstractReferenceType.1.0.0](../../Authoring/abstract/AbstractReferenceType.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractReferenceType.1.0.0](../../Generated/abstract/AbstractReferenceType.1.0.0.json)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
## Table of AbstractReferenceType Properties (Version 1.0.0)
 
|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Skipped for Indexing|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|Name| |string|optional|Name|The name of the entity instance.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|1|(No example)|
|_NameAlias[]_|_[AbstractAliasNames.1.0.0](AbstractAliasNames.1.0.0.md)_|_object_|_optional_|_AbstractAliasNames_|_Alternative names, including historical, by which this entity instance is/has been known. Fragment Description: A list of alternative names for an object.  The preferred name is in a separate, scalar property.  It may or may not be repeated in the alias list, though a best practice is to include it if the list is present, but to omit the list if there are no other names.  Note that the abstract entity is an array so the $ref to it is a simple property reference._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(Not skipped for indexing)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|NameAlias[].AliasName|[AbstractAliasNames.1.0.0](AbstractAliasNames.1.0.0.md)|string|optional|Alias Name|Alternative Name value of defined name type for an object.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)|
|NameAlias[].AliasNameTypeID &rarr; [AliasNameType](../reference-data/AliasNameType.1.0.0.md)|[AbstractAliasNames.1.0.0](AbstractAliasNames.1.0.0.md)|string|optional|Alias Name Type Id|A classification of alias names such as by role played or type of source, such as regulatory name, regulatory code, company code, international standard name, etc.|<code>^[\w\-\.]+:reference-data\-\-AliasNameType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [AliasNameType](../reference-data/AliasNameType.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)|
|NameAlias[].DefinitionOrganisationID|[AbstractAliasNames.1.0.0](AbstractAliasNames.1.0.0.md)|string|optional|Definition Organisation Id|The StandardsOrganisation (reference-data) or Organisation (master-data) that provided the name (the source).|<code>^[\w\-\.]+:(reference-data\-\-StandardsOrganisation&#124;master-data\-\-Organisation):[\w\-\.\:\%]+:[0-9]*$</code>|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)|
|NameAlias[].EffectiveDateTime|[AbstractAliasNames.1.0.0](AbstractAliasNames.1.0.0.md)|string|optional|Effective Date Time|The date and time when an alias name becomes effective.|(No pattern)|date-time|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)|
|NameAlias[].TerminationDateTime|[AbstractAliasNames.1.0.0](AbstractAliasNames.1.0.0.md)|string|optional|Termination Date Time|The data and time when an alias name is no longer in effect.|(No pattern)|date-time|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)|
|ID| |string|optional|Id|Surrogate key to uniquely identify an instance in a domain list.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)|
|InactiveIndicator| |boolean|optional|Inactive Indicator|By default reference values are considered as 'active'. An absent 'InactiveIndicator' property value means the reference value is in active use. When 'InactiveIndicator' is set true the reverence value is no longer in use and should no longer be offered as a choice.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)|
|Description| |string|optional|Description|The text which describes a NAME TYPE in detail.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)|
|Code| |string|optional|Code|The abbreviation or mnemonic for a reference type if defined. Example: WELL and WLBR.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|0|(No example)|
|AttributionAuthority| |string|optional|Attribution Authority|Name of the authority, or organisation, which governs the entity value and from which it is sourced.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)|
|AttributionPublication| |string|optional|Attribution Publication|Name, URL, or other identifier of the publication, or repository, of the attribution source organisation from which the entity value is sourced.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)|
|AttributionRevision| |string|optional|Attribution Revision|The distinct instance of the attribution publication, by version number, sequence number, date of publication, etc., that was used for the entity value.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# AbstractReferenceType.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|
|-----|-----|-----|-----|
| included by | [ActivityCode.1.0.0](../reference-data/ActivityCode.1.0.0.md) | allOf | one |
| included by | [ActivityLevel.1.0.0](../reference-data/ActivityLevel.1.0.0.md) | allOf | one |
| included by | [ActivityType.1.0.0](../reference-data/ActivityType.1.0.0.md) | allOf | one |
| included by | [ActualIndicatorType.1.0.0](../reference-data/ActualIndicatorType.1.0.0.md) | allOf | one |
| included by | [AdditiveType.1.0.0](../reference-data/AdditiveType.1.0.0.md) | allOf | one |
| included by | [AgreementType.1.0.0](../reference-data/AgreementType.1.0.0.md) | allOf | one |
| included by | [AliasNameType.1.0.0](../reference-data/AliasNameType.1.0.0.md) | allOf | one |
| included by | [AliasNameTypeClass.1.0.0](../reference-data/AliasNameTypeClass.1.0.0.md) | allOf | one |
| included by | [AnisotropyType.1.0.0](../reference-data/AnisotropyType.1.0.0.md) | allOf | one |
| included by | [ArtefactRole.1.0.0](../reference-data/ArtefactRole.1.0.0.md) | allOf | one |
| included by | [ArtificialLiftType.1.0.0](../reference-data/ArtificialLiftType.1.0.0.md) | allOf | one |
| included by | [AzimuthReferenceType.1.0.0](../reference-data/AzimuthReferenceType.1.0.0.md) | allOf | one |
| included by | [BasinType.1.0.0](../reference-data/BasinType.1.0.0.md) | allOf | one |
| included by | [BhaStatus.1.0.0](../reference-data/BhaStatus.1.0.0.md) | allOf | one |
| included by | [BinGridDefinitionMethodType.1.0.0](../reference-data/BinGridDefinitionMethodType.1.0.0.md) | allOf | one |
| included by | [CalculationMethodType.1.0.0](../reference-data/CalculationMethodType.1.0.0.md) | allOf | one |
| included by | [CementJobType.1.0.0](../reference-data/CementJobType.1.0.0.md) | allOf | one |
| included by | [ChronoStratigraphy.1.0.0](../reference-data/ChronoStratigraphy.1.0.0.md) | allOf | one |
| included by | [CollectionPurpose.1.0.0](../reference-data/CollectionPurpose.1.0.0.md) | allOf | one |
| included by | [CompressionMethodType.1.0.0](../reference-data/CompressionMethodType.1.0.0.md) | allOf | one |
| included by | [ConsequenceCategoryType.1.0.0](../reference-data/ConsequenceCategoryType.1.0.0.md) | allOf | one |
| included by | [ConsequenceType.1.0.0](../reference-data/ConsequenceType.1.0.0.md) | allOf | one |
| included by | [ContactRoleType.1.0.0](../reference-data/ContactRoleType.1.0.0.md) | allOf | one |
| included by | [ContractorType.1.0.0](../reference-data/ContractorType.1.0.0.md) | allOf | one |
| included by | [CoordinateReferenceSystem.1.0.0](../reference-data/CoordinateReferenceSystem.1.0.0.md) | allOf | one |
| included by | [CoordinateTransformation.1.0.0](../reference-data/CoordinateTransformation.1.0.0.md) | allOf | one |
| included by | [Currency.1.0.0](../reference-data/Currency.1.0.0.md) | allOf | one |
| included by | [CurveIndexDimensionType.1.0.0](../reference-data/CurveIndexDimensionType.1.0.0.md) | allOf | one |
| included by | [DataRulePurposeType.1.0.0](../reference-data/DataRulePurposeType.1.0.0.md) | allOf | one |
| included by | [DimensionType.1.0.0](../reference-data/DimensionType.1.0.0.md) | allOf | one |
| included by | [DiscretisationSchemeType.1.0.0](../reference-data/DiscretisationSchemeType.1.0.0.md) | allOf | one |
| included by | [DocumentType.1.0.0](../reference-data/DocumentType.1.0.0.md) | allOf | one |
| included by | [DrillingReasonType.1.0.0](../reference-data/DrillingReasonType.1.0.0.md) | allOf | one |
| included by | [ElevCodeEnum.1.0.0](../reference-data/ElevCodeEnum.1.0.0.md) | allOf | one |
| included by | [EncodingFormatType.1.0.0](../reference-data/EncodingFormatType.1.0.0.md) | allOf | one |
| included by | [ExistenceKind.1.0.0](../reference-data/ExistenceKind.1.0.0.md) | allOf | one |
| included by | [FacilityEventType.1.0.0](../reference-data/FacilityEventType.1.0.0.md) | allOf | one |
| included by | [FacilityStateType.1.0.0](../reference-data/FacilityStateType.1.0.0.md) | allOf | one |
| included by | [FacilityType.1.0.0](../reference-data/FacilityType.1.0.0.md) | allOf | one |
| included by | [FeatureType.1.0.0](../reference-data/FeatureType.1.0.0.md) | allOf | one |
| included by | [FluidFacetPropertyName.1.0.0](../reference-data/FluidFacetPropertyName.1.0.0.md) | allOf | one |
| included by | [FluidPropertyFacetName.1.0.0](../reference-data/FluidPropertyFacetName.1.0.0.md) | allOf | one |
| included by | [FluidPropertyName.1.0.0](../reference-data/FluidPropertyName.1.0.0.md) | allOf | one |
| included by | [FluidRheologicalModelType.1.0.0](../reference-data/FluidRheologicalModelType.1.0.0.md) | allOf | one |
| included by | [FluidRole.1.0.0](../reference-data/FluidRole.1.0.0.md) | allOf | one |
| included by | [FluidType.1.0.0](../reference-data/FluidType.1.0.0.md) | allOf | one |
| included by | [GeoPoliticalEntityType.1.0.0](../reference-data/GeoPoliticalEntityType.1.0.0.md) | allOf | one |
| included by | [GeologicalFormation.1.0.0](../reference-data/GeologicalFormation.1.0.0.md) | allOf | one |
| included by | [HeaderKeyName.1.0.0](../reference-data/HeaderKeyName.1.0.0.md) | allOf | one |
| included by | [InterpolationMethod.1.0.0](../reference-data/InterpolationMethod.1.0.0.md) | allOf | one |
| included by | [ItemState.1.0.0](../reference-data/ItemState.1.0.0.md) | allOf | one |
| included by | [LegalStatus.1.0.0](../reference-data/LegalStatus.1.0.0.md) | allOf | one |
| included by | [LicenseState.1.0.0](../reference-data/LicenseState.1.0.0.md) | allOf | one |
| included by | [LineageRelationshipType.1.0.0](../reference-data/LineageRelationshipType.1.0.0.md) | allOf | one |
| included by | [LinerType.1.0.0](../reference-data/LinerType.1.0.0.md) | allOf | one |
| included by | [LithoStratigraphy.1.0.0](../reference-data/LithoStratigraphy.1.0.0.md) | allOf | one |
| included by | [LithologyCode.1.0.0](../reference-data/LithologyCode.1.0.0.md) | allOf | one |
| included by | [LithologySource.1.0.0](../reference-data/LithologySource.1.0.0.md) | allOf | one |
| included by | [LithologyType.1.0.0](../reference-data/LithologyType.1.0.0.md) | allOf | one |
| included by | [LogCurveBusinessValue.1.0.0](../reference-data/LogCurveBusinessValue.1.0.0.md) | allOf | one |
| included by | [LogCurveFamily.1.0.0](../reference-data/LogCurveFamily.1.0.0.md) | allOf | one |
| included by | [LogCurveMainFamily.1.0.0](../reference-data/LogCurveMainFamily.1.0.0.md) | allOf | one |
| included by | [LogCurveType.1.0.0](../reference-data/LogCurveType.1.0.0.md) | allOf | one |
| included by | [LogType.1.0.0](../reference-data/LogType.1.0.0.md) | allOf | one |
| included by | [LossCategoryType.1.0.0](../reference-data/LossCategoryType.1.0.0.md) | allOf | one |
| included by | [MarkerType.1.0.0](../reference-data/MarkerType.1.0.0.md) | allOf | one |
| included by | [MaterialType.1.0.0](../reference-data/MaterialType.1.0.0.md) | allOf | one |
| included by | [MudClass.1.0.0](../reference-data/MudClass.1.0.0.md) | allOf | one |
| included by | [MudLogParameterType.1.0.0](../reference-data/MudLogParameterType.1.0.0.md) | allOf | one |
| included by | [OSDUJsonExtensions.1.0.0](../reference-data/OSDUJsonExtensions.1.0.0.md) | allOf | one |
| included by | [OSDURegion.1.0.0](../reference-data/OSDURegion.1.0.0.md) | allOf | one |
| included by | [ObjectiveType.1.0.0](../reference-data/ObjectiveType.1.0.0.md) | allOf | one |
| included by | [ObligationType.1.0.0](../reference-data/ObligationType.1.0.0.md) | allOf | one |
| included by | [OperatingEnvironment.1.0.0](../reference-data/OperatingEnvironment.1.0.0.md) | allOf | one |
| included by | [OrganisationType.1.0.0](../reference-data/OrganisationType.1.0.0.md) | allOf | one |
| included by | [PPFGContextType.1.0.0](../reference-data/PPFGContextType.1.0.0.md) | allOf | one |
| included by | [PPFGCurveFamily.1.0.0](../reference-data/PPFGCurveFamily.1.0.0.md) | allOf | one |
| included by | [PPFGCurveLithoType.1.0.0](../reference-data/PPFGCurveLithoType.1.0.0.md) | allOf | one |
| included by | [PPFGCurveMainFamily.1.0.0](../reference-data/PPFGCurveMainFamily.1.0.0.md) | allOf | one |
| included by | [PPFGCurveMnemonic.1.0.0](../reference-data/PPFGCurveMnemonic.1.0.0.md) | allOf | one |
| included by | [PPFGCurveProbability.1.0.0](../reference-data/PPFGCurveProbability.1.0.0.md) | allOf | one |
| included by | [PPFGCurveProcessingType.1.0.0](../reference-data/PPFGCurveProcessingType.1.0.0.md) | allOf | one |
| included by | [PPFGCurveTransformModelType.1.0.0](../reference-data/PPFGCurveTransformModelType.1.0.0.md) | allOf | one |
| included by | [ParameterType.1.0.0](../reference-data/ParameterType.1.0.0.md) | allOf | one |
| included by | [PetroleumSystemElementType.1.0.0](../reference-data/PetroleumSystemElementType.1.0.0.md) | allOf | one |
| included by | [PlayType.1.0.0](../reference-data/PlayType.1.0.0.md) | allOf | one |
| included by | [PlugType.1.0.0](../reference-data/PlugType.1.0.0.md) | allOf | one |
| included by | [PressureTestType.1.0.0](../reference-data/PressureTestType.1.0.0.md) | allOf | one |
| included by | [ProcessingParameterType.1.0.0](../reference-data/ProcessingParameterType.1.0.0.md) | allOf | one |
| included by | [ProjectRole.1.0.0](../reference-data/ProjectRole.1.0.0.md) | allOf | one |
| included by | [ProjectStateType.1.0.0](../reference-data/ProjectStateType.1.0.0.md) | allOf | one |
| included by | [PropertyFieldRepresentationType.1.0.0](../reference-data/PropertyFieldRepresentationType.1.0.0.md) | allOf | one |
| included by | [PropertyNameType.1.0.0](../reference-data/PropertyNameType.1.0.0.md) | allOf | one |
| included by | [ProspectType.1.0.0](../reference-data/ProspectType.1.0.0.md) | allOf | one |
| included by | [QualitativeSpatialAccuracyType.1.0.0](../reference-data/QualitativeSpatialAccuracyType.1.0.0.md) | allOf | one |
| included by | [QualityDataRule.1.0.0](../reference-data/QualityDataRule.1.0.0.md) | allOf | one |
| included by | [QuantitativeAccuracyBand.1.0.0](../reference-data/QuantitativeAccuracyBand.1.0.0.md) | allOf | one |
| included by | [ReasonTripType.1.0.0](../reference-data/ReasonTripType.1.0.0.md) | allOf | one |
| included by | [ResourceCurationStatus.1.0.0](../reference-data/ResourceCurationStatus.1.0.0.md) | allOf | one |
| included by | [ResourceLifecycleStatus.1.0.0](../reference-data/ResourceLifecycleStatus.1.0.0.md) | allOf | one |
| included by | [ResourceSecurityClassification.1.0.0](../reference-data/ResourceSecurityClassification.1.0.0.md) | allOf | one |
| included by | [RigType.1.0.0](../reference-data/RigType.1.0.0.md) | allOf | one |
| included by | [RiskAffectedPersonnel.1.0.0](../reference-data/RiskAffectedPersonnel.1.0.0.md) | allOf | one |
| included by | [RiskCategory.1.0.0](../reference-data/RiskCategory.1.0.0.md) | allOf | one |
| included by | [RiskDiscipline.1.0.0](../reference-data/RiskDiscipline.1.0.0.md) | allOf | one |
| included by | [RiskHierarchyLevel.1.0.0](../reference-data/RiskHierarchyLevel.1.0.0.md) | allOf | one |
| included by | [RiskResponseStatus.1.0.0](../reference-data/RiskResponseStatus.1.0.0.md) | allOf | one |
| included by | [RiskSubCategory.1.0.0](../reference-data/RiskSubCategory.1.0.0.md) | allOf | one |
| included by | [RiskType.1.0.0](../reference-data/RiskType.1.0.0.md) | allOf | one |
| included by | [SchemaFormatType.1.0.0](../reference-data/SchemaFormatType.1.0.0.md) | allOf | one |
| included by | [SectionType.1.0.0](../reference-data/SectionType.1.0.0.md) | allOf | one |
| included by | [SeismicAttributeType.1.0.0](../reference-data/SeismicAttributeType.1.0.0.md) | allOf | one |
| included by | [SeismicBinGridType.1.0.0](../reference-data/SeismicBinGridType.1.0.0.md) | allOf | one |
| included by | [SeismicDomainType.1.0.0](../reference-data/SeismicDomainType.1.0.0.md) | allOf | one |
| included by | [SeismicEnergySourceType.1.0.0](../reference-data/SeismicEnergySourceType.1.0.0.md) | allOf | one |
| included by | [SeismicFaultType.1.0.0](../reference-data/SeismicFaultType.1.0.0.md) | allOf | one |
| included by | [SeismicFilteringType.1.0.0](../reference-data/SeismicFilteringType.1.0.0.md) | allOf | one |
| included by | [SeismicGeometryType.1.0.0](../reference-data/SeismicGeometryType.1.0.0.md) | allOf | one |
| included by | [SeismicHorizonType.1.0.0](../reference-data/SeismicHorizonType.1.0.0.md) | allOf | one |
| included by | [SeismicMigrationType.1.0.0](../reference-data/SeismicMigrationType.1.0.0.md) | allOf | one |
| included by | [SeismicPickingType.1.0.0](../reference-data/SeismicPickingType.1.0.0.md) | allOf | one |
| included by | [SeismicProcessingStageType.1.0.0](../reference-data/SeismicProcessingStageType.1.0.0.md) | allOf | one |
| included by | [SeismicStackingType.1.0.0](../reference-data/SeismicStackingType.1.0.0.md) | allOf | one |
| included by | [SeismicTraceDataDimensionalityType.1.0.0](../reference-data/SeismicTraceDataDimensionalityType.1.0.0.md) | allOf | one |
| included by | [SeismicWaveType.1.0.0](../reference-data/SeismicWaveType.1.0.0.md) | allOf | one |
| included by | [SpatialGeometryType.1.0.0](../reference-data/SpatialGeometryType.1.0.0.md) | allOf | one |
| included by | [SpatialParameterType.1.0.0](../reference-data/SpatialParameterType.1.0.0.md) | allOf | one |
| included by | [StandardsOrganisation.1.0.0](../reference-data/StandardsOrganisation.1.0.0.md) | allOf | one |
| included by | [StringClass.1.0.0](../reference-data/StringClass.1.0.0.md) | allOf | one |
| included by | [SurveyToolType.1.0.0](../reference-data/SurveyToolType.1.0.0.md) | allOf | one |
| included by | [TargetShape.1.0.0](../reference-data/TargetShape.1.0.0.md) | allOf | one |
| included by | [TargetType.1.0.0](../reference-data/TargetType.1.0.0.md) | allOf | one |
| included by | [TectonicSettingType.1.0.0](../reference-data/TectonicSettingType.1.0.0.md) | allOf | one |
| included by | [TestSubType.1.0.0](../reference-data/TestSubType.1.0.0.md) | allOf | one |
| included by | [TestType.1.0.0](../reference-data/TestType.1.0.0.md) | allOf | one |
| included by | [TrajectoryType.1.0.0](../reference-data/TrajectoryType.1.0.0.md) | allOf | one |
| included by | [TubularAssemblyStatusType.1.0.0](../reference-data/TubularAssemblyStatusType.1.0.0.md) | allOf | one |
| included by | [TubularAssemblyType.1.0.0](../reference-data/TubularAssemblyType.1.0.0.md) | allOf | one |
| included by | [TubularComponentConnectionType.1.0.0](../reference-data/TubularComponentConnectionType.1.0.0.md) | allOf | one |
| included by | [TubularComponentGrade.1.0.0](../reference-data/TubularComponentGrade.1.0.0.md) | allOf | one |
| included by | [TubularComponentPinBoxType.1.0.0](../reference-data/TubularComponentPinBoxType.1.0.0.md) | allOf | one |
| included by | [TubularComponentType.1.0.0](../reference-data/TubularComponentType.1.0.0.md) | allOf | one |
| included by | [TubularUmbilicalServiceType.1.0.0](../reference-data/TubularUmbilicalServiceType.1.0.0.md) | allOf | one |
| included by | [TubularUmbilicalType.1.0.0](../reference-data/TubularUmbilicalType.1.0.0.md) | allOf | one |
| included by | [UnitOfMeasure.1.0.0](../reference-data/UnitOfMeasure.1.0.0.md) | allOf | one |
| included by | [UnitQuantity.1.0.0](../reference-data/UnitQuantity.1.0.0.md) | allOf | one |
| included by | [VelocityAnalysisMethod.1.0.0](../reference-data/VelocityAnalysisMethod.1.0.0.md) | allOf | one |
| included by | [VelocityDirectionType.1.0.0](../reference-data/VelocityDirectionType.1.0.0.md) | allOf | one |
| included by | [VelocityType.1.0.0](../reference-data/VelocityType.1.0.0.md) | allOf | one |
| included by | [VerticalMeasurementPath.1.0.0](../reference-data/VerticalMeasurementPath.1.0.0.md) | allOf | one |
| included by | [VerticalMeasurementSource.1.0.0](../reference-data/VerticalMeasurementSource.1.0.0.md) | allOf | one |
| included by | [VerticalMeasurementType.1.0.0](../reference-data/VerticalMeasurementType.1.0.0.md) | allOf | one |
| included by | [WellActivityPhaseType.1.0.0](../reference-data/WellActivityPhaseType.1.0.0.md) | allOf | one |
| included by | [WellActivityProgramType.1.0.0](../reference-data/WellActivityProgramType.1.0.0.md) | allOf | one |
| included by | [WellDirection.1.0.0](../reference-data/WellDirection.1.0.0.md) | allOf | one |
| included by | [WellFluid.1.0.0](../reference-data/WellFluid.1.0.0.md) | allOf | one |
| included by | [WellInterestType.1.0.0](../reference-data/WellInterestType.1.0.0.md) | allOf | one |
| included by | [WellPurpose.1.0.0](../reference-data/WellPurpose.1.0.0.md) | allOf | one |
| included by | [WellStatus.1.0.0](../reference-data/WellStatus.1.0.0.md) | allOf | one |
| included by | [WellboreTrajectoryType.1.0.0](../reference-data/WellboreTrajectoryType.1.0.0.md) | allOf | one |
| included by | [WellheadType.1.0.0](../reference-data/WellheadType.1.0.0.md) | allOf | one |
| included by | [WordFormatType.1.0.0](../reference-data/WordFormatType.1.0.0.md) | allOf | one |
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
 
# E-R Diagram AbstractReferenceType
 
![AbstractReferenceType.1.0.0](../_diagrams/abstract/AbstractReferenceType.1.0.0.png)
 
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
 
# About the Report
 
The report presents the un-wrapped schema, i.e. any schema fragment inclusions are chased and included. The nested structure of the schema is represented by a "." notation. Example:
```
{
  "PropertyBlock": {
    "NestedProperty": "Value"
  }
}
```
This results into the "Cumulative Name" `PropertyBlock.NestedProperty`.
The documentation of the `PropertyBlock` object will appear in _italic_.
 
DEPRECATED properties or sub-structures are marked with ~~strike through text~~.
 
Arrays are indicated in "Cumulative Name" by `[]`.
 
In some places the schema uses the `oneOf` JSON schema keyword. The array members represent schema options or alternatives. Only one option is realized in a specific record. For the documentation the alternatives are listed in the "Parent Type" column with the `oneOf[n]` label; "n" represents the running number of the option in the `oneOf` array.
 
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
# Copyright Notice
_**Copyright 2021, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._