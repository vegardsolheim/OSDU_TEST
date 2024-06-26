<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# WorkflowPersonaType [Status: Accepted]
Name of the role or personas that the record is technical assurance value is valid or not valid for.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--WorkflowPersonaType:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M12, tag v0.15.0
* Governance Authorities: OSDU
* Reference value type, governance model: LOCAL
* Reference value workbook [WorkflowPersonaType.1.xlsx](../../ReferenceValues/Published/WorkflowPersonaType.1.xlsx)
* **Superseded by** &rarr; [`osdu:wks:reference-data--WorkflowPersonaType:1.0.1`](WorkflowPersonaType.1.0.1.md)
* **Migration Guide (M17)** [`osdu:wks:reference-data--WorkflowPersonaType:1.0.0` &rarr; `osdu:wks:reference-data--WorkflowPersonaType:1.0.1`](../../Guides/MigrationGuides/M17/WorkflowPersonaType.1.0.0.md)
* Link to &rarr; Proposal workbook [schema-WorkflowPersonaType.1.0.0.xlsx](../../Proposals/reference-data/schema-WorkflowPersonaType.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema WorkflowPersonaType.1.0.0.json](../../Authoring/reference-data/WorkflowPersonaType.1.0.0.json)
* Link to &rarr; [Generated Schema WorkflowPersonaType.1.0.0.json](../../Generated/reference-data/WorkflowPersonaType.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource WorkflowPersonaType.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/reference-data/WorkflowPersonaType.1.0.0.json)
* Link to &rarr; [Example Record WorkflowPersonaType.1.0.0.json](../../Examples/reference-data/WorkflowPersonaType.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams WorkflowPersonaType


## Outgoing Relationships for WorkflowPersonaType

<details><summary>Expand for Outgoing reference-data Relationships for included Fragments</summary>

| Outgoing reference-data Relationships for included Fragments |
|:----:|
| ![AbstractSystemProperties](../_diagrams/FragmentRelations/AbstractSystemProperties.1.0.0.png) |
| ![AbstractCommonResources](../_diagrams/FragmentRelations/AbstractCommonResources.1.0.0.png) |
| ![AbstractReferenceType](../_diagrams/FragmentRelations/AbstractReferenceType.1.0.0.png) |

</details>

![WorkflowPersonaType](../_diagrams/reference-data/WorkflowPersonaType.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## WorkflowPersonaType Referenced by other Entities

![WorkflowPersonaType](../_diagrams/reference-data/WorkflowPersonaType.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# WorkflowPersonaType Properties

## 1. Table of WorkflowPersonaType System Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:reference-data\-\-WorkflowPersonaType:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--WorkflowPersonaType:b18c9d2a-49cd-5ff7-b630-5c2661e6d73a|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--WorkflowPersonaType:1.0.0|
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


## 2. Table of WorkflowPersonaType Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.0](../abstract/AbstractCommonResources.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 3. Table of WorkflowPersonaType Data Properties, Section AbstractReferenceType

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


## 4. Table of WorkflowPersonaType Data Properties, Section IndividualProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 5. Table of WorkflowPersonaType Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Reference Values for WorkflowPersonaType

* **Note:** The example records refer to a newer schema version `osdu:wks:reference-data--WorkflowPersonaType:1.0.1`.
* Status: Published
* Governance: OPEN
* The table below shows all 41 values in the reference-values repository's manifest.
* Link to the full reference value manifest for &rarr; [WorkflowPersonaType](../../ReferenceValues/Manifests/reference-data/OPEN/WorkflowPersonaType.1.json).
* Link to the reference value workbook for &rarr; [WorkflowPersonaType.1.xlsx](../../ReferenceValues/Published/WorkflowPersonaType.1.xlsx).

|`id` with prefix `namespace:reference-data--WorkflowPersonaType:`|Code|Name|Alias|Description|Source|CommitDate|
|-----|-----|-----|-----|-----|-----|-----|
|All|All|All|-|All personas, without any limitations.|Workbook ReferenceValues/Published/WorkflowPersonaType.1.0.1.xlsx; commit SHA 5409ea1a.|2023-03-15T19:01:58+00:00|
|Assessor|Assessor|Assessor|-|One who leads or facilitates the evaluation of an opportunity and creates an estimate value for such opportunity.|Workbook ReferenceValues/Published/WorkflowPersonaType.1.0.1.xlsx; commit SHA 5409ea1a.|2023-03-15T19:01:58+00:00|
|Biostratigrapher|Biostratigrapher|Biostratigrapher|-|Persona relating to the use of fossil evidence to determine the age and depositional environment of hydrocarbon-bearing formations and assess their potential for hydrocarbon resources|Workbook ReferenceValues/Published/WorkflowPersonaType.1.0.1.xlsx; commit SHA 5409ea1a.|2023-03-15T19:01:58+00:00|
|CarbonEmissionAnalyst|CarbonEmissionAnalyst|Carbon Emission Analyst|-|Persona specialising in measuring, monitoring and analysing greenhouse gas emissions and its impact on the environment|Workbook ReferenceValues/Published/WorkflowPersonaType.1.0.1.xlsx; commit SHA 5409ea1a.|2023-03-15T19:01:58+00:00|
|ClimateScientist|ClimateScientist|Climate Scientist|-|Persona responsible of studying the earth&#x27;s climate and its changes to understand the climate system and predict future climate change|Workbook ReferenceValues/Published/WorkflowPersonaType.1.0.1.xlsx; commit SHA 5409ea1a.|2023-03-15T19:01:58+00:00|
|CoreAnalyst|CoreAnalyst|Core Analyst|-|Persona specialising in examining core samples to determine rock properties, fluids content and reservoir characteristics|Workbook ReferenceValues/Published/WorkflowPersonaType.1.0.1.xlsx; commit SHA 5409ea1a.|2023-03-15T19:01:58+00:00|
|DataAnalyst|DataAnalyst|Data Analyst|-|One who uses data analytics to seek out opportunities for business insights.|Workbook ReferenceValues/Published/WorkflowPersonaType.1.0.1.xlsx; commit SHA 5409ea1a.|2023-03-15T19:01:58+00:00|
|DataArchitect|DataArchitect|Data Architect|-|One who supports all data professionals implement data architecture, data formats, data modeling, and data analysis. Data Modelling responsibilities can be performed by a separate specialist.|Workbook ReferenceValues/Published/WorkflowPersonaType.1.0.1.xlsx; commit SHA 5409ea1a.|2023-03-15T19:01:58+00:00|
|DatabaseAdministrator|DatabaseAdministrator|Database Administrator|-|One who engineers and manages cost-effective databases, performs application-related changes and maintenance (e.g. backups, restores, refreshes, scripts, upgrades, vendor patches), resolves database issues, continuously improve security settings, integrity requirements and other database support processes.|Workbook ReferenceValues/Published/WorkflowPersonaType.1.0.1.xlsx; commit SHA 5409ea1a.|2023-03-15T19:01:58+00:00|
|DataCoordinator|DataCoordinator|Data Coordinator|-|One who is coordinating data lifecycle process from data receipt to data delivery to data storage.|Workbook ReferenceValues/Published/WorkflowPersonaType.1.0.1.xlsx; commit SHA 5409ea1a.|2023-03-15T19:01:58+00:00|
|DataEngineer|DataEngineer|Data Engineer|-|One who builds data products and engineers data to support business processes|Workbook ReferenceValues/Published/WorkflowPersonaType.1.0.1.xlsx; commit SHA 5409ea1a.|2023-03-15T19:01:58+00:00|
|DataModeler|DataModeler|Data Modeler|-|One who discovers, analyses and scopes data requirements, represents those requirements in a form of conceptual, logical or physical data model, delivers and maintains metadata standards, data models and data integration processes, together with associated data formats and data types.|Workbook ReferenceValues/Published/WorkflowPersonaType.1.0.1.xlsx; commit SHA 5409ea1a.|2023-03-15T19:01:58+00:00|
|DataOperationsAnalyst|DataOperationsAnalyst|Data Operations Analyst|-|One who is analysing, designing, ingesting, transforming, consolidating and storing data as well as making it accessible and available to various data consumers, whether human resources (including business analysts, software developers and data scientists) or systems and applications.|Workbook ReferenceValues/Published/WorkflowPersonaType.1.0.1.xlsx; commit SHA 5409ea1a.|2023-03-15T19:01:58+00:00|
|DataProductOwner|DataProductOwner|Data Product Owner|-|One who collaborates with multiple teams and stakeholders to deliver a data product to the customer.|Workbook ReferenceValues/Published/WorkflowPersonaType.1.0.1.xlsx; commit SHA 5409ea1a.|2023-03-15T19:01:58+00:00|
|DataQualityAnalyst|DataQualityAnalyst|Data Quality Analyst|-|One who plans, implements and controls activities that apply quality management techniques to data in order to assure it is fit for consumption and meets the needs of data consumers.|Workbook ReferenceValues/Published/WorkflowPersonaType.1.0.1.xlsx; commit SHA 5409ea1a.|2023-03-15T19:01:58+00:00|
|DataScientist|DataScientist|Data Scientist|-|One who uses data visualization, statistical analysis, pattern recognition, and machine learning, along with business domain knowledge and subject-specific models to solve science, engineering, operations, supply chain, and commercial data problems.|Workbook ReferenceValues/Published/WorkflowPersonaType.1.0.1.xlsx; commit SHA 5409ea1a.|2023-03-15T19:01:58+00:00|
|DataSecurityAnalyst|DataSecurityAnalyst|Data Security Analyst|-|One who defines, plans, develops and executes security policies and procedures to provide proper authentication, authorisation, access and auditing of data and information assets|Workbook ReferenceValues/Published/WorkflowPersonaType.1.0.1.xlsx; commit SHA 5409ea1a.|2023-03-15T19:01:58+00:00|
|DrillingEngineer|DrillingEngineer|Drilling Engineer|-|Persona specialising in how to safely and effectively drill wellbores|Workbook ReferenceValues/Published/WorkflowPersonaType.1.0.1.xlsx; commit SHA 5409ea1a.|2023-03-15T19:01:58+00:00|
|ExplorationGeophysicist|ExplorationGeophysicist|Geophysicist|-|Persona who employs geophysical techniques, including seismic, magnetic, electromagnetic and gravity surveys, to locate and evaluate the prospects for natural resources, like oil and gas|Workbook ReferenceValues/Published/WorkflowPersonaType.1.0.1.xlsx; commit SHA 5409ea1a.|2023-03-15T19:01:58+00:00|
|Geochemist|Geochemist|Geochemist|-|A geochemist studies the chemical composition and processes of the Earth and its components|Workbook ReferenceValues/Published/WorkflowPersonaType.1.0.1.xlsx; commit SHA 5409ea1a.|2023-03-15T19:01:58+00:00|
|Geodesist|Geodesist|Geodesist|-|One who measures and monitors the Earth’s size and shape, geodynamic phenomena (e.g., tides and polar motion), and gravity field to determine the exact coordinates of any point on Earth and how that point will move over time.|Workbook ReferenceValues/Published/WorkflowPersonaType.1.0.1.xlsx; commit SHA 5409ea1a.|2023-03-15T19:01:58+00:00|
|Geologic%20Modeler|Geologic Modeler|Geologic Modeler|-|One who constructs multidimensional models to representing the geology in the subsurface|Workbook ReferenceValues/Published/WorkflowPersonaType.1.0.1.xlsx; commit SHA 5409ea1a.|2023-03-15T19:01:58+00:00|
|GeomechanicSpecialist|GeomechanicSpecialist|Geomechanic Specialist|-|One who measures, models and predicts the mechanical response of rocks and soils to various stress and pressure conditions at a wide range of scales from plates to pores.|Workbook ReferenceValues/Published/WorkflowPersonaType.1.0.1.xlsx; commit SHA 5409ea1a.|2023-03-15T19:01:58+00:00|
|Geoscientist|Geoscientist|Geoscientist|-|One who studies the history, composition, and processes that make up earth often recorded in the rocks|Workbook ReferenceValues/Published/WorkflowPersonaType.1.0.1.xlsx; commit SHA 5409ea1a.|2023-03-15T19:01:58+00:00|
|Micropaleontologist|Micropaleontologist|Micropaleontologist|-|Persona specialising in the study of microscopic fossils, such as foraminifera and ostracods, to determine the age, depositional environment, and potential for oil and gas resources in sedimentary rock formations|Workbook ReferenceValues/Published/WorkflowPersonaType.1.0.1.xlsx; commit SHA 5409ea1a.|2023-03-15T19:01:58+00:00|
|OperationsGeologist|OperationsGeologist|Operations Geologist|-|One who develops a drilling &amp; evaluation program that will allow the well to reach, evaluate, and if applicable, complete in the geologic objectives in a safe, economical, and environmentally sound manner as part of a multi discipline team|Workbook ReferenceValues/Published/WorkflowPersonaType.1.0.1.xlsx; commit SHA 5409ea1a.|2023-03-15T19:01:58+00:00|
|Paleontologist|Paleontologist|Paleontologist|-|Persona specialised in the study of fossilized plants and animals to determine the age, depositional environment, and potential for oil and gas resources in sedimentary rock formations|Workbook ReferenceValues/Published/WorkflowPersonaType.1.0.1.xlsx; commit SHA 5409ea1a.|2023-03-15T19:01:58+00:00|
|Palynologist|Palynologist|Palynologist|-|Persona specialising in the study of microscopic organic matter, such as pollen and spores of algae, to determine the age, depositional environment, and hydrocarbon source rock potential of sedimentary rock formations|Workbook ReferenceValues/Published/WorkflowPersonaType.1.0.1.xlsx; commit SHA 5409ea1a.|2023-03-15T19:01:58+00:00|
|PetroleumSystemAnalyst|PetroleumSystemAnalyst|Petroleum System Analyst|-|Persona relating to the use of geological, geophysical, and geochemical data to understand the source, migration, and trapping of petroleum, and to create models that predict where and how oil and gas may accumulate.|Workbook ReferenceValues/Published/WorkflowPersonaType.1.0.1.xlsx; commit SHA 5409ea1a.|2023-03-15T19:01:58+00:00|
|Petrophysicist|Petrophysicist|Petrophysicist|-|Persona specialised in determining the rock and fluid properties of subsurface to quantify and develop hydrocarbon resources|Workbook ReferenceValues/Published/WorkflowPersonaType.1.0.1.xlsx; commit SHA 5409ea1a.|2023-03-15T19:01:58+00:00|
|ProductionEngineer|ProductionEngineer|Production Engineer|-|Persona specialising in the setup of well completions and their production plans to most efficiently produce|Workbook ReferenceValues/Published/WorkflowPersonaType.1.0.1.xlsx; commit SHA 5409ea1a.|2023-03-15T19:01:58+00:00|
|RecordsManagementProfessional|RecordsManagementProfessional|Records Management Professional|-|One who plans, implements and controls activities for lifecycle management of physical or digital records or documents in a physical or digital archive or library|Workbook ReferenceValues/Published/WorkflowPersonaType.1.0.1.xlsx; commit SHA 5409ea1a.|2023-03-15T19:01:58+00:00|
|ReservoirEngineer|ReservoirEngineer|Reservoir Engineer|-|Persona relating to the study of petroleum reservoirs and the hydrocarbons contained within them to understand how best to produce them|Workbook ReferenceValues/Published/WorkflowPersonaType.1.0.1.xlsx; commit SHA 5409ea1a.|2023-03-15T19:01:58+00:00|
|ReservoirGeologist|ReservoirGeologist|Reservoir Geologist|-|Persona specialising in the characterization of subsurface hydrocarbon reservoirs, utilizing geological and geophysical data|Workbook ReferenceValues/Published/WorkflowPersonaType.1.0.1.xlsx; commit SHA 5409ea1a.|2023-03-15T19:01:58+00:00|
|ReservoirModeler|ReservoirModeler|Reservoir Modeler|-|One who integrates geoscience and engineering concepts into a model to characterize a reservoir including the reservoir quality, architecture, and fluid distribution.|Workbook ReferenceValues/Published/WorkflowPersonaType.1.0.1.xlsx; commit SHA 5409ea1a.|2023-03-15T19:01:58+00:00|
|Sedimentologist|Sedimentologist|Sedimentologist|-|Persona specialising in analysing and interpreting rock formations and examining rock characteristics|Workbook ReferenceValues/Published/WorkflowPersonaType.1.0.1.xlsx; commit SHA 5409ea1a.|2023-03-15T19:01:58+00:00|
|SeismicInterpreter|SeismicInterpreter|Seismic Interpreter|-|One who examines and interprets the geophysical volumes of seismic data into geological products.|Workbook ReferenceValues/Published/WorkflowPersonaType.1.0.1.xlsx; commit SHA 5409ea1a.|2023-03-15T19:01:58+00:00|
|SeismicProcessor|SeismicProcessor|Seismic Processor|-|One who specializes in the geophysical processing of seismic data and derivatives delivering new volumes of data to meet business and technical objectives.|Workbook ReferenceValues/Published/WorkflowPersonaType.1.0.1.xlsx; commit SHA 5409ea1a.|2023-03-15T19:01:58+00:00|
|Stratigrapher|Stratigrapher|Stratigrapher|-|Persona specialised in the analysis of rock strata to reconstruct geological history, determine relative ages of rocks and formations, and interpret depositional environments and geological processes|Workbook ReferenceValues/Published/WorkflowPersonaType.1.0.1.xlsx; commit SHA 5409ea1a.|2023-03-15T19:01:58+00:00|
|StructuralGeologist|StructuralGeologist|Structural Geologist|-|Persona specialised in the study of rock deformation and structure to identify and assess potential traps for hydrocarbon reservoirs|Workbook ReferenceValues/Published/WorkflowPersonaType.1.0.1.xlsx; commit SHA 5409ea1a.|2023-03-15T19:01:58+00:00|
|WellEngineer|WellEngineer|Well Engineer|-|Persona specialising in how to safely and effectively complete wellbores and perform well management activities|Workbook ReferenceValues/Published/WorkflowPersonaType.1.0.1.xlsx; commit SHA 5409ea1a.|2023-03-15T19:01:58+00:00|


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# WorkflowPersonaType.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Referred to by | [AbstractContact.1.1.0](../abstract/AbstractContact.1.1.0.md) | WorkflowPersonaTypeID | one |  |
| Referred to by | [AbstractTechnicalAssurance.1.0.0](../abstract/AbstractTechnicalAssurance.1.0.0.md) | AcceptableUsage[].WorkflowPersona | one |  |
| Referred to by | [AbstractTechnicalAssurance.1.0.0](../abstract/AbstractTechnicalAssurance.1.0.0.md) | UnacceptableUsage[].WorkflowPersona | one |  |
| Referred to by | [AbstractTechnicalAssurance.1.1.0](../abstract/AbstractTechnicalAssurance.1.1.0.md) | AcceptableUsage[].WorkflowPersona | one |  |
| Referred to by | [AbstractTechnicalAssurance.1.1.0](../abstract/AbstractTechnicalAssurance.1.1.0.md) | UnacceptableUsage[].WorkflowPersona | one |  |
| Referred to by | [AbstractTechnicalAssurance.1.2.0](../abstract/AbstractTechnicalAssurance.1.2.0.md) | AcceptableUsage[].WorkflowPersonaTypeID | one |  |
| Referred to by | [AbstractTechnicalAssurance.1.2.0](../abstract/AbstractTechnicalAssurance.1.2.0.md) | AcceptableUsage[].WorkflowPersona | one | Deprecated |
| Referred to by | [AbstractTechnicalAssurance.1.2.0](../abstract/AbstractTechnicalAssurance.1.2.0.md) | UnacceptableUsage[].WorkflowPersonaTypeID | one |  |
| Referred to by | [AbstractTechnicalAssurance.1.2.0](../abstract/AbstractTechnicalAssurance.1.2.0.md) | UnacceptableUsage[].WorkflowPersona | one | Deprecated |
| Referred to by | [UserProfile.1.0.0](../master-data/UserProfile.1.0.0.md) | UserWorkflowPersonaTypeIDs[] | many (as array) |  |

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# WorkflowPersonaType.1.0.0 Usage (Untyped References)

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Referred to by | [AbstractReferenceValueUpgrade.1.0.0](../abstract/AbstractReferenceValueUpgrade.1.0.0.md) | LookUp.AnyReferenceDataRecordID.SupersededBy | one | Untyped relationship |
| Referred to by | [AbstractReferenceValueUpgrade.2.0.0](../abstract/AbstractReferenceValueUpgrade.2.0.0.md) | LookUp.AnyReferenceDataRecordID.SupersededBy | one | Untyped relationship |
| Referred to by | [DataQuality.1.2.0](../work-product-component/DataQuality.1.2.0.md) | EvaluatedRecordID | one | Untyped relationship |
| Referred to by | [DataQuality.1.3.0](../work-product-component/DataQuality.1.3.0.md) | EvaluatedRecordID | one | Untyped relationship |
| Referred to by | [DataQuality.2.0.0](../work-product-component/DataQuality.2.0.0.md) | EvaluatedRecordID | one | Untyped relationship |
| Referred to by | [ExternalReferenceValueMapping.1.0.0](ExternalReferenceValueMapping.1.0.0.md) | SimpleMap.ReferenceValueID | one | Untyped relationship |
| Referred to by | [ExternalReferenceValueMapping.1.0.0](ExternalReferenceValueMapping.1.0.0.md) | ComplexMappings[].ReferenceValueID | one | Untyped relationship |
| Referred to by | [ExternalReferenceValueMappingSet.1.0.0](ExternalReferenceValueMappingSet.1.0.0.md) | Mappings[].SimpleMap.ReferenceValueID | one | Untyped relationship |
| Referred to by | [ExternalReferenceValueMappingSet.1.0.0](ExternalReferenceValueMappingSet.1.0.0.md) | Mappings[].ComplexMappings[].ReferenceValueID | one | Untyped relationship |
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