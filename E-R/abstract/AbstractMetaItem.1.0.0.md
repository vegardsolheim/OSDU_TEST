<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# Frame of Reference Meta Data Item 
A meta data item, which allows the association of named properties or property values to a Unit/Measurement/CRS/Azimuth/Time context.
* Link to &rarr; [Authoring Schema AbstractMetaItem.1.0.0](../../Authoring/abstract/AbstractMetaItem.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractMetaItem.1.0.0](../../Generated/abstract/AbstractMetaItem.1.0.0.json)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
## Table of Frame of Reference Meta Data Item Properties (Version 1.0.0)
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----
Kind| |string|required|Reference Kind|The kind of reference, unit, measurement, CRS or azimuth reference.|(No pattern)|(No format)|(No example)
Name| |string|optional|Name or Symbol|The name of the CRS or the symbol/name of the unit.|(No pattern)|(No format)|NAD27 * OGP-Usa Conus / North Dakota South [32021,15851]
PersistableReference| |string|required|Persistable Reference|The persistable reference string uniquely identifying the CRS or Unit.|(No pattern)|(No format)|{&quot;scaleOffset&quot;:{&quot;scale&quot;:0.3048006096012192,&quot;offset&quot;:0.0},&quot;symbol&quot;:&quot;ftUS&quot;,&quot;baseMeasurement&quot;:{&quot;ancestry&quot;:&quot;Length&quot;,&quot;type&quot;:&quot;UM&quot;},&quot;type&quot;:&quot;USO&quot;}
PropertyNames[]| |string|optional|Property Names|The list of property names, to which this meta data item provides Unit/CRS context to. Data structures, which come in a single frame of reference, can register the property name, others require a full path like "data.structureA.propertyB" to define a unique context.|(No pattern)|(No format)|[&quot;elevationFromMsl&quot;, &quot;totalDepthMdDriller&quot;, &quot;wellHeadProjected&quot;]
PropertyValues[]| |string|optional|Property Values|The list of property values, to which this meta data item provides Unit/CRS context to. Typically a unit symbol is a value to a data structure; this symbol is then registered in this propertyValues array and the persistableReference provides the absolute reference.|(No pattern)|(No format)|[&quot;F&quot;, &quot;ftUS&quot;, &quot;deg&quot;]
Uncertainty| |number|optional|Uncertainty|The uncertainty of the values measured given the unit or CRS unit.|(No pattern)|(No format)|(No example)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
 
# E-R Diagram Frame of Reference Meta Data Item
 
![AbstractMetaItem.1.0.0](../_diagrams/abstract/AbstractMetaItem.1.0.0.png)
 
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
# Copyright Notice
_**Copyright 2020, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._