<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# SeismicAttributeType [Status: Pending]
Describes the meaning of the seismic sample measurements such as amplitude, phase, dip, azimuth.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--SeismicAttributeType:1.1.0`
* Schema status: DEVELOPMENT
* First deployed with milestone M23.1, tag v0.26.1
* Governance Authorities: SEG,OSDU
* Reference value type, governance model: OPEN
* Reference value workbook [SeismicAttributeType.1.1.0.xlsx](../../ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx)
* **Migration Guide (M23.1)** [`osdu:wks:reference-data--SeismicAttributeType:1.0.0` &rarr; `osdu:wks:reference-data--SeismicAttributeType:1.1.0`](../../Guides/MigrationGuides/M23.1/reference-data--SeismicAttributeType.1.0.0.md)
* Link to &rarr; Proposal workbook [schema-SeismicAttributeType.1.1.0.xlsx](../../Proposals/reference-data/schema-SeismicAttributeType.1.1.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema SeismicAttributeType.1.1.0.json](../../Authoring/reference-data/SeismicAttributeType.1.1.0.json)
* Link to &rarr; [Generated Schema SeismicAttributeType.1.1.0.json](../../Generated/reference-data/SeismicAttributeType.1.1.0.json)
* Link to &rarr; [Community Schema Registration Resource SeismicAttributeType.1.1.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/reference-data/SeismicAttributeType.1.1.0.json)
* Link to &rarr; [Example Record SeismicAttributeType.1.1.0.json](../../Examples/reference-data/SeismicAttributeType.1.1.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams SeismicAttributeType


## Outgoing Relationships for SeismicAttributeType

![SeismicAttributeType](../_diagrams/reference-data/SeismicAttributeType.1.1.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## SeismicAttributeType Referenced by other Entities

![SeismicAttributeType](../_diagrams/reference-data/SeismicAttributeType.1.1.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# SeismicAttributeType Properties

## 1. Table of SeismicAttributeType System Properties (Version 1.1.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:reference-data\-\-SeismicAttributeType:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--SeismicAttributeType:857c9144-f962-5d9b-b564-e6f5329abb84|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--SeismicAttributeType:1.1.0|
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


## 2. Table of SeismicAttributeType Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.0](../abstract/AbstractCommonResources.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 3. Table of SeismicAttributeType Data Properties, Section AbstractReferenceType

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


## 4. Table of SeismicAttributeType Data Properties, Section IndividualProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|_data.PropertyType_|_[AbstractPropertyType.1.0.0](../abstract/AbstractPropertyType.1.0.0.md)_|_object_|_optional_|_AbstractPropertyType_|_A more detailed property definition via Energistics PWLS 3 PropertyType. It provides a finer scope of the attribute type via the related UnitQuantity and PropertyType description. Fragment Description: A nested object holding the relationship to a PropertyType by id (uuid) and a derived, human-readable name._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.PropertyType.PropertyTypeID<br> &rarr; [PropertyType](PropertyType.1.0.0.md)|[AbstractPropertyType.1.0.0](../abstract/AbstractPropertyType.1.0.0.md)|string|optional|Property Type ID|The relationship to the PropertyType reference data item, typically containing an Energistics PWLS 3 uuid. For better traceability and usability the property name is to be populated in the Name property.|<code>^[\w\-\.]+:reference-data\-\-PropertyType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [PropertyType](PropertyType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--PropertyType:ace68d4c-7400-431d-9a33-0541b8bfc4b4:|
|data.PropertyType.Name|[AbstractPropertyType.1.0.0](../abstract/AbstractPropertyType.1.0.0.md)|string|optional|Name|The name of the PropertyType, de-normalized, derived from the record referenced in PropertyTypeID.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|{"RelationshipPropertyName": "PropertyTypeID", "TargetPropertyName": "Name"}|(No natural key)|dip azimuth|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 5. Table of SeismicAttributeType Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Reference Values for SeismicAttributeType.1.1.0

* Status: Published
* Governance: OPEN
* The table below shows all 59 values in the reference-values repository's manifest.
* Link to the full reference value manifest for &rarr; [SeismicAttributeType](../../ReferenceValues/Manifests/reference-data/OPEN/SeismicAttributeType.1.1.0.json).
* Link to the reference value workbook for &rarr; [SeismicAttributeType.1.1.0.xlsx](../../ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx).

|`id` with prefix `namespace:reference-data--SeismicAttributeType:`|Code|Name|Alias|Description|AttributionAuthority|PropertyType|Source|CommitDate|InactiveIndicator|AttributionPublication|AttributionRevision|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|AccelBaseplate|AccelBaseplate|Vibrator baseplate|-|Accelerometer signal on vibrator baseplate.|SEG|-|Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.|2024-01-31T06:56:00+00:00|-|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0|
|AccelReactionMass|AccelReactionMass|Vibrator reaction mass|-|Accelerometer signal on vibrator mass.|SEG|-|Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.|2024-01-31T06:56:00+00:00|-|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0|
|AcousticImpedance|AcousticImpedance|AcousticImpedance|-|Acoustic impedance is the property that measures the resistance that a system presents to the flow of a compressional seismic wave. This property is directly proportional to the density of the medium and the velocity propagation of the acoustic wave in the medium. Extremely important attribute for reservoir characterization.|OSDU|-|Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.|2024-01-31T06:56:00+00:00|-|-|-|
|AmpAvg|AmpAvg|Amplitude - Average|-|Mean amplitude over some window.|OSDU|-|Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.|2024-01-31T06:56:00+00:00|-|-|-|
|AmpEnv|AmpEnv|Amplitude - Envelope|-|Magnitude of a smoothed representation of the signal.|OSDU|-|Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.|2024-01-31T06:56:00+00:00|-|-|-|
|AmpInst|AmpInst|Amplitude - Instantaneous|-|Magnitude of analytic signal.|OSDU|-|Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.|2024-01-31T06:56:00+00:00|-|-|-|
|Amplitude|Amplitude|Amplitude|-|Undifferentiated seismic data.|OSDU|{<br>&nbsp;&nbsp;"Name":&nbsp;"acoustic&nbsp;amplitude",<br>&nbsp;&nbsp;"PropertyTypeID":&nbsp;"PropertyType:8e13e4d8-8a54-4329-b213-e2c23495709f:"<br>}|Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.|2024-01-31T06:56:00+00:00|-|-|-|
|AmpPeak|AmpPeak|Amplitude - Peak|-|Nearest maximum amplitude.|OSDU|-|Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.|2024-01-31T06:56:00+00:00|-|-|-|
|AmpRMS|AmpRMS|Amplitude - RMS|-|Root-mean-square over some window.|OSDU|-|Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.|2024-01-31T06:56:00+00:00|-|-|-|
|AVOGradient|AVOGradient|AVO - Gradient|-|Slope of amplitude-versus-offset trend.|OSDU|-|Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.|2024-01-31T06:56:00+00:00|-|-|-|
|AVOIntercept|AVOIntercept|AVO - Intercept|-|Zero offset amplitude projection of amplitude-versus-offset trend.|OSDU|-|Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.|2024-01-31T06:56:00+00:00|-|-|-|
|Azimuth|Azimuth|Azimuth|-|Compass direction of dipping inferred event.|OSDU|-|Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.|2024-01-31T06:56:00+00:00|-|-|-|
|BulkModulus|BulkModulus|BulkModulus|-|One of the elastic moduli, sometimes called incompressibility or volumetric modulus.|OSDU|-|Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.|2024-01-31T06:56:00+00:00|-|-|-|
|Coherence|Coherence|Coherence|-|Measure of similarity.|OSDU|{<br>&nbsp;&nbsp;"Name":&nbsp;"coherence",<br>&nbsp;&nbsp;"PropertyTypeID":&nbsp;"PropertyType:f8ad43af-c879-4797-8b61-b4518ae3fe0e:"<br>}|Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.|2024-01-31T06:56:00+00:00|-|-|-|
|CrosslineComp|CrosslineComp|Multicomponent seismic sensor – Cross-line component|-|Signal from velocity phone, horizontal particle motion, crossline orientation.|SEG|-|Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.|2024-01-31T06:56:00+00:00|-|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0|
|Curvature|Curvature|Curvature|-|Rate of direction change of inferred surface.|OSDU|-|Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.|2024-01-31T06:56:00+00:00|-|-|-|
|DepthDomain|DepthDomain|Depth domain seismic data|-|Undifferentiated seismic data in depth.|SEG|-|Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.|2024-01-31T06:56:00+00:00|-|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0|
|DepthVeloc|DepthVeloc|Depth-velocity pairs|-|Velocities in depth.|SEG|-|Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.|2024-01-31T06:56:00+00:00|-|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0|
|Dip|Dip|Dip|-|Slope of inferred event.|OSDU|-|Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.|2024-01-31T06:56:00+00:00|-|-|-|
|ElasticImpedance|ElasticImpedance|ElasticImpedance|-|This property measures the resistance of the system to the passage of the shear wave. It is an effective impedance dependent on the angle of incidence. Very important for reservoir characterization.|OSDU|-|Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.|2024-01-31T06:56:00+00:00|-|-|-|
|ElecCrosslineComp|ElecCrosslineComp|Electric field – Cross-line component|-|Measurement of electric field, horizontal dimension, oriented crossline.|SEG|-|Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.|2024-01-31T06:56:00+00:00|-|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0|
|ElecInlineComp|ElecInlineComp|Electric field – In-line component|-|Measurement of electric field, horizontal dimension, oriented inline.|SEG|-|Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.|2024-01-31T06:56:00+00:00|-|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0|
|ElecRadialRotated|ElecRadialRotated|Rotated electric field – Radial component|-|Computed electric signal, oriented inline to transducers.|SEG|-|Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.|2024-01-31T06:56:00+00:00|-|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0|
|ElecTransverseRotated|ElecTransverseRotated|Rotated electric field – Transverse component|-|Computed electric signal, oriented perpendicular to transducers.|SEG|-|Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.|2024-01-31T06:56:00+00:00|-|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0|
|ElecVerticalComp|ElecVerticalComp|Electric field – Vertical component|-|Measurement of electric field, vertical dimension.|SEG|-|Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.|2024-01-31T06:56:00+00:00|-|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0|
|ElecVerticalRotated|ElecVerticalRotated|Rotated electric field – Vertical component|-|Computed electric signal, vertical dimension.|SEG|-|Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.|2024-01-31T06:56:00+00:00|-|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0|
|FreqInst|FreqInst|Frequency - Instantaneous|-|Rate of change of phase of analytic signal.|OSDU|-|Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.|2024-01-31T06:56:00+00:00|-|-|-|
|Gravity|Gravity|Gravity potential|-|Undifferentiated measurement of gravity field.|SEG|-|Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.|2024-01-31T06:56:00+00:00|-|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0|
|GroundForce|GroundForce|Vibrator estimated ground force|-|Computed net ground force from vibrator.|SEG|-|Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.|2024-01-31T06:56:00+00:00|-|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0|
|GunSigFar|GunSigFar|Far-field gun signature|-|Signal from distant water-column gun phone.|SEG|-|Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.|2024-01-31T06:56:00+00:00|-|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0|
|GunSigNear|GunSigNear|Near-field gun signature|-|Signal from near water-column gun phone.|SEG|-|Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.|2024-01-31T06:56:00+00:00|-|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0|
|InlineComp|InlineComp|Multicomponent seismic sensor – In-line component|-|Signal from velocity phone, horizontal particle motion, inline orientation.|SEG|-|Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.|2024-01-31T06:56:00+00:00|-|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0|
|MagCrosslineComp|MagCrosslineComp|Magnetic field – Cross-line component|-|Measurement of magnetic field, horizontal dimension, oriented crossline.|SEG|-|Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.|2024-01-31T06:56:00+00:00|-|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0|
|MagInlineComp|MagInlineComp|Magnetic field – In-line component|-|Measurement of magnetic field, horizontal dimension, oriented inline.|SEG|-|Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.|2024-01-31T06:56:00+00:00|-|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0|
|MagRadialRotated|MagRadialRotated|Rotated magnetic field – Radial component|-|Computed magnetic signal, oriented inline to transducers.|SEG|-|Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.|2024-01-31T06:56:00+00:00|-|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0|
|MagTransverseRotated|MagTransverseRotated|Rotated magnetic field – Transverse component|-|Computed magnetic signal, oriented perpendicular to transducers.|SEG|-|Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.|2024-01-31T06:56:00+00:00|-|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0|
|MagVerticalComp|MagVerticalComp|Magnetic field – Vertical component|-|Measurement of electric field, vertical dimension.|SEG|-|Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.|2024-01-31T06:56:00+00:00|-|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0|
|MagVerticalRotated|MagVerticalRotated|Rotated magnetic field – Vertical component|-|Computed magnetic signal, vertical dimension.|SEG|-|Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.|2024-01-31T06:56:00+00:00|-|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0|
|PhaseInst|PhaseInst|Phase - Instantaneous|-|Polar position of analytic signal.|OSDU|-|Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.|2024-01-31T06:56:00+00:00|-|-|-|
|Phase|Phase|Phase|-|Undifferentiated phase vector data.|OSDU|{<br>&nbsp;&nbsp;"Name":&nbsp;"instantaneous&nbsp;phase",<br>&nbsp;&nbsp;"PropertyTypeID":&nbsp;"PropertyType:38ea9976-7853-4ff9-888c-1203efa8e82f:"<br>}|Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.|2024-01-31T06:56:00+00:00|-|-|-|
|Pitch|Pitch|Rotational sensor – Pitch|-|Vessel motion signal, pitch orientation.|SEG|-|Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.|2024-01-31T06:56:00+00:00|-|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0|
|PoissonsRatio|PoissonsRatio|PoissonsRatio|-|An elastic parameter: the ratio of transverse contractional strain to longitudinal extensional strain. In other words, a measure of the degree to which a material expands outwards when squeezed, or equivalently contracts when stretched (though some materials, called auxetic, do display the opposite behaviour).|OSDU|-|Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.|2024-01-31T06:56:00+00:00|-|-|-|
|Pressure|Pressure|Seismic pressure sensor|-|Signal from hydrophone.|SEG|-|Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.|2024-01-31T06:56:00+00:00|-|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0|
|RadialRotated|RadialRotated|Rotated multicomponent seismic sensor – Radial component|-|Computed multicomponent signal, motion inline to shot-receiver.|SEG|-|Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.|2024-01-31T06:56:00+00:00|-|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0|
|Roll|Roll|Rotational sensor – Roll|-|Vessel motion signal, roll orientation.|SEG|-|Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.|2024-01-31T06:56:00+00:00|-|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0|
|Seismic|~~Seismic~~|~~Time domain seismic data~~|~~-~~|~~DEPRECATED: Please use Code=&quot;SeismicDomainType:Time&quot; with Name=&quot;Time&quot; instead. Undifferentiated seismic data in time.~~|~~SEG~~|~~-~~|~~Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.~~|~~2024-01-31T06:56:00+00:00~~|~~True~~|~~SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format~~|~~Revision 2.0~~|
|ShearModulus|ShearModulus|ShearModulus|-|An important elastic modulus, also known as rigidity or the modulus of rigidity, or the second Lamé parameter.|OSDU|-|Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.|2024-01-31T06:56:00+00:00|-|-|-|
|Sweep|Sweep|Sweep|-|Ideal pilot signal for vibrator.|SEG|-|Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.|2024-01-31T06:56:00+00:00|-|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0|
|TimeDepth|TimeDepth|Time-depth pairs|-|Time-to-depth correspondence.|SEG|-|Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.|2024-01-31T06:56:00+00:00|-|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0|
|TimeVeloc|TimeVeloc|Time-velocity pairs|-|Velocities in time.|SEG|-|Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.|2024-01-31T06:56:00+00:00|-|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0|
|Timing|Timing|Timing|-|Clock signal.|SEG|-|Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.|2024-01-31T06:56:00+00:00|-|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0|
|TransverseRotated|TransverseRotated|Rotated multicomponent seismic sensor – Transverse component|-|Computed multicomponent signal, motion perpendicular to shot-receiver.|SEG|-|Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.|2024-01-31T06:56:00+00:00|-|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0|
|Uphole|Uphole|Uphole|-|Signal measured on dynamite uphole geophone.|SEG|-|Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.|2024-01-31T06:56:00+00:00|-|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0|
|VerticalComp|VerticalComp|Multicomponent seismic sensor – Vertical component|-|Signal from velocity phone, vertical particle motion.|SEG|-|Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.|2024-01-31T06:56:00+00:00|-|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0|
|VerticalRotated|VerticalRotated|Rotated multicomponent seismic sensor – Vertical component|-|Computed multicomponent signal, vertical motion.|SEG|-|Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.|2024-01-31T06:56:00+00:00|-|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0|
|VibRef|VibRef|Vibrator reference|-|Filtered vibrator pilot.|SEG|-|Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.|2024-01-31T06:56:00+00:00|-|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0|
|VpVsRatio|VpVsRatio|VpVsRatio|-|The ratio of P-wave and S-wave velocity in rock. An important property in rock physics and AVO analysis.|OSDU|-|Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.|2024-01-31T06:56:00+00:00|-|-|-|
|Waterbreak|Waterbreak|Waterbreak|-|Signal from waterbreak detector.|SEG|-|Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.|2024-01-31T06:56:00+00:00|-|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0|
|Yaw|Yaw|Rotational sensor – Yaw|-|Vessel motion signal, yaw orientation.|SEG|-|Workbook ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx; commit SHA 98eb507c.|2024-01-31T06:56:00+00:00|-|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0|


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# SeismicAttributeType.1.1.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Referred to by | [AbstractReferenceValueUpgrade.1.0.0](../abstract/AbstractReferenceValueUpgrade.1.0.0.md) | SupersededBy | one | Untyped relationship |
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
| Referred to by | [SeismicFieldTraceData.1.0.0](../work-product-component/SeismicFieldTraceData.1.0.0.md) | SeismicAttributeTypeID | one |  |
| Referred to by | [SeismicFieldTraceData.1.1.0](../work-product-component/SeismicFieldTraceData.1.1.0.md) | SeismicAttributeTypeID | one |  |
| Referred to by | [SeismicHorizon.1.0.0](../work-product-component/SeismicHorizon.1.0.0.md) | SeismicAttributes[].SeismicAttributeTypeID | many (as array) |  |
| Referred to by | [SeismicHorizon.1.1.0](../work-product-component/SeismicHorizon.1.1.0.md) | SeismicAttributes[].SeismicAttributeTypeID | many (as array) |  |
| Referred to by | [SeismicHorizon.1.2.0](../work-product-component/SeismicHorizon.1.2.0.md) | SeismicAttributes[].SeismicAttributeTypeID | many (as array) |  |
| Referred to by | [SeismicHorizon.1.3.0](../work-product-component/SeismicHorizon.1.3.0.md) | SeismicAttributes[].SeismicAttributeTypeID | many (as array) |  |
| Referred to by | [SeismicTraceData.1.0.0](../work-product-component/SeismicTraceData.1.0.0.md) | SeismicAttributeTypeID | one |  |
| Referred to by | [SeismicTraceData.1.1.0](../work-product-component/SeismicTraceData.1.1.0.md) | SeismicAttributeTypeID | one |  |
| Referred to by | [SeismicTraceData.1.2.0](../work-product-component/SeismicTraceData.1.2.0.md) | SeismicAttributeTypeID | one |  |
| Referred to by | [SeismicTraceData.1.3.0](../work-product-component/SeismicTraceData.1.3.0.md) | SeismicAttributeTypeID | one |  |
| Referred to by | [SeismicTraceData.1.4.0](../work-product-component/SeismicTraceData.1.4.0.md) | SeismicAttributeTypeID | one |  |
| Referred to by | [SeismicTraceData.1.5.0](../work-product-component/SeismicTraceData.1.5.0.md) | SeismicAttributeTypeID | one |  |
| Referred to by | [SeismicTraceData.1.5.1](../work-product-component/SeismicTraceData.1.5.1.md) | SeismicAttributeTypeID | one |  |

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