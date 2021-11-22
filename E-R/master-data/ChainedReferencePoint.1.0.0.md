<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# ChainedReferencePoint [Status: Pending]
A vertical (optionally horizontal) offset to a reference point, which itself can be a ChainedReferencePoint. It is the expectation that the chain if references eventually ends in an absolute CoordinateReferenceSystem, a VerticalCRS or 2D or 3D CRS. During ingestion it may not be possible to resolve an absolute reference, which has the consequence that the data using the reference cannot be placed.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:master-data--ChainedReferencePoint:1.0.0`
* Governance Authorities: OSDU
* Link to &rarr; [Proposal workbook ChainedReferencePoint.1.0.0.xlsx](../../Proposals/master-data/ChainedReferencePoint.1.0.0.xlsx)
* Link to &rarr; [Authoring Schema ChainedReferencePoint.1.0.0.json](../../Authoring/master-data/ChainedReferencePoint.1.0.0.json)
* Link to &rarr; [Generated Schema ChainedReferencePoint.1.0.0.json](../../Generated/master-data/ChainedReferencePoint.1.0.0.json)
* Link to &rarr; [Example Record ChainedReferencePoint.1.0.0.json](../../Examples/master-data/ChainedReferencePoint.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.
* Link to worked examples in context &rarr; [Topic: Standalone Reference Points](../../Examples/WorkedExamples/ReferencePoint/README.md)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
## 1. Table of ChainedReferencePoint System Properties (Version 1.0.0)
 
|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:master-data\-\-ChainedReferencePoint:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:master-data--ChainedReferencePoint:c67445ce-a6cf-5158-b932-58a7ad5598ae|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:master-data--ChainedReferencePoint:1.0.0|
|version| |integer|optional|Version Number|The version number of this OSDU resource; set by the framework.|(No pattern)|int64|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|1562066009929332|
|_acl_|_[AbstractAccessControlList.1.0.0](../abstract/AbstractAccessControlList.1.0.0.md)_|_object_|_required_|_Access Control List_|_The access control tags associated with this entity. Fragment Description: The access control tags associated with this entity. This structure is included by the SystemProperties "acl", which is part of all OSDU records. Not extensible._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|acl.owners[]|[AbstractAccessControlList.1.0.0](../abstract/AbstractAccessControlList.1.0.0.md)|string|required|List of Owners|The list of owners of this data record formatted as an email (core.common.model.storage.validation.ValidationDoc.EMAIL_REGEX).|<code>^[a-zA-Z0-9_+&amp;*-]+(?:\.[a-zA-Z0-9_+&amp;*-]+)*@(?:[a-zA-Z0-9-]+\.)+[a-zA-Z]{2,7}$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|acl.viewers[]|[AbstractAccessControlList.1.0.0](../abstract/AbstractAccessControlList.1.0.0.md)|string|required|List of Viewers|The list of viewers to which this data record is accessible/visible/discoverable formatted as an email (core.common.model.storage.validation.ValidationDoc.EMAIL_REGEX).|<code>^[a-zA-Z0-9_+&amp;*-]+(?:\.[a-zA-Z0-9_+&amp;*-]+)*@(?:[a-zA-Z0-9-]+\.)+[a-zA-Z]{2,7}$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_legal_|_[AbstractLegalTags.1.0.0](../abstract/AbstractLegalTags.1.0.0.md)_|_object_|_required_|_Legal Meta Data_|_The entity's legal tags and compliance status. The actual contents associated with the legal tags is managed by the Compliance Service. Fragment Description: Legal meta data like legal tags, relevant other countries, legal status. This structure is included by the SystemProperties "legal", which is part of all OSDU records. Not extensible._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|legal.legaltags[]|[AbstractLegalTags.1.0.0](../abstract/AbstractLegalTags.1.0.0.md)|string|required|Legal Tags|The list of legal tags, which resolve to legal properties (like country of origin, export classification code, etc.) and rules with the help of the Compliance Service.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|legal.otherRelevantDataCountries[]|[AbstractLegalTags.1.0.0](../abstract/AbstractLegalTags.1.0.0.md)|string|required|Other Relevant Data Countries|The list of other relevant data countries as an array of two-letter country codes, see https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2.|<code>^[A-Z]{2}$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|legal.status|[AbstractLegalTags.1.0.0](../abstract/AbstractLegalTags.1.0.0.md)|string|optional|Legal Status|The legal status. Set by the system after evaluation against the compliance rules associated with the "legaltags" using the Compliance Service.|<code>^(compliant&#124;uncompliant)$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_tags_| |_object_|_optional_|_Tag Dictionary_|_A generic dictionary of string keys mapping to string value. Only strings are permitted as keys and values._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_{"NameOfKey": "String value"}_|
|tags| |object|optional|Tag Dictionary|A generic dictionary of string keys mapping to string value. Only strings are permitted as keys and values.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|{"NameOfKey": "String value"}|
|createTime| |string|optional|Resource Object Creation DateTime|Timestamp of the time at which initial version of this OSDU resource object was created. Set by the System. The value is a combined date-time string in ISO-8601 given in UTC.|(No pattern)|date-time|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|2020-12-16T11:46:20.163Z|
|createUser| |string|optional|Resource Object Creation User Reference|The user reference, which created the first version of this resource object. Set by the System.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|some-user@some-company-cloud.com|
|modifyTime| |string|optional|Resource Object Version Creation DateTime|Timestamp of the time at which this version of the OSDU resource object was created. Set by the System. The value is a combined date-time string in ISO-8601 given in UTC.|(No pattern)|date-time|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|2020-12-16T11:52:24.477Z|
|modifyUser| |string|optional|Resource Object Version Creation User Reference|The user reference, which created this version of this resource object. Set by the System.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|some-user@some-company-cloud.com|
|_ancestry_|_[AbstractLegalParentList.1.0.0](../abstract/AbstractLegalParentList.1.0.0.md)_|_object_|_optional_|_Parent List_|_The links to data, which constitute the inputs. Fragment Description: A list of entity IDs in the data ecosystem, which act as legal parents to the current entity. This structure is included by the SystemProperties "ancestry", which is part of all OSDU records. Not extensible._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|ancestry.parents[]|[AbstractLegalParentList.1.0.0](../abstract/AbstractLegalParentList.1.0.0.md)|string|optional|Parents|An array of none, one or many entity references in the data ecosystem, which identify the source of data in the legal sense. In contract to other relationships, the source record version is required. Example: the 'parents' will be queried when e.g. the subscription of source data services is terminated; access to the derivatives is also terminated.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.\:\%]+:[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|[]|
|_meta[]_|_[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_Frame of Reference Meta Data Item_|_The Frame of Reference meta data section linking the named properties to self-contained definitions. Fragment Description: A meta data item, which allows the association of named properties or property values to a Unit/Measurement/CRS/Azimuth/Time context._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## 2. Table of ChainedReferencePoint Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.0](../abstract/AbstractCommonResources.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## 3. Table of ChainedReferencePoint Data Properties, Section IndividualProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.Name| |string|optional|Name|The name of the reference point|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|SW Template Corner|
|data.Description| |string|optional|Description|A description or remarks about this reference point.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_data.Point_|_[AbstractChainedReferencePoint.1.0.0](../abstract/AbstractChainedReferencePoint.1.0.0.md)_|_object_|_optional_|_AbstractChainedReferencePoint_|_The reference point consisting of a reference to another ReferencePoint/ChainedReferencePoint and an offset. Fragment Description: Offset to a reference point._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## 4. Table of ChainedReferencePoint Data Properties, Section ChainedVerticalReference

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.Point.ReferencePointID|[AbstractChainedReferencePoint.1.0.0](../abstract/AbstractChainedReferencePoint.1.0.0.md) oneOf[0]|string|optional|Reference Point ID|The relationship to the chained reference point.|<code>^[\w\-\.]+:(master-data\-\-ReferencePoint&#124;master-data\-\-ChainedReferencePoint):[\w\-\.\:\%]+:[0-9]*$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Point.OffsetHeight|[AbstractChainedReferencePoint.1.0.0](../abstract/AbstractChainedReferencePoint.1.0.0.md) oneOf[0]|number|optional|Offset Height|The vertical offset as hight above the ReferencePoint given by ReferencePointID, positive upwards.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Point.Type|[AbstractChainedReferencePoint.1.0.0](../abstract/AbstractChainedReferencePoint.1.0.0.md) oneOf[0]|enum string|optional|Type|The fixed type of chained reference, ChainedVerticalReference.|<code>ChainedVerticalReference</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|ChainedVerticalReference|
|data.Point.VerticalUncertainty|[AbstractChainedReferencePoint.1.0.0](../abstract/AbstractChainedReferencePoint.1.0.0.md) oneOf[0]|number|optional|Vertical Uncertainty|The positional uncertainty in the vertical direction.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|0.3|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## 5. Table of ChainedReferencePoint Data Properties, Section Chained3DimensionalReference

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.Point.ReferencePointID|[AbstractChainedReferencePoint.1.0.0](../abstract/AbstractChainedReferencePoint.1.0.0.md) oneOf[1]|string|optional|Reference Point ID|The relationship to the chained reference point.|<code>^[\w\-\.]+:(master-data\-\-ReferencePoint&#124;master-data\-\-ChainedReferencePoint):[\w\-\.\:\%]+:[0-9]*$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Point.OffsetX|[AbstractChainedReferencePoint.1.0.0](../abstract/AbstractChainedReferencePoint.1.0.0.md) oneOf[1]|number|optional|Offset X|The X offset to the ReferencePoint data.ReferencePoint.AsIngestedCoordinates.features[0].geometry[0]. The unit and CRS context are given by data.ReferencePoint.AsIngestedCoordinates.CoordinateReferenceSystemID.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Point.OffsetY|[AbstractChainedReferencePoint.1.0.0](../abstract/AbstractChainedReferencePoint.1.0.0.md) oneOf[1]|number|optional|Offset Y|The Y offset to the ReferencePoint data.ReferencePoint.AsIngestedCoordinates.features[0].geometry[1]. The unit and CRS context are given by data.ReferencePoint.AsIngestedCoordinates.CoordinateReferenceSystemID.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Point.OffsetZ|[AbstractChainedReferencePoint.1.0.0](../abstract/AbstractChainedReferencePoint.1.0.0.md) oneOf[1]|number|optional|Offset Z|The Z offset as elevation to the ReferencePoint data.ReferencePoint.AsIngestedCoordinates.features[0].geometry[2]. The unit and CRS context are given by data.ReferencePoint.AsIngestedCoordinates.CoordinateReferenceSystemID. OffsetZ is an elevation, positive upwards.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Point.Type|[AbstractChainedReferencePoint.1.0.0](../abstract/AbstractChainedReferencePoint.1.0.0.md) oneOf[1]|enum string|optional|Type|The fixed type of chained reference, Chained3DimensionalReference.|<code>Chained3DimensionalReference</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|Chained3DimensionalReference|
|data.Point.RadiusOfUncertainty|[AbstractChainedReferencePoint.1.0.0](../abstract/AbstractChainedReferencePoint.1.0.0.md) oneOf[1]|number|optional|Radius of Uncertainty|The initial, horizontal positional uncertainty. In 3D this is combined with the VerticalUncertainty. The property is a length - also in case the reference point's CRS is a geographic or geodetic CRS.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|0.05|
|data.Point.VerticalUncertainty|[AbstractChainedReferencePoint.1.0.0](../abstract/AbstractChainedReferencePoint.1.0.0.md) oneOf[1]|number|optional|Vertical Uncertainty|The positional uncertainty in the vertical direction.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|0.1|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## 6. Table of ChainedReferencePoint Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# ChainedReferencePoint.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Referred to by | [AbstractChainedReferencePoint.1.0.0](../abstract/AbstractChainedReferencePoint.1.0.0.md) | ReferencePointID | one |  |
| Referred to by | [AbstractChainedReferencePoint.1.0.0](../abstract/AbstractChainedReferencePoint.1.0.0.md) | ReferencePointID | one |  |
| Referred to by | [DataQuality.1.0.0](../work-product-component/DataQuality.1.0.0.md) | EvaluatedRecordID | one | Untyped relationship |
| Referred to by | [PersistedCollection.1.0.0](../work-product-component/PersistedCollection.1.0.0.md) | MemberIDs[] | many (as array) | Untyped relationship |
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
 
# E-R Diagram ChainedReferencePoint
 
![ChainedReferencePoint.1.0.0](../_diagrams/master-data/ChainedReferencePoint.1.0.0.png)
 
 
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
_**Copyright 2021, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._