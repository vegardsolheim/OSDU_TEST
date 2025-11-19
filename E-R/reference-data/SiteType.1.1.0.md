<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# SiteType [Status: Accepted]
Identifies the type of non-facility location (e.g. beach, oil seep, outcrop, sinkhole) that can be used for energy industry related activities, such as the collection of a rock or fluid sample. Being different from a facility, a generic site is usually a natural location, not a man-made structure or a grouping of equipment.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--SiteType:1.1.0`
* Schema status: PUBLISHED
* First deployed with milestone M26.0, tag v0.29.0
* Governance Authorities: OSDU
* Reference value type, governance model: OPEN
* Reference value workbook [SiteType.1.xlsx](../../ReferenceValues/Published/SiteType.1.xlsx)
* **Migration Guide (M26.0)** [`osdu:wks:reference-data--SiteType:1.0.0` &rarr; `osdu:wks:reference-data--SiteType:1.1.0`](../../Guides/MigrationGuides/M26.0/reference-data--SiteType.1.0.0.md)
* **Migration Guide (M25.8)** [`osdu:wks:reference-data--SiteType:1.0.0` &rarr; `osdu:wks:reference-data--SiteType:1.1.0`](../../Guides/MigrationGuides/M25.8/reference-data--SiteType.1.0.0.md)
* Link to &rarr; Proposal workbook [schema-SiteType.1.1.0.xlsx](../../Proposals/reference-data/schema-SiteType.1.1.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema SiteType.1.1.0.json](../../Authoring/reference-data/SiteType.1.1.0.json)
* Link to &rarr; [Generated Schema SiteType.1.1.0.json](../../Generated/reference-data/SiteType.1.1.0.json)
* Link to &rarr; [Community Schema Registration Resource SiteType.1.1.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/reference-data/SiteType.1.1.0.json)
* Link to &rarr; [Example Record SiteType.1.1.0.json](../../Examples/reference-data/SiteType.1.1.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams SiteType


## Outgoing Relationships for SiteType

<details><summary>Expand for Outgoing reference-data Relationships for included Fragments</summary>

| Outgoing reference-data Relationships for included Fragments |
|:----:|
| ![AbstractSystemProperties](../_diagrams/FragmentRelations/AbstractSystemProperties.1.0.0.png) |
| ![AbstractCommonResources](../_diagrams/FragmentRelations/AbstractCommonResources.1.0.1.png) |
| ![AbstractReferenceType](../_diagrams/FragmentRelations/AbstractReferenceType.1.0.0.png) |

</details>

![SiteType](../_diagrams/reference-data/SiteType.1.1.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## SiteType Referenced by other Entities

![SiteType](../_diagrams/reference-data/SiteType.1.1.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# SiteType Properties

## 1. Table of SiteType System Properties (Version 1.1.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:reference-data\-\-SiteType:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--SiteType:711ff43f-6df7-5c53-9220-8b26db9ab942|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--SiteType:1.1.0|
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


## 2. Table of SiteType Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.1](../abstract/AbstractCommonResources.1.0.1.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 3. Table of SiteType Data Properties, Section AbstractReferenceType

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


## 4. Table of SiteType Data Properties, Section IndividualProperties


### 4.1. Table of SiteType Data Properties, Section data

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 5. Table of SiteType Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Reference Values for SiteType

* Status: Published
* Governance: OPEN
* The table below shows all 57 values in the reference-values repository's manifest.
* Link to the full reference value manifest for &rarr; [SiteType](../../ReferenceValues/Manifests/reference-data/OPEN/SiteType.1.json).
* Link to the reference value workbook for &rarr; [SiteType.1.xlsx](../../ReferenceValues/Published/SiteType.1.xlsx).

|`id` with prefix `namespace:reference-data--SiteType:`|Code|Name|NameAlias|Description|ID|Source|CommitDate|InactiveIndicator|(COMPANY: insert comment)|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|Adit|Adit|Adit|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"ADIT"<br>&nbsp;&nbsp;}<br>]|A horizontal or nearly horizontal entrance to an underground mine|Adit|Workbook ReferenceValues/Published/SiteType.1.xlsx; commit SHA 0d5b6d39.|2025-10-03T03:51:05+00:00|-|-|
|ArtificialExposure|ArtificialExposure|Artificial exposure|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"ARTEX"<br>&nbsp;&nbsp;}<br>]|An artificially exposed surface like a road cut|ArtificialExposure|Workbook ReferenceValues/Published/SiteType.1.xlsx; commit SHA 0d5b6d39.|2025-10-03T03:51:05+00:00|-|-|
|Beach|Beach|Beach|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"BEACH"<br>&nbsp;&nbsp;}<br>]|A pebbly or sandy shore, especially by the sea between high- and low-water marks|Beach|Workbook ReferenceValues/Published/SiteType.1.xlsx; commit SHA 0d5b6d39.|2025-10-03T03:51:05+00:00|-|-|
|Biomass|~~Biomass~~|~~Biomass~~|~~[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"BIO"<br>&nbsp;&nbsp;}<br>]~~|~~DEPRECATED: Please use Code=&quot;FacilityType:PowerPlant&quot; with Name=&quot;Power Plant&quot; instead. Biomass power generation plant~~|~~Biomass~~|~~Workbook ReferenceValues/Published/SiteType.1.xlsx; commit SHA 0d5b6d39.~~|~~2025-10-03T03:51:05+00:00~~|~~True~~|~~Soft deprecate  By OSDU definitions, this is a Facility, not a Site~~|
|Canal|Canal|Canal|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"CANAL"<br>&nbsp;&nbsp;}<br>]|A canal is an artificial waterway across a drainage divide that connects two drainage basins.|Canal|Workbook ReferenceValues/Published/SiteType.1.xlsx; commit SHA 0d5b6d39.|2025-10-03T03:51:05+00:00|-|Fix formatting, clarification|
|Cement|~~Cement~~|~~Cement~~|~~[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"CEM"<br>&nbsp;&nbsp;}<br>]~~|~~DEPRECATED: Please use Code=&quot;FacilityType:Factory&quot; with Name=&quot;Factory&quot; instead. Cement industrial factory~~|~~Cement~~|~~Workbook ReferenceValues/Published/SiteType.1.xlsx; commit SHA 0d5b6d39.~~|~~2025-10-03T03:51:05+00:00~~|~~True~~|~~Soft deprecate  By OSDU definitions, this is a Facility, not a Site~~|
|Coal|~~Coal~~|~~Coal~~|~~[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"COAL"<br>&nbsp;&nbsp;}<br>]~~|~~DEPRECATED: Please use Code=&quot;FacilityType:PowerPlant&quot; with Name=&quot;Power Plant&quot; instead. Coal power generation plant~~|~~Coal~~|~~Workbook ReferenceValues/Published/SiteType.1.xlsx; commit SHA 0d5b6d39.~~|~~2025-10-03T03:51:05+00:00~~|~~True~~|~~Soft deprecate  By OSDU definitions, this is a Facility, not a Site~~|
|Cogeneration|~~Cogeneration~~|~~Cogeneration~~|~~[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"COG"<br>&nbsp;&nbsp;}<br>]~~|~~DEPRECATED: Please use Code=&quot;FacilityType:PowerPlant&quot; with Name=&quot;Power Plant&quot; instead. Cogeneration power generation plant~~|~~Cogeneration~~|~~Workbook ReferenceValues/Published/SiteType.1.xlsx; commit SHA 0d5b6d39.~~|~~2025-10-03T03:51:05+00:00~~|~~True~~|~~Soft deprecate  By OSDU definitions, this is a Facility, not a Site~~|
|Deposit|Deposit|Deposit|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"DEPOSIT"<br>&nbsp;&nbsp;}<br>]|A deposit refers to a naturally occurring accumulation of minerals, organic materials, or geological substances (e.g., tar sands) concentrated in the Earth&#x27;s crust, often formed through long-term geological processes like sedimentation, chemical precipitation, or biological activity.|Deposit|Workbook ReferenceValues/Published/SiteType.1.xlsx; commit SHA 0d5b6d39.|2025-10-03T03:51:05+00:00|-|Wordsmithed description|
|DredgeSite|DredgeSite|Dredge site|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"DREDGE"<br>&nbsp;&nbsp;}<br>]|A dredge site is a specific location, typically in a body of water such as a river, seabed, or harbor, where material (e.g., sediment, minerals, or debris) is excavated or removed using dredging equipment to deepen channels, extract resources, or clean and maintain waterways.|DredgeSite|Workbook ReferenceValues/Published/SiteType.1.xlsx; commit SHA 0d5b6d39.|2025-10-03T03:51:05+00:00|-|Wordsmithed description|
|Drillhole|~~Drillhole~~|~~Drillhole~~|~~[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"DRILLHOLE"<br>&nbsp;&nbsp;}<br>]~~|~~DEPRECATED: Please use Code=&quot;FacilityType:Wellbore&quot; with Name=&quot;Wellbore&quot; instead. Capture this relationship from master-data--Wellbore rather than master-data--GenericFacility. A hole drilled for the purpose of mineral exploration, mineral resource delineation or resource expansion~~|~~Drillhole~~|~~Workbook ReferenceValues/Published/SiteType.1.xlsx; commit SHA 0d5b6d39.~~|~~2025-10-03T03:51:05+00:00~~|~~True~~|~~Soft deprecate  By OSDU definitions, this is a Facility, not a Site~~|
|Fen|Fen|Fen|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"FEN"<br>&nbsp;&nbsp;}<br>]|A type of peat-accumulating wetland fed by mineral-rich ground or surface water|Fen|Workbook ReferenceValues/Published/SiteType.1.xlsx; commit SHA 0d5b6d39.|2025-10-03T03:51:05+00:00|-|-|
|Field|~~Field~~|~~Field~~|~~[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"FIELD"<br>&nbsp;&nbsp;}<br>]~~|~~DEPRECATED: Please use master-data--Field or SiteType &quot;Deposit&quot; instead, as appropriate. Mineral deposit that has been exploited for commercial purposes~~|~~Field~~|~~Workbook ReferenceValues/Published/SiteType.1.xlsx; commit SHA 0d5b6d39.~~|~~2025-10-03T03:51:05+00:00~~|~~True~~|~~Soft deprecate  By OSDU definitions, Field is its own master-data schema, not a Site~~|
|Fumarole|Fumarole|Fumarole|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"FUMAROLE"<br>&nbsp;&nbsp;}<br>]|A vent that emits hot gases to the atmosphere, usually associated with past or current magmatic activity below|Fumarole|Workbook ReferenceValues/Published/SiteType.1.xlsx; commit SHA 0d5b6d39.|2025-10-03T03:51:05+00:00|-|-|
|Geothermal|~~Geothermal~~|~~Geothermal~~|~~[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"GEOTH"<br>&nbsp;&nbsp;}<br>]~~|~~DEPRECATED: Please use Code=&quot;FacilityType:PowerPlant&quot; with Name=&quot;Power Plant&quot; instead. Geothermal power generation plant~~|~~Geothermal~~|~~Workbook ReferenceValues/Published/SiteType.1.xlsx; commit SHA 0d5b6d39.~~|~~2025-10-03T03:51:05+00:00~~|~~True~~|~~Soft deprecate  By OSDU definitions, this is a Facility, not a Site~~|
|Geyser|Geyser|Geyser|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"GEYSER"<br>&nbsp;&nbsp;}<br>]|A hot spring that intermittently erupts a spray of steam and hot water. Caused by the heating of groundwater within a confined opening in hot rock.|Geyser|Workbook ReferenceValues/Published/SiteType.1.xlsx; commit SHA 0d5b6d39.|2025-10-03T03:51:05+00:00|-|-|
|Hydro|~~Hydro~~|~~Hydro~~|~~[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"HYDR"<br>&nbsp;&nbsp;}<br>]~~|~~DEPRECATED: Please use Code=&quot;FacilityType:PowerPlant&quot; with Name=&quot;Power Plant&quot; instead. Hydro power generation plant~~|~~Hydro~~|~~Workbook ReferenceValues/Published/SiteType.1.xlsx; commit SHA 0d5b6d39.~~|~~2025-10-03T03:51:05+00:00~~|~~True~~|~~Soft deprecate  By OSDU definitions, this is a Facility, not a Site~~|
|IndustrialPlant|~~IndustrialPlant~~|~~Industrial Plant~~|~~[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"INDPLT"<br>&nbsp;&nbsp;}<br>]~~|~~DEPRECATED: Please use Code=&quot;FacilityType:Factory&quot; with Name=&quot;Factory&quot; instead. Industrial factories including steel and cement~~|~~IndustrialPlant~~|~~Workbook ReferenceValues/Published/SiteType.1.xlsx; commit SHA 0d5b6d39.~~|~~2025-10-03T03:51:05+00:00~~|~~True~~|~~Soft deprecate  By OSDU definitions, this is a Facility, not a Site~~|
|InjectionSystem|~~InjectionSystem~~|~~Injection System~~|~~[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"INJSYS"<br>&nbsp;&nbsp;}<br>]~~|~~DEPRECATED: Please use Code=&quot;FacilityType:InjectionSystem&quot; with Name=&quot;Injection System&quot; instead. An injection system or station from which fluids are injected through well(s) into a producing reservoir~~|~~InjectionSystem~~|~~Workbook ReferenceValues/Published/SiteType.1.xlsx; commit SHA 0d5b6d39.~~|~~2025-10-03T03:51:05+00:00~~|~~True~~|~~Soft deprecate  By OSDU definitions, this is a Facility, not a Site~~|
|Lake|Lake|Lake|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"LAKE"<br>&nbsp;&nbsp;}<br>]|A lake is a large, inland body of water, surrounded by land, and typically formed through geological or hydrological processes such as glacial activity, tectonic movements, or river flow.|Lake|Workbook ReferenceValues/Published/SiteType.1.xlsx; commit SHA 0d5b6d39.|2025-10-03T03:51:05+00:00|-|Better description|
|Marsh|Marsh|Marsh|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"MARSH"<br>&nbsp;&nbsp;}<br>]|A marsh is a type of wetland characterized by waterlogged, nutrient-rich soil and dominated by herbaceous plants like grasses, reeds, and sedges.|Marsh|Workbook ReferenceValues/Published/SiteType.1.xlsx; commit SHA 0d5b6d39.|2025-10-03T03:51:05+00:00|-|Better description|
|MineDump|MineDump|Mine dump|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"MDUMP"<br>&nbsp;&nbsp;}<br>]|A stockpile of mined overburden or ore that was not processed|MineDump|Workbook ReferenceValues/Published/SiteType.1.xlsx; commit SHA 0d5b6d39.|2025-10-03T03:51:05+00:00|-|-|
|MineTailing|MineTailing|Mine tailing|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"TAIL"<br>&nbsp;&nbsp;}<br>]|A pond, dam or dump in which mine tailings (waste materials from mining, such as rock, chemicals, and water), are stored|MineTailing|Workbook ReferenceValues/Published/SiteType.1.xlsx; commit SHA 0d5b6d39.|2025-10-03T03:51:05+00:00|-|Wordsmithed description|
|MineTunnel|MineTunnel|Mine tunnel|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"MTUNNEL"<br>&nbsp;&nbsp;}<br>]|A mine tunnel is a horizontal or nearly horizontal passageway in an underground mine.|MineTunnel|Workbook ReferenceValues/Published/SiteType.1.xlsx; commit SHA 0d5b6d39.|2025-10-03T03:51:05+00:00|-|Clarification, syntax|
|Mine|Mine|Mine|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"MINE"<br>&nbsp;&nbsp;}<br>]|A mine is an excavation or site where minerals, ores, or other valuable geological materials are extracted from the earth.|Mine|Workbook ReferenceValues/Published/SiteType.1.xlsx; commit SHA 0d5b6d39.|2025-10-03T03:51:05+00:00|-|Clarify description. Note that this is not Mutually Exclusive from other entries, but it is not the focus of this cleanup, June 2025.|
|Miscellaneous|~~Miscellaneous~~|~~Miscellaneous~~|~~[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"MISC"<br>&nbsp;&nbsp;}<br>]~~|~~DEPRECATED: Please use an appropriate SiteType or FacilityType instead. Various Oil sites (Refinery, Terminal, Tanks, raw crudes, Drill mud, Landfill)~~|~~Miscellaneous~~|~~Workbook ReferenceValues/Published/SiteType.1.xlsx; commit SHA 0d5b6d39.~~|~~2025-10-03T03:51:05+00:00~~|~~True~~|~~Soft deprecate  By OSDU definitions, this is a Facility, not a Site~~|
|MudPool|MudPool|Mud Pool|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"MUDPOOL"<br>&nbsp;&nbsp;}<br>]|Mudpot, or mud pool, is a sort of acidic hot spring, or fumarole, with limited water|MudPool|Workbook ReferenceValues/Published/SiteType.1.xlsx; commit SHA 0d5b6d39.|2025-10-03T03:51:05+00:00|-|-|
|Nuclear|~~Nuclear~~|~~Nuclear~~|~~[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"NUCR"<br>&nbsp;&nbsp;}<br>]~~|~~DEPRECATED: Please use Code=&quot;FacilityType:PowerPlant&quot; with Name=&quot;Power Plant&quot; instead. Nuclear power generation plant~~|~~Nuclear~~|~~Workbook ReferenceValues/Published/SiteType.1.xlsx; commit SHA 0d5b6d39.~~|~~2025-10-03T03:51:05+00:00~~|~~True~~|~~Soft deprecate  By OSDU definitions, this is a Facility, not a Site~~|
|OpenPitMine|OpenPitMine|Open pit mine|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"OPMINE"<br>&nbsp;&nbsp;}<br>]|An open pit mine is a mine in which the ore is exposed to the surface, generally being excavated from a pit.|OpenPitMine|Workbook ReferenceValues/Published/SiteType.1.xlsx; commit SHA 0d5b6d39.|2025-10-03T03:51:05+00:00|-|Syntax, clarification|
|OpenSea|OpenSea|Open Sea|-|Open sea is a location in an ocean or sea, far away from land, which is not further differentiated.|OpenSea|Workbook ReferenceValues/Published/SiteType.1.xlsx; commit SHA 0d5b6d39.|2025-10-03T03:51:05+00:00|-|-|
|Outcrop|Outcrop|Outcrop|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"OTCP"<br>&nbsp;&nbsp;}<br>]|An outcrop is bedrock or another type of rock formation visibly exposed on the surface of the earth.|Outcrop|Workbook ReferenceValues/Published/SiteType.1.xlsx; commit SHA 0d5b6d39.|2025-10-03T03:51:05+00:00|-|-|
|Petcoke|~~Petcoke~~|~~Petcoke~~|~~[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"PETCO"<br>&nbsp;&nbsp;}<br>]~~|~~DEPRECATED: Please use Code=&quot;FacilityType:PowerPlant&quot; with Name=&quot;Power Plant&quot; instead. Petcoke power generation plant~~|~~Petcoke~~|~~Workbook ReferenceValues/Published/SiteType.1.xlsx; commit SHA 0d5b6d39.~~|~~2025-10-03T03:51:05+00:00~~|~~True~~|~~Soft deprecate  By OSDU definitions, this is a Facility, not a Site~~|
|Pit|Pit|Pit|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"PIT"<br>&nbsp;&nbsp;}<br>]|Shallow surface pit or trench|Pit|Workbook ReferenceValues/Published/SiteType.1.xlsx; commit SHA 0d5b6d39.|2025-10-03T03:51:05+00:00|-|-|
|PlayaLake|PlayaLake|Playa lake|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"PLAYA"<br>&nbsp;&nbsp;}<br>]|A playa lake is a dry or ephemeral lake, usually in interior desert basins or adjacent to the coast in arid or semiarid regions.|PlayaLake|Workbook ReferenceValues/Published/SiteType.1.xlsx; commit SHA 0d5b6d39.|2025-10-03T03:51:05+00:00|-|Clarify description|
|Pond|Pond|Pond|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"POND"<br>&nbsp;&nbsp;}<br>]|An artificial or natural pond, smaller than a lake|Pond|Workbook ReferenceValues/Published/SiteType.1.xlsx; commit SHA 0d5b6d39.|2025-10-03T03:51:05+00:00|-|-|
|Pool|Pool|Pool|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"POOL"<br>&nbsp;&nbsp;}<br>]|A geothermal pool or hot lake|Pool|Workbook ReferenceValues/Published/SiteType.1.xlsx; commit SHA 0d5b6d39.|2025-10-03T03:51:05+00:00|-|-|
|Port|~~Port~~|~~Port~~|~~[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"PORT"<br>&nbsp;&nbsp;}<br>]~~|~~DEPRECATED: Please use Code=&quot;FacilityType:ShippingPort&quot; with Name=&quot;Shipping Port&quot; instead. Shipping ports~~|~~Port~~|~~Workbook ReferenceValues/Published/SiteType.1.xlsx; commit SHA 0d5b6d39.~~|~~2025-10-03T03:51:05+00:00~~|~~True~~|~~Soft deprecate  By OSDU definitions, this is a Facility, not a Site~~|
|PowerPlant|~~PowerPlant~~|~~Power Plant~~|~~[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"POWPLT"<br>&nbsp;&nbsp;}<br>]~~|~~DEPRECATED: Please use Code=&quot;FacilityType:PowerPlant&quot; with Name=&quot;Power Plant&quot; instead. Power generation plant~~|~~PowerPlant~~|~~Workbook ReferenceValues/Published/SiteType.1.xlsx; commit SHA 0d5b6d39.~~|~~2025-10-03T03:51:05+00:00~~|~~True~~|~~Soft deprecate  By OSDU definitions, this is a Facility, not a Site~~|
|River|River|River|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"RIVER"<br>&nbsp;&nbsp;}<br>]|A river is a natural flowing body of freshwater that moves along a defined channel, typically from higher to lower elevation, eventually emptying into a sea, lake, or another river.|River|Workbook ReferenceValues/Published/SiteType.1.xlsx; commit SHA 0d5b6d39.|2025-10-03T03:51:05+00:00|-|Better description|
|SaltFlat|SaltFlat|Salt flat|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"SALTFLAT"<br>&nbsp;&nbsp;}<br>]|Flat expanses of ground covered with salt and other minerals|SaltFlat|Workbook ReferenceValues/Published/SiteType.1.xlsx; commit SHA 0d5b6d39.|2025-10-03T03:51:05+00:00|-|-|
|Seabed|Seabed|Seabed|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"SEABED"<br>&nbsp;&nbsp;}<br>]|A location at the seafloor or ocean floor|Seabed|Workbook ReferenceValues/Published/SiteType.1.xlsx; commit SHA 0d5b6d39.|2025-10-03T03:51:05+00:00|-|-|
|Seep|Seep|Seep|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"SEEP"<br>&nbsp;&nbsp;}<br>]|A seep is a natural, slow release of liquid hydrocarbons, water, or gas from underground reservoirs to the Earth&#x27;s surface|Seep|Workbook ReferenceValues/Published/SiteType.1.xlsx; commit SHA 0d5b6d39.|2025-10-03T03:51:05+00:00|-|Needs wordsmithed description|
|Shaft|Shaft|Shaft|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"SHAFT"<br>&nbsp;&nbsp;}<br>]|A vertical or steeply inclined passageway in an underground mine|Shaft|Workbook ReferenceValues/Published/SiteType.1.xlsx; commit SHA 0d5b6d39.|2025-10-03T03:51:05+00:00|-|-|
|ShallowSurfaceCores|ShallowSurfaceCores|Shallow Surface Cores|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"SCORE"<br>&nbsp;&nbsp;}<br>]|Var shallow surf cores, incl. piston-, vibra-, dart-, soft sed-, box-, but excl. drop- (SGC)|ShallowSurfaceCores|Workbook ReferenceValues/Published/SiteType.1.xlsx; commit SHA 0d5b6d39.|2025-10-03T03:51:05+00:00|-|Problematic item; Not yet discussed|
|Sinkhole|Sinkhole|Sinkhole|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"SINKHOLE"<br>&nbsp;&nbsp;}<br>]|A depression in the ground created by erosion and the drainage of water, that has no natural external surface drainage|Sinkhole|Workbook ReferenceValues/Published/SiteType.1.xlsx; commit SHA 0d5b6d39.|2025-10-03T03:51:05+00:00|-|-|
|Slick|Slick|Slick|-|A slick is a layer or film of hydrocarbon oil floating on the surface of a natural body of water, such as an ocean, river, or lake, often as a result of an oil spill or natural seep.|Slick|Workbook ReferenceValues/Published/SiteType.1.xlsx; commit SHA 0d5b6d39.|2025-10-03T03:51:05+00:00|-|-|
|Solar|~~Solar~~|~~Solar~~|~~[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"SOLR"<br>&nbsp;&nbsp;}<br>]~~|~~DEPRECATED: Please use Code=&quot;FacilityType:PowerPlant&quot; with Name=&quot;Power Plant&quot; instead. Solar power generation plant~~|~~Solar~~|~~Workbook ReferenceValues/Published/SiteType.1.xlsx; commit SHA 0d5b6d39.~~|~~2025-10-03T03:51:05+00:00~~|~~True~~|~~Soft deprecate  By OSDU definitions, this is a Facility, not a Site~~|
|Spring|Spring|Spring|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"SPRING"<br>&nbsp;&nbsp;}<br>]|A natural spring of water, of any temperature.|Spring|Workbook ReferenceValues/Published/SiteType.1.xlsx; commit SHA 0d5b6d39.|2025-10-03T03:51:05+00:00|-|Needs wordsmithed description|
|Steel|~~Steel~~|~~Steel~~|~~[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"STL"<br>&nbsp;&nbsp;}<br>]~~|~~DEPRECATED: Please use Code=&quot;FacilityType:Factory&quot; with Name=&quot;Factory&quot; instead. Steel industrial factory~~|~~Steel~~|~~Workbook ReferenceValues/Published/SiteType.1.xlsx; commit SHA 0d5b6d39.~~|~~2025-10-03T03:51:05+00:00~~|~~True~~|~~Soft deprecate  By OSDU definitions, this is a Facility, not a Site~~|
|Storage|~~Storage~~|~~Storage~~|~~[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"STOR"<br>&nbsp;&nbsp;}<br>]~~|~~DEPRECATED: Please use Code=&quot;FacilityType:PowerPlant&quot; with Name=&quot;Power Plant&quot; instead. Storage power generation plant~~|~~Storage~~|~~Workbook ReferenceValues/Published/SiteType.1.xlsx; commit SHA 0d5b6d39.~~|~~2025-10-03T03:51:05+00:00~~|~~True~~|~~Soft deprecate  By OSDU definitions, this is a Facility, not a Site~~|
|Stream|Stream|Stream|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"STREAM"<br>&nbsp;&nbsp;}<br>]|A geomorphological stream is a naturally flowing watercourse shaped by geological and climatic processes, which contributes to the erosion, transportation, and deposition of sediments, thereby influencing the landforms and overall physical landscape in its drainage basin.|Stream|Workbook ReferenceValues/Published/SiteType.1.xlsx; commit SHA 0d5b6d39.|2025-10-03T03:51:05+00:00|-|Wordsmithed description|
|UndergroundMine|UndergroundMine|Underground mine|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"UGMINE"<br>&nbsp;&nbsp;}<br>]|An underground mine is a mine in which ore is not exposed to the surface and is accessed by shafts, adits, declines or ramps.|UndergroundMine|Workbook ReferenceValues/Published/SiteType.1.xlsx; commit SHA 0d5b6d39.|2025-10-03T03:51:05+00:00|-|Clarify description|
|Vented|Vented|Vented|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"VENT"<br>&nbsp;&nbsp;}<br>]|Vented Site|Vented|Workbook ReferenceValues/Published/SiteType.1.xlsx; commit SHA 0d5b6d39.|2025-10-03T03:51:05+00:00|-|Needs wordsmithed description; not yet discussed|
|Waste|~~Waste~~|~~Waste~~|~~[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"WAST"<br>&nbsp;&nbsp;}<br>]~~|~~DEPRECATED: Please use Code=&quot;FacilityType:PowerPlant&quot; with Name=&quot;Power Plant&quot; instead. Waste power generation plant~~|~~Waste~~|~~Workbook ReferenceValues/Published/SiteType.1.xlsx; commit SHA 0d5b6d39.~~|~~2025-10-03T03:51:05+00:00~~|~~True~~|~~Soft deprecate  By OSDU definitions, this is a Facility, not a Site~~|
|WaveAndTidal|~~WaveAndTidal~~|~~Wave and Tidal~~|~~[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"WAVTID"<br>&nbsp;&nbsp;}<br>]~~|~~DEPRECATED: Please use Code=&quot;FacilityType:PowerPlant&quot; with Name=&quot;Power Plant&quot; instead. Wave and Tidal power generation plant~~|~~WaveAndTidal~~|~~Workbook ReferenceValues/Published/SiteType.1.xlsx; commit SHA 0d5b6d39.~~|~~2025-10-03T03:51:05+00:00~~|~~True~~|~~Soft deprecate  By OSDU definitions, this is a Facility, not a Site~~|
|Wellbore|~~Wellbore~~|~~Wellbore~~|~~[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"WELLBORE"<br>&nbsp;&nbsp;}<br>]~~|~~DEPRECATED: Please use Code=&quot;FacilityType:Wellbore&quot; with Name=&quot;Wellbore&quot; instead. Capture this relationship from master-data--Wellbore rather than master-data--GenericFacility. A type of borehole, which is a narrow shaft that is drilled into the ground~~|~~Wellbore~~|~~Workbook ReferenceValues/Published/SiteType.1.xlsx; commit SHA 0d5b6d39.~~|~~2025-10-03T03:51:05+00:00~~|~~True~~|~~Soft deprecate  OSDU classifies a Wellbore as a specialized Facility, not a Site~~|
|Wind|~~Wind~~|~~Wind~~|~~[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"WIND"<br>&nbsp;&nbsp;}<br>]~~|~~DEPRECATED: Please use Code=&quot;FacilityType:PowerPlant&quot; with Name=&quot;Power Plant&quot; instead. Wind power generation plant~~|~~Wind~~|~~Workbook ReferenceValues/Published/SiteType.1.xlsx; commit SHA 0d5b6d39.~~|~~2025-10-03T03:51:05+00:00~~|~~True~~|~~Soft deprecate  By OSDU definitions, this is a Facility, not a Site~~|


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# SiteType.1.1.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Referred to by | [GenericSite.1.0.0](../master-data/GenericSite.1.0.0.md) | SiteTypeID | one |  |
| Referred to by | [GenericSite.1.1.0](../master-data/GenericSite.1.1.0.md) | SiteTypeID | one |  |
| Referred to by | [GenericSite.1.1.1](../master-data/GenericSite.1.1.1.md) | SiteTypeID | one |  |

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# SiteType.1.1.0 Usage (Untyped References)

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