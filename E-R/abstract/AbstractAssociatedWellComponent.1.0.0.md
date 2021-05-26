<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# AbstractAssociatedWellComponent [Status: Pending]
An array element of Well Master components associated with this interval, stream or segment. This is intended for associations with WellboreCompletion, WellboreContactInterval, WellheadStream, and WellReportingStream.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractAssociatedWellComponent:1.0.0`
* Link to &rarr; [Authoring Schema AbstractAssociatedWellComponent.1.0.0](../../Authoring/abstract/AbstractAssociatedWellComponent.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractAssociatedWellComponent.1.0.0](../../Generated/abstract/AbstractAssociatedWellComponent.1.0.0.json)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
## Table of AbstractAssociatedWellComponent Properties (Version 1.0.0)
 
|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|WellComponentTypeID &rarr; [WellComponentType](../reference-data/WellComponentType.1.0.0.md)| |string|required|Well Component Type ID|This represents the type of Well Component that is related to the interval, stream or segment. This is intended for associations with WellboreCompletion, WellboreContactInterval, WellheadStream, and WellReportingStream.|<code>^[\w\-\.]+:reference-data\-\-WellComponentType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [WellComponentType](../reference-data/WellComponentType.1.0.0.md)|uri-reference|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|WellComponentID &rarr; [WellboreContactInterval](../master-data/WellboreContactInterval.1.0.0.md) &rarr; [WellheadStream](../master-data/WellheadStream.1.0.0.md) &rarr; [WellReportingStream](../master-data/WellReportingStream.1.0.0.md) &rarr; [WellboreCompletion](../master-data/WellboreCompletion.1.0.0.md)| |string|required|Well Component ID|This is the associated ID of the Well Component.|<code>^[\w\-\.]+:(master-data\-\-WellboreContactInterval&#124;master-data\-\-WellheadStream&#124;master-data\-\-WellReportingStream&#124;master-data\-\-WellboreCompletion):[\w\-\.\:\%]+:[0-9]*$</code>|uri-reference|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# AbstractAssociatedWellComponent.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|
|-----|-----|-----|-----|
| Included by | [FluidWellboreIntervalSet.1.0.0](../work-product-component/FluidWellboreIntervalSet.1.0.0.md) | FluidIntervals.AssociatedWellComponents | many (as array) |
| Included by | [InstalledTubular.1.0.0](../master-data/InstalledTubular.1.0.0.md) | AssociatedWellComponent | many (as array) |
| Included by | [StratigraphicWellboreIntervalSet.1.0.0](../work-product-component/StratigraphicWellboreIntervalSet.1.0.0.md) | StratigraphicIntervals.AssociatedWellComponents | many (as array) |
| Included by | [WellboreSegment.1.0.0](../master-data/WellboreSegment.1.0.0.md) | AssociatedWellComponent | many (as array) |
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
 
# E-R Diagram AbstractAssociatedWellComponent
 
![AbstractAssociatedWellComponent.1.0.0](../_diagrams/abstract/AbstractAssociatedWellComponent.1.0.0.png)
 
 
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