# AbstractGeoContext
A geographic context to an entity. It can be either a reference to a GeoPoliticalEntity, Basin, Field, Play or Prospect.
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----
GeoPoliticalEntityID|[AbstractGeoPoliticalContext](AbstractGeoPoliticalContext.md)|string|optional|Geo Political Entity Id|Reference to GeoPoliticalEntity.|^srn:&lt;namespace&gt;:master-data\/GeoPoliticalEntity:[^:]+:[0-9]*$|(No format)|(No example)
GeoTypeID|[AbstractGeoPoliticalContext](AbstractGeoPoliticalContext.md)|string|optional|Geo Type Id|The GeoPoliticalEntityType reference of the GeoPoliticalEntity (via GeoPoliticalEntityID) for application convenience.|^srn:&lt;namespace&gt;:reference-data\/GeoPoliticalEntityType:[^:]+:[0-9]*$|(No format)|(No example)
BasinID|[AbstractGeoBasinContext](AbstractGeoBasinContext.md)|string|optional|Basin Id|Reference to Basin.|^srn:&lt;namespace&gt;:master-data\/Basin:[^:]+:[0-9]*$|(No format)|(No example)
GeoTypeID|[AbstractGeoBasinContext](AbstractGeoBasinContext.md)|string|optional|Geo Type Id|The BasinType reference of the Basin (via BasinID) for application convenience.|^srn:&lt;namespace&gt;:reference-data\/BasinType:[^:]+:[0-9]*$|(No format)|(No example)
FieldID|[AbstractGeoFieldContext](AbstractGeoFieldContext.md)|string|optional|Field Id|Reference to Field.|^srn:&lt;namespace&gt;:master-data\/Field:[^:]+:[0-9]*$|(No format)|(No example)
GeoTypeID|[AbstractGeoFieldContext](AbstractGeoFieldContext.md)|const string|optional|Geo Type Id|The fixed type 'Field' for this AbstractGeoFieldContext.|Field|(No format)|Field
PlayID|[AbstractGeoPlayContext](AbstractGeoPlayContext.md)|string|optional|Play Id|Reference to the play.|^srn:&lt;namespace&gt;:master-data\/Play:[^:]+:[0-9]*$|(No format)|(No example)
GeoTypeID|[AbstractGeoPlayContext](AbstractGeoPlayContext.md)|string|optional|Geo Type Id|The PlayType reference of the Play (via PlayID) for application convenience.|^srn:&lt;namespace&gt;:reference-data\/PlayType:[^:]+:[0-9]*$|(No format)|(No example)
ProspectID|[AbstractGeoProspectContext](AbstractGeoProspectContext.md)|string|optional|Prospect Id|Reference to the prospect.|^srn:&lt;namespace&gt;:master-data\/Prospect:[^:]+:[0-9]*$|(No format)|(No example)
GeoTypeID|[AbstractGeoProspectContext](AbstractGeoProspectContext.md)|string|optional|Geo Type Id|The ProspectType reference of the Prospect (via ProspectID) for application convenience.|^srn:&lt;namespace&gt;:reference-data\/ProspectType:[^:]+:[0-9]*$|(No format)|(No example)
 
[Back to Overview README](../README.md)
 
 
# E-R Diagram AbstractGeoContext
 
![AbstractGeoContext](AbstractGeoContext.png)
 
 
[Back to Overview README](../README.md)
 