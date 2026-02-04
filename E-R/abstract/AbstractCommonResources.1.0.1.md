<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# OSDU Common Resources [Status: Accepted]
Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractCommonResources:1.0.1`
* Schema status: PUBLISHED
* First deployed with milestone M20, tag v0.23.0
* **Migration Guide (M20)** [`osdu:wks:AbstractCommonResources:1.0.0` &rarr; `osdu:wks:AbstractCommonResources:1.0.1`](../../Guides/MigrationGuides/M20/abstract--AbstractCommonResources.1.0.0.md)
* Link to &rarr; Proposal workbook [AbstractCommonResources.1.0.1.xlsx](../../Proposals/abstract/AbstractCommonResources.1.0.1.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema AbstractCommonResources.1.0.1.json](../../Authoring/abstract/AbstractCommonResources.1.0.1.json)
* Link to &rarr; [Generated Schema AbstractCommonResources.1.0.1.json](../../Generated/abstract/AbstractCommonResources.1.0.1.json)
* Link to &rarr; [Community Schema Registration Resource AbstractCommonResources.1.0.1.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/abstract/AbstractCommonResources.1.0.1.json)

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams OSDU Common Resources


## Outgoing Relationships for OSDU Common Resources

![OSDU Common Resources](../_diagrams/abstract/AbstractCommonResources.1.0.1.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## OSDU Common Resources Referenced by other Entities

![OSDU Common Resources](../_diagrams/abstract/AbstractCommonResources.1.0.1.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# OSDU Common Resources Properties

## Table of OSDU Common Resources Properties (Version 1.0.1)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|ResourceHomeRegionID<br> &rarr; [OSDURegion](../reference-data/OSDURegion.1.0.0.md)| |string|optional|Resource Home Region ID|The name of the home [cloud environment] region for this OSDU resource object.|<code>^[\w\-\.]+:reference-data\-\-OSDURegion:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [OSDURegion](../reference-data/OSDURegion.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ResourceHostRegionIDs[]<br> &rarr; [OSDURegion](../reference-data/OSDURegion.1.0.0.md)| |string|optional|Resource Host Region ID|The name of the host [cloud environment] region(s) for this OSDU resource object.|<code>^[\w\-\.]+:reference-data\-\-OSDURegion:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [OSDURegion](../reference-data/OSDURegion.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ResourceCurationStatus<br> &rarr; [ResourceCurationStatus](../reference-data/ResourceCurationStatus.1.0.0.md)| |string|optional|Resource Curation Status|Describes the current Curation status.|<code>^[\w\-\.]+:reference-data\-\-ResourceCurationStatus:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [ResourceCurationStatus](../reference-data/ResourceCurationStatus.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ResourceLifecycleStatus<br> &rarr; [ResourceLifecycleStatus](../reference-data/ResourceLifecycleStatus.1.0.0.md)| |string|optional|Resource Lifecycle Status|Describes the current Resource Lifecycle status.|<code>^[\w\-\.]+:reference-data\-\-ResourceLifecycleStatus:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [ResourceLifecycleStatus](../reference-data/ResourceLifecycleStatus.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|~~ResourceSecurityClassification<br> &rarr; [ResourceSecurityClassification](../reference-data/ResourceSecurityClassification.1.0.1.md)~~| |~~string~~|~~optional~~|~~Resource Security Classification~~|~~DEPRECATED: This security classification is merely decorative; the security classification associated to the legal.legaltags[] is evaluated by platform services instead. Previously:  Classifies the security level of the resource.~~|~~<code>^[\w\-\.]+:reference-data\-\-ResourceSecurityClassification:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [ResourceSecurityClassification](../reference-data/ResourceSecurityClassification.1.0.1.md)~~|~~(No format)~~|~~(No frame of reference)~~|~~(No indexing hint)~~|~~(Not derived)~~|~~(No natural key)~~|~~(No example)~~|
|Source| |string|optional|Data Source|The entity that produced the record, or from which it is received; could be an organization, agency, system, internal team, or individual. For informational purposes only, the list of sources is not governed.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ExistenceKind<br> &rarr; [ExistenceKind](../reference-data/ExistenceKind.1.0.0.md)| |string|optional|Existence Kind|Where does this data resource sit in the cradle-to-grave span of its existence?|<code>^[\w\-\.]+:reference-data\-\-ExistenceKind:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [ExistenceKind](../reference-data/ExistenceKind.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|~~TechnicalAssuranceID<br> &rarr; [TechnicalAssuranceType](../reference-data/TechnicalAssuranceType.1.0.0.md)~~| |~~string~~|~~optional~~|~~Technical Assurance ID~~|~~DEPRECATED: Describes a record's overall suitability for general business consumption based on data quality. Clarifications: Since Certified is the highest classification of suitable quality, any further change or versioning of a Certified record should be carefully considered and justified. If a Technical Assurance value is not populated then one can assume the data has not been evaluated or its quality is unknown (=Unevaluated). Technical Assurance values are not intended to be used for the identification of a single "preferred" or "definitive" record by comparison with other records.~~|~~<code>^[\w\-\.]+:reference-data\-\-TechnicalAssuranceType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [TechnicalAssuranceType](../reference-data/TechnicalAssuranceType.1.0.0.md)~~|~~(No format)~~|~~(No frame of reference)~~|~~(No indexing hint)~~|~~(Not derived)~~|~~(No natural key)~~|~~(No example)~~|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractCommonResources.1.0.1 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Included by | [AmendReason.1.0.1](../reference-data/AmendReason.1.0.1.md) | allOf | one |  |
| Included by | [AromaticGCMSCompounds.1.0.0](../reference-data/AromaticGCMSCompounds.1.0.0.md) | allOf | one |  |
| Included by | [BiostratigraphicInterpretationType.1.0.0](../reference-data/BiostratigraphicInterpretationType.1.0.0.md) | allOf | one |  |
| Included by | [BiostratigraphicStudy.1.0.0](../work-product-component/BiostratigraphicStudy.1.0.0.md) | allOf | one |  |
| Included by | [BlackOilFlashMechanismApplied.1.0.0](../reference-data/BlackOilFlashMechanismApplied.1.0.0.md) | allOf | one |  |
| Included by | [BulkPyrolysisMethod.1.0.0](../reference-data/BulkPyrolysisMethod.1.0.0.md) | allOf | one |  |
| Included by | [CasingComponentCatalog.1.0.0](../reference-data/CasingComponentCatalog.1.0.0.md) | allOf | one |  |
| Included by | [CatalogMaterialGrade.1.0.0](../reference-data/CatalogMaterialGrade.1.0.0.md) | allOf | one |  |
| Included by | [ColumnBasedTable.1.4.0](../work-product-component/ColumnBasedTable.1.4.0.md) | allOf | one |  |
| Included by | [ColumnBasedTableTemplate.1.0.1](../master-data/ColumnBasedTableTemplate.1.0.1.md) | allOf | one |  |
| Included by | [ColumnBasedTableType.1.1.1](../reference-data/ColumnBasedTableType.1.1.1.md) | allOf | one |  |
| Included by | [CompoundSpecificIsotopeComponents.1.0.0](../reference-data/CompoundSpecificIsotopeComponents.1.0.0.md) | allOf | one |  |
| Included by | [CompressibilityMeasurementType.1.0.0](../reference-data/CompressibilityMeasurementType.1.0.0.md) | allOf | one |  |
| Included by | [CompressibilityModelType.1.0.0](../reference-data/CompressibilityModelType.1.0.0.md) | allOf | one |  |
| Included by | [ConductivityMeasurementMethod.1.0.0](../reference-data/ConductivityMeasurementMethod.1.0.0.md) | allOf | one |  |
| Included by | [ConnectedSourceDataJob.1.8.0](../master-data/ConnectedSourceDataJob.1.8.0.md) | allOf | one |  |
| Included by | [ConnectedSourceRegistryEntry.1.5.0](../master-data/ConnectedSourceRegistryEntry.1.5.0.md) | allOf | one |  |
| Included by | [ConsolidationType.1.0.0](../reference-data/ConsolidationType.1.0.0.md) | allOf | one |  |
| Included by | [ConventionalCoreCatcherType.1.0.0](../reference-data/ConventionalCoreCatcherType.1.0.0.md) | allOf | one |  |
| Included by | [ConventionalCoreInnerSleeveMaterial.1.0.0](../reference-data/ConventionalCoreInnerSleeveMaterial.1.0.0.md) | allOf | one |  |
| Included by | [CoordinateReferenceSystem.1.2.0](../reference-data/CoordinateReferenceSystem.1.2.0.md) | allOf | one |  |
| Included by | [CoordinateTransformation.1.2.0](../reference-data/CoordinateTransformation.1.2.0.md) | allOf | one |  |
| Included by | [CutFluidType.1.0.0](../reference-data/CutFluidType.1.0.0.md) | allOf | one |  |
| Included by | [DataQualityRule.1.1.0](../reference-data/DataQualityRule.1.1.0.md) | allOf | one |  |
| Included by | [DesaturationMethod.1.0.0](../reference-data/DesaturationMethod.1.0.0.md) | allOf | one |  |
| Included by | [DisplacedFluidType.1.0.0](../reference-data/DisplacedFluidType.1.0.0.md) | allOf | one |  |
| Included by | [Document.2.0.0](../work-product-component/Document.2.0.0.md) | allOf | one |  |
| Included by | [DrainageCondition.1.0.0](../reference-data/DrainageCondition.1.0.0.md) | allOf | one |  |
| Included by | [DurationContext.1.0.1](../reference-data/DurationContext.1.0.1.md) | allOf | one |  |
| Included by | [EdsNotificationPolicy.1.0.0](../reference-data/EdsNotificationPolicy.1.0.0.md) | allOf | one |  |
| Included by | [ElementalAnalysisMethod.1.0.0](../reference-data/ElementalAnalysisMethod.1.0.0.md) | allOf | one |  |
| Included by | [ElementalMeasurementMethod.1.0.0](../reference-data/ElementalMeasurementMethod.1.0.0.md) | allOf | one |  |
| Included by | [Elements.1.0.0](../reference-data/Elements.1.0.0.md) | allOf | one |  |
| Included by | [EndFaceEstimationMethod.1.0.0](../reference-data/EndFaceEstimationMethod.1.0.0.md) | allOf | one |  |
| Included by | [EquilibriumModelSaturationType.1.0.0](../reference-data/EquilibriumModelSaturationType.1.0.0.md) | allOf | one |  |
| Included by | [File.TabularData.1.0.0](../dataset/File.TabularData.1.0.0.md) | allOf | one |  |
| Included by | [FluidModel.1.0.0](../work-product-component/FluidModel.1.0.0.md) | allOf | one |  |
| Included by | [FluidModelPropertyFormulationMethod.1.0.0](../reference-data/FluidModelPropertyFormulationMethod.1.0.0.md) | allOf | one |  |
| Included by | [FluidModelPropertyPhase.1.0.0](../reference-data/FluidModelPropertyPhase.1.0.0.md) | allOf | one |  |
| Included by | [FluidModelPropertyType.1.0.0](../reference-data/FluidModelPropertyType.1.0.0.md) | allOf | one |  |
| Included by | [FluidModelSaturationType.1.0.0](../reference-data/FluidModelSaturationType.1.0.0.md) | allOf | one |  |
| Included by | [FluidModelSurfaceSeparationProcessType.1.0.0](../reference-data/FluidModelSurfaceSeparationProcessType.1.0.0.md) | allOf | one |  |
| Included by | [FluidModelType.1.0.0](../reference-data/FluidModelType.1.0.0.md) | allOf | one |  |
| Included by | [FluidPhasesPresent.1.0.0](../reference-data/FluidPhasesPresent.1.0.0.md) | allOf | one |  |
| Included by | [FluidResistivityMeasurementMethod.1.0.0](../reference-data/FluidResistivityMeasurementMethod.1.0.0.md) | allOf | one |  |
| Included by | [FluidSaturantType.1.0.0](../reference-data/FluidSaturantType.1.0.0.md) | allOf | one |  |
| Included by | [FluidSystemAnalysisType.1.0.0](../reference-data/FluidSystemAnalysisType.1.0.0.md) | allOf | one |  |
| Included by | [FractionationComponent.1.0.0](../reference-data/FractionationComponent.1.0.0.md) | allOf | one |  |
| Included by | [FractionationMethod.1.0.0](../reference-data/FractionationMethod.1.0.0.md) | allOf | one |  |
| Included by | [GasIsotopeComponents.1.0.0](../reference-data/GasIsotopeComponents.1.0.0.md) | allOf | one |  |
| Included by | [GCMSCompoundsRatios.1.0.0](../reference-data/GCMSCompoundsRatios.1.0.0.md) | allOf | one |  |
| Included by | [GCMSMSCompounds.1.0.0](../reference-data/GCMSMSCompounds.1.0.0.md) | allOf | one |  |
| Included by | [GenericProperty.1.3.0](../work-product-component/GenericProperty.1.3.0.md) | allOf | one |  |
| Included by | [GeoLabelType.1.0.1](../reference-data/GeoLabelType.1.0.1.md) | allOf | one |  |
| Included by | [IsotopeRatioElements.1.0.0](../reference-data/IsotopeRatioElements.1.0.0.md) | allOf | one |  |
| Included by | [Minerals.1.0.0](../reference-data/Minerals.1.0.0.md) | allOf | one |  |
| Included by | [NMRTestCondition.1.0.0](../reference-data/NMRTestCondition.1.0.0.md) | allOf | one |  |
| Included by | [NonGasIsotopeComponents.1.0.0](../reference-data/NonGasIsotopeComponents.1.0.0.md) | allOf | one |  |
| Included by | [PayloadTemplate.1.0.0](../reference-data/PayloadTemplate.1.0.0.md) | allOf | one |  |
| Included by | [PermeabilityMeasurementMethod.1.0.0](../reference-data/PermeabilityMeasurementMethod.1.0.0.md) | allOf | one |  |
| Included by | [PHMeasurementMethod.1.0.0](../reference-data/PHMeasurementMethod.1.0.0.md) | allOf | one |  |
| Included by | [ProductionValues.1.1.1](../work-product-component/ProductionValues.1.1.1.md) | allOf | one |  |
| Included by | [PropertyTypeClass.1.0.0](../reference-data/PropertyTypeClass.1.0.0.md) | allOf | one |  |
| Included by | [ReportingPeriod.1.0.1](../reference-data/ReportingPeriod.1.0.1.md) | allOf | one |  |
| Included by | [ReservoirComponentCompositionType.1.0.0](../reference-data/ReservoirComponentCompositionType.1.0.0.md) | allOf | one |  |
| Included by | [ReservoirEstimatedVolumes.1.1.1](../work-product-component/ReservoirEstimatedVolumes.1.1.1.md) | allOf | one |  |
| Included by | [ReservoirSimulationEquilibriumModel.1.0.0](../work-product-component/ReservoirSimulationEquilibriumModel.1.0.0.md) | allOf | one |  |
| Included by | [ReservoirSimulationInitialisationDataType.1.0.0](../reference-data/ReservoirSimulationInitialisationDataType.1.0.0.md) | allOf | one |  |
| Included by | [ReservoirSimulationInitialisationType.1.0.0](../reference-data/ReservoirSimulationInitialisationType.1.0.0.md) | allOf | one |  |
| Included by | [ReservoirSimulationModel.1.0.0](../work-product-component/ReservoirSimulationModel.1.0.0.md) | allOf | one |  |
| Included by | [ReservoirSimulationPhase.1.0.0](../reference-data/ReservoirSimulationPhase.1.0.0.md) | allOf | one |  |
| Included by | [ReservoirSimulationPropertyFacetType.1.0.0](../reference-data/ReservoirSimulationPropertyFacetType.1.0.0.md) | allOf | one |  |
| Included by | [ReservoirSimulationPropertyType.1.0.0](../reference-data/ReservoirSimulationPropertyType.1.0.0.md) | allOf | one |  |
| Included by | [ReservoirSimulationRockModelMappingType.1.0.0](../reference-data/ReservoirSimulationRockModelMappingType.1.0.0.md) | allOf | one |  |
| Included by | [ReservoirSimulationRockPhysicsModel.1.0.0](../work-product-component/ReservoirSimulationRockPhysicsModel.1.0.0.md) | allOf | one |  |
| Included by | [ReservoirSimulationRunConfiguration.1.0.0](../work-product-component/ReservoirSimulationRunConfiguration.1.0.0.md) | allOf | one |  |
| Included by | [ReservoirSimulationTypeTag.1.0.0](../reference-data/ReservoirSimulationTypeTag.1.0.0.md) | allOf | one |  |
| Included by | [ReservoirSimulationTypeTagCategory.1.0.0](../reference-data/ReservoirSimulationTypeTagCategory.1.0.0.md) | allOf | one |  |
| Included by | [RockModelCapillaryPressurePhase.1.0.0](../reference-data/RockModelCapillaryPressurePhase.1.0.0.md) | allOf | one |  |
| Included by | [RockModelRelativePermeabilityPhase.1.0.0](../reference-data/RockModelRelativePermeabilityPhase.1.0.0.md) | allOf | one |  |
| Included by | [SampleAcquisitionToolFamily.1.0.0](../reference-data/SampleAcquisitionToolFamily.1.0.0.md) | allOf | one |  |
| Included by | [SampleChainOfCustodyEvent.1.1.0](../master-data/SampleChainOfCustodyEvent.1.1.0.md) | allOf | one |  |
| Included by | [SampleImage.1.1.0](../work-product-component/SampleImage.1.1.0.md) | allOf | one |  |
| Included by | [SampleImageBeamType.1.0.0](../reference-data/SampleImageBeamType.1.0.0.md) | allOf | one |  |
| Included by | [SampleImageColourSpace.1.0.0](../reference-data/SampleImageColourSpace.1.0.0.md) | allOf | one |  |
| Included by | [SampleImageLightingCondition.1.0.0](../reference-data/SampleImageLightingCondition.1.0.0.md) | allOf | one |  |
| Included by | [SampleImageOpticalLightFilter.1.0.0](../reference-data/SampleImageOpticalLightFilter.1.0.0.md) | allOf | one |  |
| Included by | [SampleImageOpticalLightPath.1.0.0](../reference-data/SampleImageOpticalLightPath.1.0.0.md) | allOf | one |  |
| Included by | [SampleImageParameters.1.0.0](../reference-data/SampleImageParameters.1.0.0.md) | allOf | one |  |
| Included by | [SampleImageResolutionSource.1.0.0](../reference-data/SampleImageResolutionSource.1.0.0.md) | allOf | one |  |
| Included by | [SampleImageXRayDetector.1.0.0](../reference-data/SampleImageXRayDetector.1.0.0.md) | allOf | one |  |
| Included by | [SampleInjectionFluidType.1.0.0](../reference-data/SampleInjectionFluidType.1.0.0.md) | allOf | one |  |
| Included by | [SampleOrganicCompositionComponent.1.0.0](../reference-data/SampleOrganicCompositionComponent.1.0.0.md) | allOf | one |  |
| Included by | [SamplesAnalysis.2.0.0](../work-product-component/SamplesAnalysis.2.0.0.md) | allOf | one |  |
| Included by | [SampleStressLoadingMethod.1.0.0](../reference-data/SampleStressLoadingMethod.1.0.0.md) | allOf | one |  |
| Included by | [SampleStressLoadingStage.1.0.0](../reference-data/SampleStressLoadingStage.1.0.0.md) | allOf | one |  |
| Included by | [SampleSubstanceFamily.1.0.0](../reference-data/SampleSubstanceFamily.1.0.0.md) | allOf | one |  |
| Included by | [SampleTestCondition.1.0.0](../reference-data/SampleTestCondition.1.0.0.md) | allOf | one |  |
| Included by | [SampleType.1.1.0](../reference-data/SampleType.1.1.0.md) | allOf | one |  |
| Included by | [SaturateGCMSCompounds.1.0.0](../reference-data/SaturateGCMSCompounds.1.0.0.md) | allOf | one |  |
| Included by | [SaturationFluidType.1.0.0](../reference-data/SaturationFluidType.1.0.0.md) | allOf | one |  |
| Included by | [SaturationFunctionSet.1.0.0](../work-product-component/SaturationFunctionSet.1.0.0.md) | allOf | one |  |
| Included by | [SaturationFunctionUsageType.1.0.0](../reference-data/SaturationFunctionUsageType.1.0.0.md) | allOf | one |  |
| Included by | [SaturationMeasurementLocation.1.0.0](../reference-data/SaturationMeasurementLocation.1.0.0.md) | allOf | one |  |
| Included by | [SaturationPressureType.1.0.0](../reference-data/SaturationPressureType.1.0.0.md) | allOf | one |  |
| Included by | [SaturationProcessMethod.1.0.0](../reference-data/SaturationProcessMethod.1.0.0.md) | allOf | one |  |
| Included by | [SeismicAcquisitionDocuments.2.0.0](../work-product-component/SeismicAcquisitionDocuments.2.0.0.md) | allOf | one |  |
| Included by | [SeismicHorizon.2.1.0](../work-product-component/SeismicHorizon.2.1.0.md) | allOf | one |  |
| Included by | [SeismicHorizonControlPoints.1.0.0](../work-product-component/SeismicHorizonControlPoints.1.0.0.md) | allOf | one |  |
| Included by | [SeismicProcessingProject.1.4.0](../master-data/SeismicProcessingProject.1.4.0.md) | allOf | one |  |
| Included by | [SiteType.1.1.0](../reference-data/SiteType.1.1.0.md) | allOf | one |  |
| Included by | [TensileStrengthMethod.1.0.0](../reference-data/TensileStrengthMethod.1.0.0.md) | allOf | one |  |
| Included by | [ThermalModelType.1.0.0](../reference-data/ThermalModelType.1.0.0.md) | allOf | one |  |
| Included by | [ThreePhaseRelativePermeabilityModelType.1.0.0](../reference-data/ThreePhaseRelativePermeabilityModelType.1.0.0.md) | allOf | one |  |
| Included by | [TubularComponent.2.3.0](../master-data/TubularComponent.2.3.0.md) | allOf | one |  |
| Included by | [TubularComponent.2.4.0](../master-data/TubularComponent.2.4.0.md) | allOf | one |  |
| Included by | [UniaxialCycleType.1.0.0](../reference-data/UniaxialCycleType.1.0.0.md) | allOf | one |  |
| Included by | [UniaxialTestControlType.1.0.0](../reference-data/UniaxialTestControlType.1.0.0.md) | allOf | one |  |
| Included by | [ViscosityMethod.1.0.0](../reference-data/ViscosityMethod.1.0.0.md) | allOf | one |  |
| Included by | [VitriniteMountTechnique.1.0.0](../reference-data/VitriniteMountTechnique.1.0.0.md) | allOf | one |  |
| Included by | [VitriniteReflectancePopulationType.1.0.0](../reference-data/VitriniteReflectancePopulationType.1.0.0.md) | allOf | one |  |
| Included by | [WaterSaturationCompositionComponent.1.0.0](../reference-data/WaterSaturationCompositionComponent.1.0.0.md) | allOf | one |  |
| Included by | [WellboreIntervalSet.1.3.1](../work-product-component/WellboreIntervalSet.1.3.1.md) | allOf | one |  |
| Included by | [WellboreMarkerSet.1.5.1](../work-product-component/WellboreMarkerSet.1.5.1.md) | allOf | one |  |
| Included by | [WellPressureTestAcquisitionJob.1.1.0](../master-data/WellPressureTestAcquisitionJob.1.1.0.md) | allOf | one |  |
| Included by | [WellPressureTestAcquisitionJob.1.2.0](../master-data/WellPressureTestAcquisitionJob.1.2.0.md) | allOf | one |  |
| Included by | [WellPressureTestInterpretation.1.0.0](../work-product-component/WellPressureTestInterpretation.1.0.0.md) | allOf | one |  |
| Included by | [WellPressureTestMeasurementPeriodKind.1.0.0](../reference-data/WellPressureTestMeasurementPeriodKind.1.0.0.md) | allOf | one |  |
| Included by | [WellPressureTestRawMeasurement.1.1.0](../work-product-component/WellPressureTestRawMeasurement.1.1.0.md) | allOf | one |  |
| Included by | [WellTreatmentType.1.0.1](../reference-data/WellTreatmentType.1.0.1.md) | allOf | one |  |
| Included by | [WettabilityIndexType.1.0.0](../reference-data/WettabilityIndexType.1.0.0.md) | allOf | one |  |
| Included by | [WettabilityPhaseType.1.0.0](../reference-data/WettabilityPhaseType.1.0.0.md) | allOf | one |  |
| Included by | [WOGnCycleNotation.1.0.0](../reference-data/WOGnCycleNotation.1.0.0.md) | allOf | one |  |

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
_**Copyright 2023, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._