<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# SaturateGCMSCompounds [Status: Accepted]
Saturates are saturated hydrocarbons, which means they contain only single bonds between carbon atoms and are saturated with hydrogen atoms. These compounds are also known as alkanes or paraffins and have the general formula CnH2n+2.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--SaturateGCMSCompounds:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M25.4, tag v0.28.4
* Governance Authorities: OSDU
* Reference value type, governance model: OPEN
* Reference value workbook [SaturateGCMSCompounds.1.xlsx](../../ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx)
* Link to &rarr; Proposal workbook [schema-SaturateGCMSCompounds.1.0.0.xlsx](../../Proposals/reference-data/schema-SaturateGCMSCompounds.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema SaturateGCMSCompounds.1.0.0.json](../../Authoring/reference-data/SaturateGCMSCompounds.1.0.0.json)
* Link to &rarr; [Generated Schema SaturateGCMSCompounds.1.0.0.json](../../Generated/reference-data/SaturateGCMSCompounds.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource SaturateGCMSCompounds.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/reference-data/SaturateGCMSCompounds.1.0.0.json)
* Link to &rarr; [Example Record SaturateGCMSCompounds.1.0.0.json](../../Examples/reference-data/SaturateGCMSCompounds.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams SaturateGCMSCompounds


## Outgoing Relationships for SaturateGCMSCompounds

<details><summary>Expand for Outgoing reference-data Relationships for included Fragments</summary>

| Outgoing reference-data Relationships for included Fragments |
|:----:|
| ![AbstractSystemProperties](../_diagrams/FragmentRelations/AbstractSystemProperties.1.0.0.png) |
| ![AbstractCommonResources](../_diagrams/FragmentRelations/AbstractCommonResources.1.0.1.png) |
| ![AbstractReferenceType](../_diagrams/FragmentRelations/AbstractReferenceType.1.0.0.png) |

</details>

![SaturateGCMSCompounds](../_diagrams/reference-data/SaturateGCMSCompounds.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## SaturateGCMSCompounds Referenced by other Entities

![SaturateGCMSCompounds](../_diagrams/reference-data/SaturateGCMSCompounds.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# SaturateGCMSCompounds Properties

## 1. Table of SaturateGCMSCompounds System Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:reference-data\-\-SaturateGCMSCompounds:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--SaturateGCMSCompounds:b67ebb22-f8d1-54ef-8e9c-703d73933a55|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--SaturateGCMSCompounds:1.0.0|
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


## 2. Table of SaturateGCMSCompounds Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.1](../abstract/AbstractCommonResources.1.0.1.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 3. Table of SaturateGCMSCompounds Data Properties, Section AbstractReferenceType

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


## 4. Table of SaturateGCMSCompounds Data Properties, Section IndividualProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 5. Table of SaturateGCMSCompounds Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Reference Values for SaturateGCMSCompounds

* Status: Published
* Governance: OPEN
* The table below **is truncated** and shows only 100 of total 307 values in the reference-values repository's manifest.
* Link to the full reference value manifest for &rarr; [SaturateGCMSCompounds](../../ReferenceValues/Manifests/reference-data/OPEN/SaturateGCMSCompounds.1.json).
* Link to the reference value workbook for &rarr; [SaturateGCMSCompounds.1.xlsx](../../ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx).

|`id` with prefix `namespace:reference-data--SaturateGCMSCompounds:`|Code|Name|NameAlias|Description|ID|Source|CommitDate|
|-----|-----|-----|-----|-----|-----|-----|-----|
|b_carotane_125|b_carotane_125|beta-carotane (m/z 125)|-|beta-carotane (m/z 125)|b_carotane_125|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|bl_177|bl_177|C28 bisnorlupane (m/z 177)|-|C28 bisnorlupane (m/z 177)|bl_177|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|b|b|C28 17a(H)18a(H)21b(H)-28,30-bisnorhopane (m/z 191)|-|C28 17a(H)18a(H)21b(H)-28,30-bisnorhopane (m/z 191)|b|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|c24delup|c24delup|des-A-lupane (m/z 191)|-|des-A-lupane (m/z 191)|c24delup|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|c24deurs|c24deurs|C24 Des-A-Ursane (m/z 191)|-|C24 Des-A-Ursane (m/z 191)|c24deurs|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|c25tet|c25tet|C25 Tetracyclic Terpane (m/z 191)|-|C25 Tetracyclic Terpane (m/z 191)|c25tet|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|c30y|c30y|C30 Pentacyclic Terpane (m/z 191)|-|C30 Pentacyclic Terpane (m/z 191)|c30y|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|chol5b|chol5b|5-beta cholane standard (m/z 125)|-|5-beta cholane standard (m/z 125)|chol5b|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|d30_x|d30_x|C30 17a(H)-diahopane (m/z 191)|-|C30 17a(H)-diahopane (m/z 191)|d30_x|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|d31r|d31r|C31 17a(H)-diahopane 22R (m/z 191)|-|C31 17a(H)-diahopane 22R (m/z 191)|d31r|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|d31s|d31s|C31 17a(H)-diahopane 22S (m/z 191)|-|C31 17a(H)-diahopane 22S (m/z 191)|d31s|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dh28_177|dh28_177|C28 demethylated hopane, 17a(H),21b(H)-25,30-Bisnorhopane (m/z 177)|-|C28 demethylated hopane, 17a(H),21b(H)-25,30-Bisnorhopane (m/z 177)|dh28_177|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dh28_191|dh28_191|C28 demethylated hopane, 17a(H),21b(H)-25,30-Bisnorhopane (m/z 191)|-|C28 demethylated hopane, 17a(H),21b(H)-25,30-Bisnorhopane (m/z 191)|dh28_191|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dh29_177|dh29_177|C29 17a(H)21b(H)-25-norhopane (m/z 177)|-|C29 17a(H)21b(H)-25-norhopane (m/z 177)|dh29_177|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dh29_191|dh29_191|C29 17a(H)21b(H)-25-norhopane (m/z 191)|-|C29 17a(H)21b(H)-25-norhopane (m/z 191)|dh29_191|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dh29_217|dh29_217|C29 17a(H)21b(H)-25-norhopane (m/z 217)|-|C29 17a(H)21b(H)-25-norhopane (m/z 217)|dh29_217|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dia21ba_217|dia21ba_217|C21 ba-Diapregnane. 5a(H),13b(H),17a(H)-Diapregnane (m/z 217)|-|C21 ba-Diapregnane. 5a(H),13b(H),17a(H)-Diapregnane (m/z 217)|dia21ba_217|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dia22ba_217|dia22ba_217|C22 ba-Diasterane. 5a(H),13b(H),17a(H)-Homodiapregnane (m/z 217)|-|C22 ba-Diasterane. 5a(H),13b(H),17a(H)-Homodiapregnane (m/z 217)|dia22ba_217|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|gcar|gcar|I3-Carotane (m/z 125)|-|I3-Carotane (m/z 125)|gcar|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|g|g|C30 gammacerane (m/z 191)|-|C30 gammacerane (m/z 191)|g|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|h27_a|h27_a|C27 Trisnorhopane, 17a-25,28,30-Trisnorhopane (m/z 191)|-|C27 Trisnorhopane, 17a-25,28,30-Trisnorhopane (m/z 191)|h27_a|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|h27_b|h27_b|C27 Trisnorhopane, 17b-22,29,30-Trisnorhopane (m/z 191)|-|C27 Trisnorhopane, 17b-22,29,30-Trisnorhopane (m/z 191)|h27_b|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|h27m|h27m|C27 17a(H)-22,29,30-Trisnorhopane (Tm) (m/z 191)|-|C27 17a(H)-22,29,30-Trisnorhopane (Tm) (m/z 191)|h27m|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|h27s|h27s|C27 18a(H)-22,29,30-trisnorneohopane (Ts) (m/z 191)|-|C27 18a(H)-22,29,30-trisnorneohopane (Ts) (m/z 191)|h27s|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|h28aab|h28aab|C28-Bisnorhopane, C28-Dinorhopane, 17a,18a,21b-28,30-Bisnorhopane (m/z 191)|-|C28-Bisnorhopane, C28-Dinorhopane, 17a,18a,21b-28,30-Bisnorhopane (m/z 191)|h28aab|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|h28baa|h28baa|C28-Bisnorhopane, C28-Dinorhopane, 17b,18a,21a-28,30-Bisnorhopane (m/z 191)|-|C28-Bisnorhopane, C28-Dinorhopane, 17b,18a,21a-28,30-Bisnorhopane (m/z 191)|h28baa|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|h29ts|h29ts|C29 18a(H)-30-norneohopane (m/z 191)|-|C29 18a(H)-30-norneohopane (m/z 191)|h29ts|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|h29|h29|C29 17a(H)21b(H)-30-norhopane (m/z 191)|-|C29 17a(H)21b(H)-30-norhopane (m/z 191)|h29|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|h30ts|h30ts|C30 Ts 18a(H)-norneohopane (m/z 191)|-|C30 Ts 18a(H)-norneohopane (m/z 191)|h30ts|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|h30|h30|C30 17a(H)21b(H)-30-hopane (m/z 191)|-|C30 17a(H)21b(H)-30-hopane (m/z 191)|h30|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|h31r|h31r|C31 17a(H)21b(H)-3,31-homohopane 22R (m/z 191)|-|C31 17a(H)21b(H)-3,31-homohopane 22R (m/z 191)|h31r|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|h31s|h31s|C31 17a(H)21b(H)-3,31-homohopane 22S (m/z 191)|-|C31 17a(H)21b(H)-3,31-homohopane 22S (m/z 191)|h31s|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|h31|h31|C31 17a(H)21b(H)-3,31-homohopane 22S and 22R (m/z 191) (if not resolved into two peaks)|-|C31 17a(H)21b(H)-3,31-homohopane 22S and 22R (m/z 191) (if not resolved into two peaks)|h31|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|h32r|h32r|C32 17a(H)21b(H)-3,31-bishomohopane 22R (m/z 191)|-|C32 17a(H)21b(H)-3,31-bishomohopane 22R (m/z 191)|h32r|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|h32s|h32s|C32 17a(H)21b(H)-3,31-bishomohopane 22S (m/z 191)|-|C32 17a(H)21b(H)-3,31-bishomohopane 22S (m/z 191)|h32s|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|h32|h32|C32 17a(H)21b(H)-3,31-bishomohopane 22S and 22R (m/z 191) (if not resolved into two peaks)|-|C32 17a(H)21b(H)-3,31-bishomohopane 22S and 22R (m/z 191) (if not resolved into two peaks)|h32|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|h33r|h33r|C33 17a(H)21b(H)-3,31-trishomohopane 22R (m/z 191)|-|C33 17a(H)21b(H)-3,31-trishomohopane 22R (m/z 191)|h33r|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|h33s_tr35r|h33s_tr35r|Coelution: C33S Trishomohopane + C35R Tricyclic Terpane (m/z 191)|-|Coelution: C33S Trishomohopane + C35R Tricyclic Terpane (m/z 191)|h33s_tr35r|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|h33s|h33s|C33 17a(H)21b(H)-3,31-trishomohopane 22S (m/z 191)|-|C33 17a(H)21b(H)-3,31-trishomohopane 22S (m/z 191)|h33s|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|h33|h33|C33 17a(H)21b(H)-3,31-trishomohopane 22S and 22R (m/z 191) (if not resolved into two peaks)|-|C33 17a(H)21b(H)-3,31-trishomohopane 22S and 22R (m/z 191) (if not resolved into two peaks)|h33|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|h34r|h34r|C34 17a(H)21b(H)-3,31-tetrakishomohopane 22R (m/z 191)|-|C34 17a(H)21b(H)-3,31-tetrakishomohopane 22R (m/z 191)|h34r|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|h34s|h34s|C34 17a(H)21b(H)-3,31-tetrakishomohopane 22S (m/z 191)|-|C34 17a(H)21b(H)-3,31-tetrakishomohopane 22S (m/z 191)|h34s|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|h34|h34|C34 17a(H)21b(H)-3,31-tetrakishomohopane 22S and 22R (m/z 191) (if not resolved into two peaks)|-|C34 17a(H)21b(H)-3,31-tetrakishomohopane 22S and 22R (m/z 191) (if not resolved into two peaks)|h34|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|h35r|h35r|C35 17a(H)21b(H)-3,31-pentakishomohopane 22R (m/z 191)|-|C35 17a(H)21b(H)-3,31-pentakishomohopane 22R (m/z 191)|h35r|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|h35s|h35s|C35 17a(H)21b(H)-3,31-pentakishomohopane 22S (m/z 191)|-|C35 17a(H)21b(H)-3,31-pentakishomohopane 22S (m/z 191)|h35s|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|h35|h35|C35 17a(H)21b(H)-3,31-pentakishomohopane 22S and 22R (m/z 191) (if not resolved into two peaks)|-|C35 17a(H)21b(H)-3,31-pentakishomohopane 22S and 22R (m/z 191) (if not resolved into two peaks)|h35|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|l28|l28|C28 Bisnorlupane, 23,28-Bisnorlupane (m/z 191)|-|C28 Bisnorlupane, 23,28-Bisnorlupane (m/z 191)|l28|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|lupane|lupane|C30 Lupane (m/z 191)|-|C30 Lupane (m/z 191)|lupane|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|m29|m29|C29 17b(H)21a(H)-30-normoretane (m/z 191)|-|C29 17b(H)21a(H)-30-normoretane (m/z 191)|m29|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|m30|m30|C30 17b(H)21a(H)-30-moretane (m/z 191)|-|C30 17b(H)21a(H)-30-moretane (m/z 191)|m30|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|m31r|m31r|C31 R Moretane (m/z 191)|-|C31 R Moretane (m/z 191)|m31r|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|m31s|m31s|C31 S Moretane (m/z 191)|-|C31 S Moretane (m/z 191)|m31s|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|m31|m31|C31ba - 17b(H),21a(H)-homohopane (m/z 191)|-|C31ba - 17b(H),21a(H)-homohopane (m/z 191)|m31|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|nor30hh|nor30hh|C30 Norhomohopane. 17a(H)-Nor-30-Homohopane (m/z 191)|-|C30 Norhomohopane. 17a(H)-Nor-30-Homohopane (m/z 191)|nor30hh|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|ola|ola|C30 Oleanane, 18a-Oleanane (m/z 191)|-|C30 Oleanane, 18a-Oleanane (m/z 191)|ola|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|olb|olb|C30 Oleanane, 18b-Oleanane (m/z 191)|-|C30 Oleanane, 18b-Oleanane (m/z 191)|olb|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|o|o|Coelution of C30 oleananes: C30 18a+18b Oleanane (m/z 191)|-|Coelution of C30 oleananes: C30 18a+18b Oleanane (m/z 191)|o|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|p20_123|p20_123|Pimarane (m/z 123)|-|Pimarane (m/z 123)|p20_123|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|p20_191|p20_191|Iso-Pimarane (m/z 191)|-|Iso-Pimarane (m/z 191)|p20_191|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|s21_217|s21_217|Coelution C21 pregnanes aa + bb (m/z 217)|-|Coelution C21 pregnanes aa + bb (m/z 217)|s21_217|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|s21aa_217|s21aa_217|C21aa - C21-pregnane (m/z 217)|-|C21aa - C21-pregnane (m/z 217)|s21aa_217|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|s21ab_217|s21ab_217|C21bb - C21-pregnane (m/z 217)|-|C21bb - C21-pregnane (m/z 217)|s21ab_217|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|s22aa_217|s22aa_217|C22aa - C22-pregnane (m/z 217)|-|C22aa - C22-pregnane (m/z 217)|s22aa_217|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|s22bb_217|s22bb_217|C22bb - C22-pregnane (m/z 217)|-|C22bb - C22-pregnane (m/z 217)|s22bb_217|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|t19|t19|C19 tricyclic terpane (m/z 191)|-|C19 tricyclic terpane (m/z 191)|t19|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|t20|t20|C20 tricyclic terpane (m/z 191)|-|C20 tricyclic terpane (m/z 191)|t20|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|t21|t21|C21 tricyclic terpane (m/z 191)|-|C21 tricyclic terpane (m/z 191)|t21|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|t22|t22|C22 tricyclic terpane (m/z 191)|-|C22 tricyclic terpane (m/z 191)|t22|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|t23|t23|C23 tricyclic terpane (m/z 191)|-|C23 tricyclic terpane (m/z 191)|t23|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|t24o|t24o|C24 1b(H)-des-A-oleanane (m/z 191)|-|C24 1b(H)-des-A-oleanane (m/z 191)|t24o|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|t24|t24|C24 tricyclic terpane (m/z 191)|-|C24 tricyclic terpane (m/z 191)|t24|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|t25_1|t25_1|C25 tricyclic terpane (peak 1)(m/z 191)|-|C25 tricyclic terpane (peak 1)(m/z 191)|t25_1|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|t25_2|t25_2|C25 tricyclic terpane (peak 2)(m/z 191)|-|C25 tricyclic terpane (peak 2)(m/z 191)|t25_2|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|t25|t25|C25 tricyclic terpane (m/z 191) (if not resolved into two peaks)|-|C25 tricyclic terpane (m/z 191) (if not resolved into two peaks)|t25|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|t26_1|t26_1|C26 tricyclic terpane (peak 1) (m/z 191)|-|C26 tricyclic terpane (peak 1) (m/z 191)|t26_1|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|t26_2|t26_2|C26 tricyclic terpane (peak 2) (m/z 191)|-|C26 tricyclic terpane (peak 2) (m/z 191)|t26_2|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|t26|t26|C26 tricyclic terpane (m/z 191) (if not resolved into two peaks)|-|C26 tricyclic terpane (m/z 191) (if not resolved into two peaks)|t26|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|t28_1|t28_1|C28 tricyclic terpane (peak 1) (m/z 191)|-|C28 tricyclic terpane (peak 1) (m/z 191)|t28_1|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|t28_2|t28_2|C28 tricyclic terpane (peak 2) (m/z 191)|-|C28 tricyclic terpane (peak 2) (m/z 191)|t28_2|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|t28|t28|C28 tricyclic terpane (m/z 191) (if not resolved into two peaks)|-|C28 tricyclic terpane (m/z 191) (if not resolved into two peaks)|t28|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|t29_1|t29_1|C29 tricyclic terpane (peak 1) (m/z 191)|-|C29 tricyclic terpane (peak 1) (m/z 191)|t29_1|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|t29_2|t29_2|C29 tricyclic terpane (peak 2) (m/z 191)|-|C29 tricyclic terpane (peak 2) (m/z 191)|t29_2|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|t29|t29|C29 tricyclic terpane (m/z 191) (if not resolved into two peaks)|-|C29 tricyclic terpane (m/z 191) (if not resolved into two peaks)|t29|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|t30_1|t30_1|C30 tricyclic terpane (peak 1) (m/z 191)|-|C30 tricyclic terpane (peak 1) (m/z 191)|t30_1|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|t30_2|t30_2|C30 tricyclic terpane (peak 2) (m/z 191)|-|C30 tricyclic terpane (peak 2) (m/z 191)|t30_2|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|t30|t30|C30 tricyclic terpane (m/z 191) (if not resolved into two peaks)|-|C30 tricyclic terpane (m/z 191) (if not resolved into two peaks)|t30|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|t31r|t31r|C31 tricyclic terpane (peak 2) (m/z 191)|-|C31 tricyclic terpane (peak 2) (m/z 191)|t31r|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|t31s|t31s|C31 tricyclic terpane (peak 1) (m/z 191)|-|C31 tricyclic terpane (peak 1) (m/z 191)|t31s|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|t33r|t33r|C33R Tricyclic Terpane (m/z 191)|-|C33R Tricyclic Terpane (m/z 191)|t33r|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|t33s|t33s|C33S Tricyclic Terpane (m/z 191)|-|C33S Tricyclic Terpane (m/z 191)|t33s|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|t34r|t34r|C34R Tricyclic Terpane (m/z 191)|-|C34R Tricyclic Terpane (m/z 191)|t34r|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|t34s|t34s|C34S Tricyclic Terpane (m/z 191)|-|C34S Tricyclic Terpane (m/z 191)|t34s|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|t35r|t35r|C35R Tricyclic Terpane (m/z 191)|-|C35R Tricyclic Terpane (m/z 191)|t35r|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|t35s|t35s|C35S Tricyclic Terpane (m/z 191)|-|C35S Tricyclic Terpane (m/z 191)|t35s|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|t36r|t36r|C36R Tricyclic Terpane (m/z 191)|-|C36R Tricyclic Terpane (m/z 191)|t36r|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|t36s|t36s|C36S Tricyclic Terpane (m/z 191)|-|C36S Tricyclic Terpane (m/z 191)|t36s|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|t_177|t_177|C27 17a(H)18a(H)21b(H)-25,28,30-trisnorhopane (m/z 177)|-|C27 17a(H)18a(H)21b(H)-25,28,30-trisnorhopane (m/z 177)|t_177|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|tarax|tarax|C30 Taraxerane (m/z 191)|-|C30 Taraxerane (m/z 191)|tarax|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|tet24|tet24|C24 tetracyclic terpane (m/z 191)|-|C24 tetracyclic terpane (m/z 191)|tet24|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|tet26|tet26|C26 Tetracyclic Terpane (m/z 191)|-|C26 Tetracyclic Terpane (m/z 191)|tet26|Workbook ReferenceValues/Published/SaturateGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|

**_This reference value type contains more than 100 entries and is therefore truncated. See the reference-values repository for the complete list._**


# SaturateGCMSCompounds.1.0.0 DDMS Coverage

| DDMS<br>(Domain Data Management Service) | Content Type Name<br>(If empty, the kind is only used by reference) |
|---|---|
| DDMS: [Rock and Fluid Sample (RAFS) DDMS](https://community.opengroup.org/osdu/platform/domain-data-mgmt-services/rock-and-fluid-sample/rafs-ddms-services/-/blob/main/README.md), Version: v0.28<br>Description: _The data footprint declared by the RAFS DDMS as capability._ |  |

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# SaturateGCMSCompounds.1.0.0 Usage (Untyped References)

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Referred to by | [AbstractReferenceValueUpgrade.1.0.0](../abstract/AbstractReferenceValueUpgrade.1.0.0.md) | LookUp.AnyReferenceDataRecordID.SupersededBy | one | Untyped relationship |
| Referred to by | [AbstractReferenceValueUpgrade.2.0.0](../abstract/AbstractReferenceValueUpgrade.2.0.0.md) | LookUp.AnyReferenceDataRecordID.SupersededBy | one | Untyped relationship |
| Referred to by | [AdditionalSpatialLocations.1.0.0](../work-product-component/AdditionalSpatialLocations.1.0.0.md) | AugmentedRecordID | one | Untyped relationship |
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