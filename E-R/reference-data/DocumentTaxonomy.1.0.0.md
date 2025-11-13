<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# DocumentTaxonomy [Status: Accepted]
The Document Taxonomy provides a structured taxonomy for categorising document types. This taxonomy adheres to a consistent naming convention of a DISCIPLINE followed by a relevant DocumentType. In the practical implementation it uses a dot-based nomenclature e.g., <DISCIPLINE>.<DocumentType>, allowing for a two level hierarchy of the document type to support classification and search.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--DocumentTaxonomy:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M25.1, tag v0.28.1
* Governance Authorities: OSDU
* Reference value type, governance model: OPEN
* Reference value workbook [DocumentTaxonomy.1.xlsx](../../ReferenceValues/Published/DocumentTaxonomy.1.xlsx)
* **Migration Guide (M25.8)** [`osdu:wks:reference-data--DocumentTaxonomy:1.0.0`](../../Guides/MigrationGuides/M25.8/reference-data--DocumentTaxonomy.1.0.0.md)
* **Migration Guide (M25.7)** [`osdu:wks:reference-data--DocumentTaxonomy:1.0.0`](../../Guides/MigrationGuides/M25.7/reference-data--DocumentTaxonomy.1.0.0.md)
* **Migration Guide (M25.6)** [`osdu:wks:reference-data--DocumentTaxonomy:1.0.0`](../../Guides/MigrationGuides/M25.6/reference-data--DocumentTaxonomy.1.0.0.md)
* Link to &rarr; Proposal workbook [schema-DocumentTaxonomy.1.0.0.xlsx](../../Proposals/reference-data/schema-DocumentTaxonomy.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema DocumentTaxonomy.1.0.0.json](../../Authoring/reference-data/DocumentTaxonomy.1.0.0.json)
* Link to &rarr; [Generated Schema DocumentTaxonomy.1.0.0.json](../../Generated/reference-data/DocumentTaxonomy.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource DocumentTaxonomy.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/reference-data/DocumentTaxonomy.1.0.0.json)
* Link to &rarr; [Example Record DocumentTaxonomy.1.0.0.json](../../Examples/reference-data/DocumentTaxonomy.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams DocumentTaxonomy


## Outgoing Relationships for DocumentTaxonomy

<details><summary>Expand for Outgoing reference-data Relationships for included Fragments</summary>

| Outgoing reference-data Relationships for included Fragments |
|:----:|
| ![AbstractSystemProperties](../_diagrams/FragmentRelations/AbstractSystemProperties.1.0.0.png) |
| ![AbstractCommonResources](../_diagrams/FragmentRelations/AbstractCommonResources.1.0.0.png) |
| ![AbstractReferenceType](../_diagrams/FragmentRelations/AbstractReferenceType.1.0.0.png) |

</details>

![DocumentTaxonomy](../_diagrams/reference-data/DocumentTaxonomy.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## DocumentTaxonomy Referenced by other Entities

![DocumentTaxonomy](../_diagrams/reference-data/DocumentTaxonomy.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# DocumentTaxonomy Properties

## 1. Table of DocumentTaxonomy System Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:reference-data\-\-DocumentTaxonomy:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--DocumentTaxonomy:3ab5c236-51c4-5ac2-a636-d966256a60fa|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--DocumentTaxonomy:1.0.0|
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


## 2. Table of DocumentTaxonomy Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.0](../abstract/AbstractCommonResources.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 3. Table of DocumentTaxonomy Data Properties, Section AbstractReferenceType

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


## 4. Table of DocumentTaxonomy Data Properties, Section IndividualProperties


### 4.1. Table of DocumentTaxonomy Data Properties, Section data

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 5. Table of DocumentTaxonomy Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Reference Values for DocumentTaxonomy

* Status: Published
* Governance: OPEN
* The table below **is truncated** and shows only 100 of total 153 values in the reference-values repository's manifest.
* Link to the full reference value manifest for &rarr; [DocumentTaxonomy](../../ReferenceValues/Manifests/reference-data/OPEN/DocumentTaxonomy.1.json).
* Link to the reference value workbook for &rarr; [DocumentTaxonomy.1.xlsx](../../ReferenceValues/Published/DocumentTaxonomy.1.xlsx).

|`id` with prefix `namespace:reference-data--DocumentTaxonomy:`|Code|Name|NameAlias|Description|ID|AttributionAuthority|Source|CommitDate|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|EXPLORATION.ExplorationGeneral|EXPLORATION.ExplorationGeneral|EXPLORATION.ExplorationGeneral|-|Catch-all category for Exploration discipline|EXPLORATION.ExplorationGeneral|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|EXPLORATION.ExplorationOpportunity|EXPLORATION.ExplorationOpportunity|EXPLORATION.ExplorationOpportunity|-|Exploration opportunity files|EXPLORATION.ExplorationOpportunity|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|EXPLORATION.ProspectEvaluation|EXPLORATION.ProspectEvaluation|EXPLORATION.ProspectEvaluation|-|Exploration Prospect Evaluations|EXPLORATION.ProspectEvaluation|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|EXPLORATION.RegionalAndBasinEvaluation|EXPLORATION.RegionalAndBasinEvaluation|EXPLORATION.RegionalAndBasinEvaluation|-|Exploration Regional and Basin Evaluation|EXPLORATION.RegionalAndBasinEvaluation|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GENERIC.Catalogue|GENERIC.Catalogue|GENERIC.Catalogue|-|Catalogs sub-domain catch-all|GENERIC.Catalogue|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GENERIC.DataQuality|GENERIC.DataQuality|GENERIC.DataQuality|-|Data quality sub-domain catch-all|GENERIC.DataQuality|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GENERIC.Entitlements|GENERIC.Entitlements|GENERIC.Entitlements|-|Entitlements sub-domain catch-all|GENERIC.Entitlements|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GENERIC.Environment|GENERIC.Environment|GENERIC.Environment|-|Environment sub-domain catch-all|GENERIC.Environment|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GENERIC.LegalAgreement|GENERIC.LegalAgreement|GENERIC.LegalAgreement|-|Legal agreement sub-domain catch-all|GENERIC.LegalAgreement|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GENERIC.Location|GENERIC.Location|GENERIC.Location|-|Location sub-domain catch-all|GENERIC.Location|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GENERIC.Organisation|GENERIC.Organisation|GENERIC.Organisation|-|Organisation sub-domain catch-all|GENERIC.Organisation|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GENERIC.ProcessSafety|GENERIC.ProcessSafety|GENERIC.ProcessSafety|-|Process Safety sub-domain catch-all|GENERIC.ProcessSafety|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GENERIC.ProjectActivityStudyLifecycle|GENERIC.ProjectActivityStudyLifecycle|GENERIC.ProjectActivityStudyLifecycle|-|Project/Activity/Study Lifecycle sub-domain catch-all|GENERIC.ProjectActivityStudyLifecycle|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GEOCHEMISTRY.GeochemicalCoreAnalysis|GEOCHEMISTRY.GeochemicalCoreAnalysis|GEOCHEMISTRY.GeochemicalCoreAnalysis|-|Geochemical core analysis reports|GEOCHEMISTRY.GeochemicalCoreAnalysis|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GEOCHEMISTRY.GeochemicalEvaluation|GEOCHEMISTRY.GeochemicalEvaluation|GEOCHEMISTRY.GeochemicalEvaluation|-|Geochemical evaluations reports and analysis|GEOCHEMISTRY.GeochemicalEvaluation|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GEOCHEMISTRY.GeochemicalFluidAnalysis|GEOCHEMISTRY.GeochemicalFluidAnalysis|GEOCHEMISTRY.GeochemicalFluidAnalysis|-|Geochemical fluid analysis reports|GEOCHEMISTRY.GeochemicalFluidAnalysis|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GEOCHEMISTRY.H2S|GEOCHEMISTRY.H2S|GEOCHEMISTRY.H2S|-|H2S reports and analysis|GEOCHEMISTRY.H2S|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GEOCHEMISTRY.ProductionChemistryGeneral|GEOCHEMISTRY.ProductionChemistryGeneral|GEOCHEMISTRY.ProductionChemistryGeneral|-|Catch-all category for Production Chemistry discipline|GEOCHEMISTRY.ProductionChemistryGeneral|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GEOCHEMISTRY.PVTBlackOil|GEOCHEMISTRY.PVTBlackOil|GEOCHEMISTRY.PVTBlackOil|-|PVT Black oil reports and analysis|GEOCHEMISTRY.PVTBlackOil|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GEOLOGY.AnaloguesAndStandardGeologicalModels|GEOLOGY.AnaloguesAndStandardGeologicalModels|GEOLOGY.AnaloguesAndStandardGeologicalModels|-|Widely accepted regional models, or models of similar depositional systems. Analogues and standard geological models are broader than the field-specific static reservoir models. Standard models are often produced by universities and reflect the consensus geological view of the depositional environment in question. Analogues are models from different areas with similar depositional environments to the one in question - they can come from anywhere in the world - and are used for comparison purposes.|GEOLOGY.AnaloguesAndStandardGeologicalModels|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GEOLOGY.BoreholeBreakoutAnalysis|GEOLOGY.BoreholeBreakoutAnalysis|GEOLOGY.BoreholeBreakoutAnalysis|-|Borehole breakouts are hole enlargements (whilst drilling) caused by horizontal stresses in the rock formation. The hole becomes more oval than round. Analysis is carried out to determine the extent of the breakout and to plan how to continue the safe drilling of the hole. Often dealing with mud weight issues, borehole stress calculations,and analysis of caliper logs (which tell the shape of the borehole)|GEOLOGY.BoreholeBreakoutAnalysis|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GEOLOGY.BoreholeImageAnalysis|GEOLOGY.BoreholeImageAnalysis|GEOLOGY.BoreholeImageAnalysis|-|Report which interprets borehole image logs. Tool names can include Formation MicroImager (FMI), Ultrasonic Imaging Tool (USIT), Ultrasonic Borehole Imager (UBI), Acoustic borehole image (borehole televiewer),Electrical MicroImager (EMI). In open-hole, these are used to identify fractures, breakouts and other borehole features. In cased hole, they are used to identify internal corrosion. Report will generally show detailed analysis of a section or sections of interest along the well.OR - Report from logging contractor/processing company detailing the processing undertaken to create a borehole image from raw measurements. May also include some basic interpretation|GEOLOGY.BoreholeImageAnalysis|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GEOLOGY.CoreAndSampleInventory|GEOLOGY.CoreAndSampleInventory|GEOLOGY.CoreAndSampleInventory|-|Records of physical samples held|GEOLOGY.CoreAndSampleInventory|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GEOLOGY.CoreDescriptionsAndLogReport|GEOLOGY.CoreDescriptionsAndLogReport|GEOLOGY.CoreDescriptionsAndLogReport|-|Geological description of the slabbed core including lithology, hydrocarbon shows, palaeontological indices and environments and key stratal surfaces. No analysis, no interpretation, no experiments|GEOLOGY.CoreDescriptionsAndLogReport|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GEOLOGY.CoreImagesAndPhotos|GEOLOGY.CoreImagesAndPhotos|GEOLOGY.CoreImagesAndPhotos|-|Photos of slabbed cores, thin sections, etc|GEOLOGY.CoreImagesAndPhotos|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GEOLOGY.CoringOperation|GEOLOGY.CoringOperation|GEOLOGY.CoringOperation|-|Reports detailing the acquisition aspect of a coring operation. May also include sidewall samples aquired using wireline methods. Does not contain detailed data regarding the core recovered. May discuss matters such as mud type, recovery rate, and any problems encountered during coring operations.|GEOLOGY.CoringOperation|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GEOLOGY.CoringPlanning|GEOLOGY.CoringPlanning|GEOLOGY.CoringPlanning|-|Proposal to core a well/sidetrack. Programme of operations to perform coring.  Supplemental information to guide, on requirements of the coring acquisition. Contains operational procedures, objectives, core barrel type, selection of coring point, minimum core length and criteria for coring. Also, core handling and Sampling procedures|GEOLOGY.CoringPlanning|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GEOLOGY.CuttingsDescriptionSheet|GEOLOGY.CuttingsDescriptionSheet|GEOLOGY.CuttingsDescriptionSheet|-|Documents describing the cuttings recovered during the drilling of a well|GEOLOGY.CuttingsDescriptionSheet|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GEOLOGY.DepositionalEvaluationsAndModels|GEOLOGY.DepositionalEvaluationsAndModels|GEOLOGY.DepositionalEvaluationsAndModels|-|Documents describing or hypothesizing a particular depositional environment|GEOLOGY.DepositionalEvaluationsAndModels|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GEOLOGY.DipmeterInterpretationReport|GEOLOGY.DipmeterInterpretationReport|GEOLOGY.DipmeterInterpretationReport|-|All dipmeter reports and interpretations|GEOLOGY.DipmeterInterpretationReport|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GEOLOGY.EndOfWellReportGeological|GEOLOGY.EndOfWellReportGeological|GEOLOGY.EndOfWellReportGeological|-|Report that gathers together detailed geological data obtained whilst drilling the well including coring acquisition, formation evaluation, log data, reservoir properties and hydrocarbon types, formation tops and lessons learned.|GEOLOGY.EndOfWellReportGeological|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GEOLOGY.ExplorationOpportunityAssessment|GEOLOGY.ExplorationOpportunityAssessment|GEOLOGY.ExplorationOpportunityAssessment|-|Document produced before well proposal, often associated with licensing rounds. Will mention a block or area of seabed|GEOLOGY.ExplorationOpportunityAssessment|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GEOLOGY.FieldCorrelationReportAndCrossSection|GEOLOGY.FieldCorrelationReportAndCrossSection|GEOLOGY.FieldCorrelationReportAndCrossSection|-|Documents which extrapolate data from individual wells and seismic to create and overall model of the field Will contain a diagram of a vertical section through a field, as opposed to the surface, bird&#x27;s eye or plan view of a map. Cross sections are useful for displaying the types and orientations of subsurface structures and formations. Will often be concerned with the connectivity between the various reservoir units. Will contain Correlation Panels (charts showing a number of wells side by side, and attempting to interpret the geology ofthe area between the wells.|GEOLOGY.FieldCorrelationReportAndCrossSection|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GEOLOGY.FieldFaultInterpretationStudiesAndModels|GEOLOGY.FieldFaultInterpretationStudiesAndModels|GEOLOGY.FieldFaultInterpretationStudiesAndModels|-|Reports concerned with the fault structure of a field|GEOLOGY.FieldFaultInterpretationStudiesAndModels|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GEOLOGY.FluidAnalysisReport|GEOLOGY.FluidAnalysisReport|GEOLOGY.FluidAnalysisReport|-|Report on the analysis of the fluids that have been obtained from the borehole|GEOLOGY.FluidAnalysisReport|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GEOLOGY.GeochemicalEvaluationReport|GEOLOGY.GeochemicalEvaluationReport|GEOLOGY.GeochemicalEvaluationReport|-|Report on the geochemical analysis of hydrocarbons including geochemical parameters, analytical data, results and discussions. Keyword - Geochemical|GEOLOGY.GeochemicalEvaluationReport|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GEOLOGY.GeologicalFieldStudy|GEOLOGY.GeologicalFieldStudy|GEOLOGY.GeologicalFieldStudy|-|Geological field-specific discipline study/evaluation/report. Field mentioned in title. Does not mention wellbores in title, though can contain data from multiple wells.|GEOLOGY.GeologicalFieldStudy|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GEOLOGY.GeologicalGeneral|GEOLOGY.GeologicalGeneral|GEOLOGY.GeologicalGeneral|-|Catch-all category for Geology discipline|GEOLOGY.GeologicalGeneral|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GEOLOGY.GeologicalStandardsAndReferences|GEOLOGY.GeologicalStandardsAndReferences|GEOLOGY.GeologicalStandardsAndReferences|-|Technical standards and associated procedures for the Geology discipline|GEOLOGY.GeologicalStandardsAndReferences|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GEOLOGY.GeologicalStaticReservoirModel|GEOLOGY.GeologicalStaticReservoirModel|GEOLOGY.GeologicalStaticReservoirModel|-|Static reservoir models and reports pertaining to these|GEOLOGY.GeologicalStaticReservoirModel|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GEOLOGY.GeologicalWellPlan|GEOLOGY.GeologicalWellPlan|GEOLOGY.GeologicalWellPlan|-|Produced before the drilling programme, covering  the geological aspects of a planned well, such as target identification, reservoir quality and prognosed lithology.|GEOLOGY.GeologicalWellPlan|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GEOLOGY.GeologicalWellPrognosis|GEOLOGY.GeologicalWellPrognosis|GEOLOGY.GeologicalWellPrognosis|-|A detailed description of the likely geological sequence|GEOLOGY.GeologicalWellPrognosis|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GEOLOGY.GeologicalWellReport|GEOLOGY.GeologicalWellReport|GEOLOGY.GeologicalWellReport|-|Other reports pertaining to the geology of a well/bore|GEOLOGY.GeologicalWellReport|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GEOLOGY.MineralogyAndDiagenesis|GEOLOGY.MineralogyAndDiagenesis|GEOLOGY.MineralogyAndDiagenesis|-|Diagenesis / Reservoir Quality Fluid Inclusions (including Fluid Inclusion Stratigraphy) Mineral Geochemistry Mineralogy Petrography (including cuttings)|GEOLOGY.MineralogyAndDiagenesis|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GEOLOGY.MudloggingEndOfWellReport|GEOLOGY.MudloggingEndOfWellReport|GEOLOGY.MudloggingEndOfWellReport|-|Final report evaluating the mud logging as to provide assistance in optimising drilling costs and helping to ensure safety during drilling includes pressure evaluation, mud report and geology and shows|GEOLOGY.MudloggingEndOfWellReport|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GEOLOGY.MudLog|GEOLOGY.MudLog|GEOLOGY.MudLog|-|Mud logging is the creation of a detailed record (well log) of a borehole by examining the cuttings of rock brought to the surface by the circulating drilling mud.|GEOLOGY.MudLog|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GEOLOGY.PorePressurePrediction|GEOLOGY.PorePressurePrediction|GEOLOGY.PorePressurePrediction|-|The pore pressure prediction report summarises the work done for the critical activity of Pore Pressure Prediction for a single well or for a multi-well drilling programme|GEOLOGY.PorePressurePrediction|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GEOLOGY.SedimentologicalReport|GEOLOGY.SedimentologicalReport|GEOLOGY.SedimentologicalReport|-|Geological/Sedimentological core descriptions (Sed Note). Detailed or quick look descriptions. Geological formation boundary identification|GEOLOGY.SedimentologicalReport|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GEOLOGY.StratigraphicReport|GEOLOGY.StratigraphicReport|GEOLOGY.StratigraphicReport|-|Biostratigraphy, lithostratigraphy, chronostratigraphy, magnetostratigraphy, chemostratigraphy, sequence stratigraphy|GEOLOGY.StratigraphicReport|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GEOLOGY.StructuralGeology|GEOLOGY.StructuralGeology|GEOLOGY.StructuralGeology|-|Structural Analysis (fault network, deformation chronology) Fractures Analysis Log Imagery (structural features) / Dips Analysis Fault Sealing|GEOLOGY.StructuralGeology|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GEOLOGY.VolumetricDetermination|GEOLOGY.VolumetricDetermination|GEOLOGY.VolumetricDetermination|-|Discusses reservoir height, permeability, volume, net-to-gross ratio,grain-size, pore-space, connectivity etc|GEOLOGY.VolumetricDetermination|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GEOLOGY.WellCompositeLog|GEOLOGY.WellCompositeLog|GEOLOGY.WellCompositeLog|-|This is a log containing all the primary measurements in a wellbore.|GEOLOGY.WellCompositeLog|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GEOMATICS.DrillingHazard|GEOMATICS.DrillingHazard|GEOMATICS.DrillingHazard|-|Drilling hazards|GEOMATICS.DrillingHazard|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GEOMATICS.GeomaticsGeneral|GEOMATICS.GeomaticsGeneral|GEOMATICS.GeomaticsGeneral|-|Catch-all category for Geomatics discipline|GEOMATICS.GeomaticsGeneral|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GEOMATICS.Map|GEOMATICS.Map|GEOMATICS.Map|-|Maps|GEOMATICS.Map|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GEOMATICS.WellsiteSurveysAndReport|GEOMATICS.WellsiteSurveysAndReport|GEOMATICS.WellsiteSurveysAndReport|-|Wellsite surveys and reports|GEOMATICS.WellsiteSurveysAndReport|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GEOMECHANICS.FieldSubsidenceReport|GEOMECHANICS.FieldSubsidenceReport|GEOMECHANICS.FieldSubsidenceReport|-|Plans for subsidence measuring campaigns|GEOMECHANICS.FieldSubsidenceReport|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GEOMECHANICS.GeomechanicsGeneral|GEOMECHANICS.GeomechanicsGeneral|GEOMECHANICS.GeomechanicsGeneral|-|Catch-all category for Geomechanics discipline|GEOMECHANICS.GeomechanicsGeneral|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GEOMECHANICS.SubsidenceLevelingAndAnalysis|GEOMECHANICS.SubsidenceLevelingAndAnalysis|GEOMECHANICS.SubsidenceLevelingAndAnalysis|-|Subsidence measuring reports|GEOMECHANICS.SubsidenceLevelingAndAnalysis|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GEOMECHANICS.SubsidencePrognosis|GEOMECHANICS.SubsidencePrognosis|GEOMECHANICS.SubsidencePrognosis|-|Concise model concerning subsidence in a particular area|GEOMECHANICS.SubsidencePrognosis|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GEOMECHANICS.SubsidenceSurvey|GEOMECHANICS.SubsidenceSurvey|GEOMECHANICS.SubsidenceSurvey|-|This is a measurement describing all content from the Subsidence measurement campaign|GEOMECHANICS.SubsidenceSurvey|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GEOMECHANICS.WellboreStabilityReport|GEOMECHANICS.WellboreStabilityReport|GEOMECHANICS.WellboreStabilityReport|-|Report detailing the problem, investigation and solution to some geomechanical issue. Examples include wellbore stability reports, rock compaction studies, rock strength studies etc|GEOMECHANICS.WellboreStabilityReport|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GEOPHYSICS.CheckshotSurveysAndData|GEOPHYSICS.CheckshotSurveysAndData|GEOPHYSICS.CheckshotSurveysAndData|-|Reports and documents pertaining to check-shot surveys, checkshot raw data, calibrated sonic logs|GEOPHYSICS.CheckshotSurveysAndData|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GEOPHYSICS.DepthConversionReport|GEOPHYSICS.DepthConversionReport|GEOPHYSICS.DepthConversionReport|-|Output document from meetings concerning depth conversion|GEOPHYSICS.DepthConversionReport|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GEOPHYSICS.GeophysicalGeneral|GEOPHYSICS.GeophysicalGeneral|GEOPHYSICS.GeophysicalGeneral|-|Catch-all category for Geophysics discipline|GEOPHYSICS.GeophysicalGeneral|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA c04d42ba.|2025-09-09T12:15:49+00:00|
|GEOPHYSICS.GeophysicalStandardsAndReferences|GEOPHYSICS.GeophysicalStandardsAndReferences|GEOPHYSICS.GeophysicalStandardsAndReferences|-|Reference material and applicable standards for the Geophysics discipline|GEOPHYSICS.GeophysicalStandardsAndReferences|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GEOPHYSICS.NonSeismic|GEOPHYSICS.NonSeismic|GEOPHYSICS.NonSeismic|-|Gravimetry, Magnetometry and Electric Resistivity (Acquisition and Interpretation) Proposal Tender related to Potential Field methods|GEOPHYSICS.NonSeismic|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GEOPHYSICS.SeismicInterpretation|GEOPHYSICS.SeismicInterpretation|GEOPHYSICS.SeismicInterpretation|-|Interpretation of seismic survey data (both field level and borehole) in order to determine sequence stratigraphy of the source rock|GEOPHYSICS.SeismicInterpretation|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GEOPHYSICS.SeismicInversion|GEOPHYSICS.SeismicInversion|GEOPHYSICS.SeismicInversion|-|Reports covering the creation of seismic inversions and quantitative interpretations|GEOPHYSICS.SeismicInversion|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GEOPHYSICS.SeismicProcessingReport|GEOPHYSICS.SeismicProcessingReport|GEOPHYSICS.SeismicProcessingReport|-|Report detailing the data processing for a seismic survey|GEOPHYSICS.SeismicProcessingReport|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GEOPHYSICS.SeismicSurveyAcquisitionReport|GEOPHYSICS.SeismicSurveyAcquisitionReport|GEOPHYSICS.SeismicSurveyAcquisitionReport|-|Report detailing the acquisition process for a seismic survey. Refer to the `SeismicAcquisitionDocuments` schema and the `data.SeismicAcquisitionReport` property|GEOPHYSICS.SeismicSurveyAcquisitionReport|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA db686bad.|2025-05-01T09:33:28+00:00|
|GEOPHYSICS.SeismicVelocityAnalysis|GEOPHYSICS.SeismicVelocityAnalysis|GEOPHYSICS.SeismicVelocityAnalysis|-|Reports dealing with the speed of transmission of seismic waves through various types of rock|GEOPHYSICS.SeismicVelocityAnalysis|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|GEOPHYSICS.VerticalSeismicProfiling|GEOPHYSICS.VerticalSeismicProfiling|GEOPHYSICS.VerticalSeismicProfiling|-|All VSP documentation, and borehole seismic survey documents|GEOPHYSICS.VerticalSeismicProfiling|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|MULTI_DISCIPLINARY.FieldDevelopmentPlan|MULTI_DISCIPLINARY.FieldDevelopmentPlan|MULTI_DISCIPLINARY.FieldDevelopmentPlan|-|Field development plan|MULTI_DISCIPLINARY.FieldDevelopmentPlan|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|MULTI_DISCIPLINARY.WellReview|MULTI_DISCIPLINARY.WellReview|MULTI_DISCIPLINARY.WellReview|-|Well review|MULTI_DISCIPLINARY.WellReview|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|MULTI_DISCIPLINARY.WellTrajectorySession|MULTI_DISCIPLINARY.WellTrajectorySession|MULTI_DISCIPLINARY.WellTrajectorySession|-|Well trajectory session|MULTI_DISCIPLINARY.WellTrajectorySession|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|PETROPHYSICS.BoreholeBreakoutAnalysis|PETROPHYSICS.BoreholeBreakoutAnalysis|PETROPHYSICS.BoreholeBreakoutAnalysis|-|Report dealing with borehole breakout (hole enlargement whilst drilling)|PETROPHYSICS.BoreholeBreakoutAnalysis|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|PETROPHYSICS.CasedHoleLogInterpretation|PETROPHYSICS.CasedHoleLogInterpretation|PETROPHYSICS.CasedHoleLogInterpretation|-|Reports which interpret the data from a single or suite of cased-hole logs|PETROPHYSICS.CasedHoleLogInterpretation|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|PETROPHYSICS.ConventionalCoreAnalysis|PETROPHYSICS.ConventionalCoreAnalysis|PETROPHYSICS.ConventionalCoreAnalysis|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"PETROPHYSICS.RoutineCoreAnalysis",<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasNameTypeID":&nbsp;"AliasNameType:CommonName:"<br>&nbsp;&nbsp;}<br>]|Core analysis covering only porosity, permeability and grain density|PETROPHYSICS.ConventionalCoreAnalysis|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|PETROPHYSICS.FluidTransitionAndContactAnalysis|PETROPHYSICS.FluidTransitionAndContactAnalysis|PETROPHYSICS.FluidTransitionAndContactAnalysis|-|Reports dealing with oil/water/gas contacts in a well or reservoir|PETROPHYSICS.FluidTransitionAndContactAnalysis|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|PETROPHYSICS.FormationPressureWhileDrilling|PETROPHYSICS.FormationPressureWhileDrilling|PETROPHYSICS.FormationPressureWhileDrilling|-|Reports dealing with acquisition and interpretation of formation pressures captured whilst drilling|PETROPHYSICS.FormationPressureWhileDrilling|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|PETROPHYSICS.LoggingProgrammesAndPlans|PETROPHYSICS.LoggingProgrammesAndPlans|PETROPHYSICS.LoggingProgrammesAndPlans|-|Programme detailing logs to be run on a wellbore|PETROPHYSICS.LoggingProgrammesAndPlans|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|PETROPHYSICS.LoggingSummariesAndListings|PETROPHYSICS.LoggingSummariesAndListings|PETROPHYSICS.LoggingSummariesAndListings|-|Logging summaries and listings|PETROPHYSICS.LoggingSummariesAndListings|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|PETROPHYSICS.LogProcessingQI|PETROPHYSICS.LogProcessingQI|PETROPHYSICS.LogProcessingQI|-|Log processing quantitative interpretation|PETROPHYSICS.LogProcessingQI|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|PETROPHYSICS.LogQCAssessment|PETROPHYSICS.LogQCAssessment|PETROPHYSICS.LogQCAssessment|-|Output document from meeting between Operator and Logging Contractor re logging quality|PETROPHYSICS.LogQCAssessment|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|PETROPHYSICS.PetrophysicalFieldStudy|PETROPHYSICS.PetrophysicalFieldStudy|PETROPHYSICS.PetrophysicalFieldStudy|-|Petrophysical field-specific discipline study/evaluation/report. Field mentioned in title. Does not mention wellbores in title, though can contain data from multiple wells.|PETROPHYSICS.PetrophysicalFieldStudy|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|PETROPHYSICS.PetrophysicalGeneral|PETROPHYSICS.PetrophysicalGeneral|PETROPHYSICS.PetrophysicalGeneral|-|Catch-all category for Petrophysics discipline|PETROPHYSICS.PetrophysicalGeneral|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA c04d42ba.|2025-09-09T12:15:49+00:00|
|PETROPHYSICS.PetrophysicalLogImage|PETROPHYSICS.PetrophysicalLogImage|PETROPHYSICS.PetrophysicalLogImage|-|Petrophysical log image|PETROPHYSICS.PetrophysicalLogImage|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|PETROPHYSICS.PetrophysicalLogInterpretation|PETROPHYSICS.PetrophysicalLogInterpretation|PETROPHYSICS.PetrophysicalLogInterpretation|-|Reports which interpret the data from a log/suite of open-hole logs|PETROPHYSICS.PetrophysicalLogInterpretation|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|PETROPHYSICS.PetrophysicalMiniplotsAndQuicklook|PETROPHYSICS.PetrophysicalMiniplotsAndQuicklook|PETROPHYSICS.PetrophysicalMiniplotsAndQuicklook|-|Single page graphical petrophysical well summary|PETROPHYSICS.PetrophysicalMiniplotsAndQuicklook|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|PETROPHYSICS.PetrophysicalStandardsAndReferences|PETROPHYSICS.PetrophysicalStandardsAndReferences|PETROPHYSICS.PetrophysicalStandardsAndReferences|-|Reference material and applicable standards for the Petrophysics discipline|PETROPHYSICS.PetrophysicalStandardsAndReferences|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|PETROPHYSICS.PetrophysicalWellfile|PETROPHYSICS.PetrophysicalWellfile|PETROPHYSICS.PetrophysicalWellFile|-|Petrophysical associated well-specific discipline documentation, which cannot accurately be classed as a study/evaluation/report|PETROPHYSICS.PetrophysicalWellfile|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|PETROPHYSICS.PetrophysicsSynthesis|PETROPHYSICS.PetrophysicsSynthesis|PETROPHYSICS.PetrophysicsSynthesis|-|Petrophysics Synthesis Rock Typing (electrofacies)|PETROPHYSICS.PetrophysicsSynthesis|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|PETROPHYSICS.SpecialCoreAnalysis|PETROPHYSICS.SpecialCoreAnalysis|PETROPHYSICS.SpecialCoreAnalysis|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"PETROPHYSICS.SCAL",<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasNameTypeID":&nbsp;"AliasNameType:Abbreviation:"<br>&nbsp;&nbsp;}<br>]|Core analyses above and beyond conventional core analysis|PETROPHYSICS.SpecialCoreAnalysis|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|PRODUCTION_ENGINEERING.AnnulusPressure|PRODUCTION_ENGINEERING.AnnulusPressure|PRODUCTION_ENGINEERING.AnnulusPressure|-|Reports and documents concerning the Annulus of a well|PRODUCTION_ENGINEERING.AnnulusPressure|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|PRODUCTION_ENGINEERING.ProductionEngineeringGeneral|PRODUCTION_ENGINEERING.ProductionEngineeringGeneral|PRODUCTION_ENGINEERING.ProductionEngineeringGeneral|-|Catch-all category for Production Technology/ Engineering discipline|PRODUCTION_ENGINEERING.ProductionEngineeringGeneral|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|PRODUCTION_ENGINEERING.ProductionTechnologyTechnicalPaper|PRODUCTION_ENGINEERING.ProductionTechnologyTechnicalPaper|PRODUCTION_ENGINEERING.ProductionTechnologyTechnicalPaper|-|Production Technology non asset-specific discipline technical document/study/report|PRODUCTION_ENGINEERING.ProductionTechnologyTechnicalPaper|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|PRODUCTION_ENGINEERING.ProductionTechnologyWellEvaluation|PRODUCTION_ENGINEERING.ProductionTechnologyWellEvaluation|PRODUCTION_ENGINEERING.ProductionTechnologyWellEvaluation|-|Production Technology well(s)-specific discipline study/evaluation/report. Wellbore(s) mentioned in title.|PRODUCTION_ENGINEERING.ProductionTechnologyWellEvaluation|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|PRODUCTION_ENGINEERING.ProductionTechnologyWellfile|PRODUCTION_ENGINEERING.ProductionTechnologyWellfile|PRODUCTION_ENGINEERING.ProductionTechnologyWellfile|-|Production Technology associated well-specific discipline documentation ,which cannot accurately be classed as a study/evaluation/report. Notes for file.|PRODUCTION_ENGINEERING.ProductionTechnologyWellfile|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|
|PRODUCTION_ENGINEERING.WellBarrierDiagram|PRODUCTION_ENGINEERING.WellBarrierDiagram|PRODUCTION_ENGINEERING.WellBarrierDiagram|-|Well schematic for barrier activity|PRODUCTION_ENGINEERING.WellBarrierDiagram|OSDU|Workbook ReferenceValues/Published/DocumentTaxonomy.1.xlsx; commit SHA 73447506.|2024-09-13T02:18:39+00:00|

**_This reference value type contains more than 100 entries and is therefore truncated. See the reference-values repository for the complete list._**


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# DocumentTaxonomy.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Referred to by | [Document.1.3.0](../work-product-component/Document.1.3.0.md) | DocumentTaxonomyID | one |  |
| Referred to by | [Document.2.0.0](../work-product-component/Document.2.0.0.md) | TaxonomyIDs[] | many (as array) |  |

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# DocumentTaxonomy.1.0.0 Usage (Untyped References)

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