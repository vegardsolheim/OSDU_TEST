<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# AbstractNumberArray [Status: Pending]
A schema fragment for an array of floating point numbers (IEEE 754 compatible, supporting NaN and +Infinity and -Infinity, as well as absent values (nullable floating point)".
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractNumberArray:1.0.0`
* Schema status: DEVELOPMENT
* First deployed with milestone M25.3, tag v0.28.3
* Link to &rarr; [Authoring Schema AbstractNumberArray.1.0.0.json](../../Authoring/abstract/AbstractNumberArray.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractNumberArray.1.0.0.json](../../Generated/abstract/AbstractNumberArray.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource AbstractNumberArray.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/abstract/AbstractNumberArray.1.0.0.json)
* Link to worked examples in context &rarr; [Topic: Tabular Data](../../Examples/WorkedExamples/Reservoir%20Data/Content-ColumnBasedTable/README.md)

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams AbstractNumberArray


## Outgoing Relationships for AbstractNumberArray

![AbstractNumberArray](../_diagrams/abstract/AbstractNumberArray.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## AbstractNumberArray Referenced by other Entities

![AbstractNumberArray](../_diagrams/abstract/AbstractNumberArray.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractNumberArray Properties

## 1. Table of AbstractNumberArray Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|ValueType| |enum string|required|Value Type|The type discriminator in the AbstractColumnValues structure.|<code>NullableFloatArray</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|NullableFloatArray|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 2. Table of AbstractNumberArray Data Properties, Section Float Value

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|Floats[]|anyOf[0]|number|optional|Float Value|An array of IEEE 754 floating point numbers, supporting also absent (nullable floating point numbers). Fragment Description: A valid JSON floating point number.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 3. Table of AbstractNumberArray Data Properties, Section IEEE 754 Exceptions

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|Floats[]|anyOf[1]|enum string|optional|IEEE 754 Exceptions|An array of IEEE 754 floating point numbers, supporting also absent (nullable floating point numbers). Fragment Description: The placeholders for NaN, +Infinity and -Infinity since JSON does not support specific symbols for those.|<code>NaN&#124;+Infinity&#124;-Infinity</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|NaN|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 4. Table of AbstractNumberArray Data Properties, Section Absent Float Value

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractNumberArray.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Included by | [AbstractColumnValues.1.0.0](AbstractColumnValues.1.0.0.md) | oneOf | one |  |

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