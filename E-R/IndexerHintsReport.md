<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# About Indexer Hints

OSDU Data Definitions decorates arrays of objects with hints to the (Elastic) indexer. The hints refer to Elastic terminology. Further documentation is available via the following links:
* **object** (which is also the default), see [Elastic documentation for `object`](https://www.elastic.co/guide/en/elasticsearch/reference/master/object.html#object)
* **flattened**, see [Elastic documentation for `flattened`](https://www.elastic.co/guide/en/elasticsearch/reference/master/flattened.html#flattened)
* **nested**, see [Elastic documentation for `nested`](https://www.elastic.co/guide/en/elasticsearch/reference/master/nested.html#nested)

# Indexer Hints per Kind


[Back to TOC](#TOC)

## Pseudo-Group-Type abstract

|Kind|Cumulative Name|Indexer Hint|Comment|
|----|----|----|----|
|&rarr; [osdu:wks:AbstractActivityParameter:1.0.0](abstract/AbstractActivityParameter.1.0.0.md)|Keys[]|object (default)|-|
|&rarr; [osdu:wks:AbstractActivityParameter:1.1.0](abstract/AbstractActivityParameter.1.1.0.md)|Keys[]|object (default)|-|
|&rarr; [osdu:wks:AbstractAnyCrsFeatureCollection:1.0.0](abstract/AbstractAnyCrsFeatureCollection.1.0.0.md)|features[]|object (default)|FeatureCollection-like structure indexed as GeoJSON|
|&rarr; [osdu:wks:AbstractAnyCrsFeatureCollection:1.0.0](abstract/AbstractAnyCrsFeatureCollection.1.0.0.md)|features[].geometry.geometries[]|object (default)|FeatureCollection-like structure indexed as GeoJSON|
|&rarr; [osdu:wks:AbstractAnyCrsFeatureCollection:1.1.0](abstract/AbstractAnyCrsFeatureCollection.1.1.0.md)|features[]|object (default)|FeatureCollection-like structure indexed as GeoJSON|
|&rarr; [osdu:wks:AbstractAnyCrsFeatureCollection:1.1.0](abstract/AbstractAnyCrsFeatureCollection.1.1.0.md)|features[].geometry.geometries[]|object (default)|FeatureCollection-like structure indexed as GeoJSON|
|&rarr; [osdu:wks:AbstractBinGrid:1.0.0](abstract/AbstractBinGrid.1.0.0.md)|ABCDBinGridLocalCoordinates[]|object (default)|-|
|&rarr; [osdu:wks:AbstractBinGrid:1.1.0](abstract/AbstractBinGrid.1.1.0.md)|ABCDBinGridLocalCoordinates[]|object (default)|Deprecated|
|&rarr; [osdu:wks:AbstractBusinessRule:1.0.0](abstract/AbstractBusinessRule.1.0.0.md)|DataRuleSets[]|nested|-|
|&rarr; [osdu:wks:AbstractBusinessRule:1.0.0](abstract/AbstractBusinessRule.1.0.0.md)|DataRules[]|nested|-|
|&rarr; [osdu:wks:AbstractColumnBasedTable:1.0.0](abstract/AbstractColumnBasedTable.1.0.0.md)|KeyColumns[]|nested|-|
|&rarr; [osdu:wks:AbstractColumnBasedTable:1.0.0](abstract/AbstractColumnBasedTable.1.0.0.md)|KeyColumns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:AbstractColumnBasedTable:1.0.0](abstract/AbstractColumnBasedTable.1.0.0.md)|Columns[]|nested|-|
|&rarr; [osdu:wks:AbstractColumnBasedTable:1.0.0](abstract/AbstractColumnBasedTable.1.0.0.md)|Columns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:AbstractColumnBasedTable:1.0.0](abstract/AbstractColumnBasedTable.1.0.0.md)|ColumnValues[]|object (default)|-|
|&rarr; [osdu:wks:AbstractColumnBasedTable:1.1.0](abstract/AbstractColumnBasedTable.1.1.0.md)|KeyColumns[]|nested|-|
|&rarr; [osdu:wks:AbstractColumnBasedTable:1.1.0](abstract/AbstractColumnBasedTable.1.1.0.md)|KeyColumns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:AbstractColumnBasedTable:1.1.0](abstract/AbstractColumnBasedTable.1.1.0.md)|Columns[]|nested|-|
|&rarr; [osdu:wks:AbstractColumnBasedTable:1.1.0](abstract/AbstractColumnBasedTable.1.1.0.md)|Columns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:AbstractColumnBasedTable:1.1.0](abstract/AbstractColumnBasedTable.1.1.0.md)|ColumnValues[]|object (default)|-|
|&rarr; [osdu:wks:AbstractColumnBasedTable:1.2.0](abstract/AbstractColumnBasedTable.1.2.0.md)|KeyColumns[]|nested|-|
|&rarr; [osdu:wks:AbstractColumnBasedTable:1.2.0](abstract/AbstractColumnBasedTable.1.2.0.md)|KeyColumns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:AbstractColumnBasedTable:1.2.0](abstract/AbstractColumnBasedTable.1.2.0.md)|Columns[]|nested|-|
|&rarr; [osdu:wks:AbstractColumnBasedTable:1.2.0](abstract/AbstractColumnBasedTable.1.2.0.md)|Columns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:AbstractColumnBasedTable:1.2.0](abstract/AbstractColumnBasedTable.1.2.0.md)|ColumnValues[]|object (default)|-|
|&rarr; [osdu:wks:AbstractColumnBasedTable:1.2.1](abstract/AbstractColumnBasedTable.1.2.1.md)|KeyColumns[]|nested|-|
|&rarr; [osdu:wks:AbstractColumnBasedTable:1.2.1](abstract/AbstractColumnBasedTable.1.2.1.md)|KeyColumns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:AbstractColumnBasedTable:1.2.1](abstract/AbstractColumnBasedTable.1.2.1.md)|Columns[]|nested|-|
|&rarr; [osdu:wks:AbstractColumnBasedTable:1.2.1](abstract/AbstractColumnBasedTable.1.2.1.md)|Columns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:AbstractColumnBasedTable:1.2.1](abstract/AbstractColumnBasedTable.1.2.1.md)|ColumnValues[]|object (default)|-|
|&rarr; [osdu:wks:AbstractDecisionQualityElement:1.0.0](abstract/AbstractDecisionQualityElement.1.0.0.md)|Remarks[]|flattened|-|
|&rarr; [osdu:wks:AbstractFacility:1.0.0](abstract/AbstractFacility.1.0.0.md)|FacilityOperators[]|nested|-|
|&rarr; [osdu:wks:AbstractFacility:1.0.0](abstract/AbstractFacility.1.0.0.md)|FacilityNameAliases[]|object (default)|Deprecated|
|&rarr; [osdu:wks:AbstractFacility:1.0.0](abstract/AbstractFacility.1.0.0.md)|FacilityStates[]|nested|-|
|&rarr; [osdu:wks:AbstractFacility:1.0.0](abstract/AbstractFacility.1.0.0.md)|FacilityEvents[]|nested|-|
|&rarr; [osdu:wks:AbstractFacility:1.0.0](abstract/AbstractFacility.1.0.0.md)|FacilitySpecifications[]|flattened|-|
|&rarr; [osdu:wks:AbstractFacility:1.1.0](abstract/AbstractFacility.1.1.0.md)|FacilityOperators[]|nested|-|
|&rarr; [osdu:wks:AbstractFacility:1.1.0](abstract/AbstractFacility.1.1.0.md)|FacilityNameAliases[]|object (default)|Deprecated|
|&rarr; [osdu:wks:AbstractFacility:1.1.0](abstract/AbstractFacility.1.1.0.md)|FacilityStates[]|nested|-|
|&rarr; [osdu:wks:AbstractFacility:1.1.0](abstract/AbstractFacility.1.1.0.md)|FacilityEvents[]|nested|-|
|&rarr; [osdu:wks:AbstractFacility:1.1.0](abstract/AbstractFacility.1.1.0.md)|FacilitySpecifications[]|flattened|-|
|&rarr; [osdu:wks:AbstractFeatureCollection:1.0.0](abstract/AbstractFeatureCollection.1.0.0.md)|features[]|object (default)|FeatureCollection-like structure indexed as GeoJSON|
|&rarr; [osdu:wks:AbstractFeatureCollection:1.0.0](abstract/AbstractFeatureCollection.1.0.0.md)|features[].geometry.geometries[]|object (default)|FeatureCollection-like structure indexed as GeoJSON|
|&rarr; [osdu:wks:AbstractFileCollection:1.0.0](abstract/AbstractFileCollection.1.0.0.md)|DatasetProperties.FileSourceInfos[]|object (default)|-|
|&rarr; [osdu:wks:AbstractFileCollection:1.0.1](abstract/AbstractFileCollection.1.0.1.md)|DatasetProperties.FileSourceInfos[]|object (default)|-|
|&rarr; [osdu:wks:AbstractGenericReservoirUnit:1.0.0](abstract/AbstractGenericReservoirUnit.1.0.0.md)|Status[]|object (default)|-|
|&rarr; [osdu:wks:AbstractGenericReservoirUnit:1.1.0](abstract/AbstractGenericReservoirUnit.1.1.0.md)|Status[]|object (default)|-|
|&rarr; [osdu:wks:AbstractGenericReservoirUnit:2.0.0](abstract/AbstractGenericReservoirUnit.2.0.0.md)|Remarks[]|flattened|-|
|&rarr; [osdu:wks:AbstractGenericReservoirUnit:2.0.0](abstract/AbstractGenericReservoirUnit.2.0.0.md)|LifeCycleStatuses[]|nested|-|
|&rarr; [osdu:wks:AbstractGeoJson.PropertiesBinGridCorners:1.0.0](abstract/AbstractGeoJson.PropertiesBinGridCorners.1.0.0.md)|PointProperties[]|object (default)|-|
|&rarr; [osdu:wks:AbstractGeoJson.PropertiesSeismic2DLineNavigation:1.0.0](abstract/AbstractGeoJson.PropertiesSeismic2DLineNavigation.1.0.0.md)|LineStringProperties[]|object (default)|-|
|&rarr; [osdu:wks:AbstractGridRepresentation:1.0.0](abstract/AbstractGridRepresentation.1.0.0.md)|IndexableElementCount[]|object (default)|-|
|&rarr; [osdu:wks:AbstractMaster:1.0.0](abstract/AbstractMaster.1.0.0.md)|NameAliases[]|nested|-|
|&rarr; [osdu:wks:AbstractMaster:1.0.0](abstract/AbstractMaster.1.0.0.md)|GeoContexts[]|nested|-|
|&rarr; [osdu:wks:AbstractMaster:1.1.0](abstract/AbstractMaster.1.1.0.md)|NameAliases[]|nested|-|
|&rarr; [osdu:wks:AbstractMaster:1.1.0](abstract/AbstractMaster.1.1.0.md)|GeoContexts[]|nested|-|
|&rarr; [osdu:wks:AbstractMaster:1.2.0](abstract/AbstractMaster.1.2.0.md)|NameAliases[]|nested|-|
|&rarr; [osdu:wks:AbstractMaster:1.2.0](abstract/AbstractMaster.1.2.0.md)|GeoContexts[]|nested|-|
|&rarr; [osdu:wks:AbstractMaster:1.2.0](abstract/AbstractMaster.1.2.0.md)|TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:AbstractMaster:1.2.0](abstract/AbstractMaster.1.2.0.md)|TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:AbstractMaster:1.2.0](abstract/AbstractMaster.1.2.0.md)|TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:AbstractMaster:1.2.0](abstract/AbstractMaster.1.2.0.md)|TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:AbstractPersistableReference:1.0.0](abstract/AbstractPersistableReference.1.0.0.md)|compoundCT.cts[]|object (default)|-|
|&rarr; [osdu:wks:AbstractPersistableReference:1.0.0](abstract/AbstractPersistableReference.1.0.0.md)|horzEarlyBoundCRS.compoundCT.cts[]|object (default)|-|
|&rarr; [osdu:wks:AbstractPersistableReference:1.0.0](abstract/AbstractPersistableReference.1.0.0.md)|vertEarlyBoundCRS.compoundCT.cts[]|object (default)|-|
|&rarr; [osdu:wks:AbstractProject:1.0.0](abstract/AbstractProject.1.0.0.md)|ProjectNames[]|object (default)|Deprecated|
|&rarr; [osdu:wks:AbstractProject:1.0.0](abstract/AbstractProject.1.0.0.md)|FundsAuthorizations[]|nested|-|
|&rarr; [osdu:wks:AbstractProject:1.0.0](abstract/AbstractProject.1.0.0.md)|Contractors[]|nested|-|
|&rarr; [osdu:wks:AbstractProject:1.0.0](abstract/AbstractProject.1.0.0.md)|Personnel[]|flattened|-|
|&rarr; [osdu:wks:AbstractProject:1.0.0](abstract/AbstractProject.1.0.0.md)|ProjectSpecifications[]|flattened|-|
|&rarr; [osdu:wks:AbstractProject:1.0.0](abstract/AbstractProject.1.0.0.md)|ProjectStates[]|flattened|-|
|&rarr; [osdu:wks:AbstractProjectActivity:1.0.0](abstract/AbstractProjectActivity.1.0.0.md)|Parameters[]|nested|-|
|&rarr; [osdu:wks:AbstractProjectActivity:1.0.0](abstract/AbstractProjectActivity.1.0.0.md)|Parameters[].Keys[]|object (default)|-|
|&rarr; [osdu:wks:AbstractProjectActivity:1.1.0](abstract/AbstractProjectActivity.1.1.0.md)|Parameters[]|nested|-|
|&rarr; [osdu:wks:AbstractProjectActivity:1.1.0](abstract/AbstractProjectActivity.1.1.0.md)|Parameters[].Keys[]|object (default)|-|
|&rarr; [osdu:wks:AbstractProjectActivity:1.1.0](abstract/AbstractProjectActivity.1.1.0.md)|ActivityStates[]|flattened|-|
|&rarr; [osdu:wks:AbstractProjectActivity:1.2.0](abstract/AbstractProjectActivity.1.2.0.md)|Parameters[]|nested|-|
|&rarr; [osdu:wks:AbstractProjectActivity:1.2.0](abstract/AbstractProjectActivity.1.2.0.md)|Parameters[].Keys[]|object (default)|-|
|&rarr; [osdu:wks:AbstractProjectActivity:1.2.0](abstract/AbstractProjectActivity.1.2.0.md)|ActivityStates[]|flattened|-|
|&rarr; [osdu:wks:AbstractProppantAgent:1.0.0](abstract/AbstractProppantAgent.1.0.0.md)|ISO13503_2Properties[]|object (default)|-|
|&rarr; [osdu:wks:AbstractProppantAgent:1.0.0](abstract/AbstractProppantAgent.1.0.0.md)|ISO13503_2Properties[].CrushTestData[]|object (default)|-|
|&rarr; [osdu:wks:AbstractProppantAgent:1.0.0](abstract/AbstractProppantAgent.1.0.0.md)|ISO13503_2Properties[].SieveAnalysisData[]|object (default)|-|
|&rarr; [osdu:wks:AbstractProppantAgent:1.0.0](abstract/AbstractProppantAgent.1.0.0.md)|ISO13503_5Point[]|object (default)|-|
|&rarr; [osdu:wks:AbstractReferencePropertyType:1.1.0](abstract/AbstractReferencePropertyType.1.1.0.md)|FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:AbstractReferencePropertyType:1.2.0](abstract/AbstractReferencePropertyType.1.2.0.md)|FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:AbstractReferencePropertyType:1.2.1](abstract/AbstractReferencePropertyType.1.2.1.md)|FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:AbstractReferencePropertyType:1.2.2](abstract/AbstractReferencePropertyType.1.2.2.md)|FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:AbstractReferenceType:1.0.0](abstract/AbstractReferenceType.1.0.0.md)|NameAlias[]|nested|-|
|&rarr; [osdu:wks:AbstractRepresentation:1.0.0](abstract/AbstractRepresentation.1.0.0.md)|IndexableElementCount[]|object (default)|-|
|&rarr; [osdu:wks:AbstractTechnicalAssurance:1.0.0](abstract/AbstractTechnicalAssurance.1.0.0.md)|Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:AbstractTechnicalAssurance:1.0.0](abstract/AbstractTechnicalAssurance.1.0.0.md)|AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:AbstractTechnicalAssurance:1.0.0](abstract/AbstractTechnicalAssurance.1.0.0.md)|UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:AbstractTechnicalAssurance:1.1.0](abstract/AbstractTechnicalAssurance.1.1.0.md)|Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:AbstractTechnicalAssurance:1.1.0](abstract/AbstractTechnicalAssurance.1.1.0.md)|AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:AbstractTechnicalAssurance:1.1.0](abstract/AbstractTechnicalAssurance.1.1.0.md)|UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:AbstractTechnicalAssurance:1.2.0](abstract/AbstractTechnicalAssurance.1.2.0.md)|Reviewers[]|flattened|-|
|&rarr; [osdu:wks:AbstractTechnicalAssurance:1.2.0](abstract/AbstractTechnicalAssurance.1.2.0.md)|AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:AbstractTechnicalAssurance:1.2.0](abstract/AbstractTechnicalAssurance.1.2.0.md)|UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:AbstractTrigger:1.0.0](abstract/AbstractTrigger.1.0.0.md)|Remarks[]|flattened|-|
|&rarr; [osdu:wks:AbstractTubularComponentMotor:1.0.0](abstract/AbstractTubularComponentMotor.1.0.0.md)|PressureLossCurve[]|object (default)|-|
|&rarr; [osdu:wks:AbstractTubularComponentMWDTool:1.0.0](abstract/AbstractTubularComponentMWDTool.1.0.0.md)|PressureLossCurve[]|object (default)|-|
|&rarr; [osdu:wks:AbstractTubularComponentRSS:1.0.0](abstract/AbstractTubularComponentRSS.1.0.0.md)|PressureLossCurve[]|object (default)|-|
|&rarr; [osdu:wks:AbstractVectorHeaderMapping:1.0.0](abstract/AbstractVectorHeaderMapping.1.0.0.md)|VectorHeaderMapping[]|object (default)|-|
|&rarr; [osdu:wks:AbstractVectorHeaderMapping:1.1.0](abstract/AbstractVectorHeaderMapping.1.1.0.md)|VectorHeaderMapping[]|object (default)|-|
|&rarr; [osdu:wks:AbstractVectorHeaderMapping:1.1.0](abstract/AbstractVectorHeaderMapping.1.1.0.md)|TraceHeaderOverrides[]|object (default)|-|
|&rarr; [osdu:wks:AbstractVectorHeaderMapping:1.1.0](abstract/AbstractVectorHeaderMapping.1.1.0.md)|TraceHeaderOverrides[].OverrideByExpressions[]|object (default)|-|
|&rarr; [osdu:wks:AbstractVectorHeaderMapping:1.1.0](abstract/AbstractVectorHeaderMapping.1.1.0.md)|BinaryHeaderOverrides[]|object (default)|-|
|&rarr; [osdu:wks:AbstractWorkProductComponent:1.0.0](abstract/AbstractWorkProductComponent.1.0.0.md)|GeoContexts[]|nested|-|
|&rarr; [osdu:wks:AbstractWorkProductComponent:1.0.0](abstract/AbstractWorkProductComponent.1.0.0.md)|LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:AbstractWorkProductComponent:1.1.0](abstract/AbstractWorkProductComponent.1.1.0.md)|GeoContexts[]|nested|-|
|&rarr; [osdu:wks:AbstractWorkProductComponent:1.1.0](abstract/AbstractWorkProductComponent.1.1.0.md)|LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:AbstractWPCActivity:1.0.0](abstract/AbstractWPCActivity.1.0.0.md)|Parameters[]|nested|-|
|&rarr; [osdu:wks:AbstractWPCActivity:1.0.0](abstract/AbstractWPCActivity.1.0.0.md)|Parameters[].Keys[]|object (default)|-|
|&rarr; [osdu:wks:AbstractWPCActivity:1.0.0](abstract/AbstractWPCActivity.1.0.0.md)|SoftwareSpecifications[]|flattened|-|
|&rarr; [osdu:wks:AbstractWPCActivity:1.1.0](abstract/AbstractWPCActivity.1.1.0.md)|Parameters[]|nested|-|
|&rarr; [osdu:wks:AbstractWPCActivity:1.1.0](abstract/AbstractWPCActivity.1.1.0.md)|Parameters[].Keys[]|object (default)|-|
|&rarr; [osdu:wks:AbstractWPCActivity:1.1.0](abstract/AbstractWPCActivity.1.1.0.md)|SoftwareSpecifications[]|flattened|-|
|&rarr; [osdu:wks:AbstractWPCActivity:1.1.0](abstract/AbstractWPCActivity.1.1.0.md)|ActivityStates[]|flattened|-|
|&rarr; [osdu:wks:AbstractWPCActivity:1.2.0](abstract/AbstractWPCActivity.1.2.0.md)|Parameters[]|nested|-|
|&rarr; [osdu:wks:AbstractWPCActivity:1.2.0](abstract/AbstractWPCActivity.1.2.0.md)|Parameters[].Keys[]|object (default)|-|
|&rarr; [osdu:wks:AbstractWPCActivity:1.2.0](abstract/AbstractWPCActivity.1.2.0.md)|SoftwareSpecifications[]|flattened|-|
|&rarr; [osdu:wks:AbstractWPCActivity:1.2.0](abstract/AbstractWPCActivity.1.2.0.md)|ActivityStates[]|flattened|-|
|&rarr; [osdu:wks:AbstractWPCActivity:1.2.1](abstract/AbstractWPCActivity.1.2.1.md)|Parameters[]|nested|-|
|&rarr; [osdu:wks:AbstractWPCActivity:1.2.1](abstract/AbstractWPCActivity.1.2.1.md)|Parameters[].Keys[]|object (default)|-|
|&rarr; [osdu:wks:AbstractWPCActivity:1.2.1](abstract/AbstractWPCActivity.1.2.1.md)|SoftwareSpecifications[]|flattened|-|
|&rarr; [osdu:wks:AbstractWPCActivity:1.2.1](abstract/AbstractWPCActivity.1.2.1.md)|ActivityStates[]|flattened|-|
|&rarr; [osdu:wks:AbstractWPCGroupType:1.0.0](abstract/AbstractWPCGroupType.1.0.0.md)|Artefacts[]|flattened|-|
|&rarr; [osdu:wks:AbstractWPCGroupType:1.0.0](abstract/AbstractWPCGroupType.1.0.0.md)|TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:AbstractWPCGroupType:1.0.0](abstract/AbstractWPCGroupType.1.0.0.md)|TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:AbstractWPCGroupType:1.0.0](abstract/AbstractWPCGroupType.1.0.0.md)|TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:AbstractWPCGroupType:1.0.0](abstract/AbstractWPCGroupType.1.0.0.md)|TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:AbstractWPCGroupType:1.1.0](abstract/AbstractWPCGroupType.1.1.0.md)|Artefacts[]|flattened|-|
|&rarr; [osdu:wks:AbstractWPCGroupType:1.1.0](abstract/AbstractWPCGroupType.1.1.0.md)|TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:AbstractWPCGroupType:1.1.0](abstract/AbstractWPCGroupType.1.1.0.md)|TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:AbstractWPCGroupType:1.1.0](abstract/AbstractWPCGroupType.1.1.0.md)|TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:AbstractWPCGroupType:1.1.0](abstract/AbstractWPCGroupType.1.1.0.md)|TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:AbstractWPCGroupType:1.1.0](abstract/AbstractWPCGroupType.1.1.0.md)|NameAliases[]|nested|-|
|&rarr; [osdu:wks:AbstractWPCGroupType:1.2.0](abstract/AbstractWPCGroupType.1.2.0.md)|Artefacts[]|flattened|-|
|&rarr; [osdu:wks:AbstractWPCGroupType:1.2.0](abstract/AbstractWPCGroupType.1.2.0.md)|TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:AbstractWPCGroupType:1.2.0](abstract/AbstractWPCGroupType.1.2.0.md)|TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:AbstractWPCGroupType:1.2.0](abstract/AbstractWPCGroupType.1.2.0.md)|TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:AbstractWPCGroupType:1.2.0](abstract/AbstractWPCGroupType.1.2.0.md)|TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:AbstractWPCGroupType:1.2.0](abstract/AbstractWPCGroupType.1.2.0.md)|NameAliases[]|nested|-|

[Back to TOC](#TOC)

## Pseudo-Group-Type content

|Kind|Cumulative Name|Indexer Hint|Comment|
|----|----|----|----|
|&rarr; [osdu:wks:content--DdmsFootprint:1.0.0](content/DdmsFootprint.1.0.0.md)|CoveredItems[]|object (default)|-|
|&rarr; [osdu:wks:content--DdmsFootprint:1.0.0](content/DdmsFootprint.1.0.0.md)|AuthorityToContentTypes[]|object (default)|-|
|&rarr; [osdu:wks:content--DdmsFootprint:1.0.0](content/DdmsFootprint.1.0.0.md)|AuthorityToContentTypes[].ContentTypeURLs[]|object (default)|-|
|&rarr; [osdu:wks:content--SeismicHistogram:1.0.0](content/SeismicHistogram.1.0.0.md)|Histograms[]|object (default)|-|
|&rarr; [osdu:wks:content--SeismicTraceNavigation:1.0.0](content/SeismicTraceNavigation.1.0.0.md)|LineSegments[]|object (default)|-|

[Back to TOC](#TOC)

## Group-Type dataset

|Kind|Cumulative Name|Indexer Hint|Comment|
|----|----|----|----|
|&rarr; [osdu:wks:dataset--File.CompressedVectorHeaders:1.0.0](dataset/File.CompressedVectorHeaders.1.0.0.md)|data.VectorHeaderMapping[]|object (default)|-|
|&rarr; [osdu:wks:dataset--File.CompressedVectorHeaders:1.1.0](dataset/File.CompressedVectorHeaders.1.1.0.md)|data.VectorHeaderMapping[]|object (default)|-|
|&rarr; [osdu:wks:dataset--File.CompressedVectorHeaders:1.1.0](dataset/File.CompressedVectorHeaders.1.1.0.md)|data.TraceHeaderOverrides[]|object (default)|-|
|&rarr; [osdu:wks:dataset--File.CompressedVectorHeaders:1.1.0](dataset/File.CompressedVectorHeaders.1.1.0.md)|data.TraceHeaderOverrides[].OverrideByExpressions[]|object (default)|-|
|&rarr; [osdu:wks:dataset--File.CompressedVectorHeaders:1.1.0](dataset/File.CompressedVectorHeaders.1.1.0.md)|data.BinaryHeaderOverrides[]|object (default)|-|
|&rarr; [osdu:wks:dataset--File.TabularData:1.0.0](dataset/File.TabularData.1.0.0.md)|data.KeyColumns[]|object (default)|-|
|&rarr; [osdu:wks:dataset--File.TabularData:1.0.0](dataset/File.TabularData.1.0.0.md)|data.KeyColumns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:dataset--File.TabularData:1.0.0](dataset/File.TabularData.1.0.0.md)|data.Columns[]|object (default)|-|
|&rarr; [osdu:wks:dataset--File.TabularData:1.0.0](dataset/File.TabularData.1.0.0.md)|data.Columns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:dataset--File.TabularData:1.0.0](dataset/File.TabularData.1.0.0.md)|data.ColumnSpecifications[]|object (default)|-|
|&rarr; [osdu:wks:dataset--FileCollection.Bluware.OpenVDS:1.0.0](dataset/FileCollection.Bluware.OpenVDS.1.0.0.md)|data.DatasetProperties.FileSourceInfos[]|object (default)|-|
|&rarr; [osdu:wks:dataset--FileCollection.Bluware.OpenVDS:1.1.0](dataset/FileCollection.Bluware.OpenVDS.1.1.0.md)|data.DatasetProperties.FileSourceInfos[]|object (default)|-|
|&rarr; [osdu:wks:dataset--FileCollection.Bluware.OpenVDS:1.2.0](dataset/FileCollection.Bluware.OpenVDS.1.2.0.md)|data.DatasetProperties.FileSourceInfos[]|object (default)|-|
|&rarr; [osdu:wks:dataset--FileCollection.EPC:1.0.0](dataset/FileCollection.EPC.1.0.0.md)|data.DatasetProperties.EPCExternalParts[]|nested|-|
|&rarr; [osdu:wks:dataset--FileCollection.EPC:1.0.1](dataset/FileCollection.EPC.1.0.1.md)|data.DatasetProperties.EPCExternalParts[]|nested|-|
|&rarr; [osdu:wks:dataset--FileCollection.EPC:1.0.2](dataset/FileCollection.EPC.1.0.2.md)|data.DatasetProperties.EPCExternalParts[]|nested|-|
|&rarr; [osdu:wks:dataset--FileCollection.Esri.Shape:1.0.0](dataset/FileCollection.Esri.Shape.1.0.0.md)|data.DatasetProperties.FileSourceInfos[]|object (default)|-|
|&rarr; [osdu:wks:dataset--FileCollection.Esri.Shape:1.1.0](dataset/FileCollection.Esri.Shape.1.1.0.md)|data.DatasetProperties.FileSourceInfos[]|object (default)|-|
|&rarr; [osdu:wks:dataset--FileCollection.Generic:1.0.0](dataset/FileCollection.Generic.1.0.0.md)|data.DatasetProperties.FileSourceInfos[]|object (default)|-|
|&rarr; [osdu:wks:dataset--FileCollection.Generic:1.1.0](dataset/FileCollection.Generic.1.1.0.md)|data.DatasetProperties.FileSourceInfos[]|object (default)|-|
|&rarr; [osdu:wks:dataset--FileCollection.SEGA:1.0.0](dataset/FileCollection.SEGA.1.0.0.md)|data.DatasetProperties.FileSourceInfos[]|object (default)|-|
|&rarr; [osdu:wks:dataset--FileCollection.SEGA:1.0.0](dataset/FileCollection.SEGA.1.0.0.md)|data.VectorHeaderMapping[]|object (default)|-|
|&rarr; [osdu:wks:dataset--FileCollection.SEGA:1.1.0](dataset/FileCollection.SEGA.1.1.0.md)|data.DatasetProperties.FileSourceInfos[]|object (default)|-|
|&rarr; [osdu:wks:dataset--FileCollection.SEGA:1.1.0](dataset/FileCollection.SEGA.1.1.0.md)|data.VectorHeaderMapping[]|object (default)|-|
|&rarr; [osdu:wks:dataset--FileCollection.SEGA:1.1.0](dataset/FileCollection.SEGA.1.1.0.md)|data.TraceHeaderOverrides[]|object (default)|-|
|&rarr; [osdu:wks:dataset--FileCollection.SEGA:1.1.0](dataset/FileCollection.SEGA.1.1.0.md)|data.TraceHeaderOverrides[].OverrideByExpressions[]|object (default)|-|
|&rarr; [osdu:wks:dataset--FileCollection.SEGA:1.1.0](dataset/FileCollection.SEGA.1.1.0.md)|data.BinaryHeaderOverrides[]|object (default)|-|
|&rarr; [osdu:wks:dataset--FileCollection.SEGB:1.0.0](dataset/FileCollection.SEGB.1.0.0.md)|data.DatasetProperties.FileSourceInfos[]|object (default)|-|
|&rarr; [osdu:wks:dataset--FileCollection.SEGB:1.0.0](dataset/FileCollection.SEGB.1.0.0.md)|data.VectorHeaderMapping[]|object (default)|-|
|&rarr; [osdu:wks:dataset--FileCollection.SEGB:1.1.0](dataset/FileCollection.SEGB.1.1.0.md)|data.DatasetProperties.FileSourceInfos[]|object (default)|-|
|&rarr; [osdu:wks:dataset--FileCollection.SEGB:1.1.0](dataset/FileCollection.SEGB.1.1.0.md)|data.VectorHeaderMapping[]|object (default)|-|
|&rarr; [osdu:wks:dataset--FileCollection.SEGB:1.1.0](dataset/FileCollection.SEGB.1.1.0.md)|data.TraceHeaderOverrides[]|object (default)|-|
|&rarr; [osdu:wks:dataset--FileCollection.SEGB:1.1.0](dataset/FileCollection.SEGB.1.1.0.md)|data.TraceHeaderOverrides[].OverrideByExpressions[]|object (default)|-|
|&rarr; [osdu:wks:dataset--FileCollection.SEGB:1.1.0](dataset/FileCollection.SEGB.1.1.0.md)|data.BinaryHeaderOverrides[]|object (default)|-|
|&rarr; [osdu:wks:dataset--FileCollection.SEGD:1.0.0](dataset/FileCollection.SEGD.1.0.0.md)|data.DatasetProperties.FileSourceInfos[]|object (default)|-|
|&rarr; [osdu:wks:dataset--FileCollection.SEGD:1.0.0](dataset/FileCollection.SEGD.1.0.0.md)|data.VectorHeaderMapping[]|object (default)|-|
|&rarr; [osdu:wks:dataset--FileCollection.SEGD:1.1.0](dataset/FileCollection.SEGD.1.1.0.md)|data.DatasetProperties.FileSourceInfos[]|object (default)|-|
|&rarr; [osdu:wks:dataset--FileCollection.SEGD:1.1.0](dataset/FileCollection.SEGD.1.1.0.md)|data.VectorHeaderMapping[]|object (default)|-|
|&rarr; [osdu:wks:dataset--FileCollection.SEGD:1.2.0](dataset/FileCollection.SEGD.1.2.0.md)|data.DatasetProperties.FileSourceInfos[]|object (default)|-|
|&rarr; [osdu:wks:dataset--FileCollection.SEGD:1.2.0](dataset/FileCollection.SEGD.1.2.0.md)|data.VectorHeaderMapping[]|object (default)|-|
|&rarr; [osdu:wks:dataset--FileCollection.SEGD:1.2.0](dataset/FileCollection.SEGD.1.2.0.md)|data.TraceHeaderOverrides[]|object (default)|-|
|&rarr; [osdu:wks:dataset--FileCollection.SEGD:1.2.0](dataset/FileCollection.SEGD.1.2.0.md)|data.TraceHeaderOverrides[].OverrideByExpressions[]|object (default)|-|
|&rarr; [osdu:wks:dataset--FileCollection.SEGD:1.2.0](dataset/FileCollection.SEGD.1.2.0.md)|data.BinaryHeaderOverrides[]|object (default)|-|
|&rarr; [osdu:wks:dataset--FileCollection.SEGY:1.0.0](dataset/FileCollection.SEGY.1.0.0.md)|data.DatasetProperties.FileSourceInfos[]|object (default)|-|
|&rarr; [osdu:wks:dataset--FileCollection.SEGY:1.0.0](dataset/FileCollection.SEGY.1.0.0.md)|data.VectorHeaderMapping[]|object (default)|-|
|&rarr; [osdu:wks:dataset--FileCollection.SEGY:1.1.0](dataset/FileCollection.SEGY.1.1.0.md)|data.DatasetProperties.FileSourceInfos[]|object (default)|-|
|&rarr; [osdu:wks:dataset--FileCollection.SEGY:1.1.0](dataset/FileCollection.SEGY.1.1.0.md)|data.VectorHeaderMapping[]|object (default)|-|
|&rarr; [osdu:wks:dataset--FileCollection.SEGY:1.2.0](dataset/FileCollection.SEGY.1.2.0.md)|data.DatasetProperties.FileSourceInfos[]|object (default)|-|
|&rarr; [osdu:wks:dataset--FileCollection.SEGY:1.2.0](dataset/FileCollection.SEGY.1.2.0.md)|data.VectorHeaderMapping[]|object (default)|-|
|&rarr; [osdu:wks:dataset--FileCollection.SEGY:1.2.0](dataset/FileCollection.SEGY.1.2.0.md)|data.TraceHeaderOverrides[]|object (default)|-|
|&rarr; [osdu:wks:dataset--FileCollection.SEGY:1.2.0](dataset/FileCollection.SEGY.1.2.0.md)|data.TraceHeaderOverrides[].OverrideByExpressions[]|object (default)|-|
|&rarr; [osdu:wks:dataset--FileCollection.SEGY:1.2.0](dataset/FileCollection.SEGY.1.2.0.md)|data.BinaryHeaderOverrides[]|object (default)|-|
|&rarr; [osdu:wks:dataset--FileCollection.SEGY:1.3.0](dataset/FileCollection.SEGY.1.3.0.md)|data.DatasetProperties.FileSourceInfos[]|object (default)|-|
|&rarr; [osdu:wks:dataset--FileCollection.SEGY:1.3.0](dataset/FileCollection.SEGY.1.3.0.md)|data.VectorHeaderMapping[]|object (default)|-|
|&rarr; [osdu:wks:dataset--FileCollection.SEGY:1.3.0](dataset/FileCollection.SEGY.1.3.0.md)|data.TraceHeaderOverrides[]|object (default)|-|
|&rarr; [osdu:wks:dataset--FileCollection.SEGY:1.3.0](dataset/FileCollection.SEGY.1.3.0.md)|data.TraceHeaderOverrides[].OverrideByExpressions[]|object (default)|-|
|&rarr; [osdu:wks:dataset--FileCollection.SEGY:1.3.0](dataset/FileCollection.SEGY.1.3.0.md)|data.BinaryHeaderOverrides[]|object (default)|-|
|&rarr; [osdu:wks:dataset--FileCollection.Slb.OpenZGY:1.0.0](dataset/FileCollection.Slb.OpenZGY.1.0.0.md)|data.DatasetProperties.FileSourceInfos[]|object (default)|-|
|&rarr; [osdu:wks:dataset--FileCollection.Slb.OpenZGY:1.1.0](dataset/FileCollection.Slb.OpenZGY.1.1.0.md)|data.DatasetProperties.FileSourceInfos[]|object (default)|-|
|&rarr; [osdu:wks:dataset--FileCollection.Slb.OpenZGY:1.2.0](dataset/FileCollection.Slb.OpenZGY.1.2.0.md)|data.DatasetProperties.FileSourceInfos[]|object (default)|-|
|&rarr; [osdu:wks:dataset--FileCollection.TGS.MDIO:1.0.0](dataset/FileCollection.TGS.MDIO.1.0.0.md)|data.DatasetProperties.FileSourceInfos[]|object (default)|-|
|&rarr; [osdu:wks:dataset--PhysicalMedia:1.0.0](dataset/PhysicalMedia.1.0.0.md)|data.DatasetProperties.PreviousStorageLocations[]|object (default)|-|
|&rarr; [osdu:wks:dataset--PhysicalMedia:1.0.0](dataset/PhysicalMedia.1.0.0.md)|data.DatasetProperties.NameAliases[]|nested|-|
|&rarr; [osdu:wks:dataset--PhysicalMedia:1.0.1](dataset/PhysicalMedia.1.0.1.md)|data.DatasetProperties.PreviousStorageLocations[]|object (default)|-|
|&rarr; [osdu:wks:dataset--PhysicalMedia:1.0.1](dataset/PhysicalMedia.1.0.1.md)|data.DatasetProperties.NameAliases[]|nested|-|

[Back to TOC](#TOC)

## Pseudo-Group-Type manifest

|Kind|Cumulative Name|Indexer Hint|Comment|
|----|----|----|----|
|&rarr; [osdu:wks:Manifest:1.0.0](manifest/Manifest.1.0.0.md)|ReferenceData[]|object (default)|Not persisted, thus not indexed|
|&rarr; [osdu:wks:Manifest:1.0.0](manifest/Manifest.1.0.0.md)|ReferenceData[].data.NameAlias[]|nested|Not persisted, thus not indexed|
|&rarr; [osdu:wks:Manifest:1.0.0](manifest/Manifest.1.0.0.md)|MasterData[]|object (default)|Not persisted, thus not indexed|
|&rarr; [osdu:wks:Manifest:1.0.0](manifest/Manifest.1.0.0.md)|MasterData[].data.NameAliases[]|nested|Not persisted, thus not indexed|
|&rarr; [osdu:wks:Manifest:1.0.0](manifest/Manifest.1.0.0.md)|MasterData[].data.GeoContexts[]|nested|Not persisted, thus not indexed|
|&rarr; [osdu:wks:Manifest:1.0.0](manifest/Manifest.1.0.0.md)|Data.WorkProduct.data.Artefacts[]|flattened|Not persisted, thus not indexed|
|&rarr; [osdu:wks:Manifest:1.0.0](manifest/Manifest.1.0.0.md)|Data.WorkProduct.data.TechnicalAssurances[]|nested|Not persisted, thus not indexed|
|&rarr; [osdu:wks:Manifest:1.0.0](manifest/Manifest.1.0.0.md)|Data.WorkProduct.data.TechnicalAssurances[].Reviewers[]|object (default)|Not persisted, thus not indexed|
|&rarr; [osdu:wks:Manifest:1.0.0](manifest/Manifest.1.0.0.md)|Data.WorkProduct.data.TechnicalAssurances[].AcceptableUsage[]|flattened|Not persisted, thus not indexed|
|&rarr; [osdu:wks:Manifest:1.0.0](manifest/Manifest.1.0.0.md)|Data.WorkProduct.data.TechnicalAssurances[].UnacceptableUsage[]|flattened|Not persisted, thus not indexed|
|&rarr; [osdu:wks:Manifest:1.0.0](manifest/Manifest.1.0.0.md)|Data.WorkProduct.data.GeoContexts[]|nested|Not persisted, thus not indexed|
|&rarr; [osdu:wks:Manifest:1.0.0](manifest/Manifest.1.0.0.md)|Data.WorkProduct.data.LineageAssertions[]|flattened|Not persisted, thus not indexed|
|&rarr; [osdu:wks:Manifest:1.0.0](manifest/Manifest.1.0.0.md)|Data.WorkProductComponents[]|object (default)|Not persisted, thus not indexed|
|&rarr; [osdu:wks:Manifest:1.0.0](manifest/Manifest.1.0.0.md)|Data.WorkProductComponents[].data.Artefacts[]|flattened|Not persisted, thus not indexed|
|&rarr; [osdu:wks:Manifest:1.0.0](manifest/Manifest.1.0.0.md)|Data.WorkProductComponents[].data.TechnicalAssurances[]|nested|Not persisted, thus not indexed|
|&rarr; [osdu:wks:Manifest:1.0.0](manifest/Manifest.1.0.0.md)|Data.WorkProductComponents[].data.TechnicalAssurances[].Reviewers[]|object (default)|Not persisted, thus not indexed|
|&rarr; [osdu:wks:Manifest:1.0.0](manifest/Manifest.1.0.0.md)|Data.WorkProductComponents[].data.TechnicalAssurances[].AcceptableUsage[]|flattened|Not persisted, thus not indexed|
|&rarr; [osdu:wks:Manifest:1.0.0](manifest/Manifest.1.0.0.md)|Data.WorkProductComponents[].data.TechnicalAssurances[].UnacceptableUsage[]|flattened|Not persisted, thus not indexed|
|&rarr; [osdu:wks:Manifest:1.0.0](manifest/Manifest.1.0.0.md)|Data.WorkProductComponents[].data.GeoContexts[]|nested|Not persisted, thus not indexed|
|&rarr; [osdu:wks:Manifest:1.0.0](manifest/Manifest.1.0.0.md)|Data.WorkProductComponents[].data.LineageAssertions[]|flattened|Not persisted, thus not indexed|
|&rarr; [osdu:wks:Manifest:1.0.0](manifest/Manifest.1.0.0.md)|Data.Datasets[]|object (default)|Not persisted, thus not indexed|

[Back to TOC](#TOC)

## Group-Type master-data

|Kind|Cumulative Name|Indexer Hint|Comment|
|----|----|----|----|
|&rarr; [osdu:wks:master-data--ActivityPlan:1.0.0](master-data/ActivityPlan.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--ActivityPlan:1.0.0](master-data/ActivityPlan.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--ActivityPlan:1.0.0](master-data/ActivityPlan.1.0.0.md)|data.ProjectNames[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--ActivityPlan:1.0.0](master-data/ActivityPlan.1.0.0.md)|data.FundsAuthorizations[]|nested|-|
|&rarr; [osdu:wks:master-data--ActivityPlan:1.0.0](master-data/ActivityPlan.1.0.0.md)|data.Contractors[]|nested|-|
|&rarr; [osdu:wks:master-data--ActivityPlan:1.0.0](master-data/ActivityPlan.1.0.0.md)|data.Personnel[]|flattened|-|
|&rarr; [osdu:wks:master-data--ActivityPlan:1.0.0](master-data/ActivityPlan.1.0.0.md)|data.ProjectSpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--ActivityPlan:1.0.0](master-data/ActivityPlan.1.0.0.md)|data.ProjectStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--ActivityPlan:1.0.0](master-data/ActivityPlan.1.0.0.md)|data.WellPlanningActivities[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ActivityPlan:1.0.0](master-data/ActivityPlan.1.0.0.md)|data.WellPlanningActivities[].ProductiveTimeStatistics[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ActivityPlan:1.0.0](master-data/ActivityPlan.1.0.0.md)|data.WellPlanningActivities[].NonProductiveTimeStatistics[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ActivityPlan:1.0.0](master-data/ActivityPlan.1.0.0.md)|data.WellPlanningActivities[].RateOfPenetrationStatistics[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ActivityPlan:1.1.0](master-data/ActivityPlan.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--ActivityPlan:1.1.0](master-data/ActivityPlan.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--ActivityPlan:1.1.0](master-data/ActivityPlan.1.1.0.md)|data.ProjectNames[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--ActivityPlan:1.1.0](master-data/ActivityPlan.1.1.0.md)|data.FundsAuthorizations[]|nested|-|
|&rarr; [osdu:wks:master-data--ActivityPlan:1.1.0](master-data/ActivityPlan.1.1.0.md)|data.Contractors[]|nested|-|
|&rarr; [osdu:wks:master-data--ActivityPlan:1.1.0](master-data/ActivityPlan.1.1.0.md)|data.Personnel[]|flattened|-|
|&rarr; [osdu:wks:master-data--ActivityPlan:1.1.0](master-data/ActivityPlan.1.1.0.md)|data.ProjectSpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--ActivityPlan:1.1.0](master-data/ActivityPlan.1.1.0.md)|data.ProjectStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--ActivityPlan:1.1.0](master-data/ActivityPlan.1.1.0.md)|data.WellPlanningActivities[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ActivityPlan:1.1.0](master-data/ActivityPlan.1.1.0.md)|data.WellPlanningActivities[].ProductiveTimeStatistics[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ActivityPlan:1.1.0](master-data/ActivityPlan.1.1.0.md)|data.WellPlanningActivities[].NonProductiveTimeStatistics[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ActivityPlan:1.1.0](master-data/ActivityPlan.1.1.0.md)|data.WellPlanningActivities[].RateOfPenetrationStatistics[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ActivityPlan:1.2.0](master-data/ActivityPlan.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--ActivityPlan:1.2.0](master-data/ActivityPlan.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--ActivityPlan:1.2.0](master-data/ActivityPlan.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--ActivityPlan:1.2.0](master-data/ActivityPlan.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--ActivityPlan:1.2.0](master-data/ActivityPlan.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--ActivityPlan:1.2.0](master-data/ActivityPlan.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--ActivityPlan:1.2.0](master-data/ActivityPlan.1.2.0.md)|data.ProjectNames[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--ActivityPlan:1.2.0](master-data/ActivityPlan.1.2.0.md)|data.FundsAuthorizations[]|nested|-|
|&rarr; [osdu:wks:master-data--ActivityPlan:1.2.0](master-data/ActivityPlan.1.2.0.md)|data.Contractors[]|nested|-|
|&rarr; [osdu:wks:master-data--ActivityPlan:1.2.0](master-data/ActivityPlan.1.2.0.md)|data.Personnel[]|flattened|-|
|&rarr; [osdu:wks:master-data--ActivityPlan:1.2.0](master-data/ActivityPlan.1.2.0.md)|data.ProjectSpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--ActivityPlan:1.2.0](master-data/ActivityPlan.1.2.0.md)|data.ProjectStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--ActivityPlan:1.2.0](master-data/ActivityPlan.1.2.0.md)|data.WellPlanningActivities[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ActivityPlan:1.2.0](master-data/ActivityPlan.1.2.0.md)|data.WellPlanningActivities[].ProductiveTimeStatistics[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ActivityPlan:1.2.0](master-data/ActivityPlan.1.2.0.md)|data.WellPlanningActivities[].NonProductiveTimeStatistics[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ActivityPlan:1.2.0](master-data/ActivityPlan.1.2.0.md)|data.WellPlanningActivities[].RateOfPenetrationStatistics[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ActivityTemplate:1.0.0](master-data/ActivityTemplate.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--ActivityTemplate:1.0.0](master-data/ActivityTemplate.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--ActivityTemplate:1.0.0](master-data/ActivityTemplate.1.0.0.md)|data.Parameters[]|nested|-|
|&rarr; [osdu:wks:master-data--ActivityTemplate:1.0.0](master-data/ActivityTemplate.1.0.0.md)|data.Parameters[].DefaultValue.Keys[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ActivityTemplate:1.1.0](master-data/ActivityTemplate.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--ActivityTemplate:1.1.0](master-data/ActivityTemplate.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--ActivityTemplate:1.1.0](master-data/ActivityTemplate.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--ActivityTemplate:1.1.0](master-data/ActivityTemplate.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--ActivityTemplate:1.1.0](master-data/ActivityTemplate.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--ActivityTemplate:1.1.0](master-data/ActivityTemplate.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--ActivityTemplate:1.1.0](master-data/ActivityTemplate.1.1.0.md)|data.Parameters[]|nested|-|
|&rarr; [osdu:wks:master-data--ActivityTemplate:1.1.0](master-data/ActivityTemplate.1.1.0.md)|data.Parameters[].DefaultValue.Keys[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ActivityTemplateArc:1.0.0](master-data/ActivityTemplateArc.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--ActivityTemplateArc:1.0.0](master-data/ActivityTemplateArc.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--ActivityTemplateArc:1.0.0](master-data/ActivityTemplateArc.1.0.0.md)|data.OutputInputArcs[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ActivityTemplateArc:1.0.0](master-data/ActivityTemplateArc.1.0.0.md)|data.ActivityArcs[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ActivityTemplateArc:1.1.0](master-data/ActivityTemplateArc.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--ActivityTemplateArc:1.1.0](master-data/ActivityTemplateArc.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--ActivityTemplateArc:1.1.0](master-data/ActivityTemplateArc.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--ActivityTemplateArc:1.1.0](master-data/ActivityTemplateArc.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--ActivityTemplateArc:1.1.0](master-data/ActivityTemplateArc.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--ActivityTemplateArc:1.1.0](master-data/ActivityTemplateArc.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--ActivityTemplateArc:1.1.0](master-data/ActivityTemplateArc.1.1.0.md)|data.OutputInputArcs[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ActivityTemplateArc:1.1.0](master-data/ActivityTemplateArc.1.1.0.md)|data.ActivityArcs[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Agreement:1.0.0](master-data/Agreement.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--Agreement:1.0.0](master-data/Agreement.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--Agreement:1.0.0](master-data/Agreement.1.0.0.md)|data.Terms[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Agreement:1.0.0](master-data/Agreement.1.0.0.md)|data.RestrictedResources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Agreement:1.1.0](master-data/Agreement.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--Agreement:1.1.0](master-data/Agreement.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--Agreement:1.1.0](master-data/Agreement.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--Agreement:1.1.0](master-data/Agreement.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--Agreement:1.1.0](master-data/Agreement.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--Agreement:1.1.0](master-data/Agreement.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--Agreement:1.1.0](master-data/Agreement.1.1.0.md)|data.Terms[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Agreement:1.1.0](master-data/Agreement.1.1.0.md)|data.RestrictedResources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Basin:1.0.0](master-data/Basin.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--Basin:1.0.0](master-data/Basin.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--Basin:1.0.0](master-data/Basin.1.0.0.md)|data.BasinNameAliases[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--Basin:1.1.0](master-data/Basin.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--Basin:1.1.0](master-data/Basin.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--Basin:1.1.0](master-data/Basin.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--Basin:1.1.0](master-data/Basin.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--Basin:1.1.0](master-data/Basin.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--Basin:1.1.0](master-data/Basin.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--Basin:1.1.0](master-data/Basin.1.1.0.md)|data.BasinNameAliases[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--Basin:1.2.0](master-data/Basin.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--Basin:1.2.0](master-data/Basin.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--Basin:1.2.0](master-data/Basin.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--Basin:1.2.0](master-data/Basin.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--Basin:1.2.0](master-data/Basin.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--Basin:1.2.0](master-data/Basin.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--Basin:1.2.0](master-data/Basin.1.2.0.md)|data.BasinNameAliases[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--BHARun:1.0.0](master-data/BHARun.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--BHARun:1.0.0](master-data/BHARun.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--BHARun:1.0.0](master-data/BHARun.1.0.0.md)|data.ProjectNames[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--BHARun:1.0.0](master-data/BHARun.1.0.0.md)|data.FundsAuthorizations[]|nested|-|
|&rarr; [osdu:wks:master-data--BHARun:1.0.0](master-data/BHARun.1.0.0.md)|data.Contractors[]|nested|-|
|&rarr; [osdu:wks:master-data--BHARun:1.0.0](master-data/BHARun.1.0.0.md)|data.Personnel[]|flattened|-|
|&rarr; [osdu:wks:master-data--BHARun:1.0.0](master-data/BHARun.1.0.0.md)|data.ProjectSpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--BHARun:1.0.0](master-data/BHARun.1.0.0.md)|data.ProjectStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--BHARun:1.0.0](master-data/BHARun.1.0.0.md)|data.RunParameterPlans[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.0.0](master-data/BHARun.1.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.TorqueOnBottomGroup.MaximumTorqueOnBottom.Point[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.0.0](master-data/BHARun.1.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.TorqueOnBottomGroup.MaximumTorqueOnBottom.Point[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.0.0](master-data/BHARun.1.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.TorqueOnBottomGroup.MinimumTorqueOnBottom.Point[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.0.0](master-data/BHARun.1.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.TorqueOnBottomGroup.MinimumTorqueOnBottom.Point[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.0.0](master-data/BHARun.1.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.MaximumRPM.Point[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.0.0](master-data/BHARun.1.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.MaximumRPM.Point[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.0.0](master-data/BHARun.1.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.MinimumRPM.Point[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.0.0](master-data/BHARun.1.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.MinimumRPM.Point[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.0.0](master-data/BHARun.1.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.RecommendedRPM.Point[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.0.0](master-data/BHARun.1.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.RecommendedRPM.Point[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.0.0](master-data/BHARun.1.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.DownHoleMaximumRPM.Point[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.0.0](master-data/BHARun.1.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.DownHoleMaximumRPM.Point[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.0.0](master-data/BHARun.1.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.DownHoleMinimumRPM.Point[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.0.0](master-data/BHARun.1.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.DownHoleMinimumRPM.Point[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.0.0](master-data/BHARun.1.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.DownHoleRecommendedRPM.Point[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.0.0](master-data/BHARun.1.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.DownHoleRecommendedRPM.Point[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.0.0](master-data/BHARun.1.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.ROPGroup.MaximumROP.Point[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.0.0](master-data/BHARun.1.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.ROPGroup.MaximumROP.Point[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.0.0](master-data/BHARun.1.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.ROPGroup.MinimumROP.Point[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.0.0](master-data/BHARun.1.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.ROPGroup.MinimumROP.Point[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.0.0](master-data/BHARun.1.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.ROPGroup.RecommendedROP.Point[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.0.0](master-data/BHARun.1.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.ROPGroup.RecommendedROP.Point[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.0.0](master-data/BHARun.1.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.WOBGroup.MaximumWOB.Point[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.0.0](master-data/BHARun.1.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.WOBGroup.MaximumWOB.Point[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.0.0](master-data/BHARun.1.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.WOBGroup.MinimumWOB.Point[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.0.0](master-data/BHARun.1.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.WOBGroup.MinimumWOB.Point[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.0.0](master-data/BHARun.1.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.WOBGroup.RecommendedWOB.Point[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.0.0](master-data/BHARun.1.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.WOBGroup.RecommendedWOB.Point[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.0.0](master-data/BHARun.1.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.FlowratePumpGroup.MaximumFlowratePump.Point[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.0.0](master-data/BHARun.1.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.FlowratePumpGroup.MaximumFlowratePump.Point[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.0.0](master-data/BHARun.1.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.FlowratePumpGroup.MinimumFlowratePump.Point[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.0.0](master-data/BHARun.1.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.FlowratePumpGroup.MinimumFlowratePump.Point[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.0.0](master-data/BHARun.1.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.FlowratePumpGroup.RecommendedFlowratePump.Point[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.0.0](master-data/BHARun.1.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.FlowratePumpGroup.RecommendedFlowratePump.Point[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.0.0](master-data/BHARun.1.0.0.md)|data.DrillingParams[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.1.0](master-data/BHARun.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--BHARun:1.1.0](master-data/BHARun.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--BHARun:1.1.0](master-data/BHARun.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--BHARun:1.1.0](master-data/BHARun.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--BHARun:1.1.0](master-data/BHARun.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--BHARun:1.1.0](master-data/BHARun.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--BHARun:1.1.0](master-data/BHARun.1.1.0.md)|data.ProjectNames[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--BHARun:1.1.0](master-data/BHARun.1.1.0.md)|data.FundsAuthorizations[]|nested|-|
|&rarr; [osdu:wks:master-data--BHARun:1.1.0](master-data/BHARun.1.1.0.md)|data.Contractors[]|nested|-|
|&rarr; [osdu:wks:master-data--BHARun:1.1.0](master-data/BHARun.1.1.0.md)|data.Personnel[]|flattened|-|
|&rarr; [osdu:wks:master-data--BHARun:1.1.0](master-data/BHARun.1.1.0.md)|data.ProjectSpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--BHARun:1.1.0](master-data/BHARun.1.1.0.md)|data.ProjectStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--BHARun:1.1.0](master-data/BHARun.1.1.0.md)|data.RunParameterPlans[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.1.0](master-data/BHARun.1.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.TorqueOnBottomGroup.MaximumTorqueOnBottom.Point[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.1.0](master-data/BHARun.1.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.TorqueOnBottomGroup.MaximumTorqueOnBottom.Point[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.1.0](master-data/BHARun.1.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.TorqueOnBottomGroup.MinimumTorqueOnBottom.Point[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.1.0](master-data/BHARun.1.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.TorqueOnBottomGroup.MinimumTorqueOnBottom.Point[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.1.0](master-data/BHARun.1.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.MaximumRPM.Point[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.1.0](master-data/BHARun.1.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.MaximumRPM.Point[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.1.0](master-data/BHARun.1.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.MinimumRPM.Point[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.1.0](master-data/BHARun.1.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.MinimumRPM.Point[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.1.0](master-data/BHARun.1.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.RecommendedRPM.Point[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.1.0](master-data/BHARun.1.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.RecommendedRPM.Point[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.1.0](master-data/BHARun.1.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.DownHoleMaximumRPM.Point[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.1.0](master-data/BHARun.1.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.DownHoleMaximumRPM.Point[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.1.0](master-data/BHARun.1.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.DownHoleMinimumRPM.Point[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.1.0](master-data/BHARun.1.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.DownHoleMinimumRPM.Point[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.1.0](master-data/BHARun.1.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.DownHoleRecommendedRPM.Point[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.1.0](master-data/BHARun.1.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.DownHoleRecommendedRPM.Point[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.1.0](master-data/BHARun.1.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.ROPGroup.MaximumROP.Point[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.1.0](master-data/BHARun.1.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.ROPGroup.MaximumROP.Point[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.1.0](master-data/BHARun.1.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.ROPGroup.MinimumROP.Point[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.1.0](master-data/BHARun.1.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.ROPGroup.MinimumROP.Point[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.1.0](master-data/BHARun.1.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.ROPGroup.RecommendedROP.Point[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.1.0](master-data/BHARun.1.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.ROPGroup.RecommendedROP.Point[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.1.0](master-data/BHARun.1.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.WOBGroup.MaximumWOB.Point[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.1.0](master-data/BHARun.1.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.WOBGroup.MaximumWOB.Point[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.1.0](master-data/BHARun.1.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.WOBGroup.MinimumWOB.Point[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.1.0](master-data/BHARun.1.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.WOBGroup.MinimumWOB.Point[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.1.0](master-data/BHARun.1.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.WOBGroup.RecommendedWOB.Point[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.1.0](master-data/BHARun.1.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.WOBGroup.RecommendedWOB.Point[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.1.0](master-data/BHARun.1.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.FlowratePumpGroup.MaximumFlowratePump.Point[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.1.0](master-data/BHARun.1.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.FlowratePumpGroup.MaximumFlowratePump.Point[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.1.0](master-data/BHARun.1.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.FlowratePumpGroup.MinimumFlowratePump.Point[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.1.0](master-data/BHARun.1.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.FlowratePumpGroup.MinimumFlowratePump.Point[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.1.0](master-data/BHARun.1.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.FlowratePumpGroup.RecommendedFlowratePump.Point[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.1.0](master-data/BHARun.1.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.FlowratePumpGroup.RecommendedFlowratePump.Point[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.1.0](master-data/BHARun.1.1.0.md)|data.DrillingParams[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.2.0](master-data/BHARun.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--BHARun:1.2.0](master-data/BHARun.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--BHARun:1.2.0](master-data/BHARun.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--BHARun:1.2.0](master-data/BHARun.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--BHARun:1.2.0](master-data/BHARun.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--BHARun:1.2.0](master-data/BHARun.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--BHARun:1.2.0](master-data/BHARun.1.2.0.md)|data.ProjectNames[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--BHARun:1.2.0](master-data/BHARun.1.2.0.md)|data.FundsAuthorizations[]|nested|-|
|&rarr; [osdu:wks:master-data--BHARun:1.2.0](master-data/BHARun.1.2.0.md)|data.Contractors[]|nested|-|
|&rarr; [osdu:wks:master-data--BHARun:1.2.0](master-data/BHARun.1.2.0.md)|data.Personnel[]|flattened|-|
|&rarr; [osdu:wks:master-data--BHARun:1.2.0](master-data/BHARun.1.2.0.md)|data.ProjectSpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--BHARun:1.2.0](master-data/BHARun.1.2.0.md)|data.ProjectStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--BHARun:1.2.0](master-data/BHARun.1.2.0.md)|data.RunParameterPlans[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.2.0](master-data/BHARun.1.2.0.md)|data.RunParameterPlans[].OperationParameterPlan.TorqueOnBottomGroup.MaximumTorqueOnBottom.Point[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.2.0](master-data/BHARun.1.2.0.md)|data.RunParameterPlans[].OperationParameterPlan.TorqueOnBottomGroup.MaximumTorqueOnBottom.Point[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.2.0](master-data/BHARun.1.2.0.md)|data.RunParameterPlans[].OperationParameterPlan.TorqueOnBottomGroup.MinimumTorqueOnBottom.Point[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.2.0](master-data/BHARun.1.2.0.md)|data.RunParameterPlans[].OperationParameterPlan.TorqueOnBottomGroup.MinimumTorqueOnBottom.Point[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.2.0](master-data/BHARun.1.2.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.MaximumRPM.Point[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.2.0](master-data/BHARun.1.2.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.MaximumRPM.Point[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.2.0](master-data/BHARun.1.2.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.MinimumRPM.Point[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.2.0](master-data/BHARun.1.2.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.MinimumRPM.Point[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.2.0](master-data/BHARun.1.2.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.RecommendedRPM.Point[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.2.0](master-data/BHARun.1.2.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.RecommendedRPM.Point[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.2.0](master-data/BHARun.1.2.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.DownHoleMaximumRPM.Point[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.2.0](master-data/BHARun.1.2.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.DownHoleMaximumRPM.Point[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.2.0](master-data/BHARun.1.2.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.DownHoleMinimumRPM.Point[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.2.0](master-data/BHARun.1.2.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.DownHoleMinimumRPM.Point[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.2.0](master-data/BHARun.1.2.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.DownHoleRecommendedRPM.Point[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.2.0](master-data/BHARun.1.2.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.DownHoleRecommendedRPM.Point[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.2.0](master-data/BHARun.1.2.0.md)|data.RunParameterPlans[].OperationParameterPlan.ROPGroup.MaximumROP.Point[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.2.0](master-data/BHARun.1.2.0.md)|data.RunParameterPlans[].OperationParameterPlan.ROPGroup.MaximumROP.Point[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.2.0](master-data/BHARun.1.2.0.md)|data.RunParameterPlans[].OperationParameterPlan.ROPGroup.MinimumROP.Point[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.2.0](master-data/BHARun.1.2.0.md)|data.RunParameterPlans[].OperationParameterPlan.ROPGroup.MinimumROP.Point[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.2.0](master-data/BHARun.1.2.0.md)|data.RunParameterPlans[].OperationParameterPlan.ROPGroup.RecommendedROP.Point[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.2.0](master-data/BHARun.1.2.0.md)|data.RunParameterPlans[].OperationParameterPlan.ROPGroup.RecommendedROP.Point[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.2.0](master-data/BHARun.1.2.0.md)|data.RunParameterPlans[].OperationParameterPlan.WOBGroup.MaximumWOB.Point[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.2.0](master-data/BHARun.1.2.0.md)|data.RunParameterPlans[].OperationParameterPlan.WOBGroup.MaximumWOB.Point[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.2.0](master-data/BHARun.1.2.0.md)|data.RunParameterPlans[].OperationParameterPlan.WOBGroup.MinimumWOB.Point[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.2.0](master-data/BHARun.1.2.0.md)|data.RunParameterPlans[].OperationParameterPlan.WOBGroup.MinimumWOB.Point[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.2.0](master-data/BHARun.1.2.0.md)|data.RunParameterPlans[].OperationParameterPlan.WOBGroup.RecommendedWOB.Point[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.2.0](master-data/BHARun.1.2.0.md)|data.RunParameterPlans[].OperationParameterPlan.WOBGroup.RecommendedWOB.Point[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.2.0](master-data/BHARun.1.2.0.md)|data.RunParameterPlans[].OperationParameterPlan.FlowratePumpGroup.MaximumFlowratePump.Point[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.2.0](master-data/BHARun.1.2.0.md)|data.RunParameterPlans[].OperationParameterPlan.FlowratePumpGroup.MaximumFlowratePump.Point[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.2.0](master-data/BHARun.1.2.0.md)|data.RunParameterPlans[].OperationParameterPlan.FlowratePumpGroup.MinimumFlowratePump.Point[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.2.0](master-data/BHARun.1.2.0.md)|data.RunParameterPlans[].OperationParameterPlan.FlowratePumpGroup.MinimumFlowratePump.Point[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.2.0](master-data/BHARun.1.2.0.md)|data.RunParameterPlans[].OperationParameterPlan.FlowratePumpGroup.RecommendedFlowratePump.Point[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.2.0](master-data/BHARun.1.2.0.md)|data.RunParameterPlans[].OperationParameterPlan.FlowratePumpGroup.RecommendedFlowratePump.Point[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:1.2.0](master-data/BHARun.1.2.0.md)|data.DrillingParams[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.0.0](master-data/BHARun.2.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--BHARun:2.0.0](master-data/BHARun.2.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--BHARun:2.0.0](master-data/BHARun.2.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--BHARun:2.0.0](master-data/BHARun.2.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--BHARun:2.0.0](master-data/BHARun.2.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--BHARun:2.0.0](master-data/BHARun.2.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--BHARun:2.0.0](master-data/BHARun.2.0.0.md)|data.ProjectNames[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--BHARun:2.0.0](master-data/BHARun.2.0.0.md)|data.FundsAuthorizations[]|nested|-|
|&rarr; [osdu:wks:master-data--BHARun:2.0.0](master-data/BHARun.2.0.0.md)|data.Contractors[]|nested|-|
|&rarr; [osdu:wks:master-data--BHARun:2.0.0](master-data/BHARun.2.0.0.md)|data.Personnel[]|flattened|-|
|&rarr; [osdu:wks:master-data--BHARun:2.0.0](master-data/BHARun.2.0.0.md)|data.ProjectSpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--BHARun:2.0.0](master-data/BHARun.2.0.0.md)|data.ProjectStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--BHARun:2.0.0](master-data/BHARun.2.0.0.md)|data.RunParameterPlans[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.0.0](master-data/BHARun.2.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.TorqueOnBottomGroup.MaximumParameter[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.0.0](master-data/BHARun.2.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.TorqueOnBottomGroup.MaximumParameter[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.0.0](master-data/BHARun.2.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.TorqueOnBottomGroup.MinimumParameter[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.0.0](master-data/BHARun.2.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.TorqueOnBottomGroup.MinimumParameter[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.0.0](master-data/BHARun.2.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.TorqueOnBottomGroup.RecommendedParameter[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.0.0](master-data/BHARun.2.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.TorqueOnBottomGroup.RecommendedParameter[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.0.0](master-data/BHARun.2.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.SurfaceRPMGroup.MaximumParameter[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.0.0](master-data/BHARun.2.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.SurfaceRPMGroup.MaximumParameter[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.0.0](master-data/BHARun.2.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.SurfaceRPMGroup.MinimumParameter[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.0.0](master-data/BHARun.2.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.SurfaceRPMGroup.MinimumParameter[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.0.0](master-data/BHARun.2.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.SurfaceRPMGroup.RecommendedParameter[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.0.0](master-data/BHARun.2.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.SurfaceRPMGroup.RecommendedParameter[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.0.0](master-data/BHARun.2.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.DownHoleRPMGroup.MaximumParameter[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.0.0](master-data/BHARun.2.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.DownHoleRPMGroup.MaximumParameter[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.0.0](master-data/BHARun.2.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.DownHoleRPMGroup.MinimumParameter[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.0.0](master-data/BHARun.2.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.DownHoleRPMGroup.MinimumParameter[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.0.0](master-data/BHARun.2.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.DownHoleRPMGroup.RecommendedParameter[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.0.0](master-data/BHARun.2.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.DownHoleRPMGroup.RecommendedParameter[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.0.0](master-data/BHARun.2.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.ROPGroup.MaximumParameter[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.0.0](master-data/BHARun.2.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.ROPGroup.MaximumParameter[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.0.0](master-data/BHARun.2.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.ROPGroup.MinimumParameter[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.0.0](master-data/BHARun.2.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.ROPGroup.MinimumParameter[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.0.0](master-data/BHARun.2.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.ROPGroup.RecommendedParameter[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.0.0](master-data/BHARun.2.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.ROPGroup.RecommendedParameter[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.0.0](master-data/BHARun.2.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.WOBGroup.MaximumParameter[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.0.0](master-data/BHARun.2.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.WOBGroup.MaximumParameter[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.0.0](master-data/BHARun.2.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.WOBGroup.MinimumParameter[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.0.0](master-data/BHARun.2.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.WOBGroup.MinimumParameter[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.0.0](master-data/BHARun.2.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.WOBGroup.RecommendedParameter[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.0.0](master-data/BHARun.2.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.WOBGroup.RecommendedParameter[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.0.0](master-data/BHARun.2.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.FlowratePumpGroup.MaximumParameter[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.0.0](master-data/BHARun.2.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.FlowratePumpGroup.MaximumParameter[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.0.0](master-data/BHARun.2.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.FlowratePumpGroup.MinimumParameter[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.0.0](master-data/BHARun.2.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.FlowratePumpGroup.MinimumParameter[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.0.0](master-data/BHARun.2.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.FlowratePumpGroup.RecommendedParameter[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.0.0](master-data/BHARun.2.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.FlowratePumpGroup.RecommendedParameter[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.0.0](master-data/BHARun.2.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.TorqueAtSurfaceGroup.MaximumParameter[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.0.0](master-data/BHARun.2.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.TorqueAtSurfaceGroup.MaximumParameter[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.0.0](master-data/BHARun.2.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.TorqueAtSurfaceGroup.MinimumParameter[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.0.0](master-data/BHARun.2.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.TorqueAtSurfaceGroup.MinimumParameter[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.0.0](master-data/BHARun.2.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.TorqueAtSurfaceGroup.RecommendedParameter[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.0.0](master-data/BHARun.2.0.0.md)|data.RunParameterPlans[].OperationParameterPlan.TorqueAtSurfaceGroup.RecommendedParameter[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.0.0](master-data/BHARun.2.0.0.md)|data.DrillingParams[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.1.0](master-data/BHARun.2.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--BHARun:2.1.0](master-data/BHARun.2.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--BHARun:2.1.0](master-data/BHARun.2.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--BHARun:2.1.0](master-data/BHARun.2.1.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--BHARun:2.1.0](master-data/BHARun.2.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--BHARun:2.1.0](master-data/BHARun.2.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--BHARun:2.1.0](master-data/BHARun.2.1.0.md)|data.ProjectNames[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--BHARun:2.1.0](master-data/BHARun.2.1.0.md)|data.FundsAuthorizations[]|nested|-|
|&rarr; [osdu:wks:master-data--BHARun:2.1.0](master-data/BHARun.2.1.0.md)|data.Contractors[]|nested|-|
|&rarr; [osdu:wks:master-data--BHARun:2.1.0](master-data/BHARun.2.1.0.md)|data.Personnel[]|flattened|-|
|&rarr; [osdu:wks:master-data--BHARun:2.1.0](master-data/BHARun.2.1.0.md)|data.ProjectSpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--BHARun:2.1.0](master-data/BHARun.2.1.0.md)|data.ProjectStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--BHARun:2.1.0](master-data/BHARun.2.1.0.md)|data.RunParameterPlans[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.1.0](master-data/BHARun.2.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.TorqueOnBottomGroup.MaximumParameter[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.1.0](master-data/BHARun.2.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.TorqueOnBottomGroup.MaximumParameter[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.1.0](master-data/BHARun.2.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.TorqueOnBottomGroup.MinimumParameter[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.1.0](master-data/BHARun.2.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.TorqueOnBottomGroup.MinimumParameter[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.1.0](master-data/BHARun.2.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.TorqueOnBottomGroup.RecommendedParameter[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.1.0](master-data/BHARun.2.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.TorqueOnBottomGroup.RecommendedParameter[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.1.0](master-data/BHARun.2.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.SurfaceRPMGroup.MaximumParameter[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.1.0](master-data/BHARun.2.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.SurfaceRPMGroup.MaximumParameter[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.1.0](master-data/BHARun.2.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.SurfaceRPMGroup.MinimumParameter[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.1.0](master-data/BHARun.2.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.SurfaceRPMGroup.MinimumParameter[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.1.0](master-data/BHARun.2.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.SurfaceRPMGroup.RecommendedParameter[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.1.0](master-data/BHARun.2.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.SurfaceRPMGroup.RecommendedParameter[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.1.0](master-data/BHARun.2.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.DownHoleRPMGroup.MaximumParameter[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.1.0](master-data/BHARun.2.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.DownHoleRPMGroup.MaximumParameter[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.1.0](master-data/BHARun.2.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.DownHoleRPMGroup.MinimumParameter[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.1.0](master-data/BHARun.2.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.DownHoleRPMGroup.MinimumParameter[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.1.0](master-data/BHARun.2.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.DownHoleRPMGroup.RecommendedParameter[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.1.0](master-data/BHARun.2.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.RPMGroup.DownHoleRPMGroup.RecommendedParameter[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.1.0](master-data/BHARun.2.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.ROPGroup.MaximumParameter[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.1.0](master-data/BHARun.2.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.ROPGroup.MaximumParameter[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.1.0](master-data/BHARun.2.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.ROPGroup.MinimumParameter[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.1.0](master-data/BHARun.2.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.ROPGroup.MinimumParameter[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.1.0](master-data/BHARun.2.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.ROPGroup.RecommendedParameter[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.1.0](master-data/BHARun.2.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.ROPGroup.RecommendedParameter[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.1.0](master-data/BHARun.2.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.WOBGroup.MaximumParameter[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.1.0](master-data/BHARun.2.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.WOBGroup.MaximumParameter[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.1.0](master-data/BHARun.2.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.WOBGroup.MinimumParameter[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.1.0](master-data/BHARun.2.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.WOBGroup.MinimumParameter[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.1.0](master-data/BHARun.2.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.WOBGroup.RecommendedParameter[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.1.0](master-data/BHARun.2.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.WOBGroup.RecommendedParameter[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.1.0](master-data/BHARun.2.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.FlowratePumpGroup.MaximumParameter[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.1.0](master-data/BHARun.2.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.FlowratePumpGroup.MaximumParameter[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.1.0](master-data/BHARun.2.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.FlowratePumpGroup.MinimumParameter[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.1.0](master-data/BHARun.2.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.FlowratePumpGroup.MinimumParameter[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.1.0](master-data/BHARun.2.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.FlowratePumpGroup.RecommendedParameter[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.1.0](master-data/BHARun.2.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.FlowratePumpGroup.RecommendedParameter[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.1.0](master-data/BHARun.2.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.TorqueAtSurfaceGroup.MaximumParameter[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.1.0](master-data/BHARun.2.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.TorqueAtSurfaceGroup.MaximumParameter[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.1.0](master-data/BHARun.2.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.TorqueAtSurfaceGroup.MinimumParameter[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.1.0](master-data/BHARun.2.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.TorqueAtSurfaceGroup.MinimumParameter[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.1.0](master-data/BHARun.2.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.TorqueAtSurfaceGroup.RecommendedParameter[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.1.0](master-data/BHARun.2.1.0.md)|data.RunParameterPlans[].OperationParameterPlan.TorqueAtSurfaceGroup.RecommendedParameter[].PointsSources[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BHARun:2.1.0](master-data/BHARun.2.1.0.md)|data.DrillingParams[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BlowoutPreventer:1.0.0](master-data/BlowoutPreventer.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--BlowoutPreventer:1.0.0](master-data/BlowoutPreventer.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--BlowoutPreventer:1.0.0](master-data/BlowoutPreventer.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--BlowoutPreventer:1.0.0](master-data/BlowoutPreventer.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--BlowoutPreventer:1.0.0](master-data/BlowoutPreventer.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--BlowoutPreventer:1.0.0](master-data/BlowoutPreventer.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--BlowoutPreventerComponent:1.0.0](master-data/BlowoutPreventerComponent.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--BlowoutPreventerComponent:1.0.0](master-data/BlowoutPreventerComponent.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--BlowoutPreventerComponent:1.0.0](master-data/BlowoutPreventerComponent.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--BlowoutPreventerComponent:1.0.0](master-data/BlowoutPreventerComponent.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--BlowoutPreventerComponent:1.0.0](master-data/BlowoutPreventerComponent.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--BlowoutPreventerComponent:1.0.0](master-data/BlowoutPreventerComponent.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--BoundaryFeature:1.0.0](master-data/BoundaryFeature.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--BoundaryFeature:1.0.0](master-data/BoundaryFeature.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--BoundaryFeature:1.1.0](master-data/BoundaryFeature.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--BoundaryFeature:1.1.0](master-data/BoundaryFeature.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--BoundaryFeature:1.1.0](master-data/BoundaryFeature.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--BoundaryFeature:1.1.0](master-data/BoundaryFeature.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--BoundaryFeature:1.1.0](master-data/BoundaryFeature.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--BoundaryFeature:1.1.0](master-data/BoundaryFeature.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--BusinessAssociate:1.0.0](master-data/BusinessAssociate.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--BusinessAssociate:1.0.0](master-data/BusinessAssociate.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--BusinessAssociate:1.0.0](master-data/BusinessAssociate.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--BusinessAssociate:1.0.0](master-data/BusinessAssociate.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--BusinessAssociate:1.0.0](master-data/BusinessAssociate.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--BusinessAssociate:1.0.0](master-data/BusinessAssociate.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--BusinessAssociate:1.0.0](master-data/BusinessAssociate.1.0.0.md)|data.PreviousStates[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BusinessAssociate:1.0.0](master-data/BusinessAssociate.1.0.0.md)|data.Addresses[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BusinessAssociate:1.0.0](master-data/BusinessAssociate.1.0.0.md)|data.Authorities[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BusinessAssociate:1.0.0](master-data/BusinessAssociate.1.0.0.md)|data.Contacts[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BusinessAssociate:1.0.0](master-data/BusinessAssociate.1.0.0.md)|data.Services[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BusinessDecision:1.0.0](master-data/BusinessDecision.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--BusinessDecision:1.0.0](master-data/BusinessDecision.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--BusinessDecision:1.0.0](master-data/BusinessDecision.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--BusinessDecision:1.0.0](master-data/BusinessDecision.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--BusinessDecision:1.0.0](master-data/BusinessDecision.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--BusinessDecision:1.0.0](master-data/BusinessDecision.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--BusinessDecision:1.0.0](master-data/BusinessDecision.1.0.0.md)|data.ProjectNames[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--BusinessDecision:1.0.0](master-data/BusinessDecision.1.0.0.md)|data.FundsAuthorizations[]|nested|-|
|&rarr; [osdu:wks:master-data--BusinessDecision:1.0.0](master-data/BusinessDecision.1.0.0.md)|data.Contractors[]|nested|-|
|&rarr; [osdu:wks:master-data--BusinessDecision:1.0.0](master-data/BusinessDecision.1.0.0.md)|data.Personnel[]|flattened|-|
|&rarr; [osdu:wks:master-data--BusinessDecision:1.0.0](master-data/BusinessDecision.1.0.0.md)|data.ProjectSpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--BusinessDecision:1.0.0](master-data/BusinessDecision.1.0.0.md)|data.ProjectStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--BusinessDecision:1.0.0](master-data/BusinessDecision.1.0.0.md)|data.Parameters[]|nested|-|
|&rarr; [osdu:wks:master-data--BusinessDecision:1.0.0](master-data/BusinessDecision.1.0.0.md)|data.Parameters[].Keys[]|object (default)|-|
|&rarr; [osdu:wks:master-data--BusinessDecision:1.0.0](master-data/BusinessDecision.1.0.0.md)|data.ActivityStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--BusinessDecision:1.0.0](master-data/BusinessDecision.1.0.0.md)|data.Contributors[]|nested|-|
|&rarr; [osdu:wks:master-data--BusinessDecision:1.0.0](master-data/BusinessDecision.1.0.0.md)|data.DecisionOwners[]|nested|-|
|&rarr; [osdu:wks:master-data--BusinessDecision:1.0.0](master-data/BusinessDecision.1.0.0.md)|data.DecisionMakers[]|nested|-|
|&rarr; [osdu:wks:master-data--BusinessDecision:1.0.0](master-data/BusinessDecision.1.0.0.md)|data.DecisionQualities.AppropriateFrame.Remarks[]|flattened|-|
|&rarr; [osdu:wks:master-data--BusinessDecision:1.0.0](master-data/BusinessDecision.1.0.0.md)|data.DecisionQualities.DoableAlternatives[]|nested|-|
|&rarr; [osdu:wks:master-data--BusinessDecision:1.0.0](master-data/BusinessDecision.1.0.0.md)|data.DecisionQualities.DoableAlternatives[].Triggers[]|flattened|-|
|&rarr; [osdu:wks:master-data--BusinessDecision:1.0.0](master-data/BusinessDecision.1.0.0.md)|data.DecisionQualities.DoableAlternatives[].Triggers[].Remarks[]|flattened|-|
|&rarr; [osdu:wks:master-data--BusinessDecision:1.0.0](master-data/BusinessDecision.1.0.0.md)|data.DecisionQualities.DoableAlternatives[].Remarks[]|flattened|-|
|&rarr; [osdu:wks:master-data--BusinessDecision:1.0.0](master-data/BusinessDecision.1.0.0.md)|data.DecisionQualities.InformationReliability.Remarks[]|flattened|-|
|&rarr; [osdu:wks:master-data--BusinessDecision:1.0.0](master-data/BusinessDecision.1.0.0.md)|data.DecisionQualities.TradeOffAnalysis.Remarks[]|flattened|-|
|&rarr; [osdu:wks:master-data--BusinessDecision:1.0.0](master-data/BusinessDecision.1.0.0.md)|data.DecisionQualities.ReasoningCorrectness.Remarks[]|flattened|-|
|&rarr; [osdu:wks:master-data--BusinessDecision:1.0.0](master-data/BusinessDecision.1.0.0.md)|data.DecisionQualities.CommitmentToAction.Remarks[]|flattened|-|
|&rarr; [osdu:wks:master-data--BusinessDecision:1.0.0](master-data/BusinessDecision.1.0.0.md)|data.Remarks[]|flattened|-|
|&rarr; [osdu:wks:master-data--BusinessDecision:1.0.0](master-data/BusinessDecision.1.0.0.md)|data.Triggers[]|nested|-|
|&rarr; [osdu:wks:master-data--BusinessDecision:1.0.0](master-data/BusinessDecision.1.0.0.md)|data.Triggers[].Remarks[]|flattened|-|
|&rarr; [osdu:wks:master-data--CasingDesign:1.0.0](master-data/CasingDesign.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--CasingDesign:1.0.0](master-data/CasingDesign.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--CasingDesign:1.1.0](master-data/CasingDesign.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--CasingDesign:1.1.0](master-data/CasingDesign.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--CasingDesign:1.1.0](master-data/CasingDesign.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--CasingDesign:1.1.0](master-data/CasingDesign.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--CasingDesign:1.1.0](master-data/CasingDesign.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--CasingDesign:1.1.0](master-data/CasingDesign.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--CasingDesign:1.2.0](master-data/CasingDesign.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--CasingDesign:1.2.0](master-data/CasingDesign.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--CasingDesign:1.2.0](master-data/CasingDesign.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--CasingDesign:1.2.0](master-data/CasingDesign.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--CasingDesign:1.2.0](master-data/CasingDesign.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--CasingDesign:1.2.0](master-data/CasingDesign.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--CollaborationProject:1.0.0](master-data/CollaborationProject.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--CollaborationProject:1.0.0](master-data/CollaborationProject.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--CollaborationProject:1.0.0](master-data/CollaborationProject.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--CollaborationProject:1.0.0](master-data/CollaborationProject.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--CollaborationProject:1.0.0](master-data/CollaborationProject.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--CollaborationProject:1.0.0](master-data/CollaborationProject.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--CollaborationProject:1.0.0](master-data/CollaborationProject.1.0.0.md)|data.ProjectNames[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--CollaborationProject:1.0.0](master-data/CollaborationProject.1.0.0.md)|data.FundsAuthorizations[]|nested|-|
|&rarr; [osdu:wks:master-data--CollaborationProject:1.0.0](master-data/CollaborationProject.1.0.0.md)|data.Contractors[]|nested|-|
|&rarr; [osdu:wks:master-data--CollaborationProject:1.0.0](master-data/CollaborationProject.1.0.0.md)|data.Personnel[]|flattened|-|
|&rarr; [osdu:wks:master-data--CollaborationProject:1.0.0](master-data/CollaborationProject.1.0.0.md)|data.ProjectSpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--CollaborationProject:1.0.0](master-data/CollaborationProject.1.0.0.md)|data.ProjectStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--CollaborationProject:1.0.0](master-data/CollaborationProject.1.0.0.md)|data.Parameters[]|nested|-|
|&rarr; [osdu:wks:master-data--CollaborationProject:1.0.0](master-data/CollaborationProject.1.0.0.md)|data.Parameters[].Keys[]|object (default)|-|
|&rarr; [osdu:wks:master-data--CollaborationProject:1.0.0](master-data/CollaborationProject.1.0.0.md)|data.ActivityStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--CollaborationProject:1.0.0](master-data/CollaborationProject.1.0.0.md)|data.LifecycleEvents[]|nested|-|
|&rarr; [osdu:wks:master-data--ColumnBasedTableTemplate:1.0.0](master-data/ColumnBasedTableTemplate.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--ColumnBasedTableTemplate:1.0.0](master-data/ColumnBasedTableTemplate.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--ColumnBasedTableTemplate:1.0.0](master-data/ColumnBasedTableTemplate.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--ColumnBasedTableTemplate:1.0.0](master-data/ColumnBasedTableTemplate.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--ColumnBasedTableTemplate:1.0.0](master-data/ColumnBasedTableTemplate.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--ColumnBasedTableTemplate:1.0.0](master-data/ColumnBasedTableTemplate.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--ColumnBasedTableTemplate:1.0.0](master-data/ColumnBasedTableTemplate.1.0.0.md)|data.KeyColumns[]|nested|-|
|&rarr; [osdu:wks:master-data--ColumnBasedTableTemplate:1.0.0](master-data/ColumnBasedTableTemplate.1.0.0.md)|data.KeyColumns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ColumnBasedTableTemplate:1.0.0](master-data/ColumnBasedTableTemplate.1.0.0.md)|data.Columns[]|nested|-|
|&rarr; [osdu:wks:master-data--ColumnBasedTableTemplate:1.0.0](master-data/ColumnBasedTableTemplate.1.0.0.md)|data.Columns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ColumnBasedTableTemplate:1.0.1](master-data/ColumnBasedTableTemplate.1.0.1.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--ColumnBasedTableTemplate:1.0.1](master-data/ColumnBasedTableTemplate.1.0.1.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--ColumnBasedTableTemplate:1.0.1](master-data/ColumnBasedTableTemplate.1.0.1.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--ColumnBasedTableTemplate:1.0.1](master-data/ColumnBasedTableTemplate.1.0.1.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--ColumnBasedTableTemplate:1.0.1](master-data/ColumnBasedTableTemplate.1.0.1.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--ColumnBasedTableTemplate:1.0.1](master-data/ColumnBasedTableTemplate.1.0.1.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--ColumnBasedTableTemplate:1.0.1](master-data/ColumnBasedTableTemplate.1.0.1.md)|data.KeyColumns[]|nested|-|
|&rarr; [osdu:wks:master-data--ColumnBasedTableTemplate:1.0.1](master-data/ColumnBasedTableTemplate.1.0.1.md)|data.KeyColumns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ColumnBasedTableTemplate:1.0.1](master-data/ColumnBasedTableTemplate.1.0.1.md)|data.Columns[]|nested|-|
|&rarr; [osdu:wks:master-data--ColumnBasedTableTemplate:1.0.1](master-data/ColumnBasedTableTemplate.1.0.1.md)|data.Columns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.0.0](master-data/ConnectedSourceDataJob.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.0.0](master-data/ConnectedSourceDataJob.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.0.0](master-data/ConnectedSourceDataJob.1.0.0.md)|data.Workflows[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.0.0](master-data/ConnectedSourceDataJob.1.0.0.md)|data.Workflows[].Parameters[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.1.0](master-data/ConnectedSourceDataJob.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.1.0](master-data/ConnectedSourceDataJob.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.1.0](master-data/ConnectedSourceDataJob.1.1.0.md)|data.Workflows[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.1.0](master-data/ConnectedSourceDataJob.1.1.0.md)|data.Workflows[].Parameters[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.2.0](master-data/ConnectedSourceDataJob.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.2.0](master-data/ConnectedSourceDataJob.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.2.0](master-data/ConnectedSourceDataJob.1.2.0.md)|data.Workflows[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.2.0](master-data/ConnectedSourceDataJob.1.2.0.md)|data.Workflows[].Parameters[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.3.0](master-data/ConnectedSourceDataJob.1.3.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.3.0](master-data/ConnectedSourceDataJob.1.3.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.3.0](master-data/ConnectedSourceDataJob.1.3.0.md)|data.Parameters[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.3.0](master-data/ConnectedSourceDataJob.1.3.0.md)|data.Parameters[].Keys[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.3.0](master-data/ConnectedSourceDataJob.1.3.0.md)|data.ActivityStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.3.0](master-data/ConnectedSourceDataJob.1.3.0.md)|data.Workflows[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.3.0](master-data/ConnectedSourceDataJob.1.3.0.md)|data.Workflows[].Parameters[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.4.0](master-data/ConnectedSourceDataJob.1.4.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.4.0](master-data/ConnectedSourceDataJob.1.4.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.4.0](master-data/ConnectedSourceDataJob.1.4.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.4.0](master-data/ConnectedSourceDataJob.1.4.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.4.0](master-data/ConnectedSourceDataJob.1.4.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.4.0](master-data/ConnectedSourceDataJob.1.4.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.4.0](master-data/ConnectedSourceDataJob.1.4.0.md)|data.ProjectNames[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.4.0](master-data/ConnectedSourceDataJob.1.4.0.md)|data.FundsAuthorizations[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.4.0](master-data/ConnectedSourceDataJob.1.4.0.md)|data.Contractors[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.4.0](master-data/ConnectedSourceDataJob.1.4.0.md)|data.Personnel[]|flattened|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.4.0](master-data/ConnectedSourceDataJob.1.4.0.md)|data.ProjectSpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.4.0](master-data/ConnectedSourceDataJob.1.4.0.md)|data.ProjectStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.4.0](master-data/ConnectedSourceDataJob.1.4.0.md)|data.Parameters[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.4.0](master-data/ConnectedSourceDataJob.1.4.0.md)|data.Parameters[].Keys[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.4.0](master-data/ConnectedSourceDataJob.1.4.0.md)|data.ActivityStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.4.0](master-data/ConnectedSourceDataJob.1.4.0.md)|data.Workflows[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.4.0](master-data/ConnectedSourceDataJob.1.4.0.md)|data.Workflows[].Parameters[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.5.0](master-data/ConnectedSourceDataJob.1.5.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.5.0](master-data/ConnectedSourceDataJob.1.5.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.5.0](master-data/ConnectedSourceDataJob.1.5.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.5.0](master-data/ConnectedSourceDataJob.1.5.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.5.0](master-data/ConnectedSourceDataJob.1.5.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.5.0](master-data/ConnectedSourceDataJob.1.5.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.5.0](master-data/ConnectedSourceDataJob.1.5.0.md)|data.ProjectNames[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.5.0](master-data/ConnectedSourceDataJob.1.5.0.md)|data.FundsAuthorizations[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.5.0](master-data/ConnectedSourceDataJob.1.5.0.md)|data.Contractors[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.5.0](master-data/ConnectedSourceDataJob.1.5.0.md)|data.Personnel[]|flattened|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.5.0](master-data/ConnectedSourceDataJob.1.5.0.md)|data.ProjectSpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.5.0](master-data/ConnectedSourceDataJob.1.5.0.md)|data.ProjectStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.5.0](master-data/ConnectedSourceDataJob.1.5.0.md)|data.Parameters[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.5.0](master-data/ConnectedSourceDataJob.1.5.0.md)|data.Parameters[].Keys[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.5.0](master-data/ConnectedSourceDataJob.1.5.0.md)|data.ActivityStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.5.0](master-data/ConnectedSourceDataJob.1.5.0.md)|data.Workflows[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.5.0](master-data/ConnectedSourceDataJob.1.5.0.md)|data.Workflows[].Parameters[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.6.0](master-data/ConnectedSourceDataJob.1.6.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.6.0](master-data/ConnectedSourceDataJob.1.6.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.6.0](master-data/ConnectedSourceDataJob.1.6.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.6.0](master-data/ConnectedSourceDataJob.1.6.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.6.0](master-data/ConnectedSourceDataJob.1.6.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.6.0](master-data/ConnectedSourceDataJob.1.6.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.6.0](master-data/ConnectedSourceDataJob.1.6.0.md)|data.ProjectNames[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.6.0](master-data/ConnectedSourceDataJob.1.6.0.md)|data.FundsAuthorizations[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.6.0](master-data/ConnectedSourceDataJob.1.6.0.md)|data.Contractors[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.6.0](master-data/ConnectedSourceDataJob.1.6.0.md)|data.Personnel[]|flattened|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.6.0](master-data/ConnectedSourceDataJob.1.6.0.md)|data.ProjectSpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.6.0](master-data/ConnectedSourceDataJob.1.6.0.md)|data.ProjectStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.6.0](master-data/ConnectedSourceDataJob.1.6.0.md)|data.Parameters[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.6.0](master-data/ConnectedSourceDataJob.1.6.0.md)|data.Parameters[].Keys[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.6.0](master-data/ConnectedSourceDataJob.1.6.0.md)|data.ActivityStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.6.0](master-data/ConnectedSourceDataJob.1.6.0.md)|data.Workflows[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.6.0](master-data/ConnectedSourceDataJob.1.6.0.md)|data.Workflows[].Parameters[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.7.0](master-data/ConnectedSourceDataJob.1.7.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.7.0](master-data/ConnectedSourceDataJob.1.7.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.7.0](master-data/ConnectedSourceDataJob.1.7.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.7.0](master-data/ConnectedSourceDataJob.1.7.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.7.0](master-data/ConnectedSourceDataJob.1.7.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.7.0](master-data/ConnectedSourceDataJob.1.7.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.7.0](master-data/ConnectedSourceDataJob.1.7.0.md)|data.ProjectNames[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.7.0](master-data/ConnectedSourceDataJob.1.7.0.md)|data.FundsAuthorizations[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.7.0](master-data/ConnectedSourceDataJob.1.7.0.md)|data.Contractors[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.7.0](master-data/ConnectedSourceDataJob.1.7.0.md)|data.Personnel[]|flattened|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.7.0](master-data/ConnectedSourceDataJob.1.7.0.md)|data.ProjectSpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.7.0](master-data/ConnectedSourceDataJob.1.7.0.md)|data.ProjectStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.7.0](master-data/ConnectedSourceDataJob.1.7.0.md)|data.Parameters[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.7.0](master-data/ConnectedSourceDataJob.1.7.0.md)|data.Parameters[].Keys[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.7.0](master-data/ConnectedSourceDataJob.1.7.0.md)|data.ActivityStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.7.0](master-data/ConnectedSourceDataJob.1.7.0.md)|data.Workflows[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.7.0](master-data/ConnectedSourceDataJob.1.7.0.md)|data.Workflows[].Parameters[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.7.0](master-data/ConnectedSourceDataJob.1.7.0.md)|data.ExternalProcesses[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.8.0](master-data/ConnectedSourceDataJob.1.8.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.8.0](master-data/ConnectedSourceDataJob.1.8.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.8.0](master-data/ConnectedSourceDataJob.1.8.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.8.0](master-data/ConnectedSourceDataJob.1.8.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.8.0](master-data/ConnectedSourceDataJob.1.8.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.8.0](master-data/ConnectedSourceDataJob.1.8.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.8.0](master-data/ConnectedSourceDataJob.1.8.0.md)|data.ProjectNames[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.8.0](master-data/ConnectedSourceDataJob.1.8.0.md)|data.FundsAuthorizations[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.8.0](master-data/ConnectedSourceDataJob.1.8.0.md)|data.Contractors[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.8.0](master-data/ConnectedSourceDataJob.1.8.0.md)|data.Personnel[]|flattened|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.8.0](master-data/ConnectedSourceDataJob.1.8.0.md)|data.ProjectSpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.8.0](master-data/ConnectedSourceDataJob.1.8.0.md)|data.ProjectStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.8.0](master-data/ConnectedSourceDataJob.1.8.0.md)|data.Parameters[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.8.0](master-data/ConnectedSourceDataJob.1.8.0.md)|data.Parameters[].Keys[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.8.0](master-data/ConnectedSourceDataJob.1.8.0.md)|data.ActivityStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.8.0](master-data/ConnectedSourceDataJob.1.8.0.md)|data.Workflows[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.8.0](master-data/ConnectedSourceDataJob.1.8.0.md)|data.Workflows[].Parameters[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceDataJob:1.8.0](master-data/ConnectedSourceDataJob.1.8.0.md)|data.ExternalProcesses[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.0.0](master-data/ConnectedSourceRegistryEntry.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.0.0](master-data/ConnectedSourceRegistryEntry.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.0.0](master-data/ConnectedSourceRegistryEntry.1.0.0.md)|data.SecuritySchemes[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.1.0](master-data/ConnectedSourceRegistryEntry.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.1.0](master-data/ConnectedSourceRegistryEntry.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.1.0](master-data/ConnectedSourceRegistryEntry.1.1.0.md)|data.SecuritySchemes[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.1.0](master-data/ConnectedSourceRegistryEntry.1.1.0.md)|data.SmtpSchemes[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.2.0](master-data/ConnectedSourceRegistryEntry.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.2.0](master-data/ConnectedSourceRegistryEntry.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.2.0](master-data/ConnectedSourceRegistryEntry.1.2.0.md)|data.Parameters[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.2.0](master-data/ConnectedSourceRegistryEntry.1.2.0.md)|data.Parameters[].Keys[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.2.0](master-data/ConnectedSourceRegistryEntry.1.2.0.md)|data.ActivityStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.2.0](master-data/ConnectedSourceRegistryEntry.1.2.0.md)|data.SecuritySchemes[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.2.0](master-data/ConnectedSourceRegistryEntry.1.2.0.md)|data.SmtpSchemes[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.3.0](master-data/ConnectedSourceRegistryEntry.1.3.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.3.0](master-data/ConnectedSourceRegistryEntry.1.3.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.3.0](master-data/ConnectedSourceRegistryEntry.1.3.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.3.0](master-data/ConnectedSourceRegistryEntry.1.3.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.3.0](master-data/ConnectedSourceRegistryEntry.1.3.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.3.0](master-data/ConnectedSourceRegistryEntry.1.3.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.3.0](master-data/ConnectedSourceRegistryEntry.1.3.0.md)|data.ProjectNames[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.3.0](master-data/ConnectedSourceRegistryEntry.1.3.0.md)|data.FundsAuthorizations[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.3.0](master-data/ConnectedSourceRegistryEntry.1.3.0.md)|data.Contractors[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.3.0](master-data/ConnectedSourceRegistryEntry.1.3.0.md)|data.Personnel[]|flattened|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.3.0](master-data/ConnectedSourceRegistryEntry.1.3.0.md)|data.ProjectSpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.3.0](master-data/ConnectedSourceRegistryEntry.1.3.0.md)|data.ProjectStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.3.0](master-data/ConnectedSourceRegistryEntry.1.3.0.md)|data.Parameters[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.3.0](master-data/ConnectedSourceRegistryEntry.1.3.0.md)|data.Parameters[].Keys[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.3.0](master-data/ConnectedSourceRegistryEntry.1.3.0.md)|data.ActivityStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.3.0](master-data/ConnectedSourceRegistryEntry.1.3.0.md)|data.SecuritySchemes[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.3.0](master-data/ConnectedSourceRegistryEntry.1.3.0.md)|data.SmtpSchemes[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.4.0](master-data/ConnectedSourceRegistryEntry.1.4.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.4.0](master-data/ConnectedSourceRegistryEntry.1.4.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.4.0](master-data/ConnectedSourceRegistryEntry.1.4.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.4.0](master-data/ConnectedSourceRegistryEntry.1.4.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.4.0](master-data/ConnectedSourceRegistryEntry.1.4.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.4.0](master-data/ConnectedSourceRegistryEntry.1.4.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.4.0](master-data/ConnectedSourceRegistryEntry.1.4.0.md)|data.ProjectNames[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.4.0](master-data/ConnectedSourceRegistryEntry.1.4.0.md)|data.FundsAuthorizations[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.4.0](master-data/ConnectedSourceRegistryEntry.1.4.0.md)|data.Contractors[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.4.0](master-data/ConnectedSourceRegistryEntry.1.4.0.md)|data.Personnel[]|flattened|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.4.0](master-data/ConnectedSourceRegistryEntry.1.4.0.md)|data.ProjectSpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.4.0](master-data/ConnectedSourceRegistryEntry.1.4.0.md)|data.ProjectStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.4.0](master-data/ConnectedSourceRegistryEntry.1.4.0.md)|data.Parameters[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.4.0](master-data/ConnectedSourceRegistryEntry.1.4.0.md)|data.Parameters[].Keys[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.4.0](master-data/ConnectedSourceRegistryEntry.1.4.0.md)|data.ActivityStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.4.0](master-data/ConnectedSourceRegistryEntry.1.4.0.md)|data.SecuritySchemes[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.4.0](master-data/ConnectedSourceRegistryEntry.1.4.0.md)|data.SmtpSchemes[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.5.0](master-data/ConnectedSourceRegistryEntry.1.5.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.5.0](master-data/ConnectedSourceRegistryEntry.1.5.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.5.0](master-data/ConnectedSourceRegistryEntry.1.5.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.5.0](master-data/ConnectedSourceRegistryEntry.1.5.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.5.0](master-data/ConnectedSourceRegistryEntry.1.5.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.5.0](master-data/ConnectedSourceRegistryEntry.1.5.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.5.0](master-data/ConnectedSourceRegistryEntry.1.5.0.md)|data.ProjectNames[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.5.0](master-data/ConnectedSourceRegistryEntry.1.5.0.md)|data.FundsAuthorizations[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.5.0](master-data/ConnectedSourceRegistryEntry.1.5.0.md)|data.Contractors[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.5.0](master-data/ConnectedSourceRegistryEntry.1.5.0.md)|data.Personnel[]|flattened|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.5.0](master-data/ConnectedSourceRegistryEntry.1.5.0.md)|data.ProjectSpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.5.0](master-data/ConnectedSourceRegistryEntry.1.5.0.md)|data.ProjectStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.5.0](master-data/ConnectedSourceRegistryEntry.1.5.0.md)|data.Parameters[]|nested|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.5.0](master-data/ConnectedSourceRegistryEntry.1.5.0.md)|data.Parameters[].Keys[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.5.0](master-data/ConnectedSourceRegistryEntry.1.5.0.md)|data.ActivityStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.5.0](master-data/ConnectedSourceRegistryEntry.1.5.0.md)|data.SecuritySchemes[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.5.0](master-data/ConnectedSourceRegistryEntry.1.5.0.md)|data.SmtpSchemes[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.5.0](master-data/ConnectedSourceRegistryEntry.1.5.0.md)|data.EmailApiSchemes[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Coring:1.0.0](master-data/Coring.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--Coring:1.0.0](master-data/Coring.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--Coring:1.0.0](master-data/Coring.1.0.0.md)|data.Parameters[]|nested|-|
|&rarr; [osdu:wks:master-data--Coring:1.0.0](master-data/Coring.1.0.0.md)|data.Parameters[].Keys[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Coring:1.0.0](master-data/Coring.1.0.0.md)|data.CoreRemarks[]|flattened|-|
|&rarr; [osdu:wks:master-data--Coring:1.0.0](master-data/Coring.1.0.0.md)|data.ConventionalCoring.CoreSections[]|flattened|-|
|&rarr; [osdu:wks:master-data--Coring:1.0.0](master-data/Coring.1.0.0.md)|data.SidewallCoring.SidewallCores[]|nested|-|
|&rarr; [osdu:wks:master-data--Coring:1.1.0](master-data/Coring.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--Coring:1.1.0](master-data/Coring.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--Coring:1.1.0](master-data/Coring.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--Coring:1.1.0](master-data/Coring.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--Coring:1.1.0](master-data/Coring.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--Coring:1.1.0](master-data/Coring.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--Coring:1.1.0](master-data/Coring.1.1.0.md)|data.Parameters[]|nested|-|
|&rarr; [osdu:wks:master-data--Coring:1.1.0](master-data/Coring.1.1.0.md)|data.Parameters[].Keys[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Coring:1.1.0](master-data/Coring.1.1.0.md)|data.CoreRemarks[]|flattened|-|
|&rarr; [osdu:wks:master-data--Coring:1.1.0](master-data/Coring.1.1.0.md)|data.ConventionalCoring.CoreSections[]|flattened|-|
|&rarr; [osdu:wks:master-data--Coring:1.1.0](master-data/Coring.1.1.0.md)|data.SidewallCoring.SidewallCores[]|nested|-|
|&rarr; [osdu:wks:master-data--Coring:1.1.1](master-data/Coring.1.1.1.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--Coring:1.1.1](master-data/Coring.1.1.1.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--Coring:1.1.1](master-data/Coring.1.1.1.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--Coring:1.1.1](master-data/Coring.1.1.1.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--Coring:1.1.1](master-data/Coring.1.1.1.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--Coring:1.1.1](master-data/Coring.1.1.1.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--Coring:1.1.1](master-data/Coring.1.1.1.md)|data.Parameters[]|nested|-|
|&rarr; [osdu:wks:master-data--Coring:1.1.1](master-data/Coring.1.1.1.md)|data.Parameters[].Keys[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Coring:1.1.1](master-data/Coring.1.1.1.md)|data.CoreRemarks[]|flattened|-|
|&rarr; [osdu:wks:master-data--Coring:1.1.1](master-data/Coring.1.1.1.md)|data.ConventionalCoring.CoreSections[]|flattened|-|
|&rarr; [osdu:wks:master-data--Coring:1.1.1](master-data/Coring.1.1.1.md)|data.SidewallCoring.SidewallCores[]|nested|-|
|&rarr; [osdu:wks:master-data--EvaluationPlan:1.0.0](master-data/EvaluationPlan.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--EvaluationPlan:1.0.0](master-data/EvaluationPlan.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--EvaluationPlan:1.0.0](master-data/EvaluationPlan.1.0.0.md)|data.ProjectNames[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--EvaluationPlan:1.0.0](master-data/EvaluationPlan.1.0.0.md)|data.FundsAuthorizations[]|nested|-|
|&rarr; [osdu:wks:master-data--EvaluationPlan:1.0.0](master-data/EvaluationPlan.1.0.0.md)|data.Contractors[]|nested|-|
|&rarr; [osdu:wks:master-data--EvaluationPlan:1.0.0](master-data/EvaluationPlan.1.0.0.md)|data.Personnel[]|flattened|-|
|&rarr; [osdu:wks:master-data--EvaluationPlan:1.0.0](master-data/EvaluationPlan.1.0.0.md)|data.ProjectSpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--EvaluationPlan:1.0.0](master-data/EvaluationPlan.1.0.0.md)|data.ProjectStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--EvaluationPlan:1.0.0](master-data/EvaluationPlan.1.0.0.md)|data.FormationIntegrityEvaluations[]|object (default)|-|
|&rarr; [osdu:wks:master-data--EvaluationPlan:1.0.0](master-data/EvaluationPlan.1.0.0.md)|data.FormationEvaluationCorings[]|object (default)|-|
|&rarr; [osdu:wks:master-data--EvaluationPlan:1.0.0](master-data/EvaluationPlan.1.0.0.md)|data.ReservoirEvaluations[]|object (default)|-|
|&rarr; [osdu:wks:master-data--EvaluationPlan:1.1.0](master-data/EvaluationPlan.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--EvaluationPlan:1.1.0](master-data/EvaluationPlan.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--EvaluationPlan:1.1.0](master-data/EvaluationPlan.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--EvaluationPlan:1.1.0](master-data/EvaluationPlan.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--EvaluationPlan:1.1.0](master-data/EvaluationPlan.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--EvaluationPlan:1.1.0](master-data/EvaluationPlan.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--EvaluationPlan:1.1.0](master-data/EvaluationPlan.1.1.0.md)|data.ProjectNames[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--EvaluationPlan:1.1.0](master-data/EvaluationPlan.1.1.0.md)|data.FundsAuthorizations[]|nested|-|
|&rarr; [osdu:wks:master-data--EvaluationPlan:1.1.0](master-data/EvaluationPlan.1.1.0.md)|data.Contractors[]|nested|-|
|&rarr; [osdu:wks:master-data--EvaluationPlan:1.1.0](master-data/EvaluationPlan.1.1.0.md)|data.Personnel[]|flattened|-|
|&rarr; [osdu:wks:master-data--EvaluationPlan:1.1.0](master-data/EvaluationPlan.1.1.0.md)|data.ProjectSpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--EvaluationPlan:1.1.0](master-data/EvaluationPlan.1.1.0.md)|data.ProjectStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--EvaluationPlan:1.1.0](master-data/EvaluationPlan.1.1.0.md)|data.FormationIntegrityEvaluations[]|object (default)|-|
|&rarr; [osdu:wks:master-data--EvaluationPlan:1.1.0](master-data/EvaluationPlan.1.1.0.md)|data.FormationEvaluationCorings[]|object (default)|-|
|&rarr; [osdu:wks:master-data--EvaluationPlan:1.1.0](master-data/EvaluationPlan.1.1.0.md)|data.ReservoirEvaluations[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Field:1.0.0](master-data/Field.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--Field:1.0.0](master-data/Field.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--Field:1.0.0](master-data/Field.1.0.0.md)|data.FieldNameAliases[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--Field:1.1.0](master-data/Field.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--Field:1.1.0](master-data/Field.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--Field:1.1.0](master-data/Field.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--Field:1.1.0](master-data/Field.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--Field:1.1.0](master-data/Field.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--Field:1.1.0](master-data/Field.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--Field:1.1.0](master-data/Field.1.1.0.md)|data.FieldNameAliases[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--FluidsProgram:1.0.0](master-data/FluidsProgram.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--FluidsProgram:1.0.0](master-data/FluidsProgram.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--FluidsProgram:1.0.0](master-data/FluidsProgram.1.0.0.md)|data.FluidIntervals[]|object (default)|-|
|&rarr; [osdu:wks:master-data--FluidsProgram:1.0.0](master-data/FluidsProgram.1.0.0.md)|data.FluidIntervals[].FluidsSystem.FluidProperties[]|object (default)|-|
|&rarr; [osdu:wks:master-data--FluidsProgram:1.0.0](master-data/FluidsProgram.1.0.0.md)|data.FluidIntervals[].FluidsSystem.FluidProperties[].FluidFacets[]|object (default)|-|
|&rarr; [osdu:wks:master-data--FluidsProgram:1.0.0](master-data/FluidsProgram.1.0.0.md)|data.FluidIntervals[].FluidsSystem.BarrelFormulation[]|object (default)|-|
|&rarr; [osdu:wks:master-data--FluidsProgram:1.1.0](master-data/FluidsProgram.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--FluidsProgram:1.1.0](master-data/FluidsProgram.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--FluidsProgram:1.1.0](master-data/FluidsProgram.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--FluidsProgram:1.1.0](master-data/FluidsProgram.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--FluidsProgram:1.1.0](master-data/FluidsProgram.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--FluidsProgram:1.1.0](master-data/FluidsProgram.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--FluidsProgram:1.1.0](master-data/FluidsProgram.1.1.0.md)|data.FluidIntervals[]|object (default)|-|
|&rarr; [osdu:wks:master-data--FluidsProgram:1.1.0](master-data/FluidsProgram.1.1.0.md)|data.FluidIntervals[].FluidsSystem.FluidProperties[]|object (default)|-|
|&rarr; [osdu:wks:master-data--FluidsProgram:1.1.0](master-data/FluidsProgram.1.1.0.md)|data.FluidIntervals[].FluidsSystem.FluidProperties[].FluidFacets[]|object (default)|-|
|&rarr; [osdu:wks:master-data--FluidsProgram:1.1.0](master-data/FluidsProgram.1.1.0.md)|data.FluidIntervals[].FluidsSystem.BarrelFormulation[]|object (default)|-|
|&rarr; [osdu:wks:master-data--FluidsProgram:1.2.0](master-data/FluidsProgram.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--FluidsProgram:1.2.0](master-data/FluidsProgram.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--FluidsProgram:1.2.0](master-data/FluidsProgram.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--FluidsProgram:1.2.0](master-data/FluidsProgram.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--FluidsProgram:1.2.0](master-data/FluidsProgram.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--FluidsProgram:1.2.0](master-data/FluidsProgram.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--FluidsProgram:1.2.0](master-data/FluidsProgram.1.2.0.md)|data.FluidIntervals[]|object (default)|-|
|&rarr; [osdu:wks:master-data--FluidsProgram:1.2.0](master-data/FluidsProgram.1.2.0.md)|data.FluidIntervals[].FluidsSystem.FluidProperties[]|object (default)|-|
|&rarr; [osdu:wks:master-data--FluidsProgram:1.2.0](master-data/FluidsProgram.1.2.0.md)|data.FluidIntervals[].FluidsSystem.FluidProperties[].FluidFacets[]|object (default)|-|
|&rarr; [osdu:wks:master-data--FluidsProgram:1.2.0](master-data/FluidsProgram.1.2.0.md)|data.FluidIntervals[].FluidsSystem.BarrelFormulation[]|object (default)|-|
|&rarr; [osdu:wks:master-data--FluidsProgram:1.3.0](master-data/FluidsProgram.1.3.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--FluidsProgram:1.3.0](master-data/FluidsProgram.1.3.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--FluidsProgram:1.3.0](master-data/FluidsProgram.1.3.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--FluidsProgram:1.3.0](master-data/FluidsProgram.1.3.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--FluidsProgram:1.3.0](master-data/FluidsProgram.1.3.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--FluidsProgram:1.3.0](master-data/FluidsProgram.1.3.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--FluidsProgram:1.3.0](master-data/FluidsProgram.1.3.0.md)|data.FluidIntervals[]|object (default)|-|
|&rarr; [osdu:wks:master-data--FluidsProgram:1.3.0](master-data/FluidsProgram.1.3.0.md)|data.FluidIntervals[].FluidsSystem.FluidProperties[]|object (default)|-|
|&rarr; [osdu:wks:master-data--FluidsProgram:1.3.0](master-data/FluidsProgram.1.3.0.md)|data.FluidIntervals[].FluidsSystem.FluidProperties[].FluidFacets[]|object (default)|-|
|&rarr; [osdu:wks:master-data--FluidsProgram:1.3.0](master-data/FluidsProgram.1.3.0.md)|data.FluidIntervals[].FluidsSystem.BarrelFormulation[]|object (default)|-|
|&rarr; [osdu:wks:master-data--FluidsReport:1.0.0](master-data/FluidsReport.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--FluidsReport:1.0.0](master-data/FluidsReport.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--FluidsReport:1.0.0](master-data/FluidsReport.1.0.0.md)|data.Fluid[]|object (default)|-|
|&rarr; [osdu:wks:master-data--FluidsReport:1.0.0](master-data/FluidsReport.1.0.0.md)|data.Fluid[].Rheometer[]|object (default)|-|
|&rarr; [osdu:wks:master-data--FluidsReport:1.0.0](master-data/FluidsReport.1.0.0.md)|data.Fluid[].Rheometer[].RheometerViscosities[]|object (default)|-|
|&rarr; [osdu:wks:master-data--FluidsReport:1.1.0](master-data/FluidsReport.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--FluidsReport:1.1.0](master-data/FluidsReport.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--FluidsReport:1.1.0](master-data/FluidsReport.1.1.0.md)|data.Fluid[]|object (default)|-|
|&rarr; [osdu:wks:master-data--FluidsReport:1.1.0](master-data/FluidsReport.1.1.0.md)|data.Fluid[].Rheometer[]|object (default)|-|
|&rarr; [osdu:wks:master-data--FluidsReport:1.1.0](master-data/FluidsReport.1.1.0.md)|data.Fluid[].Rheometer[].RheometerViscosities[]|object (default)|-|
|&rarr; [osdu:wks:master-data--FluidsReport:1.2.0](master-data/FluidsReport.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--FluidsReport:1.2.0](master-data/FluidsReport.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--FluidsReport:1.2.0](master-data/FluidsReport.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--FluidsReport:1.2.0](master-data/FluidsReport.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--FluidsReport:1.2.0](master-data/FluidsReport.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--FluidsReport:1.2.0](master-data/FluidsReport.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--FluidsReport:1.2.0](master-data/FluidsReport.1.2.0.md)|data.Fluid[]|object (default)|-|
|&rarr; [osdu:wks:master-data--FluidsReport:1.2.0](master-data/FluidsReport.1.2.0.md)|data.Fluid[].Rheometer[]|object (default)|-|
|&rarr; [osdu:wks:master-data--FluidsReport:1.2.0](master-data/FluidsReport.1.2.0.md)|data.Fluid[].Rheometer[].RheometerViscosities[]|object (default)|-|
|&rarr; [osdu:wks:master-data--GenericFacility:1.0.0](master-data/GenericFacility.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--GenericFacility:1.0.0](master-data/GenericFacility.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--GenericFacility:1.0.0](master-data/GenericFacility.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--GenericFacility:1.0.0](master-data/GenericFacility.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--GenericFacility:1.0.0](master-data/GenericFacility.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--GenericFacility:1.0.0](master-data/GenericFacility.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--GenericFacility:1.0.0](master-data/GenericFacility.1.0.0.md)|data.FacilityOperators[]|nested|-|
|&rarr; [osdu:wks:master-data--GenericFacility:1.0.0](master-data/GenericFacility.1.0.0.md)|data.FacilityNameAliases[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--GenericFacility:1.0.0](master-data/GenericFacility.1.0.0.md)|data.FacilityStates[]|nested|-|
|&rarr; [osdu:wks:master-data--GenericFacility:1.0.0](master-data/GenericFacility.1.0.0.md)|data.FacilityEvents[]|nested|-|
|&rarr; [osdu:wks:master-data--GenericFacility:1.0.0](master-data/GenericFacility.1.0.0.md)|data.FacilitySpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--GenericFacility:1.0.1](master-data/GenericFacility.1.0.1.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--GenericFacility:1.0.1](master-data/GenericFacility.1.0.1.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--GenericFacility:1.0.1](master-data/GenericFacility.1.0.1.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--GenericFacility:1.0.1](master-data/GenericFacility.1.0.1.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--GenericFacility:1.0.1](master-data/GenericFacility.1.0.1.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--GenericFacility:1.0.1](master-data/GenericFacility.1.0.1.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--GenericFacility:1.0.1](master-data/GenericFacility.1.0.1.md)|data.FacilityOperators[]|nested|-|
|&rarr; [osdu:wks:master-data--GenericFacility:1.0.1](master-data/GenericFacility.1.0.1.md)|data.FacilityNameAliases[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--GenericFacility:1.0.1](master-data/GenericFacility.1.0.1.md)|data.FacilityStates[]|nested|-|
|&rarr; [osdu:wks:master-data--GenericFacility:1.0.1](master-data/GenericFacility.1.0.1.md)|data.FacilityEvents[]|nested|-|
|&rarr; [osdu:wks:master-data--GenericFacility:1.0.1](master-data/GenericFacility.1.0.1.md)|data.FacilitySpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--GenericMasterData:1.0.0](manifest/GenericMasterData.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--GenericMasterData:1.0.0](manifest/GenericMasterData.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--GenericSite:1.0.0](master-data/GenericSite.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--GenericSite:1.0.0](master-data/GenericSite.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--GenericSite:1.0.0](master-data/GenericSite.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--GenericSite:1.0.0](master-data/GenericSite.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--GenericSite:1.0.0](master-data/GenericSite.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--GenericSite:1.0.0](master-data/GenericSite.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--GenericSite:1.0.0](master-data/GenericSite.1.0.0.md)|data.Remarks[]|flattened|-|
|&rarr; [osdu:wks:master-data--GenericSite:1.1.0](master-data/GenericSite.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--GenericSite:1.1.0](master-data/GenericSite.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--GenericSite:1.1.0](master-data/GenericSite.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--GenericSite:1.1.0](master-data/GenericSite.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--GenericSite:1.1.0](master-data/GenericSite.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--GenericSite:1.1.0](master-data/GenericSite.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--GenericSite:1.1.0](master-data/GenericSite.1.1.0.md)|data.Remarks[]|flattened|-|
|&rarr; [osdu:wks:master-data--GenericSite:1.1.1](master-data/GenericSite.1.1.1.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--GenericSite:1.1.1](master-data/GenericSite.1.1.1.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--GenericSite:1.1.1](master-data/GenericSite.1.1.1.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--GenericSite:1.1.1](master-data/GenericSite.1.1.1.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--GenericSite:1.1.1](master-data/GenericSite.1.1.1.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--GenericSite:1.1.1](master-data/GenericSite.1.1.1.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--GenericSite:1.1.1](master-data/GenericSite.1.1.1.md)|data.Remarks[]|flattened|-|
|&rarr; [osdu:wks:master-data--GeometricTargetSet:1.0.0](master-data/GeometricTargetSet.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--GeometricTargetSet:1.0.0](master-data/GeometricTargetSet.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--GeometricTargetSet:1.0.0](master-data/GeometricTargetSet.1.0.0.md)|data.Targets[]|object (default)|-|
|&rarr; [osdu:wks:master-data--GeometricTargetSet:1.0.0](master-data/GeometricTargetSet.1.0.0.md)|data.Targets[].Geometry.GeometrySections[]|object (default)|-|
|&rarr; [osdu:wks:master-data--GeometricTargetSet:1.1.0](master-data/GeometricTargetSet.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--GeometricTargetSet:1.1.0](master-data/GeometricTargetSet.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--GeometricTargetSet:1.1.0](master-data/GeometricTargetSet.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--GeometricTargetSet:1.1.0](master-data/GeometricTargetSet.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--GeometricTargetSet:1.1.0](master-data/GeometricTargetSet.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--GeometricTargetSet:1.1.0](master-data/GeometricTargetSet.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--GeometricTargetSet:1.1.0](master-data/GeometricTargetSet.1.1.0.md)|data.Targets[]|object (default)|-|
|&rarr; [osdu:wks:master-data--GeometricTargetSet:1.1.0](master-data/GeometricTargetSet.1.1.0.md)|data.Targets[].Geometry.GeometrySections[]|object (default)|-|
|&rarr; [osdu:wks:master-data--GeoPoliticalEntity:1.0.0](master-data/GeoPoliticalEntity.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--GeoPoliticalEntity:1.0.0](master-data/GeoPoliticalEntity.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--GeoPoliticalEntity:1.0.0](master-data/GeoPoliticalEntity.1.0.0.md)|data.GeoPoliticalEntityNameAliases[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--GeoPoliticalEntity:1.1.0](master-data/GeoPoliticalEntity.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--GeoPoliticalEntity:1.1.0](master-data/GeoPoliticalEntity.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--GeoPoliticalEntity:1.1.0](master-data/GeoPoliticalEntity.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--GeoPoliticalEntity:1.1.0](master-data/GeoPoliticalEntity.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--GeoPoliticalEntity:1.1.0](master-data/GeoPoliticalEntity.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--GeoPoliticalEntity:1.1.0](master-data/GeoPoliticalEntity.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--GeoPoliticalEntity:1.1.0](master-data/GeoPoliticalEntity.1.1.0.md)|data.GeoPoliticalEntityNameAliases[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--GravityMagneticAcquisitionSurvey:1.0.0](master-data/GravityMagneticAcquisitionSurvey.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--GravityMagneticAcquisitionSurvey:1.0.0](master-data/GravityMagneticAcquisitionSurvey.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--GravityMagneticAcquisitionSurvey:1.0.0](master-data/GravityMagneticAcquisitionSurvey.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--GravityMagneticAcquisitionSurvey:1.0.0](master-data/GravityMagneticAcquisitionSurvey.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--GravityMagneticAcquisitionSurvey:1.0.0](master-data/GravityMagneticAcquisitionSurvey.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--GravityMagneticAcquisitionSurvey:1.0.0](master-data/GravityMagneticAcquisitionSurvey.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--GravityMagneticAcquisitionSurvey:1.0.0](master-data/GravityMagneticAcquisitionSurvey.1.0.0.md)|data.ProjectNames[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--GravityMagneticAcquisitionSurvey:1.0.0](master-data/GravityMagneticAcquisitionSurvey.1.0.0.md)|data.FundsAuthorizations[]|nested|-|
|&rarr; [osdu:wks:master-data--GravityMagneticAcquisitionSurvey:1.0.0](master-data/GravityMagneticAcquisitionSurvey.1.0.0.md)|data.Contractors[]|nested|-|
|&rarr; [osdu:wks:master-data--GravityMagneticAcquisitionSurvey:1.0.0](master-data/GravityMagneticAcquisitionSurvey.1.0.0.md)|data.Personnel[]|flattened|-|
|&rarr; [osdu:wks:master-data--GravityMagneticAcquisitionSurvey:1.0.0](master-data/GravityMagneticAcquisitionSurvey.1.0.0.md)|data.ProjectSpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--GravityMagneticAcquisitionSurvey:1.0.0](master-data/GravityMagneticAcquisitionSurvey.1.0.0.md)|data.ProjectStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--GravityMagneticAcquisitionSurvey:1.0.0](master-data/GravityMagneticAcquisitionSurvey.1.0.0.md)|data.Parameters[]|nested|-|
|&rarr; [osdu:wks:master-data--GravityMagneticAcquisitionSurvey:1.0.0](master-data/GravityMagneticAcquisitionSurvey.1.0.0.md)|data.Parameters[].Keys[]|object (default)|-|
|&rarr; [osdu:wks:master-data--GravityMagneticAcquisitionSurvey:1.0.0](master-data/GravityMagneticAcquisitionSurvey.1.0.0.md)|data.ActivityStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--GravityMagneticAcquisitionSurvey:1.0.0](master-data/GravityMagneticAcquisitionSurvey.1.0.0.md)|data.EquipmentDetails[]|object (default)|-|
|&rarr; [osdu:wks:master-data--GravityMagneticAcquisitionSurvey:1.0.0](master-data/GravityMagneticAcquisitionSurvey.1.0.0.md)|data.EquipmentDetails[].Remarks[]|object (default)|-|
|&rarr; [osdu:wks:master-data--GravityMagneticAcquisitionSurvey:1.0.0](master-data/GravityMagneticAcquisitionSurvey.1.0.0.md)|data.Remarks[]|object (default)|-|
|&rarr; [osdu:wks:master-data--HoleSection:1.0.0](master-data/HoleSection.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--HoleSection:1.0.0](master-data/HoleSection.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--HoleSection:1.1.0](master-data/HoleSection.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--HoleSection:1.1.0](master-data/HoleSection.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--HoleSection:1.2.0](master-data/HoleSection.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--HoleSection:1.2.0](master-data/HoleSection.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--HoleSection:1.3.0](master-data/HoleSection.1.3.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--HoleSection:1.3.0](master-data/HoleSection.1.3.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--HoleSection:1.3.0](master-data/HoleSection.1.3.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--HoleSection:1.3.0](master-data/HoleSection.1.3.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--HoleSection:1.3.0](master-data/HoleSection.1.3.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--HoleSection:1.3.0](master-data/HoleSection.1.3.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--HoleSection:1.4.0](master-data/HoleSection.1.4.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--HoleSection:1.4.0](master-data/HoleSection.1.4.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--HoleSection:1.4.0](master-data/HoleSection.1.4.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--HoleSection:1.4.0](master-data/HoleSection.1.4.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--HoleSection:1.4.0](master-data/HoleSection.1.4.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--HoleSection:1.4.0](master-data/HoleSection.1.4.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--IsolatedInterval:1.0.0](master-data/IsolatedInterval.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--IsolatedInterval:1.0.0](master-data/IsolatedInterval.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--IsolatedInterval:1.0.0](master-data/IsolatedInterval.1.0.0.md)|data.FacilityOperators[]|nested|-|
|&rarr; [osdu:wks:master-data--IsolatedInterval:1.0.0](master-data/IsolatedInterval.1.0.0.md)|data.FacilityNameAliases[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--IsolatedInterval:1.0.0](master-data/IsolatedInterval.1.0.0.md)|data.FacilityStates[]|nested|-|
|&rarr; [osdu:wks:master-data--IsolatedInterval:1.0.0](master-data/IsolatedInterval.1.0.0.md)|data.FacilityEvents[]|nested|-|
|&rarr; [osdu:wks:master-data--IsolatedInterval:1.0.0](master-data/IsolatedInterval.1.0.0.md)|data.FacilitySpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--IsolatedInterval:1.0.0](master-data/IsolatedInterval.1.0.0.md)|data.IsolatedIntervalBases[]|nested|-|
|&rarr; [osdu:wks:master-data--IsolatedInterval:1.1.0](master-data/IsolatedInterval.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--IsolatedInterval:1.1.0](master-data/IsolatedInterval.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--IsolatedInterval:1.1.0](master-data/IsolatedInterval.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--IsolatedInterval:1.1.0](master-data/IsolatedInterval.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--IsolatedInterval:1.1.0](master-data/IsolatedInterval.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--IsolatedInterval:1.1.0](master-data/IsolatedInterval.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--IsolatedInterval:1.1.0](master-data/IsolatedInterval.1.1.0.md)|data.FacilityOperators[]|nested|-|
|&rarr; [osdu:wks:master-data--IsolatedInterval:1.1.0](master-data/IsolatedInterval.1.1.0.md)|data.FacilityNameAliases[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--IsolatedInterval:1.1.0](master-data/IsolatedInterval.1.1.0.md)|data.FacilityStates[]|nested|-|
|&rarr; [osdu:wks:master-data--IsolatedInterval:1.1.0](master-data/IsolatedInterval.1.1.0.md)|data.FacilityEvents[]|nested|-|
|&rarr; [osdu:wks:master-data--IsolatedInterval:1.1.0](master-data/IsolatedInterval.1.1.0.md)|data.FacilitySpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--IsolatedInterval:1.1.0](master-data/IsolatedInterval.1.1.0.md)|data.IsolatedIntervalBases[]|nested|-|
|&rarr; [osdu:wks:master-data--IsolatedInterval:1.2.0](master-data/IsolatedInterval.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--IsolatedInterval:1.2.0](master-data/IsolatedInterval.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--IsolatedInterval:1.2.0](master-data/IsolatedInterval.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--IsolatedInterval:1.2.0](master-data/IsolatedInterval.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--IsolatedInterval:1.2.0](master-data/IsolatedInterval.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--IsolatedInterval:1.2.0](master-data/IsolatedInterval.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--IsolatedInterval:1.2.0](master-data/IsolatedInterval.1.2.0.md)|data.FacilityOperators[]|nested|-|
|&rarr; [osdu:wks:master-data--IsolatedInterval:1.2.0](master-data/IsolatedInterval.1.2.0.md)|data.FacilityNameAliases[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--IsolatedInterval:1.2.0](master-data/IsolatedInterval.1.2.0.md)|data.FacilityStates[]|nested|-|
|&rarr; [osdu:wks:master-data--IsolatedInterval:1.2.0](master-data/IsolatedInterval.1.2.0.md)|data.FacilityEvents[]|nested|-|
|&rarr; [osdu:wks:master-data--IsolatedInterval:1.2.0](master-data/IsolatedInterval.1.2.0.md)|data.FacilitySpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--IsolatedInterval:1.2.0](master-data/IsolatedInterval.1.2.0.md)|data.IsolatedIntervalBases[]|nested|-|
|&rarr; [osdu:wks:master-data--ModelFeature:1.0.0](master-data/ModelFeature.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--ModelFeature:1.0.0](master-data/ModelFeature.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--ModelFeature:1.1.0](master-data/ModelFeature.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--ModelFeature:1.1.0](master-data/ModelFeature.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--ModelFeature:1.1.0](master-data/ModelFeature.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--ModelFeature:1.1.0](master-data/ModelFeature.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--ModelFeature:1.1.0](master-data/ModelFeature.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--ModelFeature:1.1.0](master-data/ModelFeature.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.0.0](master-data/OperationsReport.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.0.0](master-data/OperationsReport.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.0.0](master-data/OperationsReport.1.0.0.md)|data.BitRecord[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.0.0](master-data/OperationsReport.1.0.0.md)|data.DrillActivity[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.0.0](master-data/OperationsReport.1.0.0.md)|data.DrillActivity[].ProprietaryActivityCode[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.0.0](master-data/OperationsReport.1.0.0.md)|data.WellboreAlias[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.0.0](master-data/OperationsReport.1.0.0.md)|data.StatusInfo[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.0.0](master-data/OperationsReport.1.0.0.md)|data.TimedComments[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.0.0](master-data/OperationsReport.1.0.0.md)|data.Weather[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.0.0](master-data/OperationsReport.1.0.0.md)|data.Personnel[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.0.0](master-data/OperationsReport.1.0.0.md)|data.PumpOp[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.0.0](master-data/OperationsReport.1.0.0.md)|data.MudVolume[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.0.0](master-data/OperationsReport.1.0.0.md)|data.Inventory[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.0.0](master-data/OperationsReport.1.0.0.md)|data.Cost[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.0.0](master-data/OperationsReport.1.0.0.md)|data.HSE[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.0.0](master-data/OperationsReport.1.0.0.md)|data.Incident[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.0.0](master-data/OperationsReport.1.0.0.md)|data.MudLosses[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.0.0](master-data/OperationsReport.1.0.0.md)|data.JobContact[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.0.0](master-data/OperationsReport.1.0.0.md)|data.GasReading[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.1.0](master-data/OperationsReport.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.1.0](master-data/OperationsReport.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.1.0](master-data/OperationsReport.1.1.0.md)|data.BitRecord[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.1.0](master-data/OperationsReport.1.1.0.md)|data.DrillActivity[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--OperationsReport:1.1.0](master-data/OperationsReport.1.1.0.md)|data.DrillActivity[].ProprietaryActivityCode[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--OperationsReport:1.1.0](master-data/OperationsReport.1.1.0.md)|data.OperationsActivity[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.1.0](master-data/OperationsReport.1.1.0.md)|data.OperationsActivity[].ProprietaryActivityCode[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.1.0](master-data/OperationsReport.1.1.0.md)|data.WellboreAlias[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.1.0](master-data/OperationsReport.1.1.0.md)|data.StatusInfo[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.1.0](master-data/OperationsReport.1.1.0.md)|data.TimedComments[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.1.0](master-data/OperationsReport.1.1.0.md)|data.Weather[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.1.0](master-data/OperationsReport.1.1.0.md)|data.Personnel[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.1.0](master-data/OperationsReport.1.1.0.md)|data.PumpOp[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.1.0](master-data/OperationsReport.1.1.0.md)|data.MudVolume[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.1.0](master-data/OperationsReport.1.1.0.md)|data.Inventory[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.1.0](master-data/OperationsReport.1.1.0.md)|data.Cost[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.1.0](master-data/OperationsReport.1.1.0.md)|data.HSE[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.1.0](master-data/OperationsReport.1.1.0.md)|data.Incident[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.1.0](master-data/OperationsReport.1.1.0.md)|data.MudLosses[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.1.0](master-data/OperationsReport.1.1.0.md)|data.JobContact[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.1.0](master-data/OperationsReport.1.1.0.md)|data.GasReading[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.2.0](master-data/OperationsReport.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.2.0](master-data/OperationsReport.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.2.0](master-data/OperationsReport.1.2.0.md)|data.BitRecord[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.2.0](master-data/OperationsReport.1.2.0.md)|data.DrillActivity[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--OperationsReport:1.2.0](master-data/OperationsReport.1.2.0.md)|data.DrillActivity[].ProprietaryActivityCode[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--OperationsReport:1.2.0](master-data/OperationsReport.1.2.0.md)|data.OperationsActivity[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.2.0](master-data/OperationsReport.1.2.0.md)|data.OperationsActivity[].ProprietaryActivityCode[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.2.0](master-data/OperationsReport.1.2.0.md)|data.WellboreAlias[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.2.0](master-data/OperationsReport.1.2.0.md)|data.StatusInfo[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.2.0](master-data/OperationsReport.1.2.0.md)|data.TimedComments[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.2.0](master-data/OperationsReport.1.2.0.md)|data.Weather[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.2.0](master-data/OperationsReport.1.2.0.md)|data.Personnel[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.2.0](master-data/OperationsReport.1.2.0.md)|data.PumpOp[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.2.0](master-data/OperationsReport.1.2.0.md)|data.MudVolume[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.2.0](master-data/OperationsReport.1.2.0.md)|data.Inventory[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.2.0](master-data/OperationsReport.1.2.0.md)|data.Cost[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.2.0](master-data/OperationsReport.1.2.0.md)|data.HSE[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.2.0](master-data/OperationsReport.1.2.0.md)|data.Incident[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.2.0](master-data/OperationsReport.1.2.0.md)|data.MudLosses[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.2.0](master-data/OperationsReport.1.2.0.md)|data.JobContact[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.2.0](master-data/OperationsReport.1.2.0.md)|data.GasReading[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.3.0](master-data/OperationsReport.1.3.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.3.0](master-data/OperationsReport.1.3.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.3.0](master-data/OperationsReport.1.3.0.md)|data.BitRecord[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.3.0](master-data/OperationsReport.1.3.0.md)|data.DrillActivity[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--OperationsReport:1.3.0](master-data/OperationsReport.1.3.0.md)|data.DrillActivity[].ProprietaryActivityCode[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--OperationsReport:1.3.0](master-data/OperationsReport.1.3.0.md)|data.OperationsActivity[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.3.0](master-data/OperationsReport.1.3.0.md)|data.OperationsActivity[].ProprietaryActivityCode[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.3.0](master-data/OperationsReport.1.3.0.md)|data.WellboreAlias[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.3.0](master-data/OperationsReport.1.3.0.md)|data.StatusInfo[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.3.0](master-data/OperationsReport.1.3.0.md)|data.TimedComments[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.3.0](master-data/OperationsReport.1.3.0.md)|data.Weather[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.3.0](master-data/OperationsReport.1.3.0.md)|data.Personnel[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.3.0](master-data/OperationsReport.1.3.0.md)|data.PumpOp[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.3.0](master-data/OperationsReport.1.3.0.md)|data.MudVolume[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.3.0](master-data/OperationsReport.1.3.0.md)|data.Inventory[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.3.0](master-data/OperationsReport.1.3.0.md)|data.Cost[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.3.0](master-data/OperationsReport.1.3.0.md)|data.HSE[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.3.0](master-data/OperationsReport.1.3.0.md)|data.Incident[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.3.0](master-data/OperationsReport.1.3.0.md)|data.MudLosses[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.3.0](master-data/OperationsReport.1.3.0.md)|data.JobContact[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.3.0](master-data/OperationsReport.1.3.0.md)|data.GasReading[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.4.0](master-data/OperationsReport.1.4.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.4.0](master-data/OperationsReport.1.4.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.4.0](master-data/OperationsReport.1.4.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.4.0](master-data/OperationsReport.1.4.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.4.0](master-data/OperationsReport.1.4.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.4.0](master-data/OperationsReport.1.4.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.4.0](master-data/OperationsReport.1.4.0.md)|data.BitRecord[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.4.0](master-data/OperationsReport.1.4.0.md)|data.DrillActivity[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--OperationsReport:1.4.0](master-data/OperationsReport.1.4.0.md)|data.DrillActivity[].ProprietaryActivityCode[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--OperationsReport:1.4.0](master-data/OperationsReport.1.4.0.md)|data.OperationsActivity[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.4.0](master-data/OperationsReport.1.4.0.md)|data.OperationsActivity[].ProprietaryActivityCode[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.4.0](master-data/OperationsReport.1.4.0.md)|data.WellboreAlias[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.4.0](master-data/OperationsReport.1.4.0.md)|data.StatusInfo[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.4.0](master-data/OperationsReport.1.4.0.md)|data.TimedComments[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.4.0](master-data/OperationsReport.1.4.0.md)|data.Weather[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.4.0](master-data/OperationsReport.1.4.0.md)|data.Personnel[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.4.0](master-data/OperationsReport.1.4.0.md)|data.PumpOp[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.4.0](master-data/OperationsReport.1.4.0.md)|data.MudVolume[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.4.0](master-data/OperationsReport.1.4.0.md)|data.Inventory[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.4.0](master-data/OperationsReport.1.4.0.md)|data.Cost[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.4.0](master-data/OperationsReport.1.4.0.md)|data.HSE[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.4.0](master-data/OperationsReport.1.4.0.md)|data.Incident[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.4.0](master-data/OperationsReport.1.4.0.md)|data.MudLosses[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.4.0](master-data/OperationsReport.1.4.0.md)|data.JobContact[]|object (default)|-|
|&rarr; [osdu:wks:master-data--OperationsReport:1.4.0](master-data/OperationsReport.1.4.0.md)|data.GasReading[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Organisation:1.0.0](master-data/Organisation.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--Organisation:1.0.0](master-data/Organisation.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--Organisation:1.0.0](master-data/Organisation.1.0.0.md)|data.OrganisationNameAliases[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--Organisation:1.1.0](master-data/Organisation.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--Organisation:1.1.0](master-data/Organisation.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--Organisation:1.1.0](master-data/Organisation.1.1.0.md)|data.OrganisationNameAliases[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--Organisation:1.2.0](master-data/Organisation.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--Organisation:1.2.0](master-data/Organisation.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--Organisation:1.2.0](master-data/Organisation.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--Organisation:1.2.0](master-data/Organisation.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--Organisation:1.2.0](master-data/Organisation.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--Organisation:1.2.0](master-data/Organisation.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--Organisation:1.2.0](master-data/Organisation.1.2.0.md)|data.OrganisationNameAliases[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--PerforationInterval:1.0.0](master-data/PerforationInterval.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--PerforationInterval:1.0.0](master-data/PerforationInterval.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--PerforationInterval:1.1.0](master-data/PerforationInterval.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--PerforationInterval:1.1.0](master-data/PerforationInterval.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--PerforationInterval:1.1.0](master-data/PerforationInterval.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--PerforationInterval:1.1.0](master-data/PerforationInterval.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--PerforationInterval:1.1.0](master-data/PerforationInterval.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--PerforationInterval:1.1.0](master-data/PerforationInterval.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--PerforationInterval:1.2.0](master-data/PerforationInterval.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--PerforationInterval:1.2.0](master-data/PerforationInterval.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--PerforationInterval:1.2.0](master-data/PerforationInterval.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--PerforationInterval:1.2.0](master-data/PerforationInterval.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--PerforationInterval:1.2.0](master-data/PerforationInterval.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--PerforationInterval:1.2.0](master-data/PerforationInterval.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--PerforationJob:1.0.0](master-data/PerforationJob.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--PerforationJob:1.0.0](master-data/PerforationJob.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--PerforationJob:1.1.0](master-data/PerforationJob.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--PerforationJob:1.1.0](master-data/PerforationJob.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--PerforationJob:1.1.0](master-data/PerforationJob.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--PerforationJob:1.1.0](master-data/PerforationJob.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--PerforationJob:1.1.0](master-data/PerforationJob.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--PerforationJob:1.1.0](master-data/PerforationJob.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--PerforationJob:1.2.0](master-data/PerforationJob.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--PerforationJob:1.2.0](master-data/PerforationJob.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--PerforationJob:1.2.0](master-data/PerforationJob.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--PerforationJob:1.2.0](master-data/PerforationJob.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--PerforationJob:1.2.0](master-data/PerforationJob.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--PerforationJob:1.2.0](master-data/PerforationJob.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--PlannedCementJob:1.0.0](master-data/PlannedCementJob.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--PlannedCementJob:1.0.0](master-data/PlannedCementJob.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--PlannedCementJob:1.0.0](master-data/PlannedCementJob.1.0.0.md)|data.CementStages[]|object (default)|-|
|&rarr; [osdu:wks:master-data--PlannedCementJob:1.0.0](master-data/PlannedCementJob.1.0.0.md)|data.CementStages[].CementingFluid.CementAdditives[]|object (default)|-|
|&rarr; [osdu:wks:master-data--PlannedCementJob:1.1.0](master-data/PlannedCementJob.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--PlannedCementJob:1.1.0](master-data/PlannedCementJob.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--PlannedCementJob:1.1.0](master-data/PlannedCementJob.1.1.0.md)|data.CementStages[]|object (default)|-|
|&rarr; [osdu:wks:master-data--PlannedCementJob:1.1.0](master-data/PlannedCementJob.1.1.0.md)|data.CementStages[].CementingFluid.CementAdditives[]|object (default)|-|
|&rarr; [osdu:wks:master-data--PlannedCementJob:1.2.0](master-data/PlannedCementJob.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--PlannedCementJob:1.2.0](master-data/PlannedCementJob.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--PlannedCementJob:1.2.0](master-data/PlannedCementJob.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--PlannedCementJob:1.2.0](master-data/PlannedCementJob.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--PlannedCementJob:1.2.0](master-data/PlannedCementJob.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--PlannedCementJob:1.2.0](master-data/PlannedCementJob.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--PlannedCementJob:1.2.0](master-data/PlannedCementJob.1.2.0.md)|data.CementStages[]|object (default)|-|
|&rarr; [osdu:wks:master-data--PlannedCementJob:1.2.0](master-data/PlannedCementJob.1.2.0.md)|data.CementStages[].CementingFluid.CementAdditives[]|object (default)|-|
|&rarr; [osdu:wks:master-data--PlannedCementJob:1.3.0](master-data/PlannedCementJob.1.3.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--PlannedCementJob:1.3.0](master-data/PlannedCementJob.1.3.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--PlannedCementJob:1.3.0](master-data/PlannedCementJob.1.3.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--PlannedCementJob:1.3.0](master-data/PlannedCementJob.1.3.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--PlannedCementJob:1.3.0](master-data/PlannedCementJob.1.3.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--PlannedCementJob:1.3.0](master-data/PlannedCementJob.1.3.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--PlannedCementJob:1.3.0](master-data/PlannedCementJob.1.3.0.md)|data.CementStages[]|object (default)|-|
|&rarr; [osdu:wks:master-data--PlannedCementJob:1.3.0](master-data/PlannedCementJob.1.3.0.md)|data.CementStages[].CementingFluid.CementAdditives[]|object (default)|-|
|&rarr; [osdu:wks:master-data--PlannedCementJob:1.4.0](master-data/PlannedCementJob.1.4.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--PlannedCementJob:1.4.0](master-data/PlannedCementJob.1.4.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--PlannedCementJob:1.4.0](master-data/PlannedCementJob.1.4.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--PlannedCementJob:1.4.0](master-data/PlannedCementJob.1.4.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--PlannedCementJob:1.4.0](master-data/PlannedCementJob.1.4.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--PlannedCementJob:1.4.0](master-data/PlannedCementJob.1.4.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--PlannedCementJob:1.4.0](master-data/PlannedCementJob.1.4.0.md)|data.CementStages[]|object (default)|-|
|&rarr; [osdu:wks:master-data--PlannedCementJob:1.4.0](master-data/PlannedCementJob.1.4.0.md)|data.CementStages[].CementingFluid.CementAdditives[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Play:1.0.0](master-data/Play.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--Play:1.0.0](master-data/Play.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--Play:1.0.0](master-data/Play.1.0.0.md)|data.PlayNameAliases[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--Play:1.1.0](master-data/Play.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--Play:1.1.0](master-data/Play.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--Play:1.1.0](master-data/Play.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--Play:1.1.0](master-data/Play.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--Play:1.1.0](master-data/Play.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--Play:1.1.0](master-data/Play.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--Play:1.1.0](master-data/Play.1.1.0.md)|data.PlayNameAliases[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--Prospect:1.0.0](master-data/Prospect.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--Prospect:1.0.0](master-data/Prospect.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--Prospect:1.0.0](master-data/Prospect.1.0.0.md)|data.ProspectNameAliases[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--Prospect:1.1.0](master-data/Prospect.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--Prospect:1.1.0](master-data/Prospect.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--Prospect:1.1.0](master-data/Prospect.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--Prospect:1.1.0](master-data/Prospect.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--Prospect:1.1.0](master-data/Prospect.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--Prospect:1.1.0](master-data/Prospect.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--Prospect:1.1.0](master-data/Prospect.1.1.0.md)|data.ProspectNameAliases[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--ReferenceLevel:1.0.0](master-data/ReferenceLevel.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--ReferenceLevel:1.0.0](master-data/ReferenceLevel.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--ReferenceLevel:1.1.0](master-data/ReferenceLevel.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--ReferenceLevel:1.1.0](master-data/ReferenceLevel.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--ReferenceLevel:1.1.0](master-data/ReferenceLevel.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--ReferenceLevel:1.1.0](master-data/ReferenceLevel.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--ReferenceLevel:1.1.0](master-data/ReferenceLevel.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--ReferenceLevel:1.1.0](master-data/ReferenceLevel.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--Reservoir:0.0.0](master-data/Reservoir.0.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--Reservoir:0.0.0](master-data/Reservoir.0.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--Reservoir:0.0.0](master-data/Reservoir.0.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--Reservoir:0.0.0](master-data/Reservoir.0.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--Reservoir:0.0.0](master-data/Reservoir.0.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--Reservoir:0.0.0](master-data/Reservoir.0.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--Reservoir:1.0.0](master-data/Reservoir.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--Reservoir:1.0.0](master-data/Reservoir.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--Reservoir:1.0.0](master-data/Reservoir.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--Reservoir:1.0.0](master-data/Reservoir.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--Reservoir:1.0.0](master-data/Reservoir.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--Reservoir:1.0.0](master-data/Reservoir.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--Reservoir:1.0.0](master-data/Reservoir.1.0.0.md)|data.Status[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Reservoir:1.1.0](master-data/Reservoir.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--Reservoir:1.1.0](master-data/Reservoir.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--Reservoir:1.1.0](master-data/Reservoir.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--Reservoir:1.1.0](master-data/Reservoir.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--Reservoir:1.1.0](master-data/Reservoir.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--Reservoir:1.1.0](master-data/Reservoir.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--Reservoir:1.1.0](master-data/Reservoir.1.1.0.md)|data.Status[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Reservoir:1.2.0](master-data/Reservoir.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--Reservoir:1.2.0](master-data/Reservoir.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--Reservoir:1.2.0](master-data/Reservoir.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--Reservoir:1.2.0](master-data/Reservoir.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--Reservoir:1.2.0](master-data/Reservoir.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--Reservoir:1.2.0](master-data/Reservoir.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--Reservoir:1.2.0](master-data/Reservoir.1.2.0.md)|data.Status[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Reservoir:1.2.0](master-data/Reservoir.1.2.0.md)|data.Remarks[]|flattened|-|
|&rarr; [osdu:wks:master-data--Reservoir:2.0.0](master-data/Reservoir.2.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--Reservoir:2.0.0](master-data/Reservoir.2.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--Reservoir:2.0.0](master-data/Reservoir.2.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--Reservoir:2.0.0](master-data/Reservoir.2.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--Reservoir:2.0.0](master-data/Reservoir.2.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--Reservoir:2.0.0](master-data/Reservoir.2.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--Reservoir:2.0.0](master-data/Reservoir.2.0.0.md)|data.Remarks[]|flattened|-|
|&rarr; [osdu:wks:master-data--Reservoir:2.0.0](master-data/Reservoir.2.0.0.md)|data.LifeCycleStatuses[]|nested|-|
|&rarr; [osdu:wks:master-data--ReservoirSegment:0.0.0](master-data/ReservoirSegment.0.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--ReservoirSegment:0.0.0](master-data/ReservoirSegment.0.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--ReservoirSegment:0.0.0](master-data/ReservoirSegment.0.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--ReservoirSegment:0.0.0](master-data/ReservoirSegment.0.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--ReservoirSegment:0.0.0](master-data/ReservoirSegment.0.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--ReservoirSegment:0.0.0](master-data/ReservoirSegment.0.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--ReservoirSegment:1.0.0](master-data/ReservoirSegment.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--ReservoirSegment:1.0.0](master-data/ReservoirSegment.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--ReservoirSegment:1.0.0](master-data/ReservoirSegment.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--ReservoirSegment:1.0.0](master-data/ReservoirSegment.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--ReservoirSegment:1.0.0](master-data/ReservoirSegment.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--ReservoirSegment:1.0.0](master-data/ReservoirSegment.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--ReservoirSegment:1.0.0](master-data/ReservoirSegment.1.0.0.md)|data.Status[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ReservoirSegment:1.1.0](master-data/ReservoirSegment.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--ReservoirSegment:1.1.0](master-data/ReservoirSegment.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--ReservoirSegment:1.1.0](master-data/ReservoirSegment.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--ReservoirSegment:1.1.0](master-data/ReservoirSegment.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--ReservoirSegment:1.1.0](master-data/ReservoirSegment.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--ReservoirSegment:1.1.0](master-data/ReservoirSegment.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--ReservoirSegment:1.1.0](master-data/ReservoirSegment.1.1.0.md)|data.Status[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ReservoirSegment:1.2.0](master-data/ReservoirSegment.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--ReservoirSegment:1.2.0](master-data/ReservoirSegment.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--ReservoirSegment:1.2.0](master-data/ReservoirSegment.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--ReservoirSegment:1.2.0](master-data/ReservoirSegment.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--ReservoirSegment:1.2.0](master-data/ReservoirSegment.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--ReservoirSegment:1.2.0](master-data/ReservoirSegment.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--ReservoirSegment:1.2.0](master-data/ReservoirSegment.1.2.0.md)|data.Status[]|object (default)|-|
|&rarr; [osdu:wks:master-data--ReservoirSegment:2.0.0](master-data/ReservoirSegment.2.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--ReservoirSegment:2.0.0](master-data/ReservoirSegment.2.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--ReservoirSegment:2.0.0](master-data/ReservoirSegment.2.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--ReservoirSegment:2.0.0](master-data/ReservoirSegment.2.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--ReservoirSegment:2.0.0](master-data/ReservoirSegment.2.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--ReservoirSegment:2.0.0](master-data/ReservoirSegment.2.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--ReservoirSegment:2.0.0](master-data/ReservoirSegment.2.0.0.md)|data.Remarks[]|flattened|-|
|&rarr; [osdu:wks:master-data--ReservoirSegment:2.0.0](master-data/ReservoirSegment.2.0.0.md)|data.LifeCycleStatuses[]|nested|-|
|&rarr; [osdu:wks:master-data--Rig:1.0.0](master-data/Rig.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--Rig:1.0.0](master-data/Rig.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--Rig:1.0.0](master-data/Rig.1.0.0.md)|data.FacilityOperators[]|nested|-|
|&rarr; [osdu:wks:master-data--Rig:1.0.0](master-data/Rig.1.0.0.md)|data.FacilityNameAliases[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--Rig:1.0.0](master-data/Rig.1.0.0.md)|data.FacilityStates[]|nested|-|
|&rarr; [osdu:wks:master-data--Rig:1.0.0](master-data/Rig.1.0.0.md)|data.FacilityEvents[]|nested|-|
|&rarr; [osdu:wks:master-data--Rig:1.0.0](master-data/Rig.1.0.0.md)|data.FacilitySpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--Rig:1.1.0](master-data/Rig.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--Rig:1.1.0](master-data/Rig.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--Rig:1.1.0](master-data/Rig.1.1.0.md)|data.FacilityOperators[]|nested|-|
|&rarr; [osdu:wks:master-data--Rig:1.1.0](master-data/Rig.1.1.0.md)|data.FacilityNameAliases[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--Rig:1.1.0](master-data/Rig.1.1.0.md)|data.FacilityStates[]|nested|-|
|&rarr; [osdu:wks:master-data--Rig:1.1.0](master-data/Rig.1.1.0.md)|data.FacilityEvents[]|nested|-|
|&rarr; [osdu:wks:master-data--Rig:1.1.0](master-data/Rig.1.1.0.md)|data.FacilitySpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--Rig:1.2.0](master-data/Rig.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--Rig:1.2.0](master-data/Rig.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--Rig:1.2.0](master-data/Rig.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--Rig:1.2.0](master-data/Rig.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--Rig:1.2.0](master-data/Rig.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--Rig:1.2.0](master-data/Rig.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--Rig:1.2.0](master-data/Rig.1.2.0.md)|data.FacilityOperators[]|nested|-|
|&rarr; [osdu:wks:master-data--Rig:1.2.0](master-data/Rig.1.2.0.md)|data.FacilityNameAliases[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--Rig:1.2.0](master-data/Rig.1.2.0.md)|data.FacilityStates[]|nested|-|
|&rarr; [osdu:wks:master-data--Rig:1.2.0](master-data/Rig.1.2.0.md)|data.FacilityEvents[]|nested|-|
|&rarr; [osdu:wks:master-data--Rig:1.2.0](master-data/Rig.1.2.0.md)|data.FacilitySpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--RigUtilization:1.0.0](master-data/RigUtilization.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--RigUtilization:1.0.0](master-data/RigUtilization.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--RigUtilization:1.0.0](master-data/RigUtilization.1.0.0.md)|data.ProjectNames[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--RigUtilization:1.0.0](master-data/RigUtilization.1.0.0.md)|data.FundsAuthorizations[]|nested|-|
|&rarr; [osdu:wks:master-data--RigUtilization:1.0.0](master-data/RigUtilization.1.0.0.md)|data.Contractors[]|nested|-|
|&rarr; [osdu:wks:master-data--RigUtilization:1.0.0](master-data/RigUtilization.1.0.0.md)|data.Personnel[]|flattened|-|
|&rarr; [osdu:wks:master-data--RigUtilization:1.0.0](master-data/RigUtilization.1.0.0.md)|data.ProjectSpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--RigUtilization:1.0.0](master-data/RigUtilization.1.0.0.md)|data.ProjectStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--RigUtilization:1.0.0](master-data/RigUtilization.1.0.0.md)|data.MudPumps[]|object (default)|-|
|&rarr; [osdu:wks:master-data--RigUtilization:1.1.0](master-data/RigUtilization.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--RigUtilization:1.1.0](master-data/RigUtilization.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--RigUtilization:1.1.0](master-data/RigUtilization.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--RigUtilization:1.1.0](master-data/RigUtilization.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--RigUtilization:1.1.0](master-data/RigUtilization.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--RigUtilization:1.1.0](master-data/RigUtilization.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--RigUtilization:1.1.0](master-data/RigUtilization.1.1.0.md)|data.ProjectNames[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--RigUtilization:1.1.0](master-data/RigUtilization.1.1.0.md)|data.FundsAuthorizations[]|nested|-|
|&rarr; [osdu:wks:master-data--RigUtilization:1.1.0](master-data/RigUtilization.1.1.0.md)|data.Contractors[]|nested|-|
|&rarr; [osdu:wks:master-data--RigUtilization:1.1.0](master-data/RigUtilization.1.1.0.md)|data.Personnel[]|flattened|-|
|&rarr; [osdu:wks:master-data--RigUtilization:1.1.0](master-data/RigUtilization.1.1.0.md)|data.ProjectSpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--RigUtilization:1.1.0](master-data/RigUtilization.1.1.0.md)|data.ProjectStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--RigUtilization:1.1.0](master-data/RigUtilization.1.1.0.md)|data.MudPumps[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Risk:1.0.0](master-data/Risk.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--Risk:1.0.0](master-data/Risk.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--Risk:1.0.0](master-data/Risk.1.0.0.md)|data.Preventions[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Risk:1.0.0](master-data/Risk.1.0.0.md)|data.Preventions[].Responsibles[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Risk:1.0.0](master-data/Risk.1.0.0.md)|data.Mitigations[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Risk:1.0.0](master-data/Risk.1.0.0.md)|data.Mitigations[].Responsibles[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Risk:1.0.0](master-data/Risk.1.0.0.md)|data.RiskResponsibles[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Risk:1.1.0](master-data/Risk.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--Risk:1.1.0](master-data/Risk.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--Risk:1.1.0](master-data/Risk.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--Risk:1.1.0](master-data/Risk.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--Risk:1.1.0](master-data/Risk.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--Risk:1.1.0](master-data/Risk.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--Risk:1.1.0](master-data/Risk.1.1.0.md)|data.Preventions[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Risk:1.1.0](master-data/Risk.1.1.0.md)|data.Preventions[].Responsibles[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Risk:1.1.0](master-data/Risk.1.1.0.md)|data.Mitigations[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Risk:1.1.0](master-data/Risk.1.1.0.md)|data.Mitigations[].Responsibles[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Risk:1.1.0](master-data/Risk.1.1.0.md)|data.RiskResponsibles[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Risk:1.2.0](master-data/Risk.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--Risk:1.2.0](master-data/Risk.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--Risk:1.2.0](master-data/Risk.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--Risk:1.2.0](master-data/Risk.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--Risk:1.2.0](master-data/Risk.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--Risk:1.2.0](master-data/Risk.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--Risk:1.2.0](master-data/Risk.1.2.0.md)|data.Preventions[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Risk:1.2.0](master-data/Risk.1.2.0.md)|data.Preventions[].Responsibles[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Risk:1.2.0](master-data/Risk.1.2.0.md)|data.Mitigations[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Risk:1.2.0](master-data/Risk.1.2.0.md)|data.Mitigations[].Responsibles[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Risk:1.2.0](master-data/Risk.1.2.0.md)|data.RiskResponsibles[]|object (default)|-|
|&rarr; [osdu:wks:master-data--RockSample:1.0.0](master-data/RockSample.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--RockSample:1.0.0](master-data/RockSample.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--RockSample:1.0.0](master-data/RockSample.1.0.0.md)|data.SampleStorageLocations[]|flattened|-|
|&rarr; [osdu:wks:master-data--RockSample:1.0.0](master-data/RockSample.1.0.0.md)|data.SampleRemarks[]|flattened|-|
|&rarr; [osdu:wks:master-data--RockSample:1.1.0](master-data/RockSample.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--RockSample:1.1.0](master-data/RockSample.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--RockSample:1.1.0](master-data/RockSample.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--RockSample:1.1.0](master-data/RockSample.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--RockSample:1.1.0](master-data/RockSample.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--RockSample:1.1.0](master-data/RockSample.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--RockSample:1.1.0](master-data/RockSample.1.1.0.md)|data.SampleStorageLocations[]|flattened|-|
|&rarr; [osdu:wks:master-data--RockSample:1.1.0](master-data/RockSample.1.1.0.md)|data.SampleRemarks[]|flattened|-|
|&rarr; [osdu:wks:master-data--RockSample:1.1.1](master-data/RockSample.1.1.1.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--RockSample:1.1.1](master-data/RockSample.1.1.1.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--RockSample:1.1.1](master-data/RockSample.1.1.1.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--RockSample:1.1.1](master-data/RockSample.1.1.1.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--RockSample:1.1.1](master-data/RockSample.1.1.1.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--RockSample:1.1.1](master-data/RockSample.1.1.1.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--RockSample:1.1.1](master-data/RockSample.1.1.1.md)|data.SampleStorageLocations[]|flattened|-|
|&rarr; [osdu:wks:master-data--RockSample:1.1.1](master-data/RockSample.1.1.1.md)|data.SampleRemarks[]|flattened|-|
|&rarr; [osdu:wks:master-data--RockVolumeFeature:1.0.0](master-data/RockVolumeFeature.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--RockVolumeFeature:1.0.0](master-data/RockVolumeFeature.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--RockVolumeFeature:1.1.0](master-data/RockVolumeFeature.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--RockVolumeFeature:1.1.0](master-data/RockVolumeFeature.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--RockVolumeFeature:1.1.0](master-data/RockVolumeFeature.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--RockVolumeFeature:1.1.0](master-data/RockVolumeFeature.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--RockVolumeFeature:1.1.0](master-data/RockVolumeFeature.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--RockVolumeFeature:1.1.0](master-data/RockVolumeFeature.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--Sample:1.0.0](master-data/Sample.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--Sample:1.0.0](master-data/Sample.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--Sample:1.0.0](master-data/Sample.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--Sample:1.0.0](master-data/Sample.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--Sample:1.0.0](master-data/Sample.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--Sample:1.0.0](master-data/Sample.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--Sample:2.0.0](master-data/Sample.2.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--Sample:2.0.0](master-data/Sample.2.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--Sample:2.0.0](master-data/Sample.2.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--Sample:2.0.0](master-data/Sample.2.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--Sample:2.0.0](master-data/Sample.2.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--Sample:2.0.0](master-data/Sample.2.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--Sample:2.0.0](master-data/Sample.2.0.0.md)|data.SampleAcquisition.Remarks[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Sample:2.0.0](master-data/Sample.2.0.0.md)|data.Remarks[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Sample:2.0.0](master-data/Sample.2.0.0.md)|data.RecombinationSpecification.TargetSampleComposition[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Sample:2.0.0](master-data/Sample.2.0.0.md)|data.RecombinationSpecification.Remarks[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Sample:2.0.0](master-data/Sample.2.0.0.md)|data.RecombinationSpecification.RecombinedSampleFraction[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Sample:2.0.0](master-data/Sample.2.0.0.md)|data.SamplePreparation[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Sample:2.0.0](master-data/Sample.2.0.0.md)|data.SamplePreparation[].Remarks[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Sample:2.1.0](master-data/Sample.2.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--Sample:2.1.0](master-data/Sample.2.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--Sample:2.1.0](master-data/Sample.2.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--Sample:2.1.0](master-data/Sample.2.1.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--Sample:2.1.0](master-data/Sample.2.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--Sample:2.1.0](master-data/Sample.2.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--Sample:2.1.0](master-data/Sample.2.1.0.md)|data.SampleAcquisition.Remarks[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Sample:2.1.0](master-data/Sample.2.1.0.md)|data.Remarks[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Sample:2.1.0](master-data/Sample.2.1.0.md)|data.RecombinationSpecification.TargetSampleComposition[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Sample:2.1.0](master-data/Sample.2.1.0.md)|data.RecombinationSpecification.Remarks[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Sample:2.1.0](master-data/Sample.2.1.0.md)|data.RecombinationSpecification.RecombinedSampleFraction[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Sample:2.1.0](master-data/Sample.2.1.0.md)|data.SamplePreparation[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Sample:2.1.0](master-data/Sample.2.1.0.md)|data.SamplePreparation[].Remarks[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Sample:3.0.0](master-data/Sample.3.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--Sample:3.0.0](master-data/Sample.3.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--Sample:3.0.0](master-data/Sample.3.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--Sample:3.0.0](master-data/Sample.3.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--Sample:3.0.0](master-data/Sample.3.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--Sample:3.0.0](master-data/Sample.3.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--Sample:3.0.0](master-data/Sample.3.0.0.md)|data.SampleAcquisition.Remarks[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Sample:3.0.0](master-data/Sample.3.0.0.md)|data.Remarks[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Sample:3.0.0](master-data/Sample.3.0.0.md)|data.RecombinationSpecification.TargetSampleComposition[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Sample:3.0.0](master-data/Sample.3.0.0.md)|data.RecombinationSpecification.Remarks[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Sample:3.0.0](master-data/Sample.3.0.0.md)|data.RecombinationSpecification.RecombinedSampleFraction[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Sample:3.0.0](master-data/Sample.3.0.0.md)|data.SamplePreparation[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Sample:3.0.0](master-data/Sample.3.0.0.md)|data.SamplePreparation[].Remarks[]|object (default)|-|
|&rarr; [osdu:wks:master-data--SampleAcquisitionJob:1.0.0](master-data/SampleAcquisitionJob.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--SampleAcquisitionJob:1.0.0](master-data/SampleAcquisitionJob.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--SampleAcquisitionJob:1.0.0](master-data/SampleAcquisitionJob.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--SampleAcquisitionJob:1.0.0](master-data/SampleAcquisitionJob.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--SampleAcquisitionJob:1.0.0](master-data/SampleAcquisitionJob.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--SampleAcquisitionJob:1.0.0](master-data/SampleAcquisitionJob.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--SampleAcquisitionJob:1.0.0](master-data/SampleAcquisitionJob.1.0.0.md)|data.ProjectNames[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--SampleAcquisitionJob:1.0.0](master-data/SampleAcquisitionJob.1.0.0.md)|data.FundsAuthorizations[]|nested|-|
|&rarr; [osdu:wks:master-data--SampleAcquisitionJob:1.0.0](master-data/SampleAcquisitionJob.1.0.0.md)|data.Contractors[]|nested|-|
|&rarr; [osdu:wks:master-data--SampleAcquisitionJob:1.0.0](master-data/SampleAcquisitionJob.1.0.0.md)|data.Personnel[]|flattened|-|
|&rarr; [osdu:wks:master-data--SampleAcquisitionJob:1.0.0](master-data/SampleAcquisitionJob.1.0.0.md)|data.ProjectSpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--SampleAcquisitionJob:1.0.0](master-data/SampleAcquisitionJob.1.0.0.md)|data.ProjectStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--SampleAcquisitionJob:1.0.0](master-data/SampleAcquisitionJob.1.0.0.md)|data.Parameters[]|nested|-|
|&rarr; [osdu:wks:master-data--SampleAcquisitionJob:1.0.0](master-data/SampleAcquisitionJob.1.0.0.md)|data.Parameters[].Keys[]|object (default)|-|
|&rarr; [osdu:wks:master-data--SampleAcquisitionJob:1.0.0](master-data/SampleAcquisitionJob.1.0.0.md)|data.ActivityStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--SampleChainOfCustodyEvent:1.0.0](master-data/SampleChainOfCustodyEvent.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--SampleChainOfCustodyEvent:1.0.0](master-data/SampleChainOfCustodyEvent.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--SampleChainOfCustodyEvent:1.0.0](master-data/SampleChainOfCustodyEvent.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--SampleChainOfCustodyEvent:1.0.0](master-data/SampleChainOfCustodyEvent.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--SampleChainOfCustodyEvent:1.0.0](master-data/SampleChainOfCustodyEvent.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--SampleChainOfCustodyEvent:1.0.0](master-data/SampleChainOfCustodyEvent.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--SampleChainOfCustodyEvent:1.0.0](master-data/SampleChainOfCustodyEvent.1.0.0.md)|data.Remarks[]|object (default)|-|
|&rarr; [osdu:wks:master-data--SampleChainOfCustodyEvent:1.1.0](master-data/SampleChainOfCustodyEvent.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--SampleChainOfCustodyEvent:1.1.0](master-data/SampleChainOfCustodyEvent.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--SampleChainOfCustodyEvent:1.1.0](master-data/SampleChainOfCustodyEvent.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--SampleChainOfCustodyEvent:1.1.0](master-data/SampleChainOfCustodyEvent.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--SampleChainOfCustodyEvent:1.1.0](master-data/SampleChainOfCustodyEvent.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--SampleChainOfCustodyEvent:1.1.0](master-data/SampleChainOfCustodyEvent.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--SampleChainOfCustodyEvent:1.1.0](master-data/SampleChainOfCustodyEvent.1.1.0.md)|data.Remarks[]|object (default)|-|
|&rarr; [osdu:wks:master-data--SampleContainer:1.0.0](master-data/SampleContainer.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--SampleContainer:1.0.0](master-data/SampleContainer.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--SampleContainer:1.0.0](master-data/SampleContainer.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--SampleContainer:1.0.0](master-data/SampleContainer.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--SampleContainer:1.0.0](master-data/SampleContainer.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--SampleContainer:1.0.0](master-data/SampleContainer.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--SampleContainer:1.0.0](master-data/SampleContainer.1.0.0.md)|data.ContainerCertifications[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Seismic2DInterpretationSet:1.0.0](master-data/Seismic2DInterpretationSet.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--Seismic2DInterpretationSet:1.0.0](master-data/Seismic2DInterpretationSet.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--Seismic2DInterpretationSet:1.0.0](master-data/Seismic2DInterpretationSet.1.0.0.md)|data.ProjectNames[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--Seismic2DInterpretationSet:1.0.0](master-data/Seismic2DInterpretationSet.1.0.0.md)|data.FundsAuthorizations[]|nested|-|
|&rarr; [osdu:wks:master-data--Seismic2DInterpretationSet:1.0.0](master-data/Seismic2DInterpretationSet.1.0.0.md)|data.Contractors[]|nested|-|
|&rarr; [osdu:wks:master-data--Seismic2DInterpretationSet:1.0.0](master-data/Seismic2DInterpretationSet.1.0.0.md)|data.Personnel[]|flattened|-|
|&rarr; [osdu:wks:master-data--Seismic2DInterpretationSet:1.0.0](master-data/Seismic2DInterpretationSet.1.0.0.md)|data.ProjectSpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--Seismic2DInterpretationSet:1.0.0](master-data/Seismic2DInterpretationSet.1.0.0.md)|data.ProjectStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--Seismic2DInterpretationSet:1.0.0](master-data/Seismic2DInterpretationSet.1.0.0.md)|data.SeismicLineGeometries[]|flattened|-|
|&rarr; [osdu:wks:master-data--Seismic2DInterpretationSet:1.1.0](master-data/Seismic2DInterpretationSet.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--Seismic2DInterpretationSet:1.1.0](master-data/Seismic2DInterpretationSet.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--Seismic2DInterpretationSet:1.1.0](master-data/Seismic2DInterpretationSet.1.1.0.md)|data.ProjectNames[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--Seismic2DInterpretationSet:1.1.0](master-data/Seismic2DInterpretationSet.1.1.0.md)|data.FundsAuthorizations[]|nested|-|
|&rarr; [osdu:wks:master-data--Seismic2DInterpretationSet:1.1.0](master-data/Seismic2DInterpretationSet.1.1.0.md)|data.Contractors[]|nested|-|
|&rarr; [osdu:wks:master-data--Seismic2DInterpretationSet:1.1.0](master-data/Seismic2DInterpretationSet.1.1.0.md)|data.Personnel[]|flattened|-|
|&rarr; [osdu:wks:master-data--Seismic2DInterpretationSet:1.1.0](master-data/Seismic2DInterpretationSet.1.1.0.md)|data.ProjectSpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--Seismic2DInterpretationSet:1.1.0](master-data/Seismic2DInterpretationSet.1.1.0.md)|data.ProjectStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--Seismic2DInterpretationSet:1.1.0](master-data/Seismic2DInterpretationSet.1.1.0.md)|data.Parameters[]|nested|-|
|&rarr; [osdu:wks:master-data--Seismic2DInterpretationSet:1.1.0](master-data/Seismic2DInterpretationSet.1.1.0.md)|data.Parameters[].Keys[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Seismic2DInterpretationSet:1.1.0](master-data/Seismic2DInterpretationSet.1.1.0.md)|data.SeismicLineGeometries[]|nested|-|
|&rarr; [osdu:wks:master-data--Seismic2DInterpretationSet:1.2.0](master-data/Seismic2DInterpretationSet.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--Seismic2DInterpretationSet:1.2.0](master-data/Seismic2DInterpretationSet.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--Seismic2DInterpretationSet:1.2.0](master-data/Seismic2DInterpretationSet.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--Seismic2DInterpretationSet:1.2.0](master-data/Seismic2DInterpretationSet.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--Seismic2DInterpretationSet:1.2.0](master-data/Seismic2DInterpretationSet.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--Seismic2DInterpretationSet:1.2.0](master-data/Seismic2DInterpretationSet.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--Seismic2DInterpretationSet:1.2.0](master-data/Seismic2DInterpretationSet.1.2.0.md)|data.ProjectNames[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--Seismic2DInterpretationSet:1.2.0](master-data/Seismic2DInterpretationSet.1.2.0.md)|data.FundsAuthorizations[]|nested|-|
|&rarr; [osdu:wks:master-data--Seismic2DInterpretationSet:1.2.0](master-data/Seismic2DInterpretationSet.1.2.0.md)|data.Contractors[]|nested|-|
|&rarr; [osdu:wks:master-data--Seismic2DInterpretationSet:1.2.0](master-data/Seismic2DInterpretationSet.1.2.0.md)|data.Personnel[]|flattened|-|
|&rarr; [osdu:wks:master-data--Seismic2DInterpretationSet:1.2.0](master-data/Seismic2DInterpretationSet.1.2.0.md)|data.ProjectSpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--Seismic2DInterpretationSet:1.2.0](master-data/Seismic2DInterpretationSet.1.2.0.md)|data.ProjectStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--Seismic2DInterpretationSet:1.2.0](master-data/Seismic2DInterpretationSet.1.2.0.md)|data.Parameters[]|nested|-|
|&rarr; [osdu:wks:master-data--Seismic2DInterpretationSet:1.2.0](master-data/Seismic2DInterpretationSet.1.2.0.md)|data.Parameters[].Keys[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Seismic2DInterpretationSet:1.2.0](master-data/Seismic2DInterpretationSet.1.2.0.md)|data.ActivityStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--Seismic2DInterpretationSet:1.2.0](master-data/Seismic2DInterpretationSet.1.2.0.md)|data.SeismicLineGeometries[]|nested|-|
|&rarr; [osdu:wks:master-data--Seismic3DInterpretationSet:1.0.0](master-data/Seismic3DInterpretationSet.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--Seismic3DInterpretationSet:1.0.0](master-data/Seismic3DInterpretationSet.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--Seismic3DInterpretationSet:1.0.0](master-data/Seismic3DInterpretationSet.1.0.0.md)|data.ProjectNames[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--Seismic3DInterpretationSet:1.0.0](master-data/Seismic3DInterpretationSet.1.0.0.md)|data.FundsAuthorizations[]|nested|-|
|&rarr; [osdu:wks:master-data--Seismic3DInterpretationSet:1.0.0](master-data/Seismic3DInterpretationSet.1.0.0.md)|data.Contractors[]|nested|-|
|&rarr; [osdu:wks:master-data--Seismic3DInterpretationSet:1.0.0](master-data/Seismic3DInterpretationSet.1.0.0.md)|data.Personnel[]|flattened|-|
|&rarr; [osdu:wks:master-data--Seismic3DInterpretationSet:1.0.0](master-data/Seismic3DInterpretationSet.1.0.0.md)|data.ProjectSpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--Seismic3DInterpretationSet:1.0.0](master-data/Seismic3DInterpretationSet.1.0.0.md)|data.ProjectStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--Seismic3DInterpretationSet:1.1.0](master-data/Seismic3DInterpretationSet.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--Seismic3DInterpretationSet:1.1.0](master-data/Seismic3DInterpretationSet.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--Seismic3DInterpretationSet:1.1.0](master-data/Seismic3DInterpretationSet.1.1.0.md)|data.ProjectNames[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--Seismic3DInterpretationSet:1.1.0](master-data/Seismic3DInterpretationSet.1.1.0.md)|data.FundsAuthorizations[]|nested|-|
|&rarr; [osdu:wks:master-data--Seismic3DInterpretationSet:1.1.0](master-data/Seismic3DInterpretationSet.1.1.0.md)|data.Contractors[]|nested|-|
|&rarr; [osdu:wks:master-data--Seismic3DInterpretationSet:1.1.0](master-data/Seismic3DInterpretationSet.1.1.0.md)|data.Personnel[]|flattened|-|
|&rarr; [osdu:wks:master-data--Seismic3DInterpretationSet:1.1.0](master-data/Seismic3DInterpretationSet.1.1.0.md)|data.ProjectSpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--Seismic3DInterpretationSet:1.1.0](master-data/Seismic3DInterpretationSet.1.1.0.md)|data.ProjectStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--Seismic3DInterpretationSet:1.1.0](master-data/Seismic3DInterpretationSet.1.1.0.md)|data.Parameters[]|nested|-|
|&rarr; [osdu:wks:master-data--Seismic3DInterpretationSet:1.1.0](master-data/Seismic3DInterpretationSet.1.1.0.md)|data.Parameters[].Keys[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Seismic3DInterpretationSet:1.2.0](master-data/Seismic3DInterpretationSet.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--Seismic3DInterpretationSet:1.2.0](master-data/Seismic3DInterpretationSet.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--Seismic3DInterpretationSet:1.2.0](master-data/Seismic3DInterpretationSet.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--Seismic3DInterpretationSet:1.2.0](master-data/Seismic3DInterpretationSet.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--Seismic3DInterpretationSet:1.2.0](master-data/Seismic3DInterpretationSet.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--Seismic3DInterpretationSet:1.2.0](master-data/Seismic3DInterpretationSet.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--Seismic3DInterpretationSet:1.2.0](master-data/Seismic3DInterpretationSet.1.2.0.md)|data.ProjectNames[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--Seismic3DInterpretationSet:1.2.0](master-data/Seismic3DInterpretationSet.1.2.0.md)|data.FundsAuthorizations[]|nested|-|
|&rarr; [osdu:wks:master-data--Seismic3DInterpretationSet:1.2.0](master-data/Seismic3DInterpretationSet.1.2.0.md)|data.Contractors[]|nested|-|
|&rarr; [osdu:wks:master-data--Seismic3DInterpretationSet:1.2.0](master-data/Seismic3DInterpretationSet.1.2.0.md)|data.Personnel[]|flattened|-|
|&rarr; [osdu:wks:master-data--Seismic3DInterpretationSet:1.2.0](master-data/Seismic3DInterpretationSet.1.2.0.md)|data.ProjectSpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--Seismic3DInterpretationSet:1.2.0](master-data/Seismic3DInterpretationSet.1.2.0.md)|data.ProjectStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--Seismic3DInterpretationSet:1.2.0](master-data/Seismic3DInterpretationSet.1.2.0.md)|data.Parameters[]|nested|-|
|&rarr; [osdu:wks:master-data--Seismic3DInterpretationSet:1.2.0](master-data/Seismic3DInterpretationSet.1.2.0.md)|data.Parameters[].Keys[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Seismic3DInterpretationSet:1.2.0](master-data/Seismic3DInterpretationSet.1.2.0.md)|data.ActivityStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.0.0](master-data/SeismicAcquisitionSurvey.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.0.0](master-data/SeismicAcquisitionSurvey.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.0.0](master-data/SeismicAcquisitionSurvey.1.0.0.md)|data.ProjectNames[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.0.0](master-data/SeismicAcquisitionSurvey.1.0.0.md)|data.FundsAuthorizations[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.0.0](master-data/SeismicAcquisitionSurvey.1.0.0.md)|data.Contractors[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.0.0](master-data/SeismicAcquisitionSurvey.1.0.0.md)|data.Personnel[]|flattened|-|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.0.0](master-data/SeismicAcquisitionSurvey.1.0.0.md)|data.ProjectSpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.0.0](master-data/SeismicAcquisitionSurvey.1.0.0.md)|data.ProjectStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.1.0](master-data/SeismicAcquisitionSurvey.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.1.0](master-data/SeismicAcquisitionSurvey.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.1.0](master-data/SeismicAcquisitionSurvey.1.1.0.md)|data.ProjectNames[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.1.0](master-data/SeismicAcquisitionSurvey.1.1.0.md)|data.FundsAuthorizations[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.1.0](master-data/SeismicAcquisitionSurvey.1.1.0.md)|data.Contractors[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.1.0](master-data/SeismicAcquisitionSurvey.1.1.0.md)|data.Personnel[]|flattened|-|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.1.0](master-data/SeismicAcquisitionSurvey.1.1.0.md)|data.ProjectSpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.1.0](master-data/SeismicAcquisitionSurvey.1.1.0.md)|data.ProjectStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.1.0](master-data/SeismicAcquisitionSurvey.1.1.0.md)|data.Parameters[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.1.0](master-data/SeismicAcquisitionSurvey.1.1.0.md)|data.Parameters[].Keys[]|object (default)|-|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.1.0](master-data/SeismicAcquisitionSurvey.1.1.0.md)|data.SourceConfigurations[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.1.0](master-data/SeismicAcquisitionSurvey.1.1.0.md)|data.ReceiverConfigurations[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.2.0](master-data/SeismicAcquisitionSurvey.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.2.0](master-data/SeismicAcquisitionSurvey.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.2.0](master-data/SeismicAcquisitionSurvey.1.2.0.md)|data.ProjectNames[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.2.0](master-data/SeismicAcquisitionSurvey.1.2.0.md)|data.FundsAuthorizations[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.2.0](master-data/SeismicAcquisitionSurvey.1.2.0.md)|data.Contractors[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.2.0](master-data/SeismicAcquisitionSurvey.1.2.0.md)|data.Personnel[]|flattened|-|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.2.0](master-data/SeismicAcquisitionSurvey.1.2.0.md)|data.ProjectSpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.2.0](master-data/SeismicAcquisitionSurvey.1.2.0.md)|data.ProjectStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.2.0](master-data/SeismicAcquisitionSurvey.1.2.0.md)|data.Parameters[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.2.0](master-data/SeismicAcquisitionSurvey.1.2.0.md)|data.Parameters[].Keys[]|object (default)|-|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.2.0](master-data/SeismicAcquisitionSurvey.1.2.0.md)|data.SourceConfigurations[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.2.0](master-data/SeismicAcquisitionSurvey.1.2.0.md)|data.ReceiverConfigurations[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.3.0](master-data/SeismicAcquisitionSurvey.1.3.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.3.0](master-data/SeismicAcquisitionSurvey.1.3.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.3.0](master-data/SeismicAcquisitionSurvey.1.3.0.md)|data.ProjectNames[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.3.0](master-data/SeismicAcquisitionSurvey.1.3.0.md)|data.FundsAuthorizations[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.3.0](master-data/SeismicAcquisitionSurvey.1.3.0.md)|data.Contractors[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.3.0](master-data/SeismicAcquisitionSurvey.1.3.0.md)|data.Personnel[]|flattened|-|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.3.0](master-data/SeismicAcquisitionSurvey.1.3.0.md)|data.ProjectSpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.3.0](master-data/SeismicAcquisitionSurvey.1.3.0.md)|data.ProjectStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.3.0](master-data/SeismicAcquisitionSurvey.1.3.0.md)|data.Parameters[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.3.0](master-data/SeismicAcquisitionSurvey.1.3.0.md)|data.Parameters[].Keys[]|object (default)|-|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.3.0](master-data/SeismicAcquisitionSurvey.1.3.0.md)|data.ActivityStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.3.0](master-data/SeismicAcquisitionSurvey.1.3.0.md)|data.SourceConfigurations[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.3.0](master-data/SeismicAcquisitionSurvey.1.3.0.md)|data.ReceiverConfigurations[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.4.0](master-data/SeismicAcquisitionSurvey.1.4.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.4.0](master-data/SeismicAcquisitionSurvey.1.4.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.4.0](master-data/SeismicAcquisitionSurvey.1.4.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.4.0](master-data/SeismicAcquisitionSurvey.1.4.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.4.0](master-data/SeismicAcquisitionSurvey.1.4.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.4.0](master-data/SeismicAcquisitionSurvey.1.4.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.4.0](master-data/SeismicAcquisitionSurvey.1.4.0.md)|data.ProjectNames[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.4.0](master-data/SeismicAcquisitionSurvey.1.4.0.md)|data.FundsAuthorizations[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.4.0](master-data/SeismicAcquisitionSurvey.1.4.0.md)|data.Contractors[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.4.0](master-data/SeismicAcquisitionSurvey.1.4.0.md)|data.Personnel[]|flattened|-|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.4.0](master-data/SeismicAcquisitionSurvey.1.4.0.md)|data.ProjectSpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.4.0](master-data/SeismicAcquisitionSurvey.1.4.0.md)|data.ProjectStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.4.0](master-data/SeismicAcquisitionSurvey.1.4.0.md)|data.Parameters[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.4.0](master-data/SeismicAcquisitionSurvey.1.4.0.md)|data.Parameters[].Keys[]|object (default)|-|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.4.0](master-data/SeismicAcquisitionSurvey.1.4.0.md)|data.ActivityStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.4.0](master-data/SeismicAcquisitionSurvey.1.4.0.md)|data.SourceConfigurations[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.4.0](master-data/SeismicAcquisitionSurvey.1.4.0.md)|data.ReceiverConfigurations[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.0.0](master-data/SeismicProcessingProject.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.0.0](master-data/SeismicProcessingProject.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.0.0](master-data/SeismicProcessingProject.1.0.0.md)|data.ProjectNames[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.0.0](master-data/SeismicProcessingProject.1.0.0.md)|data.FundsAuthorizations[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.0.0](master-data/SeismicProcessingProject.1.0.0.md)|data.Contractors[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.0.0](master-data/SeismicProcessingProject.1.0.0.md)|data.Personnel[]|flattened|-|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.0.0](master-data/SeismicProcessingProject.1.0.0.md)|data.ProjectSpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.0.0](master-data/SeismicProcessingProject.1.0.0.md)|data.ProjectStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.1.0](master-data/SeismicProcessingProject.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.1.0](master-data/SeismicProcessingProject.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.1.0](master-data/SeismicProcessingProject.1.1.0.md)|data.ProjectNames[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.1.0](master-data/SeismicProcessingProject.1.1.0.md)|data.FundsAuthorizations[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.1.0](master-data/SeismicProcessingProject.1.1.0.md)|data.Contractors[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.1.0](master-data/SeismicProcessingProject.1.1.0.md)|data.Personnel[]|flattened|-|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.1.0](master-data/SeismicProcessingProject.1.1.0.md)|data.ProjectSpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.1.0](master-data/SeismicProcessingProject.1.1.0.md)|data.ProjectStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.1.0](master-data/SeismicProcessingProject.1.1.0.md)|data.Parameters[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.1.0](master-data/SeismicProcessingProject.1.1.0.md)|data.Parameters[].Keys[]|object (default)|-|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.2.0](master-data/SeismicProcessingProject.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.2.0](master-data/SeismicProcessingProject.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.2.0](master-data/SeismicProcessingProject.1.2.0.md)|data.ProjectNames[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.2.0](master-data/SeismicProcessingProject.1.2.0.md)|data.FundsAuthorizations[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.2.0](master-data/SeismicProcessingProject.1.2.0.md)|data.Contractors[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.2.0](master-data/SeismicProcessingProject.1.2.0.md)|data.Personnel[]|flattened|-|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.2.0](master-data/SeismicProcessingProject.1.2.0.md)|data.ProjectSpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.2.0](master-data/SeismicProcessingProject.1.2.0.md)|data.ProjectStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.2.0](master-data/SeismicProcessingProject.1.2.0.md)|data.Parameters[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.2.0](master-data/SeismicProcessingProject.1.2.0.md)|data.Parameters[].Keys[]|object (default)|-|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.3.0](master-data/SeismicProcessingProject.1.3.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.3.0](master-data/SeismicProcessingProject.1.3.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.3.0](master-data/SeismicProcessingProject.1.3.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.3.0](master-data/SeismicProcessingProject.1.3.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.3.0](master-data/SeismicProcessingProject.1.3.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.3.0](master-data/SeismicProcessingProject.1.3.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.3.0](master-data/SeismicProcessingProject.1.3.0.md)|data.ProjectNames[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.3.0](master-data/SeismicProcessingProject.1.3.0.md)|data.FundsAuthorizations[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.3.0](master-data/SeismicProcessingProject.1.3.0.md)|data.Contractors[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.3.0](master-data/SeismicProcessingProject.1.3.0.md)|data.Personnel[]|flattened|-|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.3.0](master-data/SeismicProcessingProject.1.3.0.md)|data.ProjectSpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.3.0](master-data/SeismicProcessingProject.1.3.0.md)|data.ProjectStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.3.0](master-data/SeismicProcessingProject.1.3.0.md)|data.Parameters[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.3.0](master-data/SeismicProcessingProject.1.3.0.md)|data.Parameters[].Keys[]|object (default)|-|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.3.0](master-data/SeismicProcessingProject.1.3.0.md)|data.ActivityStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.4.0](master-data/SeismicProcessingProject.1.4.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.4.0](master-data/SeismicProcessingProject.1.4.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.4.0](master-data/SeismicProcessingProject.1.4.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.4.0](master-data/SeismicProcessingProject.1.4.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.4.0](master-data/SeismicProcessingProject.1.4.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.4.0](master-data/SeismicProcessingProject.1.4.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.4.0](master-data/SeismicProcessingProject.1.4.0.md)|data.ProjectNames[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.4.0](master-data/SeismicProcessingProject.1.4.0.md)|data.FundsAuthorizations[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.4.0](master-data/SeismicProcessingProject.1.4.0.md)|data.Contractors[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.4.0](master-data/SeismicProcessingProject.1.4.0.md)|data.Personnel[]|flattened|-|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.4.0](master-data/SeismicProcessingProject.1.4.0.md)|data.ProjectSpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.4.0](master-data/SeismicProcessingProject.1.4.0.md)|data.ProjectStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.4.0](master-data/SeismicProcessingProject.1.4.0.md)|data.Parameters[]|nested|-|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.4.0](master-data/SeismicProcessingProject.1.4.0.md)|data.Parameters[].Keys[]|object (default)|-|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.4.0](master-data/SeismicProcessingProject.1.4.0.md)|data.ActivityStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--StorageFacility:1.0.0](master-data/StorageFacility.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--StorageFacility:1.0.0](master-data/StorageFacility.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--StorageFacility:1.0.0](master-data/StorageFacility.1.0.0.md)|data.FacilityOperators[]|nested|-|
|&rarr; [osdu:wks:master-data--StorageFacility:1.0.0](master-data/StorageFacility.1.0.0.md)|data.FacilityNameAliases[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--StorageFacility:1.0.0](master-data/StorageFacility.1.0.0.md)|data.FacilityStates[]|nested|-|
|&rarr; [osdu:wks:master-data--StorageFacility:1.0.0](master-data/StorageFacility.1.0.0.md)|data.FacilityEvents[]|nested|-|
|&rarr; [osdu:wks:master-data--StorageFacility:1.0.0](master-data/StorageFacility.1.0.0.md)|data.FacilitySpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--StorageFacility:1.1.0](master-data/StorageFacility.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--StorageFacility:1.1.0](master-data/StorageFacility.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--StorageFacility:1.1.0](master-data/StorageFacility.1.1.0.md)|data.FacilityOperators[]|nested|-|
|&rarr; [osdu:wks:master-data--StorageFacility:1.1.0](master-data/StorageFacility.1.1.0.md)|data.FacilityNameAliases[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--StorageFacility:1.1.0](master-data/StorageFacility.1.1.0.md)|data.FacilityStates[]|nested|-|
|&rarr; [osdu:wks:master-data--StorageFacility:1.1.0](master-data/StorageFacility.1.1.0.md)|data.FacilityEvents[]|nested|-|
|&rarr; [osdu:wks:master-data--StorageFacility:1.1.0](master-data/StorageFacility.1.1.0.md)|data.FacilitySpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--StorageFacility:1.2.0](master-data/StorageFacility.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--StorageFacility:1.2.0](master-data/StorageFacility.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--StorageFacility:1.2.0](master-data/StorageFacility.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--StorageFacility:1.2.0](master-data/StorageFacility.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--StorageFacility:1.2.0](master-data/StorageFacility.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--StorageFacility:1.2.0](master-data/StorageFacility.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--StorageFacility:1.2.0](master-data/StorageFacility.1.2.0.md)|data.FacilityOperators[]|nested|-|
|&rarr; [osdu:wks:master-data--StorageFacility:1.2.0](master-data/StorageFacility.1.2.0.md)|data.FacilityNameAliases[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--StorageFacility:1.2.0](master-data/StorageFacility.1.2.0.md)|data.FacilityStates[]|nested|-|
|&rarr; [osdu:wks:master-data--StorageFacility:1.2.0](master-data/StorageFacility.1.2.0.md)|data.FacilityEvents[]|nested|-|
|&rarr; [osdu:wks:master-data--StorageFacility:1.2.0](master-data/StorageFacility.1.2.0.md)|data.FacilitySpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--SurveyProgram:1.0.0](master-data/SurveyProgram.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--SurveyProgram:1.0.0](master-data/SurveyProgram.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--SurveyProgram:1.0.0](master-data/SurveyProgram.1.0.0.md)|data.ProjectNames[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--SurveyProgram:1.0.0](master-data/SurveyProgram.1.0.0.md)|data.FundsAuthorizations[]|nested|-|
|&rarr; [osdu:wks:master-data--SurveyProgram:1.0.0](master-data/SurveyProgram.1.0.0.md)|data.Contractors[]|nested|-|
|&rarr; [osdu:wks:master-data--SurveyProgram:1.0.0](master-data/SurveyProgram.1.0.0.md)|data.Personnel[]|flattened|-|
|&rarr; [osdu:wks:master-data--SurveyProgram:1.0.0](master-data/SurveyProgram.1.0.0.md)|data.ProjectSpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--SurveyProgram:1.0.0](master-data/SurveyProgram.1.0.0.md)|data.ProjectStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--SurveyProgram:1.0.0](master-data/SurveyProgram.1.0.0.md)|data.SurveySections[]|object (default)|-|
|&rarr; [osdu:wks:master-data--SurveyProgram:1.1.0](master-data/SurveyProgram.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--SurveyProgram:1.1.0](master-data/SurveyProgram.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--SurveyProgram:1.1.0](master-data/SurveyProgram.1.1.0.md)|data.ProjectNames[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--SurveyProgram:1.1.0](master-data/SurveyProgram.1.1.0.md)|data.FundsAuthorizations[]|nested|-|
|&rarr; [osdu:wks:master-data--SurveyProgram:1.1.0](master-data/SurveyProgram.1.1.0.md)|data.Contractors[]|nested|-|
|&rarr; [osdu:wks:master-data--SurveyProgram:1.1.0](master-data/SurveyProgram.1.1.0.md)|data.Personnel[]|flattened|-|
|&rarr; [osdu:wks:master-data--SurveyProgram:1.1.0](master-data/SurveyProgram.1.1.0.md)|data.ProjectSpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--SurveyProgram:1.1.0](master-data/SurveyProgram.1.1.0.md)|data.ProjectStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--SurveyProgram:1.1.0](master-data/SurveyProgram.1.1.0.md)|data.SurveySections[]|object (default)|-|
|&rarr; [osdu:wks:master-data--SurveyProgram:1.2.0](master-data/SurveyProgram.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--SurveyProgram:1.2.0](master-data/SurveyProgram.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--SurveyProgram:1.2.0](master-data/SurveyProgram.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--SurveyProgram:1.2.0](master-data/SurveyProgram.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--SurveyProgram:1.2.0](master-data/SurveyProgram.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--SurveyProgram:1.2.0](master-data/SurveyProgram.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--SurveyProgram:1.2.0](master-data/SurveyProgram.1.2.0.md)|data.ProjectNames[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--SurveyProgram:1.2.0](master-data/SurveyProgram.1.2.0.md)|data.FundsAuthorizations[]|nested|-|
|&rarr; [osdu:wks:master-data--SurveyProgram:1.2.0](master-data/SurveyProgram.1.2.0.md)|data.Contractors[]|nested|-|
|&rarr; [osdu:wks:master-data--SurveyProgram:1.2.0](master-data/SurveyProgram.1.2.0.md)|data.Personnel[]|flattened|-|
|&rarr; [osdu:wks:master-data--SurveyProgram:1.2.0](master-data/SurveyProgram.1.2.0.md)|data.ProjectSpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--SurveyProgram:1.2.0](master-data/SurveyProgram.1.2.0.md)|data.ProjectStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--SurveyProgram:1.2.0](master-data/SurveyProgram.1.2.0.md)|data.SurveySections[]|object (default)|-|
|&rarr; [osdu:wks:master-data--TubularAssembly:2.0.0](master-data/TubularAssembly.2.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--TubularAssembly:2.0.0](master-data/TubularAssembly.2.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--TubularAssembly:2.0.0](master-data/TubularAssembly.2.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--TubularAssembly:2.0.0](master-data/TubularAssembly.2.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--TubularAssembly:2.0.0](master-data/TubularAssembly.2.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--TubularAssembly:2.0.0](master-data/TubularAssembly.2.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--TubularAssembly:2.0.0](master-data/TubularAssembly.2.0.0.md)|data.TubularAssemblyStates[]|nested|-|
|&rarr; [osdu:wks:master-data--TubularAssembly:2.1.0](master-data/TubularAssembly.2.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--TubularAssembly:2.1.0](master-data/TubularAssembly.2.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--TubularAssembly:2.1.0](master-data/TubularAssembly.2.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--TubularAssembly:2.1.0](master-data/TubularAssembly.2.1.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--TubularAssembly:2.1.0](master-data/TubularAssembly.2.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--TubularAssembly:2.1.0](master-data/TubularAssembly.2.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--TubularAssembly:2.1.0](master-data/TubularAssembly.2.1.0.md)|data.TubularAssemblyStates[]|nested|-|
|&rarr; [osdu:wks:master-data--TubularComponent:2.0.0](master-data/TubularComponent.2.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--TubularComponent:2.0.0](master-data/TubularComponent.2.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--TubularComponent:2.0.0](master-data/TubularComponent.2.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--TubularComponent:2.0.0](master-data/TubularComponent.2.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--TubularComponent:2.0.0](master-data/TubularComponent.2.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--TubularComponent:2.0.0](master-data/TubularComponent.2.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--TubularComponent:2.1.0](master-data/TubularComponent.2.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--TubularComponent:2.1.0](master-data/TubularComponent.2.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--TubularComponent:2.1.0](master-data/TubularComponent.2.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--TubularComponent:2.1.0](master-data/TubularComponent.2.1.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--TubularComponent:2.1.0](master-data/TubularComponent.2.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--TubularComponent:2.1.0](master-data/TubularComponent.2.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--TubularComponent:2.2.0](master-data/TubularComponent.2.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--TubularComponent:2.2.0](master-data/TubularComponent.2.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--TubularComponent:2.2.0](master-data/TubularComponent.2.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--TubularComponent:2.2.0](master-data/TubularComponent.2.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--TubularComponent:2.2.0](master-data/TubularComponent.2.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--TubularComponent:2.2.0](master-data/TubularComponent.2.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--TubularComponent:2.2.0](master-data/TubularComponent.2.2.0.md)|data.Nozzles[]|nested|-|
|&rarr; [osdu:wks:master-data--TubularComponent:2.2.0](master-data/TubularComponent.2.2.0.md)|data.Sensors[]|nested|-|
|&rarr; [osdu:wks:master-data--TubularComponent:2.3.0](master-data/TubularComponent.2.3.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--TubularComponent:2.3.0](master-data/TubularComponent.2.3.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--TubularComponent:2.3.0](master-data/TubularComponent.2.3.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--TubularComponent:2.3.0](master-data/TubularComponent.2.3.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--TubularComponent:2.3.0](master-data/TubularComponent.2.3.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--TubularComponent:2.3.0](master-data/TubularComponent.2.3.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--TubularComponent:2.3.0](master-data/TubularComponent.2.3.0.md)|data.Nozzles[]|nested|-|
|&rarr; [osdu:wks:master-data--TubularComponent:2.3.0](master-data/TubularComponent.2.3.0.md)|data.Sensors[]|nested|-|
|&rarr; [osdu:wks:master-data--TubularComponent:2.3.0](master-data/TubularComponent.2.3.0.md)|data.Connections[]|nested|-|
|&rarr; [osdu:wks:master-data--TubularComponent:2.4.0](master-data/TubularComponent.2.4.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--TubularComponent:2.4.0](master-data/TubularComponent.2.4.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--TubularComponent:2.4.0](master-data/TubularComponent.2.4.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--TubularComponent:2.4.0](master-data/TubularComponent.2.4.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--TubularComponent:2.4.0](master-data/TubularComponent.2.4.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--TubularComponent:2.4.0](master-data/TubularComponent.2.4.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--TubularComponent:2.4.0](master-data/TubularComponent.2.4.0.md)|data.Nozzles[]|nested|-|
|&rarr; [osdu:wks:master-data--TubularComponent:2.4.0](master-data/TubularComponent.2.4.0.md)|data.Sensors[]|nested|-|
|&rarr; [osdu:wks:master-data--TubularComponent:2.4.0](master-data/TubularComponent.2.4.0.md)|data.Connections[]|nested|-|
|&rarr; [osdu:wks:master-data--TubularComponent:2.4.0](master-data/TubularComponent.2.4.0.md)|data.Motor.PressureLossCurve[]|object (default)|-|
|&rarr; [osdu:wks:master-data--TubularComponent:2.4.0](master-data/TubularComponent.2.4.0.md)|data.RotarySteerableSystem.PressureLossCurve[]|object (default)|-|
|&rarr; [osdu:wks:master-data--TubularExternalComponent:2.0.0](master-data/TubularExternalComponent.2.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--TubularExternalComponent:2.0.0](master-data/TubularExternalComponent.2.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--TubularExternalComponent:2.0.0](master-data/TubularExternalComponent.2.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--TubularExternalComponent:2.0.0](master-data/TubularExternalComponent.2.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--TubularExternalComponent:2.0.0](master-data/TubularExternalComponent.2.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--TubularExternalComponent:2.0.0](master-data/TubularExternalComponent.2.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--TubularUmbilical:2.0.0](master-data/TubularUmbilical.2.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--TubularUmbilical:2.0.0](master-data/TubularUmbilical.2.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--TubularUmbilical:2.0.0](master-data/TubularUmbilical.2.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--TubularUmbilical:2.0.0](master-data/TubularUmbilical.2.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--TubularUmbilical:2.0.0](master-data/TubularUmbilical.2.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--TubularUmbilical:2.0.0](master-data/TubularUmbilical.2.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--UserProfile:1.0.0](master-data/UserProfile.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--UserProfile:1.0.0](master-data/UserProfile.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--UserProfile:1.0.0](master-data/UserProfile.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--UserProfile:1.0.0](master-data/UserProfile.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--UserProfile:1.0.0](master-data/UserProfile.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--UserProfile:1.0.0](master-data/UserProfile.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--UserProfile:1.0.0](master-data/UserProfile.1.0.0.md)|data.UserDataGovernanceRoles[]|nested|-|
|&rarr; [osdu:wks:master-data--Well:1.0.0](master-data/Well.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--Well:1.0.0](master-data/Well.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--Well:1.0.0](master-data/Well.1.0.0.md)|data.FacilityOperators[]|nested|-|
|&rarr; [osdu:wks:master-data--Well:1.0.0](master-data/Well.1.0.0.md)|data.FacilityNameAliases[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--Well:1.0.0](master-data/Well.1.0.0.md)|data.FacilityStates[]|nested|-|
|&rarr; [osdu:wks:master-data--Well:1.0.0](master-data/Well.1.0.0.md)|data.FacilityEvents[]|nested|-|
|&rarr; [osdu:wks:master-data--Well:1.0.0](master-data/Well.1.0.0.md)|data.FacilitySpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--Well:1.0.0](master-data/Well.1.0.0.md)|data.VerticalMeasurements[]|nested|-|
|&rarr; [osdu:wks:master-data--Well:1.1.0](master-data/Well.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--Well:1.1.0](master-data/Well.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--Well:1.1.0](master-data/Well.1.1.0.md)|data.FacilityOperators[]|nested|-|
|&rarr; [osdu:wks:master-data--Well:1.1.0](master-data/Well.1.1.0.md)|data.FacilityNameAliases[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--Well:1.1.0](master-data/Well.1.1.0.md)|data.FacilityStates[]|nested|-|
|&rarr; [osdu:wks:master-data--Well:1.1.0](master-data/Well.1.1.0.md)|data.FacilityEvents[]|nested|-|
|&rarr; [osdu:wks:master-data--Well:1.1.0](master-data/Well.1.1.0.md)|data.FacilitySpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--Well:1.1.0](master-data/Well.1.1.0.md)|data.VerticalMeasurements[]|nested|-|
|&rarr; [osdu:wks:master-data--Well:1.1.0](master-data/Well.1.1.0.md)|data.HistoricalInterests[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Well:1.2.0](master-data/Well.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--Well:1.2.0](master-data/Well.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--Well:1.2.0](master-data/Well.1.2.0.md)|data.FacilityOperators[]|nested|-|
|&rarr; [osdu:wks:master-data--Well:1.2.0](master-data/Well.1.2.0.md)|data.FacilityNameAliases[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--Well:1.2.0](master-data/Well.1.2.0.md)|data.FacilityStates[]|nested|-|
|&rarr; [osdu:wks:master-data--Well:1.2.0](master-data/Well.1.2.0.md)|data.FacilityEvents[]|nested|-|
|&rarr; [osdu:wks:master-data--Well:1.2.0](master-data/Well.1.2.0.md)|data.FacilitySpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--Well:1.2.0](master-data/Well.1.2.0.md)|data.VerticalMeasurements[]|nested|-|
|&rarr; [osdu:wks:master-data--Well:1.2.0](master-data/Well.1.2.0.md)|data.HistoricalInterests[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Well:1.3.0](master-data/Well.1.3.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--Well:1.3.0](master-data/Well.1.3.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--Well:1.3.0](master-data/Well.1.3.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--Well:1.3.0](master-data/Well.1.3.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--Well:1.3.0](master-data/Well.1.3.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--Well:1.3.0](master-data/Well.1.3.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--Well:1.3.0](master-data/Well.1.3.0.md)|data.FacilityOperators[]|nested|-|
|&rarr; [osdu:wks:master-data--Well:1.3.0](master-data/Well.1.3.0.md)|data.FacilityNameAliases[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--Well:1.3.0](master-data/Well.1.3.0.md)|data.FacilityStates[]|nested|-|
|&rarr; [osdu:wks:master-data--Well:1.3.0](master-data/Well.1.3.0.md)|data.FacilityEvents[]|nested|-|
|&rarr; [osdu:wks:master-data--Well:1.3.0](master-data/Well.1.3.0.md)|data.FacilitySpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--Well:1.3.0](master-data/Well.1.3.0.md)|data.VerticalMeasurements[]|nested|-|
|&rarr; [osdu:wks:master-data--Well:1.3.0](master-data/Well.1.3.0.md)|data.HistoricalInterests[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Well:1.4.0](master-data/Well.1.4.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--Well:1.4.0](master-data/Well.1.4.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--Well:1.4.0](master-data/Well.1.4.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--Well:1.4.0](master-data/Well.1.4.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--Well:1.4.0](master-data/Well.1.4.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--Well:1.4.0](master-data/Well.1.4.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--Well:1.4.0](master-data/Well.1.4.0.md)|data.FacilityOperators[]|nested|-|
|&rarr; [osdu:wks:master-data--Well:1.4.0](master-data/Well.1.4.0.md)|data.FacilityNameAliases[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--Well:1.4.0](master-data/Well.1.4.0.md)|data.FacilityStates[]|nested|-|
|&rarr; [osdu:wks:master-data--Well:1.4.0](master-data/Well.1.4.0.md)|data.FacilityEvents[]|nested|-|
|&rarr; [osdu:wks:master-data--Well:1.4.0](master-data/Well.1.4.0.md)|data.FacilitySpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--Well:1.4.0](master-data/Well.1.4.0.md)|data.VerticalMeasurements[]|nested|-|
|&rarr; [osdu:wks:master-data--Well:1.4.0](master-data/Well.1.4.0.md)|data.HistoricalInterests[]|object (default)|-|
|&rarr; [osdu:wks:master-data--WellActivity:1.0.0](master-data/WellActivity.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--WellActivity:1.0.0](master-data/WellActivity.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--WellActivity:1.0.0](master-data/WellActivity.1.0.0.md)|data.ProjectNames[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--WellActivity:1.0.0](master-data/WellActivity.1.0.0.md)|data.FundsAuthorizations[]|nested|-|
|&rarr; [osdu:wks:master-data--WellActivity:1.0.0](master-data/WellActivity.1.0.0.md)|data.Contractors[]|nested|-|
|&rarr; [osdu:wks:master-data--WellActivity:1.0.0](master-data/WellActivity.1.0.0.md)|data.Personnel[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellActivity:1.0.0](master-data/WellActivity.1.0.0.md)|data.ProjectSpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellActivity:1.0.0](master-data/WellActivity.1.0.0.md)|data.ProjectStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellActivity:1.0.0](master-data/WellActivity.1.0.0.md)|data.Parameters[]|nested|-|
|&rarr; [osdu:wks:master-data--WellActivity:1.0.0](master-data/WellActivity.1.0.0.md)|data.Parameters[].Keys[]|object (default)|-|
|&rarr; [osdu:wks:master-data--WellActivity:1.0.0](master-data/WellActivity.1.0.0.md)|data.ActivityStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellActivity:1.1.0](master-data/WellActivity.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--WellActivity:1.1.0](master-data/WellActivity.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--WellActivity:1.1.0](master-data/WellActivity.1.1.0.md)|data.ProjectNames[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--WellActivity:1.1.0](master-data/WellActivity.1.1.0.md)|data.FundsAuthorizations[]|nested|-|
|&rarr; [osdu:wks:master-data--WellActivity:1.1.0](master-data/WellActivity.1.1.0.md)|data.Contractors[]|nested|-|
|&rarr; [osdu:wks:master-data--WellActivity:1.1.0](master-data/WellActivity.1.1.0.md)|data.Personnel[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellActivity:1.1.0](master-data/WellActivity.1.1.0.md)|data.ProjectSpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellActivity:1.1.0](master-data/WellActivity.1.1.0.md)|data.ProjectStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellActivity:1.1.0](master-data/WellActivity.1.1.0.md)|data.Parameters[]|nested|-|
|&rarr; [osdu:wks:master-data--WellActivity:1.1.0](master-data/WellActivity.1.1.0.md)|data.Parameters[].Keys[]|object (default)|-|
|&rarr; [osdu:wks:master-data--WellActivity:1.1.0](master-data/WellActivity.1.1.0.md)|data.ActivityStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellActivity:1.1.0](master-data/WellActivity.1.1.0.md)|data.RigAssignments[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellActivity:1.2.0](master-data/WellActivity.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--WellActivity:1.2.0](master-data/WellActivity.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--WellActivity:1.2.0](master-data/WellActivity.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--WellActivity:1.2.0](master-data/WellActivity.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellActivity:1.2.0](master-data/WellActivity.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellActivity:1.2.0](master-data/WellActivity.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellActivity:1.2.0](master-data/WellActivity.1.2.0.md)|data.ProjectNames[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--WellActivity:1.2.0](master-data/WellActivity.1.2.0.md)|data.FundsAuthorizations[]|nested|-|
|&rarr; [osdu:wks:master-data--WellActivity:1.2.0](master-data/WellActivity.1.2.0.md)|data.Contractors[]|nested|-|
|&rarr; [osdu:wks:master-data--WellActivity:1.2.0](master-data/WellActivity.1.2.0.md)|data.Personnel[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellActivity:1.2.0](master-data/WellActivity.1.2.0.md)|data.ProjectSpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellActivity:1.2.0](master-data/WellActivity.1.2.0.md)|data.ProjectStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellActivity:1.2.0](master-data/WellActivity.1.2.0.md)|data.Parameters[]|nested|-|
|&rarr; [osdu:wks:master-data--WellActivity:1.2.0](master-data/WellActivity.1.2.0.md)|data.Parameters[].Keys[]|object (default)|-|
|&rarr; [osdu:wks:master-data--WellActivity:1.2.0](master-data/WellActivity.1.2.0.md)|data.ActivityStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellActivity:1.2.0](master-data/WellActivity.1.2.0.md)|data.RigAssignments[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellActivityProgram:1.0.0](master-data/WellActivityProgram.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--WellActivityProgram:1.0.0](master-data/WellActivityProgram.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--WellActivityProgram:1.0.0](master-data/WellActivityProgram.1.0.0.md)|data.ProjectNames[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--WellActivityProgram:1.0.0](master-data/WellActivityProgram.1.0.0.md)|data.FundsAuthorizations[]|nested|-|
|&rarr; [osdu:wks:master-data--WellActivityProgram:1.0.0](master-data/WellActivityProgram.1.0.0.md)|data.Contractors[]|nested|-|
|&rarr; [osdu:wks:master-data--WellActivityProgram:1.0.0](master-data/WellActivityProgram.1.0.0.md)|data.Personnel[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellActivityProgram:1.0.0](master-data/WellActivityProgram.1.0.0.md)|data.ProjectSpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellActivityProgram:1.0.0](master-data/WellActivityProgram.1.0.0.md)|data.ProjectStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellActivityProgram:1.0.0](master-data/WellActivityProgram.1.0.0.md)|data.Phases[]|object (default)|-|
|&rarr; [osdu:wks:master-data--WellActivityProgram:1.1.0](master-data/WellActivityProgram.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--WellActivityProgram:1.1.0](master-data/WellActivityProgram.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--WellActivityProgram:1.1.0](master-data/WellActivityProgram.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--WellActivityProgram:1.1.0](master-data/WellActivityProgram.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellActivityProgram:1.1.0](master-data/WellActivityProgram.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellActivityProgram:1.1.0](master-data/WellActivityProgram.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellActivityProgram:1.1.0](master-data/WellActivityProgram.1.1.0.md)|data.ProjectNames[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--WellActivityProgram:1.1.0](master-data/WellActivityProgram.1.1.0.md)|data.FundsAuthorizations[]|nested|-|
|&rarr; [osdu:wks:master-data--WellActivityProgram:1.1.0](master-data/WellActivityProgram.1.1.0.md)|data.Contractors[]|nested|-|
|&rarr; [osdu:wks:master-data--WellActivityProgram:1.1.0](master-data/WellActivityProgram.1.1.0.md)|data.Personnel[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellActivityProgram:1.1.0](master-data/WellActivityProgram.1.1.0.md)|data.ProjectSpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellActivityProgram:1.1.0](master-data/WellActivityProgram.1.1.0.md)|data.ProjectStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellActivityProgram:1.1.0](master-data/WellActivityProgram.1.1.0.md)|data.Phases[]|object (default)|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.0.0](master-data/WellBarrierElementTest.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.0.0](master-data/WellBarrierElementTest.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.0.0](master-data/WellBarrierElementTest.1.0.0.md)|data.ProjectNames[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.0.0](master-data/WellBarrierElementTest.1.0.0.md)|data.FundsAuthorizations[]|nested|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.0.0](master-data/WellBarrierElementTest.1.0.0.md)|data.Contractors[]|nested|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.0.0](master-data/WellBarrierElementTest.1.0.0.md)|data.Personnel[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.0.0](master-data/WellBarrierElementTest.1.0.0.md)|data.ProjectSpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.0.0](master-data/WellBarrierElementTest.1.0.0.md)|data.ProjectStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.0.0](master-data/WellBarrierElementTest.1.0.0.md)|data.TestSteps[]|object (default)|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.0.0](master-data/WellBarrierElementTest.1.0.0.md)|data.TestSteps[].HighPressureCriteria[]|object (default)|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.0.0](master-data/WellBarrierElementTest.1.0.0.md)|data.TestSteps[].LowPressureCriteria[]|object (default)|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.0.0](master-data/WellBarrierElementTest.1.0.0.md)|data.TestSteps[].ComponentVolumesTestSystem[]|object (default)|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.0.0](master-data/WellBarrierElementTest.1.0.0.md)|data.TestSteps[].ExpectedVolumesPumped[]|object (default)|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.0.0](master-data/WellBarrierElementTest.1.0.0.md)|data.TestSteps[].ExpectedVolumesBledBack[]|object (default)|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.0.0](master-data/WellBarrierElementTest.1.0.0.md)|data.TestSteps[].TestFluids[]|object (default)|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.1.0](master-data/WellBarrierElementTest.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.1.0](master-data/WellBarrierElementTest.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.1.0](master-data/WellBarrierElementTest.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.1.0](master-data/WellBarrierElementTest.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.1.0](master-data/WellBarrierElementTest.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.1.0](master-data/WellBarrierElementTest.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.1.0](master-data/WellBarrierElementTest.1.1.0.md)|data.ProjectNames[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.1.0](master-data/WellBarrierElementTest.1.1.0.md)|data.FundsAuthorizations[]|nested|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.1.0](master-data/WellBarrierElementTest.1.1.0.md)|data.Contractors[]|nested|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.1.0](master-data/WellBarrierElementTest.1.1.0.md)|data.Personnel[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.1.0](master-data/WellBarrierElementTest.1.1.0.md)|data.ProjectSpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.1.0](master-data/WellBarrierElementTest.1.1.0.md)|data.ProjectStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.1.0](master-data/WellBarrierElementTest.1.1.0.md)|data.TestSteps[]|object (default)|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.1.0](master-data/WellBarrierElementTest.1.1.0.md)|data.TestSteps[].HighPressureCriteria[]|object (default)|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.1.0](master-data/WellBarrierElementTest.1.1.0.md)|data.TestSteps[].LowPressureCriteria[]|object (default)|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.1.0](master-data/WellBarrierElementTest.1.1.0.md)|data.TestSteps[].ComponentVolumesTestSystem[]|object (default)|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.1.0](master-data/WellBarrierElementTest.1.1.0.md)|data.TestSteps[].ExpectedVolumesPumped[]|object (default)|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.1.0](master-data/WellBarrierElementTest.1.1.0.md)|data.TestSteps[].ExpectedVolumesBledBack[]|object (default)|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.1.0](master-data/WellBarrierElementTest.1.1.0.md)|data.TestSteps[].TestFluids[]|object (default)|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.2.0](master-data/WellBarrierElementTest.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.2.0](master-data/WellBarrierElementTest.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.2.0](master-data/WellBarrierElementTest.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.2.0](master-data/WellBarrierElementTest.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.2.0](master-data/WellBarrierElementTest.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.2.0](master-data/WellBarrierElementTest.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.2.0](master-data/WellBarrierElementTest.1.2.0.md)|data.ProjectNames[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.2.0](master-data/WellBarrierElementTest.1.2.0.md)|data.FundsAuthorizations[]|nested|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.2.0](master-data/WellBarrierElementTest.1.2.0.md)|data.Contractors[]|nested|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.2.0](master-data/WellBarrierElementTest.1.2.0.md)|data.Personnel[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.2.0](master-data/WellBarrierElementTest.1.2.0.md)|data.ProjectSpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.2.0](master-data/WellBarrierElementTest.1.2.0.md)|data.ProjectStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.2.0](master-data/WellBarrierElementTest.1.2.0.md)|data.TestSteps[]|object (default)|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.2.0](master-data/WellBarrierElementTest.1.2.0.md)|data.TestSteps[].HighPressureCriteria[]|object (default)|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.2.0](master-data/WellBarrierElementTest.1.2.0.md)|data.TestSteps[].LowPressureCriteria[]|object (default)|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.2.0](master-data/WellBarrierElementTest.1.2.0.md)|data.TestSteps[].ComponentVolumesTestSystem[]|object (default)|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.2.0](master-data/WellBarrierElementTest.1.2.0.md)|data.TestSteps[].ExpectedVolumesPumped[]|object (default)|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.2.0](master-data/WellBarrierElementTest.1.2.0.md)|data.TestSteps[].ExpectedVolumesBledBack[]|object (default)|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.2.0](master-data/WellBarrierElementTest.1.2.0.md)|data.TestSteps[].TestFluids[]|object (default)|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.3.0](master-data/WellBarrierElementTest.1.3.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.3.0](master-data/WellBarrierElementTest.1.3.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.3.0](master-data/WellBarrierElementTest.1.3.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.3.0](master-data/WellBarrierElementTest.1.3.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.3.0](master-data/WellBarrierElementTest.1.3.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.3.0](master-data/WellBarrierElementTest.1.3.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.3.0](master-data/WellBarrierElementTest.1.3.0.md)|data.ProjectNames[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.3.0](master-data/WellBarrierElementTest.1.3.0.md)|data.FundsAuthorizations[]|nested|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.3.0](master-data/WellBarrierElementTest.1.3.0.md)|data.Contractors[]|nested|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.3.0](master-data/WellBarrierElementTest.1.3.0.md)|data.Personnel[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.3.0](master-data/WellBarrierElementTest.1.3.0.md)|data.ProjectSpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.3.0](master-data/WellBarrierElementTest.1.3.0.md)|data.ProjectStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.3.0](master-data/WellBarrierElementTest.1.3.0.md)|data.TestSteps[]|object (default)|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.3.0](master-data/WellBarrierElementTest.1.3.0.md)|data.TestSteps[].HighPressureCriteria[]|object (default)|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.3.0](master-data/WellBarrierElementTest.1.3.0.md)|data.TestSteps[].LowPressureCriteria[]|object (default)|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.3.0](master-data/WellBarrierElementTest.1.3.0.md)|data.TestSteps[].ComponentVolumesTestSystem[]|object (default)|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.3.0](master-data/WellBarrierElementTest.1.3.0.md)|data.TestSteps[].ExpectedVolumesPumped[]|object (default)|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.3.0](master-data/WellBarrierElementTest.1.3.0.md)|data.TestSteps[].ExpectedVolumesBledBack[]|object (default)|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.3.0](master-data/WellBarrierElementTest.1.3.0.md)|data.TestSteps[].TestFluids[]|object (default)|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.3.0](master-data/WellBarrierElementTest.1.3.0.md)|data.TestSteps[].ActualVolumesPumped[]|object (default)|-|
|&rarr; [osdu:wks:master-data--WellBarrierElementTest:1.3.0](master-data/WellBarrierElementTest.1.3.0.md)|data.TestSteps[].ActualVolumesBledBack[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.0.0](master-data/Wellbore.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.0.0](master-data/Wellbore.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.0.0](master-data/Wellbore.1.0.0.md)|data.FacilityOperators[]|nested|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.0.0](master-data/Wellbore.1.0.0.md)|data.FacilityNameAliases[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--Wellbore:1.0.0](master-data/Wellbore.1.0.0.md)|data.FacilityStates[]|nested|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.0.0](master-data/Wellbore.1.0.0.md)|data.FacilityEvents[]|nested|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.0.0](master-data/Wellbore.1.0.0.md)|data.FacilitySpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.0.0](master-data/Wellbore.1.0.0.md)|data.VerticalMeasurements[]|nested|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.0.0](master-data/Wellbore.1.0.0.md)|data.DrillingReasons[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.1.0](master-data/Wellbore.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.1.0](master-data/Wellbore.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.1.0](master-data/Wellbore.1.1.0.md)|data.FacilityOperators[]|nested|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.1.0](master-data/Wellbore.1.1.0.md)|data.FacilityNameAliases[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--Wellbore:1.1.0](master-data/Wellbore.1.1.0.md)|data.FacilityStates[]|nested|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.1.0](master-data/Wellbore.1.1.0.md)|data.FacilityEvents[]|nested|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.1.0](master-data/Wellbore.1.1.0.md)|data.FacilitySpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.1.0](master-data/Wellbore.1.1.0.md)|data.VerticalMeasurements[]|nested|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.1.0](master-data/Wellbore.1.1.0.md)|data.DrillingReasons[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.1.0](master-data/Wellbore.1.1.0.md)|data.HistoricalInterests[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.1.1](master-data/Wellbore.1.1.1.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.1.1](master-data/Wellbore.1.1.1.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.1.1](master-data/Wellbore.1.1.1.md)|data.FacilityOperators[]|nested|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.1.1](master-data/Wellbore.1.1.1.md)|data.FacilityNameAliases[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--Wellbore:1.1.1](master-data/Wellbore.1.1.1.md)|data.FacilityStates[]|nested|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.1.1](master-data/Wellbore.1.1.1.md)|data.FacilityEvents[]|nested|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.1.1](master-data/Wellbore.1.1.1.md)|data.FacilitySpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.1.1](master-data/Wellbore.1.1.1.md)|data.VerticalMeasurements[]|nested|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.1.1](master-data/Wellbore.1.1.1.md)|data.DrillingReasons[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.1.1](master-data/Wellbore.1.1.1.md)|data.HistoricalInterests[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.2.0](master-data/Wellbore.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.2.0](master-data/Wellbore.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.2.0](master-data/Wellbore.1.2.0.md)|data.FacilityOperators[]|nested|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.2.0](master-data/Wellbore.1.2.0.md)|data.FacilityNameAliases[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--Wellbore:1.2.0](master-data/Wellbore.1.2.0.md)|data.FacilityStates[]|nested|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.2.0](master-data/Wellbore.1.2.0.md)|data.FacilityEvents[]|nested|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.2.0](master-data/Wellbore.1.2.0.md)|data.FacilitySpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.2.0](master-data/Wellbore.1.2.0.md)|data.VerticalMeasurements[]|nested|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.2.0](master-data/Wellbore.1.2.0.md)|data.DrillingReasons[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.2.0](master-data/Wellbore.1.2.0.md)|data.HistoricalInterests[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.3.0](master-data/Wellbore.1.3.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.3.0](master-data/Wellbore.1.3.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.3.0](master-data/Wellbore.1.3.0.md)|data.FacilityOperators[]|nested|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.3.0](master-data/Wellbore.1.3.0.md)|data.FacilityNameAliases[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--Wellbore:1.3.0](master-data/Wellbore.1.3.0.md)|data.FacilityStates[]|nested|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.3.0](master-data/Wellbore.1.3.0.md)|data.FacilityEvents[]|nested|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.3.0](master-data/Wellbore.1.3.0.md)|data.FacilitySpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.3.0](master-data/Wellbore.1.3.0.md)|data.VerticalMeasurements[]|nested|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.3.0](master-data/Wellbore.1.3.0.md)|data.DrillingReasons[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.3.0](master-data/Wellbore.1.3.0.md)|data.HistoricalInterests[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.3.0](master-data/Wellbore.1.3.0.md)|data.WellboreCosts[]|nested|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.4.0](master-data/Wellbore.1.4.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.4.0](master-data/Wellbore.1.4.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.4.0](master-data/Wellbore.1.4.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.4.0](master-data/Wellbore.1.4.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.4.0](master-data/Wellbore.1.4.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.4.0](master-data/Wellbore.1.4.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.4.0](master-data/Wellbore.1.4.0.md)|data.FacilityOperators[]|nested|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.4.0](master-data/Wellbore.1.4.0.md)|data.FacilityNameAliases[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--Wellbore:1.4.0](master-data/Wellbore.1.4.0.md)|data.FacilityStates[]|nested|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.4.0](master-data/Wellbore.1.4.0.md)|data.FacilityEvents[]|nested|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.4.0](master-data/Wellbore.1.4.0.md)|data.FacilitySpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.4.0](master-data/Wellbore.1.4.0.md)|data.VerticalMeasurements[]|nested|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.4.0](master-data/Wellbore.1.4.0.md)|data.DrillingReasons[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.4.0](master-data/Wellbore.1.4.0.md)|data.HistoricalInterests[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.4.0](master-data/Wellbore.1.4.0.md)|data.WellboreCosts[]|nested|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.5.0](master-data/Wellbore.1.5.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.5.0](master-data/Wellbore.1.5.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.5.0](master-data/Wellbore.1.5.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.5.0](master-data/Wellbore.1.5.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.5.0](master-data/Wellbore.1.5.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.5.0](master-data/Wellbore.1.5.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.5.0](master-data/Wellbore.1.5.0.md)|data.FacilityOperators[]|nested|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.5.0](master-data/Wellbore.1.5.0.md)|data.FacilityNameAliases[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--Wellbore:1.5.0](master-data/Wellbore.1.5.0.md)|data.FacilityStates[]|nested|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.5.0](master-data/Wellbore.1.5.0.md)|data.FacilityEvents[]|nested|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.5.0](master-data/Wellbore.1.5.0.md)|data.FacilitySpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.5.0](master-data/Wellbore.1.5.0.md)|data.VerticalMeasurements[]|nested|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.5.0](master-data/Wellbore.1.5.0.md)|data.DrillingReasons[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.5.0](master-data/Wellbore.1.5.0.md)|data.HistoricalInterests[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.5.0](master-data/Wellbore.1.5.0.md)|data.WellboreCosts[]|nested|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.5.1](master-data/Wellbore.1.5.1.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.5.1](master-data/Wellbore.1.5.1.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.5.1](master-data/Wellbore.1.5.1.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.5.1](master-data/Wellbore.1.5.1.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.5.1](master-data/Wellbore.1.5.1.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.5.1](master-data/Wellbore.1.5.1.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.5.1](master-data/Wellbore.1.5.1.md)|data.FacilityOperators[]|nested|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.5.1](master-data/Wellbore.1.5.1.md)|data.FacilityNameAliases[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--Wellbore:1.5.1](master-data/Wellbore.1.5.1.md)|data.FacilityStates[]|nested|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.5.1](master-data/Wellbore.1.5.1.md)|data.FacilityEvents[]|nested|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.5.1](master-data/Wellbore.1.5.1.md)|data.FacilitySpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.5.1](master-data/Wellbore.1.5.1.md)|data.VerticalMeasurements[]|nested|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.5.1](master-data/Wellbore.1.5.1.md)|data.DrillingReasons[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.5.1](master-data/Wellbore.1.5.1.md)|data.HistoricalInterests[]|object (default)|-|
|&rarr; [osdu:wks:master-data--Wellbore:1.5.1](master-data/Wellbore.1.5.1.md)|data.WellboreCosts[]|nested|-|
|&rarr; [osdu:wks:master-data--WellboreArchitecture:1.0.0](master-data/WellboreArchitecture.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--WellboreArchitecture:1.0.0](master-data/WellboreArchitecture.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--WellboreArchitecture:1.0.0](master-data/WellboreArchitecture.1.0.0.md)|data.InstalledTubulars[]|object (default)|-|
|&rarr; [osdu:wks:master-data--WellboreArchitecture:1.1.0](master-data/WellboreArchitecture.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--WellboreArchitecture:1.1.0](master-data/WellboreArchitecture.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--WellboreArchitecture:1.1.0](master-data/WellboreArchitecture.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--WellboreArchitecture:1.1.0](master-data/WellboreArchitecture.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellboreArchitecture:1.1.0](master-data/WellboreArchitecture.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellboreArchitecture:1.1.0](master-data/WellboreArchitecture.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellboreArchitecture:1.1.0](master-data/WellboreArchitecture.1.1.0.md)|data.InstalledTubulars[]|object (default)|-|
|&rarr; [osdu:wks:master-data--WellboreArchitecture:1.2.0](master-data/WellboreArchitecture.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--WellboreArchitecture:1.2.0](master-data/WellboreArchitecture.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--WellboreArchitecture:1.2.0](master-data/WellboreArchitecture.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--WellboreArchitecture:1.2.0](master-data/WellboreArchitecture.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellboreArchitecture:1.2.0](master-data/WellboreArchitecture.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellboreArchitecture:1.2.0](master-data/WellboreArchitecture.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellboreArchitecture:1.2.0](master-data/WellboreArchitecture.1.2.0.md)|data.InstalledTubulars[]|object (default)|-|
|&rarr; [osdu:wks:master-data--WellboreHoldUpDepth:1.0.0](master-data/WellboreHoldUpDepth.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--WellboreHoldUpDepth:1.0.0](master-data/WellboreHoldUpDepth.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--WellboreHoldUpDepth:1.0.0](master-data/WellboreHoldUpDepth.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--WellboreHoldUpDepth:1.0.0](master-data/WellboreHoldUpDepth.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellboreHoldUpDepth:1.0.0](master-data/WellboreHoldUpDepth.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellboreHoldUpDepth:1.0.0](master-data/WellboreHoldUpDepth.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellboreHoldUpDepth:1.0.0](master-data/WellboreHoldUpDepth.1.0.0.md)|data.HoldUpDepthStatesID[]|nested|-|
|&rarr; [osdu:wks:master-data--WellboreHoldUpDepth:1.0.0](master-data/WellboreHoldUpDepth.1.0.0.md)|data.Remarks[]|object (default)|-|
|&rarr; [osdu:wks:master-data--WellboreOpening:1.0.0](master-data/WellboreOpening.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--WellboreOpening:1.0.0](master-data/WellboreOpening.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--WellboreOpening:1.0.0](master-data/WellboreOpening.1.0.0.md)|data.WellboreOpeningStates[]|nested|-|
|&rarr; [osdu:wks:master-data--WellboreOpening:1.1.0](master-data/WellboreOpening.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--WellboreOpening:1.1.0](master-data/WellboreOpening.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--WellboreOpening:1.1.0](master-data/WellboreOpening.1.1.0.md)|data.WellboreOpeningStates[]|nested|-|
|&rarr; [osdu:wks:master-data--WellboreOpening:1.2.0](master-data/WellboreOpening.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--WellboreOpening:1.2.0](master-data/WellboreOpening.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--WellboreOpening:1.2.0](master-data/WellboreOpening.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--WellboreOpening:1.2.0](master-data/WellboreOpening.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellboreOpening:1.2.0](master-data/WellboreOpening.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellboreOpening:1.2.0](master-data/WellboreOpening.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellboreOpening:1.2.0](master-data/WellboreOpening.1.2.0.md)|data.WellboreOpeningStates[]|nested|-|
|&rarr; [osdu:wks:master-data--WellLicense:1.0.0](master-data/WellLicense.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--WellLicense:1.0.0](master-data/WellLicense.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--WellLicense:1.0.0](master-data/WellLicense.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--WellLicense:1.0.0](master-data/WellLicense.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellLicense:1.0.0](master-data/WellLicense.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellLicense:1.0.0](master-data/WellLicense.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellLicense:1.0.0](master-data/WellLicense.1.0.0.md)|data.LicenseConditions[]|object (default)|-|
|&rarr; [osdu:wks:master-data--WellLicense:1.0.0](master-data/WellLicense.1.0.0.md)|data.LicenseRemarks[]|object (default)|-|
|&rarr; [osdu:wks:master-data--WellLicense:1.0.0](master-data/WellLicense.1.0.0.md)|data.LicenseServices[]|object (default)|-|
|&rarr; [osdu:wks:master-data--WellLicense:1.0.0](master-data/WellLicense.1.0.0.md)|data.LicenseStates[]|object (default)|-|
|&rarr; [osdu:wks:master-data--WellLicense:1.0.0](master-data/WellLicense.1.0.0.md)|data.LicenseViolations[]|object (default)|-|
|&rarr; [osdu:wks:master-data--WellLogAcquisition:1.0.0](master-data/WellLogAcquisition.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--WellLogAcquisition:1.0.0](master-data/WellLogAcquisition.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--WellLogAcquisition:1.0.0](master-data/WellLogAcquisition.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--WellLogAcquisition:1.0.0](master-data/WellLogAcquisition.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellLogAcquisition:1.0.0](master-data/WellLogAcquisition.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellLogAcquisition:1.0.0](master-data/WellLogAcquisition.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellLogAcquisition:1.0.0](master-data/WellLogAcquisition.1.0.0.md)|data.ProjectNames[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--WellLogAcquisition:1.0.0](master-data/WellLogAcquisition.1.0.0.md)|data.FundsAuthorizations[]|nested|-|
|&rarr; [osdu:wks:master-data--WellLogAcquisition:1.0.0](master-data/WellLogAcquisition.1.0.0.md)|data.Contractors[]|nested|-|
|&rarr; [osdu:wks:master-data--WellLogAcquisition:1.0.0](master-data/WellLogAcquisition.1.0.0.md)|data.Personnel[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellLogAcquisition:1.0.0](master-data/WellLogAcquisition.1.0.0.md)|data.ProjectSpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellLogAcquisition:1.0.0](master-data/WellLogAcquisition.1.0.0.md)|data.ProjectStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellLogAcquisition:1.0.0](master-data/WellLogAcquisition.1.0.0.md)|data.Parameters[]|nested|-|
|&rarr; [osdu:wks:master-data--WellLogAcquisition:1.0.0](master-data/WellLogAcquisition.1.0.0.md)|data.Parameters[].Keys[]|object (default)|-|
|&rarr; [osdu:wks:master-data--WellLogAcquisition:1.0.0](master-data/WellLogAcquisition.1.0.0.md)|data.ActivityStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellLogAcquisition:1.0.0](master-data/WellLogAcquisition.1.0.0.md)|data.LogRuns[]|nested|-|
|&rarr; [osdu:wks:master-data--WellLogAcquisition:1.0.0](master-data/WellLogAcquisition.1.0.0.md)|data.LogRuns[].Remarks[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellLogAcquisition:1.0.0](master-data/WellLogAcquisition.1.0.0.md)|data.LogRuns[].LogPasses[]|nested|-|
|&rarr; [osdu:wks:master-data--WellLogAcquisition:1.0.0](master-data/WellLogAcquisition.1.0.0.md)|data.LogRuns[].LogPasses[].Remarks[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellPlanningWell:1.1.0](master-data/WellPlanningWell.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--WellPlanningWell:1.1.0](master-data/WellPlanningWell.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--WellPlanningWell:1.1.0](master-data/WellPlanningWell.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--WellPlanningWell:1.1.0](master-data/WellPlanningWell.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellPlanningWell:1.1.0](master-data/WellPlanningWell.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellPlanningWell:1.1.0](master-data/WellPlanningWell.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellPlanningWellbore:1.1.0](master-data/WellPlanningWellbore.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--WellPlanningWellbore:1.1.0](master-data/WellPlanningWellbore.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--WellPlanningWellbore:1.1.0](master-data/WellPlanningWellbore.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--WellPlanningWellbore:1.1.0](master-data/WellPlanningWellbore.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellPlanningWellbore:1.1.0](master-data/WellPlanningWellbore.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellPlanningWellbore:1.1.0](master-data/WellPlanningWellbore.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellPlanningWellbore:1.2.0](master-data/WellPlanningWellbore.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--WellPlanningWellbore:1.2.0](master-data/WellPlanningWellbore.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--WellPlanningWellbore:1.2.0](master-data/WellPlanningWellbore.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--WellPlanningWellbore:1.2.0](master-data/WellPlanningWellbore.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellPlanningWellbore:1.2.0](master-data/WellPlanningWellbore.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellPlanningWellbore:1.2.0](master-data/WellPlanningWellbore.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellPlanningWellbore:1.3.0](master-data/WellPlanningWellbore.1.3.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--WellPlanningWellbore:1.3.0](master-data/WellPlanningWellbore.1.3.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--WellPlanningWellbore:1.3.0](master-data/WellPlanningWellbore.1.3.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--WellPlanningWellbore:1.3.0](master-data/WellPlanningWellbore.1.3.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellPlanningWellbore:1.3.0](master-data/WellPlanningWellbore.1.3.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellPlanningWellbore:1.3.0](master-data/WellPlanningWellbore.1.3.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellPlanningWellbore:1.4.0](master-data/WellPlanningWellbore.1.4.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--WellPlanningWellbore:1.4.0](master-data/WellPlanningWellbore.1.4.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--WellPlanningWellbore:1.4.0](master-data/WellPlanningWellbore.1.4.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--WellPlanningWellbore:1.4.0](master-data/WellPlanningWellbore.1.4.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellPlanningWellbore:1.4.0](master-data/WellPlanningWellbore.1.4.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellPlanningWellbore:1.4.0](master-data/WellPlanningWellbore.1.4.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellPressureTestAcquisitionJob:1.0.0](master-data/WellPressureTestAcquisitionJob.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--WellPressureTestAcquisitionJob:1.0.0](master-data/WellPressureTestAcquisitionJob.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--WellPressureTestAcquisitionJob:1.0.0](master-data/WellPressureTestAcquisitionJob.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--WellPressureTestAcquisitionJob:1.0.0](master-data/WellPressureTestAcquisitionJob.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellPressureTestAcquisitionJob:1.0.0](master-data/WellPressureTestAcquisitionJob.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellPressureTestAcquisitionJob:1.0.0](master-data/WellPressureTestAcquisitionJob.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellPressureTestAcquisitionJob:1.0.0](master-data/WellPressureTestAcquisitionJob.1.0.0.md)|data.ProjectNames[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--WellPressureTestAcquisitionJob:1.0.0](master-data/WellPressureTestAcquisitionJob.1.0.0.md)|data.FundsAuthorizations[]|nested|-|
|&rarr; [osdu:wks:master-data--WellPressureTestAcquisitionJob:1.0.0](master-data/WellPressureTestAcquisitionJob.1.0.0.md)|data.Contractors[]|nested|-|
|&rarr; [osdu:wks:master-data--WellPressureTestAcquisitionJob:1.0.0](master-data/WellPressureTestAcquisitionJob.1.0.0.md)|data.Personnel[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellPressureTestAcquisitionJob:1.0.0](master-data/WellPressureTestAcquisitionJob.1.0.0.md)|data.ProjectSpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellPressureTestAcquisitionJob:1.0.0](master-data/WellPressureTestAcquisitionJob.1.0.0.md)|data.ProjectStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellPressureTestAcquisitionJob:1.0.0](master-data/WellPressureTestAcquisitionJob.1.0.0.md)|data.Parameters[]|nested|-|
|&rarr; [osdu:wks:master-data--WellPressureTestAcquisitionJob:1.0.0](master-data/WellPressureTestAcquisitionJob.1.0.0.md)|data.Parameters[].Keys[]|object (default)|-|
|&rarr; [osdu:wks:master-data--WellPressureTestAcquisitionJob:1.0.0](master-data/WellPressureTestAcquisitionJob.1.0.0.md)|data.ActivityStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellPressureTestAcquisitionJob:1.0.0](master-data/WellPressureTestAcquisitionJob.1.0.0.md)|data.PressureTestsAcquisitionRuns[]|nested|-|
|&rarr; [osdu:wks:master-data--WellPressureTestAcquisitionJob:1.0.0](master-data/WellPressureTestAcquisitionJob.1.0.0.md)|data.PressureTestsAcquisitionRuns[].PressureTestsAcquisitionStations[]|nested|-|
|&rarr; [osdu:wks:master-data--WellPressureTestAcquisitionJob:1.1.0](master-data/WellPressureTestAcquisitionJob.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--WellPressureTestAcquisitionJob:1.1.0](master-data/WellPressureTestAcquisitionJob.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--WellPressureTestAcquisitionJob:1.1.0](master-data/WellPressureTestAcquisitionJob.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--WellPressureTestAcquisitionJob:1.1.0](master-data/WellPressureTestAcquisitionJob.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellPressureTestAcquisitionJob:1.1.0](master-data/WellPressureTestAcquisitionJob.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellPressureTestAcquisitionJob:1.1.0](master-data/WellPressureTestAcquisitionJob.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellPressureTestAcquisitionJob:1.1.0](master-data/WellPressureTestAcquisitionJob.1.1.0.md)|data.ProjectNames[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--WellPressureTestAcquisitionJob:1.1.0](master-data/WellPressureTestAcquisitionJob.1.1.0.md)|data.FundsAuthorizations[]|nested|-|
|&rarr; [osdu:wks:master-data--WellPressureTestAcquisitionJob:1.1.0](master-data/WellPressureTestAcquisitionJob.1.1.0.md)|data.Contractors[]|nested|-|
|&rarr; [osdu:wks:master-data--WellPressureTestAcquisitionJob:1.1.0](master-data/WellPressureTestAcquisitionJob.1.1.0.md)|data.Personnel[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellPressureTestAcquisitionJob:1.1.0](master-data/WellPressureTestAcquisitionJob.1.1.0.md)|data.ProjectSpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellPressureTestAcquisitionJob:1.1.0](master-data/WellPressureTestAcquisitionJob.1.1.0.md)|data.ProjectStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellPressureTestAcquisitionJob:1.1.0](master-data/WellPressureTestAcquisitionJob.1.1.0.md)|data.Parameters[]|nested|-|
|&rarr; [osdu:wks:master-data--WellPressureTestAcquisitionJob:1.1.0](master-data/WellPressureTestAcquisitionJob.1.1.0.md)|data.Parameters[].Keys[]|object (default)|-|
|&rarr; [osdu:wks:master-data--WellPressureTestAcquisitionJob:1.1.0](master-data/WellPressureTestAcquisitionJob.1.1.0.md)|data.ActivityStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellPressureTestAcquisitionJob:1.1.0](master-data/WellPressureTestAcquisitionJob.1.1.0.md)|data.PressureTestsAcquisitionRuns[]|nested|-|
|&rarr; [osdu:wks:master-data--WellPressureTestAcquisitionJob:1.1.0](master-data/WellPressureTestAcquisitionJob.1.1.0.md)|data.PressureTestsAcquisitionRuns[].PressureTestsAcquisitionStations[]|nested|-|
|&rarr; [osdu:wks:master-data--WellPressureTestAcquisitionJob:1.2.0](master-data/WellPressureTestAcquisitionJob.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--WellPressureTestAcquisitionJob:1.2.0](master-data/WellPressureTestAcquisitionJob.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--WellPressureTestAcquisitionJob:1.2.0](master-data/WellPressureTestAcquisitionJob.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--WellPressureTestAcquisitionJob:1.2.0](master-data/WellPressureTestAcquisitionJob.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellPressureTestAcquisitionJob:1.2.0](master-data/WellPressureTestAcquisitionJob.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellPressureTestAcquisitionJob:1.2.0](master-data/WellPressureTestAcquisitionJob.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellPressureTestAcquisitionJob:1.2.0](master-data/WellPressureTestAcquisitionJob.1.2.0.md)|data.ProjectNames[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--WellPressureTestAcquisitionJob:1.2.0](master-data/WellPressureTestAcquisitionJob.1.2.0.md)|data.FundsAuthorizations[]|nested|-|
|&rarr; [osdu:wks:master-data--WellPressureTestAcquisitionJob:1.2.0](master-data/WellPressureTestAcquisitionJob.1.2.0.md)|data.Contractors[]|nested|-|
|&rarr; [osdu:wks:master-data--WellPressureTestAcquisitionJob:1.2.0](master-data/WellPressureTestAcquisitionJob.1.2.0.md)|data.Personnel[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellPressureTestAcquisitionJob:1.2.0](master-data/WellPressureTestAcquisitionJob.1.2.0.md)|data.ProjectSpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellPressureTestAcquisitionJob:1.2.0](master-data/WellPressureTestAcquisitionJob.1.2.0.md)|data.ProjectStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellPressureTestAcquisitionJob:1.2.0](master-data/WellPressureTestAcquisitionJob.1.2.0.md)|data.Parameters[]|nested|-|
|&rarr; [osdu:wks:master-data--WellPressureTestAcquisitionJob:1.2.0](master-data/WellPressureTestAcquisitionJob.1.2.0.md)|data.Parameters[].Keys[]|object (default)|-|
|&rarr; [osdu:wks:master-data--WellPressureTestAcquisitionJob:1.2.0](master-data/WellPressureTestAcquisitionJob.1.2.0.md)|data.ActivityStates[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellPressureTestAcquisitionJob:1.2.0](master-data/WellPressureTestAcquisitionJob.1.2.0.md)|data.PressureTestsAcquisitionRuns[]|nested|-|
|&rarr; [osdu:wks:master-data--WellPressureTestAcquisitionJob:1.2.0](master-data/WellPressureTestAcquisitionJob.1.2.0.md)|data.PressureTestsAcquisitionRuns[].PressureTestsAcquisitionStations[]|nested|-|
|&rarr; [osdu:wks:master-data--WellSiteStructure:1.0.0](master-data/WellSiteStructure.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:master-data--WellSiteStructure:1.0.0](master-data/WellSiteStructure.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:master-data--WellSiteStructure:1.0.0](master-data/WellSiteStructure.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:master-data--WellSiteStructure:1.0.0](master-data/WellSiteStructure.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellSiteStructure:1.0.0](master-data/WellSiteStructure.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellSiteStructure:1.0.0](master-data/WellSiteStructure.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellSiteStructure:1.0.0](master-data/WellSiteStructure.1.0.0.md)|data.FacilityOperators[]|nested|-|
|&rarr; [osdu:wks:master-data--WellSiteStructure:1.0.0](master-data/WellSiteStructure.1.0.0.md)|data.FacilityNameAliases[]|object (default)|Deprecated|
|&rarr; [osdu:wks:master-data--WellSiteStructure:1.0.0](master-data/WellSiteStructure.1.0.0.md)|data.FacilityStates[]|nested|-|
|&rarr; [osdu:wks:master-data--WellSiteStructure:1.0.0](master-data/WellSiteStructure.1.0.0.md)|data.FacilityEvents[]|nested|-|
|&rarr; [osdu:wks:master-data--WellSiteStructure:1.0.0](master-data/WellSiteStructure.1.0.0.md)|data.FacilitySpecifications[]|flattened|-|
|&rarr; [osdu:wks:master-data--WellSiteStructure:1.0.0](master-data/WellSiteStructure.1.0.0.md)|data.WellSlots[]|object (default)|-|
|&rarr; [osdu:wks:master-data--WellSiteStructure:1.0.0](master-data/WellSiteStructure.1.0.0.md)|data.VerticalMeasurements[]|nested|-|
|&rarr; [osdu:wks:master-data--WellSiteStructure:1.0.0](master-data/WellSiteStructure.1.0.0.md)|data.Remarks[]|flattened|-|

[Back to TOC](#TOC)

## Group-Type reference-data

|Kind|Cumulative Name|Indexer Hint|Comment|
|----|----|----|----|
|&rarr; [osdu:wks:reference-data--ActivityCode:1.0.0](reference-data/ActivityCode.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ActivityCode:1.0.1](reference-data/ActivityCode.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ActivityLevel:1.0.0](reference-data/ActivityLevel.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ActivityOutcome:1.0.0](reference-data/ActivityOutcome.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ActivityOutcomeDetail:1.0.0](reference-data/ActivityOutcomeDetail.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ActivityStatus:1.0.0](reference-data/ActivityStatus.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ActivityType:1.0.0](reference-data/ActivityType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ActivityType:1.0.1](reference-data/ActivityType.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ActualIndicatorType:1.0.0](reference-data/ActualIndicatorType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--AdditiveRole:1.0.0](reference-data/AdditiveRole.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--AdditiveType:1.0.0](reference-data/AdditiveType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--AdditiveType:1.0.1](reference-data/AdditiveType.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--AddressType:1.0.0](reference-data/AddressType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--AgreementType:1.0.0](reference-data/AgreementType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--AgreementType:1.0.1](reference-data/AgreementType.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--AirborneClearanceMethod:1.0.0](reference-data/AirborneClearanceMethod.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--AirborneInstrumentation:1.0.0](reference-data/AirborneInstrumentation.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--AliasNameType:1.0.0](reference-data/AliasNameType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--AliasNameTypeClass:1.0.0](reference-data/AliasNameTypeClass.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--AmendReason:1.0.0](reference-data/AmendReason.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--AmendReason:1.0.1](reference-data/AmendReason.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--AnisotropyType:1.0.0](reference-data/AnisotropyType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--AnnularFluidType:1.0.0](reference-data/AnnularFluidType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--AquiferStrengthType:1.0.0](reference-data/AquiferStrengthType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--AromaticGCMSCompounds:1.0.0](reference-data/AromaticGCMSCompounds.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ArtefactRole:1.0.0](reference-data/ArtefactRole.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ArtefactRole:1.0.1](reference-data/ArtefactRole.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ArtificialLiftType:1.0.0](reference-data/ArtificialLiftType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--AssessedDecisionQuality:1.0.0](reference-data/AssessedDecisionQuality.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--AuthorityType:1.0.0](reference-data/AuthorityType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--AzimuthReferenceType:1.0.0](reference-data/AzimuthReferenceType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--BasinType:1.0.0](reference-data/BasinType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--BhaStatus:1.0.0](reference-data/BhaStatus.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--BinGridDefinitionMethodType:1.0.0](reference-data/BinGridDefinitionMethodType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--BiostratigraphicCountMethods:1.0.0](reference-data/BiostratigraphicCountMethods.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--BiostratigraphicDiscipline:1.0.0](reference-data/BiostratigraphicDiscipline.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--BiostratigraphicEventType:1.0.0](reference-data/BiostratigraphicEventType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--BiostratigraphicInterpretationType:1.0.0](reference-data/BiostratigraphicInterpretationType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--Biozone:1.0.0](reference-data/Biozone.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--BitDullBearingCode:1.0.0](reference-data/BitDullBearingCode.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--BitDullCode:1.0.0](reference-data/BitDullCode.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--BitDullCode:1.0.1](reference-data/BitDullCode.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--BitDullGaugeCode:1.0.0](reference-data/BitDullGaugeCode.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--BitDullInnerOuter:1.0.0](reference-data/BitDullInnerOuter.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--BitDullLocationCode:1.0.0](reference-data/BitDullLocationCode.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--BitFormationType:1.0.0](reference-data/BitFormationType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--BitReasonPulled:1.0.0](reference-data/BitReasonPulled.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--BitReasonPulledCode:1.0.0](reference-data/BitReasonPulledCode.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--BitType:1.0.0](reference-data/BitType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--BitType:1.0.1](reference-data/BitType.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--BitType:1.0.2](reference-data/BitType.1.0.2.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--BlackOilFlashMechanismApplied:1.0.0](reference-data/BlackOilFlashMechanismApplied.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--BlowoutPreventerComponentType:1.0.0](reference-data/BlowoutPreventerComponentType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--BlowoutPreventerConnectionType:1.0.0](reference-data/BlowoutPreventerConnectionType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--BottomHolePressureType:1.0.0](reference-data/BottomHolePressureType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--BoundaryRelationType:1.0.0](reference-data/BoundaryRelationType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--BulkPyrolysisMethod:1.0.0](reference-data/BulkPyrolysisMethod.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--BusinessAssociateServiceQualityType:1.0.0](reference-data/BusinessAssociateServiceQualityType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--BusinessAssociateServiceType:1.0.0](reference-data/BusinessAssociateServiceType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--BusinessAssociateStatusType:1.0.0](reference-data/BusinessAssociateStatusType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--CalculationMethodType:1.0.0](reference-data/CalculationMethodType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--CasingComponentCatalog:1.0.0](reference-data/CasingComponentCatalog.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--CasingComponentCatalog:1.0.0](reference-data/CasingComponentCatalog.1.0.0.md)|data.Remarks[]|object (default)|-|
|&rarr; [osdu:wks:reference-data--CatalogMapStateType:1.0.0](reference-data/CatalogMapStateType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--CatalogMaterialGrade:1.0.0](reference-data/CatalogMaterialGrade.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--CatalogMaterialGrade:1.0.0](reference-data/CatalogMaterialGrade.1.0.0.md)|data.TensileYields[]|object (default)|-|
|&rarr; [osdu:wks:reference-data--CatalogMaterialGrade:1.0.0](reference-data/CatalogMaterialGrade.1.0.0.md)|data.ThermalExpansions[]|object (default)|-|
|&rarr; [osdu:wks:reference-data--CatalogMaterialGrade:1.0.0](reference-data/CatalogMaterialGrade.1.0.0.md)|data.Densities[]|object (default)|-|
|&rarr; [osdu:wks:reference-data--CatalogMaterialGrade:1.0.0](reference-data/CatalogMaterialGrade.1.0.0.md)|data.Remarks[]|object (default)|-|
|&rarr; [osdu:wks:reference-data--CellShapeType:1.0.0](reference-data/CellShapeType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--CementConstantGasMethod:1.0.0](reference-data/CementConstantGasMethod.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--CementEvalLogType:1.0.0](reference-data/CementEvalLogType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--CementExcessVolCalcMethod:1.0.0](reference-data/CementExcessVolCalcMethod.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--CementFluidProductName:1.0.0](reference-data/CementFluidProductName.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--CementFluidType:1.0.0](reference-data/CementFluidType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--CementGasFoamType:1.0.0](reference-data/CementGasFoamType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--CementJobQuality:1.0.0](reference-data/CementJobQuality.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--CementJobType:1.0.0](reference-data/CementJobType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--CementMassUnitType:1.0.0](reference-data/CementMassUnitType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--CementMixFluidType:1.0.0](reference-data/CementMixFluidType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--CementMudType:1.0.0](reference-data/CementMudType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--CementPlacementMethod:1.0.0](reference-data/CementPlacementMethod.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--CementPlugBaseSupportType:1.0.0](reference-data/CementPlugBaseSupportType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--CementPlugStatusType:1.0.0](reference-data/CementPlugStatusType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--CementPlugType:1.0.0](reference-data/CementPlugType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--CementPumpEquipmentType:1.0.0](reference-data/CementPumpEquipmentType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--CementPumpThroughEquipmentType:1.0.0](reference-data/CementPumpThroughEquipmentType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--CementShoeTestType:1.0.0](reference-data/CementShoeTestType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--CementSlurryClass:1.0.0](reference-data/CementSlurryClass.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--CementSlurryMixMethod:1.0.0](reference-data/CementSlurryMixMethod.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--CementSlurryType:1.0.0](reference-data/CementSlurryType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--CementSqueezeMethod:1.0.0](reference-data/CementSqueezeMethod.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--CementSqueezeObjective:1.0.0](reference-data/CementSqueezeObjective.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--CementSqueezeType:1.0.0](reference-data/CementSqueezeType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--CementStageType:1.0.0](reference-data/CementStageType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--CementTOCLocateMethod:1.0.0](reference-data/CementTOCLocateMethod.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--CementToolType:1.0.0](reference-data/CementToolType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ChokeManifoldType:1.0.0](reference-data/ChokeManifoldType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ChronoStratigraphicScheme:1.0.0](reference-data/ChronoStratigraphicScheme.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ChronoStratigraphy:1.0.0](reference-data/ChronoStratigraphy.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ChronoStratigraphy:1.1.0](reference-data/ChronoStratigraphy.1.1.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--CollaborationProjectLifecycleStatus:1.0.0](reference-data/CollaborationProjectLifecycleStatus.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--CollectionPurpose:1.0.0](reference-data/CollectionPurpose.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ColumnBasedTableType:1.0.0](reference-data/ColumnBasedTableType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ColumnBasedTableType:1.0.0](reference-data/ColumnBasedTableType.1.0.0.md)|data.KeyColumns[]|object (default)|-|
|&rarr; [osdu:wks:reference-data--ColumnBasedTableType:1.0.0](reference-data/ColumnBasedTableType.1.0.0.md)|data.KeyColumns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:reference-data--ColumnBasedTableType:1.0.0](reference-data/ColumnBasedTableType.1.0.0.md)|data.Columns[]|object (default)|-|
|&rarr; [osdu:wks:reference-data--ColumnBasedTableType:1.0.0](reference-data/ColumnBasedTableType.1.0.0.md)|data.Columns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:reference-data--ColumnBasedTableType:1.1.0](reference-data/ColumnBasedTableType.1.1.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ColumnBasedTableType:1.1.0](reference-data/ColumnBasedTableType.1.1.0.md)|data.KeyColumns[]|object (default)|-|
|&rarr; [osdu:wks:reference-data--ColumnBasedTableType:1.1.0](reference-data/ColumnBasedTableType.1.1.0.md)|data.KeyColumns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:reference-data--ColumnBasedTableType:1.1.0](reference-data/ColumnBasedTableType.1.1.0.md)|data.Columns[]|object (default)|-|
|&rarr; [osdu:wks:reference-data--ColumnBasedTableType:1.1.0](reference-data/ColumnBasedTableType.1.1.0.md)|data.Columns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:reference-data--ColumnBasedTableType:1.1.1](reference-data/ColumnBasedTableType.1.1.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ColumnBasedTableType:1.1.1](reference-data/ColumnBasedTableType.1.1.1.md)|data.KeyColumns[]|object (default)|-|
|&rarr; [osdu:wks:reference-data--ColumnBasedTableType:1.1.1](reference-data/ColumnBasedTableType.1.1.1.md)|data.KeyColumns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:reference-data--ColumnBasedTableType:1.1.1](reference-data/ColumnBasedTableType.1.1.1.md)|data.Columns[]|object (default)|-|
|&rarr; [osdu:wks:reference-data--ColumnBasedTableType:1.1.1](reference-data/ColumnBasedTableType.1.1.1.md)|data.Columns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:reference-data--ColumnShapeType:1.0.0](reference-data/ColumnShapeType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--CompoundSpecificIsotopeComponents:1.0.0](reference-data/CompoundSpecificIsotopeComponents.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--CompressibilityMeasurementType:1.0.0](reference-data/CompressibilityMeasurementType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--CompressibilityModelType:1.0.0](reference-data/CompressibilityModelType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--CompressionMethodType:1.0.0](reference-data/CompressionMethodType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--CompressionMethodType:1.0.1](reference-data/CompressionMethodType.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ConductivityMeasurementMethod:1.0.0](reference-data/ConductivityMeasurementMethod.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ConsolidationType:1.0.0](reference-data/ConsolidationType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ContactRoleType:1.0.0](reference-data/ContactRoleType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ContractorType:1.0.0](reference-data/ContractorType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ControlManifoldType:1.0.0](reference-data/ControlManifoldType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ConventionalCoreCatcherType:1.0.0](reference-data/ConventionalCoreCatcherType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ConventionalCoreInnerSleeveMaterial:1.0.0](reference-data/ConventionalCoreInnerSleeveMaterial.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ConventionalCoreType:1.0.0](reference-data/ConventionalCoreType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ConventionalCoreType:1.0.1](reference-data/ConventionalCoreType.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ConventionalCoreType:1.0.2](reference-data/ConventionalCoreType.1.0.2.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ConveyanceMethod:1.0.0](reference-data/ConveyanceMethod.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--CoordinateReferenceSystem:1.0.0](reference-data/CoordinateReferenceSystem.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--CoordinateReferenceSystem:1.0.0](reference-data/CoordinateReferenceSystem.1.0.0.md)|data.Usages[]|object (default)|-|
|&rarr; [osdu:wks:reference-data--CoordinateReferenceSystem:1.1.0](reference-data/CoordinateReferenceSystem.1.1.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--CoordinateReferenceSystem:1.1.0](reference-data/CoordinateReferenceSystem.1.1.0.md)|data.Usages[]|object (default)|-|
|&rarr; [osdu:wks:reference-data--CoordinateReferenceSystem:1.2.0](reference-data/CoordinateReferenceSystem.1.2.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--CoordinateReferenceSystem:1.2.0](reference-data/CoordinateReferenceSystem.1.2.0.md)|data.Usages[]|object (default)|-|
|&rarr; [osdu:wks:reference-data--CoordinateTransformation:1.0.0](reference-data/CoordinateTransformation.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--CoordinateTransformation:1.0.0](reference-data/CoordinateTransformation.1.0.0.md)|data.ConcatenatedTransformations[]|object (default)|-|
|&rarr; [osdu:wks:reference-data--CoordinateTransformation:1.0.0](reference-data/CoordinateTransformation.1.0.0.md)|data.Usages[]|object (default)|-|
|&rarr; [osdu:wks:reference-data--CoordinateTransformation:1.1.0](reference-data/CoordinateTransformation.1.1.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--CoordinateTransformation:1.1.0](reference-data/CoordinateTransformation.1.1.0.md)|data.ConcatenatedTransformations[]|object (default)|-|
|&rarr; [osdu:wks:reference-data--CoordinateTransformation:1.1.0](reference-data/CoordinateTransformation.1.1.0.md)|data.Usages[]|object (default)|-|
|&rarr; [osdu:wks:reference-data--CoordinateTransformation:1.2.0](reference-data/CoordinateTransformation.1.2.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--CoordinateTransformation:1.2.0](reference-data/CoordinateTransformation.1.2.0.md)|data.ConcatenatedTransformations[]|object (default)|-|
|&rarr; [osdu:wks:reference-data--CoordinateTransformation:1.2.0](reference-data/CoordinateTransformation.1.2.0.md)|data.Usages[]|object (default)|-|
|&rarr; [osdu:wks:reference-data--CorePreservationType:1.0.0](reference-data/CorePreservationType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--CorePreservationType:1.0.1](reference-data/CorePreservationType.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--Currency:1.0.0](reference-data/Currency.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--CurveIndexDimensionType:1.0.0](reference-data/CurveIndexDimensionType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--CurveSampleType:1.0.0](reference-data/CurveSampleType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--CustodyEventType:1.0.0](reference-data/CustodyEventType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--CutFluidType:1.0.0](reference-data/CutFluidType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--DataGovernanceRoleType:1.0.0](reference-data/DataGovernanceRoleType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--DataQualityRule:1.0.0](reference-data/DataQualityRule.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--DataQualityRule:1.1.0](reference-data/DataQualityRule.1.1.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--DataQualityRuleSet:1.0.0](reference-data/DataQualityRuleSet.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--DataQualityRuleSet:1.0.0](reference-data/DataQualityRuleSet.1.0.0.md)|data.DataRules[]|nested|-|
|&rarr; [osdu:wks:reference-data--DataQualityRuleSet:1.0.1](reference-data/DataQualityRuleSet.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--DataQualityRuleSet:1.0.1](reference-data/DataQualityRuleSet.1.0.1.md)|data.DataRules[]|nested|-|
|&rarr; [osdu:wks:reference-data--DataQualityRuleStatus:1.0.0](reference-data/DataQualityRuleStatus.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--DataRuleDimensionType:1.0.0](reference-data/DataRuleDimensionType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--DataRulePurposeType:1.0.0](reference-data/DataRulePurposeType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--DecisionApprovalStatus:1.0.0](reference-data/DecisionApprovalStatus.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--DecisionLevel:1.0.0](reference-data/DecisionLevel.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--DepositionalEnvironment:1.0.0](reference-data/DepositionalEnvironment.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--DepositionalGrossEnvironment:1.0.0](reference-data/DepositionalGrossEnvironment.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--DepositionalSubEnvironment:1.0.0](reference-data/DepositionalSubEnvironment.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--DepositionGeometryType:1.0.0](reference-data/DepositionGeometryType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--DepthMeasurementType:1.0.0](reference-data/DepthMeasurementType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--DesaturationMethod:1.0.0](reference-data/DesaturationMethod.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--DimensionType:1.0.0](reference-data/DimensionType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--DiscoverabilityBySearch:1.0.0](reference-data/DiscoverabilityBySearch.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--DiscretisationSchemeType:1.0.0](reference-data/DiscretisationSchemeType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--DisplacedFluidType:1.0.0](reference-data/DisplacedFluidType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--DispositionType:1.0.0](reference-data/DispositionType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--DispositionType:1.0.1](reference-data/DispositionType.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--DocumentTaxonomy:1.0.0](reference-data/DocumentTaxonomy.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--DocumentType:1.0.0](reference-data/DocumentType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--DocumentType:1.0.1](reference-data/DocumentType.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--DomainType:1.0.0](reference-data/DomainType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--DowntimeComponentType:1.0.0](reference-data/DowntimeComponentType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--DowntimeEventStatus:1.0.0](reference-data/DowntimeEventStatus.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--DowntimeReasonDetailType:1.0.0](reference-data/DowntimeReasonDetailType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--DowntimeReasonDetailType:1.0.0](reference-data/DowntimeReasonDetailType.1.0.0.md)|data.ComponentReasonIDs[]|object (default)|-|
|&rarr; [osdu:wks:reference-data--DowntimeReasonType:1.0.0](reference-data/DowntimeReasonType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--DownTimeType:1.0.0](reference-data/DownTimeType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--DrainageCondition:1.0.0](reference-data/DrainageCondition.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--DriftType:1.0.0](reference-data/DriftType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--DrillingActivityClassType:1.0.0](reference-data/DrillingActivityClassType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--DrillingReasonType:1.0.0](reference-data/DrillingReasonType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--DurationContext:1.0.0](reference-data/DurationContext.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--DurationContext:1.0.1](reference-data/DurationContext.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--EdsExternalProcessType:1.0.0](reference-data/EdsExternalProcessType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--EdsNotificationPolicy:1.0.0](reference-data/EdsNotificationPolicy.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ElementalAnalysisMethod:1.0.0](reference-data/ElementalAnalysisMethod.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ElementalMeasurementMethod:1.0.0](reference-data/ElementalMeasurementMethod.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--Elements:1.0.0](reference-data/Elements.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--EncodingFormatType:1.0.0](reference-data/EncodingFormatType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--EndFaceEstimationMethod:1.0.0](reference-data/EndFaceEstimationMethod.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--EquilibriumModelSaturationType:1.0.0](reference-data/EquilibriumModelSaturationType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ExistenceKind:1.0.0](reference-data/ExistenceKind.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ExternalCatalogNamespace:1.0.0](reference-data/ExternalCatalogNamespace.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ExternalReferenceValueMapping:1.0.0](reference-data/ExternalReferenceValueMapping.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ExternalReferenceValueMapping:1.0.0](reference-data/ExternalReferenceValueMapping.1.0.0.md)|data.ComplexMappings[]|flattened|-|
|&rarr; [osdu:wks:reference-data--ExternalUnitOfMeasure:1.0.0](reference-data/ExternalUnitOfMeasure.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ExternalUnitQuantity:1.0.0](reference-data/ExternalUnitQuantity.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--FacetRole:1.0.0](reference-data/FacetRole.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--FacetRole:1.1.0](reference-data/FacetRole.1.1.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--FacetType:1.0.0](reference-data/FacetType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--FacilityEventType:1.0.0](reference-data/FacilityEventType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--FacilityStateType:1.0.0](reference-data/FacilityStateType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--FacilityType:1.0.0](reference-data/FacilityType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--FaultThrowType:1.0.0](reference-data/FaultThrowType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--FeatureType:1.0.0](reference-data/FeatureType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--FlowTestMeasurementType:1.0.0](reference-data/FlowTestMeasurementType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--FlowTestType:1.0.0](reference-data/FlowTestType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--FlowTestType:1.0.1](reference-data/FlowTestType.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--FluidAdditiveConcentrationType:1.0.0](reference-data/FluidAdditiveConcentrationType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--FluidAdditiveConcUnitOfMeasure:1.0.0](reference-data/FluidAdditiveConcUnitOfMeasure.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--FluidAdditiveFormulationType:1.0.0](reference-data/FluidAdditiveFormulationType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--FluidAdditiveName:1.0.0](reference-data/FluidAdditiveName.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--FluidAdditiveUnitOfMeasure:1.0.0](reference-data/FluidAdditiveUnitOfMeasure.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--FluidContactType:1.0.0](reference-data/FluidContactType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--FluidDensityMeasurementMethod:1.0.0](reference-data/FluidDensityMeasurementMethod.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--FluidModelPropertyFormulationMethod:1.0.0](reference-data/FluidModelPropertyFormulationMethod.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--FluidModelPropertyPhase:1.0.0](reference-data/FluidModelPropertyPhase.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--FluidModelPropertyType:1.0.0](reference-data/FluidModelPropertyType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--FluidModelSaturationType:1.0.0](reference-data/FluidModelSaturationType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--FluidModelSurfaceSeparationProcessType:1.0.0](reference-data/FluidModelSurfaceSeparationProcessType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--FluidModelType:1.0.0](reference-data/FluidModelType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--FluidPhasesPresent:1.0.0](reference-data/FluidPhasesPresent.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--FluidPhaseType:1.0.0](reference-data/FluidPhaseType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--FluidPropertyFacetName:1.0.0](reference-data/FluidPropertyFacetName.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--FluidPropertyName:1.0.0](reference-data/FluidPropertyName.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--FluidResistivityMeasurementMethod:1.0.0](reference-data/FluidResistivityMeasurementMethod.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--FluidRheologicalModelType:1.0.0](reference-data/FluidRheologicalModelType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--FluidRheologicalModelType:1.0.1](reference-data/FluidRheologicalModelType.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--FluidRheometerTempDirection:1.0.0](reference-data/FluidRheometerTempDirection.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--FluidRole:1.0.0](reference-data/FluidRole.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--FluidRole:1.0.1](reference-data/FluidRole.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--FluidSaturantType:1.0.0](reference-data/FluidSaturantType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--FluidSystemAnalysisType:1.0.0](reference-data/FluidSystemAnalysisType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--FluidType:1.0.0](reference-data/FluidType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--FluidType:1.0.1](reference-data/FluidType.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--FluidType:1.0.2](reference-data/FluidType.1.0.2.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--FormationIntegrityPressureDataSource:1.0.0](reference-data/FormationIntegrityPressureDataSource.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--FormationIntegritySurfacePressureDataSource:1.0.0](reference-data/FormationIntegritySurfacePressureDataSource.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--FormationIntegrityTestResult:1.0.0](reference-data/FormationIntegrityTestResult.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--FormationIntegrityTestType:1.0.0](reference-data/FormationIntegrityTestType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--FormationPressureTestType:1.0.0](reference-data/FormationPressureTestType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--FossilPreservation:1.0.0](reference-data/FossilPreservation.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--FossilRecovery:1.0.0](reference-data/FossilRecovery.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--FractionationComponent:1.0.0](reference-data/FractionationComponent.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--FractionationMethod:1.0.0](reference-data/FractionationMethod.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--GasIsotopeComponents:1.0.0](reference-data/GasIsotopeComponents.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--GasReadingType:1.0.0](reference-data/GasReadingType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--GCMSCompoundsRatios:1.0.0](reference-data/GCMSCompoundsRatios.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--GCMSMSCompounds:1.0.0](reference-data/GCMSMSCompounds.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--GenericReferenceData:1.0.0](manifest/GenericReferenceData.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--GeoLabelType:1.0.0](reference-data/GeoLabelType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--GeoLabelType:1.0.0](reference-data/GeoLabelType.1.0.0.md)|data.FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:reference-data--GeoLabelType:1.0.1](reference-data/GeoLabelType.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--GeoLabelType:1.0.1](reference-data/GeoLabelType.1.0.1.md)|data.FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:reference-data--GeologicalFormation:1.0.0](reference-data/GeologicalFormation.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--GeologicUnitShapeType:1.0.0](reference-data/GeologicUnitShapeType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--GeoMagneticModel:1.0.0](reference-data/GeoMagneticModel.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--GeoPoliticalEntityType:1.0.0](reference-data/GeoPoliticalEntityType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--GeoReferencedImageType:1.0.0](reference-data/GeoReferencedImageType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--GrainDensityMeasurementType:1.0.0](reference-data/GrainDensityMeasurementType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--GrainDensityMeasurementType:1.0.1](reference-data/GrainDensityMeasurementType.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--GrainSizeAnalysisMethod:1.0.0](reference-data/GrainSizeAnalysisMethod.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--GrainSizeClassification:1.0.0](reference-data/GrainSizeClassification.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--GrainSizeClassificationScheme:1.0.0](reference-data/GrainSizeClassificationScheme.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--GravityMagneticAcquisitionPlatform:1.0.0](reference-data/GravityMagneticAcquisitionPlatform.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--GravityMagneticDataAcquisitionType:1.0.0](reference-data/GravityMagneticDataAcquisitionType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--GravityModel:1.0.0](reference-data/GravityModel.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--HeaderKeyName:1.0.0](reference-data/HeaderKeyName.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--HoldUpDepthCategory:1.0.0](reference-data/HoldUpDepthCategory.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--HoldUpDepthType:1.0.0](reference-data/HoldUpDepthType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--HoleOpenerType:1.0.0](reference-data/HoleOpenerType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--HydrocarbonSealType:1.0.0](reference-data/HydrocarbonSealType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--IjkCellFace:1.0.0](reference-data/IjkCellFace.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ImageLightingCondition:1.0.0](reference-data/ImageLightingCondition.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ImageLightingCondition:1.0.1](reference-data/ImageLightingCondition.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--IndexableElement:1.0.0](reference-data/IndexableElement.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--IndexPropertyPathConfiguration:1.0.0](reference-data/IndexPropertyPathConfiguration.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--IndexPropertyPathConfiguration:1.0.0](reference-data/IndexPropertyPathConfiguration.1.0.0.md)|data.Configurations[]|nested|-|
|&rarr; [osdu:wks:reference-data--IndexPropertyPathConfiguration:1.0.0](reference-data/IndexPropertyPathConfiguration.1.0.0.md)|data.Configurations[].Paths[]|nested|-|
|&rarr; [osdu:wks:reference-data--InSARApplication:1.0.0](reference-data/InSARApplication.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--InSARFrequencyBand:1.0.0](reference-data/InSARFrequencyBand.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--InSARImageMode:1.0.0](reference-data/InSARImageMode.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--InSARPolarisation:1.0.0](reference-data/InSARPolarisation.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--InSARProcessingType:1.0.0](reference-data/InSARProcessingType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--InterpolationMethod:1.0.0](reference-data/InterpolationMethod.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--IsolatedIntervalCementOption:1.0.0](reference-data/IsolatedIntervalCementOption.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--IsolatedIntervalClassification:1.0.0](reference-data/IsolatedIntervalClassification.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--IsolatedIntervalIsolationMechanism:1.0.0](reference-data/IsolatedIntervalIsolationMechanism.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--IsolatedIntervalType:1.0.0](reference-data/IsolatedIntervalType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--IsolatedIntervalZoneAccessMechanism:1.0.0](reference-data/IsolatedIntervalZoneAccessMechanism.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--IsotopeRatioElements:1.0.0](reference-data/IsotopeRatioElements.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--JarActionType:1.0.0](reference-data/JarActionType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--JarType:1.0.0](reference-data/JarType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--KDirectionType:1.0.0](reference-data/KDirectionType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--KerogenType:1.0.0](reference-data/KerogenType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--LaheeClass:1.0.0](reference-data/LaheeClass.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--LegalStatus:1.0.0](reference-data/LegalStatus.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--LicenseState:1.0.0](reference-data/LicenseState.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--LineageRelationshipType:1.0.0](reference-data/LineageRelationshipType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--LinerType:1.0.0](reference-data/LinerType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--LithologyQualifier:1.0.0](reference-data/LithologyQualifier.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--LithologyType:1.0.0](reference-data/LithologyType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--LithologyType:1.1.0](reference-data/LithologyType.1.1.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--LithoStratigraphy:1.0.0](reference-data/LithoStratigraphy.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--LogCurveBusinessValue:1.0.0](reference-data/LogCurveBusinessValue.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--LogCurveFamily:1.0.0](reference-data/LogCurveFamily.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--LogCurveFamily:1.1.0](reference-data/LogCurveFamily.1.1.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--LogCurveMainFamily:1.0.0](reference-data/LogCurveMainFamily.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--LogCurveType:1.0.0](reference-data/LogCurveType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--LogCurveType:1.1.0](reference-data/LogCurveType.1.1.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--LogType:1.0.0](reference-data/LogType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--MarkerPropertyType:1.0.0](reference-data/MarkerPropertyType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--MarkerType:1.0.0](reference-data/MarkerType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--MarkerType:1.0.1](reference-data/MarkerType.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--MaterialGradeStandardType:1.0.0](reference-data/MaterialGradeStandardType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--MaterialType:1.0.0](reference-data/MaterialType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--Minerals:1.0.0](reference-data/Minerals.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--MudBaseType:1.0.0](reference-data/MudBaseType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--MudClass:1.0.0](reference-data/MudClass.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--MudMotorBearingType:1.0.0](reference-data/MudMotorBearingType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--MudTracerType:1.0.0](reference-data/MudTracerType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--MudTracerType:1.0.1](reference-data/MudTracerType.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--NMRTestCondition:1.0.0](reference-data/NMRTestCondition.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--NonGasIsotopeComponents:1.0.0](reference-data/NonGasIsotopeComponents.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--NPTCauseSubType:1.0.0](reference-data/NPTCauseSubType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--NPTCauseType:1.0.0](reference-data/NPTCauseType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--NPTEquipmentType:1.0.0](reference-data/NPTEquipmentType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--NPTInvestigationStatusType:1.0.0](reference-data/NPTInvestigationStatusType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--NPTRiskAssessmentType:1.0.0](reference-data/NPTRiskAssessmentType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--NPTRootCauseType:1.0.0](reference-data/NPTRootCauseType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--NPTSafetyClassificationType:1.0.0](reference-data/NPTSafetyClassificationType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--NPTSeverityLevel:1.0.0](reference-data/NPTSeverityLevel.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--NPTUnplannedEventType:1.0.0](reference-data/NPTUnplannedEventType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--OAuth2FlowType:1.0.0](reference-data/OAuth2FlowType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ObjectiveType:1.0.0](reference-data/ObjectiveType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ObligationType:1.0.0](reference-data/ObligationType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ObligationType:1.0.1](reference-data/ObligationType.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--OfficeType:1.0.0](reference-data/OfficeType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--OperatingEnvironment:1.0.0](reference-data/OperatingEnvironment.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--OrderingCriteriaType:1.0.0](reference-data/OrderingCriteriaType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--OrganisationType:1.0.0](reference-data/OrganisationType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--OsduDomain:1.0.0](reference-data/OsduDomain.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--OSDUJsonExtensions:1.0.0](reference-data/OSDUJsonExtensions.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--OSDURegion:1.0.0](reference-data/OSDURegion.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ParameterKind:1.0.0](reference-data/ParameterKind.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ParameterRole:1.0.0](reference-data/ParameterRole.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ParameterType:1.0.0](reference-data/ParameterType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ParentMatchingRuleSets:1.0.0](reference-data/ParentMatchingRuleSets.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ParentMatchingRuleSets:1.0.0](reference-data/ParentMatchingRuleSets.1.0.0.md)|data.MatchingRuleSets[]|object (default)|-|
|&rarr; [osdu:wks:reference-data--ParentMatchingRuleSets:1.0.0](reference-data/ParentMatchingRuleSets.1.0.0.md)|data.MatchingRuleSets[].Conditions[]|object (default)|-|
|&rarr; [osdu:wks:reference-data--ParentMatchingRuleSets:1.1.0](reference-data/ParentMatchingRuleSets.1.1.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ParentMatchingRuleSets:1.1.0](reference-data/ParentMatchingRuleSets.1.1.0.md)|data.MatchingRuleSets[]|object (default)|-|
|&rarr; [osdu:wks:reference-data--ParentMatchingRuleSets:1.1.0](reference-data/ParentMatchingRuleSets.1.1.0.md)|data.MatchingRuleSets[].Conditions[]|object (default)|-|
|&rarr; [osdu:wks:reference-data--ParentMatchingRuleSets:1.1.0](reference-data/ParentMatchingRuleSets.1.1.0.md)|data.MatchingRuleSets[].ReplaceAttributes[]|object (default)|-|
|&rarr; [osdu:wks:reference-data--ParentMatchingRuleSets:1.2.0](reference-data/ParentMatchingRuleSets.1.2.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ParentMatchingRuleSets:1.2.0](reference-data/ParentMatchingRuleSets.1.2.0.md)|data.MatchingRuleSets[]|object (default)|-|
|&rarr; [osdu:wks:reference-data--ParentMatchingRuleSets:1.2.0](reference-data/ParentMatchingRuleSets.1.2.0.md)|data.MatchingRuleSets[].Conditions[]|object (default)|-|
|&rarr; [osdu:wks:reference-data--ParentMatchingRuleSets:1.2.0](reference-data/ParentMatchingRuleSets.1.2.0.md)|data.MatchingRuleSets[].ReplaceAttributes[]|object (default)|Deprecated|
|&rarr; [osdu:wks:reference-data--PayloadTemplate:1.0.0](reference-data/PayloadTemplate.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--PerforationCentralizationMethodType:1.0.0](reference-data/PerforationCentralizationMethodType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--PerforationConveyedMethod:1.0.0](reference-data/PerforationConveyedMethod.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--PerforationGunCarrierCategory:1.0.0](reference-data/PerforationGunCarrierCategory.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--PerforationGunCarrierModel:1.0.0](reference-data/PerforationGunCarrierModel.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--PerforationGunCarrierType:1.0.0](reference-data/PerforationGunCarrierType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--PerforationGunChargeShape:1.0.0](reference-data/PerforationGunChargeShape.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--PerforationGunChargeSize:1.0.0](reference-data/PerforationGunChargeSize.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--PerforationGunChargeType:1.0.0](reference-data/PerforationGunChargeType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--PerforationGunFiringHeadType:1.0.0](reference-data/PerforationGunFiringHeadType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--PerforationGunMetallurgyType:1.0.0](reference-data/PerforationGunMetallurgyType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--PerforationGunPhasingType:1.0.0](reference-data/PerforationGunPhasingType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--PerforationGunPhasingType:1.0.1](reference-data/PerforationGunPhasingType.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--PerforationIntervalReason:1.0.0](reference-data/PerforationIntervalReason.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--PerforationIntervalType:1.0.0](reference-data/PerforationIntervalType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--PerforationIntervalWLSize:1.0.0](reference-data/PerforationIntervalWLSize.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--PerforationPillType:1.0.0](reference-data/PerforationPillType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--PermeabilityMeasurementMethod:1.0.0](reference-data/PermeabilityMeasurementMethod.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--PermeabilityMeasurementType:1.0.0](reference-data/PermeabilityMeasurementType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--PermeabilityMeasurementType:1.0.1](reference-data/PermeabilityMeasurementType.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--PersonnelOrganisationRole:1.0.0](reference-data/PersonnelOrganisationRole.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--PersonnelServiceType:1.0.0](reference-data/PersonnelServiceType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--PetroleumSystemElementType:1.0.0](reference-data/PetroleumSystemElementType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--PHMeasurementMethod:1.0.0](reference-data/PHMeasurementMethod.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--PillarShapeType:1.0.0](reference-data/PillarShapeType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--PlayType:1.0.0](reference-data/PlayType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--PlugType:1.0.0](reference-data/PlugType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--PlugType:1.0.1](reference-data/PlugType.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--PorosityMeasurementType:1.0.0](reference-data/PorosityMeasurementType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--PorosityMeasurementType:1.0.1](reference-data/PorosityMeasurementType.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--PPFGContextType:1.0.0](reference-data/PPFGContextType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--PPFGCurveFamily:1.0.0](reference-data/PPFGCurveFamily.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--PPFGCurveLithoType:1.0.0](reference-data/PPFGCurveLithoType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--PPFGCurveMainFamily:1.0.0](reference-data/PPFGCurveMainFamily.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--PPFGCurveMnemonic:1.0.0](reference-data/PPFGCurveMnemonic.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--PPFGCurveProbability:1.0.0](reference-data/PPFGCurveProbability.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--PPFGCurveProcessingType:1.0.0](reference-data/PPFGCurveProcessingType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--PPFGCurveTransformModelType:1.0.0](reference-data/PPFGCurveTransformModelType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--PreferredSchemaVersion:1.0.0](reference-data/PreferredSchemaVersion.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--PressureGradientCalculationMethod:1.0.0](reference-data/PressureGradientCalculationMethod.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--PressureMeasurementType:1.0.0](reference-data/PressureMeasurementType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--PressureMeasurementType:1.0.1](reference-data/PressureMeasurementType.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ProcessingParameterType:1.0.0](reference-data/ProcessingParameterType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ProcessingParameterType:1.0.1](reference-data/ProcessingParameterType.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ProductionPropertyType:1.0.0](reference-data/ProductionPropertyType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ProductKind:1.0.0](reference-data/ProductKind.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ProjectRole:1.0.0](reference-data/ProjectRole.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ProjectStateType:1.0.0](reference-data/ProjectStateType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--PropertyFieldRepresentationType:1.0.0](reference-data/PropertyFieldRepresentationType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--PropertyNameType:1.0.0](reference-data/PropertyNameType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--PropertyType:1.0.0](reference-data/PropertyType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--PropertyTypeClass:1.0.0](reference-data/PropertyTypeClass.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ProspectType:1.0.0](reference-data/ProspectType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ProspectType:1.1.0](reference-data/ProspectType.1.1.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--PumpOpType:1.0.0](reference-data/PumpOpType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--QualitativeSpatialAccuracyType:1.0.0](reference-data/QualitativeSpatialAccuracyType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--QualitativeSpatialAccuracyType:1.0.1](reference-data/QualitativeSpatialAccuracyType.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--QualityAssessmentMethod:1.0.0](reference-data/QualityAssessmentMethod.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--QualityAssessmentState:1.0.0](reference-data/QualityAssessmentState.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--QualityDataRule:1.0.0](reference-data/QualityDataRule.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--QualityDataRule:1.1.0](reference-data/QualityDataRule.1.1.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--QualityDataRule:1.1.1](reference-data/QualityDataRule.1.1.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--QualityDataRuleSet:1.0.0](reference-data/QualityDataRuleSet.1.0.0.md)|data.DataRules[]|flattened|-|
|&rarr; [osdu:wks:reference-data--QualityDataRuleSet:2.0.0](reference-data/QualityDataRuleSet.2.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--QualityDataRuleSet:2.0.0](reference-data/QualityDataRuleSet.2.0.0.md)|data.DataRules[]|object (default)|-|
|&rarr; [osdu:wks:reference-data--QualityDataRuleSet:2.0.1](reference-data/QualityDataRuleSet.2.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--QualityDataRuleSet:2.0.1](reference-data/QualityDataRuleSet.2.0.1.md)|data.DataRules[]|object (default)|-|
|&rarr; [osdu:wks:reference-data--QuantitativeAccuracyBand:1.0.0](reference-data/QuantitativeAccuracyBand.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--QuantityMethod:1.0.0](reference-data/QuantityMethod.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--QuantityMethod:1.0.1](reference-data/QuantityMethod.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ReasonTripType:1.0.0](reference-data/ReasonTripType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ReferenceDataIndexTemplate:1.0.0](reference-data/ReferenceDataIndexTemplate.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ReferenceValueUpgradeLookUp:1.0.0](reference-data/ReferenceValueUpgradeLookUp.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ReferenceValueUpgradeLookUp:2.0.0](reference-data/ReferenceValueUpgradeLookUp.2.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ReportingPeriod:1.0.0](reference-data/ReportingPeriod.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ReportingPeriod:1.0.1](reference-data/ReportingPeriod.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--RepresentationRole:1.0.0](reference-data/RepresentationRole.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--RepresentationType:1.0.0](reference-data/RepresentationType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ReservoirComponentCompositionType:1.0.0](reference-data/ReservoirComponentCompositionType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ReservoirDriveMechanismType:1.0.0](reference-data/ReservoirDriveMechanismType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ReservoirEstimatedVolumePropertyType:1.0.0](reference-data/ReservoirEstimatedVolumePropertyType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ReservoirEstimatedVolumeType:1.0.0](reference-data/ReservoirEstimatedVolumeType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ReservoirLifeCycleStatus:1.0.0](reference-data/ReservoirLifeCycleStatus.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ReservoirSegmentType:1.0.0](reference-data/ReservoirSegmentType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ReservoirSegmentType:1.0.1](reference-data/ReservoirSegmentType.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ReservoirSimulationInitialisationDataType:1.0.0](reference-data/ReservoirSimulationInitialisationDataType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ReservoirSimulationInitialisationType:1.0.0](reference-data/ReservoirSimulationInitialisationType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ReservoirSimulationPhase:1.0.0](reference-data/ReservoirSimulationPhase.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ReservoirSimulationPropertyFacetType:1.0.0](reference-data/ReservoirSimulationPropertyFacetType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ReservoirSimulationPropertyType:1.0.0](reference-data/ReservoirSimulationPropertyType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ReservoirSimulationRockModelMappingType:1.0.0](reference-data/ReservoirSimulationRockModelMappingType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ReservoirSimulationTypeTag:1.0.0](reference-data/ReservoirSimulationTypeTag.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ReservoirSimulationTypeTagCategory:1.0.0](reference-data/ReservoirSimulationTypeTagCategory.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ReservoirStatusType:1.0.0](reference-data/ReservoirStatusType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ReservoirStatusType:1.0.1](reference-data/ReservoirStatusType.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ReservoirTrappingMechanismType:1.0.0](reference-data/ReservoirTrappingMechanismType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ReservoirType:1.0.0](reference-data/ReservoirType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ReservoirType:1.0.1](reference-data/ReservoirType.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ResourceCurationStatus:1.0.0](reference-data/ResourceCurationStatus.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ResourceLifecycleStatus:1.0.0](reference-data/ResourceLifecycleStatus.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ResourceSecurityClassification:1.0.0](reference-data/ResourceSecurityClassification.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ResourceSecurityClassification:1.0.1](reference-data/ResourceSecurityClassification.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--RigType:1.0.0](reference-data/RigType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--RiskCategory:1.0.0](reference-data/RiskCategory.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--RiskCategory:1.0.1](reference-data/RiskCategory.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--RiskConsequenceCategory:1.0.0](reference-data/RiskConsequenceCategory.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--RiskConsequenceSubCategory:1.0.0](reference-data/RiskConsequenceSubCategory.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--RiskDiscipline:1.0.0](reference-data/RiskDiscipline.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--RiskDiscipline:1.0.1](reference-data/RiskDiscipline.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--RiskHierarchyLevel:1.0.0](reference-data/RiskHierarchyLevel.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--RiskHierarchyLevel:1.0.1](reference-data/RiskHierarchyLevel.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--RiskResponseStatus:1.0.0](reference-data/RiskResponseStatus.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--RiskSubCategory:1.0.0](reference-data/RiskSubCategory.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--RiskSubCategory:1.0.1](reference-data/RiskSubCategory.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--RiskType:1.0.0](reference-data/RiskType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--RockImageType:1.0.0](reference-data/RockImageType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--RockModelCapillaryPressurePhase:1.0.0](reference-data/RockModelCapillaryPressurePhase.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--RockModelRelativePermeabilityPhase:1.0.0](reference-data/RockModelRelativePermeabilityPhase.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--RockSampleAnalysisType:1.0.0](reference-data/RockSampleAnalysisType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--RockSampleType:1.0.0](reference-data/RockSampleType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--RockSampleType:1.0.1](reference-data/RockSampleType.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--RotarySteerableDeflectionMethod:1.0.0](reference-data/RotarySteerableDeflectionMethod.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SampleAcquisitionToolFamily:1.0.0](reference-data/SampleAcquisitionToolFamily.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SampleAcquisitionType:1.0.0](reference-data/SampleAcquisitionType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SampleAnalysisFamily:1.0.0](reference-data/SampleAnalysisFamily.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SampleAnalysisSubFamily:1.0.0](reference-data/SampleAnalysisSubFamily.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SampleAnalysisType:1.0.0](reference-data/SampleAnalysisType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SampleCompositionComponent:1.0.0](reference-data/SampleCompositionComponent.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SampleContainerServiceType:1.0.0](reference-data/SampleContainerServiceType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SampleContainerType:1.0.0](reference-data/SampleContainerType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SampleImageBeamType:1.0.0](reference-data/SampleImageBeamType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SampleImageColourSpace:1.0.0](reference-data/SampleImageColourSpace.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SampleImageLightingCondition:1.0.0](reference-data/SampleImageLightingCondition.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SampleImageOpticalLightFilter:1.0.0](reference-data/SampleImageOpticalLightFilter.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SampleImageOpticalLightPath:1.0.0](reference-data/SampleImageOpticalLightPath.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SampleImageParameters:1.0.0](reference-data/SampleImageParameters.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SampleImageResolutionSource:1.0.0](reference-data/SampleImageResolutionSource.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SampleImageXRayDetector:1.0.0](reference-data/SampleImageXRayDetector.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SampleInjectionFluidType:1.0.0](reference-data/SampleInjectionFluidType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SampleOrganicCompositionComponent:1.0.0](reference-data/SampleOrganicCompositionComponent.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SampleOrientationType:1.0.0](reference-data/SampleOrientationType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SampleOrientationType:1.0.1](reference-data/SampleOrientationType.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SampleOriginType:1.0.0](reference-data/SampleOriginType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SamplePreparationMethod:1.0.0](reference-data/SamplePreparationMethod.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SamplePreparationType:1.0.0](reference-data/SamplePreparationType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SamplesAnalysisCategoryTag:1.0.0](reference-data/SamplesAnalysisCategoryTag.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SampleStressLoadingMethod:1.0.0](reference-data/SampleStressLoadingMethod.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SampleStressLoadingStage:1.0.0](reference-data/SampleStressLoadingStage.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SampleSubstanceFamily:1.0.0](reference-data/SampleSubstanceFamily.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SampleTestCondition:1.0.0](reference-data/SampleTestCondition.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SampleType:1.0.0](reference-data/SampleType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SampleType:1.1.0](reference-data/SampleType.1.1.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SamplingPointType:1.0.0](reference-data/SamplingPointType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SatelliteGeometry:1.0.0](reference-data/SatelliteGeometry.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SatelliteMission:1.0.0](reference-data/SatelliteMission.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SatelliteMission:1.0.0](reference-data/SatelliteMission.1.0.0.md)|data.OperationalPeriod[]|nested|-|
|&rarr; [osdu:wks:reference-data--SaturateGCMSCompounds:1.0.0](reference-data/SaturateGCMSCompounds.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SaturationFluidType:1.0.0](reference-data/SaturationFluidType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SaturationFunctionUsageType:1.0.0](reference-data/SaturationFunctionUsageType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SaturationMeasurementLocation:1.0.0](reference-data/SaturationMeasurementLocation.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SaturationMethodType:1.0.0](reference-data/SaturationMethodType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SaturationMethodType:1.0.1](reference-data/SaturationMethodType.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SaturationPressureType:1.0.0](reference-data/SaturationPressureType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SaturationProcessMethod:1.0.0](reference-data/SaturationProcessMethod.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SchemaFormatType:1.0.0](reference-data/SchemaFormatType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SchemaUpgradeChain:1.0.0](reference-data/SchemaUpgradeChain.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SchemaUpgradeSpecification:1.0.0](reference-data/SchemaUpgradeSpecification.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SchemaUpgradeSpecification:1.0.0](reference-data/SchemaUpgradeSpecification.1.0.0.md)|data.JoltConfigurations[]|object (default)|-|
|&rarr; [osdu:wks:reference-data--SectionType:1.0.0](reference-data/SectionType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SectionType:1.0.1](reference-data/SectionType.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SecuritySchemeType:1.0.0](reference-data/SecuritySchemeType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SEGY-HeaderMappingTemplate:1.0.0](reference-data/SEGY-HeaderMappingTemplate.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SEGY-HeaderMappingTemplate:1.0.0](reference-data/SEGY-HeaderMappingTemplate.1.0.0.md)|data.VectorHeaderMapping[]|object (default)|-|
|&rarr; [osdu:wks:reference-data--SeismicAcquisitionType:1.0.0](reference-data/SeismicAcquisitionType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SeismicAttributeType:1.0.0](reference-data/SeismicAttributeType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SeismicBinGridType:1.0.0](reference-data/SeismicBinGridType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SeismicDomainType:1.0.0](reference-data/SeismicDomainType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SeismicEnergySourceType:1.0.0](reference-data/SeismicEnergySourceType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SeismicEnergySourceType:1.0.1](reference-data/SeismicEnergySourceType.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SeismicFaultType:1.0.0](reference-data/SeismicFaultType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SeismicFaultType:1.0.1](reference-data/SeismicFaultType.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SeismicFilteringType:1.0.0](reference-data/SeismicFilteringType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SeismicGatherType:1.0.0](reference-data/SeismicGatherType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SeismicGeometryType:1.0.0](reference-data/SeismicGeometryType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SeismicGeometryType:1.0.1](reference-data/SeismicGeometryType.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SeismicGeometryType:1.0.2](reference-data/SeismicGeometryType.1.0.2.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SeismicHorizonType:1.0.0](reference-data/SeismicHorizonType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SeismicHorizonType:1.0.1](reference-data/SeismicHorizonType.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SeismicHorizonType:1.0.2](reference-data/SeismicHorizonType.1.0.2.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SeismicMigrationType:1.0.0](reference-data/SeismicMigrationType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SeismicMigrationType:1.0.1](reference-data/SeismicMigrationType.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SeismicPhase:1.0.0](reference-data/SeismicPhase.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SeismicPickingType:1.0.0](reference-data/SeismicPickingType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SeismicPickingType:1.0.1](reference-data/SeismicPickingType.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SeismicPolarity:1.0.0](reference-data/SeismicPolarity.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SeismicProcessingStageType:1.0.0](reference-data/SeismicProcessingStageType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SeismicProcessingStageType:1.0.1](reference-data/SeismicProcessingStageType.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SeismicReceiverType:1.0.0](reference-data/SeismicReceiverType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SeismicStackingType:1.0.0](reference-data/SeismicStackingType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SeismicTraceDataDimensionalityType:1.0.0](reference-data/SeismicTraceDataDimensionalityType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SeismicTraceDataDimensionalityType:1.0.1](reference-data/SeismicTraceDataDimensionalityType.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SeismicTraceSortOrder:1.0.0](reference-data/SeismicTraceSortOrder.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SeismicWaveType:1.0.0](reference-data/SeismicWaveType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SeismicWaveType:1.0.1](reference-data/SeismicWaveType.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SequenceStratigraphicSchemaType:1.0.0](reference-data/SequenceStratigraphicSchemaType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SequenceStratigraphySurfaceType:1.0.0](reference-data/SequenceStratigraphySurfaceType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SidewallCoreType:1.0.0](reference-data/SidewallCoreType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SidewallCoreType:1.0.1](reference-data/SidewallCoreType.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SidewallCoreType:1.0.2](reference-data/SidewallCoreType.1.0.2.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SiteType:1.0.0](reference-data/SiteType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SiteType:1.1.0](reference-data/SiteType.1.1.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SoilGasAnalysisType:1.0.0](reference-data/SoilGasAnalysisType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SoilGasApplication:1.0.0](reference-data/SoilGasApplication.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SoilGasSamplingMethod:1.0.0](reference-data/SoilGasSamplingMethod.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SpatialGeometryType:1.0.0](reference-data/SpatialGeometryType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SpatialParameterType:1.0.0](reference-data/SpatialParameterType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--StabiliserBladeDesignType:1.0.0](reference-data/StabiliserBladeDesignType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--StabiliserOperatingDesign:1.0.0](reference-data/StabiliserOperatingDesign.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--StabiliserType:1.0.0](reference-data/StabiliserType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--StandardsOrganisation:1.0.0](reference-data/StandardsOrganisation.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--StimAdditiveType:1.0.0](reference-data/StimAdditiveType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--StimFETestAnalysisMethod:1.0.0](reference-data/StimFETestAnalysisMethod.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--StimFlowPathType:1.0.0](reference-data/StimFlowPathType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--StimJobDiversionMethod:1.0.0](reference-data/StimJobDiversionMethod.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--StimJobFluidType:1.0.0](reference-data/StimJobFluidType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--StimJobStepType:1.0.0](reference-data/StimJobStepType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--StimJobType:1.0.0](reference-data/StimJobType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--StimMaterialType:1.0.0](reference-data/StimMaterialType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--StimPIDXCommodityCode:1.0.0](reference-data/StimPIDXCommodityCode.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--StimProppantAgentType:1.0.0](reference-data/StimProppantAgentType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--StratigraphicColumnRankUnitType:1.0.0](reference-data/StratigraphicColumnRankUnitType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--StratigraphicColumnRankUnitType:1.1.0](reference-data/StratigraphicColumnRankUnitType.1.1.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--StratigraphicColumnValidityAreaType:1.0.0](reference-data/StratigraphicColumnValidityAreaType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--StratigraphicRoleType:1.0.0](reference-data/StratigraphicRoleType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--StringClass:1.0.0](reference-data/StringClass.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SubjectiveClassificationRating:1.0.0](reference-data/SubjectiveClassificationRating.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--SurveyToolType:1.0.0](reference-data/SurveyToolType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--TargetShape:1.0.0](reference-data/TargetShape.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--TargetType:1.0.0](reference-data/TargetType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--TechnicalAssuranceType:1.0.0](reference-data/TechnicalAssuranceType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--TectonicSettingType:1.0.0](reference-data/TectonicSettingType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--TensileStrengthMethod:1.0.0](reference-data/TensileStrengthMethod.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--TestApprovalStatus:1.0.0](reference-data/TestApprovalStatus.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--TestSubType:1.0.0](reference-data/TestSubType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--TestSubType:1.0.1](reference-data/TestSubType.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--TestType:1.0.0](reference-data/TestType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--TestType:1.0.1](reference-data/TestType.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ThermalModelType:1.0.0](reference-data/ThermalModelType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ThreePhaseRelativePermeabilityModelType:1.0.0](reference-data/ThreePhaseRelativePermeabilityModelType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--TrajectoryStationPropertyType:1.0.0](reference-data/TrajectoryStationPropertyType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--TubularAssemblyActivityType:1.0.0](reference-data/TubularAssemblyActivityType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--TubularAssemblyStatusType:1.0.0](reference-data/TubularAssemblyStatusType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--TubularAssemblyType:1.0.0](reference-data/TubularAssemblyType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--TubularComponentConnectionType:1.0.0](reference-data/TubularComponentConnectionType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--TubularComponentCXNPosition:1.0.0](reference-data/TubularComponentCXNPosition.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--TubularComponentGrade:1.0.0](reference-data/TubularComponentGrade.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--TubularComponentNozzleType:1.0.0](reference-data/TubularComponentNozzleType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--TubularComponentPinBoxType:1.0.0](reference-data/TubularComponentPinBoxType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--TubularComponentSensorType:1.0.0](reference-data/TubularComponentSensorType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--TubularComponentType:1.0.0](reference-data/TubularComponentType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--TubularComponentType:1.1.0](reference-data/TubularComponentType.1.1.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--TubularDirection:1.0.0](reference-data/TubularDirection.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--TubularExtCompAttachMechanism:1.0.0](reference-data/TubularExtCompAttachMechanism.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--TubularExtCompAttachPattern:1.0.0](reference-data/TubularExtCompAttachPattern.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--TubularExtCompType:1.0.0](reference-data/TubularExtCompType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--TubularMaterialType:1.0.0](reference-data/TubularMaterialType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--TubularSectionType:1.0.0](reference-data/TubularSectionType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--TubularUmbilicalServiceType:1.0.0](reference-data/TubularUmbilicalServiceType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--TubularUmbilicalType:1.0.0](reference-data/TubularUmbilicalType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--UniaxialCycleType:1.0.0](reference-data/UniaxialCycleType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--UniaxialTestControlType:1.0.0](reference-data/UniaxialTestControlType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--UnitOfMeasure:1.0.0](reference-data/UnitOfMeasure.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--UnitOfMeasureConfiguration:1.0.0](reference-data/UnitOfMeasureConfiguration.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--UnitOfMeasureConfiguration:1.0.0](reference-data/UnitOfMeasureConfiguration.1.0.0.md)|data.Configurations[]|object (default)|-|
|&rarr; [osdu:wks:reference-data--UnitQuantity:1.0.0](reference-data/UnitQuantity.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ValueChainStatusType:1.0.0](reference-data/ValueChainStatusType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ValueChainStatusType:1.0.1](reference-data/ValueChainStatusType.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--VelocityAnalysisMethod:1.0.0](reference-data/VelocityAnalysisMethod.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--VelocityAnalysisMethod:1.0.1](reference-data/VelocityAnalysisMethod.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--VelocityDirectionType:1.0.0](reference-data/VelocityDirectionType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--VelocityDirectionType:1.0.1](reference-data/VelocityDirectionType.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--VelocityType:1.0.0](reference-data/VelocityType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--VelocityType:1.0.1](reference-data/VelocityType.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--VerticalMeasurementPath:1.0.0](reference-data/VerticalMeasurementPath.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--VerticalMeasurementPath:1.0.1](reference-data/VerticalMeasurementPath.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--VerticalMeasurementSource:1.0.0](reference-data/VerticalMeasurementSource.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--VerticalMeasurementType:1.0.0](reference-data/VerticalMeasurementType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--VerticalMeasurementType:1.0.1](reference-data/VerticalMeasurementType.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--VerticalMeasurementType:1.0.2](reference-data/VerticalMeasurementType.1.0.2.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--ViscosityMethod:1.0.0](reference-data/ViscosityMethod.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--VitriniteMountTechnique:1.0.0](reference-data/VitriniteMountTechnique.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--VitriniteReflectancePopulationType:1.0.0](reference-data/VitriniteReflectancePopulationType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--VolumeFlowMeasurementType:1.0.0](reference-data/VolumeFlowMeasurementType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--VshCalculationModel:1.0.0](reference-data/VshCalculationModel.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WaterSaturationCompositionComponent:1.0.0](reference-data/WaterSaturationCompositionComponent.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WeatherType:1.0.0](reference-data/WeatherType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WellActivityPhaseType:1.0.0](reference-data/WellActivityPhaseType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WellActivityProgramType:1.0.0](reference-data/WellActivityProgramType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WellActivityType:1.0.0](reference-data/WellActivityType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WellboreFluidType:1.0.0](reference-data/WellboreFluidType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WellboreOpeningStateType:1.0.0](reference-data/WellboreOpeningStateType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WellboreOpeningType:1.0.0](reference-data/WellboreOpeningType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WellboreOpeningType:1.0.1](reference-data/WellboreOpeningType.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WellboreReason:1.0.0](reference-data/WellboreReason.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WellboreReason:1.0.1](reference-data/WellboreReason.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WellboreTrajectoryType:1.0.0](reference-data/WellboreTrajectoryType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WellBusinessIntention:1.0.0](reference-data/WellBusinessIntention.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WellBusinessIntentionOutcome:1.0.0](reference-data/WellBusinessIntentionOutcome.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WellCondition:1.0.0](reference-data/WellCondition.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WellControlEventClassification:1.0.0](reference-data/WellControlEventClassification.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WellFluidDirection:1.0.0](reference-data/WellFluidDirection.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WellFluidRole:1.0.0](reference-data/WellFluidRole.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WellFluidType:1.0.0](reference-data/WellFluidType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WellheadConnection:1.0.0](reference-data/WellheadConnection.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WellInterestType:1.0.0](reference-data/WellInterestType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WellLicenseConditionType:1.0.0](reference-data/WellLicenseConditionType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WellLicenseServiceQualityType:1.0.0](reference-data/WellLicenseServiceQualityType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WellLicenseServiceType:1.0.0](reference-data/WellLicenseServiceType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WellLicenseStatusClass:1.0.0](reference-data/WellLicenseStatusClass.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WellLicenseStatusType:1.0.0](reference-data/WellLicenseStatusType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WellLicenseSubstance:1.0.0](reference-data/WellLicenseSubstance.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WellLicenseSubstanceLoss:1.0.0](reference-data/WellLicenseSubstanceLoss.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WellLicenseSubstanceLossType:1.0.0](reference-data/WellLicenseSubstanceLossType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WellLicenseViolationConsequenceType:1.0.0](reference-data/WellLicenseViolationConsequenceType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WellLicenseViolationResolutionMethodClass:1.0.0](reference-data/WellLicenseViolationResolutionMethodClass.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WellLicenseViolationResolutionMethodType:1.0.0](reference-data/WellLicenseViolationResolutionMethodType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WellLicenseViolationType:1.0.0](reference-data/WellLicenseViolationType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WellLogClass:1.0.0](reference-data/WellLogClass.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WellLogDirection:1.0.0](reference-data/WellLogDirection.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WellLogFlowingCondition:1.0.0](reference-data/WellLogFlowingCondition.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WellLogHoleType:1.0.0](reference-data/WellLogHoleType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WellLogMethod:1.0.0](reference-data/WellLogMethod.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WellLogPassType:1.0.0](reference-data/WellLogPassType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WellLogSamplingDomainType:1.0.0](reference-data/WellLogSamplingDomainType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WellLogToolClass:1.0.0](reference-data/WellLogToolClass.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WellLogToolCode:1.0.0](reference-data/WellLogToolCode.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WellPressureDetailedTestCategory:1.0.0](reference-data/WellPressureDetailedTestCategory.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WellPressureTestCategory:1.0.0](reference-data/WellPressureTestCategory.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WellPressureTestGaugeType:1.0.0](reference-data/WellPressureTestGaugeType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WellPressureTestMeasurementPeriodKind:1.0.0](reference-data/WellPressureTestMeasurementPeriodKind.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WellPressureTestProbeType:1.0.0](reference-data/WellPressureTestProbeType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WellPressureTestToolName:1.0.0](reference-data/WellPressureTestToolName.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WellPressureTestValidityStatus:1.0.0](reference-data/WellPressureTestValidityStatus.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WellProductType:1.0.0](reference-data/WellProductType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WellRole:1.0.0](reference-data/WellRole.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WellSiteProductType:1.0.0](reference-data/WellSiteProductType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WellSiteStructureType:1.0.0](reference-data/WellSiteStructureType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WellSiteStructureType:1.0.1](reference-data/WellSiteStructureType.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WellStatusSummary:1.0.0](reference-data/WellStatusSummary.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WellTechnologyApplied:1.0.0](reference-data/WellTechnologyApplied.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WellTreatmentType:1.0.0](reference-data/WellTreatmentType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WellTreatmentType:1.0.1](reference-data/WellTreatmentType.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WettabilityIndexType:1.0.0](reference-data/WettabilityIndexType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WettabilityPhaseType:1.0.0](reference-data/WettabilityPhaseType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WOGnCycleNotation:1.0.0](reference-data/WOGnCycleNotation.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WordFormatType:1.0.0](reference-data/WordFormatType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WorkflowPersonaType:1.0.0](reference-data/WorkflowPersonaType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WorkflowPersonaType:1.0.1](reference-data/WorkflowPersonaType.1.0.1.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WorkflowUsageType:1.0.0](reference-data/WorkflowUsageType.1.0.0.md)|data.NameAlias[]|nested|-|
|&rarr; [osdu:wks:reference-data--WorkflowUsageType:1.0.1](reference-data/WorkflowUsageType.1.0.1.md)|data.NameAlias[]|nested|-|

[Back to TOC](#TOC)

## Group-Type work-product

|Kind|Cumulative Name|Indexer Hint|Comment|
|----|----|----|----|
|&rarr; [osdu:wks:work-product--GenericWorkProduct:1.0.0](manifest/GenericWorkProduct.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product--GenericWorkProduct:1.0.0](manifest/GenericWorkProduct.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product--GenericWorkProduct:1.0.0](manifest/GenericWorkProduct.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product--GenericWorkProduct:1.0.0](manifest/GenericWorkProduct.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product--GenericWorkProduct:1.0.0](manifest/GenericWorkProduct.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product--GenericWorkProduct:1.0.0](manifest/GenericWorkProduct.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product--GenericWorkProduct:1.0.0](manifest/GenericWorkProduct.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product--WorkProduct:1.0.0](work-product/WorkProduct.1.0.0.md)|data.LineageAssertions[]|object (default)|-|

[Back to TOC](#TOC)

## Group-Type work-product-component

|Kind|Cumulative Name|Indexer Hint|Comment|
|----|----|----|----|
|&rarr; [osdu:wks:work-product-component--Activity:1.0.0](work-product-component/Activity.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--Activity:1.0.0](work-product-component/Activity.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--Activity:1.0.0](work-product-component/Activity.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--Activity:1.0.0](work-product-component/Activity.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--Activity:1.0.0](work-product-component/Activity.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--Activity:1.0.0](work-product-component/Activity.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--Activity:1.0.0](work-product-component/Activity.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--Activity:1.0.0](work-product-component/Activity.1.0.0.md)|data.Parameters[]|nested|-|
|&rarr; [osdu:wks:work-product-component--Activity:1.0.0](work-product-component/Activity.1.0.0.md)|data.Parameters[].Keys[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--Activity:1.0.0](work-product-component/Activity.1.0.0.md)|data.SoftwareSpecifications[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--Activity:1.1.0](work-product-component/Activity.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--Activity:1.1.0](work-product-component/Activity.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--Activity:1.1.0](work-product-component/Activity.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--Activity:1.1.0](work-product-component/Activity.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--Activity:1.1.0](work-product-component/Activity.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--Activity:1.1.0](work-product-component/Activity.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--Activity:1.1.0](work-product-component/Activity.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--Activity:1.1.0](work-product-component/Activity.1.1.0.md)|data.Parameters[]|nested|-|
|&rarr; [osdu:wks:work-product-component--Activity:1.1.0](work-product-component/Activity.1.1.0.md)|data.Parameters[].Keys[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--Activity:1.1.0](work-product-component/Activity.1.1.0.md)|data.SoftwareSpecifications[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--Activity:1.1.0](work-product-component/Activity.1.1.0.md)|data.ActivityStates[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--Activity:1.2.0](work-product-component/Activity.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--Activity:1.2.0](work-product-component/Activity.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--Activity:1.2.0](work-product-component/Activity.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--Activity:1.2.0](work-product-component/Activity.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--Activity:1.2.0](work-product-component/Activity.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--Activity:1.2.0](work-product-component/Activity.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--Activity:1.2.0](work-product-component/Activity.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--Activity:1.2.0](work-product-component/Activity.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--Activity:1.2.0](work-product-component/Activity.1.2.0.md)|data.Parameters[]|nested|-|
|&rarr; [osdu:wks:work-product-component--Activity:1.2.0](work-product-component/Activity.1.2.0.md)|data.Parameters[].Keys[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--Activity:1.2.0](work-product-component/Activity.1.2.0.md)|data.SoftwareSpecifications[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--Activity:1.2.0](work-product-component/Activity.1.2.0.md)|data.ActivityStates[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--Activity:1.3.0](work-product-component/Activity.1.3.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--Activity:1.3.0](work-product-component/Activity.1.3.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--Activity:1.3.0](work-product-component/Activity.1.3.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--Activity:1.3.0](work-product-component/Activity.1.3.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--Activity:1.3.0](work-product-component/Activity.1.3.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--Activity:1.3.0](work-product-component/Activity.1.3.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--Activity:1.3.0](work-product-component/Activity.1.3.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--Activity:1.3.0](work-product-component/Activity.1.3.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--Activity:1.3.0](work-product-component/Activity.1.3.0.md)|data.Parameters[]|nested|-|
|&rarr; [osdu:wks:work-product-component--Activity:1.3.0](work-product-component/Activity.1.3.0.md)|data.Parameters[].Keys[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--Activity:1.3.0](work-product-component/Activity.1.3.0.md)|data.SoftwareSpecifications[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--Activity:1.3.0](work-product-component/Activity.1.3.0.md)|data.ActivityStates[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--Activity:1.4.0](work-product-component/Activity.1.4.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--Activity:1.4.0](work-product-component/Activity.1.4.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--Activity:1.4.0](work-product-component/Activity.1.4.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--Activity:1.4.0](work-product-component/Activity.1.4.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--Activity:1.4.0](work-product-component/Activity.1.4.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--Activity:1.4.0](work-product-component/Activity.1.4.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--Activity:1.4.0](work-product-component/Activity.1.4.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--Activity:1.4.0](work-product-component/Activity.1.4.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--Activity:1.4.0](work-product-component/Activity.1.4.0.md)|data.Parameters[]|nested|-|
|&rarr; [osdu:wks:work-product-component--Activity:1.4.0](work-product-component/Activity.1.4.0.md)|data.Parameters[].Keys[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--Activity:1.4.0](work-product-component/Activity.1.4.0.md)|data.SoftwareSpecifications[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--Activity:1.4.0](work-product-component/Activity.1.4.0.md)|data.ActivityStates[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--AquiferInterpretation:1.0.0](work-product-component/AquiferInterpretation.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--AquiferInterpretation:1.0.0](work-product-component/AquiferInterpretation.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--AquiferInterpretation:1.0.0](work-product-component/AquiferInterpretation.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--AquiferInterpretation:1.0.0](work-product-component/AquiferInterpretation.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--AquiferInterpretation:1.0.0](work-product-component/AquiferInterpretation.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--AquiferInterpretation:1.0.0](work-product-component/AquiferInterpretation.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--AquiferInterpretation:1.0.0](work-product-component/AquiferInterpretation.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--AquiferInterpretation:1.1.0](work-product-component/AquiferInterpretation.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--AquiferInterpretation:1.1.0](work-product-component/AquiferInterpretation.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--AquiferInterpretation:1.1.0](work-product-component/AquiferInterpretation.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--AquiferInterpretation:1.1.0](work-product-component/AquiferInterpretation.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--AquiferInterpretation:1.1.0](work-product-component/AquiferInterpretation.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--AquiferInterpretation:1.1.0](work-product-component/AquiferInterpretation.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--AquiferInterpretation:1.1.0](work-product-component/AquiferInterpretation.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--AquiferInterpretation:1.1.0](work-product-component/AquiferInterpretation.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--AquiferInterpretation:1.2.0](work-product-component/AquiferInterpretation.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--AquiferInterpretation:1.2.0](work-product-component/AquiferInterpretation.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--AquiferInterpretation:1.2.0](work-product-component/AquiferInterpretation.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--AquiferInterpretation:1.2.0](work-product-component/AquiferInterpretation.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--AquiferInterpretation:1.2.0](work-product-component/AquiferInterpretation.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--AquiferInterpretation:1.2.0](work-product-component/AquiferInterpretation.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--AquiferInterpretation:1.2.0](work-product-component/AquiferInterpretation.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--AquiferInterpretation:1.2.0](work-product-component/AquiferInterpretation.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--BiostratigraphicStudy:1.0.0](work-product-component/BiostratigraphicStudy.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--BiostratigraphicStudy:1.0.0](work-product-component/BiostratigraphicStudy.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--BiostratigraphicStudy:1.0.0](work-product-component/BiostratigraphicStudy.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--BiostratigraphicStudy:1.0.0](work-product-component/BiostratigraphicStudy.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--BiostratigraphicStudy:1.0.0](work-product-component/BiostratigraphicStudy.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--BiostratigraphicStudy:1.0.0](work-product-component/BiostratigraphicStudy.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--BiostratigraphicStudy:1.0.0](work-product-component/BiostratigraphicStudy.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--BiostratigraphicStudy:1.0.0](work-product-component/BiostratigraphicStudy.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--BiostratigraphicStudy:1.0.0](work-product-component/BiostratigraphicStudy.1.0.0.md)|data.Remarks[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.0.0](work-product-component/CementJob.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.0.0](work-product-component/CementJob.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.0.0](work-product-component/CementJob.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.0.0](work-product-component/CementJob.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.0.0](work-product-component/CementJob.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.0.0](work-product-component/CementJob.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.0.0](work-product-component/CementJob.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.0.0](work-product-component/CementJob.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.0.0](work-product-component/CementJob.1.0.0.md)|data.CementPlugStates[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.0.0](work-product-component/CementJob.1.0.0.md)|data.CementStages[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.0.0](work-product-component/CementJob.1.0.0.md)|data.CementStages[].CementingFluid[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.0.0](work-product-component/CementJob.1.0.0.md)|data.CementStages[].CementingFluid[].Rheometer[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.0.0](work-product-component/CementJob.1.0.0.md)|data.CementStages[].CementingFluid[].CompressiveStrengthTest[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.0.0](work-product-component/CementJob.1.0.0.md)|data.CementStages[].CementingFluid[].ThickeningTimeTest[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.0.0](work-product-component/CementJob.1.0.0.md)|data.CementStages[].CementingFluid[].CementAdditives[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.0.0](work-product-component/CementJob.1.0.0.md)|data.CementStages[].CementingFluid[].CementPumpSchedules[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.0.0](work-product-component/CementJob.1.0.0.md)|data.CementStages[].HesitationSqueeze[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.0.0](work-product-component/CementJob.1.0.0.md)|data.LogEvaluation[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.0.0](work-product-component/CementJob.1.0.0.md)|data.LogEvaluation[].LogEvaluationDepths[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.1.0](work-product-component/CementJob.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.1.0](work-product-component/CementJob.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.1.0](work-product-component/CementJob.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.1.0](work-product-component/CementJob.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.1.0](work-product-component/CementJob.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.1.0](work-product-component/CementJob.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.1.0](work-product-component/CementJob.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.1.0](work-product-component/CementJob.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.1.0](work-product-component/CementJob.1.1.0.md)|data.CementPlugStates[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.1.0](work-product-component/CementJob.1.1.0.md)|data.CementStages[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.1.0](work-product-component/CementJob.1.1.0.md)|data.CementStages[].CementingFluid[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.1.0](work-product-component/CementJob.1.1.0.md)|data.CementStages[].CementingFluid[].Rheometer[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.1.0](work-product-component/CementJob.1.1.0.md)|data.CementStages[].CementingFluid[].CompressiveStrengthTest[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.1.0](work-product-component/CementJob.1.1.0.md)|data.CementStages[].CementingFluid[].ThickeningTimeTest[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.1.0](work-product-component/CementJob.1.1.0.md)|data.CementStages[].CementingFluid[].CementAdditives[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.1.0](work-product-component/CementJob.1.1.0.md)|data.CementStages[].CementingFluid[].CementPumpSchedules[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.1.0](work-product-component/CementJob.1.1.0.md)|data.CementStages[].HesitationSqueeze[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.1.0](work-product-component/CementJob.1.1.0.md)|data.LogEvaluation[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.1.0](work-product-component/CementJob.1.1.0.md)|data.LogEvaluation[].LogEvaluationDepths[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.2.0](work-product-component/CementJob.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.2.0](work-product-component/CementJob.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.2.0](work-product-component/CementJob.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.2.0](work-product-component/CementJob.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.2.0](work-product-component/CementJob.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.2.0](work-product-component/CementJob.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.2.0](work-product-component/CementJob.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.2.0](work-product-component/CementJob.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.2.0](work-product-component/CementJob.1.2.0.md)|data.CementPlugStates[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.2.0](work-product-component/CementJob.1.2.0.md)|data.CementStages[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.2.0](work-product-component/CementJob.1.2.0.md)|data.CementStages[].CementingFluid[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.2.0](work-product-component/CementJob.1.2.0.md)|data.CementStages[].CementingFluid[].Rheometer[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.2.0](work-product-component/CementJob.1.2.0.md)|data.CementStages[].CementingFluid[].CompressiveStrengthTest[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.2.0](work-product-component/CementJob.1.2.0.md)|data.CementStages[].CementingFluid[].ThickeningTimeTest[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.2.0](work-product-component/CementJob.1.2.0.md)|data.CementStages[].CementingFluid[].CementAdditives[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.2.0](work-product-component/CementJob.1.2.0.md)|data.CementStages[].CementingFluid[].CementPumpSchedules[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.2.0](work-product-component/CementJob.1.2.0.md)|data.CementStages[].HesitationSqueeze[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.2.0](work-product-component/CementJob.1.2.0.md)|data.LogEvaluation[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.2.0](work-product-component/CementJob.1.2.0.md)|data.LogEvaluation[].LogEvaluationDepths[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.3.0](work-product-component/CementJob.1.3.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.3.0](work-product-component/CementJob.1.3.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.3.0](work-product-component/CementJob.1.3.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.3.0](work-product-component/CementJob.1.3.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.3.0](work-product-component/CementJob.1.3.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.3.0](work-product-component/CementJob.1.3.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.3.0](work-product-component/CementJob.1.3.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.3.0](work-product-component/CementJob.1.3.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.3.0](work-product-component/CementJob.1.3.0.md)|data.CementPlugStates[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.3.0](work-product-component/CementJob.1.3.0.md)|data.CementStages[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.3.0](work-product-component/CementJob.1.3.0.md)|data.CementStages[].CementingFluid[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.3.0](work-product-component/CementJob.1.3.0.md)|data.CementStages[].CementingFluid[].Rheometer[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.3.0](work-product-component/CementJob.1.3.0.md)|data.CementStages[].CementingFluid[].CompressiveStrengthTest[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.3.0](work-product-component/CementJob.1.3.0.md)|data.CementStages[].CementingFluid[].ThickeningTimeTest[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.3.0](work-product-component/CementJob.1.3.0.md)|data.CementStages[].CementingFluid[].CementAdditives[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.3.0](work-product-component/CementJob.1.3.0.md)|data.CementStages[].CementingFluid[].CementPumpSchedules[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.3.0](work-product-component/CementJob.1.3.0.md)|data.CementStages[].HesitationSqueeze[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.3.0](work-product-component/CementJob.1.3.0.md)|data.LogEvaluation[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--CementJob:1.3.0](work-product-component/CementJob.1.3.0.md)|data.LogEvaluation[].LogEvaluationDepths[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--CollaborationProjectCollection:1.0.0](work-product-component/CollaborationProjectCollection.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--CollaborationProjectCollection:1.0.0](work-product-component/CollaborationProjectCollection.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--CollaborationProjectCollection:1.0.0](work-product-component/CollaborationProjectCollection.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--CollaborationProjectCollection:1.0.0](work-product-component/CollaborationProjectCollection.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--CollaborationProjectCollection:1.0.0](work-product-component/CollaborationProjectCollection.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--CollaborationProjectCollection:1.0.0](work-product-component/CollaborationProjectCollection.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--CollaborationProjectCollection:1.0.0](work-product-component/CollaborationProjectCollection.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--CollaborationProjectCollection:1.0.0](work-product-component/CollaborationProjectCollection.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.0.0](work-product-component/ColumnBasedTable.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.0.0](work-product-component/ColumnBasedTable.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.0.0](work-product-component/ColumnBasedTable.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.0.0](work-product-component/ColumnBasedTable.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.0.0](work-product-component/ColumnBasedTable.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.0.0](work-product-component/ColumnBasedTable.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.0.0](work-product-component/ColumnBasedTable.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.0.0](work-product-component/ColumnBasedTable.1.0.0.md)|data.KeyColumns[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.0.0](work-product-component/ColumnBasedTable.1.0.0.md)|data.KeyColumns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.0.0](work-product-component/ColumnBasedTable.1.0.0.md)|data.Columns[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.0.0](work-product-component/ColumnBasedTable.1.0.0.md)|data.Columns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.0.0](work-product-component/ColumnBasedTable.1.0.0.md)|data.ColumnValues[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.1.0](work-product-component/ColumnBasedTable.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.1.0](work-product-component/ColumnBasedTable.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.1.0](work-product-component/ColumnBasedTable.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.1.0](work-product-component/ColumnBasedTable.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.1.0](work-product-component/ColumnBasedTable.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.1.0](work-product-component/ColumnBasedTable.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.1.0](work-product-component/ColumnBasedTable.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.1.0](work-product-component/ColumnBasedTable.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.1.0](work-product-component/ColumnBasedTable.1.1.0.md)|data.KeyColumns[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.1.0](work-product-component/ColumnBasedTable.1.1.0.md)|data.KeyColumns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.1.0](work-product-component/ColumnBasedTable.1.1.0.md)|data.Columns[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.1.0](work-product-component/ColumnBasedTable.1.1.0.md)|data.Columns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.1.0](work-product-component/ColumnBasedTable.1.1.0.md)|data.ColumnValues[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.2.0](work-product-component/ColumnBasedTable.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.2.0](work-product-component/ColumnBasedTable.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.2.0](work-product-component/ColumnBasedTable.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.2.0](work-product-component/ColumnBasedTable.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.2.0](work-product-component/ColumnBasedTable.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.2.0](work-product-component/ColumnBasedTable.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.2.0](work-product-component/ColumnBasedTable.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.2.0](work-product-component/ColumnBasedTable.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.2.0](work-product-component/ColumnBasedTable.1.2.0.md)|data.KeyColumns[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.2.0](work-product-component/ColumnBasedTable.1.2.0.md)|data.KeyColumns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.2.0](work-product-component/ColumnBasedTable.1.2.0.md)|data.Columns[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.2.0](work-product-component/ColumnBasedTable.1.2.0.md)|data.Columns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.2.0](work-product-component/ColumnBasedTable.1.2.0.md)|data.ColumnValues[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.3.0](work-product-component/ColumnBasedTable.1.3.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.3.0](work-product-component/ColumnBasedTable.1.3.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.3.0](work-product-component/ColumnBasedTable.1.3.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.3.0](work-product-component/ColumnBasedTable.1.3.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.3.0](work-product-component/ColumnBasedTable.1.3.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.3.0](work-product-component/ColumnBasedTable.1.3.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.3.0](work-product-component/ColumnBasedTable.1.3.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.3.0](work-product-component/ColumnBasedTable.1.3.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.3.0](work-product-component/ColumnBasedTable.1.3.0.md)|data.KeyColumns[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.3.0](work-product-component/ColumnBasedTable.1.3.0.md)|data.KeyColumns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.3.0](work-product-component/ColumnBasedTable.1.3.0.md)|data.Columns[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.3.0](work-product-component/ColumnBasedTable.1.3.0.md)|data.Columns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.3.0](work-product-component/ColumnBasedTable.1.3.0.md)|data.ColumnValues[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.4.0](work-product-component/ColumnBasedTable.1.4.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.4.0](work-product-component/ColumnBasedTable.1.4.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.4.0](work-product-component/ColumnBasedTable.1.4.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.4.0](work-product-component/ColumnBasedTable.1.4.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.4.0](work-product-component/ColumnBasedTable.1.4.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.4.0](work-product-component/ColumnBasedTable.1.4.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.4.0](work-product-component/ColumnBasedTable.1.4.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.4.0](work-product-component/ColumnBasedTable.1.4.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.4.0](work-product-component/ColumnBasedTable.1.4.0.md)|data.KeyColumns[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.4.0](work-product-component/ColumnBasedTable.1.4.0.md)|data.KeyColumns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.4.0](work-product-component/ColumnBasedTable.1.4.0.md)|data.Columns[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.4.0](work-product-component/ColumnBasedTable.1.4.0.md)|data.Columns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--ColumnBasedTable:1.4.0](work-product-component/ColumnBasedTable.1.4.0.md)|data.ColumnValues[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--DataQuality:1.0.0](work-product-component/DataQuality.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--DataQuality:1.0.0](work-product-component/DataQuality.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--DataQuality:1.0.0](work-product-component/DataQuality.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--DataQuality:1.0.0](work-product-component/DataQuality.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--DataQuality:1.0.0](work-product-component/DataQuality.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--DataQuality:1.0.0](work-product-component/DataQuality.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--DataQuality:1.0.0](work-product-component/DataQuality.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--DataQuality:1.0.0](work-product-component/DataQuality.1.0.0.md)|data.BusinessRules.DataRuleSets[]|nested|-|
|&rarr; [osdu:wks:work-product-component--DataQuality:1.0.0](work-product-component/DataQuality.1.0.0.md)|data.BusinessRules.DataRules[]|nested|-|
|&rarr; [osdu:wks:work-product-component--DataQuality:1.1.0](work-product-component/DataQuality.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--DataQuality:1.1.0](work-product-component/DataQuality.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--DataQuality:1.1.0](work-product-component/DataQuality.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--DataQuality:1.1.0](work-product-component/DataQuality.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--DataQuality:1.1.0](work-product-component/DataQuality.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--DataQuality:1.1.0](work-product-component/DataQuality.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--DataQuality:1.1.0](work-product-component/DataQuality.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--DataQuality:1.1.0](work-product-component/DataQuality.1.1.0.md)|data.BusinessRules.DataRuleSets[]|nested|-|
|&rarr; [osdu:wks:work-product-component--DataQuality:1.1.0](work-product-component/DataQuality.1.1.0.md)|data.BusinessRules.DataRules[]|nested|-|
|&rarr; [osdu:wks:work-product-component--DataQuality:1.2.0](work-product-component/DataQuality.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--DataQuality:1.2.0](work-product-component/DataQuality.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--DataQuality:1.2.0](work-product-component/DataQuality.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--DataQuality:1.2.0](work-product-component/DataQuality.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--DataQuality:1.2.0](work-product-component/DataQuality.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--DataQuality:1.2.0](work-product-component/DataQuality.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--DataQuality:1.2.0](work-product-component/DataQuality.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--DataQuality:1.2.0](work-product-component/DataQuality.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--DataQuality:1.2.0](work-product-component/DataQuality.1.2.0.md)|data.BusinessRules.DataRuleSets[]|nested|-|
|&rarr; [osdu:wks:work-product-component--DataQuality:1.2.0](work-product-component/DataQuality.1.2.0.md)|data.BusinessRules.DataRules[]|nested|-|
|&rarr; [osdu:wks:work-product-component--DataQuality:1.3.0](work-product-component/DataQuality.1.3.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--DataQuality:1.3.0](work-product-component/DataQuality.1.3.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--DataQuality:1.3.0](work-product-component/DataQuality.1.3.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--DataQuality:1.3.0](work-product-component/DataQuality.1.3.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--DataQuality:1.3.0](work-product-component/DataQuality.1.3.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--DataQuality:1.3.0](work-product-component/DataQuality.1.3.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--DataQuality:1.3.0](work-product-component/DataQuality.1.3.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--DataQuality:1.3.0](work-product-component/DataQuality.1.3.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--DataQuality:1.3.0](work-product-component/DataQuality.1.3.0.md)|data.BusinessRules.DataRuleSets[]|nested|-|
|&rarr; [osdu:wks:work-product-component--DataQuality:1.3.0](work-product-component/DataQuality.1.3.0.md)|data.BusinessRules.DataRules[]|nested|-|
|&rarr; [osdu:wks:work-product-component--DataQuality:2.0.0](work-product-component/DataQuality.2.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--DataQuality:2.0.0](work-product-component/DataQuality.2.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--DataQuality:2.0.0](work-product-component/DataQuality.2.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--DataQuality:2.0.0](work-product-component/DataQuality.2.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--DataQuality:2.0.0](work-product-component/DataQuality.2.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--DataQuality:2.0.0](work-product-component/DataQuality.2.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--DataQuality:2.0.0](work-product-component/DataQuality.2.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--DataQuality:2.0.0](work-product-component/DataQuality.2.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--DataQuality:2.0.0](work-product-component/DataQuality.2.0.0.md)|data.DataRules[]|nested|-|
|&rarr; [osdu:wks:work-product-component--DataQuality:2.0.0](work-product-component/DataQuality.2.0.0.md)|data.DataRules[].AssessmentResults[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--DataQuality:2.0.0](work-product-component/DataQuality.2.0.0.md)|data.DimensionMetrics[]|nested|-|
|&rarr; [osdu:wks:work-product-component--DataQualitySummary:1.0.0](work-product-component/DataQualitySummary.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--DataQualitySummary:1.0.0](work-product-component/DataQualitySummary.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--DataQualitySummary:1.0.0](work-product-component/DataQualitySummary.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--DataQualitySummary:1.0.0](work-product-component/DataQualitySummary.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--DataQualitySummary:1.0.0](work-product-component/DataQualitySummary.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--DataQualitySummary:1.0.0](work-product-component/DataQualitySummary.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--DataQualitySummary:1.0.0](work-product-component/DataQualitySummary.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--DataQualitySummary:1.0.0](work-product-component/DataQualitySummary.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--DataQualitySummary:1.0.0](work-product-component/DataQualitySummary.1.0.0.md)|data.DataQualitySummarySet[]|nested|-|
|&rarr; [osdu:wks:work-product-component--DataQualitySummary:1.0.0](work-product-component/DataQualitySummary.1.0.0.md)|data.DataQualitySummarySet[].DimensionMetrics[]|nested|-|
|&rarr; [osdu:wks:work-product-component--Document:1.0.0](work-product-component/Document.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--Document:1.0.0](work-product-component/Document.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--Document:1.0.0](work-product-component/Document.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--Document:1.0.0](work-product-component/Document.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--Document:1.0.0](work-product-component/Document.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--Document:1.0.0](work-product-component/Document.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--Document:1.0.0](work-product-component/Document.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--Document:1.1.0](work-product-component/Document.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--Document:1.1.0](work-product-component/Document.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--Document:1.1.0](work-product-component/Document.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--Document:1.1.0](work-product-component/Document.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--Document:1.1.0](work-product-component/Document.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--Document:1.1.0](work-product-component/Document.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--Document:1.1.0](work-product-component/Document.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--Document:1.1.0](work-product-component/Document.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--Document:1.2.0](work-product-component/Document.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--Document:1.2.0](work-product-component/Document.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--Document:1.2.0](work-product-component/Document.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--Document:1.2.0](work-product-component/Document.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--Document:1.2.0](work-product-component/Document.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--Document:1.2.0](work-product-component/Document.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--Document:1.2.0](work-product-component/Document.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--Document:1.2.0](work-product-component/Document.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--Document:1.3.0](work-product-component/Document.1.3.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--Document:1.3.0](work-product-component/Document.1.3.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--Document:1.3.0](work-product-component/Document.1.3.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--Document:1.3.0](work-product-component/Document.1.3.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--Document:1.3.0](work-product-component/Document.1.3.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--Document:1.3.0](work-product-component/Document.1.3.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--Document:1.3.0](work-product-component/Document.1.3.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--Document:1.3.0](work-product-component/Document.1.3.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--Document:2.0.0](work-product-component/Document.2.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--Document:2.0.0](work-product-component/Document.2.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--Document:2.0.0](work-product-component/Document.2.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--Document:2.0.0](work-product-component/Document.2.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--Document:2.0.0](work-product-component/Document.2.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--Document:2.0.0](work-product-component/Document.2.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--Document:2.0.0](work-product-component/Document.2.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--Document:2.0.0](work-product-component/Document.2.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--DowntimeEvent:1.0.0](work-product-component/DowntimeEvent.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--DowntimeEvent:1.0.0](work-product-component/DowntimeEvent.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--DowntimeEvent:1.0.0](work-product-component/DowntimeEvent.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--DowntimeEvent:1.0.0](work-product-component/DowntimeEvent.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--DowntimeEvent:1.0.0](work-product-component/DowntimeEvent.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--DowntimeEvent:1.0.0](work-product-component/DowntimeEvent.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--DowntimeEvent:1.0.0](work-product-component/DowntimeEvent.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--DowntimeEvent:1.0.0](work-product-component/DowntimeEvent.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--EarthModelInterpretation:1.0.0](work-product-component/EarthModelInterpretation.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--EarthModelInterpretation:1.0.0](work-product-component/EarthModelInterpretation.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--EarthModelInterpretation:1.0.0](work-product-component/EarthModelInterpretation.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--EarthModelInterpretation:1.0.0](work-product-component/EarthModelInterpretation.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--EarthModelInterpretation:1.0.0](work-product-component/EarthModelInterpretation.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--EarthModelInterpretation:1.0.0](work-product-component/EarthModelInterpretation.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--EarthModelInterpretation:1.0.0](work-product-component/EarthModelInterpretation.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--EarthModelInterpretation:1.1.0](work-product-component/EarthModelInterpretation.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--EarthModelInterpretation:1.1.0](work-product-component/EarthModelInterpretation.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--EarthModelInterpretation:1.1.0](work-product-component/EarthModelInterpretation.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--EarthModelInterpretation:1.1.0](work-product-component/EarthModelInterpretation.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--EarthModelInterpretation:1.1.0](work-product-component/EarthModelInterpretation.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--EarthModelInterpretation:1.1.0](work-product-component/EarthModelInterpretation.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--EarthModelInterpretation:1.1.0](work-product-component/EarthModelInterpretation.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--EarthModelInterpretation:1.1.0](work-product-component/EarthModelInterpretation.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--EarthModelInterpretation:1.2.0](work-product-component/EarthModelInterpretation.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--EarthModelInterpretation:1.2.0](work-product-component/EarthModelInterpretation.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--EarthModelInterpretation:1.2.0](work-product-component/EarthModelInterpretation.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--EarthModelInterpretation:1.2.0](work-product-component/EarthModelInterpretation.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--EarthModelInterpretation:1.2.0](work-product-component/EarthModelInterpretation.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--EarthModelInterpretation:1.2.0](work-product-component/EarthModelInterpretation.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--EarthModelInterpretation:1.2.0](work-product-component/EarthModelInterpretation.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--EarthModelInterpretation:1.2.0](work-product-component/EarthModelInterpretation.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FaultInterpretation:1.0.0](work-product-component/FaultInterpretation.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FaultInterpretation:1.0.0](work-product-component/FaultInterpretation.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--FaultInterpretation:1.0.0](work-product-component/FaultInterpretation.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--FaultInterpretation:1.0.0](work-product-component/FaultInterpretation.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FaultInterpretation:1.0.0](work-product-component/FaultInterpretation.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FaultInterpretation:1.0.0](work-product-component/FaultInterpretation.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--FaultInterpretation:1.0.0](work-product-component/FaultInterpretation.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FaultInterpretation:1.0.0](work-product-component/FaultInterpretation.1.0.0.md)|data.FaultThrowDescriptions[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--FaultInterpretation:1.1.0](work-product-component/FaultInterpretation.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FaultInterpretation:1.1.0](work-product-component/FaultInterpretation.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--FaultInterpretation:1.1.0](work-product-component/FaultInterpretation.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--FaultInterpretation:1.1.0](work-product-component/FaultInterpretation.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FaultInterpretation:1.1.0](work-product-component/FaultInterpretation.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FaultInterpretation:1.1.0](work-product-component/FaultInterpretation.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--FaultInterpretation:1.1.0](work-product-component/FaultInterpretation.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--FaultInterpretation:1.1.0](work-product-component/FaultInterpretation.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FaultInterpretation:1.1.0](work-product-component/FaultInterpretation.1.1.0.md)|data.FaultThrowDescriptions[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--FaultInterpretation:1.2.0](work-product-component/FaultInterpretation.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FaultInterpretation:1.2.0](work-product-component/FaultInterpretation.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--FaultInterpretation:1.2.0](work-product-component/FaultInterpretation.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FaultInterpretation:1.2.0](work-product-component/FaultInterpretation.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FaultInterpretation:1.2.0](work-product-component/FaultInterpretation.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FaultInterpretation:1.2.0](work-product-component/FaultInterpretation.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--FaultInterpretation:1.2.0](work-product-component/FaultInterpretation.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--FaultInterpretation:1.2.0](work-product-component/FaultInterpretation.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FaultInterpretation:1.2.0](work-product-component/FaultInterpretation.1.2.0.md)|data.FaultThrowDescriptions[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--FaultInterpretation:1.3.0](work-product-component/FaultInterpretation.1.3.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FaultInterpretation:1.3.0](work-product-component/FaultInterpretation.1.3.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--FaultInterpretation:1.3.0](work-product-component/FaultInterpretation.1.3.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FaultInterpretation:1.3.0](work-product-component/FaultInterpretation.1.3.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FaultInterpretation:1.3.0](work-product-component/FaultInterpretation.1.3.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FaultInterpretation:1.3.0](work-product-component/FaultInterpretation.1.3.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--FaultInterpretation:1.3.0](work-product-component/FaultInterpretation.1.3.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--FaultInterpretation:1.3.0](work-product-component/FaultInterpretation.1.3.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FaultInterpretation:1.3.0](work-product-component/FaultInterpretation.1.3.0.md)|data.FaultThrowDescriptions[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--FaultSystem:1.0.0](work-product-component/FaultSystem.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FaultSystem:1.0.0](work-product-component/FaultSystem.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--FaultSystem:1.0.0](work-product-component/FaultSystem.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--FaultSystem:1.0.0](work-product-component/FaultSystem.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FaultSystem:1.0.0](work-product-component/FaultSystem.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FaultSystem:1.0.0](work-product-component/FaultSystem.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--FaultSystem:1.0.0](work-product-component/FaultSystem.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FaultSystem:1.0.0](work-product-component/FaultSystem.1.0.0.md)|data.Faults[]|nested|-|
|&rarr; [osdu:wks:work-product-component--FaultSystem:1.1.0](work-product-component/FaultSystem.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FaultSystem:1.1.0](work-product-component/FaultSystem.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--FaultSystem:1.1.0](work-product-component/FaultSystem.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--FaultSystem:1.1.0](work-product-component/FaultSystem.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FaultSystem:1.1.0](work-product-component/FaultSystem.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FaultSystem:1.1.0](work-product-component/FaultSystem.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--FaultSystem:1.1.0](work-product-component/FaultSystem.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FaultSystem:1.1.0](work-product-component/FaultSystem.1.1.0.md)|data.Faults[]|nested|-|
|&rarr; [osdu:wks:work-product-component--FaultSystem:1.2.0](work-product-component/FaultSystem.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FaultSystem:1.2.0](work-product-component/FaultSystem.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--FaultSystem:1.2.0](work-product-component/FaultSystem.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--FaultSystem:1.2.0](work-product-component/FaultSystem.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FaultSystem:1.2.0](work-product-component/FaultSystem.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FaultSystem:1.2.0](work-product-component/FaultSystem.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--FaultSystem:1.2.0](work-product-component/FaultSystem.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FaultSystem:1.2.0](work-product-component/FaultSystem.1.2.0.md)|data.Faults[]|nested|-|
|&rarr; [osdu:wks:work-product-component--FaultSystem:1.3.0](work-product-component/FaultSystem.1.3.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FaultSystem:1.3.0](work-product-component/FaultSystem.1.3.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--FaultSystem:1.3.0](work-product-component/FaultSystem.1.3.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--FaultSystem:1.3.0](work-product-component/FaultSystem.1.3.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FaultSystem:1.3.0](work-product-component/FaultSystem.1.3.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FaultSystem:1.3.0](work-product-component/FaultSystem.1.3.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--FaultSystem:1.3.0](work-product-component/FaultSystem.1.3.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--FaultSystem:1.3.0](work-product-component/FaultSystem.1.3.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FaultSystem:1.3.0](work-product-component/FaultSystem.1.3.0.md)|data.Faults[]|nested|-|
|&rarr; [osdu:wks:work-product-component--FaultSystem:1.4.0](work-product-component/FaultSystem.1.4.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FaultSystem:1.4.0](work-product-component/FaultSystem.1.4.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--FaultSystem:1.4.0](work-product-component/FaultSystem.1.4.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FaultSystem:1.4.0](work-product-component/FaultSystem.1.4.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FaultSystem:1.4.0](work-product-component/FaultSystem.1.4.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FaultSystem:1.4.0](work-product-component/FaultSystem.1.4.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--FaultSystem:1.4.0](work-product-component/FaultSystem.1.4.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--FaultSystem:1.4.0](work-product-component/FaultSystem.1.4.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FaultSystem:1.4.0](work-product-component/FaultSystem.1.4.0.md)|data.Faults[]|nested|-|
|&rarr; [osdu:wks:work-product-component--FaultSystem:1.4.1](work-product-component/FaultSystem.1.4.1.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FaultSystem:1.4.1](work-product-component/FaultSystem.1.4.1.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--FaultSystem:1.4.1](work-product-component/FaultSystem.1.4.1.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FaultSystem:1.4.1](work-product-component/FaultSystem.1.4.1.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FaultSystem:1.4.1](work-product-component/FaultSystem.1.4.1.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FaultSystem:1.4.1](work-product-component/FaultSystem.1.4.1.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--FaultSystem:1.4.1](work-product-component/FaultSystem.1.4.1.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--FaultSystem:1.4.1](work-product-component/FaultSystem.1.4.1.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FaultSystem:1.4.1](work-product-component/FaultSystem.1.4.1.md)|data.Faults[]|nested|-|
|&rarr; [osdu:wks:work-product-component--FlowTest:1.0.0](work-product-component/FlowTest.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FlowTest:1.0.0](work-product-component/FlowTest.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--FlowTest:1.0.0](work-product-component/FlowTest.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FlowTest:1.0.0](work-product-component/FlowTest.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FlowTest:1.0.0](work-product-component/FlowTest.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FlowTest:1.0.0](work-product-component/FlowTest.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--FlowTest:1.0.0](work-product-component/FlowTest.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--FlowTest:1.0.0](work-product-component/FlowTest.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FluidBoundaryInterpretation:1.0.0](work-product-component/FluidBoundaryInterpretation.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FluidBoundaryInterpretation:1.0.0](work-product-component/FluidBoundaryInterpretation.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--FluidBoundaryInterpretation:1.0.0](work-product-component/FluidBoundaryInterpretation.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--FluidBoundaryInterpretation:1.0.0](work-product-component/FluidBoundaryInterpretation.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FluidBoundaryInterpretation:1.0.0](work-product-component/FluidBoundaryInterpretation.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FluidBoundaryInterpretation:1.0.0](work-product-component/FluidBoundaryInterpretation.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--FluidBoundaryInterpretation:1.0.0](work-product-component/FluidBoundaryInterpretation.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FluidBoundaryInterpretation:1.1.0](work-product-component/FluidBoundaryInterpretation.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FluidBoundaryInterpretation:1.1.0](work-product-component/FluidBoundaryInterpretation.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--FluidBoundaryInterpretation:1.1.0](work-product-component/FluidBoundaryInterpretation.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--FluidBoundaryInterpretation:1.1.0](work-product-component/FluidBoundaryInterpretation.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FluidBoundaryInterpretation:1.1.0](work-product-component/FluidBoundaryInterpretation.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FluidBoundaryInterpretation:1.1.0](work-product-component/FluidBoundaryInterpretation.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--FluidBoundaryInterpretation:1.1.0](work-product-component/FluidBoundaryInterpretation.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--FluidBoundaryInterpretation:1.1.0](work-product-component/FluidBoundaryInterpretation.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FluidBoundaryInterpretation:1.2.0](work-product-component/FluidBoundaryInterpretation.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FluidBoundaryInterpretation:1.2.0](work-product-component/FluidBoundaryInterpretation.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--FluidBoundaryInterpretation:1.2.0](work-product-component/FluidBoundaryInterpretation.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FluidBoundaryInterpretation:1.2.0](work-product-component/FluidBoundaryInterpretation.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FluidBoundaryInterpretation:1.2.0](work-product-component/FluidBoundaryInterpretation.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FluidBoundaryInterpretation:1.2.0](work-product-component/FluidBoundaryInterpretation.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--FluidBoundaryInterpretation:1.2.0](work-product-component/FluidBoundaryInterpretation.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--FluidBoundaryInterpretation:1.2.0](work-product-component/FluidBoundaryInterpretation.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FluidModel:1.0.0](work-product-component/FluidModel.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FluidModel:1.0.0](work-product-component/FluidModel.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--FluidModel:1.0.0](work-product-component/FluidModel.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FluidModel:1.0.0](work-product-component/FluidModel.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FluidModel:1.0.0](work-product-component/FluidModel.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FluidModel:1.0.0](work-product-component/FluidModel.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--FluidModel:1.0.0](work-product-component/FluidModel.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--FluidModel:1.0.0](work-product-component/FluidModel.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FluidModel:1.0.0](work-product-component/FluidModel.1.0.0.md)|data.BasisOfModelling.ModelPropertyFormulationMethods[]|nested|-|
|&rarr; [osdu:wks:work-product-component--FluidModel:1.0.0](work-product-component/FluidModel.1.0.0.md)|data.ModellingContacts[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--FluidModel:1.0.0](work-product-component/FluidModel.1.0.0.md)|data.Remarks[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FormationIntegrityTest:1.0.0](work-product-component/FormationIntegrityTest.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FormationIntegrityTest:1.0.0](work-product-component/FormationIntegrityTest.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--FormationIntegrityTest:1.0.0](work-product-component/FormationIntegrityTest.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--FormationIntegrityTest:1.0.0](work-product-component/FormationIntegrityTest.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FormationIntegrityTest:1.0.0](work-product-component/FormationIntegrityTest.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FormationIntegrityTest:1.0.0](work-product-component/FormationIntegrityTest.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--FormationIntegrityTest:1.0.0](work-product-component/FormationIntegrityTest.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FormationIntegrityTest:1.0.0](work-product-component/FormationIntegrityTest.1.0.0.md)|data.VolumePressureResponses[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--FormationIntegrityTest:1.1.0](work-product-component/FormationIntegrityTest.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FormationIntegrityTest:1.1.0](work-product-component/FormationIntegrityTest.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--FormationIntegrityTest:1.1.0](work-product-component/FormationIntegrityTest.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--FormationIntegrityTest:1.1.0](work-product-component/FormationIntegrityTest.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FormationIntegrityTest:1.1.0](work-product-component/FormationIntegrityTest.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FormationIntegrityTest:1.1.0](work-product-component/FormationIntegrityTest.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--FormationIntegrityTest:1.1.0](work-product-component/FormationIntegrityTest.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--FormationIntegrityTest:1.1.0](work-product-component/FormationIntegrityTest.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FormationIntegrityTest:1.1.0](work-product-component/FormationIntegrityTest.1.1.0.md)|data.VolumePressureResponses[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--FormationIntegrityTest:1.2.0](work-product-component/FormationIntegrityTest.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FormationIntegrityTest:1.2.0](work-product-component/FormationIntegrityTest.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--FormationIntegrityTest:1.2.0](work-product-component/FormationIntegrityTest.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FormationIntegrityTest:1.2.0](work-product-component/FormationIntegrityTest.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FormationIntegrityTest:1.2.0](work-product-component/FormationIntegrityTest.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FormationIntegrityTest:1.2.0](work-product-component/FormationIntegrityTest.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--FormationIntegrityTest:1.2.0](work-product-component/FormationIntegrityTest.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--FormationIntegrityTest:1.2.0](work-product-component/FormationIntegrityTest.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--FormationIntegrityTest:1.2.0](work-product-component/FormationIntegrityTest.1.2.0.md)|data.VolumePressureResponses[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--GenericImage:1.0.0](work-product-component/GenericImage.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GenericImage:1.0.0](work-product-component/GenericImage.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GenericImage:1.0.0](work-product-component/GenericImage.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--GenericImage:1.0.0](work-product-component/GenericImage.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GenericImage:1.0.0](work-product-component/GenericImage.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GenericImage:1.0.0](work-product-component/GenericImage.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GenericImage:1.0.0](work-product-component/GenericImage.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GenericImage:1.1.0](work-product-component/GenericImage.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GenericImage:1.1.0](work-product-component/GenericImage.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GenericImage:1.1.0](work-product-component/GenericImage.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--GenericImage:1.1.0](work-product-component/GenericImage.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GenericImage:1.1.0](work-product-component/GenericImage.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GenericImage:1.1.0](work-product-component/GenericImage.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GenericImage:1.1.0](work-product-component/GenericImage.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GenericImage:1.1.0](work-product-component/GenericImage.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GenericImage:1.2.0](work-product-component/GenericImage.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GenericImage:1.2.0](work-product-component/GenericImage.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GenericImage:1.2.0](work-product-component/GenericImage.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GenericImage:1.2.0](work-product-component/GenericImage.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GenericImage:1.2.0](work-product-component/GenericImage.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GenericImage:1.2.0](work-product-component/GenericImage.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GenericImage:1.2.0](work-product-component/GenericImage.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GenericImage:1.2.0](work-product-component/GenericImage.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GenericProperty:1.0.0](work-product-component/GenericProperty.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GenericProperty:1.0.0](work-product-component/GenericProperty.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GenericProperty:1.0.0](work-product-component/GenericProperty.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--GenericProperty:1.0.0](work-product-component/GenericProperty.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GenericProperty:1.0.0](work-product-component/GenericProperty.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GenericProperty:1.0.0](work-product-component/GenericProperty.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GenericProperty:1.0.0](work-product-component/GenericProperty.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GenericProperty:1.0.0](work-product-component/GenericProperty.1.0.0.md)|data.FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--GenericProperty:1.1.0](work-product-component/GenericProperty.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GenericProperty:1.1.0](work-product-component/GenericProperty.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GenericProperty:1.1.0](work-product-component/GenericProperty.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--GenericProperty:1.1.0](work-product-component/GenericProperty.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GenericProperty:1.1.0](work-product-component/GenericProperty.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GenericProperty:1.1.0](work-product-component/GenericProperty.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GenericProperty:1.1.0](work-product-component/GenericProperty.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GenericProperty:1.1.0](work-product-component/GenericProperty.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GenericProperty:1.1.0](work-product-component/GenericProperty.1.1.0.md)|data.FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--GenericProperty:1.2.0](work-product-component/GenericProperty.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GenericProperty:1.2.0](work-product-component/GenericProperty.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GenericProperty:1.2.0](work-product-component/GenericProperty.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GenericProperty:1.2.0](work-product-component/GenericProperty.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GenericProperty:1.2.0](work-product-component/GenericProperty.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GenericProperty:1.2.0](work-product-component/GenericProperty.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GenericProperty:1.2.0](work-product-component/GenericProperty.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GenericProperty:1.2.0](work-product-component/GenericProperty.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GenericProperty:1.2.0](work-product-component/GenericProperty.1.2.0.md)|data.FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--GenericProperty:1.3.0](work-product-component/GenericProperty.1.3.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GenericProperty:1.3.0](work-product-component/GenericProperty.1.3.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GenericProperty:1.3.0](work-product-component/GenericProperty.1.3.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GenericProperty:1.3.0](work-product-component/GenericProperty.1.3.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GenericProperty:1.3.0](work-product-component/GenericProperty.1.3.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GenericProperty:1.3.0](work-product-component/GenericProperty.1.3.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GenericProperty:1.3.0](work-product-component/GenericProperty.1.3.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GenericProperty:1.3.0](work-product-component/GenericProperty.1.3.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GenericProperty:1.3.0](work-product-component/GenericProperty.1.3.0.md)|data.FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--GenericRepresentation:1.0.0](work-product-component/GenericRepresentation.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GenericRepresentation:1.0.0](work-product-component/GenericRepresentation.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GenericRepresentation:1.0.0](work-product-component/GenericRepresentation.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--GenericRepresentation:1.0.0](work-product-component/GenericRepresentation.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GenericRepresentation:1.0.0](work-product-component/GenericRepresentation.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GenericRepresentation:1.0.0](work-product-component/GenericRepresentation.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GenericRepresentation:1.0.0](work-product-component/GenericRepresentation.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GenericRepresentation:1.0.0](work-product-component/GenericRepresentation.1.0.0.md)|data.IndexableElementCount[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--GenericRepresentation:1.1.0](work-product-component/GenericRepresentation.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GenericRepresentation:1.1.0](work-product-component/GenericRepresentation.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GenericRepresentation:1.1.0](work-product-component/GenericRepresentation.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--GenericRepresentation:1.1.0](work-product-component/GenericRepresentation.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GenericRepresentation:1.1.0](work-product-component/GenericRepresentation.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GenericRepresentation:1.1.0](work-product-component/GenericRepresentation.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GenericRepresentation:1.1.0](work-product-component/GenericRepresentation.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GenericRepresentation:1.1.0](work-product-component/GenericRepresentation.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GenericRepresentation:1.1.0](work-product-component/GenericRepresentation.1.1.0.md)|data.IndexableElementCount[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--GenericRepresentation:1.2.0](work-product-component/GenericRepresentation.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GenericRepresentation:1.2.0](work-product-component/GenericRepresentation.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GenericRepresentation:1.2.0](work-product-component/GenericRepresentation.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GenericRepresentation:1.2.0](work-product-component/GenericRepresentation.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GenericRepresentation:1.2.0](work-product-component/GenericRepresentation.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GenericRepresentation:1.2.0](work-product-component/GenericRepresentation.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GenericRepresentation:1.2.0](work-product-component/GenericRepresentation.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GenericRepresentation:1.2.0](work-product-component/GenericRepresentation.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GenericRepresentation:1.2.0](work-product-component/GenericRepresentation.1.2.0.md)|data.IndexableElementCount[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--GenericWorkProductComponent:1.0.0](manifest/GenericWorkProductComponent.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GenericWorkProductComponent:1.0.0](manifest/GenericWorkProductComponent.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GenericWorkProductComponent:1.0.0](manifest/GenericWorkProductComponent.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--GenericWorkProductComponent:1.0.0](manifest/GenericWorkProductComponent.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GenericWorkProductComponent:1.0.0](manifest/GenericWorkProductComponent.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GenericWorkProductComponent:1.0.0](manifest/GenericWorkProductComponent.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GenericWorkProductComponent:1.0.0](manifest/GenericWorkProductComponent.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeobodyBoundaryInterpretation:1.0.0](work-product-component/GeobodyBoundaryInterpretation.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeobodyBoundaryInterpretation:1.0.0](work-product-component/GeobodyBoundaryInterpretation.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GeobodyBoundaryInterpretation:1.0.0](work-product-component/GeobodyBoundaryInterpretation.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--GeobodyBoundaryInterpretation:1.0.0](work-product-component/GeobodyBoundaryInterpretation.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeobodyBoundaryInterpretation:1.0.0](work-product-component/GeobodyBoundaryInterpretation.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeobodyBoundaryInterpretation:1.0.0](work-product-component/GeobodyBoundaryInterpretation.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GeobodyBoundaryInterpretation:1.0.0](work-product-component/GeobodyBoundaryInterpretation.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeobodyBoundaryInterpretation:1.1.0](work-product-component/GeobodyBoundaryInterpretation.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeobodyBoundaryInterpretation:1.1.0](work-product-component/GeobodyBoundaryInterpretation.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GeobodyBoundaryInterpretation:1.1.0](work-product-component/GeobodyBoundaryInterpretation.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--GeobodyBoundaryInterpretation:1.1.0](work-product-component/GeobodyBoundaryInterpretation.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeobodyBoundaryInterpretation:1.1.0](work-product-component/GeobodyBoundaryInterpretation.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeobodyBoundaryInterpretation:1.1.0](work-product-component/GeobodyBoundaryInterpretation.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GeobodyBoundaryInterpretation:1.1.0](work-product-component/GeobodyBoundaryInterpretation.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GeobodyBoundaryInterpretation:1.1.0](work-product-component/GeobodyBoundaryInterpretation.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeobodyBoundaryInterpretation:1.2.0](work-product-component/GeobodyBoundaryInterpretation.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeobodyBoundaryInterpretation:1.2.0](work-product-component/GeobodyBoundaryInterpretation.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GeobodyBoundaryInterpretation:1.2.0](work-product-component/GeobodyBoundaryInterpretation.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeobodyBoundaryInterpretation:1.2.0](work-product-component/GeobodyBoundaryInterpretation.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeobodyBoundaryInterpretation:1.2.0](work-product-component/GeobodyBoundaryInterpretation.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeobodyBoundaryInterpretation:1.2.0](work-product-component/GeobodyBoundaryInterpretation.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GeobodyBoundaryInterpretation:1.2.0](work-product-component/GeobodyBoundaryInterpretation.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GeobodyBoundaryInterpretation:1.2.0](work-product-component/GeobodyBoundaryInterpretation.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeobodyInterpretation:1.0.0](work-product-component/GeobodyInterpretation.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeobodyInterpretation:1.0.0](work-product-component/GeobodyInterpretation.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GeobodyInterpretation:1.0.0](work-product-component/GeobodyInterpretation.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--GeobodyInterpretation:1.0.0](work-product-component/GeobodyInterpretation.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeobodyInterpretation:1.0.0](work-product-component/GeobodyInterpretation.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeobodyInterpretation:1.0.0](work-product-component/GeobodyInterpretation.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GeobodyInterpretation:1.0.0](work-product-component/GeobodyInterpretation.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeobodyInterpretation:1.1.0](work-product-component/GeobodyInterpretation.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeobodyInterpretation:1.1.0](work-product-component/GeobodyInterpretation.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GeobodyInterpretation:1.1.0](work-product-component/GeobodyInterpretation.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--GeobodyInterpretation:1.1.0](work-product-component/GeobodyInterpretation.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeobodyInterpretation:1.1.0](work-product-component/GeobodyInterpretation.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeobodyInterpretation:1.1.0](work-product-component/GeobodyInterpretation.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GeobodyInterpretation:1.1.0](work-product-component/GeobodyInterpretation.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GeobodyInterpretation:1.1.0](work-product-component/GeobodyInterpretation.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeobodyInterpretation:1.2.0](work-product-component/GeobodyInterpretation.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeobodyInterpretation:1.2.0](work-product-component/GeobodyInterpretation.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GeobodyInterpretation:1.2.0](work-product-component/GeobodyInterpretation.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeobodyInterpretation:1.2.0](work-product-component/GeobodyInterpretation.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeobodyInterpretation:1.2.0](work-product-component/GeobodyInterpretation.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeobodyInterpretation:1.2.0](work-product-component/GeobodyInterpretation.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GeobodyInterpretation:1.2.0](work-product-component/GeobodyInterpretation.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GeobodyInterpretation:1.2.0](work-product-component/GeobodyInterpretation.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeobodyInterpretation:1.3.0](work-product-component/GeobodyInterpretation.1.3.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeobodyInterpretation:1.3.0](work-product-component/GeobodyInterpretation.1.3.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GeobodyInterpretation:1.3.0](work-product-component/GeobodyInterpretation.1.3.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeobodyInterpretation:1.3.0](work-product-component/GeobodyInterpretation.1.3.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeobodyInterpretation:1.3.0](work-product-component/GeobodyInterpretation.1.3.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeobodyInterpretation:1.3.0](work-product-component/GeobodyInterpretation.1.3.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GeobodyInterpretation:1.3.0](work-product-component/GeobodyInterpretation.1.3.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GeobodyInterpretation:1.3.0](work-product-component/GeobodyInterpretation.1.3.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeoLabelSet:1.0.0](work-product-component/GeoLabelSet.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeoLabelSet:1.0.0](work-product-component/GeoLabelSet.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GeoLabelSet:1.0.0](work-product-component/GeoLabelSet.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeoLabelSet:1.0.0](work-product-component/GeoLabelSet.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeoLabelSet:1.0.0](work-product-component/GeoLabelSet.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeoLabelSet:1.0.0](work-product-component/GeoLabelSet.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GeoLabelSet:1.0.0](work-product-component/GeoLabelSet.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GeoLabelSet:1.0.0](work-product-component/GeoLabelSet.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeoLabelSet:1.0.0](work-product-component/GeoLabelSet.1.0.0.md)|data.LabelAndValues[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GeoLabelSet:1.1.0](work-product-component/GeoLabelSet.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeoLabelSet:1.1.0](work-product-component/GeoLabelSet.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GeoLabelSet:1.1.0](work-product-component/GeoLabelSet.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeoLabelSet:1.1.0](work-product-component/GeoLabelSet.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeoLabelSet:1.1.0](work-product-component/GeoLabelSet.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeoLabelSet:1.1.0](work-product-component/GeoLabelSet.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GeoLabelSet:1.1.0](work-product-component/GeoLabelSet.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GeoLabelSet:1.1.0](work-product-component/GeoLabelSet.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeoLabelSet:1.1.0](work-product-component/GeoLabelSet.1.1.0.md)|data.LabelAndValues[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GeologicUnitOccurrenceInterpretation:1.0.0](work-product-component/GeologicUnitOccurrenceInterpretation.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeologicUnitOccurrenceInterpretation:1.0.0](work-product-component/GeologicUnitOccurrenceInterpretation.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GeologicUnitOccurrenceInterpretation:1.0.0](work-product-component/GeologicUnitOccurrenceInterpretation.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--GeologicUnitOccurrenceInterpretation:1.0.0](work-product-component/GeologicUnitOccurrenceInterpretation.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeologicUnitOccurrenceInterpretation:1.0.0](work-product-component/GeologicUnitOccurrenceInterpretation.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeologicUnitOccurrenceInterpretation:1.0.0](work-product-component/GeologicUnitOccurrenceInterpretation.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GeologicUnitOccurrenceInterpretation:1.0.0](work-product-component/GeologicUnitOccurrenceInterpretation.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeologicUnitOccurrenceInterpretation:1.1.0](work-product-component/GeologicUnitOccurrenceInterpretation.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeologicUnitOccurrenceInterpretation:1.1.0](work-product-component/GeologicUnitOccurrenceInterpretation.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GeologicUnitOccurrenceInterpretation:1.1.0](work-product-component/GeologicUnitOccurrenceInterpretation.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--GeologicUnitOccurrenceInterpretation:1.1.0](work-product-component/GeologicUnitOccurrenceInterpretation.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeologicUnitOccurrenceInterpretation:1.1.0](work-product-component/GeologicUnitOccurrenceInterpretation.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeologicUnitOccurrenceInterpretation:1.1.0](work-product-component/GeologicUnitOccurrenceInterpretation.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GeologicUnitOccurrenceInterpretation:1.1.0](work-product-component/GeologicUnitOccurrenceInterpretation.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GeologicUnitOccurrenceInterpretation:1.1.0](work-product-component/GeologicUnitOccurrenceInterpretation.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeologicUnitOccurrenceInterpretation:1.2.0](work-product-component/GeologicUnitOccurrenceInterpretation.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeologicUnitOccurrenceInterpretation:1.2.0](work-product-component/GeologicUnitOccurrenceInterpretation.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GeologicUnitOccurrenceInterpretation:1.2.0](work-product-component/GeologicUnitOccurrenceInterpretation.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeologicUnitOccurrenceInterpretation:1.2.0](work-product-component/GeologicUnitOccurrenceInterpretation.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeologicUnitOccurrenceInterpretation:1.2.0](work-product-component/GeologicUnitOccurrenceInterpretation.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeologicUnitOccurrenceInterpretation:1.2.0](work-product-component/GeologicUnitOccurrenceInterpretation.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GeologicUnitOccurrenceInterpretation:1.2.0](work-product-component/GeologicUnitOccurrenceInterpretation.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GeologicUnitOccurrenceInterpretation:1.2.0](work-product-component/GeologicUnitOccurrenceInterpretation.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeoReferencedImage:1.0.0](work-product-component/GeoReferencedImage.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeoReferencedImage:1.0.0](work-product-component/GeoReferencedImage.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GeoReferencedImage:1.0.0](work-product-component/GeoReferencedImage.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--GeoReferencedImage:1.0.0](work-product-component/GeoReferencedImage.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeoReferencedImage:1.0.0](work-product-component/GeoReferencedImage.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeoReferencedImage:1.0.0](work-product-component/GeoReferencedImage.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GeoReferencedImage:1.0.0](work-product-component/GeoReferencedImage.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeoReferencedImage:1.0.0](work-product-component/GeoReferencedImage.1.0.0.md)|data.EmbeddedBinGrid.ABCDBinGridLocalCoordinates[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--GeoReferencedImage:1.1.0](work-product-component/GeoReferencedImage.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeoReferencedImage:1.1.0](work-product-component/GeoReferencedImage.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GeoReferencedImage:1.1.0](work-product-component/GeoReferencedImage.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--GeoReferencedImage:1.1.0](work-product-component/GeoReferencedImage.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeoReferencedImage:1.1.0](work-product-component/GeoReferencedImage.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeoReferencedImage:1.1.0](work-product-component/GeoReferencedImage.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GeoReferencedImage:1.1.0](work-product-component/GeoReferencedImage.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeoReferencedImage:1.1.0](work-product-component/GeoReferencedImage.1.1.0.md)|data.EmbeddedBinGrid.ABCDBinGridLocalCoordinates[]|object (default)|Deprecated|
|&rarr; [osdu:wks:work-product-component--GeoReferencedImage:1.2.0](work-product-component/GeoReferencedImage.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeoReferencedImage:1.2.0](work-product-component/GeoReferencedImage.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GeoReferencedImage:1.2.0](work-product-component/GeoReferencedImage.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--GeoReferencedImage:1.2.0](work-product-component/GeoReferencedImage.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeoReferencedImage:1.2.0](work-product-component/GeoReferencedImage.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeoReferencedImage:1.2.0](work-product-component/GeoReferencedImage.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GeoReferencedImage:1.2.0](work-product-component/GeoReferencedImage.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GeoReferencedImage:1.2.0](work-product-component/GeoReferencedImage.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeoReferencedImage:1.2.0](work-product-component/GeoReferencedImage.1.2.0.md)|data.EmbeddedBinGrid.ABCDBinGridLocalCoordinates[]|object (default)|Deprecated|
|&rarr; [osdu:wks:work-product-component--GeoReferencedImage:1.3.0](work-product-component/GeoReferencedImage.1.3.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeoReferencedImage:1.3.0](work-product-component/GeoReferencedImage.1.3.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GeoReferencedImage:1.3.0](work-product-component/GeoReferencedImage.1.3.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeoReferencedImage:1.3.0](work-product-component/GeoReferencedImage.1.3.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeoReferencedImage:1.3.0](work-product-component/GeoReferencedImage.1.3.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeoReferencedImage:1.3.0](work-product-component/GeoReferencedImage.1.3.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GeoReferencedImage:1.3.0](work-product-component/GeoReferencedImage.1.3.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GeoReferencedImage:1.3.0](work-product-component/GeoReferencedImage.1.3.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GeoReferencedImage:1.3.0](work-product-component/GeoReferencedImage.1.3.0.md)|data.EmbeddedBinGrid.ABCDBinGridLocalCoordinates[]|object (default)|Deprecated|
|&rarr; [osdu:wks:work-product-component--GpGridRepresentation:1.0.0](work-product-component/GpGridRepresentation.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GpGridRepresentation:1.0.0](work-product-component/GpGridRepresentation.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GpGridRepresentation:1.0.0](work-product-component/GpGridRepresentation.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--GpGridRepresentation:1.0.0](work-product-component/GpGridRepresentation.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GpGridRepresentation:1.0.0](work-product-component/GpGridRepresentation.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GpGridRepresentation:1.0.0](work-product-component/GpGridRepresentation.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GpGridRepresentation:1.0.0](work-product-component/GpGridRepresentation.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GpGridRepresentation:1.0.0](work-product-component/GpGridRepresentation.1.0.0.md)|data.IndexableElementCount[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--GpGridRepresentation:1.0.0](work-product-component/GpGridRepresentation.1.0.0.md)|data.IjkGridPatches[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--GpGridRepresentation:1.0.0](work-product-component/GpGridRepresentation.1.0.0.md)|data.UnstructuredColumnLayerGridPatches[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--GpGridRepresentation:1.0.0](work-product-component/GpGridRepresentation.1.0.0.md)|data.UnstructuredGridPatches[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--GpGridRepresentation:1.1.0](work-product-component/GpGridRepresentation.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GpGridRepresentation:1.1.0](work-product-component/GpGridRepresentation.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GpGridRepresentation:1.1.0](work-product-component/GpGridRepresentation.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--GpGridRepresentation:1.1.0](work-product-component/GpGridRepresentation.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GpGridRepresentation:1.1.0](work-product-component/GpGridRepresentation.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GpGridRepresentation:1.1.0](work-product-component/GpGridRepresentation.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GpGridRepresentation:1.1.0](work-product-component/GpGridRepresentation.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GpGridRepresentation:1.1.0](work-product-component/GpGridRepresentation.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GpGridRepresentation:1.1.0](work-product-component/GpGridRepresentation.1.1.0.md)|data.IndexableElementCount[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--GpGridRepresentation:1.1.0](work-product-component/GpGridRepresentation.1.1.0.md)|data.IjkGridPatches[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--GpGridRepresentation:1.1.0](work-product-component/GpGridRepresentation.1.1.0.md)|data.UnstructuredColumnLayerGridPatches[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--GpGridRepresentation:1.1.0](work-product-component/GpGridRepresentation.1.1.0.md)|data.UnstructuredGridPatches[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--GpGridRepresentation:1.2.0](work-product-component/GpGridRepresentation.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GpGridRepresentation:1.2.0](work-product-component/GpGridRepresentation.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GpGridRepresentation:1.2.0](work-product-component/GpGridRepresentation.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GpGridRepresentation:1.2.0](work-product-component/GpGridRepresentation.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GpGridRepresentation:1.2.0](work-product-component/GpGridRepresentation.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GpGridRepresentation:1.2.0](work-product-component/GpGridRepresentation.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GpGridRepresentation:1.2.0](work-product-component/GpGridRepresentation.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GpGridRepresentation:1.2.0](work-product-component/GpGridRepresentation.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GpGridRepresentation:1.2.0](work-product-component/GpGridRepresentation.1.2.0.md)|data.IndexableElementCount[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--GpGridRepresentation:1.2.0](work-product-component/GpGridRepresentation.1.2.0.md)|data.IjkGridPatches[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--GpGridRepresentation:1.2.0](work-product-component/GpGridRepresentation.1.2.0.md)|data.UnstructuredColumnLayerGridPatches[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--GpGridRepresentation:1.2.0](work-product-component/GpGridRepresentation.1.2.0.md)|data.UnstructuredGridPatches[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--GridConnectionSetRepresentation:1.0.0](work-product-component/GridConnectionSetRepresentation.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GridConnectionSetRepresentation:1.0.0](work-product-component/GridConnectionSetRepresentation.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GridConnectionSetRepresentation:1.0.0](work-product-component/GridConnectionSetRepresentation.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--GridConnectionSetRepresentation:1.0.0](work-product-component/GridConnectionSetRepresentation.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GridConnectionSetRepresentation:1.0.0](work-product-component/GridConnectionSetRepresentation.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GridConnectionSetRepresentation:1.0.0](work-product-component/GridConnectionSetRepresentation.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GridConnectionSetRepresentation:1.0.0](work-product-component/GridConnectionSetRepresentation.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GridConnectionSetRepresentation:1.0.0](work-product-component/GridConnectionSetRepresentation.1.0.0.md)|data.IndexableElementCount[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--GridConnectionSetRepresentation:1.1.0](work-product-component/GridConnectionSetRepresentation.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GridConnectionSetRepresentation:1.1.0](work-product-component/GridConnectionSetRepresentation.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GridConnectionSetRepresentation:1.1.0](work-product-component/GridConnectionSetRepresentation.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--GridConnectionSetRepresentation:1.1.0](work-product-component/GridConnectionSetRepresentation.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GridConnectionSetRepresentation:1.1.0](work-product-component/GridConnectionSetRepresentation.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GridConnectionSetRepresentation:1.1.0](work-product-component/GridConnectionSetRepresentation.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GridConnectionSetRepresentation:1.1.0](work-product-component/GridConnectionSetRepresentation.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GridConnectionSetRepresentation:1.1.0](work-product-component/GridConnectionSetRepresentation.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GridConnectionSetRepresentation:1.1.0](work-product-component/GridConnectionSetRepresentation.1.1.0.md)|data.IndexableElementCount[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--GridConnectionSetRepresentation:1.2.0](work-product-component/GridConnectionSetRepresentation.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GridConnectionSetRepresentation:1.2.0](work-product-component/GridConnectionSetRepresentation.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GridConnectionSetRepresentation:1.2.0](work-product-component/GridConnectionSetRepresentation.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GridConnectionSetRepresentation:1.2.0](work-product-component/GridConnectionSetRepresentation.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GridConnectionSetRepresentation:1.2.0](work-product-component/GridConnectionSetRepresentation.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GridConnectionSetRepresentation:1.2.0](work-product-component/GridConnectionSetRepresentation.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GridConnectionSetRepresentation:1.2.0](work-product-component/GridConnectionSetRepresentation.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--GridConnectionSetRepresentation:1.2.0](work-product-component/GridConnectionSetRepresentation.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--GridConnectionSetRepresentation:1.2.0](work-product-component/GridConnectionSetRepresentation.1.2.0.md)|data.IndexableElementCount[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--HorizonInterpretation:1.0.0](work-product-component/HorizonInterpretation.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--HorizonInterpretation:1.0.0](work-product-component/HorizonInterpretation.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--HorizonInterpretation:1.0.0](work-product-component/HorizonInterpretation.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--HorizonInterpretation:1.0.0](work-product-component/HorizonInterpretation.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--HorizonInterpretation:1.0.0](work-product-component/HorizonInterpretation.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--HorizonInterpretation:1.0.0](work-product-component/HorizonInterpretation.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--HorizonInterpretation:1.0.0](work-product-component/HorizonInterpretation.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--HorizonInterpretation:1.1.0](work-product-component/HorizonInterpretation.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--HorizonInterpretation:1.1.0](work-product-component/HorizonInterpretation.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--HorizonInterpretation:1.1.0](work-product-component/HorizonInterpretation.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--HorizonInterpretation:1.1.0](work-product-component/HorizonInterpretation.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--HorizonInterpretation:1.1.0](work-product-component/HorizonInterpretation.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--HorizonInterpretation:1.1.0](work-product-component/HorizonInterpretation.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--HorizonInterpretation:1.1.0](work-product-component/HorizonInterpretation.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--HorizonInterpretation:1.1.0](work-product-component/HorizonInterpretation.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--HorizonInterpretation:1.2.0](work-product-component/HorizonInterpretation.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--HorizonInterpretation:1.2.0](work-product-component/HorizonInterpretation.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--HorizonInterpretation:1.2.0](work-product-component/HorizonInterpretation.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--HorizonInterpretation:1.2.0](work-product-component/HorizonInterpretation.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--HorizonInterpretation:1.2.0](work-product-component/HorizonInterpretation.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--HorizonInterpretation:1.2.0](work-product-component/HorizonInterpretation.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--HorizonInterpretation:1.2.0](work-product-component/HorizonInterpretation.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--HorizonInterpretation:1.2.0](work-product-component/HorizonInterpretation.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--IjkGridNumericalAquiferRepresentation:1.0.0](work-product-component/IjkGridNumericalAquiferRepresentation.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--IjkGridNumericalAquiferRepresentation:1.0.0](work-product-component/IjkGridNumericalAquiferRepresentation.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--IjkGridNumericalAquiferRepresentation:1.0.0](work-product-component/IjkGridNumericalAquiferRepresentation.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--IjkGridNumericalAquiferRepresentation:1.0.0](work-product-component/IjkGridNumericalAquiferRepresentation.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--IjkGridNumericalAquiferRepresentation:1.0.0](work-product-component/IjkGridNumericalAquiferRepresentation.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--IjkGridNumericalAquiferRepresentation:1.0.0](work-product-component/IjkGridNumericalAquiferRepresentation.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--IjkGridNumericalAquiferRepresentation:1.0.0](work-product-component/IjkGridNumericalAquiferRepresentation.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--IjkGridNumericalAquiferRepresentation:1.0.0](work-product-component/IjkGridNumericalAquiferRepresentation.1.0.0.md)|data.IndexableElementCount[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--IjkGridNumericalAquiferRepresentation:1.0.0](work-product-component/IjkGridNumericalAquiferRepresentation.1.0.0.md)|data.SingleCellAquiferSet[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--IjkGridNumericalAquiferRepresentation:1.0.0](work-product-component/IjkGridNumericalAquiferRepresentation.1.0.0.md)|data.ConnectionSet[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--IjkGridNumericalAquiferRepresentation:1.1.0](work-product-component/IjkGridNumericalAquiferRepresentation.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--IjkGridNumericalAquiferRepresentation:1.1.0](work-product-component/IjkGridNumericalAquiferRepresentation.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--IjkGridNumericalAquiferRepresentation:1.1.0](work-product-component/IjkGridNumericalAquiferRepresentation.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--IjkGridNumericalAquiferRepresentation:1.1.0](work-product-component/IjkGridNumericalAquiferRepresentation.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--IjkGridNumericalAquiferRepresentation:1.1.0](work-product-component/IjkGridNumericalAquiferRepresentation.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--IjkGridNumericalAquiferRepresentation:1.1.0](work-product-component/IjkGridNumericalAquiferRepresentation.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--IjkGridNumericalAquiferRepresentation:1.1.0](work-product-component/IjkGridNumericalAquiferRepresentation.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--IjkGridNumericalAquiferRepresentation:1.1.0](work-product-component/IjkGridNumericalAquiferRepresentation.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--IjkGridNumericalAquiferRepresentation:1.1.0](work-product-component/IjkGridNumericalAquiferRepresentation.1.1.0.md)|data.IndexableElementCount[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--IjkGridNumericalAquiferRepresentation:1.1.0](work-product-component/IjkGridNumericalAquiferRepresentation.1.1.0.md)|data.SingleCellAquiferSet[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--IjkGridNumericalAquiferRepresentation:1.1.0](work-product-component/IjkGridNumericalAquiferRepresentation.1.1.0.md)|data.ConnectionSet[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--IjkGridNumericalAquiferRepresentation:1.2.0](work-product-component/IjkGridNumericalAquiferRepresentation.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--IjkGridNumericalAquiferRepresentation:1.2.0](work-product-component/IjkGridNumericalAquiferRepresentation.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--IjkGridNumericalAquiferRepresentation:1.2.0](work-product-component/IjkGridNumericalAquiferRepresentation.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--IjkGridNumericalAquiferRepresentation:1.2.0](work-product-component/IjkGridNumericalAquiferRepresentation.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--IjkGridNumericalAquiferRepresentation:1.2.0](work-product-component/IjkGridNumericalAquiferRepresentation.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--IjkGridNumericalAquiferRepresentation:1.2.0](work-product-component/IjkGridNumericalAquiferRepresentation.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--IjkGridNumericalAquiferRepresentation:1.2.0](work-product-component/IjkGridNumericalAquiferRepresentation.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--IjkGridNumericalAquiferRepresentation:1.2.0](work-product-component/IjkGridNumericalAquiferRepresentation.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--IjkGridNumericalAquiferRepresentation:1.2.0](work-product-component/IjkGridNumericalAquiferRepresentation.1.2.0.md)|data.IndexableElementCount[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--IjkGridNumericalAquiferRepresentation:1.2.0](work-product-component/IjkGridNumericalAquiferRepresentation.1.2.0.md)|data.SingleCellAquiferSet[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--IjkGridNumericalAquiferRepresentation:1.2.0](work-product-component/IjkGridNumericalAquiferRepresentation.1.2.0.md)|data.ConnectionSet[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--IjkGridRepresentation:1.0.0](work-product-component/IjkGridRepresentation.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--IjkGridRepresentation:1.0.0](work-product-component/IjkGridRepresentation.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--IjkGridRepresentation:1.0.0](work-product-component/IjkGridRepresentation.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--IjkGridRepresentation:1.0.0](work-product-component/IjkGridRepresentation.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--IjkGridRepresentation:1.0.0](work-product-component/IjkGridRepresentation.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--IjkGridRepresentation:1.0.0](work-product-component/IjkGridRepresentation.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--IjkGridRepresentation:1.0.0](work-product-component/IjkGridRepresentation.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--IjkGridRepresentation:1.0.0](work-product-component/IjkGridRepresentation.1.0.0.md)|data.IndexableElementCount[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--IjkGridRepresentation:1.1.0](work-product-component/IjkGridRepresentation.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--IjkGridRepresentation:1.1.0](work-product-component/IjkGridRepresentation.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--IjkGridRepresentation:1.1.0](work-product-component/IjkGridRepresentation.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--IjkGridRepresentation:1.1.0](work-product-component/IjkGridRepresentation.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--IjkGridRepresentation:1.1.0](work-product-component/IjkGridRepresentation.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--IjkGridRepresentation:1.1.0](work-product-component/IjkGridRepresentation.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--IjkGridRepresentation:1.1.0](work-product-component/IjkGridRepresentation.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--IjkGridRepresentation:1.1.0](work-product-component/IjkGridRepresentation.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--IjkGridRepresentation:1.1.0](work-product-component/IjkGridRepresentation.1.1.0.md)|data.IndexableElementCount[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--IjkGridRepresentation:1.2.0](work-product-component/IjkGridRepresentation.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--IjkGridRepresentation:1.2.0](work-product-component/IjkGridRepresentation.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--IjkGridRepresentation:1.2.0](work-product-component/IjkGridRepresentation.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--IjkGridRepresentation:1.2.0](work-product-component/IjkGridRepresentation.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--IjkGridRepresentation:1.2.0](work-product-component/IjkGridRepresentation.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--IjkGridRepresentation:1.2.0](work-product-component/IjkGridRepresentation.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--IjkGridRepresentation:1.2.0](work-product-component/IjkGridRepresentation.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--IjkGridRepresentation:1.2.0](work-product-component/IjkGridRepresentation.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--IjkGridRepresentation:1.2.0](work-product-component/IjkGridRepresentation.1.2.0.md)|data.IndexableElementCount[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--LocalBoundaryFeature:1.0.0](work-product-component/LocalBoundaryFeature.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--LocalBoundaryFeature:1.0.0](work-product-component/LocalBoundaryFeature.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--LocalBoundaryFeature:1.0.0](work-product-component/LocalBoundaryFeature.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--LocalBoundaryFeature:1.0.0](work-product-component/LocalBoundaryFeature.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--LocalBoundaryFeature:1.0.0](work-product-component/LocalBoundaryFeature.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--LocalBoundaryFeature:1.0.0](work-product-component/LocalBoundaryFeature.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--LocalBoundaryFeature:1.0.0](work-product-component/LocalBoundaryFeature.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--LocalBoundaryFeature:1.1.0](work-product-component/LocalBoundaryFeature.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--LocalBoundaryFeature:1.1.0](work-product-component/LocalBoundaryFeature.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--LocalBoundaryFeature:1.1.0](work-product-component/LocalBoundaryFeature.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--LocalBoundaryFeature:1.1.0](work-product-component/LocalBoundaryFeature.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--LocalBoundaryFeature:1.1.0](work-product-component/LocalBoundaryFeature.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--LocalBoundaryFeature:1.1.0](work-product-component/LocalBoundaryFeature.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--LocalBoundaryFeature:1.1.0](work-product-component/LocalBoundaryFeature.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--LocalBoundaryFeature:1.1.0](work-product-component/LocalBoundaryFeature.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--LocalBoundaryFeature:1.2.0](work-product-component/LocalBoundaryFeature.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--LocalBoundaryFeature:1.2.0](work-product-component/LocalBoundaryFeature.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--LocalBoundaryFeature:1.2.0](work-product-component/LocalBoundaryFeature.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--LocalBoundaryFeature:1.2.0](work-product-component/LocalBoundaryFeature.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--LocalBoundaryFeature:1.2.0](work-product-component/LocalBoundaryFeature.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--LocalBoundaryFeature:1.2.0](work-product-component/LocalBoundaryFeature.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--LocalBoundaryFeature:1.2.0](work-product-component/LocalBoundaryFeature.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--LocalBoundaryFeature:1.2.0](work-product-component/LocalBoundaryFeature.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--LocalModelCompoundCrs:1.0.0](work-product-component/LocalModelCompoundCrs.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--LocalModelCompoundCrs:1.0.0](work-product-component/LocalModelCompoundCrs.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--LocalModelCompoundCrs:1.0.0](work-product-component/LocalModelCompoundCrs.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--LocalModelCompoundCrs:1.0.0](work-product-component/LocalModelCompoundCrs.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--LocalModelCompoundCrs:1.0.0](work-product-component/LocalModelCompoundCrs.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--LocalModelCompoundCrs:1.0.0](work-product-component/LocalModelCompoundCrs.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--LocalModelCompoundCrs:1.0.0](work-product-component/LocalModelCompoundCrs.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--LocalModelCompoundCrs:1.1.0](work-product-component/LocalModelCompoundCrs.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--LocalModelCompoundCrs:1.1.0](work-product-component/LocalModelCompoundCrs.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--LocalModelCompoundCrs:1.1.0](work-product-component/LocalModelCompoundCrs.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--LocalModelCompoundCrs:1.1.0](work-product-component/LocalModelCompoundCrs.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--LocalModelCompoundCrs:1.1.0](work-product-component/LocalModelCompoundCrs.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--LocalModelCompoundCrs:1.1.0](work-product-component/LocalModelCompoundCrs.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--LocalModelCompoundCrs:1.1.0](work-product-component/LocalModelCompoundCrs.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--LocalModelCompoundCrs:1.1.0](work-product-component/LocalModelCompoundCrs.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--LocalModelCompoundCrs:1.2.0](work-product-component/LocalModelCompoundCrs.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--LocalModelCompoundCrs:1.2.0](work-product-component/LocalModelCompoundCrs.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--LocalModelCompoundCrs:1.2.0](work-product-component/LocalModelCompoundCrs.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--LocalModelCompoundCrs:1.2.0](work-product-component/LocalModelCompoundCrs.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--LocalModelCompoundCrs:1.2.0](work-product-component/LocalModelCompoundCrs.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--LocalModelCompoundCrs:1.2.0](work-product-component/LocalModelCompoundCrs.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--LocalModelCompoundCrs:1.2.0](work-product-component/LocalModelCompoundCrs.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--LocalModelCompoundCrs:1.2.0](work-product-component/LocalModelCompoundCrs.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--LocalModelFeature:1.0.0](work-product-component/LocalModelFeature.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--LocalModelFeature:1.0.0](work-product-component/LocalModelFeature.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--LocalModelFeature:1.0.0](work-product-component/LocalModelFeature.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--LocalModelFeature:1.0.0](work-product-component/LocalModelFeature.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--LocalModelFeature:1.0.0](work-product-component/LocalModelFeature.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--LocalModelFeature:1.0.0](work-product-component/LocalModelFeature.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--LocalModelFeature:1.0.0](work-product-component/LocalModelFeature.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--LocalModelFeature:1.1.0](work-product-component/LocalModelFeature.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--LocalModelFeature:1.1.0](work-product-component/LocalModelFeature.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--LocalModelFeature:1.1.0](work-product-component/LocalModelFeature.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--LocalModelFeature:1.1.0](work-product-component/LocalModelFeature.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--LocalModelFeature:1.1.0](work-product-component/LocalModelFeature.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--LocalModelFeature:1.1.0](work-product-component/LocalModelFeature.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--LocalModelFeature:1.1.0](work-product-component/LocalModelFeature.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--LocalModelFeature:1.1.0](work-product-component/LocalModelFeature.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--LocalModelFeature:1.2.0](work-product-component/LocalModelFeature.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--LocalModelFeature:1.2.0](work-product-component/LocalModelFeature.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--LocalModelFeature:1.2.0](work-product-component/LocalModelFeature.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--LocalModelFeature:1.2.0](work-product-component/LocalModelFeature.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--LocalModelFeature:1.2.0](work-product-component/LocalModelFeature.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--LocalModelFeature:1.2.0](work-product-component/LocalModelFeature.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--LocalModelFeature:1.2.0](work-product-component/LocalModelFeature.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--LocalModelFeature:1.2.0](work-product-component/LocalModelFeature.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--LocalRockVolumeFeature:1.0.0](work-product-component/LocalRockVolumeFeature.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--LocalRockVolumeFeature:1.0.0](work-product-component/LocalRockVolumeFeature.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--LocalRockVolumeFeature:1.0.0](work-product-component/LocalRockVolumeFeature.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--LocalRockVolumeFeature:1.0.0](work-product-component/LocalRockVolumeFeature.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--LocalRockVolumeFeature:1.0.0](work-product-component/LocalRockVolumeFeature.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--LocalRockVolumeFeature:1.0.0](work-product-component/LocalRockVolumeFeature.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--LocalRockVolumeFeature:1.0.0](work-product-component/LocalRockVolumeFeature.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--LocalRockVolumeFeature:1.1.0](work-product-component/LocalRockVolumeFeature.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--LocalRockVolumeFeature:1.1.0](work-product-component/LocalRockVolumeFeature.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--LocalRockVolumeFeature:1.1.0](work-product-component/LocalRockVolumeFeature.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--LocalRockVolumeFeature:1.1.0](work-product-component/LocalRockVolumeFeature.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--LocalRockVolumeFeature:1.1.0](work-product-component/LocalRockVolumeFeature.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--LocalRockVolumeFeature:1.1.0](work-product-component/LocalRockVolumeFeature.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--LocalRockVolumeFeature:1.1.0](work-product-component/LocalRockVolumeFeature.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--LocalRockVolumeFeature:1.1.0](work-product-component/LocalRockVolumeFeature.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--LocalRockVolumeFeature:1.2.0](work-product-component/LocalRockVolumeFeature.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--LocalRockVolumeFeature:1.2.0](work-product-component/LocalRockVolumeFeature.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--LocalRockVolumeFeature:1.2.0](work-product-component/LocalRockVolumeFeature.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--LocalRockVolumeFeature:1.2.0](work-product-component/LocalRockVolumeFeature.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--LocalRockVolumeFeature:1.2.0](work-product-component/LocalRockVolumeFeature.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--LocalRockVolumeFeature:1.2.0](work-product-component/LocalRockVolumeFeature.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--LocalRockVolumeFeature:1.2.0](work-product-component/LocalRockVolumeFeature.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--LocalRockVolumeFeature:1.2.0](work-product-component/LocalRockVolumeFeature.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--NotionalSeismicLine:1.0.0](work-product-component/NotionalSeismicLine.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--NotionalSeismicLine:1.0.0](work-product-component/NotionalSeismicLine.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--NotionalSeismicLine:1.0.0](work-product-component/NotionalSeismicLine.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--NotionalSeismicLine:1.0.0](work-product-component/NotionalSeismicLine.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--NotionalSeismicLine:1.0.0](work-product-component/NotionalSeismicLine.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--NotionalSeismicLine:1.0.0](work-product-component/NotionalSeismicLine.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--NotionalSeismicLine:1.0.0](work-product-component/NotionalSeismicLine.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--NotionalSeismicLine:1.1.0](work-product-component/NotionalSeismicLine.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--NotionalSeismicLine:1.1.0](work-product-component/NotionalSeismicLine.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--NotionalSeismicLine:1.1.0](work-product-component/NotionalSeismicLine.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--NotionalSeismicLine:1.1.0](work-product-component/NotionalSeismicLine.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--NotionalSeismicLine:1.1.0](work-product-component/NotionalSeismicLine.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--NotionalSeismicLine:1.1.0](work-product-component/NotionalSeismicLine.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--NotionalSeismicLine:1.1.0](work-product-component/NotionalSeismicLine.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--NotionalSeismicLine:1.1.0](work-product-component/NotionalSeismicLine.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--NotionalSeismicLine:1.2.0](work-product-component/NotionalSeismicLine.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--NotionalSeismicLine:1.2.0](work-product-component/NotionalSeismicLine.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--NotionalSeismicLine:1.2.0](work-product-component/NotionalSeismicLine.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--NotionalSeismicLine:1.2.0](work-product-component/NotionalSeismicLine.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--NotionalSeismicLine:1.2.0](work-product-component/NotionalSeismicLine.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--NotionalSeismicLine:1.2.0](work-product-component/NotionalSeismicLine.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--NotionalSeismicLine:1.2.0](work-product-component/NotionalSeismicLine.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--NotionalSeismicLine:1.2.0](work-product-component/NotionalSeismicLine.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--NotionalSeismicProcessingProduct:1.0.0](work-product-component/NotionalSeismicProcessingProduct.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--NotionalSeismicProcessingProduct:1.0.0](work-product-component/NotionalSeismicProcessingProduct.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--NotionalSeismicProcessingProduct:1.0.0](work-product-component/NotionalSeismicProcessingProduct.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--NotionalSeismicProcessingProduct:1.0.0](work-product-component/NotionalSeismicProcessingProduct.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--NotionalSeismicProcessingProduct:1.0.0](work-product-component/NotionalSeismicProcessingProduct.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--NotionalSeismicProcessingProduct:1.0.0](work-product-component/NotionalSeismicProcessingProduct.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--NotionalSeismicProcessingProduct:1.0.0](work-product-component/NotionalSeismicProcessingProduct.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--NotionalSeismicProcessingProduct:1.0.0](work-product-component/NotionalSeismicProcessingProduct.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--PersistedCollection:1.0.0](work-product-component/PersistedCollection.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--PersistedCollection:1.0.0](work-product-component/PersistedCollection.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--PersistedCollection:1.0.0](work-product-component/PersistedCollection.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--PersistedCollection:1.0.0](work-product-component/PersistedCollection.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--PersistedCollection:1.0.0](work-product-component/PersistedCollection.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--PersistedCollection:1.0.0](work-product-component/PersistedCollection.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--PersistedCollection:1.0.0](work-product-component/PersistedCollection.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--PersistedCollection:1.1.0](work-product-component/PersistedCollection.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--PersistedCollection:1.1.0](work-product-component/PersistedCollection.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--PersistedCollection:1.1.0](work-product-component/PersistedCollection.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--PersistedCollection:1.1.0](work-product-component/PersistedCollection.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--PersistedCollection:1.1.0](work-product-component/PersistedCollection.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--PersistedCollection:1.1.0](work-product-component/PersistedCollection.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--PersistedCollection:1.1.0](work-product-component/PersistedCollection.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--PersistedCollection:1.1.0](work-product-component/PersistedCollection.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--PersistedCollection:1.2.0](work-product-component/PersistedCollection.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--PersistedCollection:1.2.0](work-product-component/PersistedCollection.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--PersistedCollection:1.2.0](work-product-component/PersistedCollection.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--PersistedCollection:1.2.0](work-product-component/PersistedCollection.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--PersistedCollection:1.2.0](work-product-component/PersistedCollection.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--PersistedCollection:1.2.0](work-product-component/PersistedCollection.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--PersistedCollection:1.2.0](work-product-component/PersistedCollection.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--PersistedCollection:1.2.0](work-product-component/PersistedCollection.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--PlannedLithology:1.0.0](work-product-component/PlannedLithology.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--PlannedLithology:1.0.0](work-product-component/PlannedLithology.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--PlannedLithology:1.0.0](work-product-component/PlannedLithology.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--PlannedLithology:1.0.0](work-product-component/PlannedLithology.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--PlannedLithology:1.0.0](work-product-component/PlannedLithology.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--PlannedLithology:1.0.0](work-product-component/PlannedLithology.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--PlannedLithology:1.0.0](work-product-component/PlannedLithology.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--PlannedLithology:1.0.0](work-product-component/PlannedLithology.1.0.0.md)|data.GeologyIntervals[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--PlannedLithology:1.1.0](work-product-component/PlannedLithology.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--PlannedLithology:1.1.0](work-product-component/PlannedLithology.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--PlannedLithology:1.1.0](work-product-component/PlannedLithology.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--PlannedLithology:1.1.0](work-product-component/PlannedLithology.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--PlannedLithology:1.1.0](work-product-component/PlannedLithology.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--PlannedLithology:1.1.0](work-product-component/PlannedLithology.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--PlannedLithology:1.1.0](work-product-component/PlannedLithology.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--PlannedLithology:1.1.0](work-product-component/PlannedLithology.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--PlannedLithology:1.1.0](work-product-component/PlannedLithology.1.1.0.md)|data.GeologyIntervals[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--PlannedLithology:1.2.0](work-product-component/PlannedLithology.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--PlannedLithology:1.2.0](work-product-component/PlannedLithology.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--PlannedLithology:1.2.0](work-product-component/PlannedLithology.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--PlannedLithology:1.2.0](work-product-component/PlannedLithology.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--PlannedLithology:1.2.0](work-product-component/PlannedLithology.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--PlannedLithology:1.2.0](work-product-component/PlannedLithology.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--PlannedLithology:1.2.0](work-product-component/PlannedLithology.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--PlannedLithology:1.2.0](work-product-component/PlannedLithology.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--PlannedLithology:1.2.0](work-product-component/PlannedLithology.1.2.0.md)|data.GeologyIntervals[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--PPFGDataset:1.0.0](work-product-component/PPFGDataset.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--PPFGDataset:1.0.0](work-product-component/PPFGDataset.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--PPFGDataset:1.0.0](work-product-component/PPFGDataset.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--PPFGDataset:1.0.0](work-product-component/PPFGDataset.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--PPFGDataset:1.0.0](work-product-component/PPFGDataset.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--PPFGDataset:1.0.0](work-product-component/PPFGDataset.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--PPFGDataset:1.0.0](work-product-component/PPFGDataset.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--PPFGDataset:1.0.0](work-product-component/PPFGDataset.1.0.0.md)|data.Curves[]|nested|-|
|&rarr; [osdu:wks:work-product-component--PPFGDataset:1.1.0](work-product-component/PPFGDataset.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--PPFGDataset:1.1.0](work-product-component/PPFGDataset.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--PPFGDataset:1.1.0](work-product-component/PPFGDataset.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--PPFGDataset:1.1.0](work-product-component/PPFGDataset.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--PPFGDataset:1.1.0](work-product-component/PPFGDataset.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--PPFGDataset:1.1.0](work-product-component/PPFGDataset.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--PPFGDataset:1.1.0](work-product-component/PPFGDataset.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--PPFGDataset:1.1.0](work-product-component/PPFGDataset.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--PPFGDataset:1.1.0](work-product-component/PPFGDataset.1.1.0.md)|data.Curves[]|nested|-|
|&rarr; [osdu:wks:work-product-component--PPFGDataset:1.2.0](work-product-component/PPFGDataset.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--PPFGDataset:1.2.0](work-product-component/PPFGDataset.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--PPFGDataset:1.2.0](work-product-component/PPFGDataset.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--PPFGDataset:1.2.0](work-product-component/PPFGDataset.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--PPFGDataset:1.2.0](work-product-component/PPFGDataset.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--PPFGDataset:1.2.0](work-product-component/PPFGDataset.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--PPFGDataset:1.2.0](work-product-component/PPFGDataset.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--PPFGDataset:1.2.0](work-product-component/PPFGDataset.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--PPFGDataset:1.2.0](work-product-component/PPFGDataset.1.2.0.md)|data.Curves[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ProcessedInSAR:1.0.0](work-product-component/ProcessedInSAR.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ProcessedInSAR:1.0.0](work-product-component/ProcessedInSAR.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ProcessedInSAR:1.0.0](work-product-component/ProcessedInSAR.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--ProcessedInSAR:1.0.0](work-product-component/ProcessedInSAR.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ProcessedInSAR:1.0.0](work-product-component/ProcessedInSAR.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ProcessedInSAR:1.0.0](work-product-component/ProcessedInSAR.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ProcessedInSAR:1.0.0](work-product-component/ProcessedInSAR.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ProcessedInSAR:1.0.0](work-product-component/ProcessedInSAR.1.0.0.md)|data.AcquisitionDateRanges[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ProcessedInSAR:1.1.0](work-product-component/ProcessedInSAR.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ProcessedInSAR:1.1.0](work-product-component/ProcessedInSAR.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ProcessedInSAR:1.1.0](work-product-component/ProcessedInSAR.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--ProcessedInSAR:1.1.0](work-product-component/ProcessedInSAR.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ProcessedInSAR:1.1.0](work-product-component/ProcessedInSAR.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ProcessedInSAR:1.1.0](work-product-component/ProcessedInSAR.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ProcessedInSAR:1.1.0](work-product-component/ProcessedInSAR.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ProcessedInSAR:1.1.0](work-product-component/ProcessedInSAR.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ProcessedInSAR:1.1.0](work-product-component/ProcessedInSAR.1.1.0.md)|data.AcquisitionDateRanges[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ProcessedInSAR:1.2.0](work-product-component/ProcessedInSAR.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ProcessedInSAR:1.2.0](work-product-component/ProcessedInSAR.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ProcessedInSAR:1.2.0](work-product-component/ProcessedInSAR.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ProcessedInSAR:1.2.0](work-product-component/ProcessedInSAR.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ProcessedInSAR:1.2.0](work-product-component/ProcessedInSAR.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ProcessedInSAR:1.2.0](work-product-component/ProcessedInSAR.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ProcessedInSAR:1.2.0](work-product-component/ProcessedInSAR.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ProcessedInSAR:1.2.0](work-product-component/ProcessedInSAR.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ProcessedInSAR:1.2.0](work-product-component/ProcessedInSAR.1.2.0.md)|data.AcquisitionDateRanges[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ProductionValues:1.0.0](work-product-component/ProductionValues.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ProductionValues:1.0.0](work-product-component/ProductionValues.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ProductionValues:1.0.0](work-product-component/ProductionValues.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ProductionValues:1.0.0](work-product-component/ProductionValues.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ProductionValues:1.0.0](work-product-component/ProductionValues.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ProductionValues:1.0.0](work-product-component/ProductionValues.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ProductionValues:1.0.0](work-product-component/ProductionValues.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ProductionValues:1.0.0](work-product-component/ProductionValues.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ProductionValues:1.0.0](work-product-component/ProductionValues.1.0.0.md)|data.ValueContexts[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--ProductionValues:1.0.0](work-product-component/ProductionValues.1.0.0.md)|data.ProductionValuesObservationDescription.KeyColumns[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ProductionValues:1.0.0](work-product-component/ProductionValues.1.0.0.md)|data.ProductionValuesObservationDescription.KeyColumns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--ProductionValues:1.0.0](work-product-component/ProductionValues.1.0.0.md)|data.ProductionValuesObservationDescription.Columns[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ProductionValues:1.0.0](work-product-component/ProductionValues.1.0.0.md)|data.ProductionValuesObservationDescription.Columns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--ProductionValues:1.0.0](work-product-component/ProductionValues.1.0.0.md)|data.ProductionValuesObservationDescription.ColumnValues[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--ProductionValues:1.1.0](work-product-component/ProductionValues.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ProductionValues:1.1.0](work-product-component/ProductionValues.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ProductionValues:1.1.0](work-product-component/ProductionValues.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ProductionValues:1.1.0](work-product-component/ProductionValues.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ProductionValues:1.1.0](work-product-component/ProductionValues.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ProductionValues:1.1.0](work-product-component/ProductionValues.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ProductionValues:1.1.0](work-product-component/ProductionValues.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ProductionValues:1.1.0](work-product-component/ProductionValues.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ProductionValues:1.1.0](work-product-component/ProductionValues.1.1.0.md)|data.ValueContexts[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--ProductionValues:1.1.0](work-product-component/ProductionValues.1.1.0.md)|data.ProductionValuesObservationDescription.KeyColumns[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ProductionValues:1.1.0](work-product-component/ProductionValues.1.1.0.md)|data.ProductionValuesObservationDescription.KeyColumns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--ProductionValues:1.1.0](work-product-component/ProductionValues.1.1.0.md)|data.ProductionValuesObservationDescription.Columns[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ProductionValues:1.1.0](work-product-component/ProductionValues.1.1.0.md)|data.ProductionValuesObservationDescription.Columns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--ProductionValues:1.1.0](work-product-component/ProductionValues.1.1.0.md)|data.ProductionValuesObservationDescription.ColumnValues[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--ProductionValues:1.1.1](work-product-component/ProductionValues.1.1.1.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ProductionValues:1.1.1](work-product-component/ProductionValues.1.1.1.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ProductionValues:1.1.1](work-product-component/ProductionValues.1.1.1.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ProductionValues:1.1.1](work-product-component/ProductionValues.1.1.1.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ProductionValues:1.1.1](work-product-component/ProductionValues.1.1.1.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ProductionValues:1.1.1](work-product-component/ProductionValues.1.1.1.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ProductionValues:1.1.1](work-product-component/ProductionValues.1.1.1.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ProductionValues:1.1.1](work-product-component/ProductionValues.1.1.1.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ProductionValues:1.1.1](work-product-component/ProductionValues.1.1.1.md)|data.ValueContexts[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--ProductionValues:1.1.1](work-product-component/ProductionValues.1.1.1.md)|data.ProductionValuesObservationDescription.KeyColumns[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ProductionValues:1.1.1](work-product-component/ProductionValues.1.1.1.md)|data.ProductionValuesObservationDescription.KeyColumns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--ProductionValues:1.1.1](work-product-component/ProductionValues.1.1.1.md)|data.ProductionValuesObservationDescription.Columns[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ProductionValues:1.1.1](work-product-component/ProductionValues.1.1.1.md)|data.ProductionValuesObservationDescription.Columns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--ProductionValues:1.1.1](work-product-component/ProductionValues.1.1.1.md)|data.ProductionValuesObservationDescription.ColumnValues[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--ReservoirCompartmentInterpretation:1.0.0](work-product-component/ReservoirCompartmentInterpretation.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ReservoirCompartmentInterpretation:1.0.0](work-product-component/ReservoirCompartmentInterpretation.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ReservoirCompartmentInterpretation:1.0.0](work-product-component/ReservoirCompartmentInterpretation.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--ReservoirCompartmentInterpretation:1.0.0](work-product-component/ReservoirCompartmentInterpretation.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ReservoirCompartmentInterpretation:1.0.0](work-product-component/ReservoirCompartmentInterpretation.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ReservoirCompartmentInterpretation:1.0.0](work-product-component/ReservoirCompartmentInterpretation.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ReservoirCompartmentInterpretation:1.0.0](work-product-component/ReservoirCompartmentInterpretation.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ReservoirCompartmentInterpretation:1.0.0](work-product-component/ReservoirCompartmentInterpretation.1.0.0.md)|data.ReservoirCompartmentUnits[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ReservoirCompartmentInterpretation:1.1.0](work-product-component/ReservoirCompartmentInterpretation.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ReservoirCompartmentInterpretation:1.1.0](work-product-component/ReservoirCompartmentInterpretation.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ReservoirCompartmentInterpretation:1.1.0](work-product-component/ReservoirCompartmentInterpretation.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--ReservoirCompartmentInterpretation:1.1.0](work-product-component/ReservoirCompartmentInterpretation.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ReservoirCompartmentInterpretation:1.1.0](work-product-component/ReservoirCompartmentInterpretation.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ReservoirCompartmentInterpretation:1.1.0](work-product-component/ReservoirCompartmentInterpretation.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ReservoirCompartmentInterpretation:1.1.0](work-product-component/ReservoirCompartmentInterpretation.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ReservoirCompartmentInterpretation:1.1.0](work-product-component/ReservoirCompartmentInterpretation.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ReservoirCompartmentInterpretation:1.1.0](work-product-component/ReservoirCompartmentInterpretation.1.1.0.md)|data.ReservoirCompartmentUnits[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ReservoirCompartmentInterpretation:1.2.0](work-product-component/ReservoirCompartmentInterpretation.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ReservoirCompartmentInterpretation:1.2.0](work-product-component/ReservoirCompartmentInterpretation.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ReservoirCompartmentInterpretation:1.2.0](work-product-component/ReservoirCompartmentInterpretation.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ReservoirCompartmentInterpretation:1.2.0](work-product-component/ReservoirCompartmentInterpretation.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ReservoirCompartmentInterpretation:1.2.0](work-product-component/ReservoirCompartmentInterpretation.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ReservoirCompartmentInterpretation:1.2.0](work-product-component/ReservoirCompartmentInterpretation.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ReservoirCompartmentInterpretation:1.2.0](work-product-component/ReservoirCompartmentInterpretation.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ReservoirCompartmentInterpretation:1.2.0](work-product-component/ReservoirCompartmentInterpretation.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ReservoirCompartmentInterpretation:1.2.0](work-product-component/ReservoirCompartmentInterpretation.1.2.0.md)|data.ReservoirCompartmentUnits[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ReservoirEstimatedVolumes:1.0.0](work-product-component/ReservoirEstimatedVolumes.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ReservoirEstimatedVolumes:1.0.0](work-product-component/ReservoirEstimatedVolumes.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ReservoirEstimatedVolumes:1.0.0](work-product-component/ReservoirEstimatedVolumes.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ReservoirEstimatedVolumes:1.0.0](work-product-component/ReservoirEstimatedVolumes.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ReservoirEstimatedVolumes:1.0.0](work-product-component/ReservoirEstimatedVolumes.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ReservoirEstimatedVolumes:1.0.0](work-product-component/ReservoirEstimatedVolumes.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ReservoirEstimatedVolumes:1.0.0](work-product-component/ReservoirEstimatedVolumes.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ReservoirEstimatedVolumes:1.0.0](work-product-component/ReservoirEstimatedVolumes.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ReservoirEstimatedVolumes:1.0.0](work-product-component/ReservoirEstimatedVolumes.1.0.0.md)|data.Volumes.KeyColumns[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ReservoirEstimatedVolumes:1.0.0](work-product-component/ReservoirEstimatedVolumes.1.0.0.md)|data.Volumes.KeyColumns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--ReservoirEstimatedVolumes:1.0.0](work-product-component/ReservoirEstimatedVolumes.1.0.0.md)|data.Volumes.Columns[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ReservoirEstimatedVolumes:1.0.0](work-product-component/ReservoirEstimatedVolumes.1.0.0.md)|data.Volumes.Columns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--ReservoirEstimatedVolumes:1.0.0](work-product-component/ReservoirEstimatedVolumes.1.0.0.md)|data.Volumes.ColumnValues[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--ReservoirEstimatedVolumes:1.1.0](work-product-component/ReservoirEstimatedVolumes.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ReservoirEstimatedVolumes:1.1.0](work-product-component/ReservoirEstimatedVolumes.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ReservoirEstimatedVolumes:1.1.0](work-product-component/ReservoirEstimatedVolumes.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ReservoirEstimatedVolumes:1.1.0](work-product-component/ReservoirEstimatedVolumes.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ReservoirEstimatedVolumes:1.1.0](work-product-component/ReservoirEstimatedVolumes.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ReservoirEstimatedVolumes:1.1.0](work-product-component/ReservoirEstimatedVolumes.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ReservoirEstimatedVolumes:1.1.0](work-product-component/ReservoirEstimatedVolumes.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ReservoirEstimatedVolumes:1.1.0](work-product-component/ReservoirEstimatedVolumes.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ReservoirEstimatedVolumes:1.1.0](work-product-component/ReservoirEstimatedVolumes.1.1.0.md)|data.Volumes.KeyColumns[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ReservoirEstimatedVolumes:1.1.0](work-product-component/ReservoirEstimatedVolumes.1.1.0.md)|data.Volumes.KeyColumns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--ReservoirEstimatedVolumes:1.1.0](work-product-component/ReservoirEstimatedVolumes.1.1.0.md)|data.Volumes.Columns[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ReservoirEstimatedVolumes:1.1.0](work-product-component/ReservoirEstimatedVolumes.1.1.0.md)|data.Volumes.Columns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--ReservoirEstimatedVolumes:1.1.0](work-product-component/ReservoirEstimatedVolumes.1.1.0.md)|data.Volumes.ColumnValues[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--ReservoirEstimatedVolumes:1.1.1](work-product-component/ReservoirEstimatedVolumes.1.1.1.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ReservoirEstimatedVolumes:1.1.1](work-product-component/ReservoirEstimatedVolumes.1.1.1.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ReservoirEstimatedVolumes:1.1.1](work-product-component/ReservoirEstimatedVolumes.1.1.1.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ReservoirEstimatedVolumes:1.1.1](work-product-component/ReservoirEstimatedVolumes.1.1.1.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ReservoirEstimatedVolumes:1.1.1](work-product-component/ReservoirEstimatedVolumes.1.1.1.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ReservoirEstimatedVolumes:1.1.1](work-product-component/ReservoirEstimatedVolumes.1.1.1.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ReservoirEstimatedVolumes:1.1.1](work-product-component/ReservoirEstimatedVolumes.1.1.1.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ReservoirEstimatedVolumes:1.1.1](work-product-component/ReservoirEstimatedVolumes.1.1.1.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ReservoirEstimatedVolumes:1.1.1](work-product-component/ReservoirEstimatedVolumes.1.1.1.md)|data.Volumes.KeyColumns[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ReservoirEstimatedVolumes:1.1.1](work-product-component/ReservoirEstimatedVolumes.1.1.1.md)|data.Volumes.KeyColumns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--ReservoirEstimatedVolumes:1.1.1](work-product-component/ReservoirEstimatedVolumes.1.1.1.md)|data.Volumes.Columns[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ReservoirEstimatedVolumes:1.1.1](work-product-component/ReservoirEstimatedVolumes.1.1.1.md)|data.Volumes.Columns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--ReservoirEstimatedVolumes:1.1.1](work-product-component/ReservoirEstimatedVolumes.1.1.1.md)|data.Volumes.ColumnValues[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--ReservoirModelScenario:1.0.0](work-product-component/ReservoirModelScenario.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ReservoirModelScenario:1.0.0](work-product-component/ReservoirModelScenario.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ReservoirModelScenario:1.0.0](work-product-component/ReservoirModelScenario.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ReservoirModelScenario:1.0.0](work-product-component/ReservoirModelScenario.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ReservoirModelScenario:1.0.0](work-product-component/ReservoirModelScenario.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ReservoirModelScenario:1.0.0](work-product-component/ReservoirModelScenario.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ReservoirModelScenario:1.0.0](work-product-component/ReservoirModelScenario.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ReservoirModelScenario:1.0.0](work-product-component/ReservoirModelScenario.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ReservoirSimulationEquilibriumModel:1.0.0](work-product-component/ReservoirSimulationEquilibriumModel.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ReservoirSimulationEquilibriumModel:1.0.0](work-product-component/ReservoirSimulationEquilibriumModel.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ReservoirSimulationEquilibriumModel:1.0.0](work-product-component/ReservoirSimulationEquilibriumModel.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ReservoirSimulationEquilibriumModel:1.0.0](work-product-component/ReservoirSimulationEquilibriumModel.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ReservoirSimulationEquilibriumModel:1.0.0](work-product-component/ReservoirSimulationEquilibriumModel.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ReservoirSimulationEquilibriumModel:1.0.0](work-product-component/ReservoirSimulationEquilibriumModel.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ReservoirSimulationEquilibriumModel:1.0.0](work-product-component/ReservoirSimulationEquilibriumModel.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ReservoirSimulationEquilibriumModel:1.0.0](work-product-component/ReservoirSimulationEquilibriumModel.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ReservoirSimulationEquilibriumModel:1.0.0](work-product-component/ReservoirSimulationEquilibriumModel.1.0.0.md)|data.FluidContacts[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--ReservoirSimulationEquilibriumModel:1.0.0](work-product-component/ReservoirSimulationEquilibriumModel.1.0.0.md)|data.CompositionsAtDepth[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--ReservoirSimulationModel:1.0.0](work-product-component/ReservoirSimulationModel.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ReservoirSimulationModel:1.0.0](work-product-component/ReservoirSimulationModel.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ReservoirSimulationModel:1.0.0](work-product-component/ReservoirSimulationModel.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ReservoirSimulationModel:1.0.0](work-product-component/ReservoirSimulationModel.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ReservoirSimulationModel:1.0.0](work-product-component/ReservoirSimulationModel.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ReservoirSimulationModel:1.0.0](work-product-component/ReservoirSimulationModel.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ReservoirSimulationModel:1.0.0](work-product-component/ReservoirSimulationModel.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ReservoirSimulationModel:1.0.0](work-product-component/ReservoirSimulationModel.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ReservoirSimulationModel:1.0.0](work-product-component/ReservoirSimulationModel.1.0.0.md)|data.ReservoirSimulationPropertySets[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--ReservoirSimulationModel:1.0.0](work-product-component/ReservoirSimulationModel.1.0.0.md)|data.RockModelAssignments[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--ReservoirSimulationModel:1.0.0](work-product-component/ReservoirSimulationModel.1.0.0.md)|data.FluidModelAssignments[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--ReservoirSimulationModel:1.0.0](work-product-component/ReservoirSimulationModel.1.0.0.md)|data.EquilibriumModelAssignments[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--ReservoirSimulationRockPhysicsModel:1.0.0](work-product-component/ReservoirSimulationRockPhysicsModel.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ReservoirSimulationRockPhysicsModel:1.0.0](work-product-component/ReservoirSimulationRockPhysicsModel.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ReservoirSimulationRockPhysicsModel:1.0.0](work-product-component/ReservoirSimulationRockPhysicsModel.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ReservoirSimulationRockPhysicsModel:1.0.0](work-product-component/ReservoirSimulationRockPhysicsModel.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ReservoirSimulationRockPhysicsModel:1.0.0](work-product-component/ReservoirSimulationRockPhysicsModel.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ReservoirSimulationRockPhysicsModel:1.0.0](work-product-component/ReservoirSimulationRockPhysicsModel.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ReservoirSimulationRockPhysicsModel:1.0.0](work-product-component/ReservoirSimulationRockPhysicsModel.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ReservoirSimulationRockPhysicsModel:1.0.0](work-product-component/ReservoirSimulationRockPhysicsModel.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ReservoirSimulationRockPhysicsModel:1.0.0](work-product-component/ReservoirSimulationRockPhysicsModel.1.0.0.md)|data.Remarks[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ReservoirSimulationRunConfiguration:1.0.0](work-product-component/ReservoirSimulationRunConfiguration.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ReservoirSimulationRunConfiguration:1.0.0](work-product-component/ReservoirSimulationRunConfiguration.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ReservoirSimulationRunConfiguration:1.0.0](work-product-component/ReservoirSimulationRunConfiguration.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ReservoirSimulationRunConfiguration:1.0.0](work-product-component/ReservoirSimulationRunConfiguration.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ReservoirSimulationRunConfiguration:1.0.0](work-product-component/ReservoirSimulationRunConfiguration.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--ReservoirSimulationRunConfiguration:1.0.0](work-product-component/ReservoirSimulationRunConfiguration.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ReservoirSimulationRunConfiguration:1.0.0](work-product-component/ReservoirSimulationRunConfiguration.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--ReservoirSimulationRunConfiguration:1.0.0](work-product-component/ReservoirSimulationRunConfiguration.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockFluidOrganizationInterpretation:1.0.0](work-product-component/RockFluidOrganizationInterpretation.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockFluidOrganizationInterpretation:1.0.0](work-product-component/RockFluidOrganizationInterpretation.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--RockFluidOrganizationInterpretation:1.0.0](work-product-component/RockFluidOrganizationInterpretation.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--RockFluidOrganizationInterpretation:1.0.0](work-product-component/RockFluidOrganizationInterpretation.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockFluidOrganizationInterpretation:1.0.0](work-product-component/RockFluidOrganizationInterpretation.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockFluidOrganizationInterpretation:1.0.0](work-product-component/RockFluidOrganizationInterpretation.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--RockFluidOrganizationInterpretation:1.0.0](work-product-component/RockFluidOrganizationInterpretation.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockFluidOrganizationInterpretation:1.1.0](work-product-component/RockFluidOrganizationInterpretation.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockFluidOrganizationInterpretation:1.1.0](work-product-component/RockFluidOrganizationInterpretation.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--RockFluidOrganizationInterpretation:1.1.0](work-product-component/RockFluidOrganizationInterpretation.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--RockFluidOrganizationInterpretation:1.1.0](work-product-component/RockFluidOrganizationInterpretation.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockFluidOrganizationInterpretation:1.1.0](work-product-component/RockFluidOrganizationInterpretation.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockFluidOrganizationInterpretation:1.1.0](work-product-component/RockFluidOrganizationInterpretation.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--RockFluidOrganizationInterpretation:1.1.0](work-product-component/RockFluidOrganizationInterpretation.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--RockFluidOrganizationInterpretation:1.1.0](work-product-component/RockFluidOrganizationInterpretation.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockFluidOrganizationInterpretation:1.2.0](work-product-component/RockFluidOrganizationInterpretation.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockFluidOrganizationInterpretation:1.2.0](work-product-component/RockFluidOrganizationInterpretation.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--RockFluidOrganizationInterpretation:1.2.0](work-product-component/RockFluidOrganizationInterpretation.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockFluidOrganizationInterpretation:1.2.0](work-product-component/RockFluidOrganizationInterpretation.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockFluidOrganizationInterpretation:1.2.0](work-product-component/RockFluidOrganizationInterpretation.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockFluidOrganizationInterpretation:1.2.0](work-product-component/RockFluidOrganizationInterpretation.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--RockFluidOrganizationInterpretation:1.2.0](work-product-component/RockFluidOrganizationInterpretation.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--RockFluidOrganizationInterpretation:1.2.0](work-product-component/RockFluidOrganizationInterpretation.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockFluidUnitInterpretation:1.0.0](work-product-component/RockFluidUnitInterpretation.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockFluidUnitInterpretation:1.0.0](work-product-component/RockFluidUnitInterpretation.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--RockFluidUnitInterpretation:1.0.0](work-product-component/RockFluidUnitInterpretation.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--RockFluidUnitInterpretation:1.0.0](work-product-component/RockFluidUnitInterpretation.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockFluidUnitInterpretation:1.0.0](work-product-component/RockFluidUnitInterpretation.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockFluidUnitInterpretation:1.0.0](work-product-component/RockFluidUnitInterpretation.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--RockFluidUnitInterpretation:1.0.0](work-product-component/RockFluidUnitInterpretation.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockFluidUnitInterpretation:1.1.0](work-product-component/RockFluidUnitInterpretation.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockFluidUnitInterpretation:1.1.0](work-product-component/RockFluidUnitInterpretation.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--RockFluidUnitInterpretation:1.1.0](work-product-component/RockFluidUnitInterpretation.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--RockFluidUnitInterpretation:1.1.0](work-product-component/RockFluidUnitInterpretation.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockFluidUnitInterpretation:1.1.0](work-product-component/RockFluidUnitInterpretation.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockFluidUnitInterpretation:1.1.0](work-product-component/RockFluidUnitInterpretation.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--RockFluidUnitInterpretation:1.1.0](work-product-component/RockFluidUnitInterpretation.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--RockFluidUnitInterpretation:1.1.0](work-product-component/RockFluidUnitInterpretation.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockFluidUnitInterpretation:1.2.0](work-product-component/RockFluidUnitInterpretation.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockFluidUnitInterpretation:1.2.0](work-product-component/RockFluidUnitInterpretation.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--RockFluidUnitInterpretation:1.2.0](work-product-component/RockFluidUnitInterpretation.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockFluidUnitInterpretation:1.2.0](work-product-component/RockFluidUnitInterpretation.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockFluidUnitInterpretation:1.2.0](work-product-component/RockFluidUnitInterpretation.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockFluidUnitInterpretation:1.2.0](work-product-component/RockFluidUnitInterpretation.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--RockFluidUnitInterpretation:1.2.0](work-product-component/RockFluidUnitInterpretation.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--RockFluidUnitInterpretation:1.2.0](work-product-component/RockFluidUnitInterpretation.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockFluidUnitInterpretation:1.3.0](work-product-component/RockFluidUnitInterpretation.1.3.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockFluidUnitInterpretation:1.3.0](work-product-component/RockFluidUnitInterpretation.1.3.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--RockFluidUnitInterpretation:1.3.0](work-product-component/RockFluidUnitInterpretation.1.3.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockFluidUnitInterpretation:1.3.0](work-product-component/RockFluidUnitInterpretation.1.3.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockFluidUnitInterpretation:1.3.0](work-product-component/RockFluidUnitInterpretation.1.3.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockFluidUnitInterpretation:1.3.0](work-product-component/RockFluidUnitInterpretation.1.3.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--RockFluidUnitInterpretation:1.3.0](work-product-component/RockFluidUnitInterpretation.1.3.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--RockFluidUnitInterpretation:1.3.0](work-product-component/RockFluidUnitInterpretation.1.3.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockImage:1.0.0](work-product-component/RockImage.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockImage:1.0.0](work-product-component/RockImage.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--RockImage:1.0.0](work-product-component/RockImage.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--RockImage:1.0.0](work-product-component/RockImage.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockImage:1.0.0](work-product-component/RockImage.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockImage:1.0.0](work-product-component/RockImage.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--RockImage:1.0.0](work-product-component/RockImage.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockImage:1.1.0](work-product-component/RockImage.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockImage:1.1.0](work-product-component/RockImage.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--RockImage:1.1.0](work-product-component/RockImage.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--RockImage:1.1.0](work-product-component/RockImage.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockImage:1.1.0](work-product-component/RockImage.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockImage:1.1.0](work-product-component/RockImage.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--RockImage:1.1.0](work-product-component/RockImage.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--RockImage:1.1.0](work-product-component/RockImage.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockImage:1.2.0](work-product-component/RockImage.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockImage:1.2.0](work-product-component/RockImage.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--RockImage:1.2.0](work-product-component/RockImage.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockImage:1.2.0](work-product-component/RockImage.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockImage:1.2.0](work-product-component/RockImage.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockImage:1.2.0](work-product-component/RockImage.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--RockImage:1.2.0](work-product-component/RockImage.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--RockImage:1.2.0](work-product-component/RockImage.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockImage:1.3.0](work-product-component/RockImage.1.3.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockImage:1.3.0](work-product-component/RockImage.1.3.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--RockImage:1.3.0](work-product-component/RockImage.1.3.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockImage:1.3.0](work-product-component/RockImage.1.3.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockImage:1.3.0](work-product-component/RockImage.1.3.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockImage:1.3.0](work-product-component/RockImage.1.3.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--RockImage:1.3.0](work-product-component/RockImage.1.3.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--RockImage:1.3.0](work-product-component/RockImage.1.3.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockImage:1.3.1](work-product-component/RockImage.1.3.1.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockImage:1.3.1](work-product-component/RockImage.1.3.1.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--RockImage:1.3.1](work-product-component/RockImage.1.3.1.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockImage:1.3.1](work-product-component/RockImage.1.3.1.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockImage:1.3.1](work-product-component/RockImage.1.3.1.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockImage:1.3.1](work-product-component/RockImage.1.3.1.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--RockImage:1.3.1](work-product-component/RockImage.1.3.1.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--RockImage:1.3.1](work-product-component/RockImage.1.3.1.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.0.0](work-product-component/RockSampleAnalysis.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.0.0](work-product-component/RockSampleAnalysis.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.0.0](work-product-component/RockSampleAnalysis.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.0.0](work-product-component/RockSampleAnalysis.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.0.0](work-product-component/RockSampleAnalysis.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.0.0](work-product-component/RockSampleAnalysis.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.0.0](work-product-component/RockSampleAnalysis.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.0.0](work-product-component/RockSampleAnalysis.1.0.0.md)|data.Parameters[]|nested|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.0.0](work-product-component/RockSampleAnalysis.1.0.0.md)|data.Parameters[].Keys[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.0.0](work-product-component/RockSampleAnalysis.1.0.0.md)|data.SoftwareSpecifications[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.0.0](work-product-component/RockSampleAnalysis.1.0.0.md)|data.RoutineCoreAnalysis.RCAMeasurements[]|nested|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.0.0](work-product-component/RockSampleAnalysis.1.0.0.md)|data.RoutineCoreAnalysis.RCAMeasurements[].OtherMeasurements[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.0.0](work-product-component/RockSampleAnalysis.1.0.0.md)|data.RoutineCoreAnalysis.RCAMeasurements[].Remarks[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.0.0](work-product-component/RockSampleAnalysis.1.0.0.md)|data.Remarks[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.1.0](work-product-component/RockSampleAnalysis.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.1.0](work-product-component/RockSampleAnalysis.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.1.0](work-product-component/RockSampleAnalysis.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.1.0](work-product-component/RockSampleAnalysis.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.1.0](work-product-component/RockSampleAnalysis.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.1.0](work-product-component/RockSampleAnalysis.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.1.0](work-product-component/RockSampleAnalysis.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.1.0](work-product-component/RockSampleAnalysis.1.1.0.md)|data.Parameters[]|nested|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.1.0](work-product-component/RockSampleAnalysis.1.1.0.md)|data.Parameters[].Keys[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.1.0](work-product-component/RockSampleAnalysis.1.1.0.md)|data.SoftwareSpecifications[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.1.0](work-product-component/RockSampleAnalysis.1.1.0.md)|data.RoutineCoreAnalysis.RCAMeasurements[]|nested|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.1.0](work-product-component/RockSampleAnalysis.1.1.0.md)|data.RoutineCoreAnalysis.RCAMeasurements[].OtherMeasurements[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.1.0](work-product-component/RockSampleAnalysis.1.1.0.md)|data.RoutineCoreAnalysis.RCAMeasurements[].Remarks[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.1.0](work-product-component/RockSampleAnalysis.1.1.0.md)|data.Remarks[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.2.0](work-product-component/RockSampleAnalysis.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.2.0](work-product-component/RockSampleAnalysis.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.2.0](work-product-component/RockSampleAnalysis.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.2.0](work-product-component/RockSampleAnalysis.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.2.0](work-product-component/RockSampleAnalysis.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.2.0](work-product-component/RockSampleAnalysis.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.2.0](work-product-component/RockSampleAnalysis.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.2.0](work-product-component/RockSampleAnalysis.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.2.0](work-product-component/RockSampleAnalysis.1.2.0.md)|data.Parameters[]|nested|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.2.0](work-product-component/RockSampleAnalysis.1.2.0.md)|data.Parameters[].Keys[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.2.0](work-product-component/RockSampleAnalysis.1.2.0.md)|data.SoftwareSpecifications[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.2.0](work-product-component/RockSampleAnalysis.1.2.0.md)|data.ActivityStates[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.2.0](work-product-component/RockSampleAnalysis.1.2.0.md)|data.RoutineCoreAnalysis.RCAMeasurements[]|nested|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.2.0](work-product-component/RockSampleAnalysis.1.2.0.md)|data.RoutineCoreAnalysis.RCAMeasurements[].OtherMeasurements[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.2.0](work-product-component/RockSampleAnalysis.1.2.0.md)|data.RoutineCoreAnalysis.RCAMeasurements[].Remarks[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.2.0](work-product-component/RockSampleAnalysis.1.2.0.md)|data.Remarks[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.3.0](work-product-component/RockSampleAnalysis.1.3.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.3.0](work-product-component/RockSampleAnalysis.1.3.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.3.0](work-product-component/RockSampleAnalysis.1.3.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.3.0](work-product-component/RockSampleAnalysis.1.3.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.3.0](work-product-component/RockSampleAnalysis.1.3.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.3.0](work-product-component/RockSampleAnalysis.1.3.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.3.0](work-product-component/RockSampleAnalysis.1.3.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.3.0](work-product-component/RockSampleAnalysis.1.3.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.3.0](work-product-component/RockSampleAnalysis.1.3.0.md)|data.Parameters[]|nested|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.3.0](work-product-component/RockSampleAnalysis.1.3.0.md)|data.Parameters[].Keys[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.3.0](work-product-component/RockSampleAnalysis.1.3.0.md)|data.SoftwareSpecifications[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.3.0](work-product-component/RockSampleAnalysis.1.3.0.md)|data.ActivityStates[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.3.0](work-product-component/RockSampleAnalysis.1.3.0.md)|data.RoutineCoreAnalysis.RCAMeasurements[]|nested|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.3.0](work-product-component/RockSampleAnalysis.1.3.0.md)|data.RoutineCoreAnalysis.RCAMeasurements[].OtherMeasurements[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.3.0](work-product-component/RockSampleAnalysis.1.3.0.md)|data.RoutineCoreAnalysis.RCAMeasurements[].Remarks[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.3.0](work-product-component/RockSampleAnalysis.1.3.0.md)|data.Remarks[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.3.1](work-product-component/RockSampleAnalysis.1.3.1.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.3.1](work-product-component/RockSampleAnalysis.1.3.1.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.3.1](work-product-component/RockSampleAnalysis.1.3.1.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.3.1](work-product-component/RockSampleAnalysis.1.3.1.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.3.1](work-product-component/RockSampleAnalysis.1.3.1.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.3.1](work-product-component/RockSampleAnalysis.1.3.1.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.3.1](work-product-component/RockSampleAnalysis.1.3.1.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.3.1](work-product-component/RockSampleAnalysis.1.3.1.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.3.1](work-product-component/RockSampleAnalysis.1.3.1.md)|data.Parameters[]|nested|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.3.1](work-product-component/RockSampleAnalysis.1.3.1.md)|data.Parameters[].Keys[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.3.1](work-product-component/RockSampleAnalysis.1.3.1.md)|data.SoftwareSpecifications[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.3.1](work-product-component/RockSampleAnalysis.1.3.1.md)|data.ActivityStates[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.3.1](work-product-component/RockSampleAnalysis.1.3.1.md)|data.RoutineCoreAnalysis.RCAMeasurements[]|nested|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.3.1](work-product-component/RockSampleAnalysis.1.3.1.md)|data.RoutineCoreAnalysis.RCAMeasurements[].OtherMeasurements[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.3.1](work-product-component/RockSampleAnalysis.1.3.1.md)|data.RoutineCoreAnalysis.RCAMeasurements[].Remarks[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--RockSampleAnalysis:1.3.1](work-product-component/RockSampleAnalysis.1.3.1.md)|data.Remarks[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SampleImage:1.0.0](work-product-component/SampleImage.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SampleImage:1.0.0](work-product-component/SampleImage.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SampleImage:1.0.0](work-product-component/SampleImage.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SampleImage:1.0.0](work-product-component/SampleImage.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SampleImage:1.0.0](work-product-component/SampleImage.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SampleImage:1.0.0](work-product-component/SampleImage.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SampleImage:1.0.0](work-product-component/SampleImage.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SampleImage:1.0.0](work-product-component/SampleImage.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SampleImage:1.1.0](work-product-component/SampleImage.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SampleImage:1.1.0](work-product-component/SampleImage.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SampleImage:1.1.0](work-product-component/SampleImage.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SampleImage:1.1.0](work-product-component/SampleImage.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SampleImage:1.1.0](work-product-component/SampleImage.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SampleImage:1.1.0](work-product-component/SampleImage.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SampleImage:1.1.0](work-product-component/SampleImage.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SampleImage:1.1.0](work-product-component/SampleImage.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SampleImage:1.1.0](work-product-component/SampleImage.1.1.0.md)|data.ImageParameters[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SampleImage:1.1.0](work-product-component/SampleImage.1.1.0.md)|data.Remarks[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SamplesAnalysesReport:1.0.0](work-product-component/SamplesAnalysesReport.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SamplesAnalysesReport:1.0.0](work-product-component/SamplesAnalysesReport.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SamplesAnalysesReport:1.0.0](work-product-component/SamplesAnalysesReport.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SamplesAnalysesReport:1.0.0](work-product-component/SamplesAnalysesReport.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SamplesAnalysesReport:1.0.0](work-product-component/SamplesAnalysesReport.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SamplesAnalysesReport:1.0.0](work-product-component/SamplesAnalysesReport.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SamplesAnalysesReport:1.0.0](work-product-component/SamplesAnalysesReport.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SamplesAnalysesReport:1.0.0](work-product-component/SamplesAnalysesReport.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SamplesAnalysesReport:1.0.0](work-product-component/SamplesAnalysesReport.1.0.0.md)|data.Remarks[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SamplesAnalysis:1.0.0](work-product-component/SamplesAnalysis.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SamplesAnalysis:1.0.0](work-product-component/SamplesAnalysis.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SamplesAnalysis:1.0.0](work-product-component/SamplesAnalysis.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SamplesAnalysis:1.0.0](work-product-component/SamplesAnalysis.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SamplesAnalysis:1.0.0](work-product-component/SamplesAnalysis.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SamplesAnalysis:1.0.0](work-product-component/SamplesAnalysis.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SamplesAnalysis:1.0.0](work-product-component/SamplesAnalysis.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SamplesAnalysis:1.0.0](work-product-component/SamplesAnalysis.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SamplesAnalysis:1.0.0](work-product-component/SamplesAnalysis.1.0.0.md)|data.Parameters[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SamplesAnalysis:1.0.0](work-product-component/SamplesAnalysis.1.0.0.md)|data.Parameters[].Keys[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SamplesAnalysis:1.0.0](work-product-component/SamplesAnalysis.1.0.0.md)|data.SoftwareSpecifications[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SamplesAnalysis:1.0.0](work-product-component/SamplesAnalysis.1.0.0.md)|data.ActivityStates[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SamplesAnalysis:1.0.0](work-product-component/SamplesAnalysis.1.0.0.md)|data.Remarks[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SamplesAnalysis:1.0.0](work-product-component/SamplesAnalysis.1.0.0.md)|data.ParentSamplesAnalysesReports[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SamplesAnalysis:2.0.0](work-product-component/SamplesAnalysis.2.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SamplesAnalysis:2.0.0](work-product-component/SamplesAnalysis.2.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SamplesAnalysis:2.0.0](work-product-component/SamplesAnalysis.2.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SamplesAnalysis:2.0.0](work-product-component/SamplesAnalysis.2.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SamplesAnalysis:2.0.0](work-product-component/SamplesAnalysis.2.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SamplesAnalysis:2.0.0](work-product-component/SamplesAnalysis.2.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SamplesAnalysis:2.0.0](work-product-component/SamplesAnalysis.2.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SamplesAnalysis:2.0.0](work-product-component/SamplesAnalysis.2.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SamplesAnalysis:2.0.0](work-product-component/SamplesAnalysis.2.0.0.md)|data.Parameters[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SamplesAnalysis:2.0.0](work-product-component/SamplesAnalysis.2.0.0.md)|data.Parameters[].Keys[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SamplesAnalysis:2.0.0](work-product-component/SamplesAnalysis.2.0.0.md)|data.SoftwareSpecifications[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SamplesAnalysis:2.0.0](work-product-component/SamplesAnalysis.2.0.0.md)|data.ActivityStates[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SamplesAnalysis:2.0.0](work-product-component/SamplesAnalysis.2.0.0.md)|data.Remarks[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SamplesAnalysis:2.0.0](work-product-component/SamplesAnalysis.2.0.0.md)|data.ParentSamplesAnalysesReports[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SaturationFunctionSet:1.0.0](work-product-component/SaturationFunctionSet.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SaturationFunctionSet:1.0.0](work-product-component/SaturationFunctionSet.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SaturationFunctionSet:1.0.0](work-product-component/SaturationFunctionSet.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SaturationFunctionSet:1.0.0](work-product-component/SaturationFunctionSet.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SaturationFunctionSet:1.0.0](work-product-component/SaturationFunctionSet.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SaturationFunctionSet:1.0.0](work-product-component/SaturationFunctionSet.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SaturationFunctionSet:1.0.0](work-product-component/SaturationFunctionSet.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SaturationFunctionSet:1.0.0](work-product-component/SaturationFunctionSet.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SaturationFunctionSet:1.0.0](work-product-component/SaturationFunctionSet.1.0.0.md)|data.SaturationFunctions[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SaturationFunctionSet:1.0.0](work-product-component/SaturationFunctionSet.1.0.0.md)|data.SaturationFunctions[].ModellingContacts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SaturationFunctionSet:1.0.0](work-product-component/SaturationFunctionSet.1.0.0.md)|data.Remarks[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SealedSurfaceFramework:1.0.0](work-product-component/SealedSurfaceFramework.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SealedSurfaceFramework:1.0.0](work-product-component/SealedSurfaceFramework.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SealedSurfaceFramework:1.0.0](work-product-component/SealedSurfaceFramework.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SealedSurfaceFramework:1.0.0](work-product-component/SealedSurfaceFramework.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SealedSurfaceFramework:1.0.0](work-product-component/SealedSurfaceFramework.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SealedSurfaceFramework:1.0.0](work-product-component/SealedSurfaceFramework.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SealedSurfaceFramework:1.0.0](work-product-component/SealedSurfaceFramework.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SealedSurfaceFramework:1.0.0](work-product-component/SealedSurfaceFramework.1.0.0.md)|data.IndexableElementCount[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SealedSurfaceFramework:1.1.0](work-product-component/SealedSurfaceFramework.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SealedSurfaceFramework:1.1.0](work-product-component/SealedSurfaceFramework.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SealedSurfaceFramework:1.1.0](work-product-component/SealedSurfaceFramework.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SealedSurfaceFramework:1.1.0](work-product-component/SealedSurfaceFramework.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SealedSurfaceFramework:1.1.0](work-product-component/SealedSurfaceFramework.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SealedSurfaceFramework:1.1.0](work-product-component/SealedSurfaceFramework.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SealedSurfaceFramework:1.1.0](work-product-component/SealedSurfaceFramework.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SealedSurfaceFramework:1.1.0](work-product-component/SealedSurfaceFramework.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SealedSurfaceFramework:1.1.0](work-product-component/SealedSurfaceFramework.1.1.0.md)|data.IndexableElementCount[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SealedSurfaceFramework:1.2.0](work-product-component/SealedSurfaceFramework.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SealedSurfaceFramework:1.2.0](work-product-component/SealedSurfaceFramework.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SealedSurfaceFramework:1.2.0](work-product-component/SealedSurfaceFramework.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SealedSurfaceFramework:1.2.0](work-product-component/SealedSurfaceFramework.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SealedSurfaceFramework:1.2.0](work-product-component/SealedSurfaceFramework.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SealedSurfaceFramework:1.2.0](work-product-component/SealedSurfaceFramework.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SealedSurfaceFramework:1.2.0](work-product-component/SealedSurfaceFramework.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SealedSurfaceFramework:1.2.0](work-product-component/SealedSurfaceFramework.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SealedSurfaceFramework:1.2.0](work-product-component/SealedSurfaceFramework.1.2.0.md)|data.IndexableElementCount[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SealedVolumeFramework:1.0.0](work-product-component/SealedVolumeFramework.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SealedVolumeFramework:1.0.0](work-product-component/SealedVolumeFramework.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SealedVolumeFramework:1.0.0](work-product-component/SealedVolumeFramework.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SealedVolumeFramework:1.0.0](work-product-component/SealedVolumeFramework.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SealedVolumeFramework:1.0.0](work-product-component/SealedVolumeFramework.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SealedVolumeFramework:1.0.0](work-product-component/SealedVolumeFramework.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SealedVolumeFramework:1.0.0](work-product-component/SealedVolumeFramework.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SealedVolumeFramework:1.0.0](work-product-component/SealedVolumeFramework.1.0.0.md)|data.IndexableElementCount[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SealedVolumeFramework:1.1.0](work-product-component/SealedVolumeFramework.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SealedVolumeFramework:1.1.0](work-product-component/SealedVolumeFramework.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SealedVolumeFramework:1.1.0](work-product-component/SealedVolumeFramework.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SealedVolumeFramework:1.1.0](work-product-component/SealedVolumeFramework.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SealedVolumeFramework:1.1.0](work-product-component/SealedVolumeFramework.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SealedVolumeFramework:1.1.0](work-product-component/SealedVolumeFramework.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SealedVolumeFramework:1.1.0](work-product-component/SealedVolumeFramework.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SealedVolumeFramework:1.1.0](work-product-component/SealedVolumeFramework.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SealedVolumeFramework:1.1.0](work-product-component/SealedVolumeFramework.1.1.0.md)|data.IndexableElementCount[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SealedVolumeFramework:1.2.0](work-product-component/SealedVolumeFramework.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SealedVolumeFramework:1.2.0](work-product-component/SealedVolumeFramework.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SealedVolumeFramework:1.2.0](work-product-component/SealedVolumeFramework.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SealedVolumeFramework:1.2.0](work-product-component/SealedVolumeFramework.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SealedVolumeFramework:1.2.0](work-product-component/SealedVolumeFramework.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SealedVolumeFramework:1.2.0](work-product-component/SealedVolumeFramework.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SealedVolumeFramework:1.2.0](work-product-component/SealedVolumeFramework.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SealedVolumeFramework:1.2.0](work-product-component/SealedVolumeFramework.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SealedVolumeFramework:1.2.0](work-product-component/SealedVolumeFramework.1.2.0.md)|data.IndexableElementCount[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicAcquisitionDocuments:1.0.0](work-product-component/SeismicAcquisitionDocuments.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicAcquisitionDocuments:1.0.0](work-product-component/SeismicAcquisitionDocuments.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicAcquisitionDocuments:1.0.0](work-product-component/SeismicAcquisitionDocuments.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicAcquisitionDocuments:1.0.0](work-product-component/SeismicAcquisitionDocuments.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicAcquisitionDocuments:1.0.0](work-product-component/SeismicAcquisitionDocuments.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicAcquisitionDocuments:1.0.0](work-product-component/SeismicAcquisitionDocuments.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicAcquisitionDocuments:1.0.0](work-product-component/SeismicAcquisitionDocuments.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicAcquisitionDocuments:1.0.0](work-product-component/SeismicAcquisitionDocuments.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicAcquisitionDocuments:1.1.0](work-product-component/SeismicAcquisitionDocuments.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicAcquisitionDocuments:1.1.0](work-product-component/SeismicAcquisitionDocuments.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicAcquisitionDocuments:1.1.0](work-product-component/SeismicAcquisitionDocuments.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicAcquisitionDocuments:1.1.0](work-product-component/SeismicAcquisitionDocuments.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicAcquisitionDocuments:1.1.0](work-product-component/SeismicAcquisitionDocuments.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicAcquisitionDocuments:1.1.0](work-product-component/SeismicAcquisitionDocuments.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicAcquisitionDocuments:1.1.0](work-product-component/SeismicAcquisitionDocuments.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicAcquisitionDocuments:1.1.0](work-product-component/SeismicAcquisitionDocuments.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicAcquisitionDocuments:2.0.0](work-product-component/SeismicAcquisitionDocuments.2.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicAcquisitionDocuments:2.0.0](work-product-component/SeismicAcquisitionDocuments.2.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicAcquisitionDocuments:2.0.0](work-product-component/SeismicAcquisitionDocuments.2.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicAcquisitionDocuments:2.0.0](work-product-component/SeismicAcquisitionDocuments.2.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicAcquisitionDocuments:2.0.0](work-product-component/SeismicAcquisitionDocuments.2.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicAcquisitionDocuments:2.0.0](work-product-component/SeismicAcquisitionDocuments.2.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicAcquisitionDocuments:2.0.0](work-product-component/SeismicAcquisitionDocuments.2.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicAcquisitionDocuments:2.0.0](work-product-component/SeismicAcquisitionDocuments.2.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicBinGrid:1.0.0](work-product-component/SeismicBinGrid.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicBinGrid:1.0.0](work-product-component/SeismicBinGrid.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicBinGrid:1.0.0](work-product-component/SeismicBinGrid.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicBinGrid:1.0.0](work-product-component/SeismicBinGrid.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicBinGrid:1.0.0](work-product-component/SeismicBinGrid.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicBinGrid:1.0.0](work-product-component/SeismicBinGrid.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicBinGrid:1.0.0](work-product-component/SeismicBinGrid.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicBinGrid:1.0.0](work-product-component/SeismicBinGrid.1.0.0.md)|data.ABCDBinGridLocalCoordinates[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicBinGrid:1.1.0](work-product-component/SeismicBinGrid.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicBinGrid:1.1.0](work-product-component/SeismicBinGrid.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicBinGrid:1.1.0](work-product-component/SeismicBinGrid.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicBinGrid:1.1.0](work-product-component/SeismicBinGrid.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicBinGrid:1.1.0](work-product-component/SeismicBinGrid.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicBinGrid:1.1.0](work-product-component/SeismicBinGrid.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicBinGrid:1.1.0](work-product-component/SeismicBinGrid.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicBinGrid:1.1.0](work-product-component/SeismicBinGrid.1.1.0.md)|data.ABCDBinGridLocalCoordinates[]|object (default)|Deprecated|
|&rarr; [osdu:wks:work-product-component--SeismicBinGrid:1.2.0](work-product-component/SeismicBinGrid.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicBinGrid:1.2.0](work-product-component/SeismicBinGrid.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicBinGrid:1.2.0](work-product-component/SeismicBinGrid.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicBinGrid:1.2.0](work-product-component/SeismicBinGrid.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicBinGrid:1.2.0](work-product-component/SeismicBinGrid.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicBinGrid:1.2.0](work-product-component/SeismicBinGrid.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicBinGrid:1.2.0](work-product-component/SeismicBinGrid.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicBinGrid:1.2.0](work-product-component/SeismicBinGrid.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicBinGrid:1.2.0](work-product-component/SeismicBinGrid.1.2.0.md)|data.ABCDBinGridLocalCoordinates[]|object (default)|Deprecated|
|&rarr; [osdu:wks:work-product-component--SeismicBinGrid:1.3.0](work-product-component/SeismicBinGrid.1.3.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicBinGrid:1.3.0](work-product-component/SeismicBinGrid.1.3.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicBinGrid:1.3.0](work-product-component/SeismicBinGrid.1.3.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicBinGrid:1.3.0](work-product-component/SeismicBinGrid.1.3.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicBinGrid:1.3.0](work-product-component/SeismicBinGrid.1.3.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicBinGrid:1.3.0](work-product-component/SeismicBinGrid.1.3.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicBinGrid:1.3.0](work-product-component/SeismicBinGrid.1.3.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicBinGrid:1.3.0](work-product-component/SeismicBinGrid.1.3.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicBinGrid:1.3.0](work-product-component/SeismicBinGrid.1.3.0.md)|data.ABCDBinGridLocalCoordinates[]|object (default)|Deprecated|
|&rarr; [osdu:wks:work-product-component--SeismicFault:1.0.0](work-product-component/SeismicFault.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicFault:1.0.0](work-product-component/SeismicFault.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicFault:1.0.0](work-product-component/SeismicFault.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicFault:1.0.0](work-product-component/SeismicFault.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicFault:1.0.0](work-product-component/SeismicFault.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicFault:1.0.0](work-product-component/SeismicFault.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicFault:1.0.0](work-product-component/SeismicFault.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicFault:1.0.0](work-product-component/SeismicFault.1.0.0.md)|data.IndexableElementCount[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicFault:1.1.0](work-product-component/SeismicFault.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicFault:1.1.0](work-product-component/SeismicFault.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicFault:1.1.0](work-product-component/SeismicFault.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicFault:1.1.0](work-product-component/SeismicFault.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicFault:1.1.0](work-product-component/SeismicFault.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicFault:1.1.0](work-product-component/SeismicFault.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicFault:1.1.0](work-product-component/SeismicFault.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicFault:1.1.0](work-product-component/SeismicFault.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicFault:1.1.0](work-product-component/SeismicFault.1.1.0.md)|data.IndexableElementCount[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicFault:1.2.0](work-product-component/SeismicFault.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicFault:1.2.0](work-product-component/SeismicFault.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicFault:1.2.0](work-product-component/SeismicFault.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicFault:1.2.0](work-product-component/SeismicFault.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicFault:1.2.0](work-product-component/SeismicFault.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicFault:1.2.0](work-product-component/SeismicFault.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicFault:1.2.0](work-product-component/SeismicFault.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicFault:1.2.0](work-product-component/SeismicFault.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicFault:1.2.0](work-product-component/SeismicFault.1.2.0.md)|data.IndexableElementCount[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicFault:1.3.0](work-product-component/SeismicFault.1.3.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicFault:1.3.0](work-product-component/SeismicFault.1.3.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicFault:1.3.0](work-product-component/SeismicFault.1.3.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicFault:1.3.0](work-product-component/SeismicFault.1.3.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicFault:1.3.0](work-product-component/SeismicFault.1.3.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicFault:1.3.0](work-product-component/SeismicFault.1.3.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicFault:1.3.0](work-product-component/SeismicFault.1.3.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicFault:1.3.0](work-product-component/SeismicFault.1.3.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicFault:1.3.0](work-product-component/SeismicFault.1.3.0.md)|data.IndexableElementCount[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicFault:2.0.0](work-product-component/SeismicFault.2.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicFault:2.0.0](work-product-component/SeismicFault.2.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicFault:2.0.0](work-product-component/SeismicFault.2.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicFault:2.0.0](work-product-component/SeismicFault.2.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicFault:2.0.0](work-product-component/SeismicFault.2.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicFault:2.0.0](work-product-component/SeismicFault.2.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicFault:2.0.0](work-product-component/SeismicFault.2.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicFault:2.0.0](work-product-component/SeismicFault.2.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicFault:2.0.0](work-product-component/SeismicFault.2.0.0.md)|data.IndexableElementCount[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicFault:2.0.0](work-product-component/SeismicFault.2.0.0.md)|data.Remarks[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicFieldTraceData:1.0.0](work-product-component/SeismicFieldTraceData.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicFieldTraceData:1.0.0](work-product-component/SeismicFieldTraceData.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicFieldTraceData:1.0.0](work-product-component/SeismicFieldTraceData.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicFieldTraceData:1.0.0](work-product-component/SeismicFieldTraceData.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicFieldTraceData:1.0.0](work-product-component/SeismicFieldTraceData.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicFieldTraceData:1.0.0](work-product-component/SeismicFieldTraceData.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicFieldTraceData:1.0.0](work-product-component/SeismicFieldTraceData.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicFieldTraceData:1.0.0](work-product-component/SeismicFieldTraceData.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicFieldTraceData:1.0.0](work-product-component/SeismicFieldTraceData.1.0.0.md)|data.ProcessingParameters[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicFieldTraceData:1.1.0](work-product-component/SeismicFieldTraceData.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicFieldTraceData:1.1.0](work-product-component/SeismicFieldTraceData.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicFieldTraceData:1.1.0](work-product-component/SeismicFieldTraceData.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicFieldTraceData:1.1.0](work-product-component/SeismicFieldTraceData.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicFieldTraceData:1.1.0](work-product-component/SeismicFieldTraceData.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicFieldTraceData:1.1.0](work-product-component/SeismicFieldTraceData.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicFieldTraceData:1.1.0](work-product-component/SeismicFieldTraceData.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicFieldTraceData:1.1.0](work-product-component/SeismicFieldTraceData.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicFieldTraceData:1.1.0](work-product-component/SeismicFieldTraceData.1.1.0.md)|data.ProcessingParameters[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:1.0.0](work-product-component/SeismicHorizon.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:1.0.0](work-product-component/SeismicHorizon.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:1.0.0](work-product-component/SeismicHorizon.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:1.0.0](work-product-component/SeismicHorizon.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:1.0.0](work-product-component/SeismicHorizon.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:1.0.0](work-product-component/SeismicHorizon.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:1.0.0](work-product-component/SeismicHorizon.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:1.0.0](work-product-component/SeismicHorizon.1.0.0.md)|data.SeismicAttributes[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:1.1.0](work-product-component/SeismicHorizon.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:1.1.0](work-product-component/SeismicHorizon.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:1.1.0](work-product-component/SeismicHorizon.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:1.1.0](work-product-component/SeismicHorizon.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:1.1.0](work-product-component/SeismicHorizon.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:1.1.0](work-product-component/SeismicHorizon.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:1.1.0](work-product-component/SeismicHorizon.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:1.1.0](work-product-component/SeismicHorizon.1.1.0.md)|data.IndexableElementCount[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:1.1.0](work-product-component/SeismicHorizon.1.1.0.md)|data.SeismicAttributes[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:1.2.0](work-product-component/SeismicHorizon.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:1.2.0](work-product-component/SeismicHorizon.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:1.2.0](work-product-component/SeismicHorizon.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:1.2.0](work-product-component/SeismicHorizon.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:1.2.0](work-product-component/SeismicHorizon.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:1.2.0](work-product-component/SeismicHorizon.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:1.2.0](work-product-component/SeismicHorizon.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:1.2.0](work-product-component/SeismicHorizon.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:1.2.0](work-product-component/SeismicHorizon.1.2.0.md)|data.IndexableElementCount[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:1.2.0](work-product-component/SeismicHorizon.1.2.0.md)|data.SeismicAttributes[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:1.3.0](work-product-component/SeismicHorizon.1.3.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:1.3.0](work-product-component/SeismicHorizon.1.3.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:1.3.0](work-product-component/SeismicHorizon.1.3.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:1.3.0](work-product-component/SeismicHorizon.1.3.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:1.3.0](work-product-component/SeismicHorizon.1.3.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:1.3.0](work-product-component/SeismicHorizon.1.3.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:1.3.0](work-product-component/SeismicHorizon.1.3.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:1.3.0](work-product-component/SeismicHorizon.1.3.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:1.3.0](work-product-component/SeismicHorizon.1.3.0.md)|data.IndexableElementCount[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:1.3.0](work-product-component/SeismicHorizon.1.3.0.md)|data.SeismicAttributes[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:2.0.0](work-product-component/SeismicHorizon.2.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:2.0.0](work-product-component/SeismicHorizon.2.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:2.0.0](work-product-component/SeismicHorizon.2.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:2.0.0](work-product-component/SeismicHorizon.2.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:2.0.0](work-product-component/SeismicHorizon.2.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:2.0.0](work-product-component/SeismicHorizon.2.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:2.0.0](work-product-component/SeismicHorizon.2.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:2.0.0](work-product-component/SeismicHorizon.2.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:2.0.0](work-product-component/SeismicHorizon.2.0.0.md)|data.IndexableElementCount[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:2.0.0](work-product-component/SeismicHorizon.2.0.0.md)|data.Remark[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:2.1.0](work-product-component/SeismicHorizon.2.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:2.1.0](work-product-component/SeismicHorizon.2.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:2.1.0](work-product-component/SeismicHorizon.2.1.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:2.1.0](work-product-component/SeismicHorizon.2.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:2.1.0](work-product-component/SeismicHorizon.2.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:2.1.0](work-product-component/SeismicHorizon.2.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:2.1.0](work-product-component/SeismicHorizon.2.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:2.1.0](work-product-component/SeismicHorizon.2.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:2.1.0](work-product-component/SeismicHorizon.2.1.0.md)|data.IndexableElementCount[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:2.1.0](work-product-component/SeismicHorizon.2.1.0.md)|data.Remark[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizonControlPoints:1.0.0](work-product-component/SeismicHorizonControlPoints.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizonControlPoints:1.0.0](work-product-component/SeismicHorizonControlPoints.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizonControlPoints:1.0.0](work-product-component/SeismicHorizonControlPoints.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizonControlPoints:1.0.0](work-product-component/SeismicHorizonControlPoints.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizonControlPoints:1.0.0](work-product-component/SeismicHorizonControlPoints.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizonControlPoints:1.0.0](work-product-component/SeismicHorizonControlPoints.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizonControlPoints:1.0.0](work-product-component/SeismicHorizonControlPoints.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizonControlPoints:1.0.0](work-product-component/SeismicHorizonControlPoints.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizonControlPoints:1.0.0](work-product-component/SeismicHorizonControlPoints.1.0.0.md)|data.HorizonControlPoints.KeyColumns[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizonControlPoints:1.0.0](work-product-component/SeismicHorizonControlPoints.1.0.0.md)|data.HorizonControlPoints.KeyColumns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizonControlPoints:1.0.0](work-product-component/SeismicHorizonControlPoints.1.0.0.md)|data.HorizonControlPoints.Columns[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizonControlPoints:1.0.0](work-product-component/SeismicHorizonControlPoints.1.0.0.md)|data.HorizonControlPoints.Columns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicHorizonControlPoints:1.0.0](work-product-component/SeismicHorizonControlPoints.1.0.0.md)|data.HorizonControlPoints.ColumnValues[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicLineGeometry:1.0.0](work-product-component/SeismicLineGeometry.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicLineGeometry:1.0.0](work-product-component/SeismicLineGeometry.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicLineGeometry:1.0.0](work-product-component/SeismicLineGeometry.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicLineGeometry:1.0.0](work-product-component/SeismicLineGeometry.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicLineGeometry:1.0.0](work-product-component/SeismicLineGeometry.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicLineGeometry:1.0.0](work-product-component/SeismicLineGeometry.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicLineGeometry:1.0.0](work-product-component/SeismicLineGeometry.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicLineGeometry:1.1.0](work-product-component/SeismicLineGeometry.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicLineGeometry:1.1.0](work-product-component/SeismicLineGeometry.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicLineGeometry:1.1.0](work-product-component/SeismicLineGeometry.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicLineGeometry:1.1.0](work-product-component/SeismicLineGeometry.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicLineGeometry:1.1.0](work-product-component/SeismicLineGeometry.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicLineGeometry:1.1.0](work-product-component/SeismicLineGeometry.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicLineGeometry:1.1.0](work-product-component/SeismicLineGeometry.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicLineGeometry:1.1.0](work-product-component/SeismicLineGeometry.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicLineGeometry:1.2.0](work-product-component/SeismicLineGeometry.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicLineGeometry:1.2.0](work-product-component/SeismicLineGeometry.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicLineGeometry:1.2.0](work-product-component/SeismicLineGeometry.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicLineGeometry:1.2.0](work-product-component/SeismicLineGeometry.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicLineGeometry:1.2.0](work-product-component/SeismicLineGeometry.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicLineGeometry:1.2.0](work-product-component/SeismicLineGeometry.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicLineGeometry:1.2.0](work-product-component/SeismicLineGeometry.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicLineGeometry:1.2.0](work-product-component/SeismicLineGeometry.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.0.0](work-product-component/SeismicTraceData.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.0.0](work-product-component/SeismicTraceData.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.0.0](work-product-component/SeismicTraceData.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.0.0](work-product-component/SeismicTraceData.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.0.0](work-product-component/SeismicTraceData.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.0.0](work-product-component/SeismicTraceData.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.0.0](work-product-component/SeismicTraceData.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.0.0](work-product-component/SeismicTraceData.1.0.0.md)|data.ProcessingParameters[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.1.0](work-product-component/SeismicTraceData.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.1.0](work-product-component/SeismicTraceData.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.1.0](work-product-component/SeismicTraceData.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.1.0](work-product-component/SeismicTraceData.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.1.0](work-product-component/SeismicTraceData.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.1.0](work-product-component/SeismicTraceData.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.1.0](work-product-component/SeismicTraceData.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.1.0](work-product-component/SeismicTraceData.1.1.0.md)|data.ProcessingParameters[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.1.0](work-product-component/SeismicTraceData.1.1.0.md)|data.StackAngleRanges[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.1.0](work-product-component/SeismicTraceData.1.1.0.md)|data.StackAzimuthRanges[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.1.0](work-product-component/SeismicTraceData.1.1.0.md)|data.StackOffsetRanges[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.2.0](work-product-component/SeismicTraceData.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.2.0](work-product-component/SeismicTraceData.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.2.0](work-product-component/SeismicTraceData.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.2.0](work-product-component/SeismicTraceData.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.2.0](work-product-component/SeismicTraceData.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.2.0](work-product-component/SeismicTraceData.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.2.0](work-product-component/SeismicTraceData.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.2.0](work-product-component/SeismicTraceData.1.2.0.md)|data.ProcessingParameters[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.2.0](work-product-component/SeismicTraceData.1.2.0.md)|data.StackAngleRanges[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.2.0](work-product-component/SeismicTraceData.1.2.0.md)|data.StackAzimuthRanges[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.2.0](work-product-component/SeismicTraceData.1.2.0.md)|data.StackOffsetRanges[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.3.0](work-product-component/SeismicTraceData.1.3.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.3.0](work-product-component/SeismicTraceData.1.3.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.3.0](work-product-component/SeismicTraceData.1.3.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.3.0](work-product-component/SeismicTraceData.1.3.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.3.0](work-product-component/SeismicTraceData.1.3.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.3.0](work-product-component/SeismicTraceData.1.3.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.3.0](work-product-component/SeismicTraceData.1.3.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.3.0](work-product-component/SeismicTraceData.1.3.0.md)|data.ProcessingParameters[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.3.0](work-product-component/SeismicTraceData.1.3.0.md)|data.StackAngleRanges[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.3.0](work-product-component/SeismicTraceData.1.3.0.md)|data.StackAzimuthRanges[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.3.0](work-product-component/SeismicTraceData.1.3.0.md)|data.StackOffsetRanges[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.4.0](work-product-component/SeismicTraceData.1.4.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.4.0](work-product-component/SeismicTraceData.1.4.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.4.0](work-product-component/SeismicTraceData.1.4.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.4.0](work-product-component/SeismicTraceData.1.4.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.4.0](work-product-component/SeismicTraceData.1.4.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.4.0](work-product-component/SeismicTraceData.1.4.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.4.0](work-product-component/SeismicTraceData.1.4.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.4.0](work-product-component/SeismicTraceData.1.4.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.4.0](work-product-component/SeismicTraceData.1.4.0.md)|data.ProcessingParameters[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.4.0](work-product-component/SeismicTraceData.1.4.0.md)|data.StackAngleRanges[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.4.0](work-product-component/SeismicTraceData.1.4.0.md)|data.StackAzimuthRanges[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.4.0](work-product-component/SeismicTraceData.1.4.0.md)|data.StackOffsetRanges[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.5.0](work-product-component/SeismicTraceData.1.5.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.5.0](work-product-component/SeismicTraceData.1.5.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.5.0](work-product-component/SeismicTraceData.1.5.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.5.0](work-product-component/SeismicTraceData.1.5.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.5.0](work-product-component/SeismicTraceData.1.5.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.5.0](work-product-component/SeismicTraceData.1.5.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.5.0](work-product-component/SeismicTraceData.1.5.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.5.0](work-product-component/SeismicTraceData.1.5.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.5.0](work-product-component/SeismicTraceData.1.5.0.md)|data.ProcessingParameters[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.5.0](work-product-component/SeismicTraceData.1.5.0.md)|data.StackAngleRanges[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.5.0](work-product-component/SeismicTraceData.1.5.0.md)|data.StackAzimuthRanges[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.5.0](work-product-component/SeismicTraceData.1.5.0.md)|data.StackOffsetRanges[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.5.1](work-product-component/SeismicTraceData.1.5.1.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.5.1](work-product-component/SeismicTraceData.1.5.1.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.5.1](work-product-component/SeismicTraceData.1.5.1.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.5.1](work-product-component/SeismicTraceData.1.5.1.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.5.1](work-product-component/SeismicTraceData.1.5.1.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.5.1](work-product-component/SeismicTraceData.1.5.1.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.5.1](work-product-component/SeismicTraceData.1.5.1.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.5.1](work-product-component/SeismicTraceData.1.5.1.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.5.1](work-product-component/SeismicTraceData.1.5.1.md)|data.ProcessingParameters[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.5.1](work-product-component/SeismicTraceData.1.5.1.md)|data.StackAngleRanges[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.5.1](work-product-component/SeismicTraceData.1.5.1.md)|data.StackAzimuthRanges[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.5.1](work-product-component/SeismicTraceData.1.5.1.md)|data.StackOffsetRanges[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.6.0](work-product-component/SeismicTraceData.1.6.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.6.0](work-product-component/SeismicTraceData.1.6.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.6.0](work-product-component/SeismicTraceData.1.6.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.6.0](work-product-component/SeismicTraceData.1.6.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.6.0](work-product-component/SeismicTraceData.1.6.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.6.0](work-product-component/SeismicTraceData.1.6.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.6.0](work-product-component/SeismicTraceData.1.6.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.6.0](work-product-component/SeismicTraceData.1.6.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.6.0](work-product-component/SeismicTraceData.1.6.0.md)|data.ProcessingParameters[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.6.0](work-product-component/SeismicTraceData.1.6.0.md)|data.StackAngleRanges[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.6.0](work-product-component/SeismicTraceData.1.6.0.md)|data.StackAzimuthRanges[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.6.0](work-product-component/SeismicTraceData.1.6.0.md)|data.StackOffsetRanges[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.6.0](work-product-component/SeismicTraceData.1.6.0.md)|data.TimeLapseAssociations[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SoilGasMonitoring:1.0.0](work-product-component/SoilGasMonitoring.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SoilGasMonitoring:1.0.0](work-product-component/SoilGasMonitoring.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SoilGasMonitoring:1.0.0](work-product-component/SoilGasMonitoring.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SoilGasMonitoring:1.0.0](work-product-component/SoilGasMonitoring.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SoilGasMonitoring:1.0.0](work-product-component/SoilGasMonitoring.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SoilGasMonitoring:1.0.0](work-product-component/SoilGasMonitoring.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SoilGasMonitoring:1.0.0](work-product-component/SoilGasMonitoring.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SoilGasMonitoring:1.0.0](work-product-component/SoilGasMonitoring.1.0.0.md)|data.AcquisitionDateRanges[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SoilGasMonitoring:1.1.0](work-product-component/SoilGasMonitoring.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SoilGasMonitoring:1.1.0](work-product-component/SoilGasMonitoring.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SoilGasMonitoring:1.1.0](work-product-component/SoilGasMonitoring.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SoilGasMonitoring:1.1.0](work-product-component/SoilGasMonitoring.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SoilGasMonitoring:1.1.0](work-product-component/SoilGasMonitoring.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SoilGasMonitoring:1.1.0](work-product-component/SoilGasMonitoring.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SoilGasMonitoring:1.1.0](work-product-component/SoilGasMonitoring.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SoilGasMonitoring:1.1.0](work-product-component/SoilGasMonitoring.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SoilGasMonitoring:1.1.0](work-product-component/SoilGasMonitoring.1.1.0.md)|data.AcquisitionDateRanges[]|nested|-|
|&rarr; [osdu:wks:work-product-component--StimulationJob:1.0.0](work-product-component/StimulationJob.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StimulationJob:1.0.0](work-product-component/StimulationJob.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--StimulationJob:1.0.0](work-product-component/StimulationJob.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StimulationJob:1.0.0](work-product-component/StimulationJob.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StimulationJob:1.0.0](work-product-component/StimulationJob.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StimulationJob:1.0.0](work-product-component/StimulationJob.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--StimulationJob:1.0.0](work-product-component/StimulationJob.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--StimulationJob:1.0.0](work-product-component/StimulationJob.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StimulationJob:1.0.0](work-product-component/StimulationJob.1.0.0.md)|data.MaterialCatalog[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--StimulationJob:1.0.0](work-product-component/StimulationJob.1.0.0.md)|data.MaterialCatalog[].Additives[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--StimulationJob:1.0.0](work-product-component/StimulationJob.1.0.0.md)|data.MaterialCatalog[].ProppantAgents[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--StimulationJob:1.0.0](work-product-component/StimulationJob.1.0.0.md)|data.MaterialCatalog[].ProppantAgents[].ISO13503_2Properties[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--StimulationJob:1.0.0](work-product-component/StimulationJob.1.0.0.md)|data.MaterialCatalog[].ProppantAgents[].ISO13503_2Properties[].CrushTestData[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--StimulationJob:1.0.0](work-product-component/StimulationJob.1.0.0.md)|data.MaterialCatalog[].ProppantAgents[].ISO13503_2Properties[].SieveAnalysisData[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--StimulationJob:1.0.0](work-product-component/StimulationJob.1.0.0.md)|data.MaterialCatalog[].ProppantAgents[].ISO13503_5Point[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--StimulationJob:1.0.0](work-product-component/StimulationJob.1.0.0.md)|data.MaterialUsed[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--StimulationJob:1.1.0](work-product-component/StimulationJob.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StimulationJob:1.1.0](work-product-component/StimulationJob.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--StimulationJob:1.1.0](work-product-component/StimulationJob.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StimulationJob:1.1.0](work-product-component/StimulationJob.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StimulationJob:1.1.0](work-product-component/StimulationJob.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StimulationJob:1.1.0](work-product-component/StimulationJob.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--StimulationJob:1.1.0](work-product-component/StimulationJob.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--StimulationJob:1.1.0](work-product-component/StimulationJob.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StimulationJob:1.1.0](work-product-component/StimulationJob.1.1.0.md)|data.MaterialCatalog[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--StimulationJob:1.1.0](work-product-component/StimulationJob.1.1.0.md)|data.MaterialCatalog[].Additives[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--StimulationJob:1.1.0](work-product-component/StimulationJob.1.1.0.md)|data.MaterialCatalog[].ProppantAgents[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--StimulationJob:1.1.0](work-product-component/StimulationJob.1.1.0.md)|data.MaterialCatalog[].ProppantAgents[].ISO13503_2Properties[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--StimulationJob:1.1.0](work-product-component/StimulationJob.1.1.0.md)|data.MaterialCatalog[].ProppantAgents[].ISO13503_2Properties[].CrushTestData[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--StimulationJob:1.1.0](work-product-component/StimulationJob.1.1.0.md)|data.MaterialCatalog[].ProppantAgents[].ISO13503_2Properties[].SieveAnalysisData[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--StimulationJob:1.1.0](work-product-component/StimulationJob.1.1.0.md)|data.MaterialCatalog[].ProppantAgents[].ISO13503_5Point[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--StimulationJob:1.1.0](work-product-component/StimulationJob.1.1.0.md)|data.MaterialUsed[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--StimulationStage:1.0.0](work-product-component/StimulationStage.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StimulationStage:1.0.0](work-product-component/StimulationStage.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--StimulationStage:1.0.0](work-product-component/StimulationStage.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StimulationStage:1.0.0](work-product-component/StimulationStage.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StimulationStage:1.0.0](work-product-component/StimulationStage.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StimulationStage:1.0.0](work-product-component/StimulationStage.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--StimulationStage:1.0.0](work-product-component/StimulationStage.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--StimulationStage:1.0.0](work-product-component/StimulationStage.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StimulationStage:1.0.0](work-product-component/StimulationStage.1.0.0.md)|data.JobEvent[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--StimulationStage:1.0.0](work-product-component/StimulationStage.1.0.0.md)|data.JobStep[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--StimulationStage:1.0.0](work-product-component/StimulationStage.1.0.0.md)|data.JobStep[].Fluid.AdditiveConcentration[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--StimulationStage:1.0.0](work-product-component/StimulationStage.1.0.0.md)|data.JobStep[].MaterialUsed[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--StimulationStage:1.0.0](work-product-component/StimulationStage.1.0.0.md)|data.JobStep[].MaterialUsedRateStart[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--StimulationStage:1.0.0](work-product-component/StimulationStage.1.0.0.md)|data.JobStep[].MaterialUsedRateEnd[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--StimulationStage:1.0.0](work-product-component/StimulationStage.1.0.0.md)|data.JobStep[].MaterialUsedRateMax[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--StimulationStage:1.0.0](work-product-component/StimulationStage.1.0.0.md)|data.JobStep[].MaterialUsedRateAvg[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--StimulationStage:1.0.0](work-product-component/StimulationStage.1.0.0.md)|data.JobStep[].BHMaterialUsedRateStart[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--StimulationStage:1.0.0](work-product-component/StimulationStage.1.0.0.md)|data.JobStep[].BHMaterialUsedRateEnd[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--StimulationStage:1.0.0](work-product-component/StimulationStage.1.0.0.md)|data.JobStep[].BHMaterialUsedRateAvg[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--StimulationStage:1.0.0](work-product-component/StimulationStage.1.0.0.md)|data.MaterialUsageRateMax[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--StimulationStage:1.0.0](work-product-component/StimulationStage.1.0.0.md)|data.MaterialUsage[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--StimulationStage:1.0.0](work-product-component/StimulationStage.1.0.0.md)|data.PumpDiagnosticSession[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--StimulationStage:1.0.0](work-product-component/StimulationStage.1.0.0.md)|data.PumpDiagnosticSession[].StepDownTest[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--StimulationStage:1.0.0](work-product-component/StimulationStage.1.0.0.md)|data.PumpDiagnosticSession[].StepDownTest[].FlowBackTestStep[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--StimulationStage:1.0.0](work-product-component/StimulationStage.1.0.0.md)|data.PumpDiagnosticSession[].StepRateTest[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--StimulationStage:1.0.0](work-product-component/StimulationStage.1.0.0.md)|data.PumpDiagnosticSession[].StepRateTest[].PressureMeasurement[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--StimulationStage:1.0.0](work-product-component/StimulationStage.1.0.0.md)|data.PumpDiagnosticSession[].FluidEfficiencyTest[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--StimulationStage:1.0.0](work-product-component/StimulationStage.1.0.0.md)|data.PumpDiagnosticSession[].PumpFlowBackTest[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--StimulationStage:1.0.0](work-product-component/StimulationStage.1.0.0.md)|data.PumpDiagnosticSession[].PumpFlowBackTest[].Step[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--StimulationStage:1.0.0](work-product-component/StimulationStage.1.0.0.md)|data.ShutInPressure[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicColumn:1.0.0](work-product-component/StratigraphicColumn.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicColumn:1.0.0](work-product-component/StratigraphicColumn.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicColumn:1.0.0](work-product-component/StratigraphicColumn.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicColumn:1.0.0](work-product-component/StratigraphicColumn.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicColumn:1.0.0](work-product-component/StratigraphicColumn.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicColumn:1.0.0](work-product-component/StratigraphicColumn.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicColumn:1.0.0](work-product-component/StratigraphicColumn.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicColumn:1.1.0](work-product-component/StratigraphicColumn.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicColumn:1.1.0](work-product-component/StratigraphicColumn.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicColumn:1.1.0](work-product-component/StratigraphicColumn.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicColumn:1.1.0](work-product-component/StratigraphicColumn.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicColumn:1.1.0](work-product-component/StratigraphicColumn.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicColumn:1.1.0](work-product-component/StratigraphicColumn.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicColumn:1.1.0](work-product-component/StratigraphicColumn.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicColumn:1.1.0](work-product-component/StratigraphicColumn.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicColumn:1.2.0](work-product-component/StratigraphicColumn.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicColumn:1.2.0](work-product-component/StratigraphicColumn.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicColumn:1.2.0](work-product-component/StratigraphicColumn.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicColumn:1.2.0](work-product-component/StratigraphicColumn.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicColumn:1.2.0](work-product-component/StratigraphicColumn.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicColumn:1.2.0](work-product-component/StratigraphicColumn.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicColumn:1.2.0](work-product-component/StratigraphicColumn.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicColumn:1.2.0](work-product-component/StratigraphicColumn.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicColumnRankInterpretation:1.0.0](work-product-component/StratigraphicColumnRankInterpretation.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicColumnRankInterpretation:1.0.0](work-product-component/StratigraphicColumnRankInterpretation.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicColumnRankInterpretation:1.0.0](work-product-component/StratigraphicColumnRankInterpretation.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicColumnRankInterpretation:1.0.0](work-product-component/StratigraphicColumnRankInterpretation.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicColumnRankInterpretation:1.0.0](work-product-component/StratigraphicColumnRankInterpretation.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicColumnRankInterpretation:1.0.0](work-product-component/StratigraphicColumnRankInterpretation.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicColumnRankInterpretation:1.0.0](work-product-component/StratigraphicColumnRankInterpretation.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicColumnRankInterpretation:1.1.0](work-product-component/StratigraphicColumnRankInterpretation.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicColumnRankInterpretation:1.1.0](work-product-component/StratigraphicColumnRankInterpretation.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicColumnRankInterpretation:1.1.0](work-product-component/StratigraphicColumnRankInterpretation.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicColumnRankInterpretation:1.1.0](work-product-component/StratigraphicColumnRankInterpretation.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicColumnRankInterpretation:1.1.0](work-product-component/StratigraphicColumnRankInterpretation.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicColumnRankInterpretation:1.1.0](work-product-component/StratigraphicColumnRankInterpretation.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicColumnRankInterpretation:1.1.0](work-product-component/StratigraphicColumnRankInterpretation.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicColumnRankInterpretation:1.2.0](work-product-component/StratigraphicColumnRankInterpretation.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicColumnRankInterpretation:1.2.0](work-product-component/StratigraphicColumnRankInterpretation.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicColumnRankInterpretation:1.2.0](work-product-component/StratigraphicColumnRankInterpretation.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicColumnRankInterpretation:1.2.0](work-product-component/StratigraphicColumnRankInterpretation.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicColumnRankInterpretation:1.2.0](work-product-component/StratigraphicColumnRankInterpretation.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicColumnRankInterpretation:1.2.0](work-product-component/StratigraphicColumnRankInterpretation.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicColumnRankInterpretation:1.2.0](work-product-component/StratigraphicColumnRankInterpretation.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicColumnRankInterpretation:1.2.0](work-product-component/StratigraphicColumnRankInterpretation.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicColumnRankInterpretation:1.3.0](work-product-component/StratigraphicColumnRankInterpretation.1.3.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicColumnRankInterpretation:1.3.0](work-product-component/StratigraphicColumnRankInterpretation.1.3.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicColumnRankInterpretation:1.3.0](work-product-component/StratigraphicColumnRankInterpretation.1.3.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicColumnRankInterpretation:1.3.0](work-product-component/StratigraphicColumnRankInterpretation.1.3.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicColumnRankInterpretation:1.3.0](work-product-component/StratigraphicColumnRankInterpretation.1.3.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicColumnRankInterpretation:1.3.0](work-product-component/StratigraphicColumnRankInterpretation.1.3.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicColumnRankInterpretation:1.3.0](work-product-component/StratigraphicColumnRankInterpretation.1.3.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicColumnRankInterpretation:1.3.0](work-product-component/StratigraphicColumnRankInterpretation.1.3.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicUnitInterpretation:1.0.0](work-product-component/StratigraphicUnitInterpretation.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicUnitInterpretation:1.0.0](work-product-component/StratigraphicUnitInterpretation.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicUnitInterpretation:1.0.0](work-product-component/StratigraphicUnitInterpretation.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicUnitInterpretation:1.0.0](work-product-component/StratigraphicUnitInterpretation.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicUnitInterpretation:1.0.0](work-product-component/StratigraphicUnitInterpretation.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicUnitInterpretation:1.0.0](work-product-component/StratigraphicUnitInterpretation.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicUnitInterpretation:1.0.0](work-product-component/StratigraphicUnitInterpretation.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicUnitInterpretation:1.1.0](work-product-component/StratigraphicUnitInterpretation.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicUnitInterpretation:1.1.0](work-product-component/StratigraphicUnitInterpretation.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicUnitInterpretation:1.1.0](work-product-component/StratigraphicUnitInterpretation.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicUnitInterpretation:1.1.0](work-product-component/StratigraphicUnitInterpretation.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicUnitInterpretation:1.1.0](work-product-component/StratigraphicUnitInterpretation.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicUnitInterpretation:1.1.0](work-product-component/StratigraphicUnitInterpretation.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicUnitInterpretation:1.1.0](work-product-component/StratigraphicUnitInterpretation.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicUnitInterpretation:1.1.0](work-product-component/StratigraphicUnitInterpretation.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicUnitInterpretation:1.2.0](work-product-component/StratigraphicUnitInterpretation.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicUnitInterpretation:1.2.0](work-product-component/StratigraphicUnitInterpretation.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicUnitInterpretation:1.2.0](work-product-component/StratigraphicUnitInterpretation.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicUnitInterpretation:1.2.0](work-product-component/StratigraphicUnitInterpretation.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicUnitInterpretation:1.2.0](work-product-component/StratigraphicUnitInterpretation.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicUnitInterpretation:1.2.0](work-product-component/StratigraphicUnitInterpretation.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicUnitInterpretation:1.2.0](work-product-component/StratigraphicUnitInterpretation.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicUnitInterpretation:1.2.0](work-product-component/StratigraphicUnitInterpretation.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicUnitInterpretation:1.3.0](work-product-component/StratigraphicUnitInterpretation.1.3.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicUnitInterpretation:1.3.0](work-product-component/StratigraphicUnitInterpretation.1.3.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicUnitInterpretation:1.3.0](work-product-component/StratigraphicUnitInterpretation.1.3.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicUnitInterpretation:1.3.0](work-product-component/StratigraphicUnitInterpretation.1.3.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicUnitInterpretation:1.3.0](work-product-component/StratigraphicUnitInterpretation.1.3.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicUnitInterpretation:1.3.0](work-product-component/StratigraphicUnitInterpretation.1.3.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicUnitInterpretation:1.3.0](work-product-component/StratigraphicUnitInterpretation.1.3.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--StratigraphicUnitInterpretation:1.3.0](work-product-component/StratigraphicUnitInterpretation.1.3.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StructuralOrganizationInterpretation:1.0.0](work-product-component/StructuralOrganizationInterpretation.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StructuralOrganizationInterpretation:1.0.0](work-product-component/StructuralOrganizationInterpretation.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--StructuralOrganizationInterpretation:1.0.0](work-product-component/StructuralOrganizationInterpretation.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--StructuralOrganizationInterpretation:1.0.0](work-product-component/StructuralOrganizationInterpretation.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StructuralOrganizationInterpretation:1.0.0](work-product-component/StructuralOrganizationInterpretation.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StructuralOrganizationInterpretation:1.0.0](work-product-component/StructuralOrganizationInterpretation.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--StructuralOrganizationInterpretation:1.0.0](work-product-component/StructuralOrganizationInterpretation.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StructuralOrganizationInterpretation:1.1.0](work-product-component/StructuralOrganizationInterpretation.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StructuralOrganizationInterpretation:1.1.0](work-product-component/StructuralOrganizationInterpretation.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--StructuralOrganizationInterpretation:1.1.0](work-product-component/StructuralOrganizationInterpretation.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--StructuralOrganizationInterpretation:1.1.0](work-product-component/StructuralOrganizationInterpretation.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StructuralOrganizationInterpretation:1.1.0](work-product-component/StructuralOrganizationInterpretation.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StructuralOrganizationInterpretation:1.1.0](work-product-component/StructuralOrganizationInterpretation.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--StructuralOrganizationInterpretation:1.1.0](work-product-component/StructuralOrganizationInterpretation.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--StructuralOrganizationInterpretation:1.1.0](work-product-component/StructuralOrganizationInterpretation.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StructuralOrganizationInterpretation:1.2.0](work-product-component/StructuralOrganizationInterpretation.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StructuralOrganizationInterpretation:1.2.0](work-product-component/StructuralOrganizationInterpretation.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--StructuralOrganizationInterpretation:1.2.0](work-product-component/StructuralOrganizationInterpretation.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StructuralOrganizationInterpretation:1.2.0](work-product-component/StructuralOrganizationInterpretation.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StructuralOrganizationInterpretation:1.2.0](work-product-component/StructuralOrganizationInterpretation.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--StructuralOrganizationInterpretation:1.2.0](work-product-component/StructuralOrganizationInterpretation.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--StructuralOrganizationInterpretation:1.2.0](work-product-component/StructuralOrganizationInterpretation.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--StructuralOrganizationInterpretation:1.2.0](work-product-component/StructuralOrganizationInterpretation.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SubRepresentation:1.0.0](work-product-component/SubRepresentation.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SubRepresentation:1.0.0](work-product-component/SubRepresentation.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SubRepresentation:1.0.0](work-product-component/SubRepresentation.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SubRepresentation:1.0.0](work-product-component/SubRepresentation.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SubRepresentation:1.0.0](work-product-component/SubRepresentation.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SubRepresentation:1.0.0](work-product-component/SubRepresentation.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SubRepresentation:1.0.0](work-product-component/SubRepresentation.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SubRepresentation:1.0.0](work-product-component/SubRepresentation.1.0.0.md)|data.IndexableElementCount[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SubRepresentation:1.1.0](work-product-component/SubRepresentation.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SubRepresentation:1.1.0](work-product-component/SubRepresentation.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SubRepresentation:1.1.0](work-product-component/SubRepresentation.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SubRepresentation:1.1.0](work-product-component/SubRepresentation.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SubRepresentation:1.1.0](work-product-component/SubRepresentation.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SubRepresentation:1.1.0](work-product-component/SubRepresentation.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SubRepresentation:1.1.0](work-product-component/SubRepresentation.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SubRepresentation:1.1.0](work-product-component/SubRepresentation.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SubRepresentation:1.1.0](work-product-component/SubRepresentation.1.1.0.md)|data.IndexableElementCount[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--SubRepresentation:1.2.0](work-product-component/SubRepresentation.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SubRepresentation:1.2.0](work-product-component/SubRepresentation.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SubRepresentation:1.2.0](work-product-component/SubRepresentation.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SubRepresentation:1.2.0](work-product-component/SubRepresentation.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SubRepresentation:1.2.0](work-product-component/SubRepresentation.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SubRepresentation:1.2.0](work-product-component/SubRepresentation.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SubRepresentation:1.2.0](work-product-component/SubRepresentation.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--SubRepresentation:1.2.0](work-product-component/SubRepresentation.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--SubRepresentation:1.2.0](work-product-component/SubRepresentation.1.2.0.md)|data.IndexableElementCount[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--TimeSeries:1.0.0](work-product-component/TimeSeries.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TimeSeries:1.0.0](work-product-component/TimeSeries.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--TimeSeries:1.0.0](work-product-component/TimeSeries.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--TimeSeries:1.0.0](work-product-component/TimeSeries.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TimeSeries:1.0.0](work-product-component/TimeSeries.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TimeSeries:1.0.0](work-product-component/TimeSeries.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--TimeSeries:1.0.0](work-product-component/TimeSeries.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TimeSeries:1.1.0](work-product-component/TimeSeries.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TimeSeries:1.1.0](work-product-component/TimeSeries.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--TimeSeries:1.1.0](work-product-component/TimeSeries.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--TimeSeries:1.1.0](work-product-component/TimeSeries.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TimeSeries:1.1.0](work-product-component/TimeSeries.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TimeSeries:1.1.0](work-product-component/TimeSeries.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--TimeSeries:1.1.0](work-product-component/TimeSeries.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--TimeSeries:1.1.0](work-product-component/TimeSeries.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TimeSeries:1.2.0](work-product-component/TimeSeries.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TimeSeries:1.2.0](work-product-component/TimeSeries.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--TimeSeries:1.2.0](work-product-component/TimeSeries.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TimeSeries:1.2.0](work-product-component/TimeSeries.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TimeSeries:1.2.0](work-product-component/TimeSeries.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TimeSeries:1.2.0](work-product-component/TimeSeries.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--TimeSeries:1.2.0](work-product-component/TimeSeries.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--TimeSeries:1.2.0](work-product-component/TimeSeries.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TubularAssembly:1.0.0](work-product-component/TubularAssembly.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TubularAssembly:1.0.0](work-product-component/TubularAssembly.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--TubularAssembly:1.0.0](work-product-component/TubularAssembly.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--TubularAssembly:1.0.0](work-product-component/TubularAssembly.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TubularAssembly:1.0.0](work-product-component/TubularAssembly.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TubularAssembly:1.0.0](work-product-component/TubularAssembly.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--TubularAssembly:1.0.0](work-product-component/TubularAssembly.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TubularAssembly:1.1.0](work-product-component/TubularAssembly.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TubularAssembly:1.1.0](work-product-component/TubularAssembly.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--TubularAssembly:1.1.0](work-product-component/TubularAssembly.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--TubularAssembly:1.1.0](work-product-component/TubularAssembly.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TubularAssembly:1.1.0](work-product-component/TubularAssembly.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TubularAssembly:1.1.0](work-product-component/TubularAssembly.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--TubularAssembly:1.1.0](work-product-component/TubularAssembly.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--TubularAssembly:1.1.0](work-product-component/TubularAssembly.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TubularAssembly:1.2.0](work-product-component/TubularAssembly.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TubularAssembly:1.2.0](work-product-component/TubularAssembly.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--TubularAssembly:1.2.0](work-product-component/TubularAssembly.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--TubularAssembly:1.2.0](work-product-component/TubularAssembly.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TubularAssembly:1.2.0](work-product-component/TubularAssembly.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TubularAssembly:1.2.0](work-product-component/TubularAssembly.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--TubularAssembly:1.2.0](work-product-component/TubularAssembly.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--TubularAssembly:1.2.0](work-product-component/TubularAssembly.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TubularAssembly:1.2.0](work-product-component/TubularAssembly.1.2.0.md)|data.TubularAssemblyStates[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--TubularAssembly:1.3.0](work-product-component/TubularAssembly.1.3.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TubularAssembly:1.3.0](work-product-component/TubularAssembly.1.3.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--TubularAssembly:1.3.0](work-product-component/TubularAssembly.1.3.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TubularAssembly:1.3.0](work-product-component/TubularAssembly.1.3.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TubularAssembly:1.3.0](work-product-component/TubularAssembly.1.3.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TubularAssembly:1.3.0](work-product-component/TubularAssembly.1.3.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--TubularAssembly:1.3.0](work-product-component/TubularAssembly.1.3.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--TubularAssembly:1.3.0](work-product-component/TubularAssembly.1.3.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TubularAssembly:1.3.0](work-product-component/TubularAssembly.1.3.0.md)|data.TubularAssemblyStates[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--TubularComponent:1.0.0](work-product-component/TubularComponent.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TubularComponent:1.0.0](work-product-component/TubularComponent.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--TubularComponent:1.0.0](work-product-component/TubularComponent.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--TubularComponent:1.0.0](work-product-component/TubularComponent.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TubularComponent:1.0.0](work-product-component/TubularComponent.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TubularComponent:1.0.0](work-product-component/TubularComponent.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--TubularComponent:1.0.0](work-product-component/TubularComponent.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TubularComponent:1.1.0](work-product-component/TubularComponent.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TubularComponent:1.1.0](work-product-component/TubularComponent.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--TubularComponent:1.1.0](work-product-component/TubularComponent.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--TubularComponent:1.1.0](work-product-component/TubularComponent.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TubularComponent:1.1.0](work-product-component/TubularComponent.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TubularComponent:1.1.0](work-product-component/TubularComponent.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--TubularComponent:1.1.0](work-product-component/TubularComponent.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TubularComponent:1.2.0](work-product-component/TubularComponent.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TubularComponent:1.2.0](work-product-component/TubularComponent.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--TubularComponent:1.2.0](work-product-component/TubularComponent.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--TubularComponent:1.2.0](work-product-component/TubularComponent.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TubularComponent:1.2.0](work-product-component/TubularComponent.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TubularComponent:1.2.0](work-product-component/TubularComponent.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--TubularComponent:1.2.0](work-product-component/TubularComponent.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--TubularComponent:1.2.0](work-product-component/TubularComponent.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TubularComponent:1.3.0](work-product-component/TubularComponent.1.3.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TubularComponent:1.3.0](work-product-component/TubularComponent.1.3.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--TubularComponent:1.3.0](work-product-component/TubularComponent.1.3.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TubularComponent:1.3.0](work-product-component/TubularComponent.1.3.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TubularComponent:1.3.0](work-product-component/TubularComponent.1.3.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TubularComponent:1.3.0](work-product-component/TubularComponent.1.3.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--TubularComponent:1.3.0](work-product-component/TubularComponent.1.3.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--TubularComponent:1.3.0](work-product-component/TubularComponent.1.3.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TubularExternalComponent:1.0.0](work-product-component/TubularExternalComponent.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TubularExternalComponent:1.0.0](work-product-component/TubularExternalComponent.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--TubularExternalComponent:1.0.0](work-product-component/TubularExternalComponent.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--TubularExternalComponent:1.0.0](work-product-component/TubularExternalComponent.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TubularExternalComponent:1.0.0](work-product-component/TubularExternalComponent.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TubularExternalComponent:1.0.0](work-product-component/TubularExternalComponent.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--TubularExternalComponent:1.0.0](work-product-component/TubularExternalComponent.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TubularExternalComponent:1.1.0](work-product-component/TubularExternalComponent.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TubularExternalComponent:1.1.0](work-product-component/TubularExternalComponent.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--TubularExternalComponent:1.1.0](work-product-component/TubularExternalComponent.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TubularExternalComponent:1.1.0](work-product-component/TubularExternalComponent.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TubularExternalComponent:1.1.0](work-product-component/TubularExternalComponent.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TubularExternalComponent:1.1.0](work-product-component/TubularExternalComponent.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--TubularExternalComponent:1.1.0](work-product-component/TubularExternalComponent.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--TubularExternalComponent:1.1.0](work-product-component/TubularExternalComponent.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TubularUmbilical:1.0.0](work-product-component/TubularUmbilical.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TubularUmbilical:1.0.0](work-product-component/TubularUmbilical.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--TubularUmbilical:1.0.0](work-product-component/TubularUmbilical.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--TubularUmbilical:1.0.0](work-product-component/TubularUmbilical.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TubularUmbilical:1.0.0](work-product-component/TubularUmbilical.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TubularUmbilical:1.0.0](work-product-component/TubularUmbilical.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--TubularUmbilical:1.0.0](work-product-component/TubularUmbilical.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TubularUmbilical:1.1.0](work-product-component/TubularUmbilical.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TubularUmbilical:1.1.0](work-product-component/TubularUmbilical.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--TubularUmbilical:1.1.0](work-product-component/TubularUmbilical.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--TubularUmbilical:1.1.0](work-product-component/TubularUmbilical.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TubularUmbilical:1.1.0](work-product-component/TubularUmbilical.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TubularUmbilical:1.1.0](work-product-component/TubularUmbilical.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--TubularUmbilical:1.1.0](work-product-component/TubularUmbilical.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--TubularUmbilical:1.1.0](work-product-component/TubularUmbilical.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TubularUmbilical:1.2.0](work-product-component/TubularUmbilical.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TubularUmbilical:1.2.0](work-product-component/TubularUmbilical.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--TubularUmbilical:1.2.0](work-product-component/TubularUmbilical.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TubularUmbilical:1.2.0](work-product-component/TubularUmbilical.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TubularUmbilical:1.2.0](work-product-component/TubularUmbilical.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--TubularUmbilical:1.2.0](work-product-component/TubularUmbilical.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--TubularUmbilical:1.2.0](work-product-component/TubularUmbilical.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--TubularUmbilical:1.2.0](work-product-component/TubularUmbilical.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--UnsealedSurfaceFramework:1.0.0](work-product-component/UnsealedSurfaceFramework.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--UnsealedSurfaceFramework:1.0.0](work-product-component/UnsealedSurfaceFramework.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--UnsealedSurfaceFramework:1.0.0](work-product-component/UnsealedSurfaceFramework.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--UnsealedSurfaceFramework:1.0.0](work-product-component/UnsealedSurfaceFramework.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--UnsealedSurfaceFramework:1.0.0](work-product-component/UnsealedSurfaceFramework.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--UnsealedSurfaceFramework:1.0.0](work-product-component/UnsealedSurfaceFramework.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--UnsealedSurfaceFramework:1.0.0](work-product-component/UnsealedSurfaceFramework.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--UnsealedSurfaceFramework:1.0.0](work-product-component/UnsealedSurfaceFramework.1.0.0.md)|data.IndexableElementCount[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--UnsealedSurfaceFramework:1.1.0](work-product-component/UnsealedSurfaceFramework.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--UnsealedSurfaceFramework:1.1.0](work-product-component/UnsealedSurfaceFramework.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--UnsealedSurfaceFramework:1.1.0](work-product-component/UnsealedSurfaceFramework.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--UnsealedSurfaceFramework:1.1.0](work-product-component/UnsealedSurfaceFramework.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--UnsealedSurfaceFramework:1.1.0](work-product-component/UnsealedSurfaceFramework.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--UnsealedSurfaceFramework:1.1.0](work-product-component/UnsealedSurfaceFramework.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--UnsealedSurfaceFramework:1.1.0](work-product-component/UnsealedSurfaceFramework.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--UnsealedSurfaceFramework:1.1.0](work-product-component/UnsealedSurfaceFramework.1.1.0.md)|data.IndexableElementCount[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--UnsealedSurfaceFramework:1.2.0](work-product-component/UnsealedSurfaceFramework.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--UnsealedSurfaceFramework:1.2.0](work-product-component/UnsealedSurfaceFramework.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--UnsealedSurfaceFramework:1.2.0](work-product-component/UnsealedSurfaceFramework.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--UnsealedSurfaceFramework:1.2.0](work-product-component/UnsealedSurfaceFramework.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--UnsealedSurfaceFramework:1.2.0](work-product-component/UnsealedSurfaceFramework.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--UnsealedSurfaceFramework:1.2.0](work-product-component/UnsealedSurfaceFramework.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--UnsealedSurfaceFramework:1.2.0](work-product-component/UnsealedSurfaceFramework.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--UnsealedSurfaceFramework:1.2.0](work-product-component/UnsealedSurfaceFramework.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--UnsealedSurfaceFramework:1.2.0](work-product-component/UnsealedSurfaceFramework.1.2.0.md)|data.IndexableElementCount[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--UnsealedSurfaceFramework:1.3.0](work-product-component/UnsealedSurfaceFramework.1.3.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--UnsealedSurfaceFramework:1.3.0](work-product-component/UnsealedSurfaceFramework.1.3.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--UnsealedSurfaceFramework:1.3.0](work-product-component/UnsealedSurfaceFramework.1.3.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--UnsealedSurfaceFramework:1.3.0](work-product-component/UnsealedSurfaceFramework.1.3.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--UnsealedSurfaceFramework:1.3.0](work-product-component/UnsealedSurfaceFramework.1.3.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--UnsealedSurfaceFramework:1.3.0](work-product-component/UnsealedSurfaceFramework.1.3.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--UnsealedSurfaceFramework:1.3.0](work-product-component/UnsealedSurfaceFramework.1.3.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--UnsealedSurfaceFramework:1.3.0](work-product-component/UnsealedSurfaceFramework.1.3.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--UnsealedSurfaceFramework:1.3.0](work-product-component/UnsealedSurfaceFramework.1.3.0.md)|data.IndexableElementCount[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--UnsealedSurfaceFramework:1.3.1](work-product-component/UnsealedSurfaceFramework.1.3.1.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--UnsealedSurfaceFramework:1.3.1](work-product-component/UnsealedSurfaceFramework.1.3.1.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--UnsealedSurfaceFramework:1.3.1](work-product-component/UnsealedSurfaceFramework.1.3.1.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--UnsealedSurfaceFramework:1.3.1](work-product-component/UnsealedSurfaceFramework.1.3.1.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--UnsealedSurfaceFramework:1.3.1](work-product-component/UnsealedSurfaceFramework.1.3.1.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--UnsealedSurfaceFramework:1.3.1](work-product-component/UnsealedSurfaceFramework.1.3.1.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--UnsealedSurfaceFramework:1.3.1](work-product-component/UnsealedSurfaceFramework.1.3.1.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--UnsealedSurfaceFramework:1.3.1](work-product-component/UnsealedSurfaceFramework.1.3.1.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--UnsealedSurfaceFramework:1.3.1](work-product-component/UnsealedSurfaceFramework.1.3.1.md)|data.IndexableElementCount[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--UnstructuredColumnLayerGridRepresentation:1.0.0](work-product-component/UnstructuredColumnLayerGridRepresentation.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--UnstructuredColumnLayerGridRepresentation:1.0.0](work-product-component/UnstructuredColumnLayerGridRepresentation.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--UnstructuredColumnLayerGridRepresentation:1.0.0](work-product-component/UnstructuredColumnLayerGridRepresentation.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--UnstructuredColumnLayerGridRepresentation:1.0.0](work-product-component/UnstructuredColumnLayerGridRepresentation.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--UnstructuredColumnLayerGridRepresentation:1.0.0](work-product-component/UnstructuredColumnLayerGridRepresentation.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--UnstructuredColumnLayerGridRepresentation:1.0.0](work-product-component/UnstructuredColumnLayerGridRepresentation.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--UnstructuredColumnLayerGridRepresentation:1.0.0](work-product-component/UnstructuredColumnLayerGridRepresentation.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--UnstructuredColumnLayerGridRepresentation:1.0.0](work-product-component/UnstructuredColumnLayerGridRepresentation.1.0.0.md)|data.IndexableElementCount[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--UnstructuredColumnLayerGridRepresentation:1.1.0](work-product-component/UnstructuredColumnLayerGridRepresentation.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--UnstructuredColumnLayerGridRepresentation:1.1.0](work-product-component/UnstructuredColumnLayerGridRepresentation.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--UnstructuredColumnLayerGridRepresentation:1.1.0](work-product-component/UnstructuredColumnLayerGridRepresentation.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--UnstructuredColumnLayerGridRepresentation:1.1.0](work-product-component/UnstructuredColumnLayerGridRepresentation.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--UnstructuredColumnLayerGridRepresentation:1.1.0](work-product-component/UnstructuredColumnLayerGridRepresentation.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--UnstructuredColumnLayerGridRepresentation:1.1.0](work-product-component/UnstructuredColumnLayerGridRepresentation.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--UnstructuredColumnLayerGridRepresentation:1.1.0](work-product-component/UnstructuredColumnLayerGridRepresentation.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--UnstructuredColumnLayerGridRepresentation:1.1.0](work-product-component/UnstructuredColumnLayerGridRepresentation.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--UnstructuredColumnLayerGridRepresentation:1.1.0](work-product-component/UnstructuredColumnLayerGridRepresentation.1.1.0.md)|data.IndexableElementCount[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--UnstructuredColumnLayerGridRepresentation:1.2.0](work-product-component/UnstructuredColumnLayerGridRepresentation.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--UnstructuredColumnLayerGridRepresentation:1.2.0](work-product-component/UnstructuredColumnLayerGridRepresentation.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--UnstructuredColumnLayerGridRepresentation:1.2.0](work-product-component/UnstructuredColumnLayerGridRepresentation.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--UnstructuredColumnLayerGridRepresentation:1.2.0](work-product-component/UnstructuredColumnLayerGridRepresentation.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--UnstructuredColumnLayerGridRepresentation:1.2.0](work-product-component/UnstructuredColumnLayerGridRepresentation.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--UnstructuredColumnLayerGridRepresentation:1.2.0](work-product-component/UnstructuredColumnLayerGridRepresentation.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--UnstructuredColumnLayerGridRepresentation:1.2.0](work-product-component/UnstructuredColumnLayerGridRepresentation.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--UnstructuredColumnLayerGridRepresentation:1.2.0](work-product-component/UnstructuredColumnLayerGridRepresentation.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--UnstructuredColumnLayerGridRepresentation:1.2.0](work-product-component/UnstructuredColumnLayerGridRepresentation.1.2.0.md)|data.IndexableElementCount[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--UnstructuredGridRepresentation:1.0.0](work-product-component/UnstructuredGridRepresentation.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--UnstructuredGridRepresentation:1.0.0](work-product-component/UnstructuredGridRepresentation.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--UnstructuredGridRepresentation:1.0.0](work-product-component/UnstructuredGridRepresentation.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--UnstructuredGridRepresentation:1.0.0](work-product-component/UnstructuredGridRepresentation.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--UnstructuredGridRepresentation:1.0.0](work-product-component/UnstructuredGridRepresentation.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--UnstructuredGridRepresentation:1.0.0](work-product-component/UnstructuredGridRepresentation.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--UnstructuredGridRepresentation:1.0.0](work-product-component/UnstructuredGridRepresentation.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--UnstructuredGridRepresentation:1.0.0](work-product-component/UnstructuredGridRepresentation.1.0.0.md)|data.IndexableElementCount[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--UnstructuredGridRepresentation:1.1.0](work-product-component/UnstructuredGridRepresentation.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--UnstructuredGridRepresentation:1.1.0](work-product-component/UnstructuredGridRepresentation.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--UnstructuredGridRepresentation:1.1.0](work-product-component/UnstructuredGridRepresentation.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--UnstructuredGridRepresentation:1.1.0](work-product-component/UnstructuredGridRepresentation.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--UnstructuredGridRepresentation:1.1.0](work-product-component/UnstructuredGridRepresentation.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--UnstructuredGridRepresentation:1.1.0](work-product-component/UnstructuredGridRepresentation.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--UnstructuredGridRepresentation:1.1.0](work-product-component/UnstructuredGridRepresentation.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--UnstructuredGridRepresentation:1.1.0](work-product-component/UnstructuredGridRepresentation.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--UnstructuredGridRepresentation:1.1.0](work-product-component/UnstructuredGridRepresentation.1.1.0.md)|data.IndexableElementCount[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--UnstructuredGridRepresentation:1.2.0](work-product-component/UnstructuredGridRepresentation.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--UnstructuredGridRepresentation:1.2.0](work-product-component/UnstructuredGridRepresentation.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--UnstructuredGridRepresentation:1.2.0](work-product-component/UnstructuredGridRepresentation.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--UnstructuredGridRepresentation:1.2.0](work-product-component/UnstructuredGridRepresentation.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--UnstructuredGridRepresentation:1.2.0](work-product-component/UnstructuredGridRepresentation.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--UnstructuredGridRepresentation:1.2.0](work-product-component/UnstructuredGridRepresentation.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--UnstructuredGridRepresentation:1.2.0](work-product-component/UnstructuredGridRepresentation.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--UnstructuredGridRepresentation:1.2.0](work-product-component/UnstructuredGridRepresentation.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--UnstructuredGridRepresentation:1.2.0](work-product-component/UnstructuredGridRepresentation.1.2.0.md)|data.IndexableElementCount[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--VelocityModeling:1.0.0](work-product-component/VelocityModeling.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--VelocityModeling:1.0.0](work-product-component/VelocityModeling.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--VelocityModeling:1.0.0](work-product-component/VelocityModeling.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--VelocityModeling:1.0.0](work-product-component/VelocityModeling.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--VelocityModeling:1.0.0](work-product-component/VelocityModeling.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--VelocityModeling:1.0.0](work-product-component/VelocityModeling.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--VelocityModeling:1.0.0](work-product-component/VelocityModeling.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--VelocityModeling:1.1.0](work-product-component/VelocityModeling.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--VelocityModeling:1.1.0](work-product-component/VelocityModeling.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--VelocityModeling:1.1.0](work-product-component/VelocityModeling.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--VelocityModeling:1.1.0](work-product-component/VelocityModeling.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--VelocityModeling:1.1.0](work-product-component/VelocityModeling.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--VelocityModeling:1.1.0](work-product-component/VelocityModeling.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--VelocityModeling:1.1.0](work-product-component/VelocityModeling.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--VelocityModeling:1.2.0](work-product-component/VelocityModeling.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--VelocityModeling:1.2.0](work-product-component/VelocityModeling.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--VelocityModeling:1.2.0](work-product-component/VelocityModeling.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--VelocityModeling:1.2.0](work-product-component/VelocityModeling.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--VelocityModeling:1.2.0](work-product-component/VelocityModeling.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--VelocityModeling:1.2.0](work-product-component/VelocityModeling.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--VelocityModeling:1.2.0](work-product-component/VelocityModeling.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--VelocityModeling:1.2.0](work-product-component/VelocityModeling.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--VelocityModeling:1.3.0](work-product-component/VelocityModeling.1.3.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--VelocityModeling:1.3.0](work-product-component/VelocityModeling.1.3.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--VelocityModeling:1.3.0](work-product-component/VelocityModeling.1.3.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--VelocityModeling:1.3.0](work-product-component/VelocityModeling.1.3.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--VelocityModeling:1.3.0](work-product-component/VelocityModeling.1.3.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--VelocityModeling:1.3.0](work-product-component/VelocityModeling.1.3.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--VelocityModeling:1.3.0](work-product-component/VelocityModeling.1.3.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--VelocityModeling:1.3.0](work-product-component/VelocityModeling.1.3.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--VelocityModeling:1.4.0](work-product-component/VelocityModeling.1.4.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--VelocityModeling:1.4.0](work-product-component/VelocityModeling.1.4.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--VelocityModeling:1.4.0](work-product-component/VelocityModeling.1.4.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--VelocityModeling:1.4.0](work-product-component/VelocityModeling.1.4.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--VelocityModeling:1.4.0](work-product-component/VelocityModeling.1.4.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--VelocityModeling:1.4.0](work-product-component/VelocityModeling.1.4.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--VelocityModeling:1.4.0](work-product-component/VelocityModeling.1.4.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--VelocityModeling:1.4.0](work-product-component/VelocityModeling.1.4.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--VoidageGroupInterpretation:1.0.0](work-product-component/VoidageGroupInterpretation.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--VoidageGroupInterpretation:1.0.0](work-product-component/VoidageGroupInterpretation.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--VoidageGroupInterpretation:1.0.0](work-product-component/VoidageGroupInterpretation.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--VoidageGroupInterpretation:1.0.0](work-product-component/VoidageGroupInterpretation.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--VoidageGroupInterpretation:1.0.0](work-product-component/VoidageGroupInterpretation.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--VoidageGroupInterpretation:1.0.0](work-product-component/VoidageGroupInterpretation.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--VoidageGroupInterpretation:1.0.0](work-product-component/VoidageGroupInterpretation.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--VoidageGroupInterpretation:1.1.0](work-product-component/VoidageGroupInterpretation.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--VoidageGroupInterpretation:1.1.0](work-product-component/VoidageGroupInterpretation.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--VoidageGroupInterpretation:1.1.0](work-product-component/VoidageGroupInterpretation.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--VoidageGroupInterpretation:1.1.0](work-product-component/VoidageGroupInterpretation.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--VoidageGroupInterpretation:1.1.0](work-product-component/VoidageGroupInterpretation.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--VoidageGroupInterpretation:1.1.0](work-product-component/VoidageGroupInterpretation.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--VoidageGroupInterpretation:1.1.0](work-product-component/VoidageGroupInterpretation.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--VoidageGroupInterpretation:1.1.0](work-product-component/VoidageGroupInterpretation.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--VoidageGroupInterpretation:1.2.0](work-product-component/VoidageGroupInterpretation.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--VoidageGroupInterpretation:1.2.0](work-product-component/VoidageGroupInterpretation.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--VoidageGroupInterpretation:1.2.0](work-product-component/VoidageGroupInterpretation.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--VoidageGroupInterpretation:1.2.0](work-product-component/VoidageGroupInterpretation.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--VoidageGroupInterpretation:1.2.0](work-product-component/VoidageGroupInterpretation.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--VoidageGroupInterpretation:1.2.0](work-product-component/VoidageGroupInterpretation.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--VoidageGroupInterpretation:1.2.0](work-product-component/VoidageGroupInterpretation.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--VoidageGroupInterpretation:1.2.0](work-product-component/VoidageGroupInterpretation.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.0.0](work-product-component/WellboreIntervalSet.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.0.0](work-product-component/WellboreIntervalSet.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.0.0](work-product-component/WellboreIntervalSet.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.0.0](work-product-component/WellboreIntervalSet.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.0.0](work-product-component/WellboreIntervalSet.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.0.0](work-product-component/WellboreIntervalSet.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.0.0](work-product-component/WellboreIntervalSet.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.0.0](work-product-component/WellboreIntervalSet.1.0.0.md)|data.Intervals[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.0.0](work-product-component/WellboreIntervalSet.1.0.0.md)|data.IntervalProperties.KeyColumns[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.0.0](work-product-component/WellboreIntervalSet.1.0.0.md)|data.IntervalProperties.KeyColumns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.0.0](work-product-component/WellboreIntervalSet.1.0.0.md)|data.IntervalProperties.Columns[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.0.0](work-product-component/WellboreIntervalSet.1.0.0.md)|data.IntervalProperties.Columns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.0.0](work-product-component/WellboreIntervalSet.1.0.0.md)|data.IntervalProperties.ColumnValues[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.1.0](work-product-component/WellboreIntervalSet.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.1.0](work-product-component/WellboreIntervalSet.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.1.0](work-product-component/WellboreIntervalSet.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.1.0](work-product-component/WellboreIntervalSet.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.1.0](work-product-component/WellboreIntervalSet.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.1.0](work-product-component/WellboreIntervalSet.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.1.0](work-product-component/WellboreIntervalSet.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.1.0](work-product-component/WellboreIntervalSet.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.1.0](work-product-component/WellboreIntervalSet.1.1.0.md)|data.Intervals[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.1.0](work-product-component/WellboreIntervalSet.1.1.0.md)|data.IntervalProperties.KeyColumns[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.1.0](work-product-component/WellboreIntervalSet.1.1.0.md)|data.IntervalProperties.KeyColumns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.1.0](work-product-component/WellboreIntervalSet.1.1.0.md)|data.IntervalProperties.Columns[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.1.0](work-product-component/WellboreIntervalSet.1.1.0.md)|data.IntervalProperties.Columns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.1.0](work-product-component/WellboreIntervalSet.1.1.0.md)|data.IntervalProperties.ColumnValues[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.2.0](work-product-component/WellboreIntervalSet.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.2.0](work-product-component/WellboreIntervalSet.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.2.0](work-product-component/WellboreIntervalSet.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.2.0](work-product-component/WellboreIntervalSet.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.2.0](work-product-component/WellboreIntervalSet.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.2.0](work-product-component/WellboreIntervalSet.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.2.0](work-product-component/WellboreIntervalSet.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.2.0](work-product-component/WellboreIntervalSet.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.2.0](work-product-component/WellboreIntervalSet.1.2.0.md)|data.Intervals[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.2.0](work-product-component/WellboreIntervalSet.1.2.0.md)|data.IntervalProperties.KeyColumns[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.2.0](work-product-component/WellboreIntervalSet.1.2.0.md)|data.IntervalProperties.KeyColumns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.2.0](work-product-component/WellboreIntervalSet.1.2.0.md)|data.IntervalProperties.Columns[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.2.0](work-product-component/WellboreIntervalSet.1.2.0.md)|data.IntervalProperties.Columns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.2.0](work-product-component/WellboreIntervalSet.1.2.0.md)|data.IntervalProperties.ColumnValues[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.3.0](work-product-component/WellboreIntervalSet.1.3.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.3.0](work-product-component/WellboreIntervalSet.1.3.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.3.0](work-product-component/WellboreIntervalSet.1.3.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.3.0](work-product-component/WellboreIntervalSet.1.3.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.3.0](work-product-component/WellboreIntervalSet.1.3.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.3.0](work-product-component/WellboreIntervalSet.1.3.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.3.0](work-product-component/WellboreIntervalSet.1.3.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.3.0](work-product-component/WellboreIntervalSet.1.3.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.3.0](work-product-component/WellboreIntervalSet.1.3.0.md)|data.Intervals[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.3.0](work-product-component/WellboreIntervalSet.1.3.0.md)|data.IntervalProperties.KeyColumns[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.3.0](work-product-component/WellboreIntervalSet.1.3.0.md)|data.IntervalProperties.KeyColumns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.3.0](work-product-component/WellboreIntervalSet.1.3.0.md)|data.IntervalProperties.Columns[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.3.0](work-product-component/WellboreIntervalSet.1.3.0.md)|data.IntervalProperties.Columns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.3.0](work-product-component/WellboreIntervalSet.1.3.0.md)|data.IntervalProperties.ColumnValues[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.3.1](work-product-component/WellboreIntervalSet.1.3.1.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.3.1](work-product-component/WellboreIntervalSet.1.3.1.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.3.1](work-product-component/WellboreIntervalSet.1.3.1.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.3.1](work-product-component/WellboreIntervalSet.1.3.1.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.3.1](work-product-component/WellboreIntervalSet.1.3.1.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.3.1](work-product-component/WellboreIntervalSet.1.3.1.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.3.1](work-product-component/WellboreIntervalSet.1.3.1.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.3.1](work-product-component/WellboreIntervalSet.1.3.1.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.3.1](work-product-component/WellboreIntervalSet.1.3.1.md)|data.Intervals[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.3.1](work-product-component/WellboreIntervalSet.1.3.1.md)|data.IntervalProperties.KeyColumns[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.3.1](work-product-component/WellboreIntervalSet.1.3.1.md)|data.IntervalProperties.KeyColumns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.3.1](work-product-component/WellboreIntervalSet.1.3.1.md)|data.IntervalProperties.Columns[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.3.1](work-product-component/WellboreIntervalSet.1.3.1.md)|data.IntervalProperties.Columns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellboreIntervalSet:1.3.1](work-product-component/WellboreIntervalSet.1.3.1.md)|data.IntervalProperties.ColumnValues[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.0.0](work-product-component/WellboreMarkerSet.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.0.0](work-product-component/WellboreMarkerSet.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.0.0](work-product-component/WellboreMarkerSet.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.0.0](work-product-component/WellboreMarkerSet.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.0.0](work-product-component/WellboreMarkerSet.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.0.0](work-product-component/WellboreMarkerSet.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.0.0](work-product-component/WellboreMarkerSet.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.0.0](work-product-component/WellboreMarkerSet.1.0.0.md)|data.Markers[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.1.0](work-product-component/WellboreMarkerSet.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.1.0](work-product-component/WellboreMarkerSet.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.1.0](work-product-component/WellboreMarkerSet.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.1.0](work-product-component/WellboreMarkerSet.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.1.0](work-product-component/WellboreMarkerSet.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.1.0](work-product-component/WellboreMarkerSet.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.1.0](work-product-component/WellboreMarkerSet.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.1.0](work-product-component/WellboreMarkerSet.1.1.0.md)|data.AvailableMarkerProperties[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.1.0](work-product-component/WellboreMarkerSet.1.1.0.md)|data.Markers[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.2.0](work-product-component/WellboreMarkerSet.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.2.0](work-product-component/WellboreMarkerSet.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.2.0](work-product-component/WellboreMarkerSet.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.2.0](work-product-component/WellboreMarkerSet.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.2.0](work-product-component/WellboreMarkerSet.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.2.0](work-product-component/WellboreMarkerSet.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.2.0](work-product-component/WellboreMarkerSet.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.2.0](work-product-component/WellboreMarkerSet.1.2.0.md)|data.AvailableMarkerProperties[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.2.0](work-product-component/WellboreMarkerSet.1.2.0.md)|data.Markers[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.2.1](work-product-component/WellboreMarkerSet.1.2.1.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.2.1](work-product-component/WellboreMarkerSet.1.2.1.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.2.1](work-product-component/WellboreMarkerSet.1.2.1.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.2.1](work-product-component/WellboreMarkerSet.1.2.1.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.2.1](work-product-component/WellboreMarkerSet.1.2.1.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.2.1](work-product-component/WellboreMarkerSet.1.2.1.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.2.1](work-product-component/WellboreMarkerSet.1.2.1.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.2.1](work-product-component/WellboreMarkerSet.1.2.1.md)|data.AvailableMarkerProperties[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.2.1](work-product-component/WellboreMarkerSet.1.2.1.md)|data.Markers[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.3.0](work-product-component/WellboreMarkerSet.1.3.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.3.0](work-product-component/WellboreMarkerSet.1.3.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.3.0](work-product-component/WellboreMarkerSet.1.3.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.3.0](work-product-component/WellboreMarkerSet.1.3.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.3.0](work-product-component/WellboreMarkerSet.1.3.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.3.0](work-product-component/WellboreMarkerSet.1.3.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.3.0](work-product-component/WellboreMarkerSet.1.3.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.3.0](work-product-component/WellboreMarkerSet.1.3.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.3.0](work-product-component/WellboreMarkerSet.1.3.0.md)|data.AvailableMarkerProperties[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.3.0](work-product-component/WellboreMarkerSet.1.3.0.md)|data.Markers[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.4.0](work-product-component/WellboreMarkerSet.1.4.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.4.0](work-product-component/WellboreMarkerSet.1.4.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.4.0](work-product-component/WellboreMarkerSet.1.4.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.4.0](work-product-component/WellboreMarkerSet.1.4.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.4.0](work-product-component/WellboreMarkerSet.1.4.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.4.0](work-product-component/WellboreMarkerSet.1.4.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.4.0](work-product-component/WellboreMarkerSet.1.4.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.4.0](work-product-component/WellboreMarkerSet.1.4.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.4.0](work-product-component/WellboreMarkerSet.1.4.0.md)|data.AvailableMarkerProperties[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.4.0](work-product-component/WellboreMarkerSet.1.4.0.md)|data.Markers[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.5.0](work-product-component/WellboreMarkerSet.1.5.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.5.0](work-product-component/WellboreMarkerSet.1.5.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.5.0](work-product-component/WellboreMarkerSet.1.5.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.5.0](work-product-component/WellboreMarkerSet.1.5.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.5.0](work-product-component/WellboreMarkerSet.1.5.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.5.0](work-product-component/WellboreMarkerSet.1.5.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.5.0](work-product-component/WellboreMarkerSet.1.5.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.5.0](work-product-component/WellboreMarkerSet.1.5.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.5.0](work-product-component/WellboreMarkerSet.1.5.0.md)|data.AvailableMarkerProperties[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.5.0](work-product-component/WellboreMarkerSet.1.5.0.md)|data.Markers[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.5.0](work-product-component/WellboreMarkerSet.1.5.0.md)|data.MarkerProperties.KeyColumns[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.5.0](work-product-component/WellboreMarkerSet.1.5.0.md)|data.MarkerProperties.KeyColumns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.5.0](work-product-component/WellboreMarkerSet.1.5.0.md)|data.MarkerProperties.Columns[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.5.0](work-product-component/WellboreMarkerSet.1.5.0.md)|data.MarkerProperties.Columns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.5.0](work-product-component/WellboreMarkerSet.1.5.0.md)|data.MarkerProperties.ColumnValues[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.5.1](work-product-component/WellboreMarkerSet.1.5.1.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.5.1](work-product-component/WellboreMarkerSet.1.5.1.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.5.1](work-product-component/WellboreMarkerSet.1.5.1.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.5.1](work-product-component/WellboreMarkerSet.1.5.1.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.5.1](work-product-component/WellboreMarkerSet.1.5.1.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.5.1](work-product-component/WellboreMarkerSet.1.5.1.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.5.1](work-product-component/WellboreMarkerSet.1.5.1.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.5.1](work-product-component/WellboreMarkerSet.1.5.1.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.5.1](work-product-component/WellboreMarkerSet.1.5.1.md)|data.AvailableMarkerProperties[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.5.1](work-product-component/WellboreMarkerSet.1.5.1.md)|data.Markers[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.5.1](work-product-component/WellboreMarkerSet.1.5.1.md)|data.MarkerProperties.KeyColumns[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.5.1](work-product-component/WellboreMarkerSet.1.5.1.md)|data.MarkerProperties.KeyColumns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.5.1](work-product-component/WellboreMarkerSet.1.5.1.md)|data.MarkerProperties.Columns[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.5.1](work-product-component/WellboreMarkerSet.1.5.1.md)|data.MarkerProperties.Columns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.5.1](work-product-component/WellboreMarkerSet.1.5.1.md)|data.MarkerProperties.ColumnValues[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellboreTrajectory:1.0.0](work-product-component/WellboreTrajectory.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreTrajectory:1.0.0](work-product-component/WellboreTrajectory.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreTrajectory:1.0.0](work-product-component/WellboreTrajectory.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellboreTrajectory:1.0.0](work-product-component/WellboreTrajectory.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreTrajectory:1.0.0](work-product-component/WellboreTrajectory.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreTrajectory:1.0.0](work-product-component/WellboreTrajectory.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreTrajectory:1.0.0](work-product-component/WellboreTrajectory.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreTrajectory:1.1.0](work-product-component/WellboreTrajectory.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreTrajectory:1.1.0](work-product-component/WellboreTrajectory.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreTrajectory:1.1.0](work-product-component/WellboreTrajectory.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellboreTrajectory:1.1.0](work-product-component/WellboreTrajectory.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreTrajectory:1.1.0](work-product-component/WellboreTrajectory.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreTrajectory:1.1.0](work-product-component/WellboreTrajectory.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreTrajectory:1.1.0](work-product-component/WellboreTrajectory.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreTrajectory:1.1.0](work-product-component/WellboreTrajectory.1.1.0.md)|data.AvailableTrajectoryStationProperties[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreTrajectory:1.2.0](work-product-component/WellboreTrajectory.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreTrajectory:1.2.0](work-product-component/WellboreTrajectory.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreTrajectory:1.2.0](work-product-component/WellboreTrajectory.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellboreTrajectory:1.2.0](work-product-component/WellboreTrajectory.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreTrajectory:1.2.0](work-product-component/WellboreTrajectory.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreTrajectory:1.2.0](work-product-component/WellboreTrajectory.1.2.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreTrajectory:1.2.0](work-product-component/WellboreTrajectory.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreTrajectory:1.2.0](work-product-component/WellboreTrajectory.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreTrajectory:1.2.0](work-product-component/WellboreTrajectory.1.2.0.md)|data.AvailableTrajectoryStationProperties[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreTrajectory:1.3.0](work-product-component/WellboreTrajectory.1.3.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreTrajectory:1.3.0](work-product-component/WellboreTrajectory.1.3.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreTrajectory:1.3.0](work-product-component/WellboreTrajectory.1.3.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreTrajectory:1.3.0](work-product-component/WellboreTrajectory.1.3.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreTrajectory:1.3.0](work-product-component/WellboreTrajectory.1.3.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreTrajectory:1.3.0](work-product-component/WellboreTrajectory.1.3.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreTrajectory:1.3.0](work-product-component/WellboreTrajectory.1.3.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreTrajectory:1.3.0](work-product-component/WellboreTrajectory.1.3.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreTrajectory:1.3.0](work-product-component/WellboreTrajectory.1.3.0.md)|data.AvailableTrajectoryStationProperties[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreTrajectory:1.4.0](work-product-component/WellboreTrajectory.1.4.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreTrajectory:1.4.0](work-product-component/WellboreTrajectory.1.4.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreTrajectory:1.4.0](work-product-component/WellboreTrajectory.1.4.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreTrajectory:1.4.0](work-product-component/WellboreTrajectory.1.4.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreTrajectory:1.4.0](work-product-component/WellboreTrajectory.1.4.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreTrajectory:1.4.0](work-product-component/WellboreTrajectory.1.4.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreTrajectory:1.4.0](work-product-component/WellboreTrajectory.1.4.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellboreTrajectory:1.4.0](work-product-component/WellboreTrajectory.1.4.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellboreTrajectory:1.4.0](work-product-component/WellboreTrajectory.1.4.0.md)|data.AvailableTrajectoryStationProperties[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellFluidsReport:2.0.0](work-product-component/WellFluidsReport.2.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellFluidsReport:2.0.0](work-product-component/WellFluidsReport.2.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellFluidsReport:2.0.0](work-product-component/WellFluidsReport.2.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellFluidsReport:2.0.0](work-product-component/WellFluidsReport.2.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellFluidsReport:2.0.0](work-product-component/WellFluidsReport.2.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellFluidsReport:2.0.0](work-product-component/WellFluidsReport.2.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellFluidsReport:2.0.0](work-product-component/WellFluidsReport.2.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellFluidsReport:2.0.0](work-product-component/WellFluidsReport.2.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellFluidsReport:2.0.0](work-product-component/WellFluidsReport.2.0.0.md)|data.Fluid[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellFluidsReport:2.0.0](work-product-component/WellFluidsReport.2.0.0.md)|data.Fluid[].Rheometer[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellFluidsReport:2.0.0](work-product-component/WellFluidsReport.2.0.0.md)|data.Fluid[].Rheometer[].RheometerViscosities[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellLog:1.0.0](work-product-component/WellLog.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellLog:1.0.0](work-product-component/WellLog.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellLog:1.0.0](work-product-component/WellLog.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellLog:1.0.0](work-product-component/WellLog.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellLog:1.0.0](work-product-component/WellLog.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellLog:1.0.0](work-product-component/WellLog.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellLog:1.0.0](work-product-component/WellLog.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellLog:1.0.0](work-product-component/WellLog.1.0.0.md)|data.Curves[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellLog:1.1.0](work-product-component/WellLog.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellLog:1.1.0](work-product-component/WellLog.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellLog:1.1.0](work-product-component/WellLog.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellLog:1.1.0](work-product-component/WellLog.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellLog:1.1.0](work-product-component/WellLog.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellLog:1.1.0](work-product-component/WellLog.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellLog:1.1.0](work-product-component/WellLog.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellLog:1.1.0](work-product-component/WellLog.1.1.0.md)|data.Curves[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellLog:1.2.0](work-product-component/WellLog.1.2.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellLog:1.2.0](work-product-component/WellLog.1.2.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellLog:1.2.0](work-product-component/WellLog.1.2.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellLog:1.2.0](work-product-component/WellLog.1.2.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellLog:1.2.0](work-product-component/WellLog.1.2.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellLog:1.2.0](work-product-component/WellLog.1.2.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellLog:1.2.0](work-product-component/WellLog.1.2.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellLog:1.2.0](work-product-component/WellLog.1.2.0.md)|data.Curves[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellLog:1.3.0](work-product-component/WellLog.1.3.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellLog:1.3.0](work-product-component/WellLog.1.3.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellLog:1.3.0](work-product-component/WellLog.1.3.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellLog:1.3.0](work-product-component/WellLog.1.3.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellLog:1.3.0](work-product-component/WellLog.1.3.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellLog:1.3.0](work-product-component/WellLog.1.3.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellLog:1.3.0](work-product-component/WellLog.1.3.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellLog:1.3.0](work-product-component/WellLog.1.3.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellLog:1.3.0](work-product-component/WellLog.1.3.0.md)|data.Curves[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellLog:1.4.0](work-product-component/WellLog.1.4.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellLog:1.4.0](work-product-component/WellLog.1.4.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellLog:1.4.0](work-product-component/WellLog.1.4.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellLog:1.4.0](work-product-component/WellLog.1.4.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellLog:1.4.0](work-product-component/WellLog.1.4.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellLog:1.4.0](work-product-component/WellLog.1.4.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellLog:1.4.0](work-product-component/WellLog.1.4.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellLog:1.4.0](work-product-component/WellLog.1.4.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellLog:1.4.0](work-product-component/WellLog.1.4.0.md)|data.Curves[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellLog:1.5.0](work-product-component/WellLog.1.5.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellLog:1.5.0](work-product-component/WellLog.1.5.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellLog:1.5.0](work-product-component/WellLog.1.5.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellLog:1.5.0](work-product-component/WellLog.1.5.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellLog:1.5.0](work-product-component/WellLog.1.5.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellLog:1.5.0](work-product-component/WellLog.1.5.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellLog:1.5.0](work-product-component/WellLog.1.5.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellLog:1.5.0](work-product-component/WellLog.1.5.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellLog:1.5.0](work-product-component/WellLog.1.5.0.md)|data.Curves[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellLog:1.5.0](work-product-component/WellLog.1.5.0.md)|data.Remarks[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellMAASP:1.0.0](work-product-component/WellMAASP.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellMAASP:1.0.0](work-product-component/WellMAASP.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellMAASP:1.0.0](work-product-component/WellMAASP.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellMAASP:1.0.0](work-product-component/WellMAASP.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellMAASP:1.0.0](work-product-component/WellMAASP.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellMAASP:1.0.0](work-product-component/WellMAASP.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellMAASP:1.0.0](work-product-component/WellMAASP.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellMAASP:1.0.0](work-product-component/WellMAASP.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellMAASP:1.0.0](work-product-component/WellMAASP.1.0.0.md)|data.Remarks[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellOperationsReport:2.0.0](work-product-component/WellOperationsReport.2.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellOperationsReport:2.0.0](work-product-component/WellOperationsReport.2.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellOperationsReport:2.0.0](work-product-component/WellOperationsReport.2.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellOperationsReport:2.0.0](work-product-component/WellOperationsReport.2.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellOperationsReport:2.0.0](work-product-component/WellOperationsReport.2.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellOperationsReport:2.0.0](work-product-component/WellOperationsReport.2.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellOperationsReport:2.0.0](work-product-component/WellOperationsReport.2.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellOperationsReport:2.0.0](work-product-component/WellOperationsReport.2.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellOperationsReport:2.0.0](work-product-component/WellOperationsReport.2.0.0.md)|data.BitRecord[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellOperationsReport:2.0.0](work-product-component/WellOperationsReport.2.0.0.md)|data.OperationsActivity[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellOperationsReport:2.0.0](work-product-component/WellOperationsReport.2.0.0.md)|data.OperationsActivity[].ProprietaryActivityCode[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellOperationsReport:2.0.0](work-product-component/WellOperationsReport.2.0.0.md)|data.WellboreAlias[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellOperationsReport:2.0.0](work-product-component/WellOperationsReport.2.0.0.md)|data.StatusInfo[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellOperationsReport:2.0.0](work-product-component/WellOperationsReport.2.0.0.md)|data.TimedComments[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellOperationsReport:2.0.0](work-product-component/WellOperationsReport.2.0.0.md)|data.Weather[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellOperationsReport:2.0.0](work-product-component/WellOperationsReport.2.0.0.md)|data.Personnel[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellOperationsReport:2.0.0](work-product-component/WellOperationsReport.2.0.0.md)|data.PumpOp[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellOperationsReport:2.0.0](work-product-component/WellOperationsReport.2.0.0.md)|data.MudVolume[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellOperationsReport:2.0.0](work-product-component/WellOperationsReport.2.0.0.md)|data.Inventory[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellOperationsReport:2.0.0](work-product-component/WellOperationsReport.2.0.0.md)|data.Cost[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellOperationsReport:2.0.0](work-product-component/WellOperationsReport.2.0.0.md)|data.HSE[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellOperationsReport:2.0.0](work-product-component/WellOperationsReport.2.0.0.md)|data.Incident[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellOperationsReport:2.0.0](work-product-component/WellOperationsReport.2.0.0.md)|data.MudLosses[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellOperationsReport:2.0.0](work-product-component/WellOperationsReport.2.0.0.md)|data.JobContact[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellOperationsReport:2.0.0](work-product-component/WellOperationsReport.2.0.0.md)|data.GasReading[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellOperationsReport:2.1.0](work-product-component/WellOperationsReport.2.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellOperationsReport:2.1.0](work-product-component/WellOperationsReport.2.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellOperationsReport:2.1.0](work-product-component/WellOperationsReport.2.1.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellOperationsReport:2.1.0](work-product-component/WellOperationsReport.2.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellOperationsReport:2.1.0](work-product-component/WellOperationsReport.2.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellOperationsReport:2.1.0](work-product-component/WellOperationsReport.2.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellOperationsReport:2.1.0](work-product-component/WellOperationsReport.2.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellOperationsReport:2.1.0](work-product-component/WellOperationsReport.2.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellOperationsReport:2.1.0](work-product-component/WellOperationsReport.2.1.0.md)|data.BitRecord[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellOperationsReport:2.1.0](work-product-component/WellOperationsReport.2.1.0.md)|data.OperationsActivity[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellOperationsReport:2.1.0](work-product-component/WellOperationsReport.2.1.0.md)|data.OperationsActivity[].ProprietaryActivityCode[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellOperationsReport:2.1.0](work-product-component/WellOperationsReport.2.1.0.md)|data.WellboreAlias[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellOperationsReport:2.1.0](work-product-component/WellOperationsReport.2.1.0.md)|data.StatusInfo[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellOperationsReport:2.1.0](work-product-component/WellOperationsReport.2.1.0.md)|data.TimedComments[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellOperationsReport:2.1.0](work-product-component/WellOperationsReport.2.1.0.md)|data.Weather[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellOperationsReport:2.1.0](work-product-component/WellOperationsReport.2.1.0.md)|data.Personnel[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellOperationsReport:2.1.0](work-product-component/WellOperationsReport.2.1.0.md)|data.PumpOp[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellOperationsReport:2.1.0](work-product-component/WellOperationsReport.2.1.0.md)|data.MudVolume[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellOperationsReport:2.1.0](work-product-component/WellOperationsReport.2.1.0.md)|data.Inventory[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellOperationsReport:2.1.0](work-product-component/WellOperationsReport.2.1.0.md)|data.Cost[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellOperationsReport:2.1.0](work-product-component/WellOperationsReport.2.1.0.md)|data.HSE[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellOperationsReport:2.1.0](work-product-component/WellOperationsReport.2.1.0.md)|data.Incident[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellOperationsReport:2.1.0](work-product-component/WellOperationsReport.2.1.0.md)|data.MudLosses[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellOperationsReport:2.1.0](work-product-component/WellOperationsReport.2.1.0.md)|data.JobContact[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellOperationsReport:2.1.0](work-product-component/WellOperationsReport.2.1.0.md)|data.GasReading[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellOpsNonProductiveTime:1.0.0](work-product-component/WellOpsNonProductiveTime.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellOpsNonProductiveTime:1.0.0](work-product-component/WellOpsNonProductiveTime.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellOpsNonProductiveTime:1.0.0](work-product-component/WellOpsNonProductiveTime.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellOpsNonProductiveTime:1.0.0](work-product-component/WellOpsNonProductiveTime.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellOpsNonProductiveTime:1.0.0](work-product-component/WellOpsNonProductiveTime.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellOpsNonProductiveTime:1.0.0](work-product-component/WellOpsNonProductiveTime.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellOpsNonProductiveTime:1.0.0](work-product-component/WellOpsNonProductiveTime.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellOpsNonProductiveTime:1.0.0](work-product-component/WellOpsNonProductiveTime.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellOpsNonProductiveTime:1.0.0](work-product-component/WellOpsNonProductiveTime.1.0.0.md)|data.InvestigationStatus[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellOpsNonProductiveTime:1.0.0](work-product-component/WellOpsNonProductiveTime.1.0.0.md)|data.NPTActions[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellPressureTestInterpretation:1.0.0](work-product-component/WellPressureTestInterpretation.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellPressureTestInterpretation:1.0.0](work-product-component/WellPressureTestInterpretation.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellPressureTestInterpretation:1.0.0](work-product-component/WellPressureTestInterpretation.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellPressureTestInterpretation:1.0.0](work-product-component/WellPressureTestInterpretation.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellPressureTestInterpretation:1.0.0](work-product-component/WellPressureTestInterpretation.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellPressureTestInterpretation:1.0.0](work-product-component/WellPressureTestInterpretation.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellPressureTestInterpretation:1.0.0](work-product-component/WellPressureTestInterpretation.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellPressureTestInterpretation:1.0.0](work-product-component/WellPressureTestInterpretation.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellPressureTestInterpretation:1.0.0](work-product-component/WellPressureTestInterpretation.1.0.0.md)|data.InterpretationAnalysts[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellPressureTestInterpretation:1.0.0](work-product-component/WellPressureTestInterpretation.1.0.0.md)|data.Remarks[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellPressureTestInterpretation:1.0.0](work-product-component/WellPressureTestInterpretation.1.0.0.md)|data.InterpretationResults[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellPressureTestInterpretation:1.0.0](work-product-component/WellPressureTestInterpretation.1.0.0.md)|data.InterpretationResults[].InterpretationInput.PressureGradients[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellPressureTestInterpretation:1.0.0](work-product-component/WellPressureTestInterpretation.1.0.0.md)|data.InterpretationResults[].InterpretationInput.PressureGradients[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellPressureTestInterpretation:1.0.0](work-product-component/WellPressureTestInterpretation.1.0.0.md)|data.InterpretationResults[].InterpretationInput.Parameters[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellPressureTestInterpretation:1.0.0](work-product-component/WellPressureTestInterpretation.1.0.0.md)|data.InterpretationResults[].InterpretationInput.Parameters[].Keys[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellPressureTestInterpretation:1.0.0](work-product-component/WellPressureTestInterpretation.1.0.0.md)|data.InterpretationResults[].InterpretationInput.Remarks[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellPressureTestInterpretation:1.0.0](work-product-component/WellPressureTestInterpretation.1.0.0.md)|data.InterpretationResults[].AppliedPressureCorrections[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellPressureTestInterpretation:1.0.0](work-product-component/WellPressureTestInterpretation.1.0.0.md)|data.InterpretationResults[].AppliedPressureCorrections[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellPressureTestInterpretation:1.0.0](work-product-component/WellPressureTestInterpretation.1.0.0.md)|data.InterpretationResults[].Remarks[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellPressureTestInterpretation:1.0.0](work-product-component/WellPressureTestInterpretation.1.0.0.md)|data.InterpretationResultProperties.KeyColumns[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellPressureTestInterpretation:1.0.0](work-product-component/WellPressureTestInterpretation.1.0.0.md)|data.InterpretationResultProperties.KeyColumns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellPressureTestInterpretation:1.0.0](work-product-component/WellPressureTestInterpretation.1.0.0.md)|data.InterpretationResultProperties.Columns[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellPressureTestInterpretation:1.0.0](work-product-component/WellPressureTestInterpretation.1.0.0.md)|data.InterpretationResultProperties.Columns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellPressureTestInterpretation:1.0.0](work-product-component/WellPressureTestInterpretation.1.0.0.md)|data.InterpretationResultProperties.ColumnValues[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellPressureTestRawMeasurement:1.0.0](work-product-component/WellPressureTestRawMeasurement.1.0.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellPressureTestRawMeasurement:1.0.0](work-product-component/WellPressureTestRawMeasurement.1.0.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellPressureTestRawMeasurement:1.0.0](work-product-component/WellPressureTestRawMeasurement.1.0.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellPressureTestRawMeasurement:1.0.0](work-product-component/WellPressureTestRawMeasurement.1.0.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellPressureTestRawMeasurement:1.0.0](work-product-component/WellPressureTestRawMeasurement.1.0.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellPressureTestRawMeasurement:1.0.0](work-product-component/WellPressureTestRawMeasurement.1.0.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellPressureTestRawMeasurement:1.0.0](work-product-component/WellPressureTestRawMeasurement.1.0.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellPressureTestRawMeasurement:1.0.0](work-product-component/WellPressureTestRawMeasurement.1.0.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellPressureTestRawMeasurement:1.0.0](work-product-component/WellPressureTestRawMeasurement.1.0.0.md)|data.Measurements[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellPressureTestRawMeasurement:1.0.0](work-product-component/WellPressureTestRawMeasurement.1.0.0.md)|data.Measurements[].PreTests[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellPressureTestRawMeasurement:1.0.0](work-product-component/WellPressureTestRawMeasurement.1.0.0.md)|data.Curves[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellPressureTestRawMeasurement:1.1.0](work-product-component/WellPressureTestRawMeasurement.1.1.0.md)|data.Artefacts[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellPressureTestRawMeasurement:1.1.0](work-product-component/WellPressureTestRawMeasurement.1.1.0.md)|data.TechnicalAssurances[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellPressureTestRawMeasurement:1.1.0](work-product-component/WellPressureTestRawMeasurement.1.1.0.md)|data.TechnicalAssurances[].Reviewers[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellPressureTestRawMeasurement:1.1.0](work-product-component/WellPressureTestRawMeasurement.1.1.0.md)|data.TechnicalAssurances[].AcceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellPressureTestRawMeasurement:1.1.0](work-product-component/WellPressureTestRawMeasurement.1.1.0.md)|data.TechnicalAssurances[].UnacceptableUsage[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellPressureTestRawMeasurement:1.1.0](work-product-component/WellPressureTestRawMeasurement.1.1.0.md)|data.NameAliases[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellPressureTestRawMeasurement:1.1.0](work-product-component/WellPressureTestRawMeasurement.1.1.0.md)|data.GeoContexts[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellPressureTestRawMeasurement:1.1.0](work-product-component/WellPressureTestRawMeasurement.1.1.0.md)|data.LineageAssertions[]|flattened|-|
|&rarr; [osdu:wks:work-product-component--WellPressureTestRawMeasurement:1.1.0](work-product-component/WellPressureTestRawMeasurement.1.1.0.md)|data.Measurements[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellPressureTestRawMeasurement:1.1.0](work-product-component/WellPressureTestRawMeasurement.1.1.0.md)|data.Measurements[].PreTests[]|nested|Deprecated|
|&rarr; [osdu:wks:work-product-component--WellPressureTestRawMeasurement:1.1.0](work-product-component/WellPressureTestRawMeasurement.1.1.0.md)|data.Measurements[].MeasurementPeriods[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellPressureTestRawMeasurement:1.1.0](work-product-component/WellPressureTestRawMeasurement.1.1.0.md)|data.Measurements[].MeasurementPeriods[].MeasurementPeriodMeasurements.KeyColumns[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellPressureTestRawMeasurement:1.1.0](work-product-component/WellPressureTestRawMeasurement.1.1.0.md)|data.Measurements[].MeasurementPeriods[].MeasurementPeriodMeasurements.KeyColumns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellPressureTestRawMeasurement:1.1.0](work-product-component/WellPressureTestRawMeasurement.1.1.0.md)|data.Measurements[].MeasurementPeriods[].MeasurementPeriodMeasurements.Columns[]|nested|-|
|&rarr; [osdu:wks:work-product-component--WellPressureTestRawMeasurement:1.1.0](work-product-component/WellPressureTestRawMeasurement.1.1.0.md)|data.Measurements[].MeasurementPeriods[].MeasurementPeriodMeasurements.Columns[].FacetIDs[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellPressureTestRawMeasurement:1.1.0](work-product-component/WellPressureTestRawMeasurement.1.1.0.md)|data.Measurements[].MeasurementPeriods[].MeasurementPeriodMeasurements.ColumnValues[]|object (default)|-|
|&rarr; [osdu:wks:work-product-component--WellPressureTestRawMeasurement:1.1.0](work-product-component/WellPressureTestRawMeasurement.1.1.0.md)|data.Curves[]|nested|-|

[Back to TOC](#TOC)