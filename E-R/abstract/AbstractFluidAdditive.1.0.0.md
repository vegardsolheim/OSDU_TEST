<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# Fluid Additive [Status: Accepted]
Properties of an additive mixed into a Drilling, Stimulation or other type of Wellbore Fluid.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractFluidAdditive:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M23.1, tag v0.26.1
* Link to &rarr; Proposal workbook [AbstractFluidAdditive.1.0.0.xlsx](https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/-/tree/master/Proposals/abstract/AbstractFluidAdditive.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema AbstractFluidAdditive.1.0.0.json](../../Authoring/abstract/AbstractFluidAdditive.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractFluidAdditive.1.0.0.json](../../Generated/abstract/AbstractFluidAdditive.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource AbstractFluidAdditive.1.0.0.json](../../SchemaRegistrationResources/shared-schemas/osdu/abstract/AbstractFluidAdditive.1.0.0.json)

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams Fluid Additive


## Outgoing Relationships for Fluid Additive

![Fluid Additive](../_diagrams/abstract/AbstractFluidAdditive.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Fluid Additive Referenced by other Entities

![Fluid Additive](../_diagrams/abstract/AbstractFluidAdditive.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Fluid Additive Properties

## Table of Fluid Additive Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|AdditiveName| |string|required|Additive Name|The name of the additive.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|UNIFLAC|
|MaterialTypeID<br> &rarr; [StimMaterialType](../reference-data/StimMaterialType.1.0.0.md)| |string|optional|Material Type ID|The additive material type.|<code>^[\w\-\.]+:reference-data\-\-StimMaterialType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [StimMaterialType](../reference-data/StimMaterialType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--StimMaterialType:Additive:|
|AdditiveKindID<br> &rarr; [StimAdditiveType](../reference-data/StimAdditiveType.1.0.0.md)| |string|optional|Additive Kind ID|Additive type or function|<code>^[\w\-\.]+:reference-data\-\-StimAdditiveType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [StimAdditiveType](../reference-data/StimAdditiveType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--StimAdditiveType:FluidLoss:|
|AdditiveType| |string|optional|Additive Type|The type of additive that is used, which can represent a suppliers description or type of AdditiveKind. For example, 5% HCl could be the type when AdditiveKind=acid.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|Universal fluid-loss additive|
|SupplierName| |string|optional|Supplier Name|The name of the additive supplier.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|SLB|
|SupplierCode| |string|optional|Supplier Code|A code used to identify the supplier of the additive.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|UNIFLAC* L D168|
|AdditiveCode| |string|optional|Additive Code|Code to identify additive by supplier's product number/code.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|D168|
|ChemicalAbstractServiceNumber| |string|optional|Chemical Abstract Service Number|The chemical abstract service number for this additive (CAS registry number).|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|7647-14-5|
|Remarks| |string|optional|Remarks|General remarks about this fluid additive.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|Dry-blend in cement using solid UNIFLAC additives D167 and D167A|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractFluidAdditive.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Included by | [StimulationJob.1.0.0](../work-product-component/StimulationJob.1.0.0.md) | MaterialCatalog[].Additives[] | many (as array) |  |
| Included by | [StimulationJob.1.1.0](../work-product-component/StimulationJob.1.1.0.md) | MaterialCatalog[].Additives[] | many (as array) |  |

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