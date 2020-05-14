# AbstractGeoPlayContext
A single, typed Play entity reference, which is 'abstracted' to AbstractGeoContext and then aggregated by GeoContexts properties.
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----
PlayID| |string|optional|Play Id|Reference to the play.|srn:master-data/Play:[^:]+:[0-9]*$|(No format)|(No example)
GeoTypeID| |string|optional|Geo Type Id|The PlayType reference of the Play (via PlayID) for application convenience.|srn:reference-data/PlayType:[^:]+:[0-9]*$|(No format)|(No example)
 
[Back to Overview README](../README.md)
 
 
# E-R Diagram AbstractGeoPlayContext
 
![AbstractGeoPlayContext](AbstractGeoPlayContext.png)
 
 
[Back to Overview README](../README.md)
 