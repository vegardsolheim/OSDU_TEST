# AbstractFacilityEvent
A significant occurrence in the life of a facility, which often changes its state, or the state of one of its components.
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----
FacilityEventTypeID referring to [FacilityEventType](FacilityEventType.md)| |string|optional|Facility Event Type Id|The facility event type is a picklist. Examples: Propose, Completion, Entry Date etc.|^srn:&lt;namespace&gt;:reference-data\/FacilityEventType:[^:]+:[0-9]*$|(No format)|(No example)
EffectiveDateTime| |string|optional|Effective Date Time|The date and time at which the event becomes effective.|(No pattern)|date-time|(No example)
TerminationDateTime| |string|optional|Termination Date Time|The date and time at which the event is no longer in effect.|(No pattern)|date-time|(No example)
 
[Back to Overview README](../README.md)
 
 
# E-R Diagram AbstractFacilityEvent
 
![AbstractFacilityEvent](AbstractFacilityEvent.png)
 
 
[Back to Overview README](../README.md)
 