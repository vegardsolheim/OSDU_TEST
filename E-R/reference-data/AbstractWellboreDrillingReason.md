# AbstractWellboreDrillingReason
Purpose for drilling a wellbore, which often is an indication of the level of risk.
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----
DrillingReasonTypeID referring to [DrillingReasonType](DrillingReasonType.md)| |string|optional|Drilling Reason Type Id|Identifier of the drilling reason type for the corresponding time period.|^srn:&lt;namespace&gt;:reference-data\/DrillingReasonType:[^:]+:[0-9]*$|(No format)|(No example)
EffectiveDateTime| |string|optional|Effective Date Time|The date and time at which the event becomes effective.|(No pattern)|date-time|(No example)
TerminationDateTime| |string|optional|Termination Date Time|The date and time at which the event is no longer in effect.|(No pattern)|date-time|(No example)
 
[Back to Overview README](../README.md)
 
 
# E-R Diagram AbstractWellboreDrillingReason
 
![AbstractWellboreDrillingReason](AbstractWellboreDrillingReason.png)
 
 
[Back to Overview README](../README.md)
 