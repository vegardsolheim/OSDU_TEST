<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# AbstractFacilityVerticalMeasurement [Status: Pending]
A location along a wellbore, _usually_ associated with some aspect of the drilling of the wellbore, but not with any intersecting _subsurface_ natural surfaces.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractFacilityVerticalMeasurement:1.1.0`
* Link to &rarr; [Proposal workbook AbstractFacilityVerticalMeasurement.1.1.0.xlsx](../../Proposals/abstract/AbstractFacilityVerticalMeasurement.1.1.0.xlsx)
* Link to &rarr; [Authoring Schema AbstractFacilityVerticalMeasurement.1.1.0.json](../../Authoring/abstract/AbstractFacilityVerticalMeasurement.1.1.0.json)
* Link to &rarr; [Generated Schema AbstractFacilityVerticalMeasurement.1.1.0.json](../../Generated/abstract/AbstractFacilityVerticalMeasurement.1.1.0.json)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
## 1. Table of AbstractFacilityVerticalMeasurement Properties (Version 1.1.0)
 
|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|EffectiveDateTime| |string|optional|Effective Date Time|The date and time at which a vertical measurement instance becomes effective.|(No pattern)|date-time|DateTime|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|VerticalMeasurement| |number|optional|Vertical Measurement|The value of the elevation or depth. Depth is positive downwards from a vertical reference or geodetic datum along a path, which can be vertical; elevation is positive upwards from a geodetic datum along a vertical path. Either can be negative.|(No pattern)|(No format)|UOM_via_property:VerticalMeasurementUnitOfMeasureID|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|TerminationDateTime| |string|optional|Termination Date Time|The date and time at which a vertical measurement instance is no longer in effect.|(No pattern)|date-time|DateTime|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|VerticalMeasurementTypeID &rarr; [VerticalMeasurementType](../reference-data/VerticalMeasurementType.1.0.0.md)| |string|optional|Vertical Measurement Type Id|Specifies the type of vertical measurement (TD, Plugback, Kickoff, Drill Floor, Rotary Table...).|<code>^[\w\-\.]+:reference-data\-\-VerticalMeasurementType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [VerticalMeasurementType](../reference-data/VerticalMeasurementType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|VerticalMeasurementPathID &rarr; [VerticalMeasurementPath](../reference-data/VerticalMeasurementPath.1.0.0.md)| |string|optional|Vertical Measurement Path Id|Specifies Measured Depth, True Vertical Depth, or Elevation.|<code>^[\w\-\.]+:reference-data\-\-VerticalMeasurementPath:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [VerticalMeasurementPath](../reference-data/VerticalMeasurementPath.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|VerticalMeasurementSourceID &rarr; [VerticalMeasurementSource](../reference-data/VerticalMeasurementSource.1.0.0.md)| |string|optional|Vertical Measurement Source Id|Specifies Driller vs Logger.|<code>^[\w\-\.]+:reference-data\-\-VerticalMeasurementSource:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [VerticalMeasurementSource](../reference-data/VerticalMeasurementSource.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|WellboreTVDTrajectoryID &rarr; [WellboreTrajectory](../work-product-component/WellboreTrajectory.1.1.0.md)| |string|optional|Wellbore Tvd Trajectory Id|Specifies what directional survey or wellpath was used to calculate the TVD.|<code>^[\w\-\.]+:work-product-component\-\-WellboreTrajectory:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [WellboreTrajectory](../work-product-component/WellboreTrajectory.1.1.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|VerticalMeasurementUnitOfMeasureID &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)| |string|optional|Vertical Measurement Unit Of Measure Id|The unit of measure for the vertical measurement. If a unit of measure and a vertical CRS are provided, the unit of measure provided is taken over the unit of measure from the CRS.|<code>^[\w\-\.]+:reference-data\-\-UnitOfMeasure:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|VerticalCRSID &rarr; [CoordinateReferenceSystem](../reference-data/CoordinateReferenceSystem.1.0.0.md)| |string|optional|Vertical Crsid|A vertical coordinate reference system defines the origin for height or depth values. It is expected that either VerticalCRSID or VerticalReferenceID reference is provided in a given vertical measurement array object, but not both.|<code>^[\w\-\.]+:reference-data\-\-CoordinateReferenceSystem:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [CoordinateReferenceSystem](../reference-data/CoordinateReferenceSystem.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|VerticalReferenceID| |string|optional|Vertical Reference Id|The reference point from which the relative vertical measurement is made. This is only populated if the measurement has no VerticalCRSID specified. The value entered must be the VerticalMeasurementID for another vertical measurement array element in this resource or its parent facility, and as a chain of measurements, they must resolve ultimately to a Vertical CRS. It is expected that a VerticalCRSID or a VerticalReferenceID is provided in a given vertical measurement array object, but not both.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|VerticalMeasurementDescription| |string|optional|Vertical Measurement Description|Text which describes a vertical measurement in detail.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_ReferencePoint_|_[AbstractChainedReferencePoint.1.0.0](AbstractChainedReferencePoint.1.0.0.md)_|_object_|_optional_|_AbstractChainedReferencePoint_|_The relationship to the ReferencePoint or ChainedReferencePoint. Fragment Description: Offset to a reference point._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## 2. Table of AbstractFacilityVerticalMeasurement Data Properties, Section ChainedVerticalReference

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|ReferencePoint.ReferencePointID|[AbstractChainedReferencePoint.1.0.0](AbstractChainedReferencePoint.1.0.0.md) oneOf[0]|string|optional|Reference Point ID|The relationship to the chained reference point.|<code>^[\w\-\.]+:(master-data\-\-ReferencePoint&#124;master-data\-\-ChainedReferencePoint):[\w\-\.\:\%]+:[0-9]*$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ReferencePoint.OffsetHeight|[AbstractChainedReferencePoint.1.0.0](AbstractChainedReferencePoint.1.0.0.md) oneOf[0]|number|optional|Offset Height|The vertical offset as hight above the ReferencePoint given by ReferencePointID, positive upwards.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ReferencePoint.Type|[AbstractChainedReferencePoint.1.0.0](AbstractChainedReferencePoint.1.0.0.md) oneOf[0]|enum string|optional|Type|The fixed type of chained reference, ChainedVerticalReference.|<code>ChainedVerticalReference</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|ChainedVerticalReference|
|ReferencePoint.VerticalUncertainty|[AbstractChainedReferencePoint.1.0.0](AbstractChainedReferencePoint.1.0.0.md) oneOf[0]|number|optional|Vertical Uncertainty|The positional uncertainty in the vertical direction.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|0.3|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## 3. Table of AbstractFacilityVerticalMeasurement Data Properties, Section Chained3DimensionalReference

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|ReferencePoint.ReferencePointID|[AbstractChainedReferencePoint.1.0.0](AbstractChainedReferencePoint.1.0.0.md) oneOf[1]|string|optional|Reference Point ID|The relationship to the chained reference point.|<code>^[\w\-\.]+:(master-data\-\-ReferencePoint&#124;master-data\-\-ChainedReferencePoint):[\w\-\.\:\%]+:[0-9]*$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ReferencePoint.OffsetX|[AbstractChainedReferencePoint.1.0.0](AbstractChainedReferencePoint.1.0.0.md) oneOf[1]|number|optional|Offset X|The X offset to the ReferencePoint data.ReferencePoint.AsIngestedCoordinates.features[0].geometry[0]. The unit and CRS context are given by data.ReferencePoint.AsIngestedCoordinates.CoordinateReferenceSystemID.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ReferencePoint.OffsetY|[AbstractChainedReferencePoint.1.0.0](AbstractChainedReferencePoint.1.0.0.md) oneOf[1]|number|optional|Offset Y|The Y offset to the ReferencePoint data.ReferencePoint.AsIngestedCoordinates.features[0].geometry[1]. The unit and CRS context are given by data.ReferencePoint.AsIngestedCoordinates.CoordinateReferenceSystemID.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ReferencePoint.OffsetZ|[AbstractChainedReferencePoint.1.0.0](AbstractChainedReferencePoint.1.0.0.md) oneOf[1]|number|optional|Offset Z|The Z offset as elevation to the ReferencePoint data.ReferencePoint.AsIngestedCoordinates.features[0].geometry[2]. The unit and CRS context are given by data.ReferencePoint.AsIngestedCoordinates.CoordinateReferenceSystemID. OffsetZ is an elevation, positive upwards.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ReferencePoint.Type|[AbstractChainedReferencePoint.1.0.0](AbstractChainedReferencePoint.1.0.0.md) oneOf[1]|enum string|optional|Type|The fixed type of chained reference, Chained3DimensionalReference.|<code>Chained3DimensionalReference</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|Chained3DimensionalReference|
|ReferencePoint.RadiusOfUncertainty|[AbstractChainedReferencePoint.1.0.0](AbstractChainedReferencePoint.1.0.0.md) oneOf[1]|number|optional|Radius of Uncertainty|The initial, horizontal positional uncertainty. In 3D this is combined with the VerticalUncertainty. The property is a length - also in case the reference point's CRS is a geographic or geodetic CRS.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|0.05|
|ReferencePoint.VerticalUncertainty|[AbstractChainedReferencePoint.1.0.0](AbstractChainedReferencePoint.1.0.0.md) oneOf[1]|number|optional|Vertical Uncertainty|The positional uncertainty in the vertical direction.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|0.1|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# AbstractFacilityVerticalMeasurement.1.1.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Included by | [Wellbore.1.1.0](../master-data/Wellbore.1.1.0.md) | VerticalMeasurements[].allOf | one |  |
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
 
# E-R Diagram AbstractFacilityVerticalMeasurement
 
![AbstractFacilityVerticalMeasurement.1.1.0](../_diagrams/abstract/AbstractFacilityVerticalMeasurement.1.1.0.png)
 
 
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