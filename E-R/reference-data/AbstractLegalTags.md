# Legal Meta Data
Legal meta data like legal tags, relevant other countries, legal status.
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----
LegalTags[]| |string|required|Legal Tags|The list of legal tags.|(No pattern)|(No format)|(No example)
OtherRelevantDataCountries[]| |string|required|Other Relevant Data Countries|The list of other relevant data countries.|^srn:&lt;namespace&gt;:master-data\/GeoPoliticalEntity:[^:]+:[0-9]*$|(No format)|(No example)
Status| |string|optional|Legal Status|The legal status.|^srn:&lt;namespace&gt;:reference-data\/LegalStatus:[^:]+:[0-9]*$|(No format)|(No example)
 
[Back to Overview README](../README.md)
 
 
# E-R Diagram AbstractLegalTags
 
![AbstractLegalTags](AbstractLegalTags.png)
 
 
[Back to Overview README](../README.md)
 