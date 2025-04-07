<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# CompoundSpecificIsotopeComponents [Status: Accepted]
Specific chemical compounds, such as alkanes, hopanes and steranes, used in Isotope Analysis.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--CompoundSpecificIsotopeComponents:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M25.4, tag v0.28.4
* Governance Authorities: OSDU
* Reference value type, governance model: OPEN
* Reference value workbook [CompoundSpecificIsotopeComponents.1.xlsx](../../ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx)
* Link to &rarr; Proposal workbook [schema-CompoundSpecificIsotopeComponents.1.0.0.xlsx](../../Proposals/reference-data/schema-CompoundSpecificIsotopeComponents.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema CompoundSpecificIsotopeComponents.1.0.0.json](../../Authoring/reference-data/CompoundSpecificIsotopeComponents.1.0.0.json)
* Link to &rarr; [Generated Schema CompoundSpecificIsotopeComponents.1.0.0.json](../../Generated/reference-data/CompoundSpecificIsotopeComponents.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource CompoundSpecificIsotopeComponents.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/reference-data/CompoundSpecificIsotopeComponents.1.0.0.json)
* Link to &rarr; [Example Record CompoundSpecificIsotopeComponents.1.0.0.json](../../Examples/reference-data/CompoundSpecificIsotopeComponents.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams CompoundSpecificIsotopeComponents


## Outgoing Relationships for CompoundSpecificIsotopeComponents

<details><summary>Expand for Outgoing reference-data Relationships for included Fragments</summary>

| Outgoing reference-data Relationships for included Fragments |
|:----:|
| ![AbstractSystemProperties](../_diagrams/FragmentRelations/AbstractSystemProperties.1.0.0.png) |
| ![AbstractCommonResources](../_diagrams/FragmentRelations/AbstractCommonResources.1.0.1.png) |
| ![AbstractReferenceType](../_diagrams/FragmentRelations/AbstractReferenceType.1.0.0.png) |

</details>

![CompoundSpecificIsotopeComponents](../_diagrams/reference-data/CompoundSpecificIsotopeComponents.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## CompoundSpecificIsotopeComponents Referenced by other Entities

![CompoundSpecificIsotopeComponents](../_diagrams/reference-data/CompoundSpecificIsotopeComponents.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# CompoundSpecificIsotopeComponents Properties

## 1. Table of CompoundSpecificIsotopeComponents System Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:reference-data\-\-CompoundSpecificIsotopeComponents:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--CompoundSpecificIsotopeComponents:bc621983-165e-57b1-b5bc-860ae365c41e|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--CompoundSpecificIsotopeComponents:1.0.0|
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


## 2. Table of CompoundSpecificIsotopeComponents Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.1](../abstract/AbstractCommonResources.1.0.1.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 3. Table of CompoundSpecificIsotopeComponents Data Properties, Section AbstractReferenceType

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


## 4. Table of CompoundSpecificIsotopeComponents Data Properties, Section IndividualProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 5. Table of CompoundSpecificIsotopeComponents Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Reference Values for CompoundSpecificIsotopeComponents

* Status: Published
* Governance: OPEN
* The table below **is truncated** and shows only 100 of total 153 values in the reference-values repository's manifest.
* Link to the full reference value manifest for &rarr; [CompoundSpecificIsotopeComponents](../../ReferenceValues/Manifests/reference-data/OPEN/CompoundSpecificIsotopeComponents.1.json).
* Link to the reference value workbook for &rarr; [CompoundSpecificIsotopeComponents.1.xlsx](../../ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx).

|`id` with prefix `namespace:reference-data--CompoundSpecificIsotopeComponents:`|Code|Name|NameAlias|Description|ID|Source|CommitDate|
|-----|-----|-----|-----|-----|-----|-----|-----|
|benz|benz|BENZ|-|Benzene|benz|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|c25hbi|c25hbi|C25HBI|-|Highly branched isoprenoid C25|c25hbi|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|ch|ch|CH|-|Cyclohexane|ch|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|cis12dmch|cis12dmch|CIS12DMCH|-|cis-1,2-dimethylcyclohexane|cis12dmch|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|cis13dmcp|cis13dmcp|CIS13DMCP|-|cis-1,3-dimethylcyclopentane|cis13dmcp|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|cp|cp|CP|-|Cyclopentane|cp|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dmb22|dmb22|DMB22|-|2,2-dimethylbutane|dmb22|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dmb23cp|dmb23cp|DMB23CP|-|2,3-dimethylbutane + Cyclopentane|dmb23cp|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dmb23|dmb23|DMB23|-|2,3-dimethylbutane|dmb23|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dmcp11|dmcp11|DMCP11|-|1,1-dimethylcyclopentane|dmcp11|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dmo36|dmo36|DMO36|-|3,6-dimethyloctane|dmo36|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dmp22|dmp22|DMP22|-|2,2-dimethylpentane|dmp22|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dmp23|dmp23|DMP23|-|2,3-dimethylpentane|dmp23|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dmp24|dmp24|DMP24|-|2,4-dimethylpentane|dmp24|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|dmp33|dmp33|DMP33|-|3,3-dimethylpentane|dmp33|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|eb|eb|EB|-|Ethylbenzene|eb|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|ecp|ecp|ECP|-|Ethylcyclopentane|ecp|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|ep3|ep3|EP3|-|3-ethylpentane|ep3|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|ic10|ic10|IC10|-|C1 isoprenoid|ic10|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|ic11|ic11|IC11|-|C11 isoprenoid|ic11|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|ic13|ic13|IC13|-|C13 isoprenoid|ic13|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|ic14|ic14|IC14|-|C14 isoprenoid|ic14|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|ic15|ic15|IC15|-|C15 isoprenoid|ic15|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|ic16|ic16|IC16|-|C16 isoprenoid|ic16|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|ic18|ic18|IC18|-|C18 isoprenoid|ic18|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|ic4|ic4|IC4|-|iso-Butane|ic4|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|ic5|ic5|IC5|-|iso-Pentane|ic5|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|ic9|ic9|IC9|-|Iso Nonane|ic9|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|ip12|ip12|IP12|-|C12 isoprenoid|ip12|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|mc72|mc72|MC72|-|2-methylheptane|mc72|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|mc7312mp3|mc7312mp3|MC7312MP3|-|3-methylheptane + 1,2-3-methylcyclopentane|mc7312mp3|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|mch|mch|MCH|-|Methylcyclohexane|mch|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|mcp|mcp|MCP|-|Methylcyclopentane|mcp|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|md4|md4|MD4|-|4-methyldecane|md4|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|mh2|mh2|MH2|-|2-methylhexane|mh2|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|mh3|mh3|MH3|-|3-methylhexane|mh3|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|mn2|mn2|MN2|-|2-methylnonane|mn2|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|mo24|mo24|MO24|-|2 + 4-Methyloctane|mo24|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|mo3|mo3|MO3|-|3-methyloctane|mo3|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|mp2|mp2|MP2|-|2-methylphenanthrene|mp2|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|mp3|mp3|MP3|-|3-methylphenanthrene|mp3|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|mu4|mu4|MU4|-|4-methylundecane|mu4|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|mxyl|mxyl|MXYL|-|Meta-xylene|mxyl|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|nc10|nc10|NC10|-|Normal Alkane C1|nc10|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|nc11|nc11|NC11|-|Normal Alkane C11|nc11|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|nc12|nc12|NC12|-|C12 normal alkane|nc12|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|nc13|nc13|NC13|-|Normal Alkane C13|nc13|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|nc14|nc14|NC14|-|C14 normal alkane|nc14|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|nc15|nc15|NC15|-|Normal Alkane C15|nc15|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|nc16|nc16|NC16|-|C16 normal alkane|nc16|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|nc17|nc17|NC17|-|C17 normal alkane|nc17|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|nc18|nc18|NC18|-|C18 normal alkane|nc18|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|nc19|nc19|NC19|-|C19 normal alkane|nc19|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|nc20|nc20|NC20|-|C2 normal alkane|nc20|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|nc21|nc21|NC21|-|C21 normal alkane|nc21|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|nc22|nc22|NC22|-|C22 normal alkane|nc22|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|nc23|nc23|NC23|-|C23 normal alkane|nc23|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|nc24|nc24|NC24|-|C24 normal alkane|nc24|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|nc25|nc25|NC25|-|C25 normal alkane|nc25|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|nc26|nc26|NC26|-|C26 normal alkane|nc26|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|nc27|nc27|NC27|-|C27 normal alkane|nc27|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|nc28|nc28|NC28|-|C28 normal alkane|nc28|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|nc29|nc29|NC29|-|C29 normal alkane|nc29|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|nc2|nc2|NC2|-|C2 normal alkane (ethane)|nc2|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|nc30|nc30|NC30|-|C3 normal alkane|nc30|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|nc31|nc31|NC31|-|C31 normal alkane|nc31|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|nc32|nc32|NC32|-|C32 normal alkane|nc32|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|nc33|nc33|NC33|-|C33 normal alkane|nc33|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|nc34|nc34|NC34|-|C34 normal alkane|nc34|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|nc35|nc35|NC35|-|C35 normal alkane|nc35|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|nc36|nc36|NC36|-|C36 normal alkane|nc36|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|nc37|nc37|NC37|-|C37 normal alkane|nc37|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|nc38|nc38|NC38|-|C38 normal alkane|nc38|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|nc3|nc3|NC3|-|Normal propane|nc3|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|nc4|nc4|NC4|-|Normal butane|nc4|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|nc5|nc5|NC5|-|Normal pentane|nc5|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|nc6|nc6|NC6|-|Normal hexane|nc6|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|nc7|nc7|NC7|-|Normal heptane|nc7|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|nc8|nc8|NC8|-|Normal octane|nc8|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|nc9|nc9|NC9|-|C9 normal alkane|nc9|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|npch|npch|NPCH|-|n-Propylcyclohexane|npch|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|npcp|npcp|NPCP|-|n-Propylcyclopentane|npcp|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|oee|oee|OEE|-|Ortho-ethyl-toluene|oee|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|oxyl|oxyl|OXYL|-|Ortho-xylene|oxyl|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|phen|phen|PHEN|-|Phenanthrene|phen|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|phytane|phytane|PHYTANE|-|C2 isoprenoid (phytane)|phytane|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|pmxyl|pmxyl|PMXYL|-|Para/Meta-xylene|pmxyl|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|pristane|pristane|PRISTANE|-|C19 isoprenoid (pristane)|pristane|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|pxyl|pxyl|PXYL|-|Para-xylene|pxyl|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|sbcp|sbcp|SBCP|-|Secbutylcyclopentane|sbcp|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|tbcp|tbcp|TBCP|-|Tertbutylcyclopentane|tbcp|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|tmb223|tmb223|TMB223|-|2,2,3-trimethylbutane|tmb223|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|tmch113|tmch113|TMCH113|-|1,1,3-trimethylcyclohexane|tmch113|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|tmcp113|tmcp113|TMCP113|-|1,1,3-trimethylcyclopentane|tmcp113|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|tmcp123|tmcp123|TMCP123|-|1,2,3-trimethylcyclopentane|tmcp123|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|tmcp124|tmcp124|TMCP124|-|1,2,4-trimethylcyclopentane|tmcp124|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|tol|tol|TOL|-|Toluene|tol|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|trans12dmcp|trans12dmcp|TRANS12DMCP|-|trans-1,2-dimethylcyclopentane|trans12dmcp|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|trans13dmcp|trans13dmcp|TRANS13DMCP|-|trans-1,3-dimethylcyclopentane|trans13dmcp|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|
|xyl|xyl|XYL|-|Xylene|xyl|Workbook ReferenceValues/Published/CompoundSpecificIsotopeComponents.1.xlsx; commit SHA 08e1c4c5.|2025-02-09T17:44:00+00:00|

**_This reference value type contains more than 100 entries and is therefore truncated. See the reference-values repository for the complete list._**


# CompoundSpecificIsotopeComponents.1.0.0 DDMS Coverage

| DDMS<br>(Domain Data Management Service) | Content Type Name<br>(If empty, the kind is only used by reference) |
|---|---|
| DDMS: [Rock and Fluid Sample (RAFS) DDMS](https://community.opengroup.org/osdu/platform/domain-data-mgmt-services/rock-and-fluid-sample/rafs-ddms-services/-/blob/main/README.md), Version: v0.28<br>Description: _The data footprint declared by the RAFS DDMS as capability._ |  |

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# CompoundSpecificIsotopeComponents.1.0.0 Usage (Untyped References)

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