
<a name="seismic-2d"></a>
# Seismic 2D
**Seismic 2D  (Main Definition)**
*A schema describing a seismic 2d line representing a 2D seismic dataset associated to a line navigation.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
acl|[tagDictionary](#tagdictionary)|Access Control List|The access control tags associated with this entity.|No|-|-|-
ancestry|[linkList](#linklist)|Ancestry|The links to data, which constitute the inputs.|No|-|-|-
data|[seismic2dData](#seismic2ddata)|Seismic 2D Data|Empty entity data container|No|-|-|-
id|string|Entity ID|The unique identifier of the entity|No|slb:wke:seismic2d-263e7851-8577-5ff5-87 1-73f27282e5db|-|-
kind|string|Seismic 2D Kind|Well-known seismic2d kind specification|No|-|slb:wke:seismic2d:1.0.0|-
legal|[legal](#legal)|Legal Tags|The entity's legal tags.|No|-|-|-
meta|array of [metaItem](#metaitem)|Frame of Reference Meta Data|The meta data section linking the 'unitKey', 'crsKey' to self-contained definitions (persistableReference)|No|-|-|-
type|string|Entity Type|The reference entity type as declared in common:metadata:entity:*.|No|-|-|-
version|number|Seismic 2D Version Number|The version number of this seismic2d; set by the framework.|No|1040831213916585|-|int64

<a name="additionalmetaitem"></a>

[Top](#seismic-2d)

### additionalMetaItem
**Additional Metadata  (Partial Definition)**
*A named value providing additional meta data to the data set.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
name|string|Property Name|The name of the property.|No|SOURCE_MEDIA_NUMBER|-|-
value|-|Property Value|The value for the given property name, can be any type or null|No|XX376856277|-|-
valueAsString|string|Property Value as String|The value represented as a string for indexing purposes.|No|XX376856277|-|-

<a name="anycrsgeojsonfeature"></a>

[Top](#seismic-2d)

### anyCrsGeoJsonFeature
**AnyCrsGeoJSON Feature  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
geometry|[anyCrsGeoJsonFeatureGeometry](#anycrsgeojsonfeaturegeometry)|-|-|Yes|-|-|-
properties|[object](#object)|-|-|No|-|-|-
type|string|-|-|Yes|Enumeration: AnyCrsFeature|-|-

<a name="anycrsgeojsonfeaturecollection"></a>

[Top](#seismic-2d)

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

[Top](#seismic-2d)

### anyCrsGeoJsonFeatureGeometry
**  (Partial Definition)**
*AnyCrsGeoJson feature geometry - oneOf workaround in OAS2.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
type|string|-|The geometry type|Yes|Enumeration: AnyCrsPoint; AnyCrsLineString; AnyCrsPolygon; AnyCrsMultiPoint; AnyCrsMultiLineString; AnyCrsMultiPolygon; AnyCrsGeometryCollection|-|-

<a name="anycrsgeojsongeometry"></a>

[Top](#seismic-2d)

### anyCrsGeoJsonGeometry
**AnyCrsGeoJson gemoetry  (Partial Definition)**
*AnyCrsGeoJson geometry*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
type|string|-|the geometry type|Yes|Enumeration: AnyCrsPoint; AnyCrsLineString; AnyCrsPolygon; AnyCrsMultiPoint; AnyCrsMultiLineString; AnyCrsMultiPolygon|-|-

<a name="anycrsgeojsongeometrycollection"></a>

[Top](#seismic-2d)

### anyCrsGeoJsonGeometryCollection
**AnyCrsGeoJSON GeometryCollection  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
geometries|array of [anyCrsGeoJsonGeometry](#anycrsgeojsongeometry)|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: AnyCrsGeometryCollection|-|-

<a name="anycrsgeojsonlinestring"></a>

[Top](#seismic-2d)

### anyCrsGeoJsonLineString
**AnyCrsGeoJSON LineString  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
coordinates|array of [array](#array)|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: AnyCrsLineString|-|-

<a name="anycrsgeojsonmultilinestring"></a>

[Top](#seismic-2d)

### anyCrsGeoJsonMultiLineString
**AnyCrsGeoJSON MultiLineString  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
coordinates|array of [array](#array)|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: AnyCrsMultiLineString|-|-

<a name="anycrsgeojsonmultipoint"></a>

[Top](#seismic-2d)

### anyCrsGeoJsonMultiPoint
**AnyCrsGeoJSON MultiPoint  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
coordinates|array of [array](#array)|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: AnyCrsMultiPoint|-|-

<a name="anycrsgeojsonmultipolygon"></a>

[Top](#seismic-2d)

### anyCrsGeoJsonMultiPolygon
**AnyCrsGeoJSON MultiPolygon  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
coordinates|array of [array](#array)|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: AnyCrsMultiPolygon|-|-

<a name="anycrsgeojsonpoint"></a>

[Top](#seismic-2d)

### anyCrsGeoJsonPoint
**AnyCrsGeoJSON Point  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
coordinates|array of number|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: AnyCrsPoint|-|-

<a name="anycrsgeojsonpolygon"></a>

[Top](#seismic-2d)

### anyCrsGeoJsonPolygon
**AnyCrsGeoJSON Polygon  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
coordinates|array of [array](#array)|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: AnyCrsPolygon|-|-

<a name="bulkreference"></a>

[Top](#seismic-2d)

### bulkReference
**  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
size|number|Dataset Size|The size of the dataset in bytes.|No|1024|-|int64
type|string|Type|The bulk representation type.|No|SEGY|-|-
url|string|Bulk URL|A URL to the bulk data. The protocol part of the URL does not have to be https, it could be gs:// for GCS or sd:// for seismic store. However file:// should not be used as they are not global.|No|sd://SNTC/colors/test.zgy|-|-

<a name="elevationreference"></a>

[Top](#seismic-2d)

### elevationReference
**Elevation Reference  (Partial Definition)**
*The entity's elevation reference, the elevation above MSL where vertical property is 0. Examples: MD==0, Elevation_Depth==0, TVD==0.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
elevationReference|oneOf [simpleElevationReference](#simpleelevationreference) [timeElevationReference](#timeelevationreference)|Elevation Reference|The entity's elevation reference, the elevation above MSL where vertical property is 0. Examples: MD==0, Elevation_Depth==0, TVD==0.|No|-|-|-

<a name="geojsonfeature"></a>

[Top](#seismic-2d)

### geoJsonFeature
**GeoJSON Feature  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
geometry|-|-|-|Yes|-|-|-
properties|-|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: Feature|-|-

<a name="geojsonfeaturecollection"></a>

[Top](#seismic-2d)

### geoJsonFeatureCollection
**GeoJSON FeatureCollection  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
features|array of [geoJsonFeature](#geojsonfeature)|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: FeatureCollection|-|-

<a name="geojsonlinestring"></a>

[Top](#seismic-2d)

### geoJsonLineString
**GeoJSON LineString  (Partial Definition)**
*GeoJSON LineString as defined in http://geojson.org/schema/LineString.json.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
coordinates|array of [array](#array)|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: LineString|-|-

<a name="geojsonmultilinestring"></a>

[Top](#seismic-2d)

### geoJsonMultiLineString
**GeoJSON MultiLineString  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
coordinates|array of [array](#array)|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: MultiLineString|-|-

<a name="geojsonmultipoint"></a>

[Top](#seismic-2d)

### geoJsonMultiPoint
**GeoJSON Point  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
coordinates|array of [array](#array)|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: MultiPoint|-|-

<a name="geojsonmultipolygon"></a>

[Top](#seismic-2d)

### geoJsonMultiPolygon
**MultiPolygon  (Partial Definition)**
*GeoJSON MultiPolygon derived from http://geojson.org/schema/MultiPolygon.json*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|Bounding box in longitude, latitude WGS 84.|No|-|-|-
coordinates|array of [array](#array)|-|Array of polygons (minimum 2D), containing an array of point coordinates (longitude, latitude, (optionally elevation and other properties).|Yes|-|-|-
type|string|-|-|Yes|Enumeration: MultiPolygon|-|-

<a name="geojsonpoint"></a>

[Top](#seismic-2d)

### geoJsonPoint
**GeoJSON Point  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
coordinates|array of number|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: Point|-|-

<a name="legal"></a>

[Top](#seismic-2d)

### legal
**Legal Meta Data  (Partial Definition)**
*Legal meta data like legal tags, relevant other countries, legal status.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
legaltags|array of string|Legal Tags|The list of legal tags, see compliance API.|No|-|-|-
otherRelevantDataCountries|array of string|Other Relevant Data Countries|The list of other relevant data countries using the ISO 2-letter codes, see compliance API.|No|-|-|-
status|string|Legal Status|The legal status.|No|-|-|-

<a name="linklist"></a>

[Top](#seismic-2d)

### linkList
**Link List  (Partial Definition)**
*A named list of entities in the data lake as a dictionary item.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
additionalProperties.items|array of string|Link List|An array of one or more entity references in the data lake.|No|-|-|-

<a name="metaitem"></a>

[Top](#seismic-2d)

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

[Top](#seismic-2d)

### polygon
**GeoJSON Polygon  (Partial Definition)**
*GeoJSON Polygon derived from http://geojson.org/schema/Polygon.json*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
coordinates|array of [array](#array)|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: Polygon|-|-

<a name="relationships"></a>

[Top](#seismic-2d)

### relationships
**Relationships  (Partial Definition)**
*All relationships from this entity.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
lineNavigation|[toOneRelationship](#toonerelationship)|Line Navigation|The complete line navigation (one position for each trace), which can be shared between multiple seismic2d lines.|Yes|-|-|-
parentEntity|[toOneRelationship](#toonerelationship)|Parent Entity|The optional relationship to a container, e.g. a collection (folder concept).|No|-|-|-
seismicSurvey|[toOneRelationship](#toonerelationship)|Seismic Survey|The seismic survey to which this seismic2d line geometry belongs.|No|-|-|-
usesAssociations|boolean|-|Flag indicating that this entity uses associations to define relationships (potentially large cardinality).|No|-|True|-

<a name="seismic2ddata"></a>

[Top](#seismic-2d)

### seismic2dData
**Seismic 2D Data  (Partial Definition)**
*The seismic 2d data container.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
additionalMetaData|array of [additionalMetaItem](#additionalmetaitem)|Additional Metadata|An array of additional meta data.|No|-|-|core:dl:nested:1.0.0
classification|string|Seismic 2D Classification|The seismic2d classification code.|No|Post-stack, time-migrated; post-stack, depth-migrated|-|-
dateCreated|string|Creation Date and Time|The UTC date time of the entity record creation|No|2013-03-22T11:16:03Z|-|date-time
dateModified|string|Last Modification Date and Time|The UTC date time of the last entity record modification|No|2013-03-22T11:16:03Z|-|date-time
derivedBulk|array of [bulkReference](#bulkreference)|Derived Bulk References|Derived, optimized bulk data sets, e.g. ZGY.|No|-|-|-
description|string|Seismic Line Description|A text describing the entity.|No|An example further describing this seismic 2d example.|-|-
elevationReferenceDepth|[simpleElevationReference](#simpleelevationreference)|Elevation Reference|The vertical (elevation) reference for Z==0.|No|-|-|-
elevationReferenceTime|[timeElevationReference](#timeelevationreference)|Elevation Reference|The vertical (elevation) reference for travel-time (TWT==0).|No|-|-|-
externalIds|array of string|Array of External IDs|An array of identities (e.g. some kind if URL to be resolved in an external data store), which links to external realizations of the same entity.|No|-|-|link
locationWGS84|[geoJsonFeatureCollection](#geojsonfeaturecollection)|WGS 84 Line Navigation|The simplified, linearized line navigation in WGS 84 latitude and longitude.|No|-|-|-
name|string|Seismic 2D Name|The name of the seismic 2d.|No|Seismic 2D|-|-
originalBulk|[bulkReference](#bulkreference)|Original Bulk Reference|The original seismic 3d bulk dataset, e.g. the original SEG-Y data set.|No|-|-|-
originalGeometry|[anyCrsGeoJsonFeatureCollection](#anycrsgeojsonfeaturecollection)|Original Line Navigation Geometry|The potentially simplified line navigation as multi-linestring geometry in a AnyCrsGeoJSON FeatureCollection. It is expected to contain one or more AnyCrsGeoJSON AnyCrsLineString/AnyCrsMultiLineString Features with the original spatial context. The 'properties' contain additional information like shot point and cdp numbers.|No|-|-|-
rangeAmplitudeMax|[valueWithUnit](#valuewithunit)|Actual Amplitude Maximum|The actual maximum amplitude value found in the dataset.|No|232467.8; amplitude|-|-
rangeAmplitudeMin|[valueWithUnit](#valuewithunit)|Actual Amplitude Minimum|The actual minimum amplitude value found in the dataset.|No|-226153.4; amplitude|-|-
rangeCdpStart|number|First CDP Number|First CDP number|No|2597|-|-
rangeCdpStop|number|Last CDP Number|Last CDP number|No|2657|-|-
rangeShotPointStart|number|First Shot Point Number|First shot point number|No|635.8|-|-
rangeShotPointStop|number|Last Shot Point Number|Last shot point number|No|650.8|-|-
rangeTraceIndexStart|number|First Trace Index Number|First trace index number|No|0|-|-
rangeTraceIndexStop|number|Last Trace Index Number|Last trace index number|No|47|-|-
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
verticalDomain|string|Vertical Domain|The vertical domain of this seismic2d data set.|No|Elevation time (two-way travel time)|-|-
verticalIncrement|[valueWithUnit](#valuewithunit)|Vertical Increment|The vertical sampling interval of the seismic2d data set.|No|-4; ms|-|-
verticalSampleCount|integer|Vertical Sample Count|The number of sample in a vertical trace of a seismic2d data set.|No|1000|-|-
verticalStart|[valueWithUnit](#valuewithunit)|Vertical Start|The vertical value of the first sample of the seismic2d data set.|No|0; ms|-|-
verticalStop|[valueWithUnit](#valuewithunit)|Vertical Stop|The vertical value of the last sample of the seismic2d data set.|No|-3996; ms|-|-
vintage|string|Vintage|A reference to the 'vintage' of the seismic dataset. This can be a reference to the acquisition or more specific a vintage and seismicProperty combination.|No|ST2009-InstantaneousAmplitude|-|-
waveType|string|Wave Type|The observed wave type in this seismic2d data set.|No|PP|-|-

<a name="simpleelevationreference"></a>

[Top](#seismic-2d)

### simpleElevationReference
**Simple Elevation Reference  (Partial Definition)**
*The entity's elevation reference, the elevation above MSL where vertical property is 0. Examples: MD==0, Elevation_Depth==0, TVD==0.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
elevationFromMsl|[valueWithUnit](#valuewithunit)|Elevation from MSL|The elevation above mean sea level (MSL), at which the vertical origin is 0.0. The 'unitKey' is further defined in 'frameOfReference.units'.|Yes|123.45|-|-
name|string|Elevation Reference Name|The name of the Elevation Reference.|No|MSL; MD; GL; KB|-|-

<a name="tagdictionary"></a>

[Top](#seismic-2d)

### tagDictionary
**Tag Dictionary  (Partial Definition)**
*A tagged list of string arrays, e.g. access control list tags, legal tags, etc.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
additionalProperties.items|array of string|Tag Dictionary|An array of one or more tag items, e.g. access control list tags, legal tags, etc.|No|-|-|-

<a name="timeelevationreference"></a>

[Top](#seismic-2d)

### timeElevationReference
**Time Elevation Reference  (Partial Definition)**
*The entity's elevation reference, the elevation above MSL where z-property is 0 if the property isGeometry is true.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
elevationFromMsl|[valueWithUnit](#valuewithunit)|Elevation from MSL|The elevation above mean sea level (MSL), at which z=0.0. The 'unitKey' is defined in the sub-structure and found in 'frameOfReference.units'.|Yes|123.45|-|-
name|string|Elevation Reference Name|The name of the Elevation Reference.|No|MSL; SRD|-|-
replacementVelocity|[valueWithUnit](#valuewithunit)|Replacement Velocity|Only used for time reference elevations to set the level for t=0, also known as Seismic Reference Datum (SRD). The replacement velocity can be used to estimate shifts between different SRDs. The 'unitKey' is defined in the sub-structure and found in 'frameOfReference.units'.|No|1480|-|-

<a name="toonerelationship"></a>

[Top](#seismic-2d)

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

[Top](#seismic-2d)

### valueArrayWithUnit
**Values with unitKey  (Partial Definition)**
*Array of values associated with unit context. The 'unitKey' can be looked up in the 'frameOfReference.units'.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
unitKey|string|Unit Key|Unit for array value of the corresponding attribute for the domain object in question. The key can be looked up in the 'frameOfReference.units' for further details.|Yes|ft|-|-
values|array of number|Value|Value of the corresponding attribute for the domain object in question.|Yes|30.2; 23.8|-|-

<a name="valuewithunit"></a>

[Top](#seismic-2d)

### valueWithUnit
**Value with unitKey  (Partial Definition)**
*Number value associated with unit context. The 'unitKey' can be looked up in the 'frameOfReference.units'.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
unitKey|string|Unit Key|Unit for value of the corresponding attribute for the domain object in question. The key can be looked up in the 'frameOfReference.units' for further details.|Yes|ft|-|-
value|number|Value|Value of the corresponding attribute for the domain object in question.|Yes|30.2|-|-

# Copyright Notice
*Copyright 2017-2019, Schlumberger*

*Licensed under the Apache License, Version 2.0 (the "License");*
*you may not use this file except in compliance with the License.*
*You may obtain a copy of the License at*

*http://www.apache.org/licenses/LICENSE-2.0*

*Unless required by applicable law or agreed to in writing, software*
*distributed under the License is distributed on an "AS IS" BASIS,*
*WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.*
*See the License for the specific language governing permissions and*
*limitations under the License.*

