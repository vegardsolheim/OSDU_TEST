<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# AbstractAliasNames 
A list of alternative names for an object.  The preferred name is in a separate, scalar property.  It may or may not be repeated in the alias list, though a best practice is to include it if the list is present, but to omit the list if there are no other names.  Note that the abstract entity is an array so the $ref to it is a simple property reference.
* Link to &rarr; [Authoring Schema AbstractAliasNames.1.0.0](../../Authoring/abstract/AbstractAliasNames.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractAliasNames.1.0.0](../../Generated/abstract/AbstractAliasNames.1.0.0.json)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
## Table of AbstractAliasNames Properties (Version 1.0.0)
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Skipped for Indexing|Derived|Natural key|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----
AliasName| |string|optional|Alias Name|Alternative Name value of defined name type for an object.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
AliasNameTypeID &rarr; [AliasNameType](../reference-data/AliasNameType.1.0.0.md)| |string|optional|Alias Name Type Id|A classification of alias names such as by role played or type of source, such as regulatory name, regulatory code, company code, international standard name, etc.|^srn:&lt;namespace&gt;:reference-data\/AliasNameType:[^:]+:[0-9]*$ &rarr; [AliasNameType](../reference-data/AliasNameType.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
DefinitionOrganisationID &rarr; [Organisation](../master-data/Organisation.1.0.0.md)| |string|optional|Definition Organisation Id|Organisation that provided the name (the source).|^srn:&lt;namespace&gt;:master-data\/Organisation:[^:]+:[0-9]*$ &rarr; [Organisation](../master-data/Organisation.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
EffectiveDateTime| |string|optional|Effective Date Time|The date and time when an alias name becomes effective.|(No pattern)|date-time|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
TerminationDateTime| |string|optional|Termination Date Time|The data and time when an alias name is no longer in effect.|(No pattern)|date-time|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# AbstractAliasNames.1.0.0 Usage

Usage Kind|Target Entity|Target Property|Cardinality
-----|-----|-----|-----
included by | [AbstractFacility.1.0.0](AbstractFacility.1.0.0.md) | FacilityNameAlias | many (as array)
included by | [AbstractProject.1.0.0](AbstractProject.1.0.0.md) | ProjectNames | many (as array)
included by | [AbstractReferenceType.1.0.0](AbstractReferenceType.1.0.0.md) | NameAlias | many (as array)
included by | [Basin.1.0.0](../master-data/Basin.1.0.0.md) | BasinNameAlias | many (as array)
included by | [Field.1.0.0](../master-data/Field.1.0.0.md) | FieldNameAlias | many (as array)
included by | [GeoPoliticalEntity.1.0.0](../master-data/GeoPoliticalEntity.1.0.0.md) | GeoPoliticalEntityNameAlias | many (as array)
included by | [Organisation.1.0.0](../master-data/Organisation.1.0.0.md) | OrganisationNameAlias | many (as array)
included by | [Play.1.0.0](../master-data/Play.1.0.0.md) | PlayNameAlias | many (as array)
included by | [Prospect.1.0.0](../master-data/Prospect.1.0.0.md) | ProspectNameAlias | many (as array)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
 
# E-R Diagram AbstractAliasNames
 
![AbstractAliasNames.1.0.0](../_diagrams/abstract/AbstractAliasNames.1.0.0.png)
 
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
# Copyright Notice
_**Copyright 2020, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._