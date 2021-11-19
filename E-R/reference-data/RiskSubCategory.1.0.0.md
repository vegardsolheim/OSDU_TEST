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
 
## 1. Table of RiskSubCategory System Properties (Version 1.0.0)
 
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
 

## 2. Table of RiskSubCategory Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.0](../abstract/AbstractCommonResources.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## 3. Table of RiskSubCategory Data Properties, Section AbstractReferenceType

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
 

## 4. Table of RiskSubCategory Data Properties, Section IndividualProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.RiskCategoryID &rarr; [RiskCategory](RiskCategory.1.0.0.md)| |string|optional|Risk Category ID|General category of the described risk such as "Reservoir", "Overburden", "Life of Well", "Drilling", "Completion" or "Opportunity"|<code>^[\w\-\.]+:reference-data\-\-RiskCategory:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [RiskCategory](RiskCategory.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## 5. Table of RiskSubCategory Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# Reference Values for RiskSubCategory.1.0.0

* Status: Authoring
* Governance: FIXED
* The table below **is truncated** and shows only 100 of total 111 values in the reference-values repository's manifest.


|`id` with prefix `namespace:reference-data--RiskSubCategory:`|Code|Name|RiskCategoryID|Description|AttributionAuthority|Source|
|-----|-----|-----|-----|-----|-----|-----|
|AbnormalTendencyChanges|AbnormalTendencyChanges|Abnormal Tendency Changes|{{NAMESPACE}}:reference-data--RiskCategory:Other:|Use to categorize a risk as related to abnormal tendency changes|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|Asset|Asset|Asset|{{NAMESPACE}}:reference-data--RiskCategory:Other:|Use to categorize a risk as related to asset|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|Automotive|Automotive|Automotive|{{NAMESPACE}}:reference-data--RiskCategory:Other:|Use to categorize a risk as related to automotive|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|Ballooning|Ballooning|Ballooning|{{NAMESPACE}}:reference-data--RiskCategory:WellboreStability:|Use to categorize a risk as related to ballooning|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|BedParallel|BedParallel|Bed Parallel|{{NAMESPACE}}:reference-data--RiskCategory:WellboreStability:|Use to categorize a risk as related to bed parallel|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|BhaChangeForDirectional|BhaChangeForDirectional|Bha Change For Directional|{{NAMESPACE}}:reference-data--RiskCategory:DirectionalDrilling:|Use to categorize a risk as related to BHA change for directional|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|BitBalling|BitBalling|Bit Balling|{{NAMESPACE}}:reference-data--RiskCategory:Bit:|Use to categorize a risk as related to bit balling|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|BitOrBhaPerformance|BitOrBhaPerformance|Bit Or Bha Performance|{{NAMESPACE}}:reference-data--RiskCategory:Bit:|Use to categorize a risk as related to bit or BHA performance|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|BlowOutPreventerEvents|BlowOutPreventerEvents|Blow Out Preventer Events|{{NAMESPACE}}:reference-data--RiskCategory:Other:|Use to categorize a risk as related to blow out preventer events|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|Breakouts|Breakouts|Breakouts|{{NAMESPACE}}:reference-data--RiskCategory:WellboreStability:|Use to categorize a risk as related to breakouts|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|Broaching|Broaching|Broaching|{{NAMESPACE}}:reference-data--RiskCategory:Other:|Use to categorize a risk as related to broaching|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|CasingCollapse|CasingCollapse|Casing Collapse|Casing|Use to categorize a risk as related to casing collapse|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|CasingRotationOrReciprocationRequired|CasingRotationOrReciprocationRequired|Casing Rotation Or Reciprocation Required|Casing|Use to categorize a risk as related to casing rotation or reciprocation required.|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|CasingSurgeLosses|CasingSurgeLosses|Casing Surge Losses|Casing|Use to categorize a risk as related to casing surge losses|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|CirculatingEquipmentFailure|CirculatingEquipmentFailure|Circulating Equipment Failure|{{NAMESPACE}}:reference-data--RiskCategory:EquipmentFailure:|Use to categorize a risk as related to circulating equipment failure|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|CompletionEquipmentFailure|CompletionEquipmentFailure|Completion Equipment Failure|{{NAMESPACE}}:reference-data--RiskCategory:Completion:|Use to categorize a risk as related to completion equipment failure|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|CompletionOrCasing|CompletionOrCasing|Completion Or Casing|{{NAMESPACE}}:reference-data--RiskCategory:Completion:|Use to categorize a risk as related to completion or casing|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|DelayDueToPoliticalUnrest|DelayDueToPoliticalUnrest|Delay Due To Political Unrest|{{NAMESPACE}}:reference-data--RiskCategory:Other:|Use to categorize a risk as related to delay due to political unrest|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|DownholeTool|DownholeTool|Downhole Tool|Mechanical|Use to categorize a risk as related to downhole tool|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|DrillingGreaterThan1000Feet%2FDay|DrillingGreaterThan1000Feet/Day|Drilling Greater Than 1000 Feet/Day|{{NAMESPACE}}:reference-data--RiskCategory:TimeRelated:|Use to categorize a risk as related to drilling greater than 1000 feet/day|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|DrillingGreaterThan2000Feet%2FDay|DrillingGreaterThan2000Feet/Day|Drilling Greater Than 2000 Feet/Day|{{NAMESPACE}}:reference-data--RiskCategory:TimeRelated:|Use to categorize a risk as related to drilling greater than 2000 feet/day|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|DrillingLessThan20Feet%2FDay|DrillingLessThan20Feet/Day|Drilling Less Than 20 Feet/Day|{{NAMESPACE}}:reference-data--RiskCategory:TimeRelated:|Use to categorize a risk as related to drilling less than 20 feet/day|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|DrillingOptimization|DrillingOptimization|Drilling Optimization|{{NAMESPACE}}:reference-data--RiskCategory:Other:|Use to categorize a risk as related to drilling optimization|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|EarlyCementSetup|EarlyCementSetup|Early Cement Setup|{{NAMESPACE}}:reference-data--RiskCategory:Other:|Use to categorize a risk as related to early cement setup|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|ElectricalSystemFailure|ElectricalSystemFailure|Electrical System Failure|{{NAMESPACE}}:reference-data--RiskCategory:EquipmentFailure:|Use to categorize a risk as related to electrical system failure|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|Environmental|Environmental|Environmental|{{NAMESPACE}}:reference-data--RiskCategory:HealthSafetyAndEnvironment:|Use to categorize a risk as related to environmental|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|ExcessiveBitWearOrGauge|ExcessiveBitWearOrGauge|Excessive Bit Wear Or Gauge|{{NAMESPACE}}:reference-data--RiskCategory:Bit:|Use to categorize a risk as related to excessive bit wear or gauge|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|ExcessiveCasingWearOrCuttings|ExcessiveCasingWearOrCuttings|Excessive Casing Wear Or Cuttings|Casing|Use to categorize a risk as related to excessive casing wear or cuttings|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|ExcessiveCirculation|ExcessiveCirculation|Excessive Circulation|Hydraulics|Use to categorize a risk as related to excessive circulation|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|ExcessiveDoglegs|ExcessiveDoglegs|Excessive Doglegs|{{NAMESPACE}}:reference-data--RiskCategory:DirectionalDrilling:|Use to categorize a risk as related to excessive doglegs|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|ExcessiveDrag|ExcessiveDrag|Excessive Drag|{{NAMESPACE}}:reference-data--RiskCategory:WellboreStability:|Use to categorize a risk as related to excessive drag|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|ExcessiveFormationDamageOrSkin|ExcessiveFormationDamageOrSkin|Excessive Formation Damage Or Skin|{{NAMESPACE}}:reference-data--RiskCategory:WellboreStability:|Use to categorize a risk as related to excessive formation damage or skin|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|ExcessivePipeCementScaling|ExcessivePipeCementScaling|Excessive Pipe Cement Scaling|{{NAMESPACE}}:reference-data--RiskCategory:Other:|Use to categorize a risk as related to excessive pipe cement scaling|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|ExcessiveTimeForBhaMakeup|ExcessiveTimeForBhaMakeup|Excessive Time For Bha Makeup|{{NAMESPACE}}:reference-data--RiskCategory:TimeRelated:|Use to categorize a risk as related to excessive time for BHA makeup|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|ExcessiveTorque|ExcessiveTorque|Excessive Torque|{{NAMESPACE}}:reference-data--RiskCategory:WellboreStability:|Use to categorize a risk as related to excessive torque|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|FailedInspectionsOrFatigueWear|FailedInspectionsOrFatigueWear|Failed Inspections Or Fatigue Wear|{{NAMESPACE}}:reference-data--RiskCategory:EquipmentFailure:|Use to categorize a risk as related to failed inspections or fatigue wear|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|Fishing|Fishing|Fishing|{{NAMESPACE}}:reference-data--RiskCategory:Other:|Use to categorize a risk as related to fishing|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|FormationIntegrityTest|FormationIntegrityTest|Formation Integrity Test|{{NAMESPACE}}:reference-data--RiskCategory:Other:|Use to categorize a risk as related to formation integrity test|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|FractureProblems|FractureProblems|Fracture Problems|{{NAMESPACE}}:reference-data--RiskCategory:WellboreStability:|Use to categorize a risk as related to fracture problems|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|GasHydrates|GasHydrates|Gas Hydrates|{{NAMESPACE}}:reference-data--RiskCategory:Other:|Use to categorize a risk as related to gas hydrates|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|GasKick|GasKick|Gas Kick|{{NAMESPACE}}:reference-data--RiskCategory:Other:|Use to categorize a risk as related to the occurrence of a gas kick|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|Geosteering|Geosteering|Geosteering|{{NAMESPACE}}:reference-data--RiskCategory:DirectionalDrilling:|Use to categorize a risk as related to geosteering|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|GoodHoleCleaningAtHighRop|GoodHoleCleaningAtHighRop|Good Hole Cleaning At High Rop|Hydraulics|Use to categorize a risk as related to good hole cleaning at high ROP|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|GumboProblems|GumboProblems|Gumbo Problems|Hydraulics|Use to categorize a risk as related to gumbo problems|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|HealthSafetyAndEnvironment|HealthSafetyAndEnvironment|Health Safety and Environment|{{NAMESPACE}}:reference-data--RiskCategory:HealthSafetyAndEnvironment:|Use to categorize a risk as related to HSE|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|HighEcd-RheologyRelated|HighEcd-RheologyRelated|High Ecd - Rheology Related|Hydraulics|Use to categorize a risk as related to high ECD rheology related|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|HighMudWeight|HighMudWeight|High Mud Weight|Hydraulics|Use to categorize a risk as related to high mud weight|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|HighRateOfBitPenetration|HighRateOfBitPenetration|High Rate Of Bit Penetration|{{NAMESPACE}}:reference-data--RiskCategory:TimeRelated:|Use to categorize a risk as related to high rate of bit penetration|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|HoistingEquipmentFailure|HoistingEquipmentFailure|Hoisting Equipment Failure|{{NAMESPACE}}:reference-data--RiskCategory:EquipmentFailure:|Use to categorize a risk as related to hoisting equipment failure|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|In-FieldReferencing-Ifr-Actions|In-FieldReferencing-Ifr-Actions|In-Field Referencing (Ifr) Actions|{{NAMESPACE}}:reference-data--RiskCategory:DirectionalDrilling:|Use to categorize a risk as related to in-field referencing (IFR) actions|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|Information|Information|Information|{{NAMESPACE}}:reference-data--RiskCategory:Other:|Use to categorize a risk as related to information|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|JunkInHole|JunkInHole|Junk In Hole|{{NAMESPACE}}:reference-data--RiskCategory:EquipmentFailure:|Use to categorize a risk as related to junk in hole|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|Leak-OffTest|Leak-OffTest|Leak-Off Test|{{NAMESPACE}}:reference-data--RiskCategory:Other:|Use to categorize a risk as related to leak-off test|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|LossCirculation|LossCirculation|Loss Circulation|{{NAMESPACE}}:reference-data--RiskCategory:Other:|Use to categorize a risk as related to the occurrence of lost circulation|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|LostConesOrBrokenCutters|LostConesOrBrokenCutters|Lost Cones Or Broken Cutters|{{NAMESPACE}}:reference-data--RiskCategory:Bit:|Use to categorize a risk as related to lost cones or broken cutters|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|LowRateOfBitPenetration|LowRateOfBitPenetration|Low Rate Of Bit Penetration|{{NAMESPACE}}:reference-data--RiskCategory:Bit:|Use to categorize a risk as related to low rate of bit penetration|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|Mechanical|Mechanical|Mechanical|{{NAMESPACE}}:reference-data--RiskCategory:EquipmentFailure:|Use to categorize a risk as related to mechanical|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|Milling|Milling|Milling|{{NAMESPACE}}:reference-data--RiskCategory:Other:|Use to categorize a risk as related to milling|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|MiscellaneousRigEquipment|MiscellaneousRigEquipment|Miscellaneous Rig Equipment|{{NAMESPACE}}:reference-data--RiskCategory:EquipmentFailure:|Use to categorize a risk as related to miscellaneous rig equipment|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|MotorOrRotarySteerableSystemFailure|MotorOrRotarySteerableSystemFailure|Motor Or Rotary Steerable System Failure|{{NAMESPACE}}:reference-data--RiskCategory:EquipmentFailure:|Use to categorize a risk as related to motor or rotary steerable system failure|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|MudStabilityProblems|MudStabilityProblems|Mud Stability Problems|Hydraulics|Use to categorize a risk as related to mud stability problems|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|MudWeightChange|MudWeightChange|Mud Weight Change|Hydraulics|Use to categorize a risk as related to mud weight change|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|OtherInfluxOrKicks|OtherInfluxOrKicks|Other Influx Or Kicks|{{NAMESPACE}}:reference-data--RiskCategory:Other:|Use to categorize a risk as related to the occurrence of other influx or kicks|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|Other|Other|Other|{{NAMESPACE}}:reference-data--RiskCategory:Other:|Use to categorize a risk as related to other|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|PendingAnalysis|PendingAnalysis|Pending Analysis|{{NAMESPACE}}:reference-data--RiskCategory:Other:|Use to categorize a risk as related to pending analysis|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|PerformingAKill|PerformingAKill|Performing A Kill|{{NAMESPACE}}:reference-data--RiskCategory:Other:|Use to categorize a risk as related to performing a well kill|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|Personnel|Personnel|Personnel|{{NAMESPACE}}:reference-data--RiskCategory:Other:|Use to categorize a risk as related to personnel|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|PitGainOrLoss|PitGainOrLoss|Pit Gain Or Loss|{{NAMESPACE}}:reference-data--RiskCategory:Other:|Use to categorize a risk as related to pit gain or loss|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|PoorHoleCleaning|PoorHoleCleaning|Poor Hole Cleaning|Hydraulics|Use to categorize a risk as related to the occurrence of poor hole cleaning|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|PorePressure|PorePressure|Pore Pressure|{{NAMESPACE}}:reference-data--RiskCategory:WellboreStability:|Use to categorize a risk as related to pore pressure|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|ReamingGreaterThan2Hours|ReamingGreaterThan2Hours|Reaming Greater Than 2 Hours|{{NAMESPACE}}:reference-data--RiskCategory:TimeRelated:|Use to categorize a risk as related to reaming greater than 2 hours|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|Resurveying|Resurveying|Resurveying|{{NAMESPACE}}:reference-data--RiskCategory:DirectionalDrilling:|Use to categorize a risk as related to resurveying|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|RigCommunications|RigCommunications|Rig Communications|{{NAMESPACE}}:reference-data--RiskCategory:Other:|Use to categorize a risk as related to rig communications|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|RigMove|RigMove|Rig Move|{{NAMESPACE}}:reference-data--RiskCategory:Other:|Use to categorize a risk as related to rig move|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|RiserDisconnect|RiserDisconnect|Riser Disconnect|{{NAMESPACE}}:reference-data--RiskCategory:Other:|Use to categorize a risk as related to riser disconnect|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|ShallowGasFlow|ShallowGasFlow|Shallow Gas Flow|{{NAMESPACE}}:reference-data--RiskCategory:Other:|Use to categorize a risk as related to shallow gas flow|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|ShallowWaterInflux|ShallowWaterInflux|Shallow Water Influx|{{NAMESPACE}}:reference-data--RiskCategory:Other:|Use to categorize a risk as related to the occurrence of a shallow water influx|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|ShoeFailures|ShoeFailures|Shoe Failures|Mechanical|Use to categorize a risk as related to shoe failures|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|Sidetrack|Sidetrack|Sidetrack|{{NAMESPACE}}:reference-data--RiskCategory:DirectionalDrilling:|Use to categorize a risk as related to sidetrack|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|SloughingOrPackoffs|SloughingOrPackoffs|Sloughing Or Packoffs|Hydraulics|Use to categorize a risk as related to sloughing or packoffs|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|SpecialAdditivesNeeded|SpecialAdditivesNeeded|Special Additives Needed|{{NAMESPACE}}:reference-data--RiskCategory:Other:|Use to categorize a risk as related to the need for special fluid additives|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|SqueezeJobs|SqueezeJobs|Squeeze Jobs|{{NAMESPACE}}:reference-data--RiskCategory:Other:|Use to categorize a risk as related to squeeze jobs|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|StickAndSlip|StickAndSlip|Stick And Slip|Mechanical|Use to categorize a risk as related to stick and slip|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|Stratigraphy|Stratigraphy|Stratigraphy|{{NAMESPACE}}:reference-data--RiskCategory:Other:|Use to categorize a risk as related to stratigraphy|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|StuckCasingOrCompletion|StuckCasingOrCompletion|Stuck Casing Or Completion|Mechanical|Use to categorize a risk as related to stuck casing or completion|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|StuckPipe|StuckPipe|Stuck Pipe|Mechanical|Use to categorize a risk as related to stuck pipe|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|SurfaceInstrumentationProblems|SurfaceInstrumentationProblems|Surface Instrumentation Problems|{{NAMESPACE}}:reference-data--RiskCategory:EquipmentFailure:|Use to categorize a risk as related to surface instrumentation problems|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|SurfaceSystem|SurfaceSystem|Surface System|{{NAMESPACE}}:reference-data--RiskCategory:EquipmentFailure:|Use to categorize a risk as related to surface system|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|Tectonics|Tectonics|Tectonics|{{NAMESPACE}}:reference-data--RiskCategory:WellboreStability:|Use to categorize a risk as related to tectonics|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|TightHoleOrOverpull|TightHoleOrOverpull|Tight Hole Or Overpull|{{NAMESPACE}}:reference-data--RiskCategory:WellboreStability:|Use to categorize a risk as related to tight hole or overpull|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|Time|Time|Time|{{NAMESPACE}}:reference-data--RiskCategory:TimeRelated:|Use to categorize a risk as related to time|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|ToolOrEquipmentFailure|ToolOrEquipmentFailure|Tool Or Equipment Failure|{{NAMESPACE}}:reference-data--RiskCategory:EquipmentFailure:|Use to categorize a risk as related to tool or equipment failure|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|TopdriveFailure|TopdriveFailure|Topdrive Failure|{{NAMESPACE}}:reference-data--RiskCategory:EquipmentFailure:|Use to categorize a risk as related to topdrive failure|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|TripsGreaterThan24Hours|TripsGreaterThan24Hours|Trips Greater Than 24 Hours|{{NAMESPACE}}:reference-data--RiskCategory:TimeRelated:|Use to categorize a risk as related to trips greater than 24 hours|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|TwistOff|TwistOff|Twist Off|Mechanical|Use to categorize a risk as related to twist off|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|UnevenWearOfBha|UnevenWearOfBha|Uneven Wear Of Bha|Mechanical|Use to categorize a risk as related to uneven wear of BHA|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|UnevenWearOfDrillstring|UnevenWearOfDrillstring|Uneven Wear Of Drillstring|Mechanical|Use to categorize a risk as related to uneven wear of drillstring|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|UnstableZones|UnstableZones|Unstable Zones|{{NAMESPACE}}:reference-data--RiskCategory:WellboreStability:|Use to categorize a risk as related to unstable zones|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|Vibration-Axial|Vibration-Axial|Vibration - Axial|Mechanical|Use to categorize a risk as related to vibration - axial|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|Vibration-Torsional|Vibration-Torsional|Vibration - Torsional|Mechanical|Use to categorize a risk as related to vibration - torsional|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|
|Vibration-Transverse|Vibration-Transverse|Vibration - Transverse|Mechanical|Use to categorize a risk as related to vibration - transverse|WITSML|Workbook Authoring/RiskSubCategory.1.0.0.xlsx; commit SHA 5d50161e.|

**_This reference value type contains more than 100 entries and is therefore truncated. See the reference-values repository for the complete list._**

 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# RiskSubCategory.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Referred to by | [PersistedCollection.1.0.0](../work-product-component/PersistedCollection.1.0.0.md) | MemberIDs[] | many (as array) | Untyped relationship |
| Referred to by | [Risk.1.0.0](../master-data/Risk.1.0.0.md) | RiskSubCategoryID | one |  |
 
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