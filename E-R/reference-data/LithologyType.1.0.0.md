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


|`id` with prefix `namespace:reference-data--LithologyType:`|Name|NameAlias[].AliasName|NameAlias[].AliasNameTypeID|NameAlias[].DefinitionOrganisationID|AttributionAuthority|AttributionPublication|AttributionRevision|Code|Source|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|alkali%20feldspar%20rhyolite|alkali feldspar rhyolite|alkali feldspar rhyolite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|alkali feldspar rhyolite|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|alkali%20olivine%20basalt|alkali olivine basalt|alkali olivine basalt|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|alkali olivine basalt|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|amphibolite|amphibolite|amphibolite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|amphibolite|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|andesite|andesite|andesite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|andesite|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|anhydrite|anhydrite|anhydrite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|anhydrite|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|anorthositic%20rock|anorthositic rock|anorthositic rock|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|anorthositic rock|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|anthracite|anthracite|anthracite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|anthracite|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|aplite|aplite|aplite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|aplite|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|arenite|arenite|arenite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|arenite|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|argillaceous|argillaceous|argillaceous|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|argillaceous|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|arkose|arkose|arkose|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|arkose|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|basalt|basalt|basalt|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|basalt|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|basanite|basanite|basanite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|basanite|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|bauxite|bauxite|bauxite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|bauxite|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|bituminous%20coal|bituminous coal|bituminous coal|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|bituminous coal|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|blueschist%20metamorphic%20rock|blueschist metamorphic rock|blueschist metamorphic rock|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|blueschist metamorphic rock|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|boninite|boninite|boninite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|boninite|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|breccia|breccia|breccia|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|breccia|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|carbonate%20ooze|carbonate ooze|carbonate ooze|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|carbonate ooze|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|carbonatite|carbonatite|carbonatite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|carbonatite|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|chalk|chalk|chalk|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|chalk|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|chert|chert|chert|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|chert|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|claystone|claystone|claystone|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|claystone|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|clay|clay|clay|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|clay|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|coal|coal|coal|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|coal|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|conglomerate|conglomerate|conglomerate|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|conglomerate|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|dacite|dacite|dacite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|dacite|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|diabase|diabase|diabase|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|diabase|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|diamictite|diamictite|diamictite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|diamictite|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|diorite|diorite|diorite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|diorite|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|dioritoid|dioritoid|dioritoid|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|dioritoid|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|doleritic%20rock|doleritic rock|doleritic rock|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|doleritic rock|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|dolomite|dolomite|dolomite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|dolomite|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|dolomitic|dolomitic|dolomitic|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|dolomitic|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|eclogite|eclogite|eclogite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|eclogite|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|exotic%20alkaline%20rock|exotic alkaline rock|exotic alkaline rock|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|exotic alkaline rock|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|feldspar|feldspar|feldspar|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|feldspar|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|feldspathic%20arenite|feldspathic arenite|feldspathic arenite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|feldspathic arenite|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|fine%20grained%20igneous%20rock|fine grained igneous rock|fine grained igneous rock|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|fine grained igneous rock|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|foid%20dioritoid|foid dioritoid|foid dioritoid|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|foid dioritoid|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|foid%20gabbroid|foid gabbroid|foid gabbroid|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|foid gabbroid|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|foid%20syenitoid|foid syenitoid|foid syenitoid|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|foid syenitoid|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|foidite|foidite|foidite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|foidite|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|foiditoid|foiditoid|foiditoid|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|foiditoid|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|foidolite|foidolite|foidolite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|foidolite|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|foliated%20metamorphic%20rock|foliated metamorphic rock|foliated metamorphic rock|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|foliated metamorphic rock|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|fragmental%20igneous%20rock|fragmental igneous rock|fragmental igneous rock|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|fragmental igneous rock|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|gabbroic%20rock|gabbroic rock|gabbroic rock|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|gabbroic rock|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|gabbroid|gabbroid|gabbroid|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|gabbroid|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|gabbro|gabbro|gabbro|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|gabbro|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|glauconite|glauconite|glauconite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|glauconite|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|gneiss|gneiss|gneiss|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|gneiss|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|granite|granite|granite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|granite|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|granodiorite|granodiorite|granodiorite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|granodiorite|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|granofels|granofels|granofels|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|granofels|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|granulite|granulite|granulite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|granulite|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|gravel|gravel|gravel|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|gravel|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|greenstone|greenstone|greenstone|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|greenstone|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|gumbo|gumbo|gumbo|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|gumbo|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|gypsum|gypsum|gypsum|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|gypsum|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|halite|halite|halite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|halite|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|hornfels|hornfels|hornfels|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|hornfels|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|igneous%20rock|igneous rock|igneous rock|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|igneous rock|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|impact%20generated%20material|impact generated material|impact generated material|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|impact generated material|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|impure%20dolomite|impure dolomite|impure dolomite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|impure dolomite|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|impure%20limestone|impure limestone|impure limestone|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|impure limestone|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|intrusive%20rock%20%28plutonic%29|intrusive rock (plutonic)|intrusive rock (plutonic)|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|intrusive rock (plutonic)|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|iron%20rich%20sedimentary%20rock|iron rich sedimentary rock|iron rich sedimentary rock|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|iron rich sedimentary rock|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|kalsilitic%20and%20melilitic%20rocks|kalsilitic and melilitic rocks|kalsilitic and melilitic rocks|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|kalsilitic and melilitic rocks|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|komatiitic%20rock|komatiitic rock|komatiitic rock|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|komatiitic rock|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|latitic%20rock|latitic rock|latitic rock|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|latitic rock|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|lignite|lignite|lignite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|lignite|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|lime%20boundstone|lime boundstone|lime boundstone|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|lime boundstone|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|lime%20framestone|lime framestone|lime framestone|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|lime framestone|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|lime%20grainstone|lime grainstone|lime grainstone|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|lime grainstone|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|lime%20mudstone|lime mudstone|lime mudstone|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|lime mudstone|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|lime%20packstone|lime packstone|lime packstone|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|lime packstone|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|lime%20wackestone|lime wackestone|lime wackestone|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|lime wackestone|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|limestone|limestone|limestone|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|limestone|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|marble|marble|marble|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|marble|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|marl|marl|marl|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|marl|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|metamorphic%20rock|metamorphic rock|metamorphic rock|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|metamorphic rock|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|mica%20schist|mica schist|mica schist|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|mica schist|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|migmatite|migmatite|migmatite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|migmatite|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|monzogabbro|monzogabbro|monzogabbro|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|monzogabbro|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|mudstone|mudstone|mudstone|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|mudstone|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|mud|mud|mud|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|mud|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|mylonitic%20rock|mylonitic rock|mylonitic rock|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|mylonitic rock|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|no%20description|no description|no description|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|no description|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|no%20sample|no sample|no sample|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|no sample|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|ooze|ooze|ooze|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|ooze|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|ophiolite|ophiolite|ophiolite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|ophiolite|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|organic%20bearing%20mudstone|organic bearing mudstone|organic bearing mudstone|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|organic bearing mudstone|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|peat|peat|peat|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|peat|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|pegmatite|pegmatite|pegmatite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|pegmatite|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|peridotite|peridotite|peridotite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|peridotite|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|phaneritic%20igneous%20rock|phaneritic igneous rock|phaneritic igneous rock|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|phaneritic igneous rock|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|phonolite|phonolite|phonolite|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|phonolite|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|phonolitoid|phonolitoid|phonolitoid|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|phonolitoid|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|phosphate%20rock|phosphate rock|phosphate rock|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|phosphate rock|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|
|phosphate|phosphate|phosphate|{{NAMESPACE}}:reference-data--AliasNameType:IndustryCode:|{{NAMESPACE}}:reference-data--StandardsOrganisation:Energistics%20RESQML%20201:|Energistics|RESQML|2|phosphate|Workbook Authoring/LithologyType.1.0.0.xlsx; commit SHA e4fcb84f.|

**_This reference value type contains more than 100 entries and is therefore truncated. See the reference-values repository for the complete list._**

 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# LithologyType.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|
|-----|-----|-----|-----|
| Referred to by | [PersistedCollection.1.0.0](../work-product-component/PersistedCollection.1.0.0.md) | MemberIDs[] | many (as array) |
| Referred to by | [PlannedLithology.1.0.0](../work-product-component/PlannedLithology.1.0.0.md) | GeologyIntervals[].LithologyTypeID | many (as array) |
| Referred to by | [PlannedLithology.1.0.0](../work-product-component/PlannedLithology.1.0.0.md) | GeologyIntervals[].LithologyTypeIDs[] | many (as array) |
 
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