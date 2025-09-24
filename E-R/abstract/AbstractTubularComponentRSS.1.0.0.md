<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# Abstract Tubular Component RSS [Status: Accepted]
Rotary Steerable Tool Tubular Component specific properties. Based on WITSML Tubular  Component 'RotarySteerableTool' ComplexType.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractTubularComponentRSS:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M25.5, tag v0.28.5
* Link to &rarr; Proposal workbook [AbstractTubularComponentRSS.1.0.0.xlsx](../../Proposals/abstract/AbstractTubularComponentRSS.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema AbstractTubularComponentRSS.1.0.0.json](../../Authoring/abstract/AbstractTubularComponentRSS.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractTubularComponentRSS.1.0.0.json](../../Generated/abstract/AbstractTubularComponentRSS.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource AbstractTubularComponentRSS.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/abstract/AbstractTubularComponentRSS.1.0.0.json)

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams Abstract Tubular Component RSS


## Outgoing Relationships for Abstract Tubular Component RSS

![Abstract Tubular Component RSS](../_diagrams/abstract/AbstractTubularComponentRSS.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Abstract Tubular Component RSS Referenced by other Entities

![Abstract Tubular Component RSS](../_diagrams/abstract/AbstractTubularComponentRSS.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Abstract Tubular Component RSS Properties

## Table of Abstract Tubular Component RSS Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|BendAngle| |number|optional|Bend Angle|Bend Angle.|(No pattern)|(No format)|UOM:plane angle|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|BendOffset| |number|optional|Bend Offset|Offset distance from the bottom connection to the bend,|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|DeflectionMethodID<br> &rarr; [RotarySteerableDeflectionMethod](../reference-data/RotarySteerableDeflectionMethod.1.0.0.md)| |string|optional|Deflection Method ID|Method used to direct the deviation of the trajectory: point bit or push bit|<code>^[\w\-\.]+:reference-data\-\-RotarySteerableDeflectionMethod:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [RotarySteerableDeflectionMethod](../reference-data/RotarySteerableDeflectionMethod.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|DownlinkFlowrateMinimum| |number|optional|Downlink Flowrate Minimum|Minimum flow rate for programming the tool.|(No pattern)|(No format)|UOM:volume per time|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|DownlinkFlowrateMaximum| |number|optional|Downlink Flowrate Maximum|Maximum flow rate for programming the tool.|(No pattern)|(No format)|UOM:volume per time|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|FlowRateMinimum| |number|optional|Flow Rate Minimum|Minimum flow rate for tool operation.|(No pattern)|(No format)|UOM:volume per time|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|FlowRateMaximum| |number|optional|Flow Rate Maximum|Maximum flow rate for tool operation.|(No pattern)|(No format)|UOM:volume per time|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|HoleSizeMininum| |number|optional|Hole Size Mininum|Minimum size of the hole in which the tool can operate.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|HoleSizeMaximum| |number|optional|Hole Size Maximum|Maximum size of the hole in which the tool can operate.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|OperatingSpeed| |number|optional|Operating Speed|Suggested operating speed.|(No pattern)|(No format)|UOM:angular velocity|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|PressureLossFactor| |number|optional|Pressure Loss Factor|Pressure drop across the tool.|(No pattern)|(No format)|UOM:dimensionless|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|SpeedMaximum| |number|optional|Speed Maximum|Maximum rotation speed.|(No pattern)|(No format)|UOM:angular velocity|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|WobMaximum| |number|optional|WOB Maximum|Maximum weight on the bit.|(No pattern)|(No format)|UOM:force|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|PadCount| |integer|optional|Pad Count|The number of contact pads.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|PadLength| |number|optional|Pad Length|Length of the contact pad.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|PadWidth| |number|optional|Pad Width|Width of the contact pad.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|PadOffset| |number|optional|Pad Offset|Offset distance from the bottom of the pad to the bottom connector.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|OpenPadOuterDiameter| |number|optional|Open Pad Outer Diameter|Outside diameter of the tool when the pads are activated.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ClosePadOuterDiameter| |number|optional|Close Pad Outer Diameter|Outside diameter of the tool when the pads are closed.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_PressureLossCurve[]_|_[AbstractTubularComponentPressureLoss.1.0.0](AbstractTubularComponentPressureLoss.1.0.0.md)_|_object_|_optional_|_Abstract Tubular Component Pressure Loss_|_Array of one or more pressure loss versus flowrate points used to interpolate pressure loss across the MWD/LWD tool. Fragment Description: Tubular Component Measured Pressure Losses - Flow rate versus Pressure_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|PressureLossCurve[].FlowRate|[AbstractTubularComponentPressureLoss.1.0.0](AbstractTubularComponentPressureLoss.1.0.0.md)|number|optional|Flow Rate|Flow rate when pressure loss measured.|(No pattern)|(No format)|UOM:volume per time|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|PressureLossCurve[].PressureLoss|[AbstractTubularComponentPressureLoss.1.0.0](AbstractTubularComponentPressureLoss.1.0.0.md)|number|optional|Pressure Loss|Measured pressure loss for corresponding flow rate.|(No pattern)|(No format)|UOM:pressure|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractTubularComponentRSS.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Included by | [TubularComponent.2.4.0](../master-data/TubularComponent.2.4.0.md) | RotarySteerableSystem | one |  |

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