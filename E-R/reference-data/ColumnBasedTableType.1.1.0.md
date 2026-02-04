<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# ColumnBasedTableType [Status: Accepted]
ColumnBasedTableType holds the values for the various possible and non exhaustive column based table types.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--ColumnBasedTableType:1.1.0`
* Schema status: PUBLISHED
* First deployed with milestone M23.0, tag v0.26.0
* Governance Authorities: OSDU
* Reference value type, governance model: LOCAL
* Reference value workbook [ColumnBasedTableType.1.xlsx](../../ReferenceValues/Published/ColumnBasedTableType.1.xlsx)
* **Superseded by** &rarr; [`osdu:wks:reference-data--ColumnBasedTableType:1.1.1`](ColumnBasedTableType.1.1.1.md)
* **Migration Guide (M25.5)** [`osdu:wks:reference-data--ColumnBasedTableType:1.1.0` &rarr; `osdu:wks:reference-data--ColumnBasedTableType:1.1.1`](../../Guides/MigrationGuides/M25.5/reference-data--ColumnBasedTableType.1.1.0.md)
* **Migration Guide (M24.2)** [`osdu:wks:reference-data--ColumnBasedTableType:1.1.0`](../../Guides/MigrationGuides/M24.2/reference-data--ColumnBasedTableType.1.1.0.md)
* **Migration Guide (M23.0)** [`osdu:wks:reference-data--ColumnBasedTableType:1.0.0` &rarr; `osdu:wks:reference-data--ColumnBasedTableType:1.1.0`](../../Guides/MigrationGuides/M23.0/reference-data--ColumnBasedTableType.1.0.0.md)
* Link to &rarr; Proposal workbook [schema-ColumnBasedTableType.1.1.0.xlsx](../../Proposals/reference-data/schema-ColumnBasedTableType.1.1.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema ColumnBasedTableType.1.1.0.json](../../Authoring/reference-data/ColumnBasedTableType.1.1.0.json)
* Link to &rarr; [Generated Schema ColumnBasedTableType.1.1.0.json](../../Generated/reference-data/ColumnBasedTableType.1.1.0.json)
* Link to &rarr; [Community Schema Registration Resource ColumnBasedTableType.1.1.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/reference-data/ColumnBasedTableType.1.1.0.json)
* Link to &rarr; [Example Record ColumnBasedTableType.1.1.0.json](../../Examples/reference-data/ColumnBasedTableType.1.1.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams ColumnBasedTableType


## Outgoing Relationships for ColumnBasedTableType

<details><summary>Expand for Outgoing reference-data Relationships for included Fragments</summary>

| Outgoing reference-data Relationships for included Fragments |
|:----:|
| ![AbstractSystemProperties](../_diagrams/FragmentRelations/AbstractSystemProperties.1.0.0.png) |
| ![AbstractCommonResources](../_diagrams/FragmentRelations/AbstractCommonResources.1.0.0.png) |
| ![AbstractReferenceType](../_diagrams/FragmentRelations/AbstractReferenceType.1.0.0.png) |

</details>

![ColumnBasedTableType](../_diagrams/reference-data/ColumnBasedTableType.1.1.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## ColumnBasedTableType Referenced by other Entities

![ColumnBasedTableType](../_diagrams/reference-data/ColumnBasedTableType.1.1.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# ColumnBasedTableType Properties

## 1. Table of ColumnBasedTableType System Properties (Version 1.1.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:reference-data\-\-ColumnBasedTableType:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--ColumnBasedTableType:bb9db23e-7544-5a81-a861-b77f99178e82|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--ColumnBasedTableType:1.1.0|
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


## 2. Table of ColumnBasedTableType Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.0](../abstract/AbstractCommonResources.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 3. Table of ColumnBasedTableType Data Properties, Section AbstractReferenceType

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


## 4. Table of ColumnBasedTableType Data Properties, Section IndividualProperties


### 4.1. Table of ColumnBasedTableType Data Properties, Section data

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


### 4.2. Table of ColumnBasedTableType Data Properties, Section KeyColumns[]

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data.KeyColumns[]_|_[AbstractReferencePropertyType.1.2.0](../abstract/AbstractReferencePropertyType.1.2.0.md)_|_object_|_optional_|_AbstractReferencePropertyType_|_A columns whose values are considered as keys/indices. Fragment Description: The purpose of this schema is best understood in the context of a columnar dataset: the AbstractReferencePropertyType describes a column in a columnar dataset by declaring its value type (number, string), a UnitQuantity if the value type is a number, a kind if the string value is actually a relationship to a e.g. reference-data type._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.KeyColumns[].ValueType|[AbstractReferencePropertyType.1.2.0](../abstract/AbstractReferencePropertyType.1.2.0.md)|string|optional|Value Type|The type of value to expect for this reference property, either "number" (floating point number), "integer",  "string", or "boolean".|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|string|
|data.KeyColumns[].ValueCount|[AbstractReferencePropertyType.1.2.0](../abstract/AbstractReferencePropertyType.1.2.0.md)|integer|optional|Value Count|The number of values in a tuple, e.g. For coordinates. The default is 1.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|1|
|data.KeyColumns[].UnitOfMeasureID<br> &rarr; [UnitOfMeasure](UnitOfMeasure.1.0.0.md)|[AbstractReferencePropertyType.1.2.0](../abstract/AbstractReferencePropertyType.1.2.0.md)|string|optional|Unit of Measure ID|Only populated of the ValueType is "number". It holds the UnitOfMeasure associated with this reference property type. It is a relationship to a UnitOfMeasure record. If the UnitQuantityID and/or PropertyType.PropertyTypeID are populated in addition to UnitOfMeasureID, the referenced records must finally share the same dimension code. See Schema Usage Guide 'Unit of Measure Foundation'.|<code>^[\w\-\.]+:reference-data\-\-UnitOfMeasure:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [UnitOfMeasure](UnitOfMeasure.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--UnitOfMeasure:dega:|
|data.KeyColumns[].UnitQuantityID<br> &rarr; [UnitQuantity](UnitQuantity.1.0.0.md)|[AbstractReferencePropertyType.1.2.0](../abstract/AbstractReferencePropertyType.1.2.0.md)|string|optional|Unit Quantity ID|Only populated of the ValueType is "number". It holds the UnitQuantity associated with this reference property type. It is a relationship to UnitQuantity record.|<code>^[\w\-\.]+:reference-data\-\-UnitQuantity:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [UnitQuantity](UnitQuantity.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--UnitQuantity:plane%20angle:|
|_data.KeyColumns[].PropertyType_|_[AbstractReferencePropertyType.1.2.0](../abstract/AbstractReferencePropertyType.1.2.0.md) [AbstractPropertyType.1.0.0](../abstract/AbstractPropertyType.1.0.0.md)_|_object_|_optional_|_AbstractPropertyType_|_It holds the PropertyType associated with this reference property type, further defining the semantics of the value. It contains a relationship to PropertyType record and its (de-normalized) name. String or number values can represent e.g. A date or a time by referring to the respective PropertyType record id. Fragment Description: A nested object holding the relationship to a PropertyType by id (uuid) and a derived, human-readable name._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.KeyColumns[].PropertyType.PropertyTypeID<br> &rarr; [PropertyType](PropertyType.1.0.0.md)|[AbstractReferencePropertyType.1.2.0](../abstract/AbstractReferencePropertyType.1.2.0.md) [AbstractPropertyType.1.0.0](../abstract/AbstractPropertyType.1.0.0.md)|string|optional|Property Type ID|The relationship to the PropertyType reference data item, typically containing an Energistics PWLS 3 uuid. For better traceability and usability the property name is to be populated in the Name property.|<code>^[\w\-\.]+:reference-data\-\-PropertyType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [PropertyType](PropertyType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--PropertyType:ace68d4c-7400-431d-9a33-0541b8bfc4b4:|
|data.KeyColumns[].PropertyType.Name|[AbstractReferencePropertyType.1.2.0](../abstract/AbstractReferencePropertyType.1.2.0.md) [AbstractPropertyType.1.0.0](../abstract/AbstractPropertyType.1.0.0.md)|string|optional|Name|The name of the PropertyType, de-normalized, derived from the record referenced in PropertyTypeID.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|{"RelationshipPropertyName": "PropertyTypeID", "TargetPropertyName": "Name"}|(No natural key)|dip azimuth|
|data.KeyColumns[].RelationshipTargetKind|[AbstractReferencePropertyType.1.2.0](../abstract/AbstractReferencePropertyType.1.2.0.md)|string|optional|Relationship Target Kind|Only populated if ValueType=="string" and the values are expected to represent record ids, e.g. to a reference-data type, then this value holds the kind (optionally without the semantic version number).|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:([0-9]+)?(\.)?([0-9]+)?(\.)?([0-9]+)?$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--UnitOfMeasure:|
|_data.KeyColumns[].FacetIDs[]_|_[AbstractReferencePropertyType.1.2.0](../abstract/AbstractReferencePropertyType.1.2.0.md) [AbstractFacet.1.0.0](../abstract/AbstractFacet.1.0.0.md)_|_object_|_optional_|_AbstractFacet_|_Ordered array with: FacetType, FacetRole, both calling specific references  FacetType: Enumerations of the type of additional context about the nature of a property type (it may include conditions, direction, qualifiers, or statistics).   FacetRole: Additional context about the nature of a property type. The purpose of such attribute is to minimize the need to create specialized property types by mutualizing some well known qualifiers such as "maximum", "minimum" which apply to a lot of different property types. Fragment Description: A tuple FacetType, FacetRole, both calling specific references  FacetType: Enumeration of the type of additional context about the nature of a property type (it may include conditions, direction, qualifiers, or statistics).   FacetRole: Additional context about the nature of a property type. The purpose of such attribute is to minimize the need to create specialized property types by mutualizing some well known qualifiers such as "maximum", "minimum" which apply to a lot of different property types._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.KeyColumns[].FacetIDs[].FacetTypeID<br> &rarr; [FacetType](FacetType.1.0.0.md)|[AbstractReferencePropertyType.1.2.0](../abstract/AbstractReferencePropertyType.1.2.0.md) [AbstractFacet.1.0.0](../abstract/AbstractFacet.1.0.0.md)|string|required|Facet Type ID|FacetType: An 'enumeration' of the type of additional context about the nature of a property type (it may include conditions, direction, qualifiers, or statistics).|<code>^[\w\-\.]+:reference-data\-\-FacetType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [FacetType](FacetType.1.0.0.md)|json-pointer|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.KeyColumns[].FacetIDs[].FacetRoleID<br> &rarr; [FacetRole](FacetRole.1.1.0.md)|[AbstractReferencePropertyType.1.2.0](../abstract/AbstractReferencePropertyType.1.2.0.md) [AbstractFacet.1.0.0](../abstract/AbstractFacet.1.0.0.md)|string|required|Facet Role ID|Additional context about the nature of a property type. The purpose of such attribute is to minimize the need to create specialized property types by mutualizing some well known qualifiers such as "maximum", "minimum" which apply to a lot of different property types.|<code>^[\w\-\.]+:reference-data\-\-FacetRole:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [FacetRole](FacetRole.1.1.0.md)|json-pointer|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.KeyColumns[].ColumnName|[AbstractReferencePropertyType.1.2.0](../abstract/AbstractReferencePropertyType.1.2.0.md)|string|optional|Column Name|When describing a table column, e.g., in an associated dataset, this optional property allows the association of the record column definition(s) to dataset table column(s).|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|Dip|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


### 4.3. Table of ColumnBasedTableType Data Properties, Section Columns[]

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data.Columns[]_|_[AbstractReferencePropertyType.1.2.0](../abstract/AbstractReferencePropertyType.1.2.0.md)_|_object_|_optional_|_AbstractReferencePropertyType_|_A common column storing values of a particular property kind. Fragment Description: The purpose of this schema is best understood in the context of a columnar dataset: the AbstractReferencePropertyType describes a column in a columnar dataset by declaring its value type (number, string), a UnitQuantity if the value type is a number, a kind if the string value is actually a relationship to a e.g. reference-data type._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.Columns[].ValueType|[AbstractReferencePropertyType.1.2.0](../abstract/AbstractReferencePropertyType.1.2.0.md)|string|optional|Value Type|The type of value to expect for this reference property, either "number" (floating point number), "integer",  "string", or "boolean".|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|string|
|data.Columns[].ValueCount|[AbstractReferencePropertyType.1.2.0](../abstract/AbstractReferencePropertyType.1.2.0.md)|integer|optional|Value Count|The number of values in a tuple, e.g. For coordinates. The default is 1.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|1|
|data.Columns[].UnitOfMeasureID<br> &rarr; [UnitOfMeasure](UnitOfMeasure.1.0.0.md)|[AbstractReferencePropertyType.1.2.0](../abstract/AbstractReferencePropertyType.1.2.0.md)|string|optional|Unit of Measure ID|Only populated of the ValueType is "number". It holds the UnitOfMeasure associated with this reference property type. It is a relationship to a UnitOfMeasure record. If the UnitQuantityID and/or PropertyType.PropertyTypeID are populated in addition to UnitOfMeasureID, the referenced records must finally share the same dimension code. See Schema Usage Guide 'Unit of Measure Foundation'.|<code>^[\w\-\.]+:reference-data\-\-UnitOfMeasure:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [UnitOfMeasure](UnitOfMeasure.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--UnitOfMeasure:dega:|
|data.Columns[].UnitQuantityID<br> &rarr; [UnitQuantity](UnitQuantity.1.0.0.md)|[AbstractReferencePropertyType.1.2.0](../abstract/AbstractReferencePropertyType.1.2.0.md)|string|optional|Unit Quantity ID|Only populated of the ValueType is "number". It holds the UnitQuantity associated with this reference property type. It is a relationship to UnitQuantity record.|<code>^[\w\-\.]+:reference-data\-\-UnitQuantity:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [UnitQuantity](UnitQuantity.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--UnitQuantity:plane%20angle:|
|_data.Columns[].PropertyType_|_[AbstractReferencePropertyType.1.2.0](../abstract/AbstractReferencePropertyType.1.2.0.md) [AbstractPropertyType.1.0.0](../abstract/AbstractPropertyType.1.0.0.md)_|_object_|_optional_|_AbstractPropertyType_|_It holds the PropertyType associated with this reference property type, further defining the semantics of the value. It contains a relationship to PropertyType record and its (de-normalized) name. String or number values can represent e.g. A date or a time by referring to the respective PropertyType record id. Fragment Description: A nested object holding the relationship to a PropertyType by id (uuid) and a derived, human-readable name._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.Columns[].PropertyType.PropertyTypeID<br> &rarr; [PropertyType](PropertyType.1.0.0.md)|[AbstractReferencePropertyType.1.2.0](../abstract/AbstractReferencePropertyType.1.2.0.md) [AbstractPropertyType.1.0.0](../abstract/AbstractPropertyType.1.0.0.md)|string|optional|Property Type ID|The relationship to the PropertyType reference data item, typically containing an Energistics PWLS 3 uuid. For better traceability and usability the property name is to be populated in the Name property.|<code>^[\w\-\.]+:reference-data\-\-PropertyType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [PropertyType](PropertyType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--PropertyType:ace68d4c-7400-431d-9a33-0541b8bfc4b4:|
|data.Columns[].PropertyType.Name|[AbstractReferencePropertyType.1.2.0](../abstract/AbstractReferencePropertyType.1.2.0.md) [AbstractPropertyType.1.0.0](../abstract/AbstractPropertyType.1.0.0.md)|string|optional|Name|The name of the PropertyType, de-normalized, derived from the record referenced in PropertyTypeID.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|{"RelationshipPropertyName": "PropertyTypeID", "TargetPropertyName": "Name"}|(No natural key)|dip azimuth|
|data.Columns[].RelationshipTargetKind|[AbstractReferencePropertyType.1.2.0](../abstract/AbstractReferencePropertyType.1.2.0.md)|string|optional|Relationship Target Kind|Only populated if ValueType=="string" and the values are expected to represent record ids, e.g. to a reference-data type, then this value holds the kind (optionally without the semantic version number).|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:([0-9]+)?(\.)?([0-9]+)?(\.)?([0-9]+)?$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--UnitOfMeasure:|
|_data.Columns[].FacetIDs[]_|_[AbstractReferencePropertyType.1.2.0](../abstract/AbstractReferencePropertyType.1.2.0.md) [AbstractFacet.1.0.0](../abstract/AbstractFacet.1.0.0.md)_|_object_|_optional_|_AbstractFacet_|_Ordered array with: FacetType, FacetRole, both calling specific references  FacetType: Enumerations of the type of additional context about the nature of a property type (it may include conditions, direction, qualifiers, or statistics).   FacetRole: Additional context about the nature of a property type. The purpose of such attribute is to minimize the need to create specialized property types by mutualizing some well known qualifiers such as "maximum", "minimum" which apply to a lot of different property types. Fragment Description: A tuple FacetType, FacetRole, both calling specific references  FacetType: Enumeration of the type of additional context about the nature of a property type (it may include conditions, direction, qualifiers, or statistics).   FacetRole: Additional context about the nature of a property type. The purpose of such attribute is to minimize the need to create specialized property types by mutualizing some well known qualifiers such as "maximum", "minimum" which apply to a lot of different property types._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.Columns[].FacetIDs[].FacetTypeID<br> &rarr; [FacetType](FacetType.1.0.0.md)|[AbstractReferencePropertyType.1.2.0](../abstract/AbstractReferencePropertyType.1.2.0.md) [AbstractFacet.1.0.0](../abstract/AbstractFacet.1.0.0.md)|string|required|Facet Type ID|FacetType: An 'enumeration' of the type of additional context about the nature of a property type (it may include conditions, direction, qualifiers, or statistics).|<code>^[\w\-\.]+:reference-data\-\-FacetType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [FacetType](FacetType.1.0.0.md)|json-pointer|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Columns[].FacetIDs[].FacetRoleID<br> &rarr; [FacetRole](FacetRole.1.1.0.md)|[AbstractReferencePropertyType.1.2.0](../abstract/AbstractReferencePropertyType.1.2.0.md) [AbstractFacet.1.0.0](../abstract/AbstractFacet.1.0.0.md)|string|required|Facet Role ID|Additional context about the nature of a property type. The purpose of such attribute is to minimize the need to create specialized property types by mutualizing some well known qualifiers such as "maximum", "minimum" which apply to a lot of different property types.|<code>^[\w\-\.]+:reference-data\-\-FacetRole:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [FacetRole](FacetRole.1.1.0.md)|json-pointer|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Columns[].ColumnName|[AbstractReferencePropertyType.1.2.0](../abstract/AbstractReferencePropertyType.1.2.0.md)|string|optional|Column Name|When describing a table column, e.g., in an associated dataset, this optional property allows the association of the record column definition(s) to dataset table column(s).|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|Dip|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 5. Table of ColumnBasedTableType Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Reference Values for ColumnBasedTableType

* **Note:** The example records refer to a newer schema version `osdu:wks:reference-data--ColumnBasedTableType:1.1.1`.
* Status: Published
* Governance: LOCAL
* The table below shows all 5 values in the reference-values repository's manifest.
* Link to the full reference value manifest for &rarr; [ColumnBasedTableType](../../ReferenceValues/Manifests/reference-data/LOCAL/ColumnBasedTableType.1.json).
* Link to the reference value workbook for &rarr; [ColumnBasedTableType.1.xlsx](../../ReferenceValues/Published/ColumnBasedTableType.1.xlsx).

|`id` with prefix `namespace:reference-data--ColumnBasedTableType:`|Code|Name|NameAlias|Description|AttributionAuthority|Columns|KeyColumns|Source|CommitDate|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|AdHoc|AdHoc|Ad Hoc|-|The default column based table type, which defers the column metadata definition to the column based table instances. If a column based table has an absent ColumnBasedTableTypeID value, the default AdHoc applies.|OSDU Data Definitions subcommittee|-|-|Workbook ReferenceValues/Published/ColumnBasedTableType.1.xlsx; commit SHA ff93a83d.|2024-06-29T15:07:19+00:00|
|ColumnBasedTableTemplate|ColumnBasedTableTemplate|Column Based Table Template|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Template"<br>&nbsp;&nbsp;}<br>]|The column metadata are defined via a master-data--ColumnBasedTableTemplate record instead of this record&#x27;s KeyColumns and Columns. The template record is identified via the ColumnBasedTableTemplateID.|OSDU Data Definitions subcommittee|-|-|Workbook ReferenceValues/Published/ColumnBasedTableType.1.xlsx; commit SHA ff93a83d.|2024-06-29T15:07:19+00:00|
|ControlPoints|ControlPoints|SpatialControlPoints|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"ControlPoints"<br>&nbsp;&nbsp;}<br>]|A table of sparse spatial control points consisting of horizontal coordinates (X, Y) and a vertical coordinate (Z) which varies by domain and datum. Used for seismic horizon seed points, fault control points, well planning targets, or other spatial reference locations. The vertical coordinate is defined in the instance based on domain type (time, depth, mixed) and applicable datum.|OSDU Data Definitions subcommittee|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"PropertyType":&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"Name":&nbsp;"x&nbsp;coordinate",<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"PropertyTypeID":&nbsp;"PropertyType:620cec71-5ce3-4ea5-9120-833756b427d7:"<br>&nbsp;&nbsp;&nbsp;&nbsp;},<br>&nbsp;&nbsp;&nbsp;&nbsp;"UnitQuantityID":&nbsp;"UnitQuantity:length:",<br>&nbsp;&nbsp;&nbsp;&nbsp;"ValueCount":&nbsp;1,<br>&nbsp;&nbsp;&nbsp;&nbsp;"ValueType":&nbsp;"number"<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"PropertyType":&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"Name":&nbsp;"y&nbsp;coordinate",<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"PropertyTypeID":&nbsp;"PropertyType:cfcfdb04-02c1-4262-b66b-459b0aab3e8e:"<br>&nbsp;&nbsp;&nbsp;&nbsp;},<br>&nbsp;&nbsp;&nbsp;&nbsp;"UnitQuantityID":&nbsp;"UnitQuantity:length:",<br>&nbsp;&nbsp;&nbsp;&nbsp;"ValueCount":&nbsp;1,<br>&nbsp;&nbsp;&nbsp;&nbsp;"ValueType":&nbsp;"number"<br>&nbsp;&nbsp;}<br>]|-|Workbook ReferenceValues/Published/ColumnBasedTableType.1.xlsx; commit SHA No SHA yet.|-|
|Facies|Facies|Facies|-|A table consisting of a lookup between an integer code and a facies|OSDU Data Definitions subcommittee|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"PropertyType":&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"Name":&nbsp;"facies&nbsp;type",<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"PropertyTypeID":&nbsp;"PropertyType:838b1a9b-2fca-4e2e-aae3-323ef1bc59c7:"<br>&nbsp;&nbsp;&nbsp;&nbsp;},<br>&nbsp;&nbsp;&nbsp;&nbsp;"UnitQuantityID":&nbsp;"UnitQuantity:non-dimensional:",<br>&nbsp;&nbsp;&nbsp;&nbsp;"ValueCount":&nbsp;1,<br>&nbsp;&nbsp;&nbsp;&nbsp;"ValueType":&nbsp;"string"<br>&nbsp;&nbsp;}<br>]|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"PropertyType":&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"Name":&nbsp;"ordinal&nbsp;number",<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"PropertyTypeID":&nbsp;"PropertyType:323df361-784e-4062-a346-ff4ba80a78f0:"<br>&nbsp;&nbsp;&nbsp;&nbsp;},<br>&nbsp;&nbsp;&nbsp;&nbsp;"UnitQuantityID":&nbsp;"UnitQuantity:non-dimensional:",<br>&nbsp;&nbsp;&nbsp;&nbsp;"ValueCount":&nbsp;1,<br>&nbsp;&nbsp;&nbsp;&nbsp;"ValueType":&nbsp;"integer"<br>&nbsp;&nbsp;}<br>]|Workbook ReferenceValues/Published/ColumnBasedTableType.1.xlsx; commit SHA ff93a83d.|2024-06-29T15:07:19+00:00|
|SaturationFunction|SaturationFunction|Saturation Function|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"KrPc"<br>&nbsp;&nbsp;}<br>]|Relative permeability and capillary pressure as a function of saturation. The table is defined with one key column &#x27;saturation&#x27; and three value columns, two &#x27;relative permeability&#x27; columns and one &#x27;capillary pressure&#x27; column. The fluid/gas types involved are not prescribed in the data.Columns[].FacetIDs; this definition is left to the individual table instantiations.|-|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"PropertyType":&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"Name":&nbsp;"relative&nbsp;permeability",<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"PropertyTypeID":&nbsp;"PropertyType:8e3c5579-7efd-40d0-ab03-bc79452dd2db:"<br>&nbsp;&nbsp;&nbsp;&nbsp;},<br>&nbsp;&nbsp;&nbsp;&nbsp;"UnitQuantityID":&nbsp;"UnitQuantity:permeability%20rock:",<br>&nbsp;&nbsp;&nbsp;&nbsp;"ValueCount":&nbsp;1,<br>&nbsp;&nbsp;&nbsp;&nbsp;"ValueType":&nbsp;"number"<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"PropertyType":&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"Name":&nbsp;"relative&nbsp;permeability",<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"PropertyTypeID":&nbsp;"PropertyType:8e3c5579-7efd-40d0-ab03-bc79452dd2db:"<br>&nbsp;&nbsp;&nbsp;&nbsp;},<br>&nbsp;&nbsp;&nbsp;&nbsp;"UnitQuantityID":&nbsp;"UnitQuantity:permeability%20rock:",<br>&nbsp;&nbsp;&nbsp;&nbsp;"ValueCount":&nbsp;1,<br>&nbsp;&nbsp;&nbsp;&nbsp;"ValueType":&nbsp;"number"<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"PropertyType":&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"Name":&nbsp;"capillary&nbsp;pressure",<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"PropertyTypeID":&nbsp;"PropertyType:a816a113-1544-4f58-bc6d-7c030b65627b:"<br>&nbsp;&nbsp;&nbsp;&nbsp;},<br>&nbsp;&nbsp;&nbsp;&nbsp;"UnitQuantityID":&nbsp;"UnitQuantity:pressure:",<br>&nbsp;&nbsp;&nbsp;&nbsp;"ValueCount":&nbsp;1,<br>&nbsp;&nbsp;&nbsp;&nbsp;"ValueType":&nbsp;"number"<br>&nbsp;&nbsp;}<br>]|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"PropertyType":&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"Name":&nbsp;"saturation",<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"PropertyTypeID":&nbsp;"PropertyType:cfe9293f-d5a9-486d-815a-a957cace90b6:"<br>&nbsp;&nbsp;&nbsp;&nbsp;},<br>&nbsp;&nbsp;&nbsp;&nbsp;"UnitQuantityID":&nbsp;"UnitQuantity:dimensionless:",<br>&nbsp;&nbsp;&nbsp;&nbsp;"ValueCount":&nbsp;1,<br>&nbsp;&nbsp;&nbsp;&nbsp;"ValueType":&nbsp;"number"<br>&nbsp;&nbsp;}<br>]|Workbook ReferenceValues/Published/ColumnBasedTableType.1.xlsx; commit SHA ff93a83d.|2024-06-29T15:07:19+00:00|


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# ColumnBasedTableType.1.1.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Referred to by | [AbstractColumnBasedTable.1.0.0](../abstract/AbstractColumnBasedTable.1.0.0.md) | ColumnBasedTableType | one |  |
| Referred to by | [AbstractColumnBasedTable.1.1.0](../abstract/AbstractColumnBasedTable.1.1.0.md) | ColumnBasedTableType | one |  |
| Referred to by | [AbstractColumnBasedTable.1.2.0](../abstract/AbstractColumnBasedTable.1.2.0.md) | ColumnBasedTableType | one |  |
| Referred to by | [AbstractColumnBasedTable.1.2.1](../abstract/AbstractColumnBasedTable.1.2.1.md) | ColumnBasedTableType | one |  |
| Referred to by | [ColumnBasedTable.1.0.0](../work-product-component/ColumnBasedTable.1.0.0.md) | ColumnBasedTableType | one |  |
| Referred to by | [ColumnBasedTable.1.1.0](../work-product-component/ColumnBasedTable.1.1.0.md) | ColumnBasedTableType | one |  |
| Referred to by | [ColumnBasedTable.1.2.0](../work-product-component/ColumnBasedTable.1.2.0.md) | ColumnBasedTableType | one |  |
| Referred to by | [ColumnBasedTable.1.3.0](../work-product-component/ColumnBasedTable.1.3.0.md) | ColumnBasedTableType | one |  |
| Referred to by | [ColumnBasedTable.1.4.0](../work-product-component/ColumnBasedTable.1.4.0.md) | ColumnBasedTableType | one |  |
| Referred to by | [File.TabularData.1.0.0](../dataset/File.TabularData.1.0.0.md) | ColumnBasedTableTypeID | one |  |

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# ColumnBasedTableType.1.1.0 Usage (Untyped References)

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
_**Copyright 2024, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._