<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# DowntimeReasonDetailType [Status: Accepted]
Identifies the "Why" condition of the downtime event; i.e. why did it occur? These are the basic reasons for, or causes of the event
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--DowntimeReasonDetailType:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M23.0, tag v0.26.0
* Governance Authorities: OSDU
* Reference value type, governance model: LOCAL
* Reference value workbook [DowntimeReasonDetailType.1.xlsx](../../ReferenceValues/Authoring/DowntimeReasonDetailType.1.xlsx)
* Link to &rarr; Proposal workbook [schema-DowntimeReasonDetailType.1.0.0.xlsx](../../Proposals/reference-data/schema-DowntimeReasonDetailType.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema DowntimeReasonDetailType.1.0.0.json](../../Authoring/reference-data/DowntimeReasonDetailType.1.0.0.json)
* Link to &rarr; [Generated Schema DowntimeReasonDetailType.1.0.0.json](../../Generated/reference-data/DowntimeReasonDetailType.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource DowntimeReasonDetailType.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/reference-data/DowntimeReasonDetailType.1.0.0.json)
* Link to &rarr; [Example Record DowntimeReasonDetailType.1.0.0.json](../../Examples/reference-data/DowntimeReasonDetailType.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams DowntimeReasonDetailType


## Outgoing Relationships for DowntimeReasonDetailType

<details><summary>Expand for Outgoing reference-data Relationships for included Fragments</summary>

| Outgoing reference-data Relationships for included Fragments |
|:----:|
| ![AbstractSystemProperties](../_diagrams/FragmentRelations/AbstractSystemProperties.1.0.0.png) |
| ![AbstractCommonResources](../_diagrams/FragmentRelations/AbstractCommonResources.1.0.0.png) |
| ![AbstractReferenceType](../_diagrams/FragmentRelations/AbstractReferenceType.1.0.0.png) |

</details>

![DowntimeReasonDetailType](../_diagrams/reference-data/DowntimeReasonDetailType.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## DowntimeReasonDetailType Referenced by other Entities

![DowntimeReasonDetailType](../_diagrams/reference-data/DowntimeReasonDetailType.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# DowntimeReasonDetailType Properties

## 1. Table of DowntimeReasonDetailType System Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:reference-data\-\-DowntimeReasonDetailType:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--DowntimeReasonDetailType:fd478452-8624-54f9-ba81-0508579add4e|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--DowntimeReasonDetailType:1.0.0|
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


## 2. Table of DowntimeReasonDetailType Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.0](../abstract/AbstractCommonResources.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 3. Table of DowntimeReasonDetailType Data Properties, Section AbstractReferenceType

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


## 4. Table of DowntimeReasonDetailType Data Properties, Section IndividualProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|_data.ComponentReasonIDs[]_| |_object_|_required_|_Component Reason_|_Distinct downtime reason and component combinations for which this downtime reason detail is valid for. Fragment Description: Describes a distinct combination of Reason and Component IDs for a given Reason Detail_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.ComponentReasonIDs[].DowntimeReasonID| |string|optional|Downtime Reason|Downtime reasons for which this downtime reason detail is valid for.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.ComponentReasonIDs[].DowntimeComponentID| |string|optional|Downtime Component|Downtime components for which this downtime reason is valid for.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 5. Table of DowntimeReasonDetailType Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Reference Values for DowntimeReasonDetailType

* Status: Authoring
* Governance: LOCAL
* The table below **is truncated** and shows only 100 of total 111 values in the reference-values repository's manifest.
* Link to the full reference value manifest for &rarr; [DowntimeReasonDetailType](../../ReferenceValues/Manifests/reference-data/LOCAL/DowntimeReasonDetailType.1.json).
* Link to the reference value workbook for &rarr; [DowntimeReasonDetailType.1.xlsx](../../ReferenceValues/Authoring/DowntimeReasonDetailType.1.xlsx).

|`id` with prefix `namespace:reference-data--DowntimeReasonDetailType:`|Code|Name|Alias|Description|ID|AttributionAuthority|Source|CommitDate|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|3RD_PARTY|3RD_PARTY|3RD_PARTY|-|Contractor / 3rd Party|3RD_PARTY|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|ABRASIVES|ABRASIVES|ABRASIVES|-|Abrasives|ABRASIVES|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|ACCIDENTAL_ESD|ACCIDENTAL_ESD|ACCIDENTAL_ESD|-|Accidental / Unintentional ESD Shutdown|ACCIDENTAL_ESD|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|ANT_WELL_COMMUN|ANT_WELL_COMMUN|ANT_WELL_COMMUN|-|Anticipated Well Comm.|ANT_WELL_COMMUN|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|ART_LIFT_INSTALL|ART_LIFT_INSTALL|ART_LIFT_INSTALL|-|Artificial Lift (New Installation)|ART_LIFT_INSTALL|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|ART_LIFT_SURFACE|ART_LIFT_SURFACE|ART_LIFT_SURFACE|-|Artificial Lift System - Pumping Wells|ART_LIFT_SURFACE|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|BULK_TREAT_EQP|BULK_TREAT_EQP|BULK_TREAT_EQP|-|Bulk Separation System (Equipment or Process Design)|BULK_TREAT_EQP|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|CALIPER_RESTRICT|CALIPER_RESTRICT|CALIPER_RESTRICT|-|Caliper / Corrosion / Restrictions|CALIPER_RESTRICT|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|CAPACITY|CAPACITY|CAPACITY|-|Capacity Change|CAPACITY|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|CEMENT_BOND|CEMENT_BOND|CEMENT_BOND|-|Cement Bond|CEMENT_BOND|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|CHEM_TREAT_EQP|CHEM_TREAT_EQP|CHEM_TREAT_EQP|-|Chemical / Chem. Treating System (Equip. /Process Design)|CHEM_TREAT_EQP|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|CO_LABOR|CO_LABOR|CO_LABOR|-|Company Labor|CO_LABOR|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|COLLAPSE|COLLAPSE|COLLAPSE|-|Collapse|COLLAPSE|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|COMMUNITY|COMMUNITY|COMMUNITY|-|Community|COMMUNITY|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|COMPLY_TEST|COMPLY_TEST|COMPLY_TEST|-|Compliance Testing|COMPLY_TEST|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|CONFORM_INJ|CONFORM_INJ|CONFORM_INJ|-|Conformance - Injector|CONFORM_INJ|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|CONFORM_PROD|CONFORM_PROD|CONFORM_PROD|-|Conformance - Producer|CONFORM_PROD|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|CONSTRUCT_SIMOPS|CONSTRUCT_SIMOPS|CONSTRUCT_SIMOPS|-|Construction Activity (Simops)|CONSTRUCT_SIMOPS|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 9ddf8d3f.|2024-01-31T14:11:19+00:00|
|CONTRACT_MARKET|CONTRACT_MARKET|CONTRACT_MARKET|-|Contractual / Market|CONTRACT_MARKET|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|CORROSION|CORROSION|CORROSION|-|Corrosion|CORROSION|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|DIAG_SURVEY|DIAG_SURVEY|DIAG_SURVEY|-|Other Diagnostics / Surveys|DIAG_SURVEY|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|ELECTRICAL|ELECTRICAL|ELECTRICAL|-|Electrical|ELECTRICAL|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|ENVIRONMENT|ENVIRONMENT|ENVIRONMENT|-|Environment|ENVIRONMENT|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|EQUIP_INSPECT|EQUIP_INSPECT|EQUIP_INSPECT|-|Proactive Equip Inspection / Replacement|EQUIP_INSPECT|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|ESD|ESD|ESD|-|Emergency Shut Down (ESD)|ESD|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|EXCESS_CONTAM|EXCESS_CONTAM|EXCESS_CONTAM|-|Excess contaminant levels (CO2, H2S, Hg)|EXCESS_CONTAM|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 9ddf8d3f.|2024-01-31T14:11:19+00:00|
|EXPORT_STORAGE|EXPORT_STORAGE|EXPORT_STORAGE|-|Export &amp; Storage System - Pumps, Pipelines, Tanks|EXPORT_STORAGE|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|FILL|FILL|FILL|-|Depth / Fill|FILL|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|FISH|FISH|FISH|-|Fish|FISH|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|FLOWBACKS|FLOWBACKS|FLOWBACKS|-|Flowbacks|FLOWBACKS|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|FLUID_LOADED|FLUID_LOADED|FLUID_LOADED|-|Fluid Loaded / Water Breakthrough|FLUID_LOADED|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|GAS_INJECTION|GAS_INJECTION|GAS_INJECTION|-|Gas Injection System (Equipment)|GAS_INJECTION|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|GAS_LIFT|GAS_LIFT|GAS_LIFT|-|Gas Lift System (Equipment)|GAS_LIFT|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|GAS_SHUTOFF|GAS_SHUTOFF|GAS_SHUTOFF|-|Gas shut-off|GAS_SHUTOFF|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|GAS_SUPPLY|GAS_SUPPLY|GAS_SUPPLY|-|Gas Supply|GAS_SUPPLY|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|GAS_TREAT_EQP|GAS_TREAT_EQP|GAS_TREAT_EQP|-|Gas Treating System (Equipment or Process Design)|GAS_TREAT_EQP|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|GAS_TREAT|GAS_TREAT|GAS_TREAT|-|Gas Treating System|GAS_TREAT|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|GATHER_TRANSPORT|GATHER_TRANSPORT|GATHER_TRANSPORT|-|Gathering and Transport System|GATHER_TRANSPORT|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|GOR_REGULATORY|GOR_REGULATORY|GOR_REGULATORY|-|GOR - High - Regulatory Max GOR|GOR_REGULATORY|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|GOR_RSVR_MGMT|GOR_RSVR_MGMT|GOR_RSVR_MGMT|-|GOR - High - Voluntary - Rsvr Mgmt|GOR_RSVR_MGMT|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|H2S|H2S|H2S|-|H2S|H2S|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|HIGH_LEVEL|HIGH_LEVEL|HIGH_LEVEL|-|High level|HIGH_LEVEL|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|HIGH_PRESS|HIGH_PRESS|HIGH_PRESS|-|High pressure|HIGH_PRESS|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|HUMAN_ERROR|HUMAN_ERROR|HUMAN_ERROR|-|Human Error / Procedural Deviation|HUMAN_ERROR|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|HYDRATES|HYDRATES|HYDRATES|-|Hydrates|HYDRATES|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|INJECTIVITY|INJECTIVITY|INJECTIVITY|-|Injectivity Problems|INJECTIVITY|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|INTEG_PRESV|INTEG_PRESV|INTEG_PRESV|-|Integrity Preservation|INTEG_PRESV|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|INTEGRITY_TEST|INTEGRITY_TEST|INTEGRITY_TEST|-|Integrity Testing|INTEGRITY_TEST|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|LAND_MOVEMENT|LAND_MOVEMENT|LAND_MOVEMENT|-|Earthquake / Mudslide|LAND_MOVEMENT|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|LIGHTNING|LIGHTNING|LIGHTNING|-|Lightning|LIGHTNING|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|LOG_OTHER|LOG_OTHER|LOG_OTHER|-|Other Log or Survey|LOG_OTHER|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|LOW_LEVEL|LOW_LEVEL|LOW_LEVEL|-|Low level|LOW_LEVEL|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|MECHANICAL_PART|MECHANICAL_PART|MECHANICAL_PART|-|Mechanical / Part|MECHANICAL_PART|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|MECHANICAL|MECHANICAL|MECHANICAL|-|Mechanical|MECHANICAL|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|MOD_UPGRADE|MOD_UPGRADE|MOD_UPGRADE|-|Modifications / Upgrade|MOD_UPGRADE|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|NEWINSTALL|NEWINSTALL|NEWINSTALL|-|New Installation|NEWINSTALL|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|NON_WEATHER|NON_WEATHER|NON_WEATHER|-|Non weather related outage|NON_WEATHER|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|OIL_TREAT_EQP|OIL_TREAT_EQP|OIL_TREAT_EQP|-|Oil Treating System (Equipment or Process Design)|OIL_TREAT_EQP|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|OIL_TREAT|OIL_TREAT|OIL_TREAT|-|Oil Treating System|OIL_TREAT|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|OPEC|OPEC|OPEC|-|OPEC|OPEC|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|PARAFFIN|PARAFFIN|PARAFFIN|-|Paraffin|PARAFFIN|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|PERFS_ADD|PERFS_ADD|PERFS_ADD|-|Add Perfs, Add zone|PERFS_ADD|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|PIG_STUCK|PIG_STUCK|PIG_STUCK|-|\|PIG_STUCK|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|PIGGING|PIGGING|PIGGING|-|Pigging|PIGGING|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|PLC|PLC|PLC|-|PLC|PLC|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|PLT_TEMP_TRACER|PLT_TEMP_TRACER|PLT_TEMP_TRACER|-|PLT / Temperature / Tracer|PLT_TEMP_TRACER|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|PRESSURE|PRESSURE|PRESSURE|-|Pressure|PRESSURE|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|PROD_SPEC_DEV|PROD_SPEC_DEV|PROD_SPEC_DEV|-|Product spec deviation|PROD_SPEC_DEV|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|PROJECT_DESIGN|PROJECT_DESIGN|PROJECT_DESIGN|-|Project Design|PROJECT_DESIGN|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|PSV_ACT_FAIL|PSV_ACT_FAIL|PSV_ACT_FAIL|-|PSV activation or failure|PSV_ACT_FAIL|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|REDESIGN|REDESIGN|REDESIGN|-|Re-design|REDESIGN|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|REDUCED_FLOW|REDUCED_FLOW|REDUCED_FLOW|-|Emulsion / Water Block / Fluid Damage|REDUCED_FLOW|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|REG_CHANGE|REG_CHANGE|REG_CHANGE|-|Regulatory Change / Other|REG_CHANGE|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|REG_FLARE_MAX|REG_FLARE_MAX|REG_FLARE_MAX|-|Regulatory - Flare Limit (Max Volume)|REG_FLARE_MAX|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|REG_WATER_MAX|REG_WATER_MAX|REG_WATER_MAX|-|Regulatory - Water Discharge Limits|REG_WATER_MAX|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|RIG_SIMOPS|RIG_SIMOPS|RIG_SIMOPS|-|Rig Activity (Simops)|RIG_SIMOPS|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|ROAD_CONDITIONS|ROAD_CONDITIONS|ROAD_CONDITIONS|-|Road conditions|ROAD_CONDITIONS|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|ROD_ADJUST|ROD_ADJUST|ROD_ADJUST|-|Rod Spacing / Adjustments|ROD_ADJUST|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|SAFETY_PROACTIVE|SAFETY_PROACTIVE|SAFETY_PROACTIVE|-|Safety &amp; Safety Systems|SAFETY_PROACTIVE|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|SAFETY_REACTIVE|SAFETY_REACTIVE|SAFETY_REACTIVE|-|Safety &amp; Safety Systems|SAFETY_REACTIVE|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|SALT|SALT|SALT|-|Salt|SALT|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|SATURATION|SATURATION|SATURATION|-|Saturation|SATURATION|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|SCALE|SCALE|SCALE|-|Scale|SCALE|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|SEA_WAVES|SEA_WAVES|SEA_WAVES|-|Seas / Waves|SEA_WAVES|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|SEPERATION|SEPERATION|SEPERATION|-|Bulk Oil/Water/Gas Separation System|SEPERATION|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|SOLIDS_PLUG|SOLIDS_PLUG|SOLIDS_PLUG|-|Solids / Debris / Plug|SOLIDS_PLUG|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|STIMULATE_ACID|STIMULATE_ACID|STIMULATE_ACID|-|Stimulation - Matrix Acid|STIMULATE_ACID|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|STIMULATE_FRAC|STIMULATE_FRAC|STIMULATE_FRAC|-|Stimulation - Fracture|STIMULATE_FRAC|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|STIMULATE_THERM|STIMULATE_THERM|STIMULATE_THERM|-|Stimulation - Thermal|STIMULATE_THERM|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|SWAB_BUILD|SWAB_BUILD|SWAB_BUILD|-|Swab/Build up/N2 lift|SWAB_BUILD|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|TANKER|TANKER|TANKER|-|Export tanker delays|TANKER|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|THEFT_VANDAL|THEFT_VANDAL|THEFT_VANDAL|-|Theft / Vandalism / Sabotage|THEFT_VANDAL|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|TREAT_CORROSION|TREAT_CORROSION|TREAT_CORROSION|-|Corrosion Treatment|TREAT_CORROSION|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|TREAT_EMULSION|TREAT_EMULSION|TREAT_EMULSION|-|Treating - Emulsion|TREAT_EMULSION|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|TREAT_HYDRATES|TREAT_HYDRATES|TREAT_HYDRATES|-|Treating - Hydrates|TREAT_HYDRATES|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|TREAT_PARAFFIN|TREAT_PARAFFIN|TREAT_PARAFFIN|-|Treating - Paraffin|TREAT_PARAFFIN|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|TREAT_SCALE|TREAT_SCALE|TREAT_SCALE|-|Treating - Scale|TREAT_SCALE|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|TURNAROUND|TURNAROUND|TURNAROUND|-|Turnaround|TURNAROUND|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|UNECON_RATE|UNECON_RATE|UNECON_RATE|-|Pressure Depleted / Low or Uneconomic Production Rate|UNECON_RATE|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|UNECON_WOR|UNECON_WOR|UNECON_WOR|-|Water Cut - High - Uneconomic|UNECON_WOR|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|
|UPSIZE_DOWNSIZE|UPSIZE_DOWNSIZE|UPSIZE_DOWNSIZE|-|Upsize / Downsize|UPSIZE_DOWNSIZE|Chevron|Workbook ReferenceValues/Authoring/DowntimeReasonDetailType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|

**_This reference value type contains more than 100 entries and is therefore truncated. See the reference-values repository for the complete list._**


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# DowntimeReasonDetailType.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Referred to by | [DowntimeEvent.1.0.0](../work-product-component/DowntimeEvent.1.0.0.md) | DowntimeReasonDetailID | one |  |

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# DowntimeReasonDetailType.1.0.0 Usage (Untyped References)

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
_**Copyright 2024, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._