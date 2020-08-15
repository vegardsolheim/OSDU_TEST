<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# Persistable Reference 
The schema for PersistableReferences of various specializations. The all variants contain a property "type", which can be used to parse into a specific class. JSON structures are string-serialized and used as self-contained frame-of-reference descriptions and are used e.g. in abstract/AbstractMetaItem.
* Link to &rarr; [Authoring Schema AbstractPersistableReference.1.0.0](../../Authoring/abstract/AbstractPersistableReference.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractPersistableReference.1.0.0](../../Generated/abstract/AbstractPersistableReference.1.0.0.json)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
## Table of Persistable Reference Properties (Version 1.0.0)
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Skipped for Indexing|Derived|Natural key|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----
type| |string|required|Type of Persistable Reference|The type identifier and discriminator, fixed for a specific type'.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
 
# E-R Diagram Persistable Reference
 
![AbstractPersistableReference.1.0.0](../_diagrams/abstract/AbstractPersistableReference.1.0.0.png)
 
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
# Copyright Notice
_**Copyright 2020, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._