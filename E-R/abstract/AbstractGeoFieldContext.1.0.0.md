<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# AbstractGeoFieldContext 
A single, typed field entity reference, which is 'abstracted' to AbstractGeoContext and then aggregated by GeoContexts properties.
* Link to &rarr; [Authoring Schema AbstractGeoFieldContext.1.0.0](../../Authoring/abstract/AbstractGeoFieldContext.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractGeoFieldContext.1.0.0](../../Generated/abstract/AbstractGeoFieldContext.1.0.0.json)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
## Table of AbstractGeoFieldContext Properties (Version 1.0.0)
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Skipped for Indexing|Derived|Natural key|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----
FieldID &rarr; [Field](../master-data/Field.1.0.0.md)| |string|optional|Field Id|Reference to Field.|^srn:&lt;namespace&gt;:master-data\/Field:[^:]+:[0-9]*$ &rarr; [Field](../master-data/Field.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
GeoTypeID| |const string|optional|Geo Type Id|The fixed type 'Field' for this AbstractGeoFieldContext.|Field|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|Field
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# AbstractGeoFieldContext.1.0.0 Usage

Usage Kind|Target Entity|Target Property|Cardinality
-----|-----|-----|-----
included by | [AbstractGeoContext.1.0.0](AbstractGeoContext.1.0.0.md) | oneOf | one
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
 
# E-R Diagram AbstractGeoFieldContext
 
![AbstractGeoFieldContext.1.0.0](../_diagrams/abstract/AbstractGeoFieldContext.1.0.0.png)
 
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
# Copyright Notice
_**Copyright 2020, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._