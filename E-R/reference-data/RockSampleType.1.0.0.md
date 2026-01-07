<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# RockSampleType [Status: Accepted]
The classification of rock samples.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--RockSampleType:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M12, tag v0.15.0
* Governance Authorities: OSDU
* Reference value type, governance model: OPEN
* Reference value workbook [RockSampleType.1.xlsx](../../ReferenceValues/Published/RockSampleType.1.xlsx)
* **Superseded by** &rarr; [`osdu:wks:reference-data--RockSampleType:1.0.1`](RockSampleType.1.0.1.md)
* **Migration Guide (M26.0)** [`osdu:wks:reference-data--RockSampleType:1.0.0` &rarr; `osdu:wks:reference-data--RockSampleType:1.0.1`](../../Guides/MigrationGuides/M26.0/reference-data--RockSampleType.1.0.0.md)
* **Migration Guide (M25.8)** [`osdu:wks:reference-data--RockSampleType:1.0.0` &rarr; `osdu:wks:reference-data--RockSampleType:1.0.1`](../../Guides/MigrationGuides/M25.8/reference-data--RockSampleType.1.0.0.md)
* Link to &rarr; Proposal workbook [schema-RockSampleType.1.0.0.xlsx](../../Proposals/reference-data/schema-RockSampleType.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema RockSampleType.1.0.0.json](../../Authoring/reference-data/RockSampleType.1.0.0.json)
* Link to &rarr; [Generated Schema RockSampleType.1.0.0.json](../../Generated/reference-data/RockSampleType.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource RockSampleType.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/reference-data/RockSampleType.1.0.0.json)
* Link to &rarr; [Example Record RockSampleType.1.0.0.json](../../Examples/reference-data/RockSampleType.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams RockSampleType


## Outgoing Relationships for RockSampleType

<details><summary>Expand for Outgoing reference-data Relationships for included Fragments</summary>

| Outgoing reference-data Relationships for included Fragments |
|:----:|
| ![AbstractSystemProperties](../_diagrams/FragmentRelations/AbstractSystemProperties.1.0.0.png) |
| ![AbstractCommonResources](../_diagrams/FragmentRelations/AbstractCommonResources.1.0.0.png) |
| ![AbstractReferenceType](../_diagrams/FragmentRelations/AbstractReferenceType.1.0.0.png) |

</details>

![RockSampleType](../_diagrams/reference-data/RockSampleType.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## RockSampleType Referenced by other Entities

![RockSampleType](../_diagrams/reference-data/RockSampleType.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# RockSampleType Properties

## 1. Table of RockSampleType System Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:reference-data\-\-RockSampleType:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--RockSampleType:5df96ffb-f9cb-528f-bc06-dcbd657db814|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--RockSampleType:1.0.0|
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


## 2. Table of RockSampleType Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.0](../abstract/AbstractCommonResources.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 3. Table of RockSampleType Data Properties, Section AbstractReferenceType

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


## 4. Table of RockSampleType Data Properties, Section IndividualProperties


### 4.1. Table of RockSampleType Data Properties, Section data

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 5. Table of RockSampleType Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Reference Values for RockSampleType

* **Note:** The example records refer to a newer schema version `osdu:wks:reference-data--RockSampleType:1.0.1`.
* Status: Published
* Governance: OPEN
* The table below shows all 25 values in the reference-values repository's manifest.
* Link to the full reference value manifest for &rarr; [RockSampleType](../../ReferenceValues/Manifests/reference-data/OPEN/RockSampleType.1.json).
* Link to the reference value workbook for &rarr; [RockSampleType.1.xlsx](../../ReferenceValues/Published/RockSampleType.1.xlsx).

|`id` with prefix `namespace:reference-data--RockSampleType:`|Code|Name|NameAlias|Description|InactiveIndicator|AttributionAuthority|AttributionPublication|AttributionRevision|Source|CommitDate|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|Chip|~~Chip~~|~~Chip~~|~~-~~|~~DEPRECATED: Please use Code=&quot;SampleType:RockChip&quot; with Name=&quot;Rock Chip&quot; instead. Sample of a chip from an unidentified sample. This reference value is only to be used when the parent rock sample type (Conventional vs Sidewall, e.g.) is unknown. If it is known, use the other appropriate reference value.~~|~~True~~|~~OSDU Petrophysics~~|~~OSDU reference-values repository~~|~~OSDU M12 0.15~~|~~Workbook ReferenceValues/Published/RockSampleType.1.xlsx; commit SHA 0d5b6d39.~~|~~2025-10-03T03:51:05+00:00~~|
|ConventionalCore|~~ConventionalCore~~|~~ConventionalCore~~|~~[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Core"<br>&nbsp;&nbsp;}<br>]~~|~~DEPRECATED: Please use Code=&quot;SampleType:WholeCore.Conventional&quot; with Name=&quot;Conventional Whole Core&quot; instead. A whole, slabbed or preserved recovered cylindrical sample of rock. Conventional cores are typically 2.375 to 5.5 inch [6 to 14 cm] in diameter and cut in 6 or 9 metre barrel lengths. The sample length (see RockSample data.SampleLength) and diameter (see RockSample data.SampleDiameter) should be captured if possible. The IsCoreSlabbed flag and sample preservation status (see RockSample data.PreservationTypeID) should be completed if applicable.  If a Coring record is related to this rock sample, the related Coring must be of type ConventionalCoring.~~|~~True~~|~~OSDU Petrophysics~~|~~OSDU reference-values repository~~|~~OSDU M12 0.15~~|~~Workbook ReferenceValues/Published/RockSampleType.1.xlsx; commit SHA 0d5b6d39.~~|~~2025-10-03T03:51:05+00:00~~|
|ConventionalCoring.Chip|~~ConventionalCoring.Chip~~|~~ConventionalCore.Chip~~|~~[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Chips"<br>&nbsp;&nbsp;}<br>]~~|~~DEPRECATED: Please use Code=&quot;SampleType:RockChip&quot; with Name=&quot;Rock Chip&quot; instead. Small fragments of rock chips or pieces broken from a conventional core sample (see ConventionalCore). The sample interval (see RockSample data.SampleInterval) and weight (see RockSample data.SampleWeight) should be captured if possible. If a Coring record is related to this rock sample, the related Coring must be of type ConventionalCoring.~~|~~True~~|~~OSDU Petrophysics~~|~~OSDU reference-values repository~~|~~OSDU M12 0.15~~|~~Workbook ReferenceValues/Published/RockSampleType.1.xlsx; commit SHA 0d5b6d39.~~|~~2025-10-03T03:51:05+00:00~~|
|ConventionalCoring.Crushed|~~ConventionalCoring.Crushed~~|~~ConventionalCore.Crushed~~|~~[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Crushings"<br>&nbsp;&nbsp;}<br>]~~|~~DEPRECATED: Please use Code=&quot;SampleType:CrushedRock&quot; with Name=&quot;Crushed Rock&quot; instead. Crushed rock taken from a conventional core sample (see ConventionalCore). The sample interval (see RockSample data.SampleInterval) and weight (see RockSample data.SampleWeight) should be captured if possible. Crushed samples can be generated to various levels of granularity and are commonly used for particle size analysis, geochemistry, fluid typing or clay typing. If a Coring record is related to this rock sample, the related Coring must be of type ConventionalCoring.~~|~~True~~|~~OSDU Petrophysics~~|~~OSDU reference-values repository~~|~~OSDU M12 0.15~~|~~Workbook ReferenceValues/Published/RockSampleType.1.xlsx; commit SHA 0d5b6d39.~~|~~2025-10-03T03:51:05+00:00~~|
|ConventionalCoring.SlabPreservation|~~ConventionalCoring.SlabPreservation~~|~~ConventionalCore.SlabPreservation~~|~~-~~|~~DEPRECATED: Please use Code=&quot;SampleType:CoreSlab.PreservationSlab&quot; with Name=&quot;Preservation Core Slab&quot; instead. Wholebore core is cut lengthwise. This is commonly 1/3 and 2/3 split, but this proportion may vary. SlabPreservation identifies the piece intended for preservation and viewing as opposed to further sub-sampling (although rarely it may also be sub-sampled). When slabbing produces a smaller and larger piece, SlabPreservation refers to the smaller piece.~~|~~True~~|~~OSDU Petrophysics~~|~~OSDU reference-values repository~~|~~OSDU M12 0.15~~|~~Workbook ReferenceValues/Published/RockSampleType.1.xlsx; commit SHA 0d5b6d39.~~|~~2025-10-03T03:51:05+00:00~~|
|ConventionalCoring.SlabWorking|~~ConventionalCoring.SlabWorking~~|~~ConventionalCore.SlabWorking~~|~~[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Butt"<br>&nbsp;&nbsp;}<br>]~~|~~DEPRECATED: Please use Code=&quot;SampleType:CoreSlab.WorkingSlab&quot; with Name=&quot;Working Core Slab&quot; instead. Wholebore core is cut lengthwise. This is commonly 1/3 and 2/3 split, but this proportion may vary. SlabWorking identifies the piece intended for sub-sampling to common shapes for additional lab measurements. When slabbing produces a smaller and larger piece, SlabWorking refers to the larger piece.~~|~~True~~|~~OSDU Petrophysics~~|~~OSDU reference-values repository~~|~~OSDU M12 0.15~~|~~Workbook ReferenceValues/Published/RockSampleType.1.xlsx; commit SHA 0d5b6d39.~~|~~2025-10-03T03:51:05+00:00~~|
|CorePlug.MicroPlug|~~CorePlug.MicroPlug~~|~~CorePlug.MicroPlug~~|~~[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Microplug"<br>&nbsp;&nbsp;}<br>]~~|~~DEPRECATED: Please use Code=&quot;SampleType:Microplug&quot; with Name=&quot;Microplug&quot; instead. A small cylindrical rock sample cut or drilled from the core plug sample (see CorePlug). Micro plugs are typically 1 to 3mm in diameter and 20mm in length and used for micro CT measurements. The plug orientation (see RockSample data.SampleOrientationID), length (see RockSample data.SampleLength) and diameter (see RockSample data.SampleDiameter) should be captured if possible. If a Coring record is related to this rock sample, the related Coring must be of type ConventionalCoring.~~|~~True~~|~~OSDU Petrophysics~~|~~OSDU reference-values repository~~|~~OSDU M12 0.15~~|~~Workbook ReferenceValues/Published/RockSampleType.1.xlsx; commit SHA 0d5b6d39.~~|~~2025-10-03T03:51:05+00:00~~|
|CorePlug.Trim|~~CorePlug.Trim~~|~~CorePlug.Trim~~|~~[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Offcut"<br>&nbsp;&nbsp;}<br>]~~|~~DEPRECATED: Please use Code=&quot;SampleType:EndTrim&quot; with Name=&quot;End Trim&quot; instead. A small portion of rock cut from a core plug sample (see CorePlug). Trims are typically used for generating slides, destructive testing, or analysis that doesn&#x27;t require a regularly shaped sample. Also known as a offcut or a slice. The sample weight (see RockSample data.SampleWeight) should be captured if possible. If a Coring record is related to this rock sample, the related Coring must be of type ConventionalCoring.~~|~~True~~|~~OSDU Petrophysics~~|~~OSDU reference-values repository~~|~~OSDU M12 0.15~~|~~Workbook ReferenceValues/Published/RockSampleType.1.xlsx; commit SHA 0d5b6d39.~~|~~2025-10-03T03:51:05+00:00~~|
|CorePlug|~~CorePlug~~|~~CorePlug~~|~~[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Plug"<br>&nbsp;&nbsp;}<br>]~~|~~DEPRECATED: Please use Code=&quot;SampleType:CorePlug&quot; with Name=&quot;Core Plug&quot; instead. A small cylindrical rock sample cut or drilled from a conventional core (see ConventionalCore). Core plugs are typically, but not limited to 1 to 1-1/2 inch [2.5 to 3.8 cm] in diameter and 1 to 2 inch. [2.5 to 5 cm] in length. The core plug orientation (see RockSample data.SampleOrientationID), length (see RockSample data.SampleLength) and diameter (see RockSample data.SampleDiameter) should be captured if possible. If analyzed complete the RockSample data.IsPlugCleaned flag. Core plugs are typically packaged to prevent grain loss in nickel foil, aluminium foil, teflon tape with stainless steel screens.  If a Coring record is related to this rock sample, the related Coring must be of type ConventionalCoring.~~|~~True~~|~~OSDU Petrophysics~~|~~OSDU reference-values repository~~|~~OSDU M12 0.15~~|~~Workbook ReferenceValues/Published/RockSampleType.1.xlsx; commit SHA 0d5b6d39.~~|~~2025-10-03T03:51:05+00:00~~|
|Crushed|~~Crushed~~|~~Crushed~~|~~[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Crushed"<br>&nbsp;&nbsp;}<br>]~~|~~DEPRECATED: Please use Code=&quot;SampleType:CrushedRock&quot; with Name=&quot;Crushed Rock&quot; instead. Sample of crushed rock from an unidentified sample. This reference value is only to be used when the parent rock sample type (Conventional vs Sidewall vs Cuttings, e.g.) is unknown. If it is known, use the other appropriate reference value.~~|~~True~~|~~OSDU Petrophysics~~|~~OSDU reference-values repository~~|~~OSDU M12 0.15~~|~~Workbook ReferenceValues/Published/RockSampleType.1.xlsx; commit SHA 0d5b6d39.~~|~~2025-10-03T03:51:05+00:00~~|
|Cuttings.Crushed|~~Cuttings.Crushed~~|~~Cuttings.Crushed~~|~~-~~|~~DEPRECATED: Please use Code=&quot;SampleType:CrushedRock&quot; with Name=&quot;Crushed Rock&quot; instead. Crushed rock taken from cutting samples (see Cuttings). The sample interval (see RockSample data.SampleInterval) and weight (see RockSample data.SampleWeight) should be captured if possible. Depending upon the purpose of the sample, crushed cuttings may be from either washed and dried or unwashed samples. Samples are commonly used for particle size analysis, geochemistry, fluid typing or clay typing.~~|~~True~~|~~OSDU Petrophysics~~|~~OSDU reference-values repository~~|~~OSDU M12 0.15~~|~~Workbook ReferenceValues/Published/RockSampleType.1.xlsx; commit SHA 0d5b6d39.~~|~~2025-10-03T03:51:05+00:00~~|
|Cuttings.SampleTray|~~Cuttings.SampleTray~~|~~Cuttings.SampleTray~~|~~[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Samplex"<br>&nbsp;&nbsp;}<br>]~~|~~DEPRECATED: No replacement. Cutting samples (see Cuttings) that are specially collected in a tray and typically used for lithology and hydrocarbon fluorescence descriptions.~~|~~True~~|~~OSDU Petrophysics~~|~~OSDU reference-values repository~~|~~OSDU M12 0.15~~|~~Workbook ReferenceValues/Published/RockSampleType.1.xlsx; commit SHA 0d5b6d39.~~|~~2025-10-03T03:51:05+00:00~~|
|Cuttings|~~Cuttings~~|~~Cuttings~~|~~[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Ditch&nbsp;Cuttings"<br>&nbsp;&nbsp;}<br>]~~|~~DEPRECATED: Please use Code=&quot;SampleType:Cuttings&quot; with Name=&quot;Cuttings&quot; instead. Small pieces of rock broken away due to the action of the bit teeth during drilling. Cuttings can be washed and dried, unwashed (see RockSample data.AreCuttingsWashedAndDried flag) and collected in trays for lithological descriptions (see Cuttings.SampleTray). The cuttings interval (see RockSample data.SampleInterval) and weight (see RockSample data.SampleWeight) should be captured if possible. Cuttings are screened out of the liquid mud system at the  shakers and are monitored for composition, size, shape, color, texture, hydrocarbon content and other properties by the mud engineer at the rig site.~~|~~True~~|~~OSDU Petrophysics | SLB Oilfield Glossary~~|~~OSDU reference-values repository~~|~~OSDU M12 0.15~~|~~Workbook ReferenceValues/Published/RockSampleType.1.xlsx; commit SHA 0d5b6d39.~~|~~2025-10-03T03:51:05+00:00~~|
|MicroPlug|~~MicroPlug~~|~~MicroPlug~~|~~-~~|~~DEPRECATED: Please use Code=&quot;SampleType:Microplug&quot; with Name=&quot;Microplug&quot; instead. Sample of a microplug from an unidentified sample. This reference value is only to be used when the parent rock sample type (Conventional vs Sidewall, e.g.) is unknown. If it is known, use the other appropriate reference value.~~|~~True~~|~~OSDU Petrophysics~~|~~OSDU reference-values repository~~|~~OSDU M12 0.15~~|~~Workbook ReferenceValues/Published/RockSampleType.1.xlsx; commit SHA 0d5b6d39.~~|~~2025-10-03T03:51:05+00:00~~|
|Outcrop|~~Outcrop~~|~~Outcrop~~|~~-~~|~~DEPRECATED:  Please use Code=&quot;SampleType:Rock.Unspecified&quot; with Name=&quot;Unspecified Rock&quot; instead. On master-data--GenericSite, consider using &quot;SiteType:Outcrop&quot; with Name=&quot;Outcrop&quot;. A sample taken from an outcrop. The sample length (see RockSample data.SampleLength), diameter (see RockSample data.SampleDiameter), weight (see RockSample data.SampleWeight) and sample preservation status (see RockSample data.PreservationTypeID) should be captured if applicable. Outcrop will have a surface location instead of wellbore.~~|~~True~~|~~OSDU Petrophysics~~|~~OSDU reference-values repository~~|~~OSDU M12 0.15~~|~~Workbook ReferenceValues/Published/RockSampleType.1.xlsx; commit SHA 0d5b6d39.~~|~~2025-10-03T03:51:05+00:00~~|
|Plug|~~Plug~~|~~Plug~~|~~-~~|~~DEPRECATED: Please use Code=&quot;SampleType:Plug.Unspecified&quot; with Name=&quot;Unspecified Plug&quot; instead. Sample of a plug from an unidentified sample. This reference value is only to be used when the parent rock sample type (Conventional vs Sidewall, e.g.) is unknown. If it is known, use the other appropriate reference value.~~|~~True~~|~~OSDU Petrophysics~~|~~OSDU reference-values repository~~|~~OSDU M12 0.15~~|~~Workbook ReferenceValues/Published/RockSampleType.1.xlsx; commit SHA 0d5b6d39.~~|~~2025-10-03T03:51:05+00:00~~|
|SidewallCore.Crushed|~~SidewallCore.Crushed~~|~~SidewallCore.Crushed~~|~~-~~|~~DEPRECATED: Please use Code=&quot;SampleType:CrushedRock&quot; with Name=&quot;Crushed Rock&quot; instead. Crushed rock taken from a Sidewall Core sample (see SidewallCore).  The sample interval (see RockSample data.SampleInterval) and weight (see RockSample data.SampleWeight) should be captured if possible. Crushed samples can be generated to various levels of granularity, and is commonly used for particle size analysis, geochemistry, fluid typing or clay typing. If a Coring record is related to this rock sample, the related Coring must be of type SidewallCoring.~~|~~True~~|~~OSDU Petrophysics~~|~~OSDU reference-values repository~~|~~OSDU M12 0.15~~|~~Workbook ReferenceValues/Published/RockSampleType.1.xlsx; commit SHA 0d5b6d39.~~|~~2025-10-03T03:51:05+00:00~~|
|SidewallCore.Trim|~~SidewallCore.Trim~~|~~SidewallCore.Trim~~|~~[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Offcut"<br>&nbsp;&nbsp;}<br>]~~|~~DEPRECATED: Please use Code=&quot;SampleType:EndTrim&quot; with Name=&quot;End Trim&quot; instead. A portion of rock cut from a Sidewall Core sample (see SidewallCore) and typically used for generating slides, destructive testing, or analysis that doesn&#x27;t require a regularly shaped sample. Also known as an offcut or a slice. The sample weight (see RockSample data.SampleWeight) should be captured if possible. If a Coring record is related to this rock sample, the related Coring must be of type SidewallCoring.~~|~~True~~|~~OSDU Petrophysics~~|~~OSDU reference-values repository~~|~~OSDU M12 0.15~~|~~Workbook ReferenceValues/Published/RockSampleType.1.xlsx; commit SHA 0d5b6d39.~~|~~2025-10-03T03:51:05+00:00~~|
|SidewallCore|~~SidewallCore~~|~~SidewallCore~~|~~[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"SWC"<br>&nbsp;&nbsp;}<br>]~~|~~DEPRECATED: Please use Code=&quot;SampleType:SidewallCore&quot; with Name=&quot;Sidewall Core&quot; instead.A cylindrical sample of rock taken from the side of the borehole, usually by a wireline tool. Sidewall cores may be taken using percussion or mechanical methods (see SidewallCoreType).  The sample length (see RockSample data.SampleLength) and diameter (see RockSample data.SampleDiameter) should be captured if possible. Sample preservation status (see RockSample data.PreservationTypeID) should be completed if applicable.  If a Coring record is related to this rock sample, the related Coring must be of type SidewallCoring~~|~~True~~|~~OSDU Petrophysics~~|~~OSDU reference-values repository~~|~~OSDU M12 0.15~~|~~Workbook ReferenceValues/Published/RockSampleType.1.xlsx; commit SHA 0d5b6d39.~~|~~2025-10-03T03:51:05+00:00~~|
|Slide.Palaeontological|~~Slide.Palaeontological~~|~~Slide.Palaeontological~~|~~[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Palaeo"<br>&nbsp;&nbsp;}<br>]~~|~~DEPRECATED: Please use Code=&quot;SamplePreparationType:Slide.Palaeontological&quot; with Name=&quot;Palaeontological Slide&quot; instead. Slide sample prepared for paleontological studies from a biostrat sample. Prepared to evaluate the fauna.~~|~~True~~|~~OSDU Petrophysics~~|~~OSDU reference-values repository~~|~~OSDU M12 0.15~~|~~Workbook ReferenceValues/Published/RockSampleType.1.xlsx; commit SHA 0d5b6d39.~~|~~2025-10-03T03:51:05+00:00~~|
|Slide.Palynological|~~Slide.Palynological~~|~~Slide.Palynological~~|~~[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Paly"<br>&nbsp;&nbsp;}<br>]~~|~~DEPRECATED: Please use Code=&quot;SamplePreparationType:Slide.Palynological&quot; with Name=&quot;Palynological Slide&quot; instead. Slide sample prepared for palynological studies from a biostrat sample. Prepared to evaluate the flora.~~|~~True~~|~~OSDU Petrophysics~~|~~OSDU reference-values repository~~|~~OSDU M12 0.15~~|~~Workbook ReferenceValues/Published/RockSampleType.1.xlsx; commit SHA 0d5b6d39.~~|~~2025-10-03T03:51:05+00:00~~|
|Slide.PolishedSection|~~Slide.PolishedSection~~|~~Slide.PolishedSection~~|~~-~~|~~DEPRECATED: Please use Code=&quot;SamplePreparationType:Slide.PolishedSection&quot; with Name=&quot;Polished Section Slide&quot; instead. Slide sample prepared as a polished section for Scanning Electron Microscopy (SEM).~~|~~True~~|~~OSDU Petrophysics~~|~~OSDU reference-values repository~~|~~OSDU M12 0.15~~|~~Workbook ReferenceValues/Published/RockSampleType.1.xlsx; commit SHA 0d5b6d39.~~|~~2025-10-03T03:51:05+00:00~~|
|Slide.ThinSection|~~Slide.ThinSection~~|~~Slide.ThinSection~~|~~-~~|~~DEPRECATED: Please use Code=&quot;SamplePreparationType:ThinSection&quot; with Name=&quot;Thin Section Slide&quot; instead. Optically transparent flat slivers of rock mounted on a microscope slide for analysis.~~|~~True~~|~~OSDU Petrophysics~~|~~OSDU reference-values repository~~|~~OSDU M12 0.15~~|~~Workbook ReferenceValues/Published/RockSampleType.1.xlsx; commit SHA 0d5b6d39.~~|~~2025-10-03T03:51:05+00:00~~|
|Slide|~~Slide~~|~~Slide~~|~~[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Slide"<br>&nbsp;&nbsp;}<br>]~~|~~DEPRECATED: Please use Code=&quot;SamplePreparationType:Slide&quot; with Name=&quot;Slide&quot; instead. Rock sample fixed to a glass slide to view under a microscope.~~|~~True~~|~~OSDU Petrophysics~~|~~OSDU reference-values repository~~|~~OSDU M12 0.15~~|~~Workbook ReferenceValues/Published/RockSampleType.1.xlsx; commit SHA 0d5b6d39.~~|~~2025-10-03T03:51:05+00:00~~|
|Trim|~~Trim~~|~~Trim~~|~~-~~|~~DEPRECATED: Please use Code=&quot;SampleType:EndTrim&quot; with Name=&quot;End Trim&quot; instead. Sample of a plug end trim from an unidentified sample. This reference value is only to be used when the parent rock sample type (Conventional vs Sidewall, e.g.) is unknown. If it is known, use the other appropriate reference value.~~|~~True~~|~~OSDU Petrophysics~~|~~OSDU reference-values repository~~|~~OSDU M12 0.15~~|~~Workbook ReferenceValues/Published/RockSampleType.1.xlsx; commit SHA 0d5b6d39.~~|~~2025-10-03T03:51:05+00:00~~|


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# RockSampleType.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Referred to by | [RockSample.1.0.0](../master-data/RockSample.1.0.0.md) | SampleTypeID | one |  |
| Referred to by | [RockSample.1.1.0](../master-data/RockSample.1.1.0.md) | SampleTypeID | one |  |
| Referred to by | [RockSample.1.1.1](../master-data/RockSample.1.1.1.md) | SampleTypeID | one | Deprecated |
| Referred to by | [Sample.2.1.0](../master-data/Sample.2.1.0.md) | SampleTypeID | one |  |

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# RockSampleType.1.0.0 Usage (Untyped References)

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
_**Copyright 2022, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._