<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# ActivityCode [Status: Accepted]
ActivityCode for Well Construction and Intervention (for L1), Construct well (for L2), Intervene well (for L2), …
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--ActivityCode:1.0.0`
* Governance Authorities: osdu
* Reference value type, governance model: FIXED
* Link to &rarr; [Proposal workbook ActivityCode.1.0.0.xlsx](../../Proposals/reference-data/ActivityCode.1.0.0.xlsx)
* Link to &rarr; [Authoring Schema ActivityCode.1.0.0.json](../../Authoring/reference-data/ActivityCode.1.0.0.json)
* Link to &rarr; [Generated Schema ActivityCode.1.0.0.json](../../Generated/reference-data/ActivityCode.1.0.0.json)
* Link to &rarr; [Example Record ActivityCode.1.0.0.json](../../Examples/reference-data/ActivityCode.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
## 1. Table of ActivityCode System Properties (Version 1.0.0)
 
|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:reference-data\-\-ActivityCode:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--ActivityCode:e0abcb92-e586-5815-9981-8be9c51d5bc1|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--ActivityCode:1.0.0|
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
 

## 2. Table of ActivityCode Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.0](../abstract/AbstractCommonResources.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## 3. Table of ActivityCode Data Properties, Section AbstractReferenceType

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
 

## 4. Table of ActivityCode Data Properties, Section IndividualProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## 5. Table of ActivityCode Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# Reference Values for ActivityCode.1.0.0

* Status: Authoring
* Governance: FIXED


|`id` with prefix `namespace:reference-data--ActivityCode:`|Name|Description|Code|AttributionAuthority|ID|Source|
|-----|-----|-----|-----|-----|-----|-----|
|adfl_cnds_cw_wcic|Analyse and design field location|L4|adfl_cnds_cw_wcic|SLB|adfl_cnds_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|cas_cs_cw_wcic|Case section|L4|cas_cs_cw_wcic|SLB|cas_cs_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|cas_cs_iw_wcic|Case section|L4|cas_cs_iw_wcic|SLB|cas_cs_iw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|ccr_ds_cs_cw_wcic|Cut casing run|L5|ccr_ds_cs_cw_wcic|SLB|ccr_ds_cs_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|ces_cs_cw_wcic|Cement section|L4|ces_cs_cw_wcic|SLB|ces_cs_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|ces_cs_iw_wcic|Cement section|L4|ces_cs_iw_wcic|SLB|ces_cs_iw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|chwcr_ds_cs_cw_wcic|Cased hole window cutting run|L5|chwcr_ds_cs_cw_wcic|SLB|chwcr_ds_cs_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|chwr_ds_cs_cw_wcic|Cased hole whipstock run|L5|chwr_ds_cs_cw_wcic|SLB|chwr_ds_cs_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|cnds_cw_wcic|Construct new drill site|L3|cnds_cw_wcic|SLB|cnds_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|cnl_ild_cnds_cw_wcic|Construct new location|L5|cnl_ild_cnds_cw_wcic|SLB|cnl_ild_cnds_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|cor_cas_cs_cw_wcic|Clean out run|L5|cor_cas_cs_cw_wcic|SLB|cor_cas_cs_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|cor_ds_cs_cw_wcic|Clean out run|L5|cor_ds_cs_cw_wcic|SLB|cor_ds_cs_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|cpcr_ds_cs_cw_wcic|Cut and pull casing run|L5|cpcr_ds_cs_cw_wcic|SLB|cpcr_ds_cs_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|cr_ds_cs_cw_wcic|Coring run|L5|cr_ds_cs_cw_wcic|SLB|cr_ds_cs_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|cs_cw_wcic|Construct section|L3|cs_cw_wcic|SLB|cs_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|cs_iw_wcic|Construct section|L3|cs_iw_wcic|SLB|cs_iw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|cw_cw_wcic|Complete well|L3|cw_cw_wcic|SLB|cw_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|cw_iw_wcic|Complete well|L3|cw_iw_wcic|SLB|cw_iw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|cw_wcic|Construct well|L2|cw_wcic|SLB|cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|d_cw_wcic|Demobilization|L3|d_cw_wcic|SLB|d_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|d_iw_wcic|Demobilization|L3|d_iw_wcic|SLB|d_iw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|dr_ds_cs_cw_wcic|Drilling run|L5|dr_ds_cs_cw_wcic|SLB|dr_ds_cs_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|driftr_cas_cs_cw_wcic|Drift run|L5|driftr_cas_cs_cw_wcic|SLB|driftr_cas_cs_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|driftr_ds_cs_cw_wcic|Drift run|L5|driftr_ds_cs_cw_wcic|SLB|driftr_ds_cs_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|ds_cs_cw_wcic|Drill section|L4|ds_cs_cw_wcic|SLB|ds_cs_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|ds_cs_iw_wcic|Drill section|L4|ds_cs_iw_wcic|SLB|ds_cs_iw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|dstr_ds_cs_cw_wcic|Drill stem test run|L5|dstr_ds_cs_cw_wcic|SLB|dstr_ds_cs_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|fr_ds_cs_cw_wcic|Fishing run|L5|fr_ds_cs_cw_wcic|SLB|fr_ds_cs_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|hor_cas_cs_cw_wcic|Hole opening run|L5|hor_cas_cs_cw_wcic|SLB|hor_cas_cs_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|hor_ds_cs_cw_wcic|Hole opening run|L5|hor_ds_cs_cw_wcic|SLB|hor_ds_cs_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|ilcioh_cw_cw_wcic|Install lower completion in open hole|L4|ilcioh_cw_cw_wcic|SLB|ilcioh_cw_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|ilcipc_cw_cw_wcic|Install lower completion inside production casing|L4|ilcipc_cw_cw_wcic|SLB|ilcipc_cw_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|ilcipc_cw_iw_wcic|Install lower completion inside production casing|L4|ilcipc_cw_iw_wcic|SLB|ilcipc_cw_iw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|ilcipc_ww_iw_wcic|Install lower completion inside production casing|L4|ilcipc_ww_iw_wcic|SLB|ilcipc_ww_iw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|ilcwpc_cw_cw_wcic|Install lower completion with production casing|L4|ilcwpc_cw_cw_wcic|SLB|ilcwpc_cw_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|ilcwpc_cw_iw_wcic|Install lower completion with production casing|L4|ilcwpc_cw_iw_wcic|SLB|ilcwpc_cw_iw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|ild_cnds_cw_wcic|Implement location design|L4|ild_cnds_cw_wcic|SLB|ild_cnds_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|irm_cw_wcic|Interwell rig move|L3|irm_cw_wcic|SLB|irm_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|irm_iw_wcic|Interwell rig move|L3|irm_iw_wcic|SLB|irm_iw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|istp_cw_cw_wcic|Install single trip completion|L4|istp_cw_cw_wcic|SLB|istp_cw_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|istp_cw_iw_wcic|Install single trip completion|L4|istp_cw_iw_wcic|SLB|istp_cw_iw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|istp_ww_iw_wcic|Install single trip completion|L4|istp_ww_iw_wcic|SLB|istp_ww_iw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|iuc_cw_cw_wcic|Install upper completion|L4|iuc_cw_cw_wcic|SLB|iuc_cw_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|iuc_cw_iw_wcic|Install upper completion|L4|iuc_cw_iw_wcic|SLB|iuc_cw_iw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|iuc_ww_iw_wcic|Install upper completion|L4|iuc_ww_iw_wcic|SLB|iuc_ww_iw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|iw_wcic|Intervene well|L2|iw_wcic|SLB|iw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|lnl_adfl_cnds_cw_wcic|Layout new location|L5|lnl_adfl_cnds_cw_wcic|SLB|lnl_adfl_cnds_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|m_cw_wcic|Mobilization|L3|m_cw_wcic|SLB|m_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|m_iw_wcic|Mobilization|L3|m_iw_wcic|SLB|m_iw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|mr_ds_cs_cw_wcic|Milling run|L5|mr_ds_cs_cw_wcic|SLB|mr_ds_cs_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|mrnl_rmnl_irm_cw_wcic|Move rig to new location|L5|mrnl_rmnl_irm_cw_wcic|SLB|mrnl_rmnl_irm_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|mrnl_rmsnl_m_cw_wcic|Move rig to new location|L5|mrnl_rmsnl_m_cw_wcic|SLB|mrnl_rmsnl_m_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|ohsr_ds_cs_cw_wcic|Open hole sidetrack run|L5|ohsr_ds_cs_cw_wcic|SLB|ohsr_ds_cs_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|pcr_ds_cs_cw_wcic|Pull casing run|L5|pcr_ds_cs_cw_wcic|SLB|pcr_ds_cs_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|pdtltr_cas_cs_cw_wcic|Polish dress test liner top run|L5|pdtltr_cas_cs_cw_wcic|SLB|pdtltr_cas_cs_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|pdtltr_ds_cs_cw_wcic|Polish dress test liner top run|L5|pdtltr_ds_cs_cw_wcic|SLB|pdtltr_ds_cs_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|pnl_pnlprm_m_cw_wcic|Prepare new location|L5|pnl_pnlprm_m_cw_wcic|SLB|pnl_pnlprm_m_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|pnlprm_m_cw_wcic|Prepare new location prior to rig move|L4|pnlprm_m_cw_wcic|SLB|pnlprm_m_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|pnlprm_m_iw_wcic|Prepare new location prior to rig move|L4|pnlprm_m_iw_wcic|SLB|pnlprm_m_iw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|pslprm_d_cw_wcic|Prepare storage location prior to rig move|L4|pslprm_d_cw_wcic|SLB|pslprm_d_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|pslprm_d_iw_wcic|Prepare storage location prior to rig move|L4|pslprm_d_iw_wcic|SLB|pslprm_d_iw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|pww_ww_iw_wcic|Prepare well for workover|L4|pww_ww_iw_wcic|SLB|pww_ww_iw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|rc_cas_cs_cw_wcic|Run casing|L5|rc_cas_cs_cw_wcic|SLB|rc_cas_cs_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|rchwr_cas_cs_cw_wcic|Retrieve cased hole whipstock run|L5|rchwr_cas_cs_cw_wcic|SLB|rchwr_cas_cs_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|rchwr_ds_cs_cw_wcic|Retrieve cased hole whipstock run|L5|rchwr_ds_cs_cw_wcic|SLB|rchwr_ds_cs_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|rl_cas_cs_cw_wcic|Run liner|L5|rl_cas_cs_cw_wcic|SLB|rl_cas_cs_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|rlc_ww_iw_wcic|Remove lower completion|L4|rlc_ww_iw_wcic|SLB|rlc_ww_iw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|rmcl_irm_cw_wcic|Rig move within current location|L4|rmcl_irm_cw_wcic|SLB|rmcl_irm_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|rmcl_irm_iw_wcic|Rig move within current location|L4|rmcl_irm_iw_wcic|SLB|rmcl_irm_iw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|rmnl_irm_cw_wcic|Rig move to new location|L4|rmnl_irm_cw_wcic|SLB|rmnl_irm_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|rmnl_irm_iw_wcic|Rig move to new location|L4|rmnl_irm_iw_wcic|SLB|rmnl_irm_iw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|rmpr_ds_cs_cw_wcic|Recover mechanical plug run|L5|rmpr_ds_cs_cw_wcic|SLB|rmpr_ds_cs_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|rms_d_cw_wcic|Rig move to storage|L4|rms_d_cw_wcic|SLB|rms_d_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|rms_d_iw_wcic|Rig move to storage|L4|rms_d_iw_wcic|SLB|rms_d_iw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|rmsnl_m_cw_wcic|Rig move from storage to new location|L4|rmsnl_m_cw_wcic|SLB|rmsnl_m_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|rmsnl_m_iw_wcic|Rig move from storage to new location|L4|rmsnl_m_iw_wcic|SLB|rmsnl_m_iw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|rohwr_ds_cs_cw_wcic|Retrieve open hole whipstock run|L5|rohwr_ds_cs_cw_wcic|SLB|rohwr_ds_cs_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|root|Well Construct &amp; Intervene|L1|root|SLB|root|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|rt_cas_cs_cw_wcic|Run tubing|L5|rt_cas_cs_cw_wcic|SLB|rt_cas_cs_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|ruc_ww_iw_wcic|Remove upper completion|L4|ruc_ww_iw_wcic|SLB|ruc_ww_iw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|rusfbs_cw_cw_wcic|Rig up surface flow back system|L4|rusfbs_cw_cw_wcic|SLB|rusfbs_cw_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|rusfbs_cw_iw_wcic|Rig up surface flow back system|L4|rusfbs_cw_iw_wcic|SLB|rusfbs_cw_iw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|rusfbs_ww_iw_wcic|Rig up surface flow back system|L4|rusfbs_ww_iw_wcic|SLB|rusfbs_ww_iw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|rwo_ww_iw_wcic|Remedial well operations|L4|rwo_ww_iw_wcic|SLB|rwo_ww_iw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|scpr_ds_cs_cw_wcic|Set cement plug run|L5|scpr_ds_cs_cw_wcic|SLB|scpr_ds_cs_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|smpr_ds_cs_cw_wcic|Set mechanical plug run|L5|smpr_ds_cs_cw_wcic|SLB|smpr_ds_cs_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|sohwr_ds_cs_cw_wcic|Set open hole whipstock run|L5|sohwr_ds_cs_cw_wcic|SLB|sohwr_ds_cs_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|sr_ds_cs_cw_wcic|Slickline run|L5|sr_ds_cs_cw_wcic|SLB|sr_ds_cs_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|sw_cs_cw_wcic|Secure well|L4|sw_cs_cw_wcic|SLB|sw_cs_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|sw_cs_iw_wcic|Secure well|L4|sw_cs_iw_wcic|SLB|sw_cs_iw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|sw_cw_cw_wcic|Secure well|L4|sw_cw_cw_wcic|SLB|sw_cw_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|sw_cw_iw_wcic|Secure well|L4|sw_cw_iw_wcic|SLB|sw_cw_iw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|sw_ww_iw_wcic|Secure well|L4|sw_ww_iw_wcic|SLB|sw_ww_iw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|swr_rmcl_irm_cw_wcic|Skid or walk rig|L5|swr_rmcl_irm_cw_wcic|SLB|swr_rmcl_irm_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|tlr_ds_cs_cw_wcic|ThruBit logging run|L5|tlr_ds_cs_cw_wcic|SLB|tlr_ds_cs_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|wco_cw_cw_wcic|Wellbore clean out|L4|wco_cw_cw_wcic|SLB|wco_cw_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|wco_cw_iw_wcic|Wellbore clean out|L4|wco_cw_iw_wcic|SLB|wco_cw_iw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|wco_ww_iw_wcic|Wellbore clean out|L4|wco_ww_iw_wcic|SLB|wco_ww_iw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|wlc_ww_iw_wcic|Workover lower completion|L4|wlc_ww_iw_wcic|SLB|wlc_ww_iw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|wr_ds_cs_cw_wcic|Wireline run|L5|wr_ds_cs_cw_wcic|SLB|wr_ds_cs_cw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|
|ww_iw_wcic|Workover well|L3|ww_iw_wcic|SLB|ww_iw_wcic|Workbook Authoring/ActivityCode.1.0.0.xlsx; commit SHA ac265cb5.|

**_This reference value type contains more than 100 entries and is therefore truncated. See the reference-values repository for the complete list._**

 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# ActivityCode.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|
|-----|-----|-----|-----|
| Referred to by | [ActivityPlan.1.0.0](../master-data/ActivityPlan.1.0.0.md) | WellPlanningActivities[].ActivityCodeID | many (as array) |
| Referred to by | [PersistedCollection.1.0.0](../work-product-component/PersistedCollection.1.0.0.md) | MemberIDs[] | many (as array) |
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
 
# E-R Diagram ActivityCode
 
![ActivityCode.1.0.0](../_diagrams/reference-data/ActivityCode.1.0.0.png)
 
 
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