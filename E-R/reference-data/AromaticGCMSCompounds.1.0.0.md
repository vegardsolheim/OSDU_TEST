<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# AromaticGCMSCompounds [Status: Accepted]
An aromatic compound is a type of organic molecule characterized primarily by its stable ring-like structure, consisting of alternating double and single bonds between carbon atoms.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--AromaticGCMSCompounds:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M25.4, tag v0.28.4
* Governance Authorities: OSDU
* Reference value type, governance model: OPEN
* Reference value workbook [AromaticGCMSCompounds.1.xlsx](../../ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx)
* Link to &rarr; Proposal workbook [schema-AromaticGCMSCompounds.1.0.0.xlsx](../../Proposals/reference-data/schema-AromaticGCMSCompounds.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema AromaticGCMSCompounds.1.0.0.json](../../Authoring/reference-data/AromaticGCMSCompounds.1.0.0.json)
* Link to &rarr; [Generated Schema AromaticGCMSCompounds.1.0.0.json](../../Generated/reference-data/AromaticGCMSCompounds.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource AromaticGCMSCompounds.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/reference-data/AromaticGCMSCompounds.1.0.0.json)
* Link to &rarr; [Example Record AromaticGCMSCompounds.1.0.0.json](../../Examples/reference-data/AromaticGCMSCompounds.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams AromaticGCMSCompounds


## Outgoing Relationships for AromaticGCMSCompounds

<details><summary>Expand for Outgoing reference-data Relationships for included Fragments</summary>

| Outgoing reference-data Relationships for included Fragments |
|:----:|
| ![AbstractSystemProperties](../_diagrams/FragmentRelations/AbstractSystemProperties.1.0.0.png) |
| ![AbstractCommonResources](../_diagrams/FragmentRelations/AbstractCommonResources.1.0.1.png) |
| ![AbstractReferenceType](../_diagrams/FragmentRelations/AbstractReferenceType.1.0.0.png) |

</details>

![AromaticGCMSCompounds](../_diagrams/reference-data/AromaticGCMSCompounds.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## AromaticGCMSCompounds Referenced by other Entities

![AromaticGCMSCompounds](../_diagrams/reference-data/AromaticGCMSCompounds.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AromaticGCMSCompounds Properties

## 1. Table of AromaticGCMSCompounds System Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:reference-data\-\-AromaticGCMSCompounds:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--AromaticGCMSCompounds:91c956e7-9751-5946-91b5-831a555e50be|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--AromaticGCMSCompounds:1.0.0|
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


## 2. Table of AromaticGCMSCompounds Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.1](../abstract/AbstractCommonResources.1.0.1.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 3. Table of AromaticGCMSCompounds Data Properties, Section AbstractReferenceType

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


## 4. Table of AromaticGCMSCompounds Data Properties, Section IndividualProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 5. Table of AromaticGCMSCompounds Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Reference Values for AromaticGCMSCompounds

* Status: Published
* Governance: OPEN
* The table below **is truncated** and shows only 100 of total 288 values in the reference-values repository's manifest.
* Link to the full reference value manifest for &rarr; [AromaticGCMSCompounds](../../ReferenceValues/Manifests/reference-data/OPEN/AromaticGCMSCompounds.1.json).
* Link to the reference value workbook for &rarr; [AromaticGCMSCompounds.1.xlsx](../../ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx).

|`id` with prefix `namespace:reference-data--AromaticGCMSCompounds:`|Code|Name|NameAlias|Description|ID|Source|CommitDate|
|-----|-----|-----|-----|-----|-----|-----|-----|
|acenapthene|acenapthene|Acenaphthene (m/z 154)|-|Acenaphthene (m/z 154)|acenapthene|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|bph|bph|Biphenyl (m/z 154)|-|Biphenyl (m/z 154)|bph|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|cad_183|cad_183|Cadalene (m/z 183)|-|Cadalene (m/z 183)|cad_183|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dbt|dbt|Dibenzothiophene (m/z 184)|-|Dibenzothiophene (m/z 184)|dbt|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dma27br_ma27ar|dma27br_ma27ar|Coelution C27Dia 5b(CH3) 1b(H) 20R + C27Reg 5a(H) 1b(CH3) 20S (m/z 253)|-|Coelution C27Dia 5b(CH3) 1b(H) 20R + C27Reg 5a(H) 1b(CH3) 20S (m/z 253)|dma27br_ma27ar|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dma28br_ma29as_dma29bs_ma28ar|dma28br_ma29as_dma29bs_ma28ar|Coelution C28Dia 1b(H), 5b(CH3) 20R + C29Reg 5a(H) 1b(CH3) 20S + C29Dia 1b(H) 5b(CH3) 20S 24R+S +C28 Reg 5a(H),1b(CH3) 20R (m/z 253)|-|Coelution C28Dia 1b(H), 5b(CH3) 20R + C29Reg 5a(H) 1b(CH3) 20S + C29Dia 1b(H) 5b(CH3) 20S 24R+S +C28 Reg 5a(H),1b(CH3) 20R (m/z 253)|dma28br_ma29as_dma29bs_ma28ar|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dmdbt12_13_19|dmdbt12_13_19|Coelution 1,2- + 1,3- + 1,9-Dimethyldibenzothiophene (m/z 212)|-|Coelution 1,2- + 1,3- + 1,9-Dimethyldibenzothiophene (m/z 212)|dmdbt12_13_19|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dmdbt14_16_18|dmdbt14_16_18|Coelution 1,4- + 1,6- + 1,8-Dimethyldibenzothiophene (m/z 212)|-|Coelution 1,4- + 1,6- + 1,8-Dimethyldibenzothiophene (m/z 212)|dmdbt14_16_18|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dmdbt24|dmdbt24|2,4-Dimethyldibenzothiophene (m/z 212)|-|2,4-Dimethyldibenzothiophene (m/z 212)|dmdbt24|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dmdbt26_36|dmdbt26_36|Coelution 2,6- + 3,6-Dimethyldibenzothiophene (m/z 212)|-|Coelution 2,6- + 3,6-Dimethyldibenzothiophene (m/z 212)|dmdbt26_36|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dmdbt37|dmdbt37|3,7-Dimethyldibenzothiophene (m/z 212)|-|3,7-Dimethyldibenzothiophene (m/z 212)|dmdbt37|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dmdbt46|dmdbt46|4,6-Dimethyldibenzothiophene (m/z 212)|-|4,6-Dimethyldibenzothiophene (m/z 212)|dmdbt46|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dmn12|dmn12|1,2-dimethylnaphthalene (m/z 156)|-|1,2-dimethylnaphthalene (m/z 156)|dmn12|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dmn13_17|dmn13_17|Coelution 1,3-dimethylnaphthalene + 1,7-dimethylnaphthalene (m/z 156)|-|Coelution 1,3-dimethylnaphthalene + 1,7-dimethylnaphthalene (m/z 156)|dmn13_17|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dmn14_23|dmn14_23|Coelution 1,4-dimethylnaphthalene + 2,3-dimethylnaphthalene (m/z 156)|-|Coelution 1,4-dimethylnaphthalene + 2,3-dimethylnaphthalene (m/z 156)|dmn14_23|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dmn14|dmn14|1,4-dimethylnaphthalene (m/z 156)|-|1,4-dimethylnaphthalene (m/z 156)|dmn14|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dmn15|dmn15|1,5-dimethylnaphthalene (m/z 156)|-|1,5-dimethylnaphthalene (m/z 156)|dmn15|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dmn16|dmn16|1,6-dimethylnaphthalene (m/z 156)|-|1,6-dimethylnaphthalene (m/z 156)|dmn16|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dmn18|dmn18|1,8-dimethylnaphthalene (m/z 156)|-|1,8-dimethylnaphthalene (m/z 156)|dmn18|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dmn26_27|dmn26_27|Coelution 2,6-dimethylnaphthalene + 2,7-dimethylnaphthalene (m/z 156)|-|Coelution 2,6-dimethylnaphthalene + 2,7-dimethylnaphthalene (m/z 156)|dmn26_27|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dmn26|dmn26|2,6-dimethylnaphthalene (m/z 156)|-|2,6-dimethylnaphthalene (m/z 156)|dmn26|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dmn27|dmn27|2,7-dimethylnaphthalene (m/z 156)|-|2,7-dimethylnaphthalene (m/z 156)|dmn27|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dmp12|dmp12|1,2-Dimethylphenanthrene (m/z 206)|-|1,2-Dimethylphenanthrene (m/z 206)|dmp12|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dmp13_210_39_310|dmp13_210_39_310|Coelution 1,3- + 2,1- + 3,9- + 3,1-Dimethylphenanthrene (m/z 206)|-|Coelution 1,3- + 2,1- + 3,9- + 3,1-Dimethylphenanthrene (m/z 206)|dmp13_210_39_310|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dmp16_25_29|dmp16_25_29|Coelution 1,6- + 2,5- + 2,9-Dimethylphenanthrene (m/z 206)|-|Coelution 1,6- + 2,5- + 2,9-Dimethylphenanthrene (m/z 206)|dmp16_25_29|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dmp17|dmp17|1,7-Dimethylphenanthrene (m/z 206)|-|1,7-Dimethylphenanthrene (m/z 206)|dmp17|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dmp18|dmp18|1,8-Dimethylphenanthrene (m/z 206)|-|1,8-Dimethylphenanthrene (m/z 206)|dmp18|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dmp19_49_10|dmp19_49_10|Coelution 1,9- + 4,9- + 4,1-Dimethylphenanthrene (m/z 206)|-|Coelution 1,9- + 4,9- + 4,1-Dimethylphenanthrene (m/z 206)|dmp19_49_10|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dmp23|dmp23|2,3-dimethylpentane normalised %|-|2,3-dimethylpentane normalised %|dmp23|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dmp26_27_35|dmp26_27_35|Coelution 2,6- + 2,7- + 3,5-Dimethylphenanthrene (m/z 206)|-|Coelution 2,6- + 2,7- + 3,5-Dimethylphenanthrene (m/z 206)|dmp26_27_35|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dpm|dpm|Diphenylmethane (m/z 168)|-|Diphenylmethane (m/z 168)|dpm|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|en1_2|en1_2|Coelution 1-Ethylnaphthalene + 2-Ethylnaphthalene (m/z 156)|-|Coelution 1-Ethylnaphthalene + 2-Ethylnaphthalene (m/z 156)|en1_2|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|en1|en1|1-Ethylnaphthalene (m/z 156)|-|1-Ethylnaphthalene (m/z 156)|en1|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|en2|en2|2-Ethylnaphthalene (m/z 156)|-|2-Ethylnaphthalene (m/z 156)|en2|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|ep1|ep1|1-Ethylphenanthrene (m/z 206)|-|1-Ethylphenanthrene (m/z 206)|ep1|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|ep2_ep9_dmp36|ep2_ep9_dmp36|Coelution 2-Ethylphenanthrene + 9-EP + 3,6-Dimethylphenanthrene (m/z 206)|-|Coelution 2-Ethylphenanthrene + 9-EP + 3,6-Dimethylphenanthrene (m/z 206)|ep2_ep9_dmp36|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|fluorene|fluorene|Fluorene (m/z 166)|-|Fluorene (m/z 166)|fluorene|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|isoreni|isoreni|Isorenieratane (m/z 134)|-|Isorenieratane (m/z 134)|isoreni|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|ma27ar_28as_28br|ma27ar_28as_28br|Coelution C27Reg 5a(H) 1b(CH3) 20R + C28Reg 5a(H) 1b(CH3) 20S + C28Reg 5b(H) 1b(CH3) 20R (m/z 253)|-|Coelution C27Reg 5a(H) 1b(CH3) 20R + C28Reg 5a(H) 1b(CH3) 20S + C28Reg 5b(H) 1b(CH3) 20R (m/z 253)|ma27ar_28as_28br|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|ma27bs_br|ma27bs_br|Coelution C27Reg 5b(H) 1b(CH3) 20S + C27Reg 5b(H) 1b(CH3) 20R (m/z 253)|-|Coelution C27Reg 5b(H) 1b(CH3) 20S + C27Reg 5b(H) 1b(CH3) 20R (m/z 253)|ma27bs_br|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|ma28bs_dma28as|ma28bs_dma28as|Coelution C28Reg 5b(H) 1b(CH3) 20S + C28Dia 5a(CH3) 1a(H) 20S (m/z 253)|-|Coelution C28Reg 5b(H) 1b(CH3) 20S + C28Dia 5a(CH3) 1a(H) 20S (m/z 253)|ma28bs_dma28as|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|ma29ar|ma29ar|C29 5a(H) 20R mono-aromatic ethyl cholestane: C29Reg 5a(H) 1b(CH3) 20R (m/z 253)|-|C29 5a(H) 20R mono-aromatic ethyl cholestane: C29Reg 5a(H) 1b(CH3) 20R (m/z 253)|ma29ar|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|ma29br_dma29br|ma29br_dma29br|Coelution C29Reg 5b(H) 1b(CH3) 20R + C29Dia 1b(H) 5b(CH3) 20R 24R+S (m/z 253)|-|Coelution C29Reg 5b(H) 1b(CH3) 20R + C29Dia 1b(H) 5b(CH3) 20R 24R+S (m/z 253)|ma29br_dma29br|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|mas_21_s253a|mas_21_s253a|C21 mono-aromatic steroidal hydrocarbon (m/z 253)|-|C21 mono-aromatic steroidal hydrocarbon (m/z 253)|mas_21_s253a|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|mas_22_s253b|mas_22_s253b|C22 mono-aromatic steroidal hydrocarbon (m/z 253)|-|C22 mono-aromatic steroidal hydrocarbon (m/z 253)|mas_22_s253b|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|mas_27br_plus_s253e|mas_27br_plus_s253e|C27Dia 5b(CH3) 1b(H) Mono-aromatic ethyl cholestane 20R (m/z 253)|-|C27Dia 5b(CH3) 1b(H) Mono-aromatic ethyl cholestane 20R (m/z 253)|mas_27br_plus_s253e|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|mas_29as|mas_29as|C29 5a(H) 20S mono-aromatic ethyl cholestane: C29Reg 5a(H) 1b(CH3) 20S (m/z 253)|-|C29 5a(H) 20S mono-aromatic ethyl cholestane: C29Reg 5a(H) 1b(CH3) 20S (m/z 253)|mas_29as|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|mbp2|mbp2|2-methylbiphenyl (m/z 168)|-|2-methylbiphenyl (m/z 168)|mbp2|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|mbp3|mbp3|3-methylbiphenyl (m/z 168)|-|3-methylbiphenyl (m/z 168)|mbp3|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|mbp4|mbp4|4-methylbiphenyl (m/z 168)|-|4-methylbiphenyl (m/z 168)|mbp4|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|mdbt1|mdbt1|1-methyldibenzothiophene (m/z 198)|-|1-methyldibenzothiophene (m/z 198)|mdbt1|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|mdbt2_3|mdbt2_3|Coelution 2-methyldibenzothiophene + 3-methyldibenzothiophene (m/z 198)|-|Coelution 2-methyldibenzothiophene + 3-methyldibenzothiophene (m/z 198)|mdbt2_3|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|mdbt4|mdbt4|4-methyldibenzothiophene (m/z 198)|-|4-methyldibenzothiophene (m/z 198)|mdbt4|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|mn1|mn1|1-methylnaphthalene (m/z 142)|-|1-methylnaphthalene (m/z 142)|mn1|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|mn2|mn2|2-methylnonane (m/z 142)|-|2-methylnonane (m/z 142)|mn2|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|mp1|mp1|1-methylphenanthrene (m/z 192)|-|1-methylphenanthrene (m/z 192)|mp1|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|mp2|mp2|2-methylphenanthrene (m/z 192)|-|2-methylphenanthrene (m/z 192)|mp2|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|mp3|mp3|3-methylphenanthrene (m/z 192)|-|3-methylphenanthrene (m/z 192)|mp3|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|mp9|mp9|9-methylphenanthrene (m/z 192)|-|9-methylphenanthrene (m/z 192)|mp9|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|naph|naph|Naphthalene (m/z 128)|-|Naphthalene (m/z 128)|naph|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|otp|otp|Ortho-terphenyl (m/z 230)|-|Ortho-terphenyl (m/z 230)|otp|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|phbenzene|phbenzene|Phytanylbenzene, 3,7,11,15-Tetramethylhexadecylbenzene (m/z 92)|-|Phytanylbenzene, 3,7,11,15-Tetramethylhexadecylbenzene (m/z 92)|phbenzene|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|phytl|phytl|Phytanyltoluene, 1-Methyl, 3-(3,7,11,15-tetramethylhexadecylbenzene (m/z 106)|-|Phytanyltoluene, 1-Methyl, 3-(3,7,11,15-tetramethylhexadecylbenzene (m/z 106)|phytl|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|p|p|Phenanthrene (m/z 178)|-|Phenanthrene (m/z 178)|p|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|retene_219|retene_219|Retene (m/z 219)|-|Retene (m/z 219)|retene_219|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|simo|simo|Simonellite (m/z 237)|-|Simonellite (m/z 237)|simo|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|ta20|ta20|C20 triaromatic steroid (m/z 231)|-|C20 triaromatic steroid (m/z 231)|ta20|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|ta21|ta21|C21 triaromatic steroid (m/z 231)|-|C21 triaromatic steroid (m/z 231)|ta21|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|ta26r_27s|ta26r_27s|Coelution C26 20R + C27 20S triaromatic steroid (m/z 231)|-|Coelution C26 20R + C27 20S triaromatic steroid (m/z 231)|ta26r_27s|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|ta26s|ta26s|C26 20S triaromatic steroid (m/z 231)|-|C26 20S triaromatic steroid (m/z 231)|ta26s|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|ta27r|ta27r|C27 20R triaromatic steroid (m/z 231)|-|C27 20R triaromatic steroid (m/z 231)|ta27r|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|ta28r|ta28r|C28 20R triaromatic steroid (m/z 231)|-|C28 20R triaromatic steroid (m/z 231)|ta28r|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|ta28s|ta28s|C28 20S triaromatic steroid (m/z 231)|-|C28 20S triaromatic steroid (m/z 231)|ta28s|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|temn1236|temn1236|1,2,3,6-Tetramethylnaphthalene (m/z 184)|-|1,2,3,6-Tetramethylnaphthalene (m/z 184)|temn1236|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|temn1237|temn1237|1,2,3,7-Tetramethylnaphthalene (m/z 184)|-|1,2,3,7-Tetramethylnaphthalene (m/z 184)|temn1237|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|temn1247|temn1247|1,2,4,7-Tetramethylnaphthalene (m/z 184)|-|1,2,4,7-Tetramethylnaphthalene (m/z 184)|temn1247|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|temn1256_1235|temn1256_1235|Coelution 1,2,5,6- + 1,2,3,5-Tetramethylnaphthalene (m/z 184)|-|Coelution 1,2,5,6- + 1,2,3,5-Tetramethylnaphthalene (m/z 184)|temn1256_1235|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|temn1257|temn1257|1,2,5,7-Tetramethylnaphthalene (m/z 184)|-|1,2,5,7-Tetramethylnaphthalene (m/z 184)|temn1257|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|temn1267|temn1267|1,2,6,7-Tetramethylnaphthalene (m/z 184)|-|1,2,6,7-Tetramethylnaphthalene (m/z 184)|temn1267|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|temn1357|temn1357|1,3,5,7-Tetramethylnaphthalene (m/z 184)|-|1,3,5,7-Tetramethylnaphthalene (m/z 184)|temn1357|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|temn1367|temn1367|1,3,6,7-Tetramethylnaphthalene (m/z 184)|-|1,3,6,7-Tetramethylnaphthalene (m/z 184)|temn1367|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|temn2367|temn2367|2,3,6,7-Tetramethylnaphthalene (m/z 184)|-|2,3,6,7-Tetramethylnaphthalene (m/z 184)|temn2367|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|tmb1234|tmb1234|1,2,3,4-Tetramethylbenzene (m/z 134)|-|1,2,3,4-Tetramethylbenzene (m/z 134)|tmb1234|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|tmb1235|tmb1235|1,2,3,5-Tetramethylbenzene (m/z 134)|-|1,2,3,5-Tetramethylbenzene (m/z 134)|tmb1235|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|tmb1245|tmb1245|1,2,4,5-Tetramethylbenzene (m/z 134)|-|1,2,4,5-Tetramethylbenzene (m/z 134)|tmb1245|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|tmn124|tmn124|1,2,4-trimethylnaphthalene (m/z 170)|-|1,2,4-trimethylnaphthalene (m/z 170)|tmn124|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|tmn125|tmn125|1,2,5-trimethylnaphthalene (m/z 170)|-|1,2,5-trimethylnaphthalene (m/z 170)|tmn125|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|tmn126|tmn126|1,2,6-Trimethylnapthalene (m/z 170)|-|1,2,6-Trimethylnapthalene (m/z 170)|tmn126|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|tmn127_167_126|tmn127_167_126|Coelution 1,2,7-trimethylnaphthalene + 1,6,7-trimethylnaphthalene + 1,2,6-trimethylnaphthalene (m/z 170)|-|Coelution 1,2,7-trimethylnaphthalene + 1,6,7-trimethylnaphthalene + 1,2,6-trimethylnaphthalene (m/z 170)|tmn127_167_126|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|tmn127|tmn127|1,2,7-trimethylnaphthalene (m/z 170)|-|1,2,7-trimethylnaphthalene (m/z 170)|tmn127|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|tmn135|tmn135|1,3,5-Trimethylnaphthalene (m/z 170)|-|1,3,5-Trimethylnaphthalene (m/z 170)|tmn135|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|tmn136|tmn136|1,3,6-trimethylnaphthalene (m/z 170)|-|1,3,6-trimethylnaphthalene (m/z 170)|tmn136|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|tmn137|tmn137|1,3,7-trimethylnaphthalene (m/z 170)|-|1,3,7-trimethylnaphthalene (m/z 170)|tmn137|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|tmn146_135|tmn146_135|Coelution 1,4,6-trimethylnaphthalene + 1,3,5-trimethylnaphthalene (m/z 170)|-|Coelution 1,4,6-trimethylnaphthalene + 1,3,5-trimethylnaphthalene (m/z 170)|tmn146_135|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|tmn146|tmn146|1,4,6-Trimethylnaphthalene (m/z 170)|-|1,4,6-Trimethylnaphthalene (m/z 170)|tmn146|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|tmn167_126|tmn167_126|Coelution 1,6,7-trimethylnaphthalene + 1,2,6-trimethylnaphthalene (m/z 170)|-|Coelution 1,6,7-trimethylnaphthalene + 1,2,6-trimethylnaphthalene (m/z 170)|tmn167_126|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|tmn167_127|tmn167_127|Coelution 1,6,7+1,2,7-Trimethylnapthalene (m/z 170)|-|Coelution 1,6,7+1,2,7-Trimethylnapthalene (m/z 170)|tmn167_127|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|tmn167|tmn167|1,6,7-trimethylnaphthalene (m/z 170)|-|1,6,7-trimethylnaphthalene (m/z 170)|tmn167|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|tmn236|tmn236|2,3,6-trimethylnaphthalene (m/z 170)|-|2,3,6-trimethylnaphthalene (m/z 170)|tmn236|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|ttmn1246|ttmn1246|1,2,4,6-Tetramethylnaphthalene (m/z 184)|-|1,2,4,6-Tetramethylnaphthalene (m/z 184)|ttmn1246|Workbook ReferenceValues/Published/AromaticGCMSCompounds.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|

**_This reference value type contains more than 100 entries and is therefore truncated. See the reference-values repository for the complete list._**


# AromaticGCMSCompounds.1.0.0 DDMS Coverage

| DDMS<br>(Domain Data Management Service) | Content Type Name<br>(If empty, the kind is only used by reference) |
|---|---|
| DDMS: [Rock and Fluid Sample (RAFS) DDMS](https://community.opengroup.org/osdu/platform/domain-data-mgmt-services/rock-and-fluid-sample/rafs-ddms-services/-/blob/main/README.md), Version: v0.28<br>Description: _The data footprint declared by the RAFS DDMS as capability._ |  |

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AromaticGCMSCompounds.1.0.0 Usage (Untyped References)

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