<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# Abstract Tubular Component Motor [Status: Accepted]
Mud Motor Tubular Component specific properties. Based on WITSML Tubular  Component 'Motor' ComplexType.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractTubularComponentMotor:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M25.5, tag v0.28.5
* Link to &rarr; Proposal workbook [AbstractTubularComponentMotor.1.0.0.xlsx](../../Proposals/abstract/AbstractTubularComponentMotor.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema AbstractTubularComponentMotor.1.0.0.json](../../Authoring/abstract/AbstractTubularComponentMotor.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractTubularComponentMotor.1.0.0.json](../../Generated/abstract/AbstractTubularComponentMotor.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource AbstractTubularComponentMotor.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/abstract/AbstractTubularComponentMotor.1.0.0.json)

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams Abstract Tubular Component Motor


## Outgoing Relationships for Abstract Tubular Component Motor

![Abstract Tubular Component Motor](../_diagrams/abstract/AbstractTubularComponentMotor.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Abstract Tubular Component Motor Referenced by other Entities

![Abstract Tubular Component Motor](../_diagrams/abstract/AbstractTubularComponentMotor.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Abstract Tubular Component Motor Properties

## Table of Abstract Tubular Component Motor Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|ToolOffset| |number|optional|Tool Offset|Tool offset distance from bottom of Tubular Assembly.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|PressureLossFactor| |number|optional|Pressure Loss Factor|Pressure drop across the tool.|(No pattern)|(No format)|UOM:dimensionless|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|FlowRateMinimum| |number|optional|Flow Rate Minimum|Minimum flow rate for tool operation.|(No pattern)|(No format)|UOM:volume per time|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|FlowRateMaximum| |number|optional|Flow Rate Maximum|Maximum flow rate for tool operation.|(No pattern)|(No format)|UOM:volume per time|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|RotorNozzleDiameter| |number|optional|Rotor Nozzle Diameter|Diameter of the rotor at the nozzle.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|BearingBoxClearance| |number|optional|Bearing Box Clearance|Clearance inside the bearing box.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|NumberRotorLobes| |integer|optional|Number of Rotor Lobes|Number of Rotor Lobes|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|NumberStatorLobes| |integer|optional|Number of Stator Lobes|Number of Stator Lobes|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|BearingTypeID<br> &rarr; [MudMotorBearingType](../reference-data/MudMotorBearingType.1.0.0.md)| |string|optional|Bearing Type ID|Bearing Type Identifier|<code>^[\w\-\.]+:reference-data\-\-MudMotorBearingType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [MudMotorBearingType](../reference-data/MudMotorBearingType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|OperatingTemperatureMaximum| |number|optional|Operating Temperature Maximum|Maximum operating temperature for the mud motor|(No pattern)|(No format)|UOM:thermodynamic temperature|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|IsRotorCatcherPresent| |boolean|optional|Is Rotor Catcher Present|Is Rotor Catcher Present|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|IsDumpValvePresent| |boolean|optional|Is Dump Valve Present|Is Dump Valve Present|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|NozzleDiameter| |number|optional|Nozzle Diameter|Nozzle Diameter|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|IsMotorRotatable| |boolean|optional|Is Motor Rotatable|Is Motor Rotatable|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|BendSettingAngleMinimum| |number|optional|Bend Setting Angle Minimum|Minimum bend angle setting|(No pattern)|(No format)|UOM:plane angle|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|BendSettingAngleMaximum| |number|optional|Bend Setting Angle Maximum|Maximum bend angle setting|(No pattern)|(No format)|UOM:plane angle|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_PressureLossCurve[]_|_[AbstractTubularComponentPressureLoss.1.0.0](AbstractTubularComponentPressureLoss.1.0.0.md)_|_object_|_optional_|_Abstract Tubular Component Pressure Loss_|_Array of one or more flow rate versus measured pressure loss points used to interpolate pressure loss across the MWD/LWD tool for a given flowrate Fragment Description: Tubular Component Measured Pressure Losses - Flow rate versus Pressure_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|PressureLossCurve[].FlowRate|[AbstractTubularComponentPressureLoss.1.0.0](AbstractTubularComponentPressureLoss.1.0.0.md)|number|optional|Flow Rate|Flow rate when pressure loss measured.|(No pattern)|(No format)|UOM:volume per time|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|PressureLossCurve[].PressureLoss|[AbstractTubularComponentPressureLoss.1.0.0](AbstractTubularComponentPressureLoss.1.0.0.md)|number|optional|Pressure Loss|Measured pressure loss for corresponding flow rate.|(No pattern)|(No format)|UOM:pressure|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractTubularComponentMotor.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Included by | [TubularComponent.2.4.0](../master-data/TubularComponent.2.4.0.md) | Motor | one |  |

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