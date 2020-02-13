
<a name="bin-grid"></a>
# Bin Grid
**Bin Grid  (Main Definition)**
*A bin grid definition, i.e. a regular lattice defined on a projected coordinate reference system.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
acl|[tagDictionary](#tagdictionary)|Access Control List|The access control tags associated with this entity.|No|-|-|-
ancestry|[linkList](#linklist)|Ancestry|The links to data, which constitute the inputs.|No|-|-|-
data|[binGridData](#bingriddata)|Bin Grid Data|Bin grid data container|No|-|-|-
id|string|Entity ID|The unique identifier of the entity|No|slb:wke:binGrid-5067af51fe6542968ce8868 01af6cb7|-|-
kind|string|Bin Grid Kind|Well-known bin grid kind specification|No|-|slb:wks:binGrid:1.0.1|-
legal|[legal](#legal)|Legal Tags|The entity's legal tags.|No|-|-|-
meta|array of [metaItem](#metaitem)|Frame of Reference Meta Data|The meta data section linking the 'unitKey', 'crsKey' to self-contained definitions (persistableReference)|No|-|-|-
type|string|Entity Type|The reference entity type as declared in common:metadata:entity:*.|No|-|-|-
version|number|Bin Grid Version Number|The version number of this bin grid; set by the framework.|No|1610408315391285|-|int64

<a name="additionalmetaitem"></a>

[Top](#bin-grid)

### additionalMetaItem
**Additional Metadata  (Partial Definition)**
*A named value providing additional meta data to the data set.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
name|string|Property Name|The name of the property.|No|SOURCE_MEDIA_NUMBER|-|-
value|-|Property Value|The value for the given property name, can be any type or null|No|marker.md.value|-|-
valueAsString|string|Property Value as String|The value represented as a string for indexing purposes.|No|XX376856277|-|-

<a name="anycrsgeojsonfeature"></a>

[Top](#bin-grid)

### anyCrsGeoJsonFeature
**AnyCrsGeoJSON Feature  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
geometry|[anyCrsGeoJsonFeatureGeometry](#anycrsgeojsonfeaturegeometry)|-|-|Yes|-|-|-
properties|[object](#object)|-|-|No|-|-|-
type|string|-|-|Yes|Enumeration: AnyCrsFeature|-|-

<a name="anycrsgeojsonfeaturecollection"></a>

[Top](#bin-grid)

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

[Top](#bin-grid)

### anyCrsGeoJsonFeatureGeometry
**  (Partial Definition)**
*AnyCrsGeoJson feature geometry - oneOf workaround in OAS2.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
type|string|-|The geometry type|Yes|Enumeration: AnyCrsPoint; AnyCrsLineString; AnyCrsPolygon; AnyCrsMultiPoint; AnyCrsMultiLineString; AnyCrsMultiPolygon; AnyCrsGeometryCollection|-|-

<a name="anycrsgeojsongeometry"></a>

[Top](#bin-grid)

### anyCrsGeoJsonGeometry
**AnyCrsGeoJson gemoetry  (Partial Definition)**
*AnyCrsGeoJson geometry*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
type|string|-|the geometry type|Yes|Enumeration: AnyCrsPoint; AnyCrsLineString; AnyCrsPolygon; AnyCrsMultiPoint; AnyCrsMultiLineString; AnyCrsMultiPolygon|-|-

<a name="anycrsgeojsongeometrycollection"></a>

[Top](#bin-grid)

### anyCrsGeoJsonGeometryCollection
**AnyCrsGeoJSON GeometryCollection  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
geometries|array of [anyCrsGeoJsonGeometry](#anycrsgeojsongeometry)|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: AnyCrsGeometryCollection|-|-

<a name="anycrsgeojsonlinestring"></a>

[Top](#bin-grid)

### anyCrsGeoJsonLineString
**AnyCrsGeoJSON LineString  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
coordinates|array of [array](#array)|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: AnyCrsLineString|-|-

<a name="anycrsgeojsonmultilinestring"></a>

[Top](#bin-grid)

### anyCrsGeoJsonMultiLineString
**AnyCrsGeoJSON MultiLineString  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
coordinates|array of [array](#array)|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: AnyCrsMultiLineString|-|-

<a name="anycrsgeojsonmultipoint"></a>

[Top](#bin-grid)

### anyCrsGeoJsonMultiPoint
**AnyCrsGeoJSON MultiPoint  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
coordinates|array of [array](#array)|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: AnyCrsMultiPoint|-|-

<a name="anycrsgeojsonmultipolygon"></a>

[Top](#bin-grid)

### anyCrsGeoJsonMultiPolygon
**AnyCrsGeoJSON MultiPolygon  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
coordinates|array of [array](#array)|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: AnyCrsMultiPolygon|-|-

<a name="anycrsgeojsonpoint"></a>

[Top](#bin-grid)

### anyCrsGeoJsonPoint
**AnyCrsGeoJSON Point  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
coordinates|array of number|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: AnyCrsPoint|-|-

<a name="anycrsgeojsonpolygon"></a>

[Top](#bin-grid)

### anyCrsGeoJsonPolygon
**AnyCrsGeoJSON Polygon  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
coordinates|array of [array](#array)|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: AnyCrsPolygon|-|-

<a name="bingriddata"></a>

[Top](#bin-grid)

### binGridData
**Bin Grid Data  (Partial Definition)**
*The bin grid (regular lattice) data container.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
additionalMetaData|array of [additionalMetaItem](#additionalmetaitem)|Additional Metadata|An array of additional meta data.|No|-|-|core:dl:nested:1.0.0
binGridOperation|[binGridOperation](#bingridoperation)|Bin Grid Operation|The affine bin grid operation transform between annotation (I,J) and projected CRS (X,Y).|No|-|-|-
binNodePositions|array of [anyCrsGeoJsonFeatureCollection](#anycrsgeojsonfeaturecollection)|2D Example Points with CRS context|2D or 3D bin node positions or example points as an array of AnyCrsGeoJsonFeatureCollections (with CRS context). The feature 'properties' contain the expected [I,J] numbers as defined by the binGridOperation. This information could come from IOGP P6/11 data sets, specifically the B6 records with meta information in header H6,1,0,0.|No|-|-|-
dateCreated|string|Creation Date and Time|The UTC date time of the chart creation|No|2013-03-22T11:16:03Z|-|date-time
dateModified|string|Last Modification Date and Time|The UTC date time of the last chart modification|No|2013-03-22T11:16:03Z|-|date-time
locationWGS84|[geoJsonFeatureCollection](#geojsonfeaturecollection)|Bin Grid Perimeter WGS84|A 2D GeoJSON FeatureCollection defining the outline of the data or bin grid area in WGS 84 CRS.|No|-|-|-
name|string|Bin Grid Name|The name of the bin grid.|No|Survey 4 INLINE_1_67_Srv3D_1_8_Original|-|-
perimeters|array of [anyCrsGeoJsonFeatureCollection](#anycrsgeojsonfeaturecollection)|2D Perimeter(s) with CRS context|An array of 2D perimeter definitions with CRS context. This information could come from IOGP P6/11 data sets, specifically the M6 records with meta information in header H6,2,0,0.|No|-|-|-
relationships|[relationships](#relationships)|Relationships|The related entities.|No|-|-|-

<a name="bingridoperation"></a>

[Top](#bin-grid)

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

<a name="elevationreference"></a>

[Top](#bin-grid)

### elevationReference
**Elevation Reference  (Partial Definition)**
*The entity's elevation reference, the elevation above MSL where vertical property is 0. Examples: MD==0, Elevation_Depth==0, TVD==0.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
elevationReference|oneOf [simpleElevationReference](#simpleelevationreference) [timeElevationReference](#timeelevationreference)|Elevation Reference|The entity's elevation reference, the elevation above MSL where vertical property is 0. Examples: MD==0, Elevation_Depth==0, TVD==0.|No|-|-|-

<a name="geojsonfeature"></a>

[Top](#bin-grid)

### geoJsonFeature
**GeoJSON Feature  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
geometry|-|-|-|Yes|-|-|-
properties|-|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: Feature|-|-

<a name="geojsonfeaturecollection"></a>

[Top](#bin-grid)

### geoJsonFeatureCollection
**GeoJSON FeatureCollection  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
features|array of [geoJsonFeature](#geojsonfeature)|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: FeatureCollection|-|-

<a name="geojsonlinestring"></a>

[Top](#bin-grid)

### geoJsonLineString
**GeoJSON LineString  (Partial Definition)**
*GeoJSON LineString as defined in http://geojson.org/schema/LineString.json.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
coordinates|array of [array](#array)|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: LineString|-|-

<a name="geojsonmultilinestring"></a>

[Top](#bin-grid)

### geoJsonMultiLineString
**GeoJSON MultiLineString  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
coordinates|array of [array](#array)|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: MultiLineString|-|-

<a name="geojsonmultipoint"></a>

[Top](#bin-grid)

### geoJsonMultiPoint
**GeoJSON Point  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
coordinates|array of [array](#array)|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: MultiPoint|-|-

<a name="geojsonmultipolygon"></a>

[Top](#bin-grid)

### geoJsonMultiPolygon
**MultiPolygon  (Partial Definition)**
*GeoJSON MultiPolygon derived from http://geojson.org/schema/MultiPolygon.json*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|Bounding box in longitude, latitude WGS 84.|No|-|-|-
coordinates|array of [array](#array)|-|Array of polygons (minimum 2D), containing an array of point coordinates (longitude, latitude, (optionally elevation and other properties).|Yes|-|-|-
type|string|-|-|Yes|Enumeration: MultiPolygon|-|-

<a name="geojsonpoint"></a>

[Top](#bin-grid)

### geoJsonPoint
**GeoJSON Point  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
coordinates|array of number|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: Point|-|-

<a name="legal"></a>

[Top](#bin-grid)

### legal
**Legal Meta Data  (Partial Definition)**
*Legal meta data like legal tags, relevant other countries, legal status.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
legaltags|array of string|Legal Tags|The list of legal tags, see compliance API.|No|-|-|-
otherRelevantDataCountries|array of string|Other Relevant Data Countries|The list of other relevant data countries using the ISO 2-letter codes, see compliance API.|No|-|-|-
status|string|Legal Status|The legal status.|No|-|-|-

<a name="linklist"></a>

[Top](#bin-grid)

### linkList
**Link List  (Partial Definition)**
*A named list of entities in the data lake as a dictionary item.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
additionalProperties.items|array of string|Link List|An array of one or more entity references in the data lake.|No|-|-|-

<a name="metaitem"></a>

[Top](#bin-grid)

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

[Top](#bin-grid)

### polygon
**GeoJSON Polygon  (Partial Definition)**
*GeoJSON Polygon derived from http://geojson.org/schema/Polygon.json*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
coordinates|array of [array](#array)|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: Polygon|-|-

<a name="relationships"></a>

[Top](#bin-grid)

### relationships
**Relationships  (Partial Definition)**
*All relationships from this entity.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
parentEntity|[toOneRelationship](#toonerelationship)|Parent Entity|The optional relationship to a container, e.g. a collection (folder concept).|No|-|-|-
seismicSurvey|[toOneRelationship](#toonerelationship)|Seismic Survey|The seismic survey to which this bin grid geometry belongs.|No|-|-|-

<a name="simpleelevationreference"></a>

[Top](#bin-grid)

### simpleElevationReference
**Simple Elevation Reference  (Partial Definition)**
*The entity's elevation reference, the elevation above MSL where vertical property is 0. Examples: MD==0, Elevation_Depth==0, TVD==0.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
elevationFromMsl|[valueWithUnit](#valuewithunit)|Elevation from MSL|The elevation above mean sea level (MSL), at which the vertical origin is 0.0. The 'unitKey' is further defined in 'frameOfReference.units'.|Yes|123.45|-|-
name|string|Elevation Reference Name|The name of the Elevation Reference.|No|MSL; MD; GL; KB|-|-

<a name="tagdictionary"></a>

[Top](#bin-grid)

### tagDictionary
**Tag Dictionary  (Partial Definition)**
*A tagged list of string arrays, e.g. access control list tags, legal tags, etc.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
additionalProperties.items|array of string|Tag Dictionary|An array of one or more tag items, e.g. access control list tags, legal tags, etc.|No|-|-|-

<a name="timeelevationreference"></a>

[Top](#bin-grid)

### timeElevationReference
**Time Elevation Reference  (Partial Definition)**
*The entity's elevation reference, the elevation above MSL where z-property is 0 if the property isGeometry is true.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
elevationFromMsl|[valueWithUnit](#valuewithunit)|Elevation from MSL|The elevation above mean sea level (MSL), at which z=0.0. The 'unitKey' is defined in the sub-structure and found in 'frameOfReference.units'.|Yes|123.45|-|-
name|string|Elevation Reference Name|The name of the Elevation Reference.|No|MSL; SRD|-|-
replacementVelocity|[valueWithUnit](#valuewithunit)|Replacement Velocity|Only used for time reference elevations to set the level for t=0, also known as Seismic Reference Datum (SRD). The replacement velocity can be used to estimate shifts between different SRDs. The 'unitKey' is defined in the sub-structure and found in 'frameOfReference.units'.|No|1480|-|-

<a name="toonerelationship"></a>

[Top](#bin-grid)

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

[Top](#bin-grid)

### valueArrayWithUnit
**Values with unitKey  (Partial Definition)**
*Array of values associated with unit context. The 'unitKey' can be looked up in the 'frameOfReference.units'.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
unitKey|string|Unit Key|Unit for array value of the corresponding attribute for the domain object in question. The key can be looked up in the 'frameOfReference.units' for further details.|Yes|ft|-|-
values|array of number|Value|Value of the corresponding attribute for the domain object in question.|Yes|30.2; 23.8|-|-

<a name="valuewithunit"></a>

[Top](#bin-grid)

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

