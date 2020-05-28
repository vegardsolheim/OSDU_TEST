# AbstractGeoPoliticalContext
A single, typed geo-political entity reference, which is 'abstracted' to AbstractGeoContext and then aggregated by GeoContexts properties.
* Link to [Authoring Schema AbstractGeoPoliticalContext.1.0.0](../../Authoring/abstract/AbstractGeoPoliticalContext.1.0.0.json)
* Link to [Generated Schema AbstractGeoPoliticalContext.1.0.0](../../Generated/abstract/AbstractGeoPoliticalContext.1.0.0.json)
 
[Back to Overview README](../README.md)
 
## Table of AbstractGeoPoliticalContext Properties (Version 1.0.0)
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----
GeoPoliticalEntityID| |string|optional|Geo Political Entity Id|Reference to GeoPoliticalEntity.|^srn:&lt;namespace&gt;:master-data\/GeoPoliticalEntity:[^:]+:[0-9]*$|(No format)|(No example)
GeoTypeID| |string|optional|Geo Type Id|The GeoPoliticalEntityType reference of the GeoPoliticalEntity (via GeoPoliticalEntityID) for application convenience.|^srn:&lt;namespace&gt;:reference-data\/GeoPoliticalEntityType:[^:]+:[0-9]*$|(No format)|(No example)
 
[Back to Overview README](../README.md)
 
 
# E-R Diagram AbstractGeoPoliticalContext
 
![AbstractGeoPoliticalContext.1.0.0](../_diagrams/abstract/AbstractGeoPoliticalContext.1.0.0.png)
 
 
[Back to Overview README](../README.md)
 