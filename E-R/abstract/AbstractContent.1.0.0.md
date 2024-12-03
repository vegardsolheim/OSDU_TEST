<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# AbstractContent [Status: Accepted]
The common properties used in content schemas.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractContent:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M18, tag v0.21.0
* Link to &rarr; Proposal workbook [AbstractContent.1.0.0.xlsx](../../Proposals/abstract/AbstractContent.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema AbstractContent.1.0.0.json](../../Authoring/abstract/AbstractContent.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractContent.1.0.0.json](../../Generated/abstract/AbstractContent.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource AbstractContent.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/abstract/AbstractContent.1.0.0.json)
* Link to worked examples in context &rarr; [Topic: Tabular Data](../../Examples/WorkedExamples/Reservoir%20Data/Content-ColumnBasedTable/README.md)

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams AbstractContent


## Outgoing Relationships for AbstractContent

![AbstractContent](../_diagrams/abstract/AbstractContent.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## AbstractContent Referenced by other Entities

![AbstractContent](../_diagrams/abstract/AbstractContent.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractContent Properties

## Table of AbstractContent Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|SchemaKind| |string|required|Schema Kind|The schema id, aka. Kind, which this record is conforming to.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osd:wks:content--SomeExampleContent:1.0.0|
|Name| |string|optional|Name|The name of this record.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|Description| |string|optional|Description|A description or remark about this content record.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_ExtensionProperties_| |_object_|_optional_|_Extension Properties_|_The standard OSDU extension point for customizations. It is good practice to declare the schema fragment kind(s) for the extension(s) in the object._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|ExtensionProperties| |object|optional|Extension Properties|The standard OSDU extension point for customizations. It is good practice to declare the schema fragment kind(s) for the extension(s) in the object.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractContent.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Included by | [ColumnBasedTable.1.0.0](../content/ColumnBasedTable.1.0.0.md) | allOf | one |  |
| Included by | [SeismicHistogram.1.0.0](../content/SeismicHistogram.1.0.0.md) | allOf | one |  |
| Included by | [SeismicTraceNavigation.1.0.0](../content/SeismicTraceNavigation.1.0.0.md) | allOf | one |  |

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