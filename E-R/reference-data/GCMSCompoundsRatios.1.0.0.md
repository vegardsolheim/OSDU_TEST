<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# GCMSCompoundsRatios [Status: Accepted]
Identifies specific ratios between compounds or groupings of compounds useful in Gas Chromatography Mass Spectrometry.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--GCMSCompoundsRatios:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M25.4, tag v0.28.4
* Governance Authorities: OSDU
* Reference value type, governance model: OPEN
* Reference value workbook [GCMSCompoundsRatios.1.xlsx](../../ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx)
* Link to &rarr; Proposal workbook [schema-GCMSCompoundsRatios.1.0.0.xlsx](../../Proposals/reference-data/schema-GCMSCompoundsRatios.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema GCMSCompoundsRatios.1.0.0.json](../../Authoring/reference-data/GCMSCompoundsRatios.1.0.0.json)
* Link to &rarr; [Generated Schema GCMSCompoundsRatios.1.0.0.json](../../Generated/reference-data/GCMSCompoundsRatios.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource GCMSCompoundsRatios.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/reference-data/GCMSCompoundsRatios.1.0.0.json)
* Link to &rarr; [Example Record GCMSCompoundsRatios.1.0.0.json](../../Examples/reference-data/GCMSCompoundsRatios.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams GCMSCompoundsRatios


## Outgoing Relationships for GCMSCompoundsRatios

<details><summary>Expand for Outgoing reference-data Relationships for included Fragments</summary>

| Outgoing reference-data Relationships for included Fragments |
|:----:|
| ![AbstractSystemProperties](../_diagrams/FragmentRelations/AbstractSystemProperties.1.0.0.png) |
| ![AbstractCommonResources](../_diagrams/FragmentRelations/AbstractCommonResources.1.0.1.png) |
| ![AbstractReferenceType](../_diagrams/FragmentRelations/AbstractReferenceType.1.0.0.png) |

</details>

![GCMSCompoundsRatios](../_diagrams/reference-data/GCMSCompoundsRatios.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## GCMSCompoundsRatios Referenced by other Entities

![GCMSCompoundsRatios](../_diagrams/reference-data/GCMSCompoundsRatios.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# GCMSCompoundsRatios Properties

## 1. Table of GCMSCompoundsRatios System Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:reference-data\-\-GCMSCompoundsRatios:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--GCMSCompoundsRatios:c6623bc7-9f7d-52b4-8aa4-b01e893d90ab|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--GCMSCompoundsRatios:1.0.0|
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


## 2. Table of GCMSCompoundsRatios Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.1](../abstract/AbstractCommonResources.1.0.1.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 3. Table of GCMSCompoundsRatios Data Properties, Section AbstractReferenceType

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


## 4. Table of GCMSCompoundsRatios Data Properties, Section IndividualProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 5. Table of GCMSCompoundsRatios Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Reference Values for GCMSCompoundsRatios

* Status: Published
* Governance: OPEN
* The table below **is truncated** and shows only 100 of total 110 values in the reference-values repository's manifest.
* Link to the full reference value manifest for &rarr; [GCMSCompoundsRatios](../../ReferenceValues/Manifests/reference-data/OPEN/GCMSCompoundsRatios.1.json).
* Link to the reference value workbook for &rarr; [GCMSCompoundsRatios.1.xlsx](../../ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx).

|`id` with prefix `namespace:reference-data--GCMSCompoundsRatios:`|Code|Name|NameAlias|Description|ID|Source|CommitDate|
|-----|-----|-----|-----|-----|-----|-----|-----|
|c21_c22_ster_c29_ster_isoster|c21_c22_ster_c29_ster_isoster|C21 C22 sterane C29 sterane isosterane|-|C21aa sterane+C21bb sterane+C22 aa sterane+C22 bb sterane/(C21aa sterane+C21bb sterane+C22 aa sterane+C22 bb sterane+C29aaaR sterane+c29aaaS sterane+C29 abbR isosterane+C29 abbS isosterane (m/z 217)|c21_c22_ster_c29_ster_isoster|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|c27_diaster_c27_ster_isoster|c27_diaster_c27_ster_isoster|C27 diasterane to C27 diasterane + C27 sterane + C27 isosterane|-|C27 diasterane / C27 diasterane + C27 sterane + C27 isosterane: (dia27abS&amp;R) / (dia27abS&amp;R + s27aaaS&amp;R + s27abbS&amp;R) (m/z 217)|c27_diaster_c27_ster_isoster|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|c27_diasterane|c27_diasterane|C27 diasterane composition|-|% C27 diasterane composition: (dia27abS&amp;R) / (dia27abS&amp;R + dia28abS&amp;R + dia29abS&amp;R) (m/z 259)|c27_diasterane|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|c27_isosterane|c27_isosterane|C27 isosterane composition|-|% C27 isosterane composition: S27abbS&amp;R / (S27abbS&amp;R + S28abbS&amp;R + S29abbS&amp;R) (m/z 218)|c27_isosterane|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|c27_sterane_abun|c27_sterane_abun|C27 5a(H)14a(H)17a(H) 20R cholestane relative abundance|-|C27 5a(H)14a(H)17a(H) 20R cholestane relative abundance (S27aaaR * standard concentration/standard peak height/area)|c27_sterane_abun|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|c27_sterane|c27_sterane|C27 sterane composition|-|% C27 sterane composition: S27aaaR/(S27aaaR+S28aaaR+S29aaaR) (m/z 217)|c27_sterane|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|c28_c30_hopane_ratio_2|c28_c30_hopane_ratio_2|28ab to 28ab+30ab|-|28ab / 28ab+30ab|c28_c30_hopane_ratio_2|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|c28_diasterane|c28_diasterane|C28 diasterane composition|-|% C28 diasterane composition: (dia28abS&amp;R) / (dia27abS&amp;R + dia28abS&amp;R + dia29abS&amp;R) (m/z 259)|c28_diasterane|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|c28_isosterane|c28_isosterane|C28 isosterane composition|-|% C28 isosterane composition: S28abbS&amp;R / (S27abbS&amp;R + S28abbS&amp;R + S29abbS&amp;R) (m/z 218)|c28_isosterane|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|c28_sterane_abun|c28_sterane_abun|C28 24-methyl-5a(H)14a(H)17a(H) 20R cholestane relative abundance|-|C28 24-methyl-5a(H)14a(H)17a(H) 20R cholestane relative abundance (S28aaaR * standard concentration/standard peak height/area)|c28_sterane_abun|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|c28_sterane_c29_sterane|c28_sterane_c29_sterane|s28aaaR+S + s28abbR+S to s29aaaR+S + s29abbR+S|-|s28aaaR+S + s28abbR+S / s29aaaR+S + s29abbR+S|c28_sterane_c29_sterane|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|c28_sterane|c28_sterane|C28 sterane composition|-|% C28 sterane composition: S28aaaR/(S27aaaR+S28aaaR+S29aaaR) (m/z 217)|c28_sterane|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|c29_c30_hopane_ratio_2|c29_c30_hopane_ratio_2|29ba+3ba to 29ab+30ab|-|29ba+3ba / 29ab+30ab|c29_c30_hopane_ratio_2|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|c29_c30_hopane_ratio|c29_c30_hopane_ratio|29ab+29ba to 29ab+29ba+30ab+30ba|-|29ab+29ba / 29ab+29ba+30ab+30ba|c29_c30_hopane_ratio|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|c29_diaster_ster_isoster|c29_diaster_ster_isoster|C29 diasterane to sterane + isosterane + diasterane composition|-|% C29 diasterane / sterane + isosterane + diasterane composition: (dia27abS&amp;R) / (s29aaaS&amp;R + s29abbS&amp;R + dia27abS&amp;R) (m/z 217)|c29_diaster_ster_isoster|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|c29_diasterane_sterane|c29_diasterane_sterane|C29 diasterane sterane to C29 sterane ratio|-|C29 diasterane sterane to C29 sterane ratio: dia29abR / s29aaaR + dia29abR (m/z 217)|c29_diasterane_sterane|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|c29_diasterane|c29_diasterane|C29 diasterane composition|-|% C29 diasterane composition: (dia29abS&amp;R) / (dia27abS&amp;R + dia28abS&amp;R + dia29abS&amp;R) (m/z 259)|c29_diasterane|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|c29_isoster_ster_diaster|c29_isoster_ster_diaster|C29 isosterane to sterane + isosterane + diasterane composition|-|% C29 isosterane / sterane + isosterane + diasterane composition: (s29abbS&amp;R) / (s29aaaS&amp;R + s29abbS&amp;R + dia27abS&amp;R) (m/z 217)|c29_isoster_ster_diaster|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|c29_isosterane_c27_isosterane|c29_isosterane_c27_isosterane|C29 to C27 isosteranes|-|C29 to C27 isosteranes: s29abbR/s29abbR+s27abbR (m/z 218)|c29_isosterane_c27_isosterane|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|c29_isosterane_sterane|c29_isosterane_sterane|C29 isosterane to sterane ratio|-|C29 isosterane to sterane ratio: (s29abbS&amp;R)/(s29aaaS&amp;R + s29abbS&amp;R) (m/z 217)|c29_isosterane_sterane|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|c29_isosterane|c29_isosterane|C29 isosterane composition|-|% C29 isosterane composition: S29abbS&amp;R / (S27abbS&amp;R + S28abbS&amp;R + S29abbS&amp;R) (m/z 218)|c29_isosterane|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|c29_norneohopane_c29_norhopane_2|c29_norneohopane_c29_norhopane_2|h29ts to h29ab (m/z 191)|-|h29ts / h29ab (m/z 191)|c29_norneohopane_c29_norhopane_2|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|c29_norneohopane_c30_hopane|c29_norneohopane_c30_hopane|h29ts to h30ab (m/z 191)|-|h29ts / h30ab (m/z 191)|c29_norneohopane_c30_hopane|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|c29_ster_isoster_diaster|c29_ster_isoster_diaster|C29 sterane to sterane + isosterane + diasterane composition|-|% C29 sterane / sterane + isosterane + diasterane composition: (s29aaaS&amp;R) / (s29aaaS&amp;R + s29abbS&amp;R + dia27abS&amp;R) (m/z 217)|c29_ster_isoster_diaster|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|c29_sterane_abun|c29_sterane_abun|C29 24-ethyl-5a(H)14a(H)17a(H) 20R cholestane relative abundance|-|C29 24-ethyl-5a(H)14a(H)17a(H) 20R cholestane relative abundance (S29aaaR * standard concentration/standard peak height/area))|c29_sterane_abun|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|c29_sterane_c27_sterane_2|c29_sterane_c27_sterane_2|s29aaaR to s27aaaR to 217|-|s29aaaR / s27aaaR / 217|c29_sterane_c27_sterane_2|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|c29_sterane_c27_sterane|c29_sterane_c27_sterane|C29 to C27 normal steranes|-|C29 to C27 normal steranes: S29aaaR/(S29aaaR+S27aaaR) (m/z 217)|c29_sterane_c27_sterane|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|c29_sterane_isomerisation|c29_sterane_isomerisation|C29 steroid isomerisation|-|C29 steroid isomerisation: S29aaaS/(S29aaaS+S29aaaR) (m/z 217)|c29_sterane_isomerisation|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|c29_sterane_isosterane_abun|c29_sterane_isosterane_abun|C29 24-ethyl-steranes, isosteranes relative abundance|-|C29 24-ethyl-steranes, isosteranes relative abundance (s29aaaS&amp;R + s29abbS&amp;R) * standard concentration/standard peak height/area)|c29_sterane_isosterane_abun|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|c29_sterane|c29_sterane|C29 sterane composition|-|% C29 sterane composition: S29aaaR/(S27aaaR+S28aaaR+S29aaaR) (m/z 217)|c29_sterane|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|c30_diahopane_c29_moretane|c30_diahopane_c29_moretane|c30 diahopane to c29 moretane|-|c30 diahopane / c29 moretane|c30_diahopane_c29_moretane|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|c33s_c33r_hopane|c33s_c33r_hopane|h33s to h33r|-|h33s / h33r|c33s_c33r_hopane|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|c34s_c34r_hopane|c34s_c34r_hopane|h34s to h34r|-|h34s / h34r|c34s_c34r_hopane|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|c35s_c35r_hopane|c35s_c35r_hopane|h35s to h35r|-|h35s / h35r|c35s_c35r_hopane|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dbt_tot_c4_naphth|dbt_tot_c4_naphth|DBT to sum 1357, 1367, 1247, 1246, 1467, 1257, 2367, 1267, 1237, 1236, 1256, 1235 tetra methyl naphthalenes|-|DBT / sum 1357, 1367, 1247, 1246, 1467, 1257, 2367, 1267, 1237, 1236, 1256, 1235 tetra methyl naphthalenes|dbt_tot_c4_naphth|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|demeth_hopane_index|demeth_hopane_index|c27 norhopane to c30 norhopane to c29 to c35 hopanes + c27 norhopane to c30 norhopane|-|c27 norhopane to c30 norhopane / c29 to c35 hopanes + c27 norhopane to c30 norhopane|demeth_hopane_index|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dh28_h29|dh28_h29|C28 demethylated hopane (m/z 177) to h29ab|-|C28 demethylated hopane (m/z 177) / h29ab|dh28_h29|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dh29_177_h29s|dh29_177_h29s|C29 25-norhopane (m/z 177) to h29s (m/z 191)|-|C29 25-norhopane (m/z 177) / h29s (m/z 191)|dh29_177_h29s|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dh29_177_h30|dh29_177_h30|C29 25-norhopane (m/z 177) to h30 (m/z 191)|-|C29 25-norhopane (m/z 177) / h30 (m/z 191)|dh29_177_h30|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dia27_dia28|dia27_dia28|dias27abS+R to dias28abS (1&amp;2) + dias28abR (1&amp;2)|-|dias27abS+R / dias28abS (1&amp;2) + dias28abR (1&amp;2)|dia27_dia28|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dia27_s27aaa|dia27_s27aaa|dias27abS+R to s27aaaS+R (m/z 217)|-|dias27abS+R / s27aaaS+R (m/z 217)|dia27_s27aaa|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dia27_s27|dia27_s27|dias27abS+R to s27aaaS+R + (2* s27abbs) (m/z 217)|-|dias27abS+R / s27aaaS+R + (2* s27abbs) (m/z 217)|dia27_s27|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dia27_s29|dia27_s29|dias27abS+R to s29aaaS+R + s29abbS+R (m/z 217)|-|dias27abS+R / s29aaaS+R + s29abbS+R (m/z 217)|dia27_s29|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dia27bas_dia27bar_259|dia27bas_dia27bar_259|dia27baS to dia27baR to 259|-|dia27baS / dia27baR / 259|dia27bas_dia27bar_259|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dia27bas_s27aaar_217|dia27bas_s27aaar_217|dia27baS to s27aaaR (m/z 217)|-|dia27baS / s27aaaR (m/z 217)|dia27bas_s27aaar_217|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dia29_dia29s29|dia29_dia29s29|dia29abS&amp;R (m/z 259) to dia29abS&amp;R (m/z 259) + s29aaaS&amp;R (m/z 217) + s29abbS&amp;R (m/z 218)|-|dia29abS&amp;R (m/z 259) / dia29abS&amp;R (m/z 259) + s29aaaS&amp;R (m/z 217) + s29abbS&amp;R (m/z 218)|dia29_dia29s29|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dia29_s29|dia29_s29|dia29abS&amp;R (m/z 259) to s29aaaS&amp;R (m/z 217) + s29abbS&amp;R (m/z 218)|-|dia29abS&amp;R (m/z 259) / s29aaaS&amp;R (m/z 217) + s29abbS&amp;R (m/z 218)|dia29_s29|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|diasteranes_steranes_1|diasteranes_steranes_1|dia27abS&amp;R + dia28abS(1&amp;2)&amp;R(1&amp;2) + dia29abS&amp;R (m/z 259) to dia27abS&amp;R + dia28abS(1&amp;2)&amp;R(1&amp;2) + dia29abS&amp;R (m/z 259) + s27aaaR + s28aaaR + s29aaaR (m/z 217) + s27abbS&amp;R + s28abbS&amp;R + s29abbS&amp;R (m/z 218)|-|dia27abS&amp;R + dia28abS(1&amp;2)&amp;R(1&amp;2) + dia29abS&amp;R (m/z 259) / dia27abS&amp;R + dia28abS(1&amp;2)&amp;R(1&amp;2) + dia29abS&amp;R (m/z 259) + s27aaaR + s28aaaR + s29aaaR (m/z 217) + s27abbS&amp;R + s28abbS&amp;R + s29abbS&amp;R (m/z 218)|diasteranes_steranes_1|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|diasteranes_steranes_2|diasteranes_steranes_2|dia27abS&amp;R + dia28abS(1&amp;2)&amp;R(1&amp;2) + dia29abS&amp;R (m/z 259) to s27aaaR + s28aaaR + s29aaaR (m/z 217) + s27abbS&amp;R + s28abbS&amp;R + s29abbS&amp;R (m/z 218)|-|dia27abS&amp;R + dia28abS(1&amp;2)&amp;R(1&amp;2) + dia29abS&amp;R (m/z 259) / s27aaaR + s28aaaR + s29aaaR (m/z 217) + s27abbS&amp;R + s28abbS&amp;R + s29abbS&amp;R (m/z 218)|diasteranes_steranes_2|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dma27bs_mas27bs|dma27bs_mas27bs|dma27bs to mas27bs|-|dma27bs / mas27bs|dma27bs_mas27bs|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dmdam49_dmdam34|dmdam49_dmdam34|4,9-dimethyl diamantane to 3,4-dimethyl diamantane|-|4,9-dimethyl diamantane / 3,4-dimethyl diamantane|dmdam49_dmdam34|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dmdam49_dmdam48|dmdam49_dmdam48|4,9-dimethyl diamantane to 4,8-dimethyl diamantane|-|4,9-dimethyl diamantane / 4,8-dimethyl diamantane|dmdam49_dmdam48|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dmp_ratio|dmp_ratio|dmp ratio|-|2,6 + 2,7 + 3,5 dimethyl phenanthrene / 1,3 + 2,10 + 3,9 + 3,10 + 1,6 + 2,5 + 2,9 dimethyl phenanthrene|dmp_ratio|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|e1m2benzene_tmb124|e1m2benzene_tmb124|1-ethyl 2-methyl benzene to 1,2,4-trimethyl butane|-|1-ethyl 2-methyl benzene / 1,2,4-trimethyl butane|e1m2benzene_tmb124|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|e1m3b_e1m4b_tmb135|e1m3b_e1m4b_tmb135|1-ethyl 3-methyl benzene + 1-ethyl 4-methyl benzene to 1,3,5-trimethyl butane|-|1-ethyl 3-methyl benzene + 1-ethyl 4-methyl benzene / 1,3,5-trimethyl butane|e1m3b_e1m4b_tmb135|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|eb_mpxyl|eb_mpxyl|ethylbenzene to mxyl + pxyl|-|ethylbenzene / mxyl + pxyl|eb_mpxyl|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|en2_en1|en2_en1|2-ethyl napthalene to 1-ethyl naphthalene|-|2-ethyl napthalene / 1-ethyl naphthalene|en2_en1|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|h30_h27ts_tm|h30_h27ts_tm|h30ab to h27s + h27m|-|h30ab / h27s + h27m|h30_h27ts_tm|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|h30_h29|h30_h29|h30ab to h29ab (m/z 191)|-|h30ab / h29ab (m/z 191)|h30_h29|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|h30b_h30|h30b_h30|C30 17b Homohopane to C30 17a Homohopane|-|C30 17b Homohopane / C30 17a Homohopane|h30b_h30|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|h31s_h31r_205|h31s_h31r_205|h31r to h31s (m/z 205)|-|h31r / h31s (m/z 205)|h31s_h31r_205|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|h31s_r_h29_h30|h31s_r_h29_h30|(17a(H),21b(H) 22S + 22R-Homohopane) to (17a(H),21b(H)-Hopane + 17a(H),21b(H)-30-Norhopane)|-|(17a(H),21b(H) 22S + 22R-Homohopane) / (17a(H),21b(H)-Hopane + 17a(H),21b(H)-30-Norhopane)|h31s_r_h29_h30|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|h35s_h34s|h35s_h34s|h35s to h34s|-|h35s / h34s|h35s_h34s|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|hopane_sterane_isosterane_1|hopane_sterane_isosterane_1|Hopanes to C29 steranes ratio-1|-|Hopanes to C29 steranes ratio-1: H30 (m/z 191) / H30 (m/z 191) + s29aaaS&amp;R + s29abbS&amp;R (m/z 217)|hopane_sterane_isosterane_1|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|hopane_sterane_isosterane_2|hopane_sterane_isosterane_2|Hopanes to C29 steranes ratio-2|-|Hopanes to C29 steranes ratio-2: H30 (m/z 191) / s29aaaS&amp;R + s29abbS&amp;R (m/z 217)|hopane_sterane_isosterane_2|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|iprbenz_e1m3_e1m4benzene|iprbenz_e1m3_e1m4benzene|i-Propyl Benzene to 1-ethyl 3-methyl benzene + 1-ethyl 4-methyl benzene|-|i-Propyl Benzene / 1-ethyl 3-methyl benzene + 1-ethyl 4-methyl benzene|iprbenz_e1m3_e1m4benzene|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|iprbenz_e1m3benzene|iprbenz_e1m3benzene|i-propyl benzene to 1-ethyl 3-methyl benzene|-|i-propyl benzene / 1-ethyl 3-methyl benzene|iprbenz_e1m3benzene|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|iprbenz_nprbenz|iprbenz_nprbenz|i-propyl benzene to n-propyl benzene|-|i-propyl benzene / n-propyl benzene|iprbenz_nprbenz|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|m_pyxl_nprbenz|m_pyxl_nprbenz|m-xyl + p-yxl to n-Propyl Benzene|-|m-xyl + p-yxl / n-Propyl Benzene|m_pyxl_nprbenz|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|m_pyxl_oxyl|m_pyxl_oxyl|m-xyl + p-yxl to o-xyl|-|m-xyl + p-yxl / o-xyl|m_pyxl_oxyl|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|mas21_ta21|mas21_ta21|mas21 to ta21|-|mas21 / ta21|mas21_ta21|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|mas28as_mas29as|mas28as_mas29as|mas28as to mas29as|-|mas28as / mas29as|mas28as_mas29as|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|mas29as_ma29ar|mas29as_ma29ar|mas29as to ma29ar|-|mas29as / ma29ar|mas29as_ma29ar|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|methylisosterane_3_isosterane|methylisosterane_3_isosterane|3-methylisosterane/isosterane ratio|-|3-methylisosterane/isosterane ratio: 3-methyl C29 abb S&amp;R (m/z 232) / s29abb (m/z 218)|methylisosterane_3_isosterane|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|methylisosterane_isosterane|methylisosterane_isosterane|4-methyl isosterane/isosterane ratio|-|4-methyl isosterane/isosterane ratio: 4-methyl C29 aaaS&amp;R (m/z 232) / s29abb (m/z 218)|methylisosterane_isosterane|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|methylsterane_sterane|methylsterane_sterane|4-methyl sterane/sterane ratio|-|4-methyl sterane/sterane ratio: 4-methyl C29 aaaR (m/z 231) / s29aaaR (m/z 217)|methylsterane_sterane|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|mh30ab2a_h30|mh30ab2a_h30|2a c30 methylhopane to h30|-|2a c30 methylhopane / h30|mh30ab2a_h30|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|mh30ab3b_2a|mh30ab3b_2a|3b c30 methylhopane to 2a c30 methylhopane|-|3b c30 methylhopane / 2a c30 methylhopane|mh30ab3b_2a|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|mh30ab3b_h30|mh30ab3b_h30|3b c30 methylhopane to h30|-|3b c30 methylhopane / h30|mh30ab3b_h30|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|monoaromatic_steriod_ratio_5|monoaromatic_steriod_ratio_5|monoaromatic steriod ratio 5|-|mas28bs + dma27ar + dma28bs + mas28as + mas28br + dma28br / mas29bs + dma29bs + mas29br + dma29br + mas28ar + mas29ar|monoaromatic_steriod_ratio_5|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|nor30hh_mh30ab2a_h30|nor30hh_mh30ab2a_h30|C30 17a(H),21b(H)-Norhomohopane + 2a-17a(H),21b(H)-Methylhopane to 17a(H),21b(H)-Hopane|-|C30 17a(H),21b(H)-Norhomohopane + 2a-17a(H),21b(H)-Methylhopane / 17a(H),21b(H)-Hopane|nor30hh_mh30ab2a_h30|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|nor30hh_mh30ab2a|nor30hh_mh30ab2a|C30 Norhomohopane to 2a c30 methylhopane|-|C30 Norhomohopane / 2a c30 methylhopane|nor30hh_mh30ab2a|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|norhopane_hopane_ratio_2|norhopane_hopane_ratio_2|29ab to 30ab|-|29ab / 30ab|norhopane_hopane_ratio_2|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|oyxl_nprbenz|oyxl_nprbenz|o-xylene to n-propyl benzene|-|o-xylene / n-propyl benzene|oyxl_nprbenz|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|s27bb_s29bb_218|s27bb_s29bb_218|s27bbR+S to s29bbR+S (m/z 218)|-|s27bbR+S / s29bbR+S (m/z 218)|s27bb_s29bb_218|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|s27bbr_dia29bas_217|s27bbr_dia29bas_217|s27bbR to dia29baS (m/z 217)|-|s27bbR / dia29baS (m/z 217)|s27bbr_dia29bas_217|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|s27bbr_s29bbr_218|s27bbr_s29bbr_218|s27bbR to s29bbR (m/z 218)|-|s27bbR / s29bbR (m/z 218)|s27bbr_s29bbr_218|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|s27bbs_s29bbs_218|s27bbs_s29bbs_218|s27bbS to s29bbS (m/z 218)|-|s27bbS / s29bbS (m/z 218)|s27bbs_s29bbs_218|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|s28aaar_s29aaar_218|s28aaar_s29aaar_218|s28aaaR to s29aaaR (m/z 218)|-|s28aaaR / s29aaaR (m/z 218)|s28aaar_s29aaar_218|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|s28bb_s29bb_218|s28bb_s29bb_218|s28bbR+S to s29bbR+S (m/z 218)|-|s28bbR+S / s29bbR+S (m/z 218)|s28bb_s29bb_218|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|s28bbs_s29bbs_218|s28bbs_s29bbs_218|s28bbS to s29bbS (m/z 218)|-|s28bbS / s29bbS (m/z 218)|s28bbs_s29bbs_218|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|s29abb_s29aaa_217|s29abb_s29aaa_217|s29abbR+S to s29aaaR+S (m/z 217)|-|s29abbR+S / s29aaaR+S (m/z 217)|s29abb_s29aaa_217|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|s29abbr_s29aaar_217|s29abbr_s29aaar_217|s29abbR to s29aaaR (m/z 217)|-|s29abbR / s29aaaR (m/z 217)|s29abbr_s29aaar_217|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|sterane_isosterane_hopane_2|sterane_isosterane_hopane_2|s29abbR+S + s29aaaR+S (m/z 217) to H30ab (m/z 191)|-|s29abbR+S + s29aaaR+S (m/z 217) / H30ab (m/z 191)|sterane_isosterane_hopane_2|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|sterane_isosterane_hopane_3|sterane_isosterane_hopane_3|s29abbR+S + s29aaaR+S (m/z 217) to H29ab + H30ab (m/z 191)|-|s29abbR+S + s29aaaR+S (m/z 217) / H29ab + H30ab (m/z 191)|sterane_isosterane_hopane_3|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|sterane_isosterane_hopane|sterane_isosterane_hopane|C29 Steranes to hopanes ratio|-|C29 Steranes to hopanes ratio: s29aaaS&amp;R + s29abbS&amp;R (m/z 217) / (s29aaaS&amp;R + s29abbS&amp;R + H29 + H30 + H31 + H32 + H33 (m/z 191))|sterane_isosterane_hopane|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|tmb124_tmb123|tmb124_tmb123|1,2,4-trimethyl butane to 1,2,3-trimethyl butane|-|1,2,4-trimethyl butane / 1,2,3-trimethyl butane|tmb124_tmb123|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|tmb135_e1m2b|tmb135_e1m2b|1,3,5-trimethyl butane to 1-ethyl 2-methyl benzene|-|1,3,5-trimethyl butane / 1-ethyl 2-methyl benzene|tmb135_e1m2b|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|tmb135_tmb124_105|tmb135_tmb124_105|1,3,5-trimethyl butane to 1,2,4-trimethyl butane (m/z 105)|-|1,3,5-trimethyl butane / 1,2,4-trimethyl butane (m/z 105)|tmb135_tmb124_105|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|tot_c4_naphth|tot_c4_naphth|sum total of tetra methyl naphthalenes|-|sum total of tetra methyl naphthalenes: 1357+1367+1247+1246+1467+1257+2367+1267+1237+1236+1256+1235|tot_c4_naphth|Workbook ReferenceValues/Published/GCMSCompoundsRatios.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|

**_This reference value type contains more than 100 entries and is therefore truncated. See the reference-values repository for the complete list._**


# GCMSCompoundsRatios.1.0.0 DDMS Coverage

| DDMS<br>(Domain Data Management Service) | Content Type Name<br>(If empty, the kind is only used by reference) |
|---|---|
| DDMS: [Rock and Fluid Sample (RAFS) DDMS](https://community.opengroup.org/osdu/platform/domain-data-mgmt-services/rock-and-fluid-sample/rafs-ddms-services/-/blob/main/README.md), Version: v0.28<br>Description: _The data footprint declared by the RAFS DDMS as capability._ |  |

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# GCMSCompoundsRatios.1.0.0 Usage (Untyped References)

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