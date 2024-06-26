<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# SchemaFormatType
Used to describe the type of schema formats.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--SchemaFormatType:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone Initial R3, tag v0.5.0
* Governance Authorities: None
* Reference value type, governance model: OPEN
* Reference value workbook [SchemaFormatType.1.xlsx](../../ReferenceValues/Published/SchemaFormatType.1.xlsx)
* **Migration Guide (M23.1)** [`osdu:wks:reference-data--SchemaFormatType:1.0.0`](../../Guides/MigrationGuides/M23.1/reference-data--SchemaFormatType.1.0.0.md)
* Link to &rarr; [Authoring Schema SchemaFormatType.1.0.0.json](../../Authoring/reference-data/SchemaFormatType.1.0.0.json)
* Link to &rarr; [Generated Schema SchemaFormatType.1.0.0.json](../../Generated/reference-data/SchemaFormatType.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource SchemaFormatType.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/reference-data/SchemaFormatType.1.0.0.json)
* Link to &rarr; [Example Record SchemaFormatType.1.0.0.json](../../Examples/reference-data/SchemaFormatType.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams SchemaFormatType


## Outgoing Relationships for SchemaFormatType

<details><summary>Expand for Outgoing reference-data Relationships for included Fragments</summary>

| Outgoing reference-data Relationships for included Fragments |
|:----:|
| ![AbstractSystemProperties](../_diagrams/FragmentRelations/AbstractSystemProperties.1.0.0.png) |
| ![AbstractCommonResources](../_diagrams/FragmentRelations/AbstractCommonResources.1.0.0.png) |
| ![AbstractReferenceType](../_diagrams/FragmentRelations/AbstractReferenceType.1.0.0.png) |

</details>

![SchemaFormatType](../_diagrams/reference-data/SchemaFormatType.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## SchemaFormatType Referenced by other Entities

![SchemaFormatType](../_diagrams/reference-data/SchemaFormatType.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# SchemaFormatType Properties

## 1. Table of SchemaFormatType System Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:reference-data\-\-SchemaFormatType:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--SchemaFormatType:775dc314-9b08-5cab-a47e-e9e7cf975353|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--SchemaFormatType:1.0.0|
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


## 2. Table of SchemaFormatType Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.0](../abstract/AbstractCommonResources.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 3. Table of SchemaFormatType Data Properties, Section AbstractReferenceType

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


## 4. Table of SchemaFormatType Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Reference Values for SchemaFormatType

* Status: Published
* Governance: OPEN
* The table below shows all 22 values in the reference-values repository's manifest.
* Link to the full reference value manifest for &rarr; [SchemaFormatType](../../ReferenceValues/Manifests/reference-data/OPEN/SchemaFormatType.1.json).
* Link to the reference value workbook for &rarr; [SchemaFormatType.1.xlsx](../../ReferenceValues/Published/SchemaFormatType.1.xlsx).

|`id` with prefix `namespace:reference-data--SchemaFormatType:`|Code|Name|Alias|Description|NameAlias|AttributionAuthority|AttributionPublication|Source|CommitDate|AttributionRevision|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|CWLS%20LAS2|CWLS LAS2|CWLS LAS2|-|Log ASCII Standard version 2.0|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"LAS&nbsp;2"<br>&nbsp;&nbsp;}<br>]|CWLS|https://www.cwls.org/wp-content/uploads/2014/09/LAS_20_Update_Jan2014.pdf|Workbook Published/SchemaFormatType.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|2014-01-01 00:00:00|
|CWLS%20LAS3|CWLS LAS3|CWLS LAS3|-|Log ASCII Standard version 3.0|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"LAS&nbsp;3"<br>&nbsp;&nbsp;}<br>]|CWLS|https://www.cwls.org/wp-content/uploads/2014/09/LAS_3_File_Structure.pdf|Workbook Published/SchemaFormatType.1.0.0.xlsx; commit SHA 2a4694e4.|2021-08-16T07:46:09+02:00|2000-06-06 00:00:00|
|Energistics.WITSML.v1.3|Energistics.WITSML.v1.3|Energistics WITSML v1.3|-|Energistics WITSML Standard version 1.3.x for specifying and exchanging data for wells and well-related operations and objects, such as drilling, logging and mud logging|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"WITSML&nbsp;v1.3.x"<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"WITSML&nbsp;v1.3.1.1"<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"WITSML&nbsp;1.3"<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"WITSML&nbsp;1.3.1.1"<br>&nbsp;&nbsp;}<br>]|Energistics|Version 1.3.1 is deprecated and no longer published.|Workbook ReferenceValues/Published/SchemaFormatType.1.xlsx; commit SHA 960cd764.|2024-03-25T09:13:40+00:00|v1.3 2007|
|Energistics.WITSML.v1.4|Energistics.WITSML.v1.4|Energistics WITSML v1.4|-|Energistics WITSML Standard version 1.4.x for specifying and exchanging data for wells and well-related operations and objects, such as drilling, logging and mud logging|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"WITSML&nbsp;v1.4.x"<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"WITSML&nbsp;v1.4.1.1"<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"WITSML&nbsp;1.4"<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"WITSML&nbsp;1.4.1.1"<br>&nbsp;&nbsp;}<br>]|Energistics|https://energistics.org/sites/default/files/witsml_data_schema_overview.html https://publications.opengroup.org/standards/energistics-standards/v230b|Workbook ReferenceValues/Published/SchemaFormatType.1.xlsx; commit SHA 960cd764.|2024-03-25T09:13:40+00:00|v1.4 2014|
|Energistics.WITSML.v2.0|Energistics.WITSML.v2.0|Energistics WITSML v2.0|-|Energistics WITSML Standard version 2.0 for specifying and exchanging data for wells and well-related operations and objects, such as drilling, logging and mud logging|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"WITSML&nbsp;v2.0"<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"WITSML&nbsp;2.0"<br>&nbsp;&nbsp;}<br>]|Energistics|https://publications.opengroup.org/standards/energistics-standards/v230a|Workbook ReferenceValues/Published/SchemaFormatType.1.xlsx; commit SHA 960cd764.|2024-03-25T09:13:40+00:00|v2.0 2016|
|Energistics.WITSML.v2.1|Energistics.WITSML.v2.1|Energistics WITSML v2.1|-|Energistics WITSML Standard version 2.1 for specifying and exchanging data for wells and well-related operations and objects, such as drilling, logging and mud logging|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"WITSML&nbsp;v2.1"<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"WITSML&nbsp;2.1"<br>&nbsp;&nbsp;}<br>]|Energistics|https://publications.opengroup.org/standards/energistics-standards/v230|Workbook ReferenceValues/Published/SchemaFormatType.1.xlsx; commit SHA 960cd764.|2024-03-25T09:13:40+00:00|Not published yet.|
|Esri.ShapeFile|Esri.ShapeFile|Esri Shapefile|-|The format specification for Esri shape files, a vector data format for geographic information systems.|-|Esri|https://www.esri.com/content/dam/esrisites/sitecore-archive/Files/Pdfs/library/whitepapers/pdfs/shapefile.pdf|Workbook Published/SchemaFormatType.1.0.0.xlsx; commit SHA 2a4694e4.|2021-08-16T07:46:09+02:00|ESRI Shapefile Technical Description, July 1998|
|GeoJSON.FeatureCollection|GeoJSON.FeatureCollection|GeoJSON.FeatureCollection|-|The format definition for GeoJSON FeatureCollection as JSON schema for draft-07: https://geojson.org/schema/FeatureCollection.json.|-|geojson.org|https://geojson.org/schema/FeatureCollection.json|Workbook Published/SchemaFormatType.1.0.0.xlsx; commit SHA 2a4694e4.|2021-08-16T07:46:09+02:00|-|
|Image.JPEG|Image.JPEG|JPEG Image|-|The most widely used digital image format using a lossy compression method introduced by the Joint Photography Experts Group in 1992.|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"jpg"<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"JPG"<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"jpeg"<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"JPEG"<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"jif"<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"JIF"<br>&nbsp;&nbsp;}<br>]|-|http://www.jpeg.org/jpeg/|Workbook Published/SchemaFormatType.1.0.0.xlsx; commit SHA 2a4694e4.|2021-08-16T07:46:09+02:00|JPEG 1, 1994|
|Image.OGC.TIFF|Image.OGC.TIFF|OGC TIFF Image|-|The tagged image file format (TIFF), which includes embedded OGC standard metadata for the geo-reference. OGC GeoTIFF is the OSDU preferred format for GeoTIFF.|-|OGC|https://www.ogc.org/standards/geotiff|Workbook Published/SchemaFormatType.1.0.0.xlsx; commit SHA 2a4694e4.|2021-08-16T07:46:09+02:00|OGC GeoTIFF 1.1 2019-09-14|
|Image.PNG|Image.PNG|PNG Image|-|PNG, portable network graphics, is a raster-graphics file format that supports lossless data compression. PNG was developed as an improved, non-patented replacement for Graphics Interchange Format (GIF).|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"png"<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"PNG"<br>&nbsp;&nbsp;}<br>]|-|https://www.rfc-editor.org/info/rfc2083|Workbook Published/SchemaFormatType.1.0.0.xlsx; commit SHA 2a4694e4.|2021-08-16T07:46:09+02:00|PNG Version 1.0, 1997-06|
|Image.TIFF|Image.TIFF|TIFF Image|-|The format of a tagged image file (TIFF).|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"tif"<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"tiff"<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"TIF"<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"TIFF"<br>&nbsp;&nbsp;}<br>]|-|https://www.loc.gov/preservation/digital/formats/fdd/fdd000022.shtml|Workbook ReferenceValues/Published/SchemaFormatType.1.xlsx; commit SHA 960cd764.|2024-03-25T09:13:40+00:00|TIFF Revision 6.0, 1992-06-03|
|IOGP%20P1%2F11|IOGP P1/11|IOGP P1/11|-|Seismic line navigation format P1/11.|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"P1/11"<br>&nbsp;&nbsp;}<br>]|IOGP|https://www.iogp.org/bookstore/product/ogp-p111-geophysical-position-data-exchange-format/|Workbook Published/SchemaFormatType.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|2012-11-01 00:00:00|
|IOGP%20P6%2F11|IOGP P6/11|IOGP P6/11|-|Seismic bin grid exchange format.|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"P6/11"<br>&nbsp;&nbsp;}<br>]|IOGP|https://www.iogp.org/bookstore/product/ogp-p611-seismic-bin-grid-data-exchange-format/|Workbook Published/SchemaFormatType.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|2017-07-01 00:00:00|
|PDF|PDF|Portable Document Format|-|Portable Document Format (PDF), standardized as ISO 32000, is a file format developed by Adobe in 1993 to present documents, including text formatting and images, in a manner independent of application software, hardware, and operating systems.|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"PDF"<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"pdf"<br>&nbsp;&nbsp;}<br>]|Adobe|www.iso.org/standard/75839.html|Workbook Published/SchemaFormatType.1.0.0.xlsx; commit SHA 2a4694e4.|2021-08-16T07:46:09+02:00|ISO 32000-2:2020, December 2020|
|SEG-A|SEG-A|SEG-A|-|A historical field tape format developed by the Society of Exploration Geophysicists (SEG). It is an open standard.|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"SEGA"<br>&nbsp;&nbsp;}<br>]|SEG|https://library.seg.org/pb-assets/technical-standards/seg_a_b_ex-1686080980667.pdf|Workbook ReferenceValues/Published/SchemaFormatType.1.xlsx; commit SHA 960cd764.|2024-03-25T09:13:40+00:00|1967-|
|SEG-B|SEG-B|SEG-B|-|A historical field tape format developed by the Society of Exploration Geophysicists (SEG). It is an open standard.|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"SEGB"<br>&nbsp;&nbsp;}<br>]|SEG|https://library.seg.org/pb-assets/technical-standards/seg_a_b_ex-1686080980667.pdf|Workbook ReferenceValues/Published/SchemaFormatType.1.xlsx; commit SHA 960cd764.|2024-03-25T09:13:40+00:00|1967-|
|SEG-C|SEG-C|SEG-C|-|A historical field tape format developed by the Society of Exploration Geophysicists (SEG). It is an open standard.|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"SEGC"<br>&nbsp;&nbsp;}<br>]|SEG|https://library.seg.org/pb-assets/technical-standards/seg_c-1686080980790.pdf|Workbook ReferenceValues/Published/SchemaFormatType.1.xlsx; commit SHA 960cd764.|2024-03-25T09:13:40+00:00|1972-|
|SEG-D|SEG-D|SEG-D|-|A digital field tape format developed by the Society of Exploration Geophysicists (SEG). It is an open standard, and is controlled by the SEG Technical Standards Committee, a non-profit organization. The value SEG-D does not imply a specific revision of the SEG-D standard.|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"SEGD"<br>&nbsp;&nbsp;}<br>]|SEG|https://library.seg.org/seg-technical-standards|Workbook Published/SchemaFormatType.1.0.0.xlsx; commit SHA 5f5763b9.|2022-06-15T20:21:07+02:00|1975-|
|SEG-Y|SEG-Y|SEG-Y|-|The SEG-Y file format is one of several standards developed by the Society of Exploration Geophysicists (SEG) for storing geophysical data. It is an open standard, and is controlled by the SEG Technical Standards Committee, a non-profit organization. The value SEG-Y does not imply a specific revision of the SEG-Y standard.|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"SEGY"<br>&nbsp;&nbsp;}<br>]|SEG|https://library.seg.org/seg-technical-standards|Workbook Published/SchemaFormatType.1.0.0.xlsx; commit SHA 5f5763b9.|2022-06-15T20:21:07+02:00|1975-|
|UKOOA%20P1%2F84|UKOOA P1/84|UKOOA P1/84|-|Seismic line navigation format P1/84.|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"P1/84"<br>&nbsp;&nbsp;}<br>]|UKOOA|http://www.iogp.org/wp-content/uploads/2016/12/UKOOA_P184.pdf|Workbook ReferenceValues/Published/SchemaFormatType.1.xlsx; commit SHA 960cd764.|2024-03-25T09:13:40+00:00|-|
|UKOOA%20P1%2F90|UKOOA P1/90|UKOOA P1/90|-|Seismic line navigation format P1/90.|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"P1/90"<br>&nbsp;&nbsp;}<br>]|UKOOA|https://www.iogp.org/wp-content/uploads/2016/12/P1.pdf|Workbook Published/SchemaFormatType.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|1990-06-28 00:00:00|


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# SchemaFormatType.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Referred to by | [AbstractDataset.1.0.0](../abstract/AbstractDataset.1.0.0.md) | SchemaFormatTypeID | one |  |
| Referred to by | [AbstractDataset.1.0.1](../abstract/AbstractDataset.1.0.1.md) | SchemaFormatTypeID | one |  |
| Referred to by | [GenericDataset.1.0.0](../manifest/GenericDataset.1.0.0.md) | data.SchemaFormatTypeID | one |  |

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# SchemaFormatType.1.0.0 Usage (Untyped References)

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Referred to by | [AbstractReferenceValueUpgrade.1.0.0](../abstract/AbstractReferenceValueUpgrade.1.0.0.md) | LookUp.AnyReferenceDataRecordID.SupersededBy | one | Untyped relationship |
| Referred to by | [AbstractReferenceValueUpgrade.2.0.0](../abstract/AbstractReferenceValueUpgrade.2.0.0.md) | LookUp.AnyReferenceDataRecordID.SupersededBy | one | Untyped relationship |
| Referred to by | [DataQuality.1.2.0](../work-product-component/DataQuality.1.2.0.md) | EvaluatedRecordID | one | Untyped relationship |
| Referred to by | [DataQuality.1.3.0](../work-product-component/DataQuality.1.3.0.md) | EvaluatedRecordID | one | Untyped relationship |
| Referred to by | [DataQuality.2.0.0](../work-product-component/DataQuality.2.0.0.md) | EvaluatedRecordID | one | Untyped relationship |
| Referred to by | [ExternalReferenceValueMapping.1.0.0](ExternalReferenceValueMapping.1.0.0.md) | SimpleMap.ReferenceValueID | one | Untyped relationship |
| Referred to by | [ExternalReferenceValueMapping.1.0.0](ExternalReferenceValueMapping.1.0.0.md) | ComplexMappings[].ReferenceValueID | one | Untyped relationship |
| Referred to by | [ExternalReferenceValueMappingSet.1.0.0](ExternalReferenceValueMappingSet.1.0.0.md) | Mappings[].SimpleMap.ReferenceValueID | one | Untyped relationship |
| Referred to by | [ExternalReferenceValueMappingSet.1.0.0](ExternalReferenceValueMappingSet.1.0.0.md) | Mappings[].ComplexMappings[].ReferenceValueID | one | Untyped relationship |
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
_**Copyright 2022, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._