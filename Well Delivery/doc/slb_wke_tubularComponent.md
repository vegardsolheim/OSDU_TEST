
<a name="tubular-component"></a>
# Tubular Component
**Tubular Component  (Main Definition)**
*Tubular Component - Captures the order of the components (sequence), which is significant. The components are listed in the order in which they enter the hole. That is, the first component is the bit. All related components are discovered via the relationships.tubular.id.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
acl|[tagDictionary](#tagdictionary)|Access Control List|The access control tags associated with this entity.|No|-|-|-
ancestry|[linkList](#linklist)|Ancestry|The links to data, which constitute the inputs.|No|-|-|-
data|[tubularComponentData](#tubularcomponentdata)|Tubular Component Data|Empty entity data container|No|-|-|-
id|string|Entity ID|The unique identifier of the entity|No|slb:wke:tubularComponent-abac9462-0841- dfe-8fe1-5cd48f21971a|-|-
kind|string|Tubular Component Kind|Well-known tubularComponent kind specification|No|-|slb:wks:tubularComponent:1.0.0|-
legal|[legal](#legal)|Legal Tags|The entity's legal tags.|No|-|-|-
meta|array of [metaItem](#metaitem)|Frame of Reference Meta Data|The meta data section linking the 'unitKey', 'crsKey' to self-contained definitions (persistableReference)|No|-|-|-
type|string|Entity Type|The reference entity type as declared in common:metadata:entity:*.|No|-|-|-
version|number|Version Number|The version number of this tubularComponent; set by the framework.|No|1569708358781432|-|int64

<a name="legal"></a>

[Top](#tubular-component)

### legal
**Legal Meta Data  (Partial Definition)**
*Legal meta data like legal tags, relevant other countries, legal status.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
legaltags|array of string|Legal Tags|The list of legal tags, see compliance API.|No|-|-|-
otherRelevantDataCountries|array of string|Other Relevant Data Countries|The list of other relevant data countries using the ISO 2-letter codes, see compliance API.|No|-|-|-
status|string|Legal Status|The legal status.|No|-|-|-

<a name="linklist"></a>

[Top](#tubular-component)

### linkList
**Link List  (Partial Definition)**
*A named list of entities in the data lake as a dictionary item.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
additionalProperties.items|array of string|Link List|An array of one or more entity references in the data lake.|No|-|-|-

<a name="metaitem"></a>

[Top](#tubular-component)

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

<a name="relationships"></a>

[Top](#tubular-component)

### relationships
**Relationships  (Partial Definition)**
*All relationships from this entity.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
tubular|[toOneRelationship](#toonerelationship)|Parent Tubular|The parent tubular for this tubularComponent.|No|-|-|-
wellbore|[toOneRelationship](#toonerelationship)|Wellbore|The parent entity of this entity.|No|-|-|-

<a name="tagdictionary"></a>

[Top](#tubular-component)

### tagDictionary
**Tag Dictionary  (Partial Definition)**
*A tagged list of string arrays, e.g. access control list tags, legal tags, etc.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
additionalProperties.items|array of string|Tag Dictionary|An array of one or more tag items, e.g. access control list tags, legal tags, etc.|No|-|-|-

<a name="tomanyrelationship"></a>

[Top](#tubular-component)

### toManyRelationship
**  (Partial Definition)**
*A relationship from this entity to many other entities either by natural key (name) or explicit id, optionally classified by confidence level.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
confidences|array of number|Relationship Confidences|The confidences of the relationships. Keep all the arrays ordered and aligned.|No|-|-|-
ids|array of string|Related Object Id|The ids of the related objects. It is populated for an explicit relationship where the target entity is present as a record in the data ecosystem. Keep all the arrays ordered and aligned.|No|-|-|link
names|array of string|Related Object Names|The names or natural keys of the related objects. Keep all the arrays ordered and aligned.|No|-|-|-
versions|array of number|To Many Relationship|The specific version numbers of the related instances. This is only specified if a specific version is required. If not populated the last version is implied. Keep all the arrays ordered and aligned.|No|-|-|-

<a name="toonerelationship"></a>

[Top](#tubular-component)

### toOneRelationship
**To One Relationship  (Partial Definition)**
*A relationship from this entity to one other entity either by natural key (name) or id, optionally classified by confidence level*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
confidence|number|Relationship Confidence|The confidence of the relationship. If the property is absent a well-known relation is implied.|No|1|-|-
id|string|Related Object Id|The id of the related object in the Data Ecosystem. If set, the id has priority over the natural key in the name property.|No|data_partition:namespace:entity_845934c 0e8d922bc57b678990d55722|-|link
name|string|Related Object Name|The name or natural key of the related object. This property is required if the target object id could not (yet) be identified.|No|Survey ST2016|-|-
version|number|Entity Version Number|The version number of the related entity. If no version number is specified, the last version is implied.|No|-|-|int64

<a name="tubularcomponentdata"></a>

[Top](#tubular-component)

### tubularComponentData
**Tubular Component Data  (Partial Definition)**
*The tubular component data container.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
AreaNozzleFlow|[valueWithUnit](#valuewithunit)|Nozzle Area|Total area of nozzles.|No|2; in2|-|-
classification|string|Tubular Component Classification|The well-known entity classification code.|No|Curated Tubular Component; Raw Tubular Component|-|-
dateCreated|string|Creation Date and Time|The UTC date time of the entity record creation|No|2013-03-22T11:16:03Z|-|date-time
dateModified|string|Last Modification Date and Time|The UTC date time of the last entity record modification|No|2013-03-22T11:16:03Z|-|date-time
description|string|Entity Description|A text describing the entity.|No|An example further describing this tubular component example.|-|-
diameterInner|[valueWithUnit](#valuewithunit)|Inner Diameter|The tubular component's inner diameter.|No|8.5; in|-|-
diameterOuter|[valueWithUnit](#valuewithunit)|Outer Diameter|Outside diameter of the body of the item.|No|10.5; in|-|-
existenceKind|string|Existence Kind|A list of lifecycle states like actual, required, planned, predicted, etc. These are used to qualify any top-level element (from Epicentre 2.1).|No|Enumeration: actual; planned; predicted; required; simulated|-|-
externalIds|array of string|Array of External IDs|An array of identities (e.g. some kind if URL to be resolved in an external data store), which links to external realizations of the same entity.|No|-|-|link
length|[valueWithUnit](#valuewithunit)|Component Length|Length of the item.|No|20; ft|-|-
name|string|Tubular Component Name|The name of the tubular component.|No|Tubular Component|-|-
relationships|[relationships](#relationships)|Relationships|The related entities.|No|-|-|-
sequence|integer|Sequence Number|The sequence within which the components entered the hole. That is, a sequence number of 1 entered first, 2 entered next, etc.|No|2|-|-
tubularComponentType|string|Tubular Component Type|Specifies the types of components that can be used in a tubular string. These are used to specify the type of component and multiple components are used to define a tubular string (Tubular).|No|Enumeration: casing; accelerator; adjustable kickoff; bit core diamond; bit core PDC; bit diamond fixed cut; bit hole opener; bit insert roller cone; bit mill tooth roller cone; bit PDC fixed cutter; bit under reamer; bridge plug; bull plug; bullnose; casing crossover; casing cutter; casing head; casing inflatable packer; casing shoe screw-in; catch assembly; coiled tubing in hole; coiled tubing on coil; core barrel; core orientation barrel; die collar; die collar LH; directional guidance system; drill collar; drill collar short; drill pipe; drill pipe compressive; drill pipe LH; drill stem test BHA; drive pipe; dual catch assembly; extension bowl overshot; extension sub-overshot; float collar; float shoe; flow head; guide shoe; hanger casing subsea; hanger casing surface; hanger liner; hanger mud line; hanger tubing; heavy weight drill pipe; heavy weight drill pipe LH; jar; junk basket; junk basket reverse circulation; kelly; keyseat wiper tool; landing float collar; lead impression block; liner; logging while drilling tool; magnet; mill casing cutting; mill dress; mill flat bottom; mill hollow; mill packer picker assembly; mill pilot; mill polish; mill section; mill taper; mill washover; mill watermelon; millout extension; motor; motor instrumented; motor steerable; mule shoe; multilateral hanger running tool; MWD hang off sub; MWD pulser; non-magnetic collar; non-magnetic stabilizer; other; overshot; overshot LH; oversize lip guide overshot; packer; packer retrieve TT squeeze; packer RTTS; packer storm valve RTTS; pipe cutter; polished bore receptacle; ported stinger; prepacked screens; reamer; reversing tool; riser high pressure; riser marine; riser production; rotary steering tool; running tool; safety joint; safety joint LH; scab liner bit guide; scraper; scratchers; slotted liner; spear; stabilizer; stabilizer inline; stabilizer near bit; stabilizer near bit roller reamer; stabilizer non-rotating; stabilizer steerable; stabilizer string; stabilizer string roller reamer; stabilizer turbo back; stabilizer variable blade; stage cement collar; sub-bar catcher; sub-bent; sub-bit; sub-bumper; sub-catcher; sub-circulation; sub-cone; sub-crossover; sub-dart; sub-filter; sub-float; sub-jetting; sub-junk; sub-orienting; sub-ported; sub-pressure relief; sub-pump out; sub-restrictor; sub-saver; sub-shock; sub-side entry; sub-stop; surface pipe; taper tap; taper tap LH; thruster; tieback polished bore receptacle; tieback stinger; tubing; tubing-conveyed perforating gun; turbine; unknown; washover pipe; whipstock; whipstock anchor|-|-

<a name="valuearraywithunit"></a>

[Top](#tubular-component)

### valueArrayWithUnit
**Values with unitKey  (Partial Definition)**
*Array of values associated with unit context. The 'unitKey' can be looked up in the 'frameOfReference.units'.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
unitKey|string|Unit Key|Unit for array value of the corresponding attribute for the domain object in question. The key can be looked up in the 'frameOfReference.units' for further details.|Yes|ft|-|-
values|array of number|Value|Value of the corresponding attribute for the domain object in question.|Yes|30.2; 23.8|-|-

<a name="valuewithunit"></a>

[Top](#tubular-component)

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

