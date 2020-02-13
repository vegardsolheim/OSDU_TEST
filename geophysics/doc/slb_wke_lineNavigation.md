
<a name="line-navigation"></a>
# Line Navigation
**Line Navigation  (Main Definition)**
*The line navigation schema; it contains bulk data as AnCrsFeatureCollection, which needs to be handled in a separate bulk store.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
acl|[tagDictionary](#tagdictionary)|Access Control List|The access control tags associated with this entity.|No|-|-|-
ancestry|[linkList](#linklist)|Ancestry|The links to data, which constitute the inputs.|No|-|-|-
data|[lineNavigationData](#linenavigationdata)|Line Navigation Data|Empty entity data container|No|-|-|-
id|string|Entity ID|The unique identifier of the entity|No|slb:wke:lineNavigation-8a31a74a-b27e-53 0-9da2-e65c07344636|-|-
kind|string|Line Navigation Kind|Well-known lineNavigation kind specification|No|-|slb:wks:lineNavigation:1.0.0|-
legal|[legal](#legal)|Legal Tags|The entity's legal tags.|No|-|-|-
meta|array of [metaItem](#metaitem)|Frame of Reference Meta Data|The meta data section linking the 'unitKey', 'crsKey' to self-contained definitions (persistableReference)|No|-|-|-
type|string|Entity Type|The reference entity type as declared in common:metadata:entity:*.|No|-|-|-
version|number|Version Number|The version number of this lineNavigation; set by the framework.|No|1040831213916585|-|int64

<a name="additionalmetaitem"></a>

[Top](#line-navigation)

### additionalMetaItem
**Additional Metadata  (Partial Definition)**
*A named value providing additional meta data to the data set.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
name|string|Property Name|The name of the property.|No|SOURCE_MEDIA_NUMBER|-|-
value|-|Property Value|The value for the given property name, can be any type or null|No|XX376856277|-|-
valueAsString|string|Property Value as String|The value represented as a string for indexing purposes.|No|XX376856277|-|-

<a name="anycrsgeojsonfeature"></a>

[Top](#line-navigation)

### anyCrsGeoJsonFeature
**AnyCrsGeoJSON Feature  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
geometry|[anyCrsGeoJsonFeatureGeometry](#anycrsgeojsonfeaturegeometry)|-|-|Yes|-|-|-
properties|[object](#object)|-|-|No|-|-|-
type|string|-|-|Yes|Enumeration: AnyCrsFeature|-|-

<a name="anycrsgeojsonfeaturecollection"></a>

[Top](#line-navigation)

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

[Top](#line-navigation)

### anyCrsGeoJsonFeatureGeometry
**  (Partial Definition)**
*AnyCrsGeoJson feature geometry - oneOf workaround in OAS2.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
type|string|-|The geometry type|Yes|Enumeration: AnyCrsPoint; AnyCrsLineString; AnyCrsPolygon; AnyCrsMultiPoint; AnyCrsMultiLineString; AnyCrsMultiPolygon; AnyCrsGeometryCollection|-|-

<a name="anycrsgeojsongeometry"></a>

[Top](#line-navigation)

### anyCrsGeoJsonGeometry
**AnyCrsGeoJson gemoetry  (Partial Definition)**
*AnyCrsGeoJson geometry*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
type|string|-|the geometry type|Yes|Enumeration: AnyCrsPoint; AnyCrsLineString; AnyCrsPolygon; AnyCrsMultiPoint; AnyCrsMultiLineString; AnyCrsMultiPolygon|-|-

<a name="anycrsgeojsongeometrycollection"></a>

[Top](#line-navigation)

### anyCrsGeoJsonGeometryCollection
**AnyCrsGeoJSON GeometryCollection  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
geometries|array of [anyCrsGeoJsonGeometry](#anycrsgeojsongeometry)|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: AnyCrsGeometryCollection|-|-

<a name="anycrsgeojsonlinestring"></a>

[Top](#line-navigation)

### anyCrsGeoJsonLineString
**AnyCrsGeoJSON LineString  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
coordinates|array of [array](#array)|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: AnyCrsLineString|-|-

<a name="anycrsgeojsonmultilinestring"></a>

[Top](#line-navigation)

### anyCrsGeoJsonMultiLineString
**AnyCrsGeoJSON MultiLineString  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
coordinates|array of [array](#array)|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: AnyCrsMultiLineString|-|-

<a name="anycrsgeojsonmultipoint"></a>

[Top](#line-navigation)

### anyCrsGeoJsonMultiPoint
**AnyCrsGeoJSON MultiPoint  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
coordinates|array of [array](#array)|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: AnyCrsMultiPoint|-|-

<a name="anycrsgeojsonmultipolygon"></a>

[Top](#line-navigation)

### anyCrsGeoJsonMultiPolygon
**AnyCrsGeoJSON MultiPolygon  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
coordinates|array of [array](#array)|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: AnyCrsMultiPolygon|-|-

<a name="anycrsgeojsonpoint"></a>

[Top](#line-navigation)

### anyCrsGeoJsonPoint
**AnyCrsGeoJSON Point  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
coordinates|array of number|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: AnyCrsPoint|-|-

<a name="anycrsgeojsonpolygon"></a>

[Top](#line-navigation)

### anyCrsGeoJsonPolygon
**AnyCrsGeoJSON Polygon  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
coordinates|array of [array](#array)|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: AnyCrsPolygon|-|-

<a name="elevationreference"></a>

[Top](#line-navigation)

### elevationReference
**Elevation Reference  (Partial Definition)**
*The entity's elevation reference, the elevation above MSL where vertical property is 0. Examples: MD==0, Elevation_Depth==0, TVD==0.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
elevationReference|oneOf [simpleElevationReference](#simpleelevationreference) [timeElevationReference](#timeelevationreference)|Elevation Reference|The entity's elevation reference, the elevation above MSL where vertical property is 0. Examples: MD==0, Elevation_Depth==0, TVD==0.|No|-|-|-

<a name="geojsonfeature"></a>

[Top](#line-navigation)

### geoJsonFeature
**GeoJSON Feature  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
geometry|-|-|-|Yes|-|-|-
properties|-|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: Feature|-|-

<a name="geojsonfeaturecollection"></a>

[Top](#line-navigation)

### geoJsonFeatureCollection
**GeoJSON FeatureCollection  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
features|array of [geoJsonFeature](#geojsonfeature)|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: FeatureCollection|-|-

<a name="geojsonlinestring"></a>

[Top](#line-navigation)

### geoJsonLineString
**GeoJSON LineString  (Partial Definition)**
*GeoJSON LineString as defined in http://geojson.org/schema/LineString.json.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
coordinates|array of [array](#array)|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: LineString|-|-

<a name="geojsonmultilinestring"></a>

[Top](#line-navigation)

### geoJsonMultiLineString
**GeoJSON MultiLineString  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
coordinates|array of [array](#array)|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: MultiLineString|-|-

<a name="geojsonmultipoint"></a>

[Top](#line-navigation)

### geoJsonMultiPoint
**GeoJSON Point  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
coordinates|array of [array](#array)|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: MultiPoint|-|-

<a name="geojsonmultipolygon"></a>

[Top](#line-navigation)

### geoJsonMultiPolygon
**MultiPolygon  (Partial Definition)**
*GeoJSON MultiPolygon derived from http://geojson.org/schema/MultiPolygon.json*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|Bounding box in longitude, latitude WGS 84.|No|-|-|-
coordinates|array of [array](#array)|-|Array of polygons (minimum 2D), containing an array of point coordinates (longitude, latitude, (optionally elevation and other properties).|Yes|-|-|-
type|string|-|-|Yes|Enumeration: MultiPolygon|-|-

<a name="geojsonpoint"></a>

[Top](#line-navigation)

### geoJsonPoint
**GeoJSON Point  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
coordinates|array of number|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: Point|-|-

<a name="legal"></a>

[Top](#line-navigation)

### legal
**Legal Meta Data  (Partial Definition)**
*Legal meta data like legal tags, relevant other countries, legal status.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
legaltags|array of string|Legal Tags|The list of legal tags, see compliance API.|No|-|-|-
otherRelevantDataCountries|array of string|Other Relevant Data Countries|The list of other relevant data countries using the ISO 2-letter codes, see compliance API.|No|-|-|-
status|string|Legal Status|The legal status.|No|-|-|-

<a name="linenavigationdata"></a>

[Top](#line-navigation)

### lineNavigationData
**Line Navigation Data  (Partial Definition)**
*The line navigation data container.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
additionalMetaData|array of [additionalMetaItem](#additionalmetaitem)|Additional Metadata|An array of additional meta data.|No|-|-|core:dl:nested:1.0.0
classification|string|Line Navigation Classification|The well-known entity classification code.|No|Curated Line Navigation; Raw Line Navigation|-|-
dateCreated|string|Creation Date and Time|The UTC date time of the entity record creation|No|2013-03-22T11:16:03Z|-|date-time
dateModified|string|Last Modification Date and Time|The UTC date time of the last entity record modification|No|2013-03-22T11:16:03Z|-|date-time
description|string|Entity Description|A text describing the entity.|No|An example further describing this line navigation example.|-|-
elevationReferenceDepth|[simpleElevationReference](#simpleelevationreference)|Elevation Reference|The vertical (elevation) reference for Z==0.|No|-|-|-
elevationReferenceTime|[timeElevationReference](#timeelevationreference)|Elevation Reference|The vertical (elevation) reference for travel-time (TWT==0).|No|-|-|-
externalIds|array of string|Array of External IDs|An array of identities (e.g. some kind if URL to be resolved in an external data store), which links to external realizations of the same entity.|No|-|-|link
locationWGS84|[geoJsonFeatureCollection](#geojsonfeaturecollection)|WGS 84 Line Navigation|The simplified, linearized line navigation in WGS 84 latitude and longitude.|No|-|-|-
name|string|Line Navigation Name|The name of the line navigation.|No|Line Navigation|-|-
originalGeometry|[anyCrsGeoJsonFeatureCollection](#anycrsgeojsonfeaturecollection)|Original Line Navigation Geometry|The full line navigation as multi-linestring geometry as a AnyCrsGeoJSON FeatureCollection. It is expected to contain one or more AnyCrsGeoJSON AnyCrsLineString/AnyCrsMultiLineString Features with the original spatial context. The 'properties' contain additional information like shot point and cdp numbers.|No|-|-|-
relationships|[relationships](#relationships)|Relationships|The related entities.|No|-|-|-

<a name="linklist"></a>

[Top](#line-navigation)

### linkList
**Link List  (Partial Definition)**
*A named list of entities in the data lake as a dictionary item.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
additionalProperties.items|array of string|Link List|An array of one or more entity references in the data lake.|No|-|-|-

<a name="metaitem"></a>

[Top](#line-navigation)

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

[Top](#line-navigation)

### polygon
**GeoJSON Polygon  (Partial Definition)**
*GeoJSON Polygon derived from http://geojson.org/schema/Polygon.json*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
coordinates|array of [array](#array)|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: Polygon|-|-

<a name="relationships"></a>

[Top](#line-navigation)

### relationships
**Relationships  (Partial Definition)**
*All relationships from this entity.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
parentEntity|[toOneRelationship](#toonerelationship)|Parent Entity|The optional relationship to a container, e.g. a collection (folder concept).|No|-|-|-
seismicSurvey|[toOneRelationship](#toonerelationship)|Seismic Survey|The seismic survey to which this seismic2d line geometry belongs.|No|-|-|-

<a name="simpleelevationreference"></a>

[Top](#line-navigation)

### simpleElevationReference
**Simple Elevation Reference  (Partial Definition)**
*The entity's elevation reference, the elevation above MSL where vertical property is 0. Examples: MD==0, Elevation_Depth==0, TVD==0.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
elevationFromMsl|[valueWithUnit](#valuewithunit)|Elevation from MSL|The elevation above mean sea level (MSL), at which the vertical origin is 0.0. The 'unitKey' is further defined in 'frameOfReference.units'.|Yes|123.45|-|-
name|string|Elevation Reference Name|The name of the Elevation Reference.|No|MSL; MD; GL; KB|-|-

<a name="tagdictionary"></a>

[Top](#line-navigation)

### tagDictionary
**Tag Dictionary  (Partial Definition)**
*A tagged list of string arrays, e.g. access control list tags, legal tags, etc.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
additionalProperties.items|array of string|Tag Dictionary|An array of one or more tag items, e.g. access control list tags, legal tags, etc.|No|-|-|-

<a name="timeelevationreference"></a>

[Top](#line-navigation)

### timeElevationReference
**Time Elevation Reference  (Partial Definition)**
*The entity's elevation reference, the elevation above MSL where z-property is 0 if the property isGeometry is true.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
elevationFromMsl|[valueWithUnit](#valuewithunit)|Elevation from MSL|The elevation above mean sea level (MSL), at which z=0.0. The 'unitKey' is defined in the sub-structure and found in 'frameOfReference.units'.|Yes|123.45|-|-
name|string|Elevation Reference Name|The name of the Elevation Reference.|No|MSL; SRD|-|-
replacementVelocity|[valueWithUnit](#valuewithunit)|Replacement Velocity|Only used for time reference elevations to set the level for t=0, also known as Seismic Reference Datum (SRD). The replacement velocity can be used to estimate shifts between different SRDs. The 'unitKey' is defined in the sub-structure and found in 'frameOfReference.units'.|No|1480|-|-

<a name="toonerelationship"></a>

[Top](#line-navigation)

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

[Top](#line-navigation)

### valueArrayWithUnit
**Values with unitKey  (Partial Definition)**
*Array of values associated with unit context. The 'unitKey' can be looked up in the 'frameOfReference.units'.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
unitKey|string|Unit Key|Unit for array value of the corresponding attribute for the domain object in question. The key can be looked up in the 'frameOfReference.units' for further details.|Yes|ft|-|-
values|array of number|Value|Value of the corresponding attribute for the domain object in question.|Yes|30.2; 23.8|-|-

<a name="valuewithunit"></a>

[Top](#line-navigation)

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

