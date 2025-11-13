<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# TubularSectionType [Status: Accepted]
Used to describe the type of tubular sections.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--TubularSectionType:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M19, tag v0.22.0
* Governance Authorities: None
* Reference value type, governance model: OPEN
* Reference value workbook [TubularSectionType.1.xlsx](../../ReferenceValues/Published/TubularSectionType.1.xlsx)
* **Migration Guide (M25.3)** [`osdu:wks:reference-data--TubularSectionType:1.0.0`](../../Guides/MigrationGuides/M25.3/reference-data--TubularSectionType.1.0.0.md)
* Link to &rarr; Proposal workbook [schema-TubularSectionType.1.0.0.xlsx](../../Proposals/reference-data/schema-TubularSectionType.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema TubularSectionType.1.0.0.json](../../Authoring/reference-data/TubularSectionType.1.0.0.json)
* Link to &rarr; [Generated Schema TubularSectionType.1.0.0.json](../../Generated/reference-data/TubularSectionType.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource TubularSectionType.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/reference-data/TubularSectionType.1.0.0.json)
* Link to &rarr; [Example Record TubularSectionType.1.0.0.json](../../Examples/reference-data/TubularSectionType.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams TubularSectionType


## Outgoing Relationships for TubularSectionType

<details><summary>Expand for Outgoing reference-data Relationships for included Fragments</summary>

| Outgoing reference-data Relationships for included Fragments |
|:----:|
| ![AbstractSystemProperties](../_diagrams/FragmentRelations/AbstractSystemProperties.1.0.0.png) |
| ![AbstractCommonResources](../_diagrams/FragmentRelations/AbstractCommonResources.1.0.0.png) |
| ![AbstractReferenceType](../_diagrams/FragmentRelations/AbstractReferenceType.1.0.0.png) |

</details>

![TubularSectionType](../_diagrams/reference-data/TubularSectionType.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## TubularSectionType Referenced by other Entities

![TubularSectionType](../_diagrams/reference-data/TubularSectionType.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# TubularSectionType Properties

## 1. Table of TubularSectionType System Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:reference-data\-\-TubularSectionType:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--TubularSectionType:759c66ff-426a-5203-915b-d8ac4fcb0216|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--TubularSectionType:1.0.0|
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


## 2. Table of TubularSectionType Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.0](../abstract/AbstractCommonResources.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 3. Table of TubularSectionType Data Properties, Section AbstractReferenceType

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


## 4. Table of TubularSectionType Data Properties, Section IndividualProperties


### 4.1. Table of TubularSectionType Data Properties, Section data

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 5. Table of TubularSectionType Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Reference Values for TubularSectionType

* Status: Published
* Governance: OPEN
* The table below shows all 64 values in the reference-values repository's manifest.
* Link to the full reference value manifest for &rarr; [TubularSectionType](../../ReferenceValues/Manifests/reference-data/OPEN/TubularSectionType.1.json).
* Link to the reference value workbook for &rarr; [TubularSectionType.1.xlsx](../../ReferenceValues/Published/TubularSectionType.1.xlsx).

|`id` with prefix `namespace:reference-data--TubularSectionType:`|Code|Name|NameAlias|Description|ID|InactiveIndicator|AttributionAuthority|Source|CommitDate|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|ACCY|ACCY|Accessory|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"ACCY"<br>&nbsp;&nbsp;}<br>]|Accessory|-|-|OSDU|Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.|2024-12-21T17:41:30+00:00|
|ACC|ACC|Accelerator|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"ACC"<br>&nbsp;&nbsp;}<br>]|Accelerator|-|-|OSDU|Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.|2024-12-21T17:41:30+00:00|
|ANBR|ANBR|AdjustableNearBitReamer|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"ANBR"<br>&nbsp;&nbsp;}<br>]|Adj. Near Bit Reamer|-|-|OSDU|Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.|2024-12-21T17:41:30+00:00|
|AS|AS|AnchorShoe|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"AS"<br>&nbsp;&nbsp;}<br>]|Anchor Shoe|-|-|OSDU|Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.|2024-12-21T17:41:30+00:00|
|BHM|BHM|MudMotor|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"BHM"<br>&nbsp;&nbsp;}<br>]|Mud Motor|-|-|OSDU|Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.|2024-12-21T17:41:30+00:00|
|BIT|BIT|Bit|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"BIT"<br>&nbsp;&nbsp;}<br>]|Bit|-|-|OSDU|Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.|2024-12-21T17:41:30+00:00|
|BLK|BLK|Block|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"BLK"<br>&nbsp;&nbsp;}<br>]|Block|-|-|OSDU|Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.|2024-12-21T17:41:30+00:00|
|BS|BS|Sub|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"BS"<br>&nbsp;&nbsp;}<br>]|Sub|-|-|OSDU|Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.|2024-12-21T17:41:30+00:00|
|CasingScraper|~~PolishedBoreReceptacles~~|~~Polished Bore Receptacles~~|~~-~~|~~DEPRECATED: Please use Code=&quot;PBR&quot; with Name=&quot;PolishedBoreReceptacles&quot; instead.~~|~~CasingScraper~~|~~True~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|Casing|~~Casing~~|~~Casing~~|~~-~~|~~DEPRECATED: Please use Code=&quot;CAS&quot; with Name=&quot;Casing&quot; instead.~~|~~Casing~~|~~True~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|CAS|CAS|Casing|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"CAS"<br>&nbsp;&nbsp;}<br>]|Casing|-|-|OSDU|Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.|2024-12-21T17:41:30+00:00|
|CBI|CBI|CuttingsBedImpeller|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"CBI"<br>&nbsp;&nbsp;}<br>]|Cuttings Bed Impeller|-|-|OSDU|Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.|2024-12-21T17:41:30+00:00|
|CBL|CBL|CoreBarrel|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"CBL"<br>&nbsp;&nbsp;}<br>]|Core Barrel|-|-|OSDU|Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.|2024-12-21T17:41:30+00:00|
|CEN|CEN|Centralizer|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"CEN"<br>&nbsp;&nbsp;}<br>]|Centralizer|-|-|OSDU|Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.|2024-12-21T17:41:30+00:00|
|CON|CON|Connectors|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"CON"<br>&nbsp;&nbsp;}<br>]|Connectors|-|-|OSDU|Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.|2024-12-21T17:41:30+00:00|
|CPUMP|CPUMP|ConventionalPump|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"CPUMP"<br>&nbsp;&nbsp;}<br>]|Conventional Pump|-|-|OSDU|Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.|2024-12-21T17:41:30+00:00|
|CSH|CSH|CasingShoe|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"CSH"<br>&nbsp;&nbsp;}<br>]|Casing Shoe|-|-|OSDU|Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.|2024-12-21T17:41:30+00:00|
|CT|CT|CoiledTubing|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"CT"<br>&nbsp;&nbsp;}<br>]|Coiled Tubing|-|-|OSDU|Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.|2024-12-21T17:41:30+00:00|
|DC|DC|DrillCollar|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"DC"<br>&nbsp;&nbsp;}<br>]|Drill Collar|-|-|OSDU|Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.|2024-12-21T17:41:30+00:00|
|DIS|DIS|PortCollarDiverterSubCirculatingSub|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"DIS"<br>&nbsp;&nbsp;}<br>]|Port Collar/Diverter Sub/Circulating Sub|-|-|OSDU|Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.|2024-12-21T17:41:30+00:00|
|DP|DP|DrillPipe|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"DP"<br>&nbsp;&nbsp;}<br>]|Drill Pipe|-|-|OSDU|Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.|2024-12-21T17:41:30+00:00|
|ECC|ECC|EccentricStabilizer|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"ECC"<br>&nbsp;&nbsp;}<br>]|Eccentric Stabilizer|-|-|OSDU|Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.|2024-12-21T17:41:30+00:00|
|ESP|ESP|ElectricalSubmersiblePump|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"ESP"<br>&nbsp;&nbsp;}<br>]|Electrical Submersible Pump|-|-|OSDU|Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.|2024-12-21T17:41:30+00:00|
|FCL|FCL|FloatCollar|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"FCL"<br>&nbsp;&nbsp;}<br>]|Float Collar|-|-|OSDU|Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.|2024-12-21T17:41:30+00:00|
|FISHL|FISHL|Fish|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"FISHL"<br>&nbsp;&nbsp;}<br>]|Fish|-|-|OSDU|Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.|2024-12-21T17:41:30+00:00|
|FISH|FISH|FishingTool|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"FISH"<br>&nbsp;&nbsp;}<br>]|Fishing Tool|-|-|OSDU|Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.|2024-12-21T17:41:30+00:00|
|FloatCollar|~~CasingScraper~~|~~Casing Scraper~~|~~-~~|~~DEPRECATED: Please use Code=&quot;SRP&quot; with Name=&quot;CasingScraper&quot; instead.~~|~~FloatCollar~~|~~True~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|GGE|GGE|WellheadGauges|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"GGE"<br>&nbsp;&nbsp;}<br>]|Wellhead Gauges|-|-|OSDU|Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.|2024-12-21T17:41:30+00:00|
|GPSCRN|GPSCRN|SandControlScreen|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"GPSCRN"<br>&nbsp;&nbsp;}<br>]|Sand Control Screen|-|-|OSDU|Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.|2024-12-21T17:41:30+00:00|
|Hangers|~~FloatCollar~~|~~Float Collar~~|~~-~~|~~DEPRECATED: Please use Code=&quot;FCL&quot; with Name=&quot;FloatCollar&quot; instead.~~|~~Hangers~~|~~True~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|HGR|HGR|Hangers|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"HGR"<br>&nbsp;&nbsp;}<br>]|Hangers|-|-|OSDU|Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.|2024-12-21T17:41:30+00:00|
|HLP|HLP|HydraulicLiftPump|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"HLP"<br>&nbsp;&nbsp;}<br>]|Hydraulic Lift Pump|-|-|OSDU|Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.|2024-12-21T17:41:30+00:00|
|HOO|HOO|HoleOpener|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"HOO"<br>&nbsp;&nbsp;}<br>]|Hole Opener|-|-|OSDU|Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.|2024-12-21T17:41:30+00:00|
|HVL|HVL|HydraulicValve|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"HVL"<br>&nbsp;&nbsp;}<br>]|Hydraulic Valve|-|-|OSDU|Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.|2024-12-21T17:41:30+00:00|
|HW|HW|HeavyWeight|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"HW"<br>&nbsp;&nbsp;}<br>]|Heavy Weight|-|-|OSDU|Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.|2024-12-21T17:41:30+00:00|
|IBS|IBS|Stabilizer|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"IBS"<br>&nbsp;&nbsp;}<br>]|Stabilizer|-|-|OSDU|Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.|2024-12-21T17:41:30+00:00|
|INS|INS|DownholeInstrument|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"INS"<br>&nbsp;&nbsp;}<br>]|Downhole Instrument|-|-|OSDU|Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.|2024-12-21T17:41:30+00:00|
|IWT|IWT|IntelligentWellTool|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"IWT"<br>&nbsp;&nbsp;}<br>]|Intelligent Well Tool|-|-|OSDU|Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.|2024-12-21T17:41:30+00:00|
|JAR|JAR|Jar|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"JAR"<br>&nbsp;&nbsp;}<br>]|Jar|-|-|OSDU|Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.|2024-12-21T17:41:30+00:00|
|MNDRL|MNDRL|Mandrel|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"MNDRL"<br>&nbsp;&nbsp;}<br>]|Mandrel|-|-|OSDU|Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.|2024-12-21T17:41:30+00:00|
|MWD|MWD|MWD|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"MWD"<br>&nbsp;&nbsp;}<br>]|MWD|-|-|OSDU|Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.|2024-12-21T17:41:30+00:00|
|OH|OH|OpenHole|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"OH"<br>&nbsp;&nbsp;}<br>]|Open Hole|-|-|OSDU|Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.|2024-12-21T17:41:30+00:00|
|Packer|~~Packer~~|~~Packer~~|~~-~~|~~DEPRECATED: Please use Code=&quot;PKR&quot; with Name=&quot;Packer&quot; instead.~~|~~Packer~~|~~True~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|PBR|PBR|PolishedBoreReceptacles|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"PBR"<br>&nbsp;&nbsp;}<br>]|Polished Bore Receptacles|-|-|OSDU|Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.|2024-12-21T17:41:30+00:00|
|PCP|PCP|ProgressingCavityPump|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"PCP"<br>&nbsp;&nbsp;}<br>]|Progressing Cavity Pump|-|-|OSDU|Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.|2024-12-21T17:41:30+00:00|
|PKR|PKR|Packer|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"PKR"<br>&nbsp;&nbsp;}<br>]|Packer|-|-|OSDU|Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.|2024-12-21T17:41:30+00:00|
|PolishedBoreReceptacles|~~Hangers~~|~~Hangers~~|~~-~~|~~DEPRECATED: Please use Code=&quot;HGR&quot; with Name=&quot;Hangers&quot; instead.~~|~~PolishedBoreReceptacles~~|~~True~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|REC|REC|Recorder|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"REC"<br>&nbsp;&nbsp;}<br>]|Recorder|-|-|OSDU|Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.|2024-12-21T17:41:30+00:00|
|ROD|ROD|PumpRod|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"ROD"<br>&nbsp;&nbsp;}<br>]|Pump Rod|-|-|OSDU|Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.|2024-12-21T17:41:30+00:00|
|RSR|RSR|Riser|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"RSR"<br>&nbsp;&nbsp;}<br>]|Riser|-|-|OSDU|Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.|2024-12-21T17:41:30+00:00|
|RST|RST|RotatingShutinTool|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"RST"<br>&nbsp;&nbsp;}<br>]|Rotating Shut in Tool|-|-|OSDU|Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.|2024-12-21T17:41:30+00:00|
|SJT|SJT|SafetyJoint|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"SJT"<br>&nbsp;&nbsp;}<br>]|Safety Joint|-|-|OSDU|Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.|2024-12-21T17:41:30+00:00|
|SRP|SRP|CasingScraper|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"SRP"<br>&nbsp;&nbsp;}<br>]|Casing Scraper|-|-|OSDU|Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.|2024-12-21T17:41:30+00:00|
|SSSV|SSSV|SubSurfaceSafetyValve|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"SSSV"<br>&nbsp;&nbsp;}<br>]|Sub-Surface Safety Valve|-|-|OSDU|Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.|2024-12-21T17:41:30+00:00|
|TBG|TBG|Tubing|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"TBG"<br>&nbsp;&nbsp;}<br>]|Tubing|-|-|OSDU|Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.|2024-12-21T17:41:30+00:00|
|TRC|TRC|TreeComponents|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"TRC"<br>&nbsp;&nbsp;}<br>]|Tree Components|-|-|OSDU|Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.|2024-12-21T17:41:30+00:00|
|UMB|UMB|Umbilical|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"UMB"<br>&nbsp;&nbsp;}<br>]|Umbilical|-|-|OSDU|Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.|2024-12-21T17:41:30+00:00|
|Unknown|~~WellboreEquipment~~|~~Wellbore Equipment~~|~~-~~|~~DEPRECATED: Please use Code=&quot;WBEQP&quot; with Name=&quot;WellboreEquipment&quot; instead.~~|~~Unknown~~|~~True~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|UNK|UNK|Unknown|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"UNK"<br>&nbsp;&nbsp;}<br>]|Unknown|-|-|OSDU|Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.|2024-12-21T17:41:30+00:00|
|UNR|UNR|Underreamer|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"UNR"<br>&nbsp;&nbsp;}<br>]|Underreamer|-|-|OSDU|Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.|2024-12-21T17:41:30+00:00|
|VLV|VLV|Valves|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"VLV"<br>&nbsp;&nbsp;}<br>]|Valves|-|-|OSDU|Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.|2024-12-21T17:41:30+00:00|
|WBEQP|WBEQP|WellboreEquipment|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"WBEQP"<br>&nbsp;&nbsp;}<br>]|Wellbore Equipment|-|-|OSDU|Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.|2024-12-21T17:41:30+00:00|
|WellboreEquipment|~~Unknown~~|~~Unknown~~|~~-~~|~~DEPRECATED: Please use Code=&quot;UNK&quot; with Name=&quot;Unknown&quot; instead.~~|~~WellboreEquipment~~|~~True~~|~~OSDU~~|~~Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.~~|~~2024-12-21T17:41:30+00:00~~|
|WHC|WHC|WellheadComponents|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"WHC"<br>&nbsp;&nbsp;}<br>]|Wellhead Components|-|-|OSDU|Workbook ReferenceValues/Published/TubularSectionType.1.xlsx; commit SHA 242cc7c8.|2024-12-21T17:41:30+00:00|


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# TubularSectionType.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Referred to by | [TubularComponent.1.3.0](../work-product-component/TubularComponent.1.3.0.md) | SectionTypeID | one |  |
| Referred to by | [TubularComponent.2.0.0](../master-data/TubularComponent.2.0.0.md) | SectionTypeID | one |  |
| Referred to by | [TubularComponent.2.1.0](../master-data/TubularComponent.2.1.0.md) | SectionTypeID | one |  |
| Referred to by | [TubularComponent.2.2.0](../master-data/TubularComponent.2.2.0.md) | SectionTypeID | one |  |
| Referred to by | [TubularComponent.2.3.0](../master-data/TubularComponent.2.3.0.md) | SectionTypeID | one |  |
| Referred to by | [TubularComponent.2.4.0](../master-data/TubularComponent.2.4.0.md) | SectionTypeID | one |  |
| Referred to by | [TubularComponentType.1.1.0](TubularComponentType.1.1.0.md) | SectionTypeID | one |  |

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# TubularSectionType.1.0.0 Usage (Untyped References)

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