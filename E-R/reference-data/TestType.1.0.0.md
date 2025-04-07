<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# TestType [Status: Accepted]
Well Barrier Element test types
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--TestType:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M10, tag v0.13.0
* Governance Authorities: osdu
* Reference value type, governance model: FIXED
* Reference value workbook [TestType.1.xlsx](../../ReferenceValues/Published/TestType.1.xlsx)
* **Superseded by** &rarr; [`osdu:wks:reference-data--TestType:1.0.1`](TestType.1.0.1.md)
* **Migration Guide (M25.2)** [`osdu:wks:reference-data--TestType:1.0.0` &rarr; `osdu:wks:reference-data--TestType:1.0.1`](../../Guides/MigrationGuides/M25.2/reference-data--TestType.1.0.0.md)
* Link to &rarr; Proposal workbook [schema-TestType.1.0.0.xlsx](../../Proposals/reference-data/schema-TestType.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema TestType.1.0.0.json](../../Authoring/reference-data/TestType.1.0.0.json)
* Link to &rarr; [Generated Schema TestType.1.0.0.json](../../Generated/reference-data/TestType.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource TestType.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/reference-data/TestType.1.0.0.json)
* Link to &rarr; [Example Record TestType.1.0.0.json](../../Examples/reference-data/TestType.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams TestType


## Outgoing Relationships for TestType

<details><summary>Expand for Outgoing reference-data Relationships for included Fragments</summary>

| Outgoing reference-data Relationships for included Fragments |
|:----:|
| ![AbstractSystemProperties](../_diagrams/FragmentRelations/AbstractSystemProperties.1.0.0.png) |
| ![AbstractCommonResources](../_diagrams/FragmentRelations/AbstractCommonResources.1.0.0.png) |
| ![AbstractReferenceType](../_diagrams/FragmentRelations/AbstractReferenceType.1.0.0.png) |

</details>

![TestType](../_diagrams/reference-data/TestType.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## TestType Referenced by other Entities

![TestType](../_diagrams/reference-data/TestType.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# TestType Properties

## 1. Table of TestType System Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:reference-data\-\-TestType:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--TestType:f54fc0d0-cadb-52bc-86fe-5a2a0c5fee37|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--TestType:1.0.0|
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


## 2. Table of TestType Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.0](../abstract/AbstractCommonResources.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 3. Table of TestType Data Properties, Section AbstractReferenceType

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


## 4. Table of TestType Data Properties, Section IndividualProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 5. Table of TestType Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Reference Values for TestType

* **Note:** The example records refer to a newer schema version `osdu:wks:reference-data--TestType:1.0.1`.
* Status: Published
* Governance: OPEN
* The table below shows all 41 values in the reference-values repository's manifest.
* Link to the full reference value manifest for &rarr; [TestType](../../ReferenceValues/Manifests/reference-data/OPEN/TestType.1.json).
* Link to the reference value workbook for &rarr; [TestType.1.xlsx](../../ReferenceValues/Published/TestType.1.xlsx).

|`id` with prefix `namespace:reference-data--TestType:`|Code|Name|NameAlias|Description|InactiveIndicator|AttributionAuthority|Source|CommitDate|ID|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|Annulus%20Access%20Valve|~~Annulus Access Valve~~|~~Annulus Access Valve~~|~~-~~|~~DEPRECATED: Please use Code=&quot;AnnulusAccessValveTest&quot; with Name &quot;Annulus Access Valve Test&quot; instead. Annulus Access Valve~~|~~True~~|~~Shell~~|~~Workbook ReferenceValues/Published/TestType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|
|AnnulusAccessValveTest|AnnulusAccessValveTest|Annulus Access Valve Test|-|Test to verify that the annulus access valve can effectively seal and control pressure within the annulus, preventing fluid migration and maintaining well integrity.|-|Shell|Workbook ReferenceValues/Published/TestType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|AnnulusAccessValveTest|
|AnnulusTest|AnnulusTest|Annulus Test|-|Test that checks annular space between different casing strings to detect any leaks or pressure anomalies that could compromise the well’s structural integrity. The primary goal is to ensure that the well’s barriers are intact and there is no communication between different zones that could lead to uncontrolled fluid migration.|-|Shell|Workbook ReferenceValues/Published/TestType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|AnnulusTest|
|Annulus|~~Annulus~~|~~Annulus~~|~~-~~|~~DEPRECATED: Please use Code=&quot;AnnulusTest&quot; with Name &quot;Annulus Test&quot; instead. Annulus~~|~~True~~|~~Shell~~|~~Workbook ReferenceValues/Published/TestType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|
|BlowoutPreventerStumpTest|BlowoutPreventerStumpTest|Blowout Preventer Stump Test|-|Test to verify the functionality and integrity of the blowout preventer system in a controlled environment, ensuring it can effectively seal the wellbore and control well pressure. Conducted on surface before a blowout preventer is deployed subsea.|-|IPTGlobal|Workbook ReferenceValues/Published/TestType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|BlowoutPreventerStumpTest|
|BlowoutPreventerSubSeaTest|BlowoutPreventerSubSeaTest|Blowout Preventer SubSea Test|-|Test to verify a subsea blowout preventer can effectively seal the wellbore and control well pressure under operational conditions after it is installed on the sea floor.|-|IPTGlobal|Workbook ReferenceValues/Published/TestType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|BlowoutPreventerSubSeaTest|
|BOP%20-%20Stump|~~BOP - Stump~~|~~BOP - Stump~~|~~-~~|~~DEPRECATED: Please use Code=&quot;BlowoutPreventerStumpTest&quot; with Name &quot;Blowout Preventer Stump Test&quot; instead. BOP (Stump)~~|~~True~~|~~IPTGlobal~~|~~Workbook ReferenceValues/Published/TestType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|
|BOP%20-%20SubSea|~~BOP - SubSea~~|~~BOP - SubSea~~|~~-~~|~~DEPRECATED: Please use Code=&quot;BlowoutPreventerSubSeaTest&quot; with Name &quot;Blowout Preventer SubSea Test&quot; instead. BOP (SubSea)~~|~~True~~|~~IPTGlobal~~|~~Workbook ReferenceValues/Published/TestType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|
|CasingTest|CasingTest|Casing Test|-|Test to ensure the integrity of a well casing, ensuring there are no significant leaks or weaknesses that could compromise well safety.|-|IPTGlobal|Workbook ReferenceValues/Published/TestType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|CasingTest|
|Casing|~~Casing~~|~~Casing~~|~~-~~|~~DEPRECATED: Please use Code=&quot;CasingTest&quot; with Name &quot;Casing Test&quot; instead. Casing~~|~~True~~|~~IPTGlobal~~|~~Workbook ReferenceValues/Published/TestType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|
|CavityTest|CavityTest|Cavity Test|-|Test conducted to verify integrity of well components in areas where fluids can accumulate and be pressurized.|-|Shell|Workbook ReferenceValues/Published/TestType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|CavityTest|
|Coil%20Tubing|~~Coil Tubing~~|~~Coil Tubing~~|~~-~~|~~DEPRECATED: Please use Code=&quot;CoilTubingTest&quot; with Name &quot;Coil Tubing Test&quot; instead. Coil Tubing~~|~~True~~|~~IPTGlobal~~|~~Workbook ReferenceValues/Published/TestType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|
|CoilTubingTest|CoilTubingTest|Coil Tubing Test|-|Test to verify that coiled tubing can with stand the pressures and mechanical stresses it will encounter during operations.|-|IPTGlobal|Workbook ReferenceValues/Published/TestType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|CoilTubingTest|
|CompletionTest|CompletionTest|Completion Test|-|Test to ensure the integrity of a well completion.|-|IPTGlobal|Workbook ReferenceValues/Published/TestType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|CompletionTest|
|Completion|~~Completion~~|~~Completion~~|~~-~~|~~DEPRECATED: Please use Code=&quot;CompletionTest&quot; with Name &quot;Completion Test&quot; instead. Completion~~|~~True~~|~~IPTGlobal~~|~~Workbook ReferenceValues/Published/TestType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|
|Control%20Line|~~Control Line~~|~~Control Line~~|~~-~~|~~DEPRECATED: Please use Code=&quot;ControlLineTest&quot; with Name &quot;Control Line Test&quot; instead. Control Line~~|~~True~~|~~Shell~~|~~Workbook ReferenceValues/Published/TestType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|
|ControlLineTest|ControlLineTest|Control Line Test|-|Test to verify that the control lines can withstand operational pressures and maintain their integrity without leaks.|-|Shell|Workbook ReferenceValues/Published/TestType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|ControlLineTest|
|DeckTest|DeckTest|Deck Test|-|Test conducted on the deck of an offshore platform to ensure safety and integrity.|-|IPTGlobal|Workbook ReferenceValues/Published/TestType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|DeckTest|
|Deck|~~Deck~~|~~Deck~~|~~-~~|~~DEPRECATED: Please use Code=&quot;DeckTest&quot; with Name &quot;Deck Test&quot; instead. Deck~~|~~True~~|~~IPTGlobal~~|~~Workbook ReferenceValues/Published/TestType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|
|Fluid%20Isolation%20Valve|~~Fluid Isolation Valve~~|~~Fluid Isolation Valve~~|~~-~~|~~DEPRECATED: Please use Code=&quot;FluidIsolationValveTest&quot; with Name &quot;Fluid Isolation Valve Test&quot; instead. Fluid Isolation Valve~~|~~True~~|~~Shell~~|~~Workbook ReferenceValues/Published/TestType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|
|FluidIsolationValveTest|FluidIsolationValveTest|Fluid Isolation Valve Test|-|Test to verify that the fluid isolation valve can effectively seal and control the flow of fluids, preventing leaks and maintaining system integrity.|-|Shell|Workbook ReferenceValues/Published/TestType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|FluidIsolationValveTest|
|FunctionTest|FunctionTest|Function Test|-|Test to verify components of a well are operating correctly and safely.|-|IPTGlobal|Workbook ReferenceValues/Published/TestType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|FunctionTest|
|Function|~~Function~~|~~Function~~|~~-~~|~~DEPRECATED: Please use Code=&quot;FunctionTest&quot; with Name &quot;Function Test&quot; instead. Function~~|~~True~~|~~IPTGlobal~~|~~Workbook ReferenceValues/Published/TestType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|
|InflowTest|InflowTest|Inflow Test|-|Test to check for any leaks or communication between the wellbore and the formation. This helps ensure that the well’s barriers, such as casing, cement, and plugs, are intact and can prevent unwanted fluid migration.|-|IPTGlobal|Workbook ReferenceValues/Published/TestType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|InflowTest|
|Inflow|~~Inflow~~|~~Inflow~~|~~-~~|~~DEPRECATED: Please use Code=&quot;InflowTest&quot; with Name &quot;Inflow Test&quot; instead. Inflow~~|~~True~~|~~IPTGlobal~~|~~Workbook ReferenceValues/Published/TestType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|
|Liner%20Top|~~Liner Top~~|~~Liner Top~~|~~-~~|~~DEPRECATED: Please use Code=&quot;LinerTopTest&quot; with Name &quot;Liner Top Test&quot; instead. Liner Top~~|~~True~~|~~Shell~~|~~Workbook ReferenceValues/Published/TestType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|
|LinerTopTest|LinerTopTest|Liner Top Test|-|Test to ensure that the liner top is properly sealed and can withstand the pressures and mechanical stresses it will encounter during well operations.|-|Shell|Workbook ReferenceValues/Published/TestType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|LinerTopTest|
|Lower%20Completions%20Packer|~~Lower Completions Packer~~|~~Lower Completions Packer~~|~~-~~|~~DEPRECATED: Please use Code=&quot;LowerCompletionsPackerTest&quot; with Name &quot;Lower Completions PackerTest&quot; instead. Lower Completions Packer~~|~~True~~|~~Shell~~|~~Workbook ReferenceValues/Published/TestType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|
|LowerCompletionsPackerTest|LowerCompletionsPackerTest|Lower Completions Packer Test|-|Test to verify that a lower packer can effectively isolate different zones within the wellbore, maintaining well integrity and preventing fluid migration.|-|Shell|Workbook ReferenceValues/Published/TestType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|LowerCompletionsPackerTest|
|Pressure%20Record|~~Pressure Record~~|~~Pressure Record~~|~~-~~|~~DEPRECATED: Please use Code=&quot;PressureRecordTest&quot; with Name &quot;Pressure Record Test&quot; instead. Pressure Record~~|~~True~~|~~IPTGlobal~~|~~Workbook ReferenceValues/Published/TestType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|
|PressureRecordTest|PressureRecordTest|Pressure Record Test|-|Test to ensure that the well can withstand the pressures it will encounter during its lifecycle. The primary goal is to verify the integrity of the well’s barriers, such as casing and cement, to prevent any leaks or uncontrolled fluid flow.|-|IPTGlobal|Workbook ReferenceValues/Published/TestType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|PressureRecordTest|
|Production%20Tubing|~~Production Tubing~~|~~Production Tubing~~|~~-~~|~~DEPRECATED: Please use Code=&quot;ProductionTubingTest&quot; with Name &quot;Production Tubing Test&quot; instead. Production Tubing~~|~~True~~|~~Shell~~|~~Workbook ReferenceValues/Published/TestType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|
|ProductionTubingTest|ProductionTubingTest|Production Tubing Test|-|Test to verity the integrity of production tubing, ensuring it can safely transport fluids from the reservoir to the surface without leaks or failures.|-|Shell|Workbook ReferenceValues/Published/TestType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|ProductionTubingTest|
|Tubing%20Hanger|~~Tubing Hanger~~|~~Tubing Hanger~~|~~-~~|~~DEPRECATED: Please use Code=&quot;TubingHangerTest&quot; with Name &quot;Tubing Hanger Test&quot; instead. Tubing Hanger~~|~~True~~|~~Shell~~|~~Workbook ReferenceValues/Published/TestType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|
|TubingHangerTest|TubingHangerTest|Tubing Hanger Test|-|Test to verify a tubing hanger can support the weight of the tubing string and maintain a proper seal to prevent fluid migration.|-|Shell|Workbook ReferenceValues/Published/TestType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|TubingHangerTest|
|Upper%20Completions%20Packer|~~Upper Completions Packer~~|~~Upper Completions Packer~~|~~-~~|~~DEPRECATED: Please use Code=&quot;UpperCompletionsPackerTest&quot; with Name &quot;Upper Completions Packer Test&quot; instead. Upper Completions Packer~~|~~True~~|~~Shell~~|~~Workbook ReferenceValues/Published/TestType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|
|UpperCompletionsPackerTest|UpperCompletionsPackerTest|Upper Completions Packer Test|-|Test to verify that an upper packer can effectively isolate different zones within the wellbore, maintaining well integrity and preventing fluid migration.|-|Shell|Workbook ReferenceValues/Published/TestType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|UpperCompletionsPackerTest|
|UserDefinedTest|UserDefinedTest|User Defined Test|-|A user defined test.|-|Shell|Workbook ReferenceValues/Published/TestType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|UserDefinedTest|
|VoidTest|VoidTest|Void Test|-|Test to identify and assess voids or gaps in the cement or other barriers.|-|Shell|Workbook ReferenceValues/Published/TestType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|VoidTest|
|Wellbore%20Component|~~Wellbore Component~~|~~Wellbore Component~~|~~-~~|~~DEPRECATED: Please use Code=&quot;WellboreComponentTest&quot; with Name &quot;Wellbore Component Test&quot; instead.Wellbore Component~~|~~True~~|~~IPTGlobal~~|~~Workbook ReferenceValues/Published/TestType.1.xlsx; commit SHA 9bb91209.~~|~~2024-10-24T15:32:09+00:00~~|~~-~~|
|WellboreComponentTest|WellboreComponentTest|Wellbore Component Test|-|Test to verify that wellbore components, such as casing, tubing, and wellhead equipment, can withstand operational pressures and mechanical stresses.|-|IPTGlobal|Workbook ReferenceValues/Published/TestType.1.xlsx; commit SHA 9bb91209.|2024-10-24T15:32:09+00:00|WellboreComponentTest|


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# TestType.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Referred to by | [WellBarrierElementTest.1.0.0](../master-data/WellBarrierElementTest.1.0.0.md) | TestTypeID | one |  |
| Referred to by | [WellBarrierElementTest.1.1.0](../master-data/WellBarrierElementTest.1.1.0.md) | TestTypeID | one |  |
| Referred to by | [WellBarrierElementTest.1.2.0](../master-data/WellBarrierElementTest.1.2.0.md) | TestTypeID | one |  |
| Referred to by | [WellBarrierElementTest.1.3.0](../master-data/WellBarrierElementTest.1.3.0.md) | TestTypeID | one |  |

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# TestType.1.0.0 Usage (Untyped References)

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