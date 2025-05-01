<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# FileCollection.Bluware.OpenVDS [Status: Accepted]
The dataset representation for optimized seismic access using the OpenVDS (Open Volume Data Store) framework.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:dataset--FileCollection.Bluware.OpenVDS:1.1.0`
* Schema status: PUBLISHED
* First deployed with milestone M19, tag v0.22.0
* Governance Authorities: Bluware
* Supported formats: `OVDS`
* **Superseded by** &rarr; [`osdu:wks:dataset--FileCollection.Bluware.OpenVDS:1.2.0`](FileCollection.Bluware.OpenVDS.1.2.0.md)
* **Migration Guide (M23.1)** [`osdu:wks:dataset--FileCollection.Bluware.OpenVDS:1.1.0` &rarr; `osdu:wks:dataset--FileCollection.Bluware.OpenVDS:1.2.0`](../../Guides/MigrationGuides/M23.1/dataset--FileCollection.Bluware.OpenVDS.1.1.0.md)
* **Migration Guide (M19)** [`osdu:wks:dataset--FileCollection.Bluware.OpenVDS:1.0.0` &rarr; `osdu:wks:dataset--FileCollection.Bluware.OpenVDS:1.1.0`](../../Guides/MigrationGuides/M19/dataset--FileCollection.Bluware.OpenVDS.1.0.0.md)
* Link to &rarr; Proposal workbook [FileCollection.Bluware.OpenVDS.1.1.0.xlsx](../../Proposals/dataset/FileCollection.Bluware.OpenVDS.1.1.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema FileCollection.Bluware.OpenVDS.1.1.0.json](../../Authoring/dataset/FileCollection.Bluware.OpenVDS.1.1.0.json)
* Link to &rarr; [Generated Schema FileCollection.Bluware.OpenVDS.1.1.0.json](../../Generated/dataset/FileCollection.Bluware.OpenVDS.1.1.0.json)
* Link to &rarr; [Community Schema Registration Resource FileCollection.Bluware.OpenVDS.1.1.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/dataset/FileCollection.Bluware.OpenVDS.1.1.0.json)
* Link to &rarr; [Example Record FileCollection.Bluware.OpenVDS.1.1.0.json](../../Examples/dataset/FileCollection.Bluware.OpenVDS.1.1.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams FileCollection.Bluware.OpenVDS


## Outgoing Relationships for FileCollection.Bluware.OpenVDS

<details><summary>Expand for Outgoing reference-data Relationships for included Fragments</summary>

| Outgoing reference-data Relationships for included Fragments |
|:----:|
| ![AbstractSystemProperties](../_diagrams/FragmentRelations/AbstractSystemProperties.1.0.0.png) |
| ![AbstractCommonResources](../_diagrams/FragmentRelations/AbstractCommonResources.1.0.0.png) |
| ![AbstractDataset](../_diagrams/FragmentRelations/AbstractDataset.1.0.0.png) |
| ![AbstractFileCollection](../_diagrams/FragmentRelations/AbstractFileCollection.1.0.0.png) |

</details>

![FileCollection.Bluware.OpenVDS](../_diagrams/dataset/FileCollection.Bluware.OpenVDS.1.1.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## FileCollection.Bluware.OpenVDS Referenced by other Entities

![FileCollection.Bluware.OpenVDS](../_diagrams/dataset/FileCollection.Bluware.OpenVDS.1.1.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# FileCollection.Bluware.OpenVDS Properties

## 1. Table of FileCollection.Bluware.OpenVDS System Properties (Version 1.1.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:dataset\-\-FileCollection.Bluware.OpenVDS:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:dataset--FileCollection.Bluware.OpenVDS:db7e8d3e-4a3f-5007-aa82-a5cf427fb8b4|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:dataset--FileCollection.Bluware.OpenVDS:1.1.0|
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


## 2. Table of FileCollection.Bluware.OpenVDS Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.0](../abstract/AbstractCommonResources.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 3. Table of FileCollection.Bluware.OpenVDS Data Properties, Section AbstractDataset

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractDataset.1.0.0](../abstract/AbstractDataset.1.0.0.md)_|_object_|_optional_|_AbstractDataset_|_Schema fragment holding properties common for all datasets._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.Name|[AbstractDataset.1.0.0](../abstract/AbstractDataset.1.0.0.md)|string|optional|Name|An optional name of the dataset, e.g. a user friendly file or file collection name.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|Dataset X221/15|
|data.Description|[AbstractDataset.1.0.0](../abstract/AbstractDataset.1.0.0.md)|string|optional|Description|An optional, textual description of the dataset.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|As originally delivered by ACME.com.|
|data.TotalSize|[AbstractDataset.1.0.0](../abstract/AbstractDataset.1.0.0.md)|string|optional|Total Size|Total size of the dataset in bytes; for files it is the same as declared in FileSourceInfo.FileSize or the sum of all individual files. Implemented as string. The value must be convertible to a long integer (sizes can become very large).|<code>^[0-9]+$</code>|integer|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|13245217273|
|data.EncodingFormatTypeID<br> &rarr; [EncodingFormatType](../reference-data/EncodingFormatType.1.0.0.md)|[AbstractDataset.1.0.0](../abstract/AbstractDataset.1.0.0.md)|string|optional|Encoding Format Type ID|EncodingFormatType ID reference value relationship. It can be a mime-type or media-type.|<code>^[\w\-\.]+:reference-data\-\-EncodingFormatType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [EncodingFormatType](../reference-data/EncodingFormatType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--EncodingFormatType:text%2Fcsv:|
|data.SchemaFormatTypeID<br> &rarr; [SchemaFormatType](../reference-data/SchemaFormatType.1.0.0.md)|[AbstractDataset.1.0.0](../abstract/AbstractDataset.1.0.0.md)|string|optional|Schema Format Type ID|Relationship to the SchemaFormatType reference value.|<code>^[\w\-\.]+:reference-data\-\-SchemaFormatType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [SchemaFormatType](../reference-data/SchemaFormatType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--SchemaFormatType:CWLS%20LAS3:|
|data.Endian|[AbstractDataset.1.0.0](../abstract/AbstractDataset.1.0.0.md)|enum string|optional|Endian|Endianness of binary value.  Enumeration: "BIG", "LITTLE".  If absent, applications will need to interpret from context indicators.|<code>BIG&#124;LITTLE</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|BIG|
|_data.DatasetProperties_|_[AbstractDataset.1.0.0](../abstract/AbstractDataset.1.0.0.md)_|_object_|_required_|_Dataset Properties_|_Placeholder for a specialization._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_{}_|
|data.DatasetProperties|[AbstractDataset.1.0.0](../abstract/AbstractDataset.1.0.0.md)|object|required|Dataset Properties|Placeholder for a specialization.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|{}|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 4. Table of FileCollection.Bluware.OpenVDS Data Properties, Section AbstractFileCollection

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractFileCollection.1.0.0](../abstract/AbstractFileCollection.1.0.0.md)_|_object_|_optional_|_AbstractFileCollection_|_The schema fragment representing file collections._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|_data.DatasetProperties_|_[AbstractFileCollection.1.0.0](../abstract/AbstractFileCollection.1.0.0.md)_|_object_|_required_|_Dataset Properties_|_The dataset properties for a file collection._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.DatasetProperties.FileCollectionPath|[AbstractFileCollection.1.0.0](../abstract/AbstractFileCollection.1.0.0.md)|string|required|File Collection Path|The mandatory path to the file collection. A FileCollectionPath should represent folder level access to a set of files.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|s3://default_bucket/opendes/data/vds-dataset/|
|data.DatasetProperties.IndexFilePath|[AbstractFileCollection.1.0.0](../abstract/AbstractFileCollection.1.0.0.md)|string|optional|Index File Path|An optional path to an index file.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|s3://default_bucket/opendes/data/vds-dataset/vds-dataset.index|
|_data.DatasetProperties.FileSourceInfos[]_|_[AbstractFileCollection.1.0.0](../abstract/AbstractFileCollection.1.0.0.md) [AbstractFileSourceInfo.1.0.0](../abstract/AbstractFileSourceInfo.1.0.0.md)_|_object_|_optional_|_AbstractFileSourceInfo_|_Array of file collection members as FileSourceInfo. Fragment Description: A schema fragment to describe file source information._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.DatasetProperties.FileSourceInfos[].FileSource|[AbstractFileCollection.1.0.0](../abstract/AbstractFileCollection.1.0.0.md) [AbstractFileSourceInfo.1.0.0](../abstract/AbstractFileSourceInfo.1.0.0.md)|string|required|File Source|The location of the file. It can be a relative path. The actual access is provided via the File Service. When used in context of a FileCollection (dataset--FileCollection*) FileSource is a relative path from the FileCollectionPath. It can be used by consumers to pull an individual file if they so choose by concatenating the FileCollectionPath with the FileSource. This property is required.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|s3://default_bucket/r1/data/provided/documents/1000.witsml|
|data.DatasetProperties.FileSourceInfos[].PreloadFilePath|[AbstractFileCollection.1.0.0](../abstract/AbstractFileCollection.1.0.0.md) [AbstractFileSourceInfo.1.0.0](../abstract/AbstractFileSourceInfo.1.0.0.md)|string|optional|Preload File Path|File system path to the data file as it existed before loading to the data platform.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|s3://staging-area/r7/raw-data/provided/documents/1000.witsml|
|data.DatasetProperties.FileSourceInfos[].PreloadFileCreateUser|[AbstractFileCollection.1.0.0](../abstract/AbstractFileCollection.1.0.0.md) [AbstractFileSourceInfo.1.0.0](../abstract/AbstractFileSourceInfo.1.0.0.md)|string|optional|Preload File Create User|Optional user name or reference, who created the file prior to up-loading to the platform.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|somebody@acme.org|
|data.DatasetProperties.FileSourceInfos[].PreloadFileCreateDate|[AbstractFileCollection.1.0.0](../abstract/AbstractFileCollection.1.0.0.md) [AbstractFileSourceInfo.1.0.0](../abstract/AbstractFileSourceInfo.1.0.0.md)|string|optional|Preload File Create Date|Optional create date and time of the file prior to up-loading to the platform.|(No pattern)|date-time|DateTime|(No indexing hint)|(Not derived)|(No natural key)|2019-12-16T11:46:20.163Z|
|data.DatasetProperties.FileSourceInfos[].PreloadFileModifyUser|[AbstractFileCollection.1.0.0](../abstract/AbstractFileCollection.1.0.0.md) [AbstractFileSourceInfo.1.0.0](../abstract/AbstractFileSourceInfo.1.0.0.md)|string|optional|Preload File Modify User|Optional user name or reference, who last modified the file prior to up-loading to the platform.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|somebody.else@acme.org|
|data.DatasetProperties.FileSourceInfos[].PreloadFileModifyDate|[AbstractFileCollection.1.0.0](../abstract/AbstractFileCollection.1.0.0.md) [AbstractFileSourceInfo.1.0.0](../abstract/AbstractFileSourceInfo.1.0.0.md)|string|optional|Preload File Modify Date|Optional last modified date and time of the file prior to up-loading to the platform.|(No pattern)|date-time|DateTime|(No indexing hint)|(Not derived)|(No natural key)|2019-12-20T17:20:05.356Z|
|data.DatasetProperties.FileSourceInfos[].Name|[AbstractFileCollection.1.0.0](../abstract/AbstractFileCollection.1.0.0.md) [AbstractFileSourceInfo.1.0.0](../abstract/AbstractFileSourceInfo.1.0.0.md)|string|optional|Name|Optional, user-friendly file name.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|1000.witsml|
|data.DatasetProperties.FileSourceInfos[].FileSize|[AbstractFileCollection.1.0.0](../abstract/AbstractFileCollection.1.0.0.md) [AbstractFileSourceInfo.1.0.0](../abstract/AbstractFileSourceInfo.1.0.0.md)|string|optional|File Size|Length of file in bytes. Implemented as string. The value must be convertible to a long integer (sizes can become very large).|<code>^[0-9]+$</code>|integer|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|95463|
|data.DatasetProperties.FileSourceInfos[].EncodingFormatTypeID<br> &rarr; [EncodingFormatType](../reference-data/EncodingFormatType.1.0.0.md)|[AbstractFileCollection.1.0.0](../abstract/AbstractFileCollection.1.0.0.md) [AbstractFileSourceInfo.1.0.0](../abstract/AbstractFileSourceInfo.1.0.0.md)|string|optional|Encoding Format Type ID|Only used in FileCollection where the EncodingFormatType differs from data DatasetDefault specified in data.EncodingFormatTypeID: the media type specification for this dataset.|<code>^[\w\-\.]+:reference-data\-\-EncodingFormatType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [EncodingFormatType](../reference-data/EncodingFormatType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--EncodingFormatType:application%2Fgeo%2Bjson:|
|data.DatasetProperties.FileSourceInfos[].Checksum|[AbstractFileCollection.1.0.0](../abstract/AbstractFileCollection.1.0.0.md) [AbstractFileSourceInfo.1.0.0](../abstract/AbstractFileSourceInfo.1.0.0.md)|string|optional|Checksum|Checksum of file bytes - a hexadecimal number with even number of bytes.|<code>^([0-9a-fA-F]{2})+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|d41d8cd98f00b204e9800998ecf8427e|
|data.DatasetProperties.FileSourceInfos[].ChecksumAlgorithm|[AbstractFileCollection.1.0.0](../abstract/AbstractFileCollection.1.0.0.md) [AbstractFileSourceInfo.1.0.0](../abstract/AbstractFileSourceInfo.1.0.0.md)|string|optional|Checksum Algorithm|The name of the checksum algorithm e.g. MD5, SHA-256.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|SHA-256|
|data.DatasetProperties.Checksum|[AbstractFileCollection.1.0.0](../abstract/AbstractFileCollection.1.0.0.md)|string|optional|MD5 Checksum|MD5 checksum of file bytes - a 32 byte hexadecimal number.|<code>^[0-9a-fA-F]{32}</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|d41d8cd98f00b204e9800998ecf8427e|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 5. Table of FileCollection.Bluware.OpenVDS Data Properties, Section IndividualProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|_data.Compression_|_[AbstractCompressionInfo.1.1.0](../abstract/AbstractCompressionInfo.1.1.0.md)_|_object_|_optional_|_AbstractCompressionInfo_|_Optional compression information. Fragment Description: A schema fragment containing information about the compression applied. This is typically included for types supporting compression in the dataset group-type._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.Compression.LossyCompressionIndicator|[AbstractCompressionInfo.1.1.0](../abstract/AbstractCompressionInfo.1.1.0.md)|boolean|optional|Lossy Compression Indicator|Boolean that warns that an imperfect compression algorithm has been applied to the bulk binary data.  Details of the compression method need to be discovered from the format properties and file access methods.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Compression.CompressionMethodTypeID<br> &rarr; [CompressionMethodType](../reference-data/CompressionMethodType.1.0.1.md)|[AbstractCompressionInfo.1.1.0](../abstract/AbstractCompressionInfo.1.1.0.md)|string|optional|Compression Method Type Id|Name of a compression algorithm applied to the data as stored.|<code>^[\w\-\.]+:reference-data\-\-CompressionMethodType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [CompressionMethodType](../reference-data/CompressionMethodType.1.0.1.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Compression.CompressionLevel|[AbstractCompressionInfo.1.1.0](../abstract/AbstractCompressionInfo.1.1.0.md)|number|optional|Compression Level|Number indicating degree of fidelity present in bulk data resulting from compression.  Meaning of number depends on algorithm.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Compression.CompressedByteCount|[AbstractCompressionInfo.1.1.0](../abstract/AbstractCompressionInfo.1.1.0.md)|string|optional|Compressed Byte Count|The byte count of the dataset in its compressed state. The value type is string, but it must be convertible to a long integer.|<code>^[0-9]+$</code>|integer|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|13378823127|
|data.Compression.UncompressedByteCount|[AbstractCompressionInfo.1.1.0](../abstract/AbstractCompressionInfo.1.1.0.md)|string|optional|Uncompressed Byte Count|The byte count of the dataset prior to compression. The value type is string, but it must be convertible to a long integer.|<code>^[0-9]+$</code>|integer|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|15032385536|
|_data.Precision_|_[AbstractSeismicPrecision.1.0.0](../abstract/AbstractSeismicPrecision.1.0.0.md)_|_object_|_optional_|_AbstractSeismicPrecision_|_The numeric precision of the dataset. Fragment Description: A structure describing the numeric precision of a seismic dataset._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.Precision.WordFormat<br> &rarr; [WordFormatType](../reference-data/WordFormatType.1.0.0.md)|[AbstractSeismicPrecision.1.0.0](../abstract/AbstractSeismicPrecision.1.0.0.md)|string|optional|Word Format|Relationship to a reference value record for binary data types, such as INT, UINT, FLOAT, IBM_FLOAT, ASCII, EBCDIC.|<code>^[\w\-\.]+:reference-data\-\-WordFormatType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [WordFormatType](../reference-data/WordFormatType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--WordFormatType:INT:|
|data.Precision.WordWidth|[AbstractSeismicPrecision.1.0.0](../abstract/AbstractSeismicPrecision.1.0.0.md)|integer|optional|Word Width|Size of the word in bytes.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|4|
|data.ImportTimeStamp| |string|optional|Import Time Stamp|The time in ISO-8601 format when the data was imported to VDS.|(No pattern)|date-time|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|2020-12-16T11:52:24.477Z|
|data.CreationTime| |string|optional|Creation Time|Time of creation of the VDS in ISO8601 format.|(No pattern)|date-time|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|2020-12-03T16:28:58.302114|
|data.ObjectStoreVersion| |string|optional|Object Store Version|Version number of the VDS object store format specification implemented by the application that created the VDS.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|1.0|
|data.CreatorApplication| |string|optional|Creator Application|The name of the application, which created the dataset.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|HueVDSUploader|
|data.CreatorApplicationVersion| |string|optional|Creator Application Version|The version of the application, which created the dataset.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|2.0.3|
|data.DataFormatVersion| |string|optional|Data Format Version|The format version used to create the dataset.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|1.0|
|data.Prefix| |string|optional|Prefix|Object store path prefix (part of URL).|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.ObjectID| |string|optional|Object ID|The ID of the HueSpace VDS object that created the data (if applicable).|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|736E0CAF48FDD66|
|data.PersistentID| |string|optional|Persistent ID|Object store ID (part of URL).|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|ST0202R08_PZ_PSDM_FULL_OFFSET_DEPTH|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 6. Table of FileCollection.Bluware.OpenVDS Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# FileCollection.Bluware.OpenVDS.1.1.0 Usage (Untyped References)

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
| Referred to by | [SeismicAcquisitionDocuments.2.0.0](../work-product-component/SeismicAcquisitionDocuments.2.0.0.md) | ObserverLogIDs[] | many (as array) | Untyped relationship |
| Referred to by | [SeismicAcquisitionDocuments.2.0.0](../work-product-component/SeismicAcquisitionDocuments.2.0.0.md) | LineLogIDs[] | many (as array) | Untyped relationship |
| Referred to by | [SeismicAcquisitionDocuments.2.0.0](../work-product-component/SeismicAcquisitionDocuments.2.0.0.md) | ReceiverLogIDs[] | many (as array) | Untyped relationship |
| Referred to by | [SeismicAcquisitionDocuments.2.0.0](../work-product-component/SeismicAcquisitionDocuments.2.0.0.md) | ReceiverInformationTableIDs[] | many (as array) | Untyped relationship |
| Referred to by | [SeismicAcquisitionDocuments.2.0.0](../work-product-component/SeismicAcquisitionDocuments.2.0.0.md) | ReceiverSignatureIDs[] | many (as array) | Untyped relationship |
| Referred to by | [SeismicAcquisitionDocuments.2.0.0](../work-product-component/SeismicAcquisitionDocuments.2.0.0.md) | SeismicNavigationIDs[] | many (as array) | Untyped relationship |
| Referred to by | [SeismicAcquisitionDocuments.2.0.0](../work-product-component/SeismicAcquisitionDocuments.2.0.0.md) | SourceSignatureIDs[] | many (as array) | Untyped relationship |
| Referred to by | [SeismicAcquisitionDocuments.2.0.0](../work-product-component/SeismicAcquisitionDocuments.2.0.0.md) | SourceInformationTableIDs[] | many (as array) | Untyped relationship |
| Referred to by | [SeismicAcquisitionDocuments.2.0.0](../work-product-component/SeismicAcquisitionDocuments.2.0.0.md) | RecorderResponseIDs[] | many (as array) | Untyped relationship |
| Referred to by | [SeismicAcquisitionDocuments.2.0.0](../work-product-component/SeismicAcquisitionDocuments.2.0.0.md) | SeismicAcquisitionReport | one | Untyped relationship |
| Referred to by | [SeismicTraceData.1.0.0](../work-product-component/SeismicTraceData.1.0.0.md) | TraceRelationFileID | one | Untyped relationship |
| Referred to by | [SeismicTraceData.1.1.0](../work-product-component/SeismicTraceData.1.1.0.md) | TraceRelationFileID | one | Untyped relationship |
| Referred to by | [SeismicTraceData.1.2.0](../work-product-component/SeismicTraceData.1.2.0.md) | TraceRelationFileID | one | Untyped relationship |
| Referred to by | [SeismicTraceData.1.3.0](../work-product-component/SeismicTraceData.1.3.0.md) | TraceRelationFileID | one | Untyped relationship |
| Referred to by | [SeismicTraceData.1.4.0](../work-product-component/SeismicTraceData.1.4.0.md) | TraceRelationFileID | one | Untyped relationship |
| Referred to by | [SeismicTraceData.1.5.0](../work-product-component/SeismicTraceData.1.5.0.md) | TraceRelationFileID | one | Untyped relationship |
| Referred to by | [SeismicTraceData.1.5.1](../work-product-component/SeismicTraceData.1.5.1.md) | TraceRelationFileID | one | Untyped relationship |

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
_**Copyright 2023, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._