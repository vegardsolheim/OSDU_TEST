<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# SampleAnalysisFamily [Status: Accepted]
The higher level of the hierarchy in organising sample analysis data for the purpose of ingestion and discovery. Family sometimes represents the trait measured. In other cases, Family represents a general method or suite of analysis, such as those where there are many traits measured, like "compositional analysis". The key considerations for adding to this list are (a) whether this information is relevant for searching and discovering the data record, and (b) keeping items on this list mutually exclusive.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--SampleAnalysisFamily:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M21, tag v0.24.1
* Governance Authorities: OSDU
* Reference value type, governance model: OPEN
* Reference value workbook [SampleAnalysisFamily.1.xlsx](../../ReferenceValues/Published/SampleAnalysisFamily.1.xlsx)
* **Migration Guide (M26.1)** [`osdu:wks:reference-data--SampleAnalysisFamily:1.0.0`](../../Guides/MigrationGuides/M26.1/reference-data--SampleAnalysisFamily.1.0.0.md)
* **Migration Guide (M24.0)** [`osdu:wks:reference-data--SampleAnalysisFamily:1.0.0`](../../Guides/MigrationGuides/M24.0/reference-data--SampleAnalysisFamily.1.0.0.md)
* **Migration Guide (M22)** [`osdu:wks:reference-data--SampleAnalysisFamily:1.0.0`](../../Guides/MigrationGuides/M22/reference-data--SampleAnalysisFamily.1.0.0.md)
* Link to &rarr; Proposal workbook [schema-SampleAnalysisFamily.1.0.0.xlsx](../../Proposals/reference-data/schema-SampleAnalysisFamily.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema SampleAnalysisFamily.1.0.0.json](../../Authoring/reference-data/SampleAnalysisFamily.1.0.0.json)
* Link to &rarr; [Generated Schema SampleAnalysisFamily.1.0.0.json](../../Generated/reference-data/SampleAnalysisFamily.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource SampleAnalysisFamily.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/reference-data/SampleAnalysisFamily.1.0.0.json)
* Link to &rarr; [Example Record SampleAnalysisFamily.1.0.0.json](../../Examples/reference-data/SampleAnalysisFamily.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams SampleAnalysisFamily


## Outgoing Relationships for SampleAnalysisFamily

<details><summary>Expand for Outgoing reference-data Relationships for included Fragments</summary>

| Outgoing reference-data Relationships for included Fragments |
|:----:|
| ![AbstractSystemProperties](../_diagrams/FragmentRelations/AbstractSystemProperties.1.0.0.png) |
| ![AbstractCommonResources](../_diagrams/FragmentRelations/AbstractCommonResources.1.0.0.png) |
| ![AbstractReferenceType](../_diagrams/FragmentRelations/AbstractReferenceType.1.0.0.png) |

</details>

![SampleAnalysisFamily](../_diagrams/reference-data/SampleAnalysisFamily.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## SampleAnalysisFamily Referenced by other Entities

![SampleAnalysisFamily](../_diagrams/reference-data/SampleAnalysisFamily.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# SampleAnalysisFamily Properties

## 1. Table of SampleAnalysisFamily System Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:reference-data\-\-SampleAnalysisFamily:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--SampleAnalysisFamily:c50a0a36-8d5a-56ba-828e-460f4b1a028f|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--SampleAnalysisFamily:1.0.0|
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


## 2. Table of SampleAnalysisFamily Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.0](../abstract/AbstractCommonResources.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 3. Table of SampleAnalysisFamily Data Properties, Section AbstractReferenceType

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


## 4. Table of SampleAnalysisFamily Data Properties, Section IndividualProperties


### 4.1. Table of SampleAnalysisFamily Data Properties, Section data

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 5. Table of SampleAnalysisFamily Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Reference Values for SampleAnalysisFamily

* Status: Published
* Governance: OPEN
* The table below shows all 28 values in the reference-values repository's manifest.
* Link to the full reference value manifest for &rarr; [SampleAnalysisFamily](../../ReferenceValues/Manifests/reference-data/OPEN/SampleAnalysisFamily.1.json).
* Link to the reference value workbook for &rarr; [SampleAnalysisFamily.1.xlsx](../../ReferenceValues/Published/SampleAnalysisFamily.1.xlsx).

|`id` with prefix `namespace:reference-data--SampleAnalysisFamily:`|Code|Name|NameAlias|Description|Source|CommitDate|
|-----|-----|-----|-----|-----|-----|-----|
|BasicRockProperties|BasicRockProperties|Basic Rock Properties|-|Basic Rock Properties are the result of basic analysis typically performed on rock samples before performing more advanced measurements. This category includes a suite often called &quot;Routine Core Analysis&quot;, which is typically for conventional rocks like sandstone, but also basic analysis (like Crushed Rock Analysis) done on unconventional rocks like shale. This suite is characterized by measuring Porosity, Permeability, Density, and/or Saturation with a specific and basic set of methods.|Workbook ReferenceValues/Published/SampleAnalysisFamily.1.xlsx; commit SHA a60f7069.|2024-04-03T06:53:16+00:00|
|BrinePermeability|BrinePermeability|Brine Permeability|-|Permeability of a rock sample to brine (salt water similar to formation water or injection water); These experiments are typically carried out at several flow rates using simulated formation water.|Workbook ReferenceValues/Published/SampleAnalysisFamily.1.xlsx; commit SHA a60f7069.|2024-04-03T06:53:16+00:00|
|CapillaryPressure|CapillaryPressure|Capillary Pressure|-|Capillary pressure defines the fluid distribution within a porous media.  It measures the difference in pressure across the interface between two phases, which are typically oil/water, gas/water or gas/oil.|Workbook ReferenceValues/Published/SampleAnalysisFamily.1.xlsx; commit SHA a60f7069.|2024-04-03T06:53:16+00:00|
|CoreDescription|CoreDescription|Core Description|-|Written and/or diagrammatic representation of the core to describe the lithologies, minerals, fractures, fossils, and structure of the core|Workbook ReferenceValues/Published/SampleAnalysisFamily.1.xlsx; commit SHA a60f7069.|2024-04-03T06:53:16+00:00|
|ElectricalProperties|ElectricalProperties|Electrical Properties|-|Measurements of the electrical properties of rock provide fundamental input to calibrate and interpret resistivity log measurements for water saturation interpretation. The primary electrical property tests are: formation resistivity factor (F or FRF), resistivity index (I) and cation-exchange capacity tests (wet chemistry CEC and multiple salinity Qv methods). These data are applied in fluid saturation models.|Workbook ReferenceValues/Published/SampleAnalysisFamily.1.xlsx; commit SHA a60f7069.|2024-04-03T06:53:16+00:00|
|ElementalComposition|ElementalComposition|Elemental Composition|-|The goal of elemental composition analysis is understand the chemical make-up of a sample. Typically measured on either rock or fluid samples. Since WaterAnalysis is separate, note here that Water Analysis and composition is handled separately.|Workbook ReferenceValues/Published/SampleAnalysisFamily.1.xlsx; commit SHA a60f7069.|2024-04-03T06:53:16+00:00|
|Extraction|Extraction|Extraction|-|Data related to the separation of a liquid (e.g. oil, water) from a rock sample. Data typically include weight/mass of the samples and methods of extraction.|Workbook ReferenceValues/Published/SampleAnalysisFamily.1.xlsx; commit SHA a60f7069.|2024-04-03T06:53:16+00:00|
|FlowAssurance|FlowAssurance|Flow Assurance|-|Properties related to the prevention of scales, hydrates, asphaltene and paraffin deposits and other problems that could stop flow of fluid from the subsurface, wellhead or pipeline.|Workbook ReferenceValues/Published/SampleAnalysisFamily.1.xlsx; commit SHA a60f7069.|2024-04-03T06:53:16+00:00|
|FluidInclusion|FluidInclusion|Fluid Inclusion|-|This analysis family is used to identify any data associated with single fluid inclusions or fluid inclusion assemblages from a rock sample. Fluid inclusions are small bubbles of liquid that can become trapped within a crystal, or along healed crystal fractures. The properties of these inclusions can be used to infer the properties of reservoired or migrating fluids through time.|Workbook ReferenceValues/Published/SampleAnalysisFamily.1.xlsx; commit SHA a60f7069.|2024-04-03T06:53:16+00:00|
|FluidSensitivity|FluidSensitivity|Fluid Sensitivity|-|Fluid sensitivity analyses focus on evaluating the interactions of reservoir rocks with various fluids and fluid compositions to assess potential changes in rock properties and their effect on production and reservoir stability.|Workbook ReferenceValues/Published/SampleAnalysisFamily.1.xlsx; commit SHA 668397f2.|2026-01-06T07:15:23+00:00|
|Fractionation|Fractionation|Fractionation|-|Fractionation is the separation of the component parts, or fractions, of petroleum according to boiling point (distillation), polarity (SARA), molecular size (mole sieve) or other differentiating properties.|Workbook ReferenceValues/Published/SampleAnalysisFamily.1.xlsx; commit SHA a60f7069.|2024-04-03T06:53:16+00:00|
|GammaRay|GammaRay|Gamma Ray|-|Measurements of gamma radioactivity on a rock specimen.|Workbook ReferenceValues/Published/SampleAnalysisFamily.1.xlsx; commit SHA a60f7069.|2024-04-03T06:53:16+00:00|
|GasChromatographyGasChromatography|GasChromatographyGasChromatography|Gas Chromatography Gas Chromatography|-|Two-dimensional gas chromatography (GC×GC) is a multidimensional gas chromatography technique that utilizes two chromatographic columns with different stationary phases. In GC×GC, all of the effluent from the first dimension column is diverted to the second dimension column via a modulator. The modulator quickly traps, then &quot;injects&quot; the effluent from the first dimension column onto the second dimension. This process creates a retention plane of the 1st dimension separation x 2nd dimension separation.|Workbook ReferenceValues/Published/SampleAnalysisFamily.1.xlsx; commit SHA a60f7069.|2024-04-03T06:53:16+00:00|
|GasChromatographyMassSpectroscopyMassSpectroscopy|GasChromatographyMassSpectroscopyMassSpectroscopy|Gas Chromatography Mass Spectroscopy Mass Spectroscopy|-|Gas Chromatography–Tandem Mass spectrometry (GC-MS-MS) couples a Gas Chromatograph (GC) with two Mass Spectrometers which increases detail in molecular structure analysis. This Family includes QQQ and MRM (Multiple-reaction Monitoring).|Workbook ReferenceValues/Published/SampleAnalysisFamily.1.xlsx; commit SHA a60f7069.|2024-04-03T06:53:16+00:00|
|GasChromatographyMassSpectroscopy|GasChromatographyMassSpectroscopy|Gas Chromatography Mass Spectroscopy|-|GasChromatographyMassSpectroscopy (GCMS) is composed of two major building blocks: the gas chromatograph (GC) and the mass spectrometer (MS). The GC separates molecules in a mixture based on their relative affinity for the stationary phase of the column. Each GC peak elutes (comes off) from the column at different times (called the retention time), this allows the mass spectrometer downstream to capture, ionize, accelerate, deflect, and detect the ionized molecules separately. These two components, used together, allow a much finer degree of substance identification than than gas chromatography or mass spectrometry alone.|Workbook ReferenceValues/Published/SampleAnalysisFamily.1.xlsx; commit SHA a60f7069.|2024-04-03T06:53:16+00:00|
|GasChromatography|GasChromatography|Gas Chromatography|-|Gas chromatography (GC) is the process of separating compounds in a mixture by injecting a gaseous or liquid sample into a mobile phase, typically called the carrier gas, and passing the gas through a stationary phase. The mobile phase is usually an inert gas or unreactive gas such as helium, argon, nitrogen or hydrogen. The stationary phase is contained inside of a separation column. Today, most GC columns are fused silica capillaries with an inner diameter of 100-320 μm and a length of 5-60 m. The GC column is located inside an oven where the temperature of the gas can be controlled and the effluent coming off the column is monitored by a suitable detector as a function of retention time.|Workbook ReferenceValues/Published/SampleAnalysisFamily.1.xlsx; commit SHA a60f7069.|2024-04-03T06:53:16+00:00|
|Geomechanics|Geomechanics|Geomechanics|-|Geomechanics core analysis measures the mechanical properties of rocks and fractures - elasticity, strength, and physical properties related to deformation such as thermal expansion and fracture conductivity.|Workbook ReferenceValues/Published/SampleAnalysisFamily.1.xlsx; commit SHA a60f7069.|2024-04-03T06:53:16+00:00|
|GrainSizeAnalysis|GrainSizeAnalysis|Grain Size Analysis|-|Grain Size Analysis is used to determine the percentage of each size of a grain that is in the sample.|Workbook ReferenceValues/Published/SampleAnalysisFamily.1.xlsx; commit SHA a60f7069.|2024-04-03T06:53:16+00:00|
|Isotope|Isotope|Isotope|-|Isotope analysis is the identification of isotopic signature, abundance of isotopes of chemical elements (including, but not limited to, C,H,O,N,S) within organic and inorganic compounds. Isotope ratios are measured using mass spectrometry, which separates the different isotopes of an element on the basis of their mass-to-charge ratio. Isotope compositions are expressed as delta values (δ) in permil (‰), i.e. parts per thousand differences relative to a standard. The standard should be specified as part of the data record.|Workbook ReferenceValues/Published/SampleAnalysisFamily.1.xlsx; commit SHA a60f7069.|2024-04-03T06:53:16+00:00|
|Mineralogy|Mineralogy|Mineralogy|-|Mineralogy incorporates all aspects of minerals within rocks, including physical properties, chemical composition, internal crystal structures using analysis like XRD, FTIR, PointCounting, etc…|Workbook ReferenceValues/Published/SampleAnalysisFamily.1.xlsx; commit SHA a60f7069.|2024-04-03T06:53:16+00:00|
|NMR|NMR|NMR|-|Also known as Nuclear Magnetic Resonance. NMR measures the relaxation of hydrogen protons using low field electromagnetic waves. This can be conducted on brine-saturated or desaturated samples.   NMR can include porosity, bound fluid, clay volume, bound water, T1/T2 maps, T2D, total water saturation, capillary bound water, SWIRR (irreducible water saturation), interpreted perm, and pore size distribution.  NMR in the Sample Analysis refers to lab NMR. When NMR is measured on a physical sample retrieved from the wellbore, it is lab NMR and is captured under Sample Analysis. When NMR is measured in the borehole, it is log NMR, and is captured as a Well Log in OSDU.|Workbook ReferenceValues/Published/SampleAnalysisFamily.1.xlsx; commit SHA a60f7069.|2024-04-03T06:53:16+00:00|
|Petrography|Petrography|Petrography|-|Organic petrography is the microscopic study of organic constituents found in coal, carbon, shales, and other geological samples.|Workbook ReferenceValues/Published/SampleAnalysisFamily.1.xlsx; commit SHA a60f7069.|2024-04-03T06:53:16+00:00|
|PVT|PVT|PVT|-|Analysis of the effect of pressure, volume, and temperature on the fluid properties.|Workbook ReferenceValues/Published/SampleAnalysisFamily.1.xlsx; commit SHA a60f7069.|2024-04-03T06:53:16+00:00|
|Pyrolysis|Pyrolysis|Pyrolysis|-|Pyrolysis is the thermal decomposition of materials at elevated temperatures, often in an inert atmosphere. In petroleum analysis, pyrolysis is the heating of an organic material, such as an oil or organic rich rock, in the absence of oxygen. Note that in practice, pyrolysis is sometimes used in combination with some other method to separate compounds. In OSDU, Pyrolysis (Py)-GC or PyGCMS are handled under the GC and GCMS analysis types. Bulk pyrolysis (e.g., RockEval) and kinetics measurements are grouped in this analysis type.|Workbook ReferenceValues/Published/SampleAnalysisFamily.1.xlsx; commit SHA a60f7069.|2024-04-03T06:53:16+00:00|
|RelativePermeability|RelativePermeability|Relative Permeability|-|Relative permeability is the ratio of a secondary phase (gas, oil, or water) to a reference permeability (usually absolute permeability). This experiment can be conducted at varying saturations of the secondary fluid phase or at a single irreducible saturation of the second phase.|Workbook ReferenceValues/Published/SampleAnalysisFamily.1.xlsx; commit SHA a60f7069.|2024-04-03T06:53:16+00:00|
|Stratigraphy|Stratigraphy|Stratigraphy|-|Subdivision of rock strata to provide ages and order of lithological sequences|Workbook ReferenceValues/Published/SampleAnalysisFamily.1.xlsx; commit SHA a60f7069.|2024-04-03T06:53:16+00:00|
|WaterAnalysis|WaterAnalysis|Water Analysis|-|Analysis of the properties of a water sample and substances found in a water sample.|Workbook ReferenceValues/Published/SampleAnalysisFamily.1.xlsx; commit SHA a60f7069.|2024-04-03T06:53:16+00:00|
|Wettability|Wettability|Wettability|-|Wettability is the ability of one fluid to spread on or adhere to (that is, maintain contact with) a solid surface in the presence of other immiscible fluids. Typically, this is measured as water/oil interaction with a rock sample.|Workbook ReferenceValues/Published/SampleAnalysisFamily.1.xlsx; commit SHA a60f7069.|2024-04-03T06:53:16+00:00|


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# SampleAnalysisFamily.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Referred to by | [SampleAnalysisType.1.0.0](SampleAnalysisType.1.0.0.md) | FamilyID | one |  |

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# SampleAnalysisFamily.1.0.0 Usage (Untyped References)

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
_**Copyright 2023, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._