<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# Abstract Volume Measurement Condition [Status: Accepted]
The pressure and temperature conditions of the measurement have a profound impact on the underlying “value” of the measurement. This table is used to store the reference conditions for pressure and temperature. The conditions is extensible, allowing for local measurement condition standards to be used.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractVolumeMeasurementCondition:1.0.0`
* Schema status: PUBLISHED
* Link to &rarr; Proposal workbook [AbstractVolumeMeasurementCondition.1.0.0.xlsx](../../Proposals/abstract/AbstractVolumeMeasurementCondition.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema AbstractVolumeMeasurementCondition.1.0.0.json](../../Authoring/abstract/AbstractVolumeMeasurementCondition.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractVolumeMeasurementCondition.1.0.0.json](../../Generated/abstract/AbstractVolumeMeasurementCondition.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource AbstractVolumeMeasurementCondition.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/abstract/AbstractVolumeMeasurementCondition.1.0.0.json)

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams Abstract Volume Measurement Condition


## Outgoing Relationships for Abstract Volume Measurement Condition

![Abstract Volume Measurement Condition](../_diagrams/abstract/AbstractVolumeMeasurementCondition.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Abstract Volume Measurement Condition Referenced by other Entities

![Abstract Volume Measurement Condition](../_diagrams/abstract/AbstractVolumeMeasurementCondition.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Abstract Volume Measurement Condition Properties

## Table of Abstract Volume Measurement Condition Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|Temperature| |number|optional|Temperature|Specified the value for standard Temperature for Volumes.|(No pattern)|(No format)|UOM:thermodynamic temperature|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|Pressure| |number|optional|Pressure|Specified the value for standard Pressure for Volumes|(No pattern)|(No format)|UOM:pressure|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|IsStandardConditions| |boolean|optional|Is Standard Conditions|To capture when Measurement have been made at Standard Conditions (25°C / 100 kPa) Mutually Exclusive with Pressure/Temperature. Capture|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractVolumeMeasurementCondition.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Included by | [FlowTest.1.0.0](../work-product-component/FlowTest.1.0.0.md) | MeasurementConditions | one |  |
| Included by | [ProductionValues.1.0.0](../work-product-component/ProductionValues.1.0.0.md) | MeasurementConditions | one |  |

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