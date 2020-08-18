<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# AbstractWPCGroupType 
Generic reference object containing the universal grouptype properties of a Work Product Component for inclusion in data type specific Work Product Component objects
* Link to &rarr; [Authoring Schema AbstractWPCGroupType.1.0.0](../../Authoring/abstract/AbstractWPCGroupType.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractWPCGroupType.1.0.0](../../Generated/abstract/AbstractWPCGroupType.1.0.0.json)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
## Table of AbstractWPCGroupType Properties (Version 1.0.0)
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Skipped for Indexing|Derived|Natural key|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----
Files[] &rarr; [File](../file/File.1.0.0.md)| |string|optional|Files|The SRN which identifies this OSDU File resource.|^srn:&lt;namespace&gt;:file\/File:[^:]+:[0-9]*$ &rarr; [File](../file/File.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
Artefacts[].RoleID &rarr; [ArtefactRole](../reference-data/ArtefactRole.1.0.0.md)| |string|optional|Role Id|The SRN of this artefact's role.|^srn:&lt;namespace&gt;:reference-data\/ArtefactRole:[^:]+:[0-9]*$ &rarr; [ArtefactRole](../reference-data/ArtefactRole.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
Artefacts[].ResourceTypeID &rarr; [File](../file/File.1.0.0.md)| |string|optional|Resource Type Id|The SRN of the artefact's resource type.|^srn:&lt;namespace&gt;:file\/File:[^:]+:[0-9]*$ &rarr; [File](../file/File.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
Artefacts[].ResourceID &rarr; [File](../file/File.1.0.0.md)| |string|optional|Resource Id|The SRN which identifies this OSDU Artefact resource.|^srn:&lt;namespace&gt;:file\/File:[^:]+:[0-9]*$ &rarr; [File](../file/File.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
IsExtendedLoad| |boolean|optional|Is Extended Load|A flag that indicates if the work product component is undergoing an extended load.  It reflects the fact that the work product component is in an early stage and may be updated before finalization.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
IsDiscoverable| |boolean|optional|Is Discoverable|A flag that indicates if the work product component is searchable, which means covered in the search index.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
 
# E-R Diagram AbstractWPCGroupType
 
![AbstractWPCGroupType.1.0.0](../_diagrams/abstract/AbstractWPCGroupType.1.0.0.png)
 
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
# Copyright Notice
_**Copyright 2020, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._