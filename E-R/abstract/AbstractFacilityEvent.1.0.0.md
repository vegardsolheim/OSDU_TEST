<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# AbstractFacilityEvent 
A significant occurrence in the life of a facility, which often changes its state, or the state of one of its components.
* Link to &rarr; [Authoring Schema AbstractFacilityEvent.1.0.0](../../Authoring/abstract/AbstractFacilityEvent.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractFacilityEvent.1.0.0](../../Generated/abstract/AbstractFacilityEvent.1.0.0.json)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
## Table of AbstractFacilityEvent Properties (Version 1.0.0)
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----
FacilityEventTypeID &rarr; [FacilityEventType](../reference-data/FacilityEventType.1.0.0.md)| |string|optional|Facility Event Type Id|The facility event type is a picklist. Examples: Propose, Completion, Entry Date etc.|^srn:&lt;namespace&gt;:reference-data\/FacilityEventType:[^:]+:[0-9]*$ &rarr; [FacilityEventType](../reference-data/FacilityEventType.1.0.0.md)|(No format)|(No example)
EffectiveDateTime| |string|optional|Effective Date Time|The date and time at which the event becomes effective.|(No pattern)|date-time|(No example)
TerminationDateTime| |string|optional|Termination Date Time|The date and time at which the event is no longer in effect.|(No pattern)|date-time|(No example)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
 
# E-R Diagram AbstractFacilityEvent
 
![AbstractFacilityEvent.1.0.0](../_diagrams/abstract/AbstractFacilityEvent.1.0.0.png)
 
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 