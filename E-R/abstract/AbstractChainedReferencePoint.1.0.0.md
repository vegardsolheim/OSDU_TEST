<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# AbstractChainedReferencePoint [Status: Pending]
Offset to a reference point.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractChainedReferencePoint:1.0.0`
* Link to &rarr; [Proposal workbook AbstractChainedReferencePoint.1.0.0.xlsx](../../Proposals/abstract/AbstractChainedReferencePoint.1.0.0.xlsx)
* Link to &rarr; [Authoring Schema AbstractChainedReferencePoint.1.0.0.json](../../Authoring/abstract/AbstractChainedReferencePoint.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractChainedReferencePoint.1.0.0.json](../../Generated/abstract/AbstractChainedReferencePoint.1.0.0.json)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
## 1. Table of AbstractChainedReferencePoint Properties (Version 1.0.0)
 
|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## 2. Table of AbstractChainedReferencePoint Data Properties, Section ChainedVerticalReference

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|ReferencePointID &rarr; [ReferencePoint](../master-data/ReferencePoint.1.0.0.md) &rarr; [ChainedReferencePoint](../master-data/ChainedReferencePoint.1.0.0.md) &rarr; [ReferencePoint](../master-data/ReferencePoint.1.0.0.md) &rarr; [ChainedReferencePoint](../master-data/ChainedReferencePoint.1.0.0.md)|oneOf[0]|string|optional|Reference Point ID|The relationship to the chained reference point.|<code>^[\w\-\.]+:(master-data\-\-ReferencePoint&#124;master-data\-\-ChainedReferencePoint):[\w\-\.\:\%]+:[0-9]*$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|OffsetHeight|oneOf[0]|number|optional|Offset Height|The vertical offset as hight above the ReferencePoint given by ReferencePointID, positive upwards.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|Type|oneOf[0]|enum string|optional|Type|The fixed type of chained reference, ChainedVerticalReference.|<code>ChainedVerticalReference</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|ChainedVerticalReference|
|VerticalUncertainty|oneOf[0]|number|optional|Vertical Uncertainty|The positional uncertainty in the vertical direction.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|0.3|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## 3. Table of AbstractChainedReferencePoint Data Properties, Section Chained3DimensionalReference

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|ReferencePointID &rarr; [ReferencePoint](../master-data/ReferencePoint.1.0.0.md) &rarr; [ChainedReferencePoint](../master-data/ChainedReferencePoint.1.0.0.md) &rarr; [ReferencePoint](../master-data/ReferencePoint.1.0.0.md) &rarr; [ChainedReferencePoint](../master-data/ChainedReferencePoint.1.0.0.md)|oneOf[1]|string|optional|Reference Point ID|The relationship to the chained reference point.|<code>^[\w\-\.]+:(master-data\-\-ReferencePoint&#124;master-data\-\-ChainedReferencePoint):[\w\-\.\:\%]+:[0-9]*$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|OffsetX|oneOf[1]|number|optional|Offset X|The X offset to the ReferencePoint data.ReferencePoint.AsIngestedCoordinates.features[0].geometry[0]. The unit and CRS context are given by data.ReferencePoint.AsIngestedCoordinates.CoordinateReferenceSystemID.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|OffsetY|oneOf[1]|number|optional|Offset Y|The Y offset to the ReferencePoint data.ReferencePoint.AsIngestedCoordinates.features[0].geometry[1]. The unit and CRS context are given by data.ReferencePoint.AsIngestedCoordinates.CoordinateReferenceSystemID.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|OffsetZ|oneOf[1]|number|optional|Offset Z|The Z offset as elevation to the ReferencePoint data.ReferencePoint.AsIngestedCoordinates.features[0].geometry[2]. The unit and CRS context are given by data.ReferencePoint.AsIngestedCoordinates.CoordinateReferenceSystemID. OffsetZ is an elevation, positive upwards.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|Type|oneOf[1]|enum string|optional|Type|The fixed type of chained reference, Chained3DimensionalReference.|<code>Chained3DimensionalReference</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|Chained3DimensionalReference|
|RadiusOfUncertainty|oneOf[1]|number|optional|Radius of Uncertainty|The initial, horizontal positional uncertainty. In 3D this is combined with the VerticalUncertainty. The property is a length - also in case the reference point's CRS is a geographic or geodetic CRS.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|0.05|
|VerticalUncertainty|oneOf[1]|number|optional|Vertical Uncertainty|The positional uncertainty in the vertical direction.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|0.1|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# AbstractChainedReferencePoint.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Included by | [AbstractFacilityVerticalMeasurement.1.1.0](AbstractFacilityVerticalMeasurement.1.1.0.md) | ReferencePoint | one |  |
| Included by | [ChainedReferencePoint.1.0.0](../master-data/ChainedReferencePoint.1.0.0.md) | Point | one |  |
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
 
# E-R Diagram AbstractChainedReferencePoint
 
![AbstractChainedReferencePoint.1.0.0](../_diagrams/abstract/AbstractChainedReferencePoint.1.0.0.png)
 
 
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