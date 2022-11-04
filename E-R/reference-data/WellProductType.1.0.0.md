<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# WellProductType [Status: Accepted]
Product Type [Well Product Type] is the physical product(s) that can be attributed to any well component.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--WellProductType:1.0.0`
* Schema status: PUBLISHED
* Governance Authorities: PPDM
* Reference value type, governance model: OPEN
* **Migration Guide** [`osdu:wks:reference-data--WellProductType:1.0.0`](../../Guides/MigrationGuides/M12/WellProductType.1.0.0.md)
* Link to &rarr; [Proposal workbook WellProductType.1.0.0.xlsx](../../Proposals/reference-data/WellProductType.1.0.0.xlsx) — (the link is only navigable in the Member GitLab)
* Link to &rarr; [Authoring Schema WellProductType.1.0.0.json](../../Authoring/reference-data/WellProductType.1.0.0.json)
* Link to &rarr; [Generated Schema WellProductType.1.0.0.json](../../Generated/reference-data/WellProductType.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource WellProductType.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu//reference-data/WellProductType.1.0.0.json)
* Link to &rarr; [Example Record WellProductType.1.0.0.json](../../Examples/reference-data/WellProductType.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# E-R Diagrams WellProductType


## Outgoing Relationships for WellProductType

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
|data.NameAlias[].AliasNameTypeID &rarr; [AliasNameType](AliasNameType.1.0.0.md)|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md) [AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Alias Name Type Id|A classification of alias names such as by role played or type of source, such as regulatory name, regulatory code, company code, international standard name, etc.|<code>^[\w\-\.]+:reference-data\-\-AliasNameType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [AliasNameType](AliasNameType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.NameAlias[].DefinitionOrganisationID|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md) [AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Definition Organisation Id|The StandardsOrganisation (reference-data) or Organisation (master-data) that provided the name (the source).|<code>^[\w\-\.]+:(reference-data\-\-StandardsOrganisation&#124;master-data\-\-Organisation):[\w\-\.\:\%]+:[0-9]*$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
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
 

# Reference Values for WellProductType.1.0.0

* Status: Published
* Governance: OPEN
* The table below shows all 43 values in the reference-values repository's manifest.


|`id` with prefix `namespace:reference-data--WellProductType:`|Code|Name|NameAlias[].AliasName|NameAlias[].AliasNameTypeID|NameAlias[].DefinitionOrganisationID|Description|AttributionAuthority|AttributionPublication|Source|CommitDate|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|Gas.AcidGas|Gas.AcidGas|Gas.Acid Gas|None|None|None|Acid Gas is a poisonous and corrosive gas mixture consisting of hydrogen sulfide and carbon dioxide in varying concentrations.|PPDM WSC v3|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|Workbook Published/WellProductType.1.0.0.xlsx; commit SHA f15fa6a4.|2022-04-27T12:05:47+02:00|
|Gas.Butane|Gas.Butane|Gas.Butane|C4|AliasNameType:Abbreviation:|StandardsOrganisation:PPDM:|Butane (C4H10) is a hydrocarbon gas, occurring as normal butane (nC4) and isobutane (iC4).|PPDM WSC v3|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|Workbook Published/WellProductType.1.0.0.xlsx; commit SHA f15fa6a4.|2022-04-27T12:05:47+02:00|
|Gas.EthanePlus|Gas.EthanePlus|Gas.Ethane Plus|C2+|AliasNameType:Abbreviation:|StandardsOrganisation:PPDM:|Ethane Plus is a mixture of ethane and higher molecular weight hydrocarbon gases, also known as C2+.|PPDM WSC v3|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|Workbook Published/WellProductType.1.0.0.xlsx; commit SHA f15fa6a4.|2022-04-27T12:05:47+02:00|
|Gas.Ethane|Gas.Ethane|Gas.Ethane|C2|AliasNameType:Abbreviation:|StandardsOrganisation:PPDM:|Ethane (C2H6) is a hydrocarbon gas.|PPDM WSC v3|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|Workbook Published/WellProductType.1.0.0.xlsx; commit SHA f15fa6a4.|2022-04-27T12:05:47+02:00|
|Gas.GasCondensate|Gas.GasCondensate|Gas.Gas Condensate|Gas Condensate|AliasNameType:ShortName:|StandardsOrganisation:PPDM:|Condensate is a natural gas mixture that exists in a liquid state with a low vapor pressure compared with liquid petroleum gas (LPG). Condensate is mainly composed of propane, butane, pentane and heavier hydrocarbon fractions.|PPDM WSC v3|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|Workbook Published/WellProductType.1.0.0.xlsx; commit SHA f15fa6a4.|2022-04-27T12:05:47+02:00|
|Gas.LiquidPetroleumGas|Gas.LiquidPetroleumGas|Gas.Liquid Petroleum Gas|LPG|AliasNameType:Abbreviation:|StandardsOrganisation:PPDM:|Liquid Petroleum gas (LPG) is a natural gas mixture composed of mainly ethane, propane, and butanes, with small amounts of pentanes plus (C5+) in any combination. The fluid is usually gaseous under atmospheric conditions but becomes a liquid under pressure.|PPDM WSC v3|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|Workbook Published/WellProductType.1.0.0.xlsx; commit SHA f15fa6a4.|2022-04-27T12:05:47+02:00|
|Gas.Methane|Gas.Methane|Gas.Methane|C1|AliasNameType:Abbreviation:|StandardsOrganisation:PPDM:|Methane (CH4) is the lightest of the hydrocarbon gases.|PPDM WSC v3|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|Workbook Published/WellProductType.1.0.0.xlsx; commit SHA f15fa6a4.|2022-04-27T12:05:47+02:00|
|Gas.PentanesPlus|Gas.PentanesPlus|Gas.Pentanes Plus|C5+|AliasNameType:Abbreviation:|StandardsOrganisation:PPDM:|Pentanes Plus is a mixture of pentanes and higher molecular weight hydrocarbon gases, also known as C5+.|PPDM WSC v3|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|Workbook Published/WellProductType.1.0.0.xlsx; commit SHA f15fa6a4.|2022-04-27T12:05:47+02:00|
|Gas.Pentane|Gas.Pentane|Gas.Pentane|C5|AliasNameType:Abbreviation:|StandardsOrganisation:PPDM:|Pentane (C5H12) is a hydrocarbon gas.|PPDM WSC v3|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|Workbook Published/WellProductType.1.0.0.xlsx; commit SHA f15fa6a4.|2022-04-27T12:05:47+02:00|
|Gas.Propane|Gas.Propane|Gas.Propane|C3|AliasNameType:Abbreviation:|StandardsOrganisation:PPDM:|Propane (C3H8) is a hydrocarbon gas.|PPDM WSC v3|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|Workbook Published/WellProductType.1.0.0.xlsx; commit SHA f15fa6a4.|2022-04-27T12:05:47+02:00|
|Gas|Gas|Natural gas|Gas|AliasNameType:ShortName:|StandardsOrganisation:PPDM:|A Gas Product Type is a substance that exists in a non-solid or non-liquid state under normal temperatures and pressures. It possesses perfect molecular mobility and the property of indefinite expansion and is lighter than oil or water.|PPDM WSC v3|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|Workbook Published/WellProductType.1.0.0.xlsx; commit SHA f15fa6a4.|2022-04-27T12:05:47+02:00|
|Geothermal|Geothermal|Geothermal fluid|Geothermal|AliasNameType:ShortName:|StandardsOrganisation:PPDM:|Geothermal Product Types are naturally heated fluids. They may be steam or hot water, and may contain salts, minerals, or other dissolved substances.|PPDM WSC v3|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|Workbook Published/WellProductType.1.0.0.xlsx; commit SHA f15fa6a4.|2022-04-27T12:05:47+02:00|
|Mineral.Lithium|Mineral.Lithium|Mineral.Lithium|Li|AliasNameType:Abbreviation:|StandardsOrganisation:PPDM:|Lithium is a chemical element. It may be extracted from oil and water.|PPDM WSC v3|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|Workbook Published/WellProductType.1.0.0.xlsx; commit SHA f15fa6a4.|2022-04-27T12:05:47+02:00|
|Mineral.Magnesium|Mineral.Magnesium|Mineral.Magnesium|Mg|AliasNameType:Abbreviation:|StandardsOrganisation:PPDM:|Magnesium is a chemical element. It may be extracted from oil and water.|PPDM WSC v3|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|Workbook Published/WellProductType.1.0.0.xlsx; commit SHA f15fa6a4.|2022-04-27T12:05:47+02:00|
|Mineral.MineralSalts|Mineral.MineralSalts|Mineral.Mineral Salts|None|None|None|Mineral Salts include a broad range of iconic compounds that are made up of two groups of oppositely charged ions. Salts may be soluble in oil well fluids and are extracted during processing.|PPDM WSC v3|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|Workbook Published/WellProductType.1.0.0.xlsx; commit SHA f15fa6a4.|2022-04-27T12:05:47+02:00|
|Mineral.Potash|Mineral.Potash|Mineral.Potash|None|None|None|Potash is a general name of potassium-bearing salts. Potash may be extracted by using hot water to dissolve the potash and bring it to the surface through wells.|PPDM WSC v3|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|Workbook Published/WellProductType.1.0.0.xlsx; commit SHA f15fa6a4.|2022-04-27T12:05:47+02:00|
|Mineral.Sulfur|Mineral.Sulfur|Mineral.Sulfur|None|None|None|Sulfur is a non-metallic element that can be extracted from Hydrogen Sulfide gas (H2S).|PPDM WSC v3|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|Workbook Published/WellProductType.1.0.0.xlsx; commit SHA f15fa6a4.|2022-04-27T12:05:47+02:00|
|Mineral.Uranium|Mineral.Uranium|Mineral.Uranium|None|None|None|Uranium is the chemical element of atomic number 92 , a gray, dense radioactive metal.|PPDM WSC v3|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|Workbook Published/WellProductType.1.0.0.xlsx; commit SHA f15fa6a4.|2022-04-27T12:05:47+02:00|
|Mineral|Mineral|Mineral|None|None|None|Mineral Product Types are nonhydrocarbon inorganic solids dissolved or carried in a fluid obtained from well operations.|PPDM WSC v3|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|Workbook Published/WellProductType.1.0.0.xlsx; commit SHA f15fa6a4.|2022-04-27T12:05:47+02:00|
|NonHydrocarbon.Air|NonHydrocarbon.Air|Non-hydrocarbon gas.Air|None|None|None|Air is a mixture of colourless, tasteless, invisible gases that surrounds the earth and are composed of mainly nitrogen and oxygen molecules.|PPDM WSC v3|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|Workbook Published/WellProductType.1.0.0.xlsx; commit SHA f15fa6a4.|2022-04-27T12:05:47+02:00|
|NonHydrocarbon.CarbonDioxide|NonHydrocarbon.CarbonDioxide|Non-hydrocarbon gas.Carbon Dioxide|CO2|AliasNameType:Abbreviation:|StandardsOrganisation:PPDM:|Carbon Dioxide (C02) is a pure gaseous or liquid compound chemically composed of 1 carbon atom and 2 oxygen atoms.|PPDM WSC v3|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|Workbook Published/WellProductType.1.0.0.xlsx; commit SHA f15fa6a4.|2022-04-27T12:05:47+02:00|
|NonHydrocarbon.Helium|NonHydrocarbon.Helium|Non-hydrocarbon gas.Helium|None|None|None|Helium (He) is a colorless, odorless, tasteless, non-toxic, inert monatomic gas produced as a by-product in certain oil and gas reservoirs.|PPDM WSC v3|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|Workbook Published/WellProductType.1.0.0.xlsx; commit SHA f15fa6a4.|2022-04-27T12:05:47+02:00|
|NonHydrocarbon.HydrogenSulfide|NonHydrocarbon.HydrogenSulfide|Non-hydrocarbon gas.Hydrogen Sulfide|H2S, <br>Sour gas|AliasNameType:Abbreviation:, <br>AliasNameType:IndustryName:|StandardsOrganisation:PPDM:, <br>StandardsOrganisation:PPDM:|Hydrogen Sulfide (H2S) is a colorless, transparent gas with a characteristic rotten-egg odor at low concentrations and not detectable by odor at higher concentrations. H2S is a toxic at very low concentration.|PPDM WSC v3|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|Workbook Published/WellProductType.1.0.0.xlsx; commit SHA f15fa6a4.|2022-04-27T12:05:47+02:00|
|NonHydrocarbon.Hydrogen|NonHydrocarbon.Hydrogen|Non-hydrocarbon gas.Hydrogen|None|None|None|Hydrogen is the lightest and most abundant chemical element.|PPDM WSC v3|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|Workbook Published/WellProductType.1.0.0.xlsx; commit SHA f15fa6a4.|2022-04-27T12:05:47+02:00|
|NonHydrocarbon.Nitrogen|NonHydrocarbon.Nitrogen|Non-hydrocarbon gas.Nitrogen|None|None|None|Nitrogen, used in various well treatments, is a colorless, odorless, tasteless and mostly inert diatomic gas at standard conditions.|PPDM WSC v3|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|Workbook Published/WellProductType.1.0.0.xlsx; commit SHA f15fa6a4.|2022-04-27T12:05:47+02:00|
|NonHydrocarbon.Oxygen|NonHydrocarbon.Oxygen|Non-hydrocarbon gas.Oxygen|None|None|None|Oxygen (O2) is a colorless, odorless, tasteless diatomic gas.|PPDM WSC v3|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|Workbook Published/WellProductType.1.0.0.xlsx; commit SHA f15fa6a4.|2022-04-27T12:05:47+02:00|
|NonHydrocarbonGas|NonHydrocarbonGas|Non-hydrocarbon Gas|None|None|None|The Non-hydrocarbon Gas Product Type is gas that does not contain hydrocarbons. It is generally not flammable.|PPDM WSC v3|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|Workbook Published/WellProductType.1.0.0.xlsx; commit SHA f15fa6a4.|2022-04-27T12:05:47+02:00|
|Oil.Bitumen|Oil.Bitumen|Oil.Bitumen|None|None|None|Bitumen oil is crude oil with an API gravity &lt; 10.0.|PPDM WSC v3|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|Workbook Published/WellProductType.1.0.0.xlsx; commit SHA f15fa6a4.|2022-04-27T12:05:47+02:00|
|Oil.FineLight|Oil.FineLight|Oil.Fine Light|Fine Light|AliasNameType:ShortName:|StandardsOrganisation:PPDM:|Fine Light oil is crude oil with an API gravity &gt; 45.0.|PPDM WSC v3|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|Workbook Published/WellProductType.1.0.0.xlsx; commit SHA f15fa6a4.|2022-04-27T12:05:47+02:00|
|Oil.Heavy|Oil.Heavy|Oil.Heavy|Heavy|AliasNameType:ShortName:|StandardsOrganisation:PPDM:|Heavy oil is crude oil with an API gravity &gt; 9.9 and &lt; 22.3.|PPDM WSC v3|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|Workbook Published/WellProductType.1.0.0.xlsx; commit SHA f15fa6a4.|2022-04-27T12:05:47+02:00|
|Oil.Light|Oil.Light|Oil.Light|Light|AliasNameType:ShortName:|StandardsOrganisation:PPDM:|Light oil is crude oil with an API gravity &gt; 31.1 and &lt; 40.0.|PPDM WSC v3|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|Workbook Published/WellProductType.1.0.0.xlsx; commit SHA f15fa6a4.|2022-04-27T12:05:47+02:00|
|Oil.Medium|Oil.Medium|Oil.Medium|Medium|AliasNameType:ShortName:|StandardsOrganisation:PPDM:|Medium oil is crude oil with an API gravity &gt; 22.2 and &lt; 31.2.|PPDM WSC v3|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|Workbook Published/WellProductType.1.0.0.xlsx; commit SHA f15fa6a4.|2022-04-27T12:05:47+02:00|
|Oil.Naphtha|Oil.Naphtha|Oil.Naphtha|None|None|None|Naphtha is a colourless and highly volatile, flammable liquid hydrocarbon intermediate product between gasoline and benzene formed from the distillation of crude oil.|PPDM WSC v3|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|Workbook Published/WellProductType.1.0.0.xlsx; commit SHA f15fa6a4.|2022-04-27T12:05:47+02:00|
|Oil.PremiumLight|Oil.PremiumLight|Oil.Premium Light|Premium Light|AliasNameType:ShortName:|StandardsOrganisation:PPDM:|Premium Light oil is crude oil with an API gravity &gt; 39.9 and &lt; 45.1.|PPDM WSC v3|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|Workbook Published/WellProductType.1.0.0.xlsx; commit SHA f15fa6a4.|2022-04-27T12:05:47+02:00|
|Oil|Oil|Oil|Petroleum|AliasNameType:IndustryName:|StandardsOrganisation:PPDM:|An Oil Product Type is a mixture of hydrocarbon substances that occurs as a viscous liquid. It is extracted by wells or mining and processed into fuels, lubricants, chemicals, etc.|PPDM WSC v3|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|Workbook Published/WellProductType.1.0.0.xlsx; commit SHA f15fa6a4.|2022-04-27T12:05:47+02:00|
|Steam|Steam|Steam|None|None|None|The Steam Product Type is water in the gas phase.|PPDM WSC v3|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|Workbook Published/WellProductType.1.0.0.xlsx; commit SHA f15fa6a4.|2022-04-27T12:05:47+02:00|
|Water.Alkaline|Water.Alkaline|Water.Alkaline|Alkaline|AliasNameType:ShortName:|StandardsOrganisation:PPDM:|Alkaline Water is a water-based fluid which has more hydroxyl ions (OH-) than hydrogen ions (H+) and pH greater than 7.|PPDM WSC v3|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|Workbook Published/WellProductType.1.0.0.xlsx; commit SHA f15fa6a4.|2022-04-27T12:05:47+02:00|
|Water.Brackish|Water.Brackish|Water.Brackish|Brackish|AliasNameType:ShortName:|StandardsOrganisation:PPDM:|Brackish Water has a salinity generally between 0.5 and 30.0 parts per thousand (ppt). The specific range of salinity may vary by agency.|PPDM WSC v3|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|Workbook Published/WellProductType.1.0.0.xlsx; commit SHA f15fa6a4.|2022-04-27T12:05:47+02:00|
|Water.Brine|Water.Brine|Water.Brine|None|None|None|Brine Water has a salinity greater than (&gt;) 50.0 parts per thousand (ppt).|PPDM WSC v3|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|Workbook Published/WellProductType.1.0.0.xlsx; commit SHA f15fa6a4.|2022-04-27T12:05:47+02:00|
|Water.Combination|Water.Combination|Water.Combination|Combination|AliasNameType:ShortName:|StandardsOrganisation:PPDM:|Combination Water is water of differing salinity measurements.|PPDM WSC v3|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|Workbook Published/WellProductType.1.0.0.xlsx; commit SHA f15fa6a4.|2022-04-27T12:05:47+02:00|
|Water.Fresh|Water.Fresh|Water.Fresh|Fresh|AliasNameType:ShortName:|StandardsOrganisation:PPDM:|Fresh Water has a salinity less than (&lt;) 0.5 parts per thousand (ppt).|PPDM WSC v3|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|Workbook Published/WellProductType.1.0.0.xlsx; commit SHA f15fa6a4.|2022-04-27T12:05:47+02:00|
|Water.Salt|Water.Salt|Water.Salt|Salt|AliasNameType:ShortName:|StandardsOrganisation:PPDM:|Salt Water has a salinity between 30.1 and 50.0 parts per thousand (ppt).|PPDM WSC v3|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|Workbook Published/WellProductType.1.0.0.xlsx; commit SHA f15fa6a4.|2022-04-27T12:05:47+02:00|
|Water|Water|Water|None|None|None|The Water Product Type is a chemical substance of hydrogen and oxygen (H2O). In common usage, water is the liquid phase. Water is denser than oil or gas.|PPDM WSC v3|https://ppdm.org/ppdm/PPDM/IPDS/Well_Status_Classification/Well_Status_Facets/PPDM/Member/WellStatus/Well_Status_Facets.aspx|Workbook Published/WellProductType.1.0.0.xlsx; commit SHA f15fa6a4.|2022-04-27T12:05:47+02:00|


 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# WellProductType.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Referred to by | [AbstractReferenceValueUpgrade.1.0.0](../abstract/AbstractReferenceValueUpgrade.1.0.0.md) | SupersededBy | one | Untyped relationship |
| Referred to by | [ExternalReferenceValueMapping.1.0.0](ExternalReferenceValueMapping.1.0.0.md) | ReferenceValueID | one | Untyped relationship |
| Referred to by | [ExternalReferenceValueMapping.1.0.0](ExternalReferenceValueMapping.1.0.0.md) | ComplexMappings[].ReferenceValueID | many (as array) | Untyped relationship |
| Referred to by | [GenericImage.1.0.0](../work-product-component/GenericImage.1.0.0.md) | AssociatedObjectID | one | Untyped relationship |
| Referred to by | [GeoReferencedImage.1.0.0](../work-product-component/GeoReferencedImage.1.0.0.md) | AssociatedObjectID | one | Untyped relationship |
| Referred to by | [PersistedCollection.1.0.0](../work-product-component/PersistedCollection.1.0.0.md) | MemberIDs[] | many (as array) | Untyped relationship |
| Referred to by | [WellStatusSummary.1.0.0](WellStatusSummary.1.0.0.md) | PrimaryProductTypeID | one |  |
| Referred to by | [WellStatusSummary.1.0.0](WellStatusSummary.1.0.0.md) | SecondaryProductTypeID | one |  |
| Referred to by | [WellStatusSummary.1.0.0](WellStatusSummary.1.0.0.md) | TertiaryProductTypeID | one |  |
| Referred to by | [WellStatusSummary.1.0.0](WellStatusSummary.1.0.0.md) | ShowProductTypeID | one |  |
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