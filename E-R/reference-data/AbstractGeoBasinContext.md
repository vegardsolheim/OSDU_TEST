# AbstractGeoBasinContext
A single, typed basin entity reference, which is 'abstracted' to AbstractGeoContext and then aggregated by GeoContexts properties.
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----
BasinID referring to [Basin](../master-data/Basin.md)| |string|optional|Basin Id|Reference to Basin.|^srn:&lt;namespace&gt;:master-data\/Basin:[^:]+:[0-9]*$|(No format)|(No example)
GeoTypeID referring to [BasinType](BasinType.md)| |string|optional|Geo Type Id|The BasinType reference of the Basin (via BasinID) for application convenience.|^srn:&lt;namespace&gt;:reference-data\/BasinType:[^:]+:[0-9]*$|(No format)|(No example)
 
[Back to Overview README](../README.md)
 
 
# E-R Diagram AbstractGeoBasinContext
 
![AbstractGeoBasinContext](AbstractGeoBasinContext.png)
 
 
[Back to Overview README](../README.md)
 