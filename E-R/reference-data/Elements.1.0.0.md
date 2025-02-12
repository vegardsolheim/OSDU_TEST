<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# Elements [Status: Accepted]
Chemical elements that can be detected by elemental analysis.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--Elements:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M25.4, tag v0.28.4
* Governance Authorities: OSDU
* Reference value type, governance model: OPEN
* Reference value workbook [Elements.1.xlsx](../../ReferenceValues/Published/Elements.1.xlsx)
* Link to &rarr; Proposal workbook [schema-Elements.1.0.0.xlsx](../../Proposals/reference-data/schema-Elements.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema Elements.1.0.0.json](../../Authoring/reference-data/Elements.1.0.0.json)
* Link to &rarr; [Generated Schema Elements.1.0.0.json](../../Generated/reference-data/Elements.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource Elements.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/reference-data/Elements.1.0.0.json)
* Link to &rarr; [Example Record Elements.1.0.0.json](../../Examples/reference-data/Elements.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams Elements


## Outgoing Relationships for Elements

<details><summary>Expand for Outgoing reference-data Relationships for included Fragments</summary>

| Outgoing reference-data Relationships for included Fragments |
|:----:|
| ![AbstractSystemProperties](../_diagrams/FragmentRelations/AbstractSystemProperties.1.0.0.png) |
| ![AbstractCommonResources](../_diagrams/FragmentRelations/AbstractCommonResources.1.0.1.png) |
| ![AbstractReferenceType](../_diagrams/FragmentRelations/AbstractReferenceType.1.0.0.png) |

</details>

![Elements](../_diagrams/reference-data/Elements.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Elements Referenced by other Entities

![Elements](../_diagrams/reference-data/Elements.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Elements Properties

## 1. Table of Elements System Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:reference-data\-\-Elements:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--Elements:21aca78a-e6c7-5dc9-82e1-2b36c0ac753b|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--Elements:1.0.0|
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


## 2. Table of Elements Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.1](../abstract/AbstractCommonResources.1.0.1.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 3. Table of Elements Data Properties, Section AbstractReferenceType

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


## 4. Table of Elements Data Properties, Section IndividualProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 5. Table of Elements Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Reference Values for Elements

* Status: Published
* Governance: OPEN
* The table below shows all 84 values in the reference-values repository's manifest.
* Link to the full reference value manifest for &rarr; [Elements](../../ReferenceValues/Manifests/reference-data/OPEN/Elements.1.json).
* Link to the reference value workbook for &rarr; [Elements.1.xlsx](../../ReferenceValues/Published/Elements.1.xlsx).

|`id` with prefix `namespace:reference-data--Elements:`|Code|Name|NameAlias|Description|ID|InactiveIndicator|Source|CommitDate|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|Ag|~~Ag~~|~~Silver~~|~~-~~|~~Silver is a highly conductive and malleable precious metal, commonly used in jewelry, electronics, and coins.~~|~~Ag~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Al|~~Al~~|~~Aluminium~~|~~-~~|~~Aluminium is a lightweight, silvery-white metal used widely in transportation, packaging, and construction.~~|~~Al~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Ar|~~Ar~~|~~Argon~~|~~-~~|~~Argon is an inert gas used in light bulbs, double-pane windows, and arc welding.~~|~~Ar~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|As|~~As~~|~~Arsenic~~|~~-~~|~~Arsenic is a toxic metalloid used in various industrial processes and historically as a pesticide.~~|~~As~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Au|~~Au~~|~~Gold~~|~~-~~|~~Gold is a dense, soft, shiny metal highly valued for use in jewelry, electronics, and as monetary reserves.~~|~~Au~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Ba|~~Ba~~|~~Barium~~|~~-~~|~~Barium is a soft, silvery alkaline earth metal, used primarily in drilling fluids and in making various barium compounds.~~|~~Ba~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Be|~~Be~~|~~Berylium~~|~~-~~|~~Beryllium is a rare, lightweight, brittle metal used in aerospace materials and nuclear reactors.~~|~~Be~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Bi|~~Bi~~|~~Bismuth~~|~~-~~|~~Bismuth is a brittle, crystalline, white metal used in low-melting alloys and pharmaceuticals.~~|~~Bi~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Br|~~Br~~|~~Bromine~~|~~-~~|~~Bromine is a deep-red, corrosive liquid used in flame retardants and in the manufacture of various chemicals.~~|~~Br~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|B|~~B~~|~~Boron~~|~~-~~|~~Boron is a metalloid essential for plant growth and used in borosilicate glass and as a semiconductor.~~|~~B~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Ca|~~Ca~~|~~Calcium~~|~~-~~|~~Calcium is an alkaline earth metal essential for biological organisms, used in cement and for reducing metals.~~|~~Ca~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA 9e066c2c.~~|~~2025-02-12T07:13:10+00:00~~|
|Cd|~~Cd~~|~~Cadmium~~|~~-~~|~~Cadmium is a toxic, bluish-white metal used in batteries and for corrosion protection coatings.~~|~~Cd~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Ce|~~Ce~~|~~Cerium~~|~~-~~|~~Cerium is a soft, silvery metal used in catalytic converters and as a polishing agent.~~|~~Ce~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Cl|~~Cl~~|~~Chlorine~~|~~-~~|~~Chlorine is a highly reactive, greenish-yellow gas used for water purification and in the production of numerous everyday products.~~|~~Cl~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Co|~~Co~~|~~Cobalt~~|~~-~~|~~Cobalt is a hard, lustrous grey metal used in batteries, magnets, and high-strength alloys.~~|~~Co~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Cr|~~Cr~~|~~Chromium~~|~~-~~|~~Chromium is a lustrous, hard metal known for its high corrosion resistance and use in stainless steel.~~|~~Cr~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Cs|~~Cs~~|~~Cesium~~|~~-~~|~~Cesium is a soft, gold-colored, highly reactive metal used in atomic clocks and photoelectric cells.~~|~~Cs~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Cu|~~Cu~~|~~Copper~~|~~-~~|~~Copper is a highly conductive metal used extensively in electrical wiring and plumbing.~~|~~Cu~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|C|~~C~~|~~Carbon~~|~~-~~|~~Carbon is a versatile element that forms the basis of all known life and is used in a vast array of industrial processes.~~|~~C~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Dy|~~Dy~~|~~Dysprosium~~|~~-~~|~~Dysprosium is a rare earth element with a high magnetic strength used in magnets and lasers.~~|~~Dy~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Er|~~Er~~|~~Erbium~~|~~-~~|~~Erbium is a silvery-white solid metal when artificially isolated, natural erbium is always found in chemical combination with other elements used in photographic filters and lasers.~~|~~Er~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Eu|~~Eu~~|~~Europium~~|~~-~~|~~Europium is a moderately hard, silvery metal that reacts quickly with water and air, used in nuclear reactors and as a red phosphor in TVs.~~|~~Eu~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Fe|~~Fe~~|~~Iron~~|~~-~~|~~Iron is a common, hard metal used as the primary constituent in steel and various other alloys.~~|~~Fe~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA 9e066c2c.~~|~~2025-02-12T07:13:10+00:00~~|
|F|~~F~~|~~Fluorine~~|~~-~~|~~Fluorine is a highly reactive, pale yellow gas used in toothpaste and refrigerants.~~|~~F~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Ga|~~Ga~~|~~Gallium~~|~~-~~|~~Gallium is a soft, silvery metal used in semiconductors and LEDs.~~|~~Ga~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Gd|~~Gd~~|~~Gadolinium~~|~~-~~|~~Gadolinium is a silvery-white, malleable, and ductile rare earth metal used in MRI contrast agents and in alloys.~~|~~Gd~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Ge|~~Ge~~|~~Germanium~~|~~-~~|~~Germanium is a hard, grayish-white metalloid used in semiconductors and fiber optics.~~|~~Ge~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|He|~~He~~|~~Helium~~|~~-~~|~~Helium is a colorless, odorless, tasteless inert gas used in balloons, as a cooling medium in nuclear reactors, and in cryogenic research.~~|~~He~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Hf|~~Hf~~|~~Hafnium~~|~~-~~|~~Hafnium is a shiny, silvery metal used in nuclear reactors&#x27; control rods and in high-temperature alloys.~~|~~Hf~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Hg|~~Hg~~|~~Mercury~~|~~-~~|~~Mercury is a liquid metal at room temperature, historically used in thermometers and electrical switches.~~|~~Hg~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Ho|~~Ho~~|~~Holmium~~|~~-~~|~~Holmium is a rare earth metal used in lasers and as a neutron absorber in nuclear reactors.~~|~~Ho~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|H|~~H~~|~~Hydrogen~~|~~-~~|~~Hydrogen is the lightest and most abundant chemical element, used in fuel cells and as a rocket fuel.~~|~~H~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|In|~~In~~|~~Indium~~|~~-~~|~~Indium is a soft, malleable metal used in LCD screens and solders.~~|~~In~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Ir|~~Ir~~|~~Iridium~~|~~-~~|~~Iridium is a very hard, brittle, silvery-white transition metal of the platinum group, used in high-temperature and corrosive environments.~~|~~Ir~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|I|~~I~~|~~Iodine~~|~~-~~|~~Iodine is a dark, purple-black crystalline solid used in disinfectants and nutritional supplements.~~|~~I~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Kr|~~Kr~~|~~Krypton~~|~~-~~|~~Krypton is a noble gas used in lighting products and in scientific research.~~|~~Kr~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|K|~~K~~|~~Potassium~~|~~-~~|~~Potassium is a soft, silvery-white metal that reacts violently with water, used in fertilizers and as a salt substitute.~~|~~K~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA 9e066c2c.~~|~~2025-02-12T07:13:10+00:00~~|
|La|~~La~~|~~Lanthanum~~|~~-~~|~~Lanthanum is a soft, malleable, silvery-white metal used in camera lenses and as a catalyst in refining.~~|~~La~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Li|~~Li~~|~~Lithium~~|~~-~~|~~Lithium is a soft, silvery-white metal used in batteries, mood-stabilizing drugs, and heat-resistant glass and ceramics.~~|~~Li~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Lu|~~Lu~~|~~Lutetium~~|~~-~~|~~Lutetium is a silvery-white metal, which is the last element in the lanthanide series, used in PET scans and high-refractive index glass.~~|~~Lu~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Mg|~~Mg~~|~~Magnesium~~|~~-~~|~~Magnesium is a light, silvery-white metal used in alloys, fireworks, and in medical applications.~~|~~Mg~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Mn|~~Mn~~|~~Manganese~~|~~-~~|~~Manganese is a hard metal used in steel production and batteries.~~|~~Mn~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Mo|~~Mo~~|~~Molybdenum~~|~~-~~|~~Molybdenum is a silvery metal used to strengthen steel and as a catalyst in the petroleum industry.~~|~~Mo~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Na|~~Na~~|~~Sodium~~|~~-~~|~~Sodium is a soft, silvery-white, highly reactive metal used in table salt and various industrial processes.~~|~~Na~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Nb|~~Nb~~|~~Niobium~~|~~-~~|~~Niobium is a soft, grey metal used in superalloys for jet engines and in superconducting magnets.~~|~~Nb~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Nd|~~Nd~~|~~Neodymium~~|~~-~~|~~Neodymium is a soft, silvery metal used in powerful magnets and lasers.~~|~~Nd~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Ne|~~Ne~~|~~Neon~~|~~-~~|~~Neon is a noble gas used in neon advertising signs and high-voltage indicators, and as a cryogenic refrigerant.~~|~~Ne~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Ni|~~Ni~~|~~Nickel~~|~~-~~|~~Nickel is a hard, ductile metal used in stainless steel, batteries, and as a catalyst.~~|~~Ni~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|N|~~N~~|~~Nitrogen~~|~~-~~|~~Nitrogen is a colorless, odorless gas used as a fertilizer in agriculture and as a preservative in food packaging.~~|~~N~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Os|~~Os~~|~~Osmium~~|~~-~~|~~Osmium is a hard, brittle, bluish-white transition metal used in alloys with platinum and for pen tips and compass bearings.~~|~~Os~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Pa|~~Pa~~|~~Protactinium~~|~~-~~|~~Protactinium is a dense, silvery-gray metal used in the study of the nuclear reactions and found in the decay chain of uranium-235.~~|~~Pa~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Pb|~~Pb~~|~~Lead~~|~~-~~|~~Lead is a dense, soft, low-melting metal used in batteries and shields against radiation.~~|~~Pb~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Pd|~~Pd~~|~~Palladium~~|~~-~~|~~Palladium is a rare, lustrous metal used in catalytic converters, electronics, and jewelry.~~|~~Pd~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Pm|~~Pm~~|~~Promethium~~|~~-~~|~~Promethium is a rare earth metal that emits beta radiation and is used in luminous paint and nuclear batteries.~~|~~Pm~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Pr|~~Pr~~|~~Praseodymium~~|~~-~~|~~Praseodymium is a soft, silvery, malleable metal used in magnets, lasers, and in alloys for aircraft engines.~~|~~Pr~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Pt|~~Pt~~|~~Platinum~~|~~-~~|~~Platinum is a dense, malleable, ductile, highly unreactive, precious, silver-white transition metal used in jewelry, catalytic converters, and equipment used in chemical reactions.~~|~~Pt~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|P|~~P~~|~~Phosphorus~~|~~-~~|~~Phosphorus is a reactive, nonmetallic element used in fertilizers, detergents, and incendiaries.~~|~~P~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Rb|~~Rb~~|~~Rubidium~~|~~-~~|~~Rubidium is a soft, silvery-white metallic element used in photoelectric cells and as a getter in vacuum tubes.~~|~~Rb~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Re|~~Re~~|~~Rhenium~~|~~-~~|~~Rhenium is a silvery-white metal or a grey powder used in high-temperature turbine engines and in thermocouples.~~|~~Re~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Rh|~~Rh~~|~~Rhodium~~|~~-~~|~~Rhodium is a rare, silvery-white, hard, and chemically inert transition metal used as a catalyst in the automotive industry and in jewelry plating.~~|~~Rh~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Ru|~~Ru~~|~~Ruthenium~~|~~-~~|~~Ruthenium is a rare transition metal belonging to the platinum group, used in wear-resistant electrical contacts and thick-film resistors.~~|~~Ru~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Sb|~~Sb~~|~~Antimony~~|~~-~~|~~Antimony is a brittle metalloid used in flame retardants, alloys, and semiconductors.~~|~~Sb~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Sc|~~Sc~~|~~Scandium~~|~~-~~|~~Scandium is a soft, silvery metal used in aerospace components and in sports equipment like baseball bats.~~|~~Sc~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Se|~~Se~~|~~Selenium~~|~~-~~|~~Selenium is a nonmetal used in photocells, pigments, and as an additive to glass and animal feeds.~~|~~Se~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Si|~~Si~~|~~Silica~~|~~-~~|~~Silica is a hard, crystalline compound used in glass making, ceramics, and as a building material.~~|~~Si~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Sm|~~Sm~~|~~Samarium~~|~~-~~|~~Samarium is a moderately hard silvery metal that is stable in dry air used in magnets and nuclear reactors.~~|~~Sm~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Sn|~~Sn~~|~~Tin~~|~~-~~|~~Tin is a soft, malleable metal used in soldering, plating, and making bronze.~~|~~Sn~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Sr|~~Sr~~|~~Strontium~~|~~-~~|~~Strontium is a soft, silvery metal used in fireworks and in the medical field for bone imaging agents.~~|~~Sr~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|S|~~S~~|~~Sulphur~~|~~-~~|~~Sulphur is a yellow, nonmetallic element used primarily in the production of fertilizers and industrial chemicals.~~|~~S~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Ta|~~Ta~~|~~Tantalum~~|~~-~~|~~Tantalum is a hard, blue-gray metal highly resistant to corrosion and used in electronic components.~~|~~Ta~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Tb|~~Tb~~|~~Terbium~~|~~-~~|~~Terbium is a silvery-white rare earth metal used in solid-state devices and as a doping agent in calcium fluoride.~~|~~Tb~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Te|~~Te~~|~~Tellurium~~|~~-~~|~~Tellurium is a brittle, mildly toxic metalloid used in solar panels and as an additive to steel and copper.~~|~~Te~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Th|~~Th~~|~~Thorium~~|~~-~~|~~Thorium is a radioactive metallic element used as a nuclear fuel and in magnesium alloys.~~|~~Th~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Ti|~~Ti~~|~~Titanium~~|~~-~~|~~Titanium is a strong, lightweight metal used in aerospace, medical devices, and pigments.~~|~~Ti~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Tl|~~Tl~~|~~Thallium~~|~~-~~|~~Thallium is a soft, malleable, highly toxic metal used in electronic devices and as a rat poison.~~|~~Tl~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Tm|~~Tm~~|~~Thulium~~|~~-~~|~~Thulium is the least abundant of the naturally occurring lanthanides used in portable X-ray devices.~~|~~Tm~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|U|~~U~~|~~Uranium~~|~~-~~|~~Uranium is a dense, radioactive metal used primarily as fuel in nuclear power plants.~~|~~U~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|V|~~V~~|~~Vanadium~~|~~-~~|~~Vanadium is a hard, silvery-grey metal used to produce strong steel alloys and in some chemical reactions.~~|~~V~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|W|~~W~~|~~Tungston~~|~~-~~|~~Tungsten is a hard, dense metal with the highest melting point, used in light bulb filaments and cutting tools.~~|~~W~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Xe|~~Xe~~|~~Xenon~~|~~-~~|~~Xenon is a colorless, dense, odorless noble gas used in light emission applications and as an anesthetic.~~|~~Xe~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Yb|~~Yb~~|~~Ytterbium~~|~~-~~|~~Ytterbium is a soft, malleable, and ductile chemical element that brightens in air and is used in certain alloys.~~|~~Yb~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Y|~~Y~~|~~Yttrium~~|~~-~~|~~Yttrium is a silver-metallic element used in electronics, superconductors, and as an additive in alloys.~~|~~Y~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Zn|~~Zn~~|~~Zinc~~|~~-~~|~~Zinc is a corrosion-resistant metal used in galvanizing, alloys, and batteries.~~|~~Zn~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|
|Zr|~~Zr~~|~~Zircon~~|~~-~~|~~Zircon is a mineral used primarily in ceramic glazes and as an abrasive.~~|~~Zr~~|~~True~~|~~Workbook ReferenceValues/Published/Elements.1.xlsx; commit SHA e270142c.~~|~~2025-02-10T17:57:39+00:00~~|


# Elements.1.0.0 DDMS Coverage

| DDMS<br>(Domain Data Management Service) | Content Type Name<br>(If empty, the kind is only used by reference) |
|---|---|
| DDMS: [Rock and Fluid Sample (RAFS) DDMS](https://community.opengroup.org/osdu/platform/domain-data-mgmt-services/rock-and-fluid-sample/rafs-ddms-services/-/blob/main/docs/tutorial/README.md), Version: v2<br>Description: _The data footprint declared by the RAFS DDMS as capability._ |  |

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Elements.1.0.0 Usage (Untyped References)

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
_**Copyright 2025, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._