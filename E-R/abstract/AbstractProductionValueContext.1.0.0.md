<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# Abstract Production Value Context [Status: Accepted]
An event, or activity based context to an entity, which describe the details of the occurences which resulted in the recorded production values.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractProductionValueContext:1.0.0`
* Schema status: PUBLISHED
* Link to &rarr; Proposal workbook [AbstractProductionValueContext.1.0.0.xlsx](../../Proposals/abstract/AbstractProductionValueContext.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema AbstractProductionValueContext.1.0.0.json](../../Authoring/abstract/AbstractProductionValueContext.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractProductionValueContext.1.0.0.json](../../Generated/abstract/AbstractProductionValueContext.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource AbstractProductionValueContext.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/abstract/AbstractProductionValueContext.1.0.0.json)

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams Abstract Production Value Context


## Outgoing Relationships for Abstract Production Value Context

![Abstract Production Value Context](../_diagrams/abstract/AbstractProductionValueContext.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Abstract Production Value Context Referenced by other Entities

![Abstract Production Value Context](../_diagrams/abstract/AbstractProductionValueContext.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Abstract Production Value Context Properties

## Table of Abstract Production Value Context Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_oneOf_|_[AbstractDowntimeContext.1.0.0](AbstractDowntimeContext.1.0.0.md)_|_object_|_optional_|_Abstract Downtime Context_|_A single, typed downtime event reference, which is 'abstracted' to AbstractProductionValueContext and then aggregated by ValueContexts properties._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|oneOf.DowntimeEventID &rarr; [DowntimeEvent](../master-data/DowntimeEvent.1.0.0.md)|[AbstractDowntimeContext.1.0.0](AbstractDowntimeContext.1.0.0.md)|string|required|Downtime Event|Reference to DowntimeEvent.|<code>^[\w\-\.]+:master-data\-\-DowntimeEvent:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [DowntimeEvent](../master-data/DowntimeEvent.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|oneOf.ContextType|[AbstractDowntimeContext.1.0.0](AbstractDowntimeContext.1.0.0.md)|const string|required|Context Type|The fixed type 'Downtime Event' for this AbstractDowntimeContext|<code>Downtime Event</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|Downtime Event|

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