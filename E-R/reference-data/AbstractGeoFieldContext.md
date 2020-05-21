# AbstractGeoFieldContext
A single, typed field entity reference, which is 'abstracted' to AbstractGeoContext and then aggregated by GeoContexts properties.
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----
FieldID referring to [Field](../master-data/Field.md)| |string|optional|Field Id|Reference to Field.|^srn:&lt;namespace&gt;:master-data\/Field:[^:]+:[0-9]*$|(No format)|(No example)
GeoTypeID| |const string|optional|Geo Type Id|The fixed type 'Field' for this AbstractGeoFieldContext.|Field|(No format)|Field
 
[Back to Overview README](../README.md)
 
 
# E-R Diagram AbstractGeoFieldContext
 
![AbstractGeoFieldContext](AbstractGeoFieldContext.png)
 
 
[Back to Overview README](../README.md)
 