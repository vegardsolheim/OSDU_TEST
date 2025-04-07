<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# CementFluidProductName [Status: Accepted]
The vendor product name of the Cementing Fluid.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--CementFluidProductName:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M20, tag v0.23.0
* Governance Authorities: OSDU
* Reference value type, governance model: LOCAL
* Reference value workbook [CementFluidProductName.1.xlsx](../../ReferenceValues/Published/CementFluidProductName.1.xlsx)
* Link to &rarr; Proposal workbook [schema-CementFluidProductName.1.0.0.xlsx](../../Proposals/reference-data/schema-CementFluidProductName.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema CementFluidProductName.1.0.0.json](../../Authoring/reference-data/CementFluidProductName.1.0.0.json)
* Link to &rarr; [Generated Schema CementFluidProductName.1.0.0.json](../../Generated/reference-data/CementFluidProductName.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource CementFluidProductName.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/reference-data/CementFluidProductName.1.0.0.json)
* Link to &rarr; [Example Record CementFluidProductName.1.0.0.json](../../Examples/reference-data/CementFluidProductName.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams CementFluidProductName


## Outgoing Relationships for CementFluidProductName

<details><summary>Expand for Outgoing reference-data Relationships for included Fragments</summary>

| Outgoing reference-data Relationships for included Fragments |
|:----:|
| ![AbstractSystemProperties](../_diagrams/FragmentRelations/AbstractSystemProperties.1.0.0.png) |
| ![AbstractCommonResources](../_diagrams/FragmentRelations/AbstractCommonResources.1.0.0.png) |
| ![AbstractReferenceType](../_diagrams/FragmentRelations/AbstractReferenceType.1.0.0.png) |

</details>

![CementFluidProductName](../_diagrams/reference-data/CementFluidProductName.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## CementFluidProductName Referenced by other Entities

![CementFluidProductName](../_diagrams/reference-data/CementFluidProductName.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# CementFluidProductName Properties

## 1. Table of CementFluidProductName System Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:reference-data\-\-CementFluidProductName:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--CementFluidProductName:abbc7105-f7c6-5d0f-b895-266346b642a5|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--CementFluidProductName:1.0.0|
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


## 2. Table of CementFluidProductName Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.0](../abstract/AbstractCommonResources.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 3. Table of CementFluidProductName Data Properties, Section AbstractReferenceType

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


## 4. Table of CementFluidProductName Data Properties, Section IndividualProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.CementMudTypeID<br> &rarr; [CementMudType](CementMudType.1.0.0.md)| |string|optional|Cement Mud Type ID|The relationship to the cementing fluid.|<code>^[\w\-\.]+:reference-data\-\-CementMudType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [CementMudType](CementMudType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 5. Table of CementFluidProductName Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Reference Values for CementFluidProductName

* Status: Published
* Governance: LOCAL
* The table below **is truncated** and shows only 100 of total 231 values in the reference-values repository's manifest.
* Link to the full reference value manifest for &rarr; [CementFluidProductName](../../ReferenceValues/Manifests/reference-data/LOCAL/CementFluidProductName.1.json).
* Link to the reference value workbook for &rarr; [CementFluidProductName.1.xlsx](../../ReferenceValues/Published/CementFluidProductName.1.xlsx).

|`id` with prefix `namespace:reference-data--CementFluidProductName:`|Code|Name|NameAlias|Description|CementMudTypeID|AttributionAuthority|Source|CommitDate|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|BaseBlend.BaseBlendFoamed|BaseBlend.BaseBlendFoamed|Base Blend Foamed|-|Base Blend Foamed|CementMudType:BaseBlend:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|BaseBlend.ClassA%2B35%25Silica|BaseBlend.ClassA+35%Silica|Class A + 35% Silica|-|Class A + 35% Silica|CementMudType:BaseBlend:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|BaseBlend.EconoCem|BaseBlend.EconoCem|EconoCem|-|EconoCem|CementMudType:BaseBlend:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|BaseBlend.ExtendachemKBII|BaseBlend.ExtendachemKBII|Extendachem KB II|-|Extendachem KB II|CementMudType:BaseBlend:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|BaseBlend.EXTENDACHEM|BaseBlend.EXTENDACHEM|EXTENDACHEM|-|EXTENDACHEM|CementMudType:BaseBlend:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|BaseBlend.G%2B60%25Silica%26Cement|BaseBlend.G+60%Silica&amp;Cement|G+60% Silica &amp; Cement|-|G+60% Silica &amp; Cement|CementMudType:BaseBlend:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|BaseBlend.G%2B60%25SilicaFoam|BaseBlend.G+60%SilicaFoam|G+60% Silica Foam|-|G+60% Silica Foam|CementMudType:BaseBlend:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|BaseBlend.HALCHEM|BaseBlend.HALCHEM|HALCHEM|-|HALCHEM|CementMudType:BaseBlend:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|BaseBlend.HalechemKBII|BaseBlend.HalechemKBII|Halechem KB II|-|Halechem KB II|CementMudType:BaseBlend:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|BaseBlend.ProteusCore|BaseBlend.ProteusCore|Proteus Core|-|Proteus Core|CementMudType:BaseBlend:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|BaseBlend.ShaleCem|BaseBlend.ShaleCem|ShaleCem|-|ShaleCem|CementMudType:BaseBlend:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|BaseBlend.Thermachem|BaseBlend.Thermachem|Thermachem|-|Thermachem|CementMudType:BaseBlend:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|Brine.CaBr2brine|Brine.CaBr2brine|CaBr2 brine|-|CaBr2 brine|CementMudType:Brine:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|Brine.CaCl2-CaBr2brine|Brine.CaCl2-CaBr2brine|CaCl2 / CaBr2 brine|-|CaCl2 / CaBr2 brine|CementMudType:Brine:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|Brine.CaCl2brine|Brine.CaCl2brine|CaCl2 brine|-|CaCl2 brine|CementMudType:Brine:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|Brine.CaesiumFormateBrine|Brine.CaesiumFormateBrine|Caesium Formate Brine|-|Caesium Formate Brine|CementMudType:Brine:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|Brine.KCl-NaClbrine|Brine.KCl-NaClbrine|KCl / NaCl brine|-|KCl / NaCl brine|CementMudType:Brine:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|Brine.KClbrine|Brine.KClbrine|KCl brine|-|KCl brine|CementMudType:Brine:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|Brine.NaClbrine|Brine.NaClbrine|NaCl brine|-|NaCl brine|CementMudType:Brine:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|Brine.Potassium-CaesiumFormateBrine|Brine.Potassium-CaesiumFormateBrine|Potassium/Caesium Formate Brine|-|Potassium/Caesium Formate Brine|CementMudType:Brine:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|Brine.PotassiumFormatebrine|Brine.PotassiumFormatebrine|Potassium Formate brine|-|Potassium Formate brine|CementMudType:Brine:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|Brine.SodiumFormateBrine|Brine.SodiumFormateBrine|Sodium Formate Brine|-|Sodium Formate Brine|CementMudType:Brine:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|Brine.SuperFlush|Brine.SuperFlush|Super Flush|-|Super Flush|CementMudType:Brine:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|ChemicalWash.CW7|ChemicalWash.CW7|CW7|-|CW7|CementMudType:ChemicalWash:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|ChemicalWash.CW8|ChemicalWash.CW8|CW8|-|CW8|CementMudType:ChemicalWash:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|ChemicalWash.MCS-Spacer|ChemicalWash.MCS-Spacer|MCS-Spacer|-|MCS-Spacer|CementMudType:ChemicalWash:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|ChemicalWash.NOWFLUSH|ChemicalWash.NOWFLUSH|NOWFLUSH|-|NOWFLUSH|CementMudType:ChemicalWash:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|ChemicalWash.SuperFlush|ChemicalWash.SuperFlush|Super Flush|-|Super Flush|CementMudType:ChemicalWash:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|ChemicalWash.SUPERSWEEP|ChemicalWash.SUPERSWEEP|SUPERSWEEP|-|SUPERSWEEP|CementMudType:ChemicalWash:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|ChemicalWash.TergoVisI|ChemicalWash.TergoVisI|TergoVis I|-|TergoVis I|CementMudType:ChemicalWash:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|Laminar.BaseOil|Laminar.BaseOil|Base Oil|-|Base Oil|CementMudType:Laminar:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|Laminar.DualSpacer|Laminar.DualSpacer|Dual Spacer|-|Dual Spacer|CementMudType:Laminar:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|Laminar.DyedWaterMarker|Laminar.DyedWaterMarker|Dyed Water Marker|-|Dyed Water Marker|CementMudType:Laminar:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|Laminar.HCSweep|Laminar.HCSweep|HC Sweep|-|HC Sweep|CementMudType:Laminar:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|Laminar.InjectrolG|Laminar.InjectrolG|Injectrol G|-|Injectrol G|CementMudType:Laminar:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|Laminar.InvertSpacer|Laminar.InvertSpacer|Invert Spacer|-|Invert Spacer|CementMudType:Laminar:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|Laminar.MudFlush|Laminar.MudFlush|Mud Flush|-|Mud Flush|CementMudType:Laminar:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|Laminar.PHPAPre-Flush|Laminar.PHPAPre-Flush|PHPA Pre-Flush|-|PHPA Pre-Flush|CementMudType:Laminar:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|Laminar.SAPPFlush|Laminar.SAPPFlush|SAPP Flush|-|SAPP Flush|CementMudType:Laminar:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|Laminar.Superflush100|Laminar.Superflush100|Superflush 100|-|Superflush 100|CementMudType:Laminar:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|Laminar.Superflush101|Laminar.Superflush101|Superflush 101|-|Superflush 101|CementMudType:Laminar:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|Laminar.Superflush102|Laminar.Superflush102|Superflush 102|-|Superflush 102|CementMudType:Laminar:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|Laminar.Superflush103|Laminar.Superflush103|Superflush 103|-|Superflush 103|CementMudType:Laminar:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|Laminar.Superflush104|Laminar.Superflush104|Superflush 104|-|Superflush 104|CementMudType:Laminar:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|Laminar.Superflush105|Laminar.Superflush105|Superflush 105|-|Superflush 105|CementMudType:Laminar:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|Laminar.Supersweep|Laminar.Supersweep|Supersweep|-|Supersweep|CementMudType:Laminar:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|Laminar.ThixsealFlushP|Laminar.ThixsealFlushP|Thixseal Flush P|-|Thixseal Flush P|CementMudType:Laminar:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|Laminar.TunedLightsystem|Laminar.TunedLightsystem|Tuned Light system|-|Tuned Light system|CementMudType:Laminar:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|Laminar.TunedSpacerIII|Laminar.TunedSpacerIII|Tuned Spacer III|-|Tuned Spacer III|CementMudType:Laminar:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|Laminar.TunedSpacerIV|Laminar.TunedSpacerIV|Tuned Spacer IV|-|Tuned Spacer IV|CementMudType:Laminar:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|Laminar.TunedSpacerV|Laminar.TunedSpacerV|Tuned Spacer V|-|Tuned Spacer V|CementMudType:Laminar:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|Laminar.TunedSpacer|Laminar.TunedSpacer|Tuned Spacer|-|Tuned Spacer|CementMudType:Laminar:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|Laminar.ViscoFlush|Laminar.ViscoFlush|Visco Flush|-|Visco Flush|CementMudType:Laminar:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|Laminar.Visweep|Laminar.Visweep|Visweep|-|Visweep|CementMudType:Laminar:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|Laminar.Water|Laminar.Water|Water|-|Water|CementMudType:Laminar:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|Laminar.Wellseal|Laminar.Wellseal|Wellseal|-|Wellseal|CementMudType:Laminar:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|Laminar.ZoneSweepFS|Laminar.ZoneSweepFS|ZoneSweep FS|-|ZoneSweep FS|CementMudType:Laminar:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|LaminarSurfactant.BaseOil|LaminarSurfactant.BaseOil|Base Oil|-|Base Oil|CementMudType:LaminarSurfactant:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|LaminarSurfactant.DualSpacer|LaminarSurfactant.DualSpacer|Dual Spacer|-|Dual Spacer|CementMudType:LaminarSurfactant:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|LaminarSurfactant.DyedWaterMarker|LaminarSurfactant.DyedWaterMarker|Dyed Water Marker|-|Dyed Water Marker|CementMudType:LaminarSurfactant:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|LaminarSurfactant.HCSweep|LaminarSurfactant.HCSweep|HC Sweep|-|HC Sweep|CementMudType:LaminarSurfactant:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|LaminarSurfactant.InjectrolG|LaminarSurfactant.InjectrolG|Injectrol G|-|Injectrol G|CementMudType:LaminarSurfactant:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|LaminarSurfactant.InvertSpacer|LaminarSurfactant.InvertSpacer|Invert Spacer|-|Invert Spacer|CementMudType:LaminarSurfactant:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|LaminarSurfactant.MudFlush|LaminarSurfactant.MudFlush|Mud Flush|-|Mud Flush|CementMudType:LaminarSurfactant:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|LaminarSurfactant.PHPAPre-Flush|LaminarSurfactant.PHPAPre-Flush|PHPA Pre-Flush|-|PHPA Pre-Flush|CementMudType:LaminarSurfactant:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|LaminarSurfactant.SAPPFlush|LaminarSurfactant.SAPPFlush|SAPP Flush|-|SAPP Flush|CementMudType:LaminarSurfactant:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|LaminarSurfactant.Superflush100|LaminarSurfactant.Superflush100|Superflush 100|-|Superflush 100|CementMudType:LaminarSurfactant:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|LaminarSurfactant.Superflush101|LaminarSurfactant.Superflush101|Superflush 101|-|Superflush 101|CementMudType:LaminarSurfactant:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|LaminarSurfactant.Superflush102|LaminarSurfactant.Superflush102|Superflush 102|-|Superflush 102|CementMudType:LaminarSurfactant:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|LaminarSurfactant.Superflush103|LaminarSurfactant.Superflush103|Superflush 103|-|Superflush 103|CementMudType:LaminarSurfactant:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|LaminarSurfactant.Superflush104|LaminarSurfactant.Superflush104|Superflush 104|-|Superflush 104|CementMudType:LaminarSurfactant:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|LaminarSurfactant.Superflush105|LaminarSurfactant.Superflush105|Superflush 105|-|Superflush 105|CementMudType:LaminarSurfactant:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|LaminarSurfactant.Supersweep|LaminarSurfactant.Supersweep|Supersweep|-|Supersweep|CementMudType:LaminarSurfactant:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|LaminarSurfactant.ThixsealFlushP|LaminarSurfactant.ThixsealFlushP|Thixseal Flush P|-|Thixseal Flush P|CementMudType:LaminarSurfactant:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|LaminarSurfactant.TunedLightsystem|LaminarSurfactant.TunedLightsystem|Tuned Light system|-|Tuned Light system|CementMudType:LaminarSurfactant:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|LaminarSurfactant.TunedSpacerIII|LaminarSurfactant.TunedSpacerIII|Tuned Spacer III|-|Tuned Spacer III|CementMudType:LaminarSurfactant:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|LaminarSurfactant.TunedSpacerIV|LaminarSurfactant.TunedSpacerIV|Tuned Spacer IV|-|Tuned Spacer IV|CementMudType:LaminarSurfactant:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|LaminarSurfactant.TunedSpacerV|LaminarSurfactant.TunedSpacerV|Tuned Spacer V|-|Tuned Spacer V|CementMudType:LaminarSurfactant:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|LaminarSurfactant.TunedSpacer|LaminarSurfactant.TunedSpacer|Tuned Spacer|-|Tuned Spacer|CementMudType:LaminarSurfactant:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|LaminarSurfactant.ViscoFlush|LaminarSurfactant.ViscoFlush|Visco Flush|-|Visco Flush|CementMudType:LaminarSurfactant:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|LaminarSurfactant.Visweep|LaminarSurfactant.Visweep|Visweep|-|Visweep|CementMudType:LaminarSurfactant:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|LaminarSurfactant.Water|LaminarSurfactant.Water|Water|-|Water|CementMudType:LaminarSurfactant:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|LaminarSurfactant.Wellseal|LaminarSurfactant.Wellseal|Wellseal|-|Wellseal|CementMudType:LaminarSurfactant:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|LaminarSurfactant.ZoneSweepFS|LaminarSurfactant.ZoneSweepFS|ZoneSweep FS|-|ZoneSweep FS|CementMudType:LaminarSurfactant:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|LeadSlurry.CemLITE|LeadSlurry.CemLITE|CemLITE|-|CemLITE|CementMudType:LeadSlurry:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|LeadSlurry.ClassAplus35PercentSilica|LeadSlurry.ClassAplus35PercentSilica|Class A + 35% Silica|-|Class A + 35% Silica|CementMudType:LeadSlurry:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|LeadSlurry.ClassG|LeadSlurry.ClassG|Class G|-|Class G|CementMudType:LeadSlurry:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|LeadSlurry.ClassIVCement|LeadSlurry.ClassIVCement|Class IV Cement|-|Class IV Cement|CementMudType:LeadSlurry:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|LeadSlurry.CMF|LeadSlurry.CMF|CMF|-|CMF|CementMudType:LeadSlurry:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|LeadSlurry.DyckerhoffG%2B35%25Silica|LeadSlurry.DyckerhoffG+35%Silica|Dyckerhoff G +35% Silica|-|Dyckerhoff G +35% Silica|CementMudType:LeadSlurry:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|LeadSlurry.DyckerhoffG|LeadSlurry.DyckerhoffG|Dyckerhoff G|-|Dyckerhoff G|CementMudType:LeadSlurry:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|LeadSlurry.ECONOCEM|LeadSlurry.ECONOCEM|ECONOCEM|-|ECONOCEM|CementMudType:LeadSlurry:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|LeadSlurry.ExtendachemKBII|LeadSlurry.ExtendachemKBII|Extendachem KB II|-|Extendachem KB II|CementMudType:LeadSlurry:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|LeadSlurry.HalechemKBII|LeadSlurry.HalechemKBII|Halechem KB II|-|Halechem KB II|CementMudType:LeadSlurry:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|LeadSlurry.LiteCRETE|LeadSlurry.LiteCRETE|LiteCRETE|-|LiteCRETE|CementMudType:LeadSlurry:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|LeadSlurry.OilWellCement|LeadSlurry.OilWellCement|Oil Well Cement|-|Oil Well Cement|CementMudType:LeadSlurry:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|LeadSlurry.RHCCement|LeadSlurry.RHCCement|RHC Cement|-|RHC Cement|CementMudType:LeadSlurry:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|LeadSlurry.RHCplus30PercentExtendospheres|LeadSlurry.RHCplus30PercentExtendospheres|RHC+30% Extendospheres|-|RHC+30% Extendospheres|CementMudType:LeadSlurry:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|LeadSlurry.SW-6Cement|LeadSlurry.SW-6Cement|SW-6 Cement|-|SW-6 Cement|CementMudType:LeadSlurry:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|LeadSlurry.Thermachem|LeadSlurry.Thermachem|Thermachem|-|Thermachem|CementMudType:LeadSlurry:|OSDU|Workbook ReferenceValues/Published/CementFluidProductName.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|

**_This reference value type contains more than 100 entries and is therefore truncated. See the reference-values repository for the complete list._**


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# CementFluidProductName.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Referred to by | [CementJob.1.0.0](../work-product-component/CementJob.1.0.0.md) | CementStages[].CementingFluid[].FluidCommercialNameID | one |  |
| Referred to by | [CementJob.1.1.0](../work-product-component/CementJob.1.1.0.md) | CementStages[].CementingFluid[].FluidCommercialNameID | one |  |
| Referred to by | [CementJob.1.2.0](../work-product-component/CementJob.1.2.0.md) | CementStages[].CementingFluid[].FluidCommercialNameID | one |  |
| Referred to by | [CementJob.1.3.0](../work-product-component/CementJob.1.3.0.md) | CementStages[].CementingFluid[].FluidCommercialNameID | one |  |

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# CementFluidProductName.1.0.0 Usage (Untyped References)

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Referred to by | [AbstractReferenceValueUpgrade.1.0.0](../abstract/AbstractReferenceValueUpgrade.1.0.0.md) | LookUp.AnyReferenceDataRecordID.SupersededBy | one | Untyped relationship |
| Referred to by | [AbstractReferenceValueUpgrade.2.0.0](../abstract/AbstractReferenceValueUpgrade.2.0.0.md) | LookUp.AnyReferenceDataRecordID.SupersededBy | one | Untyped relationship |
| Referred to by | [AdditionalSpatialLocations.1.0.0](../work-product-component/AdditionalSpatialLocations.1.0.0.md) | AugmentedRecordID | one | Untyped relationship |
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