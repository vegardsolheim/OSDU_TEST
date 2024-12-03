<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# AbstractColumnValues
A single array of values. Array values have to be nullable, i.e., support null as absent value and conform to a (mandatory) ValueType, which is specified by a oneOf schema fragment
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractColumnValues:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M25.3, tag v0.28.3
* Link to &rarr; [Authoring Schema AbstractColumnValues.1.0.0.json](../../Authoring/abstract/AbstractColumnValues.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractColumnValues.1.0.0.json](../../Generated/abstract/AbstractColumnValues.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource AbstractColumnValues.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/abstract/AbstractColumnValues.1.0.0.json)
* Link to worked examples in context &rarr; [Topic: Tabular Data](../../Examples/WorkedExamples/Reservoir%20Data/Content-ColumnBasedTable/README.md)

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams AbstractColumnValues


## Outgoing Relationships for AbstractColumnValues

![AbstractColumnValues](../_diagrams/abstract/AbstractColumnValues.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## AbstractColumnValues Referenced by other Entities

![AbstractColumnValues](../_diagrams/abstract/AbstractColumnValues.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractColumnValues Properties

## 1. Table of AbstractColumnValues Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|ValueType|oneOf[0] [AbstractNumberArray.1.0.0](AbstractNumberArray.1.0.0.md)|enum string|required|Value Type|The type discriminator in the AbstractColumnValues structure.|<code>NullableFloatArray</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|NullableFloatArray|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 2. Table of AbstractColumnValues Data Properties, Section Float Value

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|Floats[]|oneOf[0] [AbstractNumberArray.1.0.0](AbstractNumberArray.1.0.0.md) anyOf[0]|number|optional|Float Value|An array of IEEE 754 floating point numbers, supporting also absent (nullable floating point numbers). Fragment Description: A valid JSON floating point number.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 3. Table of AbstractColumnValues Data Properties, Section IEEE 754 Exceptions

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|Floats[]|oneOf[0] [AbstractNumberArray.1.0.0](AbstractNumberArray.1.0.0.md) anyOf[1]|enum string|optional|IEEE 754 Exceptions|An array of IEEE 754 floating point numbers, supporting also absent (nullable floating point numbers). Fragment Description: The placeholders for NaN, +Infinity and -Infinity since JSON does not support specific symbols for those.|<code>NaN&#124;+Infinity&#124;-Infinity</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|NaN|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 4. Table of AbstractColumnValues Data Properties, Section Absent Float Value

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|ValueType|oneOf[1] [AbstractStringArray.1.0.0](AbstractStringArray.1.0.0.md)|enum string|required|Value Type|The type discriminator in the AbstractColumnValues structure.|<code>NullableStringArray</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|NullableStringArray|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 5. Table of AbstractColumnValues Data Properties, Section String Value

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|Strings[]|oneOf[1] [AbstractStringArray.1.0.0](AbstractStringArray.1.0.0.md) anyOf[0]|string|optional|String Value|An array of strings, supporting also absent values as null (nullable strings). Fragment Description: A valid string value.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 6. Table of AbstractColumnValues Data Properties, Section Absent String Value

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|ValueType|oneOf[2] [AbstractBooleanArray.1.0.0](AbstractBooleanArray.1.0.0.md)|enum string|required|Value Type|The type discriminator in the AbstractColumnValues structure.|<code>NullableBooleanArray</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|NullableBooleanArray|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 7. Table of AbstractColumnValues Data Properties, Section Boolean Value

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|Booleans[]|oneOf[2] [AbstractBooleanArray.1.0.0](AbstractBooleanArray.1.0.0.md) anyOf[0]|boolean|optional|Boolean Value|An array of boolean, supporting also absent values as null (nullable boolean). Fragment Description: A value boolean value, true or false.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 8. Table of AbstractColumnValues Data Properties, Section Absent Boolean Value

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|ValueType|oneOf[3] [AbstractIntegerArray.1.0.0](AbstractIntegerArray.1.0.0.md)|enum string|required|Value Type|The type discriminator in the AbstractColumnValues structure.|<code>NullableIntegerArray</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|NullableIntegerArray|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 9. Table of AbstractColumnValues Data Properties, Section Integer Value

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|Integers[]|oneOf[3] [AbstractIntegerArray.1.0.0](AbstractIntegerArray.1.0.0.md) anyOf[0]|integer|optional|Integer Value|An array of integers, supporting also absent values as null (nullable integers). Fragment Description: A valid integer number.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 10. Table of AbstractColumnValues Data Properties, Section Absent Integer Value

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractColumnValues.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Included by | [ColumnBasedTable.1.0.0](../content/ColumnBasedTable.1.0.0.md) | ColumnsOfValues[] | many (as array) |  |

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