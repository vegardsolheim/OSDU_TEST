<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# AbstractGeoFieldContext 
A single, typed field entity reference, which is 'abstracted' to AbstractGeoContext and then aggregated by GeoContexts properties.
* Link to &rarr; [Authoring Schema AbstractGeoFieldContext.1.0.0](../../Authoring/abstract/AbstractGeoFieldContext.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractGeoFieldContext.1.0.0](../../Generated/abstract/AbstractGeoFieldContext.1.0.0.json)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
## Table of AbstractGeoFieldContext Properties (Version 1.0.0)
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----
FieldID &rarr; [Field](../master-data/Field.1.0.0.md)| |string|optional|Field Id|Reference to Field.|^srn:&lt;namespace&gt;:master-data\/Field:[^:]+:[0-9]*$ &rarr; [Field](../master-data/Field.1.0.0.md)|(No format)|(No example)
GeoTypeID| |const string|optional|Geo Type Id|The fixed type 'Field' for this AbstractGeoFieldContext.|Field|(No format)|Field
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
 
# E-R Diagram AbstractGeoFieldContext
 
![AbstractGeoFieldContext.1.0.0](../_diagrams/abstract/AbstractGeoFieldContext.1.0.0.png)
 
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 