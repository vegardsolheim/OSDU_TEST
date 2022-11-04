<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# BasinType 
A geologic region where an accumulation of deposited sediments has depressed or is preserved within the crust.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--BasinType:1.0.0`
* Schema status: PUBLISHED
* Governance Authorities: OSDU
* Reference value type, governance model: OPEN
* Link to &rarr; [Authoring Schema BasinType.1.0.0.json](../../Authoring/reference-data/BasinType.1.0.0.json)
* Link to &rarr; [Generated Schema BasinType.1.0.0.json](../../Generated/reference-data/BasinType.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource BasinType.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu//reference-data/BasinType.1.0.0.json)
* Link to &rarr; [Example Record BasinType.1.0.0.json](../../Examples/reference-data/BasinType.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# E-R Diagrams BasinType


## Outgoing Relationships for BasinType

![BasinType](../_diagrams/reference-data/BasinType.1.0.0.png)

 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## BasinType Referenced by other Entities

![BasinType](../_diagrams/reference-data/BasinType.1.0.0.ref.png)

 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## Legend

![Legend](../_diagrams/Legend.png)

 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# BasinType Properties

## 1. Table of BasinType System Properties (Version 1.0.0)
 
|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:reference-data\-\-BasinType:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--BasinType:818e7d86-e05a-53ba-a5a7-7d51ca4837b6|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--BasinType:1.0.0|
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
 

## 2. Table of BasinType Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.0](../abstract/AbstractCommonResources.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## 3. Table of BasinType Data Properties, Section AbstractReferenceType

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
 

## 4. Table of BasinType Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# Reference Values for BasinType.1.0.0

* Status: Published
* Governance: OPEN
* The table below shows all 30 values in the reference-values repository's manifest.


|`id` with prefix `namespace:reference-data--BasinType:`|Code|Name|NameAlias[].AliasName|NameAlias[].AliasNameTypeID|NameAlias[].DefinitionOrganisationID|Description|AttributionAuthority|AttributionPublication|Source|CommitDate|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|ArcWrenchOceanContinent|ArcWrenchOceanContinent|Arc-related Wrench (Ocean - Continent)|Arc Wrench Ocean-Continent|AliasNameType:ShortName:|StandardsOrganisation:PPDM:|Pull apart (strike slip) basin developed on margin of continental crust that is obliquely overriding subducting oceanic plate.|CGGRobertson|http://www.datapages.com/gis-map-publishing-program/gis-open-files/global-framework/files/Tellus_Sedimentary_Basins.pdf|Workbook Published/BasinType.1.0.0.xlsx; commit SHA 4ea3d9e3.|2022-05-04T16:39:22+02:00|
|ArcWrenchOceanOcean|ArcWrenchOceanOcean|Arc-related Wrench (Ocean - Ocean)|Arc Wrench Ocean-Ocean|AliasNameType:ShortName:|StandardsOrganisation:PPDM:|Pull apart (strike slip) basin developed on oceanic arc that is obliquely overriding another subducting oceanic plate.|CGGRobertson|http://www.datapages.com/gis-map-publishing-program/gis-open-files/global-framework/files/Tellus_Sedimentary_Basins.pdf|Workbook Published/BasinType.1.0.0.xlsx; commit SHA 4ea3d9e3.|2022-05-04T16:39:22+02:00|
|ForearcOceanContinent|ForearcOceanContinent|Fore-arc (Ocean - Continent)|Forearc Ocean-Continent|AliasNameType:ShortName:|StandardsOrganisation:PPDM:|Structural basin developed on top of accretionary prism in front of oceanic arc developed on leading edge of continental plate that is overriding subducting oceanic plate .|CGGRobertson|http://www.datapages.com/gis-map-publishing-program/gis-open-files/global-framework/files/Tellus_Sedimentary_Basins.pdf|Workbook Published/BasinType.1.0.0.xlsx; commit SHA 4ea3d9e3.|2022-05-04T16:39:22+02:00|
|ForearcOceanOcean|ForearcOceanOcean|Fore-arc (Ocean - Ocean)|Forearc Ocean-Ocean|AliasNameType:ShortName:|StandardsOrganisation:PPDM:|Structural basin developed on top of accretionary prism in front of oceanic arc developed on leading edge of oceanic plate that is overriding subducting oceanic plate .|CGGRobertson|http://www.datapages.com/gis-map-publishing-program/gis-open-files/global-framework/files/Tellus_Sedimentary_Basins.pdf|Workbook Published/BasinType.1.0.0.xlsx; commit SHA 4ea3d9e3.|2022-05-04T16:39:22+02:00|
|ForearcPiggybackOceanContinent|ForearcPiggybackOceanContinent|Fore-arc with Piggyback (Ocean - Continent)|Forearc Piggyback Ocean-Continent|AliasNameType:ShortName:|StandardsOrganisation:PPDM:|Fore-arc with basin carried on thrust sheet at continental margin.|CGGRobertson|http://www.datapages.com/gis-map-publishing-program/gis-open-files/global-framework/files/Tellus_Sedimentary_Basins.pdf|Workbook Published/BasinType.1.0.0.xlsx; commit SHA 4ea3d9e3.|2022-05-04T16:39:22+02:00|
|ForearcPiggybackOceanOcean|ForearcPiggybackOceanOcean|Fore-arc with Piggyback (Ocean - Ocean)|Forearc Piggyback Ocean-Ocean|AliasNameType:ShortName:|StandardsOrganisation:PPDM:|Fore-arc with basin carried on thrust sheet in front of oceanic arc.|CGGRobertson|http://www.datapages.com/gis-map-publishing-program/gis-open-files/global-framework/files/Tellus_Sedimentary_Basins.pdf|Workbook Published/BasinType.1.0.0.xlsx; commit SHA 4ea3d9e3.|2022-05-04T16:39:22+02:00|
|ForelandBasin|ForelandBasin|Foreland Basin|Foreland Basin|AliasNameType:ShortName:|StandardsOrganisation:PPDM:|Basin developed immediately in front of advancing thrust or transgressional strike slip belt by loading/depression of (continental) crust by overriding crustal material (e.g. thrust sheets).|PPDM Members|-|Workbook Published/BasinType.1.0.0.xlsx; commit SHA 4ea3d9e3.|2022-05-04T16:39:22+02:00|
|IntracratonicPostwrenchSag|IntracratonicPostwrenchSag|Intracratonic Post-wrench Sag|Intracratonic Postwrench Sag|AliasNameType:ShortName:|StandardsOrganisation:PPDM:|A depression entirely within continental crust caused by thermal subsidence following strike-slip pull apart within the continental crust.|CGGRobertson|http://www.datapages.com/gis-map-publishing-program/gis-open-files/global-framework/files/Tellus_Sedimentary_Basins.pdf|Workbook Published/BasinType.1.0.0.xlsx; commit SHA 4ea3d9e3.|2022-05-04T16:39:22+02:00|
|IntracratonicSag|IntracratonicSag|Intracratonic Sag|Intracratonic Sag|AliasNameType:ShortName:|StandardsOrganisation:PPDM:|A depression entirely within continental crust caused by thermal subsidence and/or sediment loading in a region of crustal weakness.|CGGRobertson|http://www.datapages.com/gis-map-publishing-program/gis-open-files/global-framework/files/Tellus_Sedimentary_Basins.pdf|Workbook Published/BasinType.1.0.0.xlsx; commit SHA 4ea3d9e3.|2022-05-04T16:39:22+02:00|
|IntracratonicWrench|IntracratonicWrench|Intracratonic Wrench|Intracratonic Wrench|AliasNameType:ShortName:|StandardsOrganisation:PPDM:|Pull apart (strike-slip) basin formed at extensional (non-restraining) offset in strike slip fault entirely within continental crust.|CGGRobertson|http://www.datapages.com/gis-map-publishing-program/gis-open-files/global-framework/files/Tellus_Sedimentary_Basins.pdf|Workbook Published/BasinType.1.0.0.xlsx; commit SHA 4ea3d9e3.|2022-05-04T16:39:22+02:00|
|IntramontaneWrenchContinentContinent|IntramontaneWrenchContinentContinent|Intramontane Wrench (Continent - Continent)|Intramontane Wrench Continent-Continent|AliasNameType:ShortName:|StandardsOrganisation:PPDM:|Pull apart (strike slip) basin developed within mountainous collision zone where continental crust is obliquely colliding with another continental plate.|CGGRobertson|http://www.datapages.com/gis-map-publishing-program/gis-open-files/global-framework/files/Tellus_Sedimentary_Basins.pdf|Workbook Published/BasinType.1.0.0.xlsx; commit SHA 4ea3d9e3.|2022-05-04T16:39:22+02:00|
|LatePostorogenicExtensionContinentContinent|LatePostorogenicExtensionContinentContinent|Late to Post-orogenic Extension (Continent - Continent)|Late Postorogenic Extension Continent-Continent|AliasNameType:ShortName:|StandardsOrganisation:PPDM:|Extensional basin formed by crustal delamination and/or crustal relaxation and thermal subsidence following collision between two continental plates.|CGGRobertson|http://www.datapages.com/gis-map-publishing-program/gis-open-files/global-framework/files/Tellus_Sedimentary_Basins.pdf|Workbook Published/BasinType.1.0.0.xlsx; commit SHA 4ea3d9e3.|2022-05-04T16:39:22+02:00|
|MassiveMarginInversion|MassiveMarginInversion|Passive Margin with Inversion|Massive Margin Inversion|AliasNameType:ShortName:|StandardsOrganisation:PPDM:|Redeposition of passive margin basin sediments on margins of uplift caused by later reverse movement on one or more continental margin extension faults.|CGGRobertson|http://www.datapages.com/gis-map-publishing-program/gis-open-files/global-framework/files/Tellus_Sedimentary_Basins.pdf|Workbook Published/BasinType.1.0.0.xlsx; commit SHA 4ea3d9e3.|2022-05-04T16:39:22+02:00|
|PassiveMargin|PassiveMargin|Passive Margin|Passive Margin|AliasNameType:ShortName:|StandardsOrganisation:PPDM:|Shallow to deep marine sediments deposited on trailing continental margin, across transition from extended continental to newer oceanic crust.|CGGRobertson|http://www.datapages.com/gis-map-publishing-program/gis-open-files/global-framework/files/Tellus_Sedimentary_Basins.pdf|Workbook Published/BasinType.1.0.0.xlsx; commit SHA 4ea3d9e3.|2022-05-04T16:39:22+02:00|
|PeripheralForelandContinentContinent|PeripheralForelandContinentContinent|Peripheral Foreland (Continent - Continent)|Peripheral Foreland Continent-Continent|AliasNameType:ShortName:|StandardsOrganisation:PPDM:|Basin developed on one or both sides of mountainous collision massif developed in continent-continent collision zone.|CGGRobertson|http://www.datapages.com/gis-map-publishing-program/gis-open-files/global-framework/files/Tellus_Sedimentary_Basins.pdf|Workbook Published/BasinType.1.0.0.xlsx; commit SHA 4ea3d9e3.|2022-05-04T16:39:22+02:00|
|Piggyback|Piggyback|Piggyback|Piggyback|AliasNameType:ShortName:|StandardsOrganisation:PPDM:|Local topographic basin typically developed on top of active thrust and fold belt.|PPDM Members|-|Workbook Published/BasinType.1.0.0.xlsx; commit SHA 4ea3d9e3.|2022-05-04T16:39:22+02:00|
|PostriftSagInversion|PostriftSagInversion|Post-rift Sag with Inversion|Postrift Sag Inversion|AliasNameType:ShortName:|StandardsOrganisation:PPDM:|Redeposition of post-rift sag deposits on margins of uplift caused by later reverse motion on one or more rift-bounding extension faults.|CGGRobertson|http://www.datapages.com/gis-map-publishing-program/gis-open-files/global-framework/files/Tellus_Sedimentary_Basins.pdf|Workbook Published/BasinType.1.0.0.xlsx; commit SHA 4ea3d9e3.|2022-05-04T16:39:22+02:00|
|PostriftSag|PostriftSag|Post-rift Sag|Postrift Sag|AliasNameType:ShortName:|StandardsOrganisation:PPDM:|Basin localized by thermal subsidence of failed or inactive continental rift.|CGGRobertson|http://www.datapages.com/gis-map-publishing-program/gis-open-files/global-framework/files/Tellus_Sedimentary_Basins.pdf|Workbook Published/BasinType.1.0.0.xlsx; commit SHA 4ea3d9e3.|2022-05-04T16:39:22+02:00|
|RetroarcExtensionalOceanContinentInversion|RetroarcExtensionalOceanContinentInversion|Retro-arc Extensional (Ocean - Continent) with Inversion|Retroarc Extensional Ocean-Continent Inversion|AliasNameType:ShortName:|StandardsOrganisation:PPDM:|Redeposition of retro-arc sediments adjacent to uplift caused by reverse motion on extensional basin occurring behind arc developed on continental margin above subducting oceanic slab.|CGGRobertson|http://www.datapages.com/gis-map-publishing-program/gis-open-files/global-framework/files/Tellus_Sedimentary_Basins.pdf|Workbook Published/BasinType.1.0.0.xlsx; commit SHA 4ea3d9e3.|2022-05-04T16:39:22+02:00|
|RetroarcExtensionalOceanContinent|RetroarcExtensionalOceanContinent|Retro-arc Extensional (Ocean - Continent)|Retroarc Extensional Ocean-Continent|AliasNameType:ShortName:|StandardsOrganisation:PPDM:|Extensional basin occurring behind arc developed on continental margin above subducting oceanic slab.|CGGRobertson|http://www.datapages.com/gis-map-publishing-program/gis-open-files/global-framework/files/Tellus_Sedimentary_Basins.pdf|Workbook Published/BasinType.1.0.0.xlsx; commit SHA 4ea3d9e3.|2022-05-04T16:39:22+02:00|
|RetroarcExtensionalOceanOcean|RetroarcExtensionalOceanOcean|Retro-arc Extensional (Ocean - Ocean)|Retroarc Extensional Ocean-Ocean|AliasNameType:ShortName:|StandardsOrganisation:PPDM:|Extensional basin occurring behind volcanic arc developed on overriding oceanic crust above subducting oceanic slab.|CGGRobertson|http://www.datapages.com/gis-map-publishing-program/gis-open-files/global-framework/files/Tellus_Sedimentary_Basins.pdf|Workbook Published/BasinType.1.0.0.xlsx; commit SHA 4ea3d9e3.|2022-05-04T16:39:22+02:00|
|RetroarcForelandOceanContinent|RetroarcForelandOceanContinent|Retro-arc Foreland (Ocean - Continent)|Retroarc Foreland Ocean-Continent|AliasNameType:ShortName:|StandardsOrganisation:PPDM:|Basin developed behind volcanic arc superimposed on continental crust that is being thrust over itself, loading and depressing the adjacent continental crust.|CGGRobertson|http://www.datapages.com/gis-map-publishing-program/gis-open-files/global-framework/files/Tellus_Sedimentary_Basins.pdf|Workbook Published/BasinType.1.0.0.xlsx; commit SHA 4ea3d9e3.|2022-05-04T16:39:22+02:00|
|RetroarcForelandOceanOcean|RetroarcForelandOceanOcean|Retro-arc Foreland (Ocean - Ocean)|Retroarc Foreland Ocean-Ocean|AliasNameType:ShortName:|StandardsOrganisation:PPDM:|Basin developed behind volcanic arc superimposed on oceanic crust that is being thrust over itself, loading and depressing the adjacent oceanic crust.|CGGRobertson|http://www.datapages.com/gis-map-publishing-program/gis-open-files/global-framework/files/Tellus_Sedimentary_Basins.pdf|Workbook Published/BasinType.1.0.0.xlsx; commit SHA 4ea3d9e3.|2022-05-04T16:39:22+02:00|
|RetroarcPostextensionalSagOceanContinentInversion|RetroarcPostextensionalSagOceanContinentInversion|Retro-arc Post-extensional Sag (Ocean - Continent) with Inversion|Retroarc Postextensional Sag Ocean-Continent Inversion|AliasNameType:ShortName:|StandardsOrganisation:PPDM:|Redeposition of retro-arc post-extensional sediments adjacent to uplift caused by reverse motion on earlier extension faults near ocean-continent margin.|CGGRobertson|http://www.datapages.com/gis-map-publishing-program/gis-open-files/global-framework/files/Tellus_Sedimentary_Basins.pdf|Workbook Published/BasinType.1.0.0.xlsx; commit SHA 4ea3d9e3.|2022-05-04T16:39:22+02:00|
|RetroarcPostextensionalSagOceanContinent|RetroarcPostextensionalSagOceanContinent|Retro-arc Post-extensional Sag (Ocean - Continent)|Retroarc Postextensional Sag Ocean-Continent|AliasNameType:ShortName:|StandardsOrganisation:PPDM:|Later thermal subsidence of extensional basin occurring behind arc developed on continental margin above subducting oceanic slab.|CGGRobertson|http://www.datapages.com/gis-map-publishing-program/gis-open-files/global-framework/files/Tellus_Sedimentary_Basins.pdf|Workbook Published/BasinType.1.0.0.xlsx; commit SHA 4ea3d9e3.|2022-05-04T16:39:22+02:00|
|RetroarcPostextensionalSagOceanOcean|RetroarcPostextensionalSagOceanOcean|Retro-arc Post-extensional Sag (Ocean - Ocean)|RetroarcPostextensional Sag Ocean-Ocean|AliasNameType:ShortName:|StandardsOrganisation:PPDM:|Later thermal subsidence of extensional basin occurring behind volcanic arc developed on overriding oceanic crust above subducting oceanic slab.|CGGRobertson|http://www.datapages.com/gis-map-publishing-program/gis-open-files/global-framework/files/Tellus_Sedimentary_Basins.pdf|Workbook Published/BasinType.1.0.0.xlsx; commit SHA 4ea3d9e3.|2022-05-04T16:39:22+02:00|
|Rift|Rift|Rift|Rift|AliasNameType:ShortName:|StandardsOrganisation:PPDM:|Typically a somewhat linear feature where continental crust has been pulled apart (extended).|CGGRobertson|http://www.datapages.com/gis-map-publishing-program/gis-open-files/global-framework/files/Tellus_Sedimentary_Basins.pdf|Workbook Published/BasinType.1.0.0.xlsx; commit SHA 4ea3d9e3.|2022-05-04T16:39:22+02:00|
|SynorogenicExtensionalContinentContinent|SynorogenicExtensionalContinentContinent|Syn-orogenic Extensional (Continent - Continent)|Synorogenic Extensional Continent-Continent|AliasNameType:ShortName:|StandardsOrganisation:PPDM:|Basin developed on extended top of mountainous collision massif developed in continent-continent collision zone.|CGGRobertson|http://www.datapages.com/gis-map-publishing-program/gis-open-files/global-framework/files/Tellus_Sedimentary_Basins.pdf|Workbook Published/BasinType.1.0.0.xlsx; commit SHA 4ea3d9e3.|2022-05-04T16:39:22+02:00|
|TrappedOceanicCrustalSagContinentContinent|TrappedOceanicCrustalSagContinentContinent|Trapped Oceanic Crustal Sag (Continent - Continent)|Trapped Oceanic Crustal Sag Continent-Continent|AliasNameType:ShortName:|StandardsOrganisation:PPDM:|Mechanical and thermal subsidence of (narrow) ocean basin trapped between two convergent continental masses.|CGGRobertson|http://www.datapages.com/gis-map-publishing-program/gis-open-files/global-framework/files/Tellus_Sedimentary_Basins.pdf|Workbook Published/BasinType.1.0.0.xlsx; commit SHA 4ea3d9e3.|2022-05-04T16:39:22+02:00|
|WrenchOceanContinent|WrenchOceanContinent|Wrench (Ocean - Continent)|Wrench Ocean-Continent|AliasNameType:ShortName:|StandardsOrganisation:PPDM:|Pull apart (strike-slip) basin formed at extensional (non-restraining) offset in strike slip fault system at margin between continental and oceanic crustal blocks.|CGGRobertson|http://www.datapages.com/gis-map-publishing-program/gis-open-files/global-framework/files/Tellus_Sedimentary_Basins.pdf|Workbook Published/BasinType.1.0.0.xlsx; commit SHA 4ea3d9e3.|2022-05-04T16:39:22+02:00|


 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# BasinType.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Referred to by | [AbstractGeoBasinContext.1.0.0](../abstract/AbstractGeoBasinContext.1.0.0.md) | GeoTypeID | one |  |
| Referred to by | [AbstractReferenceValueUpgrade.1.0.0](../abstract/AbstractReferenceValueUpgrade.1.0.0.md) | SupersededBy | one | Untyped relationship |
| Referred to by | [Basin.1.0.0](../master-data/Basin.1.0.0.md) | BasinTypeID | one |  |
| Referred to by | [ExternalReferenceValueMapping.1.0.0](ExternalReferenceValueMapping.1.0.0.md) | ReferenceValueID | one | Untyped relationship |
| Referred to by | [ExternalReferenceValueMapping.1.0.0](ExternalReferenceValueMapping.1.0.0.md) | ComplexMappings[].ReferenceValueID | many (as array) | Untyped relationship |
| Referred to by | [GenericImage.1.0.0](../work-product-component/GenericImage.1.0.0.md) | AssociatedObjectID | one | Untyped relationship |
| Referred to by | [GeoReferencedImage.1.0.0](../work-product-component/GeoReferencedImage.1.0.0.md) | AssociatedObjectID | one | Untyped relationship |
| Referred to by | [PersistedCollection.1.0.0](../work-product-component/PersistedCollection.1.0.0.md) | MemberIDs[] | many (as array) | Untyped relationship |
 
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