<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# OsduDomain [Status: Accepted]
A multi-level domain hierarchy with a domain definition in description.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--OsduDomain:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M20, tag v0.23.0
* Governance Authorities: OSDU
* Reference value type, governance model: FIXED
* Reference value workbook [OsduDomain.1.xlsx](../../ReferenceValues/Published/OsduDomain.1.xlsx)
* **Migration Guide (M25.7)** [`osdu:wks:reference-data--OsduDomain:1.0.0`](../../Guides/MigrationGuides/M25.7/reference-data--OsduDomain.1.0.0.md)
* **Migration Guide (M21)** [`osdu:wks:reference-data--OsduDomain:1.0.0`](../../Guides/MigrationGuides/M21/reference-data--OsduDomain.1.0.0.md)
* Link to &rarr; Proposal workbook [schema-OsduDomain.1.0.0.xlsx](../../Proposals/reference-data/schema-OsduDomain.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema OsduDomain.1.0.0.json](../../Authoring/reference-data/OsduDomain.1.0.0.json)
* Link to &rarr; [Generated Schema OsduDomain.1.0.0.json](../../Generated/reference-data/OsduDomain.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource OsduDomain.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/reference-data/OsduDomain.1.0.0.json)
* Link to &rarr; [Example Record OsduDomain.1.0.0.json](../../Examples/reference-data/OsduDomain.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams OsduDomain


## Outgoing Relationships for OsduDomain

<details><summary>Expand for Outgoing reference-data Relationships for included Fragments</summary>

| Outgoing reference-data Relationships for included Fragments |
|:----:|
| ![AbstractSystemProperties](../_diagrams/FragmentRelations/AbstractSystemProperties.1.0.0.png) |
| ![AbstractCommonResources](../_diagrams/FragmentRelations/AbstractCommonResources.1.0.0.png) |
| ![AbstractReferenceType](../_diagrams/FragmentRelations/AbstractReferenceType.1.0.0.png) |

</details>

![OsduDomain](../_diagrams/reference-data/OsduDomain.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## OsduDomain Referenced by other Entities

![OsduDomain](../_diagrams/reference-data/OsduDomain.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# OsduDomain Properties

## 1. Table of OsduDomain System Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:reference-data\-\-OsduDomain:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--OsduDomain:ed688d8e-8f93-54d8-a7a9-89d33b30809c|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--OsduDomain:1.0.0|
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


## 2. Table of OsduDomain Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.0](../abstract/AbstractCommonResources.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 3. Table of OsduDomain Data Properties, Section AbstractReferenceType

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


## 4. Table of OsduDomain Data Properties, Section IndividualProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.ParentID<br> &rarr; [OsduDomain](OsduDomain.1.0.0.md)| |string|optional|Parent ID|The parent domain. Root level (L1) domain keep this property absent.|<code>^[\w\-\.]+:reference-data\-\-OsduDomain:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [OsduDomain](OsduDomain.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Level| |string|optional|Level|The level in the domain hierarchy, starting with L1 at the root.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 5. Table of OsduDomain Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Reference Values for OsduDomain

* Status: Published
* Governance: FIXED
* The table below shows all 37 values in the reference-values repository's manifest.
* Link to the full reference value manifest for &rarr; [OsduDomain](../../ReferenceValues/Manifests/reference-data/FIXED/OsduDomain.1.json).
* Link to the reference value workbook for &rarr; [OsduDomain.1.xlsx](../../ReferenceValues/Published/OsduDomain.1.xlsx).

|`id` with prefix `namespace:reference-data--OsduDomain:`|Code|Name|NameAlias|Description|AttributionAuthority|Level|Source|CommitDate|ParentID|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|Generic.Catalogs|Generic.Catalogs|Catalogs|-|Universal reference data that is not specific to a particular domain.|OSDU|L2|Workbook ReferenceValues/Published/OsduDomain.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|OsduDomain:Generic:|
|Generic.DataQuality|Generic.DataQuality|Data Quality|-|Covers all management aspects of the degree of usability of the enterprise’s data, including analysis and metrics, accuracy, assurance, governance, completeness and corrective/sustaining actions.|OSDU|L2|Workbook ReferenceValues/Published/OsduDomain.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|OsduDomain:Generic:|
|Generic.Entitlements|Generic.Entitlements|Entitlements|-|Covers the issues relating to data access and security – which enables users to control of access to data, and what can be done with it.|OSDU|L2|Workbook ReferenceValues/Published/OsduDomain.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|OsduDomain:Generic:|
|Generic.Environment|Generic.Environment|Environment|-|Covers the surroundings in which an entity operates, including air, water, land, natural resources, flora, fauna, humans and their interrelation.|OSDU|L2|Workbook ReferenceValues/Published/OsduDomain.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|OsduDomain:Generic:|
|Generic.LegalAgreement|Generic.LegalAgreement|Legal Agreement|-|Covers current and historical information about authorization or consents to undertake operations or business activities. . This can be referred as License, Contract, Lease, Concession and allows to track detailed information about the contents of applications, documents or other material submitted as supporting materials and relationships to any licenses or consents received as a result|OSDU|L2|Workbook ReferenceValues/Published/OsduDomain.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|OsduDomain:Generic:|
|Generic.Location|Generic.Location|Location|-|Describes the geodetic data (coordinates, datum, projection system) and the definition and data structures for geographically and/or political bounded areas.|OSDU|L2|Workbook ReferenceValues/Published/OsduDomain.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|OsduDomain:Generic:|
|Generic.Organisation|Generic.Organisation|Organisation|-|It is a company, person, consortium or regulatory body such as a jurisdiction, agency or government department.|OSDU|L2|Workbook ReferenceValues/Published/OsduDomain.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|OsduDomain:Generic:|
|Generic.ProcessSafety|Generic.ProcessSafety|Process Safety|-|A disciplined framework for managing the integrity of operating systems and processes handling hazardous substances by applying good design principles, engineering, and operating practices. (AiCHE)|OSDU|L2|Workbook ReferenceValues/Published/OsduDomain.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|OsduDomain:Generic:|
|Generic.ProjectActivityStudyLifecycle|Generic.ProjectActivityStudyLifecycle|Project/Activity/Study Lifecycle|-|Represents generic activities, projects, studies including involvements with data, physical facilities, business associates, etc.|OSDU|L2|Workbook ReferenceValues/Published/OsduDomain.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|OsduDomain:Generic:|
|Generic|Generic|Generic|-|This subject area includes all the data categories which are transverse to the whole specialized data domains. This holds all the entities which have a lifecycle independent of any business domain – as being related to the platform operations, to the &quot;supports&quot; of the business (finance, human resources, etc.) or as being inherited from the routine (countries, unit of measure, etc.)|OSDU|L1|Workbook ReferenceValues/Published/OsduDomain.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|-|
|Mining.MineEnvironmentalManagement|Mining.MineEnvironmentalManagement|Mine Environmental Management|-|Encompasses environmental monitoring, waste rock and tailings management, water treatment, land rehabilitation, closure planning, and regulatory compliance related to environmental impacts of mining activities.|-|L2|Workbook ReferenceValues/Published/OsduDomain.1.xlsx; commit SHA e9562bfc.|2025-07-15T14:49:33+00:00|OsduDomain:Mining:|
|Mining.MinePlanningDesign|Mining.MinePlanningDesign|Mine Planning &amp; Design|-|Encompasses mine feasibility studies, reserve classification, mine design, production scheduling, equipment selection, infrastructure planning, and economic modeling for both surface and underground mining operations.|-|L2|Workbook ReferenceValues/Published/OsduDomain.1.xlsx; commit SHA e9562bfc.|2025-07-15T14:49:33+00:00|OsduDomain:Mining:|
|Mining.MineralExploration|Mining.MineralExploration|Mineral Exploration|-|Covers geological surveys, geochemical analysis, geophysical investigations, drilling programs, mineralisation and resource estimation activities conducted to identify and evaluate mineral deposits prior to development.|-|L2|Workbook ReferenceValues/Published/OsduDomain.1.xlsx; commit SHA e9562bfc.|2025-07-15T14:49:33+00:00|OsduDomain:Mining:|
|Mining.MineralProcessing|Mining.MineralProcessing|Mineral Processing|-|Encompasses ore beneficiation, crushing, grinding, separation, concentration, smelting, refining, and metallurgical processes to convert raw ore into marketable mineral products, including recovery rates and process optimization.|-|L2|Workbook ReferenceValues/Published/OsduDomain.1.xlsx; commit SHA e9562bfc.|2025-07-15T14:49:33+00:00|OsduDomain:Mining:|
|Mining.MiningOperations|Mining.MiningOperations|Mining Operations|-|Covers active extraction activities including drilling, blasting, excavation, hauling, material handling, and operational performance metrics for both surface mining (open pit, strip mining) and underground mining methods.|-|L2|Workbook ReferenceValues/Published/OsduDomain.1.xlsx; commit SHA e9562bfc.|2025-07-15T14:49:33+00:00|OsduDomain:Mining:|
|Mining.MiningSupplyChainLogistics|Mining.MiningSupplyChainLogistics|Mining Supply Chain &amp; Logistics|-|Covers material handling systems, transportation networks, stockpile management, product shipping, supply chain optimization, and logistics coordination from mine to market delivery.|-|L2|Workbook ReferenceValues/Published/OsduDomain.1.xlsx; commit SHA e9562bfc.|2025-07-15T14:49:33+00:00|OsduDomain:Mining:|
|Mining|Mining|Mining|-|This domain encompasses all data related to the extraction, processing, and production of solid mineral resources from the earth, covering the complete lifecycle from exploration through closure.|OSDU|L1|Workbook ReferenceValues/Published/OsduDomain.1.xlsx; commit SHA e9562bfc.|2025-07-15T14:49:33+00:00|-|
|Production.ProductionAccounting|Production.ProductionAccounting|Production Accounting|-|Production accounting involves the allocated reporting of all forms of material or energy production or generation, such as volumetric, mass, and energy data.|-|L2|Workbook ReferenceValues/Published/OsduDomain.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|OsduDomain:Production:|
|Production.ProductionForecast|Production.ProductionForecast|Production Forecast|-|It is an estimate of expected material or energy production based on past production history. The objective of this process is to build, assess, and communicate a technically defensible projection of future production|-|L2|Workbook ReferenceValues/Published/OsduDomain.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|OsduDomain:Production:|
|Production.ProductionOptimization|Production.ProductionOptimization|Production Optimization|-|Production optimization focuses on arranging of all forms of material or energy production in a manner that balances efficiency, cost &amp; profits through proper planning and scheduling and operations.|-|L2|Workbook ReferenceValues/Published/OsduDomain.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|OsduDomain:Production:|
|Production|Production|Production|-|This domain applies to all forms of material, fluid or energy production or generation, such as those from conventional hydrocarbons, material mining, mineral production, or renewable sources. It also includes fluid injection or disposal (such as water injection or disposal, or carbon dioxide injection as part of CCUS activities). Production encompasses details about the entities involved, output quantities, the method of production and distribution, and information on the extraction, injection or generation process.|OSDU|L1|Workbook ReferenceValues/Published/OsduDomain.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|-|
|Subsurface.GeologyPetrophysics|Subsurface.GeologyPetrophysics|Geology / Petrophysics|-|The physical history of the earth and its life as recorded in the rocks, including petrophysical measurements.|OSDU|L2|Workbook ReferenceValues/Published/OsduDomain.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|OsduDomain:Subsurface:|
|Subsurface.Geophysics|Subsurface.Geophysics|Geophysics|-|The physics of the Earth, especially its electrical, gravitational and magnetic fields and propagation of elastic (seismic) waves within it.|OSDU|L2|Workbook ReferenceValues/Published/OsduDomain.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|OsduDomain:Subsurface:|
|Subsurface.Reservoir|Subsurface.Reservoir|Reservoir|-|A network of porous and permeable subsurface rock bodies that store and transmit fluids within a natural pressure system.|OSDU|L2|Workbook ReferenceValues/Published/OsduDomain.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|OsduDomain:Subsurface:|
|Subsurface|Subsurface|Subsurface|-|Data about or related to something located or introduced beneath the surface of the earth.|OSDU|L1|Workbook ReferenceValues/Published/OsduDomain.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|-|
|SurfaceFacilities.FacilityEquipmentOperationsMaintenance|SurfaceFacilities.FacilityEquipmentOperationsMaintenance|Facility &amp; Equipment Operations &amp; Maintenance|-|Covers the equipment maintenance and inspection strategies based on risk, availability requirements, reliability information, degradation mechanisms and failure modes, resulting in planned/preventive maintenance and inspection details, programs and schedules.|-|L2|Workbook ReferenceValues/Published/OsduDomain.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|OsduDomain:SurfaceFacilities:|
|SurfaceFacilities.Facility|SurfaceFacilities.Facility|Process Facility|-|The collection of commonly owned or operated equipment at any life cycle stage that is located within a specific geographic boundary or surface site for the purpose of production, processing, transmission, storage, or distribution of products prior to the point of custody transfer.|-|L2|Workbook ReferenceValues/Published/OsduDomain.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|OsduDomain:SurfaceFacilities:|
|SurfaceFacilities.ProcessEquipment|SurfaceFacilities.ProcessEquipment|Process Equipment|-|Manufactured, non consumable and uniquely identifiable objects that are of importance to the enterprise to track at the individual instance level. This represents the technical or &#x27;physical&#x27; part of the Plant Maintenance Asset structure as opposed to Functional Locations. Instrument is a subtype of equipment, used directly or indirectly to measure and/or control a variable.|-|L2|Workbook ReferenceValues/Published/OsduDomain.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|OsduDomain:SurfaceFacilities:|
|SurfaceFacilities|SurfaceFacilities|Surface Facilities|-|A facility is defined as being a piece of equipment, a collection of pieces of equipment, or a role that a piece of equipment plays.  Facilities are required to handle any kind of energy sources, to transform, store, transfer them. These facilities can be everything from gas processing plants and batteries to pumps, metering station, and pipelines.  The facility is an assembly of equipment, assembled to perform a physical or chemical process. A facility represents the high-level function to be performed and is decomposed in process units.|OSDU|L1|Workbook ReferenceValues/Published/OsduDomain.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|-|
|Well.Completion|Well.Completion|Completion|-|Completion is a overloaded term that means many different things depending on context.  It has to do with all the things that have to be done between a borehole being finished drilling to TD, to the well being put on production. We have avoided using the term &quot;Completion&quot; in OSDU, preferring &quot;Perforation Interval&quot;, &quot;Isolated Interval&quot;, &quot;Wellbore Opening&quot; as less ambiguous terms.|-|L2|Workbook ReferenceValues/Published/OsduDomain.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|OsduDomain:Well:|
|Well.Materials|Well.Materials|Materials|-|Consumable supplies that are physically used up or permanently altered during well construction or operations activities.|-|L2|Workbook ReferenceValues/Published/OsduDomain.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|OsduDomain:Well:|
|Well.WellActivity|Well.WellActivity|Well Activity|-|An operation performed on a well to accomplish a predetermined objective. This may be as short as a few hours in duration, or may last several days, weeks or even months. It will have one or more associated daily Operations Reports, and may have other associated data as well.|-|L2|Workbook ReferenceValues/Published/OsduDomain.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|OsduDomain:Well:|
|Well.Wellbore|Well.Wellbore|Wellbore|-|A unique well path beginning from the top of the outermost casing string and extending to the total drilled depth of an individual hole. A wellbore may have another wellbore as a parent; in this case, the child wellbore includes a common section from the wellhead down to where it exits the parent wellbore and continues to the total depth of the hole.|-|L2|Workbook ReferenceValues/Published/OsduDomain.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|OsduDomain:Well:|
|Well.WellEquipment|Well.WellEquipment|Well Equipment|-|Manufactured, non consumable and uniquely identifiable objects permanently installed in a well.|-|L2|Workbook ReferenceValues/Published/OsduDomain.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|OsduDomain:Well:|
|Well.WellPlan|Well.WellPlan|Well Plan|-|The description of a proposed wellbore including shape, orientation, depth, tubulars, downhole equipment, and evaluation; and the detailed procedure for execution of well construction operations.|-|L2|Workbook ReferenceValues/Published/OsduDomain.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|OsduDomain:Well:|
|Well.Well|Well.Well|Well|-|A proposed, permitted or actual drilled hole in the ground designed to exchange (or facilitate the exchange of) fluids between a subsurface reservoir and the surface (or another reservoir), or to enable the detection and measurement of rock properties. A well consists of one or more wellbores, extending from the bottom of each wellbore up to the top of the Xmas tree on the wellhead.|-|L2|Workbook ReferenceValues/Published/OsduDomain.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|OsduDomain:Well:|
|Well|Well|Well|-|A proposed, permitted or actual drilled hole in the ground designed to exchange (or facilitate the exchange of) fluids between a subsurface reservoir and the surface (or another reservoir), or to enable the detection and measurement of rock properties.|OSDU|L1|Workbook ReferenceValues/Published/OsduDomain.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|-|


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# OsduDomain.1.0.0 Usage (Untyped References)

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