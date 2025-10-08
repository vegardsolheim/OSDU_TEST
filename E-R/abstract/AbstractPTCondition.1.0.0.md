<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# AbstractPTCondition [Status: Accepted]
The pair of absolute pressure and temperature values describing the condition for a particular volume measurement or estimation. The unit of measure context is defined via the meta[] block in the record. Search responses will return pressure in Pa (Pascal) and temperature in K (Kelvin).
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractPTCondition:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M21, tag v0.24.1
* **Superseded by** &rarr; [`osdu:wks:AbstractPTCondition:1.1.0`](AbstractPTCondition.1.1.0.md)
* **Migration Guide (M23.0)** [`osdu:wks:AbstractPTCondition:1.0.0` &rarr; `osdu:wks:AbstractPTCondition:1.1.0`](../../Guides/MigrationGuides/M23.0/abstract--AbstractPTCondition.1.0.0.md)
* Link to &rarr; Proposal workbook [AbstractPTCondition.1.0.0.xlsx](../../Proposals/abstract/AbstractPTCondition.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema AbstractPTCondition.1.0.0.json](../../Authoring/abstract/AbstractPTCondition.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractPTCondition.1.0.0.json](../../Generated/abstract/AbstractPTCondition.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource AbstractPTCondition.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/abstract/AbstractPTCondition.1.0.0.json)

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams AbstractPTCondition


## Outgoing Relationships for AbstractPTCondition

![AbstractPTCondition](../_diagrams/abstract/AbstractPTCondition.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## AbstractPTCondition Referenced by other Entities

![AbstractPTCondition](../_diagrams/abstract/AbstractPTCondition.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractPTCondition Properties

## Table of AbstractPTCondition Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|Pressure| |number|required|Pressure|The recorded absolute pressure condition. The unit of measure context is defined via meta[] in the Storage record while the Search responses return the value in base SI unit Pa (Pascal).|(No pattern)|(No format)|UOM:pressure|(No indexing hint)|(Not derived)|(No natural key)|1 bar|
|Temperature| |number|required|Temperature|The recorded temperature condition. The unit of measure context is defined via meta[] in the Storage record while the Search responses return the value in base SI unit K (Kelvin).|(No pattern)|(No format)|UOM:thermodynamic temperature|(No indexing hint)|(Not derived)|(No natural key)|15 degC|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractPTCondition.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Included by | [Sample.2.0.0](../master-data/Sample.2.0.0.md) | SampleAcquisition.SampleAcquisitionDetail.WellheadOperatingCondition | one |  |
| Included by | [Sample.2.0.0](../master-data/Sample.2.0.0.md) | SampleAcquisition.SampleAcquisitionDetail.SeparatorOperatingCondition | one |  |
| Included by | [Sample.2.0.0](../master-data/Sample.2.0.0.md) | SampleAcquisition.SampleAcquisitionDetail.FormationCondition | one |  |
| Included by | [Sample.2.0.0](../master-data/Sample.2.0.0.md) | SampleAcquisition.SampleAcquisitionDetail.FacilityEquipmentOperatingCondition | one |  |
| Included by | [Sample.2.0.0](../master-data/Sample.2.0.0.md) | SampleAcquisition.SampleAcquisitionDetail.AcquisitionCondition | one |  |
| Included by | [Sample.2.0.0](../master-data/Sample.2.0.0.md) | RecombinationSpecification.RecombinationCondition | one |  |
| Included by | [Sample.2.0.0](../master-data/Sample.2.0.0.md) | RecombinationSpecification.RecombinationGasOilRatio.VolumeReferenceConditionGas | one |  |
| Included by | [Sample.2.0.0](../master-data/Sample.2.0.0.md) | RecombinationSpecification.RecombinationGasOilRatio.VolumeReferenceConditionOil | one |  |
| Included by | [Sample.2.0.0](../master-data/Sample.2.0.0.md) | SamplePreparation[].SamplePreparationCondition | one |  |
| Included by | [Sample.2.1.0](../master-data/Sample.2.1.0.md) | SampleAcquisition.SampleAcquisitionDetail.WellheadOperatingCondition | one |  |
| Included by | [Sample.2.1.0](../master-data/Sample.2.1.0.md) | SampleAcquisition.SampleAcquisitionDetail.SeparatorOperatingCondition | one |  |
| Included by | [Sample.2.1.0](../master-data/Sample.2.1.0.md) | SampleAcquisition.SampleAcquisitionDetail.FormationCondition | one |  |
| Included by | [Sample.2.1.0](../master-data/Sample.2.1.0.md) | SampleAcquisition.SampleAcquisitionDetail.FacilityEquipmentOperatingCondition | one |  |
| Included by | [Sample.2.1.0](../master-data/Sample.2.1.0.md) | SampleAcquisition.SampleAcquisitionDetail.AcquisitionCondition | one |  |
| Included by | [Sample.2.1.0](../master-data/Sample.2.1.0.md) | RecombinationSpecification.RecombinationCondition | one |  |
| Included by | [Sample.2.1.0](../master-data/Sample.2.1.0.md) | RecombinationSpecification.RecombinationGasOilRatio.VolumeReferenceConditionGas | one |  |
| Included by | [Sample.2.1.0](../master-data/Sample.2.1.0.md) | RecombinationSpecification.RecombinationGasOilRatio.VolumeReferenceConditionOil | one |  |
| Included by | [Sample.2.1.0](../master-data/Sample.2.1.0.md) | SamplePreparation[].SamplePreparationCondition | one |  |
| Included by | [Sample.3.0.0](../master-data/Sample.3.0.0.md) | SampleAcquisition.SampleAcquisitionDetail.WellheadOperatingCondition | one |  |
| Included by | [Sample.3.0.0](../master-data/Sample.3.0.0.md) | SampleAcquisition.SampleAcquisitionDetail.SeparatorOperatingCondition | one |  |
| Included by | [Sample.3.0.0](../master-data/Sample.3.0.0.md) | SampleAcquisition.SampleAcquisitionDetail.FormationCondition | one |  |
| Included by | [Sample.3.0.0](../master-data/Sample.3.0.0.md) | SampleAcquisition.SampleAcquisitionDetail.FacilityEquipmentOperatingCondition | one |  |
| Included by | [Sample.3.0.0](../master-data/Sample.3.0.0.md) | SampleAcquisition.SampleAcquisitionDetail.AcquisitionCondition | one |  |
| Included by | [Sample.3.0.0](../master-data/Sample.3.0.0.md) | RecombinationSpecification.RecombinationCondition | one |  |
| Included by | [Sample.3.0.0](../master-data/Sample.3.0.0.md) | RecombinationSpecification.RecombinationGasOilRatio.VolumeReferenceConditionGas | one |  |
| Included by | [Sample.3.0.0](../master-data/Sample.3.0.0.md) | RecombinationSpecification.RecombinationGasOilRatio.VolumeReferenceConditionOil | one |  |
| Included by | [Sample.3.0.0](../master-data/Sample.3.0.0.md) | SamplePreparation[].SamplePreparationCondition | one |  |
| Included by | [SampleChainOfCustodyEvent.1.0.0](../master-data/SampleChainOfCustodyEvent.1.0.0.md) | TransferCondition | one |  |
| Included by | [SampleChainOfCustodyEvent.1.0.0](../master-data/SampleChainOfCustodyEvent.1.0.0.md) | OpeningCondition | one |  |
| Included by | [SampleChainOfCustodyEvent.1.0.0](../master-data/SampleChainOfCustodyEvent.1.0.0.md) | ClosingCondition | one |  |
| Included by | [SampleContainer.1.0.0](../master-data/SampleContainer.1.0.0.md) | OperatingConditionRating | one |  |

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