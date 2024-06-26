<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# FacetRole [Status: Accepted]
The role of a facet, e.g. maximum threshold, cumulative, surface condition, reservoir condition, oil, water, gas, condensate.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--FacetRole:1.1.0`
* Schema status: PUBLISHED
* First deployed with milestone M21, tag v0.24.1
* Governance Authorities: Energistics, OSDU
* Reference value type, governance model: OPEN
* Reference value workbook [FacetRole.1.xlsx](../../ReferenceValues/Published/FacetRole.1.xlsx)
* **Migration Guide (M23.0)** [`osdu:wks:reference-data--FacetRole:1.1.0`](../../Guides/MigrationGuides/M23.0/reference-data--FacetRole.1.1.0.md)
* **Migration Guide (M21)** [`osdu:wks:reference-data--FacetRole:1.0.0` &rarr; `osdu:wks:reference-data--FacetRole:1.1.0`](../../Guides/MigrationGuides/M21/reference-data--FacetRole.1.0.0.md)
* Link to &rarr; Proposal workbook [schema-FacetRole.1.1.0.xlsx](../../Proposals/reference-data/schema-FacetRole.1.1.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema FacetRole.1.1.0.json](../../Authoring/reference-data/FacetRole.1.1.0.json)
* Link to &rarr; [Generated Schema FacetRole.1.1.0.json](../../Generated/reference-data/FacetRole.1.1.0.json)
* Link to &rarr; [Community Schema Registration Resource FacetRole.1.1.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/reference-data/FacetRole.1.1.0.json)
* Link to &rarr; [Example Record FacetRole.1.1.0.json](../../Examples/reference-data/FacetRole.1.1.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.
* Link to worked examples in context &rarr; [Topic: GeoLabelSet Usage](../../Examples/WorkedExamples/ReservoirManagement/GeoLabels/README.md)

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams FacetRole


## Outgoing Relationships for FacetRole

<details><summary>Expand for Outgoing reference-data Relationships for included Fragments</summary>

| Outgoing reference-data Relationships for included Fragments |
|:----:|
| ![AbstractSystemProperties](../_diagrams/FragmentRelations/AbstractSystemProperties.1.0.0.png) |
| ![AbstractCommonResources](../_diagrams/FragmentRelations/AbstractCommonResources.1.0.0.png) |
| ![AbstractReferenceType](../_diagrams/FragmentRelations/AbstractReferenceType.1.0.0.png) |

</details>

![FacetRole](../_diagrams/reference-data/FacetRole.1.1.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## FacetRole Referenced by other Entities

![FacetRole](../_diagrams/reference-data/FacetRole.1.1.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# FacetRole Properties

## 1. Table of FacetRole System Properties (Version 1.1.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:reference-data\-\-FacetRole:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--FacetRole:85abee15-ce70-5de7-9bbe-5ac846ae601e|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--FacetRole:1.1.0|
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


## 2. Table of FacetRole Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.0](../abstract/AbstractCommonResources.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 3. Table of FacetRole Data Properties, Section AbstractReferenceType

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


## 4. Table of FacetRole Data Properties, Section IndividualProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.FacetTypeID<br> &rarr; [FacetType](FacetType.1.0.0.md)| |string|optional|Facet Type ID|The FacetType, to which this FacetRole belongs to. When used in AbstractFacet, the FacetRoleID's data.FacetTypeID must match the AbstractFacet's FacetTypeID (business rule).|<code>^[\w\-\.]+:reference-data\-\-FacetType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [FacetType](FacetType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 5. Table of FacetRole Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Reference Values for FacetRole

* Status: Published
* Governance: OPEN
* The table below shows all 88 values in the reference-values repository's manifest.
* Link to the full reference value manifest for &rarr; [FacetRole](../../ReferenceValues/Manifests/reference-data/OPEN/FacetRole.1.json).
* Link to the reference value workbook for &rarr; [FacetRole.1.xlsx](../../ReferenceValues/Published/FacetRole.1.xlsx).

|`id` with prefix `namespace:reference-data--FacetRole:`|Code|Name|Alias|Description|AttributionAuthority|AttributionPublication|FacetTypeID|Source|CommitDate|InactiveIndicator|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|Average|Average|Average|-|Linked to FacetType statistics: Indicates that property value defines statistically determined by Average.|OSDU|-|FacetType:statistics:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA c42e8a79.|2024-01-04T18:21:00+00:00|-|
|average|~~average~~|~~average~~|~~-~~|~~DEPRECATED: Please use Code=&quot;Average&quot; with Name=&quot;Average&quot; instead. Linked to FacetType statistics: Indicates that property value defines a average (i.e. average property)~~|~~Energistics~~|~~RESQML 2.2 Data Exchange format~~|~~FacetType:statistics:~~|~~Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA 613c0f5c.~~|~~2024-01-10T10:17:22+00:00~~|~~True~~|
|Bottom|Bottom|Bottom|-|Linked to FacetType qualifier: The property value is further qualified by Bottom.|OSDU|-|FacetType:qualifier:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA c42e8a79.|2024-01-04T18:21:00+00:00|-|
|Bubblepoint|Bubblepoint|Bubblepoint|-|Linked to FacetType what: Indicates that Bubblepoint is the element a measure is based on.|OSDU|-|FacetType:what:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA c42e8a79.|2024-01-04T18:21:00+00:00|-|
|Bulk|Bulk|Bulk|-|Linked to FacetType what: Indicates that Bulk is the element a measure is based on.|OSDU|-|FacetType:what:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA c42e8a79.|2024-01-04T18:21:00+00:00|-|
|CondensateGas|CondensateGas|Condensate Gas|-|Linked to FacetType what: Indicates that CondensateGas is the element a measure is based on.|OSDU|-|FacetType:what:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA c42e8a79.|2024-01-04T18:21:00+00:00|-|
|Condensate|Condensate|Condensate|-|Linked to FacetType what: Indicates that condensate is the element a measure is based on.|Energistics|RESQML 2.2 Data Exchange format|FacetType:what:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA 613c0f5c.|2024-01-10T10:17:22+00:00|-|
|condensate|~~condensate~~|~~condensate~~|~~-~~|~~DEPRECATED: Please use Code=&quot;Condensate&quot; with Name=&quot;Condensate&quot; instead. Linked to FacetType what: Indicates that condensate is the element a measure is based on.~~|~~Energistics~~|~~RESQML 2.2 Data Exchange format~~|~~FacetType:what:~~|~~Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA 613c0f5c.~~|~~2024-01-10T10:17:22+00:00~~|~~True~~|
|Cumulative|Cumulative|Cumulative|-|Linked to FacetType statistics: Indicates that the associated values are cumulated. Example : &quot;Cumulative&quot; for a property kind &quot;Volume&quot; indicates that the measured volume have been cumulated.|Energistics|RESQML 2.2 Data Exchange format|FacetType:statistics:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA 613c0f5c.|2024-01-10T10:17:22+00:00|-|
|cumulative|~~cumulative~~|~~cumulative~~|~~-~~|~~DEPRECATED: Please use Code=&quot;Cumulative&quot; with Name=&quot;Cumulative&quot; instead. Linked to FacetType statistics: Indicates that the associated values are cumulated. Example : &quot;Cumulative&quot; for a property kind &quot;Volume&quot; indicates that the measured volume have been cumulated.~~|~~Energistics~~|~~RESQML 2.2 Data Exchange format~~|~~FacetType:statistics:~~|~~Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA 613c0f5c.~~|~~2024-01-10T10:17:22+00:00~~|~~True~~|
|Current|Current|Current|-|Linked to FacetType qualifier: The property value is further qualified by Current.|OSDU|-|FacetType:qualifier:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA c42e8a79.|2024-01-04T18:21:00+00:00|-|
|Dewpoint|Dewpoint|Dewpoint|-|Linked to FacetType what: Indicates that Dewpoint is the element a measure is based on.|OSDU|-|FacetType:what:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA c42e8a79.|2024-01-04T18:21:00+00:00|-|
|Effective|Effective|Effective|-|Linked to FacetType qualifier: The property value is further qualified by Effective.|OSDU|-|FacetType:qualifier:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA c42e8a79.|2024-01-04T18:21:00+00:00|-|
|Entry|Entry|Entry|-|Linked to FacetType qualifier: The property value is further qualified by Entry.|OSDU|-|FacetType:qualifier:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA c42e8a79.|2024-01-04T18:21:00+00:00|-|
|Estimated|Estimated|Estimated|-|Linked to FacetType qualifier: The property value is further qualified by Estimated.|OSDU|-|FacetType:qualifier:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA c42e8a79.|2024-01-04T18:21:00+00:00|-|
|GasOilContact|GasOilContact|Gas Oil Contact|-|Linked to FacetType what: Indicates that GasOilContact is the element a measure is based on.|OSDU|-|FacetType:what:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA c42e8a79.|2024-01-04T18:21:00+00:00|-|
|GasOil|GasOil|Gas Oil|-|Linked to FacetType what: Indicates that GasOil is the element a measure is based on.|OSDU|-|FacetType:what:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA c42e8a79.|2024-01-04T18:21:00+00:00|-|
|Gas|Gas|Gas|-|Linked to FacetType what: Indicates that Gas is the element a measure is based on.|OSDU|-|FacetType:what:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA c42e8a79.|2024-01-04T18:21:00+00:00|-|
|gas|~~gas~~|~~gas~~|~~-~~|~~DEPRECATED: Please use Code=&quot;Gas&quot; with Name=&quot;Gas&quot; instead. Linked to FacetType what: Indicates that the gas is the element a measure is based on. Example &quot;gas&quot; for a property kind &quot;saturation&quot; indicates that the quantity is a &quot;saturation&quot; of &quot;gas&quot;.~~|~~Energistics~~|~~RESQML 2.2 Data Exchange format~~|~~FacetType:what:~~|~~Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA 613c0f5c.~~|~~2024-01-10T10:17:22+00:00~~|~~True~~|
|Gross|Gross|Gross|-|Linked to FacetType netgross: Indicates that the property is of kind Gross.|OSDU|-|FacetType:netgross:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA c42e8a79.|2024-01-04T18:21:00+00:00|-|
|gross|~~gross~~|~~gross~~|~~-~~|~~DEPRECATED: Please use Code=&quot;Gross&quot; with Name=&quot;Gross&quot; instead. Linked to FacetType netgross: Indicates that the property is of kind gross,for instance indicates that the spatial support of a property is averaged over the gross rock~~|~~Energistics~~|~~RESQML 2.2 Data Exchange format~~|~~FacetType:netgross:~~|~~Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA 613c0f5c.~~|~~2024-01-10T10:17:22+00:00~~|~~True~~|
|Horizontal|Horizontal|Horizontal|-|Linked to FacetType direction: Indicates that the property is aligned with the Horizontal axis.|OSDU|-|FacetType:direction:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA c42e8a79.|2024-01-04T18:21:00+00:00|-|
|Hydrocarbon|Hydrocarbon|Hydrocarbon|-|Linked to FacetType what: Indicates that Hydrocarbon is the element a measure is based on.|OSDU|-|FacetType:what:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA c42e8a79.|2024-01-04T18:21:00+00:00|-|
|I%2B|I+|I+|-|Linked to FacetType direction: Indicates that the property is directional along I direction for a reservoir grid (along increasing I values)|Energistics|RESQML 2.2 Data Exchange format|FacetType:direction:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA 75346d41.|2023-10-02T16:14:01+00:00|-|
|I-|I-|I-|-|Linked to FacetType direction: Indicates that the property is directional along I direction for a reservoir grid (along decreasing I values)|Energistics|RESQML 2.2 Data Exchange format|FacetType:direction:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA 75346d41.|2023-10-02T16:14:01+00:00|-|
|Initial|Initial|Initial|-|Linked to FacetType qualifier: The property value is further qualified by Initial.|OSDU|-|FacetType:qualifier:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA c42e8a79.|2024-01-04T18:21:00+00:00|-|
|I|I|I|-|Linked to FacetType direction: Indicates that the property is aligned with the I axis. For instance permeability in the I direction.|Energistics|RESQML 2.2 Data Exchange format|FacetType:direction:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA 75346d41.|2023-10-02T16:14:01+00:00|-|
|J%2B|J+|J+|-|Linked to FacetType direction: Indicates that the property is directional along J direction for a reservoir grid (along increasing J values)|Energistics|RESQML 2.2 Data Exchange format|FacetType:direction:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA 75346d41.|2023-10-02T16:14:01+00:00|-|
|J-|J-|J-|-|Linked to FacetType direction: Indicates that the property is directional along J direction for a reservoir grid (along decreasing J values)|Energistics|RESQML 2.2 Data Exchange format|FacetType:direction:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA 75346d41.|2023-10-02T16:14:01+00:00|-|
|J|J|J|-|Linked to FacetType direction: Indicates that the property property is aligned with the J axis. For instance permeability in the J direction.|Energistics|RESQML 2.2 Data Exchange format|FacetType:direction:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA 75346d41.|2023-10-02T16:14:01+00:00|-|
|K%2B|K+|K+|-|Linked to FacetType direction: Indicates that the property is directional along K direction for a reservoir grid (along increasing K values)|Energistics|RESQML 2.2 Data Exchange format|FacetType:direction:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA 75346d41.|2023-10-02T16:14:01+00:00|-|
|K-|K-|K-|-|Linked to FacetType direction: Indicates that the property is directional along K direction for a reservoir grid (along decreasing K values)|Energistics|RESQML 2.2 Data Exchange format|FacetType:direction:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA 75346d41.|2023-10-02T16:14:01+00:00|-|
|K|K|K|-|Linked to FacetType direction: Indicates that the  property is aligned with the K axis. For instance vertical permeability (along K).|Energistics|RESQML 2.2 Data Exchange format|FacetType:direction:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA 75346d41.|2023-10-02T16:14:01+00:00|-|
|maximum%20threshold|~~maximum threshold~~|~~maximum threshold~~|~~-~~|~~DEPRECATED: Please use Code=&quot;MaximumThreshold&quot; with Name=&quot;Maximum Threshold&quot; instead. Linked to FacetType statistics: Indicates that property value defines a maximum threshold~~|~~Energistics~~|~~RESQML 2.2 Data Exchange format~~|~~FacetType:statistics:~~|~~Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA 613c0f5c.~~|~~2024-01-10T10:17:22+00:00~~|~~True~~|
|MaximumThreshold|MaximumThreshold|MaximumThreshold|-|Linked to FacetType statistics: Indicates that property value defines a maximum threshold|Energistics|RESQML 2.2 Data Exchange format|FacetType:statistics:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA 613c0f5c.|2024-01-10T10:17:22+00:00|-|
|Maximum|Maximum|Maximum|-|Linked to FacetType statistics: Indicates that property value defines statistically determined by Maximum.|OSDU|-|FacetType:statistics:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA c42e8a79.|2024-01-04T18:21:00+00:00|-|
|maximum|~~maximum~~|~~maximum~~|~~-~~|~~DEPRECATED: Please use Code=&quot;Maximum&quot; with Name=&quot;Maximum&quot; instead. Linked to FacetType statistics: Indicates that property value defines a maximum~~|~~Energistics~~|~~RESQML 2.2 Data Exchange format~~|~~FacetType:statistics:~~|~~Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA 613c0f5c.~~|~~2024-01-10T10:17:22+00:00~~|~~True~~|
|MercuryInjectionCapillary|MercuryInjectionCapillary|Mercury Injection Capillary|-|Linked to FacetType what: Indicates that MercuryInjectionCapillary is the element a measure is based on.|OSDU|-|FacetType:what:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA c42e8a79.|2024-01-04T18:21:00+00:00|-|
|minimum%20threshold|~~minimum threshold~~|~~minimum threshold~~|~~-~~|~~DEPRECATED: Please use Code=&quot;MinimumThreshold&quot; with Name=&quot;Minimum Threshold&quot; instead. Linked to FacetType statistics: Indicates that property value defines a minimum threshold~~|~~Energistics~~|~~RESQML 2.2 Data Exchange format~~|~~FacetType:statistics:~~|~~Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA 613c0f5c.~~|~~2024-01-10T10:17:22+00:00~~|~~True~~|
|MinimumThreshold|MinimumThreshold|MinimumThreshold|-|Linked to FacetType statistics: Indicates that property value defines a minimum threshold|Energistics|RESQML 2.2 Data Exchange format|FacetType:statistics:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA 613c0f5c.|2024-01-10T10:17:22+00:00|-|
|Minimum|Minimum|Minimum|-|Linked to FacetType statistics: Indicates that property value defines a minimum|Energistics|RESQML 2.2 Data Exchange format|FacetType:statistics:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA 613c0f5c.|2024-01-10T10:17:22+00:00|-|
|minimum|~~minimum~~|~~minimum~~|~~-~~|~~DEPRECATED: Please use Code=&quot;Minimum&quot; with Name=&quot;Minimum&quot; instead. Linked to FacetType statistics: Indicates that property value defines a minimum~~|~~Energistics~~|~~RESQML 2.2 Data Exchange format~~|~~FacetType:statistics:~~|~~Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA 613c0f5c.~~|~~2024-01-10T10:17:22+00:00~~|~~True~~|
|Minus|Minus|Minus|-|Linked to FacetType direction: Indicates on which side of a surface the property applies, in this case it indicates a minus side|Energistics|RESQML 2.2 Data Exchange format|FacetType:direction:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA 613c0f5c.|2024-01-10T10:17:22+00:00|-|
|minus|~~minus~~|~~minus~~|~~-~~|~~DEPRECATED: Please use Code=&quot;Minus&quot; with Name=&quot;Minus&quot; instead. Linked to FacetType direction: Indicates on which side of a surface the property applies, in this case it indicates a minus side~~|~~Energistics~~|~~RESQML 2.2 Data Exchange format~~|~~FacetType:direction:~~|~~Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA 613c0f5c.~~|~~2024-01-10T10:17:22+00:00~~|~~True~~|
|Net|Net|Net|-|Linked to FacetType netgross: Indicates that the property is of kind Net.|OSDU|-|FacetType:netgross:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA c42e8a79.|2024-01-04T18:21:00+00:00|-|
|net|~~net~~|~~net~~|~~-~~|~~DEPRECATED: Please use Code=&quot;Net&quot; with Name=&quot;Net&quot; instead. Linked to FacetType netgross: Indicates that the property is of kind net, for instance indicates that the spatial support of a property is averaged only over the net rock~~|~~Energistics~~|~~RESQML 2.2 Data Exchange format~~|~~FacetType:netgross:~~|~~Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA 613c0f5c.~~|~~2024-01-10T10:17:22+00:00~~|~~True~~|
|NonReservoir|NonReservoir|Non Reservoir|-|Linked to FacetType what: Indicates that NonReservoir is the element a measure is based on.|OSDU|-|FacetType:what:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA c42e8a79.|2024-01-04T18:21:00+00:00|-|
|OilRim|OilRim|Oil Rim|-|Linked to FacetType what: Indicates that OilRim is the element a measure is based on.|OSDU|-|FacetType:what:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA c42e8a79.|2024-01-04T18:21:00+00:00|-|
|OilWaterContact|OilWaterContact|Oil Water Contact|-|Linked to FacetType what: Indicates that OilWaterContact is the element a measure is based on.|OSDU|-|FacetType:what:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA c42e8a79.|2024-01-04T18:21:00+00:00|-|
|Oil|Oil|Oil|-|Linked to FacetType what: Indicates that Oil is the element a measure is based on.|OSDU|-|FacetType:what:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA c42e8a79.|2024-01-04T18:21:00+00:00|-|
|oil|~~oil~~|~~oil~~|~~-~~|~~DEPRECATED: Please use Code=&quot;Oil&quot; with Name=&quot;Oil&quot; instead. Linked to FacetType what: Indicates that the oil is the element a measure is based on. Example &quot;oil&quot; for a property kind &quot;saturation&quot; indicates that the quantity is a &quot;saturation&quot; of &quot;oil&quot;.~~|~~Energistics~~|~~RESQML 2.2 Data Exchange format~~|~~FacetType:what:~~|~~Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA 613c0f5c.~~|~~2024-01-10T10:17:22+00:00~~|~~True~~|
|Overburden|Overburden|Overburden|-|Linked to FacetType what: Indicates that Overburden is the element a measure is based on.|OSDU|-|FacetType:what:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA c42e8a79.|2024-01-04T18:21:00+00:00|-|
|Pay|Pay|Pay|-|Linked to FacetType what: Indicates that Pay is the element a measure is based on.|OSDU|-|FacetType:what:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA c42e8a79.|2024-01-04T18:21:00+00:00|-|
|Plus|Plus|Plus|-|Linked to FacetType direction: Indicates on which side of a surface the property applies, in this case it indicates a plus side|Energistics|RESQML 2.2 Data Exchange format|FacetType:direction:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA 613c0f5c.|2024-01-10T10:17:22+00:00|-|
|plus|~~plus~~|~~plus~~|~~-~~|~~DEPRECATED: Please use Code=&quot;Plus&quot; with Name=&quot;Plus&quot; instead. Linked to FacetType direction: Indicates on which side of a surface the property applies, in this case it indicates a plus side~~|~~Energistics~~|~~RESQML 2.2 Data Exchange format~~|~~FacetType:direction:~~|~~Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA 613c0f5c.~~|~~2024-01-10T10:17:22+00:00~~|~~True~~|
|Pyrolysis.Bulk|Pyrolysis.Bulk|Pyrolysis Bulk|-|Linked to FacetType what: Indicates that Pyrolysis.Bulk is the element a measure is based on.|OSDU|-|FacetType:what:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA 4b0d79dc.|2024-01-12T18:25:27+00:00|-|
|reservoir%20condition|~~reservoir condition~~|~~reservoir condition~~|~~-~~|~~DEPRECATED: Please use Code=&quot;ReservoirCondition&quot; with Name=&quot;Reservoir Condition&quot; instead. Linked to FacetType conditions: Indicates condition of how the property was acquired, e.g.,  reservoir conditions.~~|~~Energistics~~|~~RESQML 2.2 Data Exchange format~~|~~FacetType:conditions:~~|~~Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA 613c0f5c.~~|~~2024-01-10T10:17:22+00:00~~|~~True~~|
|ReservoirCondition|ReservoirCondition|Reservoir Condition|-|Linked to FacetType conditions: Indicates condition of how the property was acquired, e.g.,  reservoir conditions.|Energistics|RESQML 2.2 Data Exchange format|FacetType:conditions:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA 613c0f5c.|2024-01-10T10:17:22+00:00|-|
|Reservoir|Reservoir|Reservoir|-|Linked to FacetType what: Indicates that Reservoir is the element a measure is based on.|OSDU|-|FacetType:what:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA c42e8a79.|2024-01-04T18:21:00+00:00|-|
|Rock|Rock|Rock|-|Linked to FacetType what: Indicates that Rock is the element a measure is based on.|OSDU|-|FacetType:what:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA c42e8a79.|2024-01-04T18:21:00+00:00|-|
|Sand|Sand|Sand|-|Linked to FacetType what: Indicates that Sand is the element a measure is based on.|OSDU|-|FacetType:what:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA c42e8a79.|2024-01-04T18:21:00+00:00|-|
|Saturation|Saturation|Saturation|-|Linked to FacetType what: Indicates that Saturation is the element a measure is based on.|OSDU|-|FacetType:what:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA c42e8a79.|2024-01-04T18:21:00+00:00|-|
|Seal|Seal|Seal|-|Linked to FacetType what: Indicates that Seal is the element a measure is based on.|OSDU|-|FacetType:what:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA c42e8a79.|2024-01-04T18:21:00+00:00|-|
|Seismic|Seismic|Seismic|-|Linked to FacetType what: Indicates that Seismic is the element a measure is based on.|OSDU|-|FacetType:what:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA c42e8a79.|2024-01-04T18:21:00+00:00|-|
|Shale|Shale|Shale|-|Linked to FacetType what: Indicates that Shale is the element a measure is based on.|OSDU|-|FacetType:what:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA c42e8a79.|2024-01-04T18:21:00+00:00|-|
|Source|Source|Source|-|Linked to FacetType qualifier: The property value is further qualified by Source.|OSDU|-|FacetType:qualifier:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA c42e8a79.|2024-01-04T18:21:00+00:00|-|
|StratigraphicUnit|StratigraphicUnit|Stratigraphic Unit|-|Linked to FacetType what: Indicates that Stratigraphic Unit is the element a measure is based on.|OSDU|-|FacetType:what:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA a440c3b7.|2024-01-12T10:16:35+00:00|-|
|surface%20condition|~~surface condition~~|~~surface condition~~|~~-~~|~~DEPRECATED: Please use Code=&quot;SurfaceCondition&quot; with Name=&quot;Surface Condition&quot; instead. Linked to FacetType conditions: Indicates condition of how the property was acquired, e.g., surface conditions~~|~~Energistics~~|~~RESQML 2.2 Data Exchange format~~|~~FacetType:conditions:~~|~~Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA 613c0f5c.~~|~~2024-01-10T10:17:22+00:00~~|~~True~~|
|SurfaceCondition|SurfaceCondition|Surface Condition|-|Linked to FacetType conditions: Indicates condition of how the property was acquired, i.e., SurfaceCondition.|OSDU|-|FacetType:conditions:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA c42e8a79.|2024-01-04T18:21:00+00:00|-|
|Tight|Tight|Tight|-|Linked to FacetType qualifier: The property value is further qualified by Tight.|OSDU|-|FacetType:qualifier:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA c42e8a79.|2024-01-04T18:21:00+00:00|-|
|Top|Top|Top|-|Linked to FacetType qualifier: The property value is further qualified by Top.|OSDU|-|FacetType:qualifier:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA c42e8a79.|2024-01-04T18:21:00+00:00|-|
|Total|Total|Total|-|Linked to FacetType qualifier: The property value is further qualified by Total.|OSDU|-|FacetType:qualifier:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA c42e8a79.|2024-01-04T18:21:00+00:00|-|
|TrueStratigraphic|TrueStratigraphic|True Stratigraphic|-|Linked to FacetType direction: Indicates that the property is aligned with the TrueStratigraphic axis.|OSDU|-|FacetType:direction:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA c42e8a79.|2024-01-04T18:21:00+00:00|-|
|TrueVertical|TrueVertical|True Vertical|-|Linked to FacetType direction: Indicates that the property is aligned with the TrueVertical axis.|OSDU|-|FacetType:direction:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA c42e8a79.|2024-01-04T18:21:00+00:00|-|
|Vertical|Vertical|Vertical|-|Linked to FacetType direction: Indicates that the property is aligned with the Vertical axis.|OSDU|-|FacetType:direction:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA c42e8a79.|2024-01-04T18:21:00+00:00|-|
|Vitrinite|Vitrinite|Vitrinite|-|Linked to FacetType what: Indicates that Vitrinite is the element a measure is based on.|OSDU|-|FacetType:what:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA c42e8a79.|2024-01-04T18:21:00+00:00|-|
|Water|Water|Water|-|Linked to FacetType what: Indicates that Water is the element a measure is based on.|OSDU|-|FacetType:what:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA c42e8a79.|2024-01-04T18:21:00+00:00|-|
|water|~~water~~|~~water~~|~~-~~|~~DEPRECATED: Please use Code=&quot;Water&quot; with Name=&quot;Water&quot; instead. Linked to FacetType what: Indicates that the water is the element a measure is based on. Example &quot;water&quot; for a property kind &quot;saturation&quot; indicates that the quantity is a &quot;saturation&quot; of &quot;water&quot;.~~|~~Energistics~~|~~RESQML 2.2 Data Exchange format~~|~~FacetType:what:~~|~~Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA 613c0f5c.~~|~~2024-01-10T10:17:22+00:00~~|~~True~~|
|Wet|Wet|Wet|-|Linked to FacetType qualifier: The property value is further qualified by Wet.|OSDU|-|FacetType:qualifier:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA c42e8a79.|2024-01-04T18:21:00+00:00|-|
|X%2B|X+|X+|-|Linked to FacetType direction: Indicates that the property is directional along X direction for vectorial properties (along increasing X values)|Energistics|RESQML 2.2 Data Exchange format|FacetType:direction:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA 75346d41.|2023-10-02T16:14:01+00:00|-|
|X-|X-|X-|-|Linked to FacetType direction: Indicates that the property is directional along X direction for vectorial properties (along decreasing X values)|Energistics|RESQML 2.2 Data Exchange format|FacetType:direction:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA 75346d41.|2023-10-02T16:14:01+00:00|-|
|X|X|X|-|Linked to FacetType direction: Indicates that the property is defined along X direction.|Energistics|RESQML 2.2 Data Exchange format|FacetType:direction:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA 75346d41.|2023-10-02T16:14:01+00:00|-|
|Y%2B|Y+|Y+|-|Linked to FacetType direction: Indicates that the property is directional along Y direction for vectorial properties (along increasing Y values)|Energistics|RESQML 2.2 Data Exchange format|FacetType:direction:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA 75346d41.|2023-10-02T16:14:01+00:00|-|
|Y-|Y-|Y-|-|Linked to FacetType direction: Indicates that the property is directional along Y direction for vectorial properties (along decreasing Y values)|Energistics|RESQML 2.2 Data Exchange format|FacetType:direction:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA 75346d41.|2023-10-02T16:14:01+00:00|-|
|Y|Y|Y|-|Linked to FacetType direction: Indicates that the property is defined along Y direction.|Energistics|RESQML 2.2 Data Exchange format|FacetType:direction:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA 75346d41.|2023-10-02T16:14:01+00:00|-|
|Z%2B|Z+|Z+|-|Linked to FacetType direction: Indicates that the property is directional along Z direction for vectorial properties (along increasing Z values)|Energistics|RESQML 2.2 Data Exchange format|FacetType:direction:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA 75346d41.|2023-10-02T16:14:01+00:00|-|
|Z-|Z-|Z-|-|Linked to FacetType direction: Indicates that the property is directional along Z direction for vectorial properties (along decreasing Z values)|Energistics|RESQML 2.2 Data Exchange format|FacetType:direction:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA 75346d41.|2023-10-02T16:14:01+00:00|-|
|Z|Z|Z|-|Linked to FacetType direction: Indicates that the property  is defined along Z direction.|Energistics|RESQML 2.2 Data Exchange format|FacetType:direction:|Workbook ReferenceValues/Published/FacetRole.1.1.0.xlsx; commit SHA 75346d41.|2023-10-02T16:14:01+00:00|-|


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# FacetRole.1.1.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Referred to by | [AbstractFacet.1.0.0](../abstract/AbstractFacet.1.0.0.md) | FacetRoleID | one |  |

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# FacetRole.1.1.0 Usage (Untyped References)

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