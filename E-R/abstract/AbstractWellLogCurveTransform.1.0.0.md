<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# AbstractWellLogCurveTransform [Status: Pending]
A data structure describing a depth correction set of curves assumed to be interpolatable.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractWellLogCurveTransform:1.0.0`
* Schema status: DEVELOPMENT
* First deployed with milestone M24.0, tag v0.27.0
* Link to &rarr; Proposal workbook [AbstractWellLogCurveTransform.1.0.0.xlsx](../../Proposals/abstract/AbstractWellLogCurveTransform.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema AbstractWellLogCurveTransform.1.0.0.json](../../Authoring/abstract/AbstractWellLogCurveTransform.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractWellLogCurveTransform.1.0.0.json](../../Generated/abstract/AbstractWellLogCurveTransform.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource AbstractWellLogCurveTransform.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/abstract/AbstractWellLogCurveTransform.1.0.0.json)

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams AbstractWellLogCurveTransform


## Outgoing Relationships for AbstractWellLogCurveTransform

![AbstractWellLogCurveTransform](../_diagrams/abstract/AbstractWellLogCurveTransform.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## AbstractWellLogCurveTransform Referenced by other Entities

![AbstractWellLogCurveTransform](../_diagrams/abstract/AbstractWellLogCurveTransform.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractWellLogCurveTransform Properties

## Table of AbstractWellLogCurveTransform Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|WellLogID<br> &rarr; [WellLog](../work-product-component/WellLog.1.5.0.md)| |string|required|Well Log ID|The reference to a WellLog instance, which contains the data.Curves[] sharing the same index (with same number of samples). The curves are designed such that linear interpolation and extrapolation provides good enough quality.|<code>^[\w\-\.]+:work-product-component\-\-WellLog:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [WellLog](../work-product-component/WellLog.1.5.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_Curves[]_|_[AbstractCurveReference.1.0.0](AbstractCurveReference.1.0.0.md)_|_object_|_required_|_AbstractCurveReference_|_Individual curves with firm zero-depth point definitions. Fragment Description: A single element in an array of WellLogTransform Curves array._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_nested_|_(Not derived)_|_(No natural key)_|_(No example)_|
|Curves[].CurveID|[AbstractCurveReference.1.0.0](AbstractCurveReference.1.0.0.md)|string|required|Curve ID|The Curve ID, which matches the element in the WellLog data.Curves[].CurveID. The semantics are further defined by the VerticalMeasurement property group. This property is required.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_Curves[].VerticalMeasurement_|_[AbstractCurveReference.1.0.0](AbstractCurveReference.1.0.0.md) [AbstractFacilityVerticalMeasurement.1.0.0](AbstractFacilityVerticalMeasurement.1.0.0.md)_|_object_|_required_|_AbstractFacilityVerticalMeasurement_|_The definition of a zero depth or zero time point for the curve values. This property is required for index curves.  It can be a simple reference to a Well's or Wellbore's zero-depth/zero-time point (VerticalReferenceID) or an explicit distance from a vertical datum (VerticalCRSID (implying direction elevation/height or depth) and VerticalMeasurement). Fragment Description: A location along a wellbore, _usually_ associated with some aspect of the drilling of the wellbore, but not with any intersecting _subsurface_ natural surfaces._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|Curves[].VerticalMeasurement.EffectiveDateTime|[AbstractCurveReference.1.0.0](AbstractCurveReference.1.0.0.md) [AbstractFacilityVerticalMeasurement.1.0.0](AbstractFacilityVerticalMeasurement.1.0.0.md)|string|optional|Effective Date Time|The date and time at which a vertical measurement instance becomes effective.|(No pattern)|date-time|DateTime|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|Curves[].VerticalMeasurement.VerticalMeasurement|[AbstractCurveReference.1.0.0](AbstractCurveReference.1.0.0.md) [AbstractFacilityVerticalMeasurement.1.0.0](AbstractFacilityVerticalMeasurement.1.0.0.md)|number|optional|Vertical Measurement|The value of the elevation or depth. Depth is positive downwards from a vertical reference or geodetic datum along a path, which can be vertical; elevation is positive upwards from a geodetic datum along a vertical path. Either can be negative.|(No pattern)|(No format)|UOM_via_property:VerticalMeasurementUnitOfMeasureID|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|Curves[].VerticalMeasurement.TerminationDateTime|[AbstractCurveReference.1.0.0](AbstractCurveReference.1.0.0.md) [AbstractFacilityVerticalMeasurement.1.0.0](AbstractFacilityVerticalMeasurement.1.0.0.md)|string|optional|Termination Date Time|The date and time at which a vertical measurement instance is no longer in effect.|(No pattern)|date-time|DateTime|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|Curves[].VerticalMeasurement.VerticalMeasurementTypeID<br> &rarr; [VerticalMeasurementType](../reference-data/VerticalMeasurementType.1.0.2.md)|[AbstractCurveReference.1.0.0](AbstractCurveReference.1.0.0.md) [AbstractFacilityVerticalMeasurement.1.0.0](AbstractFacilityVerticalMeasurement.1.0.0.md)|string|optional|Vertical Measurement Type Id|Specifies the type of vertical measurement (TD, Plugback, Kickoff, Drill Floor, Rotary Table...).|<code>^[\w\-\.]+:reference-data\-\-VerticalMeasurementType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [VerticalMeasurementType](../reference-data/VerticalMeasurementType.1.0.2.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|Curves[].VerticalMeasurement.VerticalMeasurementPathID<br> &rarr; [VerticalMeasurementPath](../reference-data/VerticalMeasurementPath.1.0.1.md)|[AbstractCurveReference.1.0.0](AbstractCurveReference.1.0.0.md) [AbstractFacilityVerticalMeasurement.1.0.0](AbstractFacilityVerticalMeasurement.1.0.0.md)|string|optional|Vertical Measurement Path Id|Specifies Measured Depth, True Vertical Depth, or Elevation.|<code>^[\w\-\.]+:reference-data\-\-VerticalMeasurementPath:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [VerticalMeasurementPath](../reference-data/VerticalMeasurementPath.1.0.1.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|Curves[].VerticalMeasurement.VerticalMeasurementSourceID<br> &rarr; [VerticalMeasurementSource](../reference-data/VerticalMeasurementSource.1.0.0.md)|[AbstractCurveReference.1.0.0](AbstractCurveReference.1.0.0.md) [AbstractFacilityVerticalMeasurement.1.0.0](AbstractFacilityVerticalMeasurement.1.0.0.md)|string|optional|Vertical Measurement Source Id|Specifies Driller vs Logger.|<code>^[\w\-\.]+:reference-data\-\-VerticalMeasurementSource:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [VerticalMeasurementSource](../reference-data/VerticalMeasurementSource.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|Curves[].VerticalMeasurement.WellboreTVDTrajectoryID<br> &rarr; [WellboreTrajectory](../work-product-component/WellboreTrajectory.1.3.0.md)|[AbstractCurveReference.1.0.0](AbstractCurveReference.1.0.0.md) [AbstractFacilityVerticalMeasurement.1.0.0](AbstractFacilityVerticalMeasurement.1.0.0.md)|string|optional|Wellbore Tvd Trajectory Id|Specifies what directional survey or wellpath was used to calculate the TVD.|<code>^[\w\-\.]+:work-product-component\-\-WellboreTrajectory:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [WellboreTrajectory](../work-product-component/WellboreTrajectory.1.3.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|Curves[].VerticalMeasurement.VerticalMeasurementUnitOfMeasureID<br> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)|[AbstractCurveReference.1.0.0](AbstractCurveReference.1.0.0.md) [AbstractFacilityVerticalMeasurement.1.0.0](AbstractFacilityVerticalMeasurement.1.0.0.md)|string|optional|Vertical Measurement Unit Of Measure Id|The unit of measure for the vertical measurement. If a unit of measure and a vertical CRS are provided, the unit of measure provided is taken over the unit of measure from the CRS.|<code>^[\w\-\.]+:reference-data\-\-UnitOfMeasure:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|Curves[].VerticalMeasurement.VerticalCRSID<br> &rarr; [CoordinateReferenceSystem](../reference-data/CoordinateReferenceSystem.1.1.0.md)|[AbstractCurveReference.1.0.0](AbstractCurveReference.1.0.0.md) [AbstractFacilityVerticalMeasurement.1.0.0](AbstractFacilityVerticalMeasurement.1.0.0.md)|string|optional|Vertical Crsid|A vertical coordinate reference system defines the origin for height or depth values. It is expected that either VerticalCRSID or VerticalReferenceID reference is provided in a given vertical measurement array object, but not both.|<code>^[\w\-\.]+:reference-data\-\-CoordinateReferenceSystem:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [CoordinateReferenceSystem](../reference-data/CoordinateReferenceSystem.1.1.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|Curves[].VerticalMeasurement.VerticalReferenceID|[AbstractCurveReference.1.0.0](AbstractCurveReference.1.0.0.md) [AbstractFacilityVerticalMeasurement.1.0.0](AbstractFacilityVerticalMeasurement.1.0.0.md)|string|optional|Vertical Reference Id|The reference point from which the relative vertical measurement is made. This is only populated if the measurement has no VerticalCRSID specified. The value entered must match the VerticalMeasurementID for another vertical measurement array element in Wellbore or Well or in a related parent facility. The relationship should be  declared explicitly in VerticalReferenceEntityID. Any chain of measurements must ultimately resolve to a Vertical CRS. It is expected that a VerticalCRSID or a VerticalReferenceID is provided in a given vertical measurement array object, but not both.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|Curves[].VerticalMeasurement.VerticalReferenceEntityID<br> &rarr; [Wellbore](../master-data/Wellbore.1.5.1.md)<br> &rarr; [Well](../master-data/Well.1.3.0.md)<br> &rarr; [Rig](../master-data/Rig.1.2.0.md)|[AbstractCurveReference.1.0.0](AbstractCurveReference.1.0.0.md) [AbstractFacilityVerticalMeasurement.1.0.0](AbstractFacilityVerticalMeasurement.1.0.0.md)|string|optional|Vertical Reference Entity Id|This relationship identifies the entity (aka record) in which the VerticalReferenceID is found; It could be a different OSDU entity or a self-reference. For example, a Wellbore VerticalMeasurement may reference a member of a VerticalMeasurements[] array in its parent Well record. Alternatively, VerticalReferenceEntityID may be populated with the ID of its own Wellbore record to make explicit that VerticalReferenceID is intended to be found in this record, not another.|<code>^[\w\-\.]+:(master-data\-\-Wellbore&#124;master-data\-\-Well&#124;master-data\-\-Rig):[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [Wellbore](../master-data/Wellbore.1.5.1.md) &rarr; [Well](../master-data/Well.1.3.0.md) &rarr; [Rig](../master-data/Rig.1.2.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|Curves[].VerticalMeasurement.VerticalMeasurementDescription|[AbstractCurveReference.1.0.0](AbstractCurveReference.1.0.0.md) [AbstractFacilityVerticalMeasurement.1.0.0](AbstractFacilityVerticalMeasurement.1.0.0.md)|string|optional|Vertical Measurement Description|Text which describes a vertical measurement in detail.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|Curves[].IsMonotonic|[AbstractCurveReference.1.0.0](AbstractCurveReference.1.0.0.md)|boolean|optional|Is Monotonic|This curve instance is monotonic. If true the look-up with linear interpolation yields a single point in all other curves in the set. If false, a look up may return more than one interpolated value. Assume false if not populated.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractWellLogCurveTransform.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Included by | [DepthCorrectionActivity.1.0.0](../work-product-component/DepthCorrectionActivity.1.0.0.md) | ContributingCurves[] | many (as array) |  |
| Included by | [DepthCorrectionActivity.1.0.0](../work-product-component/DepthCorrectionActivity.1.0.0.md) | TransformationCurveSet | one |  |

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