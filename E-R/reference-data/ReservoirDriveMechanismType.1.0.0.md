<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# ReservoirDriveMechanismType [Status: Accepted]
A reservoir drive mechanism refers to the energy source that helps displace hydrocarbons from a subsurface reservoir and push them toward the production well. The drive mechanism is crucial for designing effective reservoir management strategies and optimizing hydrocarbon recovery.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--ReservoirDriveMechanismType:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M23.0, tag v0.26.0
* Governance Authorities: OSDU
* Reference value type, governance model: OPEN
* Reference value workbook [ReservoirDriveMechanismType.1.xlsx](../../ReferenceValues/Authoring/ReservoirDriveMechanismType.1.xlsx)
* Link to &rarr; Proposal workbook [schema-ReservoirDriveMechanismType.1.0.0.xlsx](../../Proposals/reference-data/schema-ReservoirDriveMechanismType.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema ReservoirDriveMechanismType.1.0.0.json](../../Authoring/reference-data/ReservoirDriveMechanismType.1.0.0.json)
* Link to &rarr; [Generated Schema ReservoirDriveMechanismType.1.0.0.json](../../Generated/reference-data/ReservoirDriveMechanismType.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource ReservoirDriveMechanismType.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/reference-data/ReservoirDriveMechanismType.1.0.0.json)
* Link to &rarr; [Example Record ReservoirDriveMechanismType.1.0.0.json](../../Examples/reference-data/ReservoirDriveMechanismType.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams ReservoirDriveMechanismType


## Outgoing Relationships for ReservoirDriveMechanismType

<details><summary>Expand for Outgoing reference-data Relationships for included Fragments</summary>

| Outgoing reference-data Relationships for included Fragments |
|:----:|
| ![AbstractSystemProperties](../_diagrams/FragmentRelations/AbstractSystemProperties.1.0.0.png) |
| ![AbstractCommonResources](../_diagrams/FragmentRelations/AbstractCommonResources.1.0.0.png) |
| ![AbstractReferenceType](../_diagrams/FragmentRelations/AbstractReferenceType.1.0.0.png) |

</details>

![ReservoirDriveMechanismType](../_diagrams/reference-data/ReservoirDriveMechanismType.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## ReservoirDriveMechanismType Referenced by other Entities

![ReservoirDriveMechanismType](../_diagrams/reference-data/ReservoirDriveMechanismType.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# ReservoirDriveMechanismType Properties

## 1. Table of ReservoirDriveMechanismType System Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:reference-data\-\-ReservoirDriveMechanismType:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--ReservoirDriveMechanismType:ecba3ee6-1b09-5c79-8b76-da7d8d3bbfe3|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--ReservoirDriveMechanismType:1.0.0|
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


## 2. Table of ReservoirDriveMechanismType Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.0](../abstract/AbstractCommonResources.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 3. Table of ReservoirDriveMechanismType Data Properties, Section AbstractReferenceType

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


## 4. Table of ReservoirDriveMechanismType Data Properties, Section IndividualProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 5. Table of ReservoirDriveMechanismType Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Reference Values for ReservoirDriveMechanismType

* Status: Authoring
* Governance: OPEN
* The table below shows all 39 values in the reference-values repository's manifest.
* Link to the full reference value manifest for &rarr; [ReservoirDriveMechanismType](../../ReferenceValues/Manifests/reference-data/OPEN/ReservoirDriveMechanismType.1.json).
* Link to the reference value workbook for &rarr; [ReservoirDriveMechanismType.1.xlsx](../../ReferenceValues/Authoring/ReservoirDriveMechanismType.1.xlsx).

|`id` with prefix `namespace:reference-data--ReservoirDriveMechanismType:`|Code|Name|Alias|Description|AttributionAuthority|Source|CommitDate|
|-----|-----|-----|-----|-----|-----|-----|-----|
|Primary.Compaction|Primary.Compaction|Primary.Compaction|-|The primary (natural) reservoir energy source for moving the hydrocarbon fluids to the wellbore is via compaction of the reservoir rock|OSDU|Workbook ReferenceValues/Authoring/ReservoirDriveMechanismType.1.0.0.xlsx; commit SHA f78f29f9.|2023-12-20T15:07:00+00:00|
|Primary.GasExpansion.GasCap|Primary.GasExpansion.GasCap|Primary.Gas Expansion.Gas Cap|-|The primary (natural) reservoir energy source for moving the hydrocarbon fluids to the wellbore is via expansion of the gas cap|OSDU|Workbook ReferenceValues/Authoring/ReservoirDriveMechanismType.1.0.0.xlsx; commit SHA f78f29f9.|2023-12-20T15:07:00+00:00|
|Primary.GasExpansion.SolutionGas|Primary.GasExpansion.SolutionGas|Primary.Gas Expansion.Solution Gas|-|The primary (natural) reservoir energy source for moving the hydrocarbon fluids to the wellbore is via expansion of the solution gas|OSDU|Workbook ReferenceValues/Authoring/ReservoirDriveMechanismType.1.0.0.xlsx; commit SHA f78f29f9.|2023-12-20T15:07:00+00:00|
|Primary.GasExpansion|Primary.GasExpansion|Primary.Gas Expansion|-|The primary (natural) reservoir energy source for moving the hydrocarbon fluids to the wellbore is via expansion of gas|OSDU|Workbook ReferenceValues/Authoring/ReservoirDriveMechanismType.1.0.0.xlsx; commit SHA f78f29f9.|2023-12-20T15:07:00+00:00|
|Primary.GravityDrainage|Primary.GravityDrainage|Primary.Gravity Drainage|-|The primary (natural) reservoir energy source for moving the hydrocarbon fluids to the wellbore is via downward drain under the influence of gravity|OSDU|Workbook ReferenceValues/Authoring/ReservoirDriveMechanismType.1.0.0.xlsx; commit SHA f78f29f9.|2023-12-20T15:07:00+00:00|
|Primary.OilExpansion|Primary.OilExpansion|Primary.Oil Expansion|-|The primary (natural) reservoir energy source for moving the hydrocarbon fluids to the wellbore is via expansion of oil|OSDU|Workbook ReferenceValues/Authoring/ReservoirDriveMechanismType.1.0.0.xlsx; commit SHA f78f29f9.|2023-12-20T15:07:00+00:00|
|Primary.Unknown|Primary.Unknown|Primary.Unknown|-|The primary (natural) reservoir energy source for moving the hydrocarbon fluids to the wellbore is unknown|OSDU|Workbook ReferenceValues/Authoring/ReservoirDriveMechanismType.1.0.0.xlsx; commit SHA f78f29f9.|2023-12-20T15:07:00+00:00|
|Primary.Water.BottomWater|Primary.Water.BottomWater|Primary.Water.Bottom Water|-|The primary (natural) reservoir energy source for moving the hydrocarbon fluids to the wellbore is via water influx from an aquifer, located below the entire reservoir and the water influx moves vertically upward into the hydrocarbon zone|OSDU|Workbook ReferenceValues/Authoring/ReservoirDriveMechanismType.1.0.0.xlsx; commit SHA f78f29f9.|2023-12-20T15:07:00+00:00|
|Primary.Water.EdgeWater|Primary.Water.EdgeWater|Primary.Water.Edge Water|-|The primary (natural) reservoir energy source for moving the hydrocarbon fluids to the wellbore is via water influx from an aquifer, located on the flanks of the reservoir and the water moves upward along the reservoir dip|OSDU|Workbook ReferenceValues/Authoring/ReservoirDriveMechanismType.1.0.0.xlsx; commit SHA f78f29f9.|2023-12-20T15:07:00+00:00|
|Primary.Water|Primary.Water|Primary.Water|-|The primary (natural) reservoir energy source for moving the hydrocarbon fluids to the wellbore is via water influx from an aquifer|OSDU|Workbook ReferenceValues/Authoring/ReservoirDriveMechanismType.1.0.0.xlsx; commit SHA f78f29f9.|2023-12-20T15:07:00+00:00|
|Secondary.CrestalGasInjection|Secondary.CrestalGasInjection|Secondary.Crestal Gas Injection|-|The secondary (after primary or natural drives have diminished to unreasonably low efficiencies) reservoir energy source for moving the hydrocarbon fluids to the wellbore is via gas injection into the gas cap|OSDU|Workbook ReferenceValues/Authoring/ReservoirDriveMechanismType.1.0.0.xlsx; commit SHA f78f29f9.|2023-12-20T15:07:00+00:00|
|Secondary.GasRecycling|Secondary.GasRecycling|Secondary.Gas Recycling|-|The secondary (after primary or natural drives have diminished to unreasonably low efficiencies) reservoir energy source for moving the hydrocarbon fluids to the wellbore is via injection of the produced gas at economical rates|OSDU|Workbook ReferenceValues/Authoring/ReservoirDriveMechanismType.1.0.0.xlsx; commit SHA f78f29f9.|2023-12-20T15:07:00+00:00|
|Secondary.None|Secondary.None|Secondary.None|-|No secondary drive mechanism is used|OSDU|Workbook ReferenceValues/Authoring/ReservoirDriveMechanismType.1.0.0.xlsx; commit SHA f78f29f9.|2023-12-20T15:07:00+00:00|
|Secondary.PatternGasInjection|Secondary.PatternGasInjection|Secondary.Pattern Gas Injection|-|The secondary (after primary or natural drives have diminished to unreasonably low efficiencies) reservoir energy source for moving the hydrocarbon fluids to the wellbore is via gas injection in patterns|OSDU|Workbook ReferenceValues/Authoring/ReservoirDriveMechanismType.1.0.0.xlsx; commit SHA f78f29f9.|2023-12-20T15:07:00+00:00|
|Secondary.PatternWaterInjection|Secondary.PatternWaterInjection|Secondary.Pattern Water Injection|-|The secondary (after primary or natural drives have diminished to unreasonably low efficiencies) reservoir energy source for moving the hydrocarbon fluids to the wellbore is via water injected in patterns|OSDU|Workbook ReferenceValues/Authoring/ReservoirDriveMechanismType.1.0.0.xlsx; commit SHA f78f29f9.|2023-12-20T15:07:00+00:00|
|Secondary.PeripheralWaterInjection|Secondary.PeripheralWaterInjection|Secondary.Peripheral Water Injection|-|The secondary (after primary or natural drives have diminished to unreasonably low efficiencies) reservoir energy source for moving the hydrocarbon fluids to the wellbore is via water injected along the periphery of the reservoir|OSDU|Workbook ReferenceValues/Authoring/ReservoirDriveMechanismType.1.0.0.xlsx; commit SHA f78f29f9.|2023-12-20T15:07:00+00:00|
|Secondary.Unknown|Secondary.Unknown|Secondary.Unknown|-|The secondary (after primary or natural drives have diminished to unreasonably low efficiencies) reservoir energy source for moving the hydrocarbon fluids to the wellbore is unknown|OSDU|Workbook ReferenceValues/Authoring/ReservoirDriveMechanismType.1.0.0.xlsx; commit SHA f78f29f9.|2023-12-20T15:07:00+00:00|
|Secondary.WaterAlternatingGas|Secondary.WaterAlternatingGas|Secondary.Water Alternating Gas|-|The secondary (after primary or natural drives have diminished to unreasonably low efficiencies) reservoir energy source for moving the hydrocarbon fluids to the wellbore is via alternate cyclic injection of water followed by gas|OSDU|Workbook ReferenceValues/Authoring/ReservoirDriveMechanismType.1.0.0.xlsx; commit SHA f78f29f9.|2023-12-20T15:07:00+00:00|
|Tertiary.Chemical.AlkalineSurfactantPolymerInjection|Tertiary.Chemical.AlkalineSurfactantPolymerInjection|Tertiary.Chemical.Alkaline Surfactant Polymer Injection|-|The tertiary (also known as Enhanced Oil Recovery) reservoir energy source for moving the hydrocarbon fluids to the wellbore is via Alkaline Surfactant Polymer (ASP) Injection|OSDU|Workbook ReferenceValues/Authoring/ReservoirDriveMechanismType.1.0.0.xlsx; commit SHA f78f29f9.|2023-12-20T15:07:00+00:00|
|Tertiary.Chemical.Other|Tertiary.Chemical.Other|Tertiary.Chemical.Other|-|The tertiary (also known as Enhanced Oil Recovery) reservoir energy source for moving the hydrocarbon fluids to the wellbore is via a chemical method (other than polymer, SP or ASP injection)|OSDU|Workbook ReferenceValues/Authoring/ReservoirDriveMechanismType.1.0.0.xlsx; commit SHA f78f29f9.|2023-12-20T15:07:00+00:00|
|Tertiary.Chemical.PolymerInjection|Tertiary.Chemical.PolymerInjection|Tertiary.Chemical.Polymer Injection|-|The tertiary (also known as Enhanced Oil Recovery) reservoir energy source for moving the hydrocarbon fluids to the wellbore is via polymer injection|OSDU|Workbook ReferenceValues/Authoring/ReservoirDriveMechanismType.1.0.0.xlsx; commit SHA f78f29f9.|2023-12-20T15:07:00+00:00|
|Tertiary.Chemical.SurfactantPolymerInjection|Tertiary.Chemical.SurfactantPolymerInjection|Tertiary.Chemical.Surfactant Polymer Injection|-|The tertiary (also known as Enhanced Oil Recovery) reservoir energy source for moving the hydrocarbon fluids to the wellbore is via Surfactant Polymer (SP) Injection|OSDU|Workbook ReferenceValues/Authoring/ReservoirDriveMechanismType.1.0.0.xlsx; commit SHA f78f29f9.|2023-12-20T15:07:00+00:00|
|Tertiary.Chemical|Tertiary.Chemical|Tertiary.Chemical|-|The tertiary (also known as Enhanced Oil Recovery) reservoir energy source for moving the hydrocarbon fluids to the wellbore is via a chemical method|OSDU|Workbook ReferenceValues/Authoring/ReservoirDriveMechanismType.1.0.0.xlsx; commit SHA f78f29f9.|2023-12-20T15:07:00+00:00|
|Tertiary.Gas.AirInjection|Tertiary.Gas.AirInjection|Tertiary.Gas.Air Injection|-|The tertiary (also known as Enhanced Oil Recovery) reservoir energy source for moving the hydrocarbon fluids to the wellbore is via air injection|OSDU|Workbook ReferenceValues/Authoring/ReservoirDriveMechanismType.1.0.0.xlsx; commit SHA f78f29f9.|2023-12-20T15:07:00+00:00|
|Tertiary.Gas.CO2Injection|Tertiary.Gas.CO2Injection|Tertiary.Gas.CO2 Injection|-|The tertiary (also known as Enhanced Oil Recovery) reservoir energy source for moving the hydrocarbon fluids to the wellbore is via CO2 injection|OSDU|Workbook ReferenceValues/Authoring/ReservoirDriveMechanismType.1.0.0.xlsx; commit SHA f78f29f9.|2023-12-20T15:07:00+00:00|
|Tertiary.Gas.ContaminatedGasInjection|Tertiary.Gas.ContaminatedGasInjection|Tertiary.Gas.Contaminated Gas Injection|-|The tertiary (also known as Enhanced Oil Recovery) reservoir energy source for moving the hydrocarbon fluids to the wellbore is via contaminated gas injection|OSDU|Workbook ReferenceValues/Authoring/ReservoirDriveMechanismType.1.0.0.xlsx; commit SHA f78f29f9.|2023-12-20T15:07:00+00:00|
|Tertiary.Gas.Foam|Tertiary.Gas.Foam|Tertiary.Gas.Foam|-|The tertiary (also known as Enhanced Oil Recovery) reservoir energy source for moving the hydrocarbon fluids to the wellbore is via foam injection|OSDU|Workbook ReferenceValues/Authoring/ReservoirDriveMechanismType.1.0.0.xlsx; commit SHA f78f29f9.|2023-12-20T15:07:00+00:00|
|Tertiary.Gas.HydrocarbonInjection|Tertiary.Gas.HydrocarbonInjection|Tertiary.Gas.Hydrocarbon Injection|-|The tertiary (also known as Enhanced Oil Recovery) reservoir energy source for moving the hydrocarbon fluids to the wellbore is via hydrocarbon injection|OSDU|Workbook ReferenceValues/Authoring/ReservoirDriveMechanismType.1.0.0.xlsx; commit SHA f78f29f9.|2023-12-20T15:07:00+00:00|
|Tertiary.Gas.N2Injection|Tertiary.Gas.N2Injection|Tertiary.Gas.N2 Injection|-|The tertiary (also known as Enhanced Oil Recovery) reservoir energy source for moving the hydrocarbon fluids to the wellbore is via N2 injection|OSDU|Workbook ReferenceValues/Authoring/ReservoirDriveMechanismType.1.0.0.xlsx; commit SHA f78f29f9.|2023-12-20T15:07:00+00:00|
|Tertiary.Gas.Other|Tertiary.Gas.Other|Tertiary.Gas.Other|-|The tertiary (also known as Enhanced Oil Recovery) reservoir energy source for moving the hydrocarbon fluids to the wellbore is via gas injection (other than the already specified methods)|OSDU|Workbook ReferenceValues/Authoring/ReservoirDriveMechanismType.1.0.0.xlsx; commit SHA f78f29f9.|2023-12-20T15:07:00+00:00|
|Tertiary.Gas|Tertiary.Gas|Tertiary.Gas|-|The tertiary (also known as Enhanced Oil Recovery) reservoir energy source for moving the hydrocarbon fluids to the wellbore is via gas injection (other than secondary gas injection)|OSDU|Workbook ReferenceValues/Authoring/ReservoirDriveMechanismType.1.0.0.xlsx; commit SHA f78f29f9.|2023-12-20T15:07:00+00:00|
|Tertiary.None|Tertiary.None|Tertiary.None|-|No tertiary drive mechanism is used|OSDU|Workbook ReferenceValues/Authoring/ReservoirDriveMechanismType.1.0.0.xlsx; commit SHA f78f29f9.|2023-12-20T15:07:00+00:00|
|Tertiary.Thermal.InSituUpgradingProcess|Tertiary.Thermal.InSituUpgradingProcess|Tertiary.Thermal.In Situ Upgrading Process|-|The tertiary (also known as Enhanced Oil Recovery) reservoir energy source for moving the hydrocarbon fluids to the wellbore is via In Situ Upgrading Process (IUP)|OSDU|Workbook ReferenceValues/Authoring/ReservoirDriveMechanismType.1.0.0.xlsx; commit SHA f78f29f9.|2023-12-20T15:07:00+00:00|
|Tertiary.Thermal.Other|Tertiary.Thermal.Other|Tertiary.Thermal.Other|-|The tertiary (also known as Enhanced Oil Recovery) reservoir energy source for moving the hydrocarbon fluids to the wellbore is via a thermal method (other than steam injection, SAGD, IUP, Steam Huff &amp; Puff)|OSDU|Workbook ReferenceValues/Authoring/ReservoirDriveMechanismType.1.0.0.xlsx; commit SHA f78f29f9.|2023-12-20T15:07:00+00:00|
|Tertiary.Thermal.SteamAssistedGravityDrainage|Tertiary.Thermal.SteamAssistedGravityDrainage|Tertiary.Thermal.Steam Assisted Gravity Drainage|-|The tertiary (also known as Enhanced Oil Recovery) reservoir energy source for moving the hydrocarbon fluids to the wellbore is via Steam Assisted Gravity Drainage (SAGD)|OSDU|Workbook ReferenceValues/Authoring/ReservoirDriveMechanismType.1.0.0.xlsx; commit SHA f78f29f9.|2023-12-20T15:07:00+00:00|
|Tertiary.Thermal.SteamHuff%26Puff|Tertiary.Thermal.SteamHuff&amp;Puff|Tertiary.Thermal.Steam Huff &amp; Puff|-|The tertiary (also known as Enhanced Oil Recovery) reservoir energy source for moving the hydrocarbon fluids to the wellbore is via Steam Huff &amp; Puff|OSDU|Workbook ReferenceValues/Authoring/ReservoirDriveMechanismType.1.0.0.xlsx; commit SHA f78f29f9.|2023-12-20T15:07:00+00:00|
|Tertiary.Thermal.Steam|Tertiary.Thermal.Steam|Tertiary.Thermal.Steam|-|The tertiary (also known as Enhanced Oil Recovery) reservoir energy source for moving the hydrocarbon fluids to the wellbore is via steam (injection)|OSDU|Workbook ReferenceValues/Authoring/ReservoirDriveMechanismType.1.0.0.xlsx; commit SHA f78f29f9.|2023-12-20T15:07:00+00:00|
|Tertiary.Thermal|Tertiary.Thermal|Tertiary.Thermal|-|The tertiary (also known as Enhanced Oil Recovery) reservoir energy source for moving the hydrocarbon fluids to the wellbore is via a thermal method|OSDU|Workbook ReferenceValues/Authoring/ReservoirDriveMechanismType.1.0.0.xlsx; commit SHA f78f29f9.|2023-12-20T15:07:00+00:00|
|Tertiary.Various|Tertiary.Various|Tertiary.Various|-|The tertiary (also known as Enhanced Oil Recovery) reservoir energy source for moving the hydrocarbon fluids to the wellbore is via a combination of various methods|OSDU|Workbook ReferenceValues/Authoring/ReservoirDriveMechanismType.1.0.0.xlsx; commit SHA f78f29f9.|2023-12-20T15:07:00+00:00|


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# ReservoirDriveMechanismType.1.0.0 Usage (Untyped References)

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