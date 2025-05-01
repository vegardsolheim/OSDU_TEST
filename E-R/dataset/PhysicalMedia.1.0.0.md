<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# PhysicalMedia [Status: Accepted]
A dataset record representing physical (non-digital) media, for example tape reels, tape cassettes, paper hard copies, prints, which are located in some warehouse represented by a StorageFacility.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:dataset--PhysicalMedia:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M20, tag v0.23.0
* Governance Authorities: OSDU
* **Superseded by** &rarr; [`osdu:wks:dataset--PhysicalMedia:1.0.1`](PhysicalMedia.1.0.1.md)
* **Migration Guide (M23.1)** [`osdu:wks:dataset--PhysicalMedia:1.0.0` &rarr; `osdu:wks:dataset--PhysicalMedia:1.0.1`](../../Guides/MigrationGuides/M23.1/dataset--PhysicalMedia.1.0.0.md)
* Link to &rarr; Proposal workbook [PhysicalMedia.1.0.0.xlsx](../../Proposals/dataset/PhysicalMedia.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema PhysicalMedia.1.0.0.json](../../Authoring/dataset/PhysicalMedia.1.0.0.json)
* Link to &rarr; [Generated Schema PhysicalMedia.1.0.0.json](../../Generated/dataset/PhysicalMedia.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource PhysicalMedia.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/dataset/PhysicalMedia.1.0.0.json)
* Link to &rarr; [Example Record PhysicalMedia.1.0.0.json](../../Examples/dataset/PhysicalMedia.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams PhysicalMedia


## Outgoing Relationships for PhysicalMedia

<details><summary>Expand for Outgoing reference-data Relationships for included Fragments</summary>

| Outgoing reference-data Relationships for included Fragments |
|:----:|
| ![AbstractSystemProperties](../_diagrams/FragmentRelations/AbstractSystemProperties.1.0.0.png) |
| ![AbstractCommonResources](../_diagrams/FragmentRelations/AbstractCommonResources.1.0.0.png) |
| ![AbstractDataset](../_diagrams/FragmentRelations/AbstractDataset.1.0.0.png) |

</details>

![PhysicalMedia](../_diagrams/dataset/PhysicalMedia.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## PhysicalMedia Referenced by other Entities

![PhysicalMedia](../_diagrams/dataset/PhysicalMedia.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# PhysicalMedia Properties

## 1. Table of PhysicalMedia System Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:dataset\-\-PhysicalMedia:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:dataset--PhysicalMedia:4e788094-a05f-5579-81a3-de8de7d93260|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:dataset--PhysicalMedia:1.0.0|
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


## 2. Table of PhysicalMedia Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.0](../abstract/AbstractCommonResources.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 3. Table of PhysicalMedia Data Properties, Section AbstractDataset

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


## 4. Table of PhysicalMedia Data Properties, Section IndividualProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|_data.DatasetProperties_| |_object_|_required_|_Dataset Properties_|_Properties specific to physical tapes, prints, etc._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|_data.DatasetProperties.CurrentStorageLocation_|_[AbstractStorageLocation.1.0.0](../abstract/AbstractStorageLocation.1.0.0.md)_|_object_|_optional_|_AbstractStorageLocation_|_The current or last known storage location. Fragment Description: A record about the storage location of an item, e.g. a rock or fluid sample, seismic tape, where (facility), by whom (organisation), when (dates) and how (description)._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.DatasetProperties.CurrentStorageLocation.StorageLocationDescription|[AbstractStorageLocation.1.0.0](../abstract/AbstractStorageLocation.1.0.0.md)|string|optional|Storage Location Description|The name of the location where the item is stored. It can be stored in more than one location over time.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DatasetProperties.CurrentStorageLocation.StorageFacilityID<br> &rarr; [StorageFacility](../master-data/StorageFacility.1.2.0.md)|[AbstractStorageLocation.1.0.0](../abstract/AbstractStorageLocation.1.0.0.md)|string|optional|Storage Facility Id|Identifies the warehouse in which the item is stored.|<code>^[\w\-\.]+:master-data\-\-StorageFacility:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [StorageFacility](../master-data/StorageFacility.1.2.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DatasetProperties.CurrentStorageLocation.StorageOrganisationID<br> &rarr; [Organisation](../master-data/Organisation.1.2.0.md)|[AbstractStorageLocation.1.0.0](../abstract/AbstractStorageLocation.1.0.0.md)|string|optional|Storage Organisation Id|Identifies the organisation with which the item is stored.|<code>^[\w\-\.]+:master-data\-\-Organisation:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [Organisation](../master-data/Organisation.1.2.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DatasetProperties.CurrentStorageLocation.EffectiveDateTime|[AbstractStorageLocation.1.0.0](../abstract/AbstractStorageLocation.1.0.0.md)|string|optional|Effective Date Time|The date the item arrived at the storage location.|(No pattern)|date|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DatasetProperties.CurrentStorageLocation.TerminationDateTime|[AbstractStorageLocation.1.0.0](../abstract/AbstractStorageLocation.1.0.0.md)|string|optional|Termination Date Time|The date and time at which the item is  no longer stored in the given location.  If the item is still in this storage, the 'TerminationDateTime' is left absent.|(No pattern)|date|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DatasetProperties.CurrentStorageLocation.SampleIdentifier|[AbstractStorageLocation.1.0.0](../abstract/AbstractStorageLocation.1.0.0.md)|string|optional|Sample Identifier|The item (sample, tape)  identifier, for example a barcode, which identifies the item in the StorageFacility.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_data.DatasetProperties.PreviousStorageLocations[]_|_[AbstractStorageLocation.1.0.0](../abstract/AbstractStorageLocation.1.0.0.md)_|_object_|_optional_|_AbstractStorageLocation_|_The record of previous storage locations. Fragment Description: A record about the storage location of an item, e.g. a rock or fluid sample, seismic tape, where (facility), by whom (organisation), when (dates) and how (description)._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.DatasetProperties.PreviousStorageLocations[].StorageLocationDescription|[AbstractStorageLocation.1.0.0](../abstract/AbstractStorageLocation.1.0.0.md)|string|optional|Storage Location Description|The name of the location where the item is stored. It can be stored in more than one location over time.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DatasetProperties.PreviousStorageLocations[].StorageFacilityID<br> &rarr; [StorageFacility](../master-data/StorageFacility.1.2.0.md)|[AbstractStorageLocation.1.0.0](../abstract/AbstractStorageLocation.1.0.0.md)|string|optional|Storage Facility Id|Identifies the warehouse in which the item is stored.|<code>^[\w\-\.]+:master-data\-\-StorageFacility:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [StorageFacility](../master-data/StorageFacility.1.2.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DatasetProperties.PreviousStorageLocations[].StorageOrganisationID<br> &rarr; [Organisation](../master-data/Organisation.1.2.0.md)|[AbstractStorageLocation.1.0.0](../abstract/AbstractStorageLocation.1.0.0.md)|string|optional|Storage Organisation Id|Identifies the organisation with which the item is stored.|<code>^[\w\-\.]+:master-data\-\-Organisation:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [Organisation](../master-data/Organisation.1.2.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DatasetProperties.PreviousStorageLocations[].EffectiveDateTime|[AbstractStorageLocation.1.0.0](../abstract/AbstractStorageLocation.1.0.0.md)|string|optional|Effective Date Time|The date the item arrived at the storage location.|(No pattern)|date|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DatasetProperties.PreviousStorageLocations[].TerminationDateTime|[AbstractStorageLocation.1.0.0](../abstract/AbstractStorageLocation.1.0.0.md)|string|optional|Termination Date Time|The date and time at which the item is  no longer stored in the given location.  If the item is still in this storage, the 'TerminationDateTime' is left absent.|(No pattern)|date|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DatasetProperties.PreviousStorageLocations[].SampleIdentifier|[AbstractStorageLocation.1.0.0](../abstract/AbstractStorageLocation.1.0.0.md)|string|optional|Sample Identifier|The item (sample, tape)  identifier, for example a barcode, which identifies the item in the StorageFacility.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DatasetProperties.NextPhysicalMediaID<br> &rarr; [PhysicalMedia](PhysicalMedia.1.0.1.md)| |string|optional|Next Physical Media ID|In case the object (e.g., file) did not fit into a single storage medium, this relationship to another PhysicalMedia record identifies the continuation PhysicalMedia record.|<code>^[\w\-\.]+:dataset\-\-PhysicalMedia:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [PhysicalMedia](PhysicalMedia.1.0.1.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DatasetProperties.Previews[]<br> &rarr; [File.Image.JPEG](File.Image.JPEG.1.1.0.md)<br> &rarr; [File.Image.PNG](File.Image.PNG.1.1.0.md)<br> &rarr; [File.Image.TIFF](File.Image.TIFF.1.1.0.md)| |string|optional|Previews|Typically one or more pictures of, e.g., tape labels, title pages of prints/hard copies containing information, which aid the creation of minimal metadata for 'business objects'  (work-product-component records like WellLog, SeismicTraceData, Document).|<code>^[\w\-\.]+:(dataset\-\-File.Image.JPEG&#124;dataset\-\-File.Image.PNG&#124;dataset\-\-File.Image.TIFF):[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [File.Image.JPEG](File.Image.JPEG.1.1.0.md) &rarr; [File.Image.PNG](File.Image.PNG.1.1.0.md) &rarr; [File.Image.TIFF](File.Image.TIFF.1.1.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_data.DatasetProperties.NameAliases[]_|_[AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)_|_object_|_optional_|_AbstractAliasNames_|_Optional identifiers or names for this PhysicalMedia as used in the platform. Fragment Description: A list of alternative names for an object.  The preferred name is in a separate, scalar property.  It may or may not be repeated in the alias list, though a best practice is to include it if the list is present, but to omit the list if there are no other names.  Note that the abstract entity is an array so the $ref to it is a simple property reference._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_nested_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.DatasetProperties.NameAliases[].AliasName|[AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Alias Name|Alternative Name value of defined name type for an object.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DatasetProperties.NameAliases[].AliasNameTypeID<br> &rarr; [AliasNameType](../reference-data/AliasNameType.1.0.0.md)|[AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Alias Name Type Id|A classification of alias names such as by role played or type of source, such as regulatory name, regulatory code, company code, international standard name, etc.|<code>^[\w\-\.]+:reference-data\-\-AliasNameType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [AliasNameType](../reference-data/AliasNameType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DatasetProperties.NameAliases[].DefinitionOrganisationID<br> &rarr; [reference-data--StandardsOrganisation](../reference-data/StandardsOrganisation.1.0.0.md)<br> &rarr; [master-data--Organisation](../master-data/Organisation.1.2.0.md)|[AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Definition Organisation Id|The StandardsOrganisation (reference-data) or Organisation (master-data) that provided the name (the source).|<code>^[\w\-\.]+:(reference-data\-\-StandardsOrganisation&#124;master-data\-\-Organisation):[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [reference-data--StandardsOrganisation](../reference-data/StandardsOrganisation.1.0.0.md) &rarr; [master-data--Organisation](../master-data/Organisation.1.2.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DatasetProperties.NameAliases[].EffectiveDateTime|[AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Effective Date Time|The date and time when an alias name becomes effective.|(No pattern)|date-time|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DatasetProperties.NameAliases[].TerminationDateTime|[AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Termination Date Time|The data and time when an alias name is no longer in effect.|(No pattern)|date-time|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 5. Table of PhysicalMedia Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# PhysicalMedia.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Referred to by | [PhysicalMedia.1.0.1](PhysicalMedia.1.0.1.md) | DatasetProperties.NextPhysicalMediaID | one |  |

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# PhysicalMedia.1.0.0 Usage (Untyped References)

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