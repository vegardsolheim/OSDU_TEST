<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# AbstractSpatialLocation 
A geographic object which can be described by a set of points.
* Link to &rarr; [Authoring Schema AbstractSpatialLocation.1.0.0](../../Authoring/abstract/AbstractSpatialLocation.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractSpatialLocation.1.0.0](../../Generated/abstract/AbstractSpatialLocation.1.0.0.json)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
## Table of AbstractSpatialLocation Properties (Version 1.0.0)
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Skipped for Indexing|Derived|Natural key|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----
SpatialLocationCoordinatesDate| |string|optional|Spatial Location Coordinates Date|Date when coordinates were measured or retrieved.|(No pattern)|date-time|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
QuantitativeAccuracyBandID &rarr; [QuantitativeAccuracyBand](../reference-data/QuantitativeAccuracyBand.1.0.0.md)| |string|optional|Quantitative Accuracy Band Id|An approximate quantitative assessment of the quality of a location (accurate to > 500 m (i.e. not very accurate)), to < 1 m, etc.|^srn:&lt;namespace&gt;:reference-data\/QuantitativeAccuracyBand:[^:]+:[0-9]*$ &rarr; [QuantitativeAccuracyBand](../reference-data/QuantitativeAccuracyBand.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
QualitativeSpatialAccuracyTypeID &rarr; [QualitativeSpatialAccuracyType](../reference-data/QualitativeSpatialAccuracyType.1.0.0.md)| |string|optional|Qualitative Spatial Accuracy Type Id|A qualitative description of the quality of a spatial location, e.g. unverifiable, not verified, basic validation.|^srn:&lt;namespace&gt;:reference-data\/QualitativeSpatialAccuracyType:[^:]+:[0-9]*$ &rarr; [QualitativeSpatialAccuracyType](../reference-data/QualitativeSpatialAccuracyType.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
CoordinateQualityCheckPerformedBy| |string|optional|Coordinate Quality Check Performed By|The user who performed the Quality Check.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
CoordinateQualityCheckDateTime| |string|optional|Coordinate Quality Check Date Time|The date of the Quality Check.|(No pattern)|date-time|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
CoordinateQualityCheckRemark| |string|optional|Coordinate Quality Check Remark|Freetext remark on Quality Check.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
Coordinates[].x|[AbstractCoordinates.1.0.0](AbstractCoordinates.1.0.0.md)|number|optional|X|x is Easting or Longitude.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
Coordinates[].y|[AbstractCoordinates.1.0.0](AbstractCoordinates.1.0.0.md)|number|optional|Y|y is Northing or Latitude.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
SpatialParameterTypeID &rarr; [SpatialParameterType](../reference-data/SpatialParameterType.1.0.0.md)| |string|optional|Spatial Parameter Type Id|A type of spatial representation of an object, often general (e.g. an Outline, which could be applied to Field, Reservoir, Facility, etc.) or sometimes specific (e.g. Onshore Outline, State Offshore Outline, Federal Offshore Outline, 3 spatial representations that may be used by Countries).|^srn:&lt;namespace&gt;:reference-data\/SpatialParameterType:[^:]+:[0-9]*$ &rarr; [SpatialParameterType](../reference-data/SpatialParameterType.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
SpatialGeometryTypeID &rarr; [SpatialGeometryType](../reference-data/SpatialGeometryType.1.0.0.md)| |string|optional|Spatial Geometry Type Id|Indicates the expected look of the SPATIAL_PARAMETER_TYPE, e.g. a point, a line, a polyline (e.g. coastline, made up of vertexes), an area, a volume. E.g. a Well Surface is a point (an identifiable feature in its own right), a coastline could be a polyline.|^srn:&lt;namespace&gt;:reference-data\/SpatialGeometryType:[^:]+:[0-9]*$ &rarr; [SpatialGeometryType](../reference-data/SpatialGeometryType.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
VerticalCRSID &rarr; [VerticalCRS](../reference-data/VerticalCRS.1.0.0.md)| |string|optional|Vertical Crsid|Vertical CRS.|^srn:&lt;namespace&gt;:reference-data\/VerticalCRS:[^:]+:[0-9]*$ &rarr; [VerticalCRS](../reference-data/VerticalCRS.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
HorizontalCRSID &rarr; [HorizontalCRS](../reference-data/HorizontalCRS.1.0.0.md)| |string|optional|Horizontal Crsid|Horizontal CRS.|^srn:&lt;namespace&gt;:reference-data\/HorizontalCRS:[^:]+:[0-9]*$ &rarr; [HorizontalCRS](../reference-data/HorizontalCRS.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
Elevation| |number|optional|Elevation|The elevation of the measured coordinates above the datum expressed by the VerticalCRS.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
HeightAboveGroundLevel| |number|optional|Height Above Ground Level|The height of the measured coordinates above the ground.|(No pattern)|(No format)|UOM_via_property:HeightAboveGroundLevelUOMID|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
HeightAboveGroundLevelUOMID &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)| |string|optional|Height Above Ground Level Uomid|Unit of Measure for the height above ground level.|^srn:&lt;namespace&gt;:reference-data\/UnitOfMeasure:[^:]+:[0-9]*$ &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
 
# E-R Diagram AbstractSpatialLocation
 
![AbstractSpatialLocation.1.0.0](../_diagrams/abstract/AbstractSpatialLocation.1.0.0.png)
 
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
# Copyright Notice
_**Copyright 2020, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._