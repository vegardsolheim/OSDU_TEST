<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# RiskSubCategory [Status: Accepted]
Proposed reference values: gas kick, shallow water influx, other influx or kicks, loss circulation, poor hole cleaning, good hole cleaning at high ROP, high mud weight, special additives needed, gumbo problems, high ECD - rheology related, excessive circulation, performing a kill, mud weight change, excessive pipe cement scaling, pit gain or loss, mud stability problems, shallow gas flow, twist off, stuck pipe, wireline stuck in hole, stick and slip, vibration - axial, vibration - torsional, vibration - transverse, vibration unknown or rough drilling, uneven wear of BHA, uneven wear of drillstring, excessive torque, excessive drag, reaming greater than 2 hours, washouts, tight hole or overPull, failed inspections or fatigue wear, mechanical, drilling greater than 1000 feet/day, drilling greater than 2000 feet/day, drilling less than 20 feet/day, trips greater than 24 hours, excessive time for BHA makeup, waiting on decisions, waiting on weather, waiting on tools, sloughing or packoffs, ballooning, fracture problems, unstable zones, formation integrity test, leak-off test, tectonics, pore pressure, breakouts, bed parallel, wellbore stability, excessive doglegs, sidetrack, BHA change for directional, wrong total flow area, well collision - actual, well collision - technical, geosteering, abnormal tendency changes, resurveying, in-field referencing (IFR) actions, bit or BHA performance, drilling optimization, bit balling, lost cones or broken cutters, excessive bit wear or gauge, low rate of bit penetration, high rate of bit penetration, downhole tool, surface system, motor or rotary steerable system failure, topdrive failure, hoisting equipment failure, circulating equipment failure, electrical system failure, blow out preventer events, surface instrumentation problems, rig communications, completion equipment failure, miscellaneous rig equipment, tool or equipment failure, squeeze jobs, casing surge losses, stuck casing or completion, shoe failures, early cement setup, casing collapse, milling, excessive casing wear or cuttings, excessive formation damage or skin, casing rotation or reciprocation required, broaching, completion or casing, stratigraphy, fishing, junk in hole, delay due to political unrest, rig move, gas hydrates, pending analysis, riser disconnect, other, personnel, environmental, automotive, asset, information, time, HSE
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--RiskSubCategory:1.0.0`
* Governance Authorities: osdu
* Reference value type, governance model: FIXED
* Link to &rarr; [Proposal workbook RiskSubCategory.1.0.0.xlsx](../../Proposals/reference-data/RiskSubCategory.1.0.0.xlsx)
* Link to &rarr; [Authoring Schema RiskSubCategory.1.0.0.json](../../Authoring/reference-data/RiskSubCategory.1.0.0.json)
* Link to &rarr; [Generated Schema RiskSubCategory.1.0.0.json](../../Generated/reference-data/RiskSubCategory.1.0.0.json)
* Link to &rarr; [Example Record RiskSubCategory.1.0.0.json](../../Examples/reference-data/RiskSubCategory.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
## Table of RiskSubCategory System Properties (Version 1.0.0)
 
|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:reference-data\-\-RiskSubCategory:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--RiskSubCategory:e15c375c-c018-53cb-a60f-86be52f2f651|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--RiskSubCategory:1.0.0|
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
 

## Table of RiskSubCategory Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.0](../abstract/AbstractCommonResources.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## Table of RiskSubCategory Data Properties, Section AbstractReferenceType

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
 

## Table of RiskSubCategory Data Properties, Section IndividualProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.RiskCategoryID &rarr; [RiskCategory](RiskCategory.1.0.0.md)| |string|optional|Risk Category ID|General category of the described risk such as "Reservoir", "Overburden", "Life of Well", "Drilling", "Completion" or "Opportunity"|<code>^[\w\-\.]+:reference-data\-\-RiskCategory:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [RiskCategory](RiskCategory.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## Table of RiskSubCategory Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# Reference Values for RiskSubCategory.1.0.0

* Status: Authoring
* Governance: FIXED


|`id` with prefix `namespace:reference-data--RiskSubCategory:`|Name|Description|Code|AttributionAuthority|Source|
|-----|-----|-----|-----|-----|-----|
|AbnormalTendencyChanges|Abnormal Tendency Changes|Use to categorize a risk as related to abnormal tendency changes|AbnormalTendencyChanges|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|Asset|Asset|Use to categorize a risk as related to asset|Asset|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 1f82363a.|
|Automotive|Automotive|Use to categorize a risk as related to automotive|Automotive|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 1f82363a.|
|Ballooning|Ballooning|Use to categorize a risk as related to ballooning|Ballooning|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 1f82363a.|
|BedParallel|Bed Parallel|Use to categorize a risk as related to bed parallel|BedParallel|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|BhaChangeForDirectional|Bha Change For Directional|Use to categorize a risk as related to BHA change for directional|BhaChangeForDirectional|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|BitBalling|Bit Balling|Use to categorize a risk as related to bit balling|BitBalling|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|BitOrBhaPerformance|Bit Or Bha Performance|Use to categorize a risk as related to bit or BHA performance|BitOrBhaPerformance|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|BlowOutPreventerEvents|Blow Out Preventer Events|Use to categorize a risk as related to blow out preventer events|BlowOutPreventerEvents|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|Breakouts|Breakouts|Use to categorize a risk as related to breakouts|Breakouts|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 1f82363a.|
|Broaching|Broaching|Use to categorize a risk as related to broaching|Broaching|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 1f82363a.|
|CasingCollapse|Casing Collapse|Use to categorize a risk as related to casing collapse|CasingCollapse|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|CasingRotationOrReciprocationRequired|Casing Rotation Or Reciprocation Required|Use to categorize a risk as related to casing rotation or reciprocation required.|CasingRotationOrReciprocationRequired|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4358c09e.|
|CasingSurgeLosses|Casing Surge Losses|Use to categorize a risk as related to casing surge losses|CasingSurgeLosses|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|CirculatingEquipmentFailure|Circulating Equipment Failure|Use to categorize a risk as related to circulating equipment failure|CirculatingEquipmentFailure|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|CompletionEquipmentFailure|Completion Equipment Failure|Use to categorize a risk as related to completion equipment failure|CompletionEquipmentFailure|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|CompletionOrCasing|Completion Or Casing|Use to categorize a risk as related to completion or casing|CompletionOrCasing|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|DelayDueToPoliticalUnrest|Delay Due To Political Unrest|Use to categorize a risk as related to delay due to political unrest|DelayDueToPoliticalUnrest|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|DownholeTool|Downhole Tool|Use to categorize a risk as related to downhole tool|DownholeTool|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|DrillingGreaterThan1000Feet%2FDay|Drilling Greater Than 1000 Feet/Day|Use to categorize a risk as related to drilling greater than 1000 feet/day|DrillingGreaterThan1000Feet/Day|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|DrillingGreaterThan2000Feet%2FDay|Drilling Greater Than 2000 Feet/Day|Use to categorize a risk as related to drilling greater than 2000 feet/day|DrillingGreaterThan2000Feet/Day|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|DrillingLessThan20Feet%2FDay|Drilling Less Than 20 Feet/Day|Use to categorize a risk as related to drilling less than 20 feet/day|DrillingLessThan20Feet/Day|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|DrillingOptimization|Drilling Optimization|Use to categorize a risk as related to drilling optimization|DrillingOptimization|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|EarlyCementSetup|Early Cement Setup|Use to categorize a risk as related to early cement setup|EarlyCementSetup|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|ElectricalSystemFailure|Electrical System Failure|Use to categorize a risk as related to electrical system failure|ElectricalSystemFailure|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|Environmental|Environmental|Use to categorize a risk as related to environmental|Environmental|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 1f82363a.|
|ExcessiveBitWearOrGauge|Excessive Bit Wear Or Gauge|Use to categorize a risk as related to excessive bit wear or gauge|ExcessiveBitWearOrGauge|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|ExcessiveCasingWearOrCuttings|Excessive Casing Wear Or Cuttings|Use to categorize a risk as related to excessive casing wear or cuttings|ExcessiveCasingWearOrCuttings|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|ExcessiveCirculation|Excessive Circulation|Use to categorize a risk as related to excessive circulation|ExcessiveCirculation|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|ExcessiveDoglegs|Excessive Doglegs|Use to categorize a risk as related to excessive doglegs|ExcessiveDoglegs|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|ExcessiveDrag|Excessive Drag|Use to categorize a risk as related to excessive drag|ExcessiveDrag|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|ExcessiveFormationDamageOrSkin|Excessive Formation Damage Or Skin|Use to categorize a risk as related to excessive formation damage or skin|ExcessiveFormationDamageOrSkin|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|ExcessivePipeCementScaling|Excessive Pipe Cement Scaling|Use to categorize a risk as related to excessive pipe cement scaling|ExcessivePipeCementScaling|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|ExcessiveTimeForBhaMakeup|Excessive Time For Bha Makeup|Use to categorize a risk as related to excessive time for BHA makeup|ExcessiveTimeForBhaMakeup|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|ExcessiveTorque|Excessive Torque|Use to categorize a risk as related to excessive torque|ExcessiveTorque|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|FailedInspectionsOrFatigueWear|Failed Inspections Or Fatigue Wear|Use to categorize a risk as related to failed inspections or fatigue wear|FailedInspectionsOrFatigueWear|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|Fishing|Fishing|Use to categorize a risk as related to fishing|Fishing|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 1f82363a.|
|FormationIntegrityTest|Formation Integrity Test|Use to categorize a risk as related to formation integrity test|FormationIntegrityTest|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|FractureProblems|Fracture Problems|Use to categorize a risk as related to fracture problems|FractureProblems|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|GasHydrates|Gas Hydrates|Use to categorize a risk as related to gas hydrates|GasHydrates|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|GasKick|Gas Kick|Use to categorize a risk as related to the occurrence of a gas kick|GasKick|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4358c09e.|
|Geosteering|Geosteering|Use to categorize a risk as related to geosteering|Geosteering|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 1f82363a.|
|GoodHoleCleaningAtHighRop|Good Hole Cleaning At High Rop|Use to categorize a risk as related to good hole cleaning at high ROP|GoodHoleCleaningAtHighRop|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|GumboProblems|Gumbo Problems|Use to categorize a risk as related to gumbo problems|GumboProblems|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|HealthSafetyAndEnvironment|Health Safety and Environment|Use to categorize a risk as related to HSE|HealthSafetyAndEnvironment|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|HighEcd-RheologyRelated|High Ecd - Rheology Related|Use to categorize a risk as related to high ECD rheology related|HighEcd-RheologyRelated|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|HighMudWeight|High Mud Weight|Use to categorize a risk as related to high mud weight|HighMudWeight|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|HighRateOfBitPenetration|High Rate Of Bit Penetration|Use to categorize a risk as related to high rate of bit penetration|HighRateOfBitPenetration|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|HoistingEquipmentFailure|Hoisting Equipment Failure|Use to categorize a risk as related to hoisting equipment failure|HoistingEquipmentFailure|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|In-FieldReferencing-Ifr-Actions|In-Field Referencing (Ifr) Actions|Use to categorize a risk as related to in-field referencing (IFR) actions|In-FieldReferencing-Ifr-Actions|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|Information|Information|Use to categorize a risk as related to information|Information|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 1f82363a.|
|JunkInHole|Junk In Hole|Use to categorize a risk as related to junk in hole|JunkInHole|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|Leak-OffTest|Leak-Off Test|Use to categorize a risk as related to leak-off test|Leak-OffTest|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|LossCirculation|Loss Circulation|Use to categorize a risk as related to the occurrence of lost circulation|LossCirculation|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4358c09e.|
|LostConesOrBrokenCutters|Lost Cones Or Broken Cutters|Use to categorize a risk as related to lost cones or broken cutters|LostConesOrBrokenCutters|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|LowRateOfBitPenetration|Low Rate Of Bit Penetration|Use to categorize a risk as related to low rate of bit penetration|LowRateOfBitPenetration|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|Mechanical|Mechanical|Use to categorize a risk as related to mechanical|Mechanical|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 1f82363a.|
|Milling|Milling|Use to categorize a risk as related to milling|Milling|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 1f82363a.|
|MiscellaneousRigEquipment|Miscellaneous Rig Equipment|Use to categorize a risk as related to miscellaneous rig equipment|MiscellaneousRigEquipment|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|MotorOrRotarySteerableSystemFailure|Motor Or Rotary Steerable System Failure|Use to categorize a risk as related to motor or rotary steerable system failure|MotorOrRotarySteerableSystemFailure|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|MudStabilityProblems|Mud Stability Problems|Use to categorize a risk as related to mud stability problems|MudStabilityProblems|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|MudWeightChange|Mud Weight Change|Use to categorize a risk as related to mud weight change|MudWeightChange|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|OtherInfluxOrKicks|Other Influx Or Kicks|Use to categorize a risk as related to the occurrence of other influx or kicks|OtherInfluxOrKicks|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4358c09e.|
|Other|Other|Use to categorize a risk as related to other|Other|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 1f82363a.|
|PendingAnalysis|Pending Analysis|Use to categorize a risk as related to pending analysis|PendingAnalysis|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|PerformingAKill|Performing A Kill|Use to categorize a risk as related to performing a well kill|PerformingAKill|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|Personnel|Personnel|Use to categorize a risk as related to personnel|Personnel|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 1f82363a.|
|PitGainOrLoss|Pit Gain Or Loss|Use to categorize a risk as related to pit gain or loss|PitGainOrLoss|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|PoorHoleCleaning|Poor Hole Cleaning|Use to categorize a risk as related to the occurrence of poor hole cleaning|PoorHoleCleaning|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4358c09e.|
|PorePressure|Pore Pressure|Use to categorize a risk as related to pore pressure|PorePressure|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|ReamingGreaterThan2Hours|Reaming Greater Than 2 Hours|Use to categorize a risk as related to reaming greater than 2 hours|ReamingGreaterThan2Hours|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|Resurveying|Resurveying|Use to categorize a risk as related to resurveying|Resurveying|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 1f82363a.|
|RigCommunications|Rig Communications|Use to categorize a risk as related to rig communications|RigCommunications|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|RigMove|Rig Move|Use to categorize a risk as related to rig move|RigMove|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|RiserDisconnect|Riser Disconnect|Use to categorize a risk as related to riser disconnect|RiserDisconnect|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|ShallowGasFlow|Shallow Gas Flow|Use to categorize a risk as related to shallow gas flow|ShallowGasFlow|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|ShallowWaterInflux|Shallow Water Influx|Use to categorize a risk as related to the occurrence of a shallow water influx|ShallowWaterInflux|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4358c09e.|
|ShoeFailures|Shoe Failures|Use to categorize a risk as related to shoe failures|ShoeFailures|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|Sidetrack|Sidetrack|Use to categorize a risk as related to sidetrack|Sidetrack|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 1f82363a.|
|SloughingOrPackoffs|Sloughing Or Packoffs|Use to categorize a risk as related to sloughing or packoffs|SloughingOrPackoffs|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|SpecialAdditivesNeeded|Special Additives Needed|Use to categorize a risk as related to the need for special fluid additives|SpecialAdditivesNeeded|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|SqueezeJobs|Squeeze Jobs|Use to categorize a risk as related to squeeze jobs|SqueezeJobs|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|StickAndSlip|Stick And Slip|Use to categorize a risk as related to stick and slip|StickAndSlip|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|Stratigraphy|Stratigraphy|Use to categorize a risk as related to stratigraphy|Stratigraphy|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 1f82363a.|
|StuckCasingOrCompletion|Stuck Casing Or Completion|Use to categorize a risk as related to stuck casing or completion|StuckCasingOrCompletion|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|StuckPipe|Stuck Pipe|Use to categorize a risk as related to stuck pipe|StuckPipe|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|SurfaceInstrumentationProblems|Surface Instrumentation Problems|Use to categorize a risk as related to surface instrumentation problems|SurfaceInstrumentationProblems|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|SurfaceSystem|Surface System|Use to categorize a risk as related to surface system|SurfaceSystem|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|Tectonics|Tectonics|Use to categorize a risk as related to tectonics|Tectonics|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 1f82363a.|
|TightHoleOrOverpull|Tight Hole Or Overpull|Use to categorize a risk as related to tight hole or overpull|TightHoleOrOverpull|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|Time|Time|Use to categorize a risk as related to time|Time|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 1f82363a.|
|ToolOrEquipmentFailure|Tool Or Equipment Failure|Use to categorize a risk as related to tool or equipment failure|ToolOrEquipmentFailure|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|TopdriveFailure|Topdrive Failure|Use to categorize a risk as related to topdrive failure|TopdriveFailure|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|TripsGreaterThan24Hours|Trips Greater Than 24 Hours|Use to categorize a risk as related to trips greater than 24 hours|TripsGreaterThan24Hours|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|TwistOff|Twist Off|Use to categorize a risk as related to twist off|TwistOff|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|UnevenWearOfBha|Uneven Wear Of Bha|Use to categorize a risk as related to uneven wear of BHA|UnevenWearOfBha|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|UnevenWearOfDrillstring|Uneven Wear Of Drillstring|Use to categorize a risk as related to uneven wear of drillstring|UnevenWearOfDrillstring|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|UnstableZones|Unstable Zones|Use to categorize a risk as related to unstable zones|UnstableZones|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|Vibration-Axial|Vibration - Axial|Use to categorize a risk as related to vibration - axial|Vibration-Axial|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|Vibration-Torsional|Vibration - Torsional|Use to categorize a risk as related to vibration - torsional|Vibration-Torsional|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|
|Vibration-Transverse|Vibration - Transverse|Use to categorize a risk as related to vibration - transverse|Vibration-Transverse|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 4c34fb7b.|

**_This reference value type contains more than 100 entries and is therefore truncated. See the reference-values repository for the complete list._**

 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# RiskSubCategory.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|
|-----|-----|-----|-----|
| Referred to by | [Collection.1.0.0](../master-data/Collection.1.0.0.md) | MemberIDs[] | many (as array) |
| Referred to by | [Risk.1.0.0](../master-data/Risk.1.0.0.md) | RiskSubCategoryID | one |
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
 
# E-R Diagram RiskSubCategory
 
![RiskSubCategory.1.0.0](../_diagrams/reference-data/RiskSubCategory.1.0.0.png)
 
 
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