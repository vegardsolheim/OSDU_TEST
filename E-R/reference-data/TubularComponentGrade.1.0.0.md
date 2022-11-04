<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# TubularComponentGrade 
Id of tubing grade - eg. the tensile strength of the tubing material. A system of classifying the material specifications for steel alloys used in the manufacture of tubing.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--TubularComponentGrade:1.0.0`
* Schema status: PUBLISHED
* Governance Authorities: None
* Reference value type, governance model: LOCAL
* Link to &rarr; [Authoring Schema TubularComponentGrade.1.0.0.json](../../Authoring/reference-data/TubularComponentGrade.1.0.0.json)
* Link to &rarr; [Generated Schema TubularComponentGrade.1.0.0.json](../../Generated/reference-data/TubularComponentGrade.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource TubularComponentGrade.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu//reference-data/TubularComponentGrade.1.0.0.json)
* Link to &rarr; [Example Record TubularComponentGrade.1.0.0.json](../../Examples/reference-data/TubularComponentGrade.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# E-R Diagrams TubularComponentGrade


## Outgoing Relationships for TubularComponentGrade

![TubularComponentGrade](../_diagrams/reference-data/TubularComponentGrade.1.0.0.png)

 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## TubularComponentGrade Referenced by other Entities

![TubularComponentGrade](../_diagrams/reference-data/TubularComponentGrade.1.0.0.ref.png)

 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## Legend

![Legend](../_diagrams/Legend.png)

 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# TubularComponentGrade Properties

## 1. Table of TubularComponentGrade System Properties (Version 1.0.0)
 
|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:reference-data\-\-TubularComponentGrade:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--TubularComponentGrade:41332f27-d33d-5681-8744-69eaea5fb02f|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--TubularComponentGrade:1.0.0|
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
 

## 2. Table of TubularComponentGrade Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.0](../abstract/AbstractCommonResources.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## 3. Table of TubularComponentGrade Data Properties, Section AbstractReferenceType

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
 

## 4. Table of TubularComponentGrade Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# Reference Values for TubularComponentGrade.1.0.0

* Status: Published
* Governance: LOCAL
* The table below **is truncated** and shows only 100 of total 127 values in the reference-values repository's manifest.


|`id` with prefix `namespace:reference-data--TubularComponentGrade:`|Code|Name|NameAlias[].AliasName|NameAlias[].DefinitionOrganisationID|Description|Source|CommitDate|
|-----|-----|-----|-----|-----|-----|-----|-----|
|1340Gr55|1340Gr55|1340 Gr55|AISI/ ASTM  A29|StandardsOrganisation:ASTM:|&#x27;1340 Gr55&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|13Cr1Ni110|13Cr1Ni110|13Cr1Ni-110|ISO 13680|StandardsOrganisation:ISO:|&#x27;13Cr1Ni-110&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|13Cr1Ni80|13Cr1Ni80|13Cr1Ni-80|ISO 13680|StandardsOrganisation:ISO:|&#x27;13Cr1Ni-80&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|13Cr1Ni95|13Cr1Ni95|13Cr1Ni-95|ISO 13680|StandardsOrganisation:ISO:|&#x27;13Cr1Ni-95&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|13CrGr80S42000|13CrGr80S42000|13Cr Gr80 S42000|ISO 13680 Custom|StandardsOrganisation:ISO:|&#x27;13Cr Gr80 S42000&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|13CrGr85S42000|13CrGr85S42000|13Cr Gr85 S42000|ISO 13680 Custom|StandardsOrganisation:ISO:|&#x27;13Cr Gr85 S42000&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|13CrGr95S42000|13CrGr95S42000|13Cr Gr95 S42000|ISO 13680 Custom|StandardsOrganisation:ISO:|&#x27;13Cr Gr95 S42000&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|1515LCGr100|1515LCGr100|15-15LC Gr100|API 7 (Non-Mag SS) Custom|StandardsOrganisation:API:|&#x27;15-15LC Gr100&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|4145Gr100|4145Gr100|4145 Gr100|AISI/ ASTM  A29|StandardsOrganisation:ASTM:|&#x27;4145 Gr100&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|4145Gr120|4145Gr120|4145 Gr120|AISI/ ASTM  A29|StandardsOrganisation:ASTM:|&#x27;4145 Gr120&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|Alloy25Gr100|Alloy25Gr100|Alloy 25 Gr100|API 7 (Non-Mag BeCu) Custom|StandardsOrganisation:API:|&#x27;Alloy 25 Gr100&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|Alloy25Gr110|Alloy25Gr110|Alloy 25 Gr110|API 7 (Non-Mag BeCu) Custom|StandardsOrganisation:API:|&#x27;Alloy 25 Gr110&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|ASTMA106GrB|ASTMA106GrB|ASTM A106 GrB|ASTM A106|StandardsOrganisation:ASTM:|&#x27;ASTM A106 GrB&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|C100|C100|C100|ISO 11960, <br>API 5CT Custom|StandardsOrganisation:ISO:, <br>StandardsOrganisation:API:|&#x27;C100&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|C105|C105|C105|ISO 11960, <br>API 5CT Custom|StandardsOrganisation:ISO:, <br>StandardsOrganisation:API:|&#x27;C105&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|C110|C110|C110|ISO 11960, <br>API 5CT|StandardsOrganisation:ISO:, <br>StandardsOrganisation:API:|&#x27;C110&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|C75|C75|C75|ISO 11960, <br>API 5CT Custom|StandardsOrganisation:ISO:, <br>StandardsOrganisation:API:|&#x27;C75&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|C90|C90|C90|ISO 11960, <br>API 5CT|StandardsOrganisation:ISO:, <br>StandardsOrganisation:API:|&#x27;C90&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|C95|C95|C95|ISO 11960, <br>API 5CT|StandardsOrganisation:ISO:, <br>StandardsOrganisation:API:|&#x27;C95&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|CoilX56C|CoilX56C|Coil X56C|API 5CP|StandardsOrganisation:API:|&#x27;Coil X56C&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|CoilX60C|CoilX60C|Coil X60C|API 5CP|StandardsOrganisation:API:|&#x27;Coil X60C&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|CoilX65C|CoilX65C|Coil X65C|API 5CP|StandardsOrganisation:API:|&#x27;Coil X65C&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|CoilX70C|CoilX70C|Coil X70C|API 5CP|StandardsOrganisation:API:|&#x27;Coil X70C&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|CoilX80C|CoilX80C|Coil X80C|API 5CP|StandardsOrganisation:API:|&#x27;Coil X80C&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|CoilX90C|CoilX90C|Coil X90C|API 5CP|StandardsOrganisation:API:|&#x27;Coil X90C&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|CRA203511022Cr35Ni4Mo|CRA203511022Cr35Ni4Mo|CRA 2035-110 22Cr35Ni4Mo|ISO 13680|StandardsOrganisation:ISO:|&#x27;CRA 2035-110 22Cr35Ni4Mo&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|CRA203512522Cr35Ni4Mo|CRA203512522Cr35Ni4Mo|CRA 2035-125 22Cr35Ni4Mo|ISO 13680|StandardsOrganisation:ISO:|&#x27;CRA 2035-125 22Cr35Ni4Mo&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|CRA203514022Cr35Ni4Mo|CRA203514022Cr35Ni4Mo|CRA 2035-140 22Cr35Ni4Mo|ISO 13680|StandardsOrganisation:ISO:|&#x27;CRA 2035-140 22Cr35Ni4Mo&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|CRA253511025Cr32Ni3Mo|CRA253511025Cr32Ni3Mo|CRA 2535-110 25Cr32Ni3Mo|ISO 13680|StandardsOrganisation:ISO:|&#x27;CRA 2535-110 25Cr32Ni3Mo&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|CRA253512525Cr32Ni3Mo|CRA253512525Cr32Ni3Mo|CRA 2535-125 25Cr32Ni3Mo|ISO 13680|StandardsOrganisation:ISO:|&#x27;CRA 2535-125 25Cr32Ni3Mo&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|CRA255012525Cr50Ni6Mo|CRA255012525Cr50Ni6Mo|CRA 2550-125 25Cr50Ni6Mo|ISO 13680|StandardsOrganisation:ISO:|&#x27;CRA 2550-125 25Cr50Ni6Mo&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|CRA255013025Cr50Ni6Mo|CRA255013025Cr50Ni6Mo|CRA 2550-130 25Cr50Ni6Mo|ISO 13680|StandardsOrganisation:ISO:|&#x27;CRA 2550-130 25Cr50Ni6Mo&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|CRA255014025Cr50Ni6Mo|CRA255014025Cr50Ni6Mo|CRA 2550-140 25Cr50Ni6Mo|ISO 13680|StandardsOrganisation:ISO:|&#x27;CRA 2550-140 25Cr50Ni6Mo&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|CRA82512521Cr42Ni3Mo|CRA82512521Cr42Ni3Mo|CRA 825-125 21Cr42Ni3Mo|ISO 13680|StandardsOrganisation:ISO:|&#x27;CRA 825-125 21Cr42Ni3Mo&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|CRAAlloy2811027Cr31Ni4Mo|CRAAlloy2811027Cr31Ni4Mo|CRA Alloy 28-110 27Cr31Ni4Mo|ISO 13680|StandardsOrganisation:ISO:|&#x27;CRA Alloy 28-110 27Cr31Ni4Mo&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|CRAAlloy2812527Cr31Ni4Mo|CRAAlloy2812527Cr31Ni4Mo|CRA Alloy 28-125 27Cr31Ni4Mo|ISO 13680|StandardsOrganisation:ISO:|&#x27;CRA Alloy 28-125 27Cr31Ni4Mo&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|CRAC27612515Cr60Ni16Mo|CRAC27612515Cr60Ni16Mo|CRA C-276-125 15Cr60Ni16Mo|ISO 13680|StandardsOrganisation:ISO:|&#x27;CRA C-276-125 15Cr60Ni16Mo&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|CRAC27614015Cr60Ni16Mo|CRAC27614015Cr60Ni16Mo|CRA C-276-140 15Cr60Ni16Mo|ISO 13680|StandardsOrganisation:ISO:|&#x27;CRA C-276-140 15Cr60Ni16Mo&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|CRAG312522Cr50Ni7Mo|CRAG312522Cr50Ni7Mo|CRA G3-125 22Cr50Ni7Mo|ISO 13680|StandardsOrganisation:ISO:|&#x27;CRA G3-125 22Cr50Ni7Mo&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|CRAG314022Cr50Ni7Mo|CRAG314022Cr50Ni7Mo|CRA G3-140 22Cr50Ni7Mo|ISO 13680|StandardsOrganisation:ISO:|&#x27;CRA G3-140 22Cr50Ni7Mo&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|DrillCollars100|DrillCollars100|Drill Collars-100|API 7 (Steel)|StandardsOrganisation:API:|&#x27;Drill Collars-100&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|DrillCollars110|DrillCollars110|Drill Collars-110|API 7 (Steel)|StandardsOrganisation:API:|&#x27;Drill Collars-110&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|Dup22Cr5Ni3Mo110|Dup22Cr5Ni3Mo110|Dup22Cr5Ni3Mo-110|ISO 13680|StandardsOrganisation:ISO:|&#x27;Dup22Cr5Ni3Mo-110&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|Dup22Cr5Ni3Mo125|Dup22Cr5Ni3Mo125|Dup22Cr5Ni3Mo-125|ISO 13680|StandardsOrganisation:ISO:|&#x27;Dup22Cr5Ni3Mo-125&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|Dup22Cr5Ni3Mo140|Dup22Cr5Ni3Mo140|Dup22Cr5Ni3Mo-140|ISO 13680|StandardsOrganisation:ISO:|&#x27;Dup22Cr5Ni3Mo-140&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|Dup25Cr7Ni3Mo110|Dup25Cr7Ni3Mo110|Dup25Cr7Ni3Mo-110|ISO 13680|StandardsOrganisation:ISO:|&#x27;Dup25Cr7Ni3Mo-110&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|Dup25Cr7Ni3Mo125|Dup25Cr7Ni3Mo125|Dup25Cr7Ni3Mo-125|ISO 13680|StandardsOrganisation:ISO:|&#x27;Dup25Cr7Ni3Mo-125&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|Dup25Cr7Ni4Mo110|Dup25Cr7Ni4Mo110|Dup25Cr7Ni4Mo-110|ISO 13680|StandardsOrganisation:ISO:|&#x27;Dup25Cr7Ni4Mo-110&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|Dup25Cr7Ni4Mo125|Dup25Cr7Ni4Mo125|Dup25Cr7Ni4Mo-125|ISO 13680|StandardsOrganisation:ISO:|&#x27;Dup25Cr7Ni4Mo-125&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|Dup25Cr7Ni4Mo140|Dup25Cr7Ni4Mo140|Dup25Cr7Ni4Mo-140|ISO 13680|StandardsOrganisation:ISO:|&#x27;Dup25Cr7Ni4Mo-140&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|Dup26Cr6Ni3Mo110|Dup26Cr6Ni3Mo110|Dup26Cr6Ni3Mo-110|ISO 13680|StandardsOrganisation:ISO:|&#x27;Dup26Cr6Ni3Mo-110&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|Dup26Cr6Ni3Mo125|Dup26Cr6Ni3Mo125|Dup26Cr6Ni3Mo-125|ISO 13680|StandardsOrganisation:ISO:|&#x27;Dup26Cr6Ni3Mo-125&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|E75|E75|E-75|ISO 11961, <br>API 5D/7|StandardsOrganisation:ISO:, <br>StandardsOrganisation:API:|&#x27;E-75&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|G105|G105|G-105|ISO 11961, <br>API 5D/7|StandardsOrganisation:ISO:, <br>StandardsOrganisation:API:|&#x27;G-105&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|H40|H40|H40|ISO 11960, <br>API 5CT|StandardsOrganisation:ISO:, <br>StandardsOrganisation:API:|&#x27;H40&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|J55|J55|J55|ISO 11960, <br>API 5CT|StandardsOrganisation:ISO:, <br>StandardsOrganisation:API:|&#x27;J55&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|JFEHP113Cr110|JFEHP113Cr110|JFE HP1-13Cr-110|Super13Cr4Ni1Mo|StandardsOrganisation:Industry:|&#x27;JFE HP1-13Cr-110&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|JFEHP113Cr95|JFEHP113Cr95|JFE HP1-13Cr-95|Super13Cr4Ni1Mo|StandardsOrganisation:Industry:|&#x27;JFE HP1-13Cr-95&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|JFEHP213Cr110|JFEHP213Cr110|JFE HP2-13Cr-110|Super13Cr5Ni2Mo|StandardsOrganisation:Industry:|&#x27;JFE HP2-13Cr-110&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|JFEHP213Cr95|JFEHP213Cr95|JFE HP2-13Cr-95 |Super13Cr5Ni2Mo|StandardsOrganisation:Industry:|&#x27;JFE HP2-13Cr-95 &#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|K55|K55|K55|ISO 11960, <br>API 5CT|StandardsOrganisation:ISO:, <br>StandardsOrganisation:API:|&#x27;K55&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|L245|L245|L245|B, <br>ISO 3183, <br>API 5L|StandardsOrganisation:Industry:, <br>StandardsOrganisation:ISO:, <br>StandardsOrganisation:API:|&#x27;L245&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|L290|L290|L290|X42, <br>ISO 3183, <br>API 5L|StandardsOrganisation:Industry:, <br>StandardsOrganisation:ISO:, <br>StandardsOrganisation:API:|&#x27;L290&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|L360|L360|L360|X52 : ISO 3183, <br>API 5L|StandardsOrganisation:Industry:, <br>StandardsOrganisation:ISO:, <br>StandardsOrganisation:API:|&#x27;L360&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|L390|L390|L390|X56, <br>ISO 3183, <br>API 5L|StandardsOrganisation:Industry:, <br>StandardsOrganisation:ISO:, <br>StandardsOrganisation:API:|&#x27;L390&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|L415|L415|L415|X60, <br>ISO 3183, <br>API 5L|StandardsOrganisation:Industry:, <br>StandardsOrganisation:ISO:, <br>StandardsOrganisation:API:|&#x27;L415&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|L450|L450|L450|X65, <br>ISO 3183, <br>API 5L|StandardsOrganisation:Industry:, <br>StandardsOrganisation:ISO:, <br>StandardsOrganisation:API:|&#x27;L450&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|L485|L485|L485|X70, <br>X80, <br>ISO 3183, <br>API 5L|StandardsOrganisation:Industry:, <br>StandardsOrganisation:Industry:, <br>StandardsOrganisation:ISO:, <br>StandardsOrganisation:API:|&#x27;L485&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 0ba94b9d.|2021-09-23T09:56:50+02:00|
|L8013Cr|L8013Cr|L80 13Cr|ISO 11960, <br>API 5CT|StandardsOrganisation:ISO:, <br>StandardsOrganisation:API:|&#x27;L80 13Cr&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|L801Cr|L801Cr|L80 1Cr|ISO 11960, <br>API 5CT Custom|StandardsOrganisation:ISO:, <br>StandardsOrganisation:API:|&#x27;L80 1Cr&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|L809Cr|L809Cr|L80 9Cr|ISO 11960, <br>API 5CT|StandardsOrganisation:ISO:, <br>StandardsOrganisation:API:|&#x27;L80 9Cr&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|L80|L80|L80|ISO 11960, <br>API 5CT|StandardsOrganisation:ISO:, <br>StandardsOrganisation:API:|&#x27;L80&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|N80TypeQ|N80TypeQ|N80 Type Q|ISO 11960, <br>API 5CT|StandardsOrganisation:ISO:|&#x27;N80 Type Q&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|N80|N80|N80|ISO 11960, <br>API 5CT|StandardsOrganisation:ISO:, <br>StandardsOrganisation:API:|&#x27;N80&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|P105|P105|P105|ISO 11960, <br>API 5CT Custom|StandardsOrganisation:ISO:, <br>StandardsOrganisation:API:|&#x27;P105&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|P110|P110|P110|ISO 11960, <br>API 5CT|StandardsOrganisation:ISO:, <br>StandardsOrganisation:API:|&#x27;P110&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|Q125|Q125|Q125|ISO 11960, <br>API 5CT|StandardsOrganisation:ISO:, <br>StandardsOrganisation:API:|&#x27;Q125&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|R95|R95|R95|ISO 11960, <br>API 5CT|StandardsOrganisation:ISO:, <br>StandardsOrganisation:API:|&#x27;R95&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|S135|S135|S-135|ISO 11961, <br>API 5D/7|StandardsOrganisation:ISO:, <br>StandardsOrganisation:API:|&#x27;S-135&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|SM13CrM110|SM13CrM110|SM 13CrM-110 |Super13Cr5Ni1Mo|StandardsOrganisation:Industry:|&#x27;SM 13CrM-110 &#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|SM13CrS110|SM13CrS110|SM 13CrS-110 |Super13Cr5Ni2Mo|StandardsOrganisation:Industry:|&#x27;SM 13CrS-110 &#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|SM2242125|SM2242125|SM 2242-125 |CRA 825-125 21Cr42Ni3Mo|StandardsOrganisation:Industry:|&#x27;SM 2242-125 &#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|SM22Cr125|SM22Cr125|SM 22Cr-125 |Dup22Cr5Ni3Mo|StandardsOrganisation:Industry:|&#x27;SM 22Cr-125 &#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|SM2535110|SM2535110|SM 2535-110|2535-110 25Cr32Ni3Mo|StandardsOrganisation:Industry:|&#x27;SM 2535-110&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|SM2535125|SM2535125|SM 2535-125|CRA 2535-125 25Cr32Ni3Mo|StandardsOrganisation:Industry:|&#x27;SM 2535-125&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|SM25CrW125|SM25CrW125|SM 25CrW-125 |Dup25Cr7Ni4Mo|StandardsOrganisation:Industry:|&#x27;SM 25CrW-125 &#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|SM2731110|SM2731110|SM 2731-110|CRA Alloy 28-110 27Cr31Ni4Mo|StandardsOrganisation:Industry:|&#x27;SM 2731-110&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|Super13Cr4Ni1Mo110|Super13Cr4Ni1Mo110|Super13Cr4Ni1Mo-110|ISO 13680 Custom|StandardsOrganisation:ISO:|&#x27;Super13Cr4Ni1Mo-110&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|Super13Cr4Ni1Mo80|Super13Cr4Ni1Mo80|Super13Cr4Ni1Mo-80|ISO 13680 Custom|StandardsOrganisation:ISO:|&#x27;Super13Cr4Ni1Mo-80&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|Super13Cr4Ni1Mo95|Super13Cr4Ni1Mo95|Super13Cr4Ni1Mo-95|ISO 13680 Custom|StandardsOrganisation:ISO:|&#x27;Super13Cr4Ni1Mo-95&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|Super13Cr5Ni1Mo110|Super13Cr5Ni1Mo110|Super13Cr5Ni1Mo-110|ISO 13680 Custom|StandardsOrganisation:ISO:|&#x27;Super13Cr5Ni1Mo-110&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|Super13Cr5Ni1Mo80|Super13Cr5Ni1Mo80|Super13Cr5Ni1Mo-80|ISO 13680 Custom|StandardsOrganisation:ISO:|&#x27;Super13Cr5Ni1Mo-80&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|Super13Cr5Ni1Mo95|Super13Cr5Ni1Mo95|Super13Cr5Ni1Mo-95|ISO 13680 Custom|StandardsOrganisation:ISO:|&#x27;Super13Cr5Ni1Mo-95&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|Super13Cr5Ni2Mo110|Super13Cr5Ni2Mo110|Super13Cr5Ni2Mo-110|ISO 13680|StandardsOrganisation:ISO:|&#x27;Super13Cr5Ni2Mo-110&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|Super13Cr5Ni2Mo80|Super13Cr5Ni2Mo80|Super13Cr5Ni2Mo-80|ISO 13680|StandardsOrganisation:ISO:|&#x27;Super13Cr5Ni2Mo-80&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|Super13Cr5Ni2Mo90|Super13Cr5Ni2Mo90|Super13Cr5Ni2Mo-90|ISO 13680|StandardsOrganisation:ISO:|&#x27;Super13Cr5Ni2Mo-90&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|Super13Cr5Ni2Mo95|Super13Cr5Ni2Mo95|Super13Cr5Ni2Mo-95|ISO 13680|StandardsOrganisation:ISO:|&#x27;Super13Cr5Ni2Mo-95&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|Super13Cr5Ni3Mo125|Super13Cr5Ni3Mo125|Super13Cr5Ni3Mo-125|ISO 13680 Custom|StandardsOrganisation:ISO:|&#x27;Super13Cr5Ni3Mo-125&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|T95|T95|T95|ISO 11960, <br>API 5CT|StandardsOrganisation:ISO:, <br>StandardsOrganisation:API:|&#x27;T95&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|ToolJoint120|ToolJoint120|Tool Joint-120|ISO 11961, <br>API 5D/7|StandardsOrganisation:ISO:, <br>StandardsOrganisation:API:|&#x27;Tool Joint-120&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|
|X95|X95|X-95|ISO 11961, <br>API 5D/7|StandardsOrganisation:ISO:, <br>StandardsOrganisation:API:|&#x27;X-95&#x27; Required Grade for tubing Component - as defined from international industry members|Workbook Published/TubularComponentGrade.1.0.0.xlsx; commit SHA 633c18d7.|2021-04-12T20:33:02+02:00|

**_This reference value type contains more than 100 entries and is therefore truncated. See the reference-values repository for the complete list._**

 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# TubularComponentGrade.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Referred to by | [AbstractReferenceValueUpgrade.1.0.0](../abstract/AbstractReferenceValueUpgrade.1.0.0.md) | SupersededBy | one | Untyped relationship |
| Referred to by | [ExternalReferenceValueMapping.1.0.0](ExternalReferenceValueMapping.1.0.0.md) | ReferenceValueID | one | Untyped relationship |
| Referred to by | [ExternalReferenceValueMapping.1.0.0](ExternalReferenceValueMapping.1.0.0.md) | ComplexMappings[].ReferenceValueID | many (as array) | Untyped relationship |
| Referred to by | [GenericImage.1.0.0](../work-product-component/GenericImage.1.0.0.md) | AssociatedObjectID | one | Untyped relationship |
| Referred to by | [GeoReferencedImage.1.0.0](../work-product-component/GeoReferencedImage.1.0.0.md) | AssociatedObjectID | one | Untyped relationship |
| Referred to by | [PersistedCollection.1.0.0](../work-product-component/PersistedCollection.1.0.0.md) | MemberIDs[] | many (as array) | Untyped relationship |
| Referred to by | [TubularComponent.1.0.0](../work-product-component/TubularComponent.1.0.0.md) | TubularComponentTubingGradeID | one |  |
| Referred to by | [TubularComponent.1.1.0](../work-product-component/TubularComponent.1.1.0.md) | TubularComponentTubingGradeID | one |  |
 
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