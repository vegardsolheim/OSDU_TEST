<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# ReservoirEstimatedVolumePropertyType [Status: Pending]
The list of estimated in-place or technical recoverable volume property types.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--ReservoirEstimatedVolumePropertyType:1.0.0`
* Schema status: DEVELOPMENT
* Governance Authorities: OSDU
* Reference value type, governance model: OPEN
* Reference value workbook [ReservoirEstimatedVolumePropertyType.1.0.0.xlsx](../../ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx)
* Link to &rarr; Proposal workbook [schema-ReservoirEstimatedVolumePropertyType.1.0.0.xlsx](../../Proposals/reference-data/schema-ReservoirEstimatedVolumePropertyType.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema ReservoirEstimatedVolumePropertyType.1.0.0.json](../../Authoring/reference-data/ReservoirEstimatedVolumePropertyType.1.0.0.json)
* Link to &rarr; [Generated Schema ReservoirEstimatedVolumePropertyType.1.0.0.json](../../Generated/reference-data/ReservoirEstimatedVolumePropertyType.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource ReservoirEstimatedVolumePropertyType.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/reference-data/ReservoirEstimatedVolumePropertyType.1.0.0.json)
* Link to &rarr; [Example Record ReservoirEstimatedVolumePropertyType.1.0.0.json](../../Examples/reference-data/ReservoirEstimatedVolumePropertyType.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams ReservoirEstimatedVolumePropertyType


## Outgoing Relationships for ReservoirEstimatedVolumePropertyType

![ReservoirEstimatedVolumePropertyType](../_diagrams/reference-data/ReservoirEstimatedVolumePropertyType.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## ReservoirEstimatedVolumePropertyType Referenced by other Entities

![ReservoirEstimatedVolumePropertyType](../_diagrams/reference-data/ReservoirEstimatedVolumePropertyType.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# ReservoirEstimatedVolumePropertyType Properties

## 1. Table of ReservoirEstimatedVolumePropertyType System Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:reference-data\-\-ReservoirEstimatedVolumePropertyType:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--ReservoirEstimatedVolumePropertyType:c702a45d-8252-53e9-a79d-130dc84eefbb|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--ReservoirEstimatedVolumePropertyType:1.0.0|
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


## 2. Table of ReservoirEstimatedVolumePropertyType Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.0](../abstract/AbstractCommonResources.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 3. Table of ReservoirEstimatedVolumePropertyType Data Properties, Section AbstractReferenceType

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


## 4. Table of ReservoirEstimatedVolumePropertyType Data Properties, Section IndividualProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 5. Table of ReservoirEstimatedVolumePropertyType Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Reference Values for ReservoirEstimatedVolumePropertyType.1.0.0

* Status: Authoring
* Governance: OPEN
* The table below **is truncated** and shows only 100 of total 120 values in the reference-values repository's manifest.
* Link to the full reference value manifest for &rarr; [ReservoirEstimatedVolumePropertyType](../../ReferenceValues/Manifests/reference-data/OPEN/ReservoirEstimatedVolumePropertyType.1.0.0.json).
* Link to the reference value workbook for &rarr; [ReservoirEstimatedVolumePropertyType.1.0.0.xlsx](../../ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx).

|`id` with prefix `namespace:reference-data--ReservoirEstimatedVolumePropertyType:`|Code|Name|Alias|Description|AttributionAuthority|Source|
|-----|-----|-----|-----|-----|-----|-----|
|Reservoir.AssociatedGas.P1|Reservoir.AssociatedGas.P1|Reservoir Estimated Volume for AssociatedGas, P1.|-|Reservoir estimated volume for AssociatedGas with probability P1.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Reservoir.AssociatedGas.P2|Reservoir.AssociatedGas.P2|Reservoir Estimated Volume for AssociatedGas, P2.|-|Reservoir estimated volume for AssociatedGas with probability P2.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Reservoir.AssociatedHydrocarbon.P1|Reservoir.AssociatedHydrocarbon.P1|Reservoir Estimated Volume for AssociatedHydrocarbon, P1.|-|Reservoir estimated volume for AssociatedHydrocarbon with probability P1.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Reservoir.AssociatedHydrocarbon.P2|Reservoir.AssociatedHydrocarbon.P2|Reservoir Estimated Volume for AssociatedHydrocarbon, P2.|-|Reservoir estimated volume for AssociatedHydrocarbon with probability P2.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Reservoir.CarbonDioxide.P1|Reservoir.CarbonDioxide.P1|Reservoir Estimated Volume for CarbonDioxide, P1.|-|Reservoir estimated volume for CarbonDioxide with probability P1.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Reservoir.CarbonDioxide.P2|Reservoir.CarbonDioxide.P2|Reservoir Estimated Volume for CarbonDioxide, P2.|-|Reservoir estimated volume for CarbonDioxide with probability P2.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Reservoir.Condensate.P1|Reservoir.Condensate.P1|Reservoir Estimated Volume for Condensate, P1.|-|Reservoir estimated volume for Condensate with probability P1.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Reservoir.Condensate.P2|Reservoir.Condensate.P2|Reservoir Estimated Volume for Condensate, P2.|-|Reservoir estimated volume for Condensate with probability P2.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Reservoir.CondensateGas.P1|Reservoir.CondensateGas.P1|Reservoir Estimated Volume for CondensateGas, P1.|-|Reservoir estimated volume for CondensateGas with probability P1.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Reservoir.CondensateGas.P2|Reservoir.CondensateGas.P2|Reservoir Estimated Volume for CondensateGas, P2.|-|Reservoir estimated volume for CondensateGas with probability P2.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Reservoir.CondensateOil.P1|Reservoir.CondensateOil.P1|Reservoir Estimated Volume for CondensateOil, P1.|-|Reservoir estimated volume for CondensateOil with probability P1.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Reservoir.CondensateOil.P2|Reservoir.CondensateOil.P2|Reservoir Estimated Volume for CondensateOil, P2.|-|Reservoir estimated volume for CondensateOil with probability P2.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Reservoir.DissolvedGas.P1|Reservoir.DissolvedGas.P1|Reservoir Estimated Volume for DissolvedGas, P1.|-|Reservoir estimated volume for DissolvedGas with probability P1.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Reservoir.DissolvedGas.P2|Reservoir.DissolvedGas.P2|Reservoir Estimated Volume for DissolvedGas, P2.|-|Reservoir estimated volume for DissolvedGas with probability P2.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Reservoir.DissolvedHydrocarbonGas.P1|Reservoir.DissolvedHydrocarbonGas.P1|Reservoir Estimated Volume for DissolvedHydrocarbonGas, P1.|-|Reservoir estimated volume for DissolvedHydrocarbonGas with probability P1.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Reservoir.DissolvedHydrocarbonGas.P2|Reservoir.DissolvedHydrocarbonGas.P2|Reservoir Estimated Volume for DissolvedHydrocarbonGas, P2.|-|Reservoir estimated volume for DissolvedHydrocarbonGas with probability P2.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Reservoir.GasCapGas.P1|Reservoir.GasCapGas.P1|Reservoir Estimated Volume for GasCapGas, P1.|-|Reservoir estimated volume for GasCapGas with probability P1.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Reservoir.GasCapGas.P2|Reservoir.GasCapGas.P2|Reservoir Estimated Volume for GasCapGas, P2.|-|Reservoir estimated volume for GasCapGas with probability P2.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Reservoir.GasCapHydrocarbonGas.P1|Reservoir.GasCapHydrocarbonGas.P1|Reservoir Estimated Volume for GasCapHydrocarbonGas, P1.|-|Reservoir estimated volume for GasCapHydrocarbonGas with probability P1.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Reservoir.GasCapHydrocarbonGas.P2|Reservoir.GasCapHydrocarbonGas.P2|Reservoir Estimated Volume for GasCapHydrocarbonGas, P2.|-|Reservoir estimated volume for GasCapHydrocarbonGas with probability P2.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Reservoir.Hydrocarbon.P1|Reservoir.Hydrocarbon.P1|Reservoir Estimated Volume for Hydrocarbon, P1.|-|Reservoir estimated volume for Hydrocarbon with probability P1.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Reservoir.Hydrocarbon.P2|Reservoir.Hydrocarbon.P2|Reservoir Estimated Volume for Hydrocarbon, P2.|-|Reservoir estimated volume for Hydrocarbon with probability P2.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Reservoir.HydrogenSulfide.P1|Reservoir.HydrogenSulfide.P1|Reservoir Estimated Volume for HydrogenSulfide, P1.|-|Reservoir estimated volume for HydrogenSulfide with probability P1.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Reservoir.HydrogenSulfide.P2|Reservoir.HydrogenSulfide.P2|Reservoir Estimated Volume for HydrogenSulfide, P2.|-|Reservoir estimated volume for HydrogenSulfide with probability P2.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Reservoir.Nitrogen.P1|Reservoir.Nitrogen.P1|Reservoir Estimated Volume for Nitrogen, P1.|-|Reservoir estimated volume for Nitrogen with probability P1.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Reservoir.Nitrogen.P2|Reservoir.Nitrogen.P2|Reservoir Estimated Volume for Nitrogen, P2.|-|Reservoir estimated volume for Nitrogen with probability P2.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Reservoir.Non-AssociatedGas.P1|Reservoir.Non-AssociatedGas.P1|Reservoir Estimated Volume for Non-AssociatedGas, P1.|-|Reservoir estimated volume for Non-AssociatedGas with probability P1.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Reservoir.Non-AssociatedGas.P2|Reservoir.Non-AssociatedGas.P2|Reservoir Estimated Volume for Non-AssociatedGas, P2.|-|Reservoir estimated volume for Non-AssociatedGas with probability P2.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Reservoir.Non-AssociatedHydrocarbonGas.P1|Reservoir.Non-AssociatedHydrocarbonGas.P1|Reservoir Estimated Volume for Non-AssociatedHydrocarbonGas, P1.|-|Reservoir estimated volume for Non-AssociatedHydrocarbonGas with probability P1.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Reservoir.Non-AssociatedHydrocarbonGas.P2|Reservoir.Non-AssociatedHydrocarbonGas.P2|Reservoir Estimated Volume for Non-AssociatedHydrocarbonGas, P2.|-|Reservoir estimated volume for Non-AssociatedHydrocarbonGas with probability P2.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Reservoir.Oil.P1|Reservoir.Oil.P1|Reservoir Estimated Volume for Oil, P1.|-|Reservoir estimated volume for Oil with probability P1.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Reservoir.Oil.P2|Reservoir.Oil.P2|Reservoir Estimated Volume for Oil, P2.|-|Reservoir estimated volume for Oil with probability P2.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Reservoir.Petroleum.P1|Reservoir.Petroleum.P1|Reservoir Estimated Volume for Petroleum, P1.|-|Reservoir estimated volume for Petroleum with probability P1.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Reservoir.Petroleum.P2|Reservoir.Petroleum.P2|Reservoir Estimated Volume for Petroleum, P2.|-|Reservoir estimated volume for Petroleum with probability P2.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Reservoir.TotalGas.P1|Reservoir.TotalGas.P1|Reservoir Estimated Volume for TotalGas, P1.|-|Reservoir estimated volume for TotalGas with probability P1.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Reservoir.TotalGas.P2|Reservoir.TotalGas.P2|Reservoir Estimated Volume for TotalGas, P2.|-|Reservoir estimated volume for TotalGas with probability P2.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Reservoir.TotalGas.P3|Reservoir.TotalGas.P3|Reservoir Estimated Volume for TotalGas, P3.|-|Reservoir estimated volume for TotalGas with probability P3.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Reservoir.TotalHydrocarbonGas.P1|Reservoir.TotalHydrocarbonGas.P1|Reservoir Estimated Volume for TotalHydrocarbonGas, P1.|-|Reservoir estimated volume for TotalHydrocarbonGas with probability P1.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Reservoir.TotalHydrocarbonGas.P2|Reservoir.TotalHydrocarbonGas.P2|Reservoir Estimated Volume for TotalHydrocarbonGas, P2.|-|Reservoir estimated volume for TotalHydrocarbonGas with probability P2.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Reservoir.Water.P1|Reservoir.Water.P1|Reservoir Estimated Volume for Water, P1.|-|Reservoir estimated volume for Water with probability P1.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Reservoir.Water.P2|Reservoir.Water.P2|Reservoir Estimated Volume for Water, P2.|-|Reservoir estimated volume for Water with probability P2.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.AssociatedGas.P1|Standard.AssociatedGas.P1|Standard Estimated Volume for AssociatedGas, P1.|-|Standard estimated volume for AssociatedGas with probability P1.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.AssociatedGas.P2|Standard.AssociatedGas.P2|Standard Estimated Volume for AssociatedGas, P2.|-|Standard estimated volume for AssociatedGas with probability P2.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.AssociatedGas.P3|Standard.AssociatedGas.P3|Standard Estimated Volume for AssociatedGas, P3.|-|Standard estimated volume for AssociatedGas with probability P3.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.AssociatedHydrocarbon.P1|Standard.AssociatedHydrocarbon.P1|Standard Estimated Volume for AssociatedHydrocarbon, P1.|-|Standard estimated volume for AssociatedHydrocarbon with probability P1.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.AssociatedHydrocarbon.P2|Standard.AssociatedHydrocarbon.P2|Standard Estimated Volume for AssociatedHydrocarbon, P2.|-|Standard estimated volume for AssociatedHydrocarbon with probability P2.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.AssociatedHydrocarbon.P3|Standard.AssociatedHydrocarbon.P3|Standard Estimated Volume for AssociatedHydrocarbon, P3.|-|Standard estimated volume for AssociatedHydrocarbon with probability P3.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.CarbonDioxide.P1|Standard.CarbonDioxide.P1|Standard Estimated Volume for CarbonDioxide, P1.|-|Standard estimated volume for CarbonDioxide with probability P1.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.CarbonDioxide.P2|Standard.CarbonDioxide.P2|Standard Estimated Volume for CarbonDioxide, P2.|-|Standard estimated volume for CarbonDioxide with probability P2.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.CarbonDioxide.P3|Standard.CarbonDioxide.P3|Standard Estimated Volume for CarbonDioxide, P3.|-|Standard estimated volume for CarbonDioxide with probability P3.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.Condensate.P1|Standard.Condensate.P1|Standard Estimated Volume for Condensate, P1.|-|Standard estimated volume for Condensate with probability P1.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.Condensate.P2|Standard.Condensate.P2|Standard Estimated Volume for Condensate, P2.|-|Standard estimated volume for Condensate with probability P2.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.Condensate.P3|Standard.Condensate.P3|Standard Estimated Volume for Condensate, P3.|-|Standard estimated volume for Condensate with probability P3.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.CondensateGas.P1|Standard.CondensateGas.P1|Standard Estimated Volume for CondensateGas, P1.|-|Standard estimated volume for CondensateGas with probability P1.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.CondensateGas.P2|Standard.CondensateGas.P2|Standard Estimated Volume for CondensateGas, P2.|-|Standard estimated volume for CondensateGas with probability P2.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.CondensateGas.P3|Standard.CondensateGas.P3|Standard Estimated Volume for CondensateGas, P3.|-|Standard estimated volume for CondensateGas with probability P3.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.CondensateOil.P1|Standard.CondensateOil.P1|Standard Estimated Volume for CondensateOil, P1.|-|Standard estimated volume for CondensateOil with probability P1.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.CondensateOil.P2|Standard.CondensateOil.P2|Standard Estimated Volume for CondensateOil, P2.|-|Standard estimated volume for CondensateOil with probability P2.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.CondensateOil.P3|Standard.CondensateOil.P3|Standard Estimated Volume for CondensateOil, P3.|-|Standard estimated volume for CondensateOil with probability P3.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.DissolvedGas.P1|Standard.DissolvedGas.P1|Standard Estimated Volume for DissolvedGas, P1.|-|Standard estimated volume for DissolvedGas with probability P1.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.DissolvedGas.P2|Standard.DissolvedGas.P2|Standard Estimated Volume for DissolvedGas, P2.|-|Standard estimated volume for DissolvedGas with probability P2.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.DissolvedGas.P3|Standard.DissolvedGas.P3|Standard Estimated Volume for DissolvedGas, P3.|-|Standard estimated volume for DissolvedGas with probability P3.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.DissolvedHydrocarbonGas.P1|Standard.DissolvedHydrocarbonGas.P1|Standard Estimated Volume for DissolvedHydrocarbonGas, P1.|-|Standard estimated volume for DissolvedHydrocarbonGas with probability P1.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.DissolvedHydrocarbonGas.P2|Standard.DissolvedHydrocarbonGas.P2|Standard Estimated Volume for DissolvedHydrocarbonGas, P2.|-|Standard estimated volume for DissolvedHydrocarbonGas with probability P2.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.DissolvedHydrocarbonGas.P3|Standard.DissolvedHydrocarbonGas.P3|Standard Estimated Volume for DissolvedHydrocarbonGas, P3.|-|Standard estimated volume for DissolvedHydrocarbonGas with probability P3.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.GasCapGas.P1|Standard.GasCapGas.P1|Standard Estimated Volume for GasCapGas, P1.|-|Standard estimated volume for GasCapGas with probability P1.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.GasCapGas.P2|Standard.GasCapGas.P2|Standard Estimated Volume for GasCapGas, P2.|-|Standard estimated volume for GasCapGas with probability P2.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.GasCapGas.P3|Standard.GasCapGas.P3|Standard Estimated Volume for GasCapGas, P3.|-|Standard estimated volume for GasCapGas with probability P3.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.GasCapHydrocarbonGas.P1|Standard.GasCapHydrocarbonGas.P1|Standard Estimated Volume for GasCapHydrocarbonGas, P1.|-|Standard estimated volume for GasCapHydrocarbonGas with probability P1.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.GasCapHydrocarbonGas.P2|Standard.GasCapHydrocarbonGas.P2|Standard Estimated Volume for GasCapHydrocarbonGas, P2.|-|Standard estimated volume for GasCapHydrocarbonGas with probability P2.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.GasCapHydrocarbonGas.P3|Standard.GasCapHydrocarbonGas.P3|Standard Estimated Volume for GasCapHydrocarbonGas, P3.|-|Standard estimated volume for GasCapHydrocarbonGas with probability P3.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.Hydrocarbon.P1|Standard.Hydrocarbon.P1|Standard Estimated Volume for Hydrocarbon, P1.|-|Standard estimated volume for Hydrocarbon with probability P1.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.Hydrocarbon.P2|Standard.Hydrocarbon.P2|Standard Estimated Volume for Hydrocarbon, P2.|-|Standard estimated volume for Hydrocarbon with probability P2.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.Hydrocarbon.P3|Standard.Hydrocarbon.P3|Standard Estimated Volume for Hydrocarbon, P3.|-|Standard estimated volume for Hydrocarbon with probability P3.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.HydrogenSulfide.P1|Standard.HydrogenSulfide.P1|Standard Estimated Volume for HydrogenSulfide, P1.|-|Standard estimated volume for HydrogenSulfide with probability P1.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.HydrogenSulfide.P2|Standard.HydrogenSulfide.P2|Standard Estimated Volume for HydrogenSulfide, P2.|-|Standard estimated volume for HydrogenSulfide with probability P2.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.HydrogenSulfide.P3|Standard.HydrogenSulfide.P3|Standard Estimated Volume for HydrogenSulfide, P3.|-|Standard estimated volume for HydrogenSulfide with probability P3.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.Nitrogen.P1|Standard.Nitrogen.P1|Standard Estimated Volume for Nitrogen, P1.|-|Standard estimated volume for Nitrogen with probability P1.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.Nitrogen.P2|Standard.Nitrogen.P2|Standard Estimated Volume for Nitrogen, P2.|-|Standard estimated volume for Nitrogen with probability P2.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.Nitrogen.P3|Standard.Nitrogen.P3|Standard Estimated Volume for Nitrogen, P3.|-|Standard estimated volume for Nitrogen with probability P3.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.Non-AssociatedGas.P1|Standard.Non-AssociatedGas.P1|Standard Estimated Volume for Non-AssociatedGas, P1.|-|Standard estimated volume for Non-AssociatedGas with probability P1.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.Non-AssociatedGas.P2|Standard.Non-AssociatedGas.P2|Standard Estimated Volume for Non-AssociatedGas, P2.|-|Standard estimated volume for Non-AssociatedGas with probability P2.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.Non-AssociatedGas.P3|Standard.Non-AssociatedGas.P3|Standard Estimated Volume for Non-AssociatedGas, P3.|-|Standard estimated volume for Non-AssociatedGas with probability P3.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.Non-AssociatedHydrocarbonGas.P1|Standard.Non-AssociatedHydrocarbonGas.P1|Standard Estimated Volume for Non-AssociatedHydrocarbonGas, P1.|-|Standard estimated volume for Non-AssociatedHydrocarbonGas with probability P1.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.Non-AssociatedHydrocarbonGas.P2|Standard.Non-AssociatedHydrocarbonGas.P2|Standard Estimated Volume for Non-AssociatedHydrocarbonGas, P2.|-|Standard estimated volume for Non-AssociatedHydrocarbonGas with probability P2.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.Non-AssociatedHydrocarbonGas.P3|Standard.Non-AssociatedHydrocarbonGas.P3|Standard Estimated Volume for Non-AssociatedHydrocarbonGas, P3.|-|Standard estimated volume for Non-AssociatedHydrocarbonGas with probability P3.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.Oil.P1|Standard.Oil.P1|Standard Estimated Volume for Oil, P1.|-|Standard estimated volume for Oil with probability P1.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.Oil.P2|Standard.Oil.P2|Standard Estimated Volume for Oil, P2.|-|Standard estimated volume for Oil with probability P2.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.Oil.P3|Standard.Oil.P3|Standard Estimated Volume for Oil, P3.|-|Standard estimated volume for Oil with probability P3.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.Petroleum.P1|Standard.Petroleum.P1|Standard Estimated Volume for Petroleum, P1.|-|Standard estimated volume for Petroleum with probability P1.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.Petroleum.P2|Standard.Petroleum.P2|Standard Estimated Volume for Petroleum, P2.|-|Standard estimated volume for Petroleum with probability P2.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.Petroleum.P3|Standard.Petroleum.P3|Standard Estimated Volume for Petroleum, P3.|-|Standard estimated volume for Petroleum with probability P3.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.TotalGas.P1|Standard.TotalGas.P1|Standard Estimated Volume for TotalGas, P1.|-|Standard estimated volume for TotalGas with probability P1.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.TotalGas.P2|Standard.TotalGas.P2|Standard Estimated Volume for TotalGas, P2.|-|Standard estimated volume for TotalGas with probability P2.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.TotalGas.P3|Standard.TotalGas.P3|Standard Estimated Volume for TotalGas, P3.|-|Standard estimated volume for TotalGas with probability P3.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.TotalHydrocarbonGas.P1|Standard.TotalHydrocarbonGas.P1|Standard Estimated Volume for TotalHydrocarbonGas, P1.|-|Standard estimated volume for TotalHydrocarbonGas with probability P1.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.TotalHydrocarbonGas.P2|Standard.TotalHydrocarbonGas.P2|Standard Estimated Volume for TotalHydrocarbonGas, P2.|-|Standard estimated volume for TotalHydrocarbonGas with probability P2.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.TotalHydrocarbonGas.P3|Standard.TotalHydrocarbonGas.P3|Standard Estimated Volume for TotalHydrocarbonGas, P3.|-|Standard estimated volume for TotalHydrocarbonGas with probability P3.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.Water.P1|Standard.Water.P1|Standard Estimated Volume for Water, P1.|-|Standard estimated volume for Water with probability P1.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.Water.P2|Standard.Water.P2|Standard Estimated Volume for Water, P2.|-|Standard estimated volume for Water with probability P2.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|
|Standard.Water.P3|Standard.Water.P3|Standard Estimated Volume for Water, P3.|-|Standard estimated volume for Water with probability P3.|OSDU|Workbook ReferenceValues/Authoring/ReservoirEstimatedVolumePropertyType.1.0.0.xlsx; commit SHA No SHA yet.|

**_This reference value type contains more than 100 entries and is therefore truncated. See the reference-values repository for the complete list._**


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# ReservoirEstimatedVolumePropertyType.1.0.0 Usage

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
| Referred to by | [ReservoirEstimatedVolumes.1.0.0](../work-product-component/ReservoirEstimatedVolumes.1.0.0.md) | AvailableVolumeProperties[].VolumePropertyTypeID | many (as array) |  |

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