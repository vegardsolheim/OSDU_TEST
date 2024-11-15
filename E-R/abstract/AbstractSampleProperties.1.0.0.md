<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# AbstractSampleProperties [Status: Accepted]
Enter a meaningful description for AbstractSampleProperties.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractSampleProperties:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M22, tag v0.25.1
* **Superseded by** &rarr; [`osdu:wks:AbstractSampleProperties:1.1.0`](AbstractSampleProperties.1.1.0.md)
* **Migration Guide (M23.0)** [`osdu:wks:AbstractSampleProperties:1.0.0` &rarr; `osdu:wks:AbstractSampleProperties:1.1.0`](../../Guides/MigrationGuides/M23.0/abstract--AbstractSampleProperties.1.0.0.md)
* Link to &rarr; Proposal workbook [AbstractSampleProperties.1.0.0.xlsx](https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/-/tree/master/Proposals/abstract/AbstractSampleProperties.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema AbstractSampleProperties.1.0.0.json](../../Authoring/abstract/AbstractSampleProperties.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractSampleProperties.1.0.0.json](../../Generated/abstract/AbstractSampleProperties.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource AbstractSampleProperties.1.0.0.json](../../SchemaRegistrationResources/shared-schemas/osdu/abstract/AbstractSampleProperties.1.0.0.json)

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams AbstractSampleProperties


## Outgoing Relationships for AbstractSampleProperties

![AbstractSampleProperties](../_diagrams/abstract/AbstractSampleProperties.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## AbstractSampleProperties Referenced by other Entities

![AbstractSampleProperties](../_diagrams/abstract/AbstractSampleProperties.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractSampleProperties Properties

## Table of AbstractSampleProperties Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractSampleProperties.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Included by | [Sample.2.0.0](../master-data/Sample.2.0.0.md) | SampleProperties | one |  |
| Included by | [SampleChainOfCustodyEvent.1.0.0](../master-data/SampleChainOfCustodyEvent.1.0.0.md) | InitialSampleProperties | one |  |
| Included by | [SampleChainOfCustodyEvent.1.0.0](../master-data/SampleChainOfCustodyEvent.1.0.0.md) | RemainingSampleProperties | one |  |
| Included by | [SampleChainOfCustodyEvent.1.0.0](../master-data/SampleChainOfCustodyEvent.1.0.0.md) | LostSampleProperties | one |  |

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