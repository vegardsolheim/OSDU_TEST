<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# AbstractIndexPropertyConfiguration [Status: Pending]
Schema fragment describing the x-osdu-index-property-configuration decoration content.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractIndexPropertyConfiguration:1.0.0`
* Schema status: DEVELOPMENT
* Link to &rarr; [Proposal workbook AbstractIndexPropertyConfiguration.1.0.0.xlsx](../../Proposals/abstract/AbstractIndexPropertyConfiguration.1.0.0.xlsx) — (the link is only navigable in the Member GitLab)
* Link to &rarr; [Authoring Schema AbstractIndexPropertyConfiguration.1.0.0.json](../../Authoring/abstract/AbstractIndexPropertyConfiguration.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractIndexPropertyConfiguration.1.0.0.json](../../Generated/abstract/AbstractIndexPropertyConfiguration.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource AbstractIndexPropertyConfiguration.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu//abstract/AbstractIndexPropertyConfiguration.1.0.0.json)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# E-R Diagrams AbstractIndexPropertyConfiguration


## Outgoing Relationships for AbstractIndexPropertyConfiguration

![AbstractIndexPropertyConfiguration](../_diagrams/abstract/AbstractIndexPropertyConfiguration.1.0.0.png)

 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## AbstractIndexPropertyConfiguration Referenced by other Entities

![AbstractIndexPropertyConfiguration](../_diagrams/abstract/AbstractIndexPropertyConfiguration.1.0.0.ref.png)

 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## Legend

![Legend](../_diagrams/Legend.png)

 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# AbstractIndexPropertyConfiguration Properties

## Table of AbstractIndexPropertyConfiguration Properties (Version 1.0.0)
 
|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_x-osdu-index-property-configuration[]_| |_object_|_optional_|_Path_|_The property name, containing the relationship to the object where the index property value is to be derived from. Fragment Description: One path item containing one instruction to derive an index extension property value._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|x-osdu-index-property-configuration[].Configuration &rarr; [IndexPropertyPathConfiguration](../reference-data/IndexPropertyPathConfiguration.1.0.0.md)| |string|optional|Configuration|The Index Extraction configuration, relating to a reference-data--IndexPropertyPathConfiguration record, which contains the instructions how the value is to be obtained.|<code>^[\w\-\.]+:reference-data\-\-IndexPropertyPathConfiguration:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [IndexPropertyPathConfiguration](../reference-data/IndexPropertyPathConfiguration.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|x-osdu-index-property-configuration[].RelationshipToChase| |string|optional|Relationship to Chase|The property name, containing the relationship to the object where the index property value is to be derived from.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|WellID|
|x-osdu-index-property-configuration[].CopyFromExtendedIndex| |string|optional|Copy from Extended Index|The source property name, from which the value is copied.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|index.CommonWellName|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# About the Report

The report presents the un-wrapped schema, i.e. any schema fragment inclusions are chased and included. The nested structure of the schema is represented by a "." notation. Example:
```
{
  "PropertyBlock": {
    "NestedProperty": "Value"
  }
}
```
This results into the "Cumulative Name" `PropertyBlock.NestedProperty`.
The documentation of the `PropertyBlock` object will appear in _italic_.

DEPRECATED properties or sub-structures are marked with ~~strike through text~~.

Arrays are indicated in "Cumulative Name" by `[]`.

In some places the schema uses the `oneOf` JSON schema keyword. The array members represent schema options or alternatives. Only one option is realized in a specific record. For the documentation the alternatives are listed in the "Parent Type" column with the `oneOf[n]` label; "n" represents the running number of the option in the `oneOf` array.

 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
# Copyright Notice
_**Copyright 2022, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._