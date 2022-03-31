<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# AbstractSampleStorageLocation [Status: Accepted]
A record about the rock sample storage location, where (facility), by whom (organisation), when (dates) and how (description).
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractSampleStorageLocation:1.0.0`
* Link to &rarr; [Proposal workbook AbstractSampleStorageLocation.1.0.0.xlsx](../../Proposals/abstract/AbstractSampleStorageLocation.1.0.0.xlsx)
* Link to &rarr; [Authoring Schema AbstractSampleStorageLocation.1.0.0.json](../../Authoring/abstract/AbstractSampleStorageLocation.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractSampleStorageLocation.1.0.0.json](../../Generated/abstract/AbstractSampleStorageLocation.1.0.0.json)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
## Table of AbstractSampleStorageLocation Properties (Version 1.0.0)
 
|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|StorageLocationDescription| |string|optional|Storage Location Description|The name of the location where the material sample is stored. It can be stored in more than one location over time.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|StorageFacilityID &rarr; [SampleStorageFacility](../master-data/SampleStorageFacility.1.0.0.md)| |string|optional|Storage Facility Id|Identifies the warehouse in which the material is stored.|<code>^[\w\-\.]+:master-data\-\-SampleStorageFacility:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [SampleStorageFacility](../master-data/SampleStorageFacility.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|StorageOrganisationID &rarr; [Organisation](../master-data/Organisation.1.1.0.md)| |string|optional|Storage Organisation Id|Identifies the organisation with which the material is stored.|<code>^[\w\-\.]+:master-data\-\-Organisation:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [Organisation](../master-data/Organisation.1.1.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|EffectiveDateTime| |string|optional|Effective Date Time|The date the material arrived at the storage location.|(No pattern)|date|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|TerminationDateTime| |string|optional|Termination Date Time|The date and time at which the sample is  no longer stored in the given location.  If the sample is still in this storage, the 'TerminationDateTime' is left absent.|(No pattern)|date|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# AbstractSampleStorageLocation.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Included by | [RockSample.1.0.0](../master-data/RockSample.1.0.0.md) | SampleStorageLocations[] | many (as array) |  |
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
 
# E-R Diagram AbstractSampleStorageLocation
 
![AbstractSampleStorageLocation.1.0.0](../_diagrams/abstract/AbstractSampleStorageLocation.1.0.0.png)
 
 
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