<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# Abstract Tubular Component Hole Opener [Status: Accepted]
Hole Opener Component Schema. Describes the hole-opener tool (often called a ‘reamer’) used on the tubular string. Based on the WITSML Tubular 'HoleOpener' ComplexType
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractTubularComponentHoleOpener:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M25.5, tag v0.28.5
* Link to &rarr; Proposal workbook [AbstractTubularComponentHoleOpener.1.0.0.xlsx](../../Proposals/abstract/AbstractTubularComponentHoleOpener.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema AbstractTubularComponentHoleOpener.1.0.0.json](../../Authoring/abstract/AbstractTubularComponentHoleOpener.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractTubularComponentHoleOpener.1.0.0.json](../../Generated/abstract/AbstractTubularComponentHoleOpener.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource AbstractTubularComponentHoleOpener.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/abstract/AbstractTubularComponentHoleOpener.1.0.0.json)

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams Abstract Tubular Component Hole Opener


## Outgoing Relationships for Abstract Tubular Component Hole Opener

![Abstract Tubular Component Hole Opener](../_diagrams/abstract/AbstractTubularComponentHoleOpener.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Abstract Tubular Component Hole Opener Referenced by other Entities

![Abstract Tubular Component Hole Opener](../_diagrams/abstract/AbstractTubularComponentHoleOpener.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Abstract Tubular Component Hole Opener Properties

## Table of Abstract Tubular Component Hole Opener Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|HoleOpenerTypeID<br> &rarr; [HoleOpenerType](../reference-data/HoleOpenerType.1.0.0.md)| |string|optional|Hole Opener Type Identifier|Type of hole opener - Under reamer or fixed blade.|<code>^[\w\-\.]+:reference-data\-\-HoleOpenerType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [HoleOpenerType](../reference-data/HoleOpenerType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|NumCutters| |integer|optional|Number of Cutters|Number of cutters on the tool.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|HoleOpenerDiameter| |number|optional|Hole Opener Diameter|Diameter of the reamer.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|HoleOpenerDiameterMaximum| |number|optional|Hole Opener Diameter Maximum|Maximum extended size of the hole opener when the arms are extended.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|FishneckLength| |number|optional|Fishneck Length|Fishneck length of the hole opener. Dimension supplied by manufacturer. This dimension is used with the retrieval tool in case item is lost in hole.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|FlowRatePercent| |number|optional|Flow Rate Percent|Flow rate percent across the tool|(No pattern)|(No format)|UOM:dimensionless|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|TotalFlowArea| |number|optional|Total Flow Area|Total Flow Area across the nozzles (jets)|(No pattern)|(No format)|UOM:area|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|PluggedPercent| |number|optional|Plugged Percent|% of the Hole Opener Nozzles plugged on retrieval of the tool|(No pattern)|(No format)|UOM:dimensionless|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractTubularComponentHoleOpener.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Included by | [TubularComponent.2.4.0](../master-data/TubularComponent.2.4.0.md) | HoleOpener | one |  |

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