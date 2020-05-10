# AbstractGeoBasinContext
A single, typed field entity reference, which is aggregated by AbstractGeoContext.
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----
BasinID referring to [Basin](../master-data/Basin.md)| |string|optional|Basin Id|Reference to Basin.|srn:master-data/Basin:[^:]+:[0-9]*$|(No format)|(No example)
GeoTypeID referring to [BasinType](BasinType.md)| |string|optional|Geo Type Id|High level classification of the geological characteristics of the Basin; for example, Foothills, Active Margin, Passive Margin, etc.|srn:reference-data/BasinType:[^:]+:[0-9]*$|(No format)|(No example)
 
[Back to Overview README](../README.md)
 
 
# E-R Diagram AbstractGeoBasinContext
 
![AbstractGeoBasinContext](AbstractGeoBasinContext.png)
 
 
[Back to Overview README](../README.md)
 