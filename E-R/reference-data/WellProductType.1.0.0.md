<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# WellProductType [Status: Accepted]
Product Type [Well Product Type] is the physical product(s) that can be attributed to any well component.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--WellProductType:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M12, tag v0.15.0
* Governance Authorities: PPDM
* Reference value type, governance model: OPEN
* **Migration Guide (M23.0)** [`osdu:wks:reference-data--WellProductType:1.0.0`](../../Guides/MigrationGuides/M23.0/reference-data--WellProductType.1.0.0.md)
* **Migration Guide (M20)** [`osdu:wks:reference-data--WellProductType:1.0.0`](../../Guides/MigrationGuides/M20/reference-data--WellProductType.1.0.0.md)
* **Migration Guide (M12)** [`osdu:wks:reference-data--WellProductType:1.0.0`](../../Guides/MigrationGuides/M12/WellProductType.1.0.0.md)
* Link to &rarr; Proposal workbook [schema-WellProductType.1.0.0.xlsx](../../Proposals/reference-data/schema-WellProductType.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema WellProductType.1.0.0.json](../../Authoring/reference-data/WellProductType.1.0.0.json)
* Link to &rarr; [Generated Schema WellProductType.1.0.0.json](../../Generated/reference-data/WellProductType.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource WellProductType.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/reference-data/WellProductType.1.0.0.json)
* Link to &rarr; [Example Record WellProductType.1.0.0.json](../../Examples/reference-data/WellProductType.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams WellProductType


## Outgoing Relationships for WellProductType

<details><summary>Expand for Outgoing reference-data Relationships for included Fragments</summary>

| Outgoing reference-data Relationships for included Fragments |
|:----:|
| ![AbstractSystemProperties](../_diagrams/FragmentRelations/AbstractSystemProperties.1.0.0.png) |
| ![AbstractCommonResources](../_diagrams/FragmentRelations/AbstractCommonResources.1.0.0.png) |
| ![AbstractReferenceType](../_diagrams/FragmentRelations/AbstractReferenceType.1.0.0.png) |

</details>

![WellProductType](../_diagrams/reference-data/WellProductType.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## WellProductType Referenced by other Entities

![WellProductType](../_diagrams/reference-data/WellProductType.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# WellProductType Properties

## 1. Table of WellProductType System Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:reference-data\-\-WellProductType:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--WellProductType:18a9b6a3-ad17-5509-9ecb-d3db9cad5297|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--WellProductType:1.0.0|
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


## 2. Table of WellProductType Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.0](../abstract/AbstractCommonResources.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 3. Table of WellProductType Data Properties, Section AbstractReferenceType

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


## 4. Table of WellProductType Data Properties, Section IndividualProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 5. Table of WellProductType Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Reference Values for WellProductType

* Status: Published by PPDM
* Governance: OPEN, governed by PPDM
* This list is curated and governed by PPDM under the name(s): PPDM Alias/Alternate Name "**Fluid Type**", PPDM Alias/Alternate Name "**Product Type**", PPDM List Name "**Well Product Type**", PPDM Table Name "**R_WELL_STATUS**"
* The table below shows all 50 values in the reference-values repository's manifest.
* Link to the full reference value manifest for &rarr; [WellProductType](../../ReferenceValues/Manifests/reference-data/OPEN/WellProductType.1.json).

|`id` with prefix `namespace:reference-data--WellProductType:`|Code|Name|Alias|Description|NameAlias|AttributionPublication|AttributionAuthority|Source|CommitDate|InactiveIndicator|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|Gas.AcidGas|Gas.AcidGas|Acid gas|-|Acid Gas is a poisonous and corrosive gas mixture consisting of hydrogen sulfide and carbon dioxide in varying concentrations.|-|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|PPDM Association|Workbook curated by PPDM; commit SHA - No SHA (Workbook not committed).|2023-12-16T06:25:43+00:00|-|
|Gas.Butane|Gas.Butane|Butane|-|Butane (C4H10) is a hydrocarbon gas, occurring as normal butane (nC4) and isobutane (iC4).|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"C4",<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasNameTypeID":&nbsp;"AliasNameType:Abbreviation:",<br>&nbsp;&nbsp;&nbsp;&nbsp;"DefinitionOrganisationID":&nbsp;"StandardsOrganisation:PPDM:"<br>&nbsp;&nbsp;}<br>]|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|PPDM Association|Workbook curated by PPDM; commit SHA - No SHA (Workbook not committed).|2023-12-16T06:25:43+00:00|-|
|Gas.EthanePlus|Gas.EthanePlus|Ethane plus|-|Ethane Plus is a mixture of ethane and higher molecular weight hydrocarbon gases, also known as C2+.|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"C2+",<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasNameTypeID":&nbsp;"AliasNameType:Abbreviation:",<br>&nbsp;&nbsp;&nbsp;&nbsp;"DefinitionOrganisationID":&nbsp;"StandardsOrganisation:PPDM:"<br>&nbsp;&nbsp;}<br>]|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|PPDM Association|Workbook curated by PPDM; commit SHA - No SHA (Workbook not committed).|2023-12-16T06:25:43+00:00|-|
|Gas.Ethane|Gas.Ethane|Ethane|-|Ethane (C2H6) is a hydrocarbon gas.|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"C2",<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasNameTypeID":&nbsp;"AliasNameType:Abbreviation:",<br>&nbsp;&nbsp;&nbsp;&nbsp;"DefinitionOrganisationID":&nbsp;"StandardsOrganisation:PPDM:"<br>&nbsp;&nbsp;}<br>]|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|PPDM Association|Workbook curated by PPDM; commit SHA - No SHA (Workbook not committed).|2023-12-16T06:25:43+00:00|-|
|Gas.GasCondensate|Gas.GasCondensate|Condensate|-|Condensate is a natural gas mixture that exists in a liquid state with a low vapor pressure compared with liquid petroleum gas (LPG). Condensate is mainly composed of propane, butane, pentane and heavier hydrocarbon fractions.|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Gas&nbsp;condensate",<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasNameTypeID":&nbsp;"AliasNameType:ShortName:",<br>&nbsp;&nbsp;&nbsp;&nbsp;"DefinitionOrganisationID":&nbsp;"StandardsOrganisation:PPDM:"<br>&nbsp;&nbsp;}<br>]|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|PPDM Association|Workbook curated by PPDM; commit SHA - No SHA (Workbook not committed).|2023-12-16T06:25:43+00:00|-|
|Gas.LiquidPetroleumGas|Gas.LiquidPetroleumGas|Liquid petroleum gas|-|Liquid Petroleum gas (LPG) is a natural gas mixture composed of mainly ethane, propane, and butanes, with small amounts of pentanes plus (C5+) in any combination. The fluid is usually gaseous under atmospheric conditions but becomes a liquid under pressure.|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"LPG",<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasNameTypeID":&nbsp;"AliasNameType:Abbreviation:",<br>&nbsp;&nbsp;&nbsp;&nbsp;"DefinitionOrganisationID":&nbsp;"StandardsOrganisation:PPDM:"<br>&nbsp;&nbsp;}<br>]|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|PPDM Association|Workbook curated by PPDM; commit SHA - No SHA (Workbook not committed).|2023-12-16T06:25:43+00:00|-|
|Gas.Methane|Gas.Methane|Methane|-|Methane (CH4) is the lightest of the hydrocarbon gases.|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"C1",<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasNameTypeID":&nbsp;"AliasNameType:Abbreviation:",<br>&nbsp;&nbsp;&nbsp;&nbsp;"DefinitionOrganisationID":&nbsp;"StandardsOrganisation:PPDM:"<br>&nbsp;&nbsp;}<br>]|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|PPDM Association|Workbook curated by PPDM; commit SHA - No SHA (Workbook not committed).|2023-12-16T06:25:43+00:00|-|
|Gas.PentanesPlus|Gas.PentanesPlus|Pentanes plus|-|Pentanes Plus is a mixture of pentanes and higher molecular weight hydrocarbon gases, also known as C5+.|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"C5+",<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasNameTypeID":&nbsp;"AliasNameType:Abbreviation:",<br>&nbsp;&nbsp;&nbsp;&nbsp;"DefinitionOrganisationID":&nbsp;"StandardsOrganisation:PPDM:"<br>&nbsp;&nbsp;}<br>]|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|PPDM Association|Workbook curated by PPDM; commit SHA - No SHA (Workbook not committed).|2023-12-16T06:25:43+00:00|-|
|Gas.Pentane|Gas.Pentane|Pentane|-|Pentane (C5H12) is a hydrocarbon gas.|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"C5",<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasNameTypeID":&nbsp;"AliasNameType:Abbreviation:",<br>&nbsp;&nbsp;&nbsp;&nbsp;"DefinitionOrganisationID":&nbsp;"StandardsOrganisation:PPDM:"<br>&nbsp;&nbsp;}<br>]|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|PPDM Association|Workbook curated by PPDM; commit SHA - No SHA (Workbook not committed).|2023-12-16T06:25:43+00:00|-|
|Gas.Propane|Gas.Propane|Propane|-|Propane (C3H8) is a hydrocarbon gas.|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"C3",<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasNameTypeID":&nbsp;"AliasNameType:Abbreviation:",<br>&nbsp;&nbsp;&nbsp;&nbsp;"DefinitionOrganisationID":&nbsp;"StandardsOrganisation:PPDM:"<br>&nbsp;&nbsp;}<br>]|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|PPDM Association|Workbook curated by PPDM; commit SHA - No SHA (Workbook not committed).|2023-12-16T06:25:43+00:00|-|
|Gas|Gas|Natural gas|-|A Gas Product Type is a substance that exists in a non-solid or non-liquid state under normal temperatures and pressures. It possesses perfect molecular mobility and the property of indefinite expansion and is lighter than oil or water.|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Gas",<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasNameTypeID":&nbsp;"AliasNameType:ShortName:",<br>&nbsp;&nbsp;&nbsp;&nbsp;"DefinitionOrganisationID":&nbsp;"StandardsOrganisation:PPDM:"<br>&nbsp;&nbsp;}<br>]|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|PPDM Association|Workbook curated by PPDM; commit SHA - No SHA (Workbook not committed).|2023-12-16T06:25:43+00:00|-|
|Geothermal|Geothermal|Geothermal fluid|-|Geothermal Product Types are naturally heated fluids. They may be steam or hot water, and may contain salts, minerals, or other dissolved substances.|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Geothermal",<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasNameTypeID":&nbsp;"AliasNameType:ShortName:",<br>&nbsp;&nbsp;&nbsp;&nbsp;"DefinitionOrganisationID":&nbsp;"StandardsOrganisation:PPDM:"<br>&nbsp;&nbsp;}<br>]|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|PPDM Association|Workbook curated by PPDM; commit SHA - No SHA (Workbook not committed).|2023-12-16T06:25:43+00:00|-|
|Mineral.Lithium|Mineral.Lithium|Lithium|-|Lithium is a chemical element. It may be extracted from oil and water.|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Li",<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasNameTypeID":&nbsp;"AliasNameType:Abbreviation:",<br>&nbsp;&nbsp;&nbsp;&nbsp;"DefinitionOrganisationID":&nbsp;"StandardsOrganisation:PPDM:"<br>&nbsp;&nbsp;}<br>]|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|PPDM Association|Workbook curated by PPDM; commit SHA - No SHA (Workbook not committed).|2023-12-16T06:25:43+00:00|-|
|Mineral.Magnesium|Mineral.Magnesium|Magnesium|-|Magnesium is a chemical element. It may be extracted from oil and water.|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Mg",<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasNameTypeID":&nbsp;"AliasNameType:Abbreviation:",<br>&nbsp;&nbsp;&nbsp;&nbsp;"DefinitionOrganisationID":&nbsp;"StandardsOrganisation:PPDM:"<br>&nbsp;&nbsp;}<br>]|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|PPDM Association|Workbook curated by PPDM; commit SHA - No SHA (Workbook not committed).|2023-12-16T06:25:43+00:00|-|
|Mineral.MineralSalts|Mineral.MineralSalts|Mineral salts|-|Mineral Salts include a broad range of iconic compounds that are made up of two groups of oppositely charged ions. Salts may be soluble in oil well fluids and are extracted during processing.|-|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|PPDM Association|Workbook curated by PPDM; commit SHA - No SHA (Workbook not committed).|2023-12-16T06:25:43+00:00|-|
|Mineral.Potash|Mineral.Potash|Potash|-|Potash is a general name of potassium-bearing salts. Potash may be extracted by using hot water to dissolve the potash and bring it to the surface through wells.|-|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|PPDM Association|Workbook curated by PPDM; commit SHA - No SHA (Workbook not committed).|2023-12-16T06:25:43+00:00|-|
|Mineral.Sulfur|Mineral.Sulfur|Sulfur|-|Sulfur is a non-metallic element that can be extracted from Hydrogen Sulfide gas (H2S).|-|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|PPDM Association|Workbook curated by PPDM; commit SHA - No SHA (Workbook not committed).|2023-12-16T06:25:43+00:00|-|
|Mineral.Uranium|Mineral.Uranium|Uranium|-|Uranium is the chemical element of atomic number 92 , a gray, dense radioactive metal.|-|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|PPDM Association|Workbook curated by PPDM; commit SHA - No SHA (Workbook not committed).|2023-12-16T06:25:43+00:00|-|
|Mineral|Mineral|Mineral|-|Mineral Product Types are nonhydrocarbon inorganic solids dissolved or carried in a fluid obtained from well operations.|-|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|PPDM Association|Workbook curated by PPDM; commit SHA - No SHA (Workbook not committed).|2023-12-16T06:25:43+00:00|-|
|NonHydrocarbon.Air|~~NonHydrocarbon.Air~~|~~Air~~|~~-~~|~~DEPRECATED: Please use Code=&quot;NonHydrocarbonGas.Air&quot; with Name=&quot;Air&quot; instead. Air is a mixture of colourless, tasteless, invisible gases that surrounds the earth and are composed of mainly nitrogen and oxygen molecules.~~|~~-~~|~~https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx~~|~~PPDM Association~~|~~Workbook curated by PPDM; commit SHA - No SHA (Workbook not committed).~~|~~2023-12-16T06:25:43+00:00~~|~~True~~|
|NonHydrocarbon.CarbonDioxide|~~NonHydrocarbon.CarbonDioxide~~|~~Carbon dioxide~~|~~-~~|~~DEPRECATED: Please use Code=&quot;NonHydrocarbonGas.CarbonDioxide&quot; with Name=&quot;Carbon dioxide&quot; instead. Carbon Dioxide (C02) is a pure gaseous or liquid compound chemically composed of 1 carbon atom and 2 oxygen atoms.~~|~~[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"CO2",<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasNameTypeID":&nbsp;"AliasNameType:Abbreviation:",<br>&nbsp;&nbsp;&nbsp;&nbsp;"DefinitionOrganisationID":&nbsp;"StandardsOrganisation:PPDM:"<br>&nbsp;&nbsp;}<br>]~~|~~https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx~~|~~PPDM Association~~|~~Workbook curated by PPDM; commit SHA - No SHA (Workbook not committed).~~|~~2023-12-16T06:25:43+00:00~~|~~True~~|
|NonHydrocarbon.Helium|~~NonHydrocarbon.Helium~~|~~Helium~~|~~-~~|~~DEPRECATED: Please use Code=&quot;NonHydrocarbonGas.Helium&quot; with Name=&quot;Helium&quot; instead. Helium (He) is a colorless, odorless, tasteless, non-toxic, inert monatomic gas produced as a by-product in certain oil and gas reservoirs.~~|~~-~~|~~https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx~~|~~PPDM Association~~|~~Workbook curated by PPDM; commit SHA - No SHA (Workbook not committed).~~|~~2023-12-16T06:25:43+00:00~~|~~True~~|
|NonHydrocarbon.HydrogenSulfide|~~NonHydrocarbon.HydrogenSulfide~~|~~Hydrogen sulfide~~|~~-~~|~~DEPRECATED: Please use Code=&quot;NonHydrocarbonGas.HydrogenSulfide&quot; with Name=&quot;Hydrogen sulfide&quot; instead. Hydrogen Sulfide (H2S) is a colorless, transparent gas with a characteristic rotten-egg odor at low concentrations and not detectable by odor at higher concentrations. H2S is a toxic at very low concentration.~~|~~[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"H2S",<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasNameTypeID":&nbsp;"AliasNameType:Abbreviation:",<br>&nbsp;&nbsp;&nbsp;&nbsp;"DefinitionOrganisationID":&nbsp;"StandardsOrganisation:PPDM:"<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Sour&nbsp;gas",<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasNameTypeID":&nbsp;"AliasNameType:IndustryName:",<br>&nbsp;&nbsp;&nbsp;&nbsp;"DefinitionOrganisationID":&nbsp;"StandardsOrganisation:PPDM:"<br>&nbsp;&nbsp;}<br>]~~|~~https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx~~|~~PPDM Association~~|~~Workbook curated by PPDM; commit SHA - No SHA (Workbook not committed).~~|~~2023-12-16T06:25:43+00:00~~|~~True~~|
|NonHydrocarbon.Hydrogen|~~NonHydrocarbon.Hydrogen~~|~~Hydrogen~~|~~-~~|~~DEPRECATED: Please use Code=&quot;NonHydrocarbonGas.Hydrogen&quot; with Name=&quot;Hydrogen&quot; instead. Hydrogen is the lightest and most abundant chemical element.~~|~~-~~|~~https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx~~|~~PPDM Association~~|~~Workbook curated by PPDM; commit SHA - No SHA (Workbook not committed).~~|~~2023-12-16T06:25:43+00:00~~|~~True~~|
|NonHydrocarbon.Nitrogen|~~NonHydrocarbon.Nitrogen~~|~~Nitrogen~~|~~-~~|~~DEPRECATED: Please use Code=&quot;NonHydrocarbonGas.Nitrogen&quot; with Name=&quot;Nitrogen&quot; instead. Nitrogen, used in various well treatments, is a colorless, odorless, tasteless and mostly inert diatomic gas at standard conditions.~~|~~-~~|~~https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx~~|~~PPDM Association~~|~~Workbook curated by PPDM; commit SHA - No SHA (Workbook not committed).~~|~~2023-12-16T06:25:43+00:00~~|~~True~~|
|NonHydrocarbon.Oxygen|~~NonHydrocarbon.Oxygen~~|~~Oxygen~~|~~-~~|~~DEPRECATED: Please use Code=&quot;NonHydrocarbonGas.Oxygen&quot; with Name=&quot;Oxygen&quot; instead. Oxygen (O2) is a colorless, odorless, tasteless diatomic gas.~~|~~-~~|~~https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx~~|~~PPDM Association~~|~~Workbook curated by PPDM; commit SHA - No SHA (Workbook not committed).~~|~~2023-12-16T06:25:43+00:00~~|~~True~~|
|NonHydrocarbonGas.Air|NonHydrocarbonGas.Air|Air|-|Air is a mixture of colourless, tasteless, invisible gases that surrounds the earth and are composed of mainly nitrogen and oxygen molecules.|-|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|PPDM Association|Workbook curated by PPDM; commit SHA - No SHA (Workbook not committed).|2023-12-16T06:25:43+00:00|-|
|NonHydrocarbonGas.CarbonDioxide|NonHydrocarbonGas.CarbonDioxide|Carbon dioxide|-|Carbon Dioxide (C02) is a pure gaseous or liquid compound chemically composed of 1 carbon atom and 2 oxygen atoms.|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"CO2",<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasNameTypeID":&nbsp;"AliasNameType:Abbreviation:",<br>&nbsp;&nbsp;&nbsp;&nbsp;"DefinitionOrganisationID":&nbsp;"StandardsOrganisation:PPDM:"<br>&nbsp;&nbsp;}<br>]|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|PPDM Association|Workbook curated by PPDM; commit SHA - No SHA (Workbook not committed).|2023-12-16T06:25:43+00:00|-|
|NonHydrocarbonGas.Helium|NonHydrocarbonGas.Helium|Helium|-|Helium (He) is a colorless, odorless, tasteless, non-toxic, inert monatomic gas produced as a by-product in certain oil and gas reservoirs.|-|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|PPDM Association|Workbook curated by PPDM; commit SHA - No SHA (Workbook not committed).|2023-12-16T06:25:43+00:00|-|
|NonHydrocarbonGas.HydrogenSulfide|NonHydrocarbonGas.HydrogenSulfide|Hydrogen sulfide|-|Hydrogen Sulfide (H2S) is a colorless, transparent gas with a characteristic rotten-egg odor at low concentrations and not detectable by odor at higher concentrations. H2S is a toxic at very low concentration.|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"H2S",<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasNameTypeID":&nbsp;"AliasNameType:Abbreviation:",<br>&nbsp;&nbsp;&nbsp;&nbsp;"DefinitionOrganisationID":&nbsp;"StandardsOrganisation:PPDM:"<br>&nbsp;&nbsp;},<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Sour&nbsp;gas",<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasNameTypeID":&nbsp;"AliasNameType:IndustryName:",<br>&nbsp;&nbsp;&nbsp;&nbsp;"DefinitionOrganisationID":&nbsp;"StandardsOrganisation:PPDM:"<br>&nbsp;&nbsp;}<br>]|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|PPDM Association|Workbook curated by PPDM; commit SHA - No SHA (Workbook not committed).|2023-12-16T06:25:43+00:00|-|
|NonHydrocarbonGas.Hydrogen|NonHydrocarbonGas.Hydrogen|Hydrogen|-|Hydrogen is the lightest and most abundant chemical element.|-|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|PPDM Association|Workbook curated by PPDM; commit SHA - No SHA (Workbook not committed).|2023-12-16T06:25:43+00:00|-|
|NonHydrocarbonGas.Nitrogen|NonHydrocarbonGas.Nitrogen|Nitrogen|-|Nitrogen, used in various well treatments, is a colorless, odorless, tasteless and mostly inert diatomic gas at standard conditions.|-|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|PPDM Association|Workbook curated by PPDM; commit SHA - No SHA (Workbook not committed).|2023-12-16T06:25:43+00:00|-|
|NonHydrocarbonGas.Oxygen|NonHydrocarbonGas.Oxygen|Oxygen|-|Oxygen (O2) is a colorless, odorless, tasteless diatomic gas.|-|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|PPDM Association|Workbook curated by PPDM; commit SHA - No SHA (Workbook not committed).|2023-12-16T06:25:43+00:00|-|
|NonHydrocarbonGas|NonHydrocarbonGas|Non-hydrocarbon gas|-|The Non-hydrocarbon Gas Product Type is gas that does not contain hydrocarbons. It is generally not flammable.|-|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|PPDM Association|Workbook curated by PPDM; commit SHA - No SHA (Workbook not committed).|2023-12-16T06:25:43+00:00|-|
|Oil.Bitumen|Oil.Bitumen|Bitumen|-|Bitumen oil is crude oil with an API gravity &lt; 10.0.|-|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|PPDM Association|Workbook curated by PPDM; commit SHA - No SHA (Workbook not committed).|2023-12-16T06:25:43+00:00|-|
|Oil.FineLight|Oil.FineLight|Fine light oil|-|Fine Light oil is crude oil with an API gravity &gt; 45.0.|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Fine&nbsp;light",<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasNameTypeID":&nbsp;"AliasNameType:ShortName:",<br>&nbsp;&nbsp;&nbsp;&nbsp;"DefinitionOrganisationID":&nbsp;"StandardsOrganisation:PPDM:"<br>&nbsp;&nbsp;}<br>]|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|PPDM Association|Workbook curated by PPDM; commit SHA - No SHA (Workbook not committed).|2023-12-16T06:25:43+00:00|-|
|Oil.Heavy|Oil.Heavy|Heavy oil|-|Heavy oil is crude oil with an API gravity &gt; 9.9 and &lt; 22.3.|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Heavy",<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasNameTypeID":&nbsp;"AliasNameType:ShortName:",<br>&nbsp;&nbsp;&nbsp;&nbsp;"DefinitionOrganisationID":&nbsp;"StandardsOrganisation:PPDM:"<br>&nbsp;&nbsp;}<br>]|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|PPDM Association|Workbook curated by PPDM; commit SHA - No SHA (Workbook not committed).|2023-12-16T06:25:43+00:00|-|
|Oil.Light|Oil.Light|Light oil|-|Light oil is crude oil with an API gravity &gt; 31.1 and &lt; 40.0.|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Light",<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasNameTypeID":&nbsp;"AliasNameType:ShortName:",<br>&nbsp;&nbsp;&nbsp;&nbsp;"DefinitionOrganisationID":&nbsp;"StandardsOrganisation:PPDM:"<br>&nbsp;&nbsp;}<br>]|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|PPDM Association|Workbook curated by PPDM; commit SHA - No SHA (Workbook not committed).|2023-12-16T06:25:43+00:00|-|
|Oil.Medium|Oil.Medium|Medium oil|-|Medium oil is crude oil with an API gravity &gt; 22.2 and &lt; 31.2.|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Medium",<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasNameTypeID":&nbsp;"AliasNameType:ShortName:",<br>&nbsp;&nbsp;&nbsp;&nbsp;"DefinitionOrganisationID":&nbsp;"StandardsOrganisation:PPDM:"<br>&nbsp;&nbsp;}<br>]|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|PPDM Association|Workbook curated by PPDM; commit SHA - No SHA (Workbook not committed).|2023-12-16T06:25:43+00:00|-|
|Oil.Naphtha|Oil.Naphtha|Naphtha|-|Naphtha is a colourless and highly volatile, flammable liquid hydrocarbon intermediate product between gasoline and benzene formed from the distillation of crude oil.|-|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|PPDM Association|Workbook curated by PPDM; commit SHA - No SHA (Workbook not committed).|2023-12-16T06:25:43+00:00|-|
|Oil.PremiumLight|Oil.PremiumLight|Premium light oil|-|Premium Light oil is crude oil with an API gravity &gt; 39.9 and &lt; 45.1.|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Premium&nbsp;light",<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasNameTypeID":&nbsp;"AliasNameType:ShortName:",<br>&nbsp;&nbsp;&nbsp;&nbsp;"DefinitionOrganisationID":&nbsp;"StandardsOrganisation:PPDM:"<br>&nbsp;&nbsp;}<br>]|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|PPDM Association|Workbook curated by PPDM; commit SHA - No SHA (Workbook not committed).|2023-12-16T06:25:43+00:00|-|
|Oil|Oil|Oil|-|An Oil Product Type is a mixture of hydrocarbon substances that occurs as a viscous liquid. It is extracted by wells or mining and processed into fuels, lubricants, chemicals, etc.|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Petroleum",<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasNameTypeID":&nbsp;"AliasNameType:IndustryName:",<br>&nbsp;&nbsp;&nbsp;&nbsp;"DefinitionOrganisationID":&nbsp;"StandardsOrganisation:PPDM:"<br>&nbsp;&nbsp;}<br>]|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|PPDM Association|Workbook curated by PPDM; commit SHA - No SHA (Workbook not committed).|2023-12-16T06:25:43+00:00|-|
|Steam|Steam|Steam|-|The Steam Product Type is water in the gas phase.|-|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|PPDM Association|Workbook curated by PPDM; commit SHA - No SHA (Workbook not committed).|2023-12-16T06:25:43+00:00|-|
|Water.Alkaline|Water.Alkaline|Alkaline water|-|Alkaline Water is a water-based fluid which has more hydroxyl ions (OH-) than hydrogen ions (H+) and pH greater than 7.|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Alkaline",<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasNameTypeID":&nbsp;"AliasNameType:ShortName:",<br>&nbsp;&nbsp;&nbsp;&nbsp;"DefinitionOrganisationID":&nbsp;"StandardsOrganisation:PPDM:"<br>&nbsp;&nbsp;}<br>]|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|PPDM Association|Workbook curated by PPDM; commit SHA - No SHA (Workbook not committed).|2023-12-16T06:25:43+00:00|-|
|Water.Brackish|Water.Brackish|Brackish water|-|Brackish Water has a salinity generally between 0.5 and 30.0 parts per thousand (ppt). The specific range of salinity may vary by agency.|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Brackish",<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasNameTypeID":&nbsp;"AliasNameType:ShortName:",<br>&nbsp;&nbsp;&nbsp;&nbsp;"DefinitionOrganisationID":&nbsp;"StandardsOrganisation:PPDM:"<br>&nbsp;&nbsp;}<br>]|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|PPDM Association|Workbook curated by PPDM; commit SHA - No SHA (Workbook not committed).|2023-12-16T06:25:43+00:00|-|
|Water.Brine|Water.Brine|Brine|-|Brine Water has a salinity greater than (&gt;) 50.0 parts per thousand (ppt).|-|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|PPDM Association|Workbook curated by PPDM; commit SHA - No SHA (Workbook not committed).|2023-12-16T06:25:43+00:00|-|
|Water.Combination|Water.Combination|Combination water|-|Combination Water is water of differing salinity measurements.|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Combination",<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasNameTypeID":&nbsp;"AliasNameType:ShortName:",<br>&nbsp;&nbsp;&nbsp;&nbsp;"DefinitionOrganisationID":&nbsp;"StandardsOrganisation:PPDM:"<br>&nbsp;&nbsp;}<br>]|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|PPDM Association|Workbook curated by PPDM; commit SHA - No SHA (Workbook not committed).|2023-12-16T06:25:43+00:00|-|
|Water.Fresh|Water.Fresh|Fresh water|-|Fresh Water has a salinity less than (&lt;) 0.5 parts per thousand (ppt).|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Fresh",<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasNameTypeID":&nbsp;"AliasNameType:ShortName:",<br>&nbsp;&nbsp;&nbsp;&nbsp;"DefinitionOrganisationID":&nbsp;"StandardsOrganisation:PPDM:"<br>&nbsp;&nbsp;}<br>]|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|PPDM Association|Workbook curated by PPDM; commit SHA - No SHA (Workbook not committed).|2023-12-16T06:25:43+00:00|-|
|Water.Salt|Water.Salt|Salt water|-|Salt Water has a salinity between 30.1 and 50.0 parts per thousand (ppt).|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Salt",<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasNameTypeID":&nbsp;"AliasNameType:ShortName:",<br>&nbsp;&nbsp;&nbsp;&nbsp;"DefinitionOrganisationID":&nbsp;"StandardsOrganisation:PPDM:"<br>&nbsp;&nbsp;}<br>]|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|PPDM Association|Workbook curated by PPDM; commit SHA - No SHA (Workbook not committed).|2023-12-16T06:25:43+00:00|-|
|Water|Water|Water|-|The Water Product Type is a chemical substance of hydrogen and oxygen (H2O). In common usage, water is the liquid phase. Water is denser than oil or gas.|-|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|PPDM Association|Workbook curated by PPDM; commit SHA - No SHA (Workbook not committed).|2023-12-16T06:25:43+00:00|-|


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# WellProductType.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Referred to by | [ReservoirEstimatedVolumes.1.0.0](../work-product-component/ReservoirEstimatedVolumes.1.0.0.md) | HydrocarbonTypeIDs[] | many (as array) |  |
| Referred to by | [ReservoirEstimatedVolumes.1.1.0](../work-product-component/ReservoirEstimatedVolumes.1.1.0.md) | HydrocarbonTypeIDs[] | many (as array) |  |
| Referred to by | [Sample.2.0.0](../master-data/Sample.2.0.0.md) | SampleAcquisition.SampleAcquisitionDetail.GrossFluidKindID | one |  |
| Referred to by | [Sample.2.1.0](../master-data/Sample.2.1.0.md) | SampleAcquisition.SampleAcquisitionDetail.GrossFluidKindID | one |  |
| Referred to by | [Wellbore.1.1.0](../master-data/Wellbore.1.1.0.md) | PrimaryProductTypeID | one |  |
| Referred to by | [Wellbore.1.1.0](../master-data/Wellbore.1.1.0.md) | SecondaryProductTypeID | one |  |
| Referred to by | [Wellbore.1.1.0](../master-data/Wellbore.1.1.0.md) | TertiaryProductTypeID | one |  |
| Referred to by | [Wellbore.1.1.0](../master-data/Wellbore.1.1.0.md) | ShowProductTypeID | one |  |
| Referred to by | [Wellbore.1.1.1](../master-data/Wellbore.1.1.1.md) | PrimaryProductTypeID | one |  |
| Referred to by | [Wellbore.1.1.1](../master-data/Wellbore.1.1.1.md) | SecondaryProductTypeID | one |  |
| Referred to by | [Wellbore.1.1.1](../master-data/Wellbore.1.1.1.md) | TertiaryProductTypeID | one |  |
| Referred to by | [Wellbore.1.1.1](../master-data/Wellbore.1.1.1.md) | ShowProductTypeID | one |  |
| Referred to by | [Wellbore.1.2.0](../master-data/Wellbore.1.2.0.md) | PrimaryProductTypeID | one |  |
| Referred to by | [Wellbore.1.2.0](../master-data/Wellbore.1.2.0.md) | SecondaryProductTypeID | one |  |
| Referred to by | [Wellbore.1.2.0](../master-data/Wellbore.1.2.0.md) | TertiaryProductTypeID | one |  |
| Referred to by | [Wellbore.1.2.0](../master-data/Wellbore.1.2.0.md) | ShowProductTypeID | one |  |
| Referred to by | [Wellbore.1.3.0](../master-data/Wellbore.1.3.0.md) | PrimaryProductTypeID | one |  |
| Referred to by | [Wellbore.1.3.0](../master-data/Wellbore.1.3.0.md) | SecondaryProductTypeID | one |  |
| Referred to by | [Wellbore.1.3.0](../master-data/Wellbore.1.3.0.md) | TertiaryProductTypeID | one |  |
| Referred to by | [Wellbore.1.3.0](../master-data/Wellbore.1.3.0.md) | ShowProductTypeID | one |  |
| Referred to by | [Wellbore.1.4.0](../master-data/Wellbore.1.4.0.md) | PrimaryProductTypeID | one |  |
| Referred to by | [Wellbore.1.4.0](../master-data/Wellbore.1.4.0.md) | SecondaryProductTypeID | one |  |
| Referred to by | [Wellbore.1.4.0](../master-data/Wellbore.1.4.0.md) | TertiaryProductTypeID | one |  |
| Referred to by | [Wellbore.1.4.0](../master-data/Wellbore.1.4.0.md) | ShowProductTypeID | one |  |
| Referred to by | [Wellbore.1.5.0](../master-data/Wellbore.1.5.0.md) | PrimaryProductTypeID | one |  |
| Referred to by | [Wellbore.1.5.0](../master-data/Wellbore.1.5.0.md) | SecondaryProductTypeID | one |  |
| Referred to by | [Wellbore.1.5.0](../master-data/Wellbore.1.5.0.md) | TertiaryProductTypeID | one |  |
| Referred to by | [Wellbore.1.5.0](../master-data/Wellbore.1.5.0.md) | ShowProductTypeID | one |  |
| Referred to by | [Wellbore.1.5.1](../master-data/Wellbore.1.5.1.md) | PrimaryProductTypeID | one |  |
| Referred to by | [Wellbore.1.5.1](../master-data/Wellbore.1.5.1.md) | SecondaryProductTypeID | one |  |
| Referred to by | [Wellbore.1.5.1](../master-data/Wellbore.1.5.1.md) | TertiaryProductTypeID | one |  |
| Referred to by | [Wellbore.1.5.1](../master-data/Wellbore.1.5.1.md) | ShowProductTypeID | one |  |
| Referred to by | [WellLicense.1.0.0](../master-data/WellLicense.1.0.0.md) | ApprovedTargetObjectiveProductIDs[] | many (as array) |  |
| Referred to by | [WellStatusSummary.1.0.0](WellStatusSummary.1.0.0.md) | PrimaryProductTypeID | one |  |
| Referred to by | [WellStatusSummary.1.0.0](WellStatusSummary.1.0.0.md) | SecondaryProductTypeID | one |  |
| Referred to by | [WellStatusSummary.1.0.0](WellStatusSummary.1.0.0.md) | TertiaryProductTypeID | one |  |
| Referred to by | [WellStatusSummary.1.0.0](WellStatusSummary.1.0.0.md) | ShowProductTypeID | one |  |

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# WellProductType.1.0.0 Usage (Untyped References)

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
_**Copyright 2022, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._