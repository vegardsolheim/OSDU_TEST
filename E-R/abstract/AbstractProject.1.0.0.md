# AbstractProject
A Project is a business activity that consumes financial and human resources and produces (digital) work products.
* Link to [Authoring Schema AbstractProject.1.0.0](../../Authoring/abstract/AbstractProject.1.0.0.json)
* Link to [Generated Schema AbstractProject.1.0.0](../../Generated/abstract/AbstractProject.1.0.0.json)
 
[Back to Overview README](../README.md)
 
## Table of AbstractProject Properties (Version 1.0.0)
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----
ProjectID| |string|optional|Project Id|A system-specified unique identifier of a Project.|(No pattern)|(No format)|(No example)
ProjectName| |string|optional|Project Name|The common or preferred name of a Project.|(No pattern)|(No format)|(No example)
ProjectNames[].AliasName|[AbstractAliasNames.1.0.0](AbstractAliasNames.1.0.0.md)|string|optional|Alias Name|Alternative Name value of defined name type for an object.|(No pattern)|(No format)|(No example)
ProjectNames[].AliasNameTypeID|[AbstractAliasNames.1.0.0](AbstractAliasNames.1.0.0.md)|string|optional|Alias Name Type Id|A classification of alias names such as by role played or type of source, such as regulatory name, regulatory code, company code, international standard name, etc.|^srn:&lt;namespace&gt;:reference-data\/AliasNameType:[^:]+:[0-9]*$|(No format)|(No example)
ProjectNames[].DefinitionOrganisationID|[AbstractAliasNames.1.0.0](AbstractAliasNames.1.0.0.md)|string|optional|Definition Organisation Id|Organisation that provided the name (the source).|^srn:&lt;namespace&gt;:master-data\/Organisation:[^:]+:[0-9]*$|(No format)|(No example)
ProjectNames[].EffectiveDateTime|[AbstractAliasNames.1.0.0](AbstractAliasNames.1.0.0.md)|string|optional|Effective Date Time|The date and time when an alias name becomes effective.|(No pattern)|date-time|(No example)
ProjectNames[].TerminationDateTime|[AbstractAliasNames.1.0.0](AbstractAliasNames.1.0.0.md)|string|optional|Termination Date Time|The data and time when an alias name is no longer in effect.|(No pattern)|date-time|(No example)
ProjectTypeID| |string|optional|Project Type Id|The identifier of a reference value for a kind of business project, such as Seismic Acquisition, Seismic Processing, Seismic Interpretation.|^srn:&lt;namespace&gt;:reference-data\/ProjectType:[^:]+:[0-9]*$|(No format)|(No example)
Purpose| |string|optional|Purpose|Description of the objectives of a Project.|(No pattern)|(No format)|(No example)
ProjectBeginDate| |string|optional|Project Begin Date|The date and time when the Project was initiated.|(No pattern)|date-time|(No example)
ProjectEndDate| |string|optional|Project End Date|The date and time when the Project was completed.|(No pattern)|date-time|(No example)
FundsAuthorization[].AuthorizationID| |string|optional|Authorization Id|Internal Company control number which identifies the allocation of funds to the Project.|(No pattern)|(No format)|(No example)
FundsAuthorization[].EffectiveDateTime| |string|optional|Effective Date Time|The date and time when the funds were approved.|(No pattern)|date-time|(No example)
FundsAuthorization[].FundsAmount| |string|optional|Funds Amount|The level of expenditure approved.|(No pattern)|date-time|(No example)
FundsAuthorization[].CurrencyID| |string|optional|Currency Id|Type of currency for the authorized expenditure.|^srn:&lt;namespace&gt;:reference-data\/Currency:[^:]+:[0-9]*$|(No format)|(No example)
ContractIDs[]| |string|optional|Contract I Ds|References to applicable agreements in external contract database system of record.|^srn:&lt;namespace&gt;:master-data\/Agreement:[^:]+:[0-9]*$|(No format)|(No example)
Operator| |string|optional|Operator|The organisation which controlled the conduct of the project.|^srn:&lt;namespace&gt;:master-data\/Organisation:[^:]+:[0-9]*$|(No format)|(No example)
Contractors[].ContractorOrganisationID| |string|optional|Contractor Organisation Id|Reference to a company that provided services.|^srn:&lt;namespace&gt;:master-data\/Organisation:[^:]+:[0-9]*$|(No format)|(No example)
Contractors[].ContractorCrew| |string|optional|Contractor Crew|Name of the team, unit, crew, party, or other subdivision of the Contractor that provided services.|(No pattern)|(No format)|(No example)
Contractors[].ContractorTypeID| |string|optional|Contractor Type Id|The identifier of a reference value for the role of a contractor providing services, such as Recording, Line Clearing, Positioning, Data Processing.|^srn:&lt;namespace&gt;:reference-data\/ContractorType:[^:]+:[0-9]*$|(No format)|(No example)
Personnel[].PersonName| |string|optional|Person Name|Name of an individual supporting the Project.|(No pattern)|(No format)|(No example)
Personnel[].CompanyOrganisationID| |string|optional|Company Organisation Id|Reference to the company which employs Personnel.|^srn:&lt;namespace&gt;:master-data\/Organisation:[^:]+:[0-9]*$|(No format)|(No example)
Personnel[].ProjectRoleID| |string|optional|Project Role Id|The identifier of a reference value for the role of an individual supporting a Project, such as Project Manager, Party Chief, Client Representative, Senior Observer.|^srn:&lt;namespace&gt;:reference-data\/ProjectRole:[^:]+:[0-9]*$|(No format)|(No example)
SpatialLocation.SpatialLocationCoordinatesDate|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|string|optional|Spatial Location Coordinates Date|Date when coordinates were measured or retrieved.|(No pattern)|date-time|(No example)
SpatialLocation.QuantitativeAccuracyBandID|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|string|optional|Quantitative Accuracy Band Id|An approximate quantitative assessment of the quality of a location (accurate to > 500 m (i.e. not very accurate)), to < 1 m, etc.|^srn:&lt;namespace&gt;:reference-data\/QuantitativeAccuracyBand:[^:]+:[0-9]*$|(No format)|(No example)
SpatialLocation.QualitativeSpatialAccuracyTypeID|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|string|optional|Qualitative Spatial Accuracy Type Id|A qualitative description of the quality of a spatial location, e.g. unverifiable, not verified, basic validation.|^srn:&lt;namespace&gt;:reference-data\/QualitativeSpatialAccuracyType:[^:]+:[0-9]*$|(No format)|(No example)
SpatialLocation.CoordinateQualityCheckPerformedBy|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|string|optional|Coordinate Quality Check Performed By|The user who performed the Quality Check.|(No pattern)|(No format)|(No example)
SpatialLocation.CoordinateQualityCheckDateTime|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|string|optional|Coordinate Quality Check Date Time|The date of the Quality Check.|(No pattern)|date-time|(No example)
SpatialLocation.CoordinateQualityCheckRemark|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|string|optional|Coordinate Quality Check Remark|Freetext remark on Quality Check.|(No pattern)|(No format)|(No example)
SpatialLocation.Coordinates[].x|[AbstractCoordinates.1.0.0](AbstractCoordinates.1.0.0.md)|number|optional|X|x is Easting or Longitude.|(No pattern)|(No format)|(No example)
SpatialLocation.Coordinates[].y|[AbstractCoordinates.1.0.0](AbstractCoordinates.1.0.0.md)|number|optional|Y|y is Northing or Latitude.|(No pattern)|(No format)|(No example)
SpatialLocation.SpatialParameterTypeID|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|string|optional|Spatial Parameter Type Id|A type of spatial representation of an object, often general (e.g. an Outline, which could be applied to Field, Reservoir, Facility, etc.) or sometimes specific (e.g. Onshore Outline, State Offshore Outline, Federal Offshore Outline, 3 spatial representations that may be used by Countries).|^srn:&lt;namespace&gt;:reference-data\/SpatialParameterType:[^:]+:[0-9]*$|(No format)|(No example)
SpatialLocation.SpatialGeometryTypeID|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|string|optional|Spatial Geometry Type Id|Indicates the expected look of the SPATIAL_PARAMETER_TYPE, e.g. a point, a line, a polyline (e.g. coastline, made up of vertexes), an area, a volume. E.g. a Well Surface is a point (an identifiable feature in its own right), a coastline could be a polyline.|^srn:&lt;namespace&gt;:reference-data\/SpatialGeometryType:[^:]+:[0-9]*$|(No format)|(No example)
SpatialLocation.VerticalCRSID|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|string|optional|Vertical Crsid|Vertical CRS.|^srn:&lt;namespace&gt;:reference-data\/VerticalCRS:[^:]+:[0-9]*$|(No format)|(No example)
SpatialLocation.HorizontalCRSID|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|string|optional|Horizontal Crsid|Horizontal CRS.|^srn:&lt;namespace&gt;:reference-data\/HorizontalCRS:[^:]+:[0-9]*$|(No format)|(No example)
SpatialLocation.Elevation|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|number|optional|Elevation|The elevation of the measured coordinates above the datum expressed by the VerticalCRS.|(No pattern)|(No format)|(No example)
SpatialLocation.HeightAboveGroundLevel|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|number|optional|Height Above Ground Level|The height of the measured coordinates above the ground.|(No pattern)|(No format)|(No example)
SpatialLocation.HeightAboveGroundLevelUOMID|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|string|optional|Height Above Ground Level Uomid|Unit of Measure for the height above ground level.|^srn:&lt;namespace&gt;:reference-data\/UnitOfMeasure:[^:]+:[0-9]*$|(No format)|(No example)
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
ProjectSpecification[].EffectiveDateTime| |string|optional|Effective Date Time|The date and time at which a ProjectSpecification becomes effective.|(No pattern)|date-time|(No example)
ProjectSpecification[].TerminationDateTime| |string|optional|Termination Date Time|The date and time at which a ProjectSpecification is no longer in effect.|(No pattern)|date-time|(No example)
ProjectSpecification[].ProjectSpecificationQuantity| |number|optional|Project Specification Quantity|The value for the specified parameter type.|(No pattern)|(No format)|(No example)
ProjectSpecification[].ProjectSpecificationDateTime| |string|optional|Project Specification Date Time|The actual date and time value of the parameter.  ISO format permits specification of time or date only.|(No pattern)|date-time|(No example)
ProjectSpecification[].ProjectSpecificationIndicator| |boolean|optional|Project Specification Indicator|The actual indicator value of the parameter.|(No pattern)|(No format)|(No example)
ProjectSpecification[].ProjectSpecificationText| |string|optional|Project Specification Text|The actual text value of the parameter.|(No pattern)|(No format)|(No example)
ProjectSpecification[].UnitOfMeasureID| |string|optional|Unit Of Measure Id|The unit for the quantity parameter if overriding the default for this ParameterType, like metre (m in SI units system) for quantity Length.|^srn:&lt;namespace&gt;:reference-data\/UnitOfMeasure:[^:]+:[0-9]*$|(No format)|(No example)
ProjectSpecification[].ParameterTypeID| |string|optional|Parameter Type Id|Parameter type of property or characteristic.|^srn:&lt;namespace&gt;:reference-data\/ParameterType:[^:]+:[0-9]*$|(No format)|(No example)
ProjectState[].EffectiveDateTime| |string|optional|Effective Date Time|The date and time at which the state becomes effective.|(No pattern)|date-time|(No example)
ProjectState[].TerminationDateTime| |string|optional|Termination Date Time|The date and time at which the state is no longer in effect.|(No pattern)|date-time|(No example)
ProjectState[].ProjectStateTypeID| |string|optional|Project State Type Id|The Project life cycle state from planning to completion.|^srn:&lt;namespace&gt;:reference-data\/ProjectStateType:[^:]+:[0-9]*$|(No format)|(No example)
 
[Back to Overview README](../README.md)
 
 
# E-R Diagram AbstractProject
 
![AbstractProject.1.0.0](../_diagrams/abstract/AbstractProject.1.0.0.png)
 
 
[Back to Overview README](../README.md)
 