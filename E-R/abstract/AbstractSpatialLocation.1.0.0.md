<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# AbstractSpatialLocation 
A geographic object which can be described by a set of points.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractSpatialLocation:1.0.0`
* Link to &rarr; [Authoring Schema AbstractSpatialLocation.1.0.0](../../Authoring/abstract/AbstractSpatialLocation.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractSpatialLocation.1.0.0](../../Generated/abstract/AbstractSpatialLocation.1.0.0.json)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
## Table of AbstractSpatialLocation Properties (Version 1.0.0)
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Skipped for Indexing|Derived|Natural key|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----
SpatialLocationCoordinatesDate| |string|optional|Spatial Location Coordinates Date|Date when coordinates were measured or retrieved.|(No pattern)|date-time|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
QuantitativeAccuracyBandID &rarr; [QuantitativeAccuracyBand](../reference-data/QuantitativeAccuracyBand.1.0.0.md)| |string|optional|Quantitative Accuracy Band Id|An approximate quantitative assessment of the quality of a location (accurate to > 500 m (i.e. not very accurate)), to < 1 m, etc.|<code>^[\w\-\.]+:reference-data\/QuantitativeAccuracyBand:.+:[0-9]*$</code> &rarr; [QuantitativeAccuracyBand](../reference-data/QuantitativeAccuracyBand.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
QualitativeSpatialAccuracyTypeID &rarr; [QualitativeSpatialAccuracyType](../reference-data/QualitativeSpatialAccuracyType.1.0.0.md)| |string|optional|Qualitative Spatial Accuracy Type Id|A qualitative description of the quality of a spatial location, e.g. unverifiable, not verified, basic validation.|<code>^[\w\-\.]+:reference-data\/QualitativeSpatialAccuracyType:.+:[0-9]*$</code> &rarr; [QualitativeSpatialAccuracyType](../reference-data/QualitativeSpatialAccuracyType.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
CoordinateQualityCheckPerformedBy| |string|optional|Coordinate Quality Check Performed By|The user who performed the Quality Check.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
CoordinateQualityCheckDateTime| |string|optional|Coordinate Quality Check Date Time|The date of the Quality Check.|(No pattern)|date-time|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
CoordinateQualityCheckRemarks[]| |string|optional|Coordinate Quality Check Remarks|Freetext remarks on Quality Check.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
_AsIngestedCoordinates_|_[AbstractAnyCrsFeatureCollection.1.0.0](AbstractAnyCrsFeatureCollection.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_AbstractAnyCrsFeatureCollection_|_A schema like GeoJSON FeatureCollection with a non-WGS 84 CRS context; based on https://geojson.org/schema/FeatureCollection.json. Attention: the coordinate order is fixed: Longitude/Easting/Westing/X first, followed by Latitude/Northing/Southing/Y, optionally height as third coordinate._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(Not skipped for indexing)_|_(Not derived)_|_(No natural key)_|_(No example)_
_Wgs84Coordinates_|_[AbstractFeatureCollection.1.0.0](AbstractFeatureCollection.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_GeoJSON FeatureCollection_|_GeoJSON feature collection as originally published in https://geojson.org/schema/FeatureCollection.json. Attention: the coordinate order is fixed: Longitude first, followed by Latitude, optionally height above MSL (EPSG:5714) as third coordinate._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(Not skipped for indexing)_|_(Not derived)_|_(No natural key)_|_(No example)_
OperationsApplied[]| |string|optional|Operations Applied|The audit trail of operations applied to the coordinates from the original state to the current state. The list may contain operations applied prior to ingestion as well as the operations applied to produce the Wgs84Coordinates. The text elements refer to ESRI style CRS and Transformation names, which may have to be translated to EPSG standard names.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|["conversion from ED_1950_UTM_Zone_31N to GCS_European_1950; 1 points converted", "transformation GCS_European_1950 to GCS_WGS_1984 using ED_1950_To_WGS_1984_24; 1 points successfully transformed"]
SpatialParameterTypeID &rarr; [SpatialParameterType](../reference-data/SpatialParameterType.1.0.0.md)| |string|optional|Spatial Parameter Type Id|A type of spatial representation of an object, often general (e.g. an Outline, which could be applied to Field, Reservoir, Facility, etc.) or sometimes specific (e.g. Onshore Outline, State Offshore Outline, Federal Offshore Outline, 3 spatial representations that may be used by Countries).|<code>^[\w\-\.]+:reference-data\/SpatialParameterType:.+:[0-9]*$</code> &rarr; [SpatialParameterType](../reference-data/SpatialParameterType.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
SpatialGeometryTypeID &rarr; [SpatialGeometryType](../reference-data/SpatialGeometryType.1.0.0.md)| |string|optional|Spatial Geometry Type Id|Indicates the expected look of the SpatialParameterType, e.g. Point, MultiPoint, LineString, MultiLineString, Polygon, MultiPolygon. The value constrains the type of geometries in the GeoJSON Wgs84Coordinates and AsIngestedCoordinates.|<code>^[\w\-\.]+:reference-data\/SpatialGeometryType:.+:[0-9]*$</code> &rarr; [SpatialGeometryType](../reference-data/SpatialGeometryType.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# AbstractSpatialLocation.1.0.0 Usage

Usage Kind|Target Entity|Target Property|Cardinality
-----|-----|-----|-----
included by | [AbstractAnyRecordWorkProduct.1.0.0](AbstractAnyRecordWorkProduct.1.0.0.md) | SpatialPoint | one
included by | [AbstractAnyRecordWorkProduct.1.0.0](AbstractAnyRecordWorkProduct.1.0.0.md) | SpatialArea | one
included by | [AbstractBinGrid.1.0.0](AbstractBinGrid.1.0.0.md) | ABCDBinGridSpatialLocation | one
included by | [AbstractFacility.1.0.0](AbstractFacility.1.0.0.md) | SpatialLocation | many (as array)
included by | [AbstractProject.1.0.0](AbstractProject.1.0.0.md) | SpatialLocation | one
included by | [AbstractWorkProductComponent.1.0.0](AbstractWorkProductComponent.1.0.0.md) | SpatialPoint | one
included by | [AbstractWorkProductComponent.1.0.0](AbstractWorkProductComponent.1.0.0.md) | SpatialArea | one
included by | [SeismicLineGeometry.1.0.0](../work-product-component/SeismicLineGeometry.1.0.0.md) | FirstLocation | one
included by | [SeismicLineGeometry.1.0.0](../work-product-component/SeismicLineGeometry.1.0.0.md) | LastLocation | one
included by | [SeismicTraceData.1.0.0](../work-product-component/SeismicTraceData.1.0.0.md) | LiveTraceOutline | one
included by | [Wellbore.1.0.0](../master-data/Wellbore.1.0.0.md) | ProjectedBottomHoleLocation | one
included by | [Wellbore.1.0.0](../master-data/Wellbore.1.0.0.md) | GeographicBottomHoleLocation | one
included by | [WellboreCompletion.1.0.0](../master-data/WellboreCompletion.1.0.0.md) | TopSpatialLocation | many (as array)
included by | [WellboreCompletion.1.0.0](../master-data/WellboreCompletion.1.0.0.md) | BottomSpatialLocation | many (as array)
included by | [WorkProduct.1.0.0](../work-product/WorkProduct.1.0.0.md) | SpatialPoint | one
included by | [WorkProduct.1.0.0](../work-product/WorkProduct.1.0.0.md) | SpatialArea | one
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
 
# E-R Diagram AbstractSpatialLocation
 
![AbstractSpatialLocation.1.0.0](../_diagrams/abstract/AbstractSpatialLocation.1.0.0.png)
 
 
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
 
Arrays are indicated in "Cumulative Name" by `[]`.
 
In some places the schema uses the `oneOf` JSON schema keyword. The array members represent schema options or alternatives. Only one option is realized in a specific record. For the documentation the alternatives are listed in the "Parent Type" column with the `oneOf[n]` label; "n" represents the running number of the option in the `oneOf` array.
 
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
# Copyright Notice
_**Copyright 2020, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._