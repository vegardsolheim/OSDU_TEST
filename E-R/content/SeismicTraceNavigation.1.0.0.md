<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# SeismicTraceNavigation [Status: Pending]
The OSDU standard content schema for seismic trace navigation, typically for post-stack seismic 2D lines.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:content--SeismicTraceNavigation:1.0.0`
* Schema status: DEVELOPMENT
* First deployed with milestone M21, tag v0.24.1
* Link to &rarr; Proposal workbook [SeismicTraceNavigation.1.0.0.xlsx](https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/-/tree/master/Proposals/content/SeismicTraceNavigation.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema SeismicTraceNavigation.1.0.0.json](../../Authoring/content/SeismicTraceNavigation.1.0.0.json)
* Link to &rarr; [Generated Schema SeismicTraceNavigation.1.0.0.json](../../Generated/content/SeismicTraceNavigation.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource SeismicTraceNavigation.1.0.0.json](../../SchemaRegistrationResources/shared-schemas/osdu/content/SeismicTraceNavigation.1.0.0.json)
* Link to &rarr; [Example Record SeismicTraceNavigation.1.0.0.json](../../Examples/content/SeismicTraceNavigation.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.
* Link to worked examples in context &rarr; [Topic: Seismic Line Geometry 'Content'](../../Examples/WorkedExamples/Seismic2DLineNavigation/README.md)

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams SeismicTraceNavigation


## Outgoing Relationships for SeismicTraceNavigation

![SeismicTraceNavigation](../_diagrams/content/SeismicTraceNavigation.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## SeismicTraceNavigation Referenced by other Entities

![SeismicTraceNavigation](../_diagrams/content/SeismicTraceNavigation.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# SeismicTraceNavigation Properties

## 1. Table of SeismicTraceNavigation Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|SchemaKind|[AbstractContent.1.0.0](../abstract/AbstractContent.1.0.0.md)|string|required|Schema Kind|The schema id, aka. Kind, which this record is conforming to.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osd:wks:content--SomeExampleContent:1.0.0|
|Name|[AbstractContent.1.0.0](../abstract/AbstractContent.1.0.0.md)|string|optional|Name|The name of this record.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|Description|[AbstractContent.1.0.0](../abstract/AbstractContent.1.0.0.md)|string|optional|Description|A description or remark about this content record.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_ExtensionProperties_|_[AbstractContent.1.0.0](../abstract/AbstractContent.1.0.0.md)_|_object_|_optional_|_Extension Properties_|_The standard OSDU extension point for customizations. It is good practice to declare the schema fragment kind(s) for the extension(s) in the object._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|ExtensionProperties|[AbstractContent.1.0.0](../abstract/AbstractContent.1.0.0.md)|object|optional|Extension Properties|The standard OSDU extension point for customizations. It is good practice to declare the schema fragment kind(s) for the extension(s) in the object.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 2. Table of SeismicTraceNavigation Data Properties, Section SeismicTraceNavigation

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|OriginalSeismicLineGeometryID<br> &rarr; [SeismicLineGeometry](../work-product-component/SeismicLineGeometry.1.2.0.md)| |string|optional|Original Seismic Line Geometry ID|The relationship to the original work-product-component--SeismicLineGeometry.|<code>^[\w\-\.]+:work-product-component\-\-SeismicLineGeometry:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [SeismicLineGeometry](../work-product-component/SeismicLineGeometry.1.2.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_LineSegments[]_| |_object_|_optional_|_LineSegment_|_The summary data for each line segment. At least one segment is expected. If only one segment is defined, the feature type is AnyCrsLineString/LineString, otherwise AnyCrsMultiLineString/MultiLineString. Fragment Description: Context summary data for each line segment as well as name references to link back to source navigation and seismic._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|LineSegments[].NavigationLineName| |string|optional|Navigation Line Name|The original name of the line defined by the navigation.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|ST0299-05005|
|LineSegments[].SeismicLineName| |string|optional|Seismic Line Name|The original name of the line defined by the seismic trace data.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|ST0299-05005+MIG_FIN|
|LineSegments[].NumberOfLocations| |integer|optional|Number of Locations|The number of locations/coordinates in the line segment.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|984|
|_LineSegments[].ShotPointRange_| |_object_|_optional_|_Shot Point Range_|_The shot point range._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_{"Start": 954, "End": 1468.5}_|
|LineSegments[].ShotPointRange.Start| |number|required|Start|The start point number of the range.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|LineSegments[].ShotPointRange.End| |number|required|End|The end point number of the range.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_LineSegments[].CommonMidPointRange_| |_object_|_optional_|_Common Mid-Point Range_|_The common mid-point range._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_{"Start": 2100, "End": 3083}_|
|LineSegments[].CommonMidPointRange.Start| |number|required|Start|The start point number of the range.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|LineSegments[].CommonMidPointRange.End| |number|required|End|The end point number of the range.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_LineSegments[].ShotPointCommonMidPointRatio_| |_object_|_optional_|_Shot Point to Common Mid-Point Ratio_|_The ratio definition between shot point and common mid-point numbers._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|LineSegments[].ShotPointCommonMidPointRatio.ShotPoint| |number|required|Shot Point|The number of shot point(s) (dividend) per common mid-point.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|1|
|LineSegments[].ShotPointCommonMidPointRatio.CommonMidPoint| |number|required|Common Mid Point|The divisor in the short point to common mid-point ratio.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|2|
|LineSegments[].ShotPointCommonMidPointRatio.RoundingError| |number|optional|Rounding Error|The rounding error for the shot point to common mid-point ratio. If absent the value is assumed to be 0.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|0|
|_LineSegments[].GenericLabels_| |_object_|_optional_|_Generic Labels_|_Generic text labels for the first and last coordinate._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|LineSegments[].GenericLabels.First| |string|required|First|The first label of the line segment.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|First Label|
|LineSegments[].GenericLabels.Last| |string|required|Last|The last label of the line segment.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|Last Label|
|LineSegments[].IsExtrapolated| |boolean|optional|Is Extrapolated|Has the segment been extrapolated to cover the entire trace range?|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|LineSegments[].IsInterpolated| |boolean|optional|Is Interpolated|Has the segment been interpolated?|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|TotalNumberOfLocations| |integer|optional|Total Number of Locations|The total number of coordinates equalling the total number of traces in the seismic trace dataset.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_SpatialLocation_|_[AbstractSpatialLocation.1.1.0](../abstract/AbstractSpatialLocation.1.1.0.md)_|_object_|_optional_|_AbstractSpatialLocation_|_The original and WGS 84 (GeoJSON) trace locations with annotation properties (AbstractGeoJson.PropertiesSeismic2DLineNavigation). Fragment Description: A geographic object which can be described by a set of points._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|SpatialLocation.SpatialLocationCoordinatesDate|[AbstractSpatialLocation.1.1.0](../abstract/AbstractSpatialLocation.1.1.0.md)|string|optional|Spatial Location Coordinates Date|Date when coordinates were measured or retrieved.|(No pattern)|date-time|DateTime|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|SpatialLocation.QuantitativeAccuracyBandID<br> &rarr; [QuantitativeAccuracyBand](../reference-data/QuantitativeAccuracyBand.1.0.0.md)|[AbstractSpatialLocation.1.1.0](../abstract/AbstractSpatialLocation.1.1.0.md)|string|optional|Quantitative Accuracy Band Id|An approximate quantitative assessment of the quality of a location (accurate to > 500 m (i.e. not very accurate)), to < 1 m, etc.|<code>^[\w\-\.]+:reference-data\-\-QuantitativeAccuracyBand:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [QuantitativeAccuracyBand](../reference-data/QuantitativeAccuracyBand.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|SpatialLocation.QualitativeSpatialAccuracyTypeID<br> &rarr; [QualitativeSpatialAccuracyType](../reference-data/QualitativeSpatialAccuracyType.1.0.1.md)|[AbstractSpatialLocation.1.1.0](../abstract/AbstractSpatialLocation.1.1.0.md)|string|optional|Qualitative Spatial Accuracy Type Id|A qualitative description of the quality of a spatial location, e.g. unverifiable, not verified, basic validation.|<code>^[\w\-\.]+:reference-data\-\-QualitativeSpatialAccuracyType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [QualitativeSpatialAccuracyType](../reference-data/QualitativeSpatialAccuracyType.1.0.1.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|SpatialLocation.CoordinateQualityCheckPerformedBy|[AbstractSpatialLocation.1.1.0](../abstract/AbstractSpatialLocation.1.1.0.md)|string|optional|Coordinate Quality Check Performed By|The user who performed the Quality Check.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|SpatialLocation.CoordinateQualityCheckDateTime|[AbstractSpatialLocation.1.1.0](../abstract/AbstractSpatialLocation.1.1.0.md)|string|optional|Coordinate Quality Check Date Time|The date of the Quality Check.|(No pattern)|date-time|DateTime|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|SpatialLocation.CoordinateQualityCheckRemarks[]|[AbstractSpatialLocation.1.1.0](../abstract/AbstractSpatialLocation.1.1.0.md)|string|optional|Coordinate Quality Check Remarks|Freetext remarks on Quality Check.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_SpatialLocation.AsIngestedCoordinates_|_[AbstractSpatialLocation.1.1.0](../abstract/AbstractSpatialLocation.1.1.0.md) [AbstractAnyCrsFeatureCollection.1.1.0](../abstract/AbstractAnyCrsFeatureCollection.1.1.0.md) (nested structure, follow link for details)_|_object_|_optional_|_AbstractAnyCrsFeatureCollection_|_The original or 'as ingested' coordinates (Point, MultiPoint, LineString, MultiLineString, Polygon or MultiPolygon). The name 'AsIngestedCoordinates' was chosen to contrast it to 'OriginalCoordinates', which carries the uncertainty whether any coordinate operations took place before ingestion. In cases where the original CRS is different from the as-ingested CRS, the AppliedOperations can also contain the list of operations applied to the coordinate prior to ingestion. The data structure is similar to GeoJSON FeatureCollection, however in a CRS context explicitly defined within the AbstractAnyCrsFeatureCollection. The coordinate sequence follows GeoJSON standard, i.e. 'eastward/longitude', 'northward/latitude' {, 'upward/height' unless overridden by an explicit direction in the AsIngestedCoordinates.VerticalCoordinateReferenceSystemID}. Fragment Description: A schema like GeoJSON FeatureCollection with a non-WGS 84 CRS context; based on https://geojson.org/schema/FeatureCollection.json. Attention: the coordinate order is fixed: Longitude/Easting/Westing/X first, followed by Latitude/Northing/Southing/Y, optionally height as third coordinate._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|_SpatialLocation.Wgs84Coordinates_|_[AbstractSpatialLocation.1.1.0](../abstract/AbstractSpatialLocation.1.1.0.md) [AbstractFeatureCollection.1.0.0](../abstract/AbstractFeatureCollection.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_GeoJSON FeatureCollection_|_The normalized coordinates (Point, MultiPoint, LineString, MultiLineString, Polygon or MultiPolygon) based on WGS 84 (EPSG:4326 for 2-dimensional coordinates, EPSG:4326 + EPSG:5714 (MSL) for 3-dimensional coordinates). This derived coordinate representation is intended for global discoverability only. The schema of this substructure is identical to the GeoJSON FeatureCollection https://geojson.org/schema/FeatureCollection.json. The coordinate sequence follows GeoJSON standard, i.e. longitude, latitude {, height} Fragment Description: GeoJSON feature collection as originally published in https://geojson.org/schema/FeatureCollection.json. Attention: the coordinate order is fixed: Longitude first, followed by Latitude, optionally height above MSL (EPSG:5714) as third coordinate._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|SpatialLocation.AppliedOperations[]|[AbstractSpatialLocation.1.1.0](../abstract/AbstractSpatialLocation.1.1.0.md)|string|optional|Operations Applied|The audit trail of operations applied to the coordinates from the original state to the current state. The list may contain operations applied prior to ingestion as well as the operations applied to produce the Wgs84Coordinates. The text elements refer to ESRI style CRS and Transformation names, which may have to be translated to EPSG standard names.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|["conversion from ED_1950_UTM_Zone_31N to GCS_European_1950; 1 points converted", "transformation GCS_European_1950 to GCS_WGS_1984 using ED_1950_To_WGS_1984_24; 1 points successfully transformed"]|
|SpatialLocation.SpatialParameterTypeID<br> &rarr; [SpatialParameterType](../reference-data/SpatialParameterType.1.0.0.md)|[AbstractSpatialLocation.1.1.0](../abstract/AbstractSpatialLocation.1.1.0.md)|string|optional|Spatial Parameter Type Id|A type of spatial representation of an object, often general (e.g. an Outline, which could be applied to Field, Reservoir, Facility, etc.) or sometimes specific (e.g. Onshore Outline, State Offshore Outline, Federal Offshore Outline, 3 spatial representations that may be used by Countries).|<code>^[\w\-\.]+:reference-data\-\-SpatialParameterType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [SpatialParameterType](../reference-data/SpatialParameterType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|SpatialLocation.SpatialGeometryTypeID<br> &rarr; [SpatialGeometryType](../reference-data/SpatialGeometryType.1.0.0.md)|[AbstractSpatialLocation.1.1.0](../abstract/AbstractSpatialLocation.1.1.0.md)|string|optional|Spatial Geometry Type Id|Indicates the expected look of the SpatialParameterType, e.g. Point, MultiPoint, LineString, MultiLineString, Polygon, MultiPolygon. The value constrains the type of geometries in the GeoJSON Wgs84Coordinates and AsIngestedCoordinates.|<code>^[\w\-\.]+:reference-data\-\-SpatialGeometryType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [SpatialGeometryType](../reference-data/SpatialGeometryType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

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
_**Copyright 2023, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._