<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# FlowTestMeasurementType [Status: Accepted]
The kinds of quantities recorded for an instance of a flow test record.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--FlowTestMeasurementType:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M23.0, tag v0.26.0
* Governance Authorities: OSDU
* Reference value type, governance model: OPEN
* Reference value workbook [FlowTestMeasurementType.1.xlsx](../../ReferenceValues/Authoring/FlowTestMeasurementType.1.xlsx)
* Link to &rarr; Proposal workbook [schema-FlowTestMeasurementType.1.0.0.xlsx](../../Proposals/reference-data/schema-FlowTestMeasurementType.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema FlowTestMeasurementType.1.0.0.json](../../Authoring/reference-data/FlowTestMeasurementType.1.0.0.json)
* Link to &rarr; [Generated Schema FlowTestMeasurementType.1.0.0.json](../../Generated/reference-data/FlowTestMeasurementType.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource FlowTestMeasurementType.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/reference-data/FlowTestMeasurementType.1.0.0.json)
* Link to &rarr; [Example Record FlowTestMeasurementType.1.0.0.json](../../Examples/reference-data/FlowTestMeasurementType.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams FlowTestMeasurementType


## Outgoing Relationships for FlowTestMeasurementType

<details><summary>Expand for Outgoing reference-data Relationships for included Fragments</summary>

| Outgoing reference-data Relationships for included Fragments |
|:----:|
| ![AbstractSystemProperties](../_diagrams/FragmentRelations/AbstractSystemProperties.1.0.0.png) |
| ![AbstractCommonResources](../_diagrams/FragmentRelations/AbstractCommonResources.1.0.0.png) |
| ![AbstractReferenceType](../_diagrams/FragmentRelations/AbstractReferenceType.1.0.0.png) |

</details>

![FlowTestMeasurementType](../_diagrams/reference-data/FlowTestMeasurementType.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## FlowTestMeasurementType Referenced by other Entities

![FlowTestMeasurementType](../_diagrams/reference-data/FlowTestMeasurementType.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# FlowTestMeasurementType Properties

## 1. Table of FlowTestMeasurementType System Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:reference-data\-\-FlowTestMeasurementType:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--FlowTestMeasurementType:51a5639f-399c-5d05-a093-07131f26cd61|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--FlowTestMeasurementType:1.0.0|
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


## 2. Table of FlowTestMeasurementType Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.0](../abstract/AbstractCommonResources.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 3. Table of FlowTestMeasurementType Data Properties, Section AbstractReferenceType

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


## 4. Table of FlowTestMeasurementType Data Properties, Section IndividualProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|_data.PropertyType_|_[AbstractPropertyType.1.0.0](../abstract/AbstractPropertyType.1.0.0.md)_|_object_|_optional_|_AbstractPropertyType_|_mapping to the master property type record Fragment Description: A nested object holding the relationship to a PropertyType by id (uuid) and a derived, human-readable name._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.PropertyType.PropertyTypeID<br> &rarr; [PropertyType](PropertyType.1.0.0.md)|[AbstractPropertyType.1.0.0](../abstract/AbstractPropertyType.1.0.0.md)|string|optional|Property Type ID|The relationship to the PropertyType reference data item, typically containing an Energistics PWLS 3 uuid. For better traceability and usability the property name is to be populated in the Name property.|<code>^[\w\-\.]+:reference-data\-\-PropertyType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [PropertyType](PropertyType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--PropertyType:ace68d4c-7400-431d-9a33-0541b8bfc4b4:|
|data.PropertyType.Name|[AbstractPropertyType.1.0.0](../abstract/AbstractPropertyType.1.0.0.md)|string|optional|Name|The name of the PropertyType, de-normalized, derived from the record referenced in PropertyTypeID.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|{"RelationshipPropertyName": "PropertyTypeID", "TargetPropertyName": "Name"}|(No natural key)|dip azimuth|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 5. Table of FlowTestMeasurementType Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Reference Values for FlowTestMeasurementType

* Status: Authoring
* Governance: OPEN
* The table below shows all 55 values in the reference-values repository's manifest.
* Link to the full reference value manifest for &rarr; [FlowTestMeasurementType](../../ReferenceValues/Manifests/reference-data/OPEN/FlowTestMeasurementType.1.json).
* Link to the reference value workbook for &rarr; [FlowTestMeasurementType.1.xlsx](../../ReferenceValues/Authoring/FlowTestMeasurementType.1.xlsx).

|`id` with prefix `namespace:reference-data--FlowTestMeasurementType:`|Code|Name|Alias|Description|AttributionAuthority|AttributionPublication|AttributionRevision|PropertyType|(COMPANY: insert comment)|Source|CommitDate|NameAlias|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|AmbientTemperature|AmbientTemperature|Ambient Temperature|-|-|The Open Group|OSDU Data Platform|1.0.0|-|-|Workbook ReferenceValues/Authoring/FlowTestMeasurementType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|-|
|AnnulusPressure|AnnulusPressure|Annulus Pressure|-|Annulus (casing) pressure measured during the flow test|The Open Group|OSDU Data Platform|1.0.0|{<br>&nbsp;&nbsp;"Name":&nbsp;"annulus&nbsp;pressure",<br>&nbsp;&nbsp;"PropertyTypeID":&nbsp;"PropertyType:f0eb380f-345a-4530-913c-7d608429c4c1:"<br>}|Proposed description from Chevron|Workbook ReferenceValues/Authoring/FlowTestMeasurementType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|-|
|AnnulusTemperature|AnnulusTemperature|Annulus Temperature|-|Annulus (casing) temperature measured during the flow test|The Open Group|OSDU Data Platform|1.0.0|{<br>&nbsp;&nbsp;"Name":&nbsp;"annulus&nbsp;temperature",<br>&nbsp;&nbsp;"PropertyTypeID":&nbsp;"PropertyType:91676718-1e9d-4b96-a264-f27398990701:"<br>}|Proposed description from Chevron|Workbook ReferenceValues/Authoring/FlowTestMeasurementType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|-|
|APIGravity|APIGravity|API Gravity|-|A specific gravity scale developed by the American Petroleum Institute (API) for measuring the relative density of various petroleum liquids, expressed in degrees|The Open Group|OSDU Data Platform|1.0.0|-|Proposed description from Chevron|Workbook ReferenceValues/Authoring/FlowTestMeasurementType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|-|
|BasicSedimentAndWater|BasicSedimentAndWater|Basic Sediment and Water|-|This is the measurement of sediment and water in the raw hydrocarbon liquid from the flow test.|The Open Group|OSDU Data Platform|1.0.0|{<br>&nbsp;&nbsp;"Name":&nbsp;"sediment&nbsp;and&nbsp;water",<br>&nbsp;&nbsp;"PropertyTypeID":&nbsp;"PropertyType:ffa5f462-4c56-4699-8cff-a212eb08a5c5:"<br>}|Proposed description from Chevron|Workbook ReferenceValues/Authoring/FlowTestMeasurementType.1.0.0.xlsx; commit SHA 9ddf8d3f.|2024-01-31T14:11:19+00:00|-|
|BottomHolePressure|BottomHolePressure|Bottom Hole Pressure|-|Bottom Hole pressure measured during the flow test|The Open Group|OSDU Data Platform|1.0.0|{<br>&nbsp;&nbsp;"Name":&nbsp;"bottomhole&nbsp;pressure",<br>&nbsp;&nbsp;"PropertyTypeID":&nbsp;"PropertyType:92874394-b7ab-4eac-afef-c0110ceecd12:"<br>}|Proposed description from Chevron|Workbook ReferenceValues/Authoring/FlowTestMeasurementType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|-|
|BottomHoleTemperature|BottomHoleTemperature|Bottom Hole Temperature|-|Bottom Hole temperature measured during the flow test|The Open Group|OSDU Data Platform|1.0.0|{<br>&nbsp;&nbsp;"Name":&nbsp;"bottomhole&nbsp;temperature",<br>&nbsp;&nbsp;"PropertyTypeID":&nbsp;"PropertyType:d90efd16-84cd-4883-99b0-69b9d89d80aa:"<br>}|Proposed description from Chevron|Workbook ReferenceValues/Authoring/FlowTestMeasurementType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|-|
|CondensateGasRatio|CondensateGasRatio|Condensate Gas Ratio|-|The ratio of condensate to gas|The Open Group|OSDU Data Platform|1.0.0|-|Proposed description from Chevron|Workbook ReferenceValues/Authoring/FlowTestMeasurementType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|-|
|FlowlinePressure|FlowlinePressure|Flow line Pressure|-|Flowline pressure measured during the flow test|The Open Group|OSDU Data Platform|1.0.0|-|Proposed description from Chevron|Workbook ReferenceValues/Authoring/FlowTestMeasurementType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|-|
|FlowlineTemperature|FlowlineTemperature|Flowline Temperature|-|Flowline temperature measured during the flow test|The Open Group|OSDU Data Platform|1.0.0|-|Proposed description from Chevron|Workbook ReferenceValues/Authoring/FlowTestMeasurementType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|-|
|GasLiftChokeSize|GasLiftChokeSize|Gas Lift Choke Size|-|Choke size of the Gas Lift Choke installed on the well being tested|The Open Group|OSDU Data Platform|1.0.0|-|Proposed description from Chevron|Workbook ReferenceValues/Authoring/FlowTestMeasurementType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|-|
|GasLiftPressure|GasLiftPressure|Gas Lift Pressure|-|Gas Lift pressure measured during the flow test|The Open Group|OSDU Data Platform|1.0.0|-|Proposed description from Chevron|Workbook ReferenceValues/Authoring/FlowTestMeasurementType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|-|
|GasLiftRate|GasLiftRate|Gas Lift Rate|-|Rate of gas introduced into the well for assisting flow to the surface, as measured during the flow test. Used for determining formation (net) gas produced vs. raw gas measured by the flow test.|The Open Group|OSDU Data Platform|1.0.0|-|Proposed description from Chevron|Workbook ReferenceValues/Authoring/FlowTestMeasurementType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|-|
|GasLiftTemperature|GasLiftTemperature|Gas Lift Temperature|-|Gas Lift temperature measured during the flow test|The Open Group|OSDU Data Platform|1.0.0|-|Proposed description from Chevron|Workbook ReferenceValues/Authoring/FlowTestMeasurementType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|-|
|GasLiquidRatio|GasLiquidRatio|Gas Liquid Ratio|-|The ratio of gas to liquids (oil and water)|The Open Group|OSDU Data Platform|1.0.0|{<br>&nbsp;&nbsp;"Name":&nbsp;"gas&nbsp;liquid&nbsp;ratio",<br>&nbsp;&nbsp;"PropertyTypeID":&nbsp;"PropertyType:4d67c58f-7901-4341-bf80-cbdbe4cedbbb:"<br>}|Proposed description from Chevron|Workbook ReferenceValues/Authoring/FlowTestMeasurementType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|-|
|GasOilRatio|GasOilRatio|Gas Oil Ratio|-|The ratio of gas to oil|The Open Group|OSDU Data Platform|1.0.0|{<br>&nbsp;&nbsp;"Name":&nbsp;"gas&nbsp;oil&nbsp;ratio",<br>&nbsp;&nbsp;"PropertyTypeID":&nbsp;"PropertyType:6e934bfe-6175-4cc6-90cd-714160e4c84f:"<br>}|Proposed description from Chevron|Workbook ReferenceValues/Authoring/FlowTestMeasurementType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|-|
|GasSpecificGravity|GasSpecificGravity|Gas Specific Gravity|-|A specific gravity scale for measuring the density of gas relative to air at standard conditions.|The Open Group|OSDU Data Platform|1.0.0|-|-|Workbook ReferenceValues/Authoring/FlowTestMeasurementType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|-|
|NetAdjustedCondensateRate|NetAdjustedCondensateRate|Net Adjusted Condensate Rate|-|Condensate rate measured as a liquid at standard conditions resulting from mass transfer from the oil to gas phase, and/or change of state from gaseous to liquid as the gas phase migrates from flow line conditions to standard conditions|The Open Group|OSDU Data Platform|1.0.0|{<br>&nbsp;&nbsp;"Name":&nbsp;"condensate&nbsp;flowrate",<br>&nbsp;&nbsp;"PropertyTypeID":&nbsp;"PropertyType:b1d898a6-4692-4ed1-987a-eb515b89ee95:"<br>}|-|Workbook ReferenceValues/Authoring/FlowTestMeasurementType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|-|
|NetAdjustedCondensateVolume|NetAdjustedCondensateVolume|Net Adjusted Condensate Volume|-|Condensate volume measured as a liquid at standard conditions resulting from mass transfer from the oil to gas phase, and/or change of state from gaseous to liquid as the gas phase migrates from flow line conditions to standard conditions|The Open Group|OSDU Data Platform|1.0.0|-|Proposed description from Chevron|Workbook ReferenceValues/Authoring/FlowTestMeasurementType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|-|
|NetAdjustedGasRate|NetAdjustedGasRate|Net Adjusted Gas Rate|-|Gas rate at standard conditions, inclusive of any dissolved gas coming from the oil phase, and less any gaseous hydrocarbon liquids as they separate out as condensate|The Open Group|OSDU Data Platform|1.0.0|-|-|Workbook ReferenceValues/Authoring/FlowTestMeasurementType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|-|
|NetAdjustedGasVolume|NetAdjustedGasVolume|Net Adjusted Gas Volume|-|Gas volume at standard conditions, inclusive of any dissolved gas coming from the oil phase, and less any gaseous hydrocarbon liquids as they separate out as condensate|The Open Group|OSDU Data Platform|1.0.0|-|-|Workbook ReferenceValues/Authoring/FlowTestMeasurementType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|-|
|NetAdjustedLiquidRate|NetAdjustedLiquidRate|Net Adjusted Liquid Rate|-|Sum of the hydrocarbon liquid (oil), and non-hydrocarbon liquid (water) rates at standard conditions, less any service fluids, and inclusive of any condensate liquid from the gas phase|The Open Group|OSDU Data Platform|1.0.0|-|-|Workbook ReferenceValues/Authoring/FlowTestMeasurementType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|-|
|NetAdjustedLiquidVolume|NetAdjustedLiquidVolume|Net Adjusted Liquid Volume|-|Sum of the hydrocarbon liquid (oil), and non-hydrocarbon liquid (water) volumes at standard conditions, less any service fluids, and inclusive of any condensate liquid from the gas phase|The Open Group|OSDU Data Platform|1.0.0|-|-|Workbook ReferenceValues/Authoring/FlowTestMeasurementType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|-|
|NetAdjustedOilRate|NetAdjustedOilRate|Net Adjusted Oil Rate|-|Oil rate at standard conditions, less any dissolved gas coming out of solution, and less any gaseous hydrocarbon liquids as they separate out as condensate.|The Open Group|OSDU Data Platform|1.0.0|-|-|Workbook ReferenceValues/Authoring/FlowTestMeasurementType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|-|
|NetAdjustedOilVolume|NetAdjustedOilVolume|Net Adjusted Oil Volume|-|Oil volume at standard conditions, less any dissolved gas coming out of solution, and less any gaseous hydrocarbon liquids as they separate out as condensate.|The Open Group|OSDU Data Platform|1.0.0|-|-|Workbook ReferenceValues/Authoring/FlowTestMeasurementType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|-|
|NetAdjustedWaterRate|NetAdjustedWaterRate|Net Adjusted Water Rate|-|Net Water rate at standard conditions.|The Open Group|OSDU Data Platform|1.0.0|-|-|Workbook ReferenceValues/Authoring/FlowTestMeasurementType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|-|
|NetAdjustedWaterVolume|NetAdjustedWaterVolume|Net Adjusted Water Volume|-|Net Water volume at standard conditions.|The Open Group|OSDU Data Platform|1.0.0|-|-|Workbook ReferenceValues/Authoring/FlowTestMeasurementType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|-|
|NetCondensateRate|NetCondensateRate|NetCondensateRate|-|Condensate rate at flow line conditions, less service fluids, water, and Base Sediment and Water (BSW).|The Open Group|OSDU Data Platform|1.0.0|{<br>&nbsp;&nbsp;"Name":&nbsp;"condensate&nbsp;flowrate",<br>&nbsp;&nbsp;"PropertyTypeID":&nbsp;"PropertyType:b1d898a6-4692-4ed1-987a-eb515b89ee95:"<br>}|Proposed description from Chevron|Workbook ReferenceValues/Authoring/FlowTestMeasurementType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|-|
|NetCondensateVolume|NetCondensateVolume|Net Condensate Volume|-|Condensate volume at flow line conditions, less service fluids, water, and Base Sediment and Water (BSW).|The Open Group|OSDU Data Platform|1.0.0|-|Proposed description from Chevron|Workbook ReferenceValues/Authoring/FlowTestMeasurementType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|-|
|NetGasRate|NetGasRate|Net Gas Rate|-|Gas rate at flow line conditions, less any introduced gas from gas lift. Also known as Formation Gas|The Open Group|OSDU Data Platform|1.0.0|-|-|Workbook ReferenceValues/Authoring/FlowTestMeasurementType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|-|
|NetGasVolume|NetGasVolume|Net Gas Volume|-|Gas volume at flow line conditions, less any introduced gas from gas lift. Also known as Formation Gas|The Open Group|OSDU Data Platform|1.0.0|-|Proposed description from Chevron|Workbook ReferenceValues/Authoring/FlowTestMeasurementType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Formation&nbsp;Gas&nbsp;Volume"<br>&nbsp;&nbsp;}<br>]|
|NetLiquidRate|NetLiquidRate|Net Liquid Rate|-|Sum of the hydrocarbon liquid (oil), and non-hydrocarbon liquid (water) rates at flow line conditions, less any service fluids.|The Open Group|OSDU Data Platform|1.0.0|-|-|Workbook ReferenceValues/Authoring/FlowTestMeasurementType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|-|
|NetLiquidVolume|NetLiquidVolume|Net Liquid Volume|-|Sum of the hydrocarbon liquid (oil), and non-hydrocarbon liquid (water) volumes at flow line conditions, less any service fluids.|The Open Group|OSDU Data Platform|1.0.0|-|-|Workbook ReferenceValues/Authoring/FlowTestMeasurementType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|-|
|NetOilRate|NetOilRate|Net Oil Rate|-|Oil rate at flow line conditions, less service fluids, water, and Base Sediment and Water (BSW).|The Open Group|OSDU Data Platform|1.0.0|{<br>&nbsp;&nbsp;"Name":&nbsp;"oil&nbsp;flowrate",<br>&nbsp;&nbsp;"PropertyTypeID":&nbsp;"PropertyType:4f707e4f-2e8f-4762-8d58-1d4d951a49d0:"<br>}|Proposed description from Chevron|Workbook ReferenceValues/Authoring/FlowTestMeasurementType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|-|
|NetOilVolume|NetOilVolume|Net Oil Volume|-|Oil volume at flow line conditions, less service fluids, water, and Base Sediment and Water (BSW).|The Open Group|OSDU Data Platform|1.0.0|-|Proposed description from Chevron|Workbook ReferenceValues/Authoring/FlowTestMeasurementType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|-|
|NetWaterRate|NetWaterRate|Net Water Rate|-|Water rate at flow line conditions, inclusive of water coming from the oil phase.|The Open Group|OSDU Data Platform|1.0.0|-|-|Workbook ReferenceValues/Authoring/FlowTestMeasurementType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|-|
|NetWaterVolume|NetWaterVolume|Net Water Volume|-|Water volume at flow line conditions, inclusive of water coming from the oil phase.|The Open Group|OSDU Data Platform|1.0.0|-|-|Workbook ReferenceValues/Authoring/FlowTestMeasurementType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|-|
|ProductionChokeSize|ProductionChokeSize|Test Choke Size|-|Size of the choke used in the flow test.|The Open Group|OSDU Data Platform|1.0.0|{<br>&nbsp;&nbsp;"Name":&nbsp;"choke&nbsp;size",<br>&nbsp;&nbsp;"PropertyTypeID":&nbsp;"PropertyType:ee2738b4-29bd-459e-bfe2-581ed2b12f57:"<br>}|Proposed description from Chevron|Workbook ReferenceValues/Authoring/FlowTestMeasurementType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|-|
|RawCondensateRate|RawCondensateRate|Raw Condensate Rate|-|Condensate rate as measured by the test device, at flow line conditions, and before removal of service fluids, water, and Base Sediment and Water (BSW).|The Open Group|OSDU Data Platform|1.0.0|{<br>&nbsp;&nbsp;"Name":&nbsp;"condensate&nbsp;flowrate",<br>&nbsp;&nbsp;"PropertyTypeID":&nbsp;"PropertyType:b1d898a6-4692-4ed1-987a-eb515b89ee95:"<br>}|-|Workbook ReferenceValues/Authoring/FlowTestMeasurementType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|-|
|RawCondensateVolume|RawCondensateVolume|Raw Condensate Volume|-|Condensate volume as measured by the test device, at flow line conditions, and before removal of service fluids, water, and Base Sediment and Water (BSW).|The Open Group|OSDU Data Platform|1.0.0|-|-|Workbook ReferenceValues/Authoring/FlowTestMeasurementType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|-|
|RawGasRate|RawGasRate|Raw Gas Rate|-|Gas rate as measured by the test device, at flow line conditions, and before removal of any introduced gas from gas lift for example, or gaseous hydrocarbon liquids, i.e. condensate.|The Open Group|OSDU Data Platform|1.0.0|{<br>&nbsp;&nbsp;"Name":&nbsp;"gas&nbsp;flowrate",<br>&nbsp;&nbsp;"PropertyTypeID":&nbsp;"PropertyType:1831900d-3578-4045-8d36-d2757ac9ab18:"<br>}|Proposed description from Chevron|Workbook ReferenceValues/Authoring/FlowTestMeasurementType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|-|
|RawGasVolume|RawGasVolume|Raw Gas Volume|-|Gas volume as measured by the test device, at flow line conditions, and before removal of any introduced gas from gas lift for example, or gaseous hydrocarbon liquids, i.e. condensate.|The Open Group|OSDU Data Platform|1.0.0|{<br>&nbsp;&nbsp;"Name":&nbsp;"gas&nbsp;production&nbsp;volume",<br>&nbsp;&nbsp;"PropertyTypeID":&nbsp;"PropertyType:2dce4152-662f-4de7-b85c-ac8b374ddb55:"<br>}|Proposed description from Chevron|Workbook ReferenceValues/Authoring/FlowTestMeasurementType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|-|
|RawLiquidRate|RawLiquidRate|Raw Liquid Rate|-|Sum of the hydrocarbon liquid (oil), and non-hydrocarbon liquid (water) rates as measured by the test device, at flow line conditions|The Open Group|OSDU Data Platform|1.0.0|-|-|Workbook ReferenceValues/Authoring/FlowTestMeasurementType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|-|
|RawLiquidVolume|RawLiquidVolume|Raw Liquid Volume|-|Sum of the hydrocarbon liquid (oil), and non-hydrocarbon liquid (water) volumes as measured by the test device, at flow line conditions|The Open Group|OSDU Data Platform|1.0.0|{<br>&nbsp;&nbsp;"Name":&nbsp;"liquid&nbsp;production&nbsp;volume",<br>&nbsp;&nbsp;"PropertyTypeID":&nbsp;"PropertyType:c3955d31-19ba-4e9b-bb31-aad6bd76c6fa:"<br>}|Proposed description from Chevron|Workbook ReferenceValues/Authoring/FlowTestMeasurementType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|-|
|RawOilRate|RawOilRate|Raw Oil Rate|-|Oil rate as measured by the test device, at flow line conditions, and before removal of service fluids, water, and Base Sediment and Water (BSW).|The Open Group|OSDU Data Platform|1.0.0|-|-|Workbook ReferenceValues/Authoring/FlowTestMeasurementType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|-|
|RawOilVolume|RawOilVolume|Raw Oil Volume|-|Oil volume as measured by the test device, at flow line conditions, and before removal of service fluids, water, and Base Sediment and Water (BSW).|The Open Group|OSDU Data Platform|1.0.0|-|Proposed description from Chevron|Workbook ReferenceValues/Authoring/FlowTestMeasurementType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|-|
|RawWaterRate|RawWaterRate|Raw Water Rate|-|Water rate as measured by the test device, at flow line conditions.|The Open Group|OSDU Data Platform|1.0.0|{<br>&nbsp;&nbsp;"Name":&nbsp;"water&nbsp;flowrate",<br>&nbsp;&nbsp;"PropertyTypeID":&nbsp;"PropertyType:516ba49d-01c1-4869-81fb-56ec7ce80c54:"<br>}|Proposed description from Chevron|Workbook ReferenceValues/Authoring/FlowTestMeasurementType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|-|
|RawWaterVolume|RawWaterVolume|Raw Water Volume|-|Water volume as measured by the test device, at flow line conditions.|The Open Group|OSDU Data Platform|1.0.0|-|Proposed description from Chevron|Workbook ReferenceValues/Authoring/FlowTestMeasurementType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|-|
|TestDevicePressure|TestDevicePressure|Test Device Pressure|-|Test Device pressure measured during the flow test.|The Open Group|OSDU Data Platform|1.0.0|-|Proposed description from Chevron|Workbook ReferenceValues/Authoring/FlowTestMeasurementType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|-|
|TestDeviceTemperature|TestDeviceTemperature|Test Device Temperature|-|Test Device temperature measured during the flow test|The Open Group|OSDU Data Platform|1.0.0|-|Proposed description from Chevron|Workbook ReferenceValues/Authoring/FlowTestMeasurementType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|-|
|WaterCut|WaterCut|WaterCut|-|The ratio of water to liquids|The Open Group|OSDU Data Platform|1.0.0|{<br>&nbsp;&nbsp;"Name":&nbsp;"water&nbsp;cut",<br>&nbsp;&nbsp;"PropertyTypeID":&nbsp;"PropertyType:cd9fe5cf-983f-4951-8e8e-ea0697507556:"<br>}|Proposed description from Chevron|Workbook ReferenceValues/Authoring/FlowTestMeasurementType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|-|
|WaterInjectionPressure|WaterInjectionPressure|Water Injection Pressure|-|Water injection pressure measured during the flow test.|The Open Group|OSDU Data Platform|1.0.0|-|Proposed description from Chevron|Workbook ReferenceValues/Authoring/FlowTestMeasurementType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|-|
|WaterInjectionRate|WaterInjectionRate|Water Injection Rate|-|Rate of water injected into the subsurface from the surface for enhanced recovery of hydrocarbon from the formation, as measured during the flow test.|The Open Group|OSDU Data Platform|1.0.0|-|Proposed description from Chevron|Workbook ReferenceValues/Authoring/FlowTestMeasurementType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|-|
|WellheadPressure|WellheadPressure|Wellhead Pressure|-|Wellhead (tubing) pressure measured during the flow test|The Open Group|OSDU Data Platform|1.0.0|{<br>&nbsp;&nbsp;"Name":&nbsp;"wellhead&nbsp;pressure",<br>&nbsp;&nbsp;"PropertyTypeID":&nbsp;"PropertyType:aa8ae951-0cb2-4663-916b-625bd14dc589:"<br>}|Proposed description from Chevron|Workbook ReferenceValues/Authoring/FlowTestMeasurementType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|-|
|WellheadTemperature|WellheadTemperature|Wellhead Temperature|-|Wellhead (tubing) temperature measured during the flow test|The Open Group|OSDU Data Platform|1.0.0|{<br>&nbsp;&nbsp;"Name":&nbsp;"wellhead&nbsp;temperature",<br>&nbsp;&nbsp;"PropertyTypeID":&nbsp;"PropertyType:cc3e3f84-8a9a-456c-bc21-4f10b770d66d:"<br>}|Proposed description from Chevron|Workbook ReferenceValues/Authoring/FlowTestMeasurementType.1.0.0.xlsx; commit SHA 8252cdf5.|2024-01-30T13:36:33+00:00|-|


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# FlowTestMeasurementType.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Referred to by | [FlowTest.1.0.0](../work-product-component/FlowTest.1.0.0.md) | TestMeasurementIDs[] | many (as array) |  |
| Referred to by | [FlowTest.1.0.0](../work-product-component/FlowTest.1.0.0.md) | TestVariableIDs[] | many (as array) |  |

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# FlowTestMeasurementType.1.0.0 Usage (Untyped References)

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
_**Copyright 2024, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._