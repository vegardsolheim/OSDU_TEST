# AbstractGeoPoliticalContext
A single, typed geo-political entity reference, which is 'abstracted' to AbstractGeoContext and then aggregated by GeoContexts properties.
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----
GeoPoliticalEntityID referring to [GeoPoliticalEntity](../master-data/GeoPoliticalEntity.md)| |string|optional|Geo Political Entity Id|Reference to GeoPoliticalEntity.|^srn:&lt;namespace&gt;:master-data\/GeoPoliticalEntity:[^:]+:[0-9]*$|(No format)|(No example)
GeoTypeID referring to [GeoPoliticalEntityType](GeoPoliticalEntityType.md)| |string|optional|Geo Type Id|The GeoPoliticalEntityType reference of the GeoPoliticalEntity (via GeoPoliticalEntityID) for application convenience.|^srn:&lt;namespace&gt;:reference-data\/GeoPoliticalEntityType:[^:]+:[0-9]*$|(No format)|(No example)
 
[Back to Overview README](../README.md)
 
 
# E-R Diagram AbstractGeoPoliticalContext
 
![AbstractGeoPoliticalContext](AbstractGeoPoliticalContext.png)
 
 
[Back to Overview README](../README.md)
 