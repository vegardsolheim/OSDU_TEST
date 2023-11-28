<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# SampleAnalysisSubFamily [Status: Accepted]
The lower level of the hierarchy in organising sample analysis data for the purpose of ingestion and discovery. SubFamily can represent the trait measured, the method by which a trait is measured, and/or highly relevant parameters for the analysis. The key considerations for adding to this list are (a) whether this information is relevant for searching and discovering the data record, and (b) keeping each combination of Family and SubFamily unique.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--SampleAnalysisSubFamily:1.0.0`
* Schema status: PUBLISHED
* Governance Authorities: OSDU
* Reference value type, governance model: OPEN
* Reference value workbook [SampleAnalysisSubFamily.1.0.0.xlsx](../../ReferenceValues/Authoring/SampleAnalysisSubFamily.1.0.0.xlsx)
* **Migration Guide (M23)** [`osdu:wks:reference-data--SampleAnalysisSubFamily:1.0.0`](../../Guides/MigrationGuides/M23/reference-data--SampleAnalysisSubFamily.1.0.0.md)
* Link to &rarr; Proposal workbook [schema-SampleAnalysisSubFamily.1.0.0.xlsx](../../Proposals/reference-data/schema-SampleAnalysisSubFamily.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema SampleAnalysisSubFamily.1.0.0.json](../../Authoring/reference-data/SampleAnalysisSubFamily.1.0.0.json)
* Link to &rarr; [Generated Schema SampleAnalysisSubFamily.1.0.0.json](../../Generated/reference-data/SampleAnalysisSubFamily.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource SampleAnalysisSubFamily.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/reference-data/SampleAnalysisSubFamily.1.0.0.json)
* Link to &rarr; [Example Record SampleAnalysisSubFamily.1.0.0.json](../../Examples/reference-data/SampleAnalysisSubFamily.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams SampleAnalysisSubFamily


## Outgoing Relationships for SampleAnalysisSubFamily

![SampleAnalysisSubFamily](../_diagrams/reference-data/SampleAnalysisSubFamily.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## SampleAnalysisSubFamily Referenced by other Entities

![SampleAnalysisSubFamily](../_diagrams/reference-data/SampleAnalysisSubFamily.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# SampleAnalysisSubFamily Properties

## 1. Table of SampleAnalysisSubFamily System Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:reference-data\-\-SampleAnalysisSubFamily:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--SampleAnalysisSubFamily:b5f10d48-fce5-5ef2-adc3-ef29e5e79ac4|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--SampleAnalysisSubFamily:1.0.0|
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


## 2. Table of SampleAnalysisSubFamily Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.0](../abstract/AbstractCommonResources.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 3. Table of SampleAnalysisSubFamily Data Properties, Section AbstractReferenceType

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


## 4. Table of SampleAnalysisSubFamily Data Properties, Section IndividualProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 5. Table of SampleAnalysisSubFamily Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Reference Values for SampleAnalysisSubFamily.1.0.0

* Status: Authoring
* Governance: OPEN
* The table below shows all 40 values in the reference-values repository's manifest.
* Link to the full reference value manifest for &rarr; [SampleAnalysisSubFamily](../../ReferenceValues/Manifests/reference-data/OPEN/SampleAnalysisSubFamily.1.0.0.json).
* Link to the reference value workbook for &rarr; [SampleAnalysisSubFamily.1.0.0.xlsx](../../ReferenceValues/Authoring/SampleAnalysisSubFamily.1.0.0.xlsx).

|`id` with prefix `namespace:reference-data--SampleAnalysisSubFamily:`|Code|Name|Alias|Description|Source|CommitDate|
|-----|-----|-----|-----|-----|-----|-----|
|Asphaltene|Asphaltene|Asphaltene|-|Asphaltene related Flow Assurance Properties such as Asphaltene Onset Pressure, Asphaltene Content, Asphaltene Deposition Rates, etc. Measured from Live Oil. This is for properties measured with methods other than Crude Assay (see Stock Tank Oil Characterization for Crude Assay).|Workbook ReferenceValues/Authoring/SampleAnalysisSubFamily.1.0.0.xlsx; commit SHA 91dcba4b.|2023-10-06T07:08:51+00:00|
|CationExchangeCapacity|CationExchangeCapacity|Cation Exchange Capacity|-|This is one measurement of clay conductivity emanating from the cation exchange capacity of clay minerals in the sample. Usually measured in meq/gm. This is one measurement of clay conductivity. Commonly called CEC. Captures Qv.|Workbook ReferenceValues/Authoring/SampleAnalysisSubFamily.1.0.0.xlsx; commit SHA 91dcba4b.|2023-10-06T07:08:51+00:00|
|Centrifuge|Centrifuge|Centrifuge|-|Capillary pressure curve derived using variable speed centrifuge to expel saturated fluid. This experiment can replicate drainage function (where the displacing fluid is oil or gas displacing water) or imbibition (water dispacing oil or gas).|Workbook ReferenceValues/Authoring/SampleAnalysisSubFamily.1.0.0.xlsx; commit SHA 91dcba4b.|2023-10-06T07:08:51+00:00|
|ChemicalScreening|ChemicalScreening|Chemical Screening|-|Chemical-screening measurements for stability and inhibition. Measured from Dead Oil or Live Oil.|Workbook ReferenceValues/Authoring/SampleAnalysisSubFamily.1.0.0.xlsx; commit SHA 91dcba4b.|2023-10-06T07:08:51+00:00|
|CoCw|CoCw|CoCw|-|This is one measurement of clay conductivity. This captures the conductivity of a water-saturated core plug (Co), and a conductivity of simulated brines (Cw). The experiment is done using multiple salinities of water.|Workbook ReferenceValues/Authoring/SampleAnalysisSubFamily.1.0.0.xlsx; commit SHA 91dcba4b.|2023-10-06T07:08:51+00:00|
|CompositionalAnalysis|CompositionalAnalysis|Compositional Analysis|-|This dataset contains properties (captured in the DDMS) that generally include mole and mass percents of: total fluid, flashed gas and flashed liquid, and individual components (e.g., C1, C2, C3…). These compositional data for the flashed liquid and gas streams together with Single Stage Flash Volumtric data are used to report out overall fluid composition.|Workbook ReferenceValues/Authoring/SampleAnalysisSubFamily.1.0.0.xlsx; commit SHA 91dcba4b.|2023-10-06T07:08:51+00:00|
|CompoundSpecificIsotopeAnalysis|CompoundSpecificIsotopeAnalysis|Compound Specific Isotope Analysis|-|Compound specific isotope analysis (CSIA) is the measurement of isotope ratios (typically, the stable isotope ratios of carbon, hydrogen, oxygen, nitrogen, sulfur) of individual compounds extracted from rocks and fluids. The compounds are separated by gas chromatography and then oxidized or pyrolysed to produce simple gases (H2, CO2, CO, N2, O2, SO2) suitable for analysis by a gas-source isotope-ratio mass spectrometer.|Workbook ReferenceValues/Authoring/SampleAnalysisSubFamily.1.0.0.xlsx; commit SHA 91dcba4b.|2023-10-06T07:08:51+00:00|
|ConstantCompositionExpansion|ConstantCompositionExpansion|Constant Composition Expansion|-|A constant composition expansion (CCE) is an isothermal test that establishes the pressure/volume relationship for a fluid system as it may be depleted in a reservoir. Measurements of this test include saturation pressure, relative volume, single-phase densities, and other details depending on fluid type, for example, compressibility (oil), deviation factors (gas), and liquid dropout (condensates) as a fluid sample is progressively allowed to expand with decreasing pressure without removing any of the sample.|Workbook ReferenceValues/Authoring/SampleAnalysisSubFamily.1.0.0.xlsx; commit SHA 91dcba4b.|2023-10-06T07:08:51+00:00|
|ConstantVolumeDepletion|ConstantVolumeDepletion|Constant Volume Depletion|-|Constant volume depletion (CVD) is a test to simulate the production of a retrograde gascondensate system through the depletion of the reservoir below the dew point. The test simulates what occurs when the liquid dropout stays in the reservoir and the surface production stream becomes leaner relative to the single-phase system. Deliverables from this test include well stream compositions below the dew point and the average liquid yields, Z-Factor, as the fluid system is produced to abandonment pressure.|Workbook ReferenceValues/Authoring/SampleAnalysisSubFamily.1.0.0.xlsx; commit SHA 91dcba4b.|2023-10-06T07:08:51+00:00|
|CoreGammaRay|CoreGammaRay|Core Gamma Ray|-|Gamma Ray measured on a specimen, usually core. In some cases it can be measured on non-core rock samples.|Workbook ReferenceValues/Authoring/SampleAnalysisSubFamily.1.0.0.xlsx; commit SHA 91dcba4b.|2023-10-06T07:08:51+00:00|
|CrushedRockAnalysis|CrushedRockAnalysis|Crushed Rock Analysis|-|Basic rock properties evaluated on an intact plug sample via a Crushed Rock Analysis technique that may or may not include porosity, air permeability, water/gas/oil saturations, grain density, bulk density, plug volumetrics and weights. Crushed rock method should be specified in the remarks: GRI, TruSat, etc|Workbook ReferenceValues/Authoring/SampleAnalysisSubFamily.1.0.0.xlsx; commit SHA 91dcba4b.|2023-10-06T07:08:51+00:00|
|DifferentialLiberation|DifferentialLiberation|Differential Liberation|-|Differential liberation is a test to simulate the depletion of a black-oil or volatile-oil reservoir system at a constant reservoir temperature. This test is designed to measure what happens to the reservoir fluid as it is depleted below the bubble point—at which point evolved gas begins to flow segregated from the oil. Measurements from this test include formation volume factors for oil and gas and the solution gas-oil ratios and viscosities below saturation pressure.|Workbook ReferenceValues/Authoring/SampleAnalysisSubFamily.1.0.0.xlsx; commit SHA 91dcba4b.|2023-10-06T07:08:51+00:00|
|DigitalRockModelling|DigitalRockModelling|Digital Rock Modelling|-|Starting with scans or photography (e.g. CT) of physical samples, various digital models can be created and run to measure different properties digitally. Measurements often include pore scale modelling. Other existing measured data can be used to calibrate such a digital rock model.|Workbook ReferenceValues/Authoring/SampleAnalysisSubFamily.1.0.0.xlsx; commit SHA 91dcba4b.|2023-10-06T07:08:51+00:00|
|Emulsion|Emulsion|Emulsion|-|Emulsion-related Flow Assurance Properties. Measured from Dead Oil or Live Oil.|Workbook ReferenceValues/Authoring/SampleAnalysisSubFamily.1.0.0.xlsx; commit SHA 91dcba4b.|2023-10-06T07:08:51+00:00|
|FormationResistivityFactor|FormationResistivityFactor|Formation Resistivity Factor|-|Ratio of sample resistivity to brine resistivity. This provides Archie&#x27;s cementation exponent, commonly referred to as &quot;m&quot;. Formation Resistivity Factor is often abbreviated FRF.|Workbook ReferenceValues/Authoring/SampleAnalysisSubFamily.1.0.0.xlsx; commit SHA 91dcba4b.|2023-10-06T07:08:51+00:00|
|Gas|Gas|Gas|-|Isotope analysis (for example, d13C, dD) of a gas sample,where individual components (methane, ethane, etc.) are first separated then isotopic value for each fraction is determined|Workbook ReferenceValues/Authoring/SampleAnalysisSubFamily.1.0.0.xlsx; commit SHA 91dcba4b.|2023-10-06T07:08:51+00:00|
|Hydrate|Hydrate|Hydrate|-|Hydrate-related Flow Assurance Properties. Measured from Live Oil.|Workbook ReferenceValues/Authoring/SampleAnalysisSubFamily.1.0.0.xlsx; commit SHA 91dcba4b.|2023-10-06T07:08:51+00:00|
|InorganicScale|InorganicScale|Inorganic Scale|-|Inorganic Scale-related Flow Assurance Properties. Measured from Dead Oil or Live Oil.|Workbook ReferenceValues/Authoring/SampleAnalysisSubFamily.1.0.0.xlsx; commit SHA 91dcba4b.|2023-10-06T07:08:51+00:00|
|InterfacialTension|InterfacialTension|Interfacial Tension|-|Interfacial tension tests measure the interfacial tension between two phases. These are labelled the wetting phase and the non-wetting phase. A surfactant can also be defined. Each test step reports the interfacial tension and optionally, the surfactant concentration.|Workbook ReferenceValues/Authoring/SampleAnalysisSubFamily.1.0.0.xlsx; commit SHA 91dcba4b.|2023-10-06T07:08:51+00:00|
|MercuryInjection|MercuryInjection|Mercury Injection|-|Also known as MICP or HPMI (High Pressure Mercury Injection). Results of a capillary pressure experiment where mercury is forced into a core sample. The result is a measurement of volume of mercury injected as a function of pressure required; One result of this experiment is pore throat size distribution.|Workbook ReferenceValues/Authoring/SampleAnalysisSubFamily.1.0.0.xlsx; commit SHA 91dcba4b.|2023-10-06T07:08:51+00:00|
|MultiContactMiscibility|MultiContactMiscibility|Multi-Contact Miscibility|-|The test involves multiple contact of a fixed amount of gas with multiple fresh charges of an oil sample, where intermediate components from the oil sample are stripped consecutively (forward contact). In case of a backward contact test, a fixed charge of an oil sample will come in contact with multiple charges of fresh rich gas, so that intermediate components in the gas phase are transferred to the oil phase. The process continues until miscibility is achieved. During each contact, the composition of each phase is measured.|Workbook ReferenceValues/Authoring/SampleAnalysisSubFamily.1.0.0.xlsx; commit SHA 91dcba4b.|2023-10-06T07:08:51+00:00|
|MultiStageSeparatorTest|MultiStageSeparatorTest|Multi-Stage Separator Test|-|A separator test mimics the processing of produced fluids through one or more stages of separation. Primarily for black-oil and volatile-oil fluid systems, the results of this test are formation volume factors and densities, shrinkages, API gravity, and producing GOR that are used both in reservoir engineering calculations and facilities design.|Workbook ReferenceValues/Authoring/SampleAnalysisSubFamily.1.0.0.xlsx; commit SHA 91dcba4b.|2023-10-06T07:08:51+00:00|
|Naphthenate|Naphthenate|Naphthenate|-|Naphthenate-related Flow Assurance Properties. Measured from Dead Oil or Live Oil.|Workbook ReferenceValues/Authoring/SampleAnalysisSubFamily.1.0.0.xlsx; commit SHA 91dcba4b.|2023-10-06T07:08:51+00:00|
|Non-Gas|Non-Gas|Non-Gas|-|Isotope analysis (for example, d13C, dD, d34S) of a bulk sample, which might be a whole oil, saturate fraction, water, rock, etc.|Workbook ReferenceValues/Authoring/SampleAnalysisSubFamily.1.0.0.xlsx; commit SHA 91dcba4b.|2023-10-06T07:08:51+00:00|
|PorousPlate|PorousPlate|Porous Plate|-|Capillary pressure curve derived using pressure as the displacement mechanism. The experiment can replicate drainage (oil displacing water) or imbibition (using an oil saturated sample with water displacing the oil). The fluids can be oil/water or gas/water.|Workbook ReferenceValues/Authoring/SampleAnalysisSubFamily.1.0.0.xlsx; commit SHA 91dcba4b.|2023-10-06T07:08:51+00:00|
|ProbePermeameter|ProbePermeameter|Probe Permeameter|-|Permeability measurements acquired through the use of a handheld permeameter device, also called a probe, held to the surface of a core sample|Workbook ReferenceValues/Authoring/SampleAnalysisSubFamily.1.0.0.xlsx; commit SHA 91dcba4b.|2023-10-06T07:08:51+00:00|
|ResearchAndDevelopmentMethod|ResearchAndDevelopmentMethod|Research and Development Method|-|This value should be applied when the analysis method is not broadly known by the industry; For example, one service company or one operator is testing a new experimental method. It is expected that if a particular analysis method eventually becomes broadly used by the industry, that it will be contributed to the OSDU Forum and added to this SampleAnalysisType reference list.|Workbook ReferenceValues/Authoring/SampleAnalysisSubFamily.1.0.0.xlsx; commit SHA 91dcba4b.|2023-10-06T07:08:51+00:00|
|ResistivityIndex|ResistivityIndex|Resistivity Index|-|Ratio of sample resistivity (Rt) at a given fluid saturation (Sw) to the sample at fully fluid saturated state (Ro). This provides Archie&#x27;s saturation exponent, commonly referred to as &quot;n&quot;. PCRI is a common method of measuring this property.|Workbook ReferenceValues/Authoring/SampleAnalysisSubFamily.1.0.0.xlsx; commit SHA 91dcba4b.|2023-10-06T07:08:51+00:00|
|Retort|Retort|Retort|-|Basic rock properties evaluated on an intact plug sample via a crushed rock retort technique that may include porosity, air permeability, klinkenberg permeability, water/gas/oil saturations, grain density, bulk density, plug volumetrics and weights|Workbook ReferenceValues/Authoring/SampleAnalysisSubFamily.1.0.0.xlsx; commit SHA 91dcba4b.|2023-10-06T07:08:51+00:00|
|Rheology|Rheology|Rheology|-|Measurement of Rheological properties of liquids, solids, and slurries. Measured from Dead Oil or Live Oil.|Workbook ReferenceValues/Authoring/SampleAnalysisSubFamily.1.0.0.xlsx; commit SHA 91dcba4b.|2023-10-06T07:08:51+00:00|
|RoutineCoreAnalysis|RoutineCoreAnalysis|Routine Core Analysis|-|Basic rock properties evaluated on an intact plug sample via a Routine Core Analysis (RCA) technique that may include porosity, air permeability, klinkenberg permeability, water/gas/oil saturations, grain density, bulk density, plug volumetrics and weights through various individual methods like Boyle&#x27;s Law, brine saturation, Klinkenberg correction, and Dean Stark.|Workbook ReferenceValues/Authoring/SampleAnalysisSubFamily.1.0.0.xlsx; commit SHA 91dcba4b.|2023-10-06T07:08:51+00:00|
|SampleIntegrity|SampleIntegrity|Sample Integrity|-|The initial description of a fluid sample is handled as a distinct test type. The data captured includes opening pressures, volumes and phases present, gas-oil ratios (GORs), densities and/or specific gravities. Contaminants or other adverse characteristics may be identified within the fluid sample, and the laboratory may conduct and record additional steps to make the fluid sample more representative of the in-situ reservoir fluid or stock tank oil.|Workbook ReferenceValues/Authoring/SampleAnalysisSubFamily.1.0.0.xlsx; commit SHA 91dcba4b.|2023-10-06T07:08:51+00:00|
|SaturationTest|SaturationTest|Saturation Test|-|a saturation test is a test in which bubble or dew point pressure of liquid or a gas system is determined at a constant temperature.|Workbook ReferenceValues/Authoring/SampleAnalysisSubFamily.1.0.0.xlsx; commit SHA 91dcba4b.|2023-10-06T07:08:51+00:00|
|SingleStageFlash|SingleStageFlash|Single-Stage Flash|-|An atmospheric flash takes the reservoir fluid to stock tank conditions, producing a dead oil sample and a gas sample. These samples are used to measure basic properties like the oil’s API gravity, the gas-oil ratio, and the compositions of the oil and gas.|Workbook ReferenceValues/Authoring/SampleAnalysisSubFamily.1.0.0.xlsx; commit SHA 91dcba4b.|2023-10-06T07:08:51+00:00|
|SlimTube|SlimTube|Slim Tube|-|A slim tube test is used to study the miscibility condition of a reservoir oil sample when it comes in contact with a gas sample flowing inside a long tube filled with sand (porous media) in a near one-dimensional flow condition. In general, a number of slim tube tests are performed at constant temperature with varying pressures to determine the minimum pressure at which miscibility is achieved after injection of certain pore volume of gas.|Workbook ReferenceValues/Authoring/SampleAnalysisSubFamily.1.0.0.xlsx; commit SHA 91dcba4b.|2023-10-06T07:08:51+00:00|
|SolubilitySwelling|SolubilitySwelling|Solubility Swelling|-|Swelling test is a series of constant composition expansion tests, in each of which an increasing amount of particular injection gas is added to a reservoir oil sample at fixed temperature. In each expansion test, saturation pressure and physical and transport properties of the mixture (density and viscosity) can be determined.|Workbook ReferenceValues/Authoring/SampleAnalysisSubFamily.1.0.0.xlsx; commit SHA 91dcba4b.|2023-10-06T07:08:51+00:00|
|StockTankOilCharacterization|StockTankOilCharacterization|Stock Tank Oil Characterization|-|The result of running a Crude Assay. For representative samples of stock tank oil, an additional set of stock tank oil (STO) analysis tests may be conducted to provide measurements of viscosity (at temperature), pour point, cloud point, wax appearance temperature, paraffin content, Reid vapor pressure, total acid number, total sulfur, molecular weight, water content, and the amounts of lead, nickel, vanadium and elemental sulfur present. Note that in OSDU, StockTankOilCharacterization does not include SARA and High Temperature GC; those have their own SampleAnalysisTypes. Also, other forms of Elemental Composition are captured in the Elemental Composition Family.|Workbook ReferenceValues/Authoring/SampleAnalysisSubFamily.1.0.0.xlsx; commit SHA 91dcba4b.|2023-10-06T07:08:51+00:00|
|TransportProperties|TransportProperties|Transport Properties|-|This test is to assess the properties of the fluid relevant to transportation. A series of test steps for properties (such as viscosity, density, etc.) can be defined|Workbook ReferenceValues/Authoring/SampleAnalysisSubFamily.1.0.0.xlsx; commit SHA 91dcba4b.|2023-10-06T07:08:51+00:00|
|VaporLiquidEquilibria|VaporLiquidEquilibria|Vapor Liquid Equilibria|-|In this test, a mixture of oil and injection gas is equilibrated in a fixed condition of pressure and temperature where two distinct vapor and liquid phases are present. Properties of each phase (composition, density, viscosity) are also used to optimize an equation-of-state model to represent phase equilibria during gas injection EOR process.|Workbook ReferenceValues/Authoring/SampleAnalysisSubFamily.1.0.0.xlsx; commit SHA 91dcba4b.|2023-10-06T07:08:51+00:00|
|Wax|Wax|Wax|-|Wax related Flow Assurance Properties such as WAT, Wax Content (different methods), Wax Deposition, Gel Strength, etc. Measured from Dead Oil or Live Oil.  This is for properties measured with methods other than Crude Assay (see Stock Tank Oil Characterization for Crude Assay).|Workbook ReferenceValues/Authoring/SampleAnalysisSubFamily.1.0.0.xlsx; commit SHA 91dcba4b.|2023-10-06T07:08:51+00:00|


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# SampleAnalysisSubFamily.1.0.0 Usage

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
| Referred to by | [SampleAnalysisType.1.0.0](SampleAnalysisType.1.0.0.md) | SubFamilyID | one |  |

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