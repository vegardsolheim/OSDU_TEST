<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# AbstractWellboreDrillingReason 
Purpose for drilling a wellbore, which often is an indication of the level of risk.
* Link to &rarr; [Authoring Schema AbstractWellboreDrillingReason.1.0.0](../../Authoring/abstract/AbstractWellboreDrillingReason.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractWellboreDrillingReason.1.0.0](../../Generated/abstract/AbstractWellboreDrillingReason.1.0.0.json)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
## Table of AbstractWellboreDrillingReason Properties (Version 1.0.0)
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Skipped for Indexing|Derived|Natural key|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----
DrillingReasonTypeID &rarr; [DrillingReasonType](../reference-data/DrillingReasonType.1.0.0.md)| |string|optional|Drilling Reason Type Id|Identifier of the drilling reason type for the corresponding time period.|^srn:&lt;namespace&gt;:reference-data\/DrillingReasonType:[^:]+:[0-9]*$ &rarr; [DrillingReasonType](../reference-data/DrillingReasonType.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
EffectiveDateTime| |string|optional|Effective Date Time|The date and time at which the event becomes effective.|(No pattern)|date-time|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
TerminationDateTime| |string|optional|Termination Date Time|The date and time at which the event is no longer in effect.|(No pattern)|date-time|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# AbstractWellboreDrillingReason.1.0.0 Usage

Usage Kind|Target Entity|Target Property|Cardinality
-----|-----|-----|-----
included by | [Wellbore.1.0.0](../master-data/Wellbore.1.0.0.md) | DrillingReason | many (as array)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
 
# E-R Diagram AbstractWellboreDrillingReason
 
![AbstractWellboreDrillingReason.1.0.0](../_diagrams/abstract/AbstractWellboreDrillingReason.1.0.0.png)
 
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
# Copyright Notice
_**Copyright 2020, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._