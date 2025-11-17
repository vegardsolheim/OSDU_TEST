<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# WellPressureTestProbeType [Status: Accepted]
Type of the probe installed or active in the acquisition tool string
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--WellPressureTestProbeType:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M25.2, tag v0.28.2
* Governance Authorities: OSDU
* Reference value type, governance model: OPEN
* Reference value workbook [WellPressureTestProbeType.1.xlsx](../../ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx)
* **Migration Guide (M26.0)** [`osdu:wks:reference-data--WellPressureTestProbeType:1.0.0`](../../Guides/MigrationGuides/M26.0/reference-data--WellPressureTestProbeType.1.0.0.md)
* **Migration Guide (M25.5)** [`osdu:wks:reference-data--WellPressureTestProbeType:1.0.0`](../../Guides/MigrationGuides/M25.5/reference-data--WellPressureTestProbeType.1.0.0.md)
* Link to &rarr; Proposal workbook [schema-WellPressureTestProbeType.1.0.0.xlsx](../../Proposals/reference-data/schema-WellPressureTestProbeType.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema WellPressureTestProbeType.1.0.0.json](../../Authoring/reference-data/WellPressureTestProbeType.1.0.0.json)
* Link to &rarr; [Generated Schema WellPressureTestProbeType.1.0.0.json](../../Generated/reference-data/WellPressureTestProbeType.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource WellPressureTestProbeType.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/reference-data/WellPressureTestProbeType.1.0.0.json)
* Link to &rarr; [Example Record WellPressureTestProbeType.1.0.0.json](../../Examples/reference-data/WellPressureTestProbeType.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams WellPressureTestProbeType


## Outgoing Relationships for WellPressureTestProbeType

<details><summary>Expand for Outgoing reference-data Relationships for included Fragments</summary>

| Outgoing reference-data Relationships for included Fragments |
|:----:|
| ![AbstractSystemProperties](../_diagrams/FragmentRelations/AbstractSystemProperties.1.0.0.png) |
| ![AbstractCommonResources](../_diagrams/FragmentRelations/AbstractCommonResources.1.0.0.png) |
| ![AbstractReferenceType](../_diagrams/FragmentRelations/AbstractReferenceType.1.0.0.png) |

</details>

![WellPressureTestProbeType](../_diagrams/reference-data/WellPressureTestProbeType.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## WellPressureTestProbeType Referenced by other Entities

![WellPressureTestProbeType](../_diagrams/reference-data/WellPressureTestProbeType.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# WellPressureTestProbeType Properties

## 1. Table of WellPressureTestProbeType System Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:reference-data\-\-WellPressureTestProbeType:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--WellPressureTestProbeType:469b9564-241c-5b25-af30-ec5f7dd21dcb|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--WellPressureTestProbeType:1.0.0|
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


## 2. Table of WellPressureTestProbeType Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.0](../abstract/AbstractCommonResources.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 3. Table of WellPressureTestProbeType Data Properties, Section AbstractReferenceType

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


## 4. Table of WellPressureTestProbeType Data Properties, Section IndividualProperties


### 4.1. Table of WellPressureTestProbeType Data Properties, Section data

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 5. Table of WellPressureTestProbeType Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Reference Values for WellPressureTestProbeType

* Status: Authoring
* Governance: OPEN
* The table below shows all 66 values in the reference-values repository's manifest.
* Link to the full reference value manifest for &rarr; [WellPressureTestProbeType](../../ReferenceValues/Manifests/reference-data/OPEN/WellPressureTestProbeType.1.json).
* Link to the reference value workbook for &rarr; [WellPressureTestProbeType.1.xlsx](../../ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx).

|`id` with prefix `namespace:reference-data--WellPressureTestProbeType:`|Code|Name|NameAlias|Description|ID|InactiveIndicator|Source|CommitDate|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|BCConventional|~~BCConventional~~|~~BC Conventional~~|~~-~~|~~DEPRECATED~~|~~BCConventional~~|~~True~~|~~Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA a59ec04f.~~|~~2025-03-28T16:07:07+00:00~~|
|BSStraddlePacker|~~BSStraddlePacker~~|~~BS Straddle Packer~~|~~-~~|~~DEPRECATED~~|~~BSStraddlePacker~~|~~True~~|~~Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA a59ec04f.~~|~~2025-03-28T16:07:07+00:00~~|
|chdt|CHDT|Cased Hole Dynamics Tester|-|The CHDT cased hole dynamics tester conducts multiple pressure measurements and collects fluid samples behind the casing in a well (Probe type specific from and trademark from SLB)|chdt|-|Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA a59ec04f.|2025-03-28T16:07:07+00:00|
|DualPacker|~~DualPacker~~|~~Dual Packer~~|~~-~~|~~DEPRECATED~~|~~DualPacker~~|~~True~~|~~Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA a59ec04f.~~|~~2025-03-28T16:07:07+00:00~~|
|EProbe|~~EProbe~~|~~E Probe~~|~~-~~|~~DEPRECATED~~|~~EProbe~~|~~True~~|~~Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA a59ec04f.~~|~~2025-03-28T16:07:07+00:00~~|
|ExtraLargeDiameter|~~ExtraLargeDiameter~~|~~Extra Large Diameter~~|~~[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"XLD"<br>&nbsp;&nbsp;}<br>]~~|~~DEPRECATED~~|~~ExtraLargeDiameter~~|~~True~~|~~Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA a59ec04f.~~|~~2025-03-28T16:07:07+00:00~~|
|gtp675|GTP-675|GeoTap 6‐3/4&quot;|-|Haliburton Specific LWD Real Time Formation Tester - with a 6.75  diameter inches probe|gtp675|-|Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA 092f829e.|2025-11-16T08:27:15+00:00|
|gtp800|GTP-800|GeoTap 8&quot;|-|Haliburton Specific LWD Real Time Formation Tester - with a 8  diameter inches probe|gtp800|-|Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA 092f829e.|2025-11-16T08:27:15+00:00|
|gtp905|GTP-905|GeoTap 9-1/2&quot;|-|Haliburton Specific LWD Real Time Formation Tester - with a 9.5 diameter inches probe|gtp905|-|Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA 092f829e.|2025-11-16T08:27:15+00:00|
|gtp|GTP|GeoTap|-|Haliburton Specific LWD Real Time Formation Tester|gtp|-|Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA 092f829e.|2025-11-16T08:27:15+00:00|
|HSStraddlePacker|~~HSStraddlePacker~~|~~HS Straddle Packer~~|~~-~~|~~DEPRECATED~~|~~HSStraddlePacker~~|~~True~~|~~Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA a59ec04f.~~|~~2025-03-28T16:07:07+00:00~~|
|LargeDiameter|~~LargeDiameter~~|~~Large Diameter~~|~~[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"LD"<br>&nbsp;&nbsp;}<br>]~~|~~DEPRECATED~~|~~LargeDiameter~~|~~True~~|~~Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA a59ec04f.~~|~~2025-03-28T16:07:07+00:00~~|
|LongNose|~~LongNose~~|~~Long Nose~~|~~-~~|~~DEPRECATED~~|~~LongNose~~|~~True~~|~~Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA a59ec04f.~~|~~2025-03-28T16:07:07+00:00~~|
|mdt-cp|MDT-CP|Modular Formation Dynamics Tester - Conventional probe|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Conventional&nbsp;probe"<br>&nbsp;&nbsp;}<br>]|The MDT - standing for modular formation dynamics tester -captures actionable formation pressure and permeability measurements in challenging formations. &quot;Conventional probe&quot; version. (Probe type specific from and trademark from SLB)|mdt-cp|-|Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA a59ec04f.|2025-03-28T16:07:07+00:00|
|mdt-ep-astro|MDT-EP-ASTRO|Modular Formation Dynamics Tester - Eprobe(Astro)|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Eprobe(Astro)"<br>&nbsp;&nbsp;}<br>]|The MDT - standing for modular formation dynamics tester -captures actionable formation pressure and permeability measurements in challenging formations. &quot;Electrical Impedence Probe - Class Astro&quot; version (Probe type specific from and trademark from SLB)|mdt-ep-astro|-|Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA a59ec04f.|2025-03-28T16:07:07+00:00|
|mdt-ep-cardinal|MDT-EP-CARDINAL|Modular Formation Dynamics Tester - Eprobe(Cardinal)|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Eprobe(Cardinal)"<br>&nbsp;&nbsp;}<br>]|The MDT - standing for modular formation dynamics tester -captures actionable formation pressure and permeability measurements in challenging formations. &quot;Electrical Impedence Probe - Class Cardinal&quot; version (Probe type specific from and trademark from SLB)|mdt-ep-cardinal|-|Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA a59ec04f.|2025-03-28T16:07:07+00:00|
|mdt-ep-falcon|MDT-EP-FALCON|Modular Formation Dynamics Tester - Eprobe(Falcon)|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Eprobe(Falcon)"<br>&nbsp;&nbsp;}<br>]|The MDT - standing for modular formation dynamics tester -captures actionable formation pressure and permeability measurements in challenging formations. &quot;Electrical Impedence Probe - Class Falcon&quot; version (Probe type specific from and trademark from SLB)|mdt-ep-falcon|-|Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA a59ec04f.|2025-03-28T16:07:07+00:00|
|mdt-fap|MDT-FAP|Modular Formation Dynamics Tester - Fast-Acting probe|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Fast-Acting&nbsp;probe"<br>&nbsp;&nbsp;}<br>]|The MDT - standing for modular formation dynamics tester -captures actionable formation pressure and permeability measurements in challenging formations. &quot;Fast Acting probe&quot; version. (Probe type specific from and trademark from SLB)|mdt-fap|-|Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA a59ec04f.|2025-03-28T16:07:07+00:00|
|mdt-hpht-3xv|MDT-HPHT-3XV|Modular Formation Dynamics Tester - HPHT MDT &amp; 3XV|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"HPHT&nbsp;MDT&nbsp;&&nbsp;3XV"<br>&nbsp;&nbsp;}<br>]|The MDT - standing for modular formation dynamics tester -captures actionable formation pressure and permeability measurements in challenging formations. &quot;High Pressure &amp; High Temperature Well&quot; specific probe version. (Probe type specific from and trademark from SLB)|mdt-hpht-3xv|-|Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA a59ec04f.|2025-03-28T16:07:07+00:00|
|mdt-lap|MDT-LAP|Modular Formation Dynamics Tester - Large-Area packer|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Large-Area&nbsp;packer"<br>&nbsp;&nbsp;}<br>]|The MDT - standing for modular formation dynamics tester -captures actionable formation pressure and permeability measurements in challenging formations. &quot;Large Area Packer&quot; probe version. (Probe type specific from and trademark from SLB)|mdt-lap|-|Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA a59ec04f.|2025-03-28T16:07:07+00:00|
|mdt-ldp|MDT-LDP|Modular Formation Dynamics Tester - Large-Diameter probe|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Large-Diameter&nbsp;probe"<br>&nbsp;&nbsp;}<br>]|The MDT - standing for modular formation dynamics tester -captures actionable formation pressure and permeability measurements in challenging formations. &quot;Probe with large diameter&quot; version. (Probe type specific from and trademark from SLB)|mdt-ldp|-|Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA a59ec04f.|2025-03-28T16:07:07+00:00|
|mdt-lnp|MDT-LNP|Modular Formation Dynamics Tester - Long-Nose probe|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Long-Nose&nbsp;probe"<br>&nbsp;&nbsp;}<br>]|The MDT - standing for modular formation dynamics tester -captures actionable formation pressure and permeability measurements in challenging formations. &quot;Long Nose&quot; probe version. (Probe type specific from and trademark from SLB)|mdt-lnp|-|Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA a59ec04f.|2025-03-28T16:07:07+00:00|
|mdt-mp-lap|MDT-MP-LAP|Modular Formation Dynamics Tester - Martineau probe w/ Large Area Packer|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Martineau&nbsp;probe&nbsp;w/&nbsp;Large&nbsp;Area&nbsp;Packer"<br>&nbsp;&nbsp;}<br>]|The MDT - standing for modular formation dynamics tester -captures actionable formation pressure and permeability measurements in challenging formations. &quot;Martineau with Large Area Packer&quot; probe version. (Probe type specific from and trademark from SLB)|mdt-mp-lap|-|Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA a59ec04f.|2025-03-28T16:07:07+00:00|
|mdt-mpmp-aa|MDT-MPMP-AA|Modular Formation Dynamics Tester - MPMP-AA(MRPQ) probe|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"MPMP-AA(MRPQ)&nbsp;probe"<br>&nbsp;&nbsp;}<br>]|The MDT - standing for modular formation dynamics tester -captures actionable formation pressure and permeability measurements in challenging formations. &quot;MultiPhase relative Permeability measurement - Type AA&quot; probe version. (Probe type specific from and trademark from SLB)|mdt-mpmp-aa|-|Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA a59ec04f.|2025-03-28T16:07:07+00:00|
|mdt-mpmp-ab|MDT-MPMP-AB|Modular Formation Dynamics Tester - MPMP-AB(MRPQ) probe|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"MPMP-AB(MRPQ)&nbsp;probe"<br>&nbsp;&nbsp;}<br>]|The MDT - standing for modular formation dynamics tester -captures actionable formation pressure and permeability measurements in challenging formations. &quot;MultiPhase relative Permeability measurement - Type AB&quot; probe version. (Probe type specific from and trademark from SLB)|mdt-mpmp-ab|-|Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA a59ec04f.|2025-03-28T16:07:07+00:00|
|mdt-mpmp-ad|MDT-MPMP-AD|Modular Formation Dynamics Tester - MPMP-AD(MRPQ) probe|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"MPMP-AD(MRPQ)&nbsp;probe"<br>&nbsp;&nbsp;}<br>]|The MDT - standing for modular formation dynamics tester -captures actionable formation pressure and permeability measurements in challenging formations. &quot;MultiPhase relative Permeability measurement - Type AD&quot; probe version. (Probe type specific from and trademark from SLB)|mdt-mpmp-ad|-|Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA a59ec04f.|2025-03-28T16:07:07+00:00|
|mdt-mpmp-ae|MDT-MPMP-AE|Modular Formation Dynamics Tester - MPMP-AE(MRPQ) probe|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"MPMP-AE(MRPQ)&nbsp;probe"<br>&nbsp;&nbsp;}<br>]|The MDT - standing for modular formation dynamics tester -captures actionable formation pressure and permeability measurements in challenging formations. &quot;MultiPhase relative Permeability measurement - Type AE&quot; probe version. (Probe type specific from and trademark from SLB)|mdt-mpmp-ae|-|Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA a59ec04f.|2025-03-28T16:07:07+00:00|
|mdt-mp|MDT-MP|Modular Formation Dynamics Tester - Martineau probe|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Martineau&nbsp;probe"<br>&nbsp;&nbsp;}<br>]|The MDT - standing for modular formation dynamics tester -captures actionable formation pressure and permeability measurements in challenging formations. Martineau probe version. (Probe type specific from and trademark from SLB)|mdt-mp|-|Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA a59ec04f.|2025-03-28T16:07:07+00:00|
|mdt-saturn|MDT-Saturn|Modular Formation Dynamics Tester - Saturn|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Saturn"<br>&nbsp;&nbsp;}<br>]|The MDT - standing for modular formation dynamics tester -captures actionable formation pressure and permeability measurements in challenging formations. &quot;3D Saturn&quot; probe version (Probe type specific from and trademark from SLB)|mdt-saturn|-|Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA a59ec04f.|2025-03-28T16:07:07+00:00|
|mdt-sp|MDT-SP|Modular Formation Dynamics Tester - Standard packer|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Standard&nbsp;packer"<br>&nbsp;&nbsp;}<br>]|The MDT - standing for modular formation dynamics tester -captures actionable formation pressure and permeability measurements in challenging formations. &quot;Conventional probe&quot; version. (Probe type specific from and trademark from SLB)|mdt-sp|-|Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA a59ec04f.|2025-03-28T16:07:07+00:00|
|mdt-xldp|MDT-XLDP|Modular Formation Dynamics Tester - XLarge-Diameter probe|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"XLarge-Diameter&nbsp;probe"<br>&nbsp;&nbsp;}<br>]|The MDT - standing for modular formation dynamics tester -captures actionable formation pressure and permeability measurements in challenging formations. &quot;Conventional probe&quot; version. (Probe type specific from and trademark from SLB)|mdt-xldp|-|Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA a59ec04f.|2025-03-28T16:07:07+00:00|
|rci-cpspacker|RCI-CPS-Packer|Reservoir Characterization Instrument - CPS-Packer|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Baker&nbsp;Hughes&nbsp;CPS-Packer"<br>&nbsp;&nbsp;}<br>]|RCI tool installed at Compression-Set type packer (Probe type specific from and trademark from Baker Hugues)|rci-cpspacker|-|Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA a59ec04f.|2025-03-28T16:07:07+00:00|
|rci-epacker|RCI-E-Packer|Reservoir Characterization Instrument - E-Packer|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Baker&nbsp;Hughes&nbsp;E-Packer"<br>&nbsp;&nbsp;}<br>]|RCI tool installed with e-packer (Probe type specific from and trademark from Baker Hugues)|rci-epacker|-|Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA a59ec04f.|2025-03-28T16:07:07+00:00|
|rci-std|RCI -STD|Reservoir Characterization Instrument - Standard Packer|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Baker&nbsp;Hughes&nbsp;STD&nbsp;Packer"<br>&nbsp;&nbsp;}<br>]|RCI tool with standard Probe with Straddle Packer (Probe type specific from and trademark from Baker Hugues)|rci-std|-|Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA a59ec04f.|2025-03-28T16:07:07+00:00|
|rci-xepacker|RCI-XE-Packer|Reservoir Characterization Instrument - XE-Packer|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Baker&nbsp;Hughes&nbsp;XE-Packer"<br>&nbsp;&nbsp;}<br>]|RCI tool installed with xe-packer (Probe type specific from and trademark from Baker Hugues)|rci-xepacker|-|Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA a59ec04f.|2025-03-28T16:07:07+00:00|
|rdt-dps|RDT-DPS|Reservoir Description Tool - Dual Probe|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Dual&nbsp;Probe"<br>&nbsp;&nbsp;}<br>]|Reservoir Description Tool (RDT) tool collects-in a single deployment / formation pressure, fluid ID, and samples. Installed with Dual Probe (Probe type specific from and trademark from Haliburton)|rdt-dps|-|Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA 092f829e.|2025-11-16T08:27:15+00:00|
|rdt-dp|Reservoir Description Tool - Dual Probe|Reservoir Description Tool - Dual Probe|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Dual&nbsp;Probe"<br>&nbsp;&nbsp;}<br>]|DEPRECATED: Please use Code=&quot;rdt-dps&quot; with Name=&quot;Reservoir Description Tool - Dual Probe&quot; instead.|rdt-dp|-|Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA 092f829e.|2025-11-16T08:27:15+00:00|
|rdt-efs|RDT-EFS|Reservoir Description Tool - Enhanced Focused Sampling|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Enhanced&nbsp;Focused&nbsp;Sampling"<br>&nbsp;&nbsp;}<br>]|Reservoir Description Tool (RDT) tool collects-in a single deployment / formation pressure, fluid ID, and samples. Installed with Enhanced Focused Sampling Probe (Probe type specific from and trademark from Haliburton)|rdt-efs|-|Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA 092f829e.|2025-11-16T08:27:15+00:00|
|rdt-ep|Reservoir Xaminer - Enhanced Probe|Reservoir Xaminer - Enhanced Probe|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Enhanced&nbsp;Probe"<br>&nbsp;&nbsp;}<br>]|DEPRECATED: Please use Code=&quot;rdt-efs&quot; with Name=&quot;Reservoir Description Tool - Enhanced Focused Probe&quot; instead.|rdt-ep|-|Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA 092f829e.|2025-11-16T08:27:15+00:00|
|rdt-fss|RDT-FSS|Reservoir Description Tool - Focused Sampling|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Focused&nbsp;Sampling"<br>&nbsp;&nbsp;}<br>]|Reservoir Description Tool (RDT) tool collects-in a single deployment / formation pressure, fluid ID, and samples. Installed with Focused Oval Pad Probe (Probe type specific from and trademark from Haliburton)|rdt-fss|-|Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA 092f829e.|2025-11-16T08:27:15+00:00|
|rdt-fs|Reservoir Description Tool - Focused Sampling|Reservoir Description Tool - Focused Sampling|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Focused&nbsp;Sampling"<br>&nbsp;&nbsp;}<br>]|DEPRECATED: Please use Code=&quot;rdt-fss&quot; with Name=&quot;Reservoir Description Tool - Focused Sampling&quot; instead.|rdt-fs|-|Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA 092f829e.|2025-11-16T08:27:15+00:00|
|rdt-laops|RDT-LAOPS|Reservoir Description Tool - Large Area Oval probe|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Large&nbsp;Area&nbsp;Oval&nbsp;probe"<br>&nbsp;&nbsp;}<br>]|Reservoir Description Tool (RDT) tool collects-in a single deployment / formation pressure, fluid ID, and samples. Installed with Oval Large Pad Probe (Probe type specific from and trademark from Haliburton)|rdt-laops|-|Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA 092f829e.|2025-11-16T08:27:15+00:00|
|rdt-laop|Reservoir Description Tool - Large Area Oval probe|Reservoir Description Tool - Large Area Oval probe|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Large&nbsp;Area&nbsp;Oval&nbsp;probe"<br>&nbsp;&nbsp;}<br>]|DEPRECATED: Please use Code=&quot;rdt-laops&quot; with Name=&quot;Reservoir Description Tool - Large Area Oval probe&quot; instead.|rdt-laop|-|Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA 092f829e.|2025-11-16T08:27:15+00:00|
|rdt-ops|RDT-OPS|Reservoir Description Tool - Oval Probe|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Oval&nbsp;Probe"<br>&nbsp;&nbsp;}<br>]|Reservoir Description Tool (RDT) tool collects-in a single deployment / formation pressure, fluid ID, and samples. Installed with Oval Pad Probe (Probe type specific from and trademark from Haliburton)|rdt-ops|-|Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA 092f829e.|2025-11-16T08:27:15+00:00|
|rdt-op|Reservoir Description Tool - Oval Probe|Reservoir Description Tool - Oval Probe|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Oval&nbsp;Probe"<br>&nbsp;&nbsp;}<br>]|DEPRECATED: Please use Code=&quot;rdt-ops&quot; with Name=&quot;Reservoir Description Tool - Oval Probe&quot; instead.|rdt-op|-|Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA 092f829e.|2025-11-16T08:27:15+00:00|
|rdt-sp|RDT-SPS|Reservoir Description Tool - Straddle Packer|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Straddle&nbsp;Packer"<br>&nbsp;&nbsp;}<br>]|Reservoir Description Tool (RDT) tool collects-in a single deployment / formation pressure, fluid ID, and samples. Installed with Dual-Port Straddle Packer–High Strength (Probe type specific from and trademark from Haliburton)|rdt-sp|-|Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA 092f829e.|2025-11-16T08:27:15+00:00|
|rdt-vp|RDT-VPS|Reservoir Description Tool - Vesta probe|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Vesta&nbsp;probe"<br>&nbsp;&nbsp;}<br>]|Reservoir Description Tool (RDT) tool collects-in a single deployment / formation pressure, fluid ID, and samples. Installed with Vest Probe (Probe type specific from and trademark from Haliburton)|rdt-vp|-|Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA 092f829e.|2025-11-16T08:27:15+00:00|
|rft-sp|RFT|Repeat Formation Testers - Standard Probe|-|The RFT is a specialized downhole instrument designed to repeatedly measure the pressure and fluid properties of a reservoir formation (Probe type specific from and trademark from SLB)|rft-sp|-|Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA a59ec04f.|2025-03-28T16:07:07+00:00|
|rx-efp|RX-EFPS|Reservoir Xaminer - Enhanced Focused probe|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Enhanced&nbsp;Focused&nbsp;probe"<br>&nbsp;&nbsp;}<br>]|Reservoir Xaminer Formation Testing Service with Focused Oval Pad Probe (Probe type specific from and trademark from Haliburton)|rx-efp|-|Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA 092f829e.|2025-11-16T08:27:15+00:00|
|rx-eop|RX-EOPS|Reservoir Xaminer- Enhanced Oval probe|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Enhanced&nbsp;Oval&nbsp;probe"<br>&nbsp;&nbsp;}<br>]|Reservoir Xaminer Formation Testing Service with Oval Pad Probe (Probe type specific from and trademark from Haliburton)|rx-eop|-|Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA 092f829e.|2025-11-16T08:27:15+00:00|
|rx-ep|RX-EPS|Reservoir Xaminer - Enhanced Probe|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Enhanced&nbsp;Probe"<br>&nbsp;&nbsp;}<br>]|Reservoir Xaminer Formation Testing Service - Standard Probe (Probe type specific from and trademark from Haliburton)|rx-ep|-|Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA 092f829e.|2025-11-16T08:27:15+00:00|
|Saturn|~~Saturn~~|~~Saturn~~|~~-~~|~~DEPRECATED~~|~~Saturn~~|~~True~~|~~Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA a59ec04f.~~|~~2025-03-28T16:07:07+00:00~~|
|SCConventional|~~SCConventional~~|~~SC Conventional~~|~~-~~|~~DEPRECATED~~|~~SCConventional~~|~~True~~|~~Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA a59ec04f.~~|~~2025-03-28T16:07:07+00:00~~|
|ShortNose|~~ShortNose~~|~~Short Nose~~|~~-~~|~~DEPRECATED~~|~~ShortNose~~|~~True~~|~~Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA a59ec04f.~~|~~2025-03-28T16:07:07+00:00~~|
|swft475|SWFT475|StethoScope 475|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"StethoScope475"<br>&nbsp;&nbsp;}<br>]|StethoScope 4.75 inch slimhole formation pressure while drilling tool. (Probe type specific from and trademark from SLB)|swft475|-|Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA a59ec04f.|2025-03-28T16:07:07+00:00|
|swft675|SWFT675|StethoScope 675|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"StethoScope675"<br>&nbsp;&nbsp;}<br>]|StethoScope 6.75 inch slimhole formation pressure while drilling tool. (Probe type specific from and trademark from SLB)|swft675|-|Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA a59ec04f.|2025-03-28T16:07:07+00:00|
|swft825|SWFT826|StethoScope 825|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"StethoScope825"<br>&nbsp;&nbsp;}<br>]|StethoScope 8.255 inch slimhole formation pressure while drilling tool. (Probe type specific from and trademark from SLB)|swft825|-|Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA a59ec04f.|2025-03-28T16:07:07+00:00|
|TestTrak|~~TestTrak~~|~~TestTrak~~|~~-~~|~~DEPRECATED~~|~~TestTrak~~|~~True~~|~~Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA a59ec04f.~~|~~2025-03-28T16:07:07+00:00~~|
|ttk-cpspacker|TTK-CPS-Packer|TestTrak - CPS-Packer|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Baker&nbsp;Hughes&nbsp;CPS-Packer"<br>&nbsp;&nbsp;}<br>]|TesTrak LWD formation-pressure testing service offers real-time formation pressure and mobility data installed at Compression-Set type packer (Probe type specific from and trademark from Baker Hugues)|ttk-cpspacker|-|Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA a59ec04f.|2025-03-28T16:07:07+00:00|
|ttk-epacker|TTK-E-Packer|TestTrak - E-Packer|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Baker&nbsp;Hughes&nbsp;E-Packer"<br>&nbsp;&nbsp;}<br>]|TesTrak LWD formation-pressure testing service offers real-time formation pressure and mobility data - installed with a e-packer (Probe type specific from and trademark from Baker Hugues)|ttk-epacker|-|Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA a59ec04f.|2025-03-28T16:07:07+00:00|
|ttk-std|TTK-STD|TestTrak - Standard Packer|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Baker&nbsp;Hughes&nbsp;STD&nbsp;Packer"<br>&nbsp;&nbsp;}<br>]|TesTrak LWD formation-pressure testing service offers real-time formation pressure and mobility data - installed with a straddle packer (Probe type specific from and trademark from Baker Hugues)|ttk-std|-|Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA a59ec04f.|2025-03-28T16:07:07+00:00|
|ttk-xepacker|TTK-XE-Packer|TestTrak - XE-Packer|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Baker&nbsp;Hughes&nbsp;XE-Packer"<br>&nbsp;&nbsp;}<br>]|TesTrak LWD formation-pressure testing service offers real-time formation pressure and mobility data - installed with a xe-packer (Probe type specific from and trademark from Baker Hugues)|ttk-xepacker|-|Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA a59ec04f.|2025-03-28T16:07:07+00:00|
|Unknown|Unknown|Unknown|-|Unknown Probe Name|Unknown|-|Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA 092f829e.|2025-11-16T08:27:15+00:00|
|xpt-ep|XPT-EP|eXpressFormation Pressure Tester Eprobe|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Greenbay"<br>&nbsp;&nbsp;}<br>]|Reservoir Pressure While logging Probe - PressureExpress - Electrical Impedence probe  (Probe type specific from and trademark from SLB)|xpt-ep|-|Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA a59ec04f.|2025-03-28T16:07:07+00:00|
|xpt-ldp|XPT-LDP|eXpress Formation Pressure Tester Large Diameter Probe|-|Reservoir Pressure While logging Probe - PressureExpress - Standard type - probe  (Probe type specific from and trademark from SLB)|xpt-ldp|-|Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA a59ec04f.|2025-03-28T16:07:07+00:00|
|xpt-sp|XPT -SP|eXpress Formation Pressure Tester Standard Probe|-|Reservoir Pressure While logging Probe - PressureExpress - Standard type - probe  (Probe type specific from and trademark from SLB)|xpt-sp|-|Workbook ReferenceValues/Authoring/WellPressureTestProbeType.1.xlsx; commit SHA a59ec04f.|2025-03-28T16:07:07+00:00|


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# WellPressureTestProbeType.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Referred to by | [WellPressureTestAcquisitionJob.1.0.0](../master-data/WellPressureTestAcquisitionJob.1.0.0.md) | PressureTestsAcquisitionRuns[].InstalledProbeTypeIDs[] | many (as array) |  |
| Referred to by | [WellPressureTestAcquisitionJob.1.1.0](../master-data/WellPressureTestAcquisitionJob.1.1.0.md) | PressureTestsAcquisitionRuns[].InstalledProbeTypeIDs[] | many (as array) |  |
| Referred to by | [WellPressureTestAcquisitionJob.1.2.0](../master-data/WellPressureTestAcquisitionJob.1.2.0.md) | PressureTestsAcquisitionRuns[].InstalledProbeTypeIDs[] | many (as array) |  |
| Referred to by | [WellPressureTestRawMeasurement.1.0.0](../work-product-component/WellPressureTestRawMeasurement.1.0.0.md) | Measurements[].ActiveProbeTypeID | one |  |
| Referred to by | [WellPressureTestRawMeasurement.1.1.0](../work-product-component/WellPressureTestRawMeasurement.1.1.0.md) | Measurements[].ActiveProbeTypeID | one |  |

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# WellPressureTestProbeType.1.0.0 Usage (Untyped References)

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
_**Copyright 2024, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._