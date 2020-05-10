# AbstractGeoContext
List of area names which provide geographic context to the WPC.  This may include multiple types or multiple values of the same type.
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----
 [].GeoPoliticalEntityID|[AbstractGeoPoliticalContext](AbstractGeoPoliticalContext.md)|string|optional|Geo Political Entity Id|Reference to GeoPoliticalEntity.|srn:master-data/GeoPoliticalEntity:[^:]+:[0-9]*$|(No format)|(No example)
 [].GeoTypeID|[AbstractGeoPoliticalContext](AbstractGeoPoliticalContext.md)|string|optional|Geo Type Id|The kind of area such as Country or Block, duplicated here from GeoPoliticalEntity object for application convenience.|srn:reference-data/GeoPoliticalEntityType:[^:]+:[0-9]*$|(No format)|(No example)
 [].BasinID|[AbstractGeoBasinContext](AbstractGeoBasinContext.md)|string|optional|Basin Id|Reference to Basin.|srn:master-data/Basin:[^:]+:[0-9]*$|(No format)|(No example)
 [].GeoTypeID|[AbstractGeoBasinContext](AbstractGeoBasinContext.md)|string|optional|Geo Type Id|High level classification of the geological characteristics of the Basin; for example, Foothills, Active Margin, Passive Margin, etc.|srn:reference-data/BasinType:[^:]+:[0-9]*$|(No format)|(No example)
 [].FieldID|[AbstractGeoFieldContext](AbstractGeoFieldContext.md)|string|optional|Field Id|Reference to Field.|srn:master-data/Field:[^:]+:[0-9]*$|(No format)|(No example)
 [].GeoTypeID|[AbstractGeoFieldContext](AbstractGeoFieldContext.md)|const string|optional|Geo Type Id|The fixed type Field for this AbstractGeoFieldContext.|Field|(No format)|Field
 
[Back to Overview README](../README.md)
 
 
# E-R Diagram AbstractGeoContext
 
![AbstractGeoContext](AbstractGeoContext.png)
 
 
[Back to Overview README](../README.md)
 