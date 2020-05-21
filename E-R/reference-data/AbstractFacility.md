# AbstractFacility

 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----
FacilityID| |string|optional|Facility Id|A system-specified unique identifier of a Facility.|(No pattern)|(No format)|(No example)
FacilityTypeID referring to [FacilityType](FacilityType.md)| |string|optional|Facility Type Id|The definition of a kind of capability to perform a business function or a service.|^srn:&lt;namespace&gt;:reference-data\/FacilityType:[^:]+:[0-9]*$|(No format)|(No example)
FacilityOperator[].FacilityOperatorOrganisationID|[AbstractFacilityOperator](AbstractFacilityOperator.md)|string|optional|Facility Operator Organisation Id|The company that currently operates, or previously operated the facility|^srn:&lt;namespace&gt;:master-data\/Organisation:[^:]+:[0-9]*$|(No format)|(No example)
FacilityOperator[].EffectiveDateTime|[AbstractFacilityOperator](AbstractFacilityOperator.md)|string|optional|Effective Date Time|The date and time at which the facility operator becomes effective.|(No pattern)|date-time|(No example)
FacilityOperator[].TerminationDateTime|[AbstractFacilityOperator](AbstractFacilityOperator.md)|string|optional|Termination Date Time|The date and time at which the facility operator is no longer in effect.|(No pattern)|date-time|(No example)
DataSourceOrganisationID referring to [Organisation](../master-data/Organisation.md)| |string|optional|Data Source Organisation Id|The main source of the header information.|^srn:&lt;namespace&gt;:master-data\/Organisation:[^:]+:[0-9]*$|(No format)|(No example)
SpatialLocation[].SpatialLocationCoordinatesDate|[AbstractSpatialLocation](AbstractSpatialLocation.md)|string|optional|Spatial Location Coordinates Date|Date when coordinates were measured or retrieved.|(No pattern)|date-time|(No example)
SpatialLocation[].QuantitativeAccuracyBandID|[AbstractSpatialLocation](AbstractSpatialLocation.md)|string|optional|Quantitative Accuracy Band Id|An approximate quantitative assessment of the quality of a location (accurate to > 500 m (i.e. not very accurate)), to < 1 m, etc.|^srn:&lt;namespace&gt;:reference-data\/QuantitativeAccuracyBand:[^:]+:[0-9]*$|(No format)|(No example)
SpatialLocation[].QualitativeSpatialAccuracyTypeID|[AbstractSpatialLocation](AbstractSpatialLocation.md)|string|optional|Qualitative Spatial Accuracy Type Id|A qualitative description of the quality of a spatial location, e.g. unverifiable, not verified, basic validation.|^srn:&lt;namespace&gt;:reference-data\/QualitativeSpatialAccuracyType:[^:]+:[0-9]*$|(No format)|(No example)
SpatialLocation[].CoordinateQualityCheckPerformedBy|[AbstractSpatialLocation](AbstractSpatialLocation.md)|string|optional|Coordinate Quality Check Performed By|The user who performed the Quality Check.|(No pattern)|(No format)|(No example)
SpatialLocation[].CoordinateQualityCheckDateTime|[AbstractSpatialLocation](AbstractSpatialLocation.md)|string|optional|Coordinate Quality Check Date Time|The date of the Quality Check.|(No pattern)|date-time|(No example)
SpatialLocation[].CoordinateQualityCheckRemark|[AbstractSpatialLocation](AbstractSpatialLocation.md)|string|optional|Coordinate Quality Check Remark|Freetext remark on Quality Check.|(No pattern)|(No format)|(No example)
SpatialLocation[].Coordinates[].x|[AbstractCoordinates](AbstractCoordinates.md)|number|optional|X|x is Easting or Longitude.|(No pattern)|(No format)|(No example)
SpatialLocation[].Coordinates[].y|[AbstractCoordinates](AbstractCoordinates.md)|number|optional|Y|y is Northing or Latitude.|(No pattern)|(No format)|(No example)
SpatialLocation[].SpatialParameterTypeID|[AbstractSpatialLocation](AbstractSpatialLocation.md)|string|optional|Spatial Parameter Type Id|A type of spatial representation of an object, often general (e.g. an Outline, which could be applied to Field, Reservoir, Facility, etc.) or sometimes specific (e.g. Onshore Outline, State Offshore Outline, Federal Offshore Outline, 3 spatial representations that may be used by Countries).|^srn:&lt;namespace&gt;:reference-data\/SpatialParameterType:[^:]+:[0-9]*$|(No format)|(No example)
SpatialLocation[].SpatialGeometryTypeID|[AbstractSpatialLocation](AbstractSpatialLocation.md)|string|optional|Spatial Geometry Type Id|Indicates the expected look of the SPATIAL_PARAMETER_TYPE, e.g. a point, a line, a polyline (e.g. coastline, made up of vertexes), an area, a volume. E.g. a Well Surface is a point (an identifiable feature in its own right), a coastline could be a polyline.|^srn:&lt;namespace&gt;:reference-data\/SpatialGeometryType:[^:]+:[0-9]*$|(No format)|(No example)
SpatialLocation[].VerticalCRSID|[AbstractSpatialLocation](AbstractSpatialLocation.md)|string|optional|Vertical Crsid|Vertical CRS.|^srn:&lt;namespace&gt;:reference-data\/VerticalCRS:[^:]+:[0-9]*$|(No format)|(No example)
SpatialLocation[].HorizontalCRSID|[AbstractSpatialLocation](AbstractSpatialLocation.md)|string|optional|Horizontal Crsid|Horizontal CRS.|^srn:&lt;namespace&gt;:reference-data\/HorizontalCRS:[^:]+:[0-9]*$|(No format)|(No example)
SpatialLocation[].Elevation|[AbstractSpatialLocation](AbstractSpatialLocation.md)|number|optional|Elevation|The elevation of the measured coordinates above the datum expressed by the VerticalCRS.|(No pattern)|(No format)|(No example)
SpatialLocation[].HeightAboveGroundLevel|[AbstractSpatialLocation](AbstractSpatialLocation.md)|number|optional|Height Above Ground Level|The height of the measured coordinates above the ground.|(No pattern)|(No format)|(No example)
SpatialLocation[].HeightAboveGroundLevelUOMID|[AbstractSpatialLocation](AbstractSpatialLocation.md)|string|optional|Height Above Ground Level Uomid|Unit of Measure for the height above ground level.|^srn:&lt;namespace&gt;:reference-data\/UnitOfMeasure:[^:]+:[0-9]*$|(No format)|(No example)
FacilityName| |string|optional|Facility Name|Name of the Facility.|(No pattern)|(No format)|(No example)
FacilityNameAlias[].AliasName|[AbstractAliasNames](AbstractAliasNames.md)|string|optional|Alias Name|Alternative Name value of defined name type for an object.|(No pattern)|(No format)|(No example)
FacilityNameAlias[].AliasNameTypeID|[AbstractAliasNames](AbstractAliasNames.md)|string|optional|Alias Name Type Id|A classification of alias names such as by role played or type of source, such as regulatory name, regulatory code, company code, international standard name, etc.|^srn:&lt;namespace&gt;:reference-data\/AliasNameType:[^:]+:[0-9]*$|(No format)|(No example)
FacilityNameAlias[].DefinitionOrganisationID|[AbstractAliasNames](AbstractAliasNames.md)|string|optional|Definition Organisation Id|Organisation that provided the name (the source).|^srn:&lt;namespace&gt;:master-data\/Organisation:[^:]+:[0-9]*$|(No format)|(No example)
FacilityNameAlias[].EffectiveDateTime|[AbstractAliasNames](AbstractAliasNames.md)|string|optional|Effective Date Time|The date and time when an alias name becomes effective.|(No pattern)|date-time|(No example)
FacilityNameAlias[].TerminationDateTime|[AbstractAliasNames](AbstractAliasNames.md)|string|optional|Termination Date Time|The data and time when an alias name is no longer in effect.|(No pattern)|date-time|(No example)
FacilityState[].EffectiveDateTime|[AbstractFacilityState](AbstractFacilityState.md)|string|optional|Effective Date Time|The date and time at which the facility state becomes effective.|(No pattern)|date-time|(No example)
FacilityState[].TerminationDateTime|[AbstractFacilityState](AbstractFacilityState.md)|string|optional|Termination Date Time|The date and time at which the facility state is no longer in effect.|(No pattern)|date-time|(No example)
FacilityState[].FacilityStateTypeID|[AbstractFacilityState](AbstractFacilityState.md)|string|optional|Facility State Type Id|The facility life cycle state from planning to abandonment.|^srn:&lt;namespace&gt;:reference-data\/FacilityStateType:[^:]+:[0-9]*$|(No format)|(No example)
FacilityEvent[].FacilityEventTypeID|[AbstractFacilityEvent](AbstractFacilityEvent.md)|string|optional|Facility Event Type Id|The facility event type is a picklist. Examples: Propose, Completion, Entry Date etc.|^srn:&lt;namespace&gt;:reference-data\/FacilityEventType:[^:]+:[0-9]*$|(No format)|(No example)
FacilityEvent[].EffectiveDateTime|[AbstractFacilityEvent](AbstractFacilityEvent.md)|string|optional|Effective Date Time|The date and time at which the event becomes effective.|(No pattern)|date-time|(No example)
FacilityEvent[].TerminationDateTime|[AbstractFacilityEvent](AbstractFacilityEvent.md)|string|optional|Termination Date Time|The date and time at which the event is no longer in effect.|(No pattern)|date-time|(No example)
FacilitySpecification[].EffectiveDateTime|[AbstractFacilitySpecification](AbstractFacilitySpecification.md)|string|optional|Effective Date Time|The date and time at which the facility specification instance becomes effective.|(No pattern)|date-time|(No example)
FacilitySpecification[].TerminationDateTime|[AbstractFacilitySpecification](AbstractFacilitySpecification.md)|string|optional|Termination Date Time|The date and time at which the facility specification instance is no longer in effect.|(No pattern)|date-time|(No example)
FacilitySpecification[].FacilitySpecificationQuantity|[AbstractFacilitySpecification](AbstractFacilitySpecification.md)|number|optional|Facility Specification Quantity|The value for the specified parameter type.|(No pattern)|(No format)|(No example)
FacilitySpecification[].FacilitySpecificationDateTime|[AbstractFacilitySpecification](AbstractFacilitySpecification.md)|string|optional|Facility Specification Date Time|The actual date and time value of the parameter.|(No pattern)|date-time|(No example)
FacilitySpecification[].FacilitySpecificationIndicator|[AbstractFacilitySpecification](AbstractFacilitySpecification.md)|boolean|optional|Facility Specification Indicator|The actual indicator value of the parameter.|(No pattern)|(No format)|(No example)
FacilitySpecification[].FacilitySpecificationText|[AbstractFacilitySpecification](AbstractFacilitySpecification.md)|string|optional|Facility Specification Text|The actual text value of the parameter.|(No pattern)|(No format)|(No example)
FacilitySpecification[].UnitOfMeasureID|[AbstractFacilitySpecification](AbstractFacilitySpecification.md)|string|optional|Unit Of Measure Id|The unit for the quantity parameter, like metre (m in SI units system) for quantity Length.|^srn:&lt;namespace&gt;:reference-data\/UnitOfMeasure:[^:]+:[0-9]*$|(No format)|(No example)
FacilitySpecification[].ParameterTypeID|[AbstractFacilitySpecification](AbstractFacilitySpecification.md)|string|optional|Parameter Type Id|Parameter type of property or characteristic.|^srn:&lt;namespace&gt;:reference-data\/ParameterType:[^:]+:[0-9]*$|(No format)|(No example)
 
[Back to Overview README](../README.md)
 
 
# E-R Diagram AbstractFacility
 
![AbstractFacility](AbstractFacility.png)
 
 
[Back to Overview README](../README.md)
 