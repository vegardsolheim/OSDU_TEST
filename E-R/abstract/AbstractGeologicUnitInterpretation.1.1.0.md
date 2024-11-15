<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# AbstractGeologicUnitInterpretation [Status: Accepted]
Common properties for entities describing an opinion of a volume-based geologic feature or unit.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractGeologicUnitInterpretation:1.1.0`
* Schema status: PUBLISHED
* First deployed with milestone M22, tag v0.25.1
* **Migration Guide (M22)** [`osdu:wks:AbstractGeologicUnitInterpretation:1.0.0` &rarr; `osdu:wks:AbstractGeologicUnitInterpretation:1.1.0`](../../Guides/MigrationGuides/M22/abstract--AbstractGeologicUnitInterpretation.1.0.0.md)
* Link to &rarr; Proposal workbook [AbstractGeologicUnitInterpretation.1.1.0.xlsx](https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/-/tree/master/Proposals/abstract/AbstractGeologicUnitInterpretation.1.1.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema AbstractGeologicUnitInterpretation.1.1.0.json](../../Authoring/abstract/AbstractGeologicUnitInterpretation.1.1.0.json)
* Link to &rarr; [Generated Schema AbstractGeologicUnitInterpretation.1.1.0.json](../../Generated/abstract/AbstractGeologicUnitInterpretation.1.1.0.json)
* Link to &rarr; [Community Schema Registration Resource AbstractGeologicUnitInterpretation.1.1.0.json](../../SchemaRegistrationResources/shared-schemas/osdu/abstract/AbstractGeologicUnitInterpretation.1.1.0.json)

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams AbstractGeologicUnitInterpretation


## Outgoing Relationships for AbstractGeologicUnitInterpretation

![AbstractGeologicUnitInterpretation](../_diagrams/abstract/AbstractGeologicUnitInterpretation.1.1.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## AbstractGeologicUnitInterpretation Referenced by other Entities

![AbstractGeologicUnitInterpretation](../_diagrams/abstract/AbstractGeologicUnitInterpretation.1.1.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractGeologicUnitInterpretation Properties

## Table of AbstractGeologicUnitInterpretation Properties (Version 1.1.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|LithologyTypeID<br> &rarr; [LithologyType](../reference-data/LithologyType.1.1.0.md)| |string|optional|Lithology Type ID|The relationship to a LithologyType, corresponding to Energistics GeologicUnitComposition.|<code>^[\w\-\.]+:reference-data\-\-LithologyType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [LithologyType](../reference-data/LithologyType.1.1.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--LithologyType:Sedimentite.Clastic.Sand:|
|LithologyQualifierIDs[]<br> &rarr; [LithologyQualifier](../reference-data/LithologyQualifier.1.0.0.md)| |string|optional|Lithology Qualifier IDs|Optionally, one ore more LithologyQualifiers further detailing the LithologyType via LithologyTypeID.|<code>^[\w\-\.]+:reference-data\-\-LithologyQualifier:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [LithologyQualifier](../reference-data/LithologyQualifier.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|["namespace:reference-data--LithologyQualifier:Genesis.Terrestric:", "namespace:reference-data--LithologyQualifier:Grain-Size.Fine:", "namespace:reference-data--LithologyQualifier:Texture.Bioturbated:"]|
|DepositionalEnvironmentID<br> &rarr; [DepositionalEnvironment](../reference-data/DepositionalEnvironment.1.0.0.md)| |string|optional|Depositional Environment ID|The relationship to the DepositionalEnvironment reference-data record.|<code>^[\w\-\.]+:reference-data\-\-DepositionalEnvironment:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [DepositionalEnvironment](../reference-data/DepositionalEnvironment.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--DepositionalEnvironment:TideDominatedEstuary:|
|DepositionalSubEnvironmentID<br> &rarr; [DepositionalSubEnvironment](../reference-data/DepositionalSubEnvironment.1.0.0.md)| |string|optional|Depositional Sub Environment ID|In addition to DepositionalEnvironmentID, this relation to a DepositionalSubEnvironment reference-data record further specifies the overall depositional environment.|<code>^[\w\-\.]+:reference-data\-\-DepositionalSubEnvironment:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [DepositionalSubEnvironment](../reference-data/DepositionalSubEnvironment.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--DepositionalSubEnvironment:InterTidal:|
|IsIntrusive| |boolean|optional|Is Intrusive Flag|Corresponding to Energistics GeologicUnitMaterialEmplacement 'intrusive' and 'non-intrusive'.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|No|
|GeologicUnitShapeTypeID<br> &rarr; [GeologicUnitShapeType](../reference-data/GeologicUnitShapeType.1.0.0.md)| |string|optional|Geologic Unit Shape Type ID|The relationship to a GeologicUnitShapeType like sheet, dyke, dome, mushroom, channel and more.|<code>^[\w\-\.]+:reference-data\-\-GeologicUnitShapeType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [GeologicUnitShapeType](../reference-data/GeologicUnitShapeType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--GeologicUnitShapeType:Delta:|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractGeologicUnitInterpretation.1.1.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Included by | [GeobodyInterpretation.1.3.0](../work-product-component/GeobodyInterpretation.1.3.0.md) | allOf | one |  |
| Included by | [RockFluidUnitInterpretation.1.3.0](../work-product-component/RockFluidUnitInterpretation.1.3.0.md) | allOf | one |  |
| Included by | [StratigraphicUnitInterpretation.1.3.0](../work-product-component/StratigraphicUnitInterpretation.1.3.0.md) | allOf | one |  |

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
_**Copyright 2023, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._