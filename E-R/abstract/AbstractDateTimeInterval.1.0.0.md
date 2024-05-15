<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# AbstractDateTimeInterval [Status: Pending]
A schema fragment holding the start and end date-time of a time interval.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractDateTimeInterval:1.0.0`
* Schema status: DEVELOPMENT
* First deployed with milestone M24.1, tag v0.27.1
* Link to &rarr; Proposal workbook [AbstractDateTimeInterval.1.0.0.xlsx](../../Proposals/abstract/AbstractDateTimeInterval.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema AbstractDateTimeInterval.1.0.0.json](../../Authoring/abstract/AbstractDateTimeInterval.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractDateTimeInterval.1.0.0.json](../../Generated/abstract/AbstractDateTimeInterval.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource AbstractDateTimeInterval.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/abstract/AbstractDateTimeInterval.1.0.0.json)

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams AbstractDateTimeInterval


## Outgoing Relationships for AbstractDateTimeInterval

![AbstractDateTimeInterval](../_diagrams/abstract/AbstractDateTimeInterval.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## AbstractDateTimeInterval Referenced by other Entities

![AbstractDateTimeInterval](../_diagrams/abstract/AbstractDateTimeInterval.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractDateTimeInterval Properties

## Table of AbstractDateTimeInterval Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|StartDateTime| |string|optional|Start Date-Time|The date-time at the beginning of the time interval.|(No pattern)|date-time|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|EndDateTime| |string|optional|End Date-Time|The date-time at the end of the time interval. For open intervals, i.e., in case of ongoing activities, the EndDate is kept absent.|(No pattern)|date-time|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractDateTimeInterval.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Included by | [WellLogAcquisitionActivity.1.0.0](../work-product-component/WellLogAcquisitionActivity.1.0.0.md) | LogServiceDateInterval | one |  |
| Included by | [WellLogInterpretationActivity.1.0.0](../work-product-component/WellLogInterpretationActivity.1.0.0.md) | InterpretationDateInterval | one |  |
| Included by | [WellLogProcessingActivity.1.0.0](../work-product-component/WellLogProcessingActivity.1.0.0.md) | ProcessingDateInterval | one |  |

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