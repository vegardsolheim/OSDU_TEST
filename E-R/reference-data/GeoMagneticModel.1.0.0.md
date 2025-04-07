<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# GeoMagneticModel [Status: Accepted]
The name of the model used to calculate the geomagnetic field at a given date, location or depth down a wellbore.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--GeoMagneticModel:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M24.2, tag v0.27.2
* Governance Authorities: OSDU
* Reference value type, governance model: OPEN
* Reference value workbook [GeoMagneticModel.1.xlsx](../../ReferenceValues/Published/GeoMagneticModel.1.xlsx)
* Link to &rarr; Proposal workbook [schema-GeoMagneticModel.1.0.0.xlsx](../../Proposals/reference-data/schema-GeoMagneticModel.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema GeoMagneticModel.1.0.0.json](../../Authoring/reference-data/GeoMagneticModel.1.0.0.json)
* Link to &rarr; [Generated Schema GeoMagneticModel.1.0.0.json](../../Generated/reference-data/GeoMagneticModel.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource GeoMagneticModel.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/reference-data/GeoMagneticModel.1.0.0.json)
* Link to &rarr; [Example Record GeoMagneticModel.1.0.0.json](../../Examples/reference-data/GeoMagneticModel.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams GeoMagneticModel


## Outgoing Relationships for GeoMagneticModel

<details><summary>Expand for Outgoing reference-data Relationships for included Fragments</summary>

| Outgoing reference-data Relationships for included Fragments |
|:----:|
| ![AbstractSystemProperties](../_diagrams/FragmentRelations/AbstractSystemProperties.1.0.0.png) |
| ![AbstractCommonResources](../_diagrams/FragmentRelations/AbstractCommonResources.1.0.0.png) |
| ![AbstractReferenceType](../_diagrams/FragmentRelations/AbstractReferenceType.1.0.0.png) |

</details>

![GeoMagneticModel](../_diagrams/reference-data/GeoMagneticModel.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## GeoMagneticModel Referenced by other Entities

![GeoMagneticModel](../_diagrams/reference-data/GeoMagneticModel.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# GeoMagneticModel Properties

## 1. Table of GeoMagneticModel System Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:reference-data\-\-GeoMagneticModel:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--GeoMagneticModel:59a0ec68-b0ae-5674-8b66-42692a90d31c|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--GeoMagneticModel:1.0.0|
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


## 2. Table of GeoMagneticModel Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.0](../abstract/AbstractCommonResources.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 3. Table of GeoMagneticModel Data Properties, Section AbstractReferenceType

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)_|_object_|_optional_|_AbstractReferenceType_|_Generic reference object containing the universal properties of reference data, especially the ones commonly thought of as Types_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.Name|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Name|The name of the entity instance.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|1|(No example)|
|_data.NameAlias[]_|_[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md) [AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)_|_object_|_optional_|_AbstractAliasNames_|_Alternative names, including historical, by which this entity instance is/has been known. Fragment Description: A list of alternative names for an object.  The preferred name is in a separate, scalar property.  It may or may not be repeated in the alias list, though a best practice is to include it if the list is present, but to omit the list if there are no other names.  Note that the abstract entity is an array so the $ref to it is a simple property reference._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_nested_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.NameAlias[].AliasName|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md) [AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Alias Name|Alternative Name value of defined name type for an object.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.NameAlias[].AliasNameTypeID<br> &rarr; [AliasNameType](AliasNameType.1.0.0.md)|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md) [AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Alias Name Type Id|A classification of alias names such as by role played or type of source, such as regulatory name, regulatory code, company code, international standard name, etc.|<code>^[\w\-\.]+:reference-data\-\-AliasNameType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [AliasNameType](AliasNameType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.NameAlias[].DefinitionOrganisationID<br> &rarr; [reference-data--StandardsOrganisation](StandardsOrganisation.1.0.0.md)<br> &rarr; [master-data--Organisation](../master-data/Organisation.1.2.0.md)|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md) [AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Definition Organisation Id|The StandardsOrganisation (reference-data) or Organisation (master-data) that provided the name (the source).|<code>^[\w\-\.]+:(reference-data\-\-StandardsOrganisation&#124;master-data\-\-Organisation):[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [reference-data--StandardsOrganisation](StandardsOrganisation.1.0.0.md) &rarr; [master-data--Organisation](../master-data/Organisation.1.2.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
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


## 4. Table of GeoMagneticModel Data Properties, Section IndividualProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 5. Table of GeoMagneticModel Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Reference Values for GeoMagneticModel

* Status: Published
* Governance: OPEN
* The table below shows all 56 values in the reference-values repository's manifest.
* Link to the full reference value manifest for &rarr; [GeoMagneticModel](../../ReferenceValues/Manifests/reference-data/OPEN/GeoMagneticModel.1.json).
* Link to the reference value workbook for &rarr; [GeoMagneticModel.1.xlsx](../../ReferenceValues/Published/GeoMagneticModel.1.xlsx).

|`id` with prefix `namespace:reference-data--GeoMagneticModel:`|Code|Name|NameAlias|Description|ID|AttributionAuthority|AttributionPublication|AttributionRevision|Source|CommitDate|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|BGGM2000|BGGM2000|BGGM 2000|-|British Geological Survey Global Geomagnetic Model 2000|BGGM2000|British Geological Survey (BGS)|https://geomag.bgs.ac.uk/data_service/directionaldrilling/bggm.html|2000|Workbook ReferenceValues/Published/GeoMagneticModel.1.xlsx; commit SHA e3ae7f79.|2024-07-04T12:33:51+00:00|
|BGGM2001|BGGM2001|BGGM 2001|-|British Geological Survey Global Geomagnetic Model 2001|BGGM2001|British Geological Survey (BGS)|https://geomag.bgs.ac.uk/data_service/directionaldrilling/bggm.html|2001|Workbook ReferenceValues/Published/GeoMagneticModel.1.xlsx; commit SHA e3ae7f79.|2024-07-04T12:33:51+00:00|
|BGGM2002|BGGM2002|BGGM 2002|-|British Geological Survey Global Geomagnetic Model 2002|BGGM2002|British Geological Survey (BGS)|https://geomag.bgs.ac.uk/data_service/directionaldrilling/bggm.html|2002|Workbook ReferenceValues/Published/GeoMagneticModel.1.xlsx; commit SHA e3ae7f79.|2024-07-04T12:33:51+00:00|
|BGGM2003|BGGM2003|BGGM 2003|-|British Geological Survey Global Geomagnetic Model 2003|BGGM2003|British Geological Survey (BGS)|https://geomag.bgs.ac.uk/data_service/directionaldrilling/bggm.html|2003|Workbook ReferenceValues/Published/GeoMagneticModel.1.xlsx; commit SHA e3ae7f79.|2024-07-04T12:33:51+00:00|
|BGGM2004|BGGM2004|BGGM 2004|-|British Geological Survey Global Geomagnetic Model 2004|BGGM2004|British Geological Survey (BGS)|https://geomag.bgs.ac.uk/data_service/directionaldrilling/bggm.html|2004|Workbook ReferenceValues/Published/GeoMagneticModel.1.xlsx; commit SHA e3ae7f79.|2024-07-04T12:33:51+00:00|
|BGGM2005|BGGM2005|BGGM 2005|-|British Geological Survey Global Geomagnetic Model 2005|BGGM2005|British Geological Survey (BGS)|https://geomag.bgs.ac.uk/data_service/directionaldrilling/bggm.html|2005|Workbook ReferenceValues/Published/GeoMagneticModel.1.xlsx; commit SHA e3ae7f79.|2024-07-04T12:33:51+00:00|
|BGGM2006|BGGM2006|BGGM 2006|-|British Geological Survey Global Geomagnetic Model 2006|BGGM2006|British Geological Survey (BGS)|https://geomag.bgs.ac.uk/data_service/directionaldrilling/bggm.html|2006|Workbook ReferenceValues/Published/GeoMagneticModel.1.xlsx; commit SHA e3ae7f79.|2024-07-04T12:33:51+00:00|
|BGGM2007|BGGM2007|BGGM 2007|-|British Geological Survey Global Geomagnetic Model 2007|BGGM2007|British Geological Survey (BGS)|https://geomag.bgs.ac.uk/data_service/directionaldrilling/bggm.html|2007|Workbook ReferenceValues/Published/GeoMagneticModel.1.xlsx; commit SHA e3ae7f79.|2024-07-04T12:33:51+00:00|
|BGGM2008|BGGM2008|BGGM 2008|-|British Geological Survey Global Geomagnetic Model 2008|BGGM2008|British Geological Survey (BGS)|https://geomag.bgs.ac.uk/data_service/directionaldrilling/bggm.html|2008|Workbook ReferenceValues/Published/GeoMagneticModel.1.xlsx; commit SHA e3ae7f79.|2024-07-04T12:33:51+00:00|
|BGGM2009|BGGM2009|BGGM 2009|-|British Geological Survey Global Geomagnetic Model 2009|BGGM2009|British Geological Survey (BGS)|https://geomag.bgs.ac.uk/data_service/directionaldrilling/bggm.html|2009|Workbook ReferenceValues/Published/GeoMagneticModel.1.xlsx; commit SHA e3ae7f79.|2024-07-04T12:33:51+00:00|
|BGGM2010|BGGM2010|BGGM 2010|-|British Geological Survey Global Geomagnetic Model 2010|BGGM2010|British Geological Survey (BGS)|https://geomag.bgs.ac.uk/data_service/directionaldrilling/bggm.html|2010|Workbook ReferenceValues/Published/GeoMagneticModel.1.xlsx; commit SHA e3ae7f79.|2024-07-04T12:33:51+00:00|
|BGGM2011|BGGM2011|BGGM 2011|-|British Geological Survey Global Geomagnetic Model 2011|BGGM2011|British Geological Survey (BGS)|https://geomag.bgs.ac.uk/data_service/directionaldrilling/bggm.html|2011|Workbook ReferenceValues/Published/GeoMagneticModel.1.xlsx; commit SHA e3ae7f79.|2024-07-04T12:33:51+00:00|
|BGGM2012|BGGM2012|BGGM 2012|-|British Geological Survey Global Geomagnetic Model 2012|BGGM2012|British Geological Survey (BGS)|https://geomag.bgs.ac.uk/data_service/directionaldrilling/bggm.html|2012|Workbook ReferenceValues/Published/GeoMagneticModel.1.xlsx; commit SHA e3ae7f79.|2024-07-04T12:33:51+00:00|
|BGGM2013|BGGM2013|BGGM 2013|-|British Geological Survey Global Geomagnetic Model 2013|BGGM2013|British Geological Survey (BGS)|https://geomag.bgs.ac.uk/data_service/directionaldrilling/bggm.html|2013|Workbook ReferenceValues/Published/GeoMagneticModel.1.xlsx; commit SHA e3ae7f79.|2024-07-04T12:33:51+00:00|
|BGGM2014|BGGM2014|BGGM 2014|-|British Geological Survey Global Geomagnetic Model 2014|BGGM2014|British Geological Survey (BGS)|https://geomag.bgs.ac.uk/data_service/directionaldrilling/bggm.html|2014|Workbook ReferenceValues/Published/GeoMagneticModel.1.xlsx; commit SHA e3ae7f79.|2024-07-04T12:33:51+00:00|
|BGGM2015|BGGM2015|BGGM 2015|-|British Geological Survey Global Geomagnetic Model 2015|BGGM2015|British Geological Survey (BGS)|https://geomag.bgs.ac.uk/data_service/directionaldrilling/bggm.html|2015|Workbook ReferenceValues/Published/GeoMagneticModel.1.xlsx; commit SHA e3ae7f79.|2024-07-04T12:33:51+00:00|
|BGGM2016|BGGM2016|BGGM 2016|-|British Geological Survey Global Geomagnetic Model 2016|BGGM2016|British Geological Survey (BGS)|https://geomag.bgs.ac.uk/data_service/directionaldrilling/bggm.html|2016|Workbook ReferenceValues/Published/GeoMagneticModel.1.xlsx; commit SHA e3ae7f79.|2024-07-04T12:33:51+00:00|
|BGGM2017|BGGM2017|BGGM 2017|-|British Geological Survey Global Geomagnetic Model 2017|BGGM2017|British Geological Survey (BGS)|https://geomag.bgs.ac.uk/data_service/directionaldrilling/bggm.html|2017|Workbook ReferenceValues/Published/GeoMagneticModel.1.xlsx; commit SHA e3ae7f79.|2024-07-04T12:33:51+00:00|
|BGGM2018|BGGM2018|BGGM 2018|-|British Geological Survey Global Geomagnetic Model 2018|BGGM2018|British Geological Survey (BGS)|https://geomag.bgs.ac.uk/data_service/directionaldrilling/bggm.html|2018|Workbook ReferenceValues/Published/GeoMagneticModel.1.xlsx; commit SHA e3ae7f79.|2024-07-04T12:33:51+00:00|
|BGGM2019|BGGM2019|BGGM 2019|-|British Geological Survey Global Geomagnetic Model 2019|BGGM2019|British Geological Survey (BGS)|https://geomag.bgs.ac.uk/data_service/directionaldrilling/bggm.html|2019|Workbook ReferenceValues/Published/GeoMagneticModel.1.xlsx; commit SHA e3ae7f79.|2024-07-04T12:33:51+00:00|
|BGGM2020|BGGM2020|BGGM 2020|-|British Geological Survey Global Geomagnetic Model 2020|BGGM2020|British Geological Survey (BGS)|https://geomag.bgs.ac.uk/data_service/directionaldrilling/bggm.html|2020|Workbook ReferenceValues/Published/GeoMagneticModel.1.xlsx; commit SHA e3ae7f79.|2024-07-04T12:33:51+00:00|
|BGGM2021|BGGM2021|BGGM 2021|-|British Geological Survey Global Geomagnetic Model 2021|BGGM2021|British Geological Survey (BGS)|https://geomag.bgs.ac.uk/data_service/directionaldrilling/bggm.html|2021|Workbook ReferenceValues/Published/GeoMagneticModel.1.xlsx; commit SHA e3ae7f79.|2024-07-04T12:33:51+00:00|
|BGGM2022|BGGM2022|BGGM 2022|-|British Geological Survey Global Geomagnetic Model 2022|BGGM2022|British Geological Survey (BGS)|https://geomag.bgs.ac.uk/data_service/directionaldrilling/bggm.html|2022|Workbook ReferenceValues/Published/GeoMagneticModel.1.xlsx; commit SHA e3ae7f79.|2024-07-04T12:33:51+00:00|
|BGGM2023|BGGM2023|BGGM 2023|-|British Geological Survey Global Geomagnetic Model 2023|BGGM2023|British Geological Survey (BGS)|https://geomag.bgs.ac.uk/data_service/directionaldrilling/bggm.html|2023|Workbook ReferenceValues/Published/GeoMagneticModel.1.xlsx; commit SHA e3ae7f79.|2024-07-04T12:33:51+00:00|
|BGGM2024|BGGM2024|BGGM 2024|-|British Geological Survey Global Geomagnetic Model 2024|BGGM2024|British Geological Survey (BGS)|https://geomag.bgs.ac.uk/data_service/directionaldrilling/bggm.html|2024|Workbook ReferenceValues/Published/GeoMagneticModel.1.xlsx; commit SHA e3ae7f79.|2024-07-04T12:33:51+00:00|
|BGGM95|BGGM95|BGGM 1995|-|British Geological Survey Global Geomagnetic Model 1995|BGGM95|British Geological Survey (BGS)|https://geomag.bgs.ac.uk/data_service/directionaldrilling/bggm.html|1995|Workbook ReferenceValues/Published/GeoMagneticModel.1.xlsx; commit SHA e3ae7f79.|2024-07-04T12:33:51+00:00|
|BGGM96|BGGM96|BGGM 1996|-|British Geological Survey Global Geomagnetic Model 1996|BGGM96|British Geological Survey (BGS)|https://geomag.bgs.ac.uk/data_service/directionaldrilling/bggm.html|1996|Workbook ReferenceValues/Published/GeoMagneticModel.1.xlsx; commit SHA e3ae7f79.|2024-07-04T12:33:51+00:00|
|BGGM97|BGGM97|BGGM 1997|-|British Geological Survey Global Geomagnetic Model 1997|BGGM97|British Geological Survey (BGS)|https://geomag.bgs.ac.uk/data_service/directionaldrilling/bggm.html|1997|Workbook ReferenceValues/Published/GeoMagneticModel.1.xlsx; commit SHA e3ae7f79.|2024-07-04T12:33:51+00:00|
|BGGM98|BGGM98|BGGM 1998|-|British Geological Survey Global Geomagnetic Model 1998|BGGM98|British Geological Survey (BGS)|https://geomag.bgs.ac.uk/data_service/directionaldrilling/bggm.html|1998|Workbook ReferenceValues/Published/GeoMagneticModel.1.xlsx; commit SHA e3ae7f79.|2024-07-04T12:33:51+00:00|
|BGGM99|BGGM99|BGGM 1999|-|British Geological Survey Global Geomagnetic Model 1999|BGGM99|British Geological Survey (BGS)|https://geomag.bgs.ac.uk/data_service/directionaldrilling/bggm.html|1999|Workbook ReferenceValues/Published/GeoMagneticModel.1.xlsx; commit SHA e3ae7f79.|2024-07-04T12:33:51+00:00|
|HDGM2014|HDGM2014|HDGM-2014|-|High Definition Geomagnetic Model 2014|HDGM2014|US NCEI NOAA|https://www.ncei.noaa.gov/products/high-definition-geomagnetic-model|2014|Workbook ReferenceValues/Published/GeoMagneticModel.1.xlsx; commit SHA e3ae7f79.|2024-07-04T12:33:51+00:00|
|HDGM2015|HDGM2015|HDGM-2015|-|High Definition Geomagnetic Model 2015|HDGM2015|US NCEI NOAA|https://www.ncei.noaa.gov/products/high-definition-geomagnetic-model|2015|Workbook ReferenceValues/Published/GeoMagneticModel.1.xlsx; commit SHA e3ae7f79.|2024-07-04T12:33:51+00:00|
|HDGM2016|HDGM2016|HDGM-2016|-|High Definition Geomagnetic Model 2016|HDGM2016|US NCEI NOAA|https://www.ncei.noaa.gov/products/high-definition-geomagnetic-model|2016|Workbook ReferenceValues/Published/GeoMagneticModel.1.xlsx; commit SHA e3ae7f79.|2024-07-04T12:33:51+00:00|
|HDGM2017|HDGM2017|HDGM-2017|-|High Definition Geomagnetic Model 2017|HDGM2017|US NCEI NOAA|https://www.ncei.noaa.gov/products/high-definition-geomagnetic-model|2017|Workbook ReferenceValues/Published/GeoMagneticModel.1.xlsx; commit SHA e3ae7f79.|2024-07-04T12:33:51+00:00|
|HDGM2018|HDGM2018|HDGM-2018|-|High Definition Geomagnetic Model 2018|HDGM2018|US NCEI NOAA|https://www.ncei.noaa.gov/products/high-definition-geomagnetic-model|2018|Workbook ReferenceValues/Published/GeoMagneticModel.1.xlsx; commit SHA e3ae7f79.|2024-07-04T12:33:51+00:00|
|HDGM2019|HDGM2019|HDGM-2019|-|High Definition Geomagnetic Model 2019|HDGM2019|US NCEI NOAA|https://www.ncei.noaa.gov/products/high-definition-geomagnetic-model|2019|Workbook ReferenceValues/Published/GeoMagneticModel.1.xlsx; commit SHA e3ae7f79.|2024-07-04T12:33:51+00:00|
|HDGM2020|HDGM2020|HDGM-2020|-|High Definition Geomagnetic Model 2020|HDGM2020|US NCEI NOAA|https://www.ncei.noaa.gov/products/high-definition-geomagnetic-model|2020|Workbook ReferenceValues/Published/GeoMagneticModel.1.xlsx; commit SHA e3ae7f79.|2024-07-04T12:33:51+00:00|
|HDGM2021|HDGM2021|HDGM-2021|-|High Definition Geomagnetic Model 2021|HDGM2021|US NCEI NOAA|https://www.ncei.noaa.gov/products/high-definition-geomagnetic-model|2021|Workbook ReferenceValues/Published/GeoMagneticModel.1.xlsx; commit SHA e3ae7f79.|2024-07-04T12:33:51+00:00|
|HDGM2022|HDGM2022|HDGM-2022|-|High Definition Geomagnetic Model 2022|HDGM2022|US NCEI NOAA|https://www.ncei.noaa.gov/products/high-definition-geomagnetic-model|2022|Workbook ReferenceValues/Published/GeoMagneticModel.1.xlsx; commit SHA e3ae7f79.|2024-07-04T12:33:51+00:00|
|HDGM2023|HDGM2023|HDGM-2023|-|High Definition Geomagnetic Model 2023|HDGM2023|US NCEI NOAA|https://www.ncei.noaa.gov/products/high-definition-geomagnetic-model|2023|Workbook ReferenceValues/Published/GeoMagneticModel.1.xlsx; commit SHA e3ae7f79.|2024-07-04T12:33:51+00:00|
|HDGM2024|HDGM2024|HDGM-2024|-|High Definition Geomagnetic Model 2024|HDGM2024|US NCEI NOAA|https://www.ncei.noaa.gov/products/high-definition-geomagnetic-model|2024|Workbook ReferenceValues/Published/GeoMagneticModel.1.xlsx; commit SHA e3ae7f79.|2024-07-04T12:33:51+00:00|
|HDGM|HDGM|HDGM|-|High Definition Geomagnetic Model (Undifferentiated)|HDGM|US NCEI NOAA|https://www.ncei.noaa.gov/products/high-definition-geomagnetic-model|-|Workbook ReferenceValues/Published/GeoMagneticModel.1.xlsx; commit SHA e3ae7f79.|2024-07-04T12:33:51+00:00|
|IGRF2000|IGRF2000|IGRF 2000|-|International Geomagnetic Reference Field 2000 (IGRF-8)|IGRF2000|IAGA|https://www.ngdc.noaa.gov/IAGA/vmod/prevmodels/IGRFGEN8.DAT|2000|Workbook ReferenceValues/Published/GeoMagneticModel.1.xlsx; commit SHA e3ae7f79.|2024-07-04T12:33:51+00:00|
|IGRF2005|IGRF2005|IGRF 2005|-|International Geomagnetic Reference Field 2005 (IGRF-10)|IGRF2005|IAGA|https://www.ngdc.noaa.gov/IAGA/vmod/coeffs/igrf10coeffs.txt|2005|Workbook ReferenceValues/Published/GeoMagneticModel.1.xlsx; commit SHA e3ae7f79.|2024-07-04T12:33:51+00:00|
|IGRF2010|IGRF2010|IGRF 2010|-|International Geomagnetic Reference Field 2010 (IGRF-11)|IGRF2010|IAGA|https://www.ngdc.noaa.gov/IAGA/vmod/coeffs/igrf11coeffs.txt|2010|Workbook ReferenceValues/Published/GeoMagneticModel.1.xlsx; commit SHA e3ae7f79.|2024-07-04T12:33:51+00:00|
|IGRF2015|IGRF2015|IGRF 2015|-|International Geomagnetic Reference Field 2015 (IGRF-12)|IGRF2015|IAGA|https://www.ngdc.noaa.gov/IAGA/vmod/coeffs/igrf12coeffs.txt|2015|Workbook ReferenceValues/Published/GeoMagneticModel.1.xlsx; commit SHA e3ae7f79.|2024-07-04T12:33:51+00:00|
|IGRF2020|IGRF2020|IGRF 2020|-|International Geomagnetic Reference Field 2020 (IGRF-13)|IGRF2020|IAGA|https://www.ngdc.noaa.gov/IAGA/vmod/igrf.html, https://www.ngdc.noaa.gov/IAGA/vmod/coeffs/igrf13coeffs.txt|2020|Workbook ReferenceValues/Published/GeoMagneticModel.1.xlsx; commit SHA e3ae7f79.|2024-07-04T12:33:51+00:00|
|IGRF90|IGRF90|IGRF 1990|-|International Geomagnetic Reference Field 1990 (IGRF-6)|IGRF90|IAGA|https://www.ngdc.noaa.gov/IAGA/vmod/prevmodels/IGRFGEN6.DAT|1990|Workbook ReferenceValues/Published/GeoMagneticModel.1.xlsx; commit SHA e3ae7f79.|2024-07-04T12:33:51+00:00|
|IGRF95|IGRF95|IGRF 1995|-|International Geomagnetic Reference Field 1995 (IGRF-7)|IGRF95|IAGA|https://www.ngdc.noaa.gov/IAGA/vmod/prevmodels/IGRFGEN7.DAT|1995|Workbook ReferenceValues/Published/GeoMagneticModel.1.xlsx; commit SHA e3ae7f79.|2024-07-04T12:33:51+00:00|
|UserDefined|UserDefined|User Defined|-|User Defined|UserDefined|-|-|-|Workbook ReferenceValues/Published/GeoMagneticModel.1.xlsx; commit SHA e3ae7f79.|2024-07-04T12:33:51+00:00|
|WMM2010|WMM2010|WMM 2010|-|World Magnetic Model 2010|WMM2010|BGS, US NCEI NOAA|https://www.ngdc.noaa.gov/geomag/WMM/data/WMMReports/WMM2010_Report.pdf|2010|Workbook ReferenceValues/Published/GeoMagneticModel.1.xlsx; commit SHA e3ae7f79.|2024-07-04T12:33:51+00:00|
|WMM2015|WMM2015|WMM 2015|-|World Magnetic Model 2015|WMM2015|BGS, US NCEI NOAA|https://www.ngdc.noaa.gov/geomag/WMM/data/WMMReports/WMM2015_Report.pdf|2015|Workbook ReferenceValues/Published/GeoMagneticModel.1.xlsx; commit SHA e3ae7f79.|2024-07-04T12:33:51+00:00|
|WMM2020|WMM2020|WMM 2020|-|World Magnetic Model 2020|WMM2020|BGS, US NCEI NOAA, US NGA|https://www.ncei.noaa.gov/products/world-magnetic-model, https://www.nga.mil/resources/World_Magnetic_Model_2020.html|2020|Workbook ReferenceValues/Published/GeoMagneticModel.1.xlsx; commit SHA e3ae7f79.|2024-07-04T12:33:51+00:00|
|WMM_2000|WMM_2000|WMM 2000|-|World Magnetic Model 2000|WMM_2000|BGS, US NCEI NOAA|https://www.ngdc.noaa.gov/geomag/WMM/data/WMMReports/wmm2000.pdf|2000|Workbook ReferenceValues/Published/GeoMagneticModel.1.xlsx; commit SHA e3ae7f79.|2024-07-04T12:33:51+00:00|
|WMM_2005|WMM_2005|WMM 2005|-|World Magnetic Model 2005|WMM_2005|BGS, US NCEI NOAA|https://www.ngdc.noaa.gov/geomag/WMM/data/WMMReports/TRWMM_2005.pdf|2005|Workbook ReferenceValues/Published/GeoMagneticModel.1.xlsx; commit SHA e3ae7f79.|2024-07-04T12:33:51+00:00|
|WMM_95|WMM_95|WMM 1995|-|World Magnetic Model 1995|WMM_95|BGS, US NCEI NOAA|https://www.ngdc.noaa.gov/geomag/WMM/data/WMMReports/WMM_BR95.pdf|1995|Workbook ReferenceValues/Published/GeoMagneticModel.1.xlsx; commit SHA e3ae7f79.|2024-07-04T12:33:51+00:00|


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# GeoMagneticModel.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Referred to by | [WellboreTrajectory.1.4.0](../work-product-component/WellboreTrajectory.1.4.0.md) | GeoMagneticModelID | one |  |

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# GeoMagneticModel.1.0.0 Usage (Untyped References)

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Referred to by | [AbstractReferenceValueUpgrade.1.0.0](../abstract/AbstractReferenceValueUpgrade.1.0.0.md) | LookUp.AnyReferenceDataRecordID.SupersededBy | one | Untyped relationship |
| Referred to by | [AbstractReferenceValueUpgrade.2.0.0](../abstract/AbstractReferenceValueUpgrade.2.0.0.md) | LookUp.AnyReferenceDataRecordID.SupersededBy | one | Untyped relationship |
| Referred to by | [AdditionalSpatialLocations.1.0.0](../work-product-component/AdditionalSpatialLocations.1.0.0.md) | AugmentedRecordID | one | Untyped relationship |
| Referred to by | [DataQuality.1.2.0](../work-product-component/DataQuality.1.2.0.md) | EvaluatedRecordID | one | Untyped relationship |
| Referred to by | [DataQuality.1.3.0](../work-product-component/DataQuality.1.3.0.md) | EvaluatedRecordID | one | Untyped relationship |
| Referred to by | [DataQuality.2.0.0](../work-product-component/DataQuality.2.0.0.md) | EvaluatedRecordID | one | Untyped relationship |
| Referred to by | [ExternalReferenceValueMapping.1.0.0](ExternalReferenceValueMapping.1.0.0.md) | SimpleMap.ReferenceValueID | one | Untyped relationship |
| Referred to by | [ExternalReferenceValueMapping.1.0.0](ExternalReferenceValueMapping.1.0.0.md) | ComplexMappings[].ReferenceValueID | one | Untyped relationship |
| Referred to by | [GenericImage.1.0.0](../work-product-component/GenericImage.1.0.0.md) | AssociatedObjectID | one | Untyped relationship |
| Referred to by | [GenericImage.1.1.0](../work-product-component/GenericImage.1.1.0.md) | AssociatedObjectID | one | Untyped relationship |
| Referred to by | [GenericImage.1.2.0](../work-product-component/GenericImage.1.2.0.md) | AssociatedObjectID | one | Untyped relationship |
| Referred to by | [GeoReferencedImage.1.0.0](../work-product-component/GeoReferencedImage.1.0.0.md) | AssociatedObjectID | one | Untyped relationship |
| Referred to by | [PersistedCollection.1.0.0](../work-product-component/PersistedCollection.1.0.0.md) | MemberIDs[] | many (as array) | Untyped relationship |
| Referred to by | [PersistedCollection.1.1.0](../work-product-component/PersistedCollection.1.1.0.md) | MemberIDs[] | many (as array) | Untyped relationship |
| Referred to by | [PersistedCollection.1.2.0](../work-product-component/PersistedCollection.1.2.0.md) | MemberIDs[] | many (as array) | Untyped relationship |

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
_**Copyright 2024, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._