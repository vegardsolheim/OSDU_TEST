<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# AbstractWellboreDrillingReason 
Purpose for drilling a wellbore, which often is an indication of the level of risk.
* Link to &rarr; [Authoring Schema AbstractWellboreDrillingReason.1.0.0](../../Authoring/abstract/AbstractWellboreDrillingReason.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractWellboreDrillingReason.1.0.0](../../Generated/abstract/AbstractWellboreDrillingReason.1.0.0.json)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
## Table of AbstractWellboreDrillingReason Properties (Version 1.0.0)
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----
DrillingReasonTypeID &rarr; [DrillingReasonType](../reference-data/DrillingReasonType.1.0.0.md)| |string|optional|Drilling Reason Type Id|Identifier of the drilling reason type for the corresponding time period.|^srn:&lt;namespace&gt;:reference-data\/DrillingReasonType:[^:]+:[0-9]*$ &rarr; [DrillingReasonType](../reference-data/DrillingReasonType.1.0.0.md)|(No format)|(No example)
EffectiveDateTime| |string|optional|Effective Date Time|The date and time at which the event becomes effective.|(No pattern)|date-time|(No example)
TerminationDateTime| |string|optional|Termination Date Time|The date and time at which the event is no longer in effect.|(No pattern)|date-time|(No example)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
 
# E-R Diagram AbstractWellboreDrillingReason
 
![AbstractWellboreDrillingReason.1.0.0](../_diagrams/abstract/AbstractWellboreDrillingReason.1.0.0.png)
 
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 