<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# AbstractFacilityEvent 
A significant occurrence in the life of a facility, which often changes its state, or the state of one of its components. It can describe a point-in-time (event) or a time interval of a specific type (FacilityEventType).
* Link to &rarr; [Authoring Schema AbstractFacilityEvent.1.0.0](../../Authoring/abstract/AbstractFacilityEvent.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractFacilityEvent.1.0.0](../../Generated/abstract/AbstractFacilityEvent.1.0.0.json)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
## Table of AbstractFacilityEvent Properties (Version 1.0.0)
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Skipped for Indexing|Derived|Natural key|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----
FacilityEventTypeID &rarr; [FacilityEventType](../reference-data/FacilityEventType.1.0.0.md)| |string|optional|Facility Event Type Id|The facility event type is a picklist. Examples: 'Permit', 'Spud', 'Abandon', etc.|^srn:&lt;namespace&gt;:reference-data\/FacilityEventType:[^:]+:[0-9]*$ &rarr; [FacilityEventType](../reference-data/FacilityEventType.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
EffectiveDateTime| |string|optional|Effective Date Time|The date and time at which the event took place or takes effect.|(No pattern)|date-time|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
TerminationDateTime| |string|optional|Termination Date Time|The date and time at which the event is no longer in effect. For point-in-time events the 'TerminationDateTime' must be set equal to 'EffectiveDateTime'. Open time intervals have an absent 'TerminationDateTime'.|(No pattern)|date-time|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# AbstractFacilityEvent.1.0.0 Usage

Usage Kind|Target Entity|Target Property|Cardinality
-----|-----|-----|-----
included by | [AbstractFacility.1.0.0](AbstractFacility.1.0.0.md) | FacilityEvent | many (as array)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
 
# E-R Diagram AbstractFacilityEvent
 
![AbstractFacilityEvent.1.0.0](../_diagrams/abstract/AbstractFacilityEvent.1.0.0.png)
 
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
# Copyright Notice
_**Copyright 2020, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._