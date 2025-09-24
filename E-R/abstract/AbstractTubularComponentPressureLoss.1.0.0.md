<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# Abstract Tubular Component Pressure Loss [Status: Accepted]
Tubular Component Measured Pressure Losses - Flow rate versus Pressure
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractTubularComponentPressureLoss:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M25.5, tag v0.28.5
* Link to &rarr; Proposal workbook [AbstractTubularComponentPressureLoss.1.0.0.xlsx](../../Proposals/abstract/AbstractTubularComponentPressureLoss.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema AbstractTubularComponentPressureLoss.1.0.0.json](../../Authoring/abstract/AbstractTubularComponentPressureLoss.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractTubularComponentPressureLoss.1.0.0.json](../../Generated/abstract/AbstractTubularComponentPressureLoss.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource AbstractTubularComponentPressureLoss.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/abstract/AbstractTubularComponentPressureLoss.1.0.0.json)

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams Abstract Tubular Component Pressure Loss


## Outgoing Relationships for Abstract Tubular Component Pressure Loss

![Abstract Tubular Component Pressure Loss](../_diagrams/abstract/AbstractTubularComponentPressureLoss.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Abstract Tubular Component Pressure Loss Referenced by other Entities

![Abstract Tubular Component Pressure Loss](../_diagrams/abstract/AbstractTubularComponentPressureLoss.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Abstract Tubular Component Pressure Loss Properties

## Table of Abstract Tubular Component Pressure Loss Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|FlowRate| |number|optional|Flow Rate|Flow rate when pressure loss measured.|(No pattern)|(No format)|UOM:volume per time|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|PressureLoss| |number|optional|Pressure Loss|Measured pressure loss for corresponding flow rate.|(No pattern)|(No format)|UOM:pressure|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractTubularComponentPressureLoss.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Included by | [AbstractTubularComponentMotor.1.0.0](AbstractTubularComponentMotor.1.0.0.md) | PressureLossCurve[] | many (as array) |  |
| Included by | [AbstractTubularComponentMWDTool.1.0.0](AbstractTubularComponentMWDTool.1.0.0.md) | PressureLossCurve[] | many (as array) |  |
| Included by | [AbstractTubularComponentRSS.1.0.0](AbstractTubularComponentRSS.1.0.0.md) | PressureLossCurve[] | many (as array) |  |
| Included by | [TubularComponent.2.4.0](../master-data/TubularComponent.2.4.0.md) | PressureLoss | one |  |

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