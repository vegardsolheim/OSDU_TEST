<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# FluidAdditiveName [Status: Accepted]
Any additive added to any fluid defined as part of the cement job.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--FluidAdditiveName:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M20, tag v0.23.0
* Governance Authorities: OSDU
* Reference value type, governance model: LOCAL
* Reference value workbook [FluidAdditiveName.1.xlsx](../../ReferenceValues/Published/FluidAdditiveName.1.xlsx)
* Link to &rarr; Proposal workbook [schema-FluidAdditiveName.1.0.0.xlsx](../../Proposals/reference-data/schema-FluidAdditiveName.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema FluidAdditiveName.1.0.0.json](../../Authoring/reference-data/FluidAdditiveName.1.0.0.json)
* Link to &rarr; [Generated Schema FluidAdditiveName.1.0.0.json](../../Generated/reference-data/FluidAdditiveName.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource FluidAdditiveName.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/reference-data/FluidAdditiveName.1.0.0.json)
* Link to &rarr; [Example Record FluidAdditiveName.1.0.0.json](../../Examples/reference-data/FluidAdditiveName.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams FluidAdditiveName


## Outgoing Relationships for FluidAdditiveName

<details><summary>Expand for Outgoing reference-data Relationships for included Fragments</summary>

| Outgoing reference-data Relationships for included Fragments |
|:----:|
| ![AbstractSystemProperties](../_diagrams/FragmentRelations/AbstractSystemProperties.1.0.0.png) |
| ![AbstractCommonResources](../_diagrams/FragmentRelations/AbstractCommonResources.1.0.0.png) |
| ![AbstractReferenceType](../_diagrams/FragmentRelations/AbstractReferenceType.1.0.0.png) |

</details>

![FluidAdditiveName](../_diagrams/reference-data/FluidAdditiveName.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## FluidAdditiveName Referenced by other Entities

![FluidAdditiveName](../_diagrams/reference-data/FluidAdditiveName.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# FluidAdditiveName Properties

## 1. Table of FluidAdditiveName System Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:reference-data\-\-FluidAdditiveName:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--FluidAdditiveName:181deb1c-d6b9-5037-8fa8-f309dcfce475|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--FluidAdditiveName:1.0.0|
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


## 2. Table of FluidAdditiveName Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.0](../abstract/AbstractCommonResources.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 3. Table of FluidAdditiveName Data Properties, Section AbstractReferenceType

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


## 4. Table of FluidAdditiveName Data Properties, Section IndividualProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.AdditiveTypeID<br> &rarr; [AdditiveType](AdditiveType.1.0.1.md)| |string|optional|Additive Type ID|The relationship to the AdditiveType for this fluid additive type.|<code>^[\w\-\.]+:reference-data\-\-AdditiveType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [AdditiveType](AdditiveType.1.0.1.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.AdditiveRoleID<br> &rarr; [AdditiveRole](AdditiveRole.1.0.0.md)| |string|optional|Additive Role ID|The relationship to the AdditiveRole for this fluid additive type.|<code>^[\w\-\.]+:reference-data\-\-AdditiveRole:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [AdditiveRole](AdditiveRole.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.VendorOrganisationID<br> &rarr; [StandardsOrganisation](StandardsOrganisation.1.0.0.md)| |string|optional|Vendor Organisation ID|The relationship to the vendor organisation as StandardsOrganisation|<code>^[\w\-\.]+:reference-data\-\-StandardsOrganisation:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [StandardsOrganisation](StandardsOrganisation.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 5. Table of FluidAdditiveName Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Reference Values for FluidAdditiveName

* Status: Published
* Governance: LOCAL
* The table below **is truncated** and shows only 100 of total 589 values in the reference-values repository's manifest.
* Link to the full reference value manifest for &rarr; [FluidAdditiveName](../../ReferenceValues/Manifests/reference-data/LOCAL/FluidAdditiveName.1.json).
* Link to the reference value workbook for &rarr; [FluidAdditiveName.1.xlsx](../../ReferenceValues/Published/FluidAdditiveName.1.xlsx).

|`id` with prefix `namespace:reference-data--FluidAdditiveName:`|Code|Name|Alias|Description|AdditiveRoleID|AdditiveTypeID|Source|CommitDate|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|A-3L|A-3L|A-3L|-|A-3L|AdditiveRole:Energizer:|AdditiveType:Alcohol:|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|A-5|A-5|A-5|-|A-5|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|A-7F|A-7F|A-7F|-|A-7F|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|A-7L|A-7L|A-7L|-|A-7L|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|A-7P|A-7P|A-7P|-|A-7P|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|A-7|A-7|A-7|-|A-7|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|A-9|A-9|A-9|-|A-9|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|AEF-100|AEF-100|AEF-100|-|AEF-100|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|AFA-2|AFA-2|AFA-2|-|AFA-2|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|AFA-4s|AFA-4s|AFA-4s|-|AFA-4s|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|AFA-6|AFA-6|AFA-6|-|AFA-6|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|Air-out|Air-out|Air-out|-|Air-out|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|Anhib%20II|Anhib II|Anhib II|-|Halliburton Anhib II|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|ASA-301L|ASA-301L|ASA-301L|-|BJ ASA-301L|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|ASA-301|ASA-301|ASA-301|-|BJ ASA-301|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|ASA-500|ASA-500|ASA-500|-|BJ ASA-500|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|ASM|ASM|ASM|-|ASM|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|Attapulgite|Attapulgite|Attapulgite|-|Attapulgite|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|B018|B018|B018|-|B018|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|B038|B038|B038|-|B038|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|B064|B064|B064|-|B064|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|B078|B078|B078|-|B078|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|B115|B115|B115|-|B115|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|B119|B119|B119|-|B119|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|B138|B138|B138|-|B138|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|B165|B165|B165|-|B165|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|B167|B167|B167|-|B167|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|B174|B174|B174|-|B174|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|B316|B316|B316|-|B316|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|B323|B323|B323|-|B323|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|B411|B411|B411|-|B411|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|BA-100S|BA-100S|BA-100S|-|BA-100S|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|BA-10A|BA-10A|BA-10A|-|BA-10A|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|BA-10L|BA-10L|BA-10L|-|BA-10L|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|BA-10|BA-10|BA-10|-|BA-10|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|BA-11|BA-11|BA-11|-|BA-11|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|BA-29|BA-29|BA-29|-|BA-29|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|BA-45LN|BA-45LN|BA-45LN|-|BA-45LN|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|BA-45LS|BA-45LS|BA-45LS|-|BA-45LS|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|BA-46L|BA-46L|BA-46L|-|BA-46L|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|BA-46|BA-46|BA-46|-|BA-46|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|BA-56HT|BA-56HT|BA-56HT|-|BA-56HT|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|BA-56|BA-56|BA-56|-|BA-56|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|BA-58LS|BA-58LS|BA-58LS|-|BA-58LS|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|BA-58L|BA-58L|BA-58L|-|BA-58L|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|BA-58|BA-58|BA-58|-|BA-58|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|BA-59L|BA-59L|BA-59L|-|BA-59L|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|BA-59|BA-59|BA-59|-|BA-59|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|BA-61|BA-61|BA-61|-|BA-61|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|BA-86L|BA-86L|BA-86L|-|BA-86L|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|BA-90|BA-90|BA-90|-|BA-90|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|BA-91|BA-91|BA-91|-|BA-91|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|BA-92|BA-92|BA-92|-|BA-92|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|BA-9L|BA-9L|BA-9L|-|BA-9L|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|Baracarb%20150|Baracarb 150|Baracarb 150|-|Baracarb 150|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|Baracarb%20600|Baracarb 600|Baracarb 600|-|Baracarb 600|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|BARITE%2041|BARITE 41|BARITE 41|-|BARITE 41|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|Barite|Barite|Barite|-|Barite|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|BDF-391|BDF-391|BDF-391|-|BDF-391|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|BE-9|BE-9|BE-9|-|Halliburton BE-9|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|Bentonite|Bentonite|Bentonite|-|Bentonite|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|BJ%202000|BJ 2000|BJ 2000|-|BJ 2000|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|BJ%20Blue|BJ Blue|BJ Blue|-|BJ Blue|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|BJ%20Check%20Flo-SS|BJ Check Flo-SS|BJ Check Flo-SS|-|BJ Check Flo-SS|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|BJ%20Fiber|BJ Fiber|BJ Fiber|-|BJ Fiber|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|BJ%20Thixo|BJ Thixo|BJ Thixo|-|BJ Thixo|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|BJ%20Ultra|BJ Ultra|BJ Ultra|-|BJ Ultra|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|Borax|Borax|Borax|-|Borax|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|CAHT-1|CAHT-1|CAHT-1|-|CAHT-1|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|Cal%20Chloride-Dry|Cal Chloride-Dry|Cal Chloride-Dry|-|Cal Chloride-Dry|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|Cal%20Chloride-Liquid|Cal Chloride-Liquid|Cal Chloride-Liquid|-|Cal Chloride-Liquid|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|Cal-Seal%2060|Cal-Seal 60|Cal-Seal 60|-|Halliburton Cal-Seal 60|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|Calcium%20Carbonate|Calcium Carbonate|Calcium Carbonate|-|Calcium Carbonate|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|CD-18|CD-18|CD-18|-|CD-18|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|CD-31GL|CD-31GL|CD-31GL|-|CD-31GL|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|CD-31LS|CD-31LS|CD-31LS|-|CD-31LS|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|CD-31L|CD-31L|CD-31L|-|CD-31L|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|CD-31|CD-31|CD-31|-|CD-31|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|CD-32L|CD-32L|CD-32L|-|CD-32L|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|CD-32|CD-32|CD-32|-|CD-32|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|CD-33L|CD-33L|CD-33L|-|CD-33L|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|CD-33|CD-33|CD-33|-|CD-33|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|CD-34L|CD-34L|CD-34L|-|CD-34L|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|CD-35L|CD-35L|CD-35L|-|CD-35L|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|CD-Ultra|CD-Ultra|CD-Ultra|-|CD-Ultra|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|CDF-4P|CDF-4P|CDF-4P|-|CDF-4P|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|Cello-Flake|Cello-Flake|Cello-Flake|-|Cello-Flake|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|CF-22|CF-22|CF-22|-|CF-22|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|CFA-S|CFA-S|CFA-S|-|CFA-S|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|CFL-20|CFL-20|CFL-20|-|CFL-20|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|CFL-395|CFL-395|CFL-395|-|CFL-395|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|CFL-9|CFL-9|CFL-9|-|CFL-9|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|CFR-12|CFR-12|CFR-12|-|CFR-12|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|CFR-2L|CFR-2L|CFR-2L|-|Halliburton CFR-2L|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|CFR-2|CFR-2|CFR-2|-|Halliburton CFR-2|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|CFR-3L|CFR-3L|CFR-3L|-|Halliburton CFR-3L|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|CFR-3|CFR-3|CFR-3|-|Halliburton CFR-3|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|CFR-4|CFR-4|CFR-4|-|Halliburton CFR-4|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|CFR-6|CFR-6|CFR-6|-|Halliburton CFR-6|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|CFR-8L|CFR-8L|CFR-8L|-|Halliburton CFR-8L|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|
|CFR-8|CFR-8|CFR-8|-|Halliburton CFR-8|-|-|Workbook ReferenceValues/Published/FluidAdditiveName.1.0.0.xlsx; commit SHA 25233390.|2023-08-16T23:07:39+00:00|

**_This reference value type contains more than 100 entries and is therefore truncated. See the reference-values repository for the complete list._**


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# FluidAdditiveName.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Referred to by | [CementJob.1.0.0](../work-product-component/CementJob.1.0.0.md) | CementStages[].CementingFluid[].CementAdditives[].AdditiveNameID | one |  |
| Referred to by | [CementJob.1.1.0](../work-product-component/CementJob.1.1.0.md) | CementStages[].CementingFluid[].CementAdditives[].AdditiveNameID | one |  |
| Referred to by | [CementJob.1.2.0](../work-product-component/CementJob.1.2.0.md) | CementStages[].CementingFluid[].CementAdditives[].AdditiveNameID | one |  |

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# FluidAdditiveName.1.0.0 Usage (Untyped References)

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
_**Copyright 2023, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._