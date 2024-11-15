<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# AbstractStimMaterialQuantity [Status: Accepted]
Usage and maximum mass or flow rates for a material used in the Stage.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractStimMaterialQuantity:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M23.1, tag v0.26.1
* Link to &rarr; Proposal workbook [AbstractStimMaterialQuantity.1.0.0.xlsx](https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/-/tree/master/Proposals/abstract/AbstractStimMaterialQuantity.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema AbstractStimMaterialQuantity.1.0.0.json](../../Authoring/abstract/AbstractStimMaterialQuantity.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractStimMaterialQuantity.1.0.0.json](../../Generated/abstract/AbstractStimMaterialQuantity.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource AbstractStimMaterialQuantity.1.0.0.json](../../SchemaRegistrationResources/shared-schemas/osdu/abstract/AbstractStimMaterialQuantity.1.0.0.json)

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams AbstractStimMaterialQuantity


## Outgoing Relationships for AbstractStimMaterialQuantity

![AbstractStimMaterialQuantity](../_diagrams/abstract/AbstractStimMaterialQuantity.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## AbstractStimMaterialQuantity Referenced by other Entities

![AbstractStimMaterialQuantity](../_diagrams/abstract/AbstractStimMaterialQuantity.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractStimMaterialQuantity Properties

## Table of AbstractStimMaterialQuantity Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|MaterialReferenceID| |string|required|Material Reference ID|This is a reference to the name of the proppant or fluid additive in the StimJob Material Catalog.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|70 Ottawa Sand|
|MaterialKindID<br> &rarr; [StimMaterialType](../reference-data/StimMaterialType.1.0.0.md)| |string|optional|Material Kind Identifier|Additive or Proppant when referenced to the Job Material Catalog|<code>^[\w\-\.]+:reference-data\-\-StimMaterialType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [StimMaterialType](../reference-data/StimMaterialType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--StimMaterialType:ProppantAgent:|
|Density| |number|optional|Density|The density of the material used.|(No pattern)|(No format)|UOM:mass per volume|(No indexing hint)|(Not derived)|(No natural key)|22.15 lbm/gal[US]|
|Mass| |number|optional|Mass|The mass of material used.  This should be used without specifying any of the other material measures (e.g. volume, standard volume, etc.).|(No pattern)|(No format)|UOM:mass|(No indexing hint)|(Not derived)|(No natural key)|200000 lbm|
|MassFlowRate| |number|optional|MassFlowRate|Rate at which mass of material is pumped/added to the fluid.|(No pattern)|(No format)|UOM:mass per time|(No indexing hint)|(Not derived)|(No natural key)|2000 lbm/min|
|StdVolume| |number|optional|Std Volume|The standard volume of material used. Standard volume is the volume measured under the same conditions. This should be used without specifying any of the other material measures (e.g., mass, volume, etc.).|(No pattern)|(No format)|UOM:volume|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|Volume| |number|optional|Volume|The volume of material used.  This should be used without specifying any of the other material measures (e.g. mass, standard volume, etc.).|(No pattern)|(No format)|UOM:volume|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|VolumeConcentration| |number|optional|Volume Concentration|The volume per volume measure of material used.  This should be used without specifying any of the other material measures (e.g. mass, density, standard volume, etc.).|(No pattern)|(No format)|UOM:volume per volume|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|VolumetricFlowRate| |number|optional|Volumetric Flow Rate|Rate at which the volume of material is pumped/added to the fluid.|(No pattern)|(No format)|UOM:volume per time|(No indexing hint)|(Not derived)|(No natural key)|1500 gal/min|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractStimMaterialQuantity.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Included by | [StimulationJob.1.0.0](../work-product-component/StimulationJob.1.0.0.md) | MaterialUsed[] | many (as array) |  |
| Included by | [StimulationJob.1.1.0](../work-product-component/StimulationJob.1.1.0.md) | MaterialUsed[] | many (as array) |  |
| Included by | [StimulationStage.1.0.0](../work-product-component/StimulationStage.1.0.0.md) | JobStep[].Fluid.AdditiveConcentration[] | many (as array) |  |
| Included by | [StimulationStage.1.0.0](../work-product-component/StimulationStage.1.0.0.md) | JobStep[].MaterialUsed[] | many (as array) |  |
| Included by | [StimulationStage.1.0.0](../work-product-component/StimulationStage.1.0.0.md) | JobStep[].MaterialUsedRateStart[] | many (as array) |  |
| Included by | [StimulationStage.1.0.0](../work-product-component/StimulationStage.1.0.0.md) | JobStep[].MaterialUsedRateEnd[] | many (as array) |  |
| Included by | [StimulationStage.1.0.0](../work-product-component/StimulationStage.1.0.0.md) | JobStep[].MaterialUsedRateMax[] | many (as array) |  |
| Included by | [StimulationStage.1.0.0](../work-product-component/StimulationStage.1.0.0.md) | JobStep[].MaterialUsedRateAvg[] | many (as array) |  |
| Included by | [StimulationStage.1.0.0](../work-product-component/StimulationStage.1.0.0.md) | JobStep[].BHMaterialUsedRateStart[] | many (as array) |  |
| Included by | [StimulationStage.1.0.0](../work-product-component/StimulationStage.1.0.0.md) | JobStep[].BHMaterialUsedRateEnd[] | many (as array) |  |
| Included by | [StimulationStage.1.0.0](../work-product-component/StimulationStage.1.0.0.md) | JobStep[].BHMaterialUsedRateAvg[] | many (as array) |  |
| Included by | [StimulationStage.1.0.0](../work-product-component/StimulationStage.1.0.0.md) | MaterialUsageRateMax[] | many (as array) |  |
| Included by | [StimulationStage.1.0.0](../work-product-component/StimulationStage.1.0.0.md) | MaterialUsage[] | many (as array) |  |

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