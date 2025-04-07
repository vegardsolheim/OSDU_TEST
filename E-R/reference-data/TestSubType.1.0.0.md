<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# TestSubType [Status: Accepted]
Well Barrier Element test sub-types for the barrier component being tested such as Subsea BOP interval test, Surface BOP test, Surface PCE test, Wireline PCE Test
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--TestSubType:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M10, tag v0.13.0
* Governance Authorities: osdu
* Reference value type, governance model: FIXED
* Reference value workbook [TestSubType.1.xlsx](../../ReferenceValues/Published/TestSubType.1.xlsx)
* **Superseded by** &rarr; [`osdu:wks:reference-data--TestSubType:1.0.1`](TestSubType.1.0.1.md)
* **Migration Guide (M25.2)** [`osdu:wks:reference-data--TestSubType:1.0.0` &rarr; `osdu:wks:reference-data--TestSubType:1.0.1`](../../Guides/MigrationGuides/M25.2/reference-data--TestSubType.1.0.0.md)
* Link to &rarr; Proposal workbook [schema-TestSubType.1.0.0.xlsx](../../Proposals/reference-data/schema-TestSubType.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema TestSubType.1.0.0.json](../../Authoring/reference-data/TestSubType.1.0.0.json)
* Link to &rarr; [Generated Schema TestSubType.1.0.0.json](../../Generated/reference-data/TestSubType.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource TestSubType.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/reference-data/TestSubType.1.0.0.json)
* Link to &rarr; [Example Record TestSubType.1.0.0.json](../../Examples/reference-data/TestSubType.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams TestSubType


## Outgoing Relationships for TestSubType

<details><summary>Expand for Outgoing reference-data Relationships for included Fragments</summary>

| Outgoing reference-data Relationships for included Fragments |
|:----:|
| ![AbstractSystemProperties](../_diagrams/FragmentRelations/AbstractSystemProperties.1.0.0.png) |
| ![AbstractCommonResources](../_diagrams/FragmentRelations/AbstractCommonResources.1.0.0.png) |
| ![AbstractReferenceType](../_diagrams/FragmentRelations/AbstractReferenceType.1.0.0.png) |

</details>

![TestSubType](../_diagrams/reference-data/TestSubType.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## TestSubType Referenced by other Entities

![TestSubType](../_diagrams/reference-data/TestSubType.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# TestSubType Properties

## 1. Table of TestSubType System Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:reference-data\-\-TestSubType:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--TestSubType:2dec6958-5164-5ece-856e-fcf88a91155e|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--TestSubType:1.0.0|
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


## 2. Table of TestSubType Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.0](../abstract/AbstractCommonResources.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 3. Table of TestSubType Data Properties, Section AbstractReferenceType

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


## 4. Table of TestSubType Data Properties, Section IndividualProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 5. Table of TestSubType Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Reference Values for TestSubType

* **Note:** The example records refer to a newer schema version `osdu:wks:reference-data--TestSubType:1.0.1`.
* Status: Published
* Governance: OPEN
* The table below **is truncated** and shows only 100 of total 102 values in the reference-values repository's manifest.
* Link to the full reference value manifest for &rarr; [TestSubType](../../ReferenceValues/Manifests/reference-data/OPEN/TestSubType.1.json).
* Link to the reference value workbook for &rarr; [TestSubType.1.xlsx](../../ReferenceValues/Published/TestSubType.1.xlsx).

|`id` with prefix `namespace:reference-data--TestSubType:`|Code|Name|NameAlias|Description|InactiveIndicator|AttributionAuthority|Source|CommitDate|ID|AttributionPublication|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|Abandoned%20Test|~~Abandoned Test~~|~~Abandoned Test~~|~~-~~|~~DEPRECATED: Please use Code=&quot;AbandonedTest&quot; with Name &quot;Abandoned Test&quot; instead. Abandoned Test~~|~~True~~|~~IPTGlobal~~|~~Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|~~-~~|
|AbandonedTest|AbandonedTest|Abandoned Test|-|Test to ensure an abandoned well is properly sealed and poses no environmental or safety risks.|-|IPTGlobal|Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|AbandonedTest|-|
|BlowoutPreventerConnectorTest|BlowoutPreventerConnectorTest|Blowout Preventer Connector Test|-|Test to verify the integrity of a blowout preventer connector.|-|IPTGlobal|Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|BlowoutPreventerConnectorTest|-|
|BlowoutPreventerTest|BlowoutPreventerTest|Blowout Preventer Test|-|Test to ensure the integrity and functionality of a blowout preventer system.|-|IPTGlobal|Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|BlowoutPreventerTest|-|
|BoostLineTest|BoostLineTest|Boost Line Test|-|Test to ensure the integrity of a boost line.|-|IPTGlobal|Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|BoostLineTest|-|
|BOP%20Connector%20Test|~~BOP Connector Test~~|~~BOP Connector Test~~|~~-~~|~~DEPRECATED: Please use Code=&quot;BlowoutPreventerConnectorTest&quot; with Name &quot;Blowout Preventer Connector Test&quot; instead. BOP Connector Test~~|~~True~~|~~IPTGlobal~~|~~Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|~~-~~|
|Break%20Test|~~Break Test~~|~~Break Test~~|~~-~~|~~DEPRECATED: Please use Code=&quot;BreakTest&quot; with Name &quot;Break Test&quot; instead. Break Test~~|~~True~~|~~IPTGlobal~~|~~Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|~~-~~|
|BreakTest|BreakTest|Break Test|-|Test to assess the strength and integrity of a well’s components, particularly the casing and cement.|-|IPTGlobal|Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|BreakTest|-|
|Casing%20%2F%20BOP%20Test|~~Casing / BOP Test~~|~~Casing / BOP Test~~|~~-~~|~~DEPRECATED: This has been broken up into separate test subtypes. Please use Code &quot;CasingTest&quot; or &quot;BlowoutPreventerTest&quot; with Name &quot;Casing Test&quot; or &quot;Blowout Preventer Test&quot; with Name &quot;Casing Test&quot; instead. Casing / BOP Test~~|~~True~~|~~IPTGlobal~~|~~Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|~~-~~|
|Casing%20%2F%20Liner%20Test|~~Casing / Liner Test~~|~~Casing / Liner Test~~|~~-~~|~~DEPRECATED: This has been broken up into separate test subtypes. Please use Code &quot;CasingTest&quot; or &quot;LinerTest&quot; with Name &quot;Casing Test&quot; or &quot;Liner Test&quot; instead . Casing / Liner Test~~|~~True~~|~~IPTGlobal~~|~~Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|~~-~~|
|Casing%20Seal%20Assembly%20Test|~~Casing Seal Assembly Test~~|~~Casing Seal Assembly Test~~|~~-~~|~~DEPRECATED: Please use Code=&quot;CasingSealAssemblyTest&quot; with Name &quot;Casing Seal Assembly Test&quot; instead. Casing Seal Assembly Test~~|~~True~~|~~IPTGlobal~~|~~Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|~~-~~|
|CasingSealAssemblyTest|CasingSealAssemblyTest|Casing Seal Assembly Test|-|Test to ensure the integrity of a casing seal assembly.|-|IPTGlobal|Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|CasingSealAssemblyTest|-|
|CasingTest|CasingTest|Casing Test|-|Test to ensure the integrity of a well casing, ensuring there are no significant leaks or weaknesses that could compromise well safety.|-|IPTGlobal|Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|CasingTest|-|
|Cement%20Unit%20Test|~~Cement Unit Test~~|~~Cement Unit Test~~|~~-~~|~~DEPRECATED: Please use Code=&quot;CementUnitTest&quot; with Name &quot;Cement Unit Test&quot; instead. Cement Unit Test~~|~~True~~|~~IPTGlobal~~|~~Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|~~-~~|
|CementUnitTest|CementUnitTest|Cement Unit Test|-|Test to ensure that the cementing equipment and processes are functioning correctly and can meet the demands of well operations.|-|IPTGlobal|Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|CementUnitTest|-|
|Coiled%20Tubing%20BOP%20Test|~~Coiled Tubing BOP Test~~|~~Coiled Tubing BOP Test~~|~~-~~|~~DEPRECATED: Please use Code=&quot;CoiledTubingBlowoutPreventerTest&quot; with Name &quot;Coiled Tubing Blowout Preventer Test&quot; instead. Coiled Tubing BOP Test~~|~~True~~|~~IPTGlobal~~|~~Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|~~-~~|
|CoiledTubingBlowoutPreventerTest|CoiledTubingBlowoutPreventerTest|Coiled Tubing Blowout Preventer Test|-|Test to ensure the integrity and functionality of a blowout preventer system during coiled tubing operations.|-|IPTGlobal|Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|CoiledTubingBlowoutPreventerTest|-|
|CompletionWorkOverRiserTest|CompletionWorkOverRiserTest|Completion Work Over Riser Test|-|Test to ensure the integrity of a riser system used during well completion and workover operations.|-|IPTGlobal|Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|CompletionWorkOverRiserTest|-|
|Crown%20Plugs%20Test|~~Crown Plugs Test~~|~~Crown Plugs Test~~|~~-~~|~~DEPRECATED: Please use Code=&quot;CrownPlugsTest&quot; with Name &quot;Crown Plugs Test&quot; instead. Crown Plugs Test~~|~~True~~|~~IPTGlobal~~|~~Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|~~-~~|
|CrownPlugsTest|CrownPlugsTest|Crown Plugs Test|-|Test to verify the integrity and functionality of crown plugs used in well operations.|-|IPTGlobal|Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|CrownPlugsTest|-|
|Deck%20Test|~~Deck Test~~|~~Deck Test~~|~~-~~|~~DEPRECATED: Please use Code=&quot;DeckTest&quot; with Name &quot;Deck Test&quot; instead.  Deck Test~~|~~True~~|~~IPTGlobal~~|~~Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|~~-~~|
|DeckTest|DeckTest|Deck Test|-|Test conducted on the deck of an offshore platform to ensure safety and integrity.|-|IPTGlobal|Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|DeckTest|-|
|Diverter%20Test|~~Diverter Test~~|~~Diverter Test~~|~~-~~|~~DEPRECATED: Please use Code=&quot;DiverterTest&quot; with Name &quot;Diverter Test&quot; instead. Diverter Test~~|~~True~~|~~IPTGlobal~~|~~Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|~~-~~|
|DiverterTest|DiverterTest|Diverter Test|-|Test used on a diverter to ensure the diverter system is ready to perform its critical function of directing unwanted flow to a safe location, thereby protecting the rig and personnel.|-|IPTGlobal|Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|DiverterTest|-|
|Emergency%20System%20Test|~~Emergency System Test~~|~~Emergency System Test~~|~~-~~|~~DEPRECATED: Please use Code=&quot;EmergencySystemTest&quot; with Name &quot;Emergency System Test&quot; instead. Emergency System Test~~|~~True~~|~~IPTGlobal~~|~~Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|~~-~~|
|EmergencySystemTest|EmergencySystemTest|Emergency System Test|-|Test to ensure all safety and control systems are functioning correctly and can respond effectively in case of an emergency.|-|IPTGlobal|Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|EmergencySystemTest|-|
|FIT%20%2F%20LOT|~~FIT / LOT~~|~~FIT / LOT~~|~~-~~|~~DEPRECATED: These test types are associated with &quot;FormationIntegrityTestType&quot; and are not needed in this list. FIT / LOT~~|~~True~~|~~IPTGlobal~~|~~Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|~~-~~|
|FullOpeningSafetyValveTest|FullOpeningSafetyValveTest|Full Opening Safety Valve Test|-|Test to ensure that the full opening safety valve, also known as a T.I.W valve, can effectively seal and hold pressure from both directions.|-|IPTGlobal|Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|FullOpeningSafetyValveTest|-|
|Function%20Test|~~Function Test~~|~~Function Test~~|~~-~~|~~DEPRECATED: Please use Code=&quot;FunctionTest&quot; with Name &quot;Function Test&quot; instead. Function Test~~|~~True~~|~~IPTGlobal~~|~~Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|~~-~~|
|FunctionTest|FunctionTest|Function Test|-|Test to ensure components of a well are operating correctly and safely.|-|IPTGlobal|Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|FunctionTest|-|
|Injection%20Test|~~Injection Test~~|~~Injection Test~~|~~-~~|~~DEPRECATED: Please use Code=&quot;InjectionTest&quot; with Name &quot;Injection Test&quot; instead. Injection Test~~|~~True~~|~~IPTGlobal~~|~~Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|~~-~~|
|InjectionTest|InjectionTest|Injection Test|-|Test to ensure that the well can safely and effectively handle the injection of fluids without compromising its structural integrity or the surrounding environment.|-|IPTGlobal|Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|InjectionTest|-|
|InsideBlowoutPreventerTest|InsideBlowoutPreventerTest|Inside Blowout Preventer Test|-|Test to ensure that the inside blowout preventer can effectively prevent backflow and control well pressure during drilling operations.|-|IPTGlobal|Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|InsideBlowoutPreventerTest|-|
|InterventionRiserSystemTest|InterventionRiserSystemTest|Intervention Riser System Test|-|Test to ensure the integrity of a riser system used in subsea well interventions.|-|IPTGlobal|Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|InterventionRiserSystemTest|-|
|IRS%20%2F%20CWOR%20%2F%20WCP%20Test|~~IRS / CWOR / WCP Test~~|~~IRS / CWOR / WCP Test~~|~~-~~|~~DEPRECATED: This has been broken up into separate test subtypes. Please use Code &quot;InterventionRiserSystemTest&quot;, &quot;CompletionWorkOverRiserTest&quot;, or &quot;WellControlPackageTest&quot; and Name &quot;Intervention Riser System Test&quot;, &quot;Completion Work Over Riser Test&quot;, or &quot;Well Control Package Test&quot; instead. IRS / CWOR / WCP Test~~|~~True~~|~~IPTGlobal~~|~~Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|~~-~~|
|KellyHoseTest|KellyHoseTest|Kelly Hose Test|-|Test to ensure that the kelly hose can withstand the high pressures and harsh conditions encountered during drilling operations.|-|IPTGlobal|Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|KellyHoseTest|-|
|Line%20Test|~~Line Test~~|~~Line Test~~|~~-~~|~~DEPRECATED: Please use Code=&quot;LineTest&quot; with Name &quot;Line Test&quot; instead. Line Test~~|~~True~~|~~IPTGlobal~~|~~Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|~~-~~|
|LinerTest|LinerTest|Liner Test|-|Test to ensure the integrity of a liner, ensuring there are no significant leaks or weaknesses that could compromise well safety.|-|IPTGlobal|Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|LinerTest|-|
|LineTest|LineTest|Line Test|-|Test to ensure the integrity of the lines (pipes, tubing, etc.) used in the well. This test ensures that there are no leaks and that the lines can handle the expected pressures.|-|IPTGlobal|Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|LineTest|-|
|Lower%20Completions%20Test|~~Lower Completions Test~~|~~Lower Completions Test~~|~~-~~|~~DEPRECATED: Please use Code=&quot;LowerCompletionsTest&quot; with Name &quot;Lower Completions Test&quot; instead. Lower Completions Test~~|~~True~~|~~IPTGlobal~~|~~Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|~~-~~|
|LowerCompletionsTest|LowerCompletionsTest|Lower Completions Test|-|Test to ensure the integrity of lower completion components.|-|IPTGlobal|Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|LowerCompletionsTest|-|
|Lubricator%20Test|~~Lubricator Test~~|~~Lubricator Test~~|~~-~~|~~DEPRECATED: Please use Code=&quot;LubricatorTest&quot; with Name &quot;Lubricator Test&quot; instead. Lubricator Test~~|~~True~~|~~IPTGlobal~~|~~Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|~~-~~|
|LubricatorTest|LubricatorTest|Lubricator Test|-|Test to ensure the integrity of the lubricator system used in well operations, particularly during wireline or coiled tubing interventions.|-|IPTGlobal|Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|LubricatorTest|-|
|ManagedPressureDrillingManifoldTest|ManagedPressureDrillingManifoldTest|Managed Pressure Drilling Manifold Test|-|Test to ensure the integrity of the manifold system used to control the annular pressure profile during drilling operations.|-|IPTGlobal|Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|ManagedPressureDrillingManifoldTest|-|
|Manifold%20Test|~~Manifold Test~~|~~Manifold Test~~|~~-~~|~~DEPRECATED: Please use Code=&quot;ManifoldTest&quot; with Name &quot;Manifold Test&quot; instead. Manifold Test~~|~~True~~|~~IPTGlobal~~|~~Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|~~-~~|
|ManifoldTest|ManifoldTest|Manifold Test|-|Test to ensure the integrity of the manifold system, which is used to control the flow of fluids from multiple wells or to distribute injected fluids.|-|IPTGlobal|Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|ManifoldTest|-|
|Miscellaneous%20Test|~~Miscellaneous Test~~|~~Miscellaneous Test~~|~~-~~|~~DEPRECATED: Please use Code=&quot;MiscellaneousTest&quot; with Name &quot;Miscellaneous Test&quot; instead. Miscellaneous Test~~|~~True~~|~~IPTGlobal~~|~~Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|~~-~~|
|MiscellaneousTest|MiscellaneousTest|Miscellaneous Test|-|Miscellaneous test used to ensure well integrity.|-|IPTGlobal|Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|MiscellaneousTest|-|
|MPD%20Manifold%20Test|~~MPD Manifold Test~~|~~MPD Manifold Test~~|~~-~~|~~DEPRECATED: Please use Code=&quot;ManagedPressureDrillingManifoldTest&quot; with Name &quot;Managed Pressure Drilling Manifold Test&quot; instead. MPD Manifold Test~~|~~True~~|~~IPTGlobal~~|~~Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|~~-~~|
|Negative%20%2F%20Inflow%20Test|~~Negative / Inflow Test~~|~~Negative / Inflow Test~~|~~-~~|~~DEPRECATED: Please use Code=&quot;NegativeInflowTest&quot; with Name &quot;Negative Inflow Test&quot; instead. Negative / Inflow Test~~|~~True~~|~~IPTGlobal~~|~~Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|~~-~~|
|NegativeInflowTest|NegativeInflowTest|Negative Inflow Test|-|Test that checks for leaks in the well’s barriers by creating an underbalanced condition, where the pressure inside the well is lower than the formation pressure.|-|IPTGlobal|Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|NegativeInflowTest|-|
|Operator%20Test|~~Operator Test~~|~~Operator Test~~|~~-~~|~~DEPRECATED: Please use Code=&quot;OperatorTest&quot; with Name &quot;Operator Test&quot; instead. Operator Test~~|~~True~~|~~IPTGlobal~~|~~Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|~~-~~|
|OperatorTest|OperatorTest|Operator Test|-|Well integrity test conducted by an operator.|-|IPTGlobal|Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|OperatorTest|-|
|Packer%20%2F%20Hanger%20Test|~~Packer / Hanger Test~~|~~Packer / Hanger Test~~|~~-~~|~~DEPRECATED: Please use Code=&quot;PackerHangerTest&quot; with Name &quot;Packer Hanger Test&quot; instead. Packer / Hanger Test~~|~~True~~|~~IPTGlobal~~|~~Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|~~-~~|
|PackerHangerTest|PackerHangerTest|Packer Hanger Test|-|Test to ensure that a packer with a hanger is correctly set and can maintain a seal under expected well conditions.|-|IPTGlobal|Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|PackerHangerTest|-|
|Pilot%20Test|~~Pilot Test~~|~~Pilot Test~~|~~-~~|~~DEPRECATED: Please use Code=&quot;PilotTest&quot; with Name &quot;Pilot Test&quot; instead. Pilot Test~~|~~True~~|~~IPTGlobal~~|~~Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|~~-~~|
|PilotTest|PilotTest|Pilot Test|-|Preliminary test conducted to evaluate the effectiveness of well integrity measures before full-scale implementation.|-|IPTGlobal|Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|PilotTest|-|
|Plug%20Test|~~Plug Test~~|~~Plug Test~~|~~-~~|~~DEPRECATED: Please use Code=&quot;PlugTest&quot; with Name &quot;Plug Test&quot; instead. Plug Test~~|~~True~~|~~IPTGlobal~~|~~Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|~~-~~|
|PlugTest|PlugTest|Plug Test|-|Test to verify that a plug can effectively seal the wellbore and prevent fluid migration.|-|IPTGlobal|Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|PlugTest|-|
|Quick%20Test%20Sub|~~Quick Test Sub~~|~~Quick Test Sub~~|~~-~~|~~DEPRECATED: Please use Code=&quot;QuickTestSub&quot; with Name &quot;Quick Test Sub&quot; instead. Quick Test Sub~~|~~True~~|~~IPTGlobal~~|~~Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|~~-~~|
|QuickTestSub|QuickTestSub|Quick Test Sub|-|Quick test perfomed using a quick test sub.This test is particulary useful in saving time and eliminating the need to re-test the entire pressure control stack.|-|IPTGlobal|Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|QuickTestSub|-|
|Recommission%20BOP%20Component|~~Recommission BOP Component~~|~~Recommission BOP Component~~|~~-~~|~~DEPRECATED: Please use Code=&quot;RecommissionBlowoutPreventerComponentTest&quot; with Name &quot;Recommission Blowout Preventer Component Test&quot; instead. Recommission BOP Component~~|~~True~~|~~IPTGlobal~~|~~Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|~~-~~|
|RecommissionBlowoutPreventerComponentTest|RecommissionBlowoutPreventerComponentTest|Recommission Blowout Preventer Component Test|-|Test conducted on a recommissioned blowout preventer component, or a part of the blowout preventer system that has undergone inspection, maintenance, and testing to ensure it is fully functional and safe for use after a period of inactivity or following repairs.|-|IPTGlobal|Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|RecommissionBlowoutPreventerComponentTest|-|
|RemotelyOperatedVehicleVerificationTest|RemotelyOperatedVehicleVerificationTest|Remotely Operated Vehicle Verification Test|-|Test conducted to verify well integrity with a remotely operated vehicle.|-|IPTGlobal|Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|RemotelyOperatedVehicleVerificationTest|-|
|Rigid%20Conduit%20%2F%20Boost%20Line%20Test|~~Rigid Conduit / Boost Line Test~~|~~Rigid Conduit / Boost Line Test~~|~~-~~|~~DEPRECATED: This has been broken up into separate test subtypes. Please use Code &quot;RigidConduitTest&quot; or &quot;BoostLineTest&quot; with Name &quot;Rigid Conduit Test&quot; or &quot;Boost Line Test&quot; instead. Rigid Conduit / Boost Line Test~~|~~True~~|~~IPTGlobal~~|~~Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|~~-~~|
|Riser%20Test|~~Riser Test~~|~~Riser Test~~|~~-~~|~~DEPRECATED: Please use Code=&quot;RiserTest&quot; with Name &quot;Riser Test&quot; instead. Riser Test~~|~~True~~|~~IPTGlobal~~|~~Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|~~-~~|
|RiserTest|RiserTest|Riser Test|-|Test to ensure the integrity of a riser.|-|IPTGlobal|Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|RiserTest|-|
|ROV%20Verification%20Test|~~ROV Verification Test~~|~~ROV Verification Test~~|~~-~~|~~DEPRECATED: Please use Code=&quot;RemotelyOperatedVehicleVerificationTest&quot; with Name &quot;Remotely Operated Vehicle Verification Test &quot; instead. ROV Verification Test~~|~~True~~|~~IPTGlobal~~|~~Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|~~-~~|
|SCSSV%20Test|~~SCSSV Test~~|~~SCSSV Test~~|~~-~~|~~DEPRECATED: Please use Code=&quot;SurfaceControlledSubsurfaceSafetyValveTest&quot; with Name &quot;Surface ControlledSubsurface Safety Valve Test&quot; instead. SCSSV Test~~|~~True~~|~~IPTGlobal~~|~~Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|~~-~~|
|Shear%20Rams%20Test|~~Shear Rams Test~~|~~Shear Rams Test~~|~~-~~|~~DEPRECATED: Please use Code=&quot;ShearRamsTest&quot; with Name &quot;Shear Rams Test&quot; instead. Shear Rams Test~~|~~True~~|~~IPTGlobal~~|~~Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|~~-~~|
|ShearRamsTest|ShearRamsTest|Shear Rams Test|-|Test to ensure that the shear rams can effectively cut through the drill pipe and create a seal to prevent blowouts.|-|IPTGlobal|Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|ShearRamsTest|-|
|Shop%20Test|~~Shop Test~~|~~Shop Test~~|~~-~~|~~DEPRECATED: Please use Code=&quot;ShopTest&quot; with Name &quot;Shop Test&quot; instead. Shop Test~~|~~True~~|~~IPTGlobal~~|~~Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|~~-~~|
|ShopTest|ShopTest|Shop Test|-|Test to verify that components of a well are functioning correctly and can maintain integrity under operational conditions.|-|IPTGlobal|Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|ShopTest|-|
|Stump%20BOP%20Test|~~Stump BOP Test~~|~~Stump BOP Test~~|~~-~~|~~DEPRECATED: Please use Code=&quot;StumpBlowoutPreventerTest&quot; with Name &quot;Stump Blowout Preventer Test&quot; instead. Stump BOP Test~~|~~True~~|~~IPTGlobal~~|~~Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|~~-~~|
|StumpBlowoutPreventerTest|StumpBlowoutPreventerTest|Stump Blowout Preventer Test|-|Test to verify the functionality and integrity of the blowout preventer system in a controlled environment, ensuring it can effectively seal the wellbore and control well pressure. Conducted on surface before a blowout preventer is deployed subsea.|-|IPTGlobal|Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|StumpBlowoutPreventerTest|-|
|Subsea%20BOP%20Interval%20Test|~~Subsea BOP Interval Test~~|~~Subsea BOP Interval Test~~|~~-~~|~~DEPRECATED: Please use Code=&quot;SubseaBlowoutPreventerIntervalTest&quot; with Name &quot;Subsea Blowout Preventer interval Test&quot; instead. Subsea BOP Interval Test~~|~~True~~|~~IPTGlobal~~|~~Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|~~-~~|
|Subsea%20BOP%20Latch-up%20Test|~~Subsea BOP Latch-up Test~~|~~Subsea BOP Latch-up Test~~|~~-~~|~~DEPRECATED: Please use Code=&quot;SubseaBlowoutPreventerLatchUpTest&quot; with Name &quot;Subsea Blowout Preventer Latch-up Test&quot; instead. Subsea BOP Latch-up Test~~|~~True~~|~~IPTGlobal~~|~~Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|~~-~~|
|Subsea%20Tree%20Test|~~Subsea Tree Test~~|~~Subsea Tree Test~~|~~-~~|~~DEPRECATED: Please use Code=&quot;SubseaTreeTest&quot; with Name &quot;Subsea Tree Test&quot; instead. Subsea Tree Test~~|~~True~~|~~IPTGlobal~~|~~Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|~~-~~|
|SubseaBlowoutPreventerIntervalTest|SubseaBlowoutPreventerIntervalTest|Subsea Blowout Preventer Interval Test|-|Test to ensure integrity of a subsea blowout preventer conducted at a specified interval.|-|IPTGlobal|Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|SubseaBlowoutPreventerIntervalTest|-|
|SubseaBlowoutPreventerLatchUpTest|SubseaBlowoutPreventerLatchUpTest|Subsea Blowout Preventer Latch-up Test|-|Test to ensure that as subsea blowout preventer stack is correctly latched onto the wellhead, ensuring a secure and pressure-tight connection.|-|IPTGlobal|Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|SubseaBlowoutPreventerLatchUpTest|-|
|SubseaTreeTest|SubseaTreeTest|Subsea Tree Test|-|Test to ensure the integrity of a subsea tree.|-|IPTGlobal|Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|SubseaTreeTest|-|
|Surface%20BOP%20Latch-up%20Test|~~Surface BOP Latch-up Test~~|~~Surface BOP Latch-up Test~~|~~-~~|~~DEPRECATED: Please use Code=&quot;SurfaceBlowoutPreventerLatchUpTest&quot; with Name &quot;Surface Blowout Preventer Latch-up Test&quot; instead. Surface BOP Latch-up Test~~|~~True~~|~~IPTGlobal~~|~~Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|~~-~~|
|Surface%20BOP%20Test|~~Surface BOP Test~~|~~Surface BOP Test~~|~~-~~|~~DEPRECATED: Please use Code=&quot;SurfaceBlowoutPreventerTest&quot; with Name &quot;Surface Blowout Preventer Test&quot; instead. Surface BOP Test~~|~~True~~|~~IPTGlobal~~|~~Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|~~-~~|
|Surface%20PCE%20Test|~~Surface PCE Test~~|~~Surface PCE Test~~|~~-~~|~~DEPRECATED: Please use Code=&quot;Surface Pressure Control Equipment Test&quot; with Name &quot;SurfacePressureControlEquipmentTest&quot; instead. Surface PCE Test~~|~~True~~|~~IPTGlobal~~|~~Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|~~-~~|
|Surface%20Tree%20Test|~~Surface Tree Test~~|~~Surface Tree Test~~|~~-~~|~~DEPRECATED: Please use Code=&quot;SurfaceTreeTest&quot; with Name &quot;Surface Tree Test&quot; instead. Surface Tree Test~~|~~True~~|~~IPTGlobal~~|~~Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|~~-~~|
|SurfaceBlowoutPreventerLatchUpTest|SurfaceBlowoutPreventerLatchUpTest|Surface Blowout Preventer Latch-up Test|-|Test to ensure that as surface blowout preventer stack is correctly latched onto the wellhead, ensuring a secure and pressure-tight connection.|-|IPTGlobal|Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|SurfaceBlowoutPreventerLatchUpTest|-|
|SurfaceBlowoutPreventerTest|SurfaceBlowoutPreventerTest|Surface Blowout Preventer Test|-|Test to ensure the integrity of a surface blowout preventer.|-|IPTGlobal|Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|SurfaceBlowoutPreventerTest|-|
|SurfaceControlledSubsurfaceSafetyValveTest|SurfaceControlledSubsurfaceSafetyValveTest|Surface Controlled Subsurface Safety Valve Test|-|Test  to ensure the integrity of a surface controlled safety valve.|-|IPTGlobal|Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|SurfaceControlledSubsurfaceSafetyValveTest|-|
|SurfacePressureControlEquipmentTest|SurfacePressureControlEquipmentTest|Surface Pressure Control Equipment Test|-|Test to verify that surface pressure control equipment, such as blowout preventers (BOPs), valves, and manifolds, can handle the pressures they will encounter during operation.|-|IPTGlobal|Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|SurfacePressureControlEquipmentTest|-|
|SurfaceTreeTest|SurfaceTreeTest|Surface Tree Test|-|Test to ensure the integrity of a surface tree.|-|IPTGlobal|Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|SurfaceTreeTest|-|
|Termination%20Test|~~Termination Test~~|~~Termination Test~~|~~-~~|~~DEPRECATED: Please use Code=&quot;TerminationTest&quot; with Name &quot;Termination Test&quot; instead. Termination Test~~|~~True~~|~~IPTGlobal~~|~~Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|~~-~~|
|TerminationTest|TerminationTest|Termination Test|-|Test to verify  that the well is properly sealed and that all potential pathways for fluid migration are effectively blocked. Often referred to as well abandonment or decommissioning test.|-|IPTGlobal|Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|TerminationTest|-|
|Top%20Drive%20Test%20-%20TIWs%2C%20IBOPs%20%26%20Kelly%20Hose|~~Top Drive Test - TIWs, IBOPs &amp; Kelly Hose~~|~~Top Drive Test - TIWs, IBOPs &amp; Kelly Hose~~|~~-~~|~~DEPRECATED: This has been broken up into separate test subtypes. Please use Code &quot;FullOpeningSafetyValveTest&quot;, &quot;InsideBlowoutPreventer&quot;, or &quot;KellyHoseTest&quot; with Name &quot;Full Opening Safety Valve Test&quot;, &quot;Inside Blowout Preventer&quot;, or &quot;Kelly Hose Test&quot; instead. Top Drive Test - TIWs, IBOPs &amp; Kelly Hose~~|~~True~~|~~IPTGlobal~~|~~Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|~~-~~|
|Tubing%20%2F%20Tubing%20Hanger%20Test|~~Tubing / Tubing Hanger Test~~|~~Tubing / Tubing Hanger Test~~|~~-~~|~~DEPRECATED: This has been broken up into separate test subtypes. Please use Code &quot;Tubing&quot; or &quot;Tubing Hanger&quot; with  Name &quot;Tubing&quot; or &quot;Tubing Hanger&quot; instead. Tubing / Tubing Hanger Test~~|~~True~~|~~IPTGlobal~~|~~Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|~~-~~|
|TubingHangerTest|TubingHangerTest|Tubing Hanger Test|-|Test to ensure the integrity of a tubing hanger, ensuring it can support the weight of the tubing string and maintain a proper seal to prevent fluid migration.|-|IPTGlobal|Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|TubingHangerTest|-|
|TubingTest|TubingTest|Tubing Test|-|Test to ensure the integrity of tubing.|-|IPTGlobal|Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|TubingTest|Add|
|Upper%20Completions%20Test|~~Upper Completions Test~~|~~Upper Completions Test~~|~~-~~|~~DEPRECATED: Please use Code=&quot;UpperCompletionsTest&quot; with Name &quot;Upper Completions Test&quot; instead. Upper Completions Test~~|~~True~~|~~IPTGlobal~~|~~Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|~~-~~|
|UpperCompletionsTest|UpperCompletionsTest|Upper Completions Test|-|Test to verify that upper completion components, such as tubing, packers, and safety valves, are correctly installed and can maintain well integrity under operational conditions.|-|IPTGlobal|Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|UpperCompletionsTest|-|
|WellControlPackageTest|WellControlPackageTest|Well Control Package Test|-|Test to ensure the integrity of well control equipment.|-|IPTGlobal|Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|WellControlPackageTest|-|
|Wireline%20PCE%20Test|~~Wireline PCE Test~~|~~Wireline PCE Test~~|~~-~~|~~DEPRECATED: Please use Code=&quot;WirelinePressureControlEquipmentTest &quot; with Name &quot;Wireline Pressure Control Equipment Test&quot; instead. Wireline PCE Test~~|~~True~~|~~IPTGlobal~~|~~Workbook ReferenceValues/Published/TestSubType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|~~-~~|

**_This reference value type contains more than 100 entries and is therefore truncated. See the reference-values repository for the complete list._**


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# TestSubType.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Referred to by | [WellBarrierElementTest.1.0.0](../master-data/WellBarrierElementTest.1.0.0.md) | TestSubTypeID | one |  |
| Referred to by | [WellBarrierElementTest.1.1.0](../master-data/WellBarrierElementTest.1.1.0.md) | TestSubTypeID | one |  |
| Referred to by | [WellBarrierElementTest.1.2.0](../master-data/WellBarrierElementTest.1.2.0.md) | TestSubTypeID | one |  |
| Referred to by | [WellBarrierElementTest.1.3.0](../master-data/WellBarrierElementTest.1.3.0.md) | TestSubTypeID | one |  |

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# TestSubType.1.0.0 Usage (Untyped References)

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
_**Copyright 2022, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._