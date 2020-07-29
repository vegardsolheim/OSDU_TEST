<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# AbstractBinGrid 
The shared properties for a bin grid.
* Link to &rarr; [Authoring Schema AbstractBinGrid.1.0.0](../../Authoring/abstract/AbstractBinGrid.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractBinGrid.1.0.0](../../Generated/abstract/AbstractBinGrid.1.0.0.json)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
## Table of AbstractBinGrid Properties (Version 1.0.0)
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----
BinGridName| |string|optional|Bin Grid Name|Name of bin grid (e.g., GEOCO_GREENCYN_PHV_2012).  Probably the name as it exists in a separate corporate store if OSDU is not main system.|(No pattern)|(No format)|(No example)
BinGridTypeID &rarr; [SeismicBinGridType](../reference-data/SeismicBinGridType.1.0.0.md)| |string|optional|Bin Grid Type Id|Type of bin grid (Acquisition, Processing, Velocity, MagGrav, Magnetics, Gravity, GeologicModel, Reprojected, etc.)|^srn:&lt;namespace&gt;:reference-data\/SeismicBinGridType:[^:]+:[0-9]*$ &rarr; [SeismicBinGridType](../reference-data/SeismicBinGridType.1.0.0.md)|(No format)|(No example)
SourceBinGridID| |integer|optional|Source Bin Grid Id|Identifier of the source bin grid as stored in a corporate database/application if OSDU is not main system.|(No pattern)|(No format)|(No example)
SourceBinGridAppID| |string|optional|Source Bin Grid App Id|Identifier (name) of the corporate database/application that stores the source bin grid definitions if OSDU is not main system.|(No pattern)|(No format)|(No example)
CoveragePercent| |number|optional|Coverage Percent|Nominal design fold as intended by the bin grid definition, expressed as the mode in percentage points (60 fold = 6000%).|(No pattern)|(No format)|(No example)
BinGridDefinitionMethodTypeID &rarr; [BinGridDefinitionMethodType](../reference-data/BinGridDefinitionMethodType.1.0.0.md)| |string|optional|Bin Grid Definition Method Type Id|This identifies how the Bin Grid is defined:  4=ABCD four-points method was used to define the grid (P6 parameters are optional and can contain derived values; P6BinNodeIncrementOnIAxis and P6BinNodeIncrementOnJaxis can be used as part of four-point method).  Use a perspective transformation to map between map coordinates and bin coordinates. Note point order.  6=P6 definition method was used to define the bin grid (ABCD points are optional and can contain derived values; ABCDBinGridSpatialLocation must specify the projected CRS).  Use an affine transformation to map between map coordinates and bin coordinates.|^srn:&lt;namespace&gt;:reference-data\/BinGridDefinitionMethodType:[^:]+:[0-9]*$ &rarr; [BinGridDefinitionMethodType](../reference-data/BinGridDefinitionMethodType.1.0.0.md)|(No format)|(No example)
ABCDBinGridLocalCoordinates[].x|[AbstractCoordinates.1.0.0](AbstractCoordinates.1.0.0.md)|number|optional|X|x is Easting or Longitude.|(No pattern)|(No format)|(No example)
ABCDBinGridLocalCoordinates[].y|[AbstractCoordinates.1.0.0](AbstractCoordinates.1.0.0.md)|number|optional|Y|y is Northing or Latitude.|(No pattern)|(No format)|(No example)
ABCDBinGridSpatialLocation.SpatialLocationCoordinatesDate|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|string|optional|Spatial Location Coordinates Date|Date when coordinates were measured or retrieved.|(No pattern)|date-time|(No example)
ABCDBinGridSpatialLocation.QuantitativeAccuracyBandID &rarr; [QuantitativeAccuracyBand](../reference-data/QuantitativeAccuracyBand.1.0.0.md)|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|string|optional|Quantitative Accuracy Band Id|An approximate quantitative assessment of the quality of a location (accurate to > 500 m (i.e. not very accurate)), to < 1 m, etc.|^srn:&lt;namespace&gt;:reference-data\/QuantitativeAccuracyBand:[^:]+:[0-9]*$ &rarr; [QuantitativeAccuracyBand](../reference-data/QuantitativeAccuracyBand.1.0.0.md)|(No format)|(No example)
ABCDBinGridSpatialLocation.QualitativeSpatialAccuracyTypeID &rarr; [QualitativeSpatialAccuracyType](../reference-data/QualitativeSpatialAccuracyType.1.0.0.md)|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|string|optional|Qualitative Spatial Accuracy Type Id|A qualitative description of the quality of a spatial location, e.g. unverifiable, not verified, basic validation.|^srn:&lt;namespace&gt;:reference-data\/QualitativeSpatialAccuracyType:[^:]+:[0-9]*$ &rarr; [QualitativeSpatialAccuracyType](../reference-data/QualitativeSpatialAccuracyType.1.0.0.md)|(No format)|(No example)
ABCDBinGridSpatialLocation.CoordinateQualityCheckPerformedBy|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|string|optional|Coordinate Quality Check Performed By|The user who performed the Quality Check.|(No pattern)|(No format)|(No example)
ABCDBinGridSpatialLocation.CoordinateQualityCheckDateTime|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|string|optional|Coordinate Quality Check Date Time|The date of the Quality Check.|(No pattern)|date-time|(No example)
ABCDBinGridSpatialLocation.CoordinateQualityCheckRemark|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|string|optional|Coordinate Quality Check Remark|Freetext remark on Quality Check.|(No pattern)|(No format)|(No example)
ABCDBinGridSpatialLocation.Coordinates[].x|[AbstractCoordinates.1.0.0](AbstractCoordinates.1.0.0.md)|number|optional|X|x is Easting or Longitude.|(No pattern)|(No format)|(No example)
ABCDBinGridSpatialLocation.Coordinates[].y|[AbstractCoordinates.1.0.0](AbstractCoordinates.1.0.0.md)|number|optional|Y|y is Northing or Latitude.|(No pattern)|(No format)|(No example)
ABCDBinGridSpatialLocation.SpatialParameterTypeID &rarr; [SpatialParameterType](../reference-data/SpatialParameterType.1.0.0.md)|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|string|optional|Spatial Parameter Type Id|A type of spatial representation of an object, often general (e.g. an Outline, which could be applied to Field, Reservoir, Facility, etc.) or sometimes specific (e.g. Onshore Outline, State Offshore Outline, Federal Offshore Outline, 3 spatial representations that may be used by Countries).|^srn:&lt;namespace&gt;:reference-data\/SpatialParameterType:[^:]+:[0-9]*$ &rarr; [SpatialParameterType](../reference-data/SpatialParameterType.1.0.0.md)|(No format)|(No example)
ABCDBinGridSpatialLocation.SpatialGeometryTypeID &rarr; [SpatialGeometryType](../reference-data/SpatialGeometryType.1.0.0.md)|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|string|optional|Spatial Geometry Type Id|Indicates the expected look of the SPATIAL_PARAMETER_TYPE, e.g. a point, a line, a polyline (e.g. coastline, made up of vertexes), an area, a volume. E.g. a Well Surface is a point (an identifiable feature in its own right), a coastline could be a polyline.|^srn:&lt;namespace&gt;:reference-data\/SpatialGeometryType:[^:]+:[0-9]*$ &rarr; [SpatialGeometryType](../reference-data/SpatialGeometryType.1.0.0.md)|(No format)|(No example)
ABCDBinGridSpatialLocation.VerticalCRSID &rarr; [VerticalCRS](../reference-data/VerticalCRS.1.0.0.md)|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|string|optional|Vertical Crsid|Vertical CRS.|^srn:&lt;namespace&gt;:reference-data\/VerticalCRS:[^:]+:[0-9]*$ &rarr; [VerticalCRS](../reference-data/VerticalCRS.1.0.0.md)|(No format)|(No example)
ABCDBinGridSpatialLocation.HorizontalCRSID &rarr; [HorizontalCRS](../reference-data/HorizontalCRS.1.0.0.md)|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|string|optional|Horizontal Crsid|Horizontal CRS.|^srn:&lt;namespace&gt;:reference-data\/HorizontalCRS:[^:]+:[0-9]*$ &rarr; [HorizontalCRS](../reference-data/HorizontalCRS.1.0.0.md)|(No format)|(No example)
ABCDBinGridSpatialLocation.Elevation|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|number|optional|Elevation|The elevation of the measured coordinates above the datum expressed by the VerticalCRS.|(No pattern)|(No format)|(No example)
ABCDBinGridSpatialLocation.HeightAboveGroundLevel|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|number|optional|Height Above Ground Level|The height of the measured coordinates above the ground.|(No pattern)|(No format)|(No example)
ABCDBinGridSpatialLocation.HeightAboveGroundLevelUOMID &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)|[AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md)|string|optional|Height Above Ground Level Uomid|Unit of Measure for the height above ground level.|^srn:&lt;namespace&gt;:reference-data\/UnitOfMeasure:[^:]+:[0-9]*$ &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)|(No format)|(No example)
P6TransformationMethod| |integer|optional|P6 Transformation Method|EPSG code: 9666 for right-handed, 1049 for left-handed.  See IOGP Guidance Note 373-07-2 and 483-6.|(No pattern)|(No format)|(No example)
P6BinGridOriginI| |number|optional|P6 Bin Grid Origin I|Inline coordinate of tie point (e.g., center or A point)|(No pattern)|(No format)|(No example)
P6BinGridOriginJ| |number|optional|P6 Bin Grid Origin J|Crossline coordinate of tie point (e.g., center or A point)|(No pattern)|(No format)|(No example)
P6BinGridOriginEasting| |number|optional|P6 Bin Grid Origin Easting|Easting coordinate of tie point (e.g., center or A point)|(No pattern)|(No format)|(No example)
P6BinGridOriginNorthing| |number|optional|P6 Bin Grid Origin Northing|Northing coordinate of tie point (e.g., center or A point)|(No pattern)|(No format)|(No example)
P6ScaleFactorOfBinGrid| |number|optional|P6 Scale Factor Of Bin Grid|Scale factor for Bin Grid.  If not provided then 1 is assumed. Unit is unity.|(No pattern)|(No format)|(No example)
P6BinWidthOnIaxis| |number|optional|P6 Bin Width On Iaxis|Distance between two inlines at the given increment apart, e.g., 30 m with P6BinNodeIncrementOnIaxis=1.  Unit from projected CRS in ABCDBinGridSpatialLocation|(No pattern)|(No format)|(No example)
P6BinWidthOnJaxis| |number|optional|P6 Bin Width On Jaxis|Distance between two crosslines at the given increment apart, e.g., 25 m with P6BinNodeIncrementOnJaxis=4.  Unit from projected CRS in ABCDBinGridSpatialLocation|(No pattern)|(No format)|(No example)
P6MapGridBearingOfBinGridJaxis| |number|optional|P6 Map Grid Bearing Of Bin Grid Jaxis|Clockwise angle from grid north (in projCRS) in degrees from 0 to 360 of the direction of increasing crosslines (constant inline), i.e., of the vector from point A to B. |(No pattern)|(No format)|(No example)
P6BinNodeIncrementOnIaxis| |integer|optional|P6 Bin Node Increment On Iaxis|Increment (positive integer) for the inline coordinate. If not provided then 1 is assumed.  The bin grid definition is expected to have increment 1 and the increment stored with the SeismicTraceData (“inline increment”) takes precedence over the increment set at the BinGrid.  Alternatively the increments are allowed to be defined with the BinGrid, but this should be avoided to allow for variations in sampling in trace data sets.|(No pattern)|(No format)|(No example)
P6BinNodeIncrementOnJaxis| |integer|optional|P6 Bin Node Increment On Jaxis|Increment (positive integer) for the crossline coordinate. If not provided then 1 is assumed.  The bin grid definition is expected to have increment 1 and the increment stored with the SeismicTraceData (“crossline increment”) takes precedence over the increment set at the BinGrid. Alternatively the increments are allowed to be defined with the BinGrid, but this should be avoided to allow for variations in sampling in trace data sets.|(No pattern)|(No format)|(No example)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
 
# E-R Diagram AbstractBinGrid
 
![AbstractBinGrid.1.0.0](../_diagrams/abstract/AbstractBinGrid.1.0.0.png)
 
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
# Copyright Notice
_**Copyright 2020, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._