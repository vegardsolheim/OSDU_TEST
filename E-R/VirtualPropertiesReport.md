### Table of Contents
 
[[_TOC_]]
 
# List of Default Priorities for Spatial Location Properties
The tables below list entity types with spatial location information - and the suggested default priority order for selection, e.g., in a spatial indexer.


## master-data
|Kind|data.VirtualProperties.DefaultLocation<br>(Priority List)|Comment|data.VirtualProperties.DefaultName<br>(Priority List)|
|----|----|----|----|
|&rarr; [osdu:wks:master-data--ActivityTemplate:1.0.0](master-data/ActivityTemplate.1.0.0.md) |  data.SpatialLocation | Schema Controlled Order | data.Name|
|&rarr; [osdu:wks:master-data--ActivityTemplateArc:1.0.0](master-data/ActivityTemplateArc.1.0.0.md) |  data.SpatialLocation | Schema Controlled Order | data.Name|
|&rarr; [osdu:wks:master-data--Agreement:1.0.0](master-data/Agreement.1.0.0.md) |  data.SpatialLocation | Schema Controlled Order | data.AgreementName|
|&rarr; [osdu:wks:master-data--Basin:1.0.0](master-data/Basin.1.0.0.md) |  data.SpatialLocation | Schema Controlled Order | data.BasinName|
|&rarr; [osdu:wks:master-data--Field:1.0.0](master-data/Field.1.0.0.md) |  data.SpatialLocation | Schema Controlled Order | data.FieldName|
|&rarr; [osdu:wks:master-data--GeoPoliticalEntity:1.0.0](master-data/GeoPoliticalEntity.1.0.0.md) |  data.SpatialLocation | Schema Controlled Order | data.GeoPoliticalEntityName|
|&rarr; [osdu:wks:master-data--Organisation:1.0.0](master-data/Organisation.1.0.0.md) |  data.SpatialLocation | Schema Controlled Order | data.OrganisationName|
|&rarr; [osdu:wks:master-data--Play:1.0.0](master-data/Play.1.0.0.md) |  data.SpatialLocation | Schema Controlled Order | data.PlayName|
|&rarr; [osdu:wks:master-data--Prospect:1.0.0](master-data/Prospect.1.0.0.md) |  data.SpatialLocation | Schema Controlled Order | data.ProspectName|
|&rarr; [osdu:wks:master-data--Seismic2DInterpretationSet:1.0.0](master-data/Seismic2DInterpretationSet.1.0.0.md) |  data.SpatialLocation | Schema Controlled Order | data.ProjectName|
|&rarr; [osdu:wks:master-data--Seismic3DInterpretationSet:1.0.0](master-data/Seismic3DInterpretationSet.1.0.0.md) |  data.SpatialLocation | Schema Controlled Order | data.ProjectName|
|&rarr; [osdu:wks:master-data--SeismicAcquisitionSurvey:1.0.0](master-data/SeismicAcquisitionSurvey.1.0.0.md) |  data.SpatialLocation | Schema Controlled Order | data.ProjectName|
|&rarr; [osdu:wks:master-data--SeismicProcessingProject:1.0.0](master-data/SeismicProcessingProject.1.0.0.md) |  data.SpatialLocation | Schema Controlled Order | data.ProjectName|
|&rarr; [osdu:wks:master-data--Well:1.0.0](master-data/Well.1.0.0.md) |  data.SpatialLocation | Schema Controlled Order | data.FacilityName|
|&rarr; [osdu:wks:master-data--Wellbore:1.0.0](master-data/Wellbore.1.0.0.md) | 1: data.ProjectedBottomHoleLocation<br>2: data.GeographicBottomHoleLocation<br>3: data.SpatialLocation | Schema Controlled Order | data.FacilityName|


## work-product
|Kind|data.VirtualProperties.DefaultLocation<br>(Priority List)|Comment|data.VirtualProperties.DefaultName<br>(Priority List)|
|----|----|----|----|
|&rarr; [osdu:wks:work-product--GenericWorkProduct:1.0.0](manifest/GenericWorkProduct.1.0.0.md) | 1: data.SpatialArea<br>2: data.SpatialPoint | Schema Controlled Order | data.Name|
|&rarr; [osdu:wks:work-product--WorkProduct:1.0.0](work-product/WorkProduct.1.0.0.md) | 1: data.SpatialArea<br>2: data.SpatialPoint | Schema Controlled Order | data.Name|


## work-product-component
|Kind|data.VirtualProperties.DefaultLocation<br>(Priority List)|Comment|data.VirtualProperties.DefaultName<br>(Priority List)|
|----|----|----|----|
|&rarr; [osdu:wks:work-product-component--Activity:1.0.0](work-product-component/Activity.1.0.0.md) | 1: data.SpatialArea<br>2: data.SpatialPoint | Schema Controlled Order | data.Name|
|&rarr; [osdu:wks:work-product-component--DataQuality:1.0.0](work-product-component/DataQuality.1.0.0.md) | 1: data.SpatialArea<br>2: data.SpatialPoint | Schema Controlled Order | data.Name|
|&rarr; [osdu:wks:work-product-component--Document:1.0.0](work-product-component/Document.1.0.0.md) | 1: data.SpatialArea<br>2: data.SpatialPoint | Schema Controlled Order | data.Name|
|&rarr; [osdu:wks:work-product-component--FaultSystem:1.0.0](work-product-component/FaultSystem.1.0.0.md) | 1: data.SpatialArea<br>2: data.SpatialPoint | Schema Controlled Order | data.Name|
|&rarr; [osdu:wks:work-product-component--NotionalSeismicLine:1.0.0](work-product-component/NotionalSeismicLine.1.0.0.md) | 1: data.SpatialArea<br>2: data.SpatialPoint | Schema Controlled Order | data.Name|
|&rarr; [osdu:wks:work-product-component--PPFGDataset:1.0.0](work-product-component/PPFGDataset.1.0.0.md) | 1: data.SpatialArea<br>2: data.SpatialPoint | Schema Controlled Order | data.Name|
|&rarr; [osdu:wks:work-product-component--PersistedCollection:1.0.0](work-product-component/PersistedCollection.1.0.0.md) | 1: data.SpatialArea<br>2: data.SpatialPoint | Schema Controlled Order | data.Name|
|&rarr; [osdu:wks:work-product-component--SeismicBinGrid:1.0.0](work-product-component/SeismicBinGrid.1.0.0.md) | 1: data.SpatialArea<br>2: data.ABCDBinGridSpatialLocation<br>3: data.SpatialPoint | Schema Controlled Order | data.Name|
|&rarr; [osdu:wks:work-product-component--SeismicHorizon:1.0.0](work-product-component/SeismicHorizon.1.0.0.md) | 1: data.SpatialArea<br>2: data.SpatialPoint | Schema Controlled Order | data.Name|
|&rarr; [osdu:wks:work-product-component--SeismicLineGeometry:1.0.0](work-product-component/SeismicLineGeometry.1.0.0.md) | 1: data.SpatialArea<br>2: data.SpatialPoint<br>3: data.FirstLocation<br>4: data.LastLocation | Schema Controlled Order | data.Name|
|&rarr; [osdu:wks:work-product-component--SeismicTraceData:1.0.0](work-product-component/SeismicTraceData.1.0.0.md) | 1: data.LiveTraceOutline<br>2: data.SpatialArea<br>3: data.SpatialPoint | Schema Controlled Order | data.Name|
|&rarr; [osdu:wks:work-product-component--TubularAssembly:1.0.0](work-product-component/TubularAssembly.1.0.0.md) | 1: data.SpatialArea<br>2: data.SpatialPoint | Schema Controlled Order | data.Name|
|&rarr; [osdu:wks:work-product-component--TubularComponent:1.0.0](work-product-component/TubularComponent.1.0.0.md) | 1: data.SpatialArea<br>2: data.SpatialPoint | Schema Controlled Order | data.Name|
|&rarr; [osdu:wks:work-product-component--TubularUmbilical:1.0.0](work-product-component/TubularUmbilical.1.0.0.md) | 1: data.SpatialArea<br>2: data.SpatialPoint | Schema Controlled Order | data.Name|
|&rarr; [osdu:wks:work-product-component--VelocityModeling:1.0.0](work-product-component/VelocityModeling.1.0.0.md) | 1: data.SpatialArea<br>2: data.SpatialPoint | Schema Controlled Order | data.Name|
|&rarr; [osdu:wks:work-product-component--WellLog:1.0.0](work-product-component/WellLog.1.0.0.md) | 1: data.SpatialArea<br>2: data.SpatialPoint | Schema Controlled Order | data.Name|
|&rarr; [osdu:wks:work-product-component--WellLog:1.1.0](work-product-component/WellLog.1.1.0.md) | 1: data.SpatialArea<br>2: data.SpatialPoint | Schema Controlled Order | data.Name|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.0.0](work-product-component/WellboreMarkerSet.1.0.0.md) | 1: data.SpatialArea<br>2: data.SpatialPoint | Schema Controlled Order | data.Name|
|&rarr; [osdu:wks:work-product-component--WellboreMarkerSet:1.1.0](work-product-component/WellboreMarkerSet.1.1.0.md) | 1: data.SpatialArea<br>2: data.SpatialPoint | Schema Controlled Order | data.Name|
|&rarr; [osdu:wks:work-product-component--WellboreTrajectory:1.0.0](work-product-component/WellboreTrajectory.1.0.0.md) | 1: data.SpatialArea<br>2: data.SpatialPoint | Schema Controlled Order | data.Name|
|&rarr; [osdu:wks:work-product-component--WellboreTrajectory:1.1.0](work-product-component/WellboreTrajectory.1.1.0.md) | 1: data.SpatialArea<br>2: data.SpatialPoint | Schema Controlled Order | data.Name|