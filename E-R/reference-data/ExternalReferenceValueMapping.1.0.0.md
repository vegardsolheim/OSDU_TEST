<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# ExternalReferenceValueMapping [Status: Accepted]
This entity is used to provide a mapping of external reference values to the current platform instance reference values. The scope can be global or specific to an external entity type. It can provide simple mappings or complex mappings, which maps the source value to multiple property values — well status and classification is an example for such complex mappings.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--ExternalReferenceValueMapping:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M16, tag v0.19.0
* Governance Authorities: OSDU
* Reference value type, governance model: LOCAL
* Reference value workbook [ExternalReferenceValueMapping.1.xlsx](../../ReferenceValues/Published/ExternalReferenceValueMapping.1.xlsx)
* Link to &rarr; Proposal workbook [schema-ExternalReferenceValueMapping.1.0.0.xlsx](../../Proposals/reference-data/schema-ExternalReferenceValueMapping.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema ExternalReferenceValueMapping.1.0.0.json](../../Authoring/reference-data/ExternalReferenceValueMapping.1.0.0.json)
* Link to &rarr; [Generated Schema ExternalReferenceValueMapping.1.0.0.json](../../Generated/reference-data/ExternalReferenceValueMapping.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource ExternalReferenceValueMapping.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/reference-data/ExternalReferenceValueMapping.1.0.0.json)
* Link to &rarr; [Example Record ExternalReferenceValueMapping.1.0.0.json](../../Examples/reference-data/ExternalReferenceValueMapping.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.
* Link to worked examples in context &rarr; [Topic: External Data Services](../../Examples/WorkedExamples/ExternalDataServices/README.md)
* Link to worked examples in context &rarr; [Topic: Reference Value Mappings (Ingestion)](../../Examples/WorkedExamples/ReferenceValueMappings/README.md)

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams ExternalReferenceValueMapping


## Outgoing Relationships for ExternalReferenceValueMapping

<details><summary>Expand for Outgoing reference-data Relationships for included Fragments</summary>

| Outgoing reference-data Relationships for included Fragments |
|:----:|
| ![AbstractSystemProperties](../_diagrams/FragmentRelations/AbstractSystemProperties.1.0.0.png) |
| ![AbstractCommonResources](../_diagrams/FragmentRelations/AbstractCommonResources.1.0.0.png) |
| ![AbstractReferenceType](../_diagrams/FragmentRelations/AbstractReferenceType.1.0.0.png) |

</details>

![ExternalReferenceValueMapping](../_diagrams/reference-data/ExternalReferenceValueMapping.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## ExternalReferenceValueMapping Referenced by other Entities

![ExternalReferenceValueMapping](../_diagrams/reference-data/ExternalReferenceValueMapping.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# ExternalReferenceValueMapping Properties

## 1. Table of ExternalReferenceValueMapping System Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:reference-data\-\-ExternalReferenceValueMapping:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--ExternalReferenceValueMapping:75b9d0e6-1257-57d3-a581-ae82aa314297|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--ExternalReferenceValueMapping:1.0.0|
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


## 2. Table of ExternalReferenceValueMapping Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.0](../abstract/AbstractCommonResources.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 3. Table of ExternalReferenceValueMapping Data Properties, Section AbstractReferenceType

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


## 4. Table of ExternalReferenceValueMapping Data Properties, Section IndividualProperties


### 4.1. Table of ExternalReferenceValueMapping Data Properties, Section data

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.NamespaceID<br> &rarr; [ExternalCatalogNamespace](ExternalCatalogNamespace.1.0.0.md)| |string|optional|Catalog Namespace ID|A namespace reference grouping a list of records with the goal of providing unique look-ups by Name/Code. It is strongly recommended to make the NamespaceID's code part of the system property id.|<code>^[\w\-\.]+:reference-data\-\-ExternalCatalogNamespace:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [ExternalCatalogNamespace](ExternalCatalogNamespace.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|partition-id:reference-data--ExternalCatalogNamespace:ExternalSystemXYZ:|
|data.MapStateID<br> &rarr; [CatalogMapStateType](CatalogMapStateType.1.0.0.md)| |string|optional|Map State ID|The mapping status declaring whether the mapping is straight forward, direct (identical) or whether special treatment is required (corrected). Items, which are known not to be mappable are declared as unsupported.|<code>^[\w\-\.]+:reference-data\-\-CatalogMapStateType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [CatalogMapStateType](CatalogMapStateType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|partition-id:reference-data--CatalogMapStateType:identical:|
|data.HasGlobalScope| |boolean|optional|Has Global Scope|A flag — if true — indicating that this mapping has global scope and does not apply to specific external entity types only. If false, the Scope is required. Scope should be made part of the Code and id|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|No|
|data.Scope| |string|optional|Scope|The scope of the mapping — Global if HasGlobalScope is true, or the external entity type name, to which this mapping is exclusively assigned.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


### 4.2. Table of ExternalReferenceValueMapping Data Properties, Section SimpleMap

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data.SimpleMap_| |_object_|_optional_|_Simple Map_|_The external reference value is mapped to a single OSDU reference value in the target OSDU platform instance._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.SimpleMap.TargetKind| |string|optional|Target Kind|Optional, needed if the Scope is not Global: TargetKind defines the record kind in which the PropertyValue is assigned to the PropertyName. The kind does not require the specification of the full semantic version number. If specified, it denotes the first and implicitly higher versions, which are required, typically the version the PropertyValue was added.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:([0-9]+)?(\.)?([0-9]+)?(\.)?([0-9]+)?$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:master-data--Wellbore:|
|data.SimpleMap.PropertyName| |string|optional|Property Name|Optional, needed if the Scope is not Global: PropertyName defines the cumulative path (dot-separated for nested structures, [] denoting arrays), to which the PropertyValue is to be assigned in the target record of kind TargetKind.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.SimpleMap.ReferenceValueID| |string|required|Reference Value ID|Mandatory: the mapped value (reference-data relationship) in the OSDU target platform instance.|<code>^[\w\-\.]+:reference-data\-\-[\w\-\.]+:[\w\-\.\:\%]+:[0-9]*$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


### 4.3. Table of ExternalReferenceValueMapping Data Properties, Section ComplexMappings[]

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data.ComplexMappings[]_| |_object_|_optional_|_Map_|_One external reference value translates into setting multiple reference values (higher normalization in target OSDU platform instance). Fragment Description: This entity is used to provide a mapping of external reference values to the current platform instance reference values. The scope can be global or specific to an external entity type. It can provide simple mappings or complex mappings, which maps the source value to multiple property values — well status and classification is an example for such complex mappings._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_flattened_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.ComplexMappings[].TargetKind| |string|optional|Target Kind|Optional, needed if the Scope is not Global: TargetKind defines the record kind in which the PropertyValue is assigned to the PropertyName. The kind does not require the specification of the full semantic version number. If specified, it denotes the first and implicitly higher versions, which are required, typically the version the PropertyValue was added.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:([0-9]+)?(\.)?([0-9]+)?(\.)?([0-9]+)?$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:master-data--Wellbore:|
|data.ComplexMappings[].PropertyName| |string|optional|Property Name|Optional, needed if the Scope is not Global: PropertyName defines the cumulative path (dot-separated for nested structures, [] denoting arrays), to which the PropertyValue is to be assigned in the target record of kind TargetKind.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.ComplexMappings[].ReferenceValueID| |string|required|Reference Value ID|Mandatory: the mapped value (reference-data relationship) in the OSDU target platform instance.|<code>^[\w\-\.]+:reference-data\-\-[\w\-\.]+:[\w\-\.\:\%]+:[0-9]*$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 5. Table of ExternalReferenceValueMapping Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Reference Values for ExternalReferenceValueMapping

* Status: Published
* Governance: LOCAL
* The table below shows all 17 values in the reference-values repository's manifest.
* Link to the full reference value manifest for &rarr; [ExternalReferenceValueMapping](../../ReferenceValues/Manifests/reference-data/LOCAL/ExternalReferenceValueMapping.1.json).
* Link to the reference value workbook for &rarr; [ExternalReferenceValueMapping.1.xlsx](../../ReferenceValues/Published/ExternalReferenceValueMapping.1.xlsx).

|`id` with prefix `namespace:reference-data--ExternalReferenceValueMapping:`|Code|Name|NameAlias|Description|NamespaceID|HasGlobalScope|Scope|MapStateID|SimpleMap|Source|CommitDate|ComplexMappings|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|EDS.Global.Added|EDS.Global.Added|EDS.Global.Added|-|Example of multiple ResourceCurationStatus mapping records without NameAlias (many records, simpler look-up).|ExternalCatalogNamespace:EDS:|True|Global|CatalogMapStateType:identical:|{<br>&nbsp;&nbsp;"ReferenceValueID":&nbsp;"ResourceCurationStatus:CREATED:"<br>}|Workbook ReferenceValues/Published/ExternalReferenceValueMapping.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|-|
|EDS.Global.Created|EDS.Global.Created|EDS.Global.Created|-|Example of multiple ResourceCurationStatus mapping records without NameAlias (many records, simpler look-up).|ExternalCatalogNamespace:EDS:|True|Global|CatalogMapStateType:identical:|{<br>&nbsp;&nbsp;"ReferenceValueID":&nbsp;"ResourceCurationStatus:CREATED:"<br>}|Workbook ReferenceValues/Published/ExternalReferenceValueMapping.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|-|
|EDS.Global.OFFSHORE|EDS.Global.OFFSHORE|EDS.Global.OFFSHORE|-|Example of multiple OperatingEnvironment mapping records without NameAlias (many records, simpler look-up).|ExternalCatalogNamespace:EDS:|True|Global|CatalogMapStateType:identical:|{<br>&nbsp;&nbsp;"ReferenceValueID":&nbsp;"OperatingEnvironment:Offshore:"<br>}|Workbook ReferenceValues/Published/ExternalReferenceValueMapping.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|-|
|EDS.Global.Offshore|EDS.Global.Offshore|EDS.Global.Offshore|-|Example of multiple OperatingEnvironment mapping records without NameAlias (many records, simpler look-up).|ExternalCatalogNamespace:EDS:|True|Global|CatalogMapStateType:identical:|{<br>&nbsp;&nbsp;"ReferenceValueID":&nbsp;"OperatingEnvironment:Offshore:"<br>}|Workbook ReferenceValues/Published/ExternalReferenceValueMapping.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|-|
|EDS.Global.Off|EDS.Global.Off|EDS.Global.Off|-|Example of multiple OperatingEnvironment mapping records without NameAlias (many records, simpler look-up).|ExternalCatalogNamespace:EDS:|True|Global|CatalogMapStateType:identical:|{<br>&nbsp;&nbsp;"ReferenceValueID":&nbsp;"OperatingEnvironment:Offshore:"<br>}|Workbook ReferenceValues/Published/ExternalReferenceValueMapping.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|-|
|EDS.Global.OFF|EDS.Global.OFF|EDS.Global.OFF|-|Example of multiple OperatingEnvironment mapping records without NameAlias (many records, simpler look-up).|ExternalCatalogNamespace:EDS:|True|Global|CatalogMapStateType:identical:|{<br>&nbsp;&nbsp;"ReferenceValueID":&nbsp;"OperatingEnvironment:Offshore:"<br>}|Workbook ReferenceValues/Published/ExternalReferenceValueMapping.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|-|
|EDS.Global.ONSHORE|EDS.Global.ONSHORE|EDS.Global.ONSHORE|-|Example of multiple OperatingEnvironment mapping records without NameAlias (many records, simpler look-up).|ExternalCatalogNamespace:EDS:|True|Global|CatalogMapStateType:identical:|{<br>&nbsp;&nbsp;"ReferenceValueID":&nbsp;"OperatingEnvironment:Onshore:"<br>}|Workbook ReferenceValues/Published/ExternalReferenceValueMapping.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|-|
|EDS.Global.onshore|EDS.Global.onshore|EDS.Global.onshore|-|Example of multiple OperatingEnvironment mapping records without NameAlias (many records, simpler look-up).|ExternalCatalogNamespace:EDS:|True|Global|CatalogMapStateType:identical:|{<br>&nbsp;&nbsp;"ReferenceValueID":&nbsp;"OperatingEnvironment:Onshore:"<br>}|Workbook ReferenceValues/Published/ExternalReferenceValueMapping.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|-|
|EDS.Global.ON|EDS.Global.ON|EDS.Global.ON|-|Example of multiple OperatingEnvironment mapping records without NameAlias (many records, simpler look-up).|ExternalCatalogNamespace:EDS:|True|Global|CatalogMapStateType:identical:|{<br>&nbsp;&nbsp;"ReferenceValueID":&nbsp;"OperatingEnvironment:Onshore:"<br>}|Workbook ReferenceValues/Published/ExternalReferenceValueMapping.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|-|
|EDS.Global.on|EDS.Global.on|EDS.Global.on|-|Example of multiple OperatingEnvironment mapping records without NameAlias (many records, simpler look-up).|ExternalCatalogNamespace:EDS:|True|Global|CatalogMapStateType:identical:|{<br>&nbsp;&nbsp;"ReferenceValueID":&nbsp;"OperatingEnvironment:Onshore:"<br>}|Workbook ReferenceValues/Published/ExternalReferenceValueMapping.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|-|
|EDS.Global.OpsEnvironment.Offshore|EDS.Global.OpsEnvironment.Offshore|EDS.Global.OpsEnvironment.Offshore|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"OFF"<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"off"<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Off"<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"OFFSHORE"<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"offshore"<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Offshore"<br>&nbsp;&nbsp;}<br>]|Example of a single OperatingEnvironment mapping record with NameAlias (less records, more complex query).|ExternalCatalogNamespace:EDS:|True|Global.OpsEnvironment|CatalogMapStateType:identical:|{<br>&nbsp;&nbsp;"ReferenceValueID":&nbsp;"OperatingEnvironment:Offshore:"<br>}|Workbook ReferenceValues/Published/ExternalReferenceValueMapping.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|-|
|EDS.Global.OpsEnvironment.Onshore|EDS.Global.OpsEnvironment.Onshore|EDS.Global.OpsEnvironment.Onshore|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"ON"<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"on"<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"On"<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"ONSHORE"<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"onshore"<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Onshore"<br>&nbsp;&nbsp;}<br>]|Example of a single OperatingEnvironment mapping record with NameAlias (less records, more complex query).|ExternalCatalogNamespace:EDS:|True|Global.OpsEnvironment|CatalogMapStateType:identical:|{<br>&nbsp;&nbsp;"ReferenceValueID":&nbsp;"OperatingEnvironment:Onshore:"<br>}|Workbook ReferenceValues/Published/ExternalReferenceValueMapping.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|-|
|EDS.Global.SpudDate|EDS.Global.SpudDate|EDS.Global.SpudDate|-|Example of multiple FacilityEventType mapping records without NameAlias (many records, simpler look-up).|ExternalCatalogNamespace:EDS:|True|Global|CatalogMapStateType:identical:|{<br>&nbsp;&nbsp;"ReferenceValueID":&nbsp;"FacilityEventType:Spud:"<br>}|Workbook ReferenceValues/Published/ExternalReferenceValueMapping.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|-|
|EDS.Global.Spuddet|EDS.Global.Spuddet|EDS.Global.Spuddet|-|Example of multiple FacilityEventType mapping records without NameAlias (many records, simpler look-up).|ExternalCatalogNamespace:EDS:|True|Global|CatalogMapStateType:identical:|{<br>&nbsp;&nbsp;"ReferenceValueID":&nbsp;"FacilityEventType:Spud:"<br>}|Workbook ReferenceValues/Published/ExternalReferenceValueMapping.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|-|
|EDS.Global.TDR|EDS.Global.TDR|EDS.Global.TDR|-|Example of multiple FacilityEventType mapping records without NameAlias (many records, simpler look-up).|ExternalCatalogNamespace:EDS:|True|Global|CatalogMapStateType:identical:|{<br>&nbsp;&nbsp;"ReferenceValueID":&nbsp;"FacilityEventType:TDReached:"<br>}|Workbook ReferenceValues/Published/ExternalReferenceValueMapping.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|-|
|EDS.Global.Well|EDS.Global.Well|EDS.Global.Well|-|Mapping example for an entity type to FacilityType.|ExternalCatalogNamespace:EDS:|True|Global|CatalogMapStateType:identical:|{<br>&nbsp;&nbsp;"ReferenceValueID":&nbsp;"FacilityType:Well:"<br>}|Workbook ReferenceValues/Published/ExternalReferenceValueMapping.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|-|
|EDS.Wellbore.Status.GAS-IDLE|EDS.Wellbore.Status.GAS-IDLE|EDS.Wellbore.Status.GAS-IDLE|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Gas-Idle"<br>&nbsp;&nbsp;}<br>]|Example for a complex mapping record from one source value to multiple property/value pairs.|ExternalCatalogNamespace:EDS:|False|Wellbore.Status|CatalogMapStateType:identical:|-|Workbook ReferenceValues/Published/ExternalReferenceValueMapping.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"PropertyName":&nbsp;"data.ConditionID",<br>&nbsp;&nbsp;&nbsp;&nbsp;"ReferenceValueID":&nbsp;"WellCondition:Inactive.Idle:",<br>&nbsp;&nbsp;&nbsp;&nbsp;"TargetKind":&nbsp;"osdu:wks:master-data--Wellbore:1.1."<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"PropertyName":&nbsp;"data.LifecyclePhaseID",<br>&nbsp;&nbsp;&nbsp;&nbsp;"ReferenceValueID":&nbsp;"FacilityStateType:Operating:",<br>&nbsp;&nbsp;&nbsp;&nbsp;"TargetKind":&nbsp;"osdu:wks:master-data--Wellbore:1.1."<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"PropertyName":&nbsp;"data.FluidDirectionID",<br>&nbsp;&nbsp;&nbsp;&nbsp;"ReferenceValueID":&nbsp;"WellFluidDirection:Outflow:",<br>&nbsp;&nbsp;&nbsp;&nbsp;"TargetKind":&nbsp;"osdu:wks:master-data--Wellbore:1.1."<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"PropertyName":&nbsp;"data.PrimaryProductTypeID",<br>&nbsp;&nbsp;&nbsp;&nbsp;"ReferenceValueID":&nbsp;"WellProductType:Gas:",<br>&nbsp;&nbsp;&nbsp;&nbsp;"TargetKind":&nbsp;"osdu:wks:master-data--Wellbore:1.1."<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"PropertyName":&nbsp;"data.RoleID",<br>&nbsp;&nbsp;&nbsp;&nbsp;"ReferenceValueID":&nbsp;"WellRole:Produce:",<br>&nbsp;&nbsp;&nbsp;&nbsp;"TargetKind":&nbsp;"osdu:wks:master-data--Wellbore:1.1."<br>&nbsp;&nbsp;}<br>]|


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# ExternalReferenceValueMapping.1.0.0 Usage (Untyped References)

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Referred to by | [AbstractReferenceValueUpgrade.1.0.0](../abstract/AbstractReferenceValueUpgrade.1.0.0.md) | LookUp.AnyReferenceDataRecordID.SupersededBy | one | Untyped relationship |
| Referred to by | [AbstractReferenceValueUpgrade.2.0.0](../abstract/AbstractReferenceValueUpgrade.2.0.0.md) | LookUp.AnyReferenceDataRecordID.SupersededBy | one | Untyped relationship |
| Referred to by | [DataQuality.1.2.0](../work-product-component/DataQuality.1.2.0.md) | EvaluatedRecordID | one | Untyped relationship |
| Referred to by | [DataQuality.1.3.0](../work-product-component/DataQuality.1.3.0.md) | EvaluatedRecordID | one | Untyped relationship |
| Referred to by | [DataQuality.2.0.0](../work-product-component/DataQuality.2.0.0.md) | EvaluatedRecordID | one | Untyped relationship |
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