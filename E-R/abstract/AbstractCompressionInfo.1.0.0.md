<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# AbstractCompressionInfo [Status: Accepted]
A schema fragment containing information about the compression applied. This is typically included for types supporting compression in the dataset group-type.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractCompressionInfo:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone Initial R3, tag v0.5.0
* **Superseded by** &rarr; [`osdu:wks:AbstractCompressionInfo:1.1.0`](AbstractCompressionInfo.1.1.0.md)
* **Migration Guide (M19)** [`osdu:wks:AbstractCompressionInfo:1.0.0` &rarr; `osdu:wks:AbstractCompressionInfo:1.1.0`](../../Guides/MigrationGuides/M19/abstract--AbstractCompressionInfo.1.0.0.md)
* Link to &rarr; Proposal workbook [AbstractCompressionInfo.1.0.0.xlsx](https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/-/tree/master/Proposals/abstract/AbstractCompressionInfo.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema AbstractCompressionInfo.1.0.0.json](../../Authoring/abstract/AbstractCompressionInfo.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractCompressionInfo.1.0.0.json](../../Generated/abstract/AbstractCompressionInfo.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource AbstractCompressionInfo.1.0.0.json](../../SchemaRegistrationResources/shared-schemas/osdu/abstract/AbstractCompressionInfo.1.0.0.json)

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams AbstractCompressionInfo


## Outgoing Relationships for AbstractCompressionInfo

![AbstractCompressionInfo](../_diagrams/abstract/AbstractCompressionInfo.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## AbstractCompressionInfo Referenced by other Entities

![AbstractCompressionInfo](../_diagrams/abstract/AbstractCompressionInfo.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractCompressionInfo Properties

## Table of AbstractCompressionInfo Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|LossyCompressionIndicator| |boolean|optional|Lossy Compression Indicator|Boolean that warns that an imperfect compression algorithm has been applied to the bulk binary data.  Details of the compression method need to be discovered from the format properties and file access methods.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|CompressionMethodTypeID<br> &rarr; [CompressionMethodType](../reference-data/CompressionMethodType.1.0.1.md)| |string|optional|Compression Method Type Id|Name of a compression algorithm applied to the data as stored.|<code>^[\w\-\.]+:reference-data\-\-CompressionMethodType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [CompressionMethodType](../reference-data/CompressionMethodType.1.0.1.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|CompressionLevel| |number|optional|Compression Level|Number indicating degree of fidelity present in bulk data resulting from compression.  Meaning of number depends on algorithm.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractCompressionInfo.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Included by | [File.CompressedVectorHeaders.1.0.0](../dataset/File.CompressedVectorHeaders.1.0.0.md) | allOf | one |  |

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
_**Copyright 2022, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._