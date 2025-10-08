<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# Abstract Tubular Component Stabiliser [Status: Accepted]
Stabiliser Tubular Component specific properties. Based on the WITSML Tubular schema 'Stabiliser' ComplexType.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractTubularComponentStabiliser:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M25.5, tag v0.28.5
* Link to &rarr; Proposal workbook [AbstractTubularComponentStabiliser.1.0.0.xlsx](../../Proposals/abstract/AbstractTubularComponentStabiliser.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema AbstractTubularComponentStabiliser.1.0.0.json](../../Authoring/abstract/AbstractTubularComponentStabiliser.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractTubularComponentStabiliser.1.0.0.json](../../Generated/abstract/AbstractTubularComponentStabiliser.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource AbstractTubularComponentStabiliser.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/abstract/AbstractTubularComponentStabiliser.1.0.0.json)

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams Abstract Tubular Component Stabiliser


## Outgoing Relationships for Abstract Tubular Component Stabiliser

![Abstract Tubular Component Stabiliser](../_diagrams/abstract/AbstractTubularComponentStabiliser.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Abstract Tubular Component Stabiliser Referenced by other Entities

![Abstract Tubular Component Stabiliser](../_diagrams/abstract/AbstractTubularComponentStabiliser.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Abstract Tubular Component Stabiliser Properties

## Table of Abstract Tubular Component Stabiliser Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|StabiliserTypeID<br> &rarr; [StabiliserType](../reference-data/StabiliserType.1.0.0.md)| |string|optional|Stabiliser Type ID|Stabiliser design classification.|<code>^[\w\-\.]+:reference-data\-\-StabiliserType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [StabiliserType](../reference-data/StabiliserType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--StabiliserType:IntegralBladeStabilizer:|
|StabiliserBladeDesignTypeID<br> &rarr; [StabiliserBladeDesignType](../reference-data/StabiliserBladeDesignType.1.0.0.md)| |string|optional|Stabiliser Blade Design Type ID|Blade type classification.|<code>^[\w\-\.]+:reference-data\-\-StabiliserBladeDesignType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [StabiliserBladeDesignType](../reference-data/StabiliserBladeDesignType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--StabiliserBladeDesignType:SpiralBlade:|
|StabiliserOperatingDesignID<br> &rarr; [StabiliserOperatingDesign](../reference-data/StabiliserOperatingDesign.1.0.0.md)| |string|optional|Stabiliser Operating Design ID|Stabiliser operating design classification.|<code>^[\w\-\.]+:reference-data\-\-StabiliserOperatingDesign:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [StabiliserOperatingDesign](../reference-data/StabiliserOperatingDesign.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--StabiliserOperatingDesign:Rotating:|
|BladeOuterDiameterMinimum| |number|optional|Minimum Blade OD|Minimum Outer Diameter of the Blades.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|12.25 in|
|BladeOuterDiameterMaximum| |number|optional|Maximum Blade OD|Maximum Outer Diameter of the Blades.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|12.25 in|
|NumberBlades| |integer|optional|Number of Blades|Number of blades on the Stabiliser.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|3|
|LengthBlade| |number|optional|Blade Length|Length of the blade.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|24 in|
|LengthBladeGauge| |number|optional|Length Blade Gauge|Gauge Length of the blade. That is, the length of the blade measured at the OD Blade Max.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|26 in|
|BladePadDiameter| |number|optional|Blade Pad Diameter|Width of the blade at the contact interval of the pad.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|2.5 in|
|FictionFactor| |number|optional|Friction Factor|Coefficient of Friction 0 - 1.|(No pattern)|(No format)|UOM:dimensionless|(No indexing hint)|(Not derived)|(No natural key)|0.2|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractTubularComponentStabiliser.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Included by | [TubularComponent.2.4.0](../master-data/TubularComponent.2.4.0.md) | Stabiliser | one |  |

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