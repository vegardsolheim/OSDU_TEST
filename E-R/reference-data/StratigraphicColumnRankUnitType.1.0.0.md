<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# StratigraphicColumnRankUnitType [Status: Accepted]
The reference value type defining a column position in a stratigraphic chart, which is ordered by rank (increasing from left to right).
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--StratigraphicColumnRankUnitType:1.0.0`
* Schema status: PUBLISHED
* Governance Authorities: OSDU
* Reference value type, governance model: OPEN
* **Superseded by** &rarr; [`osdu:wks:reference-data--StratigraphicColumnRankUnitType:1.1.0`](StratigraphicColumnRankUnitType.1.1.0.md)
* **Migration Guide (M20)** [`osdu:wks:reference-data--StratigraphicColumnRankUnitType:1.0.0` &rarr; `osdu:wks:reference-data--StratigraphicColumnRankUnitType:1.1.0`](../../Guides/MigrationGuides/M20/reference-data--StratigraphicColumnRankUnitType.1.0.0.md)
* Link to &rarr; Proposal workbook [schema-StratigraphicColumnRankUnitType.1.0.0.xlsx](../../Proposals/reference-data/schema-StratigraphicColumnRankUnitType.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema StratigraphicColumnRankUnitType.1.0.0.json](../../Authoring/reference-data/StratigraphicColumnRankUnitType.1.0.0.json)
* Link to &rarr; [Generated Schema StratigraphicColumnRankUnitType.1.0.0.json](../../Generated/reference-data/StratigraphicColumnRankUnitType.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource StratigraphicColumnRankUnitType.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/reference-data/StratigraphicColumnRankUnitType.1.0.0.json)
* Link to &rarr; [Example Record StratigraphicColumnRankUnitType.1.0.0.json](../../Examples/reference-data/StratigraphicColumnRankUnitType.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.
* Link to worked examples in context &rarr; [Topic: ChronoStratigraphy](../../Examples/WorkedExamples/ChronoStratigraphy/README.md)

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams StratigraphicColumnRankUnitType


## Outgoing Relationships for StratigraphicColumnRankUnitType

![StratigraphicColumnRankUnitType](../_diagrams/reference-data/StratigraphicColumnRankUnitType.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## StratigraphicColumnRankUnitType Referenced by other Entities

![StratigraphicColumnRankUnitType](../_diagrams/reference-data/StratigraphicColumnRankUnitType.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# StratigraphicColumnRankUnitType Properties

## 1. Table of StratigraphicColumnRankUnitType System Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:reference-data\-\-StratigraphicColumnRankUnitType:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--StratigraphicColumnRankUnitType:235c2787-72ba-5231-a106-6b190053eef0|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--StratigraphicColumnRankUnitType:1.0.0|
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


## 2. Table of StratigraphicColumnRankUnitType Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.0](../abstract/AbstractCommonResources.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 3. Table of StratigraphicColumnRankUnitType Data Properties, Section AbstractReferenceType

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)_|_object_|_optional_|_AbstractReferenceType_|_Generic reference object containing the universal properties of reference data, especially the ones commonly thought of as Types_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.Name|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Name|The name of the entity instance.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|1|(No example)|
|_data.NameAlias[]_|_[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md) [AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)_|_object_|_optional_|_AbstractAliasNames_|_Alternative names, including historical, by which this entity instance is/has been known. Fragment Description: A list of alternative names for an object.  The preferred name is in a separate, scalar property.  It may or may not be repeated in the alias list, though a best practice is to include it if the list is present, but to omit the list if there are no other names.  Note that the abstract entity is an array so the $ref to it is a simple property reference._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_nested_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.NameAlias[].AliasName|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md) [AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Alias Name|Alternative Name value of defined name type for an object.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.NameAlias[].AliasNameTypeID &rarr; [AliasNameType](AliasNameType.1.0.0.md)|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md) [AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Alias Name Type Id|A classification of alias names such as by role played or type of source, such as regulatory name, regulatory code, company code, international standard name, etc.|<code>^[\w\-\.]+:reference-data\-\-AliasNameType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [AliasNameType](AliasNameType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.NameAlias[].DefinitionOrganisationID &rarr; [StandardsOrganisation](StandardsOrganisation.1.0.0.md) &rarr; [Organisation](../master-data/Organisation.1.2.0.md)|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md) [AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Definition Organisation Id|The StandardsOrganisation (reference-data) or Organisation (master-data) that provided the name (the source).|<code>^[\w\-\.]+:(reference-data\-\-StandardsOrganisation&#124;master-data\-\-Organisation):[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [StandardsOrganisation](StandardsOrganisation.1.0.0.md) &rarr; [Organisation](../master-data/Organisation.1.2.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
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


## 4. Table of StratigraphicColumnRankUnitType Data Properties, Section IndividualProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.StratigraphicRoleTypeID &rarr; [StratigraphicRoleType](StratigraphicRoleType.1.0.0.md)| |string|optional|Stratigraphic Role Type ID|The StratigraphicRoleType this column rank belongs to.|<code>^[\w\-\.]+:reference-data\-\-StratigraphicRoleType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [StratigraphicRoleType](StratigraphicRoleType.1.0.0.md)|uri-reference|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--StratigraphicRoleType:Chronostratigraphic:|
|data.Rank| |integer|optional|Rank|The rank number of the column in the stratigraphic chart starting with 0 (=highest level in the hierarchy).|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|3|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 5. Table of StratigraphicColumnRankUnitType Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Reference Values for StratigraphicColumnRankUnitType.1.1.0

* **Note:** The example records refer to a newer schema version StratigraphicColumnRankUnitType.1.1.0.
* Status: Published
* Governance: OPEN
* The table below shows all 36 values in the reference-values repository's manifest.
* Link to the full reference value manifest for &rarr; [StratigraphicColumnRankUnitType](../../ReferenceValues/Manifests/reference-data/OPEN/StratigraphicColumnRankUnitType.1.1.0.json).
* Link to the reference value workbook for &rarr; [StratigraphicColumnRankUnitType.1.1.0.xlsx](../../ReferenceValues/Published/StratigraphicColumnRankUnitType.1.1.0.xlsx).

|`id` with prefix `namespace:reference-data--StratigraphicColumnRankUnitType:`|Code|Name|Alias|Description|NameAlias|AttributionPublication|ChronoStratigraphicSchemeID|Rank|StratigraphicRoleTypeID|Source|CommitDate|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|Biostratigraphic.Biosubzone|Biostratigraphic.Biosubzone|Biosubzone|-|A further subdivision of a biozone|-|-|-|-2|StratigraphicRoleType:Biostratigraphic:|Workbook ReferenceValues/Published/StratigraphicColumnRankUnitType.1.1.0.xlsx; commit SHA 27f42149.|2023-07-28T15:16:38+00:00|
|Biostratigraphic.Biozone|Biostratigraphic.Biozone|Biozone|-|A stratigraphic interval or rock layer characterized by a distinctive assemblage of fossils. It is defined by the presence of one or more species of fossils that are used to identify and correlate rocks across different regions|-|-|-|-1|StratigraphicRoleType:Biostratigraphic:|Workbook ReferenceValues/Published/StratigraphicColumnRankUnitType.1.1.0.xlsx; commit SHA 27f42149.|2023-07-28T15:16:38+00:00|
|Biostratigraphic.Unknown|Biostratigraphic.Unknown|Unknown|-|The reference value to be used for unknown Biostratigraphic StratigraphicColumnRankUnitType values.|-|-|-|-1|StratigraphicRoleType:Biostratigraphic:|Workbook ReferenceValues/Published/StratigraphicColumnRankUnitType.1.1.0.xlsx; commit SHA 27f42149.|2023-07-28T15:16:38+00:00|
|Chemostratigraphic.Chemosubzone|Chemostratigraphic.Chemosubzone|Chemosubzone|-|A subdivision of a chemozone|-|-|-|-2|StratigraphicRoleType:Chemostratigraphic:|Workbook ReferenceValues/Published/StratigraphicColumnRankUnitType.1.1.0.xlsx; commit SHA 27f42149.|2023-07-28T15:16:38+00:00|
|Chemostratigraphic.Chemozone|Chemostratigraphic.Chemozone|Chemozone|-|A stratigraphic interval defined by a distinctive chemical property or signature|-|-|-|-1|StratigraphicRoleType:Chemostratigraphic:|Workbook ReferenceValues/Published/StratigraphicColumnRankUnitType.1.1.0.xlsx; commit SHA 27f42149.|2023-07-28T15:16:38+00:00|
|Chemostratigraphic.Unknown|Chemostratigraphic.Unknown|Unknown|-|The reference value to be used for unknown Chemostratigraphic StratigraphicColumnRankUnitType values.|-|-|-|-1|StratigraphicRoleType:Chemostratigraphic:|Workbook ReferenceValues/Published/StratigraphicColumnRankUnitType.1.1.0.xlsx; commit SHA 27f42149.|2023-07-28T15:16:38+00:00|
|Chronostratigraphic.Chronozone|Chronostratigraphic.Chronozone|Chronozone|-|A chronozone or chron is a unit in chronostratigraphy, defined by events such as geomagnetic reversals (magnetozones), or based on the presence of specific fossils (biozone or biochronozone). According to the International Commission on Stratigraphy, the term &quot;chronozone&quot; refers to the rocks formed during a particular time period, while &quot;chron&quot; refers to that time period|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Chron"<br>&nbsp;&nbsp;}<br>]|https://en.wikipedia.org/wiki/Chronozone|ChronoStratigraphicScheme:ICS2017:|5|StratigraphicRoleType:Chronostratigraphic:|Workbook ReferenceValues/Published/StratigraphicColumnRankUnitType.1.1.0.xlsx; commit SHA 27f42149.|2023-07-28T15:16:38+00:00|
|Chronostratigraphic.Eonothem|Chronostratigraphic.Eonothem|Eonothem|-|In stratigraphy and geology, an eonothem is the totality of rock strata laid down in the stratigraphic record deposited during a certain eon of the continuous geologic timescale.|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Eon"<br>&nbsp;&nbsp;}<br>]|https://en.wikipedia.org/wiki/Eonothem|ChronoStratigraphicScheme:ICS2017:|0|StratigraphicRoleType:Chronostratigraphic:|Workbook ReferenceValues/Published/StratigraphicColumnRankUnitType.1.1.0.xlsx; commit SHA 27f42149.|2023-07-28T15:16:38+00:00|
|Chronostratigraphic.Erathem|Chronostratigraphic.Erathem|Erathem|-|In stratigraphy, paleontology, geology, and geobiology an erathem is the total stratigraphic unit deposited during a certain corresponding span of time during an era in the geologic timescale.|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Era"<br>&nbsp;&nbsp;}<br>]|https://en.wikipedia.org/wiki/Erathem|ChronoStratigraphicScheme:ICS2017:|1|StratigraphicRoleType:Chronostratigraphic:|Workbook ReferenceValues/Published/StratigraphicColumnRankUnitType.1.1.0.xlsx; commit SHA 27f42149.|2023-07-28T15:16:38+00:00|
|Chronostratigraphic.GTS2012.Eonothem|Chronostratigraphic.GTS2012.Eonothem|Eonothem|-|In stratigraphy and geology, an eonothem is the totality of rock strata laid down in the stratigraphic record deposited during a certain eon of the continuous geologic timescale.|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Eon"<br>&nbsp;&nbsp;}<br>]|-|ChronoStratigraphicScheme:GTS2012:|1|StratigraphicRoleType:Chronostratigraphic:|Workbook ReferenceValues/Published/StratigraphicColumnRankUnitType.1.1.0.xlsx; commit SHA 27f42149.|2023-07-28T15:16:38+00:00|
|Chronostratigraphic.GTS2012.Erathem|Chronostratigraphic.GTS2012.Erathem|Erathem|-|In stratigraphy, paleontology, geology, and geobiology an erathem is the total stratigraphic unit deposited during a certain corresponding span of time during an era in the geologic timescale.|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Era"<br>&nbsp;&nbsp;}<br>]|-|ChronoStratigraphicScheme:GTS2012:|2|StratigraphicRoleType:Chronostratigraphic:|Workbook ReferenceValues/Published/StratigraphicColumnRankUnitType.1.1.0.xlsx; commit SHA 27f42149.|2023-07-28T15:16:38+00:00|
|Chronostratigraphic.GTS2012.Series|Chronostratigraphic.GTS2012.Series|Series|-|Series are subdivisions of rock layers based on the age of the rock and formally defined by international conventions of the geological timescale. A series is therefore a sequence of strata defining a chronostratigraphic unit. Series are subdivisions of systems and are themselves divided into stages.|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Epoch"<br>&nbsp;&nbsp;}<br>]|-|ChronoStratigraphicScheme:GTS2012:|5|StratigraphicRoleType:Chronostratigraphic:|Workbook ReferenceValues/Published/StratigraphicColumnRankUnitType.1.1.0.xlsx; commit SHA 27f42149.|2023-07-28T15:16:38+00:00|
|Chronostratigraphic.GTS2012.Stage|Chronostratigraphic.GTS2012.Stage|Stage|-|In chronostratigraphy, a stage is a succession of rock strata laid down in a single age on the geologic timescale, which usually represents millions of years of deposition. A given stage of rock and the corresponding age of time will by convention have the same name, and the same boundaries.|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Age"<br>&nbsp;&nbsp;}<br>]|-|ChronoStratigraphicScheme:GTS2012:|7|StratigraphicRoleType:Chronostratigraphic:|Workbook ReferenceValues/Published/StratigraphicColumnRankUnitType.1.1.0.xlsx; commit SHA 27f42149.|2023-07-28T15:16:38+00:00|
|Chronostratigraphic.GTS2012.SubSeries|Chronostratigraphic.GTS2012.SubSeries|SubSeries|-|In stratigraphy and geology, a subseries is a chronostratigraphic unit ranking immediately above stages and below a series|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"SubEpoch"<br>&nbsp;&nbsp;}<br>]|-|ChronoStratigraphicScheme:GTS2012:|6|StratigraphicRoleType:Chronostratigraphic:|Workbook ReferenceValues/Published/StratigraphicColumnRankUnitType.1.1.0.xlsx; commit SHA 27f42149.|2023-07-28T15:16:38+00:00|
|Chronostratigraphic.GTS2012.SubStage|Chronostratigraphic.GTS2012.SubStage|SubStage|-|In stratigraphy and geology, a substage is a subdivision of a stage whose equivalent geochronologic term is subage|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"SubAge"<br>&nbsp;&nbsp;}<br>]|-|ChronoStratigraphicScheme:GTS2012:|8|StratigraphicRoleType:Chronostratigraphic:|Workbook ReferenceValues/Published/StratigraphicColumnRankUnitType.1.1.0.xlsx; commit SHA 27f42149.|2023-07-28T15:16:38+00:00|
|Chronostratigraphic.GTS2012.SubSystem|Chronostratigraphic.GTS2012.SubSystem|SubSystem|-|In stratigraphy and geology, a subsystem represents the set of rocks formed during a geological subperiod|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"SubPeriod"<br>&nbsp;&nbsp;}<br>]|-|ChronoStratigraphicScheme:GTS2012:|4|StratigraphicRoleType:Chronostratigraphic:|Workbook ReferenceValues/Published/StratigraphicColumnRankUnitType.1.1.0.xlsx; commit SHA 27f42149.|2023-07-28T15:16:38+00:00|
|Chronostratigraphic.GTS2012.SuperEonothem|Chronostratigraphic.GTS2012.SuperEonothem|SuperEonothem|-|In stratigraphy and geology, a supereonothem is a chronostratigraphic rank, group of successive eonothems|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"SuperEon"<br>&nbsp;&nbsp;}<br>]|-|ChronoStratigraphicScheme:GTS2012:|0|StratigraphicRoleType:Chronostratigraphic:|Workbook ReferenceValues/Published/StratigraphicColumnRankUnitType.1.1.0.xlsx; commit SHA 27f42149.|2023-07-28T15:16:38+00:00|
|Chronostratigraphic.GTS2012.System|Chronostratigraphic.GTS2012.System|System|-|A system in stratigraphy is a unit of rock layers that were laid down together within the same corresponding geological period. The associated period is a chronological time unit, a part of the geological time scale, while the system is a unit of chronostratigraphy. Systems are unrelated to lithostratigraphy, which subdivides rock layers on their lithology. Systems are subdivisions of erathems and are themselves divided into series and stages.|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Period"<br>&nbsp;&nbsp;}<br>]|-|ChronoStratigraphicScheme:GTS2012:|3|StratigraphicRoleType:Chronostratigraphic:|Workbook ReferenceValues/Published/StratigraphicColumnRankUnitType.1.1.0.xlsx; commit SHA 27f42149.|2023-07-28T15:16:38+00:00|
|Chronostratigraphic.Series|Chronostratigraphic.Series|Series|-|Series are subdivisions of rock layers based on the age of the rock and formally defined by international conventions of the geological timescale. A series is therefore a sequence of strata defining a chronostratigraphic unit. Series are subdivisions of systems and are themselves divided into stages.|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Epoch"<br>&nbsp;&nbsp;}<br>]|https://en.wikipedia.org/wiki/Series_(stratigraphy)|ChronoStratigraphicScheme:ICS2017:|3|StratigraphicRoleType:Chronostratigraphic:|Workbook ReferenceValues/Published/StratigraphicColumnRankUnitType.1.1.0.xlsx; commit SHA 27f42149.|2023-07-28T15:16:38+00:00|
|Chronostratigraphic.Stage|Chronostratigraphic.Stage|Stage|-|In chronostratigraphy, a stage is a succession of rock strata laid down in a single age on the geologic timescale, which usually represents millions of years of deposition. A given stage of rock and the corresponding age of time will by convention have the same name, and the same boundaries.|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Age"<br>&nbsp;&nbsp;}<br>]|https://en.wikipedia.org/wiki/Stage_(stratigraphy)|ChronoStratigraphicScheme:ICS2017:|4|StratigraphicRoleType:Chronostratigraphic:|Workbook ReferenceValues/Published/StratigraphicColumnRankUnitType.1.1.0.xlsx; commit SHA 27f42149.|2023-07-28T15:16:38+00:00|
|Chronostratigraphic.System|Chronostratigraphic.System|System|-|A system in stratigraphy is a unit of rock layers that were laid down together within the same corresponding geological period. The associated period is a chronological time unit, a part of the geological time scale, while the system is a unit of chronostratigraphy. Systems are unrelated to lithostratigraphy, which subdivides rock layers on their lithology. Systems are subdivisions of erathems and are themselves divided into series and stages.|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Period"<br>&nbsp;&nbsp;}<br>]|https://en.wikipedia.org/wiki/System_(stratigraphy)|ChronoStratigraphicScheme:ICS2017:|2|StratigraphicRoleType:Chronostratigraphic:|Workbook ReferenceValues/Published/StratigraphicColumnRankUnitType.1.1.0.xlsx; commit SHA 27f42149.|2023-07-28T15:16:38+00:00|
|Chronostratigraphic.Unknown|Chronostratigraphic.Unknown|Unknown|-|The reference value to be used for unknown Chronostratigraphic StratigraphicColumnRankUnitType values.|-|-|-|-1|StratigraphicRoleType:Chronostratigraphic:|Workbook ReferenceValues/Published/StratigraphicColumnRankUnitType.1.1.0.xlsx; commit SHA 27f42149.|2023-07-28T15:16:38+00:00|
|Lithostratigraphic.Formation|Lithostratigraphic.Formation|Formation|-|The fundamental unit of lithostratigraphy. A body of rock that is sufficiently distinctive and continuous that it can be mapped. In stratigraphy, a formation is a body of strata of predominantly one type or combination of types; multiple formations form groups, and subdivisions of formations are members.|-|https://glossary.oilfield.slb.com/en/terms/f/formation|-|1|StratigraphicRoleType:Lithostratigraphic:|Workbook ReferenceValues/Published/StratigraphicColumnRankUnitType.1.1.0.xlsx; commit SHA 27f42149.|2023-07-28T15:16:38+00:00|
|Lithostratigraphic.Group|Lithostratigraphic.Group|Group|-|A group is a lithostratigraphic unit, a part of the geologic record preserved in rock strata. Groups are generally divided into individual formations. Groups may sometimes be combined into supergroups.|-|https://en.wikipedia.org/wiki/Group_(stratigraphy)|-|0|StratigraphicRoleType:Lithostratigraphic:|Workbook ReferenceValues/Published/StratigraphicColumnRankUnitType.1.1.0.xlsx; commit SHA 27f42149.|2023-07-28T15:16:38+00:00|
|Lithostratigraphic.Member|Lithostratigraphic.Member|Member|-|A subdivision of a formation (see Lithostratigraphic.Formation)|-|-|-|2|StratigraphicRoleType:Lithostratigraphic:|Workbook ReferenceValues/Published/StratigraphicColumnRankUnitType.1.1.0.xlsx; commit SHA 27f42149.|2023-07-28T15:16:38+00:00|
|Lithostratigraphic.Unknown|Lithostratigraphic.Unknown|Unknown|-|The reference value to be used for unknown Lithostratigraphic StratigraphicColumnRankUnitType values.|-|-|-|-1|StratigraphicRoleType:Lithostratigraphic:|Workbook ReferenceValues/Published/StratigraphicColumnRankUnitType.1.1.0.xlsx; commit SHA 27f42149.|2023-07-28T15:16:38+00:00|
|Magnetostratigraphic.Magnetochron|Magnetostratigraphic.Magnetochron|Magnetochron|-|A stratigraphic interval defined by a period of consistent polarity of the earth&#x27;s magnetic field|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Polarity&nbsp;Chron"<br>&nbsp;&nbsp;}<br>]|-|-|-1|StratigraphicRoleType:Magnetostratigraphic:|Workbook ReferenceValues/Published/StratigraphicColumnRankUnitType.1.1.0.xlsx; commit SHA 27f42149.|2023-07-28T15:16:38+00:00|
|Magnetostratigraphic.Unknown|Magnetostratigraphic.Unknown|Unknown|-|The reference value to be used for unknown Magnetostratigraphic StratigraphicColumnRankUnitType values.|-|-|-|-1|StratigraphicRoleType:Magnetostratigraphic:|Workbook ReferenceValues/Published/StratigraphicColumnRankUnitType.1.1.0.xlsx; commit SHA 27f42149.|2023-07-28T15:16:38+00:00|
|Seismicstratigraphic.Unknown|Seismicstratigraphic.Unknown|Unknown|-|The reference value to be used for unknown Seismicstratigraphic StratigraphicColumnRankUnitType values.|-|-|-|-1|StratigraphicRoleType:Seismicstratigraphic:|Workbook ReferenceValues/Published/StratigraphicColumnRankUnitType.1.1.0.xlsx; commit SHA 27f42149.|2023-07-28T15:16:38+00:00|
|Sequencestratigraphic.Highstandsystemstract|Sequencestratigraphic.Highstandsystemstract|Highstandsystemstract|-|A highstand systems tract (HST) is a term to describe a specific phase of sediment deposition within a stratigraphic sequence. It represents a period of relative sea-level stability in which sediment supply is greater than accommodation space creation resulting in sediment progradation|-|-|-|-|StratigraphicRoleType:Sequencestratigraphic:|Workbook ReferenceValues/Published/StratigraphicColumnRankUnitType.1.1.0.xlsx; commit SHA 27f42149.|2023-07-28T15:16:38+00:00|
|Sequencestratigraphic.Lowstandsystemstract|Sequencestratigraphic.Lowstandsystemstract|Lowstandsystemstract|-|A lowstand systems tract (LST) is a term to describe a specific phase of sediment deposition within a stratigraphic sequence. It represents a period of relative sea-level fall or a decrease in water depth in a sedimentary basin.|-|-|-|-|StratigraphicRoleType:Sequencestratigraphic:|Workbook ReferenceValues/Published/StratigraphicColumnRankUnitType.1.1.0.xlsx; commit SHA 27f42149.|2023-07-28T15:16:38+00:00|
|Sequencestratigraphic.Parasequence|Sequencestratigraphic.Parasequence|Parasequence|-|In sequence stratigraphy, a parasequence is a subdivision of a systems tract that is bounded by surfaces of marine erosion or non-deposition and represents a relatively small-scale unit of sedimentation. Parasequences are characterized by a distinctive pattern of sediment accumulation and reflect changes in depositional setting and sediment supply.|-|-|-|-3|StratigraphicRoleType:Sequencestratigraphic:|Workbook ReferenceValues/Published/StratigraphicColumnRankUnitType.1.1.0.xlsx; commit SHA 27f42149.|2023-07-28T15:16:38+00:00|
|Sequencestratigraphic.Sequence|Sequencestratigraphic.Sequence|Sequence|-|In sequence stratigraphy, a sequence is a package of genetically related sedimentary strata bounded by unconformities, surfaces of erosion, or correlative conformity surfaces. Sequences are defined by changes in depositional environment and sedimentation rates and are characterized by distinctive stacking patterns of sedimentary rocks. The boundaries between sequences, also known as sequence boundaries, are typically defined by abrupt changes in lithology, sedimentary structures, or fossil assemblages.|-|-|-|-1|StratigraphicRoleType:Sequencestratigraphic:|Workbook ReferenceValues/Published/StratigraphicColumnRankUnitType.1.1.0.xlsx; commit SHA 27f42149.|2023-07-28T15:16:38+00:00|
|Sequencestratigraphic.Systemstract|Sequencestratigraphic.Systemstract|Systemstract|-|In sequence stratigraphy, a systems tract is a subdivision of a sequence that is defined by the depositional setting and the pattern of sediment accumulation within the sequence. Systems tracts represent specific phases of sedimentation within a sequence and are bounded by surfaces of sequence stratigraphic significance, such as sequence boundaries or maximum flooding surfaces.|-|-|-|-2|StratigraphicRoleType:Sequencestratigraphic:|Workbook ReferenceValues/Published/StratigraphicColumnRankUnitType.1.1.0.xlsx; commit SHA 27f42149.|2023-07-28T15:16:38+00:00|
|Sequencestratigraphic.Transgressivesystemstract|Sequencestratigraphic.Transgressivesystemstract|Transgressivesystemstract|-|A transgressive systems tract (TST) is a term to describe a specific phase of sediment deposition within a stratigraphic sequence. It represents a period of relative sea-level rise or an increase in water depth in a sedimentary basin.|-|-|-|-|StratigraphicRoleType:Sequencestratigraphic:|Workbook ReferenceValues/Published/StratigraphicColumnRankUnitType.1.1.0.xlsx; commit SHA 27f42149.|2023-07-28T15:16:38+00:00|
|Sequencestratigraphic.Unknown|Sequencestratigraphic.Unknown|Unknown|-|The reference value to be used for unknown Sequencestratigraphic StratigraphicColumnRankUnitType values.|-|-|-|-1|StratigraphicRoleType:Sequencestratigraphic:|Workbook ReferenceValues/Published/StratigraphicColumnRankUnitType.1.1.0.xlsx; commit SHA 27f42149.|2023-07-28T15:16:38+00:00|


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# StratigraphicColumnRankUnitType.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Referred to by | [AbstractReferenceValueUpgrade.1.0.0](../abstract/AbstractReferenceValueUpgrade.1.0.0.md) | SupersededBy | one | Untyped relationship |
| Referred to by | [ChronoStratigraphy.1.0.0](ChronoStratigraphy.1.0.0.md) | StratigraphicColumnRankUnitTypeID | one |  |
| Referred to by | [ChronoStratigraphy.1.1.0](ChronoStratigraphy.1.1.0.md) | StratigraphicColumnRankUnitTypeID | one |  |
| Referred to by | [DataQuality.1.2.0](../work-product-component/DataQuality.1.2.0.md) | EvaluatedRecordID | one | Untyped relationship |
| Referred to by | [DataQuality.1.3.0](../work-product-component/DataQuality.1.3.0.md) | EvaluatedRecordID | one | Untyped relationship |
| Referred to by | [DataQuality.2.0.0](../work-product-component/DataQuality.2.0.0.md) | EvaluatedRecordID | one | Untyped relationship |
| Referred to by | [ExternalReferenceValueMapping.1.0.0](ExternalReferenceValueMapping.1.0.0.md) | ReferenceValueID | one | Untyped relationship |
| Referred to by | [ExternalReferenceValueMapping.1.0.0](ExternalReferenceValueMapping.1.0.0.md) | ComplexMappings[].ReferenceValueID | many (as array) | Untyped relationship |
| Referred to by | [GenericImage.1.0.0](../work-product-component/GenericImage.1.0.0.md) | AssociatedObjectID | one | Untyped relationship |
| Referred to by | [GenericImage.1.1.0](../work-product-component/GenericImage.1.1.0.md) | AssociatedObjectID | one | Untyped relationship |
| Referred to by | [GenericImage.1.2.0](../work-product-component/GenericImage.1.2.0.md) | AssociatedObjectID | one | Untyped relationship |
| Referred to by | [GeoReferencedImage.1.0.0](../work-product-component/GeoReferencedImage.1.0.0.md) | AssociatedObjectID | one | Untyped relationship |
| Referred to by | [PersistedCollection.1.0.0](../work-product-component/PersistedCollection.1.0.0.md) | MemberIDs[] | many (as array) | Untyped relationship |
| Referred to by | [PersistedCollection.1.1.0](../work-product-component/PersistedCollection.1.1.0.md) | MemberIDs[] | many (as array) | Untyped relationship |
| Referred to by | [PersistedCollection.1.2.0](../work-product-component/PersistedCollection.1.2.0.md) | MemberIDs[] | many (as array) | Untyped relationship |
| Referred to by | [StratigraphicColumnRankInterpretation.1.0.0](../work-product-component/StratigraphicColumnRankInterpretation.1.0.0.md) | StratigraphicColumnRankUnitType | one |  |
| Referred to by | [StratigraphicColumnRankInterpretation.1.1.0](../work-product-component/StratigraphicColumnRankInterpretation.1.1.0.md) | StratigraphicColumnRankUnitType | one |  |
| Referred to by | [StratigraphicColumnRankInterpretation.1.2.0](../work-product-component/StratigraphicColumnRankInterpretation.1.2.0.md) | StratigraphicColumnRankUnitType | one |  |
| Referred to by | [StratigraphicColumnRankInterpretation.1.3.0](../work-product-component/StratigraphicColumnRankInterpretation.1.3.0.md) | StratigraphicColumnRankUnitType | one |  |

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