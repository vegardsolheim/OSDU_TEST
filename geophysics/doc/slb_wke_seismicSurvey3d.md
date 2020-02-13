
<a name="seismic-survey-3d"></a>
# Seismic Survey 3D
**Seismic Survey 3D  (Main Definition)**
*A seismic 3D survey is a way of collecting data at regularly spaced intervals. It defines the geometry of the locations representing equally spaced intervals of an area.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
acl|[tagDictionary](#tagdictionary)|Access Control List|The access control tags associated with this entity.|No|-|-|-
ancestry|[linkList](#linklist)|Ancestry|The links to data, which constitute the inputs.|No|-|-|-
data|[seismicSurvey3dData](#seismicsurvey3ddata)|Seismic Survey 3D Data|Empty entity data container|No|-|-|-
id|string|Entity ID|The unique identifier of the entity|No|slb:wke:seismicSurvey3d-62d8fe58-c044-5 7a-b354-7f3f8e860421|-|-
kind|string|Seismic Survey 3D Kind|Well-known seismicSurvey3d kind specification|No|-|slb:wks:seismicSurvey3d:1.0.0|-
legal|[legal](#legal)|Legal Tags|The entity's legal tags.|No|-|-|-
meta|array of [metaItem](#metaitem)|Frame of Reference Meta Data|The meta data section linking the 'unitKey', 'crsKey' to self-contained definitions (persistableReference)|No|-|-|-
type|string|Entity Type|The reference entity type as declared in common:metadata:entity:*.|No|-|-|-
version|number|Version Number|The version number of this seismicSurvey3d; set by the framework.|No|1040831213916585|-|int64

<a name="anycrsgeojsonfeature"></a>

[Top](#seismic-survey-3d)

### anyCrsGeoJsonFeature
**AnyCrsGeoJSON Feature  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
geometry|[anyCrsGeoJsonFeatureGeometry](#anycrsgeojsonfeaturegeometry)|-|-|Yes|-|-|-
properties|[object](#object)|-|-|No|-|-|-
type|string|-|-|Yes|Enumeration: AnyCrsFeature|-|-

<a name="anycrsgeojsonfeaturecollection"></a>

[Top](#seismic-survey-3d)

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

[Top](#seismic-survey-3d)

### anyCrsGeoJsonFeatureGeometry
**  (Partial Definition)**
*AnyCrsGeoJson feature geometry - oneOf workaround in OAS2.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
type|string|-|The geometry type|Yes|Enumeration: AnyCrsPoint; AnyCrsLineString; AnyCrsPolygon; AnyCrsMultiPoint; AnyCrsMultiLineString; AnyCrsMultiPolygon; AnyCrsGeometryCollection|-|-

<a name="anycrsgeojsongeometry"></a>

[Top](#seismic-survey-3d)

### anyCrsGeoJsonGeometry
**AnyCrsGeoJson gemoetry  (Partial Definition)**
*AnyCrsGeoJson geometry*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
type|string|-|the geometry type|Yes|Enumeration: AnyCrsPoint; AnyCrsLineString; AnyCrsPolygon; AnyCrsMultiPoint; AnyCrsMultiLineString; AnyCrsMultiPolygon|-|-

<a name="anycrsgeojsongeometrycollection"></a>

[Top](#seismic-survey-3d)

### anyCrsGeoJsonGeometryCollection
**AnyCrsGeoJSON GeometryCollection  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
geometries|array of [anyCrsGeoJsonGeometry](#anycrsgeojsongeometry)|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: AnyCrsGeometryCollection|-|-

<a name="anycrsgeojsonlinestring"></a>

[Top](#seismic-survey-3d)

### anyCrsGeoJsonLineString
**AnyCrsGeoJSON LineString  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
coordinates|array of [array](#array)|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: AnyCrsLineString|-|-

<a name="anycrsgeojsonmultilinestring"></a>

[Top](#seismic-survey-3d)

### anyCrsGeoJsonMultiLineString
**AnyCrsGeoJSON MultiLineString  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
coordinates|array of [array](#array)|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: AnyCrsMultiLineString|-|-

<a name="anycrsgeojsonmultipoint"></a>

[Top](#seismic-survey-3d)

### anyCrsGeoJsonMultiPoint
**AnyCrsGeoJSON MultiPoint  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
coordinates|array of [array](#array)|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: AnyCrsMultiPoint|-|-

<a name="anycrsgeojsonmultipolygon"></a>

[Top](#seismic-survey-3d)

### anyCrsGeoJsonMultiPolygon
**AnyCrsGeoJSON MultiPolygon  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
coordinates|array of [array](#array)|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: AnyCrsMultiPolygon|-|-

<a name="anycrsgeojsonpoint"></a>

[Top](#seismic-survey-3d)

### anyCrsGeoJsonPoint
**AnyCrsGeoJSON Point  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
coordinates|array of number|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: AnyCrsPoint|-|-

<a name="anycrsgeojsonpolygon"></a>

[Top](#seismic-survey-3d)

### anyCrsGeoJsonPolygon
**AnyCrsGeoJSON Polygon  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
coordinates|array of [array](#array)|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: AnyCrsPolygon|-|-

<a name="geojsonfeature"></a>

[Top](#seismic-survey-3d)

### geoJsonFeature
**GeoJSON Feature  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
geometry|-|-|-|Yes|-|-|-
properties|-|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: Feature|-|-

<a name="geojsonfeaturecollection"></a>

[Top](#seismic-survey-3d)

### geoJsonFeatureCollection
**GeoJSON FeatureCollection  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
features|array of [geoJsonFeature](#geojsonfeature)|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: FeatureCollection|-|-

<a name="geojsonlinestring"></a>

[Top](#seismic-survey-3d)

### geoJsonLineString
**GeoJSON LineString  (Partial Definition)**
*GeoJSON LineString as defined in http://geojson.org/schema/LineString.json.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
coordinates|array of [array](#array)|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: LineString|-|-

<a name="geojsonmultilinestring"></a>

[Top](#seismic-survey-3d)

### geoJsonMultiLineString
**GeoJSON MultiLineString  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
coordinates|array of [array](#array)|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: MultiLineString|-|-

<a name="geojsonmultipoint"></a>

[Top](#seismic-survey-3d)

### geoJsonMultiPoint
**GeoJSON Point  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
coordinates|array of [array](#array)|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: MultiPoint|-|-

<a name="geojsonmultipolygon"></a>

[Top](#seismic-survey-3d)

### geoJsonMultiPolygon
**MultiPolygon  (Partial Definition)**
*GeoJSON MultiPolygon derived from http://geojson.org/schema/MultiPolygon.json*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|Bounding box in longitude, latitude WGS 84.|No|-|-|-
coordinates|array of [array](#array)|-|Array of polygons (minimum 2D), containing an array of point coordinates (longitude, latitude, (optionally elevation and other properties).|Yes|-|-|-
type|string|-|-|Yes|Enumeration: MultiPolygon|-|-

<a name="geojsonpoint"></a>

[Top](#seismic-survey-3d)

### geoJsonPoint
**GeoJSON Point  (Partial Definition)**

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
coordinates|array of number|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: Point|-|-

<a name="legal"></a>

[Top](#seismic-survey-3d)

### legal
**Legal Meta Data  (Partial Definition)**
*Legal meta data like legal tags, relevant other countries, legal status.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
legaltags|array of string|Legal Tags|The list of legal tags, see compliance API.|No|-|-|-
otherRelevantDataCountries|array of string|Other Relevant Data Countries|The list of other relevant data countries using the ISO 2-letter codes, see compliance API.|No|-|-|-
status|string|Legal Status|The legal status.|No|-|-|-

<a name="linklist"></a>

[Top](#seismic-survey-3d)

### linkList
**Link List  (Partial Definition)**
*A named list of entities in the data lake as a dictionary item.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
additionalProperties.items|array of string|Link List|An array of one or more entity references in the data lake.|No|-|-|-

<a name="metaitem"></a>

[Top](#seismic-survey-3d)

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

[Top](#seismic-survey-3d)

### polygon
**GeoJSON Polygon  (Partial Definition)**
*GeoJSON Polygon derived from http://geojson.org/schema/Polygon.json*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
bbox|array of number|-|-|No|-|-|-
coordinates|array of [array](#array)|-|-|Yes|-|-|-
type|string|-|-|Yes|Enumeration: Polygon|-|-

<a name="relationships"></a>

[Top](#seismic-survey-3d)

### relationships
**Relationships  (Partial Definition)**
*All relationships from this entity.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
binGrid|[toOneRelationship](#toonerelationship)|Reference BinGrid|The related reference lattice for this seismic survey. All related seismic3d must be lattice-node compatible.|No|-|-|-
parentEntity|[toOneRelationship](#toonerelationship)|Parent Entity|The optional relationship to a container, e.g. a collection (folder concept).|No|-|-|-

<a name="seismicsurvey3ddata"></a>

[Top](#seismic-survey-3d)

### seismicSurvey3dData
**Seismic Survey 3D Data  (Partial Definition)**
*The seismic survey 3d data container.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
areaCalculated|[valueWithUnit](#valuewithunit)|Nominal Area|The calculated are covered by the survey. This value is calculated during the loading of the survey.|No|0.60005876385; mi2|-|-
areaName|string|Area Name|Area where the survey has been conducted. Examples: "Gulf of MEXICO", "North Sea" , "Western Australia" etc.|No|Offshore West Louisiana|-|-
areaNominal|[valueWithUnit](#valuewithunit)|Nominal Area|The nominal area covered by the survey. This value is usually entered by the end user.|No|0.6; mi2|-|-
classification|string|Seismic Survey 3D Classification|The well-known entity classification code.|No|Seismic Survey 3D; Raw Seismic Survey 3D|-|-
countryName|string|Country Name|Name of the Country associated with this survey.|No|United States of America|-|-
dateCreated|string|Creation Date and Time|The UTC date time of the entity record creation|No|2013-03-22T11:16:03Z|-|date-time
dateModified|string|Last Modification Date and Time|The UTC date time of the last entity record modification|No|2013-03-22T11:16:03Z|-|date-time
description|string|Entity Description|A text describing the entity.|No|An example further describing this seismic survey 3d example.|-|-
externalIds|array of string|Array of External IDs|An array of identities (e.g. some kind if URL to be resolved in an external data store), which links to external realizations of the same entity.|No|-|-|link
locationWGS84|[geoJsonFeatureCollection](#geojsonfeaturecollection)|WGS 84 Entity Location|The survey's outline in WGS 84 latitude and longitude.|No|-|-|-
name|string|Seismic Survey 3D Name|The name of the seismic survey 3d.|No|ST2013-L|-|-
originalGeometry|[anyCrsGeoJsonFeatureCollection](#anycrsgeojsonfeaturecollection)|Original Line Navigation Geometry|The potentially simplified line navigation as multi-linestring geometry in a AnyCrsGeoJSON FeatureCollection. It is expected to contain one or more AnyCrsGeoJSON AnyCrsLineString/AnyCrsMultiLineString Features with the original spatial context. The 'properties' contain additional information like shot point and cdp numbers.|No|-|-|-
projectName|string|Project Name|Project name given for the seismic survey at the time of acquisition.|No|LA-W-ST2018|-|-
prospectName|string|Prospect Name|Prospect name for the survey. This further identifies the survey region.|No|LA-W|-|-
relationships|[relationships](#relationships)|Relationships|The related entities.|No|-|-|-

<a name="tagdictionary"></a>

[Top](#seismic-survey-3d)

### tagDictionary
**Tag Dictionary  (Partial Definition)**
*A tagged list of string arrays, e.g. access control list tags, legal tags, etc.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
additionalProperties.items|array of string|Tag Dictionary|An array of one or more tag items, e.g. access control list tags, legal tags, etc.|No|-|-|-

<a name="toonerelationship"></a>

[Top](#seismic-survey-3d)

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

[Top](#seismic-survey-3d)

### valueArrayWithUnit
**Values with unitKey  (Partial Definition)**
*Array of values associated with unit context. The 'unitKey' can be looked up in the 'frameOfReference.units'.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
unitKey|string|Unit Key|Unit for array value of the corresponding attribute for the domain object in question. The key can be looked up in the 'frameOfReference.units' for further details.|Yes|ft|-|-
values|array of number|Value|Value of the corresponding attribute for the domain object in question.|Yes|30.2; 23.8|-|-

<a name="valuewithunit"></a>

[Top](#seismic-survey-3d)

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

