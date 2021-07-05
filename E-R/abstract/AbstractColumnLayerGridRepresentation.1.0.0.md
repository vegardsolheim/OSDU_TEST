<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# AbstractColumnLayerGridRepresentation [Status: Pending]
The group of elements which all colum layer grids (ijk or unstructured) contain
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractColumnLayerGridRepresentation:1.0.0`
* Link to &rarr; [Proposal workbook AbstractColumnLayerGridRepresentation.1.0.0.xlsx](../../Proposals/abstract/AbstractColumnLayerGridRepresentation.1.0.0.xlsx)
* Link to &rarr; [Authoring Schema AbstractColumnLayerGridRepresentation.1.0.0.json](../../Authoring/abstract/AbstractColumnLayerGridRepresentation.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractColumnLayerGridRepresentation.1.0.0.json](../../Generated/abstract/AbstractColumnLayerGridRepresentation.1.0.0.json)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
## Table of AbstractColumnLayerGridRepresentation Properties (Version 1.0.0)
 
|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
| | |object|optional|AbstractColumnLayerGridRepresentation|The group of elements which all colum layer grids (ijk or unstructured) contain|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# AbstractColumnLayerGridRepresentation.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|
|-----|-----|-----|-----|
| Included by | [AbstractIjkGridRepresentation.1.0.0](AbstractIjkGridRepresentation.1.0.0.md) | allOf | one |
| Included by | [AbstractUnstructuredColumnLayerGridRepresentation.1.0.0](AbstractUnstructuredColumnLayerGridRepresentation.1.0.0.md) | allOf | one |
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
 
# E-R Diagram AbstractColumnLayerGridRepresentation
 
![AbstractColumnLayerGridRepresentation.1.0.0](../_diagrams/abstract/AbstractColumnLayerGridRepresentation.1.0.0.png)
 
 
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
_**Copyright 2021, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._