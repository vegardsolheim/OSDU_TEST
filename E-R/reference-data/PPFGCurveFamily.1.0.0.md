<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# PPFGCurveFamily 
The PPFG Curve Family reflects the 'Detailed' Geological Physical Quantity Measured - such Pore Pressure in Shale
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--PPFGCurveFamily:1.0.0`
* Governance Authorities: None
* Reference value type, governance model: LOCAL
* Link to &rarr; [Authoring Schema PPFGCurveFamily.1.0.0.json](../../Authoring/reference-data/PPFGCurveFamily.1.0.0.json)
* Link to &rarr; [Generated Schema PPFGCurveFamily.1.0.0.json](../../Generated/reference-data/PPFGCurveFamily.1.0.0.json)
* Link to &rarr; [Example Record PPFGCurveFamily.1.0.0.json](../../Examples/reference-data/PPFGCurveFamily.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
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
|_ancestry_|_[AbstractLegalParentList.1.0.0](../abstract/AbstractLegalParentList.1.0.0.md)_|_object_|_optional_|_Parent List_|_The links to data, which constitute the inputs. Fragment Description: A list of entity IDs in the data ecosystem, which act as legal parents to the current entity. This structure is included by the SystemProperties "ancestry", which is part of all OSDU records. Not extensible._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|ancestry.parents[]|[AbstractLegalParentList.1.0.0](../abstract/AbstractLegalParentList.1.0.0.md)|string|optional|Parents|An array of none, one or many entity references in the data ecosystem, which identify the source of data in the legal sense. In contract to other relationships, the source record version is required. Example: the 'parents' will be queried when e.g. the subscription of source data services is terminated; access to the derivatives is also terminated.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.\:\%]+:[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|[]|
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
|_data.NameAlias[]_|_[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md) [AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)_|_object_|_optional_|_AbstractAliasNames_|_Alternative names, including historical, by which this entity instance is/has been known. Fragment Description: A list of alternative names for an object.  The preferred name is in a separate, scalar property.  It may or may not be repeated in the alias list, though a best practice is to include it if the list is present, but to omit the list if there are no other names.  Note that the abstract entity is an array so the $ref to it is a simple property reference._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_flattened_|_(Not derived)_|_(No natural key)_|_(No example)_|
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
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## 4. Table of PPFGCurveFamily Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# Reference Values for PPFGCurveFamily.1.0.0

* Status: Published
* Governance: LOCAL


|`id` with prefix `namespace:reference-data--PPFGCurveFamily:`|Name|NameAlias[].AliasName|Description|Code|AttributionAuthority|Source|
|-----|-----|-----|-----|-----|-----|-----|
|AchievableFractureGradient|Achievable Fracture Gradient|FG ACHIV|PPFG Curve representing the physical quantity of an analysis from the type : Achievable Fracture Gradient|AchievableFractureGradient|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|BreakoutWidthInDegreesAngle|Breakout width, in degrees (angle)|BOAngle|PPFG Curve representing the physical quantity of an analysis from the type : Breakout width, in degrees (angle)|BreakoutWidthInDegreesAngle|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|CorrectedTemperature|Corrected Temperature|TEMP C|PPFG Curve representing the physical quantity of an analysis from the type : Corrected Temperature|CorrectedTemperature|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|EffectiveStressGradient|Effective Stress Gradient|ESG|PPFG Curve representing the physical quantity of an analysis from the type : Effective Stress Gradient|EffectiveStressGradient|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|EffectiveStress|Effective Stress|ES|PPFG Curve representing the physical quantity of an analysis from the type : Effective Stress|EffectiveStress|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|FormationTemperature|Formation Temperature|FTEMP|PPFG Curve representing the physical quantity of an analysis from the type : Formation Temperature|FormationTemperature|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|FractureBreakdownGradient|Fracture Breakdown Gradient|FBPG|PPFG Curve representing the physical quantity of an analysis from the type : Fracture Breakdown Gradient|FractureBreakdownGradient|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|FractureBreakdownPressure|Fracture Breakdown Pressure|FBP|PPFG Curve representing the physical quantity of an analysis from the type : Fracture Breakdown Pressure|FractureBreakdownPressure|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|FractureClosureGradient|Fracture Closure Gradient|FCPG|PPFG Curve representing the physical quantity of an analysis from the type : Fracture Closure Gradient|FractureClosureGradient|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|FractureClosurePressure|Fracture Closure Pressure|FCP|PPFG Curve representing the physical quantity of an analysis from the type : Fracture Closure Pressure|FractureClosurePressure|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|FractureGradient|Fracture Gradient|FG|PPFG Curve representing the physical quantity of an analysis from the type : Fracture Gradient|FractureGradient|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|FractureInitiationPressureGradient|Fracture Initiation Pressure Gradient|FIPG|PPFG Curve representing the physical quantity of an analysis from the type : Fracture Initiation Pressure Gradient|FractureInitiationPressureGradient|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|FractureInitiationPressure|Fracture Initiation Pressure|FIP|PPFG Curve representing the physical quantity of an analysis from the type : Fracture Initiation Pressure|FractureInitiationPressure|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|FracturePressure|Fracture Pressure|FP|PPFG Curve representing the physical quantity of an analysis from the type : Fracture Pressure|FracturePressure|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|FracturePropagationPressureGradient|Fracture Propagation Pressure Gradient|FPPG|PPFG Curve representing the physical quantity of an analysis from the type : Fracture Propagation Pressure Gradient|FracturePropagationPressureGradient|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|FracturePropagationPressure|Fracture Propagation Pressure|FPP|PPFG Curve representing the physical quantity of an analysis from the type : Fracture Propagation Pressure|FracturePropagationPressure|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|FrictionAngleFailureCriteria|Friction Angle (Failure Criteria)|FA|PPFG Curve representing the physical quantity of an analysis from the type : Friction Angle (Failure Criteria)|FrictionAngleFailureCriteria|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|IntermediatePrincipleStressGradient|Intermediate Principle Stress Gradient|IPSG|PPFG Curve representing the physical quantity of an analysis from the type : Intermediate Principle Stress Gradient|IntermediatePrincipleStressGradient|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|IntermediatePrincipleStress|Intermediate Principle Stress|IPS|PPFG Curve representing the physical quantity of an analysis from the type : Intermediate Principle Stress|IntermediatePrincipleStress|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|LeastPrincipleStressGradient|Least Principle Stress Gradient|LPSG|PPFG Curve representing the physical quantity of an analysis from the type : Least Principle Stress Gradient|LeastPrincipleStressGradient|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|LeastPrincipleStress|Least Principle Stress|LPS|PPFG Curve representing the physical quantity of an analysis from the type : Least Principle Stress|LeastPrincipleStress|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|MPDBackPressure|MPD Back Pressure|MPD BP|PPFG Curve representing the physical quantity of an analysis from the type : MPD Back Pressure|MPDBackPressure|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|Margin|Margin|MRGN|PPFG Curve representing the physical quantity of an analysis from the type : Margin|Margin|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|MaxHorizontalStressGradient|Max Horizontal Stress Gradient|SHmaxG|PPFG Curve representing the physical quantity of an analysis from the type : Max Horizontal Stress Gradient|MaxHorizontalStressGradient|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|MaxHorizontalStress|Max Horizontal Stress|SHmax|PPFG Curve representing the physical quantity of an analysis from the type : Max Horizontal Stress|MaxHorizontalStress|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|MaximumHorizontalStressAzimuth|Maximum Horizontal Stress Azimuth|SHAZ|PPFG Curve representing the physical quantity of an analysis from the type : Maximum Horizontal Stress Azimuth|MaximumHorizontalStressAzimuth|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|MaximumPrincipleStressGradient|Maximum Principle Stress Gradient|MPSG|PPFG Curve representing the physical quantity of an analysis from the type : Maximum Principle Stress Gradient|MaximumPrincipleStressGradient|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|MaximumPrincipleStress|Maximum Principle Stress|MPS|PPFG Curve representing the physical quantity of an analysis from the type : Maximum Principle Stress|MaximumPrincipleStress|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|MeanEffectiveStressGradient|Mean Effective Stress Gradient|MESG|PPFG Curve representing the physical quantity of an analysis from the type : Mean Effective Stress Gradient|MeanEffectiveStressGradient|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|MeanEffectiveStress|Mean Effective Stress|MES|PPFG Curve representing the physical quantity of an analysis from the type : Mean Effective Stress|MeanEffectiveStress|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|MeanStressGradient|Mean Stress Gradient|MSG|PPFG Curve representing the physical quantity of an analysis from the type : Mean Stress Gradient|MeanStressGradient|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|MeanStress|Mean Stress|MS|PPFG Curve representing the physical quantity of an analysis from the type : Mean Stress|MeanStress|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|MeasuredDepth|Measured Depth|MD|PPFG Curve representing the physical quantity of an analysis from the type : Measured Depth|MeasuredDepth|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|MeasuredFormationPressureGradient|Measured Formation Pressure Gradient|PPG MEAS|PPFG Curve representing the physical quantity of an analysis from the type : Measured Formation Pressure Gradient|MeasuredFormationPressureGradient|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|MeasuredFormationPressure|Measured Formation Pressure|PP MEAS|PPFG Curve representing the physical quantity of an analysis from the type : Measured Formation Pressure|MeasuredFormationPressure|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|MinimumHorizontalStressGradient|Minimum Horizontal Stress Gradient|ShminG|PPFG Curve representing the physical quantity of an analysis from the type : Minimum Horizontal Stress Gradient|MinimumHorizontalStressGradient|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|MinimumHorizontalStress|Minimum Horizontal Stress|Shmin|PPFG Curve representing the physical quantity of an analysis from the type : Minimum Horizontal Stress|MinimumHorizontalStress|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|ModeledFractureGradient|Modeled Fracture Gradient|FG BM|PPFG Curve representing the physical quantity of an analysis from the type : Modeled Fracture Gradient|ModeledFractureGradient|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|NormalCompactionTrendlineCorrectedDrillingExponent|Normal Compaction Trendline - Corrected Drilling Exponent|NCT DXC|PPFG Curve representing the physical quantity of an analysis from the type : Normal Compaction Trendline - Corrected Drilling Exponent|NormalCompactionTrendlineCorrectedDrillingExponent|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|NormalCompactionTrendlineDensity|Normal Compaction Trendline - Density|NCT RHOB|PPFG Curve representing the physical quantity of an analysis from the type : Normal Compaction Trendline - Density|NormalCompactionTrendlineDensity|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|NormalCompactionTrendlineMechanicalSpecificEnergy|Normal Compaction Trendline - Mechanical Specific Energy|NCT MSE|PPFG Curve representing the physical quantity of an analysis from the type : Normal Compaction Trendline - Mechanical Specific Energy|NormalCompactionTrendlineMechanicalSpecificEnergy|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|NormalCompactionTrendlineResistivity|Normal Compaction Trendline - Resistivity|NCT RES|PPFG Curve representing the physical quantity of an analysis from the type : Normal Compaction Trendline - Resistivity|NormalCompactionTrendlineResistivity|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|NormalCompactionTrendlineSonic|Normal Compaction Trendline - Sonic|NCT DT|PPFG Curve representing the physical quantity of an analysis from the type : Normal Compaction Trendline - Sonic|NormalCompactionTrendlineSonic|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|NormalCompactionTrendlineTotalPorosity|Normal Compaction Trendline - Total Porosity|NCT PHIT|PPFG Curve representing the physical quantity of an analysis from the type : Normal Compaction Trendline - Total Porosity|NormalCompactionTrendlineTotalPorosity|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|NormalCompactionTrendline|Normal Compaction Trendline |NCT|PPFG Curve representing the physical quantity of an analysis from the type : Normal Compaction Trendline |NormalCompactionTrendline|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|NormalEffectiveStressGradient|Normal Effective Stress Gradient|NESG|PPFG Curve representing the physical quantity of an analysis from the type : Normal Effective Stress Gradient|NormalEffectiveStressGradient|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|NormalEffectiveStress|Normal Effective Stress|ESN|PPFG Curve representing the physical quantity of an analysis from the type : Normal Effective Stress|NormalEffectiveStress|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|NormalHydrostaticPressureGradient|Normal Hydrostatic Pressure Gradient|PNORMG|PPFG Curve representing the physical quantity of an analysis from the type : Normal Hydrostatic Pressure Gradient|NormalHydrostaticPressureGradient|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|NormalHydrostaticPressure|Normal Hydrostatic Pressure|PNORM|PPFG Curve representing the physical quantity of an analysis from the type : Normal Hydrostatic Pressure|NormalHydrostaticPressure|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|OverburdenGradient|Overburden Gradient|OBG|PPFG Curve representing the physical quantity of an analysis from the type : Overburden Gradient|OverburdenGradient|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|OverburdenPressure|Overburden Pressure|OB|PPFG Curve representing the physical quantity of an analysis from the type : Overburden Pressure|OverburdenPressure|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|OverpressureGradient|Overpressure Gradient|OPG|PPFG Curve representing the physical quantity of an analysis from the type : Overpressure Gradient|OverpressureGradient|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|Overpressure|Overpressure|OP|PPFG Curve representing the physical quantity of an analysis from the type : Overpressure|Overpressure|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|PoreFracWindow|Pore-Frac Window|PFW|PPFG Curve representing the physical quantity of an analysis from the type : Pore-Frac Window|PoreFracWindow|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|PorePressureEstimatedFromConnectionGas|Pore Pressure Estimated from Connection Gas |PP CG|PPFG Curve representing the physical quantity of an analysis from the type : Pore Pressure Estimated from Connection Gas |PorePressureEstimatedFromConnectionGas|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|PorePressureEstimatedFromDensity|Pore Pressure Estimated from Density|PP RHOB|PPFG Curve representing the physical quantity of an analysis from the type : Pore Pressure Estimated from Density|PorePressureEstimatedFromDensity|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|PorePressureEstimatedFromDrillGas|Pore Pressure Estimated from Drill Gas |PP DG|PPFG Curve representing the physical quantity of an analysis from the type : Pore Pressure Estimated from Drill Gas |PorePressureEstimatedFromDrillGas|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|PorePressureEstimatedFromDrillingParameter|Pore Pressure Estimated from Drilling Parameter|PP DP|PPFG Curve representing the physical quantity of an analysis from the type : Pore Pressure Estimated from Drilling Parameter|PorePressureEstimatedFromDrillingParameter|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|PorePressureEstimatedFromLog|Pore Pressure Estimated from Log|PP LOG|PPFG Curve representing the physical quantity of an analysis from the type : Pore Pressure Estimated from Log|PorePressureEstimatedFromLog|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|PorePressureEstimatedFromResistivity|Pore Pressure Estimated from Resistivity|PP RES|PPFG Curve representing the physical quantity of an analysis from the type : Pore Pressure Estimated from Resistivity|PorePressureEstimatedFromResistivity|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|PorePressureEstimatedFromSeismicVelocity|Pore Pressure Estimated from Seismic Velocity |PP VSEIS|PPFG Curve representing the physical quantity of an analysis from the type : Pore Pressure Estimated from Seismic Velocity |PorePressureEstimatedFromSeismicVelocity|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|PorePressureEstimatedFromSonic|Pore Pressure Estimated from Sonic|PP DT|PPFG Curve representing the physical quantity of an analysis from the type : Pore Pressure Estimated from Sonic|PorePressureEstimatedFromSonic|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|PorePressureEstimatedFromTotalPorosity|Pore Pressure Estimated from Total Porosity|PP PHIT|PPFG Curve representing the physical quantity of an analysis from the type : Pore Pressure Estimated from Total Porosity|PorePressureEstimatedFromTotalPorosity|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|PorePressureFromBasinModel|Pore Pressure from Basin Model|PP BM|PPFG Curve representing the physical quantity of an analysis from the type : Pore Pressure from Basin Model|PorePressureFromBasinModel|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|PorePressureFromCorrectedDrillingExponent|Pore Pressure from Corrected Drilling Exponent|PP DXC|PPFG Curve representing the physical quantity of an analysis from the type : Pore Pressure from Corrected Drilling Exponent|PorePressureFromCorrectedDrillingExponent|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|PorePressureFromMechanicalSpecificEnergy|Pore Pressure from Mechanical Specific Energy|PP MSE|PPFG Curve representing the physical quantity of an analysis from the type : Pore Pressure from Mechanical Specific Energy|PorePressureFromMechanicalSpecificEnergy|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|PorePressureGradientEstimatedFromConnectionGas|Pore Pressure Gradient Estimated from Connection Gas|PPG CG|PPFG Curve representing the physical quantity of an analysis from the type : Pore Pressure Gradient Estimated from Connection Gas|PorePressureGradientEstimatedFromConnectionGas|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|PorePressureGradientEstimatedFromDensity|Pore Pressure Gradient Estimated from Density|PPG RHOB|PPFG Curve representing the physical quantity of an analysis from the type : Pore Pressure Gradient Estimated from Density|PorePressureGradientEstimatedFromDensity|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|PorePressureGradientEstimatedFromDrillGas|Pore Pressure Gradient Estimated from Drill Gas |PPG DG|PPFG Curve representing the physical quantity of an analysis from the type : Pore Pressure Gradient Estimated from Drill Gas |PorePressureGradientEstimatedFromDrillGas|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|PorePressureGradientEstimatedFromDrillingParameter|Pore Pressure Gradient Estimated from Drilling Parameter|PPG DP|PPFG Curve representing the physical quantity of an analysis from the type : Pore Pressure Gradient Estimated from Drilling Parameter|PorePressureGradientEstimatedFromDrillingParameter|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|PorePressureGradientEstimatedFromLog|Pore Pressure Gradient Estimated from Log|PPG EST|PPFG Curve representing the physical quantity of an analysis from the type : Pore Pressure Gradient Estimated from Log|PorePressureGradientEstimatedFromLog|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|PorePressureGradientEstimatedFromResistivity|Pore Pressure Gradient Estimated from Resistivity|PPG RES|PPFG Curve representing the physical quantity of an analysis from the type : Pore Pressure Gradient Estimated from Resistivity|PorePressureGradientEstimatedFromResistivity|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|PorePressureGradientEstimatedFromSeismicVelocity|Pore Pressure Gradient Estimated from Seismic Velocity |PPG VSEIS|PPFG Curve representing the physical quantity of an analysis from the type : Pore Pressure Gradient Estimated from Seismic Velocity |PorePressureGradientEstimatedFromSeismicVelocity|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|PorePressureGradientEstimatedFromSonic|Pore Pressure Gradient Estimated from Sonic|PPG DT|PPFG Curve representing the physical quantity of an analysis from the type : Pore Pressure Gradient Estimated from Sonic|PorePressureGradientEstimatedFromSonic|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|PorePressureGradientEstimatedFromTotalPorosity|Pore Pressure Gradient Estimated from Total Porosity|PPG PHIT|PPFG Curve representing the physical quantity of an analysis from the type : Pore Pressure Gradient Estimated from Total Porosity|PorePressureGradientEstimatedFromTotalPorosity|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|PorePressureGradientFromBasinModel|Pore Pressure Gradient from Basin Model|PPG BM|PPFG Curve representing the physical quantity of an analysis from the type : Pore Pressure Gradient from Basin Model|PorePressureGradientFromBasinModel|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|PorePressureGradientFromCorrectedDrillingExponent|Pore Pressure Gradient from Corrected Drilling Exponent|PPG DxC|PPFG Curve representing the physical quantity of an analysis from the type : Pore Pressure Gradient from Corrected Drilling Exponent|PorePressureGradientFromCorrectedDrillingExponent|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|PorePressureGradientFromMechanicalSpecificEnergy|Pore Pressure Gradient from Mechanical Specific Energy|PPG MSE|PPFG Curve representing the physical quantity of an analysis from the type : Pore Pressure Gradient from Mechanical Specific Energy|PorePressureGradientFromMechanicalSpecificEnergy|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|PorePressureGradient|Pore Pressure Gradient|PPG|PPFG Curve representing the physical quantity of an analysis from the type : Pore Pressure Gradient|PorePressureGradient|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|PorePressure|Pore  Pressure|PP|PPFG Curve representing the physical quantity of an analysis from the type : Pore  Pressure|PorePressure|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|SafeDrillingMargin|Safe Drilling Margin|SDM|PPFG Curve representing the physical quantity of an analysis from the type : Safe Drilling Margin|SafeDrillingMargin|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|SedimentationRate|Sedimentation Rate|SEDRT|PPFG Curve representing the physical quantity of an analysis from the type : Sedimentation Rate|SedimentationRate|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|ShearFailurePressureCollapsePressure|Shear Failure Pressure (Collapse Pressure)|SFP|PPFG Curve representing the physical quantity of an analysis from the type : Shear Failure Pressure (Collapse Pressure)|ShearFailurePressureCollapsePressure|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|ShearFailurePressureGradientCollapsePressureGradient|Shear Failure Pressure Gradient (Collapse Pressure Gradient)|SFPG|PPFG Curve representing the physical quantity of an analysis from the type : Shear Failure Pressure Gradient (Collapse Pressure Gradient)|ShearFailurePressureGradientCollapsePressureGradient|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|StrengthenedFractureGradient|Strengthened Fracture Gradient|FG STREN|PPFG Curve representing the physical quantity of an analysis from the type : Strengthened Fracture Gradient|StrengthenedFractureGradient|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|StructurallyAdjustedPorePressureGradient|Structurally Adjusted Pore Pressure Gradient|PPG ZADJ|PPFG Curve representing the physical quantity of an analysis from the type : Structurally Adjusted Pore Pressure Gradient|StructurallyAdjustedPorePressureGradient|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|StructurallyAdjustedPorePressure|Structurally Adjusted Pore Pressure|PP ZADJ|PPFG Curve representing the physical quantity of an analysis from the type : Structurally Adjusted Pore Pressure|StructurallyAdjustedPorePressure|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|SubnormalPressure|Subnormal Pressure|PSNORM|PPFG Curve representing the physical quantity of an analysis from the type : Subnormal Pressure|SubnormalPressure|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|TemperatureAnnular|Temperature Annular |TEMP A|PPFG Curve representing the physical quantity of an analysis from the type : Temperature Annular |TemperatureAnnular|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|TemperatureBHA|Temperature BHA |TEMP BHA|PPFG Curve representing the physical quantity of an analysis from the type : Temperature BHA |TemperatureBHA|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|TrueVerticalDepth|True Vertical Depth|TVD|PPFG Curve representing the physical quantity of an analysis from the type : True Vertical Depth|TrueVerticalDepth|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|TwoWayTime|Two Way Time|TWT|PPFG Curve representing the physical quantity of an analysis from the type : Two Way Time|TwoWayTime|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|UnconfinedCompressiveStrength|Unconfined Compressive Strength    |UCS|PPFG Curve representing the physical quantity of an analysis from the type : Unconfined Compressive Strength    |UnconfinedCompressiveStrength|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|VerticalEffectiveStressGradient|Vertical Effective Stress Gradient|VESG|PPFG Curve representing the physical quantity of an analysis from the type : Vertical Effective Stress Gradient|VerticalEffectiveStressGradient|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|VerticalEffectiveStress|Vertical Effective Stress|VES|PPFG Curve representing the physical quantity of an analysis from the type : Vertical Effective Stress|VerticalEffectiveStress|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|VerticalStressGradient|Vertical Stress Gradient|SVG|PPFG Curve representing the physical quantity of an analysis from the type : Vertical Stress Gradient|VerticalStressGradient|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|
|VerticalStress|Vertical Stress|SV|PPFG Curve representing the physical quantity of an analysis from the type : Vertical Stress|VerticalStress|OSDU|Workbook Published/PPFGCurveFamily.1.0.0.xlsx; commit SHA c1d72417.|


 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# PPFGCurveFamily.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|
|-----|-----|-----|-----|
| Referred to by | [GenericImage.1.0.0](../work-product-component/GenericImage.1.0.0.md) | AssociatedObjectID | one |
| Referred to by | [GeoReferencedImage.1.0.0](../work-product-component/GeoReferencedImage.1.0.0.md) | AssociatedObjectID | one |
| Referred to by | [PPFGDataset.1.0.0](../work-product-component/PPFGDataset.1.0.0.md) | Curves[].CurveFamilyID | many (as array) |
| Referred to by | [PersistedCollection.1.0.0](../work-product-component/PersistedCollection.1.0.0.md) | MemberIDs[] | many (as array) |
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
 
# E-R Diagram PPFGCurveFamily
 
![PPFGCurveFamily.1.0.0](../_diagrams/reference-data/PPFGCurveFamily.1.0.0.png)
 
 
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
_**Copyright 2021, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._