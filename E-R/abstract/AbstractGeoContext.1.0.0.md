<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# AbstractGeoContext 
A geographic context to an entity. It can be either a reference to a GeoPoliticalEntity, Basin, Field, Play or Prospect.
* Link to &rarr; [Authoring Schema AbstractGeoContext.1.0.0](../../Authoring/abstract/AbstractGeoContext.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractGeoContext.1.0.0](../../Generated/abstract/AbstractGeoContext.1.0.0.json)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
## Table of AbstractGeoContext Properties (Version 1.0.0)
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Skipped for Indexing|Derived|Natural key|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----
GeoPoliticalEntityID &rarr; [GeoPoliticalEntity](../master-data/GeoPoliticalEntity.1.0.0.md)|[AbstractGeoPoliticalContext.1.0.0](AbstractGeoPoliticalContext.1.0.0.md)|string|optional|Geo Political Entity Id|Reference to GeoPoliticalEntity.|^srn:&lt;namespace&gt;:master-data\/GeoPoliticalEntity:[^:]+:[0-9]*$ &rarr; [GeoPoliticalEntity](../master-data/GeoPoliticalEntity.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
GeoTypeID &rarr; [GeoPoliticalEntityType](../reference-data/GeoPoliticalEntityType.1.0.0.md)|[AbstractGeoPoliticalContext.1.0.0](AbstractGeoPoliticalContext.1.0.0.md)|string|optional|Geo Type Id|The GeoPoliticalEntityType reference of the GeoPoliticalEntity (via GeoPoliticalEntityID) for application convenience.|^srn:&lt;namespace&gt;:reference-data\/GeoPoliticalEntityType:[^:]+:[0-9]*$ &rarr; [GeoPoliticalEntityType](../reference-data/GeoPoliticalEntityType.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
BasinID &rarr; [Basin](../master-data/Basin.1.0.0.md)|[AbstractGeoBasinContext.1.0.0](AbstractGeoBasinContext.1.0.0.md)|string|optional|Basin Id|Reference to Basin.|^srn:&lt;namespace&gt;:master-data\/Basin:[^:]+:[0-9]*$ &rarr; [Basin](../master-data/Basin.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
GeoTypeID &rarr; [BasinType](../reference-data/BasinType.1.0.0.md)|[AbstractGeoBasinContext.1.0.0](AbstractGeoBasinContext.1.0.0.md)|string|optional|Geo Type Id|The BasinType reference of the Basin (via BasinID) for application convenience.|^srn:&lt;namespace&gt;:reference-data\/BasinType:[^:]+:[0-9]*$ &rarr; [BasinType](../reference-data/BasinType.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
FieldID &rarr; [Field](../master-data/Field.1.0.0.md)|[AbstractGeoFieldContext.1.0.0](AbstractGeoFieldContext.1.0.0.md)|string|optional|Field Id|Reference to Field.|^srn:&lt;namespace&gt;:master-data\/Field:[^:]+:[0-9]*$ &rarr; [Field](../master-data/Field.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
GeoTypeID|[AbstractGeoFieldContext.1.0.0](AbstractGeoFieldContext.1.0.0.md)|const string|optional|Geo Type Id|The fixed type 'Field' for this AbstractGeoFieldContext.|Field|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|Field
PlayID &rarr; [Play](../master-data/Play.1.0.0.md)|[AbstractGeoPlayContext.1.0.0](AbstractGeoPlayContext.1.0.0.md)|string|optional|Play Id|Reference to the play.|^srn:&lt;namespace&gt;:master-data\/Play:[^:]+:[0-9]*$ &rarr; [Play](../master-data/Play.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
GeoTypeID &rarr; [PlayType](../reference-data/PlayType.1.0.0.md)|[AbstractGeoPlayContext.1.0.0](AbstractGeoPlayContext.1.0.0.md)|string|optional|Geo Type Id|The PlayType reference of the Play (via PlayID) for application convenience.|^srn:&lt;namespace&gt;:reference-data\/PlayType:[^:]+:[0-9]*$ &rarr; [PlayType](../reference-data/PlayType.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
ProspectID &rarr; [Prospect](../master-data/Prospect.1.0.0.md)|[AbstractGeoProspectContext.1.0.0](AbstractGeoProspectContext.1.0.0.md)|string|optional|Prospect Id|Reference to the prospect.|^srn:&lt;namespace&gt;:master-data\/Prospect:[^:]+:[0-9]*$ &rarr; [Prospect](../master-data/Prospect.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
GeoTypeID &rarr; [ProspectType](../reference-data/ProspectType.1.0.0.md)|[AbstractGeoProspectContext.1.0.0](AbstractGeoProspectContext.1.0.0.md)|string|optional|Geo Type Id|The ProspectType reference of the Prospect (via ProspectID) for application convenience.|^srn:&lt;namespace&gt;:reference-data\/ProspectType:[^:]+:[0-9]*$ &rarr; [ProspectType](../reference-data/ProspectType.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# AbstractGeoContext.1.0.0 Usage

Usage Kind|Target Entity|Target Property|Cardinality
-----|-----|-----|-----
included by | [AbstractFacility.1.0.0](AbstractFacility.1.0.0.md) | GeoContexts | many (as array)
included by | [AbstractProject.1.0.0](AbstractProject.1.0.0.md) | GeoContexts | many (as array)
included by | [AbstractWorkProductComponent.1.0.0](AbstractWorkProductComponent.1.0.0.md) | GeoContexts | many (as array)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
 
# E-R Diagram AbstractGeoContext
 
![AbstractGeoContext.1.0.0](../_diagrams/abstract/AbstractGeoContext.1.0.0.png)
 
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
# Copyright Notice
_**Copyright 2020, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._