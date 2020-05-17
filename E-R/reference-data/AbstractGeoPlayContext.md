# AbstractGeoPlayContext
A single, typed Play entity reference, which is 'abstracted' to AbstractGeoContext and then aggregated by GeoContexts properties.
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----
PlayID referring to [Play](../master-data/Play.md)| |string|optional|Play Id|Reference to the play.|^srn:&lt;namespace&gt;:master-data\/Play:[^:]+:[0-9]*$|(No format)|(No example)
GeoTypeID referring to [PlayType](PlayType.md)| |string|optional|Geo Type Id|The PlayType reference of the Play (via PlayID) for application convenience.|^srn:&lt;namespace&gt;:reference-data\/PlayType:[^:]+:[0-9]*$|(No format)|(No example)
 
[Back to Overview README](../README.md)
 
 
# E-R Diagram AbstractGeoPlayContext
 
![AbstractGeoPlayContext](AbstractGeoPlayContext.png)
 
 
[Back to Overview README](../README.md)
 