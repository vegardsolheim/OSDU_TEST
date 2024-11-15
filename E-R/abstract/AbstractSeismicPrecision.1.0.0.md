<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# AbstractSeismicPrecision [Status: Accepted]
A structure describing the numeric precision of a seismic dataset.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractSeismicPrecision:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M19, tag v0.22.0
* Link to &rarr; Proposal workbook [AbstractSeismicPrecision.1.0.0.xlsx](https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/-/tree/master/Proposals/abstract/AbstractSeismicPrecision.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema AbstractSeismicPrecision.1.0.0.json](../../Authoring/abstract/AbstractSeismicPrecision.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractSeismicPrecision.1.0.0.json](../../Generated/abstract/AbstractSeismicPrecision.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource AbstractSeismicPrecision.1.0.0.json](../../SchemaRegistrationResources/shared-schemas/osdu/abstract/AbstractSeismicPrecision.1.0.0.json)

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams AbstractSeismicPrecision


## Outgoing Relationships for AbstractSeismicPrecision

![AbstractSeismicPrecision](../_diagrams/abstract/AbstractSeismicPrecision.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## AbstractSeismicPrecision Referenced by other Entities

![AbstractSeismicPrecision](../_diagrams/abstract/AbstractSeismicPrecision.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractSeismicPrecision Properties

## Table of AbstractSeismicPrecision Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|WordFormat<br> &rarr; [WordFormatType](../reference-data/WordFormatType.1.0.0.md)| |string|optional|Word Format|Relationship to a reference value record for binary data types, such as INT, UINT, FLOAT, IBM_FLOAT, ASCII, EBCDIC.|<code>^[\w\-\.]+:reference-data\-\-WordFormatType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [WordFormatType](../reference-data/WordFormatType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--WordFormatType:INT:|
|WordWidth| |integer|optional|Word Width|Size of the word in bytes.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|4|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractSeismicPrecision.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Included by | [FileCollection.Bluware.OpenVDS.1.1.0](../dataset/FileCollection.Bluware.OpenVDS.1.1.0.md) | Precision | one |  |
| Included by | [FileCollection.Bluware.OpenVDS.1.2.0](../dataset/FileCollection.Bluware.OpenVDS.1.2.0.md) | Precision | one |  |
| Included by | [FileCollection.SEGD.1.1.0](../dataset/FileCollection.SEGD.1.1.0.md) | Precision | one |  |
| Included by | [FileCollection.SEGD.1.2.0](../dataset/FileCollection.SEGD.1.2.0.md) | Precision | one |  |
| Included by | [FileCollection.SEGY.1.1.0](../dataset/FileCollection.SEGY.1.1.0.md) | Precision | one |  |
| Included by | [FileCollection.SEGY.1.2.0](../dataset/FileCollection.SEGY.1.2.0.md) | Precision | one |  |
| Included by | [FileCollection.SEGY.1.3.0](../dataset/FileCollection.SEGY.1.3.0.md) | Precision | one |  |
| Included by | [FileCollection.Slb.OpenZGY.1.1.0](../dataset/FileCollection.Slb.OpenZGY.1.1.0.md) | Precision | one |  |
| Included by | [FileCollection.Slb.OpenZGY.1.2.0](../dataset/FileCollection.Slb.OpenZGY.1.2.0.md) | Precision | one |  |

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