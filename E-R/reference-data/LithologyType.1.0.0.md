<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# LithologyType [Status: Accepted]
Geological description for the type of lithology
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--LithologyType:1.0.0`
* Governance Authorities: osdu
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
|_ancestry_|_[AbstractLegalParentList.1.0.0](../abstract/AbstractLegalParentList.1.0.0.md)_|_object_|_optional_|_Parent List_|_The links to data, which constitute the inputs, from which this record instance is derived. Fragment Description: A list of entity id:version references to record instances recorded in the data platform, from which the current record is derived and from which the legal tags must be derived. This structure is included by the SystemProperties "ancestry", which is part of all OSDU records. Not extensible._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|ancestry.parents[]|[AbstractLegalParentList.1.0.0](../abstract/AbstractLegalParentList.1.0.0.md)|string|optional|Parents|An array of none, one or many entity references of 'direct parents' in the data platform, which mark the current record as a derivative. In contrast to other relationships, the source record version is required. During record creation or update the ancestry.parents[] relationships are used to collect the legal tags from the sources and aggregate them in the legal.legaltags[] array. As a consequence, should e.g., one or more of the legal tags of the source data expire, the access to the derivatives is also terminated. For details, see ComplianceService tutorial, 'Creating derivative Records'.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.\:\%]+:[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|[]|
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

* Status: Published
* Governance: OPEN
* The table below **is truncated** and shows only 100 of total 185 values in the reference-values repository's manifest.


|`id` with prefix `namespace:reference-data--LithologyType:`|Code|Name|NameAlias[].AliasName|NameAlias[].AliasNameTypeID|NameAlias[].DefinitionOrganisationID|Description|AttributionAuthority|AttributionPublication|AttributionRevision|Source|Comment|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|AFR|AFR|alkali feldspar rhyolite|alkali feldspar rhyolite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for alkali feldspar rhyolite|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|AM|AM|amphibolite|amphibolite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for amphibolite|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|AND|AND|andesite|andesite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for andesite|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|ANH|ANH|anhydrite|anhydrite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for anhydrite|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|ANO|ANO|anorthositic rock|anorthositic rock|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for anorthositic rock|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|ANT|ANT|anthracite|anthracite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for anthracite|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|AOB|AOB|alkali olivine basalt|alkali olivine basalt|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for alkali olivine basalt|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|APL|APL|aplite|aplite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for aplite|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|ARE|ARE|arenite|arenite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for arenite|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|ARG|ARG|argillaceous|argillaceous|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for argillaceous|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|ARK|ARK|arkose|arkose|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for arkose|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|BAS|BAS|basalt|basalt|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for basalt|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|BAU|BAU|bauxite|bauxite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for bauxite|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|BIT|BIT|bitumen|bitumen|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|None|Lithology type for bitumen|Shell|-|-|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA b8d71a08.|-|
|BMR|BMR|blueschist metamorphic rock|blueschist metamorphic rock|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for blueschist metamorphic rock|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|BON|BON|boninite|boninite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for boninite|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|BO|BO|boulders|boulders|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|None|Lithology type for boulders|SLB|-|-|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA b8d71a08.|-|
|BRE|BRE|breccia|breccia|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for breccia|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|BSN|BSN|basanite|basanite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for basanite|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|Changed Code from BAS to BSN, accepted by Marcus Apel on Oct182021.|
|BU|BU|bundstone|bundstone|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|None|Lithology type for bundstone|SLB|-|-|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA b8d71a08.|-|
|CAL|CAL|coal|coal|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for coal|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|CAO|CAO|carbonate ooze|carbonate ooze|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for carbonate ooze|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|CAR|CAR|carbonatite|carbonatite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for carbonatite|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|CB|CB|cobbles|cobbles|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|None|Lithology type for cobbles|SLB|-|-|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA b8d71a08.|-|
|CGS|CGS|conglomerate grain supported|conglomerate grain supported|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|None|Lithology type for conglomerate grain supported|EQN|-|-|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA b8d71a08.|-|
|CHA|CHA|chalk|chalk|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for chalk|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|CHE|CHE|chert|chert|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for chert|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|CLA|CLA|clay|clay|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for clay|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|CLS|CLS|claystone|claystone|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for claystone|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|CMS|CMS|conglomerate matrix supported|conglomerate matrix supported|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|None|Lithology type for conglomerate matrix supported|EQN|-|-|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA b8d71a08.|-|
|COA|COA|coal anthracite|coal anthracite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|None|Lithology type for coal anthracite|Shell|-|-|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA b8d71a08.|-|
|COB|COB|coal bituminous|coal bituminous|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|None|Lithology type for coal bituminous|Shell|-|-|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA b8d71a08.|-|
|COL|COL|coal lignite|coal lignite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|None|Lithology type for coal lignite|Shell|-|-|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA b8d71a08.|-|
|CON|CON|conglomerate|conglomerate|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for conglomerate|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|CSH|CSH|clay shale|clay shale|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|None|Lithology type for clay shale|SLB|-|-|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA b8d71a08.|-|
|DAC|DAC|dacite|dacite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for dacite|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|DIA|DIA|diatomite|diatomite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|None|Lithology type for diatomite|SLB|-|-|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA b8d71a08.|-|
|DID|DID|dioritoid|dioritoid|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for dioritoid|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|DIM|DIM|diamictite|diamictite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for diamictite|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|DIO|DIO|diorite|diorite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for diorite|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|DOC|DOC|dolomitic|dolomitic|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for dolomitic|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|DOL|DOL|dolomite|dolomite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for dolomite|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|DOR|DOR|doleritic rock|doleritic rock|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for doleritic rock|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|DOT|DOT|dolerite|basalt dolerite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for dolerite|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|dolerite (RESQML Code = DOT) = Well Planning basalt dolerite (SLB Code = BD) AliasName_1, accepted by Stuart Donaldson on Oct182021.|
|DYS|DYS|dykes sills|dykes sills|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|None|Lithology type for dykes sills|EQN|-|-|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA b8d71a08.|-|
|EAR|EAR|exotic alkaline rock|exotic alkaline rock|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for exotic alkaline rock|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|ECL|ECL|eclogite|eclogite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for eclogite|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|EVA|EVA|evaporites anhydrites|evaporites anhydrites|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|None|Lithology type for evaporites anhydrites|Shell|-|-|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA b8d71a08.|-|
|EVG|EVG|evaporites gypsum|evaporites gypsum|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|None|Lithology type for evaporites gypsum|Shell|-|-|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA b8d71a08.|-|
|EVH|EVH|evaporites halite|evaporites halite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|None|Lithology type for evaporites halite|Shell|-|-|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA b8d71a08.|-|
|EVT|EVT|evaporite|evaporite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|None|Lithology type for evaporite|SLB|-|-|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA b8d71a08.|-|
|FEA|FEA|feldspathic arenite|feldspathic arenite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for feldspathic arenite|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|FES|FES|feldspar|feldspar|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for feldspar|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|FIR|FIR|fragmental igneous rock|fragmental igneous rock|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for fragmental igneous rock|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|FMR|FMR|foliated metamorphic rock|foliated metamorphic rock|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for foliated metamorphic rock|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|FOD|FOD|foid dioritoid|foid dioritoid|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for foid dioritoid|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|FOG|FOG|foid gabbroid|foid gabbroid|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for foid gabbroid|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|FOI|FOI|foidite|foidite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for foidite|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|FOL|FOL|foidolite|foidolite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for foidolite|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|FOS|FOS|foid syenitoid|foid syenitoid|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for foid syenitoid|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|FOT|FOT|foiditoid|foiditoid|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for foiditoid|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|GAB|GAB|gabbro|gabbro|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for gabbro|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|GAD|GAD|gabbroid|gabbroid|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for gabbroid|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|GAR|GAR|gabbroic rock|gabbroic rock|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for gabbroic rock|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|GFI|GFI|fine grained igneous rock|fine grained igneous rock|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for fine grained igneous rock|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|GLA|GLA|glacial till|glacial till|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|None|Lithology type for glacial till|Shell|-|-|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA b8d71a08.|-|
|GLT|GLT|glauconite|glauconite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for glauconite|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|GNA|GNA|gneiss|gneiss|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for gneiss|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|GRA|GRA|granite|granite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for granite|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|GRD|GRD|granodiorite|granodiorite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for granodiorite|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|GRE|GRE|greenstone|greenstone|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for greenstone|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|GRF|GRF|granofels|granofels|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for granofels|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|GRI|GRI|granulite|granulite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for granulite|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|GRN|GRN|grainstone|grainstone|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|None|Lithology type for grainstone|SLB|-|-|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA b8d71a08.|-|
|GRV|GRV|gravel|gravel|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for gravel|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|GRW|GRW|greywacke|greywacke|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|None|Lithology type for greywacke|Shell|-|-|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA b8d71a08.|-|
|GUM|GUM|gumbo|gumbo|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for gumbo|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|GYP|GYP|gypsum|gypsum|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for gypsum|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|HAL|HAL|halite|halite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for halite|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|HOF|HOF|hornfels|hornfels|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for hornfels|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|IGM|IGM|impact generated material|impact generated material|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for impact generated material|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|IGR|IGR|igneous rock|igneous rock|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for igneous rock|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|IMD|IMD|impure dolomite|impure dolomite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for impure dolomite|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|IML|IML|impure limestone|impure limestone|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for impure limestone|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|IPR|IPR|intrusive rock (plutonic)|intrusive rock (plutonic)|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for intrusive rock (plutonic)|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|IRS|IRS|iron rich sedimentary rock|iron rich sedimentary rock|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for iron rich sedimentary rock|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|KMR|KMR|kalsilitic and melilitic rocks|kalsilitic and melilitic rocks|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for kalsilitic and melilitic rocks|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|KOM|KOM|komatiitic rock|komatiitic rock|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for komatiitic rock|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|LAT|LAT|latitic rock|latitic rock|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for latitic rock|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|LBS|LBS|lime boundstone|lime boundstone|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for lime boundstone|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|LFS|LFS|lime framestone|lime framestone|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for lime framestone|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|LGS|LGS|lime grainstone|lime grainstone|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for lime grainstone|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|LIG|LIG|lignite|lignite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for lignite|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|LIS|LIS|limestone|limestone|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for limestone|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|LMS|LMS|lime mudstone|lime mudstone|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for lime mudstone|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|LPS|LPS|lime packstone|lime packstone|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for lime packstone|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|
|LSA|LSA|limestone argillaceous|limestone argillaceous|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|None|Lithology type for limestone argillaceous|Shell|-|-|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA b8d71a08.|-|
|LSD|LSD|limestone dolomitic|limestone dolomitic|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|None|Lithology type for limestone dolomitic|Shell|-|-|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA b8d71a08.|-|
|LSF|LSF|limestone fossiliferous|limestone fossiliferous|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|None|Lithology type for limestone fossiliferous|Shell|-|-|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA b8d71a08.|-|
|LSM|LSM|limestone micritic|limestone micritic|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|None|Lithology type for limestone micritic|Shell|-|-|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA b8d71a08.|-|
|LWS|LWS|lime wackestone|lime wackestone|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Lithology type for lime wackestone|Energistics|RESQML|2.0.1|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA 351a609e.|-|

**_This reference value type contains more than 100 entries and is therefore truncated. See the reference-values repository for the complete list._**

 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# LithologyType.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Referred to by | [AbstractGeologicUnitInterpretation.1.0.0](../abstract/AbstractGeologicUnitInterpretation.1.0.0.md) | LithologyTypeID | one |  |
| Referred to by | [GenericImage.1.0.0](../work-product-component/GenericImage.1.0.0.md) | AssociatedObjectID | one | Untyped relationship |
| Referred to by | [GeoReferencedImage.1.0.0](../work-product-component/GeoReferencedImage.1.0.0.md) | AssociatedObjectID | one | Untyped relationship |
| Referred to by | [PersistedCollection.1.0.0](../work-product-component/PersistedCollection.1.0.0.md) | MemberIDs[] | many (as array) | Untyped relationship |
| Referred to by | [PlannedLithology.1.0.0](../work-product-component/PlannedLithology.1.0.0.md) | GeologyIntervals[].LithologyTypeID | many (as array) |  |
| Referred to by | [PlannedLithology.1.0.0](../work-product-component/PlannedLithology.1.0.0.md) | GeologyIntervals[].LithologyTypeIDs[] | many (as array) |  |
 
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