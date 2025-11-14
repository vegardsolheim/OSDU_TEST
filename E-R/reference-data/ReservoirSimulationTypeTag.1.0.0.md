<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# ReservoirSimulationTypeTag [Status: Accepted]
List of higher level grouping terms that are used to search for reservoir simulation models based on various aspects of model type (e.g., purpose).
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--ReservoirSimulationTypeTag:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M26.0, tag v0.29.0
* Governance Authorities: OSDU
* Reference value type, governance model: OPEN
* Reference value workbook [ReservoirSimulationTypeTag.1.xlsx](../../ReferenceValues/Published/ReservoirSimulationTypeTag.1.xlsx)
* Link to &rarr; Proposal workbook [schema-ReservoirSimulationTypeTag.1.0.0.xlsx](../../Proposals/reference-data/schema-ReservoirSimulationTypeTag.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema ReservoirSimulationTypeTag.1.0.0.json](../../Authoring/reference-data/ReservoirSimulationTypeTag.1.0.0.json)
* Link to &rarr; [Generated Schema ReservoirSimulationTypeTag.1.0.0.json](../../Generated/reference-data/ReservoirSimulationTypeTag.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource ReservoirSimulationTypeTag.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/reference-data/ReservoirSimulationTypeTag.1.0.0.json)
* Link to &rarr; [Example Record ReservoirSimulationTypeTag.1.0.0.json](../../Examples/reference-data/ReservoirSimulationTypeTag.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams ReservoirSimulationTypeTag


## Outgoing Relationships for ReservoirSimulationTypeTag

<details><summary>Expand for Outgoing reference-data Relationships for included Fragments</summary>

| Outgoing reference-data Relationships for included Fragments |
|:----:|
| ![AbstractSystemProperties](../_diagrams/FragmentRelations/AbstractSystemProperties.1.0.0.png) |
| ![AbstractCommonResources](../_diagrams/FragmentRelations/AbstractCommonResources.1.0.1.png) |
| ![AbstractReferenceType](../_diagrams/FragmentRelations/AbstractReferenceType.1.0.0.png) |

</details>

![ReservoirSimulationTypeTag](../_diagrams/reference-data/ReservoirSimulationTypeTag.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## ReservoirSimulationTypeTag Referenced by other Entities

![ReservoirSimulationTypeTag](../_diagrams/reference-data/ReservoirSimulationTypeTag.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# ReservoirSimulationTypeTag Properties

## 1. Table of ReservoirSimulationTypeTag System Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:reference-data\-\-ReservoirSimulationTypeTag:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--ReservoirSimulationTypeTag:19a0395c-2f45-52dc-93fe-8423b8b7c47b|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--ReservoirSimulationTypeTag:1.0.0|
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


## 2. Table of ReservoirSimulationTypeTag Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.1](../abstract/AbstractCommonResources.1.0.1.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 3. Table of ReservoirSimulationTypeTag Data Properties, Section AbstractReferenceType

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


## 4. Table of ReservoirSimulationTypeTag Data Properties, Section IndividualProperties


### 4.1. Table of ReservoirSimulationTypeTag Data Properties, Section data

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.ReservoirSimulationTypeTagCategoryID<br> &rarr; [ReservoirSimulationTypeTagCategory](ReservoirSimulationTypeTagCategory.1.0.0.md)| |string|optional|Reservoir Simulation Type Tag Category ID|The category that classifies the reservoir simulation type tag more broadly for filtering purposes.|<code>^[\w\-\.]+:reference-data\-\-ReservoirSimulationTypeTagCategory:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [ReservoirSimulationTypeTagCategory](ReservoirSimulationTypeTagCategory.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 5. Table of ReservoirSimulationTypeTag Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Reference Values for ReservoirSimulationTypeTag

* Status: Published
* Governance: OPEN
* The table below shows all 26 values in the reference-values repository's manifest.
* Link to the full reference value manifest for &rarr; [ReservoirSimulationTypeTag](../../ReferenceValues/Manifests/reference-data/OPEN/ReservoirSimulationTypeTag.1.json).
* Link to the reference value workbook for &rarr; [ReservoirSimulationTypeTag.1.xlsx](../../ReferenceValues/Published/ReservoirSimulationTypeTag.1.xlsx).

|`id` with prefix `namespace:reference-data--ReservoirSimulationTypeTag:`|Code|Name|NameAlias|Description|ID|ReservoirSimulationTypeTagCategoryIDs|AttributionAuthority|AttributionRevision|Source|CommitDate|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|Alkaline|Alkaline|Alkaline|-|Injection of alkaline chemicals to react with acidic components in crude oil, forming in-situ soaps to improve recovery.|Alkaline|EnhancedOilRecoveryProcesses|OSDU|evergreen|Workbook ReferenceValues/Published/ReservoirSimulationTypeTag.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|
|BlackOil|BlackOil|Black Oil|-|The Black Oil Fluid Model is a simplified approach to modeling reservoir fluids, commonly used for reservoirs containing primarily oil and associated gas and works well when fluid compositions change relatively little during production. This model assumes that oil, gas, and water exist as distinct phases, each described by a few key properties. Includes empirical correlations (GOR, Rs, etc.)|BlackOil|ReservoirSimulationFluidModel|OSDU|evergreen|Workbook ReferenceValues/Published/ReservoirSimulationTypeTag.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|
|CarbonStorage|CarbonStorage|Carbon Storage|-|Injection of CO2 into reservoirs for long-term storage.|CarbonStorage|AdditionalCharacteristics|OSDU|evergreen|Workbook ReferenceValues/Published/ReservoirSimulationTypeTag.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|
|Combustion|Combustion|Combustion|-|A thermal method where part of the reservoir oil is burned to generate heat and improve recovery.|Combustion|EnhancedOilRecoveryProcesses|OSDU|evergreen|Workbook ReferenceValues/Published/ReservoirSimulationTypeTag.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|
|Compositional|Compositional|Compositional|-|The Compositional Fluid Model is a more detailed approach to modeling reservoir fluids. It explicitly represents fluid composition using individual hydrocarbon components (e.g., methane, ethane, propane, etc.) and other components like CO2, N2, and water. This model accounts for changes in fluid composition and phase behavior during production, injection, and depletion. Includes thermodynamics-based Equations-of-State with full composition modeling.|Compositional|ReservoirSimulationFluidModel|OSDU|evergreen|Workbook ReferenceValues/Published/ReservoirSimulationTypeTag.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|
|CoupledReservoirModel|CoupledReservoirModel|Coupled Reservoir Model|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Multi&nbsp;Physics&nbsp;Model"<br>&nbsp;&nbsp;}<br>]|Links reservoir simulation with other physics (e.g., thermal, geomechanics) for more realistic predictions.|CoupledReservoirModel|IntegratedAssetModel|OSDU|evergreen|Workbook ReferenceValues/Published/ReservoirSimulationTypeTag.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|
|CoupledReservoirNetworkModel|CoupledReservoirNetworkModel|Coupled Reservoir-Network Model|-|Combines reservoir simulation with surface network modeling to optimize flow from reservoir to processing facilities (e.g., GAP, ENS).|CoupledReservoirNetworkModel|IntegratedAssetModel|OSDU|evergreen|Workbook ReferenceValues/Published/ReservoirSimulationTypeTag.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|
|DeclineCurveAnalysisModel|DeclineCurveAnalysisModel|Decline Curve Analysis Model|-|Empirical or analytical method that uses historical production trends to forecast future performance, often applied when data is limited.|DeclineCurveAnalysisModel|ReservoirSimulationModelResolution|OSDU|evergreen|Workbook ReferenceValues/Published/ReservoirSimulationTypeTag.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|
|DualPermeability|DualPermeability|Dual Permeability|-|Similar to dual porosity but allows fluid flow within both matrix and fracture systems, improving accuracy for fracture-dominated flow.|DualPermeability|NaturallyFracturedReservoirModel|OSDU|evergreen|Workbook ReferenceValues/Published/ReservoirSimulationTypeTag.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|
|DualPorosity|DualPorosity|Dual Porosity|-|A reservoir modeling approach that represents two distinct storage systems: the rock matrix (high storage, low permeability) and fractures (low storage, high permeability). Common in naturally fractured reservoirs.|DualPorosity|NaturallyFracturedReservoirModel|OSDU|evergreen|Workbook ReferenceValues/Published/ReservoirSimulationTypeTag.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|
|FullFieldModel|FullFieldModel|Full Field Model|-|Represents the entire reservoir system, including all wells and boundaries, for comprehensive forecasting and optimization.|FullFieldModel|ReservoirSimulationModelResolution|OSDU|evergreen|Workbook ReferenceValues/Published/ReservoirSimulationTypeTag.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|
|GasStorage|GasStorage|Gas Storage|-|Injection of gas into depleted reservoirs or aquifers for seasonal storage.|GasStorage|AdditionalCharacteristics|OSDU|evergreen|Workbook ReferenceValues/Published/ReservoirSimulationTypeTag.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|
|LowSalinityWaterflooding|LowSalinityWaterflooding|Low-salinity Waterflooding|-|Injection of low-salinity water to alter wettability and improve oil recovery.|LowSalinityWaterflooding|EnhancedOilRecoveryProcesses|OSDU|evergreen|Workbook ReferenceValues/Published/ReservoirSimulationTypeTag.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|
|MaterialBalanceModel|MaterialBalanceModel|Material Balance Model|-|Analytical approach using reservoir pressure and production data to estimate hydrocarbons in place and predict performance without detailed spatial simulation.|MaterialBalanceModel|ReservoirSimulationModelResolution|OSDU|evergreen|Workbook ReferenceValues/Published/ReservoirSimulationTypeTag.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|
|MiscibleGasInjection|MiscibleGasInjection|Miscible Gas Injection|-|Injection of gas at pressures where it becomes miscible with reservoir oil, reducing interfacial tension and improving displacement efficiency.|MiscibleGasInjection|EnhancedOilRecoveryProcesses|OSDU|evergreen|Workbook ReferenceValues/Published/ReservoirSimulationTypeTag.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|
|MultiFieldModel|MultiFieldModel|Multi Field Model|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Multi&nbsp;Reservoir&nbsp;Model"<br>&nbsp;&nbsp;}<br>]|Integrates multiple reservoirs or fields into one simulation for shared infrastructure or combined optimization.|MultiFieldModel|ReservoirSimulationModelResolution|OSDU|evergreen|Workbook ReferenceValues/Published/ReservoirSimulationTypeTag.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|
|Polymer|Polymer|Polymer|-|Injection of water mixed with polymer molecules to increase water viscosity and improve sweep efficiency by reducing water mobility.|Polymer|EnhancedOilRecoveryProcesses|OSDU|evergreen|Workbook ReferenceValues/Published/ReservoirSimulationTypeTag.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|
|ReservoirFlowSimulationModel|ReservoirFlowSimulationModel|Reservoir Flow Simulation Model|-|Dynamic model that simulates fluid flow in porous media based on pressure, saturation, and rock/fluid properties.|ReservoirFlowSimulationModel|ReservoirSimulationModelType|OSDU|evergreen|Workbook ReferenceValues/Published/ReservoirSimulationTypeTag.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|
|ReservoirGeomechanicsSimulationModel|ReservoirGeomechanicsSimulationModel|Reservoir Geomechanics Simulation Model|-|Incorporates rock deformation and stress changes into reservoir simulation, critical for subsidence, fracture propagation, and well integrity.|ReservoirGeomechanicsSimulationModel|ReservoirSimulationModelType|OSDU|evergreen|Workbook ReferenceValues/Published/ReservoirSimulationTypeTag.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|
|SAGD|SAGD|SAGD|-|Steam-Assisted Gravity Drainage is a thermal recovery process where at least two horizontal wells are used: steam is injected in an upper well, and oil drains to a lower producer by gravity.|SAGD|EnhancedOilRecoveryProcesses|OSDU|evergreen|Workbook ReferenceValues/Published/ReservoirSimulationTypeTag.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|
|SectorModel|SectorModel|Sector Model|-|A smaller portion of the full reservoir model used for detailed studies or sensitivity analysis without simulating the entire field.|SectorModel|ReservoirSimulationModelResolution|OSDU|evergreen|Workbook ReferenceValues/Published/ReservoirSimulationTypeTag.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|
|Steam|Steam|Steam|-|Injection of high-temperature steam into the reservoir to improve recovery.|Steam|EnhancedOilRecoveryProcesses|OSDU|evergreen|Workbook ReferenceValues/Published/ReservoirSimulationTypeTag.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|
|Surfactant|Surfactant|Surfactant|-|Injection of chemicals that reduce interfacial tension (IFT) between phases, improving recovery.|Surfactant|EnhancedOilRecoveryProcesses|OSDU|evergreen|Workbook ReferenceValues/Published/ReservoirSimulationTypeTag.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|
|Thermal|Thermal|Thermal|-|The Thermal Compositional Fluid Model is a compositional model that also accounts for the effect of temperature on key fluid properties like viscosity, density, and phase equilibria. It is used for scenarios where heat transfer and thermal effects significantly influence fluid behavior, such as in heavy oil recovery, steam injection, or thermal enhanced oil recovery (EOR) processes.|Thermal|ReservoirSimulationFluidModel|OSDU|evergreen|Workbook ReferenceValues/Published/ReservoirSimulationTypeTag.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|
|TriplePorosity|TriplePorosity|Triple Porosity|-|Extends dual porosity by adding a third system (e.g., vugs or micro-fractures), used for highly complex carbonate reservoirs.|TriplePorosity|NaturallyFracturedReservoirModel|OSDU|evergreen|Workbook ReferenceValues/Published/ReservoirSimulationTypeTag.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|
|Waterflooding|Waterflooding|Waterflooding|-|Injection of water to maintain pressure and displace oil toward producers.|Waterflooding|EnhancedOilRecoveryProcesses|OSDU|evergreen|Workbook ReferenceValues/Published/ReservoirSimulationTypeTag.1.xlsx; commit SHA 5c693079.|2025-11-11T04:54:42+00:00|


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# ReservoirSimulationTypeTag.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Referred to by | [ReservoirSimulationModel.1.0.0](../work-product-component/ReservoirSimulationModel.1.0.0.md) | ReservoirSimulationTypeTagIDs[] | many (as array) |  |

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# ReservoirSimulationTypeTag.1.0.0 Usage (Untyped References)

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