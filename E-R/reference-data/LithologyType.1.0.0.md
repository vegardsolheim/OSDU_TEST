<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# LithologyType [Status: Pending]
LithologyType describes types of compositions of geologic units. This set of reference values is inspired by Energistics RESQML. Examples: intrusive mud, intrusive clay, organic, evaporite salt, etc.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--LithologyType:1.0.0`
* Governance Authorities: OSDU, Energistics
* Reference value type, governance model: OPEN
* Link to &rarr; [Proposal workbook LithologyType.1.0.0.xlsx](../../Proposals/reference-data/LithologyType.1.0.0.xlsx)
* Link to &rarr; [Authoring Schema LithologyType.1.0.0.json](../../Authoring/reference-data/LithologyType.1.0.0.json)
* Link to &rarr; [Generated Schema LithologyType.1.0.0.json](../../Generated/reference-data/LithologyType.1.0.0.json)
* Link to &rarr; [Example Record LithologyType.1.0.0.json](../../Examples/reference-data/LithologyType.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
## 1. Table of LithologyType System Properties (Version 1.0.0)
 
|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:reference-data\-\-LithologyType:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--LithologyType:ef5e9d8c-8931-5c8e-87b9-793335e5ba4a|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--LithologyType:1.0.0|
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
 

## 2. Table of LithologyType Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.0](../abstract/AbstractCommonResources.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## 3. Table of LithologyType Data Properties, Section AbstractReferenceType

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
 

## 4. Table of LithologyType Data Properties, Section IndividualProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## 5. Table of LithologyType Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# Reference Values for LithologyType.1.0.0

* Status: Authoring
* Governance: OPEN


|`id` with prefix `namespace:reference-data--LithologyType:`|Name|NameAlias[].AliasName|NameAlias[].AliasNameTypeID|NameAlias[].DefinitionOrganisationID|Description|Code|AttributionAuthority|AttributionPublication|AttributionRevision|Source|Comment|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|AFR|alkali feldspar rhyolite|alkali feldspar rhyolite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for alkali feldspar rhyolite|AFR|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|AM|amphibolite|amphibolite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for amphibolite|AM|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|AND|andesite|andesite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for andesite|AND|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|ANH|anhydrite|anhydrite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for anhydrite|ANH|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|ANO|anorthositic rock|anorthositic rock|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for anorthositic rock|ANO|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|ANT|anthracite|anthracite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for anthracite|ANT|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|AOB|alkali olivine basalt|alkali olivine basalt|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for alkali olivine basalt|AOB|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|APL|aplite|aplite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for aplite|APL|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|ARE|arenite|arenite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for arenite|ARE|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|ARG|argillaceous|argillaceous|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for argillaceous|ARG|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|ARK|arkose|arkose|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for arkose|ARK|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|BAS|basalt|basalt|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for basalt|BAS|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|BAU|bauxite|bauxite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for bauxite|BAU|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|BIT|bitumen|bitumen|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|None|Lithology type for bitumen|BIT|Shell|-|-|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 6ce1e268.|-|
|BMR|blueschist metamorphic rock|blueschist metamorphic rock|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for blueschist metamorphic rock|BMR|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|BON|boninite|boninite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for boninite|BON|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|BO|boulders|boulders|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|None|Lithology type for boulders|BO|SLB|-|-|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 6ce1e268.|-|
|BRE|breccia|breccia|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for breccia|BRE|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|BSN|basanite|basanite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for basanite|BSN|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|Changed Code from BAS to BSN, accepted by Marcus Apel on Oct182021.|
|BU|bundstone|bundstone|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|None|Lithology type for bundstone|BU|SLB|-|-|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 6ce1e268.|-|
|CAL|coal|coal|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for coal|CAL|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|CAO|carbonate ooze|carbonate ooze|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for carbonate ooze|CAO|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|CAR|carbonatite|carbonatite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for carbonatite|CAR|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|CB|cobbles|cobbles|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|None|Lithology type for cobbles|CB|SLB|-|-|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 6ce1e268.|-|
|CGS|conglomerate grain supported|conglomerate grain supported|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|None|Lithology type for conglomerate grain supported|CGS|EQN|-|-|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 6ce1e268.|-|
|CHA|chalk|chalk|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for chalk|CHA|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|CHE|chert|chert|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for chert|CHE|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|CLA|clay|clay|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for clay|CLA|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|CLS|claystone|claystone|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for claystone|CLS|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|CMS|conglomerate matrix supported|conglomerate matrix supported|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|None|Lithology type for conglomerate matrix supported|CMS|EQN|-|-|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 6ce1e268.|-|
|COA|coal anthracite|coal anthracite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|None|Lithology type for coal anthracite|COA|Shell|-|-|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 6ce1e268.|-|
|COB|coal bituminous|coal bituminous|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|None|Lithology type for coal bituminous|COB|Shell|-|-|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 6ce1e268.|-|
|COL|coal lignite|coal lignite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|None|Lithology type for coal lignite|COL|Shell|-|-|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 6ce1e268.|-|
|CON|conglomerate|conglomerate|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for conglomerate|CON|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|CSH|clay shale|clay shale|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|None|Lithology type for clay shale|CSH|SLB|-|-|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 6ce1e268.|-|
|DAC|dacite|dacite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for dacite|DAC|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|DIA|diatomite|diatomite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|None|Lithology type for diatomite|DIA|SLB|-|-|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 6ce1e268.|-|
|DID|dioritoid|dioritoid|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for dioritoid|DID|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|DIM|diamictite|diamictite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for diamictite|DIM|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|DIO|diorite|diorite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for diorite|DIO|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|DOC|dolomitic|dolomitic|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for dolomitic|DOC|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|DOL|dolomite|dolomite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for dolomite|DOL|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|DOR|doleritic rock|doleritic rock|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for doleritic rock|DOR|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|DOT|dolerite|basalt dolerite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for dolerite|DOT|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|dolerite (RESQML Code = DOT) = Well Planning basalt dolerite (SLB Code = BD) AliasName_1, accepted by Stuart Donaldson on Oct182021.|
|DYS|dykes sills|dykes sills|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|None|Lithology type for dykes sills|DYS|EQN|-|-|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 6ce1e268.|-|
|EAR|exotic alkaline rock|exotic alkaline rock|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for exotic alkaline rock|EAR|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|ECL|eclogite|eclogite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for eclogite|ECL|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|EVA|evaporites anhydrites|evaporites anhydrites|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|None|Lithology type for evaporites anhydrites|EVA|Shell|-|-|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 6ce1e268.|-|
|EVG|evaporites gypsum|evaporites gypsum|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|None|Lithology type for evaporites gypsum|EVG|Shell|-|-|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 6ce1e268.|-|
|EVH|evaporites halite|evaporites halite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|None|Lithology type for evaporites halite|EVH|Shell|-|-|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 6ce1e268.|-|
|EVT|evaporite|evaporite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|None|Lithology type for evaporite|EVT|SLB|-|-|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 6ce1e268.|-|
|FEA|feldspathic arenite|feldspathic arenite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for feldspathic arenite|FEA|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|FES|feldspar|feldspar|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for feldspar|FES|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|FIR|fragmental igneous rock|fragmental igneous rock|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for fragmental igneous rock|FIR|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|FMR|foliated metamorphic rock|foliated metamorphic rock|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for foliated metamorphic rock|FMR|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|FOD|foid dioritoid|foid dioritoid|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for foid dioritoid|FOD|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|FOG|foid gabbroid|foid gabbroid|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for foid gabbroid|FOG|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|FOI|foidite|foidite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for foidite|FOI|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|FOL|foidolite|foidolite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for foidolite|FOL|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|FOS|foid syenitoid|foid syenitoid|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for foid syenitoid|FOS|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|FOT|foiditoid|foiditoid|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for foiditoid|FOT|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|GAB|gabbro|gabbro|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for gabbro|GAB|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|GAD|gabbroid|gabbroid|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for gabbroid|GAD|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|GAR|gabbroic rock|gabbroic rock|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for gabbroic rock|GAR|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|GFI|fine grained igneous rock|fine grained igneous rock|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for fine grained igneous rock|GFI|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|GLA|glacial till|glacial till|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|None|Lithology type for glacial till|GLA|Shell|-|-|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 6ce1e268.|-|
|GLT|glauconite|glauconite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for glauconite|GLT|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|GNA|gneiss|gneiss|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for gneiss|GNA|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|GRA|granite|granite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for granite|GRA|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|GRD|granodiorite|granodiorite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for granodiorite|GRD|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|GRE|greenstone|greenstone|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for greenstone|GRE|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|GRF|granofels|granofels|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for granofels|GRF|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|GRI|granulite|granulite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for granulite|GRI|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|GRN|grainstone|grainstone|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|None|Lithology type for grainstone|GRN|SLB|-|-|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 6ce1e268.|-|
|GRV|gravel|gravel|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for gravel|GRV|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|GRW|greywacke|greywacke|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|None|Lithology type for greywacke|GRW|Shell|-|-|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 6ce1e268.|-|
|GUM|gumbo|gumbo|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for gumbo|GUM|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|GYP|gypsum|gypsum|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for gypsum|GYP|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|HAL|halite|halite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for halite|HAL|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|HOF|hornfels|hornfels|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for hornfels|HOF|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|IGM|impact generated material|impact generated material|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for impact generated material|IGM|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|IGR|igneous rock|igneous rock|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for igneous rock|IGR|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|IMD|impure dolomite|impure dolomite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for impure dolomite|IMD|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|IML|impure limestone|impure limestone|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for impure limestone|IML|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|IPR|intrusive rock (plutonic)|intrusive rock (plutonic)|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for intrusive rock (plutonic)|IPR|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|IRS|iron rich sedimentary rock|iron rich sedimentary rock|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for iron rich sedimentary rock|IRS|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|KMR|kalsilitic and melilitic rocks|kalsilitic and melilitic rocks|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for kalsilitic and melilitic rocks|KMR|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|KOM|komatiitic rock|komatiitic rock|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for komatiitic rock|KOM|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|LAT|latitic rock|latitic rock|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for latitic rock|LAT|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|LBS|lime boundstone|lime boundstone|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for lime boundstone|LBS|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|LFS|lime framestone|lime framestone|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for lime framestone|LFS|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|LGS|lime grainstone|lime grainstone|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for lime grainstone|LGS|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|LIG|lignite|lignite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for lignite|LIG|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|LIS|limestone|limestone|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for limestone|LIS|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|LMS|lime mudstone|lime mudstone|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for lime mudstone|LMS|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|LPS|lime packstone|lime packstone|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for lime packstone|LPS|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|
|LSA|limestone argillaceous|limestone argillaceous|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|None|Lithology type for limestone argillaceous|LSA|Shell|-|-|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 6ce1e268.|-|
|LSD|limestone dolomitic|limestone dolomitic|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|None|Lithology type for limestone dolomitic|LSD|Shell|-|-|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 6ce1e268.|-|
|LSF|limestone fossiliferous|limestone fossiliferous|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|None|Lithology type for limestone fossiliferous|LSF|Shell|-|-|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 6ce1e268.|-|
|LSM|limestone micritic|limestone micritic|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|None|Lithology type for limestone micritic|LSM|Shell|-|-|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 6ce1e268.|-|
|LWS|lime wackestone|lime wackestone|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for lime wackestone|LWS|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 11a01e25.|-|

**_This reference value type contains more than 100 entries and is therefore truncated. See the reference-values repository for the complete list._**

 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# LithologyType.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|
|-----|-----|-----|-----|
| Referred to by | [AbstractGeologicUnitInterpretation.1.0.0](../abstract/AbstractGeologicUnitInterpretation.1.0.0.md) | LithologyTypeID | one |
| Referred to by | [PersistedCollection.1.0.0](../work-product-component/PersistedCollection.1.0.0.md) | MemberIDs[] | many (as array) |
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
 
# E-R Diagram LithologyType
 
![LithologyType.1.0.0](../_diagrams/reference-data/LithologyType.1.0.0.png)
 
 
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