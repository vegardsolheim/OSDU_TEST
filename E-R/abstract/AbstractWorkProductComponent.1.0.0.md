# AbstractWorkProductComponent
Generic reference object containing the universal properties of a Work Product Component for inclusion in data type specific Work Product Component objects
* Link to [Authoring Schema AbstractWorkProductComponent.1.0.0](../../Authoring/abstract/AbstractWorkProductComponent.1.0.0.json)
* Link to [Generated Schema AbstractWorkProductComponent.1.0.0](../../Generated/abstract/AbstractWorkProductComponent.1.0.0.json)
 
[Back to Overview README](../README.md)
 
## Table of AbstractWorkProductComponent Properties (Version 1.0.0)
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----
Name| |string|optional|Name|Name|(No pattern)|(No format)|(No example)
Description| |string|optional|Description|Description.  Summary of the work product component.  Not the same as Remark which captures thoughts of creator about the wpc.|(No pattern)|(No format)|(No example)
CreationDateTime| |string|optional|Creation Date Time|Date that a resource (work  product component here) is formed outside of OSDU before loading (e.g. publication date).|(No pattern)|date-time|(No example)
Tags[]| |string|optional|Tags|Array of key words to identify the work product, especially to help in search.|(No pattern)|(No format)|(No example)
SpatialPoint.SpatialLocationCoordinatesDate|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|string|optional|Spatial Location Coordinates Date|Date when coordinates were measured or retrieved.|(No pattern)|date-time|(No example)
SpatialPoint.QuantitativeAccuracyBandID|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|string|optional|Quantitative Accuracy Band Id|An approximate quantitative assessment of the quality of a location (accurate to > 500 m (i.e. not very accurate)), to < 1 m, etc.|^srn:&lt;namespace&gt;:reference-data\/QuantitativeAccuracyBand:[^:]+:[0-9]*$|(No format)|(No example)
SpatialPoint.QualitativeSpatialAccuracyTypeID|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|string|optional|Qualitative Spatial Accuracy Type Id|A qualitative description of the quality of a spatial location, e.g. unverifiable, not verified, basic validation.|^srn:&lt;namespace&gt;:reference-data\/QualitativeSpatialAccuracyType:[^:]+:[0-9]*$|(No format)|(No example)
SpatialPoint.CoordinateQualityCheckPerformedBy|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|string|optional|Coordinate Quality Check Performed By|The user who performed the Quality Check.|(No pattern)|(No format)|(No example)
SpatialPoint.CoordinateQualityCheckDateTime|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|string|optional|Coordinate Quality Check Date Time|The date of the Quality Check.|(No pattern)|date-time|(No example)
SpatialPoint.CoordinateQualityCheckRemark|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|string|optional|Coordinate Quality Check Remark|Freetext remark on Quality Check.|(No pattern)|(No format)|(No example)
SpatialPoint.Coordinates[].x|[AbstractCoordinates.1.0.0](AbstractCoordinates.1.0.0.md)|number|optional|X|x is Easting or Longitude.|(No pattern)|(No format)|(No example)
SpatialPoint.Coordinates[].y|[AbstractCoordinates.1.0.0](AbstractCoordinates.1.0.0.md)|number|optional|Y|y is Northing or Latitude.|(No pattern)|(No format)|(No example)
SpatialPoint.SpatialParameterTypeID|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|string|optional|Spatial Parameter Type Id|A type of spatial representation of an object, often general (e.g. an Outline, which could be applied to Field, Reservoir, Facility, etc.) or sometimes specific (e.g. Onshore Outline, State Offshore Outline, Federal Offshore Outline, 3 spatial representations that may be used by Countries).|^srn:&lt;namespace&gt;:reference-data\/SpatialParameterType:[^:]+:[0-9]*$|(No format)|(No example)
SpatialPoint.SpatialGeometryTypeID|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|string|optional|Spatial Geometry Type Id|Indicates the expected look of the SPATIAL_PARAMETER_TYPE, e.g. a point, a line, a polyline (e.g. coastline, made up of vertexes), an area, a volume. E.g. a Well Surface is a point (an identifiable feature in its own right), a coastline could be a polyline.|^srn:&lt;namespace&gt;:reference-data\/SpatialGeometryType:[^:]+:[0-9]*$|(No format)|(No example)
SpatialPoint.VerticalCRSID|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|string|optional|Vertical Crsid|Vertical CRS.|^srn:&lt;namespace&gt;:reference-data\/VerticalCRS:[^:]+:[0-9]*$|(No format)|(No example)
SpatialPoint.HorizontalCRSID|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|string|optional|Horizontal Crsid|Horizontal CRS.|^srn:&lt;namespace&gt;:reference-data\/HorizontalCRS:[^:]+:[0-9]*$|(No format)|(No example)
SpatialPoint.Elevation|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|number|optional|Elevation|The elevation of the measured coordinates above the datum expressed by the VerticalCRS.|(No pattern)|(No format)|(No example)
SpatialPoint.HeightAboveGroundLevel|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|number|optional|Height Above Ground Level|The height of the measured coordinates above the ground.|(No pattern)|(No format)|(No example)
SpatialPoint.HeightAboveGroundLevelUOMID|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|string|optional|Height Above Ground Level Uomid|Unit of Measure for the height above ground level.|^srn:&lt;namespace&gt;:reference-data\/UnitOfMeasure:[^:]+:[0-9]*$|(No format)|(No example)
SpatialArea.SpatialLocationCoordinatesDate|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|string|optional|Spatial Location Coordinates Date|Date when coordinates were measured or retrieved.|(No pattern)|date-time|(No example)
SpatialArea.QuantitativeAccuracyBandID|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|string|optional|Quantitative Accuracy Band Id|An approximate quantitative assessment of the quality of a location (accurate to > 500 m (i.e. not very accurate)), to < 1 m, etc.|^srn:&lt;namespace&gt;:reference-data\/QuantitativeAccuracyBand:[^:]+:[0-9]*$|(No format)|(No example)
SpatialArea.QualitativeSpatialAccuracyTypeID|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|string|optional|Qualitative Spatial Accuracy Type Id|A qualitative description of the quality of a spatial location, e.g. unverifiable, not verified, basic validation.|^srn:&lt;namespace&gt;:reference-data\/QualitativeSpatialAccuracyType:[^:]+:[0-9]*$|(No format)|(No example)
SpatialArea.CoordinateQualityCheckPerformedBy|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|string|optional|Coordinate Quality Check Performed By|The user who performed the Quality Check.|(No pattern)|(No format)|(No example)
SpatialArea.CoordinateQualityCheckDateTime|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|string|optional|Coordinate Quality Check Date Time|The date of the Quality Check.|(No pattern)|date-time|(No example)
SpatialArea.CoordinateQualityCheckRemark|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|string|optional|Coordinate Quality Check Remark|Freetext remark on Quality Check.|(No pattern)|(No format)|(No example)
SpatialArea.Coordinates[].x|[AbstractCoordinates.1.0.0](AbstractCoordinates.1.0.0.md)|number|optional|X|x is Easting or Longitude.|(No pattern)|(No format)|(No example)
SpatialArea.Coordinates[].y|[AbstractCoordinates.1.0.0](AbstractCoordinates.1.0.0.md)|number|optional|Y|y is Northing or Latitude.|(No pattern)|(No format)|(No example)
SpatialArea.SpatialParameterTypeID|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|string|optional|Spatial Parameter Type Id|A type of spatial representation of an object, often general (e.g. an Outline, which could be applied to Field, Reservoir, Facility, etc.) or sometimes specific (e.g. Onshore Outline, State Offshore Outline, Federal Offshore Outline, 3 spatial representations that may be used by Countries).|^srn:&lt;namespace&gt;:reference-data\/SpatialParameterType:[^:]+:[0-9]*$|(No format)|(No example)
SpatialArea.SpatialGeometryTypeID|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|string|optional|Spatial Geometry Type Id|Indicates the expected look of the SPATIAL_PARAMETER_TYPE, e.g. a point, a line, a polyline (e.g. coastline, made up of vertexes), an area, a volume. E.g. a Well Surface is a point (an identifiable feature in its own right), a coastline could be a polyline.|^srn:&lt;namespace&gt;:reference-data\/SpatialGeometryType:[^:]+:[0-9]*$|(No format)|(No example)
SpatialArea.VerticalCRSID|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|string|optional|Vertical Crsid|Vertical CRS.|^srn:&lt;namespace&gt;:reference-data\/VerticalCRS:[^:]+:[0-9]*$|(No format)|(No example)
SpatialArea.HorizontalCRSID|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|string|optional|Horizontal Crsid|Horizontal CRS.|^srn:&lt;namespace&gt;:reference-data\/HorizontalCRS:[^:]+:[0-9]*$|(No format)|(No example)
SpatialArea.Elevation|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|number|optional|Elevation|The elevation of the measured coordinates above the datum expressed by the VerticalCRS.|(No pattern)|(No format)|(No example)
SpatialArea.HeightAboveGroundLevel|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|number|optional|Height Above Ground Level|The height of the measured coordinates above the ground.|(No pattern)|(No format)|(No example)
SpatialArea.HeightAboveGroundLevelUOMID|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|string|optional|Height Above Ground Level Uomid|Unit of Measure for the height above ground level.|^srn:&lt;namespace&gt;:reference-data\/UnitOfMeasure:[^:]+:[0-9]*$|(No format)|(No example)
GeoContexts[].GeoPoliticalEntityID|[AbstractGeoPoliticalContext.1.0.0](AbstractGeoPoliticalContext.1.0.0.md)|string|optional|Geo Political Entity Id|Reference to GeoPoliticalEntity.|^srn:&lt;namespace&gt;:master-data\/GeoPoliticalEntity:[^:]+:[0-9]*$|(No format)|(No example)
GeoContexts[].GeoTypeID|[AbstractGeoPoliticalContext.1.0.0](AbstractGeoPoliticalContext.1.0.0.md)|string|optional|Geo Type Id|The GeoPoliticalEntityType reference of the GeoPoliticalEntity (via GeoPoliticalEntityID) for application convenience.|^srn:&lt;namespace&gt;:reference-data\/GeoPoliticalEntityType:[^:]+:[0-9]*$|(No format)|(No example)
GeoContexts[].BasinID|[AbstractGeoBasinContext.1.0.0](AbstractGeoBasinContext.1.0.0.md)|string|optional|Basin Id|Reference to Basin.|^srn:&lt;namespace&gt;:master-data\/Basin:[^:]+:[0-9]*$|(No format)|(No example)
GeoContexts[].GeoTypeID|[AbstractGeoBasinContext.1.0.0](AbstractGeoBasinContext.1.0.0.md)|string|optional|Geo Type Id|The BasinType reference of the Basin (via BasinID) for application convenience.|^srn:&lt;namespace&gt;:reference-data\/BasinType:[^:]+:[0-9]*$|(No format)|(No example)
GeoContexts[].FieldID|[AbstractGeoFieldContext.1.0.0](AbstractGeoFieldContext.1.0.0.md)|string|optional|Field Id|Reference to Field.|^srn:&lt;namespace&gt;:master-data\/Field:[^:]+:[0-9]*$|(No format)|(No example)
GeoContexts[].GeoTypeID|[AbstractGeoFieldContext.1.0.0](AbstractGeoFieldContext.1.0.0.md)|const string|optional|Geo Type Id|The fixed type 'Field' for this AbstractGeoFieldContext.|Field|(No format)|Field
GeoContexts[].PlayID|[AbstractGeoPlayContext.1.0.0](AbstractGeoPlayContext.1.0.0.md)|string|optional|Play Id|Reference to the play.|^srn:&lt;namespace&gt;:master-data\/Play:[^:]+:[0-9]*$|(No format)|(No example)
GeoContexts[].GeoTypeID|[AbstractGeoPlayContext.1.0.0](AbstractGeoPlayContext.1.0.0.md)|string|optional|Geo Type Id|The PlayType reference of the Play (via PlayID) for application convenience.|^srn:&lt;namespace&gt;:reference-data\/PlayType:[^:]+:[0-9]*$|(No format)|(No example)
GeoContexts[].ProspectID|[AbstractGeoProspectContext.1.0.0](AbstractGeoProspectContext.1.0.0.md)|string|optional|Prospect Id|Reference to the prospect.|^srn:&lt;namespace&gt;:master-data\/Prospect:[^:]+:[0-9]*$|(No format)|(No example)
GeoContexts[].GeoTypeID|[AbstractGeoProspectContext.1.0.0](AbstractGeoProspectContext.1.0.0.md)|string|optional|Geo Type Id|The ProspectType reference of the Prospect (via ProspectID) for application convenience.|^srn:&lt;namespace&gt;:reference-data\/ProspectType:[^:]+:[0-9]*$|(No format)|(No example)
SubmitterName| |string|optional|Submitter Name|me of the person that first submitted the work product component to OSDU|(No pattern)|(No format)|(No example)
BusinessActivities[]| |string|optional|Business Activities|Business Activity|(No pattern)|(No format)|(No example)
AuthorIDs[]| |string|optional|Author I Ds|Array of Authors' names of the work product component.  Could be a person or company entity.|(No pattern)|(No format)|(No example)
LineageAssertions[].ID| |string|optional|Id|(No description)|^srn:&lt;namespace&gt;:[A-Za-z-]+\/[A-Za-z0-9]+:[^:]+:[0-9]*$|(No format)|(No example)
LineageAssertions[].RelationshipType| |string|optional|Relationship Type|(No description)|^srn:&lt;namespace&gt;:reference-data\/RelationshipType:[^:]+:[0-9]*$|(No format)|(No example)
 
[Back to Overview README](../README.md)
 
 
# E-R Diagram AbstractWorkProductComponent
 
![AbstractWorkProductComponent.1.0.0](../_diagrams/abstract/AbstractWorkProductComponent.1.0.0.png)
 
 
[Back to Overview README](../README.md)
 