<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# AbstractGeoBasinContext 
A single, typed basin entity reference, which is 'abstracted' to AbstractGeoContext and then aggregated by GeoContexts properties.
* Link to &rarr; [Authoring Schema AbstractGeoBasinContext.1.0.0](../../Authoring/abstract/AbstractGeoBasinContext.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractGeoBasinContext.1.0.0](../../Generated/abstract/AbstractGeoBasinContext.1.0.0.json)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
## Table of AbstractGeoBasinContext Properties (Version 1.0.0)
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----
BasinID &rarr; [Basin](../master-data/Basin.1.0.0.md)| |string|optional|Basin Id|Reference to Basin.|^srn:&lt;namespace&gt;:master-data\/Basin:[^:]+:[0-9]*$ &rarr; [Basin](../master-data/Basin.1.0.0.md)|(No format)|(No example)
GeoTypeID &rarr; [BasinType](../reference-data/BasinType.1.0.0.md)| |string|optional|Geo Type Id|The BasinType reference of the Basin (via BasinID) for application convenience.|^srn:&lt;namespace&gt;:reference-data\/BasinType:[^:]+:[0-9]*$ &rarr; [BasinType](../reference-data/BasinType.1.0.0.md)|(No format)|(No example)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
 
# E-R Diagram AbstractGeoBasinContext
 
![AbstractGeoBasinContext.1.0.0](../_diagrams/abstract/AbstractGeoBasinContext.1.0.0.png)
 
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 