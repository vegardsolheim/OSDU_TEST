<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# File.TabularData [Status: Accepted]
A dataset record representing tabular data. The actual format is defined via data.DatasetProperties.FileSourceInfo.EncodingFormatTypeID. Each data row contains all columns. Column metadata are
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:dataset--File.TabularData:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M25.5, tag v0.28.5
* Governance Authorities: OSDU
* Link to &rarr; Proposal workbook [File.TabularData.1.0.0.xlsx](../../Proposals/dataset/File.TabularData.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema File.TabularData.1.0.0.json](../../Authoring/dataset/File.TabularData.1.0.0.json)
* Link to &rarr; [Generated Schema File.TabularData.1.0.0.json](../../Generated/dataset/File.TabularData.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource File.TabularData.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/dataset/File.TabularData.1.0.0.json)
* Link to &rarr; [Example Record File.TabularData.1.0.0.json](../../Examples/dataset/File.TabularData.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.
* Link to worked examples in context &rarr; [Topic: Tabular Data](../../Examples/WorkedExamples/Reservoir%20Data/Content-ColumnBasedTable/README.md)

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams File.TabularData


## Outgoing Relationships for File.TabularData

<details><summary>Expand for Outgoing reference-data Relationships for included Fragments</summary>

| Outgoing reference-data Relationships for included Fragments |
|:----:|
| ![AbstractSystemProperties](../_diagrams/FragmentRelations/AbstractSystemProperties.1.0.0.png) |
| ![AbstractCommonResources](../_diagrams/FragmentRelations/AbstractCommonResources.1.0.1.png) |
| ![AbstractDataset](../_diagrams/FragmentRelations/AbstractDataset.1.0.1.png) |
| ![AbstractFile](../_diagrams/FragmentRelations/AbstractFile.1.0.1.png) |

</details>

![File.TabularData](../_diagrams/dataset/File.TabularData.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## File.TabularData Referenced by other Entities

![File.TabularData](../_diagrams/dataset/File.TabularData.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# File.TabularData Properties

## 1. Table of File.TabularData System Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:dataset\-\-File.TabularData:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:dataset--File.TabularData:b46a87c0-5dce-5f6c-9977-b6b179fea56c|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:dataset--File.TabularData:1.0.0|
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
|_ancestry_|_[AbstractLegalParentList.1.0.0](../abstract/AbstractLegalParentList.1.0.0.md)_|_object_|_optional_|_Parent List_|_The links to data, which constitute the inputs, from which this record instance is derived. Fragment Description: A list of entity id:version references to record instances recorded in the data platform, from which the current record is derived and from which the legal tags must be derived. This structure is included by the SystemProperties "ancestry", which is part of all OSDU records. Not extensible._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|ancestry.parents[]|[AbstractLegalParentList.1.0.0](../abstract/AbstractLegalParentList.1.0.0.md)|string|optional|Parents|An array of none, one or many entity references of 'direct parents' in the data platform, which mark the current record as a derivative. In contrast to other relationships, the source record version is required. During record creation or update the ancestry.parents[] relationships are used to collect the legal tags from the sources and aggregate them in the legal.legaltags[] array. As a consequence, should e.g., one or more of the legal tags of the source data expire, the access to the derivatives is also terminated. For details, see ComplianceService tutorial, 'Creating derivative Records'.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.\:\%]+:[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|[]|
|_meta[]_|_[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_Frame of Reference Meta Data Item_|_The Frame of Reference meta data section linking the named properties to self-contained definitions. Fragment Description: A meta data item, which allows the association of named properties or property values to a Unit/Measurement/CRS/Azimuth/Time context._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 2. Table of File.TabularData Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.1](../abstract/AbstractCommonResources.1.0.1.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 3. Table of File.TabularData Data Properties, Section AbstractDataset

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractDataset.1.0.1](../abstract/AbstractDataset.1.0.1.md)_|_object_|_optional_|_AbstractDataset_|_Schema fragment holding properties common for all datasets._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.Name|[AbstractDataset.1.0.1](../abstract/AbstractDataset.1.0.1.md)|string|optional|Name|An optional name of the dataset, e.g. a user friendly file or file collection name.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|Dataset X221/15|
|data.Description|[AbstractDataset.1.0.1](../abstract/AbstractDataset.1.0.1.md)|string|optional|Description|An optional, textual description of the dataset.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|As originally delivered by ACME.com.|
|data.TotalSize|[AbstractDataset.1.0.1](../abstract/AbstractDataset.1.0.1.md)|string|optional|Total Size|Total size of the dataset in bytes; for files it is the same as declared in FileSourceInfo.FileSize or the sum of all individual files. Implemented as string. The value must be convertible to a long integer (sizes can become very large).|<code>^[0-9]+$</code>|int64|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|42949672960|
|data.EncodingFormatTypeID<br> &rarr; [EncodingFormatType](../reference-data/EncodingFormatType.1.0.0.md)|[AbstractDataset.1.0.1](../abstract/AbstractDataset.1.0.1.md)|string|optional|Encoding Format Type ID|EncodingFormatType ID reference value relationship. It can be a mime-type or media-type.|<code>^[\w\-\.]+:reference-data\-\-EncodingFormatType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [EncodingFormatType](../reference-data/EncodingFormatType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--EncodingFormatType:text%2Fcsv:|
|data.SchemaFormatTypeID<br> &rarr; [SchemaFormatType](../reference-data/SchemaFormatType.1.0.0.md)|[AbstractDataset.1.0.1](../abstract/AbstractDataset.1.0.1.md)|string|optional|Schema Format Type ID|Relationship to the SchemaFormatType reference value.|<code>^[\w\-\.]+:reference-data\-\-SchemaFormatType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [SchemaFormatType](../reference-data/SchemaFormatType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--SchemaFormatType:CWLS%20LAS3:|
|data.Endian|[AbstractDataset.1.0.1](../abstract/AbstractDataset.1.0.1.md)|enum string|optional|Endian|Endianness of binary value.  Enumeration: "BIG", "LITTLE".  If absent, applications will need to interpret from context indicators.|<code>BIG&#124;LITTLE</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|BIG|
|_data.DatasetProperties_|_[AbstractDataset.1.0.1](../abstract/AbstractDataset.1.0.1.md)_|_object_|_required_|_Dataset Properties_|_Placeholder for a specialization._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_{}_|
|data.DatasetProperties|[AbstractDataset.1.0.1](../abstract/AbstractDataset.1.0.1.md)|object|required|Dataset Properties|Placeholder for a specialization.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|{}|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 4. Table of File.TabularData Data Properties, Section AbstractFile

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractFile.1.0.1](../abstract/AbstractFile.1.0.1.md)_|_object_|_optional_|_AbstractFile_|_The schema fragment representing single files_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|_data.DatasetProperties_|_[AbstractFile.1.0.1](../abstract/AbstractFile.1.0.1.md)_|_object_|_required_|_Dataset Properties_|_The dataset properties for a single file._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|_data.DatasetProperties.FileSourceInfo_|_[AbstractFile.1.0.1](../abstract/AbstractFile.1.0.1.md) [AbstractFileSourceInfo.1.0.1](../abstract/AbstractFileSourceInfo.1.0.1.md)_|_object_|_optional_|_AbstractFileSourceInfo_|_Information about the single file. Fragment Description: A schema fragment to describe file source information._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.DatasetProperties.FileSourceInfo.FileSource|[AbstractFile.1.0.1](../abstract/AbstractFile.1.0.1.md) [AbstractFileSourceInfo.1.0.1](../abstract/AbstractFileSourceInfo.1.0.1.md)|string|required|File Source|The location of the file. It can be a relative path. The actual access is provided via the File Service. When used in context of a FileCollection (dataset--FileCollection*) FileSource is a relative path from the FileCollectionPath. It can be used by consumers to pull an individual file if they so choose by concatenating the FileCollectionPath with the FileSource. This property is required.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|s3://default_bucket/r1/data/provided/documents/1000.witsml|
|data.DatasetProperties.FileSourceInfo.PreloadFilePath|[AbstractFile.1.0.1](../abstract/AbstractFile.1.0.1.md) [AbstractFileSourceInfo.1.0.1](../abstract/AbstractFileSourceInfo.1.0.1.md)|string|optional|Preload File Path|File system path to the data file as it existed before loading to the data platform.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|s3://staging-area/r7/raw-data/provided/documents/1000.witsml|
|data.DatasetProperties.FileSourceInfo.PreloadFileCreateUser|[AbstractFile.1.0.1](../abstract/AbstractFile.1.0.1.md) [AbstractFileSourceInfo.1.0.1](../abstract/AbstractFileSourceInfo.1.0.1.md)|string|optional|Preload File Create User|Optional user name or reference, who created the file prior to up-loading to the platform.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|somebody@acme.org|
|data.DatasetProperties.FileSourceInfo.PreloadFileCreateDate|[AbstractFile.1.0.1](../abstract/AbstractFile.1.0.1.md) [AbstractFileSourceInfo.1.0.1](../abstract/AbstractFileSourceInfo.1.0.1.md)|string|optional|Preload File Create Date|Optional create date and time of the file prior to up-loading to the platform.|(No pattern)|date-time|DateTime|(No indexing hint)|(Not derived)|(No natural key)|2019-12-16T11:46:20.163Z|
|data.DatasetProperties.FileSourceInfo.PreloadFileModifyUser|[AbstractFile.1.0.1](../abstract/AbstractFile.1.0.1.md) [AbstractFileSourceInfo.1.0.1](../abstract/AbstractFileSourceInfo.1.0.1.md)|string|optional|Preload File Modify User|Optional user name or reference, who last modified the file prior to up-loading to the platform.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|somebody.else@acme.org|
|data.DatasetProperties.FileSourceInfo.PreloadFileModifyDate|[AbstractFile.1.0.1](../abstract/AbstractFile.1.0.1.md) [AbstractFileSourceInfo.1.0.1](../abstract/AbstractFileSourceInfo.1.0.1.md)|string|optional|Preload File Modify Date|Optional last modified date and time of the file prior to up-loading to the platform.|(No pattern)|date-time|DateTime|(No indexing hint)|(Not derived)|(No natural key)|2019-12-20T17:20:05.356Z|
|data.DatasetProperties.FileSourceInfo.Name|[AbstractFile.1.0.1](../abstract/AbstractFile.1.0.1.md) [AbstractFileSourceInfo.1.0.1](../abstract/AbstractFileSourceInfo.1.0.1.md)|string|optional|Name|Optional, user-friendly file name.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|1000.witsml|
|data.DatasetProperties.FileSourceInfo.FileSize|[AbstractFile.1.0.1](../abstract/AbstractFile.1.0.1.md) [AbstractFileSourceInfo.1.0.1](../abstract/AbstractFileSourceInfo.1.0.1.md)|string|optional|File Size|Length of file in bytes. Implemented as string. The value must be convertible to a long integer (sizes can become very large).|<code>^[0-9]+$</code>|int64|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|42949672960|
|data.DatasetProperties.FileSourceInfo.EncodingFormatTypeID<br> &rarr; [EncodingFormatType](../reference-data/EncodingFormatType.1.0.0.md)|[AbstractFile.1.0.1](../abstract/AbstractFile.1.0.1.md) [AbstractFileSourceInfo.1.0.1](../abstract/AbstractFileSourceInfo.1.0.1.md)|string|optional|Encoding Format Type ID|Only used in FileCollection where the EncodingFormatType differs from data DatasetDefault specified in data.EncodingFormatTypeID: the media type specification for this dataset.|<code>^[\w\-\.]+:reference-data\-\-EncodingFormatType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [EncodingFormatType](../reference-data/EncodingFormatType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--EncodingFormatType:application%2Fgeo%2Bjson:|
|data.DatasetProperties.FileSourceInfo.Checksum|[AbstractFile.1.0.1](../abstract/AbstractFile.1.0.1.md) [AbstractFileSourceInfo.1.0.1](../abstract/AbstractFileSourceInfo.1.0.1.md)|string|optional|Checksum|Checksum of file bytes - a hexadecimal number with even number of bytes.|<code>^([0-9a-fA-F]{2})+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|d41d8cd98f00b204e9800998ecf8427e|
|data.DatasetProperties.FileSourceInfo.ChecksumAlgorithm|[AbstractFile.1.0.1](../abstract/AbstractFile.1.0.1.md) [AbstractFileSourceInfo.1.0.1](../abstract/AbstractFileSourceInfo.1.0.1.md)|string|optional|Checksum Algorithm|The name of the checksum algorithm e.g. MD5, SHA-256.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|SHA-256|
|data.Checksum|[AbstractFile.1.0.1](../abstract/AbstractFile.1.0.1.md)|string|optional|MD5 Checksum|MD5 checksum of file bytes - a 32 byte hexadecimal number.|<code>^[0-9a-fA-F]{32}</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|d41d8cd98f00b204e9800998ecf8427e|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 5. Table of File.TabularData Data Properties, Section IndividualProperties


### 5.1. Table of File.TabularData Data Properties, Section data

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.ColumnBasedTableTemplateID<br> &rarr; [ColumnBasedTableTemplate](../master-data/ColumnBasedTableTemplate.1.0.1.md)| |string|optional|ID of the column based table template used|Optional relationship to a ColumnBasedTableTemplate record, which defines the KeyColumn and Column definitions. Some columns defined in the template may be omitted if not contained in the ColumnValues, but the ones used must be exactly identical to the template's column definitions. If the ColumnBasedTableTemplateID is populated, the ColumnBasedTableType is expected to be ColumnBasedTableTemplateControlled.|<code>^[\w\-\.]+:master-data\-\-ColumnBasedTableTemplate:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [ColumnBasedTableTemplate](../master-data/ColumnBasedTableTemplate.1.0.1.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.ColumnBasedTableTypeID<br> &rarr; [ColumnBasedTableType](../reference-data/ColumnBasedTableType.1.1.1.md)| |string|optional|Column based Table Type ID|Quickly indicate the type of the column based table (KrPc, PVT, Facies, ...) and its standard columns definition. It is supposed to be used when you don't use KeyColumns neither Columns as attributes of this WPC.|<code>^[\w\-\.]+:reference-data\-\-ColumnBasedTableType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [ColumnBasedTableType](../reference-data/ColumnBasedTableType.1.1.1.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--ColumnBasedTableType:ColumnBasedTableTemplateControlled:|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


### 5.2. Table of File.TabularData Data Properties, Section KeyColumns[]

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data.KeyColumns[]_|_[AbstractReferencePropertyType.1.2.1](../abstract/AbstractReferencePropertyType.1.2.1.md)_|_object_|_optional_|_AbstractReferencePropertyType_|_A column whose values are considered as keys/indices. Do not use this attribute if you want to follow a given ColumnBasedTableType. Fragment Description: The purpose of this schema is best understood in the context of a columnar dataset: the AbstractReferencePropertyType describes a column in a columnar dataset by declaring its value type (number, string), a UnitQuantity if the value type is a number, a kind if the string value is actually a relationship to a e.g. reference-data type._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.KeyColumns[].ValueType|[AbstractReferencePropertyType.1.2.1](../abstract/AbstractReferencePropertyType.1.2.1.md)|string|optional|Value Type|The type of value to expect for this reference property, either "number" (floating point number), "integer",  "string", or "boolean".|<code>^string$&#124;^number$&#124;^integer$&#124;^boolean$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|string|
|data.KeyColumns[].ValueCount|[AbstractReferencePropertyType.1.2.1](../abstract/AbstractReferencePropertyType.1.2.1.md)|integer|optional|Value Count|The number of values in a tuple, e.g. For coordinates. The default is 1.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|1|
|data.KeyColumns[].UnitOfMeasureID<br> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)|[AbstractReferencePropertyType.1.2.1](../abstract/AbstractReferencePropertyType.1.2.1.md)|string|optional|Unit of Measure ID|Only populated of the ValueType is "number". It holds the UnitOfMeasure associated with this reference property type. It is a relationship to a UnitOfMeasure record. If the UnitQuantityID and/or PropertyType.PropertyTypeID are populated in addition to UnitOfMeasureID, the referenced records must finally share the same dimension code. See Schema Usage Guide 'Unit of Measure Foundation'.|<code>^[\w\-\.]+:reference-data\-\-UnitOfMeasure:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--UnitOfMeasure:dega:|
|data.KeyColumns[].UnitQuantityID<br> &rarr; [UnitQuantity](../reference-data/UnitQuantity.1.0.0.md)|[AbstractReferencePropertyType.1.2.1](../abstract/AbstractReferencePropertyType.1.2.1.md)|string|optional|Unit Quantity ID|Only populated of the ValueType is "number". It holds the UnitQuantity associated with this reference property type. It is a relationship to UnitQuantity record.|<code>^[\w\-\.]+:reference-data\-\-UnitQuantity:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [UnitQuantity](../reference-data/UnitQuantity.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--UnitQuantity:plane%20angle:|
|_data.KeyColumns[].PropertyType_|_[AbstractReferencePropertyType.1.2.1](../abstract/AbstractReferencePropertyType.1.2.1.md) [AbstractPropertyType.1.0.0](../abstract/AbstractPropertyType.1.0.0.md)_|_object_|_optional_|_AbstractPropertyType_|_It holds the PropertyType associated with this reference property type, further defining the semantics of the value. It contains a relationship to PropertyType record and its (de-normalized) name. String or number values can represent e.g. A date or a time by referring to the respective PropertyType record id. Fragment Description: A nested object holding the relationship to a PropertyType by id (uuid) and a derived, human-readable name._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.KeyColumns[].PropertyType.PropertyTypeID<br> &rarr; [PropertyType](../reference-data/PropertyType.1.0.0.md)|[AbstractReferencePropertyType.1.2.1](../abstract/AbstractReferencePropertyType.1.2.1.md) [AbstractPropertyType.1.0.0](../abstract/AbstractPropertyType.1.0.0.md)|string|optional|Property Type ID|The relationship to the PropertyType reference data item, typically containing an Energistics PWLS 3 uuid. For better traceability and usability the property name is to be populated in the Name property.|<code>^[\w\-\.]+:reference-data\-\-PropertyType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [PropertyType](../reference-data/PropertyType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--PropertyType:ace68d4c-7400-431d-9a33-0541b8bfc4b4:|
|data.KeyColumns[].PropertyType.Name|[AbstractReferencePropertyType.1.2.1](../abstract/AbstractReferencePropertyType.1.2.1.md) [AbstractPropertyType.1.0.0](../abstract/AbstractPropertyType.1.0.0.md)|string|optional|Name|The name of the PropertyType, de-normalized, derived from the record referenced in PropertyTypeID.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|{"RelationshipPropertyName": "PropertyTypeID", "TargetPropertyName": "Name"}|(No natural key)|dip azimuth|
|data.KeyColumns[].RelationshipTargetKind|[AbstractReferencePropertyType.1.2.1](../abstract/AbstractReferencePropertyType.1.2.1.md)|string|optional|Relationship Target Kind|Only populated if ValueType=="string" and the values are expected to represent record ids, e.g. to a reference-data type, then this value holds the kind (optionally without the semantic version number).|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:([0-9]+)?(\.)?([0-9]+)?(\.)?([0-9]+)?$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--UnitOfMeasure:|
|_data.KeyColumns[].FacetIDs[]_|_[AbstractReferencePropertyType.1.2.1](../abstract/AbstractReferencePropertyType.1.2.1.md) [AbstractFacet.1.0.0](../abstract/AbstractFacet.1.0.0.md)_|_object_|_optional_|_AbstractFacet_|_Ordered array with: FacetType, FacetRole, both calling specific references  FacetType: Enumerations of the type of additional context about the nature of a property type (it may include conditions, direction, qualifiers, or statistics).   FacetRole: Additional context about the nature of a property type. The purpose of such attribute is to minimize the need to create specialized property types by mutualizing some well known qualifiers such as "maximum", "minimum" which apply to a lot of different property types. Fragment Description: A tuple FacetType, FacetRole, both calling specific references  FacetType: Enumeration of the type of additional context about the nature of a property type (it may include conditions, direction, qualifiers, or statistics).   FacetRole: Additional context about the nature of a property type. The purpose of such attribute is to minimize the need to create specialized property types by mutualizing some well known qualifiers such as "maximum", "minimum" which apply to a lot of different property types._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.KeyColumns[].FacetIDs[].FacetTypeID<br> &rarr; [FacetType](../reference-data/FacetType.1.0.0.md)|[AbstractReferencePropertyType.1.2.1](../abstract/AbstractReferencePropertyType.1.2.1.md) [AbstractFacet.1.0.0](../abstract/AbstractFacet.1.0.0.md)|string|required|Facet Type ID|FacetType: An 'enumeration' of the type of additional context about the nature of a property type (it may include conditions, direction, qualifiers, or statistics).|<code>^[\w\-\.]+:reference-data\-\-FacetType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [FacetType](../reference-data/FacetType.1.0.0.md)|json-pointer|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.KeyColumns[].FacetIDs[].FacetRoleID<br> &rarr; [FacetRole](../reference-data/FacetRole.1.1.0.md)|[AbstractReferencePropertyType.1.2.1](../abstract/AbstractReferencePropertyType.1.2.1.md) [AbstractFacet.1.0.0](../abstract/AbstractFacet.1.0.0.md)|string|required|Facet Role ID|Additional context about the nature of a property type. The purpose of such attribute is to minimize the need to create specialized property types by mutualizing some well known qualifiers such as "maximum", "minimum" which apply to a lot of different property types.|<code>^[\w\-\.]+:reference-data\-\-FacetRole:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [FacetRole](../reference-data/FacetRole.1.1.0.md)|json-pointer|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.KeyColumns[].ColumnName|[AbstractReferencePropertyType.1.2.1](../abstract/AbstractReferencePropertyType.1.2.1.md)|string|optional|Column Name|When describing a table column, e.g., in an associated dataset, this optional property allows the association of the record column definition(s) to dataset table column(s).|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|Dip|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


### 5.3. Table of File.TabularData Data Properties, Section Columns[] and Properties following

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data.Columns[]_|_[AbstractReferencePropertyType.1.2.1](../abstract/AbstractReferencePropertyType.1.2.1.md)_|_object_|_optional_|_AbstractReferencePropertyType_|_A common column storing values of a particular property kind. Do not use this attribute if you want to follow a given ColumnBasedTableType. Fragment Description: The purpose of this schema is best understood in the context of a columnar dataset: the AbstractReferencePropertyType describes a column in a columnar dataset by declaring its value type (number, string), a UnitQuantity if the value type is a number, a kind if the string value is actually a relationship to a e.g. reference-data type._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.Columns[].ValueType|[AbstractReferencePropertyType.1.2.1](../abstract/AbstractReferencePropertyType.1.2.1.md)|string|optional|Value Type|The type of value to expect for this reference property, either "number" (floating point number), "integer",  "string", or "boolean".|<code>^string$&#124;^number$&#124;^integer$&#124;^boolean$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|string|
|data.Columns[].ValueCount|[AbstractReferencePropertyType.1.2.1](../abstract/AbstractReferencePropertyType.1.2.1.md)|integer|optional|Value Count|The number of values in a tuple, e.g. For coordinates. The default is 1.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|1|
|data.Columns[].UnitOfMeasureID<br> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)|[AbstractReferencePropertyType.1.2.1](../abstract/AbstractReferencePropertyType.1.2.1.md)|string|optional|Unit of Measure ID|Only populated of the ValueType is "number". It holds the UnitOfMeasure associated with this reference property type. It is a relationship to a UnitOfMeasure record. If the UnitQuantityID and/or PropertyType.PropertyTypeID are populated in addition to UnitOfMeasureID, the referenced records must finally share the same dimension code. See Schema Usage Guide 'Unit of Measure Foundation'.|<code>^[\w\-\.]+:reference-data\-\-UnitOfMeasure:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--UnitOfMeasure:dega:|
|data.Columns[].UnitQuantityID<br> &rarr; [UnitQuantity](../reference-data/UnitQuantity.1.0.0.md)|[AbstractReferencePropertyType.1.2.1](../abstract/AbstractReferencePropertyType.1.2.1.md)|string|optional|Unit Quantity ID|Only populated of the ValueType is "number". It holds the UnitQuantity associated with this reference property type. It is a relationship to UnitQuantity record.|<code>^[\w\-\.]+:reference-data\-\-UnitQuantity:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [UnitQuantity](../reference-data/UnitQuantity.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--UnitQuantity:plane%20angle:|
|_data.Columns[].PropertyType_|_[AbstractReferencePropertyType.1.2.1](../abstract/AbstractReferencePropertyType.1.2.1.md) [AbstractPropertyType.1.0.0](../abstract/AbstractPropertyType.1.0.0.md)_|_object_|_optional_|_AbstractPropertyType_|_It holds the PropertyType associated with this reference property type, further defining the semantics of the value. It contains a relationship to PropertyType record and its (de-normalized) name. String or number values can represent e.g. A date or a time by referring to the respective PropertyType record id. Fragment Description: A nested object holding the relationship to a PropertyType by id (uuid) and a derived, human-readable name._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.Columns[].PropertyType.PropertyTypeID<br> &rarr; [PropertyType](../reference-data/PropertyType.1.0.0.md)|[AbstractReferencePropertyType.1.2.1](../abstract/AbstractReferencePropertyType.1.2.1.md) [AbstractPropertyType.1.0.0](../abstract/AbstractPropertyType.1.0.0.md)|string|optional|Property Type ID|The relationship to the PropertyType reference data item, typically containing an Energistics PWLS 3 uuid. For better traceability and usability the property name is to be populated in the Name property.|<code>^[\w\-\.]+:reference-data\-\-PropertyType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [PropertyType](../reference-data/PropertyType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--PropertyType:ace68d4c-7400-431d-9a33-0541b8bfc4b4:|
|data.Columns[].PropertyType.Name|[AbstractReferencePropertyType.1.2.1](../abstract/AbstractReferencePropertyType.1.2.1.md) [AbstractPropertyType.1.0.0](../abstract/AbstractPropertyType.1.0.0.md)|string|optional|Name|The name of the PropertyType, de-normalized, derived from the record referenced in PropertyTypeID.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|{"RelationshipPropertyName": "PropertyTypeID", "TargetPropertyName": "Name"}|(No natural key)|dip azimuth|
|data.Columns[].RelationshipTargetKind|[AbstractReferencePropertyType.1.2.1](../abstract/AbstractReferencePropertyType.1.2.1.md)|string|optional|Relationship Target Kind|Only populated if ValueType=="string" and the values are expected to represent record ids, e.g. to a reference-data type, then this value holds the kind (optionally without the semantic version number).|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:([0-9]+)?(\.)?([0-9]+)?(\.)?([0-9]+)?$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--UnitOfMeasure:|
|_data.Columns[].FacetIDs[]_|_[AbstractReferencePropertyType.1.2.1](../abstract/AbstractReferencePropertyType.1.2.1.md) [AbstractFacet.1.0.0](../abstract/AbstractFacet.1.0.0.md)_|_object_|_optional_|_AbstractFacet_|_Ordered array with: FacetType, FacetRole, both calling specific references  FacetType: Enumerations of the type of additional context about the nature of a property type (it may include conditions, direction, qualifiers, or statistics).   FacetRole: Additional context about the nature of a property type. The purpose of such attribute is to minimize the need to create specialized property types by mutualizing some well known qualifiers such as "maximum", "minimum" which apply to a lot of different property types. Fragment Description: A tuple FacetType, FacetRole, both calling specific references  FacetType: Enumeration of the type of additional context about the nature of a property type (it may include conditions, direction, qualifiers, or statistics).   FacetRole: Additional context about the nature of a property type. The purpose of such attribute is to minimize the need to create specialized property types by mutualizing some well known qualifiers such as "maximum", "minimum" which apply to a lot of different property types._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.Columns[].FacetIDs[].FacetTypeID<br> &rarr; [FacetType](../reference-data/FacetType.1.0.0.md)|[AbstractReferencePropertyType.1.2.1](../abstract/AbstractReferencePropertyType.1.2.1.md) [AbstractFacet.1.0.0](../abstract/AbstractFacet.1.0.0.md)|string|required|Facet Type ID|FacetType: An 'enumeration' of the type of additional context about the nature of a property type (it may include conditions, direction, qualifiers, or statistics).|<code>^[\w\-\.]+:reference-data\-\-FacetType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [FacetType](../reference-data/FacetType.1.0.0.md)|json-pointer|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Columns[].FacetIDs[].FacetRoleID<br> &rarr; [FacetRole](../reference-data/FacetRole.1.1.0.md)|[AbstractReferencePropertyType.1.2.1](../abstract/AbstractReferencePropertyType.1.2.1.md) [AbstractFacet.1.0.0](../abstract/AbstractFacet.1.0.0.md)|string|required|Facet Role ID|Additional context about the nature of a property type. The purpose of such attribute is to minimize the need to create specialized property types by mutualizing some well known qualifiers such as "maximum", "minimum" which apply to a lot of different property types.|<code>^[\w\-\.]+:reference-data\-\-FacetRole:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [FacetRole](../reference-data/FacetRole.1.1.0.md)|json-pointer|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Columns[].ColumnName|[AbstractReferencePropertyType.1.2.1](../abstract/AbstractReferencePropertyType.1.2.1.md)|string|optional|Column Name|When describing a table column, e.g., in an associated dataset, this optional property allows the association of the record column definition(s) to dataset table column(s).|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|Dip|
|data.ColumnNamesInFirstRow| |boolean|optional|Column Names In First Row|If set to true, the first data row contains the ColumnName values or labels for the purpose of checking/constraining the ColumnName in Columns[]/KeyColumns[].|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|No|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


### 5.4. Table of File.TabularData Data Properties, Section ColumnSpecifications[] and Properties following

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data.ColumnSpecifications[]_| |_object_|_optional_|_ColumnSpecification_|_The column specifications in the order they appear in the data file. ColumnSpecifications[].ColumnName is the key, which matches and links to the Columns[].ColumnName metadata. ColumnSpecifications contain format hints and absent value definitions. Fragment Description: Selection criteria to define a subset of a text file row in order to represent the row value in the table column indentified by ColumnName._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.ColumnSpecifications[].ColumnName| |string|required|Column Name|The unique name of the column as defined in the column metadata, e.g. dataset--TabularData record. ColumnName is mandatory.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.ColumnSpecifications[].ColumnFormat| |string|optional|Column Format|The fixed format code, I for integer, A for string, F for floating point numbers, followed by a n integer number describing the field length. For floating point numbers (F), the number of decimals is indicated after the decimal point, i.e., F9.2 meaning field length 9 characters including sign and 2 characters behind the decimal point. The value type is defined in the column  metadata.|<code>^F\d+.\d+$&#124;^A\d+$&#124;^I\d+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|F10.2|
|data.ColumnSpecifications[].ColumnByteCount| |integer|optional|Column Byte Count|Only used for fixed format parsing, i.e., when ColumnFormat is populated. It described the length (in bytes) of the column in the table row.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|10|
|data.ColumnSpecifications[].ColumnStartByte| |integer|optional|Column Start Byte|Only used for fixed format parsing, i.e., when ColumnFormat is populated. It defined the start byte (starting with 0) to read the table cell value from.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|10|
|data.ColumnSpecifications[].AbsentValue| |string|optional|Absent Value|The value representing an absent value or null value. For fixed format cell values this string value must be compatible with the CellFormat.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|-999.25|
|data.ColumnSeparator| |string|optional|Column Separator|If specified, a cells of a record row are separated by this character, e.g., ',' for comma separated columns. For fixed format record rows the property is left absent or the value as empty string "".|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|,|
|data.NumberOfRowsToSkip| |integer|optional|Number of Rows to skip|Sometimes the data file contains header records, which do not contain row data. NumberOfRowsToSkip avoids parsing header rows as data rows. If absent, the default value is 0.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.CommentIndicator| |string|optional|Comment Indicator|The start of a comment line, which should be skipped.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|#|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 6. Table of File.TabularData Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# File.TabularData.1.0.0 Usage (Untyped References)

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Referred to by | [AbstractWPCGroupType.1.0.0](../abstract/AbstractWPCGroupType.1.0.0.md) | Datasets[] | many (as array) | Untyped relationship |
| Referred to by | [AbstractWPCGroupType.1.0.0](../abstract/AbstractWPCGroupType.1.0.0.md) | Artefacts[].ResourceID | one | Untyped relationship |
| Referred to by | [AbstractWPCGroupType.1.1.0](../abstract/AbstractWPCGroupType.1.1.0.md) | Datasets[] | many (as array) | Untyped relationship |
| Referred to by | [AbstractWPCGroupType.1.1.0](../abstract/AbstractWPCGroupType.1.1.0.md) | Artefacts[].ResourceID | one | Untyped relationship |
| Referred to by | [AbstractWPCGroupType.1.2.0](../abstract/AbstractWPCGroupType.1.2.0.md) | Datasets[] | many (as array) | Untyped relationship |
| Referred to by | [AbstractWPCGroupType.1.2.0](../abstract/AbstractWPCGroupType.1.2.0.md) | Artefacts[].ResourceID | one | Untyped relationship |
| Referred to by | [DataQuality.1.2.0](../work-product-component/DataQuality.1.2.0.md) | EvaluatedRecordID | one | Untyped relationship |
| Referred to by | [DataQuality.1.3.0](../work-product-component/DataQuality.1.3.0.md) | EvaluatedRecordID | one | Untyped relationship |
| Referred to by | [DataQuality.2.0.0](../work-product-component/DataQuality.2.0.0.md) | EvaluatedRecordID | one | Untyped relationship |
| Referred to by | [GenericImage.1.1.0](../work-product-component/GenericImage.1.1.0.md) | AssociatedObjectID | one | Untyped relationship |
| Referred to by | [GenericImage.1.2.0](../work-product-component/GenericImage.1.2.0.md) | AssociatedObjectID | one | Untyped relationship |
| Referred to by | [PersistedCollection.1.1.0](../work-product-component/PersistedCollection.1.1.0.md) | MemberIDs[] | many (as array) | Untyped relationship |
| Referred to by | [PersistedCollection.1.2.0](../work-product-component/PersistedCollection.1.2.0.md) | MemberIDs[] | many (as array) | Untyped relationship |
| Referred to by | [SeismicAcquisitionDocuments.1.0.0](../work-product-component/SeismicAcquisitionDocuments.1.0.0.md) | HeaderDescriptionIDs[] | many (as array) | Untyped relationship |
| Referred to by | [SeismicAcquisitionDocuments.1.0.0](../work-product-component/SeismicAcquisitionDocuments.1.0.0.md) | ObserverLogIDs[] | many (as array) | Untyped relationship |
| Referred to by | [SeismicAcquisitionDocuments.1.0.0](../work-product-component/SeismicAcquisitionDocuments.1.0.0.md) | LineLogIDs[] | many (as array) | Untyped relationship |
| Referred to by | [SeismicAcquisitionDocuments.1.0.0](../work-product-component/SeismicAcquisitionDocuments.1.0.0.md) | ReceiverLogIDs[] | many (as array) | Untyped relationship |
| Referred to by | [SeismicAcquisitionDocuments.1.0.0](../work-product-component/SeismicAcquisitionDocuments.1.0.0.md) | ReceiverInformationTableIDs[] | many (as array) | Untyped relationship |
| Referred to by | [SeismicAcquisitionDocuments.1.0.0](../work-product-component/SeismicAcquisitionDocuments.1.0.0.md) | ReceiverSignatureIDs[] | many (as array) | Untyped relationship |
| Referred to by | [SeismicAcquisitionDocuments.1.0.0](../work-product-component/SeismicAcquisitionDocuments.1.0.0.md) | SeismicNavigationIDs[] | many (as array) | Untyped relationship |
| Referred to by | [SeismicAcquisitionDocuments.1.0.0](../work-product-component/SeismicAcquisitionDocuments.1.0.0.md) | SourceSignatureIDs[] | many (as array) | Untyped relationship |
| Referred to by | [SeismicAcquisitionDocuments.1.0.0](../work-product-component/SeismicAcquisitionDocuments.1.0.0.md) | SourceInformationTableIDs[] | many (as array) | Untyped relationship |
| Referred to by | [SeismicAcquisitionDocuments.1.0.0](../work-product-component/SeismicAcquisitionDocuments.1.0.0.md) | RecorderResponseIDs[] | many (as array) | Untyped relationship |
| Referred to by | [SeismicAcquisitionDocuments.1.0.0](../work-product-component/SeismicAcquisitionDocuments.1.0.0.md) | SeismicAcquisitionReport | one | Untyped relationship |
| Referred to by | [SeismicAcquisitionDocuments.1.1.0](../work-product-component/SeismicAcquisitionDocuments.1.1.0.md) | HeaderDescriptionIDs[] | many (as array) | Untyped relationship |
| Referred to by | [SeismicAcquisitionDocuments.1.1.0](../work-product-component/SeismicAcquisitionDocuments.1.1.0.md) | ObserverLogIDs[] | many (as array) | Untyped relationship |
| Referred to by | [SeismicAcquisitionDocuments.1.1.0](../work-product-component/SeismicAcquisitionDocuments.1.1.0.md) | LineLogIDs[] | many (as array) | Untyped relationship |
| Referred to by | [SeismicAcquisitionDocuments.1.1.0](../work-product-component/SeismicAcquisitionDocuments.1.1.0.md) | ReceiverLogIDs[] | many (as array) | Untyped relationship |
| Referred to by | [SeismicAcquisitionDocuments.1.1.0](../work-product-component/SeismicAcquisitionDocuments.1.1.0.md) | ReceiverInformationTableIDs[] | many (as array) | Untyped relationship |
| Referred to by | [SeismicAcquisitionDocuments.1.1.0](../work-product-component/SeismicAcquisitionDocuments.1.1.0.md) | ReceiverSignatureIDs[] | many (as array) | Untyped relationship |
| Referred to by | [SeismicAcquisitionDocuments.1.1.0](../work-product-component/SeismicAcquisitionDocuments.1.1.0.md) | SeismicNavigationIDs[] | many (as array) | Untyped relationship |
| Referred to by | [SeismicAcquisitionDocuments.1.1.0](../work-product-component/SeismicAcquisitionDocuments.1.1.0.md) | SourceSignatureIDs[] | many (as array) | Untyped relationship |
| Referred to by | [SeismicAcquisitionDocuments.1.1.0](../work-product-component/SeismicAcquisitionDocuments.1.1.0.md) | SourceInformationTableIDs[] | many (as array) | Untyped relationship |
| Referred to by | [SeismicAcquisitionDocuments.1.1.0](../work-product-component/SeismicAcquisitionDocuments.1.1.0.md) | RecorderResponseIDs[] | many (as array) | Untyped relationship |
| Referred to by | [SeismicAcquisitionDocuments.1.1.0](../work-product-component/SeismicAcquisitionDocuments.1.1.0.md) | SeismicAcquisitionReport | one | Untyped relationship |
| Referred to by | [SeismicAcquisitionDocuments.2.0.0](../work-product-component/SeismicAcquisitionDocuments.2.0.0.md) | HeaderDescriptionIDs[] | many (as array) | Untyped relationship |
| Referred to by | [SeismicAcquisitionDocuments.2.0.0](../work-product-component/SeismicAcquisitionDocuments.2.0.0.md) | ReceiverSignatureIDs[] | many (as array) | Untyped relationship |
| Referred to by | [SeismicAcquisitionDocuments.2.0.0](../work-product-component/SeismicAcquisitionDocuments.2.0.0.md) | SeismicNavigationIDs[] | many (as array) | Untyped relationship |
| Referred to by | [SeismicAcquisitionDocuments.2.0.0](../work-product-component/SeismicAcquisitionDocuments.2.0.0.md) | SourceSignatureIDs[] | many (as array) | Untyped relationship |
| Referred to by | [SeismicAcquisitionDocuments.2.0.0](../work-product-component/SeismicAcquisitionDocuments.2.0.0.md) | RecorderResponseIDs[] | many (as array) | Untyped relationship |
| Referred to by | [SeismicTraceData.1.0.0](../work-product-component/SeismicTraceData.1.0.0.md) | TraceRelationFileID | one | Untyped relationship |
| Referred to by | [SeismicTraceData.1.1.0](../work-product-component/SeismicTraceData.1.1.0.md) | TraceRelationFileID | one | Untyped relationship |
| Referred to by | [SeismicTraceData.1.2.0](../work-product-component/SeismicTraceData.1.2.0.md) | TraceRelationFileID | one | Untyped relationship |
| Referred to by | [SeismicTraceData.1.3.0](../work-product-component/SeismicTraceData.1.3.0.md) | TraceRelationFileID | one | Untyped relationship |
| Referred to by | [SeismicTraceData.1.4.0](../work-product-component/SeismicTraceData.1.4.0.md) | TraceRelationFileID | one | Untyped relationship |
| Referred to by | [SeismicTraceData.1.5.0](../work-product-component/SeismicTraceData.1.5.0.md) | TraceRelationFileID | one | Untyped relationship |
| Referred to by | [SeismicTraceData.1.5.1](../work-product-component/SeismicTraceData.1.5.1.md) | TraceRelationFileID | one | Untyped relationship |
| Referred to by | [SeismicTraceData.1.6.0](../work-product-component/SeismicTraceData.1.6.0.md) | TraceRelationFileID | one | Untyped relationship |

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
_**Copyright 2025, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._