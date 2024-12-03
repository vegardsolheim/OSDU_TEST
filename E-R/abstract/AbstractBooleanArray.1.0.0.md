<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# AbstractBooleanArray [Status: Pending]
A schema fragment for an array of nullable boolean (tri-state), i.e., elements of type null or a valid true or false.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractBooleanArray:1.0.0`
* Schema status: DEVELOPMENT
* First deployed with milestone M25.3, tag v0.28.3
* Link to &rarr; [Authoring Schema AbstractBooleanArray.1.0.0.json](../../Authoring/abstract/AbstractBooleanArray.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractBooleanArray.1.0.0.json](../../Generated/abstract/AbstractBooleanArray.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource AbstractBooleanArray.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/abstract/AbstractBooleanArray.1.0.0.json)
* Link to worked examples in context &rarr; [Topic: Tabular Data](../../Examples/WorkedExamples/Reservoir%20Data/Content-ColumnBasedTable/README.md)

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams AbstractBooleanArray


## Outgoing Relationships for AbstractBooleanArray

![AbstractBooleanArray](../_diagrams/abstract/AbstractBooleanArray.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## AbstractBooleanArray Referenced by other Entities

![AbstractBooleanArray](../_diagrams/abstract/AbstractBooleanArray.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractBooleanArray Properties

## 1. Table of AbstractBooleanArray Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|ValueType| |enum string|required|Value Type|The type discriminator in the AbstractColumnValues structure.|<code>NullableBooleanArray</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|NullableBooleanArray|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 2. Table of AbstractBooleanArray Data Properties, Section Boolean Value

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|Booleans[]|anyOf[0]|boolean|optional|Boolean Value|An array of boolean, supporting also absent values as null (nullable boolean). Fragment Description: A value boolean value, true or false.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 3. Table of AbstractBooleanArray Data Properties, Section Absent Boolean Value

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractBooleanArray.1.0.0 Usage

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