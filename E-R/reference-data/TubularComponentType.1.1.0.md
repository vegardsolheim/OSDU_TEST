<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# TubularComponentType [Status: Accepted]
Specifies the types of components that can be used in a tubular string. These are used to specify the type of component and multiple components are used to define a tubular string (Tubular).
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--TubularComponentType:1.1.0`
* Schema status: PUBLISHED
* First deployed with milestone M19, tag v0.22.0
* Governance Authorities: None
* Reference value type, governance model: LOCAL
* Reference value workbook [TubularComponentType.1.xlsx](../../ReferenceValues/Published/TubularComponentType.1.xlsx)
* **Migration Guide (M25.3)** [`osdu:wks:reference-data--TubularComponentType:1.1.0`](../../Guides/MigrationGuides/M25.3/reference-data--TubularComponentType.1.1.0.md)
* **Migration Guide (M19)** [`osdu:wks:reference-data--TubularComponentType:1.0.0` &rarr; `osdu:wks:reference-data--TubularComponentType:1.1.0`](../../Guides/MigrationGuides/M19/reference-data--TubularComponentType.1.0.0.md)
* Link to &rarr; Proposal workbook [schema-TubularComponentType.1.1.0.xlsx](../../Proposals/reference-data/schema-TubularComponentType.1.1.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema TubularComponentType.1.1.0.json](../../Authoring/reference-data/TubularComponentType.1.1.0.json)
* Link to &rarr; [Generated Schema TubularComponentType.1.1.0.json](../../Generated/reference-data/TubularComponentType.1.1.0.json)
* Link to &rarr; [Community Schema Registration Resource TubularComponentType.1.1.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/reference-data/TubularComponentType.1.1.0.json)
* Link to &rarr; [Example Record TubularComponentType.1.1.0.json](../../Examples/reference-data/TubularComponentType.1.1.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams TubularComponentType


## Outgoing Relationships for TubularComponentType

<details><summary>Expand for Outgoing reference-data Relationships for included Fragments</summary>

| Outgoing reference-data Relationships for included Fragments |
|:----:|
| ![AbstractSystemProperties](../_diagrams/FragmentRelations/AbstractSystemProperties.1.0.0.png) |
| ![AbstractCommonResources](../_diagrams/FragmentRelations/AbstractCommonResources.1.0.0.png) |
| ![AbstractReferenceType](../_diagrams/FragmentRelations/AbstractReferenceType.1.0.0.png) |

</details>

![TubularComponentType](../_diagrams/reference-data/TubularComponentType.1.1.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## TubularComponentType Referenced by other Entities

![TubularComponentType](../_diagrams/reference-data/TubularComponentType.1.1.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# TubularComponentType Properties

## 1. Table of TubularComponentType System Properties (Version 1.1.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:reference-data\-\-TubularComponentType:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--TubularComponentType:282efc94-eb90-5bb7-b247-6c2aba07a660|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--TubularComponentType:1.1.0|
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


## 2. Table of TubularComponentType Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.0](../abstract/AbstractCommonResources.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 3. Table of TubularComponentType Data Properties, Section AbstractReferenceType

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


## 4. Table of TubularComponentType Data Properties, Section IndividualProperties


### 4.1. Table of TubularComponentType Data Properties, Section data

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.SectionTypeID<br> &rarr; [TubularSectionType](TubularSectionType.1.0.0.md)| |string|optional|Section Type ID|The tubular section type this tubular component belongs to.|<code>^[\w\-\.]+:reference-data\-\-TubularSectionType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [TubularSectionType](TubularSectionType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 5. Table of TubularComponentType Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Reference Values for TubularComponentType

* Status: Published
* Governance: LOCAL
* The table below **is truncated** and shows only 100 of total 835 values in the reference-values repository's manifest.
* Link to the full reference value manifest for &rarr; [TubularComponentType](../../ReferenceValues/Manifests/reference-data/LOCAL/TubularComponentType.1.json).
* Link to the reference value workbook for &rarr; [TubularComponentType.1.xlsx](../../ReferenceValues/Published/TubularComponentType.1.xlsx).

|`id` with prefix `namespace:reference-data--TubularComponentType:`|Code|Name|NameAlias|Description|InactiveIndicator|SectionTypeID|AttributionAuthority|Source|CommitDate|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|AdjustableUnion|~~AdjustableUnion~~|~~Adjustable Union~~|~~-~~|~~DEPRECATED: Please use Code=&quot;WBEQP.AU&quot; with Name=&quot;AdjustableUnion&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|Anchor-Catcher|~~Anchor-Catcher~~|~~Anchor/Catcher~~|~~-~~|~~DEPRECATED: Please use Code=&quot;WBEQP.AC&quot; with Name=&quot;AnchorCatcher&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|AnchorSealAssembly|~~AnchorSealAssembly~~|~~Anchor Seal Assembly~~|~~-~~|~~DEPRECATED: Please use Code=&quot;WBEQP.ASA&quot; with Name=&quot;AnchorSealAssembly&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|AnnularDumpValve|~~AnnularDumpValve~~|~~Annular Dump Valve~~|~~-~~|~~DEPRECATED: Please use Code=&quot;WBEQP.ADV&quot; with Name=&quot;AnnularDumpValve&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|AnnularIsolationValve|~~AnnularIsolationValve~~|~~Annular Isolation Valve~~|~~-~~|~~DEPRECATED: Please use Code=&quot;WBEQP.AIV&quot; with Name=&quot;AnnularIsolationValve&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|AnnularSafetyValvePacker|~~AnnularSafetyValvePacker~~|~~Annular Safety Valve Packer~~|~~-~~|~~DEPRECATED: Please use Code=&quot;PKR.ASVP&quot; with Name=&quot;AnnularSafetyValvePacker&quot; instead.~~|~~True~~|~~TubularSectionType:Packer:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|AnnulusBarrier|~~AnnulusBarrier~~|~~Annulus Barrier~~|~~-~~|~~DEPRECATED: Please use Code=&quot;PKR.AB&quot; with Name=&quot;AnnulusBarrier&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|BackFlowValve|~~BackFlowValve~~|~~Back Flow Valve~~|~~-~~|~~DEPRECATED: Please use Code=&quot;WBEQP.BFV&quot; with Name=&quot;BackFlowValve&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|BackPressureValve|~~BackPressureValve~~|~~Back Pressure Valve~~|~~-~~|~~DEPRECATED: Please use Code=&quot;WBEQP.BPV&quot; with Name=&quot;BackPressureValve&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|BallShearSub|~~BallShearSub~~|~~Ball Shear Sub~~|~~-~~|~~DEPRECATED: Please use Code=&quot;WBEQP.BSS&quot; with Name=&quot;BallShearSub&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|BlankingSleeve|~~BlankingSleeve~~|~~Blanking Sleeve~~|~~-~~|~~DEPRECATED: Please use Code=&quot;WBEQP.BLS&quot; with Name=&quot;BlankingSleeve&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|BlastJoints|~~BlastJoints~~|~~Blast Joint(s)~~|~~-~~|~~DEPRECATED: Please use Code=&quot;WBEQP.BJ&quot; with Name=&quot;BlastJoints&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|BlindPipe|~~BlindPipe~~|~~Blind Pipe~~|~~-~~|~~DEPRECATED: Please use Code=&quot;CAS.BLP&quot; with Name=&quot;BlindPipe&quot; instead.~~|~~True~~|~~TubularSectionType:Casing:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|BollWeevil|~~BollWeevil~~|~~Boll Weevil~~|~~-~~|~~DEPRECATED: Please use Code=&quot;HGR.BOLW&quot; with Name=&quot;BollWeevil&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|BottomHoleSpring|~~BottomHoleSpring~~|~~Bottom Hole Spring~~|~~-~~|~~DEPRECATED: Please use Code=&quot;WBEQP.BHS&quot; with Name=&quot;BottomHoleSpring&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|BridgePlug|~~BridgePlug~~|~~Bridge Plug~~|~~-~~|~~DEPRECATED: Please use Code=&quot;WBEQP.BRP&quot; with Name=&quot;BridgePlug&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|BullNose|~~BullNose~~|~~Bull Nose~~|~~-~~|~~DEPRECATED: Please use Code=&quot;BIT.BN&quot; with Name=&quot;BullNose&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|BullPlug|~~BullPlug~~|~~Bull Plug~~|~~-~~|~~DEPRECATED: Please use Code=&quot;WBEQP.BUP&quot; with Name=&quot;BullPlug&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|BurstDisc|~~BurstDisc~~|~~Burst Disc~~|~~-~~|~~DEPRECATED: Please use Code=&quot;WBEQP.BD&quot; with Name=&quot;BurstDisc&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|CasingCollar|~~CasingCollar~~|~~Casing Collar~~|~~-~~|~~DEPRECATED: Please use Code=&quot;CAS.CC&quot; with Name=&quot;CasingCollar&quot; instead.~~|~~True~~|~~TubularSectionType:Casing:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|CasingExternalPacker|~~CasingExternalPacker~~|~~Casing External Packer~~|~~-~~|~~DEPRECATED: Please use Code=&quot;PKR.CEP&quot; with Name=&quot;CasingExternalPacker&quot; instead.~~|~~True~~|~~TubularSectionType:Packer:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|CasingHeadHousing|~~CasingHeadHousing~~|~~Casing Head Housing~~|~~-~~|~~DEPRECATED: Please use Code=&quot;CAS.CHHS&quot; with Name=&quot;CasingHeadHousing&quot; instead.~~|~~True~~|~~TubularSectionType:Casing:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|CasingMLSHanger|~~CasingMLSHanger~~|~~Casing MLS Hanger~~|~~-~~|~~DEPRECATED: Please use Code=&quot;CAS.MLSHA&quot; with Name=&quot;CasingMLSHanger&quot; instead.~~|~~True~~|~~TubularSectionType:Hangers:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|CasingMLSRunningTool|~~CasingMLSRunningTool~~|~~Casing MLS Running Tool~~|~~-~~|~~DEPRECATED: Please use Code=&quot;CAS.MLSRT&quot; with Name=&quot;CasingMLSRunningTool&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|CasingPatch|~~CasingPatch~~|~~Casing Patch~~|~~-~~|~~DEPRECATED: Please use Code=&quot;CAS.CPTCH&quot; with Name=&quot;InternalCasingPatch&quot; instead.~~|~~True~~|~~TubularSectionType:Casing:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|CasingScraper|~~CasingScraper~~|~~Casing Scraper~~|~~-~~|~~DEPRECATED: Please use Code=&quot;SRP.SRP&quot; with Name=&quot;CasingScraper&quot; instead.~~|~~True~~|~~TubularSectionType:CasingScraper:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|CasingSealbore|~~CasingSealbore~~|~~Casing Sealbore~~|~~-~~|~~DEPRECATED: Please use Code=&quot;WBEQP.CSB&quot; with Name=&quot;CasingSealbore&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|CasingSwivel|~~CasingSwivel~~|~~Casing Swivel~~|~~-~~|~~DEPRECATED: Please use Code=&quot;CAS.CSW&quot; with Name=&quot;CasingSwivel&quot; instead.~~|~~True~~|~~TubularSectionType:Casing:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|Casing|~~Casing~~|~~Casing~~|~~-~~|~~DEPRECATED: Please use Code=&quot;CAS.CAS&quot; with Name=&quot;Casing&quot; instead.~~|~~True~~|~~TubularSectionType:Casing:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|CementRetainer|~~CementRetainer~~|~~Cement Retainer~~|~~-~~|~~DEPRECATED: Please use Code=&quot;WBEQP.RET&quot; with Name=&quot;CementRetainer&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|CementStageTool|~~CementStageTool~~|~~Cement Stage Tool~~|~~-~~|~~DEPRECATED: Please use Code=&quot;WBEQP.CST&quot; with Name=&quot;CementStageTool&quot; instead.~~|~~True~~|~~TubularSectionType:Casing:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|ChemicalInjectionValve|~~ChemicalInjectionValve~~|~~Chemical Injection Valve~~|~~-~~|~~DEPRECATED: Please use Code=&quot;WBEQP.CIV&quot; with Name=&quot;ChemicalInjectionValve&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|ChokeSleeve|~~ChokeSleeve~~|~~Choke Sleeve~~|~~-~~|~~DEPRECATED: Please use Code=&quot;WBEQP.CS&quot; with Name=&quot;ChokeSleeve&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|CirculatingSleeve|~~CirculatingSleeve~~|~~Circulating Sleeve~~|~~-~~|~~DEPRECATED: Please use Code=&quot;WBEQP.CSL&quot; with Name=&quot;CirculatingSleeve&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|CirculatingString|~~CirculatingString~~|~~Circulating String~~|~~-~~|~~DEPRECATED: Please use Code=&quot;WBEQP.CS&quot; with Name=&quot;ChokeSleeve&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|CollarLatch|~~CollarLatch~~|~~Collar Latch~~|~~-~~|~~DEPRECATED: Please use Code=&quot;WBEQP.CL&quot; with Name=&quot;CollarLatch&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|CommunicationCoupling|~~CommunicationCoupling~~|~~Communication Coupling~~|~~-~~|~~DEPRECATED: Please use Code=&quot;CAS.CC&quot; with Name=&quot;CasingCollar&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|Conductor.StovePipe|~~Conductor.StovePipe~~|~~Conductor. Stove Pipe~~|~~-~~|~~DEPRECATED: Please use Code=&quot;CAS.COSP&quot; with Name=&quot;ConductorStovePipe&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|Connector.Collar.Coupling|~~Connector.Collar.Coupling~~|~~Connector. Collar. Coupling~~|~~-~~|~~DEPRECATED: Please use Code=&quot;CAS.CONCO&quot; with Name=&quot;ConnectorCollarCoupling&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|ControlLineAnchor|~~ControlLineAnchor~~|~~Control Line Anchor~~|~~-~~|~~DEPRECATED: Please use Code=&quot;WBEQP.CLA&quot; with Name=&quot;ControlLineAnchor&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|CrossoverDiameterChangeDown|~~CrossoverDiameterChangeDown~~|~~Crossover (diameter change) down~~|~~-~~|~~DEPRECATED: Please use Code=&quot;CAS.XOD&quot; with Name=&quot;CrossoverDiameterChangeDown&quot; instead.~~|~~True~~|~~TubularSectionType:Casing:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|CrossoverDiameterChangeUp|~~CrossoverDiameterChangeUp~~|~~Crossover (diameter change) up~~|~~-~~|~~DEPRECATED: Please use Code=&quot;CAS.XOU&quot; with Name=&quot;CrossoverDiameterChangeUp&quot; instead.~~|~~True~~|~~TubularSectionType:Casing:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|CrossoverThreadChange|~~CrossoverThreadChange~~|~~Crossover (thread change)~~|~~-~~|~~DEPRECATED: Please use Code=&quot;CAS.XOT&quot; with Name=&quot;CrossoverThreadChange&quot; instead.~~|~~True~~|~~TubularSectionType:Casing:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|DebraSealPacker|~~DebraSealPacker~~|~~Debra Seal Packer~~|~~-~~|~~DEPRECATED: Please use Code=&quot;PKR.DSP&quot; with Name=&quot;DebrisSealPacker&quot; instead.~~|~~True~~|~~TubularSectionType:Packer:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|DebrisSub|~~DebrisSub~~|~~Debris Sub~~|~~-~~|~~DEPRECATED: Please use Code=&quot;BS.DS&quot; with Name=&quot;DartSub&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|Deflector|~~Deflector~~|~~Deflector~~|~~-~~|~~DEPRECATED: Please use Code=&quot;WBEQP.DEF&quot; with Name=&quot;Deflector&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|DisappointmentPlug|~~DisappointmentPlug~~|~~Disappointment Plug~~|~~-~~|~~DEPRECATED: Please use Code=&quot;WBEQP.DSPG&quot; with Name=&quot;DisappointmentPlug&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|DragSpring|~~DragSpring~~|~~Drag Spring~~|~~-~~|~~DEPRECATED: Please use Code=&quot;PKR.DSP&quot; with Name=&quot;DebrisSealPacker&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|DrillableBridgePlug|~~DrillableBridgePlug~~|~~Drillable Bridge Plug~~|~~-~~|~~DEPRECATED: Please use Code=&quot;WBEQP.DBP&quot; with Name=&quot;DrillableBridgePlug&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|DualPacker|~~DualPacker~~|~~Dual Packer~~|~~-~~|~~DEPRECATED: Please use Code=&quot;PKR.DPK&quot; with Name=&quot;DualPacker&quot; instead.~~|~~True~~|~~TubularSectionType:Packer:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|DualPackOffTubingHanger|~~DualPackOffTubingHanger~~|~~Dual Pack Off Tubing Hanger~~|~~-~~|~~DEPRECATED: Please use Code=&quot;HGR.DPOTH&quot; with Name=&quot;DualPackOffTubingHanger&quot; instead.~~|~~True~~|~~TubularSectionType:Hangers:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|DualTubingHanger|~~DualTubingHanger~~|~~Dual Tubing Hanger~~|~~-~~|~~DEPRECATED: Please use Code=&quot;WBEQP.DTH&quot; with Name=&quot;DualTubingHanger&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|DualTubing|~~DualTubing~~|~~Dual Tubing~~|~~-~~|~~DEPRECATED: Please use Code=&quot;HGR.DUAL&quot; with Name=&quot;DualTubing&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|EntryGuide_HalfMuleShoe|~~EntryGuide_HalfMuleShoe~~|~~Entry Guide_Half Mule Shoe~~|~~-~~|~~DEPRECATED: Please use Code=&quot;WBEQP.EGMS&quot; with Name=&quot;EntryGuideHalfMuleShoe&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|EqualisingSub|~~EqualisingSub~~|~~Equalising Sub~~|~~-~~|~~DEPRECATED: Please use Code=&quot;WBEQP.EQSU&quot; with Name=&quot;EqualisingSub&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|ESPPacker|~~ESPPacker~~|~~ESP Packer~~|~~-~~|~~DEPRECATED: Please use Code=&quot;ESP.ESP&quot; with Name=&quot;ElectricalSubmersiblePump&quot; instead.~~|~~True~~|~~TubularSectionType:Packer:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|ExitSub|~~ExitSub~~|~~Exit Sub~~|~~-~~|~~DEPRECATED: Please use Code=&quot;CAS.EXSU&quot; with Name=&quot;ExitSub&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|ExpandableSolidCasing|~~ExpandableSolidCasing~~|~~Expandable Solid Casing~~|~~-~~|~~DEPRECATED: Please use Code=&quot;CAS.ESC&quot; with Name=&quot;ExpandableSolidCasing&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|ExpansionJointWithNipple|~~ExpansionJointWithNipple~~|~~Expansion Joint With Nipple~~|~~-~~|~~DEPRECATED: Please use Code=&quot;WBEQP.EJN&quot; with Name=&quot;ExpansionJointWithNipple&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|ExpansionJoint|~~ExpansionJoint~~|~~Expansion Joint~~|~~-~~|~~DEPRECATED: Please use Code=&quot;WBEQP.EJ&quot; with Name=&quot;ExpansionJoint&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|Extenda|~~Extenda~~|~~Extenda~~|~~-~~|~~DEPRECATED: Please use Code=&quot;PBR.EXT&quot; with Name=&quot;Extenda&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|ExtendedNeck|~~ExtendedNeck~~|~~Extended neck~~|~~-~~|~~DEPRECATED: Please use Code=&quot;HGR.EXTN&quot; with Name=&quot;ExtendedNeck&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|ExternalCasingPatch|~~ExternalCasingPatch~~|~~External casing Patch~~|~~-~~|~~DEPRECATED: Please use Code=&quot;CAS.CASE&quot; with Name=&quot;ExternalCasingPatch&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|ExtraLongTubingSealReceptacle|~~ExtraLongTubingSealReceptacle~~|~~Extra Long Tubing Seal Receptacle~~|~~-~~|~~DEPRECATED: Please use Code=&quot;PBR.ELTSR&quot; with Name=&quot;ExtraLongTubingSealReceptacle&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|FilterUnit|~~FilterUnit~~|~~Filter Unit~~|~~-~~|~~DEPRECATED: Please use Code=&quot;WBEQP.FU&quot; with Name=&quot;FilterUnit&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|FlagJoint|~~FlagJoint~~|~~Flag Joint~~|~~-~~|~~DEPRECATED: Please use Code=&quot;FISH.FJ&quot; with Name=&quot;FishingJar&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|FlexLockTubingHanger|~~FlexLockTubingHanger~~|~~Flex Lock Tubing Hanger~~|~~-~~|~~DEPRECATED: Please use Code=&quot;HGR.FLTH&quot; with Name=&quot;FlexLockTubingHanger&quot; instead.~~|~~True~~|~~TubularSectionType:Hangers:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|FloatCollar|~~FloatCollar~~|~~Float Collar~~|~~-~~|~~DEPRECATED: Please use Code=&quot;FCL.FCL&quot; with Name=&quot;FloatCollar&quot; instead.~~|~~True~~|~~TubularSectionType:FloatCollar:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|FlowCoupling|~~FlowCoupling~~|~~Flow Coupling~~|~~-~~|~~DEPRECATED: Please use Code=&quot;WBEQP.FC&quot; with Name=&quot;FlowCoupling&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|FlutedCentralizer|~~FlutedCentralizer~~|~~Fluted Centralizer~~|~~-~~|~~DEPRECATED: Please use Code=&quot;WBEQP.FLC&quot; with Name=&quot;FlutedCentralizer&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|FracPlug|~~FracPlug~~|~~Frac Plug~~|~~-~~|~~DEPRECATED: Please use Code=&quot;WBEQP.FP&quot; with Name=&quot;FracPlug&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|GasAnchorAdapterSub|~~GasAnchorAdapterSub~~|~~Gas Anchor Adapter Sub~~|~~-~~|~~DEPRECATED: Please use Code=&quot;WBEQP.GAAS&quot; with Name=&quot;GasAnchorAdapterSub&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|GasAnchorBullPlug|~~GasAnchorBullPlug~~|~~Gas Anchor Bull Plug~~|~~-~~|~~DEPRECATED: Please use Code=&quot;WBEQP.GABP&quot; with Name=&quot;GasAnchorBullPlug&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|GasAnchor|~~GasAnchor~~|~~Gas Anchor~~|~~-~~|~~DEPRECATED: Please use Code=&quot;WBEQP.GA&quot; with Name=&quot;GasAnchor&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|GaugeCarrier|~~GaugeCarrier~~|~~Gauge Carrier~~|~~-~~|~~DEPRECATED: Please use Code=&quot;WBEQP.GC&quot; with Name=&quot;GaugeCarrier&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|GravelPacker|~~GravelPacker~~|~~Gravel Packer~~|~~-~~|~~DEPRECATED: Please use Code=&quot;PKR.GP&quot; with Name=&quot;GravelPacker&quot; instead.~~|~~True~~|~~TubularSectionType:Packer:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|GravelPackExtension|~~GravelPackExtension~~|~~Gravel Pack Extension~~|~~-~~|~~DEPRECATED: Please use Code=&quot;WBEQP.GPE&quot; with Name=&quot;GravelPackExtension&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|GravelpackO-RingSub|~~GravelpackO-RingSub~~|~~Gravelpack O-Ring Sub~~|~~-~~|~~DEPRECATED: Please use Code=&quot;WBEQP.GPOS&quot; with Name=&quot;GravelPackORingSub&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|GravelPackSealbore|~~GravelPackSealbore~~|~~Gravel Pack Sealbore~~|~~-~~|~~DEPRECATED: Please use Code=&quot;WBEQP.GPS&quot; with Name=&quot;GravelPackSealbore&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|GuideString|~~GuideString~~|~~Guide String~~|~~-~~|~~DEPRECATED: Please use Code=&quot;WBEQP.GS&quot; with Name=&quot;GuideString&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|GunBullNose|~~GunBullNose~~|~~Gun Bull Nose~~|~~-~~|~~DEPRECATED: Please use Code=&quot;WBEQP.GBN&quot; with Name=&quot;GunBullNose&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|GunRelease|~~GunRelease~~|~~Gun Release~~|~~-~~|~~DEPRECATED: Please use Code=&quot;WBEQP.TGR&quot; with Name=&quot;GunRelease&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|HoledCasing|~~HoledCasing~~|~~Holed Casing~~|~~-~~|~~DEPRECATED: Please use Code=&quot;CAS.HC&quot; with Name=&quot;HoledCasing&quot; instead.~~|~~True~~|~~TubularSectionType:Casing:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|HotOilCirculatingString|~~HotOilCirculatingString~~|~~Hot Oil Circulating String~~|~~-~~|~~DEPRECATED: Please use Code=&quot;CAS.HOCS&quot; with Name=&quot;HotOilCirculatingString&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|HydraulicPacker|~~HydraulicPacker~~|~~Hydraulic Packer~~|~~-~~|~~DEPRECATED: Please use Code=&quot;IWT.HYD&quot; with Name=&quot;Hydraulic&quot; instead.~~|~~True~~|~~TubularSectionType:Packer:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|IndicatingSub|~~IndicatingSub~~|~~Indicating Sub~~|~~-~~|~~DEPRECATED: Please use Code=&quot;WBEQP.IS&quot; with Name=&quot;IndicatingSub&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|InflatablePacker|~~InflatablePacker~~|~~Inflatable Packer~~|~~-~~|~~DEPRECATED: Please use Code=&quot;PKR.INFP&quot; with Name=&quot;InflatablePacker&quot; instead.~~|~~True~~|~~TubularSectionType:Packer:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|InjectThroughPacker|~~InjectThroughPacker~~|~~Inject through Packer~~|~~-~~|~~DEPRECATED: Please use Code=&quot;PKR.INJP&quot; with Name=&quot;InjectThroughPacker&quot; instead.~~|~~True~~|~~TubularSectionType:Packer:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|IsolationValve|~~IsolationValve~~|~~Isolation Valve~~|~~-~~|~~DEPRECATED: Please use Code=&quot;WBEQP.IV&quot; with Name=&quot;IsolationValve&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|KillValve|~~KillValve~~|~~Kill Valve~~|~~-~~|~~DEPRECATED: Please use Code=&quot;WBEQP.KV&quot; with Name=&quot;KillValve&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|KnockOutIsolationValve|~~KnockOutIsolationValve~~|~~Knock Out Isolation Valve~~|~~-~~|~~DEPRECATED: Please use Code=&quot;WBEQP.KOIV&quot; with Name=&quot;KnockOutIsolationValve&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|LandingCollar|~~LandingCollar~~|~~Landing Collar~~|~~-~~|~~DEPRECATED: Please use Code=&quot;CAS.LC&quot; with Name=&quot;LandingCollar&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|LateralWindow|~~LateralWindow~~|~~Lateral Window~~|~~-~~|~~DEPRECATED: Please use Code=&quot;CAS.LW&quot; with Name=&quot;LateralWindow&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|Launcher|~~Launcher~~|~~Launcher~~|~~-~~|~~DEPRECATED: Please use Code=&quot;CAS.LA&quot; with Name=&quot;Launcher&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|LinerBallCatcherSub|~~LinerBallCatcherSub~~|~~Liner Ball catcher Sub~~|~~-~~|~~DEPRECATED: Please use Code=&quot;CAS.LBCS&quot; with Name=&quot;LinerBallcatcherSub&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|LinerBullnose|~~LinerBullnose~~|~~Liner Bullnose~~|~~-~~|~~DEPRECATED: Please use Code=&quot;CAS.LBULL&quot; with Name=&quot;LinerBullnose&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|LinerCollar|~~LinerCollar~~|~~Liner Collar~~|~~-~~|~~DEPRECATED: Please use Code=&quot;CAS.LIC&quot; with Name=&quot;LinerCollar&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|LinerDrop-offTool|~~LinerDrop-offTool~~|~~Liner Drop-off Tool~~|~~-~~|~~DEPRECATED: Please use Code=&quot;CAS.LDOT&quot; with Name=&quot;LinerDropoffTool&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|LinerFlapperValve|~~LinerFlapperValve~~|~~Liner Flapper Valve~~|~~-~~|~~DEPRECATED: Please use Code=&quot;CAS.LFLV&quot; with Name=&quot;LinerFlapperValve&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|LinerWWS|~~LinerWWS~~|~~Liner (WWS)~~|~~-~~|~~DEPRECATED: Please use Code=&quot;CAS.LWWS&quot; with Name=&quot;LinerWWS&quot; instead.~~|~~True~~|~~TubularSectionType:WellboreEquipment:~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularComponentType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|

**_This reference value type contains more than 100 entries and is therefore truncated. See the reference-values repository for the complete list._**


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# TubularComponentType.1.1.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Referred to by | [CasingComponentCatalog.1.0.0](CasingComponentCatalog.1.0.0.md) | TubularComponentConnectionTypeID | one |  |
| Referred to by | [TubularComponent.1.0.0](../work-product-component/TubularComponent.1.0.0.md) | TubularComponentTypeID | one |  |
| Referred to by | [TubularComponent.1.1.0](../work-product-component/TubularComponent.1.1.0.md) | TubularComponentTypeID | one |  |
| Referred to by | [TubularComponent.1.2.0](../work-product-component/TubularComponent.1.2.0.md) | TubularComponentTypeID | one |  |
| Referred to by | [TubularComponent.1.3.0](../work-product-component/TubularComponent.1.3.0.md) | TubularComponentTypeID | one |  |
| Referred to by | [TubularComponent.2.0.0](../master-data/TubularComponent.2.0.0.md) | TubularComponentTypeID | one |  |
| Referred to by | [TubularComponent.2.1.0](../master-data/TubularComponent.2.1.0.md) | TubularComponentTypeID | one |  |
| Referred to by | [TubularComponent.2.2.0](../master-data/TubularComponent.2.2.0.md) | TubularComponentTypeID | one |  |
| Referred to by | [TubularComponent.2.3.0](../master-data/TubularComponent.2.3.0.md) | TubularComponentTypeID | one |  |
| Referred to by | [TubularComponent.2.4.0](../master-data/TubularComponent.2.4.0.md) | TubularComponentTypeID | one |  |

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# TubularComponentType.1.1.0 Usage (Untyped References)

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
_**Copyright 2023, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._