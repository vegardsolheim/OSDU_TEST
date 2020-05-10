# AbstractGeoFieldContext
A single, typed field entity reference, which is aggregated by AbstractGeoContext.
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----
FieldID referring to [Field](../master-data/Field.md)| |string|optional|Field Id|Reference to Field.|srn:master-data/Field:[^:]+:[0-9]*$|(No format)|(No example)
GeoTypeID| |const string|optional|Geo Type Id|The fixed type Field for this AbstractGeoFieldContext.|Field|(No format)|Field
 
[Back to Overview README](../README.md)
 
 
# E-R Diagram AbstractGeoFieldContext
 
![AbstractGeoFieldContext](AbstractGeoFieldContext.png)
 
 
[Back to Overview README](../README.md)
 