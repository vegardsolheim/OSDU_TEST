# AbstractFacilityOperator
The organisation that was responsible for a facility at some point in time.
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----
FacilityOperatorOrganisationID referring to [Organisation](../master-data/Organisation.md)| |string|optional|Facility Operator Organisation Id|The company that currently operates, or previously operated the facility|^srn:&lt;namespace&gt;:master-data\/Organisation:[^:]+:[0-9]*$|(No format)|(No example)
EffectiveDateTime| |string|optional|Effective Date Time|The date and time at which the facility operator becomes effective.|(No pattern)|date-time|(No example)
TerminationDateTime| |string|optional|Termination Date Time|The date and time at which the facility operator is no longer in effect.|(No pattern)|date-time|(No example)
 
[Back to Overview README](../README.md)
 
 
# E-R Diagram AbstractFacilityOperator
 
![AbstractFacilityOperator](AbstractFacilityOperator.png)
 
 
[Back to Overview README](../README.md)
 