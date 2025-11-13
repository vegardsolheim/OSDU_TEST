<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# FluidPropertyName [Status: Accepted]
Fluid properties such as Ph, Pv, Yp, Oil/Water Ratio
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--FluidPropertyName:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M10, tag v0.13.0
* Governance Authorities: osdu
* Reference value type, governance model: OPEN
* Reference value workbook [FluidPropertyName.1.xlsx](../../ReferenceValues/Published/FluidPropertyName.1.xlsx)
* **Migration Guide (M26.0)** [`osdu:wks:reference-data--FluidPropertyName:1.0.0`](../../Guides/MigrationGuides/M26.0/reference-data--FluidPropertyName.1.0.0.md)
* **Migration Guide (M25.2)** [`osdu:wks:reference-data--FluidPropertyName:1.0.0`](../../Guides/MigrationGuides/M25.2/reference-data--FluidPropertyName.1.0.0.md)
* Link to &rarr; Proposal workbook [schema-FluidPropertyName.1.0.0.xlsx](../../Proposals/reference-data/schema-FluidPropertyName.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema FluidPropertyName.1.0.0.json](../../Authoring/reference-data/FluidPropertyName.1.0.0.json)
* Link to &rarr; [Generated Schema FluidPropertyName.1.0.0.json](../../Generated/reference-data/FluidPropertyName.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource FluidPropertyName.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/reference-data/FluidPropertyName.1.0.0.json)
* Link to &rarr; [Example Record FluidPropertyName.1.0.0.json](../../Examples/reference-data/FluidPropertyName.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams FluidPropertyName


## Outgoing Relationships for FluidPropertyName

<details><summary>Expand for Outgoing reference-data Relationships for included Fragments</summary>

| Outgoing reference-data Relationships for included Fragments |
|:----:|
| ![AbstractSystemProperties](../_diagrams/FragmentRelations/AbstractSystemProperties.1.0.0.png) |
| ![AbstractCommonResources](../_diagrams/FragmentRelations/AbstractCommonResources.1.0.0.png) |
| ![AbstractReferenceType](../_diagrams/FragmentRelations/AbstractReferenceType.1.0.0.png) |

</details>

![FluidPropertyName](../_diagrams/reference-data/FluidPropertyName.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## FluidPropertyName Referenced by other Entities

![FluidPropertyName](../_diagrams/reference-data/FluidPropertyName.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# FluidPropertyName Properties

## 1. Table of FluidPropertyName System Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:reference-data\-\-FluidPropertyName:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--FluidPropertyName:c6e75f78-1737-50fc-8511-9b932be88675|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--FluidPropertyName:1.0.0|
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


## 2. Table of FluidPropertyName Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.0](../abstract/AbstractCommonResources.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 3. Table of FluidPropertyName Data Properties, Section AbstractReferenceType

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


## 4. Table of FluidPropertyName Data Properties, Section IndividualProperties


### 4.1. Table of FluidPropertyName Data Properties, Section data

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 5. Table of FluidPropertyName Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Reference Values for FluidPropertyName

* Status: Published
* Governance: OPEN
* The table below shows all 99 values in the reference-values repository's manifest.
* Link to the full reference value manifest for &rarr; [FluidPropertyName](../../ReferenceValues/Manifests/reference-data/OPEN/FluidPropertyName.1.json).
* Link to the reference value workbook for &rarr; [FluidPropertyName.1.xlsx](../../ReferenceValues/Published/FluidPropertyName.1.xlsx).

|`id` with prefix `namespace:reference-data--FluidPropertyName:`|Code|Name|NameAlias|Description|Source|CommitDate|InactiveIndicator|AttributionAuthority|(COMPANY: insert comment)|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|100rpm|100rpm|100 RPM|-|Fann viscometer reading at 100 Revolutions Per Minute|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|200rpm|200rpm|200 RPM|-|Fann viscometer reading at 200 Revolutions Per Minute|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|300rpm|300rpm|300 RPM|-|Fann viscometer reading at 300 Revolutions Per Minute|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|30rpm|30rpm|30 RPM|-|Fann viscometer reading at 30 Revolutions Per Minute|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|3rpm|3rpm|3 RPM|-|Fann viscometer reading at 3 Revolutions Per Minute|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|6%20rpm|~~6 rpm~~|~~6 RPM~~|~~-~~|~~DEPRECATED: Please use Code=&quot;6rpm&quot; with Name=&quot;6 RPM&quot; instead. Fann viscometer reading at 6 Revolutions Per Minute~~|~~Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.~~|~~2025-11-13T12:26:48+00:00~~|~~True~~|~~OSDU~~|~~Deprecated use &#x27;6RPM&#x27; instead~~|
|600rpm|600rpm|600  RPM|-|Fann viscometer reading at 600 Revolutions Per Minute|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|60prm|60prm|60 RPM|-|Fann viscometer reading at 60 Revolutions Per Minute|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|6rpm|6rpm|6 RPM|-|Fann viscometer reading at 6 Revolutions Per Minute|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|OSDU|Removed space in code|
|ACS|ACS|Average Cutting Size|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"AverageCuttingSize"<br>&nbsp;&nbsp;}<br>]|Average Cutting Size|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|AkP1|AkP1|Alkalinity P1|-|Alkalinity point 1|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|AkP2|AkP2|Alkalinity P2|-|Alkalinity point 2|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|ASG|ASG|Average Specific Gravity|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"ASG"<br>&nbsp;&nbsp;}<br>]|Average specific gravity of solids.|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|BaritePercent|BaritePercent|Percent Barite|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"BaritePc"<br>&nbsp;&nbsp;}<br>]|Percent Barite|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|BrineDensity|BrineDensity|Brine Density|-|Brine density|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|BrinePercent|BrinePercent|Percent Brine|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"BrinePc"<br>&nbsp;&nbsp;}<br>]|Percent Brine|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|CalciumChloridePc|CalciumChloridePc|Percent Calcium Chloride|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"CaClPc"<br>&nbsp;&nbsp;}<br>]|Percent calcium chloride|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|CalciumChloride|CalciumChloride|Calcium Chloride|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"CaCl"<br>&nbsp;&nbsp;}<br>]|Calcium Chloride|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|Calcium|Calcium|Calcium|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Ca"<br>&nbsp;&nbsp;}<br>]|Calcium|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|Carbonate|Carbonate|Carbonate|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Carb"<br>&nbsp;&nbsp;}<br>]|Carbonate|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|Chlorides|Chlorides|Chlorides|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Chloride"<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Cl-"<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Cl"<br>&nbsp;&nbsp;}<br>]|Chlorides|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|OSDU|-|
|Comments|Comments|Comments|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Notes"<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Remarks"<br>&nbsp;&nbsp;}<br>]|Comments for Well Fluids Report|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|OSDU|-|
|ConsistencyIndex|ConsistencyIndex|Consistency Index|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"K"<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"kPrime"<br>&nbsp;&nbsp;}<br>]|Consistency index. Used in the Power Law and Herschel-Bulkley models.|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|DensityTemperature|DensityTemperature|Density Temperature|-|Temperature at which the Density was measured|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|Density|Density|Density|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Mud&nbsp;Weight"<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"MW"<br>&nbsp;&nbsp;}<br>]|Fluid Density|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|OSDU|-|
|ElectStab|ElectStab|Electric Stability|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Estab"<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"ES"<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Electric&nbsp;Stability"<br>&nbsp;&nbsp;}<br>]|Electric stability|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|OSDU|-|
|EquivalentCirculatingDensity|EquivalentCirculatingDensity|Equivalent Circulating Density|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"ECD"<br>&nbsp;&nbsp;}<br>]|Equivalent Circulating Density|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|EquivalentStaticDensity|EquivalentStaticDensity|Equivalent Static Density|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"ESD"<br>&nbsp;&nbsp;}<br>]|Equivalent static density|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|FilterCakeHthp|FilterCakeHthp|Filter Cake HTHP|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"FilterCakeHTHP"<br>&nbsp;&nbsp;}<br>]|High temperature high pressure filter cake|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|FilterCakeLtlp|FilterCakeLtlp|Filter Cake LTLP|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"FilterCakeLTLP"<br>&nbsp;&nbsp;}<br>]|Low temperature low pressure filter cake|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|FilterCake|FilterCake|Filter Cake|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"FC"<br>&nbsp;&nbsp;}<br>]|Filter Cake thickness|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|Filtrate%20API%20FL|Filtrate API FL|Filtrate API Fluid Loss|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"API&nbsp;Filtrate"<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"APIFiltrate"<br>&nbsp;&nbsp;}<br>]|Filtrate API fluid loss|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|OSDU|-|
|FiltrateHthp|FiltrateHthp|FiltrateHthp|-|Filtrate High Pressure High Temperature|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|OSDU|-|
|FiltrateLtlp|FiltrateLtlp|FiltrateLtlp|-|Low Pressure Low Temperature Filtrate|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|FiltratePressureHthp|FiltratePressureHthp|Filtrate Pressure HTHP|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Filtrate&nbsp;Pressure&nbsp;HTHP"<br>&nbsp;&nbsp;}<br>]|High Pressure High Temperature Filtrate Pressure|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|FiltrateTemperatureHthp|FiltrateTemperatureHthp|Filtrate Temperature HTHP|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Filtrate&nbsp;Temperature&nbsp;HTHP"<br>&nbsp;&nbsp;}<br>]|Filtrate Temperature High Pressure High Temperature|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|FlowBehaviorIndex|FlowBehaviorIndex|Flow Behavior Index|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"n"<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"nPrime"<br>&nbsp;&nbsp;}<br>]|A measure of the fluid&#x27;s non-Newtonian behavior. Used in the Power Law and Herschel-Bulkley models.|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|Gel0Sec|Gel0Sec|Gel0Sec|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"0SecGel"<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"0&nbsp;sec&nbsp;Gels"<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Gel0S"<br>&nbsp;&nbsp;}<br>]|Gel strength zero seconds|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|Gel10Min|Gel10Min|Gel10Min|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"10MinGel"<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"10&nbsp;min&nbsp;Gels"<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Gel10M"<br>&nbsp;&nbsp;}<br>]|Gel strength 10 Minutes|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|OSDU|-|
|Gel10Sec|Gel10Sec|Gel10Sec|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"10SecGel"<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"10&nbsp;sec&nbsp;Gels"<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Gel10S"<br>&nbsp;&nbsp;}<br>]|Gel strength 10 Seconds|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|OSDU|-|
|Gel30Min|Gel30Min|Gel30Min|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"30MinGel"<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"30&nbsp;min&nbsp;Gels"<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Gel30M"<br>&nbsp;&nbsp;}<br>]|Gel strength 30 Minutes|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|OSDU|-|
|HardnessCa|HardnessCa|Calcium Hardness|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"TotalHardness"<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Total&nbsp;Hardness"<br>&nbsp;&nbsp;}<br>]|Calcium hardness|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|HTHP%20Temp%20%28Deg%20F%29|HTHP Temp (Deg F)|HTHP Temp|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"HTHPTemp"<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"hthpTemp"<br>&nbsp;&nbsp;}<br>]|High Pressure High Temperature Temp (Deg F)|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|OSDU|-|
|Iron|Iron|Iron|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Fe"<br>&nbsp;&nbsp;}<br>]|Iron|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|KCl|KCl|Potassium Chloride|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"PotassiumChloride"<br>&nbsp;&nbsp;}<br>]|Potassium Chloride|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|KickToleranceIntensity|KickToleranceIntensity|Kick Tolerance Intensity|-|Kick Tolerance Intensity|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|KickToleranceVolume|KickToleranceVolume|Kick Tolerance Volume|-|Kick Tolerance Volume|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|Lgs|Lgs|Low Gravity Solids|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"LowGravitySolids"<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"LGS&nbsp;%"<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"LGS"<br>&nbsp;&nbsp;}<br>]|Low gravity solids|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|Lime|Lime|Lime|-|Excess Lime|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|OSDU|-|
|LossCirculationMaterial|LossCirculationMaterial|Loss Circulation Material|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"LCM"<br>&nbsp;&nbsp;}<br>]|Loss Circulation Material|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|Magnesium|Magnesium|Magnesium|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Mg"<br>&nbsp;&nbsp;}<br>]|Magnesium|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|Mbt|Mbt|Methylene Blue Test|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"MBT"<br>&nbsp;&nbsp;}<br>]|Methylene Blue Test|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|MetalRecovered|MetalRecovered|Metal Recovered|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Metal&nbsp;Recovered"<br>&nbsp;&nbsp;}<br>]|MetalRecovered|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|Mf|Mf|Methyl Orange Alkalinity|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Mf"<br>&nbsp;&nbsp;}<br>]|Methyl Orange Test|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|MudTempPh|MudTempPh|Mud Temperature Ph|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"MudTempPh"<br>&nbsp;&nbsp;}<br>]|Mud temperature when Ph was measured|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|NaCl|NaCl|Sodium Chloride|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"SodiumChloride"<br>&nbsp;&nbsp;}<br>]|Sodium Chloride|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|NAFContent|NAFContent|NAF Content|-|Non-aqueous Fluids Content|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|Oil%2FWater%20Ratio|Oil/Water Ratio|Oil/Water Ratio|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"OilWaterRatio"<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"OWR"<br>&nbsp;&nbsp;}<br>]|Oil/Water Ratio|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|OSDU|-|
|OilCtgDry|OilCtgDry|Oil Cuttings Dry Percent|-|Oil Cuttings Dry Percent|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|OilCtg|OilCtg|Oil Cuttings Percent|-|Oil Cuttings Percent|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|OilPc|OilPc|Percent Oil|-|Percent Oil|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|Ph|Ph|Ph|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"pH"<br>&nbsp;&nbsp;}<br>]|Ph|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|OSDU|-|
|PmFiltrate|PmFiltrate|Phenolphthalein Filtrate|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Pmf"<br>&nbsp;&nbsp;}<br>]|Phenolphthalein Filtrate|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|Pm|Pm|Phenolphthalein Alkalinity|-|Phenolphthalein Alkalinity|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|Polymer|Polymer|Polymer|-|Polymer|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|Potassium|Potassium|Potassium|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"K+"<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"K"<br>&nbsp;&nbsp;}<br>]|Potassium|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|OSDU|-|
|PressureRheology|PressureRheology|Pressure Rheology|-|Pressure of rheometer|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|PvTemp|PvTemp|Plastic Viscosity Temperature|-|Plastic Viscosity Temperature|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|Pv|Pv|Plastic Viscosity|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"PlasticViscosity"<br>&nbsp;&nbsp;}<br>]|Plastic Viscosity|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|OSDU|-|
|SaltConcentration|SaltConcentration|Salt Concentration|-|Salt Concentration|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|SaltPc|SaltPc|Percent Salt|-|Percent Salt|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|Salt|Salt|Salt|-|Salt|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|SandContent|SandContent|Sand Content|-|Sand Content|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|SandPc|SandPc|Percent Sand|-|Percent Sand|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|SodiumChloridePc|SodiumChloridePc|Percent Sodium Chloride|-|Percent Sodium Chloride|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|SolCorPc|SolCorPc|Percent Solids Corrected|-|Percent Solids Corrected|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|SolidsCalcPc|SolidsCalcPc|Percent Calculated Solids|-|Percent Calculated Solids|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|SolidsHiGravCorrected|SolidsHiGravCorrected|Corrected High Gravity Solids|-|Corrected High Gravity Solids|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|SolidsHiGravPc|SolidsHiGravPc|Percent High Gravity Solids|-|Percent High Gravity Solids|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|SolidsHiGrav|SolidsHiGrav|High Gravity Solids|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"HGS"<br>&nbsp;&nbsp;}<br>]|High Gravity Solids|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|SolidsLowGravCorrected|SolidsLowGravCorrected|Corrected Low Gravity Solids|-|Corrected Low Gravity Solids|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|SolidsLowGravPc|SolidsLowGravPc|Percent Low Gravity Solids|-|Percent Low Gravity Solids|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|SolidsPc|SolidsPc|Percent Solids|-|Percent Solids|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|Sulphide|Sulphide|Sulfide|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Sulfide"<br>&nbsp;&nbsp;}<br>]|Sulphide|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|Tau0|Tau0|True Yield Stress|-|True Yield Stress|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|OSDU|-|
|TCT|TCT|True crystallization temperature|-|True crystallization temperature|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|OSDU|-|
|TemperatureFlowLine|TemperatureFlowLine|Temperature Flow Line|-|Temperature of the flow line|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|TemperatureRheology|TemperatureRheology|Temperature Rheology|-|Temperature at time of rheometer measurement|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|TemperatureViscosity|TemperatureViscosity|Temperature Viscosity|-|Temperature of the funnel viscosity measurement|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|TSS|TSS|Total Suspended Solids|-|Total Suspended Solids|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|OSDU|-|
|TVD|TVD|True Vertical Depth|-|True vertical depth at the time of mud sample.|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|Type|~~Type~~|~~Type~~|~~-~~|~~DEPRECATED: Please use Code=&quot;Comments&quot; with Name=&quot;Comments&quot; instead. Type~~|~~Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.~~|~~2025-11-13T12:26:48+00:00~~|~~True~~|~~OSDU~~|~~DEPRECATED please use Comments Type~~|
|ViscosityFunnel|ViscosityFunnel|Funnel Viscosity|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Funnel&nbsp;Vis"<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Funnel&nbsp;Viscosity"<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"FV"<br>&nbsp;&nbsp;}<br>]|Viscosity Funnel|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|WaterPc|WaterPc|Percent Water|-|Percent Water|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|WaterPhaseSalinity|WaterPhaseSalinity|Water Phase Salinity|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"WPS"<br>&nbsp;&nbsp;}<br>]|Water Phase Salinity|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|WholeMudCalcium|WholeMudCalcium|Whole Mud Calcium|-|Whole Mud Calcium|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|WholeMudChloride|WholeMudChloride|Whole Mud Chloride|-|Whole Mud Chloride|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|
|Yp|Yp|Yield Point|-|Yield Point|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|OSDU|-|
|ZincOxide|ZincOxide|Zinc Oxide|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"ZnO"<br>&nbsp;&nbsp;}<br>]|Zinc Oxide|Workbook ReferenceValues/Published/FluidPropertyName.1.xlsx; commit SHA c62b659c.|2025-11-13T12:26:48+00:00|-|-|-|


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# FluidPropertyName.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Referred to by | [FluidsProgram.1.0.0](../master-data/FluidsProgram.1.0.0.md) | FluidIntervals[].FluidsSystem.FluidProperties[].FluidPropertyNameID | one |  |
| Referred to by | [FluidsProgram.1.1.0](../master-data/FluidsProgram.1.1.0.md) | FluidIntervals[].FluidsSystem.FluidProperties[].FluidPropertyNameID | one |  |
| Referred to by | [FluidsProgram.1.2.0](../master-data/FluidsProgram.1.2.0.md) | FluidIntervals[].FluidsSystem.FluidProperties[].FluidPropertyNameID | one |  |
| Referred to by | [FluidsProgram.1.3.0](../master-data/FluidsProgram.1.3.0.md) | FluidIntervals[].FluidsSystem.FluidProperties[].FluidPropertyNameID | one |  |

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# FluidPropertyName.1.0.0 Usage (Untyped References)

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