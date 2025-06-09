<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# Abstract Tubular Component MWD Tool [Status: Accepted]
Tubular MWD Tool Component Schema. Used to capture operating parameters of the MWD / LWD tool. Based on WITSML Tubular  Component 'MwdTool' ComplexType.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractTubularComponentMWDTool:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M25.5, tag v0.28.5
* Link to &rarr; Proposal workbook [AbstractTubularComponentMWDTool.1.0.0.xlsx](../../Proposals/abstract/AbstractTubularComponentMWDTool.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema AbstractTubularComponentMWDTool.1.0.0.json](../../Authoring/abstract/AbstractTubularComponentMWDTool.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractTubularComponentMWDTool.1.0.0.json](../../Generated/abstract/AbstractTubularComponentMWDTool.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource AbstractTubularComponentMWDTool.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/abstract/AbstractTubularComponentMWDTool.1.0.0.json)

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams Abstract Tubular Component MWD Tool


## Outgoing Relationships for Abstract Tubular Component MWD Tool

![Abstract Tubular Component MWD Tool](../_diagrams/abstract/AbstractTubularComponentMWDTool.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Abstract Tubular Component MWD Tool Referenced by other Entities

![Abstract Tubular Component MWD Tool](../_diagrams/abstract/AbstractTubularComponentMWDTool.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Abstract Tubular Component MWD Tool Properties

## Table of Abstract Tubular Component MWD Tool Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|MinimumFlowrate| |number|optional|Minimum Flowrate|Specifies the minimum flowrate across the MWD/LWD tool.|(No pattern)|(No format)|UOM:volumepertime|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|MaximumFlowrate| |number|optional|Maximum Flowrate|Specifies the maximum flowrate across the MWD/LWD tool.|(No pattern)|(No format)|UOM:volumepertime|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|MaximumTemperature| |number|optional|Maximum Temperature|Maximum working temperature for the tool.|(No pattern)|(No format)|UOM:ThermodynamicTemperature|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|EquivalentInnerDiameter| |number|optional|Equivalent Inner Diameter|Equivalent inner diameter used for hydraulic pressure loss calculations|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|PressureLossReferenceFluidDensity| |number|optional|Pressure Loss Reference Fluid Density|Specifies the fluid density used by the manufacturer for the pressure loss curve correction/testing.|(No pattern)|(No format)|UOM:density|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_PressureLossCurve[]_|_[AbstractTubularComponentPressureLoss.1.0.0](AbstractTubularComponentPressureLoss.1.0.0.md)_|_object_|_optional_|_Abstract Tubular Component Pressure Loss_|_Array of one or more flow rate versus measured pressure loss points used to interpolate pressure loss across the MWD/LWD tool for a given flowrate Fragment Description: Tubular Component Measured Pressure Losses - Flow rate versus Pressure_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|PressureLossCurve[].FlowRate|[AbstractTubularComponentPressureLoss.1.0.0](AbstractTubularComponentPressureLoss.1.0.0.md)|number|optional|Flow Rate|Flow rate when pressure loss measured.|(No pattern)|(No format)|UOM:volume per time|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|PressureLossCurve[].PressureLoss|[AbstractTubularComponentPressureLoss.1.0.0](AbstractTubularComponentPressureLoss.1.0.0.md)|number|optional|Pressure Loss|Measured pressure loss for corresponding flow rate.|(No pattern)|(No format)|UOM:pressure|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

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