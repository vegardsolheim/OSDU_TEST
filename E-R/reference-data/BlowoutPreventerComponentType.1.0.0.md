<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# BlowoutPreventerComponentType [Status: Accepted]
Types of components associated with a blowout preventer stack.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--BlowoutPreventerComponentType:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M25.1, tag v0.28.1
* Governance Authorities: OSDU
* Reference value type, governance model: OPEN
* Reference value workbook [BlowoutPreventerComponentType.1.xlsx](../../ReferenceValues/Published/BlowoutPreventerComponentType.1.xlsx)
* Link to &rarr; Proposal workbook [schema-BlowoutPreventerComponentType.1.0.0.xlsx](../../Proposals/reference-data/schema-BlowoutPreventerComponentType.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema BlowoutPreventerComponentType.1.0.0.json](../../Authoring/reference-data/BlowoutPreventerComponentType.1.0.0.json)
* Link to &rarr; [Generated Schema BlowoutPreventerComponentType.1.0.0.json](../../Generated/reference-data/BlowoutPreventerComponentType.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource BlowoutPreventerComponentType.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/reference-data/BlowoutPreventerComponentType.1.0.0.json)
* Link to &rarr; [Example Record BlowoutPreventerComponentType.1.0.0.json](../../Examples/reference-data/BlowoutPreventerComponentType.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams BlowoutPreventerComponentType


## Outgoing Relationships for BlowoutPreventerComponentType

<details><summary>Expand for Outgoing reference-data Relationships for included Fragments</summary>

| Outgoing reference-data Relationships for included Fragments |
|:----:|
| ![AbstractSystemProperties](../_diagrams/FragmentRelations/AbstractSystemProperties.1.0.0.png) |
| ![AbstractCommonResources](../_diagrams/FragmentRelations/AbstractCommonResources.1.0.0.png) |
| ![AbstractReferenceType](../_diagrams/FragmentRelations/AbstractReferenceType.1.0.0.png) |

</details>

![BlowoutPreventerComponentType](../_diagrams/reference-data/BlowoutPreventerComponentType.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## BlowoutPreventerComponentType Referenced by other Entities

![BlowoutPreventerComponentType](../_diagrams/reference-data/BlowoutPreventerComponentType.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# BlowoutPreventerComponentType Properties

## 1. Table of BlowoutPreventerComponentType System Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:reference-data\-\-BlowoutPreventerComponentType:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--BlowoutPreventerComponentType:f08fc70e-8ce7-5693-88b0-c37a1e1028e7|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--BlowoutPreventerComponentType:1.0.0|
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


## 2. Table of BlowoutPreventerComponentType Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.0](../abstract/AbstractCommonResources.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 3. Table of BlowoutPreventerComponentType Data Properties, Section AbstractReferenceType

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


## 4. Table of BlowoutPreventerComponentType Data Properties, Section IndividualProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 5. Table of BlowoutPreventerComponentType Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Reference Values for BlowoutPreventerComponentType

* Status: Published
* Governance: OPEN
* The table below shows all 45 values in the reference-values repository's manifest.
* Link to the full reference value manifest for &rarr; [BlowoutPreventerComponentType](../../ReferenceValues/Manifests/reference-data/OPEN/BlowoutPreventerComponentType.1.json).
* Link to the reference value workbook for &rarr; [BlowoutPreventerComponentType.1.xlsx](../../ReferenceValues/Published/BlowoutPreventerComponentType.1.xlsx).

|`id` with prefix `namespace:reference-data--BlowoutPreventerComponentType:`|Code|Name|NameAlias|Description|ID|AttributionAuthority|AttributionPublication|AttributionRevision|Source|CommitDate|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|AnnularPreventer|AnnularPreventer|Annular Preventer|-|Component used to seal the space around a tubular assembly (the annulus) to prevent the uncontrolled release of fluids from the well.|AnnularPreventer|Energistics|WITSML|Version 2.0|Workbook ReferenceValues/Published/BlowoutPreventerComponentType.1.xlsx; commit SHA ffaf3dc4.|2024-09-27T17:20:23+00:00|
|BlindRam|BlindRam|Blind Ram|-|Component that consists of two heavy-duty steel blocks that close together to completely seal off the well, blocking the flow of fluids and preventing any potential hazards from escaping. Unlike other rams, the blind ram does not have a space for piping, making it effective when there is no drill string in the well.|BlindRam|Energistics|WITSML|Version 2.0|Workbook ReferenceValues/Published/BlowoutPreventerComponentType.1.xlsx; commit SHA ffaf3dc4.|2024-09-27T17:20:23+00:00|
|BlindShearRam|BlindShearRam|Blind Shear Ram|-|Component used to cut through a tubular assembly and seal the well in emergency situations.|BlindShearRam|OSDU|The OSDU Data Platform|Evergreen|Workbook ReferenceValues/Published/BlowoutPreventerComponentType.1.xlsx; commit SHA ffaf3dc4.|2024-09-27T17:20:23+00:00|
|CasingShearRam|CasingShearRam|Casing Shear Ram|-|Specialized component that can cut through varies assembly types (including casing) and then seal the well in emergency situations.|CasingShearRam|Bureau of Safety and Environmental Enforcement (BSEE)|Microsoft Word - RAM 1 Analysis Report 2650788-RAM-1-F1.docx (bsee.gov)|Revision 2|Workbook ReferenceValues/Published/BlowoutPreventerComponentType.1.xlsx; commit SHA ffaf3dc4.|2024-09-27T17:20:23+00:00|
|ChokeLine|ChokeLine|ChokeLine|-|High-pressure line that connects the blowout preventer stack to the choke manifold, serves as a conduit for controlling the flow of fluids.|ChokeLine|SINTEF|Microsoft Word - RAM 1 Analysis Report 2650788-RAM-1-F1.docx (bsee.gov)|Revision 2|Workbook ReferenceValues/Published/BlowoutPreventerComponentType.1.xlsx; commit SHA ffaf3dc4.|2024-09-27T17:20:23+00:00|
|ChokeStab|ChokeStab|Choke Stab|-|Component used for connection to the choke line.|ChokeStab|Bureau of Safety and Environmental Enforcement (BSEE)|Microsoft Word - RAM 1 Analysis Report 2650788-RAM-1-F1.docx (bsee.gov)|Revision 2|Workbook ReferenceValues/Published/BlowoutPreventerComponentType.1.xlsx; commit SHA ffaf3dc4.|2024-09-27T17:20:23+00:00|
|ChokeTestValve|ChokeTestValve|Choke Test Valve|-|Component used in the choke manifold to test its integrity and functionality.|ChokeTestValve|Bureau of Safety and Environmental Enforcement (BSEE)|Microsoft Word - RAM 1 Analysis Report 2650788-RAM-1-F1.docx (bsee.gov)|Revision 2|Workbook ReferenceValues/Published/BlowoutPreventerComponentType.1.xlsx; commit SHA ffaf3dc4.|2024-09-27T17:20:23+00:00|
|DrillingSpool|DrillingSpool|Drilling Spool|-|Component placed below or between the blowout preventer.  The spool often includes side outlets for connecting auxiliary lines, such as choke and kill lines.|DrillingSpool|Energistics|WITSML|Version 2.0|Workbook ReferenceValues/Published/BlowoutPreventerComponentType.1.xlsx; commit SHA ffaf3dc4.|2024-09-27T17:20:23+00:00|
|FlexibleJoint|FlexibleJoint|Flexible Joint|-|Component installed  to permit relative angular movement of the riser to reduce stresses due to vessel motions and environmental forces.|FlexibleJoint|Energistics|WITSML|Version 2.0|Workbook ReferenceValues/Published/BlowoutPreventerComponentType.1.xlsx; commit SHA ffaf3dc4.|2024-09-27T17:20:23+00:00|
|GasBleedFuelShutoffValve|GasBleedFuelShutoffValve|Gas Bleed Fuel Shutoff Valve|-|Component used to manage and control the release of gas.|GasBleedFuelShutoffValve|OSDU|The OSDU Data Platform|Evergreen|Workbook ReferenceValues/Published/BlowoutPreventerComponentType.1.xlsx; commit SHA ffaf3dc4.|2024-09-27T17:20:23+00:00|
|InnerGasReliefValve|InnerGasReliefValve|Inner Gas Relief Valve|-|Inner valve that helps to release excess gas pressure, ensuring that the well remains stable and safe.|InnerGasReliefValve|Offshore and Onshore Reliability Data (OREDA)|Microsoft Word - RAM 1 Analysis Report 2650788-RAM-1-F1.docx (bsee.gov)|Revision 2|Workbook ReferenceValues/Published/BlowoutPreventerComponentType.1.xlsx; commit SHA ffaf3dc4.|2024-09-27T17:20:23+00:00|
|KillLine|KillLine|KillLine|-|High-pressure line that allows fluids to be pumped into the well to control pressure and manage blowouts.|KillLine|SINTEF|Microsoft Word - RAM 1 Analysis Report 2650788-RAM-1-F1.docx (bsee.gov)|Revision 2|Workbook ReferenceValues/Published/BlowoutPreventerComponentType.1.xlsx; commit SHA ffaf3dc4.|2024-09-27T17:20:23+00:00|
|Killstab|Killstab|Kill STAB|-|Component used for connection to the kill line.|Killstab|Bureau of Safety and Environmental Enforcement (BSEE)|Microsoft Word - RAM 1 Analysis Report 2650788-RAM-1-F1.docx (bsee.gov)|Revision 2|Workbook ReferenceValues/Published/BlowoutPreventerComponentType.1.xlsx; commit SHA ffaf3dc4.|2024-09-27T17:20:23+00:00|
|KillTestValve|KillTestValve|Kill Test Valve|-|Component used in the kill line to test its integrity and functionality.|KillTestValve|Bureau of Safety and Environmental Enforcement (BSEE)|Microsoft Word - RAM 1 Analysis Report 2650788-RAM-1-F1.docx (bsee.gov)|Revision 2|Workbook ReferenceValues/Published/BlowoutPreventerComponentType.1.xlsx; commit SHA ffaf3dc4.|2024-09-27T17:20:23+00:00|
|LowerAnnular|LowerAnnular|Lower Annular|-|Component used to seal the lower space around the a tubular assembly (the lower annulus) to prevent the uncontrolled release of fluids from the well.|LowerAnnular|Bureau of Safety and Environmental Enforcement (BSEE)|Microsoft Word - RAM 1 Analysis Report 2650788-RAM-1-F1.docx (bsee.gov)|Revision 2|Workbook ReferenceValues/Published/BlowoutPreventerComponentType.1.xlsx; commit SHA ffaf3dc4.|2024-09-27T17:20:23+00:00|
|LowerInnerChokeValve|LowerInnerChokeValve|Lower Inner Choke Valve|-|Lower inner valve used to control the flow of fluids and manage well pressure.|LowerInnerChokeValve|Offshore and Onshore Reliability Data (OREDA)|Microsoft Word - RAM 1 Analysis Report 2650788-RAM-1-F1.docx (bsee.gov)|Revision 2|Workbook ReferenceValues/Published/BlowoutPreventerComponentType.1.xlsx; commit SHA ffaf3dc4.|2024-09-27T17:20:23+00:00|
|LowerInnerKillValve|LowerInnerKillValve|Lower Inner Kill Valve|-|Lower inner valve associated with the kill line.|LowerInnerKillValve|Offshore and Onshore Reliability Data (OREDA)|Microsoft Word - RAM 1 Analysis Report 2650788-RAM-1-F1.docx (bsee.gov)|Revision 2|Workbook ReferenceValues/Published/BlowoutPreventerComponentType.1.xlsx; commit SHA ffaf3dc4.|2024-09-27T17:20:23+00:00|
|LowerOuterChokeValve|LowerOuterChokeValve|Lower Outer Choke Valve|-|Lower outer valve associated with the choke line.|LowerOuterChokeValve|Offshore and Onshore Reliability Data (OREDA)|Microsoft Word - RAM 1 Analysis Report 2650788-RAM-1-F1.docx (bsee.gov)|Revision 2|Workbook ReferenceValues/Published/BlowoutPreventerComponentType.1.xlsx; commit SHA ffaf3dc4.|2024-09-27T17:20:23+00:00|
|LowerOuterKillValve|LowerOuterKillValve|Lower Outer Kill Valve|-|Lower outer valve associated with the kill line.|LowerOuterKillValve|Offshore and Onshore Reliability Data (OREDA)|Microsoft Word - RAM 1 Analysis Report 2650788-RAM-1-F1.docx (bsee.gov)|Revision 2|Workbook ReferenceValues/Published/BlowoutPreventerComponentType.1.xlsx; commit SHA ffaf3dc4.|2024-09-27T17:20:23+00:00|
|LowerPipeRam|LowerPipeRam|Lower Pipe Ram|-|Component used to seal around the outside diameter of a lower section of a tubular assembly to maintain well control and prevent blowouts.|LowerPipeRam|OSDU|The OSDU Data Platform|Evergreen|Workbook ReferenceValues/Published/BlowoutPreventerComponentType.1.xlsx; commit SHA ffaf3dc4.|2024-09-27T17:20:23+00:00|
|LowerShearRam|LowerShearRam|Lower Shear Ram|-|Component used to cut through a lower section of a tubular assembly and seal the well in emergency situations.|LowerShearRam|OSDU|The OSDU Data Platform|Evergreen|Workbook ReferenceValues/Published/BlowoutPreventerComponentType.1.xlsx; commit SHA ffaf3dc4.|2024-09-27T17:20:23+00:00|
|LowerVariableBoreRam|LowerVariableBoreRam|Lower Variable Bore Ram|-|Component used to seal around the outside diameter of a lower section of a tubular assembly to maintain well control and prevent blowouts - can be used for a variety of assembly sizes.|LowerVariableBoreRam|OSDU|The OSDU Data Platform|Evergreen|Workbook ReferenceValues/Published/BlowoutPreventerComponentType.1.xlsx; commit SHA ffaf3dc4.|2024-09-27T17:20:23+00:00|
|Lubricator|Lubricator|Lubricator|-|Component  that allows tools to be run into or pulled out of the well without releasing well pressure.|Lubricator|OSDU|The OSDU Data Platform|Evergreen|Workbook ReferenceValues/Published/BlowoutPreventerComponentType.1.xlsx; commit SHA ffaf3dc4.|2024-09-27T17:20:23+00:00|
|MiddlePipeRam|MiddlePipeRam|Middle Pipe Ram|-|Component used to seal around the outside diameter of a middle  section of a tubular assembly within the well to maintain well control and prevent blowouts|MiddlePipeRam|OSDU|The OSDU Data Platform|Evergreen|Workbook ReferenceValues/Published/BlowoutPreventerComponentType.1.xlsx; commit SHA ffaf3dc4.|2024-09-27T17:20:23+00:00|
|MiddleVariableBoreRam|MiddleVariableBoreRam|Middle Variable Bore Ram|-|Component used to seal around the outside diameter of  a middle section of a tubular assembly to maintain well control and prevent blowouts - can be used for a variety of assembly sizes.|MiddleVariableBoreRam|OSDU|The OSDU Data Platform|Evergreen|Workbook ReferenceValues/Published/BlowoutPreventerComponentType.1.xlsx; commit SHA ffaf3dc4.|2024-09-27T17:20:23+00:00|
|MudBoostValve|MudBoostValve|Mud Boost Valve|-|Component used to help maintain the desired pressure and flow rate of drilling mud.|MudBoostValve|OSDU|The OSDU Data Platform|Evergreen|Workbook ReferenceValues/Published/BlowoutPreventerComponentType.1.xlsx; commit SHA ffaf3dc4.|2024-09-27T17:20:23+00:00|
|OuterGasReliefValve|OuterGasReliefValve|Outer Gas Relief Valve|-|Outer valve that helps to release excess gas pressure, ensuring that the well remains stable and safe.|OuterGasReliefValve|Offshore and Onshore Reliability Data (OREDA)|Microsoft Word - RAM 1 Analysis Report 2650788-RAM-1-F1.docx (bsee.gov)|Revision 2|Workbook ReferenceValues/Published/BlowoutPreventerComponentType.1.xlsx; commit SHA ffaf3dc4.|2024-09-27T17:20:23+00:00|
|PipeRamFixed%20Bore|PipeRamFixed Bore|Pipe Ram Fixed Bore|-|Component designed to seal around the outside diameter of a a tubular assembly to maintain well control and prevent blowouts.|PipeRamFixed Bore|OSDU|The OSDU Data Platform|Evergreen|Workbook ReferenceValues/Published/BlowoutPreventerComponentType.1.xlsx; commit SHA ffaf3dc4.|2024-09-27T17:20:23+00:00|
|PipeRam|PipeRam|Pipe Ram|-|Component used to seal around the outside diameter of a a tubular assembly to maintain well control and prevent blowouts.|PipeRam|Bureau of Safety and Environmental Enforcement (BSEE)|Microsoft Word - RAM 1 Analysis Report 2650788-RAM-1-F1.docx (bsee.gov)|Revision 2|Workbook ReferenceValues/Published/BlowoutPreventerComponentType.1.xlsx; commit SHA ffaf3dc4.|2024-09-27T17:20:23+00:00|
|RiserConnector|RiserConnector|Riser Connector|-|Component that links the blowout preventer stack to the riser.|RiserConnector|OSDU|The OSDU Data Platform|Evergreen|Workbook ReferenceValues/Published/BlowoutPreventerComponentType.1.xlsx; commit SHA ffaf3dc4.|2024-09-27T17:20:23+00:00|
|ShearRam|ShearRam|Shear Ram|-|Component used to cut through a a tubular assembly and seal the well in emergency situations.|ShearRam|Bureau of Safety and Environmental Enforcement (BSEE)|Microsoft Word - RAM 1 Analysis Report 2650788-RAM-1-F1.docx (bsee.gov)|Revision 2|Workbook ReferenceValues/Published/BlowoutPreventerComponentType.1.xlsx; commit SHA ffaf3dc4.|2024-09-27T17:20:23+00:00|
|ShearSealValve|ShearSealValve|Shear Seal Valve|-|Valve used on a shear-seal blowout  preventer.|ShearSealValve|Bureau of Safety and Environmental Enforcement (BSEE)|Microsoft Word - RAM 1 Analysis Report 2650788-RAM-1-F1.docx (bsee.gov)|Revision 2|Workbook ReferenceValues/Published/BlowoutPreventerComponentType.1.xlsx; commit SHA ffaf3dc4.|2024-09-27T17:20:23+00:00|
|ShuttleValve|ShuttleValve|Shuttle Valve|-|Component that allows for the selection between two different pressure sources to control the blowout preventer. This ensures that if one pressure source fails, the other can take over, maintaining control over the BOP.|ShuttleValve|Bureau of Safety and Environmental Enforcement (BSEE)|Microsoft Word - RAM 1 Analysis Report 2650788-RAM-1-F1.docx (bsee.gov)|Revision 2|Workbook ReferenceValues/Published/BlowoutPreventerComponentType.1.xlsx; commit SHA ffaf3dc4.|2024-09-27T17:20:23+00:00|
|SPMValve|SPMValve|SPM Valve|-|Type of hydraulic valve used to control the flow of hydraulic fluid within the BOP control system. SPM  stands for subplate mounted.|SPMValve|Bureau of Safety and Environmental Enforcement (BSEE)|Microsoft Word - RAM 1 Analysis Report 2650788-RAM-1-F1.docx (bsee.gov)|Revision 2|Workbook ReferenceValues/Published/BlowoutPreventerComponentType.1.xlsx; commit SHA ffaf3dc4.|2024-09-27T17:20:23+00:00|
|TestRam|TestRam|Test Ram|-|Component installed in the lowest cavity of a blowout preventer stack that is designed to hold pressure from above and seals around the drill string (used to facilitate blowout preventer testing operations).|TestRam|Bureau of Safety and Environmental Enforcement (BSEE)|Microsoft Word - RAM 1 Analysis Report 2650788-RAM-1-F1.docx (bsee.gov)|Revision 2|Workbook ReferenceValues/Published/BlowoutPreventerComponentType.1.xlsx; commit SHA ffaf3dc4.|2024-09-27T17:20:23+00:00|
|UpperAnnular|UpperAnnular|Upper Annular|-|Component used to seal the upper space around the a tubular assembly (the upper annulus) to prevent the uncontrolled release of fluids from the well.|UpperAnnular|Bureau of Safety and Environmental Enforcement (BSEE)|Microsoft Word - RAM 1 Analysis Report 2650788-RAM-1-F1.docx (bsee.gov)|Revision 2|Workbook ReferenceValues/Published/BlowoutPreventerComponentType.1.xlsx; commit SHA ffaf3dc4.|2024-09-27T17:20:23+00:00|
|UpperInnerChokeValve|UpperInnerChokeValve|Upper Inner Choke Valve|-|Upper inner valve used to control the flow of fluids and manage well pressure.|UpperInnerChokeValve|Offshore and Onshore Reliability Data (OREDA)|Microsoft Word - RAM 1 Analysis Report 2650788-RAM-1-F1.docx (bsee.gov)|Revision 2|Workbook ReferenceValues/Published/BlowoutPreventerComponentType.1.xlsx; commit SHA ffaf3dc4.|2024-09-27T17:20:23+00:00|
|UpperInnerKillValve|UpperInnerKillValve|Upper Inner Kill Valve|-|Upper inner valve associated with the kill line.|UpperInnerKillValve|Offshore and Onshore Reliability Data (OREDA)|Microsoft Word - RAM 1 Analysis Report 2650788-RAM-1-F1.docx (bsee.gov)|Revision 2|Workbook ReferenceValues/Published/BlowoutPreventerComponentType.1.xlsx; commit SHA ffaf3dc4.|2024-09-27T17:20:23+00:00|
|UpperOuterChokeValve|UpperOuterChokeValve|Upper Outer Choke Valve|-|Upper outer valve associated with the choke line.|UpperOuterChokeValve|Offshore and Onshore Reliability Data (OREDA)|Microsoft Word - RAM 1 Analysis Report 2650788-RAM-1-F1.docx (bsee.gov)|Revision 2|Workbook ReferenceValues/Published/BlowoutPreventerComponentType.1.xlsx; commit SHA ffaf3dc4.|2024-09-27T17:20:23+00:00|
|UpperOuterKillValve|UpperOuterKillValve|Upper Outer Kill Valve|-|Upper outer valve associated with the choke line.|UpperOuterKillValve|Offshore and Onshore Reliability Data (OREDA)|Microsoft Word - RAM 1 Analysis Report 2650788-RAM-1-F1.docx (bsee.gov)|Revision 2|Workbook ReferenceValues/Published/BlowoutPreventerComponentType.1.xlsx; commit SHA ffaf3dc4.|2024-09-27T17:20:23+00:00|
|UpperPipeRam|UpperPipeRam|Upper Pipe Ram|-|Component used to seal around the outside diameter of an upper section of a tubular assembly to maintain well control and prevent blowouts.|UpperPipeRam|OSDU|The OSDU Data Platform|Evergreen|Workbook ReferenceValues/Published/BlowoutPreventerComponentType.1.xlsx; commit SHA ffaf3dc4.|2024-09-27T17:20:23+00:00|
|UpperShearRam|UpperShearRam|Upper Shear Ram|-|Component used to cut through an upper section of a tubular assembly and seal the well in emergency situations.|UpperShearRam|OSDU|The OSDU Data Platform|Evergreen|Workbook ReferenceValues/Published/BlowoutPreventerComponentType.1.xlsx; commit SHA ffaf3dc4.|2024-09-27T17:20:23+00:00|
|UpperVariableBoreRam|UpperVariableBoreRam|Upper Variable Bore Ram|-|Component used to seal around the outside diameter of  an upper section of a tubular assembly to maintain well control and prevent blowouts - can be used for a variety of assembly sizes.|UpperVariableBoreRam|OSDU|The OSDU Data Platform|Evergreen|Workbook ReferenceValues/Published/BlowoutPreventerComponentType.1.xlsx; commit SHA ffaf3dc4.|2024-09-27T17:20:23+00:00|
|VariableBoreRam|VariableBoreRam|Variable Bore Ram|-|Component used to seal around the outside diameter of of a tubular assembly to maintain well control and prevent blowouts - can be used for a variety of assembly sizes.|VariableBoreRam|OSDU|The OSDU Data Platform|Evergreen|Workbook ReferenceValues/Published/BlowoutPreventerComponentType.1.xlsx; commit SHA ffaf3dc4.|2024-09-27T17:20:23+00:00|
|WellheadConnector|WellheadConnector|Wellhead Connector|-|Component that links the blowout preventer stack to the wellhead.|WellheadConnector|Bureau of Safety and Environmental Enforcement (BSEE)|Microsoft Word - RAM 1 Analysis Report 2650788-RAM-1-F1.docx (bsee.gov)|Revision 2|Workbook ReferenceValues/Published/BlowoutPreventerComponentType.1.xlsx; commit SHA ffaf3dc4.|2024-09-27T17:20:23+00:00|


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# BlowoutPreventerComponentType.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Referred to by | [BlowoutPreventerComponent.1.0.0](../master-data/BlowoutPreventerComponent.1.0.0.md) | BlowoutPreventerComponentTypeID | one |  |

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# BlowoutPreventerComponentType.1.0.0 Usage (Untyped References)

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Referred to by | [AbstractReferenceValueUpgrade.1.0.0](../abstract/AbstractReferenceValueUpgrade.1.0.0.md) | LookUp.AnyReferenceDataRecordID.SupersededBy | one | Untyped relationship |
| Referred to by | [AbstractReferenceValueUpgrade.2.0.0](../abstract/AbstractReferenceValueUpgrade.2.0.0.md) | LookUp.AnyReferenceDataRecordID.SupersededBy | one | Untyped relationship |
| Referred to by | [AdditionalSpatialLocations.1.0.0](../work-product-component/AdditionalSpatialLocations.1.0.0.md) | AugmentedRecordID | one | Untyped relationship |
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