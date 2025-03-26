<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# Abstract Downtime Context [Status: Accepted]
A single, typed downtime event reference, which is 'abstracted' to AbstractProductionValueContext and then aggregated by ValueContexts properties.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractDowntimeContext:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M23.0, tag v0.26.0
* Link to &rarr; Proposal workbook [AbstractDowntimeContext.1.0.0.xlsx](../../Proposals/abstract/AbstractDowntimeContext.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema AbstractDowntimeContext.1.0.0.json](../../Authoring/abstract/AbstractDowntimeContext.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractDowntimeContext.1.0.0.json](../../Generated/abstract/AbstractDowntimeContext.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource AbstractDowntimeContext.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/abstract/AbstractDowntimeContext.1.0.0.json)

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams Abstract Downtime Context


## Outgoing Relationships for Abstract Downtime Context

![Abstract Downtime Context](../_diagrams/abstract/AbstractDowntimeContext.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Abstract Downtime Context Referenced by other Entities

![Abstract Downtime Context](../_diagrams/abstract/AbstractDowntimeContext.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Abstract Downtime Context Properties

## Table of Abstract Downtime Context Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|DowntimeEventID<br> &rarr; [DowntimeEvent](../work-product-component/DowntimeEvent.1.0.0.md)| |string|required|Downtime Event|Reference to DowntimeEvent.|<code>^[\w\-\.]+:work-product-component\-\-DowntimeEvent:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [DowntimeEvent](../work-product-component/DowntimeEvent.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ContextType| |enum string|required|Context Type|The fixed type 'Downtime Event' for this AbstractDowntimeContext|<code>Downtime Event</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|Downtime Event|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractDowntimeContext.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Included by | [ProductionValues.1.0.0](../work-product-component/ProductionValues.1.0.0.md) | ValueContexts[] | many (as array) |  |
| Included by | [ProductionValues.1.1.0](../work-product-component/ProductionValues.1.1.0.md) | ValueContexts[] | many (as array) |  |
| Included by | [ProductionValues.1.1.1](../work-product-component/ProductionValues.1.1.1.md) | ValueContexts[] | many (as array) |  |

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