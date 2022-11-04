<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# PPFGCurveFamily 
The PPFG Curve Family reflects the 'Detailed' Geological Physical Quantity Measured - such Pore Pressure in Shale
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--PPFGCurveFamily:1.0.0`
* Schema status: PUBLISHED
* Governance Authorities: None
* Reference value type, governance model: LOCAL
* Link to &rarr; [Authoring Schema PPFGCurveFamily.1.0.0.json](../../Authoring/reference-data/PPFGCurveFamily.1.0.0.json)
* Link to &rarr; [Generated Schema PPFGCurveFamily.1.0.0.json](../../Generated/reference-data/PPFGCurveFamily.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource PPFGCurveFamily.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu//reference-data/PPFGCurveFamily.1.0.0.json)
* Link to &rarr; [Example Record PPFGCurveFamily.1.0.0.json](../../Examples/reference-data/PPFGCurveFamily.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# E-R Diagrams PPFGCurveFamily


## Outgoing Relationships for PPFGCurveFamily

![PPFGCurveFamily](../_diagrams/reference-data/PPFGCurveFamily.1.0.0.png)

 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## PPFGCurveFamily Referenced by other Entities

![PPFGCurveFamily](../_diagrams/reference-data/PPFGCurveFamily.1.0.0.ref.png)

 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## Legend

![Legend](../_diagrams/Legend.png)

 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# PPFGCurveFamily Properties

## 1. Table of PPFGCurveFamily System Properties (Version 1.0.0)
 
|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:reference-data\-\-PPFGCurveFamily:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--PPFGCurveFamily:3df78580-461e-5089-88fc-935a27188c17|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--PPFGCurveFamily:1.0.0|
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
 

## 2. Table of PPFGCurveFamily Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.0](../abstract/AbstractCommonResources.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## 3. Table of PPFGCurveFamily Data Properties, Section AbstractReferenceType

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
 

## 4. Table of PPFGCurveFamily Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# Reference Values for PPFGCurveFamily.1.0.0

* Status: Published
* Governance: LOCAL
* The table below shows all 97 values in the reference-values repository's manifest.


|`id` with prefix `namespace:reference-data--PPFGCurveFamily:`|Code|Name|NameAlias[].AliasName|Description|AttributionAuthority|Source|CommitDate|
|-----|-----|-----|-----|-----|-----|-----|-----|
|AchievableFractureGradient|AchievableFractureGradient|Achievable Fracture Gradient|FG ACHIV|PPFG Curve representing the physical quantity of an analysis from the type : Achievable Fracture Gradient|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|BreakoutWidthInDegreesAngle|BreakoutWidthInDegreesAngle|Breakout width, in degrees (angle)|BOAngle|PPFG Curve representing the physical quantity of an analysis from the type : Breakout width, in degrees (angle)|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|CorrectedTemperature|CorrectedTemperature|Corrected Temperature|TEMP C|PPFG Curve representing the physical quantity of an analysis from the type : Corrected Temperature|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|EffectiveStressGradient|EffectiveStressGradient|Effective Stress Gradient|ESG|PPFG Curve representing the physical quantity of an analysis from the type : Effective Stress Gradient|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|EffectiveStress|EffectiveStress|Effective Stress|ES|PPFG Curve representing the physical quantity of an analysis from the type : Effective Stress|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|FormationTemperature|FormationTemperature|Formation Temperature|FTEMP|PPFG Curve representing the physical quantity of an analysis from the type : Formation Temperature|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|FractureBreakdownGradient|FractureBreakdownGradient|Fracture Breakdown Gradient|FBPG|PPFG Curve representing the physical quantity of an analysis from the type : Fracture Breakdown Gradient|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|FractureBreakdownPressure|FractureBreakdownPressure|Fracture Breakdown Pressure|FBP|PPFG Curve representing the physical quantity of an analysis from the type : Fracture Breakdown Pressure|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|FractureClosureGradient|FractureClosureGradient|Fracture Closure Gradient|FCPG|PPFG Curve representing the physical quantity of an analysis from the type : Fracture Closure Gradient|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|FractureClosurePressure|FractureClosurePressure|Fracture Closure Pressure|FCP|PPFG Curve representing the physical quantity of an analysis from the type : Fracture Closure Pressure|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|FractureGradient|FractureGradient|Fracture Gradient|FG|PPFG Curve representing the physical quantity of an analysis from the type : Fracture Gradient|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|FractureInitiationPressureGradient|FractureInitiationPressureGradient|Fracture Initiation Pressure Gradient|FIPG|PPFG Curve representing the physical quantity of an analysis from the type : Fracture Initiation Pressure Gradient|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|FractureInitiationPressure|FractureInitiationPressure|Fracture Initiation Pressure|FIP|PPFG Curve representing the physical quantity of an analysis from the type : Fracture Initiation Pressure|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|FracturePressure|FracturePressure|Fracture Pressure|FP|PPFG Curve representing the physical quantity of an analysis from the type : Fracture Pressure|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|FracturePropagationPressureGradient|FracturePropagationPressureGradient|Fracture Propagation Pressure Gradient|FPPG|PPFG Curve representing the physical quantity of an analysis from the type : Fracture Propagation Pressure Gradient|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|FracturePropagationPressure|FracturePropagationPressure|Fracture Propagation Pressure|FPP|PPFG Curve representing the physical quantity of an analysis from the type : Fracture Propagation Pressure|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|FrictionAngleFailureCriteria|FrictionAngleFailureCriteria|Friction Angle (Failure Criteria)|FA|PPFG Curve representing the physical quantity of an analysis from the type : Friction Angle (Failure Criteria)|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|IntermediatePrincipleStressGradient|IntermediatePrincipleStressGradient|Intermediate Principle Stress Gradient|IPSG|PPFG Curve representing the physical quantity of an analysis from the type : Intermediate Principle Stress Gradient|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|IntermediatePrincipleStress|IntermediatePrincipleStress|Intermediate Principle Stress|IPS|PPFG Curve representing the physical quantity of an analysis from the type : Intermediate Principle Stress|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|LeastPrincipleStressGradient|LeastPrincipleStressGradient|Least Principle Stress Gradient|LPSG|PPFG Curve representing the physical quantity of an analysis from the type : Least Principle Stress Gradient|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|LeastPrincipleStress|LeastPrincipleStress|Least Principle Stress|LPS|PPFG Curve representing the physical quantity of an analysis from the type : Least Principle Stress|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|Margin|Margin|Margin|MRGN|PPFG Curve representing the physical quantity of an analysis from the type : Margin|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|MaxHorizontalStressGradient|MaxHorizontalStressGradient|Max Horizontal Stress Gradient|SHmaxG|PPFG Curve representing the physical quantity of an analysis from the type : Max Horizontal Stress Gradient|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|MaxHorizontalStress|MaxHorizontalStress|Max Horizontal Stress|SHmax|PPFG Curve representing the physical quantity of an analysis from the type : Max Horizontal Stress|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|MaximumHorizontalStressAzimuth|MaximumHorizontalStressAzimuth|Maximum Horizontal Stress Azimuth|SHAZ|PPFG Curve representing the physical quantity of an analysis from the type : Maximum Horizontal Stress Azimuth|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|MaximumPrincipleStressGradient|MaximumPrincipleStressGradient|Maximum Principle Stress Gradient|MPSG|PPFG Curve representing the physical quantity of an analysis from the type : Maximum Principle Stress Gradient|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|MaximumPrincipleStress|MaximumPrincipleStress|Maximum Principle Stress|MPS|PPFG Curve representing the physical quantity of an analysis from the type : Maximum Principle Stress|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|MeanEffectiveStressGradient|MeanEffectiveStressGradient|Mean Effective Stress Gradient|MESG|PPFG Curve representing the physical quantity of an analysis from the type : Mean Effective Stress Gradient|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|MeanEffectiveStress|MeanEffectiveStress|Mean Effective Stress|MES|PPFG Curve representing the physical quantity of an analysis from the type : Mean Effective Stress|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|MeanStressGradient|MeanStressGradient|Mean Stress Gradient|MSG|PPFG Curve representing the physical quantity of an analysis from the type : Mean Stress Gradient|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|MeanStress|MeanStress|Mean Stress|MS|PPFG Curve representing the physical quantity of an analysis from the type : Mean Stress|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|MeasuredDepth|MeasuredDepth|Measured Depth|MD|PPFG Curve representing the physical quantity of an analysis from the type : Measured Depth|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|MeasuredFormationPressureGradient|MeasuredFormationPressureGradient|Measured Formation Pressure Gradient|PPG MEAS|PPFG Curve representing the physical quantity of an analysis from the type : Measured Formation Pressure Gradient|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|MeasuredFormationPressure|MeasuredFormationPressure|Measured Formation Pressure|PP MEAS|PPFG Curve representing the physical quantity of an analysis from the type : Measured Formation Pressure|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|MinimumHorizontalStressGradient|MinimumHorizontalStressGradient|Minimum Horizontal Stress Gradient|ShminG|PPFG Curve representing the physical quantity of an analysis from the type : Minimum Horizontal Stress Gradient|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|MinimumHorizontalStress|MinimumHorizontalStress|Minimum Horizontal Stress|Shmin|PPFG Curve representing the physical quantity of an analysis from the type : Minimum Horizontal Stress|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|ModeledFractureGradient|ModeledFractureGradient|Modeled Fracture Gradient|FG BM|PPFG Curve representing the physical quantity of an analysis from the type : Modeled Fracture Gradient|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|MPDBackPressure|MPDBackPressure|MPD Back Pressure|MPD BP|PPFG Curve representing the physical quantity of an analysis from the type : MPD Back Pressure|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|NormalCompactionTrendlineCorrectedDrillingExponent|NormalCompactionTrendlineCorrectedDrillingExponent|Normal Compaction Trendline - Corrected Drilling Exponent|NCT DXC|PPFG Curve representing the physical quantity of an analysis from the type : Normal Compaction Trendline - Corrected Drilling Exponent|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|NormalCompactionTrendlineDensity|NormalCompactionTrendlineDensity|Normal Compaction Trendline - Density|NCT RHOB|PPFG Curve representing the physical quantity of an analysis from the type : Normal Compaction Trendline - Density|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|NormalCompactionTrendlineMechanicalSpecificEnergy|NormalCompactionTrendlineMechanicalSpecificEnergy|Normal Compaction Trendline - Mechanical Specific Energy|NCT MSE|PPFG Curve representing the physical quantity of an analysis from the type : Normal Compaction Trendline - Mechanical Specific Energy|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|NormalCompactionTrendlineResistivity|NormalCompactionTrendlineResistivity|Normal Compaction Trendline - Resistivity|NCT RES|PPFG Curve representing the physical quantity of an analysis from the type : Normal Compaction Trendline - Resistivity|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|NormalCompactionTrendlineSonic|NormalCompactionTrendlineSonic|Normal Compaction Trendline - Sonic|NCT DT|PPFG Curve representing the physical quantity of an analysis from the type : Normal Compaction Trendline - Sonic|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|NormalCompactionTrendlineTotalPorosity|NormalCompactionTrendlineTotalPorosity|Normal Compaction Trendline - Total Porosity|NCT PHIT|PPFG Curve representing the physical quantity of an analysis from the type : Normal Compaction Trendline - Total Porosity|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|NormalCompactionTrendline|NormalCompactionTrendline|Normal Compaction Trendline |NCT|PPFG Curve representing the physical quantity of an analysis from the type : Normal Compaction Trendline |OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|NormalEffectiveStressGradient|NormalEffectiveStressGradient|Normal Effective Stress Gradient|NESG|PPFG Curve representing the physical quantity of an analysis from the type : Normal Effective Stress Gradient|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|NormalEffectiveStress|NormalEffectiveStress|Normal Effective Stress|ESN|PPFG Curve representing the physical quantity of an analysis from the type : Normal Effective Stress|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|NormalHydrostaticPressureGradient|NormalHydrostaticPressureGradient|Normal Hydrostatic Pressure Gradient|PNORMG|PPFG Curve representing the physical quantity of an analysis from the type : Normal Hydrostatic Pressure Gradient|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|NormalHydrostaticPressure|NormalHydrostaticPressure|Normal Hydrostatic Pressure|PNORM|PPFG Curve representing the physical quantity of an analysis from the type : Normal Hydrostatic Pressure|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|OverburdenGradient|OverburdenGradient|Overburden Gradient|OBG|PPFG Curve representing the physical quantity of an analysis from the type : Overburden Gradient|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|OverburdenPressure|OverburdenPressure|Overburden Pressure|OB|PPFG Curve representing the physical quantity of an analysis from the type : Overburden Pressure|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|OverpressureGradient|OverpressureGradient|Overpressure Gradient|OPG|PPFG Curve representing the physical quantity of an analysis from the type : Overpressure Gradient|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|Overpressure|Overpressure|Overpressure|OP|PPFG Curve representing the physical quantity of an analysis from the type : Overpressure|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|PoreFracWindow|PoreFracWindow|Pore-Frac Window|PFW|PPFG Curve representing the physical quantity of an analysis from the type : Pore-Frac Window|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|PorePressureEstimatedFromConnectionGas|PorePressureEstimatedFromConnectionGas|Pore Pressure Estimated from Connection Gas |PP CG|PPFG Curve representing the physical quantity of an analysis from the type : Pore Pressure Estimated from Connection Gas |OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|PorePressureEstimatedFromDensity|PorePressureEstimatedFromDensity|Pore Pressure Estimated from Density|PP RHOB|PPFG Curve representing the physical quantity of an analysis from the type : Pore Pressure Estimated from Density|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|PorePressureEstimatedFromDrillGas|PorePressureEstimatedFromDrillGas|Pore Pressure Estimated from Drill Gas |PP DG|PPFG Curve representing the physical quantity of an analysis from the type : Pore Pressure Estimated from Drill Gas |OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|PorePressureEstimatedFromDrillingParameter|PorePressureEstimatedFromDrillingParameter|Pore Pressure Estimated from Drilling Parameter|PP DP|PPFG Curve representing the physical quantity of an analysis from the type : Pore Pressure Estimated from Drilling Parameter|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|PorePressureEstimatedFromLog|PorePressureEstimatedFromLog|Pore Pressure Estimated from Log|PP LOG|PPFG Curve representing the physical quantity of an analysis from the type : Pore Pressure Estimated from Log|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|PorePressureEstimatedFromResistivity|PorePressureEstimatedFromResistivity|Pore Pressure Estimated from Resistivity|PP RES|PPFG Curve representing the physical quantity of an analysis from the type : Pore Pressure Estimated from Resistivity|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|PorePressureEstimatedFromSeismicVelocity|PorePressureEstimatedFromSeismicVelocity|Pore Pressure Estimated from Seismic Velocity |PP VSEIS|PPFG Curve representing the physical quantity of an analysis from the type : Pore Pressure Estimated from Seismic Velocity |OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|PorePressureEstimatedFromSonic|PorePressureEstimatedFromSonic|Pore Pressure Estimated from Sonic|PP DT|PPFG Curve representing the physical quantity of an analysis from the type : Pore Pressure Estimated from Sonic|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|PorePressureEstimatedFromTotalPorosity|PorePressureEstimatedFromTotalPorosity|Pore Pressure Estimated from Total Porosity|PP PHIT|PPFG Curve representing the physical quantity of an analysis from the type : Pore Pressure Estimated from Total Porosity|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|PorePressureFromBasinModel|PorePressureFromBasinModel|Pore Pressure from Basin Model|PP BM|PPFG Curve representing the physical quantity of an analysis from the type : Pore Pressure from Basin Model|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|PorePressureFromCorrectedDrillingExponent|PorePressureFromCorrectedDrillingExponent|Pore Pressure from Corrected Drilling Exponent|PP DXC|PPFG Curve representing the physical quantity of an analysis from the type : Pore Pressure from Corrected Drilling Exponent|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|PorePressureFromMechanicalSpecificEnergy|PorePressureFromMechanicalSpecificEnergy|Pore Pressure from Mechanical Specific Energy|PP MSE|PPFG Curve representing the physical quantity of an analysis from the type : Pore Pressure from Mechanical Specific Energy|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|PorePressureGradientEstimatedFromConnectionGas|PorePressureGradientEstimatedFromConnectionGas|Pore Pressure Gradient Estimated from Connection Gas|PPG CG|PPFG Curve representing the physical quantity of an analysis from the type : Pore Pressure Gradient Estimated from Connection Gas|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|PorePressureGradientEstimatedFromDensity|PorePressureGradientEstimatedFromDensity|Pore Pressure Gradient Estimated from Density|PPG RHOB|PPFG Curve representing the physical quantity of an analysis from the type : Pore Pressure Gradient Estimated from Density|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|PorePressureGradientEstimatedFromDrillGas|PorePressureGradientEstimatedFromDrillGas|Pore Pressure Gradient Estimated from Drill Gas |PPG DG|PPFG Curve representing the physical quantity of an analysis from the type : Pore Pressure Gradient Estimated from Drill Gas |OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|PorePressureGradientEstimatedFromDrillingParameter|PorePressureGradientEstimatedFromDrillingParameter|Pore Pressure Gradient Estimated from Drilling Parameter|PPG DP|PPFG Curve representing the physical quantity of an analysis from the type : Pore Pressure Gradient Estimated from Drilling Parameter|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|PorePressureGradientEstimatedFromLog|PorePressureGradientEstimatedFromLog|Pore Pressure Gradient Estimated from Log|PPG EST|PPFG Curve representing the physical quantity of an analysis from the type : Pore Pressure Gradient Estimated from Log|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|PorePressureGradientEstimatedFromResistivity|PorePressureGradientEstimatedFromResistivity|Pore Pressure Gradient Estimated from Resistivity|PPG RES|PPFG Curve representing the physical quantity of an analysis from the type : Pore Pressure Gradient Estimated from Resistivity|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|PorePressureGradientEstimatedFromSeismicVelocity|PorePressureGradientEstimatedFromSeismicVelocity|Pore Pressure Gradient Estimated from Seismic Velocity |PPG VSEIS|PPFG Curve representing the physical quantity of an analysis from the type : Pore Pressure Gradient Estimated from Seismic Velocity |OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|PorePressureGradientEstimatedFromSonic|PorePressureGradientEstimatedFromSonic|Pore Pressure Gradient Estimated from Sonic|PPG DT|PPFG Curve representing the physical quantity of an analysis from the type : Pore Pressure Gradient Estimated from Sonic|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|PorePressureGradientEstimatedFromTotalPorosity|PorePressureGradientEstimatedFromTotalPorosity|Pore Pressure Gradient Estimated from Total Porosity|PPG PHIT|PPFG Curve representing the physical quantity of an analysis from the type : Pore Pressure Gradient Estimated from Total Porosity|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|PorePressureGradientFromBasinModel|PorePressureGradientFromBasinModel|Pore Pressure Gradient from Basin Model|PPG BM|PPFG Curve representing the physical quantity of an analysis from the type : Pore Pressure Gradient from Basin Model|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|PorePressureGradientFromCorrectedDrillingExponent|PorePressureGradientFromCorrectedDrillingExponent|Pore Pressure Gradient from Corrected Drilling Exponent|PPG DxC|PPFG Curve representing the physical quantity of an analysis from the type : Pore Pressure Gradient from Corrected Drilling Exponent|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|PorePressureGradientFromMechanicalSpecificEnergy|PorePressureGradientFromMechanicalSpecificEnergy|Pore Pressure Gradient from Mechanical Specific Energy|PPG MSE|PPFG Curve representing the physical quantity of an analysis from the type : Pore Pressure Gradient from Mechanical Specific Energy|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|PorePressureGradient|PorePressureGradient|Pore Pressure Gradient|PPG|PPFG Curve representing the physical quantity of an analysis from the type : Pore Pressure Gradient|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|PorePressure|PorePressure|Pore  Pressure|PP|PPFG Curve representing the physical quantity of an analysis from the type : Pore  Pressure|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|SafeDrillingMargin|SafeDrillingMargin|Safe Drilling Margin|SDM|PPFG Curve representing the physical quantity of an analysis from the type : Safe Drilling Margin|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|SedimentationRate|SedimentationRate|Sedimentation Rate|SEDRT|PPFG Curve representing the physical quantity of an analysis from the type : Sedimentation Rate|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|ShearFailurePressureCollapsePressure|ShearFailurePressureCollapsePressure|Shear Failure Pressure (Collapse Pressure)|SFP|PPFG Curve representing the physical quantity of an analysis from the type : Shear Failure Pressure (Collapse Pressure)|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|ShearFailurePressureGradientCollapsePressureGradient|ShearFailurePressureGradientCollapsePressureGradient|Shear Failure Pressure Gradient (Collapse Pressure Gradient)|SFPG|PPFG Curve representing the physical quantity of an analysis from the type : Shear Failure Pressure Gradient (Collapse Pressure Gradient)|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|StrengthenedFractureGradient|StrengthenedFractureGradient|Strengthened Fracture Gradient|FG STREN|PPFG Curve representing the physical quantity of an analysis from the type : Strengthened Fracture Gradient|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|StructurallyAdjustedPorePressureGradient|StructurallyAdjustedPorePressureGradient|Structurally Adjusted Pore Pressure Gradient|PPG ZADJ|PPFG Curve representing the physical quantity of an analysis from the type : Structurally Adjusted Pore Pressure Gradient|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|StructurallyAdjustedPorePressure|StructurallyAdjustedPorePressure|Structurally Adjusted Pore Pressure|PP ZADJ|PPFG Curve representing the physical quantity of an analysis from the type : Structurally Adjusted Pore Pressure|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|SubnormalPressure|SubnormalPressure|Subnormal Pressure|PSNORM|PPFG Curve representing the physical quantity of an analysis from the type : Subnormal Pressure|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|TemperatureAnnular|TemperatureAnnular|Temperature Annular |TEMP A|PPFG Curve representing the physical quantity of an analysis from the type : Temperature Annular |OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|TemperatureBHA|TemperatureBHA|Temperature BHA |TEMP BHA|PPFG Curve representing the physical quantity of an analysis from the type : Temperature BHA |OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|TrueVerticalDepth|TrueVerticalDepth|True Vertical Depth|TVD|PPFG Curve representing the physical quantity of an analysis from the type : True Vertical Depth|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|TwoWayTime|TwoWayTime|Two Way Time|TWT|PPFG Curve representing the physical quantity of an analysis from the type : Two Way Time|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|UnconfinedCompressiveStrength|UnconfinedCompressiveStrength|Unconfined Compressive Strength    |UCS|PPFG Curve representing the physical quantity of an analysis from the type : Unconfined Compressive Strength    |OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|VerticalEffectiveStressGradient|VerticalEffectiveStressGradient|Vertical Effective Stress Gradient|VESG|PPFG Curve representing the physical quantity of an analysis from the type : Vertical Effective Stress Gradient|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|VerticalEffectiveStress|VerticalEffectiveStress|Vertical Effective Stress|VES|PPFG Curve representing the physical quantity of an analysis from the type : Vertical Effective Stress|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|VerticalStressGradient|VerticalStressGradient|Vertical Stress Gradient|SVG|PPFG Curve representing the physical quantity of an analysis from the type : Vertical Stress Gradient|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|
|VerticalStress|VerticalStress|Vertical Stress|SV|PPFG Curve representing the physical quantity of an analysis from the type : Vertical Stress|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|2021-03-16T11:23:02+01:00|


 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# PPFGCurveFamily.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Referred to by | [AbstractReferenceValueUpgrade.1.0.0](../abstract/AbstractReferenceValueUpgrade.1.0.0.md) | SupersededBy | one | Untyped relationship |
| Referred to by | [ExternalReferenceValueMapping.1.0.0](ExternalReferenceValueMapping.1.0.0.md) | ReferenceValueID | one | Untyped relationship |
| Referred to by | [ExternalReferenceValueMapping.1.0.0](ExternalReferenceValueMapping.1.0.0.md) | ComplexMappings[].ReferenceValueID | many (as array) | Untyped relationship |
| Referred to by | [GenericImage.1.0.0](../work-product-component/GenericImage.1.0.0.md) | AssociatedObjectID | one | Untyped relationship |
| Referred to by | [GeoReferencedImage.1.0.0](../work-product-component/GeoReferencedImage.1.0.0.md) | AssociatedObjectID | one | Untyped relationship |
| Referred to by | [PPFGDataset.1.0.0](../work-product-component/PPFGDataset.1.0.0.md) | Curves[].CurveFamilyID | many (as array) |  |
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