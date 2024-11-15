<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# AbstractTrigger [Status: Accepted]
A condition, which causes a re-evaluation of the decision and optionally the re-execution of a workflow.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractTrigger:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M23.0, tag v0.26.0
* Link to &rarr; Proposal workbook [AbstractTrigger.1.0.0.xlsx](https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/-/tree/master/Proposals/abstract/AbstractTrigger.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema AbstractTrigger.1.0.0.json](../../Authoring/abstract/AbstractTrigger.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractTrigger.1.0.0.json](../../Generated/abstract/AbstractTrigger.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource AbstractTrigger.1.0.0.json](../../SchemaRegistrationResources/shared-schemas/osdu/abstract/AbstractTrigger.1.0.0.json)

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams AbstractTrigger


## Outgoing Relationships for AbstractTrigger

![AbstractTrigger](../_diagrams/abstract/AbstractTrigger.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## AbstractTrigger Referenced by other Entities

![AbstractTrigger](../_diagrams/abstract/AbstractTrigger.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractTrigger Properties

## Table of AbstractTrigger Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|Condition| |string|optional|Condition|The condition expressed as human readable text, which triggers the re-evaluation of the decision.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_Remarks[]_|_[AbstractRemark.1.0.0](AbstractRemark.1.0.0.md)_|_object_|_optional_|_AbstractRemark_|_An array of free remarks or annotations. Fragment Description: A remark object, pairing a remark text with a source, e.g. an author, and a date, which is typically included in an array. The RemarkSequenceNumber acts as unique key in this case._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_flattened_|_(Not derived)_|_(No natural key)_|_(No example)_|
|Remarks[].RemarkSequenceNumber|[AbstractRemark.1.0.0](AbstractRemark.1.0.0.md)|integer|optional|Remark Sequence Number|A unique identifier for each remark record. This identifier is used to uniquely identify a member in an array of remarks.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|1|
|Remarks[].Remark|[AbstractRemark.1.0.0](AbstractRemark.1.0.0.md)|string|optional|Remark|A descriptive comment for this remark.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|Remarks[].RemarkSource|[AbstractRemark.1.0.0](AbstractRemark.1.0.0.md)|string|optional|Remark Source|The person, vendor, interpreter or other provider of information.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|Remarks[].RemarkDate|[AbstractRemark.1.0.0](AbstractRemark.1.0.0.md)|string|optional|Remark Date|The date the remark was issued.|(No pattern)|date|DateTime|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|WorkflowIDs[]<br> &rarr; [ActivityTemplate](../master-data/ActivityTemplate.1.1.0.md)| |string|optional|Workflow IDs|Relationships to zero or more activity templates representing workflows, which need to be executed when the condition is met.|<code>^[\w\-\.]+:master-data\-\-ActivityTemplate:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [ActivityTemplate](../master-data/ActivityTemplate.1.1.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractTrigger.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Included by | [BusinessDecision.1.0.0](../master-data/BusinessDecision.1.0.0.md) | DecisionQualities.DoableAlternatives[].Triggers[] | many (as array) |  |
| Included by | [BusinessDecision.1.0.0](../master-data/BusinessDecision.1.0.0.md) | Triggers[] | many (as array) |  |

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