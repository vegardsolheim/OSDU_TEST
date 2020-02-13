
<a name="seismic-3d"></a>
# Seismic 3D
**Seismic 3D  (Main Definition)**
*A Seismic 3D cube with a bulk data reference and bin grid definition, i.e. a regular lattice defined on a projected coordinate reference system.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
acl|[tagDictionary](#tagdictionary)|Access Control List|The access control tags associated with this entity.|No|-|-|-
ancestry|[linkList](#linklist)|Ancestry|The links to data, which constitute the inputs.|No|-|-|-
data|[seismic3dData](#seismic3ddata)|Seismic 3D Data|Seismic 3D data container|No|-|-|-
id|string|Entity ID|The unique identifier of the entity|No|slb:wke:seismic3d-941e4b31b03e423698b78 4e205864fc|-|-
kind|string|Seismic 3D Kind|Well-known seismic3d kind specification|No|-|slb:wks:seismic3d:1.0.5|-
legal|[legal](#legal)|Legal Tags|The entity's legal tags.|No|-|-|-
meta|array of [metaItem](#metaitem)|Frame of Reference Meta Data|The meta data section linking the 'unitKey', 'crsKey' to self-contained definitions (persistableReference)|No|-|-|-
type|string|Entity Type|The reference entity type as declared in common:metadata:entity:*.|No|-|-|-
version|number|Seismic 3D Version Number|The version number of this seismic3d data set; set by the framework.|No|1040891613125385|-|int64

<a name="additionalmetaitem"></a>

[Top](#seismic-3d)

### additionalMetaItem
**Additional Metadata  (Partial Definition)**
*A named value providing additional meta data to the data set.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
name|string|Property Name|The name of the property.|No|SOURCE_MEDIA_NUMBER|-|-
value|-|Property Value|The value for the given property name, can be any type or null|No|XX376856277|-|-
valueAsString|string|Property Value as String|The value represented as a string for indexing purposes.|No|XX376856277|-|-

<a name="anycrsgeojsonfeature"></a>

[Top](#seismic-3d)

### anyCrsGeoJsonFeature
**AnyCrsGeoJSON Feature  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
geometry|[anyCrsGeoJsonFeatureGeometry](#anycrsgeojsonfeaturegeometry)|-|-|Yes|-|-|-
properties|[object](#object)|-|-|No|-|-|-
type|string|-|-|Yes|Enumeration: AnyCrsFeature|-|-

<a name="anycrsgeojsonfeaturecollection"></a>

[Top](#seismic-3d)

### anyCrsGeoJsonFeatureCollection
**AnyCrsGeoJSON Feature  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
features|array of [anyCrsGeoJsonFeature](#anycrsgeojsonfeature)|-|-|Yes|-|-|-
persistableReferenceCrs|string|-|Source CRS as persistable reference string|Yes|{"lateBoundCRS":{"wkt":"GEOGCS[\"GCS_Provisional_S_American_1956\",DATUM[\"D_Provisional_S_American_1956\",SPHEROID[\"International_1924\",6378388.0,297.0]],PRIMEM[\"Greenwich\",0.0],UNIT[\"Degree\",0.0174532925199433],AUTHORITY[\"EPSG\",4248]]","ver":"PE_10_3_1","name":"GCS_Provisional_S_American_1956","authCode":{"auth":"EPSG","code":"4248"},"type":"LBC"},"singleCT":{"wkt":"GEOGTRAN[\"PSAD_1956_To_WGS_1984_9\",GEOGCS[\"GCS_Provisional_S_American_1956\",DATUM[\"D_Provisional_S_American_1956\",SPHEROID[\"International_1924\",6378388.0,297.0]],PRIMEM[\"Greenwich\",0.0],UNIT[\"Degree\",0.0174532925199433]],GEOGCS[\"GCS_WGS_1984\",DATUM[\"D_WGS_1984\",SPHEROID[\"WGS_1984\",6378137.0,298.257223563]],PRIMEM[\"Greenwich\",0.0],UNIT[\"Degree\",0.0174532925199433]],METHOD[\"Geocentric_Translation\"],PARAMETER[\"X_Axis_Translation\",-295.0],PARAMETER[\"Y_Axis_Translation\",173.0],PARAMETER[\"Z_Axis_Translation\",-371.0],AUTHORITY[\"EPSG\",1209]]","ver":"PE_10_3_1","name":"PSAD_1956_To_WGS_1984_9","authCode":{"auth":"EPSG","code":"1209"},"type":"ST"},"ver":"PE_10_3_1","name":"PSAD56 * DMA-Ven [4248,1209]","authCode":{"auth":"SLB","code":"4248009"},"type":"EBC"}|-|-
persistableReferenceUnitZ|string|-|Vertical axis unit (unitZ) as persistable reference string; optional except for 3D coordinates defined with 2D CRS.|No|{"scaleOffset":{"scale":0.3048,"offset" 0.0},"symbol":"ft","baseMeasurement":{"a ncestry":"Length","type":"UM"},"type":"U SO"}|-|-
properties|[object](#object)|-|-|No|-|-|-
type|string|-|-|Yes|Enumeration: AnyCrsFeatureCollection|-|-

<a name="anycrsgeojsonfeaturegeometry"></a>

[Top](#seismic-3d)

### anyCrsGeoJsonFeatureGeometry
**  (Partial Definition)**
*AnyCrsGeoJson feature geometry - oneOf workaround in OAS2.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
type|string|-|The geometry type|Yes|Enumeration: AnyCrsPoint; AnyCrsLineString; AnyCrsPolygon; AnyCrsMultiPoint; AnyCrsMultiLineString; AnyCrsMultiPolygon; AnyCrsGeometryCollection|-|-

<a name="anycrsgeojsongeometry"></a>

[Top](#seismic-3d)

### anyCrsGeoJsonGeometry
**AnyCrsGeoJson gemoetry  (Partial Definition)**
*AnyCrsGeoJson geometry*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
type|string|-|the geometry type|Yes|Enumeration: AnyCrsPoint; AnyCrsLineString; AnyCrsPolygon; AnyCrsMultiPoint; AnyCrsMultiLineString; AnyCrsMultiPolygon|-|-

<a name="anycrsgeojsongeometrycollection"></a>

[Top](#seismic-3d)

### anyCrsGeoJsonGeometryCollection
**AnyCrsGeoJSON GeometryCollection  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
geometries|array of [anyCrsGeoJsonGeometry](#anycrsgeojsongeometry)|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: AnyCrsGeometryCollection|-|-

<a name="anycrsgeojsonlinestring"></a>

[Top](#seismic-3d)

### anyCrsGeoJsonLineString
**AnyCrsGeoJSON LineString  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
coordinates|array of [array](#array)|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: AnyCrsLineString|-|-

<a name="anycrsgeojsonmultilinestring"></a>

[Top](#seismic-3d)

### anyCrsGeoJsonMultiLineString
**AnyCrsGeoJSON MultiLineString  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
coordinates|array of [array](#array)|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: AnyCrsMultiLineString|-|-

<a name="anycrsgeojsonmultipoint"></a>

[Top](#seismic-3d)

### anyCrsGeoJsonMultiPoint
**AnyCrsGeoJSON MultiPoint  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
coordinates|array of [array](#array)|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: AnyCrsMultiPoint|-|-

<a name="anycrsgeojsonmultipolygon"></a>

[Top](#seismic-3d)

### anyCrsGeoJsonMultiPolygon
**AnyCrsGeoJSON MultiPolygon  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
coordinates|array of [array](#array)|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: AnyCrsMultiPolygon|-|-

<a name="anycrsgeojsonpoint"></a>

[Top](#seismic-3d)

### anyCrsGeoJsonPoint
**AnyCrsGeoJSON Point  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
coordinates|array of number|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: AnyCrsPoint|-|-

<a name="anycrsgeojsonpolygon"></a>

[Top](#seismic-3d)

### anyCrsGeoJsonPolygon
**AnyCrsGeoJSON Polygon  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
coordinates|array of [array](#array)|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: AnyCrsPolygon|-|-

<a name="bingridoperation"></a>

[Top](#seismic-3d)

### binGridOperation
**Bin Grid Operation (1049, 9666)  (Partial Definition)**
*Affine transform (EPSG 1049, 9666) from a projected coordinate reference system 'NativeProjectCrs' to a bin grid (aka grid lattice).*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
binGridOriginEasting|number|Bin Grid Origin Easting|The value of the map grid Easting at the bin grid definition point. The unit is derived from from the CRS; look up via 'frameOfReference.crs'.|Yes|1276435.30328|-|-
binGridOriginI|number|Bin Grid Origin I|The value of the I-axis coordinate at the bin grid definition point. The I-axis is rotated 90 degrees clockwise from the J-axis for transformationMethodNumber=9666 or rotated counter-clockwise from the J-axis for transformationMethodNumber=1049.|Yes|1|-|-
binGridOriginJ|number|Bin Grid Origin J|The value of the J-axis coordinate at the bin grid definition point.|Yes|1|-|-
binGridOriginNorthing|number|Bin Grid Origin Northing|The value of the map grid Northing at the bin grid definition point. The unit is derived from from the CRS; look up via 'frameOfReference.crs'.|Yes|242030.606061|-|-
binGridScaleFactor|number|Bin Grid Scale Factor|The point scale factor of the map grid coordinate reference system at a point within the bin grid. Generally either the bin grid origin or the centre of the bin grid will be the chosen point.|Yes|1|-|-
binNodeIncrementI|number|Bin Node Increment I-Axis|The numerical increment between successive bin nodes on the I-axis.|Yes|1|-|-
binNodeIncrementJ|number|Bin Node Increment J-Axis|The numerical increment between successive bin nodes on the J-axis.|Yes|1|-|-
binWidthI|number|Bin Width I-Axis|The nominal separation of bin nodes on the bin grid I-axis. (Note: the actual bin node separation is the product of the nominal separation and the scale factor of the bin grid). The unit is derived from from the CRS; look up via 'frameOfReference.crs'.|Yes|60|-|-
binWidthJ|number|Bin Width J-Axis|The nominal separation of bin nodes on the bin grid J-axis. (Note: the actual bin node separation is the product of the nominal separation and the scale factor of the bin grid). The unit is derived from from the CRS; look up via 'frameOfReference.crs'.|Yes|120|-|-
crsKey|string|Target NativeProjectCrs Name|Deprecated: The key, e.g. name of the target projected CRS.|No|NativeProjectedCrs|-|-
mapGridBearingJ|number|Map Bearing J-Axis|The orientation of the bin grid J-axis measured clockwise from map grid north.|Yes|206.583673352|-|-
persistableReferenceCrs|string|CRS Reference|The self-contained CRS description; the persistableReference string contains the full CRS definition, potentially including a transformation to WGS 84.|Yes|{"lateBoundCRS":{"wkt":"PROJCS[\"NAD_1927_StatePlane_Louisiana_South_FIPS_1702\",GEOGCS[\"GCS_North_American_1927\",DATUM[\"D_North_American_1927\",SPHEROID[\"Clarke_1866\",6378206.4,294.9786982]],PRIMEM[\"Greenwich\",0.0],UNIT[\"Degree\",0.0174532925199433]],PROJECTION[\"Lambert_Conformal_Conic\"],PARAMETER[\"False_Easting\",2000000.0],PARAMETER[\"False_Northing\",0.0],PARAMETER[\"Central_Meridian\",-91.3333333333333],PARAMETER[\"Standard_Parallel_1\",29.3],PARAMETER[\"Standard_Parallel_2\",30.7],PARAMETER[\"Latitude_Of_Origin\",28.6666666666667],UNIT[\"Foot_US\",0.304800609601219],AUTHORITY[\"EPSG\",26782]]","ver":"PE_10_3_1","name":"NAD_1927_StatePlane_Louisiana_South_FIPS_1702","authCode":{"auth":"EPSG","code":"26782"},"type":"LBC"},"singleCT":{"wkt":"GEOGTRAN[\"NAD_1927_To_WGS_1984_79_CONUS\",GEOGCS[\"GCS_North_American_1927\",DATUM[\"D_North_American_1927\",SPHEROID[\"Clarke_1866\",6378206.4,294.9786982]],PRIMEM[\"Greenwich\",0.0],UNIT[\"Degree\",0.0174532925199433]],GEOGCS[\"GCS_WGS_1984\",DATUM[\"D_WGS_1984\",SPHEROID[\"WGS_1984\",6378137.0,298.257223563]],PRIMEM[\"Greenwich\",0.0],UNIT[\"Degree\",0.0174532925199433]],METHOD[\"NADCON\"],PARAMETER[\"Dataset_conus\",0.0],AUTHORITY[\"EPSG\",15851]]","ver":"PE_10_3_1","name":"NAD_1927_To_WGS_1984_79_CONUS","authCode":{"auth":"EPSG","code":"15851"},"type":"ST"},"ver":"PE_10_3_1","name":"NAD27 * OGP-Usa Conus / Louisiana South [26782,15851]","authCode":{"auth":"SLB","code":"26782079"},"type":"EBC"}|-|-
transformationMethodNumber|integer|Transformation Method Number|The EPSG code number for the transformation method. Code=9666: bin grid I-axis is rotated 90 degrees clockwise from the J-axis when viewed from above the plane containing the two axes; Code=1049: bin grid I-axis is rotated 90 degrees counter-clockwise from the J-axis when viewed from above the plane containing the two axes.|Yes|Enumeration: 1049; 9666|-|-
unitKeyBearing|string|Unit Key Bearing|The unitKey, i.e. the name of the corresponding meta array item, example: meta[i]["name"] == "dega".|No|-|dega|-

<a name="bulkreference"></a>

[Top](#seismic-3d)

### bulkReference
**  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
size|number|Dataset Size|The size of the dataset in bytes.|No|1024|-|int64
type|string|Type|The bulk representation type.|No|ZGY|-|-
url|string|Bulk URL|A URL to the bulk data. The protocol part of the URL does not have to be https, it could be gs:// for GCS or sd:// for seismic store. However file:// should not be used as they are not global.|No|sd://SNTC/colors/test.zgy|-|-

<a name="elevationreference"></a>

[Top](#seismic-3d)

### elevationReference
**Elevation Reference  (Partial Definition)**
*The entity's elevation reference, the elevation above MSL where vertical property is 0. Examples: MD==0, Elevation_Depth==0, TVD==0.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
elevationReference|oneOf [simpleElevationReference](#simpleelevationreference) [timeElevationReference](#timeelevationreference)|Elevation Reference|The entity's elevation reference, the elevation above MSL where vertical property is 0. Examples: MD==0, Elevation_Depth==0, TVD==0.|No|-|-|-

<a name="geojsonfeature"></a>

[Top](#seismic-3d)

### geoJsonFeature
**GeoJSON Feature  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
geometry|-|-|-|Yes|-|-|-
properties|-|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: Feature|-|-

<a name="geojsonfeaturecollection"></a>

[Top](#seismic-3d)

### geoJsonFeatureCollection
**GeoJSON FeatureCollection  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
features|array of [geoJsonFeature](#geojsonfeature)|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: FeatureCollection|-|-

<a name="geojsonlinestring"></a>

[Top](#seismic-3d)

### geoJsonLineString
**GeoJSON LineString  (Partial Definition)**
*GeoJSON LineString as defined in http://geojson.org/schema/LineString.json.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
coordinates|array of [array](#array)|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: LineString|-|-

<a name="geojsonmultilinestring"></a>

[Top](#seismic-3d)

### geoJsonMultiLineString
**GeoJSON MultiLineString  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
coordinates|array of [array](#array)|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: MultiLineString|-|-

<a name="geojsonmultipoint"></a>

[Top](#seismic-3d)

### geoJsonMultiPoint
**GeoJSON Point  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
coordinates|array of [array](#array)|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: MultiPoint|-|-

<a name="geojsonmultipolygon"></a>

[Top](#seismic-3d)

### geoJsonMultiPolygon
**MultiPolygon  (Partial Definition)**
*GeoJSON MultiPolygon derived from http://geojson.org/schema/MultiPolygon.json*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|Bounding box in longitude, latitude WGS 84.|No|-|-|-
coordinates|array of [array](#array)|-|Array of polygons (minimum 2D), containing an array of point coordinates (longitude, latitude, (optionally elevation and other properties).|Yes|-|-|-
type|string|-|-|Yes|Enumeration: MultiPolygon|-|-

<a name="geojsonpoint"></a>

[Top](#seismic-3d)

### geoJsonPoint
**GeoJSON Point  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
coordinates|array of number|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: Point|-|-

<a name="legal"></a>

[Top](#seismic-3d)

### legal
**Legal Meta Data  (Partial Definition)**
*Legal meta data like legal tags, relevant other countries, legal status.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
legaltags|array of string|Legal Tags|The list of legal tags, see compliance API.|No|-|-|-
otherRelevantDataCountries|array of string|Other Relevant Data Countries|The list of other relevant data countries using the ISO 2-letter codes, see compliance API.|No|-|-|-
status|string|Legal Status|The legal status.|No|-|-|-

<a name="linklist"></a>

[Top](#seismic-3d)

### linkList
**Link List  (Partial Definition)**
*A named list of entities in the data lake as a dictionary item.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
additionalProperties.items|array of string|Link List|An array of one or more entity references in the data lake.|No|-|-|-

<a name="metaitem"></a>

[Top](#seismic-3d)

### metaItem
**Frame of Reference Meta Data Item  (Partial Definition)**
*A meta data item, which allows the association of named properties or property values to a Unit/Measurement/CRS/Azimuth/Time context.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
kind|string|Reference Kind|The kind of reference, unit, measurement, CRS or azimuth reference.|Yes|Enumeration: CRS; Unit; Measurement; AzimuthReference; DateTime|-|-
name|string|Name or Symbol|The name of the CRS or the symbol/name of the unit|No|NAD27 * OGP-Usa Conus / North Dakota South [32021,15851]; ft|-|-
persistableReference|string|Persistable Reference|The persistable reference string uniquely identifying the CRS or Unit|Yes|{"scaleOffset":{"scale":0.3048006096012 92,"offset":0.0},"symbol":"ftUS","baseMe asurement":{"ancestry":"Length","type":" UM"},"type":"USO"}|-|-
propertyNames|array of string|Attribute Names|The list of property names, to which this meta data item provides Unit/CRS context to. Data structures, which come in a single frame of reference, can register the property name, others require a full path like "data.structureA.propertyB" to define a unique context.|No|"elevationFromMsl"; "totalDepthMdDriller"; "wellHeadProjected"|-|-
propertyValues|array of string|Attribute Names|The list of property values, to which this meta data item provides Unit/CRS context to. Typically a unit symbol is a value to a data structure; this symbol is then registered in this propertyValues array and the persistableReference provides the absolute reference.|No|"F"; "ftUS"; "deg"|-|-
uncertainty|number|Uncertainty|The uncertainty of the values measured given the unit or CRS unit.|No|-|-|-

<a name="polygon"></a>

[Top](#seismic-3d)

### polygon
**GeoJSON Polygon  (Partial Definition)**
*GeoJSON Polygon derived from http://geojson.org/schema/Polygon.json*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
coordinates|array of [array](#array)|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: Polygon|-|-

<a name="relationships"></a>

[Top](#seismic-3d)

### relationships
**Relationships  (Partial Definition)**
*All relationships from this entity.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
binGrid|[toOneRelationship](#toonerelationship)|Reference BinGrid|The related reference lattice if this entity is a part.|No|-|-|-
parentEntity|[toOneRelationship](#toonerelationship)|Parent Entity|The optional relationship to a container, e.g. a collection (folder concept).|No|-|-|-
seismicSurvey|[toOneRelationship](#toonerelationship)|Seismic Survey|The seismic survey to which this seismic3d cube belongs.|No|-|-|-
usesAssociations|boolean|-|Flag indicating that this entity uses associations to define relationships (potentially large cardinality).|No|-|True|-

<a name="seismic3ddata"></a>

[Top](#seismic-3d)

### seismic3dData
**Seismic 3D Data  (Partial Definition)**
*The seismic3d data set container, including references to bulk data and bin-grid definition.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
additionalMetaData|array of [additionalMetaItem](#additionalmetaitem)|Additional Metadata|An array of additional meta data.|No|-|-|core:dl:nested:1.0.0
binGridOperation|[binGridOperation](#bingridoperation)|Bin Grid Operation|The affine bin grid operation transform between annotation (I,J) and projected CRS (X,Y).|No|-|-|-
binNodePositions|array of [anyCrsGeoJsonFeatureCollection](#anycrsgeojsonfeaturecollection)|2D Example Points with CRS context|2D or 3D bin node positions or example points as an array of AnyCrsGeoJsonFeatureCollections (with CRS context). The feature 'properties' contain the expected [I,J] numbers as defined by the binGridOperation. This information could come from IOGP P6/11 data sets, specifically the B6 records with meta information in header H6,1,0,0.|No|-|-|-
classification|string|Seismic 3D Classification|The seismic3d classification.|No|Post-stack, time-migrated; post-stack, depth-migrated|-|-
dateCreated|string|Creation Date and Time|The UTC date time of the seismic3d creation|No|2013-03-22T11:16:03Z|-|date-time
dateModified|string|Last Modification Date and Time|The UTC date time of the last chart modification|No|2013-03-22T11:16:03Z|-|date-time
derivedBulk|array of [bulkReference](#bulkreference)|Derived Bulk References|Derived, optimized bulk data sets, e.g. ZGY.|No|-|-|-
description|string|Seismic 3D Comment|The comments/remarks about the seismic3d data set.|No|A comment or a remark.|-|-
elevationReferenceDepth|[simpleElevationReference](#simpleelevationreference)|Elevation Reference|The vertical (elevation) reference for Z==0.|No|-|-|-
elevationReferenceTime|[timeElevationReference](#timeelevationreference)|Elevation Reference|The vertical (elevation) reference for travel-time (TWT==0).|No|-|-|-
externalIds|array of string|Array of External IDs|An array of identities (e.g. some kind if URL to be resolved in an external data store), which links to external realizations of the same entity.|No|-|-|link
locationAtIndexZero|[anyCrsGeoJsonFeatureCollection](#anycrsgeojsonfeaturecollection)|Cube [0,0,0] Location|The location for the index [0,0,0].|No|-|-|-
locationWGS84|[geoJsonFeatureCollection](#geojsonfeaturecollection)|Cube Outline WGS84|A 2D GeoJSON FeatureCollection defining the outline of the data or bin grid area in WGS 84 CRS.|No|-|-|-
name|string|Seismic 3D Name|The name of the seismic3d data set.|No|Survey 4 INLINE_1_67_Srv3D_1_8_Original|-|-
originalBulk|[bulkReference](#bulkreference)|Original Bulk Reference|The original seismic 3d bulk dataset, e.g. the original SEG-Y data set.|No|-|-|-
perimeters|array of [anyCrsGeoJsonFeatureCollection](#anycrsgeojsonfeaturecollection)|2D Perimeter(s) with CRS context|An array of 2D perimeter definitions with CRS context. This information could come from IOGP P6/11 data sets, specifically the M6 records with meta information in header H6,2,0,0.|No|-|-|-
rangeAmplitudeMax|[valueWithUnit](#valuewithunit)|Actual Amplitude Maximum|The actual maximum amplitude value found in the dataset.|No|232467.8; amplitude|-|-
rangeAmplitudeMin|[valueWithUnit](#valuewithunit)|Actual Amplitude Minimum|The actual minimum amplitude value found in the dataset.|No|-226153.4; amplitude|-|-
rangeCrosslineIncrement|number|Crossline Increment|Crossline increment for this seismic3d instance. This value modifies the binGridOperation.binNodeIncrementJ.|No|1|-|-
rangeCrosslineStart|number|First Crossline Number|First crossline number|No|1|-|-
rangeCrosslineStop|number|Last Crossline Number|Last crossline number|No|34|-|-
rangeInlineIncrement|number|Inline Increment|Inline increment for this seismic3d instance. This value modifies the binGridOperation.binNodeIncrementI.|No|1|-|-
rangeInlineStart|number|First Inline Number|First inline number|No|1|-|-
rangeInlineStop|number|Last Inline Number|Last inline number|No|67|-|-
relationships|[relationships](#relationships)|Relationships|The related entities.|No|-|-|-
seismicProperty|string|Seismic Property|The name of the seismic property, e.g. 'Seismic Amplitude'. The actual reference is given in the meta[] block by a metaItem with kind='Measurement'.|No|Instantaneous Amplitude|-|-
stackAngleRangeMax|[valueWithUnit](#valuewithunit)|Stack Angle Range Maximum|The stacking angle range maximum used during processing of this seismic3d data set.|No|10; deg|-|-
stackAngleRangeMin|[valueWithUnit](#valuewithunit)|Stack Angle Range Minimum|The stacking angle range minimum used during processing of this seismic3d data set.|No|0; deg|-|-
stackAzimuthRangeMax|[valueWithUnit](#valuewithunit)|Stack Azimuth Range Maximum|The stacking azimuth range maximum used during processing of this seismic3d data set.|No|20; deg|-|-
stackAzimuthRangeMin|[valueWithUnit](#valuewithunit)|Stack Azimuth Range Minimum|The stacking azimuth range minimum used during processing of this seismic3d data set.|No|-20; deg|-|-
stackOffsetRangeMax|[valueWithUnit](#valuewithunit)|Stack Offset Range Maximum|The stacking offset range maximum used during processing of this seismic3d data set.|No|3000; ftUS|-|-
stackOffsetRangeMin|[valueWithUnit](#valuewithunit)|Stack Offset Range Minimum|The stacking offset range minimum used during processing of this seismic3d data set.|No|0; ftUS|-|-
stackSubType|string|Stack Sub-Type|The stacking sub-type used during processing of this seismic3d data set.|No|Full; Partial angle; Partial offset|-|-
stackType|string|Stack Type|The stacking type used during processing of this seismic3d data set.|No|Full; Near; Near-mid; Mid; Mid-far; Far|-|-
storageType|string|Storage Type|The numeric representation of the seismic amplitude samples.|No|32-BIT; 16-BIT; 8-BIT; 32-BIT FLOAT IBM; 32-BIT FLOAT IEEE|-|-
textualFileHeader|array of string|Textual File Header|The textual file header(s), originally the single SEG-Y EBCDIC header (rev 0), or the potentially multiple textual file readers of younger SEG-Y revisions of the original seismic3d data set.|No|A long string representing the EDCDIC header.|-|-
verticalDomain|string|Vertical Domain|The vertical domain of this seismic3d data set.|No|Elevation time (two-way travel time)|-|-
verticalIncrement|[valueWithUnit](#valuewithunit)|Vertical Increment|The vertical sampling interval of the seismic3d data set.|No|-4; ms|-|-
verticalSampleCount|integer|Vertical Sample Count|The number of sample in a vertical trace of a seismic3d data set.|No|1000|-|-
verticalStart|[valueWithUnit](#valuewithunit)|Vertical Start|The vertical value of the first sample of the seismic3d data set.|No|0; ms|-|-
verticalStop|[valueWithUnit](#valuewithunit)|Vertical Stop|The vertical value of the last sample of the seismic3d data set.|No|-3996; ms|-|-
vintage|string|Vintage|A reference to the 'vintage' of the seismic dataset. This can be a reference to the acquisition or more specific a vintage and seismicProperty combination.|No|ST2013-InstantaneousAmplitude|-|-
waveType|string|Wave Type|The observed wave type in this seismic3d data set.|No|PP|-|-

<a name="simpleelevationreference"></a>

[Top](#seismic-3d)

### simpleElevationReference
**Simple Elevation Reference  (Partial Definition)**
*The entity's elevation reference, the elevation above MSL where vertical property is 0. Examples: MD==0, Elevation_Depth==0, TVD==0.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
elevationFromMsl|[valueWithUnit](#valuewithunit)|Elevation from MSL|The elevation above mean sea level (MSL), at which the vertical origin is 0.0. The 'unitKey' is further defined in 'frameOfReference.units'.|Yes|123.45|-|-
name|string|Elevation Reference Name|The name of the Elevation Reference.|No|MSL; MD; GL; KB|-|-

<a name="tagdictionary"></a>

[Top](#seismic-3d)

### tagDictionary
**Tag Dictionary  (Partial Definition)**
*A tagged list of string arrays, e.g. access control list tags, legal tags, etc.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
additionalProperties.items|array of string|Tag Dictionary|An array of one or more tag items, e.g. access control list tags, legal tags, etc.|No|-|-|-

<a name="timeelevationreference"></a>

[Top](#seismic-3d)

### timeElevationReference
**Time Elevation Reference  (Partial Definition)**
*The entity's elevation reference, the elevation above MSL where z-property is 0 if the property isGeometry is true.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
elevationFromMsl|[valueWithUnit](#valuewithunit)|Elevation from MSL|The elevation above mean sea level (MSL), at which z=0.0. The 'unitKey' is defined in the sub-structure and found in 'frameOfReference.units'.|Yes|123.45|-|-
name|string|Elevation Reference Name|The name of the Elevation Reference.|No|MSL; SRD|-|-
replacementVelocity|[valueWithUnit](#valuewithunit)|Replacement Velocity|Only used for time reference elevations to set the level for t=0, also known as Seismic Reference Datum (SRD). The replacement velocity can be used to estimate shifts between different SRDs. The 'unitKey' is defined in the sub-structure and found in 'frameOfReference.units'.|No|1480|-|-

<a name="toonerelationship"></a>

[Top](#seismic-3d)

### toOneRelationship
**To One Relationship  (Partial Definition)**
*A relationship from this entity to one other entity either by natural key (name) or id, optionally classified by confidence level*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
confidence|number|Relationship Confidence|The confidence of the relationship. If the property is absent a well-known relation is implied.|No|1|-|-
id|string|Related Object Id|The id of the related object in the Data Ecosystem. If set, the id has priority over the natural key in the name property.|No|data_partition:namespace:entity_845934c 0e8d922bc57b678990d55722|-|link
name|string|Related Object Name|The name or natural key of the related object. This property is required if the target object id could not (yet) be identified.|No|Survey ST2016|-|-
version|number|Entity Version Number|The version number of the related entity. If no version number is specified, the last version is implied.|No|-|-|int64

<a name="valuearraywithunit"></a>

[Top](#seismic-3d)

### valueArrayWithUnit
**Values with unitKey  (Partial Definition)**
*Array of values associated with unit context. The 'unitKey' can be looked up in the 'frameOfReference.units'.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
unitKey|string|Unit Key|Unit for array value of the corresponding attribute for the domain object in question. The key can be looked up in the 'frameOfReference.units' for further details.|Yes|ft|-|-
values|array of number|Value|Value of the corresponding attribute for the domain object in question.|Yes|30.2; 23.8|-|-

<a name="valuewithunit"></a>

[Top](#seismic-3d)

### valueWithUnit
**Value with unitKey  (Partial Definition)**
*Number value associated with unit context. The 'unitKey' can be looked up in the 'frameOfReference.units'.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
unitKey|string|Unit Key|Unit for value of the corresponding attribute for the domain object in question. The key can be looked up in the 'frameOfReference.units' for further details.|Yes|ft|-|-
value|number|Value|Value of the corresponding attribute for the domain object in question.|Yes|30.2|-|-

# Copyright Notice
*Copyright 2017-2020, Schlumberger*

*Licensed under the Apache License, Version 2.0 (the "License");*
*you may not use this file except in compliance with the License.*
*You may obtain a copy of the License at*

*http://www.apache.org/licenses/LICENSE-2.0*

*Unless required by applicable law or agreed to in writing, software*
*distributed under the License is distributed on an "AS IS" BASIS,*
*WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.*
*See the License for the specific language governing permissions and*
*limitations under the License.*

