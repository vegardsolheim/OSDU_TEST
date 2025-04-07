<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# GCMSMSCompounds [Status: Accepted]
Chemical compounds identified through the GCMSMS method of fluid analysis.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--GCMSMSCompounds:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M25.4, tag v0.28.4
* Governance Authorities: OSDU
* Reference value type, governance model: OPEN
* Reference value workbook [GCMSMSCompounds.1.xlsx](../../ReferenceValues/Published/GCMSMSCompounds.1.xlsx)
* Link to &rarr; Proposal workbook [schema-GCMSMSCompounds.1.0.0.xlsx](../../Proposals/reference-data/schema-GCMSMSCompounds.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema GCMSMSCompounds.1.0.0.json](../../Authoring/reference-data/GCMSMSCompounds.1.0.0.json)
* Link to &rarr; [Generated Schema GCMSMSCompounds.1.0.0.json](../../Generated/reference-data/GCMSMSCompounds.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource GCMSMSCompounds.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/reference-data/GCMSMSCompounds.1.0.0.json)
* Link to &rarr; [Example Record GCMSMSCompounds.1.0.0.json](../../Examples/reference-data/GCMSMSCompounds.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams GCMSMSCompounds


## Outgoing Relationships for GCMSMSCompounds

<details><summary>Expand for Outgoing reference-data Relationships for included Fragments</summary>

| Outgoing reference-data Relationships for included Fragments |
|:----:|
| ![AbstractSystemProperties](../_diagrams/FragmentRelations/AbstractSystemProperties.1.0.0.png) |
| ![AbstractCommonResources](../_diagrams/FragmentRelations/AbstractCommonResources.1.0.1.png) |
| ![AbstractReferenceType](../_diagrams/FragmentRelations/AbstractReferenceType.1.0.0.png) |

</details>

![GCMSMSCompounds](../_diagrams/reference-data/GCMSMSCompounds.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## GCMSMSCompounds Referenced by other Entities

![GCMSMSCompounds](../_diagrams/reference-data/GCMSMSCompounds.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# GCMSMSCompounds Properties

## 1. Table of GCMSMSCompounds System Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:reference-data\-\-GCMSMSCompounds:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--GCMSMSCompounds:36cad2da-4be0-564f-a111-252faec28f5b|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--GCMSMSCompounds:1.0.0|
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


## 2. Table of GCMSMSCompounds Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.1](../abstract/AbstractCommonResources.1.0.1.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 3. Table of GCMSMSCompounds Data Properties, Section AbstractReferenceType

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


## 4. Table of GCMSMSCompounds Data Properties, Section IndividualProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 5. Table of GCMSMSCompounds Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Reference Values for GCMSMSCompounds

* Status: Published
* Governance: OPEN
* The table below **is truncated** and shows only 100 of total 249 values in the reference-values repository's manifest.
* Link to the full reference value manifest for &rarr; [GCMSMSCompounds](../../ReferenceValues/Manifests/reference-data/OPEN/GCMSMSCompounds.1.json).
* Link to the reference value workbook for &rarr; [GCMSMSCompounds.1.xlsx](../../ReferenceValues/Published/GCMSMSCompounds.1.xlsx).

|`id` with prefix `namespace:reference-data--GCMSMSCompounds:`|Code|Name|NameAlias|Description|ID|Source|CommitDate|
|-----|-----|-----|-----|-----|-----|-----|-----|
|abietane|abietane|abietane|-|abietane|abietane|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|beyerane|beyerane|beyerane|-|beyerane|beyerane|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|bicad_r|bicad_r|bicad r|-|Bicadinane R. trans,trans,trans|bicad_r|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|bicad_t1|bicad_t1|bicad t1|-|Bicadinane T1. trans,trans,trans|bicad_t1|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|bicad_t|bicad_t|bicad t|-|Bicadinane T. trans,trans,trans|bicad_t|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|bicad_v|bicad_v|bicad v|-|cis-cis-trans-Bicadinane (V)|bicad_v|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|bicad_w2|bicad_w2|bicad w2|-|cis-cis-trans-Bicadinane (W2)|bicad_w2|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|bicad_w|bicad_w|bicad w|-|Bicadinane W. cis,cis,trans|bicad_w|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|bicad|bicad|bicad|-|Bicadinene|bicad|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|c24delup|c24delup|c24delup|-|C24 tetracryclic des-A-lupane|c24delup|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|c24deurs|c24deurs|c24deurs|-|-|c24deurs|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|c27_sterane|c27_sterane|c27 sterane|-|C27 steranes/Sum(C27+C28+C29 steranes) - s27 / Sum(s27_s28_s29 (aaR+S) (bbR+S))|c27_sterane|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|c28_sterane|c28_sterane|c28 sterane|-|C28 steranes/Sum(C27+C28+C29 steranes) - s28 / Sum(s27_s28_s29 (aaR+S) (bbR+S))|c28_sterane|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|c29_sterane|c29_sterane|c29 sterane|-|C29 steranes/Sum(C27+C28+C29 steranes) - s29 / Sum(s27_s28_s29 (aaR+S) (bbR+S))|c29_sterane|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|c30_diahopane_hopane_2|c30_diahopane_hopane_2|c30 diahopane hopane 2|-|Diahopane Index - d30_h30 -|c30_diahopane_hopane_2|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|c30_sterane|c30_sterane|c30 sterane|-|C30 steranes/Sum(C27+C28+C29 steranes) - s30/ Sum (s27_s28_s29_s30 (aaR+S) (bbR+S))|c30_sterane|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|c30tp1|c30tp1|c30tp1|-|Tetracyclic polyprenoid 1|c30tp1|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|c30tp2_s30abbr|c30tp2_s30abbr|c30tp2 s30abbr|-|Coelution Tetracyclic polyprenoid + C30abbR. Tetracyclic polyprenoid + C30 5a(H)14b(H)17b(H) 20R 3b-propyl isocholestane|c30tp2_s30abbr|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|c30tp2|c30tp2|c30tp2|-|Tetracyclic polyprenoid 2|c30tp2|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|c34bot|c34bot|c34bot|-|Botryococcane|c34bot|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|chol5b|chol5b|chol5b|-|5-beta cholane standard|chol5b|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|d30|d30|d30|-|C30 Diahopane|d30|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|d31r|d31r|d31r|-|15a-methyl-17a(H)-27-22R-Hopane (C31 Diahopane)|d31r|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|d31s|d31s|d31s|-|15a-methyl-17a(H)-27-22S-Hopane (C31 Diahopane)|d31s|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dh28|dh28|dh28|-|-|dh28|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dh29_191|dh29_191|dh29 191|-|17a(H),21b(H)-25-Norhopane|dh29_191|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dh32r|dh32r|dh32r|-|15a-methyl-17a(H)-27-22R-Homohopane (C32R Diahopane)|dh32r|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dh32s|dh32s|dh32s|-|15a-methyl-17a(H)-27-22S-Homohopane (C32S Diahopane)|dh32s|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dh33r|dh33r|dh33r|-|15a-methyl-17a(H)-27-22R-Bishomohopane (C33R Diahopane)|dh33r|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dh33s|dh33s|dh33s|-|15a-methyl-17a(H)-27-22S-Bishomohopane (C33S Diahopane)|dh33s|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dia26abr24nor|dia26abr24nor|dia26abr24nor|-|13a,17b,24-nordiacholestane 20R|dia26abr24nor|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dia26abr27nor|dia26abr27nor|dia26abr27nor|-|13a,17b,27-nordiacholestane 20R|dia26abr27nor|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dia26abs24nor|dia26abs24nor|dia26abs24nor|-|13a,17b,24-nordiacholestane 20S|dia26abs24nor|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dia26abs27nor|dia26abs27nor|dia26abs27nor|-|13a,17b,27-nordiacholestane 20S|dia26abs27nor|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dia26bar24nor|dia26bar24nor|dia26bar24nor|-|13b,17a,24-nordiacholestane 20R|dia26bar24nor|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dia26bar27nor|dia26bar27nor|dia26bar27nor|-|13b,17a,27-nordiacholestane 20R|dia26bar27nor|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dia26bas24nor|dia26bas24nor|dia26bas24nor|-|13b,17a,24-nordiacholestane 20S|dia26bas24nor|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dia26bas27nor|dia26bas27nor|dia26bas27nor|-|13b,17a,27-nordiacholestane 20S|dia26bas27nor|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dia26nor24_dia26nor27|dia26nor24_dia26nor27|dia26nor24 dia26nor27|-|Nordiacholestane Ratio - dia26abr24nor + dia26abs24nor + dia26bar24nor + dia26bas24nor / same + dia26abr27nor + dia26abs27nor + dia26bar27nor + dia26bas27nor|dia26nor24_dia26nor27|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dia27abr|dia27abr|dia27abr|-|C27daR - 13a(H),17b(H) 20R diacholestane|dia27abr|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dia27abs|dia27abs|dia27abs|-|C27daS - 13a(H),17b(H) 20S diacholestane|dia27abs|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dia27bar|dia27bar|dia27bar|-|C27 13b(H)17a(H) 20R diacholestane|dia27bar|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dia27bas|dia27bas|dia27bas|-|C27 13b(H)17a(H) 20S diacholestane|dia27bas|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dia27|dia27|dia27|-|C27 ba S+R Diasteranes/Sum(C27 to C29 ba Diasteranes) - dia27baS+R / dia28baS1+2 + dia28baR1+2 + dia29baS+R|dia27|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dia28abr_1|dia28abr_1|dia28abr 1|-|C28abR peak 1 - C28 13a,17b 20R peak 1/A diacholestane|dia28abr_1|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dia28abr_2|dia28abr_2|dia28abr 2|-|C28baR peak 2 - C28 13a,17b 20R peak 2/B diacholestane|dia28abr_2|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dia28abs|dia28abs|dia28abs|-|C28abS - C28 13a,17b 20S diacholestane|dia28abs|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dia28bar_1|dia28bar_1|dia28bar 1|-|C28baR peak 1 - C28 13b,17a 20R (24R) peak 1/A diacholestane|dia28bar_1|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dia28bar_2|dia28bar_2|dia28bar 2|-|C28baR peak 2 - C28 13b,17a 20R (24R) peak 2/B diacholestane|dia28bar_2|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dia28bar|dia28bar|dia28bar|-|13b(H), 17a(H) 20R 24S+R-Methyldiacholestane|dia28bar|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dia28bas_1|dia28bas_1|dia28bas 1|-|C28baS peak 1 - C28 13b,17a 20S (24S) peak 1/A diacholestane|dia28bas_1|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dia28bas_2|dia28bas_2|dia28bas 2|-|C28baS peak 2 - C28 13b,17a 20S (24S) peak 2/B diacholestane|dia28bas_2|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dia28bas|dia28bas|dia28bas|-|13b(H), 17a(H) 20S 24S+R-Methyldiacholestane|dia28bas|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dia28|dia28|dia28|-|C28 ba S+R Diasteranes/Sum(C27 to C29 ba Diasteranes) - dia28baS1+2 + dia28baR1+2 / dia27baS+R + dia29baS+R|dia28|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dia29abr|dia29abr|dia29abr|-|C29abR - C29 13a,17b 20R 24-ethyldiacholestane|dia29abr|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dia29abs|dia29abs|dia29abs|-|C29abS - C29 13a,17b 20S 24-ethyldiacholestane|dia29abs|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dia29bar|dia29bar|dia29bar|-|C29baR - C29 13b,17a 20R 24-ethyldiacholestane|dia29bar|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dia29bas|dia29bas|dia29bas|-|C29baS - C29 13b,17a 20S 24-ethyldiacholestane|dia29bas|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dia29|dia29|dia29|-|C29 ba S+R Diasteranes/Sum(C27 to C29 ba Diasteranes) - dia29baS+R / dia27baS+R + dia28baS1+2 + dia28baR1+2|dia29|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dia30abr|dia30abr|dia30abr|-|C30abR - C30 13a,17b 20R 24-propyldiacholestane|dia30abr|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dia30abs_1|dia30abs_1|dia30abs 1|-|C30abS peak 1 - C30 13a,17b 20S 24-propyldiacholestane, peak 1/A|dia30abs_1|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dia30abs_2|dia30abs_2|dia30abs 2|-|C30abS peak 2 - C30 13a,17b 20S 24-propyldiacholestane, peak 2/B|dia30abs_2|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dia30abs|dia30abs|dia30abs|-|C30 13a(H), 17a(H) 20S 24-n-Propyldiacholestane|dia30abs|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dia30bar|dia30bar|dia30bar|-|C30baR - C30 13b,17a 20R 24-propyldiacholestane|dia30bar|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dia30bas_1|dia30bas_1|dia30bas 1|-|C30baS peak 1 - C30 13b,17a 20S 24-propyldiacholestane, peak 1/A|dia30bas_1|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dia30bas_2|dia30bas_2|dia30bas 2|-|C30baS peak 2 - C30 13b,17a 20S 24-propyldiacholestane, peak 2/B|dia30bas_2|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dia30bas|dia30bas|dia30bas|-|C30bas - C30 13b, 17a 20S 24-propyldiacholestane, undifferentiated|dia30bas|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dia30|dia30|dia30|-|-|dia30|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|diasteranes_steranes|diasteranes_steranes|diasteranes steranes|-|Diasterane / steranes - dia27baS+R + dia28baS+R (1+2) + dia29baS+R / s27 + s28 + s29 (aaS+R, bbS+R)|diasteranes_steranes|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dinorrr|dinorrr|dinorrr|-|4a,23R,24R-Trimethylcholestane 20R (dinosterane)|dinorrr|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dinorsr|dinorsr|dinorsr|-|4a,23R,24S-Trimethylcholestane 20R (dinosterane)|dinorsr|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dinosrr|dinosrr|dinosrr|-|4a,23S,24R-Trimethylcholestane 20R (dinosterane)|dinosrr|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dinossr|dinossr|dinossr|-|4a,23S,24S-Trimethylcholestane 20R (dinosterane)|dinossr|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|g_b|g_b|g b|-|Gammacerane-B|g_b|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|g|g|g|-|Gammacerane-A|g|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|h27m|h27m|h27m|-|17a(H)-22,29,30-Trisnorhopane|h27m|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|h27s|h27s|h27s|-|18a(H)-22,29,30-Trisnorneohopane|h27s|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|h28|h28|h28|-|-|h28|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|h29ts|h29ts|h29ts|-|-|h29ts|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|h29|h29|h29|-|17a(H),21b(H)-30-Norhopane|h29|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|h30aa|h30aa|h30aa|-|C30 17a, 21a-Hopane|h30aa|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|h30d|h30d|h30d|-|15a-methyl-17a(H)-27-Norhopane (Diahopane)|h30d|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|h30r|h30r|h30r|-|C30 rearranged hopane (H30)|h30r|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|h30s|h30s|h30s|-|18a,17b-Neohopane|h30s|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|h30|h30|h30|-|17a, 21b-Hopane|h30|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|h31_205|h31_205|h31 205|-|-|h31_205|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|h31r_205|h31r_205|h31r 205|-|-|h31r_205|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|h31r|h31r|h31r|-|17a(H),21b(H) 22R-Homohopane|h31r|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|h31s_205|h31s_205|h31s 205|-|-|h31s_205|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|h31s_h31r_426205|h31s_h31r_426205|h31s h31r 426205|-|-|h31s_h31r_426205|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|h31s|h31s|h31s|-|17a(H),21b(H) 22S-Homohopane|h31s|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|h32r|h32r|h32r|-|17a(H),21b(H) 22R-Bishomohopane|h32r|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|h32s|h32s|h32s|-|17a(H),21b(H) 22S-Bishomohopane|h32s|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|h33r|h33r|h33r|-|17a(H),21b(H) 22R-Trishomohopane|h33r|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|h33s|h33s|h33s|-|17a(H),21b(H) 22S-Trishomohopane|h33s|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|h34r|h34r|h34r|-|17a(H),21b(H) 22R-Tetrakishomohopane|h34r|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|h34s|h34s|h34s|-|17a(H),21b(H) 22S-Tetrakishomohopane|h34s|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|h35r|h35r|h35r|-|17a(H),21b(H) 22R-pentakishomohopane|h35r|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|h35s|h35s|h35s|-|17a(H),21b(H) 22S-pentakishomohopane|h35s|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|ipim|ipim|ipim|-|-|ipim|Workbook ReferenceValues/Published/GCMSMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|

**_This reference value type contains more than 100 entries and is therefore truncated. See the reference-values repository for the complete list._**


# GCMSMSCompounds.1.0.0 DDMS Coverage

| DDMS<br>(Domain Data Management Service) | Content Type Name<br>(If empty, the kind is only used by reference) |
|---|---|
| DDMS: [Rock and Fluid Sample (RAFS) DDMS](https://community.opengroup.org/osdu/platform/domain-data-mgmt-services/rock-and-fluid-sample/rafs-ddms-services/-/blob/main/README.md), Version: v0.28<br>Description: _The data footprint declared by the RAFS DDMS as capability._ |  |

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# GCMSMSCompounds.1.0.0 Usage (Untyped References)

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