<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# GeoJSON FeatureCollection 
GeoJSON feature collection as originally published in https://geojson.org/schema/FeatureCollection.json. Attention: the coordinate order is fixed: Longitude first, followed by Latitude, optionally height above MSL (EPSG:5714) as third coordinate.
* Link to &rarr; [Authoring Schema AbstractFeatureCollection.1.0.0](../../Authoring/abstract/AbstractFeatureCollection.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractFeatureCollection.1.0.0](../../Generated/abstract/AbstractFeatureCollection.1.0.0.json)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
## Table of GeoJSON FeatureCollection Properties (Version 1.0.0)
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Skipped for Indexing|Derived|Natural key|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----
type| |enum string|required|Type|(No description)|FeatureCollection|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|FeatureCollection
features[].type| |enum string|required|Type|(No description)|Feature|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|Feature
features[].geometry.type|oneOf[1]|enum string|required|Type|(No description)|Point|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|Point
features[].geometry.coordinates[]|oneOf[1]|number|required|Coordinates|(No description)|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
features[].geometry.bbox[]|oneOf[1]|number|optional|Bbox|(No description)|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
features[].geometry.type|oneOf[2]|enum string|required|Type|(No description)|LineString|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|LineString
features[].geometry.coordinates[][]|oneOf[2]|number|required|Coordinates|(No description)|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
features[].geometry.bbox[]|oneOf[2]|number|optional|Bbox|(No description)|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
features[].geometry.type|oneOf[3]|enum string|required|Type|(No description)|Polygon|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|Polygon
features[].geometry.coordinates[][][]|oneOf[3]|number|required|Coordinates|(No description)|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
features[].geometry.bbox[]|oneOf[3]|number|optional|Bbox|(No description)|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
features[].geometry.type|oneOf[4]|enum string|required|Type|(No description)|MultiPoint|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|MultiPoint
features[].geometry.coordinates[][]|oneOf[4]|number|required|Coordinates|(No description)|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
features[].geometry.bbox[]|oneOf[4]|number|optional|Bbox|(No description)|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
features[].geometry.type|oneOf[5]|enum string|required|Type|(No description)|MultiLineString|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|MultiLineString
features[].geometry.coordinates[][][]|oneOf[5]|number|required|Coordinates|(No description)|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
features[].geometry.bbox[]|oneOf[5]|number|optional|Bbox|(No description)|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
features[].geometry.type|oneOf[6]|enum string|required|Type|(No description)|MultiPolygon|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|MultiPolygon
features[].geometry.coordinates[][][][]|oneOf[6]|number|required|Coordinates|(No description)|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
features[].geometry.bbox[]|oneOf[6]|number|optional|Bbox|(No description)|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
features[].geometry.type|oneOf[7]|enum string|required|Type|(No description)|GeometryCollection|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|GeometryCollection
features[].geometry.geometries[].type|oneOf[7] oneOf[0]|enum string|required|Type|(No description)|Point|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|Point
features[].geometry.geometries[].coordinates[]|oneOf[7] oneOf[0]|number|required|Coordinates|(No description)|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
features[].geometry.geometries[].bbox[]|oneOf[7] oneOf[0]|number|optional|Bbox|(No description)|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
features[].geometry.geometries[].type|oneOf[7] oneOf[1]|enum string|required|Type|(No description)|LineString|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|LineString
features[].geometry.geometries[].coordinates[][]|oneOf[7] oneOf[1]|number|required|Coordinates|(No description)|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
features[].geometry.geometries[].bbox[]|oneOf[7] oneOf[1]|number|optional|Bbox|(No description)|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
features[].geometry.geometries[].type|oneOf[7] oneOf[2]|enum string|required|Type|(No description)|Polygon|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|Polygon
features[].geometry.geometries[].coordinates[][][]|oneOf[7] oneOf[2]|number|required|Coordinates|(No description)|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
features[].geometry.geometries[].bbox[]|oneOf[7] oneOf[2]|number|optional|Bbox|(No description)|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
features[].geometry.geometries[].type|oneOf[7] oneOf[3]|enum string|required|Type|(No description)|MultiPoint|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|MultiPoint
features[].geometry.geometries[].coordinates[][]|oneOf[7] oneOf[3]|number|required|Coordinates|(No description)|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
features[].geometry.geometries[].bbox[]|oneOf[7] oneOf[3]|number|optional|Bbox|(No description)|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
features[].geometry.geometries[].type|oneOf[7] oneOf[4]|enum string|required|Type|(No description)|MultiLineString|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|MultiLineString
features[].geometry.geometries[].coordinates[][][]|oneOf[7] oneOf[4]|number|required|Coordinates|(No description)|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
features[].geometry.geometries[].bbox[]|oneOf[7] oneOf[4]|number|optional|Bbox|(No description)|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
features[].geometry.geometries[].type|oneOf[7] oneOf[5]|enum string|required|Type|(No description)|MultiPolygon|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|MultiPolygon
features[].geometry.geometries[].coordinates[][][][]|oneOf[7] oneOf[5]|number|required|Coordinates|(No description)|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
features[].geometry.geometries[].bbox[]|oneOf[7] oneOf[5]|number|optional|Bbox|(No description)|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
features[].geometry.bbox[]|oneOf[7]|number|optional|Bbox|(No description)|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
features[].bbox[]| |number|optional|Bbox|(No description)|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
bbox[]| |number|optional|Bbox|(No description)|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# AbstractFeatureCollection.1.0.0 Usage

Usage Kind|Target Entity|Target Property|Cardinality
-----|-----|-----|-----
included by | [AbstractSpatialLocation.1.0.0](AbstractSpatialLocation.1.0.0.md) | Wgs84Coordinates | one
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
 
# E-R Diagram GeoJSON FeatureCollection
 
![AbstractFeatureCollection.1.0.0](../_diagrams/abstract/AbstractFeatureCollection.1.0.0.png)
 
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
# Copyright Notice
_**Copyright 2020, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._