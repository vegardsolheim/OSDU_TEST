<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# AbstractSampleProperties [Status: Accepted]
A nested object definition for ordinary sample properties.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractSampleProperties:1.1.0`
* Schema status: PUBLISHED
* First deployed with milestone M23.0, tag v0.26.0
* **Migration Guide (M23.0)** [`osdu:wks:AbstractSampleProperties:1.0.0` &rarr; `osdu:wks:AbstractSampleProperties:1.1.0`](../../Guides/MigrationGuides/M23.0/abstract--AbstractSampleProperties.1.0.0.md)
* Link to &rarr; Proposal workbook [AbstractSampleProperties.1.1.0.xlsx](../../Proposals/abstract/AbstractSampleProperties.1.1.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema AbstractSampleProperties.1.1.0.json](../../Authoring/abstract/AbstractSampleProperties.1.1.0.json)
* Link to &rarr; [Generated Schema AbstractSampleProperties.1.1.0.json](../../Generated/abstract/AbstractSampleProperties.1.1.0.json)
* Link to &rarr; [Community Schema Registration Resource AbstractSampleProperties.1.1.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/abstract/AbstractSampleProperties.1.1.0.json)

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams AbstractSampleProperties


## Outgoing Relationships for AbstractSampleProperties

![AbstractSampleProperties](../_diagrams/abstract/AbstractSampleProperties.1.1.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## AbstractSampleProperties Referenced by other Entities

![AbstractSampleProperties](../_diagrams/abstract/AbstractSampleProperties.1.1.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractSampleProperties Properties

## Table of AbstractSampleProperties Properties (Version 1.1.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|SampleWeight| |number|optional|Sample Weight|This captures the weight or mass of the sample.|(No pattern)|(No format)|UOM:mass|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|SampleDiameter| |number|optional|Sample Diameter|This captures the diameter of the sample. This is mostly applicable in core samples.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|SampleVolume| |number|optional|Sample Volume|This refers to the volume of the sample acquired. It is applicable to both rock and fluid samples.|(No pattern)|(No format)|UOM:volume|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|SampleLength| |number|optional|Sample Length|This refers to the length of the sample. Applicable to rock / core samples.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|SampleOrientationTypeID<br> &rarr; [SampleOrientationType](../reference-data/SampleOrientationType.1.0.1.md)| |string|optional|Sample Orientation Type ID|The kind of orientation of the rock sample with respect to the bedding or drilling direction. Typical values are Horizontal, Vertical, Axial.|<code>^[\w\-\.]+:reference-data\-\-SampleOrientationType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [SampleOrientationType](../reference-data/SampleOrientationType.1.0.1.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--SampleOrientationType:Axial:|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractSampleProperties.1.1.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Included by | [Sample.2.1.0](../master-data/Sample.2.1.0.md) | SampleProperties | one |  |
| Included by | [Sample.3.0.0](../master-data/Sample.3.0.0.md) | SampleProperties | one |  |
| Included by | [SampleChainOfCustodyEvent.1.1.0](../master-data/SampleChainOfCustodyEvent.1.1.0.md) | InitialSampleProperties | one |  |
| Included by | [SampleChainOfCustodyEvent.1.1.0](../master-data/SampleChainOfCustodyEvent.1.1.0.md) | RemainingSampleProperties | one |  |
| Included by | [SampleChainOfCustodyEvent.1.1.0](../master-data/SampleChainOfCustodyEvent.1.1.0.md) | LostSampleProperties | one |  |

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
_**Copyright 2024, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._