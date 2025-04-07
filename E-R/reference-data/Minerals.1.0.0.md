<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# Minerals [Status: Accepted]
Names of minerals identified via mineralogy analysis of rock.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--Minerals:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M25.4, tag v0.28.4
* Governance Authorities: OSDU
* Reference value type, governance model: OPEN
* Reference value workbook [Minerals.1.xlsx](../../ReferenceValues/Published/Minerals.1.xlsx)
* Link to &rarr; Proposal workbook [schema-Minerals.1.0.0.xlsx](../../Proposals/reference-data/schema-Minerals.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema Minerals.1.0.0.json](../../Authoring/reference-data/Minerals.1.0.0.json)
* Link to &rarr; [Generated Schema Minerals.1.0.0.json](../../Generated/reference-data/Minerals.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource Minerals.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/reference-data/Minerals.1.0.0.json)
* Link to &rarr; [Example Record Minerals.1.0.0.json](../../Examples/reference-data/Minerals.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams Minerals


## Outgoing Relationships for Minerals

<details><summary>Expand for Outgoing reference-data Relationships for included Fragments</summary>

| Outgoing reference-data Relationships for included Fragments |
|:----:|
| ![AbstractSystemProperties](../_diagrams/FragmentRelations/AbstractSystemProperties.1.0.0.png) |
| ![AbstractCommonResources](../_diagrams/FragmentRelations/AbstractCommonResources.1.0.1.png) |
| ![AbstractReferenceType](../_diagrams/FragmentRelations/AbstractReferenceType.1.0.0.png) |

</details>

![Minerals](../_diagrams/reference-data/Minerals.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Minerals Referenced by other Entities

![Minerals](../_diagrams/reference-data/Minerals.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Minerals Properties

## 1. Table of Minerals System Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:reference-data\-\-Minerals:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--Minerals:5146107f-b411-56bd-b198-dbcf6dedcb8b|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--Minerals:1.0.0|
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


## 2. Table of Minerals Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.1](../abstract/AbstractCommonResources.1.0.1.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 3. Table of Minerals Data Properties, Section AbstractReferenceType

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


## 4. Table of Minerals Data Properties, Section IndividualProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 5. Table of Minerals Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Reference Values for Minerals

* Status: Published
* Governance: OPEN
* The table below **is truncated** and shows only 100 of total 493 values in the reference-values repository's manifest.
* Link to the full reference value manifest for &rarr; [Minerals](../../ReferenceValues/Manifests/reference-data/OPEN/Minerals.1.json).
* Link to the reference value workbook for &rarr; [Minerals.1.xlsx](../../ReferenceValues/Published/Minerals.1.xlsx).

|`id` with prefix `namespace:reference-data--Minerals:`|Code|Name|NameAlias|Description|ID|AttributionPublication|Source|CommitDate|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|Actinolite|Actinolite|Actinolite|-|A green, needle-like amphibole mineral found in metamorphic rocks. It is a member of the hornblende group and forms through metamorphism of magnesium-rich rocks.|Actinolite|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Adularia|Adularia|Adularia|-|A variety of orthoclase feldspar that is typically colorless to white and found in low-temperature hydrothermal veins.|Adularia|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Aegirine|Aegirine|Aegirine|-|A dark green pyroxene mineral rich in sodium and iron, commonly found in alkaline igneous rocks.|Aegirine|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Akermanite|Akermanite|Åkermanite|-|A melilite mineral composed of calcium, magnesium, and silicate, found in metamorphosed limestones and in skarns.|Akermanite|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Albite|Albite|Albite|-|A plagioclase feldspar mineral, typically white or colorless, found in igneous and metamorphic rocks. It is one end member of the plagioclase series.|Albite|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Alite|Alite|Alite|-|A calcium silicate mineral found in Portland cement; it is responsible for the early strength gain in concrete.|Alite|-|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Alkalifeldspar|Alkalifeldspar|Alkali Feldspar|-|A group of feldspar minerals that include orthoclase, microcline, and sanidine, characterized by the presence of potassium and sodium.|Alkalifeldspar|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Allanite|Allanite|Allanite|-|A complex calcium iron aluminum silicate mineral that often contains rare earth elements, found in granitic pegmatites and metamorphosed iron-rich sediments.|Allanite|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Almandine|Almandine|Almandine|-|A type of garnet that is typically red to reddish-brown, found in metamorphic rocks and commonly used as a gemstone.|Almandine|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Aluminosilicate|Aluminosilicate|Aluminosilicate (Alsio5 Polymorphs)|-|Includes minerals such as andalusite, kyanite, and sillimanite, which are polymorphs with the same chemical formula but different crystal structures.|Aluminosilicate|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Alunite|Alunite|Alunite|-|A sulfate mineral found in the oxidized zones of sulfide deposits, often associated with the weathering of feldspars and other potassium-rich minerals.|Alunite|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Alunogen|Alunogen|Alunogen|-|An aluminum sulfate mineral that forms as a white fibrous mass in the oxidation zones of sulfide deposits.|Alunogen|-|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Amakinite|Amakinite|Amakinite|-|A rare hydroxide mineral consisting of iron and magnesium, typically found in serpentine deposits.|Amakinite|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Amesite|Amesite|Amesite|-|A magnesium aluminum silicate mineral, part of the serpentine group, found in metamorphic rocks and altered ultramafic rocks.|Amesite|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Amphibole|Amphibole|Amphibole|-|A group of inosilicate minerals forming prism or needle-like crystals, including minerals like hornblende, found in both igneous and metamorphic rocks.|Amphibole|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Analcime|Analcime|Analcime|-|A tectosilicate mineral, part of the zeolite group, often found in basaltic rocks as a secondary mineral.|Analcime|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Anatase|Anatase|Anatase|-|A polymorph of titanium dioxide, appearing as a blue to black or brown mineral, often found in metamorphic rocks and as an alteration product in granites.|Anatase|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Andalusite|Andalusite|Andalusite|-|An aluminosilicate mineral that is a polymorph of AlSiO5, found in medium-grade metamorphic rocks, known for its cross-shaped inclusions of carbon.|Andalusite|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Andesine|Andesine|Andesine|-|A plagioclase feldspar mineral, intermediate in composition between albite and anorthite, commonly found in intermediate igneous rocks like andesite.|Andesine|-|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Andradite|Andradite|Andradite|-|A calcium iron silicate, one of the species of the garnet group, known for its gem varieties such as topazolite and demantoid.|Andradite|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Anglesite|Anglesite|Anglesite|-|A lead sulfate mineral that forms from the oxidation of galena, found in the oxidized zones of lead ore deposits.|Anglesite|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Anhydrite|Anhydrite|Anhydrite|-|An anhydrous calcium sulfate mineral, similar to gypsum but lacking water; it forms in evaporite deposits from the dehydration of gypsum.|Anhydrite|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Ankerite|Ankerite|Ankerite|-|A carbonate mineral that is part of the dolomite group but contains iron in addition to magnesium, found in sedimentary rocks and hydrothermal veins.|Ankerite|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Annite|Annite|Annite|-|A dark mica, iron-rich member of the biotite group, found in igneous and metamorphic rocks.|Annite|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Anorthite|Anorthite|Anorthite|-|A calcium-rich plagioclase feldspar mineral, found in igneous rocks like basalt and gabbro, as well as in some metamorphic rocks.|Anorthite|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Anorthoclase|Anorthoclase|Anorthoclase|-|An alkali feldspar mineral that is intermediate between albite and orthoclase, found in volcanic rocks.|Anorthoclase|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Anthophyllite|Anthophyllite|Anthophyllite|-|An amphibole mineral, magnesium iron silicate, found in metamorphosed ultramafic rocks and associated with asbestos deposits.|Anthophyllite|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Antigorite|Antigorite|Antigorite|-|A mineral of the serpentine group, known for its platy or lamellar habit, found in metamorphosed ultramafic rocks.|Antigorite|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Antimonylead|Antimonylead|Antimony Lead|-|Often found as a minor component in lead-antimony ores, used in the production of lead-antimony alloys.|Antimonylead|-|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Apatite|Apatite|Apatite|-|A group of phosphate minerals, widely distributed in all rock types, important for its phosphorus content and used as a gemstone.|Apatite|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Apophyllite|Apophyllite|Apophyllite|-|A group of phyllosilicate minerals, typically found in volcanic rocks and known for their well-formed crystals and high water content.|Apophyllite|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Aragonite|Aragonite|Aragonite|-|A carbonate mineral, one of the two common, naturally occurring polymorphs of calcium carbonate, CaCO3 (the other being calcite). It is formed by biological and physical processes, including precipitation from marine and freshwater environments.|Aragonite|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Arfvedsonite|Arfvedsonite|Arfvedsonite|-|A dark amphibole mineral, rich in sodium and iron, found in nepheline syenites and other alkaline igneous rocks.|Arfvedsonite|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Armalcolite|Armalcolite|Armalcolite|-|A titanium-rich mineral, named after astronauts Armstrong, Aldrin, and Collins; found in lunar basalts and some terrestrial mafic igneous rocks.|Armalcolite|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Arsenopyrite|Arsenopyrite|Arsenopyrite|-|A silver-white to steel-gray metallic sulfide mineral, the most common ore mineral of arsenic, found in high-temperature hydrothermal veins.|Arsenopyrite|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Atacamite|Atacamite|Atacamite|-|A copper chloride hydroxide mineral, formed in arid climates or in rapidly oxidizing copper sulfide deposits.|Atacamite|-|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Augite|Augite|Augite|-|A common pyroxene mineral, found in igneous rocks such as basalt and gabbro, as well as in some metamorphic rocks.|Augite|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Awaruite|Awaruite|Awaruite|-|A naturally occurring nickel-iron alloy, found in river placers and ultramafic rocks.|Awaruite|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Axinite|Axinite|Axinite|-|A group of brown to violet borosilicate minerals, found in metamorphic rocks and pegmatites.|Axinite|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Azurite|Azurite|Azurite|-|A blue copper carbonate mineral, often found in the oxidized zones of copper ore deposits, used historically as a blue pigment.|Azurite|-|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|B%C3%B6hmite|Böhmite|Böhmite|-|An aluminum oxide hydroxide mineral, found in bauxite deposits, a principal ore of aluminum.|Böhmite|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Babingtonite|Babingtonite|Babingtonite|-|A rare calcium iron silicate mineral, found in granite pegmatites and basaltic rocks.|Babingtonite|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Baddeleyite|Baddeleyite|Baddeleyite|-|A zirconium oxide mineral, found in mafic igneous rocks and used in radiometric dating.|Baddeleyite|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Barite|Barite|Barite|-|A barium sulfate mineral, commonly found in hydrothermal veins and as a gangue mineral in lead-zinc deposits.|Barite|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Barroisite|Barroisite|Barroisite|-|A member of the amphibole group, similar to hornblende, found in metamorphosed mafic rocks.|Barroisite|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Bassanite|Bassanite|Bassanite|-|A calcium sulfate mineral, essentially half-water gypsum, found in arid soils and desert deposits.|Bassanite|-|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Beidellite|Beidellite|Beidellite|-|A type of smectite clay mineral, similar to montmorillonite, found in soils and sedimentary rocks.|Beidellite|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Berthierine|Berthierine|Berthierine|-|An iron-rich chlorite mineral, found in banded iron formations and iron-rich sedimentary rocks.|Berthierine|-|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Beryl|Beryl|Beryl|-|A beryllium aluminum silicate mineral, known for gem varieties such as emerald and aquamarine, found in granitic pegmatites.|Beryl|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Bindheimite|Bindheimite|Bindheimite|-|A lead antimonate mineral, typically found in the oxidized zones of lead-antimony deposits.|Bindheimite|-|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Biosilica|Biosilica|Biosilica|-|Biosilica refers to biogenic silica, which is silica produced by organisms. It is found in the structures of various plants and animals, such as diatoms, sponges, and some higher plants. Biosilica is used in studies related to biomineralization and has applications in biomaterials science due to its unique properties and structures.|Biosilica|-|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Biotite|Biotite|Biotite|-|A common phyllosilicate mineral within the mica group, rich in iron and magnesium, found in igneous and metamorphic rocks.|Biotite|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Bischofite|Bischofite|Bischofite|-|A hydrous magnesium chloride mineral, found in evaporite deposits and as a brine in salt wells.|Bischofite|-|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Bixbyite|Bixbyite|Bixbyite|-|A manganese iron oxide mineral, found in volcanic rocks and pegmatites.|Bixbyite|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Bloedite|Bloedite|Bloedite|-|A sulfate mineral of sodium and magnesium, found in saline lake deposits and evaporites.|Bloedite|-|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Bornite|Bornite|Bornite|-|A copper iron sulfide mineral, known for its iridescent tarnish, found in hydrothermal veins and contact metamorphic zones.|Bornite|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Brochantite|Brochantite|Brochantite|-|A green copper sulfate mineral, found in the oxidized zones of copper deposits.|Brochantite|-|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Brookite|Brookite|Brookite|-|A polymorph of titanium dioxide, found in alpine veins and metamorphosed limestone.|Brookite|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Brownmillerite|Brownmillerite|Brownmillerite|-|A calcium iron aluminum oxide mineral, found in cement clinker and some metamorphosed iron-rich sediments.|Brownmillerite|-|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Brucite|Brucite|Brucite|-|A magnesium hydroxide mineral, found in ultramafic rocks and as an alteration product of periclase in marble.|Brucite|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Buchwaldite|Buchwaldite|Buchwaldite|-|A rare sodium calcium phosphate mineral, found in iron meteorites.|Buchwaldite|-|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Bustamite|Bustamite|Bustamite|-|A calcium manganese silicate mineral, found in metamorphosed manganese-rich deposits.|Bustamite|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Butlerite|Butlerite|Butlerite|-|A hydrous iron sulfate mineral, found in oxidized zones of sulfide ore deposits.|Butlerite|-|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Bytownite|Bytownite|Bytownite|-|A plagioclase feldspar mineral, more calcium-rich than anorthite, found in mafic igneous rocks.|Bytownite|-|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Calcicplagioclase|Calcicplagioclase|Calcic Plagioclase|-|A series of minerals within the plagioclase feldspar solid solution series, ranging from albite to anorthite, found in igneous rocks.|Calcicplagioclase|-|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Calcite|Calcite|Calcite|-|A carbonate mineral and the most stable polymorph of calcium carbonate (CaCO3), found in a variety of geological environments.|Calcite|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Calciummagnesium-Richsiderite|Calciummagnesium-Richsiderite|Calcium Magnesium-Rich Siderite|-|A carbonate mineral, a magnesium-rich variety of siderite, found in sedimentary iron deposits.|Calciummagnesium-Richsiderite|-|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Cancrinite|Cancrinite|Cancrinite|-|A complex carbonate and silicate of sodium, calcium, and aluminum, found in alkaline igneous rocks.|Cancrinite|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Cannilloite|Cannilloite|Cannilloite|-|A rare gypsum-like mineral, found in oxidized copper deposits.|Cannilloite|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Carbonatemineral|Carbonatemineral|Carbonate Mineral|-|A group of minerals composed primarily of carbonate ions in combination with calcium, magnesium, iron, or other metals, found in sedimentary rocks.|Carbonatemineral|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Carbon|Carbon|Carbon|-|Elemental mineral, found in various forms including diamond and graphite, essential for life.|Carbon|-|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Carnallite|Carnallite|Carnallite|-|A potassium magnesium chloride mineral, found in evaporite deposits, used as a source of potassium in fertilizers.|Carnallite|-|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Carpholite|Carpholite|Carpholite|-|A manganese silicate mineral, found in metamorphosed manganese-rich sediments.|Carpholite|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Carrollite|Carrollite|Carrollite|-|A copper cobalt sulfide mineral, found in hydrothermal copper-cobalt deposits.|Carrollite|-|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Cassiterite|Cassiterite|Cassiterite|-|A tin oxide mineral, the primary ore of tin, found in hydrothermal veins and pegmatites.|Cassiterite|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Celadonite|Celadonite|Celadonite|-|A green mica mineral, found in altered volcanic rocks and as a pigment in artistic paints.|Celadonite|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Celestine|Celestine|Celestine|-|A strontium sulfate mineral, found in sedimentary rocks and used in the production of strontium compounds.|Celestine|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Celsian|Celsian|Celsian|-|A barium feldspar mineral, found in high-temperature metamorphic rocks and granites.|Celsian|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Cerussite|Cerussite|Cerussite|-|A lead carbonate mineral, found in the oxidized zones of lead ore deposits, often associated with galena.|Cerussite|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Chabazite|Chabazite|Chabazite|-|A tectosilicate mineral of the zeolite group, found in basaltic rocks and used in water softeners and molecular sieves.|Chabazite|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Chalcanthite|Chalcanthite|Chalcanthite|-|A water-soluble blue copper sulfate mineral, often found in the oxidized zones of copper deposits and used historically for copper extraction.|Chalcanthite|-|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Chalcocite|Chalcocite|Chalcocite|-|A dark gray copper sulfide mineral, found in hydrothermal veins and as a primary mineral in hypogene ore deposits.|Chalcocite|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Chalcopyrite|Chalcopyrite|Chalcopyrite|-|A brassy yellow copper iron sulfide mineral, the most common copper ore, found in various geological environments.|Chalcopyrite|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Chamosite|Chamosite|Chamosite|-|An iron-rich chlorite mineral, found in iron ore deposits and as a metamorphic alteration product of iron-rich minerals.|Chamosite|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Chert|Chert|Chert|-|A hard, fine-grained sedimentary rock composed of microcrystalline or cryptocrystalline silica, often found in limestone and dolomite.|Chert|-|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Chesterite|Chesterite|Chesterite|-|A member of the amphibole group, similar to cummingtonite, found in high-grade metamorphic rocks.|Chesterite|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Chlinochlore|Chlinochlore|Chlinochlore|-|A chlorite mineral, typically green, found in low-grade metamorphic rocks and as an alteration product in igneous rocks.|Chlinochlore|-|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Chlorapatite|Chlorapatite|Chlorapatite|-|A chlorinated calcium phosphate mineral, found in igneous rocks and pegmatites, similar to fluorapatite but with chlorine.|Chlorapatite|-|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Chlorite%2FSmectite|Chlorite/Smectite|Chlorite/Smectite|-|Mixed-layer clay minerals, indicating transitional stages between smectite and chlorite, common in diagenetic and low-grade metamorphic environments.|Chlorite/Smectite|-|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Chlorite|Chlorite|Chlorite|-|A group of phyllosilicate minerals, common in metamorphic rocks as a product of hydrothermal alteration, and in soils.|Chlorite|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Chloritoid|Chloritoid|Chloritoid|-|A blue-green silicate mineral, found in metamorphic rocks, especially those of pelitic origin.|Chloritoid|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Chondrodite|Chondrodite|Chondrodite|-|A nesosilicate mineral, often yellow to red, found in metamorphosed limestone and skarns, associated with contact metamorphism.|Chondrodite|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Chromite|Chromite|Chromite|-|An iron chromium oxide mineral, the principal ore of chromium, found in ultramafic rocks such as peridotite.|Chromite|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Chroniumspinel|Chroniumspinel|Chronium Spinel|-|A group of spinel minerals with chromium, found in ultramafic igneous rocks, important for their refractory properties.|Chroniumspinel|-|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Chrysocolla|Chrysocolla|Chrysocolla|-|A hydrated copper silicate mineral, with a blue-green color, found in the oxidized zones of copper ore bodies.|Chrysocolla|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Chrysotile|Chrysotile|Chrysotile|-|A type of asbestos, a fibrous silicate mineral, found in serpentine rocks, historically used for its fire-resistant properties.|Chrysotile|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Cinnabar|Cinnabar|Cinnabar|-|A bright red mercury sulfide mineral, the principal ore of mercury, found in hydrothermal veins and hot springs.|Cinnabar|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Clay|Clay|Clay|-|A natural, earthy material composed of fine-grained minerals, primarily clay minerals, used in ceramics and as a soil type.|Clay|-|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Clinoamphibole|Clinoamphibole|Clinoamphibole|-|A subgroup of amphibole minerals that crystallize in the monoclinic system, including minerals like hornblende.|Clinoamphibole|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|Clinochlore|Clinochlore|Clinochlore|-|A chlorite mineral, typically green, found in low-grade metamorphic rocks and as an alteration product in igneous rocks.|Clinochlore|Whitney, D.L. (2010) Abbreviation for names of rock-forming minerals. American Mineralogist, 95, 185-187.|Workbook ReferenceValues/Published/Minerals.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|

**_This reference value type contains more than 100 entries and is therefore truncated. See the reference-values repository for the complete list._**


# Minerals.1.0.0 DDMS Coverage

| DDMS<br>(Domain Data Management Service) | Content Type Name<br>(If empty, the kind is only used by reference) |
|---|---|
| DDMS: [Rock and Fluid Sample (RAFS) DDMS](https://community.opengroup.org/osdu/platform/domain-data-mgmt-services/rock-and-fluid-sample/rafs-ddms-services/-/blob/main/README.md), Version: v0.28<br>Description: _The data footprint declared by the RAFS DDMS as capability._ |  |

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Minerals.1.0.0 Usage (Untyped References)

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
_**Copyright 2025, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._