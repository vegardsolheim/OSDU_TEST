<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# AbstractAnyCrsFeatureCollection 
A schema like GeoJSON FeatureCollection with a non-WGS 84 CRS context; based on https://geojson.org/schema/FeatureCollection.json. Attention: the coordinate order is fixed: Longitude/Easting/Westing/X first, followed by Latitude/Northing/Southing/Y, optionally height as third coordinate.
* Link to &rarr; [Authoring Schema AbstractAnyCrsFeatureCollection.1.0.0](../../Authoring/abstract/AbstractAnyCrsFeatureCollection.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractAnyCrsFeatureCollection.1.0.0](../../Generated/abstract/AbstractAnyCrsFeatureCollection.1.0.0.json)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
## Table of AbstractAnyCrsFeatureCollection Properties (Version 1.0.0)
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----
type| |string|required|Type|(No description)|(No pattern)|(No format)|(No example)
CoordinateReferenceSystemID &rarr; [CoordinateReferenceSystem](../reference-data/CoordinateReferenceSystem.1.0.0.md)| |string|optional|Coordinate Reference System ID|The CRS reference into the CoordinateReferenceSystem catalog.|^srn:&lt;namespace&gt;:reference-data\/CoordinateReferenceSystem:[^:]+:[0-9]*$ &rarr; [CoordinateReferenceSystem](../reference-data/CoordinateReferenceSystem.1.0.0.md)|(No format)|srn:&lt;namespace&gt;:reference-data/CoordinateReferenceSystem:EPSG-32615:
persistableReferenceCRS| |string|required|CRS Reference|The CRS reference as persistableReference string. If populated, the CoordinateReferenceSystemID takes precedence.|(No pattern)|(No format)|{&quot;lateBoundCRS&quot;:{&quot;wkt&quot;:&quot;PROJCS[\&quot;NAD_1927_StatePlane_North_Dakota_South_FIPS_3302\&quot;,GEOGCS[\&quot;GCS_North_American_1927\&quot;,DATUM[\&quot;D_North_American_1927\&quot;,SPHEROID[\&quot;Clarke_1866\&quot;,6378206.4,294.9786982]],PRIMEM[\&quot;Greenwich\&quot;,0.0],UNIT[\&quot;Degree\&quot;,0.0174532925199433]],PROJECTION[\&quot;Lambert_Conformal_Conic\&quot;],PARAMETER[\&quot;False_Easting\&quot;,2000000.0],PARAMETER[\&quot;False_Northing\&quot;,0.0],PARAMETER[\&quot;Central_Meridian\&quot;,-100.5],PARAMETER[\&quot;Standard_Parallel_1\&quot;,46.1833333333333],PARAMETER[\&quot;Standard_Parallel_2\&quot;,47.4833333333333],PARAMETER[\&quot;Latitude_Of_Origin\&quot;,45.6666666666667],UNIT[\&quot;Foot_US\&quot;,0.304800609601219],AUTHORITY[\&quot;EPSG\&quot;,32021]]&quot;,&quot;ver&quot;:&quot;PE_10_3_1&quot;,&quot;name&quot;:&quot;NAD_1927_StatePlane_North_Dakota_South_FIPS_3302&quot;,&quot;authCode&quot;:{&quot;auth&quot;:&quot;EPSG&quot;,&quot;code&quot;:&quot;32021&quot;},&quot;type&quot;:&quot;LBC&quot;},&quot;singleCT&quot;:{&quot;wkt&quot;:&quot;GEOGTRAN[\&quot;NAD_1927_To_WGS_1984_79_CONUS\&quot;,GEOGCS[\&quot;GCS_North_American_1927\&quot;,DATUM[\&quot;D_North_American_1927\&quot;,SPHEROID[\&quot;Clarke_1866\&quot;,6378206.4,294.9786982]],PRIMEM[\&quot;Greenwich\&quot;,0.0],UNIT[\&quot;Degree\&quot;,0.0174532925199433]],GEOGCS[\&quot;GCS_WGS_1984\&quot;,DATUM[\&quot;D_WGS_1984\&quot;,SPHEROID[\&quot;WGS_1984\&quot;,6378137.0,298.257223563]],PRIMEM[\&quot;Greenwich\&quot;,0.0],UNIT[\&quot;Degree\&quot;,0.0174532925199433]],METHOD[\&quot;NADCON\&quot;],PARAMETER[\&quot;Dataset_conus\&quot;,0.0],AUTHORITY[\&quot;EPSG\&quot;,15851]]&quot;,&quot;ver&quot;:&quot;PE_10_3_1&quot;,&quot;name&quot;:&quot;NAD_1927_To_WGS_1984_79_CONUS&quot;,&quot;authCode&quot;:{&quot;auth&quot;:&quot;EPSG&quot;,&quot;code&quot;:&quot;15851&quot;},&quot;type&quot;:&quot;ST&quot;},&quot;ver&quot;:&quot;PE_10_3_1&quot;,&quot;name&quot;:&quot;NAD27 * OGP-Usa Conus / North Dakota South [32021,15851]&quot;,&quot;authCode&quot;:{&quot;auth&quot;:&quot;SLB&quot;,&quot;code&quot;:&quot;32021079&quot;},&quot;type&quot;:&quot;EBC&quot;}
persistableReferenceUnitZ| |string|optional|Z-Unit Reference|The unit of measure for the Z-axis (only for 3-dimensional coordinates, where the CRS does not describe the vertical unit). Note that the direction is upwards positive, i.e. Z means height.|(No pattern)|(No format)|{&quot;baseMeasurement&quot;:{&quot;ancestry&quot;:&quot;Length&quot;,&quot;type&quot;:&quot;UM&quot;},&quot;scaleOffset&quot;:{&quot;offset&quot;:0.0,&quot;scale&quot;:0.3048},&quot;symbol&quot;:&quot;ft&quot;,&quot;type&quot;:&quot;USO&quot;}
features[].type| |string|required|Type|(No description)|(No pattern)|(No format)|(No example)
features[].geometry.type| |string|required|Type|(No description)|(No pattern)|(No format)|(No example)
features[].geometry.coordinates[]| |number|required|Coordinates|(No description)|(No pattern)|(No format)|(No example)
features[].geometry.bbox[]| |number|optional|Bbox|(No description)|(No pattern)|(No format)|(No example)
features[].geometry.type| |string|required|Type|(No description)|(No pattern)|(No format)|(No example)
features[].geometry.coordinates[][]| |number|required|Coordinates|(No description)|(No pattern)|(No format)|(No example)
features[].geometry.bbox[]| |number|optional|Bbox|(No description)|(No pattern)|(No format)|(No example)
features[].geometry.type| |string|required|Type|(No description)|(No pattern)|(No format)|(No example)
features[].geometry.coordinates[][][]| |number|required|Coordinates|(No description)|(No pattern)|(No format)|(No example)
features[].geometry.bbox[]| |number|optional|Bbox|(No description)|(No pattern)|(No format)|(No example)
features[].geometry.type| |string|required|Type|(No description)|(No pattern)|(No format)|(No example)
features[].geometry.coordinates[][]| |number|required|Coordinates|(No description)|(No pattern)|(No format)|(No example)
features[].geometry.bbox[]| |number|optional|Bbox|(No description)|(No pattern)|(No format)|(No example)
features[].geometry.type| |string|required|Type|(No description)|(No pattern)|(No format)|(No example)
features[].geometry.coordinates[][][]| |number|required|Coordinates|(No description)|(No pattern)|(No format)|(No example)
features[].geometry.bbox[]| |number|optional|Bbox|(No description)|(No pattern)|(No format)|(No example)
features[].geometry.type| |string|required|Type|(No description)|(No pattern)|(No format)|(No example)
features[].geometry.coordinates[][][][]| |number|required|Coordinates|(No description)|(No pattern)|(No format)|(No example)
features[].geometry.bbox[]| |number|optional|Bbox|(No description)|(No pattern)|(No format)|(No example)
features[].geometry.type| |string|required|Type|(No description)|(No pattern)|(No format)|(No example)
features[].geometry.geometries[].type| |string|required|Type|(No description)|(No pattern)|(No format)|(No example)
features[].geometry.geometries[].coordinates[]| |number|required|Coordinates|(No description)|(No pattern)|(No format)|(No example)
features[].geometry.geometries[].bbox[]| |number|optional|Bbox|(No description)|(No pattern)|(No format)|(No example)
features[].geometry.geometries[].type| |string|required|Type|(No description)|(No pattern)|(No format)|(No example)
features[].geometry.geometries[].coordinates[][]| |number|required|Coordinates|(No description)|(No pattern)|(No format)|(No example)
features[].geometry.geometries[].bbox[]| |number|optional|Bbox|(No description)|(No pattern)|(No format)|(No example)
features[].geometry.geometries[].type| |string|required|Type|(No description)|(No pattern)|(No format)|(No example)
features[].geometry.geometries[].coordinates[][][]| |number|required|Coordinates|(No description)|(No pattern)|(No format)|(No example)
features[].geometry.geometries[].bbox[]| |number|optional|Bbox|(No description)|(No pattern)|(No format)|(No example)
features[].geometry.geometries[].type| |string|required|Type|(No description)|(No pattern)|(No format)|(No example)
features[].geometry.geometries[].coordinates[][]| |number|required|Coordinates|(No description)|(No pattern)|(No format)|(No example)
features[].geometry.geometries[].bbox[]| |number|optional|Bbox|(No description)|(No pattern)|(No format)|(No example)
features[].geometry.geometries[].type| |string|required|Type|(No description)|(No pattern)|(No format)|(No example)
features[].geometry.geometries[].coordinates[][][]| |number|required|Coordinates|(No description)|(No pattern)|(No format)|(No example)
features[].geometry.geometries[].bbox[]| |number|optional|Bbox|(No description)|(No pattern)|(No format)|(No example)
features[].geometry.geometries[].type| |string|required|Type|(No description)|(No pattern)|(No format)|(No example)
features[].geometry.geometries[].coordinates[][][][]| |number|required|Coordinates|(No description)|(No pattern)|(No format)|(No example)
features[].geometry.geometries[].bbox[]| |number|optional|Bbox|(No description)|(No pattern)|(No format)|(No example)
features[].geometry.bbox[]| |number|optional|Bbox|(No description)|(No pattern)|(No format)|(No example)
features[].bbox[]| |number|optional|Bbox|(No description)|(No pattern)|(No format)|(No example)
bbox[]| |number|optional|Bbox|(No description)|(No pattern)|(No format)|(No example)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
 
# E-R Diagram AbstractAnyCrsFeatureCollection
 
![AbstractAnyCrsFeatureCollection.1.0.0](../_diagrams/abstract/AbstractAnyCrsFeatureCollection.1.0.0.png)
 
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
# Copyright Notice
_**Copyright 2020, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._