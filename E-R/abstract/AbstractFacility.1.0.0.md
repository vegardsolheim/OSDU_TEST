# AbstractFacility

* Link to [Authoring Schema AbstractFacility.1.0.0](../../Authoring/abstract/AbstractFacility.1.0.0.json)
* Link to [Generated Schema AbstractFacility.1.0.0](../../Generated/abstract/AbstractFacility.1.0.0.json)
 
[Back to Overview README](../README.md)
 
## Table of AbstractFacility Properties (Version 1.0.0)
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----
FacilityID| |string|optional|Facility Id|A system-specified unique identifier of a Facility.|(No pattern)|(No format)|(No example)
FacilityTypeID| |string|optional|Facility Type Id|The definition of a kind of capability to perform a business function or a service.|^srn:&lt;namespace&gt;:reference-data\/FacilityType:[^:]+:[0-9]*$|(No format)|(No example)
FacilityOperator[].FacilityOperatorOrganisationID|[AbstractFacilityOperator.1.0.0](AbstractFacilityOperator.1.0.0.md)|string|optional|Facility Operator Organisation Id|The company that currently operates, or previously operated the facility|^srn:&lt;namespace&gt;:master-data\/Organisation:[^:]+:[0-9]*$|(No format)|(No example)
FacilityOperator[].EffectiveDateTime|[AbstractFacilityOperator.1.0.0](AbstractFacilityOperator.1.0.0.md)|string|optional|Effective Date Time|The date and time at which the facility operator becomes effective.|(No pattern)|date-time|(No example)
FacilityOperator[].TerminationDateTime|[AbstractFacilityOperator.1.0.0](AbstractFacilityOperator.1.0.0.md)|string|optional|Termination Date Time|The date and time at which the facility operator is no longer in effect.|(No pattern)|date-time|(No example)
DataSourceOrganisationID| |string|optional|Data Source Organisation Id|The main source of the header information.|^srn:&lt;namespace&gt;:master-data\/Organisation:[^:]+:[0-9]*$|(No format)|(No example)
SpatialLocation[].SpatialLocationCoordinatesDate|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|string|optional|Spatial Location Coordinates Date|Date when coordinates were measured or retrieved.|(No pattern)|date-time|(No example)
SpatialLocation[].QuantitativeAccuracyBandID|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|string|optional|Quantitative Accuracy Band Id|An approximate quantitative assessment of the quality of a location (accurate to > 500 m (i.e. not very accurate)), to < 1 m, etc.|^srn:&lt;namespace&gt;:reference-data\/QuantitativeAccuracyBand:[^:]+:[0-9]*$|(No format)|(No example)
SpatialLocation[].QualitativeSpatialAccuracyTypeID|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|string|optional|Qualitative Spatial Accuracy Type Id|A qualitative description of the quality of a spatial location, e.g. unverifiable, not verified, basic validation.|^srn:&lt;namespace&gt;:reference-data\/QualitativeSpatialAccuracyType:[^:]+:[0-9]*$|(No format)|(No example)
SpatialLocation[].CoordinateQualityCheckPerformedBy|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|string|optional|Coordinate Quality Check Performed By|The user who performed the Quality Check.|(No pattern)|(No format)|(No example)
SpatialLocation[].CoordinateQualityCheckDateTime|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|string|optional|Coordinate Quality Check Date Time|The date of the Quality Check.|(No pattern)|date-time|(No example)
SpatialLocation[].CoordinateQualityCheckRemark|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|string|optional|Coordinate Quality Check Remark|Freetext remark on Quality Check.|(No pattern)|(No format)|(No example)
SpatialLocation[].Coordinates[].x|[AbstractCoordinates.1.0.0](AbstractCoordinates.1.0.0.md)|number|optional|X|x is Easting or Longitude.|(No pattern)|(No format)|(No example)
SpatialLocation[].Coordinates[].y|[AbstractCoordinates.1.0.0](AbstractCoordinates.1.0.0.md)|number|optional|Y|y is Northing or Latitude.|(No pattern)|(No format)|(No example)
SpatialLocation[].SpatialParameterTypeID|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|string|optional|Spatial Parameter Type Id|A type of spatial representation of an object, often general (e.g. an Outline, which could be applied to Field, Reservoir, Facility, etc.) or sometimes specific (e.g. Onshore Outline, State Offshore Outline, Federal Offshore Outline, 3 spatial representations that may be used by Countries).|^srn:&lt;namespace&gt;:reference-data\/SpatialParameterType:[^:]+:[0-9]*$|(No format)|(No example)
SpatialLocation[].SpatialGeometryTypeID|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|string|optional|Spatial Geometry Type Id|Indicates the expected look of the SPATIAL_PARAMETER_TYPE, e.g. a point, a line, a polyline (e.g. coastline, made up of vertexes), an area, a volume. E.g. a Well Surface is a point (an identifiable feature in its own right), a coastline could be a polyline.|^srn:&lt;namespace&gt;:reference-data\/SpatialGeometryType:[^:]+:[0-9]*$|(No format)|(No example)
SpatialLocation[].VerticalCRSID|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|string|optional|Vertical Crsid|Vertical CRS.|^srn:&lt;namespace&gt;:reference-data\/VerticalCRS:[^:]+:[0-9]*$|(No format)|(No example)
SpatialLocation[].HorizontalCRSID|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|string|optional|Horizontal Crsid|Horizontal CRS.|^srn:&lt;namespace&gt;:reference-data\/HorizontalCRS:[^:]+:[0-9]*$|(No format)|(No example)
SpatialLocation[].Elevation|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|number|optional|Elevation|The elevation of the measured coordinates above the datum expressed by the VerticalCRS.|(No pattern)|(No format)|(No example)
SpatialLocation[].HeightAboveGroundLevel|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|number|optional|Height Above Ground Level|The height of the measured coordinates above the ground.|(No pattern)|(No format)|(No example)
SpatialLocation[].HeightAboveGroundLevelUOMID|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|string|optional|Height Above Ground Level Uomid|Unit of Measure for the height above ground level.|^srn:&lt;namespace&gt;:reference-data\/UnitOfMeasure:[^:]+:[0-9]*$|(No format)|(No example)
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
OperatingEnvironmentID| |string|optional|Operating Environment Id|Identifies the Facility's general location as being onshore vs. offshore.|^srn:&lt;namespace&gt;:reference-data\/OperatingEnvironment:[^:]+:[0-9]*$|(No format)|(No example)
FacilityName| |string|optional|Facility Name|Name of the Facility.|(No pattern)|(No format)|(No example)
FacilityNameAlias[].AliasName|[AbstractAliasNames.1.0.0](AbstractAliasNames.1.0.0.md)|string|optional|Alias Name|Alternative Name value of defined name type for an object.|(No pattern)|(No format)|(No example)
FacilityNameAlias[].AliasNameTypeID|[AbstractAliasNames.1.0.0](AbstractAliasNames.1.0.0.md)|string|optional|Alias Name Type Id|A classification of alias names such as by role played or type of source, such as regulatory name, regulatory code, company code, international standard name, etc.|^srn:&lt;namespace&gt;:reference-data\/AliasNameType:[^:]+:[0-9]*$|(No format)|(No example)
FacilityNameAlias[].DefinitionOrganisationID|[AbstractAliasNames.1.0.0](AbstractAliasNames.1.0.0.md)|string|optional|Definition Organisation Id|Organisation that provided the name (the source).|^srn:&lt;namespace&gt;:master-data\/Organisation:[^:]+:[0-9]*$|(No format)|(No example)
FacilityNameAlias[].EffectiveDateTime|[AbstractAliasNames.1.0.0](AbstractAliasNames.1.0.0.md)|string|optional|Effective Date Time|The date and time when an alias name becomes effective.|(No pattern)|date-time|(No example)
FacilityNameAlias[].TerminationDateTime|[AbstractAliasNames.1.0.0](AbstractAliasNames.1.0.0.md)|string|optional|Termination Date Time|The data and time when an alias name is no longer in effect.|(No pattern)|date-time|(No example)
FacilityState[].EffectiveDateTime|[AbstractFacilityState.1.0.0](AbstractFacilityState.1.0.0.md)|string|optional|Effective Date Time|The date and time at which the facility state becomes effective.|(No pattern)|date-time|(No example)
FacilityState[].TerminationDateTime|[AbstractFacilityState.1.0.0](AbstractFacilityState.1.0.0.md)|string|optional|Termination Date Time|The date and time at which the facility state is no longer in effect.|(No pattern)|date-time|(No example)
FacilityState[].FacilityStateTypeID|[AbstractFacilityState.1.0.0](AbstractFacilityState.1.0.0.md)|string|optional|Facility State Type Id|The facility life cycle state from planning to abandonment.|^srn:&lt;namespace&gt;:reference-data\/FacilityStateType:[^:]+:[0-9]*$|(No format)|(No example)
FacilityEvent[].FacilityEventTypeID|[AbstractFacilityEvent.1.0.0](AbstractFacilityEvent.1.0.0.md)|string|optional|Facility Event Type Id|The facility event type is a picklist. Examples: Propose, Completion, Entry Date etc.|^srn:&lt;namespace&gt;:reference-data\/FacilityEventType:[^:]+:[0-9]*$|(No format)|(No example)
FacilityEvent[].EffectiveDateTime|[AbstractFacilityEvent.1.0.0](AbstractFacilityEvent.1.0.0.md)|string|optional|Effective Date Time|The date and time at which the event becomes effective.|(No pattern)|date-time|(No example)
FacilityEvent[].TerminationDateTime|[AbstractFacilityEvent.1.0.0](AbstractFacilityEvent.1.0.0.md)|string|optional|Termination Date Time|The date and time at which the event is no longer in effect.|(No pattern)|date-time|(No example)
FacilitySpecification[].EffectiveDateTime|[AbstractFacilitySpecification.1.0.0](AbstractFacilitySpecification.1.0.0.md)|string|optional|Effective Date Time|The date and time at which the facility specification instance becomes effective.|(No pattern)|date-time|(No example)
FacilitySpecification[].TerminationDateTime|[AbstractFacilitySpecification.1.0.0](AbstractFacilitySpecification.1.0.0.md)|string|optional|Termination Date Time|The date and time at which the facility specification instance is no longer in effect.|(No pattern)|date-time|(No example)
FacilitySpecification[].FacilitySpecificationQuantity|[AbstractFacilitySpecification.1.0.0](AbstractFacilitySpecification.1.0.0.md)|number|optional|Facility Specification Quantity|The value for the specified parameter type.|(No pattern)|(No format)|(No example)
FacilitySpecification[].FacilitySpecificationDateTime|[AbstractFacilitySpecification.1.0.0](AbstractFacilitySpecification.1.0.0.md)|string|optional|Facility Specification Date Time|The actual date and time value of the parameter.|(No pattern)|date-time|(No example)
FacilitySpecification[].FacilitySpecificationIndicator|[AbstractFacilitySpecification.1.0.0](AbstractFacilitySpecification.1.0.0.md)|boolean|optional|Facility Specification Indicator|The actual indicator value of the parameter.|(No pattern)|(No format)|(No example)
FacilitySpecification[].FacilitySpecificationText|[AbstractFacilitySpecification.1.0.0](AbstractFacilitySpecification.1.0.0.md)|string|optional|Facility Specification Text|The actual text value of the parameter.|(No pattern)|(No format)|(No example)
FacilitySpecification[].UnitOfMeasureID|[AbstractFacilitySpecification.1.0.0](AbstractFacilitySpecification.1.0.0.md)|string|optional|Unit Of Measure Id|The unit for the quantity parameter, like metre (m in SI units system) for quantity Length.|^srn:&lt;namespace&gt;:reference-data\/UnitOfMeasure:[^:]+:[0-9]*$|(No format)|(No example)
FacilitySpecification[].ParameterTypeID|[AbstractFacilitySpecification.1.0.0](AbstractFacilitySpecification.1.0.0.md)|string|optional|Parameter Type Id|Parameter type of property or characteristic.|^srn:&lt;namespace&gt;:reference-data\/ParameterType:[^:]+:[0-9]*$|(No format)|(No example)
 
[Back to Overview README](../README.md)
 
 
# E-R Diagram AbstractFacility
 
![AbstractFacility.1.0.0](../_diagrams/abstract/AbstractFacility.1.0.0.png)
 
 
[Back to Overview README](../README.md)
 