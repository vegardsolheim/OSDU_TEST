<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# AbstractReferenceType 
Generic reference object containing the universal properties of reference data, especially the ones commonly thought of as Types
* Link to &rarr; [Authoring Schema AbstractReferenceType.1.0.0](../../Authoring/abstract/AbstractReferenceType.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractReferenceType.1.0.0](../../Generated/abstract/AbstractReferenceType.1.0.0.json)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
## Table of AbstractReferenceType Properties (Version 1.0.0)
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Skipped for Indexing|Derived|Natural key|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----
Name| |string|optional|Name|The name of the entity instance.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|1|(No example)
NameAlias[].AliasName|[AbstractAliasNames.1.0.0](AbstractAliasNames.1.0.0.md)|string|optional|Alias Name|Alternative Name value of defined name type for an object.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
NameAlias[].AliasNameTypeID &rarr; [AliasNameType](../reference-data/AliasNameType.1.0.0.md)|[AbstractAliasNames.1.0.0](AbstractAliasNames.1.0.0.md)|string|optional|Alias Name Type Id|A classification of alias names such as by role played or type of source, such as regulatory name, regulatory code, company code, international standard name, etc.|^srn:&lt;namespace&gt;:reference-data\/AliasNameType:[^:]+:[0-9]*$ &rarr; [AliasNameType](../reference-data/AliasNameType.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
NameAlias[].DefinitionOrganisationID &rarr; [Organisation](../master-data/Organisation.1.0.0.md)|[AbstractAliasNames.1.0.0](AbstractAliasNames.1.0.0.md)|string|optional|Definition Organisation Id|Organisation that provided the name (the source).|^srn:&lt;namespace&gt;:master-data\/Organisation:[^:]+:[0-9]*$ &rarr; [Organisation](../master-data/Organisation.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
NameAlias[].EffectiveDateTime|[AbstractAliasNames.1.0.0](AbstractAliasNames.1.0.0.md)|string|optional|Effective Date Time|The date and time when an alias name becomes effective.|(No pattern)|date-time|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
NameAlias[].TerminationDateTime|[AbstractAliasNames.1.0.0](AbstractAliasNames.1.0.0.md)|string|optional|Termination Date Time|The data and time when an alias name is no longer in effect.|(No pattern)|date-time|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
ID| |string|optional|Id|Surrogate key to uniquely identify an instance in a domain list.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
InactiveIndicator| |boolean|optional|Inactive Indicator|This is set to T (True) if the instance is no longer in use.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
Description| |string|optional|Description|The text which describes a NAME TYPE in detail.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
Code| |string|optional|Code|The abbreviation or mnemonic for a reference type if defined. Example: WELL and WLBR.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|0|(No example)
AttributionAuthority| |string|optional|Attribution Authority|Name of the authority, or organisation, which governs the entity value and from which it is sourced.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
AttributionPublication| |string|optional|Attribution Publication|Name, URL, or other identifier of the publication, or repository, of the attribution source organisation from which the entity value is sourced.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
AttributionRevision| |string|optional|Attribution Revision|The distinct instance of the attribution publication, by version number, sequence number, date of publication, etc., that was used for the entity value.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
 
# E-R Diagram AbstractReferenceType
 
![AbstractReferenceType.1.0.0](../_diagrams/abstract/AbstractReferenceType.1.0.0.png)
 
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
# Copyright Notice
_**Copyright 2020, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._