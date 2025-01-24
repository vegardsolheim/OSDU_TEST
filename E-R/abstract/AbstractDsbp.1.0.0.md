<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# Abstract dsbp Properties [Status: Pending]
Standard bp dsbp properties applied by the dsbp source system. This is a schema fragment that can be reused by bp custom sidecar schemas.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractDsbp:1.0.0`
* Schema status: DEVELOPMENT
* First deployed with milestone M25.4, tag v0.28.4
* Link to &rarr; Proposal workbook [AbstractDsbp.1.0.0.xlsx](../../Proposals/abstract/AbstractDsbp.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema AbstractDsbp.1.0.0.json](../../Authoring/abstract/AbstractDsbp.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractDsbp.1.0.0.json](../../Generated/abstract/AbstractDsbp.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource AbstractDsbp.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/abstract/AbstractDsbp.1.0.0.json)

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams Abstract dsbp Properties


## Outgoing Relationships for Abstract dsbp Properties

![Abstract dsbp Properties](../_diagrams/abstract/AbstractDsbp.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Abstract dsbp Properties Referenced by other Entities

![Abstract dsbp Properties](../_diagrams/abstract/AbstractDsbp.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Abstract dsbp Properties Properties

## Table of Abstract dsbp Properties Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|Comments| |string|optional|Comments|Comments captured within the dsbp source system.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|CreatedBy| |string|optional|Created By|The user email, the application ID or the name of the application that created the related record in the dsbp source system.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|CreatedDate| |string|optional|Created Date|The date this record was first created in the dsbp source system.|(No pattern)|date-time|DateTime|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ChangedDate| |string|optional|Changed Date|The date this record was last changed or modified in the dsbp source system.|(No pattern)|date-time|DateTime|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ChangedBy| |string|optional|Changed By|The user email, the application ID or the name of the application that last changed this record in the dsbp source system|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractDsbp.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Included by | [BpWellboreSidecar.1.0.0](../master-data/BpWellboreSidecar.1.0.0.md) | AbstractDsbp | one |  |
| Included by | [BpWellSidecar.1.0.0](../master-data/BpWellSidecar.1.0.0.md) | AbstractDsbp | one |  |

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# About the Report

The report presents the un-wrapped schema, i.e. any schema fragment inclusions are chased and included. The nested structure of the schema is represented by a "." notation. Example:
```
{
  "PropertyBlock": {
    "NestedProperty": "Value"
  }
}
```
This results into the "Cumulative Name" `PropertyBlock.NestedProperty`.
The documentation of the `PropertyBlock` object will appear in _italic_.

DEPRECATED properties or sub-structures are marked with ~~strike through text~~.

Arrays are indicated in "Cumulative Name" by `[]`.

In some places the schema uses the `oneOf` JSON schema keyword. The array members represent schema options or alternatives. Only one option is realized in a specific record. For the documentation the alternatives are listed in the "Parent Type" column with the `oneOf[n]` label; "n" represents the running number of the option in the `oneOf` array.


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)

# Copyright Notice
_**Copyright 2025, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._