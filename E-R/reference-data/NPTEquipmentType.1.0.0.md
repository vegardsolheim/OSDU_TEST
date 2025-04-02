<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# NPTEquipmentType [Status: Accepted]
Non-Productive Time Equipment Type - types of Rig/Work Unit, other Surface and Downhole Equipment list whose failure may cause NPT
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--NPTEquipmentType:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M25.5, tag v0.28.5
* Governance Authorities: OSDU
* Reference value type, governance model: OPEN
* Reference value workbook [NPTEquipmentType.1.xlsx](../../ReferenceValues/Authoring/NPTEquipmentType.1.xlsx)
* Link to &rarr; Proposal workbook [schema-NPTEquipmentType.1.0.0.xlsx](../../Proposals/reference-data/schema-NPTEquipmentType.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema NPTEquipmentType.1.0.0.json](../../Authoring/reference-data/NPTEquipmentType.1.0.0.json)
* Link to &rarr; [Generated Schema NPTEquipmentType.1.0.0.json](../../Generated/reference-data/NPTEquipmentType.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource NPTEquipmentType.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/reference-data/NPTEquipmentType.1.0.0.json)
* Link to &rarr; [Example Record NPTEquipmentType.1.0.0.json](../../Examples/reference-data/NPTEquipmentType.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams NPTEquipmentType


## Outgoing Relationships for NPTEquipmentType

<details><summary>Expand for Outgoing reference-data Relationships for included Fragments</summary>

| Outgoing reference-data Relationships for included Fragments |
|:----:|
| ![AbstractSystemProperties](../_diagrams/FragmentRelations/AbstractSystemProperties.1.0.0.png) |
| ![AbstractCommonResources](../_diagrams/FragmentRelations/AbstractCommonResources.1.0.0.png) |
| ![AbstractReferenceType](../_diagrams/FragmentRelations/AbstractReferenceType.1.0.0.png) |

</details>

![NPTEquipmentType](../_diagrams/reference-data/NPTEquipmentType.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## NPTEquipmentType Referenced by other Entities

![NPTEquipmentType](../_diagrams/reference-data/NPTEquipmentType.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# NPTEquipmentType Properties

## 1. Table of NPTEquipmentType System Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:reference-data\-\-NPTEquipmentType:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--NPTEquipmentType:dad9b173-4372-5ded-906a-00560892fac9|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--NPTEquipmentType:1.0.0|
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


## 2. Table of NPTEquipmentType Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.0](../abstract/AbstractCommonResources.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 3. Table of NPTEquipmentType Data Properties, Section AbstractReferenceType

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


## 4. Table of NPTEquipmentType Data Properties, Section IndividualProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 5. Table of NPTEquipmentType Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Reference Values for NPTEquipmentType

* Status: Authoring
* Governance: OPEN
* The table below **is truncated** and shows only 100 of total 218 values in the reference-values repository's manifest.
* Link to the full reference value manifest for &rarr; [NPTEquipmentType](../../ReferenceValues/Manifests/reference-data/OPEN/NPTEquipmentType.1.json).
* Link to the reference value workbook for &rarr; [NPTEquipmentType.1.xlsx](../../ReferenceValues/Authoring/NPTEquipmentType.1.xlsx).

|`id` with prefix `namespace:reference-data--NPTEquipmentType:`|Code|Name|NameAlias|Description|ID|InactiveIndicator|AttributionAuthority|Source|CommitDate|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|ACID|ACID|Acid/Stim Unit|-|Acid/Stim Unit|ACID|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|ACS|ACS|Anti Collision System|-|Anti Collision System|ACS|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|AIRS|AIRS|Air Winch/Supply|-|Air Winch/Supply|AIRS|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|ANWNC|ANWNC|Anchor Winch|-|Anchor Winch|ANWNC|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|ASV|ASV|Annular Safety Valve|-|Annular Safety Valve|ASV|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|BAS|BAS|Ballasting System|-|Ballasting System|BAS|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|BCE|BCE|BOP Surface Controls Equipment|-|Blowout Preventer Surface Controls Equipment|BCE|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|BELL|BELL|Bell Nipple/Flowline|-|Bell Nipple/Flowline|BELL|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|BIT|BIT|Bits|-|Bits|BIT|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|BONN|BONN|BOP Ram-type, Bonnets/Doors|-|Blowout Preventer Ram-type, Bonnets/Doors|BONN|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|BOPCT|BOPCT|BOP Recertification|-|Blowout Preventer Recertification|BOPCT|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|BOPSS|BOPSS|BOP Subsurface|-|Blowout Preventer Subsurface|BOPSS|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|BOP|BOP|BOP Surface|-|Blowout Preventer Surface|BOP|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|BPL|BPL|Bridge Plug Casing/Tubing|-|Bridge Plug Casing/Tubing|BPL|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|BTS|BTS|Bulk Transfer System|-|Bulk Transfer System|BTS|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|BTT|BTT|BOP Running/Test Tool|-|Blowout Preventer Running/Test Tool|BTT|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|BWH|BWH|BOP/Wellhead Interface|-|Blowout Preventer/Wellhead Interface|BWH|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|CDSE|CDSE|DrillCollar Slips/Elevator/Clamp|-|DrillCollar Slips/Elevator/Clamp|CDSE|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|CEEX|CEEX|Cementation|-|Cementation|CEEX|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|CEMHD|CEMHD|Cement Head|-|Cement Head|CEMHD|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|CEMST|CEMST|Cement Stage Tool|-|Cement Stage Tool|CEMST|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|CEM|CEM|Cement Unit|-|Cement Unit|CEM|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|CEP|CEP|Cement Plugs|-|Cement Plugs|CEP|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|CEQ|CEQ|Cementation Equipment|-|Cementation Equipment|CEQ|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|CESTNG|CESTNG|Cement Stinger|-|Cement Stinger|CESTNG|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|CHK|CHK|Chicksan|-|Chicksan Line/Equipment|CHK|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|CHOKE|CHOKE|Choke/Kill Manifold|-|Choke/Kill Manifold|CHOKE|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|CIRHD|CIRHD|Circ Head/Device|-|Circ Head/Device|CIRHD|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|CONCK|CONCK|C &amp; K Mini-connectors|-|Choke &amp; Kill Mini-Connectors|CONCK|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|CONDDRV|CONDDRV|Conductor Driving Equipment|-|Conductor Driving Equipment|CONDDRV|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|COND|COND|Conductor|-|Conductor|COND|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|CONRP|CONRP|BOP/LMRP Connector|-|Blowout Preventer/Lower Marine Riser Package Connector|CONRP|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|COREBITS|COREBITS|Coring Bits|-|Coring Bits|COREBITS|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|CORE|CORE|Coring Equipment|-|Coring Equipment|CORE|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|CPACC|CPACC|Completion Accessory|-|Completion Accessory|CPACC|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|CPDHG|CPDHG|Completion Down hole gauges|-|Completion Downhole Gauges|CPDHG|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|CPIT|CPIT|Completion GLM/SSD/Nipples|-|Completion Gaslift Mandrel/Sliding Side Door/Nipples|CPIT|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|CPPCKR|CPPCKR|Completion Packers|-|Completion Packers|CPPCKR|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|CPSSSVT|CPSSSVT|Completion SSSV Tbg retrv|-|Completion SSSV Tbg retrievable|CPSSSVT|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA aae07c97.|2025-04-02T07:47:09+00:00|
|CPSSSVW|CPSSSVW|Completion SSSV W/L retrv|-|Completion SSSV Wireline retrievable|CPSSSVW|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|CPTS|CPTS|Production Test String|-|Production Test String|CPTS|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|CRANE|CRANE|Cranes|-|Cranes|CRANE|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|CRIP|CRIP|CRI Pump|-|Cuttings Re-injection Pump|CRIP|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|CRI|CRI|CRI/Auger Cutting System|-|Cuttings Re-injection/Auger Cutting System|CRI|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|CRWN|CRWN|Crown Block|-|Crown Block|CRWN|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|CSACC|CSACC|Casing Accessory|-|Casing Accessory|CSACC|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|CSCRP|CSCRP|Casing Scraper|-|Casing Scraper|CSCRP|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|CSCTR|CSCTR|Casing Cutter|-|Casing Cutter|CSCTR|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|CSFSH|CSFSH|Casing Fishing Eqp|-|Casing Fishing Equipment|CSFSH|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|CSHNDL|CSHNDL|Casing Handling Equipment|-|Casing Handling Equipment|CSHNDL|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|CSNGP|CSNGP|Casing Pups|-|Casing Pups|CSNGP|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|CSNG|CSNG|Casing|-|Casing|CSNG|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|CSPWR|CSPWR|Casing Power Tong/Assy|-|Casing Power Tong/Assy|CSPWR|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|CTDHL|CTDHL|Coil Tubing Downhole Equipment|-|Coil Tubing Downhole Equipment|CTDHL|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|CTML|CTML|Coil Milling Tools|-|Coil Milling Tools|CTML|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|CTRLE|CTRLE|BOP Subsea Controls Electric|-|Blowout Preventer Subsea Controls Electric|CTRLE|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|CTRLH|CTRLH|BOP Subsea Controls Hydraulic|-|Blowout Preventer Subsea Controls Hydraulic|CTRLH|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|CTRLS|CTRLS|BOP Secondary Controls|-|Blowout Preventer Secondary Controls|CTRLS|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|CTSUR|CTSUR|Coil Tubing Surface Equipment|-|Coil Tubing Surface Equipment|CTSUR|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|DC|DC|Drill Collar|-|Drill Collar|DC|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|DEAD|DEAD|Deadline Anchor|-|Deadline Anchor|DEAD|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|DIRSF|DIRSF|Directional Drill Surface Equip|-|Directional Drill Surface Equip|DIRSF|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|DIR|DIR|Directional Drilling Eqt exc MWD|-|Directional Drilling Eqt exc MWD|DIR|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|DIVCC|DIVCC|Diverter/Slipjoint controls|-|Diverter/Slipjoint controls|DIVCC|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|DIV|DIV|Diverter (incl. Slipjoint)|-|Diverter (incl. Slipjoint)|DIV|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|DLCI|DLCI|Drill Console/Instrumentation|-|Drill Console/Instrumentation|DLCI|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|DL|DL|Drill Line/Cutter/Guide/Clamp|-|Drill Line/Cutter/Guide/Clamp|DL|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|DPE|DPE|Dynamic Positioning Equipment|-|Dynamic Positioning Equipment|DPE|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|DPSE|DPSE|Drill Pipe Slips/Elevator|-|Drill Pipe Slips/Elevator|DPSE|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|DP|DP|Drill Pipe|-|Drill Pipe|DP|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|DSAC|DSAC|Drillstring Accessory|-|Drillstring Accessory|DSAC|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|DVEROV|DVEROV|Diving / ROV|-|Diving / Remote Operated Vehicle|DVEROV|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|DVE|DVE|Diving Equipment|-|Diving Equipment|DVE|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|DWRK|DWRK|Draw Works|-|Draw Works|DWRK|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|ELBR|ELBR|Elmago/Aux/Water Brake|-|Elmago/Aux/Water Brake|ELBR|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|ELCAB|ELCAB|Elect Wireline Cable|-|Elect Wireline Cable|ELCAB|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|ELCSH|ELCSH|Elect W/line Cased Hole Tool|-|Elect W/line Cased Hole Tool|ELCSH|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|ELDPL|ELDPL|Elect W/line DP Conv.Logging|-|Elect W/line DP Conv.Logging|ELDPL|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|ELFST|ELFST|Elect W/line Form Sample Test Tl|-|Elect W/line Form Sample Test Tl|ELFST|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|ELOHT|ELOHT|Elect W/line Open Hole Tool|-|Elect W/line Open Hole Tool|ELOHT|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|ELPPS|ELPPS|Elect W/L Pipe recv/Plug set|-|Elect W/L Pipe recv/Plug set|ELPPS|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|ELPRF|ELPRF|Elect W/line Perforating Equip|-|Elect W/line Perforating Equip|ELPRF|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|ELSLG|ELSLG|Elect W/L Seismic Logging|-|Elect W/L Seismic Logging|ELSLG|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|ELSRF|ELSRF|Elect W/L Surface Equipment|-|Elect W/L Surface Equipment|ELSRF|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|ESP|ESP|ESP|-|Electric Submersible Pump|ESP|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|EXPS|EXPS|Expandable Pipe/ESS|-|Expandable Pipe/Expandable Sand Screen|EXPS|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|FBLDR|FBLDR|Frac Blender|-|Frac Blender|FBLDR|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|FISH|FISH|Fishing Tool|-|Fishing Tool|FISH|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|FOTHR|FOTHR|Frac - Other Equipment|-|Frac - Other Equipment|FOTHR|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|FPMP|FPMP|Frac Pump|-|Frac Pump|FPMP|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|FSV|FSV|BOP Fail Safe Valves|-|Blowout Preventer Fail Safe Valves|FSV|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|FTBLT|FTBLT|Frac T-Belt|-|Frac T-Belt|FTBLT|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|GATEVLV|GATEVLV|Wellhead Gate Valves|-|Wellhead Gate Valves|GATEVLV|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|GEL|GEL|General Rig Elec System|-|General Rig Elec System|GEL|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|GHT|GHT|General Handling Tool|-|General Handling Tool|GHT|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|GRE|GRE|General Rig Surface Equipment|-|General Rig Surface Equipment|GRE|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|GTW|GTW|Guidewire/Tautwire|-|Guidewire/Tautwire|GTW|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|GYRTL|GYRTL|Gyro Tool/Cased Hole|-|Gyro Tool/Cased Hole|GYRTL|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|HEC|HEC|Heave Compensator|-|Heave Compensator|HEC|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|
|HOBN|HOBN|Hole Opener/Bull Nose|-|Hole Opener/Bull Nose|HOBN|False|OSDU|Workbook ReferenceValues/Authoring/NPTEquipmentType.1.xlsx; commit SHA f9ca09c4.|2025-04-01T16:01:34+00:00|

**_This reference value type contains more than 100 entries and is therefore truncated. See the reference-values repository for the complete list._**


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# NPTEquipmentType.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Referred to by | [WellOpsNonProductiveTime.1.0.0](../work-product-component/WellOpsNonProductiveTime.1.0.0.md) | EquipmentFailureTypeID | one |  |

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# NPTEquipmentType.1.0.0 Usage (Untyped References)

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