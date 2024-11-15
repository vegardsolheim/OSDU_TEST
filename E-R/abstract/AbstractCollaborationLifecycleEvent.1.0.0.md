<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# AbstractCollaborationLifecycleEvent [Status: Accepted]
An event in the lifecycle of a CollaborationProject containing references to the CollaborationProjectCollections involved at the time of the event.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractCollaborationLifecycleEvent:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M24.2, tag v0.27.2
* Link to &rarr; Proposal workbook [AbstractCollaborationLifecycleEvent.1.0.0.xlsx](https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/-/tree/master/Proposals/abstract/AbstractCollaborationLifecycleEvent.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema AbstractCollaborationLifecycleEvent.1.0.0.json](../../Authoring/abstract/AbstractCollaborationLifecycleEvent.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractCollaborationLifecycleEvent.1.0.0.json](../../Generated/abstract/AbstractCollaborationLifecycleEvent.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource AbstractCollaborationLifecycleEvent.1.0.0.json](../../SchemaRegistrationResources/shared-schemas/osdu/abstract/AbstractCollaborationLifecycleEvent.1.0.0.json)
* Link to worked examples in context &rarr; [Topic: Collaboration Project](../../Examples/WorkedExamples/Collaboration/README.md)

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams AbstractCollaborationLifecycleEvent


## Outgoing Relationships for AbstractCollaborationLifecycleEvent

![AbstractCollaborationLifecycleEvent](../_diagrams/abstract/AbstractCollaborationLifecycleEvent.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## AbstractCollaborationLifecycleEvent Referenced by other Entities

![AbstractCollaborationLifecycleEvent](../_diagrams/abstract/AbstractCollaborationLifecycleEvent.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractCollaborationLifecycleEvent Properties

## Table of AbstractCollaborationLifecycleEvent Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|EventID| |string|optional|EventID|A unique identifier of this event element in a sequence of events as, e.g., in CollaborationProject.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|CreationEvent|
|Name| |string|optional|Name|A user-given event name.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|DateTime| |string|optional|Date and Time|The date and time of the event.|(No pattern)|date-time|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|Remark| |string|optional|Remark|A user defined remark associated with this event.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ResourceCollectionID<br> &rarr; [CollaborationProjectCollection](../work-product-component/CollaborationProjectCollection.1.0.0.md)| |string|optional|Resource Collection ID|The relationship to a CollaborationProjectCollection containing the System of Record resources used by the project.|<code>^[\w\-\.]+:work-product-component\-\-CollaborationProjectCollection:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [CollaborationProjectCollection](../work-product-component/CollaborationProjectCollection.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|WIPResourceCollectionID<br> &rarr; [CollaborationProjectCollection](../work-product-component/CollaborationProjectCollection.1.0.0.md)| |string|optional|WIP Resource Collection ID|The relationship to a CollaborationProjectCollection containing the Work in Progress resources published in the context of the project.|<code>^[\w\-\.]+:work-product-component\-\-CollaborationProjectCollection:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [CollaborationProjectCollection](../work-product-component/CollaborationProjectCollection.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractCollaborationLifecycleEvent.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Included by | [CollaborationProject.1.0.0](../master-data/CollaborationProject.1.0.0.md) | LifecycleEvents[] | many (as array) |  |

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