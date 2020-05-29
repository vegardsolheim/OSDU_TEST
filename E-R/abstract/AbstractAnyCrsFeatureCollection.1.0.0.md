# AbstractAnyCrsFeatureCollection
A schema like GeoJSON FeatureCollection with a non-WGS 84 CRS context; based on https://geojson.org/schema/FeatureCollection.json
* Link to [Authoring Schema AbstractAnyCrsFeatureCollection.1.0.0](../../Authoring/abstract/AbstractAnyCrsFeatureCollection.1.0.0.json)
* Link to [Generated Schema AbstractAnyCrsFeatureCollection.1.0.0](../../Generated/abstract/AbstractAnyCrsFeatureCollection.1.0.0.json)
 
[Back to Overview README](../README.md)
 
## Table of AbstractAnyCrsFeatureCollection Properties (Version 1.0.0)
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----
type| |string|required|Type|(No description)|(No pattern)|(No format)|(No example)
persistableReferenceCRS| |string|required|CRS Reference|The CRS reference as persistableReference string.|(No pattern)|(No format)|{"lateBoundCRS":{"wkt":"PROJCS[\"NAD_1927_StatePlane_North_Dakota_South_FIPS_3302\",GEOGCS[\"GCS_North_American_1927\",DATUM[\"D_North_American_1927\",SPHEROID[\"Clarke_1866\",6378206.4,294.9786982]],PRIMEM[\"Greenwich\",0.0],UNIT[\"Degree\",0.0174532925199433]],PROJECTION[\"Lambert_Conformal_Conic\"],PARAMETER[\"False_Easting\",2000000.0],PARAMETER[\"False_Northing\",0.0],PARAMETER[\"Central_Meridian\",-100.5],PARAMETER[\"Standard_Parallel_1\",46.1833333333333],PARAMETER[\"Standard_Parallel_2\",47.4833333333333],PARAMETER[\"Latitude_Of_Origin\",45.6666666666667],UNIT[\"Foot_US\",0.304800609601219],AUTHORITY[\"EPSG\",32021]]","ver":"PE_10_3_1","name":"NAD_1927_StatePlane_North_Dakota_South_FIPS_3302","authCode":{"auth":"EPSG","code":"32021"},"type":"LBC"},"singleCT":{"wkt":"GEOGTRAN[\"NAD_1927_To_WGS_1984_79_CONUS\",GEOGCS[\"GCS_North_American_1927\",DATUM[\"D_North_American_1927\",SPHEROID[\"Clarke_1866\",6378206.4,294.9786982]],PRIMEM[\"Greenwich\",0.0],UNIT[\"Degree\",0.0174532925199433]],GEOGCS[\"GCS_WGS_1984\",DATUM[\"D_WGS_1984\",SPHEROID[\"WGS_1984\",6378137.0,298.257223563]],PRIMEM[\"Greenwich\",0.0],UNIT[\"Degree\",0.0174532925199433]],METHOD[\"NADCON\"],PARAMETER[\"Dataset_conus\",0.0],AUTHORITY[\"EPSG\",15851]]","ver":"PE_10_3_1","name":"NAD_1927_To_WGS_1984_79_CONUS","authCode":{"auth":"EPSG","code":"15851"},"type":"ST"},"ver":"PE_10_3_1","name":"NAD27 * OGP-Usa Conus / North Dakota South [32021,15851]","authCode":{"auth":"SLB","code":"32021079"},"type":"EBC"}
persistableReferenceUnitZ| |string|optional|Z-Unit Reference|The unit of measure for the Z-axis (only for 3-dimensional coordinates, where the CRS does not describe the vertical unit).|(No pattern)|(No format)|{"baseMeasurement":{"ancestry":"Length","type":"UM"},"scaleOffset":{"offset":0.0,"scale":0.3048},"symbol":"ft","type":"USO"}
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
 
[Back to Overview README](../README.md)
 
 
# E-R Diagram AbstractAnyCrsFeatureCollection
 
![AbstractAnyCrsFeatureCollection.1.0.0](../_diagrams/abstract/AbstractAnyCrsFeatureCollection.1.0.0.png)
 
 
[Back to Overview README](../README.md)
 