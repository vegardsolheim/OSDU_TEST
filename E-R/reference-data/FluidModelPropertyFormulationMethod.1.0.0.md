<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# FluidModelPropertyFormulationMethod [Status: Accepted]
List of formulation methods, such as Peng-Robinson equation of state, used in generating the numerical values assigned to Fluid Model properties.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--FluidModelPropertyFormulationMethod:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M26.0, tag v0.29.0
* Governance Authorities: OSDU
* Reference value type, governance model: OPEN
* Reference value workbook [FluidModelPropertyFormulationMethod.1.xlsx](../../ReferenceValues/Published/FluidModelPropertyFormulationMethod.1.xlsx)
* Link to &rarr; Proposal workbook [schema-FluidModelPropertyFormulationMethod.1.0.0.xlsx](../../Proposals/reference-data/schema-FluidModelPropertyFormulationMethod.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema FluidModelPropertyFormulationMethod.1.0.0.json](../../Authoring/reference-data/FluidModelPropertyFormulationMethod.1.0.0.json)
* Link to &rarr; [Generated Schema FluidModelPropertyFormulationMethod.1.0.0.json](../../Generated/reference-data/FluidModelPropertyFormulationMethod.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource FluidModelPropertyFormulationMethod.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/reference-data/FluidModelPropertyFormulationMethod.1.0.0.json)
* Link to &rarr; [Example Record FluidModelPropertyFormulationMethod.1.0.0.json](../../Examples/reference-data/FluidModelPropertyFormulationMethod.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams FluidModelPropertyFormulationMethod


## Outgoing Relationships for FluidModelPropertyFormulationMethod

<details><summary>Expand for Outgoing reference-data Relationships for included Fragments</summary>

| Outgoing reference-data Relationships for included Fragments |
|:----:|
| ![AbstractSystemProperties](../_diagrams/FragmentRelations/AbstractSystemProperties.1.0.0.png) |
| ![AbstractCommonResources](../_diagrams/FragmentRelations/AbstractCommonResources.1.0.1.png) |
| ![AbstractReferenceType](../_diagrams/FragmentRelations/AbstractReferenceType.1.0.0.png) |

</details>

![FluidModelPropertyFormulationMethod](../_diagrams/reference-data/FluidModelPropertyFormulationMethod.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## FluidModelPropertyFormulationMethod Referenced by other Entities

![FluidModelPropertyFormulationMethod](../_diagrams/reference-data/FluidModelPropertyFormulationMethod.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# FluidModelPropertyFormulationMethod Properties

## 1. Table of FluidModelPropertyFormulationMethod System Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:reference-data\-\-FluidModelPropertyFormulationMethod:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--FluidModelPropertyFormulationMethod:1acf34a2-4e10-5a48-bb9e-9599511e5e2c|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--FluidModelPropertyFormulationMethod:1.0.0|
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


## 2. Table of FluidModelPropertyFormulationMethod Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.1](../abstract/AbstractCommonResources.1.0.1.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 3. Table of FluidModelPropertyFormulationMethod Data Properties, Section AbstractReferenceType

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


## 4. Table of FluidModelPropertyFormulationMethod Data Properties, Section IndividualProperties


### 4.1. Table of FluidModelPropertyFormulationMethod Data Properties, Section data

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 5. Table of FluidModelPropertyFormulationMethod Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Reference Values for FluidModelPropertyFormulationMethod

* Status: Published
* Governance: OPEN
* The table below shows all 35 values in the reference-values repository's manifest.
* Link to the full reference value manifest for &rarr; [FluidModelPropertyFormulationMethod](../../ReferenceValues/Manifests/reference-data/OPEN/FluidModelPropertyFormulationMethod.1.json).
* Link to the reference value workbook for &rarr; [FluidModelPropertyFormulationMethod.1.xlsx](../../ReferenceValues/Published/FluidModelPropertyFormulationMethod.1.xlsx).

|`id` with prefix `namespace:reference-data--FluidModelPropertyFormulationMethod:`|Code|Name|NameAlias|Description|ID|AttributionAuthority|AttributionRevision|Source|CommitDate|(COMPANY: insert comment)|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|BlackOil.DeadOil|BlackOil.DeadOil|BlackOil.DeadOil|-|Specifies the properties of a dead oil fluid model. In the context of fluid modeling, this means that the table defines a single hydrocarbon phase (usually oil). In this context, the oil defined is only &quot;dead&quot; in the sense that it won&#x27;t drop below the saturation pressure (that is, bubble point or dew point) in the reservoir.|BlackOil.DeadOil|OSDU|evergreen|Workbook ReferenceValues/Published/FluidModelPropertyFormulationMethod.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|-|
|BlackOil.DryGas|BlackOil.DryGas|BlackOil.DryGas|-|Specifies the properties of a dry gas fluid model. Dry gas does not contain condensable hydrocarbons.|BlackOil.DryGas|OSDU|evergreen|Workbook ReferenceValues/Published/FluidModelPropertyFormulationMethod.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|-|
|BlackOil.MiscibleFluidModel|BlackOil.MiscibleFluidModel|BlackOil.MiscibleFluidModel|-|The miscible fluid model is an implementation of the empirical treatment suggested by M. Todd and W. Longstaff, which contains four tables - two representing a typical black oil model (with a table for oil and one for gas), a third representing injection gas, and a fourth that contains parameters for miscibility.|BlackOil.MiscibleFluidModel|OSDU|evergreen|Workbook ReferenceValues/Published/FluidModelPropertyFormulationMethod.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|-|
|BlackOil.SaturatedOil|BlackOil.SaturatedOil|BlackOil.SaturatedOil|-|Specifies the properties of a live oil fluid model in compressibility form, where undersaturated oil properties are not explicitly provided but are calculated from saturated properties with compressibilities. Live oil contains dissolved natural gas.|BlackOil.SaturatedOil|OSDU|evergreen|Workbook ReferenceValues/Published/FluidModelPropertyFormulationMethod.1.xlsx; commit SHA fa40b5ae.|2025-11-13T14:45:15+00:00|-|
|BlackOil.SimulatedLiberation|BlackOil.SimulatedLiberation|BlackOil.SimulatedLiberation|-|Represents a live fluid model simulated according to a particular flash mechanism. Contrasting with other methods, usually this formulation method has a single table containing descriptions of all the phases rather than multiple tables for that purpose, and is used in practical applications other than reservoir simulation.|BlackOil.SimulatedLiberation|OSDU|evergreen|Workbook ReferenceValues/Published/FluidModelPropertyFormulationMethod.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|-|
|BlackOil.UndersaturatedOil|BlackOil.UndersaturatedOil|BlackOil.UndersaturatedOil|-|Specifies the properties of a live oil fluid model, where properties of the undersaturated oil are explicitly provided. Live oil contains dissolved natural gas.|BlackOil.UndersaturatedOil|OSDU|evergreen|Workbook ReferenceValues/Published/FluidModelPropertyFormulationMethod.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|-|
|BlackOil.WaterCompressibilities|BlackOil.WaterCompressibilities|BlackOil.WaterCompressibilities|-|Specifies the properties of water in compressibility form, where water properties are not explicitly provided but are calculated from reference properties (i.e. density and viscosity), given at the reference pressure, with compressibilities.|BlackOil.WaterCompressibilities|OSDU|evergreen|Workbook ReferenceValues/Published/FluidModelPropertyFormulationMethod.1.xlsx; commit SHA fa40b5ae.|2025-11-13T14:45:15+00:00|-|
|BlackOil.WaterTable|BlackOil.WaterTable|BlackOil.WaterTable|-|Specifies the properties of water, where properties of the water are explicitly provided at different pressures.|BlackOil.WaterTable|OSDU|evergreen|Workbook ReferenceValues/Published/FluidModelPropertyFormulationMethod.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|-|
|BlackOil.WetGas|BlackOil.WetGas|BlackOil.WetGas|-|Specifies the properties of a wet gas fluid model. Wet gas contains condensable hydrocarbons.|BlackOil.WetGas|OSDU|evergreen|Workbook ReferenceValues/Published/FluidModelPropertyFormulationMethod.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|-|
|Compositional.Andrade|Compositional.Andrade|Compositional.Andrade|-|Using the Andrade compositional viscosity model. (Model requires individual component property input.)|Compositional.Andrade|OSDU|evergreen|Workbook ReferenceValues/Published/FluidModelPropertyFormulationMethod.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|-|
|Compositional.BenedictWebbRubin|Compositional.BenedictWebbRubin|Compositional.BenedictWebbRubin|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"BWR",<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasNameTypeID":&nbsp;"AliasNameType:Abbreviation:"<br>&nbsp;&nbsp;}<br>]|Using the Benedict-Webb-Rubin EoS to determine phase equilibria (presence, amount, and physical properties of phases). This is a non-cubic, multi-parameter EoS.|Compositional.BenedictWebbRubin|OSDU|evergreen|Workbook ReferenceValues/Published/FluidModelPropertyFormulationMethod.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|-|
|Compositional.CarrKobayashiBurrows54|Compositional.CarrKobayashiBurrows54|Compositional.CarrKobayashiBurrows54|-|Using the Carr-Kobayashi-Burrows (1954) correlation method to calculate vapor-phase viscosity.|Compositional.CarrKobayashiBurrows54|OSDU|evergreen|Workbook ReferenceValues/Published/FluidModelPropertyFormulationMethod.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|-|
|Compositional.ChainOfRotator|Compositional.ChainOfRotator|Compositional.ChainOfRotator|-|Using the Chain of Rotator model to calculate density of phases. This model represents fluid molecules as a chain of rotating units connected by bonds.|Compositional.ChainOfRotator|OSDU|evergreen|Workbook ReferenceValues/Published/FluidModelPropertyFormulationMethod.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|-|
|Compositional.ComponentSolubilityInWaterCorrelation|Compositional.ComponentSolubilityInWaterCorrelation|Compositional.ComponentSolubilityInWaterCorrelation|-|Using the function for modeling component solubility in the aqueous phase as a correlation, where solubility values (e.g., gas-water ratio values) are not explicitly provided but are calculated from reference properties or parameters such as temperature, pressure, and component interaction coefficients.|Compositional.ComponentSolubilityInWaterCorrelation|OSDU|evergreen|Workbook ReferenceValues/Published/FluidModelPropertyFormulationMethod.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|-|
|Compositional.ComponentSolubilityInWaterTable|Compositional.ComponentSolubilityInWaterTable|Compositional.ComponentSolubilityInWaterTable|-|Using the function for modeling component solubility in the aqueous phase as a table, where discrete solubility values (e.g., gas-water ratio values) at specific pressures and/or temperatures are explicitly provided.|Compositional.ComponentSolubilityInWaterTable|OSDU|evergreen|Workbook ReferenceValues/Published/FluidModelPropertyFormulationMethod.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|Description Hussein found: &quot;Component solubility in the aqueous phase This option (also known as &#x27;component solubility in water&#x27; and abbreviated to CSIW) enables the simulation of a three-phase equilibrium of aqueous, liquid, and vapor phases for non-thermal and thermal compositional models. You can use this functionality to simulate CO2 storage in saline aquifers or depleted reservoirs. When combined with solids and reactions, the impact of processes such as mineralization and salt precipitation can also be included in the simulation. If a CSIW case has more than one water-soluble hydrocarbon component, it is assumed that the aqueous solubility of the hydrocarbon component is not affected by the existence of other hydrocarbon components in the aqueous phase.&quot;|
|Compositional.Compressibility|Compositional.Compressibility|Compositional.Compressibility|-|A table of components in both liquid and vapor phases using a reference value and with compressibility and/or expansivity, with their compositional data (in conjunction with a mixing rule). This is used to calculate density and is often used in thermal compositional models.|Compositional.Compressibility|OSDU|evergreen|Workbook ReferenceValues/Published/FluidModelPropertyFormulationMethod.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|-|
|Compositional.CSPedersen84|Compositional.CSPedersen84|Compositional.CSPedersen84|-|Using the Corresponding State Pedersen 1984 compositional viscosity model. (Model requires individual component property input.)|Compositional.CSPedersen84|OSDU|evergreen|Workbook ReferenceValues/Published/FluidModelPropertyFormulationMethod.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|-|
|Compositional.CSPedersen87|Compositional.CSPedersen87|Compositional.CSPedersen87|-|Using the Corresponding State Pedersen 1987 compositional viscosity model. (Model requires individual component property input.) This is an extension of Pedersen&#x27;s 1984 model, designed to handle heavier oils.|Compositional.CSPedersen87|OSDU|evergreen|Workbook ReferenceValues/Published/FluidModelPropertyFormulationMethod.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|-|
|Compositional.CubicPlusAssociations|Compositional.CubicPlusAssociations|Compositional.CubicPlusAssociations|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"CPA",<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasNameTypeID":&nbsp;"AliasNameType:Abbreviation:"<br>&nbsp;&nbsp;}<br>]|Using the Cubic Plus Associations EoS to determine phase equilibria (presence, amount, and physical properties of phases). This adds terms to a cubic EoS to model systems with associating molecules. This is a non-cubic, multi-parameter EoS.|Compositional.CubicPlusAssociations|OSDU|evergreen|Workbook ReferenceValues/Published/FluidModelPropertyFormulationMethod.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|-|
|Compositional.EnthalpyTable|Compositional.EnthalpyTable|Compositional.EnthalpyTable|-|Component enthalpy values are provided in table format, usually as a function of temperature, but possibly pressure.|Compositional.EnthalpyTable|OSDU|evergreen|Workbook ReferenceValues/Published/FluidModelPropertyFormulationMethod.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|-|
|Compositional.FrictionTheory|Compositional.FrictionTheory|Compositional.FrictionTheory|-|Using the Friction Theory compositional viscosity model. (Model requires individual component property input.)|Compositional.FrictionTheory|OSDU|evergreen|Workbook ReferenceValues/Published/FluidModelPropertyFormulationMethod.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|-|
|Compositional.HeatCapacities|Compositional.HeatCapacities|Compositional.HeatCapacities|-|Defines four or more coefficients of component ideal gas heat capacity as part of a polynomial correlation. For the purpose of calculating vapor and liquid enthalpy, the model may also require vaporization heat and the reference temperature.|Compositional.HeatCapacities|OSDU|evergreen|Workbook ReferenceValues/Published/FluidModelPropertyFormulationMethod.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|-|
|Compositional.KValueCorrelation|Compositional.KValueCorrelation|Compositional.KValueCorrelation|-|Using a correlation (e.g., Antonie or Crookston) to calculate K-value.|Compositional.KValueCorrelation|OSDU|evergreen|Workbook ReferenceValues/Published/FluidModelPropertyFormulationMethod.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|-|
|Compositional.KValueTables|Compositional.KValueTables|Compositional.KValueTables|-|Using K-values that are provided in tables as a function of pressure, temperature, or both.|Compositional.KValueTables|OSDU|evergreen|Workbook ReferenceValues/Published/FluidModelPropertyFormulationMethod.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|-|
|Compositional.LeeGonzalezEakin66|Compositional.LeeGonzalezEakin66|Compositional.LeeGonzalezEakin66|-|Using the Lee-Gonzalez-Eakin (1966) correlation method to calculate vapor-phase viscosity.|Compositional.LeeGonzalezEakin66|OSDU|evergreen|Workbook ReferenceValues/Published/FluidModelPropertyFormulationMethod.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|-|
|Compositional.LohrenzBrayClarkExponential|Compositional.LohrenzBrayClarkExponential|Compositional.LohrenzBrayClarkExponential|-|Using the Lohrenz-Bray-Clark Exponential compositional viscosity model. (Model requires individual component property input.) This is a refined version of the LBC model, incorporating an exponential function.|Compositional.LohrenzBrayClarkExponential|OSDU|evergreen|Workbook ReferenceValues/Published/FluidModelPropertyFormulationMethod.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|-|
|Compositional.LohrenzBrayClark|Compositional.LohrenzBrayClark|Compositional.LohrenzBrayClark|-|Using the Lohrenz-Bray-Clark (LBC) compositional viscosity model. (Model requires individual component property input.)|Compositional.LohrenzBrayClark|OSDU|evergreen|Workbook ReferenceValues/Published/FluidModelPropertyFormulationMethod.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|-|
|Compositional.PengRobinson-3PR|Compositional.PengRobinson-3PR|Compositional.PengRobinson-3PR|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"PR-3PR",<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasNameTypeID":&nbsp;"AliasNameType:Abbreviation:"<br>&nbsp;&nbsp;}<br>]|Using the Peng-Robinson (original 1976) EoS, extended to use volume-shift as a third parameter, to determine phase equilibria (presence, amount, and physical properties of phases). This is a cubic EoS.|Compositional.PengRobinson-3PR|OSDU|evergreen|Workbook ReferenceValues/Published/FluidModelPropertyFormulationMethod.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|-|
|Compositional.PengRobinson78-3PR|Compositional.PengRobinson78-3PR|Compositional.PengRobinson78-3PR|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"PR78-3PR",<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasNameTypeID":&nbsp;"AliasNameType:Abbreviation:"<br>&nbsp;&nbsp;}<br>]|Using the Peng-Robinson 1978 EoS, extended to use volume-shift as a third parameter, to determine phase equilibria (presence, amount, and physical properties of phases). This is a cubic EoS.|Compositional.PengRobinson78-3PR|OSDU|evergreen|Workbook ReferenceValues/Published/FluidModelPropertyFormulationMethod.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|-|
|Compositional.PengRobinson78|Compositional.PengRobinson78|Compositional.PengRobinson78|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"PR78",<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasNameTypeID":&nbsp;"AliasNameType:Abbreviation:"<br>&nbsp;&nbsp;}<br>]|Using the Peng-Robinson 1978 EoS to determine phase equilibria (presence, amount, and physical properties of phases). This is a cubic EoS.|Compositional.PengRobinson78|OSDU|evergreen|Workbook ReferenceValues/Published/FluidModelPropertyFormulationMethod.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|-|
|Compositional.PengRobinson|Compositional.PengRobinson|Compositional.PengRobinson|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"PR",<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasNameTypeID":&nbsp;"AliasNameType:Abbreviation:"<br>&nbsp;&nbsp;}<br>]|Using the Peng-Robinson (original 1976) EoS to determine phase equilibria (presence, amount, and physical properties of phases). This is a cubic EoS.|Compositional.PengRobinson|OSDU|evergreen|Workbook ReferenceValues/Published/FluidModelPropertyFormulationMethod.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|-|
|Compositional.PerturbedChainVersionOfStatisticalAssociatingFluidTheory|Compositional.PerturbedChainVersionOfStatisticalAssociatingFluidTheory|Compositional.PerturbedChainVersionOfStatisticalAssociatingFluidTheory|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"PC-SAFT",<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasNameTypeID":&nbsp;"AliasNameType:Abbreviation:"<br>&nbsp;&nbsp;}<br>]|Using the Perturbed Chain Version Of Statistical Associating Fluid Theory EoS to determine phase equilibria (presence, amount, and physical properties of phases). This is a molecular-based EoS, extended to chain-like and associating molecules. This is a non-cubic, multi-parameter EoS.|Compositional.PerturbedChainVersionOfStatisticalAssociatingFluidTheory|OSDU|evergreen|Workbook ReferenceValues/Published/FluidModelPropertyFormulationMethod.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|-|
|Compositional.SoaveRedlichKwong-3PR|Compositional.SoaveRedlichKwong-3PR|Compositional.SoaveRedlichKwong-3PR|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"SRK-3PR",<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasNameTypeID":&nbsp;"AliasNameType:Abbreviation:"<br>&nbsp;&nbsp;}<br>]|Using the Soave-Redlich-Kwong EoS, extended to use volume-shift as a third parameter to determine phase equilibria (presence, amount, and physical properties of phases). This is a cubic EoS.|Compositional.SoaveRedlichKwong-3PR|OSDU|evergreen|Workbook ReferenceValues/Published/FluidModelPropertyFormulationMethod.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|-|
|Compositional.SoaveRedlichKwong|Compositional.SoaveRedlichKwong|Compositional.SoaveRedlichKwong|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"SRK",<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasNameTypeID":&nbsp;"AliasNameType:Abbreviation:"<br>&nbsp;&nbsp;}<br>]|Using the Soave-Redlich-Kwong EoS to determine phase equilibria (presence, amount, and physical properties of phases). This is a cubic EoS.|Compositional.SoaveRedlichKwong|OSDU|evergreen|Workbook ReferenceValues/Published/FluidModelPropertyFormulationMethod.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|-|
|Compositional.WaterThermalModel|Compositional.WaterThermalModel|Compositional.WaterThermalModel|-|Manages different models for water and steam properties in thermal simulations. These include liquid and vapor densities, viscosities, and enthalpies.|Compositional.WaterThermalModel|OSDU|evergreen|Workbook ReferenceValues/Published/FluidModelPropertyFormulationMethod.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|-|


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# FluidModelPropertyFormulationMethod.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Referred to by | [FluidModel.1.0.0](../work-product-component/FluidModel.1.0.0.md) | BasisOfModelling.ModelPropertyFormulationMethods[].ModelPropertyFormulationMethodID | one |  |

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# FluidModelPropertyFormulationMethod.1.0.0 Usage (Untyped References)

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