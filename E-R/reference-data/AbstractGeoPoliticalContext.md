# AbstractGeoPoliticalContext
A single, typed geo-political entity reference, which is aggregated by AbstractGeoContext.
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----
GeoPoliticalEntityID referring to [GeoPoliticalEntity](../master-data/GeoPoliticalEntity.md)| |string|optional|Geo Political Entity Id|Reference to GeoPoliticalEntity.|srn:master-data/GeoPoliticalEntity:[^:]+:[0-9]*$|(No format)|(No example)
GeoTypeID referring to [GeoPoliticalEntityType](GeoPoliticalEntityType.md)| |string|optional|Geo Type Id|The kind of area such as Country or Block, duplicated here from GeoPoliticalEntity object for application convenience.|srn:reference-data/GeoPoliticalEntityType:[^:]+:[0-9]*$|(No format)|(No example)
 
[Back to Overview README](../README.md)
 
 
# E-R Diagram AbstractGeoPoliticalContext
 
![AbstractGeoPoliticalContext](AbstractGeoPoliticalContext.png)
 
 
[Back to Overview README](../README.md)
 