<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# AbstractCoordinates 
A geographic position on the surface of the earth.
* Link to &rarr; [Authoring Schema AbstractCoordinates.1.0.0](../../Authoring/abstract/AbstractCoordinates.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractCoordinates.1.0.0](../../Generated/abstract/AbstractCoordinates.1.0.0.json)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
## Table of AbstractCoordinates Properties (Version 1.0.0)
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Skipped for Indexing|Derived|Natural key|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----
x| |number|optional|X|x is Easting or Longitude.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
y| |number|optional|Y|y is Northing or Latitude.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# AbstractCoordinates.1.0.0 Usage

Usage Kind|Target Entity|Target Property|Cardinality
-----|-----|-----|-----
included by | [AbstractBinGrid.1.0.0](AbstractBinGrid.1.0.0.md) | ABCDBinGridLocalCoordinates | many (as array)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
 
# E-R Diagram AbstractCoordinates
 
![AbstractCoordinates.1.0.0](../_diagrams/abstract/AbstractCoordinates.1.0.0.png)
 
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
# Copyright Notice
_**Copyright 2020, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._