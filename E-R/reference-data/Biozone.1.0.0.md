<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# Biozone [Status: Accepted]
Biostratigraphically defined type of WellboreIntervalSet defined by marker bio-events. Reference list of published biozones with defined age per zone. Various biozone schemas can be assigned per region.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--Biozone:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M20, tag v0.23.0
* Governance Authorities: OSDU
* Reference value type, governance model: OPEN
* Reference value workbook [Biozone.1.xlsx](../../ReferenceValues/Published/Biozone.1.xlsx)
* Link to &rarr; Proposal workbook [schema-Biozone.1.0.0.xlsx](../../Proposals/reference-data/schema-Biozone.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema Biozone.1.0.0.json](../../Authoring/reference-data/Biozone.1.0.0.json)
* Link to &rarr; [Generated Schema Biozone.1.0.0.json](../../Generated/reference-data/Biozone.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource Biozone.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/reference-data/Biozone.1.0.0.json)
* Link to &rarr; [Example Record Biozone.1.0.0.json](../../Examples/reference-data/Biozone.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams Biozone


## Outgoing Relationships for Biozone

<details><summary>Expand for Outgoing reference-data Relationships for included Fragments</summary>

| Outgoing reference-data Relationships for included Fragments |
|:----:|
| ![AbstractSystemProperties](../_diagrams/FragmentRelations/AbstractSystemProperties.1.0.0.png) |
| ![AbstractCommonResources](../_diagrams/FragmentRelations/AbstractCommonResources.1.0.0.png) |
| ![AbstractReferenceType](../_diagrams/FragmentRelations/AbstractReferenceType.1.0.0.png) |

</details>

![Biozone](../_diagrams/reference-data/Biozone.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Biozone Referenced by other Entities

![Biozone](../_diagrams/reference-data/Biozone.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Biozone Properties

## 1. Table of Biozone System Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:reference-data\-\-Biozone:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--Biozone:5b955a5a-8155-5f69-8162-08da86b210b9|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--Biozone:1.0.0|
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


## 2. Table of Biozone Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.0](../abstract/AbstractCommonResources.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 3. Table of Biozone Data Properties, Section AbstractReferenceType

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


## 4. Table of Biozone Data Properties, Section IndividualProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.BiostratigraphicDisciplineID<br> &rarr; [BiostratigraphicDiscipline](BiostratigraphicDiscipline.1.0.0.md)| |string|optional|Biostratigraphic Discipline ID|Reference to the biostratigraphic discipline of this biozone|<code>^[\w\-\.]+:reference-data\-\-BiostratigraphicDiscipline:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [BiostratigraphicDiscipline](BiostratigraphicDiscipline.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.RevisionDate| |string|optional|Revision Date|Date of the biozone revision|(No pattern)|date-time|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.AgeBegin| |number|optional|Age Begin|the top age of the biozone|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.AgeEnd| |number|optional|Age End|the base age of the biozone|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StratigraphicColumnRankUnitTypeID<br> &rarr; [StratigraphicColumnRankUnitType](StratigraphicColumnRankUnitType.1.1.0.md)| |string|optional|Stratigraphic Column Rank Unit Type ID|Reference to the stratigraphic column rank uni interpretation of this biozone|<code>^[\w\-\.]+:reference-data\-\-StratigraphicColumnRankUnitType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [StratigraphicColumnRankUnitType](StratigraphicColumnRankUnitType.1.1.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 5. Table of Biozone Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Reference Values for Biozone

* Status: Published
* Governance: OPEN
* The table below shows all 61 values in the reference-values repository's manifest.
* Link to the full reference value manifest for &rarr; [Biozone](../../ReferenceValues/Manifests/reference-data/OPEN/Biozone.1.json).
* Link to the reference value workbook for &rarr; [Biozone.1.xlsx](../../ReferenceValues/Published/Biozone.1.xlsx).

|`id` with prefix `namespace:reference-data--Biozone:`|Code|Name|Alias|Description|AttributionRevision|Source|BiostratigraphicDisciplineID|AgeBegin|AgeEnd|StratigraphicColumnRankUnitTypeID|CommitDate|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|NN10A|NN10A|NN10A|-|NN10A subzone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|0.0|0.0|StratigraphicColumnRankUnitType:Biostratigraphic.Biosubzone:|2023-08-17T17:04:06+00:00|
|NN10B|NN10B|NN10B|-|NN10B subzone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|0.0|0.0|StratigraphicColumnRankUnitType:Biostratigraphic.Biosubzone:|2023-08-17T17:04:06+00:00|
|NN10|NN10|NN10|-|NN10 zone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|9.53|8.29|StratigraphicColumnRankUnitType:Biostratigraphic.Biozone:|2023-08-17T17:04:06+00:00|
|NN11A|NN11A|NN11A|-|NN11a subzone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|8.29|7.42|StratigraphicColumnRankUnitType:Biostratigraphic.Biosubzone:|2023-08-17T17:04:06+00:00|
|NN11B|NN11B|NN11B|-|NN11b subzone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|7.42|6.91|StratigraphicColumnRankUnitType:Biostratigraphic.Biosubzone:|2023-08-17T17:04:06+00:00|
|NN11C|NN11C|NN11C|-|NN11c subzone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|6.91|5.94|StratigraphicColumnRankUnitType:Biostratigraphic.Biosubzone:|2023-08-17T17:04:06+00:00|
|NN11D|NN11D|NN11D|-|NN11d subzone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|5.94|5.59|StratigraphicColumnRankUnitType:Biostratigraphic.Biosubzone:|2023-08-17T17:04:06+00:00|
|NN11|NN11|NN11|-|NN11 zone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|8.29|5.59|StratigraphicColumnRankUnitType:Biostratigraphic.Biozone:|2023-08-17T17:04:06+00:00|
|NN12|NN12|NN12|-|NN12 zone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|5.59|5.12|StratigraphicColumnRankUnitType:Biostratigraphic.Biozone:|2023-08-17T17:04:06+00:00|
|NN13|NN13|NN13|-|NN13 zone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|5.12|4.13|StratigraphicColumnRankUnitType:Biostratigraphic.Biozone:|2023-08-17T17:04:06+00:00|
|NN14|NN14|NN14|-|NN14 zone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|4.13|3.92|StratigraphicColumnRankUnitType:Biostratigraphic.Biozone:|2023-08-17T17:04:06+00:00|
|NN15|NN15|NN15|-|NN15 zone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|3.92|3.7|StratigraphicColumnRankUnitType:Biostratigraphic.Biozone:|2023-08-17T17:04:06+00:00|
|NN16|NN16|NN16|-|NN16 zone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|3.7|2.49|StratigraphicColumnRankUnitType:Biostratigraphic.Biozone:|2023-08-17T17:04:06+00:00|
|NN17|NN17|NN17|-|NN17 zone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|2.49|2.39|StratigraphicColumnRankUnitType:Biostratigraphic.Biozone:|2023-08-17T17:04:06+00:00|
|NN18|NN18|NN18|-|NN18 zone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|2.39|1.93|StratigraphicColumnRankUnitType:Biostratigraphic.Biozone:|2023-08-17T17:04:06+00:00|
|NN19|NN19|NN19|-|NN19 zone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|1.93|0.44|StratigraphicColumnRankUnitType:Biostratigraphic.Biozone:|2023-08-17T17:04:06+00:00|
|NN1|NN1|NN1|-|NN1 zone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|23.13|22.82|StratigraphicColumnRankUnitType:Biostratigraphic.Biozone:|2023-08-17T17:04:06+00:00|
|NN20|NN20|NN20|-|NN20 zone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|0.44|0.29|StratigraphicColumnRankUnitType:Biostratigraphic.Biozone:|2023-08-17T17:04:06+00:00|
|NN21|NN21|NN21|-|NN21 zone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|0.29|0.0|StratigraphicColumnRankUnitType:Biostratigraphic.Biozone:|2023-08-17T17:04:06+00:00|
|NN2|NN2|NN2|-|NN2 zone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|22.82|18.28|StratigraphicColumnRankUnitType:Biostratigraphic.Biozone:|2023-08-17T17:04:06+00:00|
|NN3|NN3|NN3|-|NN3 zone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|18.28|17.95|StratigraphicColumnRankUnitType:Biostratigraphic.Biozone:|2023-08-17T17:04:06+00:00|
|NN4|NN4|NN4|-|NN4 zone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|17.95|14.91|StratigraphicColumnRankUnitType:Biostratigraphic.Biozone:|2023-08-17T17:04:06+00:00|
|NN5|NN5|NN5|-|NN5 zone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|14.91|13.53|StratigraphicColumnRankUnitType:Biostratigraphic.Biozone:|2023-08-17T17:04:06+00:00|
|NN6|NN6|NN6|-|NN6 zone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|13.53|11.9|StratigraphicColumnRankUnitType:Biostratigraphic.Biozone:|2023-08-17T17:04:06+00:00|
|NN7|NN7|NN7|-|NN7 zone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|11.9|10.89|StratigraphicColumnRankUnitType:Biostratigraphic.Biozone:|2023-08-17T17:04:06+00:00|
|NN8|NN8|NN8|-|NN8 zone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|10.89|10.55|StratigraphicColumnRankUnitType:Biostratigraphic.Biozone:|2023-08-17T17:04:06+00:00|
|NN9|NN9|NN9|-|NN9 zone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|10.55|9.53|StratigraphicColumnRankUnitType:Biostratigraphic.Biozone:|2023-08-17T17:04:06+00:00|
|NP10|NP10|NP10|-|NP10 zone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|55.86|54.17|StratigraphicColumnRankUnitType:Biostratigraphic.Biozone:|2023-08-17T17:04:06+00:00|
|NP11|NP11|NP11|-|NP11 zone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|54.17|53.7|StratigraphicColumnRankUnitType:Biostratigraphic.Biozone:|2023-08-17T17:04:06+00:00|
|NP12|NP12|NP12|-|NP12 zone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|53.7|50.5|StratigraphicColumnRankUnitType:Biostratigraphic.Biozone:|2023-08-17T17:04:06+00:00|
|NP13A|NP13A|NP13A|-|NP13a subzone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|50.5|49.8|StratigraphicColumnRankUnitType:Biostratigraphic.Biosubzone:|2023-08-17T17:04:06+00:00|
|NP13B|NP13B|NP13B|-|NP13b sunzone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|49.8|49.11|StratigraphicColumnRankUnitType:Biostratigraphic.Biosubzone:|2023-08-17T17:04:06+00:00|
|NP13|NP13|NP13|-|NP13 zone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|50.5|49.11|StratigraphicColumnRankUnitType:Biostratigraphic.Biozone:|2023-08-17T17:04:06+00:00|
|NP14A|NP14A|NP14A|-|NP14a subzone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|49.11|47.84|StratigraphicColumnRankUnitType:Biostratigraphic.Biosubzone:|2023-08-17T17:04:06+00:00|
|NP14B|NP14B|NP14B|-|NP14b subzone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|47.84|46.29|StratigraphicColumnRankUnitType:Biostratigraphic.Biosubzone:|2023-08-17T17:04:06+00:00|
|NP14|NP14|NP14|-|NP14 zone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|49.11|46.29|StratigraphicColumnRankUnitType:Biostratigraphic.Biozone:|2023-08-17T17:04:06+00:00|
|NP15A|NP15A|NP15A|-|NP15a subzone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|46.29|45.49|StratigraphicColumnRankUnitType:Biostratigraphic.Biosubzone:|2023-08-17T17:04:06+00:00|
|NP15B|NP15B|NP15B|-|NP15b subzone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|45.49|44.12|StratigraphicColumnRankUnitType:Biostratigraphic.Biosubzone:|2023-08-17T17:04:06+00:00|
|NP15C|NP15C|NP15C|-|NP15c subzone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|44.12|42.87|StratigraphicColumnRankUnitType:Biostratigraphic.Biosubzone:|2023-08-17T17:04:06+00:00|
|NP15|NP15|NP15|-|NP15 zone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|46.29|42.87|StratigraphicColumnRankUnitType:Biostratigraphic.Biozone:|2023-08-17T17:04:06+00:00|
|NP16|NP16|NP16|-|NP16 zone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|42.87|40.4|StratigraphicColumnRankUnitType:Biostratigraphic.Biozone:|2023-08-17T17:04:06+00:00|
|NP17|NP17|NP17|-|NP17 zone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|40.4|37.32|StratigraphicColumnRankUnitType:Biostratigraphic.Biozone:|2023-08-17T17:04:06+00:00|
|NP18|NP18|NP18|-|NP18 zone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|37.32|36.97|StratigraphicColumnRankUnitType:Biostratigraphic.Biozone:|2023-08-17T17:04:06+00:00|
|NP19|NP19|NP19|-|NP19 zone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|36.97|35.7|StratigraphicColumnRankUnitType:Biostratigraphic.Biozone:|2023-08-17T17:04:06+00:00|
|NP1|NP1|NP1|-|NP1 zone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|66.04|65.47|StratigraphicColumnRankUnitType:Biostratigraphic.Biozone:|2023-08-17T17:04:06+00:00|
|NP20|NP20|NP20|-|NP20 zone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|35.7|34.44|StratigraphicColumnRankUnitType:Biostratigraphic.Biozone:|2023-08-17T17:04:06+00:00|
|NP21|NP21|NP21|-|NP21 zone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|34.44|32.92|StratigraphicColumnRankUnitType:Biostratigraphic.Biozone:|2023-08-17T17:04:06+00:00|
|NP22|NP22|NP22|-|NP22 zone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|32.92|32.02|StratigraphicColumnRankUnitType:Biostratigraphic.Biozone:|2023-08-17T17:04:06+00:00|
|NP23|NP23|NP23|-|NP23 zone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|32.02|29.62|StratigraphicColumnRankUnitType:Biostratigraphic.Biozone:|2023-08-17T17:04:06+00:00|
|NP24|NP24|NP24|-|NP24 zone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|29.62|26.84|StratigraphicColumnRankUnitType:Biostratigraphic.Biozone:|2023-08-17T17:04:06+00:00|
|NP25|NP25|NP25|-|NP25 zone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|26.84|23.13|StratigraphicColumnRankUnitType:Biostratigraphic.Biozone:|2023-08-17T17:04:06+00:00|
|NP2|NP2|NP2|-|NP2 zone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|65.47|64.87|StratigraphicColumnRankUnitType:Biostratigraphic.Biozone:|2023-08-17T17:04:06+00:00|
|NP3|NP3|NP3|-|NP3 zone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|64.81|63.25|StratigraphicColumnRankUnitType:Biostratigraphic.Biozone:|2023-08-17T17:04:06+00:00|
|NP4|NP4|NP4|-|NP4 zone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|63.25|61.51|StratigraphicColumnRankUnitType:Biostratigraphic.Biozone:|2023-08-17T17:04:06+00:00|
|NP5|NP5|NP5|-|NP5 zone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|61.51|59.54|StratigraphicColumnRankUnitType:Biostratigraphic.Biozone:|2023-08-17T17:04:06+00:00|
|NP6|NP6|NP6|-|NP6 zone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|59.54|58.97|StratigraphicColumnRankUnitType:Biostratigraphic.Biozone:|2023-08-17T17:04:06+00:00|
|NP7|NP7|NP7|-|NP7 zone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|58.97|58.7|StratigraphicColumnRankUnitType:Biostratigraphic.Biozone:|2023-08-17T17:04:06+00:00|
|NP8|NP8|NP8|-|NP8 zone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|58.7|57.21|StratigraphicColumnRankUnitType:Biostratigraphic.Biozone:|2023-08-17T17:04:06+00:00|
|NP9A|NP9A|NP9A|-|NP9a subzone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|57.21|56.66|StratigraphicColumnRankUnitType:Biostratigraphic.Biosubzone:|2023-08-17T17:04:06+00:00|
|NP9B|NP9B|NP9B|-|NP9b subzone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|56.66|55.86|StratigraphicColumnRankUnitType:Biostratigraphic.Biosubzone:|2023-08-17T17:04:06+00:00|
|NP9|NP9|NP9|-|NP9 zone|2012|Workbook ReferenceValues/Published/Biozone.1.0.0.xlsx; commit SHA 3ac720b0.|BiostratigraphicDiscipline:Nannopalaeontology:|57.21|55.86|StratigraphicColumnRankUnitType:Biostratigraphic.Biozone:|2023-08-17T17:04:06+00:00|


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Biozone.1.0.0 Usage (Untyped References)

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
_**Copyright 2023, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._