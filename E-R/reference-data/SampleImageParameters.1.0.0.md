<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# SampleImageParameters [Status: Pending]
The Image parameters for sample related images. Examples include sample image type, magnification and lighting conditions.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--SampleImageParameters:1.0.0`
* Schema status: DEVELOPMENT
* First deployed with milestone M25.4, tag v0.28.4
* Governance Authorities: OSDU
* Reference value type, governance model: OPEN
* Reference value workbook [SampleImageParameters.1.xlsx](../../ReferenceValues/Authoring/SampleImageParameters.1.xlsx)
* Link to &rarr; Proposal workbook [schema-SampleImageParameters.1.0.0.xlsx](../../Proposals/reference-data/schema-SampleImageParameters.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema SampleImageParameters.1.0.0.json](../../Authoring/reference-data/SampleImageParameters.1.0.0.json)
* Link to &rarr; [Generated Schema SampleImageParameters.1.0.0.json](../../Generated/reference-data/SampleImageParameters.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource SampleImageParameters.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/reference-data/SampleImageParameters.1.0.0.json)
* Link to &rarr; [Example Record SampleImageParameters.1.0.0.json](../../Examples/reference-data/SampleImageParameters.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams SampleImageParameters


## Outgoing Relationships for SampleImageParameters

<details><summary>Expand for Outgoing reference-data Relationships for included Fragments</summary>

| Outgoing reference-data Relationships for included Fragments |
|:----:|
| ![AbstractSystemProperties](../_diagrams/FragmentRelations/AbstractSystemProperties.1.0.0.png) |
| ![AbstractCommonResources](../_diagrams/FragmentRelations/AbstractCommonResources.1.0.0.png) |
| ![AbstractReferenceType](../_diagrams/FragmentRelations/AbstractReferenceType.1.0.0.png) |

</details>

![SampleImageParameters](../_diagrams/reference-data/SampleImageParameters.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## SampleImageParameters Referenced by other Entities

![SampleImageParameters](../_diagrams/reference-data/SampleImageParameters.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# SampleImageParameters Properties

## 1. Table of SampleImageParameters System Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:reference-data\-\-SampleImageParameters:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--SampleImageParameters:038b3981-273b-5b90-8ff3-b762690cbf9e|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--SampleImageParameters:1.0.0|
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


## 2. Table of SampleImageParameters Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.0](../abstract/AbstractCommonResources.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 3. Table of SampleImageParameters Data Properties, Section AbstractReferenceType

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)_|_object_|_optional_|_AbstractReferenceType_|_Generic reference object containing the universal properties of reference data, especially the ones commonly thought of as Types_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.Name|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Name|The name of the entity instance.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|1|(No example)|
|_data.NameAlias[]_|_[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md) [AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)_|_object_|_optional_|_AbstractAliasNames_|_Alternative names, including historical, by which this entity instance is/has been known. Fragment Description: A list of alternative names for an object.  The preferred name is in a separate, scalar property.  It may or may not be repeated in the alias list, though a best practice is to include it if the list is present, but to omit the list if there are no other names.  Note that the abstract entity is an array so the $ref to it is a simple property reference._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_nested_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.NameAlias[].AliasName|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md) [AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Alias Name|Alternative Name value of defined name type for an object.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.NameAlias[].AliasNameTypeID<br> &rarr; [AliasNameType](AliasNameType.1.0.0.md)|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md) [AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Alias Name Type Id|A classification of alias names such as by role played or type of source, such as regulatory name, regulatory code, company code, international standard name, etc.|<code>^[\w\-\.]+:reference-data\-\-AliasNameType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [AliasNameType](AliasNameType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.NameAlias[].DefinitionOrganisationID<br> &rarr; [reference-data--StandardsOrganisation](StandardsOrganisation.1.0.0.md)<br> &rarr; [master-data--Organisation](../master-data/Organisation.1.2.0.md)|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md) [AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Definition Organisation Id|The StandardsOrganisation (reference-data) or Organisation (master-data) that provided the name (the source).|<code>^[\w\-\.]+:(reference-data\-\-StandardsOrganisation&#124;master-data\-\-Organisation):[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [reference-data--StandardsOrganisation](StandardsOrganisation.1.0.0.md) &rarr; [master-data--Organisation](../master-data/Organisation.1.2.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.NameAlias[].EffectiveDateTime|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md) [AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Effective Date Time|The date and time when an alias name becomes effective.|(No pattern)|date-time|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.NameAlias[].TerminationDateTime|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md) [AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Termination Date Time|The data and time when an alias name is no longer in effect.|(No pattern)|date-time|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.ID|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|External Identifier|Native identifier from a Master Data Management System or other trusted source external to OSDU - stored here in order to allow for multi-system connection and synchronization. If used, the "Source" property should identify that source system.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.InactiveIndicator|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|boolean|optional|Inactive Indicator|By default reference values are considered as 'active'. An absent 'InactiveIndicator' property value means the reference value is in active use. When 'InactiveIndicator' is set true the reverence value is no longer in use and should no longer be offered as a choice.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Description|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Description|The text which describes a NAME TYPE in detail.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Code|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Code|The abbreviation or mnemonic for a reference type if defined. Example: WELL and WLBR.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|0|(No example)|
|data.AttributionAuthority|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Attribution Authority|Name of the authority, or organisation, which governs the entity value and from which it is sourced.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.AttributionPublication|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Attribution Publication|Name, URL, or other identifier of the publication, or repository, of the attribution source organisation from which the entity value is sourced.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.AttributionRevision|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Attribution Revision|The distinct instance of the attribution publication, by version number, sequence number, date of publication, etc., that was used for the entity value.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.CommitDate|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Commit Date|For reference values published and governed by OSDU: The date and time the record was committed into the OSDU member GitLab reference-values repository. The sole purpose of this date is to optimise the OSDU milestone upgrades. It allows the upgrade code to figure out whether or not the record must be PUT into reference value storage.|(No pattern)|date-time|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|2021-02-08T21:36:40-05:00|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 4. Table of SampleImageParameters Data Properties, Section IndividualProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.ParameterValueType| |string|optional|Parameter Value Type|The expected `ImageParameters` value type for this image parameter, for example  a numeric value, a boolean value, a string or a reference.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|Numeric&#124;Boolean&#124;String|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 5. Table of SampleImageParameters Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Reference Values for SampleImageParameters

* Status: Authoring
* Governance: OPEN
* The table below shows all 62 values in the reference-values repository's manifest.
* Link to the full reference value manifest for &rarr; [SampleImageParameters](../../ReferenceValues/Manifests/reference-data/OPEN/SampleImageParameters.1.json).
* Link to the reference value workbook for &rarr; [SampleImageParameters.1.xlsx](../../ReferenceValues/Authoring/SampleImageParameters.1.xlsx).

|`id` with prefix `namespace:reference-data--SampleImageParameters:`|Code|Name|NameAlias|Description|AttributionAuthority|ParameterValueType|Source|CommitDate|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|AcquisitionDate|AcquisitionDate|Acquisition Date|-|The date of image acquisition|OSDU|String|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA b0e160e6.|2025-02-07T06:33:11+00:00|
|AcquisitionLocation|AcquisitionLocation|Acquisition Location|-|The geographic location of image acquisition|OSDU|String|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|BitDepth|BitDepth|Bit Depth|-|The number of bits used to represent each pixel in the image (e.g., 8-bit, 16-bit, 24-bit)|OSDU|Numeric|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|CameraBinningMode|CameraBinningMode|Camera Binning Mode|-|The pixel binning mode (e.g., 1x1, 2x2)|OSDU|String|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|CameraExposureBias|CameraExposureBias|Camera Exposure Bias|-|The camera compensation for over or under-exposure|OSDU|Numeric|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|CameraExposureTime|CameraExposureTime|Camera Exposure Time|-|The exposure time of the camera in ms|OSDU|Numeric|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|CameraISOSpeed|CameraISOSpeed|Camera ISO Speed|-|The camera sensitivity to light|OSDU|Numeric|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|CameraLensAdapter|CameraLensAdapter|Camera Lens Adapter|-|The lens adapter mounted onto the camera|OSDU|String|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|CameraManufacturer|CameraManufacturer|Camera Manufacturer|-|The manufacturer of the camera|OSDU|String|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|CameraModel|CameraModel|Camera Model|-|The model of the camera|OSDU|String|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|CameraResolution|CameraResolution|Camera Resolution|-|The pixel resolution of the camera in megapixels|OSDU|Numeric|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|CompressionMethod|CompressionMethod|Compression Method|-|The method of compression (e.g., JPEG lossy or lossless)|OSDU|String|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|CompressionQuality|CompressionQuality|Compression Quality|-|The compression level ranging from 0-100%|OSDU|Numeric|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|Compression|Compression|Compression|-|A boolean indicating whether the image is compressed (TRUE) or uncompressed (FALSE)|OSDU|Boolean|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|CondenserAperture|CondenserAperture|Condenser Aperture|-|The numeric aperture of the condenser in um|OSDU|Numeric|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|ElectronBeamAcceleratingVoltage|ElectronBeamAcceleratingVoltage|Electron Beam Accelerating Voltage|-|This is the voltage at which electrons are accelerated as they travel through the electron column. Higher accelerating voltages can decrease the spot size, which is beneficial for achieving higher resolution|OSDU|Numeric|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|ElectronBeamConvergenceAngle|ElectronBeamConvergenceAngle|Electron Beam Convergence Angle|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Probe&nbsp;convergence&nbsp;angle"<br>&nbsp;&nbsp;}<br>]|The angle of the electron-beam cone affects the resolution and depth of field. A larger convergence angle can increase aberrations, which may broaden the beam. This parameter needs to be balanced with the probe diameter and current to achieve the desired image quality|OSDU|Numeric|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|ElectronBeamCurrent|ElectronBeamCurrent|Electron Beam Current|-|This is the current of the electron beam that hits the sample. Adjusting the beam current can help balance between high-resolution imaging and a high beam current for better analytical performance. This is the voltage applied to the source electrodes to generate the electron beam. Higher voltage equates to higher electron speed|OSDU|Numeric|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|ElectronBeamEnergy|ElectronBeamEnergy|Electron Beam Energy|-|Beam energy refers to the energy of the electrons within the beam as a result of the applied electron beam current voltage. The electron beam energy determines the interaction between the beam and the sample. A higher beam energy means that electrons will penetrate deeper into the sample surface.|OSDU|Numeric|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|FluorescenceEmissionWavelength|FluorescenceEmissionWavelength|Fluorescence Emission Wavelength|-|The emission wavelength of the fluorescence filter set|OSDU|Numeric|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|FluorescenceExcitationWavelength|FluorescenceExcitationWavelength|Fluorescence Excitation Wavelength|-|The excitation wavelength of the fluorescence filter set|OSDU|Numeric|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|FluorescenceFilterManufacturer|FluorescenceFilterManufacturer|Fluorescence Filter Manufacturer|-|The manufacturer of the fluorescence filter set|OSDU|String|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|FluorescenceFilterModel|FluorescenceFilterModel|Fluorescence Filter Model|-|The model/name of the fluorescence filter set|OSDU|String|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|Format|Format|Format|-|The format of the image (e.g., TIFF)|OSDU|String|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|GammaCorrection|GammaCorrection|Gamma Correction|-|A boolean indicating whether gamma correction has been applied to the pixel values (TRUE) or not (FALSE)|OSDU|Boolean|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|GammaValue|GammaValue|Gamma Value|-|The value of the gamma correction value|OSDU|Numeric|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|HorizontalResolutionUnits|HorizontalResolutionUnits|Horizontal Resolution Units|-|The units of the horizontal resolution of the image|OSDU|String|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|HorizontalResolution|HorizontalResolution|Horizontal Resolution|-|The horizontal resolution of the image|OSDU|Numeric|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|ImageAnnotations|ImageAnnotations|Image Annotations|-|A boolean indicating whether annotations are burnt into the image (TRUE) or if annotations are absent (FALSE)|OSDU|Boolean|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|ImageTileIdentifier|ImageTileIdentifier|Image Tile Identifier|-|The tile identifier|OSDU|Numeric|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|ImageTileOverlap|ImageTileOverlap|Image Tile Overlap|-|The overlap between tiles in pixels|OSDU|Numeric|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|ImageTilePosition|ImageTilePosition|Image Tile Position|-|The position of the tile in pixel coordinates|OSDU|String|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|ImageTiling|ImageTiling|Image Tiling|-|Is the image tiled (TRUE) or not (FALSE)|OSDU|Boolean|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|ImageZStackPosition|ImageZStackPosition|Image Z Stack Position|-|The position of the slice in the z stack|OSDU|Numeric|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|ImageZStackSpacing|ImageZStackSpacing|Image Z Stack Spacing|-|The spacing of each slice in the z stack in um|OSDU|Numeric|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|ImageZStack|ImageZStack|Image Z Stack|-|Boolean indicating whether the image is part of a z stack (TRUE) or not (FALSE)|OSDU|Boolean|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|LaboratoryImagingInstrumentManufacturer|LaboratoryImagingInstrumentManufacturer|Laboratory Imaging Instrument Manufacturer|-|The manufacturer of the imaging system. Not just the camera, but the whole system including detectors etc|OSDU|String|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|LaboratoryImagingInstrumentModel|LaboratoryImagingInstrumentModel|Laboratory Imaging Instrument Model|-|The model of the imaging system e.g. Axioscan|OSDU|String|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|LensApertureUnits|LensApertureUnits|Lens Aperture Units|-|The units of the lens aperture (e.g., um)|OSDU|Numeric|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|LensAperture|LensAperture|Lens Aperture|-|The lens aperture|OSDU|Numeric|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|LensDepthOfFieldUnits|LensDepthOfFieldUnits|Lens Depth Of Field Units|-|The units of the depth of field (e.g., um)|OSDU|String|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|LensDepthOfField|LensDepthOfField|Lens Depth Of Field|-|The depth of field (DOF) is the distance between the nearest and the furthest objects that are in acceptably sharp focus|OSDU|Numeric|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|LensFocalLengthUnits|LensFocalLengthUnits|Lens Focal Length Units|-|The focal length unit (e.g., mm)|OSDU|String|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|LensFocalLength|LensFocalLength|Lens Focal Length|-|The focal length of a lens is the distance from the optical center of the lens to the image plane (sensor or film) when the lens is focused at infinity.|OSDU|Numeric|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|LensMagnification|LensMagnification|Lens Magnification|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Magnification"<br>&nbsp;&nbsp;}<br>]|The magnification of the lens/objective (e.g., x5, x10) mounted on the camera|OSDU|String|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|LensModel|LensModel|Lens Model|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Objective"<br>&nbsp;&nbsp;}<br>]|The lens or objective mounted on the camera|OSDU|String|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|LensOilImmersion|LensOilImmersion|Lens Oil Immersion|-|Boolean indicating whether the image was acquired under oil immersion (TRUE) or not (FALSE)|OSDU|Boolean|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|LightSourceDuration|LightSourceDuration|Light Source Duration|-|The duration of the light source (flash mode only) in ms|OSDU|Numeric|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|LightSourceIntensity|LightSourceIntensity|Light Source Intensity|-|The relative intensity of the light source ranging from 0-100%|OSDU|Numeric|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|LightSourceManufacturer|LightSourceManufacturer|Light Source Manufacturer|-|The manufacturer of the light source|OSDU|String|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|LightSourceModel|LightSourceModel|Light Source Model|-|The light source model|OSDU|String|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|LightSourceMode|LightSourceMode|Light Source Mode|-|Traditional or flash mode|OSDU|String|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|LightSourceType|LightSourceType|Light Source Type|-|The type of lamp (e.g., LED or mercury arc lamp)|OSDU|String|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|PixelHeight|PixelHeight|Pixel Height|-|The height of the image in pixels|OSDU|Numeric|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|PixelWidth|PixelWidth|Pixel Width|-|The width of the image in pixels|OSDU|Numeric|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|PolarisationAngle|PolarisationAngle|Polarisation Angle|-|The angle of the plane polarised light (0-180°) or cross polarised light (0-90°)|OSDU|Numeric|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|ScaleBar|ScaleBar|Scale Bar|-|Presence of a scale bar in the image|OSDU|Boolean|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|Size|Size|Size|-|The size of the image in MB|OSDU|Numeric|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|VerticalResolutionUnits|VerticalResolutionUnits|Vertical Resolution Units|-|The units of the vertical resolution of the image|OSDU|String|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|VerticalResolution|VerticalResolution|Vertical Resolution|-|The vertical resolution of the image|OSDU|Numeric|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|VoxelResolution|VoxelResolution|Voxel Resolution|-|The detail within a 3D image, determined by the size of the voxel|OSDU|Numeric|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|
|XRayAngularOffset|XRayAngularOffset|X-Ray Angular Offset|-|The angle between the two x-ray sources|OSDU|Numeric|Workbook ReferenceValues/Authoring/SampleImageParameters.1.xlsx; commit SHA d6290cb1.|2025-02-07T02:04:36+00:00|


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# SampleImageParameters.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Referred to by | [SampleImage.1.1.0](../work-product-component/SampleImage.1.1.0.md) | ImageParameters[].ImageParameterType | one |  |

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# SampleImageParameters.1.0.0 Usage (Untyped References)

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Referred to by | [AbstractReferenceValueUpgrade.1.0.0](../abstract/AbstractReferenceValueUpgrade.1.0.0.md) | LookUp.AnyReferenceDataRecordID.SupersededBy | one | Untyped relationship |
| Referred to by | [AbstractReferenceValueUpgrade.2.0.0](../abstract/AbstractReferenceValueUpgrade.2.0.0.md) | LookUp.AnyReferenceDataRecordID.SupersededBy | one | Untyped relationship |
| Referred to by | [DataQuality.1.2.0](../work-product-component/DataQuality.1.2.0.md) | EvaluatedRecordID | one | Untyped relationship |
| Referred to by | [DataQuality.1.3.0](../work-product-component/DataQuality.1.3.0.md) | EvaluatedRecordID | one | Untyped relationship |
| Referred to by | [DataQuality.2.0.0](../work-product-component/DataQuality.2.0.0.md) | EvaluatedRecordID | one | Untyped relationship |
| Referred to by | [ExternalReferenceValueMapping.1.0.0](ExternalReferenceValueMapping.1.0.0.md) | SimpleMap.ReferenceValueID | one | Untyped relationship |
| Referred to by | [ExternalReferenceValueMapping.1.0.0](ExternalReferenceValueMapping.1.0.0.md) | ComplexMappings[].ReferenceValueID | one | Untyped relationship |
| Referred to by | [GenericImage.1.0.0](../work-product-component/GenericImage.1.0.0.md) | AssociatedObjectID | one | Untyped relationship |
| Referred to by | [GenericImage.1.1.0](../work-product-component/GenericImage.1.1.0.md) | AssociatedObjectID | one | Untyped relationship |
| Referred to by | [GenericImage.1.2.0](../work-product-component/GenericImage.1.2.0.md) | AssociatedObjectID | one | Untyped relationship |
| Referred to by | [GeoReferencedImage.1.0.0](../work-product-component/GeoReferencedImage.1.0.0.md) | AssociatedObjectID | one | Untyped relationship |
| Referred to by | [PersistedCollection.1.0.0](../work-product-component/PersistedCollection.1.0.0.md) | MemberIDs[] | many (as array) | Untyped relationship |
| Referred to by | [PersistedCollection.1.1.0](../work-product-component/PersistedCollection.1.1.0.md) | MemberIDs[] | many (as array) | Untyped relationship |
| Referred to by | [PersistedCollection.1.2.0](../work-product-component/PersistedCollection.1.2.0.md) | MemberIDs[] | many (as array) | Untyped relationship |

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