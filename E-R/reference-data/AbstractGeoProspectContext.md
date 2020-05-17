# AbstractGeoProspectContext
A single, typed Prospect entity reference, which is 'abstracted' to AbstractGeoContext and then aggregated by GeoContexts properties.
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----
ProspectID referring to [Prospect](../master-data/Prospect.md)| |string|optional|Prospect Id|Reference to the prospect.|^srn:&lt;namespace&gt;:master-data\/Prospect:[^:]+:[0-9]*$|(No format)|(No example)
GeoTypeID referring to [ProspectType](ProspectType.md)| |string|optional|Geo Type Id|The ProspectType reference of the Prospect (via ProspectID) for application convenience.|^srn:&lt;namespace&gt;:reference-data\/ProspectType:[^:]+:[0-9]*$|(No format)|(No example)
 
[Back to Overview README](../README.md)
 
 
# E-R Diagram AbstractGeoProspectContext
 
![AbstractGeoProspectContext](AbstractGeoProspectContext.png)
 
 
[Back to Overview README](../README.md)
 