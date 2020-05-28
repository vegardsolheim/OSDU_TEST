# AbstractGeoProspectContext
A single, typed Prospect entity reference, which is 'abstracted' to AbstractGeoContext and then aggregated by GeoContexts properties.
* Link to [Authoring Schema AbstractGeoProspectContext.1.0.0](../../Authoring/abstract/AbstractGeoProspectContext.1.0.0.json)
* Link to [Generated Schema AbstractGeoProspectContext.1.0.0](../../Generated/abstract/AbstractGeoProspectContext.1.0.0.json)
 
[Back to Overview README](../README.md)
 
## Table of AbstractGeoProspectContext Properties (Version 1.0.0)
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----
ProspectID| |string|optional|Prospect Id|Reference to the prospect.|^srn:&lt;namespace&gt;:master-data\/Prospect:[^:]+:[0-9]*$|(No format)|(No example)
GeoTypeID| |string|optional|Geo Type Id|The ProspectType reference of the Prospect (via ProspectID) for application convenience.|^srn:&lt;namespace&gt;:reference-data\/ProspectType:[^:]+:[0-9]*$|(No format)|(No example)
 
[Back to Overview README](../README.md)
 
 
# E-R Diagram AbstractGeoProspectContext
 
![AbstractGeoProspectContext.1.0.0](../_diagrams/abstract/AbstractGeoProspectContext.1.0.0.png)
 
 
[Back to Overview README](../README.md)
 