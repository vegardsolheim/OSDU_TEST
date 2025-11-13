<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# OperationsReport [Status: Accepted]
Information about a series of drilling activities.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:master-data--OperationsReport:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M10, tag v0.13.0
* Governance Authorities: OSDU
* **Superseded by** &rarr; [`osdu:wks:master-data--OperationsReport:1.1.0`](OperationsReport.1.1.0.md); **latest version**  &rarr; [`osdu:wks:work-product-component--WellOperationsReport:2.0.0`](../work-product-component/WellOperationsReport.2.0.0.md)
* **Migration Guide (M14)** [`osdu:wks:master-data--OperationsReport:1.0.0` &rarr; `osdu:wks:master-data--OperationsReport:1.1.0`](../../Guides/MigrationGuides/M14/OperationsReport.1.0.0.md)
* Link to &rarr; Proposal workbook [OperationsReport.1.0.0.xlsx](../../Proposals/master-data/OperationsReport.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema OperationsReport.1.0.0.json](../../Authoring/master-data/OperationsReport.1.0.0.json)
* Link to &rarr; [Generated Schema OperationsReport.1.0.0.json](../../Generated/master-data/OperationsReport.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource OperationsReport.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/master-data/OperationsReport.1.0.0.json)
* Link to &rarr; [Example Record OperationsReport.1.0.0.json](../../Examples/master-data/OperationsReport.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams OperationsReport


## Outgoing Relationships for OperationsReport

<details><summary>Expand for Outgoing reference-data Relationships for included Fragments</summary>

| Outgoing reference-data Relationships for included Fragments |
|:----:|
| ![AbstractSystemProperties](../_diagrams/FragmentRelations/AbstractSystemProperties.1.0.0.png) |
| ![AbstractCommonResources](../_diagrams/FragmentRelations/AbstractCommonResources.1.0.0.png) |
| ![AbstractMaster](../_diagrams/FragmentRelations/AbstractMaster.1.0.0.png) |

</details>

![OperationsReport](../_diagrams/master-data/OperationsReport.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## OperationsReport Referenced by other Entities

![OperationsReport](../_diagrams/master-data/OperationsReport.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# OperationsReport Properties

## 1. Table of OperationsReport System Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:master-data\-\-OperationsReport:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:master-data--OperationsReport:292b3eb6-4e71-5b07-939a-fc50bfdabe3a|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:master-data--OperationsReport:1.0.0|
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


## 2. Table of OperationsReport Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.0](../abstract/AbstractCommonResources.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 3. Table of OperationsReport Data Properties, Section AbstractMaster

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractMaster.1.0.0](../abstract/AbstractMaster.1.0.0.md)_|_object_|_optional_|_Abstract Master_|_Properties shared with all master-data schema instances._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|_data.NameAliases[]_|_[AbstractMaster.1.0.0](../abstract/AbstractMaster.1.0.0.md) [AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)_|_object_|_optional_|_AbstractAliasNames_|_Alternative names, including historical, by which this master data is/has been known (it should include all the identifiers). Fragment Description: A list of alternative names for an object.  The preferred name is in a separate, scalar property.  It may or may not be repeated in the alias list, though a best practice is to include it if the list is present, but to omit the list if there are no other names.  Note that the abstract entity is an array so the $ref to it is a simple property reference._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_nested_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.NameAliases[].AliasName|[AbstractMaster.1.0.0](../abstract/AbstractMaster.1.0.0.md) [AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Alias Name|Alternative Name value of defined name type for an object.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.NameAliases[].AliasNameTypeID<br> &rarr; [AliasNameType](../reference-data/AliasNameType.1.0.0.md)|[AbstractMaster.1.0.0](../abstract/AbstractMaster.1.0.0.md) [AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Alias Name Type Id|A classification of alias names such as by role played or type of source, such as regulatory name, regulatory code, company code, international standard name, etc.|<code>^[\w\-\.]+:reference-data\-\-AliasNameType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [AliasNameType](../reference-data/AliasNameType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.NameAliases[].DefinitionOrganisationID<br> &rarr; [reference-data--StandardsOrganisation](../reference-data/StandardsOrganisation.1.0.0.md)<br> &rarr; [master-data--Organisation](Organisation.1.2.0.md)|[AbstractMaster.1.0.0](../abstract/AbstractMaster.1.0.0.md) [AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Definition Organisation Id|The StandardsOrganisation (reference-data) or Organisation (master-data) that provided the name (the source).|<code>^[\w\-\.]+:(reference-data\-\-StandardsOrganisation&#124;master-data\-\-Organisation):[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [reference-data--StandardsOrganisation](../reference-data/StandardsOrganisation.1.0.0.md) &rarr; [master-data--Organisation](Organisation.1.2.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.NameAliases[].EffectiveDateTime|[AbstractMaster.1.0.0](../abstract/AbstractMaster.1.0.0.md) [AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Effective Date Time|The date and time when an alias name becomes effective.|(No pattern)|date-time|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.NameAliases[].TerminationDateTime|[AbstractMaster.1.0.0](../abstract/AbstractMaster.1.0.0.md) [AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Termination Date Time|The data and time when an alias name is no longer in effect.|(No pattern)|date-time|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_data.GeoContexts[]_|_[AbstractMaster.1.0.0](../abstract/AbstractMaster.1.0.0.md) [AbstractGeoContext.1.0.0](../abstract/AbstractGeoContext.1.0.0.md) oneOf[0] [AbstractGeoPoliticalContext.1.0.0](../abstract/AbstractGeoPoliticalContext.1.0.0.md)_|_object_|_optional_|_AbstractGeoPoliticalContext_|_List of geographic entities which provide context to the master data. This may include multiple types or multiple values of the same type. Fragment Description: A geographic context to an entity. It can be either a reference to a GeoPoliticalEntity, Basin, Field, Play or Prospect. Fragment Description: A single, typed geo-political entity reference, which is 'abstracted' to AbstractGeoContext and then aggregated by GeoContexts properties._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_nested_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.GeoContexts[].GeoPoliticalEntityID<br> &rarr; [GeoPoliticalEntity](GeoPoliticalEntity.1.1.0.md)|[AbstractMaster.1.0.0](../abstract/AbstractMaster.1.0.0.md) [AbstractGeoContext.1.0.0](../abstract/AbstractGeoContext.1.0.0.md) oneOf[0] [AbstractGeoPoliticalContext.1.0.0](../abstract/AbstractGeoPoliticalContext.1.0.0.md)|string|optional|Geo Political Entity Id|Reference to GeoPoliticalEntity.|<code>^[\w\-\.]+:master-data\-\-GeoPoliticalEntity:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [GeoPoliticalEntity](GeoPoliticalEntity.1.1.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.GeoContexts[].GeoTypeID<br> &rarr; [GeoPoliticalEntityType](../reference-data/GeoPoliticalEntityType.1.0.0.md)|[AbstractMaster.1.0.0](../abstract/AbstractMaster.1.0.0.md) [AbstractGeoContext.1.0.0](../abstract/AbstractGeoContext.1.0.0.md) oneOf[0] [AbstractGeoPoliticalContext.1.0.0](../abstract/AbstractGeoPoliticalContext.1.0.0.md)|string|optional|Geo Type Id|The GeoPoliticalEntityType reference of the GeoPoliticalEntity (via GeoPoliticalEntityID) for application convenience.|<code>^[\w\-\.]+:reference-data\-\-GeoPoliticalEntityType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [GeoPoliticalEntityType](../reference-data/GeoPoliticalEntityType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|{"RelationshipPropertyName": "GeoPoliticalEntityID", "TargetPropertyName": "GeoPoliticalEntityTypeID"}|(No natural key)|(No example)|
|_data.GeoContexts[]_|_[AbstractMaster.1.0.0](../abstract/AbstractMaster.1.0.0.md) [AbstractGeoContext.1.0.0](../abstract/AbstractGeoContext.1.0.0.md) oneOf[1] [AbstractGeoBasinContext.1.0.0](../abstract/AbstractGeoBasinContext.1.0.0.md)_|_object_|_optional_|_AbstractGeoBasinContext_|_A single, typed basin entity reference, which is 'abstracted' to AbstractGeoContext and then aggregated by GeoContexts properties._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_nested_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.GeoContexts[].BasinID<br> &rarr; [Basin](Basin.1.2.0.md)|[AbstractMaster.1.0.0](../abstract/AbstractMaster.1.0.0.md) [AbstractGeoContext.1.0.0](../abstract/AbstractGeoContext.1.0.0.md) oneOf[1] [AbstractGeoBasinContext.1.0.0](../abstract/AbstractGeoBasinContext.1.0.0.md)|string|optional|Basin Id|Reference to Basin.|<code>^[\w\-\.]+:master-data\-\-Basin:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [Basin](Basin.1.2.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.GeoContexts[].GeoTypeID<br> &rarr; [BasinType](../reference-data/BasinType.1.0.0.md)|[AbstractMaster.1.0.0](../abstract/AbstractMaster.1.0.0.md) [AbstractGeoContext.1.0.0](../abstract/AbstractGeoContext.1.0.0.md) oneOf[1] [AbstractGeoBasinContext.1.0.0](../abstract/AbstractGeoBasinContext.1.0.0.md)|string|optional|Geo Type Id|The BasinType reference of the Basin (via BasinID) for application convenience.|<code>^[\w\-\.]+:reference-data\-\-BasinType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [BasinType](../reference-data/BasinType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|{"RelationshipPropertyName": "BasinID", "TargetPropertyName": "BasinTypeID"}|(No natural key)|(No example)|
|_data.GeoContexts[]_|_[AbstractMaster.1.0.0](../abstract/AbstractMaster.1.0.0.md) [AbstractGeoContext.1.0.0](../abstract/AbstractGeoContext.1.0.0.md) oneOf[2] [AbstractGeoFieldContext.1.0.0](../abstract/AbstractGeoFieldContext.1.0.0.md)_|_object_|_optional_|_AbstractGeoFieldContext_|_A single, typed field entity reference, which is 'abstracted' to AbstractGeoContext and then aggregated by GeoContexts properties._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_nested_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.GeoContexts[].FieldID<br> &rarr; [Field](Field.1.1.0.md)|[AbstractMaster.1.0.0](../abstract/AbstractMaster.1.0.0.md) [AbstractGeoContext.1.0.0](../abstract/AbstractGeoContext.1.0.0.md) oneOf[2] [AbstractGeoFieldContext.1.0.0](../abstract/AbstractGeoFieldContext.1.0.0.md)|string|optional|Field Id|Reference to Field.|<code>^[\w\-\.]+:master-data\-\-Field:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [Field](Field.1.1.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.GeoContexts[].GeoTypeID|[AbstractMaster.1.0.0](../abstract/AbstractMaster.1.0.0.md) [AbstractGeoContext.1.0.0](../abstract/AbstractGeoContext.1.0.0.md) oneOf[2] [AbstractGeoFieldContext.1.0.0](../abstract/AbstractGeoFieldContext.1.0.0.md)|const string|optional|Geo Type Id|The fixed type 'Field' for this AbstractGeoFieldContext.|<code>Field</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|Field|
|_data.GeoContexts[]_|_[AbstractMaster.1.0.0](../abstract/AbstractMaster.1.0.0.md) [AbstractGeoContext.1.0.0](../abstract/AbstractGeoContext.1.0.0.md) oneOf[3] [AbstractGeoPlayContext.1.0.0](../abstract/AbstractGeoPlayContext.1.0.0.md)_|_object_|_optional_|_AbstractGeoPlayContext_|_A single, typed Play entity reference, which is 'abstracted' to AbstractGeoContext and then aggregated by GeoContexts properties._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_nested_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.GeoContexts[].PlayID<br> &rarr; [Play](Play.1.1.0.md)|[AbstractMaster.1.0.0](../abstract/AbstractMaster.1.0.0.md) [AbstractGeoContext.1.0.0](../abstract/AbstractGeoContext.1.0.0.md) oneOf[3] [AbstractGeoPlayContext.1.0.0](../abstract/AbstractGeoPlayContext.1.0.0.md)|string|optional|Play Id|Reference to the play.|<code>^[\w\-\.]+:master-data\-\-Play:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [Play](Play.1.1.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.GeoContexts[].GeoTypeID<br> &rarr; [PlayType](../reference-data/PlayType.1.0.0.md)|[AbstractMaster.1.0.0](../abstract/AbstractMaster.1.0.0.md) [AbstractGeoContext.1.0.0](../abstract/AbstractGeoContext.1.0.0.md) oneOf[3] [AbstractGeoPlayContext.1.0.0](../abstract/AbstractGeoPlayContext.1.0.0.md)|string|optional|Geo Type Id|The PlayType reference of the Play (via PlayID) for application convenience.|<code>^[\w\-\.]+:reference-data\-\-PlayType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [PlayType](../reference-data/PlayType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|{"RelationshipPropertyName": "PlayID", "TargetPropertyName": "PlayTypeID"}|(No natural key)|(No example)|
|_data.GeoContexts[]_|_[AbstractMaster.1.0.0](../abstract/AbstractMaster.1.0.0.md) [AbstractGeoContext.1.0.0](../abstract/AbstractGeoContext.1.0.0.md) oneOf[4] [AbstractGeoProspectContext.1.0.0](../abstract/AbstractGeoProspectContext.1.0.0.md)_|_object_|_optional_|_AbstractGeoProspectContext_|_A single, typed Prospect entity reference, which is 'abstracted' to AbstractGeoContext and then aggregated by GeoContexts properties._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_nested_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.GeoContexts[].ProspectID<br> &rarr; [Prospect](Prospect.1.1.0.md)|[AbstractMaster.1.0.0](../abstract/AbstractMaster.1.0.0.md) [AbstractGeoContext.1.0.0](../abstract/AbstractGeoContext.1.0.0.md) oneOf[4] [AbstractGeoProspectContext.1.0.0](../abstract/AbstractGeoProspectContext.1.0.0.md)|string|optional|Prospect Id|Reference to the prospect.|<code>^[\w\-\.]+:master-data\-\-Prospect:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [Prospect](Prospect.1.1.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.GeoContexts[].GeoTypeID<br> &rarr; [ProspectType](../reference-data/ProspectType.1.1.0.md)|[AbstractMaster.1.0.0](../abstract/AbstractMaster.1.0.0.md) [AbstractGeoContext.1.0.0](../abstract/AbstractGeoContext.1.0.0.md) oneOf[4] [AbstractGeoProspectContext.1.0.0](../abstract/AbstractGeoProspectContext.1.0.0.md)|string|optional|Geo Type Id|The ProspectType reference of the Prospect (via ProspectID) for application convenience.|<code>^[\w\-\.]+:reference-data\-\-ProspectType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [ProspectType](../reference-data/ProspectType.1.1.0.md)|(No format)|(No frame of reference)|(No indexing hint)|{"RelationshipPropertyName": "ProspectID", "TargetPropertyName": "ProspectTypeID"}|(No natural key)|(No example)|
|_data.SpatialLocation_|_[AbstractMaster.1.0.0](../abstract/AbstractMaster.1.0.0.md) [AbstractSpatialLocation.1.0.0](../abstract/AbstractSpatialLocation.1.0.0.md)_|_object_|_optional_|_AbstractSpatialLocation_|_The spatial location information such as coordinates, CRS information (left empty when not appropriate). Fragment Description: A geographic object which can be described by a set of points._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.SpatialLocation.SpatialLocationCoordinatesDate|[AbstractMaster.1.0.0](../abstract/AbstractMaster.1.0.0.md) [AbstractSpatialLocation.1.0.0](../abstract/AbstractSpatialLocation.1.0.0.md)|string|optional|Spatial Location Coordinates Date|Date when coordinates were measured or retrieved.|(No pattern)|date-time|DateTime|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.SpatialLocation.QuantitativeAccuracyBandID<br> &rarr; [QuantitativeAccuracyBand](../reference-data/QuantitativeAccuracyBand.1.0.0.md)|[AbstractMaster.1.0.0](../abstract/AbstractMaster.1.0.0.md) [AbstractSpatialLocation.1.0.0](../abstract/AbstractSpatialLocation.1.0.0.md)|string|optional|Quantitative Accuracy Band Id|An approximate quantitative assessment of the quality of a location (accurate to > 500 m (i.e. not very accurate)), to < 1 m, etc.|<code>^[\w\-\.]+:reference-data\-\-QuantitativeAccuracyBand:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [QuantitativeAccuracyBand](../reference-data/QuantitativeAccuracyBand.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.SpatialLocation.QualitativeSpatialAccuracyTypeID<br> &rarr; [QualitativeSpatialAccuracyType](../reference-data/QualitativeSpatialAccuracyType.1.0.1.md)|[AbstractMaster.1.0.0](../abstract/AbstractMaster.1.0.0.md) [AbstractSpatialLocation.1.0.0](../abstract/AbstractSpatialLocation.1.0.0.md)|string|optional|Qualitative Spatial Accuracy Type Id|A qualitative description of the quality of a spatial location, e.g. unverifiable, not verified, basic validation.|<code>^[\w\-\.]+:reference-data\-\-QualitativeSpatialAccuracyType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [QualitativeSpatialAccuracyType](../reference-data/QualitativeSpatialAccuracyType.1.0.1.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.SpatialLocation.CoordinateQualityCheckPerformedBy|[AbstractMaster.1.0.0](../abstract/AbstractMaster.1.0.0.md) [AbstractSpatialLocation.1.0.0](../abstract/AbstractSpatialLocation.1.0.0.md)|string|optional|Coordinate Quality Check Performed By|The user who performed the Quality Check.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.SpatialLocation.CoordinateQualityCheckDateTime|[AbstractMaster.1.0.0](../abstract/AbstractMaster.1.0.0.md) [AbstractSpatialLocation.1.0.0](../abstract/AbstractSpatialLocation.1.0.0.md)|string|optional|Coordinate Quality Check Date Time|The date of the Quality Check.|(No pattern)|date-time|DateTime|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.SpatialLocation.CoordinateQualityCheckRemarks[]|[AbstractMaster.1.0.0](../abstract/AbstractMaster.1.0.0.md) [AbstractSpatialLocation.1.0.0](../abstract/AbstractSpatialLocation.1.0.0.md)|string|optional|Coordinate Quality Check Remarks|Freetext remarks on Quality Check.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_data.SpatialLocation.AsIngestedCoordinates_|_[AbstractMaster.1.0.0](../abstract/AbstractMaster.1.0.0.md) [AbstractSpatialLocation.1.0.0](../abstract/AbstractSpatialLocation.1.0.0.md) [AbstractAnyCrsFeatureCollection.1.0.0](../abstract/AbstractAnyCrsFeatureCollection.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_AbstractAnyCrsFeatureCollection_|_The original or 'as ingested' coordinates (Point, MultiPoint, LineString, MultiLineString, Polygon or MultiPolygon). The name 'AsIngestedCoordinates' was chosen to contrast it to 'OriginalCoordinates', which carries the uncertainty whether any coordinate operations took place before ingestion. In cases where the original CRS is different from the as-ingested CRS, the AppliedOperations can also contain the list of operations applied to the coordinate prior to ingestion. The data structure is similar to GeoJSON FeatureCollection, however in a CRS context explicitly defined within the AbstractAnyCrsFeatureCollection. The coordinate sequence follows GeoJSON standard, i.e. 'eastward/longitude', 'northward/latitude' {, 'upward/height' unless overridden by an explicit direction in the AsIngestedCoordinates.VerticalCoordinateReferenceSystemID}. Fragment Description: A schema like GeoJSON FeatureCollection with a non-WGS 84 CRS context; based on https://geojson.org/schema/FeatureCollection.json. Attention: the coordinate order is fixed: Longitude/Easting/Westing/X first, followed by Latitude/Northing/Southing/Y, optionally height as third coordinate._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|_data.SpatialLocation.Wgs84Coordinates_|_[AbstractMaster.1.0.0](../abstract/AbstractMaster.1.0.0.md) [AbstractSpatialLocation.1.0.0](../abstract/AbstractSpatialLocation.1.0.0.md) [AbstractFeatureCollection.1.0.0](../abstract/AbstractFeatureCollection.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_GeoJSON FeatureCollection_|_The normalized coordinates (Point, MultiPoint, LineString, MultiLineString, Polygon or MultiPolygon) based on WGS 84 (EPSG:4326 for 2-dimensional coordinates, EPSG:4326 + EPSG:5714 (MSL) for 3-dimensional coordinates). This derived coordinate representation is intended for global discoverability only. The schema of this substructure is identical to the GeoJSON FeatureCollection https://geojson.org/schema/FeatureCollection.json. The coordinate sequence follows GeoJSON standard, i.e. longitude, latitude {, height} Fragment Description: GeoJSON feature collection as originally published in https://geojson.org/schema/FeatureCollection.json. Attention: the coordinate order is fixed: Longitude first, followed by Latitude, optionally height above MSL (EPSG:5714) as third coordinate._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.SpatialLocation.AppliedOperations[]|[AbstractMaster.1.0.0](../abstract/AbstractMaster.1.0.0.md) [AbstractSpatialLocation.1.0.0](../abstract/AbstractSpatialLocation.1.0.0.md)|string|optional|Operations Applied|The audit trail of operations applied to the coordinates from the original state to the current state. The list may contain operations applied prior to ingestion as well as the operations applied to produce the Wgs84Coordinates. The text elements refer to ESRI style CRS and Transformation names, which may have to be translated to EPSG standard names.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|["conversion from ED_1950_UTM_Zone_31N to GCS_European_1950; 1 points converted", "transformation GCS_European_1950 to GCS_WGS_1984 using ED_1950_To_WGS_1984_24; 1 points successfully transformed"]|
|data.SpatialLocation.SpatialParameterTypeID<br> &rarr; [SpatialParameterType](../reference-data/SpatialParameterType.1.0.0.md)|[AbstractMaster.1.0.0](../abstract/AbstractMaster.1.0.0.md) [AbstractSpatialLocation.1.0.0](../abstract/AbstractSpatialLocation.1.0.0.md)|string|optional|Spatial Parameter Type Id|A type of spatial representation of an object, often general (e.g. an Outline, which could be applied to Field, Reservoir, Facility, etc.) or sometimes specific (e.g. Onshore Outline, State Offshore Outline, Federal Offshore Outline, 3 spatial representations that may be used by Countries).|<code>^[\w\-\.]+:reference-data\-\-SpatialParameterType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [SpatialParameterType](../reference-data/SpatialParameterType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.SpatialLocation.SpatialGeometryTypeID<br> &rarr; [SpatialGeometryType](../reference-data/SpatialGeometryType.1.0.0.md)|[AbstractMaster.1.0.0](../abstract/AbstractMaster.1.0.0.md) [AbstractSpatialLocation.1.0.0](../abstract/AbstractSpatialLocation.1.0.0.md)|string|optional|Spatial Geometry Type Id|Indicates the expected look of the SpatialParameterType, e.g. Point, MultiPoint, LineString, MultiLineString, Polygon, MultiPolygon. The value constrains the type of geometries in the GeoJSON Wgs84Coordinates and AsIngestedCoordinates.|<code>^[\w\-\.]+:reference-data\-\-SpatialGeometryType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [SpatialGeometryType](../reference-data/SpatialGeometryType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.VersionCreationReason|[AbstractMaster.1.0.0](../abstract/AbstractMaster.1.0.0.md)|string|optional|Version Creation Reason|This describes the reason that caused the creation of a new version of this master data.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.TechnicalAssuranceTypeID<br> &rarr; [TechnicalAssuranceType](../reference-data/TechnicalAssuranceType.1.0.0.md)|[AbstractMaster.1.0.0](../abstract/AbstractMaster.1.0.0.md)|string|optional|Technical Assurance Type ID|Describes a master-data record's overall suitability for general business consumption based on data quality. Clarifications: Since Certified is the highest classification of suitable quality, any further change or versioning of a Certified record should be carefully considered and justified. If a Technical Assurance value is not populated then one can assume the data has not been evaluated or its quality is unknown (=Unevaluated). Technical Assurance values are not intended to be used for the identification of a single "preferred" or "definitive" record by comparison with other records.|<code>^[\w\-\.]+:reference-data\-\-TechnicalAssuranceType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [TechnicalAssuranceType](../reference-data/TechnicalAssuranceType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--TechnicalAssuranceType:Certified:|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 4. Table of OperationsReport Data Properties, Section IndividualProperties


### 4.1. Table of OperationsReport Data Properties, Section data

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.StartDateTime| |string|required|Start Date Time|Date and time that the reporting period started. A report period is commonly 24 hours.|(No pattern)|date-time|DateTime|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.EndDateTime| |string|required|End Date Time|Date and time that the reporting period ended. A report period is commonly 24 hours.|(No pattern)|date-time|DateTime|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


### 4.2. Table of OperationsReport Data Properties, Section BitRecord[]

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data.BitRecord[]_| |_object_|_optional_|_BitRecord_|_Information about a bit. Fragment Description: Information on the condition of the Drill Bit as recorded during an operations report_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.BitRecord[].NumBit| |string|required|Identifier|Bit number and rerun number e.g. "4.1" for the first rerun of bit 4.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.BitRecord[].DiameterBit| |number|optional|Bit Diameter|Diameter of drilled hole.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.BitRecord[].DiameterPassThrough| |number|optional|Authority|Minimum hole or tubing which bit will pass through (for bi-center bits).|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.BitRecord[].DiameterPilot| |number|optional|Pilot Diameter|Diameter of pilot bit (for bi-center bits).|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.BitRecord[].Manufacturer| |string|optional|Manufacturer|Manufacturer / supplier of the item.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.BitRecord[].TypeBit<br> &rarr; [BitType](../reference-data/BitType.1.0.2.md)| |string|optional|Bit Type|Type of bit.|<code>^[\w\-\.]+:reference-data\-\-BitType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [BitType](../reference-data/BitType.1.0.2.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.BitRecord[].Cost| |number|optional|Cost|Bit cost in local currency.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.BitRecord[].CostCurrency| |string|optional|Cost Currency|The name of the local currency|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.BitRecord[].MfgCode| |string|optional|Manufacturer Code|The manufacturers code for the bit.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.BitRecord[].IADCCode| |string|optional|IADC code|IADC bit code.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.BitRecord[].InitialConditionInner| |number|optional|Initial Inner Condition|Condition of inner tooth rows (inner 2/3 of bit) (0-8).|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.BitRecord[].InitialConditionOuter| |number|optional|Initial Outer Condition|Condition of outer tooth rows (outer 1/3 of bit) (0-8).|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.BitRecord[].InitialConditionDull<br> &rarr; [BitDullCode](../reference-data/BitDullCode.1.0.1.md)| |string|optional|Initial Dull Condition|Overall dull condition from IADC bit wear 2 character codes.|<code>^[\w\-\.]+:reference-data\-\-BitDullCode:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [BitDullCode](../reference-data/BitDullCode.1.0.1.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.BitRecord[].InitialConditionLocation| |string|optional|Initial Condition Location|Row and cone numbers for items which need location information (e.g. Cracked Cone, Lost Cone etc).|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.BitRecord[].InitialConditionBearing| |string|optional|Initial Condition Bearing|Condition of bit bearings (integer 0-8 or E, F, N or X)).|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.BitRecord[].InitialConditionGauge| |string|optional|Initial Condition Gauge|Condition of bit gauge in 1/16 of an inch. I = in gauge, else number of 16ths out of gauge.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.BitRecord[].InitialConditionOther| |string|optional|Initial Condition Other|Other comments on bit condition from IADC list (BitDullCode in standard list).|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.BitRecord[].InitialConditionReason<br> &rarr; [BitReasonPulled](../reference-data/BitReasonPulled.1.0.0.md)| |string|optional|Initial Condition Reason|Reason bit was pulled from IADC codes.|<code>^[\w\-\.]+:reference-data\-\-BitReasonPulled:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [BitReasonPulled](../reference-data/BitReasonPulled.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.BitRecord[].FinalConditionInner| |number|optional|Final Condition Inner|Condition of inner tooth rows (inner 2/3 of bit) (0-8).|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.BitRecord[].FinalConditionOuter| |number|optional|Final Condition Outer|Condition of outer tooth rows (outer 1/3 of bit) (0-8).|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.BitRecord[].FinalConditionDull<br> &rarr; [BitDullCode](../reference-data/BitDullCode.1.0.1.md)| |string|optional|Final Condition Dull|Overall dull condition from IADC bit wear 2 character codes.|<code>^[\w\-\.]+:reference-data\-\-BitDullCode:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [BitDullCode](../reference-data/BitDullCode.1.0.1.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.BitRecord[].FinalConditionLocation| |string|optional|Final Condition Location|Row and cone numbers for items which need location information (e.g. Cracked Cone, Lost Cone etc).|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.BitRecord[].FinalConditionBearing| |string|optional|Final Condition Bearing|Condition of bit bearings (integer 0-8 or E, F, N or X).|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.BitRecord[].FinalConditionGauge| |string|optional|Final Condition Gauge|Condition of bit gauge in 1/16 of a inch. I = in gauge, else number of 16ths out of gauge.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.BitRecord[].FinalConditionOther| |string|optional|Final Condition Other|Other comments on bit condition from IADC list (BitDullCode in Standard LISTS).|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.BitRecord[].FinalConditionReason<br> &rarr; [BitReasonPulled](../reference-data/BitReasonPulled.1.0.0.md)| |string|optional|Final Condition Reason|Reason bit was pulled from IADC codes.|<code>^[\w\-\.]+:reference-data\-\-BitReasonPulled:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [BitReasonPulled](../reference-data/BitReasonPulled.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.BitRecord[].DriveType| |string|optional|Drive Type|Bit drive type (Motor, rotary table etc).|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.BitRecord[].BitClass| |string|optional|Bit Class|N = new, U = used.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


### 4.3. Table of OperationsReport Data Properties, Section DrillActivity[] and Properties following

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data.DrillActivity[]_| |_object_|_optional_|_Drilling Activity_|_An Array of drilling activities performed during this reporting period. Fragment Description: Information regarding an individual activity that is part of the Drilling Report_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.DrillActivity[].ActivityID| |string|optional|Activity ID|Identifier of the activity|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DrillActivity[].StartDateTime| |string|optional|Start Date Time|Date and time that activities started.|(No pattern)|date-time|DateTime|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DrillActivity[].EndDateTime| |string|optional|End Date Time|Date and time that activities ended.|(No pattern)|date-time|DateTime|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DrillActivity[].Duration| |string|optional|Duration|The activity duration (commonly in hours).|(No pattern)|date-time|DateTime|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DrillActivity[].MeasuredDepth| |number|optional|Measured Depth|The measured depth to the drilling activity/operation.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DrillActivity[].TVD| |number|optional|TVD|True vertical depth to the drilling activity/operation.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DrillActivity[].Phase| |string|optional|Phase|Phase refers to a large activity classification, e.g., drill surface hole.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DrillActivity[].ActivityCodeID<br> &rarr; [ActivityCode](../reference-data/ActivityCode.1.0.1.md)| |string|optional|Activity Code|The activity code of the activity|<code>^[\w\-\.]+:reference-data\-\-ActivityCode:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [ActivityCode](../reference-data/ActivityCode.1.0.1.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DrillActivity[].DetailActivity| |string|optional|Detail Activity|Custom string to further define an activity.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DrillActivity[].TypeActivityClassID<br> &rarr; [DrillingActivityClassType](../reference-data/DrillingActivityClassType.1.0.0.md)| |string|optional|Type Activity Class ID|Classifier (planned, unplanned, downtime).|<code>^[\w\-\.]+:reference-data\-\-DrillingActivityClassType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [DrillingActivityClassType](../reference-data/DrillingActivityClassType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DrillActivity[].ActivityMDTop| |number|optional|Activity MD Top|Measured depth at the top of interval over which the activity was conducted.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DrillActivity[].ActivityMDBase| |number|optional|Activity MD Base|Measured depth at the base of interval over which the activity was conducted.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DrillActivity[].ActivityTVDTop| |number|optional|Activity TVD Top|TVD at the top of interval over which the activity was conducted.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DrillActivity[].ActivityTVDBase| |number|optional|Activity TVD Base|TVD at the base of interval over which the activity was conducted.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DrillActivity[].BitMDTop| |number|optional|Bit MD Top|Measured depth of the bit at the top of interval over which the activity was conducted.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DrillActivity[].BitMDBase| |number|optional|Bit MD Base|Measured depth of the bit at the ase of interval over which the activity was conducted.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DrillActivity[].ActivityOutcomeID<br> &rarr; [ActivityOutcome](../reference-data/ActivityOutcome.1.0.0.md)| |string|optional|Activity Outcome|OK, Finish, interrupted, failed, etc.|<code>^[\w\-\.]+:reference-data\-\-ActivityOutcome:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [ActivityOutcome](../reference-data/ActivityOutcome.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DrillActivity[].ActivityOutcomeDetailID<br> &rarr; [ActivityOutcomeDetail](../reference-data/ActivityOutcomeDetail.1.0.0.md)| |string|optional|Activity Outcome Detail|More detail on the outcome of the activity. For Example Injury, Operation Failed, Kick, Circulation Loss, Mud Loss|<code>^[\w\-\.]+:reference-data\-\-ActivityOutcomeDetail:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [ActivityOutcomeDetail](../reference-data/ActivityOutcomeDetail.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DrillActivity[].OperatorID<br> &rarr; [Organisation](Organisation.1.2.0.md)| |string|optional|Operator ID|Reference to the Organisation that represents the Operator|<code>^[\w\-\.]+:master-data\-\-Organisation:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [Organisation](Organisation.1.2.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DrillActivity[].ServiceProviderID<br> &rarr; [Organisation](Organisation.1.2.0.md)| |string|optional|Service Provider ID|Reference to the Organisation that represents the Service Provider|<code>^[\w\-\.]+:master-data\-\-Organisation:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [Organisation](Organisation.1.2.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DrillActivity[].TubularID<br> &rarr; [TubularAssembly](../work-product-component/TubularAssembly.1.3.0.md)| |string|optional|Tubular ID|A pointer to the tubular object related to this activity. Not the Hole Section that you are operating within.|<code>^[\w\-\.]+:work-product-component\-\-TubularAssembly:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [TubularAssembly](../work-product-component/TubularAssembly.1.3.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DrillActivity[].IsOptimum| |boolean|optional|Is Optimum|Is the activity optimum? Values are "true" (or "1") and "false" (or "0").|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DrillActivity[].IsProductive| |boolean|optional|Is Productive|Does activity bring closer to objective?  Values are "true" (or "1") and "false" (or "0").|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DrillActivity[].IsOffline| |boolean|optional|Is Offline|Is the activity an Offline activity, Values are "true" (or "1") and "false" (or "0").|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DrillActivity[].ItemState| |string|optional|Item State|The item state for the data object. (Actual, Planned, Unknown and Modeled)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DrillActivity[].Comments| |string|optional|Comments|Comments and remarks.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_data.DrillActivity[].ProprietaryActivityCode[]_| |_object_|_optional_|_Object Alias_|_Alternate proprietary activity code. For example contractor specific activity code Fragment Description: Definition of an alias_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.DrillActivity[].ProprietaryActivityCode[].Identifier| |string|required|Identifier|Identifier property|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DrillActivity[].ProprietaryActivityCode[].Description| |string|optional|Description|Description Property|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DrillActivity[].ProprietaryActivityCode[].Authority| |string|required|Authority|Authority property|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DrillActivity[].ParentID| |string|optional|Parent ID|The UID of the parent activity|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DrillActivity[].PredecessorID| |string|optional|Predecessor ID|The UID of the preceding activity|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DrillActivity[].PlannedHoleDepthIn| |number|optional|Planned Hole Depth In|The planned hole depth at the start of the activity|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DrillActivity[].PlannedHoleDepthOut| |number|optional|Planned Hole Depth Out|The planned hole depth at the end of the activity|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DrillActivity[].PlannedDuration| |number|optional|Planned Duration|The planned duration for the activity.|(No pattern)|(No format)|UOM:time|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DrillActivity[].TargetDepth| |number|optional|Target Depth|The target depth of the activity|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DrillActivity[].OperationalNotes| |string|optional|Operational Notes|Notes associated with the operation|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DrillActivity[].AttachmentIDs[]<br> &rarr; [Document](../work-product-component/Document.2.0.0.md)| |string|optional|Attachment IDs|Attachments associated with the activity|<code>^[\w\-\.]+:work-product-component\-\-Document:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [Document](../work-product-component/Document.2.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DrillActivity[].SectionDiameter| |number|optional|Section Diameter|The Diameter of the section in which the activity took place|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DrillActivity[].ObjectReference| |string|optional|Object Reference|link to an external object or document. For example Regulatory submission, Tour sheet.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.WellboreID<br> &rarr; [Wellbore](Wellbore.1.5.1.md)| |string|required|Wellbore ID|A link to the wellbore in which these activities took place|<code>^[\w\-\.]+:master-data\-\-Wellbore:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [Wellbore](Wellbore.1.5.1.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


### 4.4. Table of OperationsReport Data Properties, Section WellAlias

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data.WellAlias_| |_object_|_optional_|_Well Alias_|_Local name defined for the Well_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.WellAlias.Identifier| |string|required|Identifier|Identifier property|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.WellAlias.Description| |string|optional|Description|Description Property|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.WellAlias.Authority| |string|required|Authority|Authority property|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


### 4.5. Table of OperationsReport Data Properties, Section WellboreAlias[]

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data.WellboreAlias[]_| |_object_|_optional_|_Object Alias_|_Local name defined for the wellbore Fragment Description: Definition of an alias_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.WellboreAlias[].Identifier| |string|required|Identifier|Identifier property|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.WellboreAlias[].Description| |string|optional|Description|Description Property|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.WellboreAlias[].Authority| |string|required|Authority|Authority property|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


### 4.6. Table of OperationsReport Data Properties, Section StatusInfo[] and Properties following

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data.StatusInfo[]_| |_object_|_optional_|_DrillingReportStatusInfo_|_Information regarding the status of the wellbore during this reporting period Fragment Description: Status information related to a Drilling Report_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.StatusInfo[].StatusDateTime| |string|required|Status Date Time|The date and time for which the well status is reported.|(No pattern)|date-time|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StatusInfo[].ReportEndMD| |number|optional|Report End MD|Wellbore measured depth at the end of the report period.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StatusInfo[].ReportEndTVD| |number|optional|Report End TVD|Wellbore true vertical depth at the end of the report.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StatusInfo[].PlugTopMD| |number|optional|Plug Top MD|The measured plug back depth.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StatusInfo[].DiameterHole| |number|optional|Hole Diameter|Hole nominal inside diameter.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StatusInfo[].DiameterHoleStartMD| |number|optional|Diameter Hole Start MD|Measured depth to the start of the current hole diameter.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StatusInfo[].DiameterPilot| |number|optional|Pilot Diameter|Pilot hole nominal inside diameter.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StatusInfo[].DiameterPilotPlanMD| |number|optional|Pilot Diameter Plan MD|The planned measured depth of the pilot hole.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StatusInfo[].DiameterPilotPlanTVD| |number|optional|Pilot Diameter Plan TVD|The planned true vertical depth of the pilot hole.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StatusInfo[].TypeWellbore| |string|optional|Wellbore Type|Type of wellbore.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StatusInfo[].KickoffMD| |number|optional|Kickoff MD|Measured depth to the kickoff point of the wellbore.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StatusInfo[].KickoffTVD| |number|optional|Kickoff TVD|True vertical depth to the kickoff point of the wellbore.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StatusInfo[].FormationStrength| |number|optional|Formation Strength|The measured formation strength. This should be the final measurement before the end of the report period.|(No pattern)|(No format)|UOM:mass per volume|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StatusInfo[].FormationStrengthMD| |number|optional|Formation Strength MD|The measured depth of the formation strength measurement.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StatusInfo[].FormationStrengthTVD| |number|optional|Formation Strength TVD|The true vertical depth of the formation strength measurement.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StatusInfo[].CasingDiameterLast| |number|optional|Last Casing Diameter|Diameter of the last casing joint.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StatusInfo[].CasingMDLast| |number|optional|Last Casing MD|Measured depth of the last casing joint.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StatusInfo[].CasingTVDLast| |number|optional|Last Casing TVD|True vertical depth of last casing joint.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StatusInfo[].PresTestType| |string|optional|Pressure Test Type|The type of pressure test that was run.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StatusInfo[].MdPlanned| |number|optional|Planned MD|The measured depth planned to be reached.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StatusInfo[].DrilledDistance| |number|optional|Drilled Distance|Distance drilled.  This should be measured along the centerline of the wellbore.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StatusInfo[].Summary24Hr| |string|optional|24Hr Summary|A summary of the activities performed and the status of the ongoing activities.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StatusInfo[].Forecast24Hr| |string|optional|24Hr Forecast|A summary of  planned activities for the next reporting period.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StatusInfo[].RopCurrent| |number|optional|Current ROP|Rate of penetration at the end of the reporting period.|(No pattern)|(No format)|UOM:length per time|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StatusInfo[].Rig| |string|optional|Rig|A pointer to the rig used.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StatusInfo[].ElapsedTimeStart| |number|optional|Elapsed Start Time|Time from the start of operations (commonly in days).|(No pattern)|(No format)|UOM:time|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StatusInfo[].ElapsedTimeSpud| |number|optional|Elapsed Spud Time|Time since the bit broke ground (commonly in days).|(No pattern)|(No format)|UOM:time|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StatusInfo[].ElapsedTimeLoc| |number|optional|Elapsed Time Location|Time the rig has been on location (commonly in days).|(No pattern)|(No format)|UOM:time|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StatusInfo[].ElapsedTimeDrill| |number|optional|Elapsed Drilling Time|Drilling time.|(No pattern)|(No format)|UOM:time|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StatusInfo[].RopAverage| |number|optional|Average ROP|Average rate of penetration.|(No pattern)|(No format)|UOM:length per time|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StatusInfo[].Supervisor| |string|optional|Supervisor|Name of the rig supervisor|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StatusInfo[].Engineer| |string|optional|Engineer|Name of the operator's drilling engineer.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StatusInfo[].Geologist| |string|optional|Geologist|Name of operator's wellsite geologist.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StatusInfo[].ElapsedTimeDrillRot| |number|optional|Elapsed Time Rotary Drilling|Time spent rotary drilling.|(No pattern)|(No format)|UOM:time|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StatusInfo[].ElapsedTimeDrillSlid| |number|optional|Elapsed Time Sliding Drilling|Time spent slide drilling from the start of the bit run.|(No pattern)|(No format)|UOM:time|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StatusInfo[].ElapsedTimeCirc| |number|optional|Elapsed Time Circulating|Time spent circulating from the start of the bit run.|(No pattern)|(No format)|UOM:time|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StatusInfo[].ElapsedTimeReam| |number|optional|Elapsed Time Reaming|Time spent reaming from the start of the bit run.|(No pattern)|(No format)|UOM:time|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StatusInfo[].ElapsedTimeHold| |number|optional|Relapsed Time Holding|Time spent with no directional drilling work (commonly in hours).|(No pattern)|(No format)|UOM:time|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StatusInfo[].ElapsedTimeSteering| |number|optional|Elapsed Time Steering|Time spent steering the bottomhole assembly (commonly in hours).|(No pattern)|(No format)|UOM:time|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StatusInfo[].DistDrillRot| |number|optional|Drilled Distance Rotating|Distance drilled: rotating.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StatusInfo[].DistDrillSlid| |number|optional|Drilled Distance Sliding|Distance drilled: sliding.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StatusInfo[].DistReam| |number|optional|Drilled Distance Reaming|Distance reamed.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StatusInfo[].DistHold| |number|optional|Drilled Distance Holding Angle|Distance covered while holding angle with a steerable drilling assembly.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StatusInfo[].DistSteering| |number|optional|Drilled Distance Steering|Distance covered while actively steering with a steerable drilling assembly.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StatusInfo[].NumPOB| |integer|optional|Number POB|Total number of personnel on board the rig.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StatusInfo[].NumContract| |integer|optional|Number of contractors|Number of contractor personnel on the rig.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StatusInfo[].NumOperator| |integer|optional|Number of operator personnel|Number of operator personnel on the rig.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StatusInfo[].NumService| |integer|optional|Number of Service Personnel|Number of service company personnel on the rig.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StatusInfo[].NumAFE| |string|optional|AFE number|Authorization for expenditure (AFE) number that this cost item applies to.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StatusInfo[].ConditionHole| |string|optional|Hole Condition|Description of the hole condition.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StatusInfo[].TvdLot| |number|optional|LOT TVD|True vertical depth of a leak off test point.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StatusInfo[].PresLotEmw| |number|optional|Pressure LOT EMW|Leak off test equivalent mud weight.|(No pattern)|(No format)|UOM:mass per volume|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StatusInfo[].PresKickTol| |number|optional|Kick Tolerance Pressure|Kick tolerance pressure.|(No pattern)|(No format)|UOM:pressure|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StatusInfo[].VolKickTol| |number|optional|Kick Tolerance Volume|Kick tolerance volume.|(No pattern)|(No format)|UOM:volume|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StatusInfo[].MAASP| |number|optional|MAASP|Maximum allowable shut-in casing pressure.|(No pattern)|(No format)|UOM:pressure|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StatusInfo[].Tubular| |string|optional|Tubular|A pointer to the tubular (assembly) used in this report period.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StatusInfo[].CostDayMud| |number|optional|Daily Mud Cost|The cost per day of the mud used|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.FluidsIDs[]<br> &rarr; [FluidsReport](FluidsReport.1.2.0.md)| |string|optional|Fluid IDs|References to the Fluids Reports generated during this reporting period.|<code>^[\w\-\.]+:master-data\-\-FluidsReport:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [FluidsReport](FluidsReport.1.2.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.PorePressure[]<br> &rarr; [PPFGDataset](../work-product-component/PPFGDataset.1.2.0.md)| |string|optional|Pore Pressure|A reference to the PPFG information for this reporting period|<code>^[\w\-\.]+:work-product-component\-\-PPFGDataset:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [PPFGDataset](../work-product-component/PPFGDataset.1.2.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


### 4.7. Table of OperationsReport Data Properties, Section TimedComments[] and Properties following

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data.TimedComments[]_| |_object_|_optional_|_Timed Comment_|_A series of time stamped comments which comprise part of this operations report. Fragment Description: Information about a series of drilling activities._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.TimedComments[].Comment| |string|optional|Comment|A comment that has been recorded at a particular time|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.TimedComments[].CommentTime| |string|optional|Comment Time|The time that the comment was made|(No pattern)|date-time|DateTime|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.CustomerId<br> &rarr; [Organisation](Organisation.1.2.0.md)| |string|optional|Customer ID|Reference to the Organisation that represents the Customer|<code>^[\w\-\.]+:master-data\-\-Organisation:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [Organisation](Organisation.1.2.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StewardingCompanyID<br> &rarr; [Organisation](Organisation.1.2.0.md)| |string|optional|Stewarding Company ID|Reference to the Organisation that represents the Stewarding Company|<code>^[\w\-\.]+:master-data\-\-Organisation:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [Organisation](Organisation.1.2.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StewardingCompanyTeamID<br> &rarr; [Organisation](Organisation.1.2.0.md)| |string|optional|Stewarding Company Team ID|Reference to the Organisation that represents the Stewarding Company Team|<code>^[\w\-\.]+:master-data\-\-Organisation:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [Organisation](Organisation.1.2.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


### 4.8. Table of OperationsReport Data Properties, Section Weather[]

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data.Weather[]_| |_object_|_optional_|_Weather_|_Meteorological readings for the defined time period on an operations report_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.Weather[].Agency| |string|optional|Agency|Name of company that supplied the weather data.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Weather[].PrecipitationAmount| |number|optional|Precipitation Amount|Amount of precipitation.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Weather[].SeaCurrentDirection| |number|optional|Sea Current Direction|Azimuth of current.|(No pattern)|(No format)|UOM:plane angle|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Weather[].WaveDirection| |number|optional|Wave Direction|The direction from which the waves are coming, measured from true north.|(No pattern)|(No format)|UOM:plane angle|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Weather[].WindDirection| |number|optional|Wind Direction|The direction from which the wind is blowing, measured from true north.|(No pattern)|(No format)|UOM:plane angle|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Weather[].BarometricPressure| |number|optional|Barometric Pressure|Atmospheric pressure.|(No pattern)|(No format)|UOM:pressure|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Weather[].BeaufortScaleNumber| |number|optional|Beaufort Scale Number|The Beaufort wind force scale is a system used to estimate and report wind speeds when no measuring apparatus is available. It was invented in the early 19th century by Admiral Sir Francis Beaufort of the British Navy as a way to interpret winds from conditions. Values range from 0 (calm) to 12 (hurricane force).|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Weather[].CloudCeiling| |number|optional|Cloud Ceiling|Height of cloud cover.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Weather[].Comments| |string|optional|Comments|Comments and remarks|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Weather[].CloudCover| |string|optional|CloudCover|Description of cloud cover.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Weather[].CurrentSeaSpeed| |number|optional|Current Sea Speed|The speed of the ocean current.|(No pattern)|(No format)|UOM:length per time|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Weather[].DateTime| |string|required|Date Time|Date and time that weather was observed|(No pattern)|date-time|DateTime|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Weather[].WaveHeightAverage| |number|optional|Wave Height Average|Average height of the sea waves.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Weather[].WaveHeightMax| |number|optional|Wave Height Maximum|The maximum wave height.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Weather[].WavePeriod| |string|optional|Wave Period|The elapsed time between the passing of two wave tops.|(No pattern)|time|DateTime|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Weather[].WaveSignificant| |number|optional|Wave Significant|An average of the higher 1/3 of the wave heights passing during a sample period (typically 20 to 30 minutes).|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Weather[].SeaTemp| |number|optional|Sea Temperature|Sea temperature.|(No pattern)|(No format)|UOM:thermodynamic temperature|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Weather[].SurfaceTempMin| |number|optional|Surface Temperature Minimum|Minimum temperature above ground. Temperature of the atmosphere.|(No pattern)|(No format)|UOM:thermodynamic temperature|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Weather[].SurfaceTempMax| |number|optional|Surface Temperature Maximum|Maximum temperature above ground.|(No pattern)|(No format)|UOM:thermodynamic temperature|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Weather[].WindChillTemp| |number|optional|Wind Chill Temperature|A measure of the combined chilling effect of wind and low temperature on living things, also named chill factor, e.g., according to the US weather service table, an air temperature of 30 degF with a 10 mph corresponds to a windchill of 22 degF.|(No pattern)|(No format)|UOM:thermodynamic temperature|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Weather[].WeatherType<br> &rarr; [WeatherType](../reference-data/WeatherType.1.0.0.md)| |string|optional|Weather Type|Type of weather.|<code>^[\w\-\.]+:reference-data\-\-WeatherType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [WeatherType](../reference-data/WeatherType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Weather[].WindSpeed| |number|optional|Wind Speed|Wind speed.|(No pattern)|(No format)|UOM:length per time|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Weather[].Visibility| |number|optional|Horizontal Visibility|Horizontal visibility.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


### 4.9. Table of OperationsReport Data Properties, Section Personnel[]

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data.Personnel[]_| |_object_|_optional_|_Personnel_|_Snapshot of operations personnel broken down by each company on the rig at the time of the report._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.Personnel[].OrganizationID<br> &rarr; [Organisation](Organisation.1.2.0.md)| |string|required|Organization ID|A Reference to the organization for which have their headcount measured during this report|<code>^[\w\-\.]+:master-data\-\-Organisation:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [Organisation](Organisation.1.2.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Personnel[].HeadCount| |number|required|Head Count|Number of people on board for that company.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Personnel[].TotalTime| |number|optional|Total Time|Total time worked by the company (commonly in hours).|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Personnel[].OrganizationRole<br> &rarr; [PersonnelOrganisationRole](../reference-data/PersonnelOrganisationRole.1.0.0.md)| |string|optional|Organization Role|Role the organization is playing for the service being provided|<code>^[\w\-\.]+:reference-data\-\-PersonnelOrganisationRole:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [PersonnelOrganisationRole](../reference-data/PersonnelOrganisationRole.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--PersonnelOrganisationRole:rig_contractor:|
|data.Personnel[].ServiceType<br> &rarr; [PersonnelServiceType](../reference-data/PersonnelServiceType.1.0.0.md)| |string|optional|Service Type|Service provided by the company.|<code>^[\w\-\.]+:reference-data\-\-PersonnelServiceType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [PersonnelServiceType](../reference-data/PersonnelServiceType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--PersonnelServiceType:cementing:|
|data.Personnel[].Comments| |string|optional|Comments|Comments and remarks|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


### 4.10. Table of OperationsReport Data Properties, Section PumpOp[]

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data.PumpOp[]_| |_object_|_optional_|_Pump Operations_|_Information related to pump operations on a drilling/operations report_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.PumpOp[].DateTime| |string|required|Date Time|Date and time when the pump operation occurred|(No pattern)|date-time|DateTime|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.PumpOp[].LinerInnerDiameter| |number|optional|Liner Inner Diameter|Liner inside diameter.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.PumpOp[].StrokeLength| |number|optional|Stroke Length|Pump stroke length.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.PumpOp[].MeasuredDepthBit| |number|optional|Bit Measure Depth|Along-hole measured depth of the measurement from the drill datum.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.PumpOp[].PumpEfficiency| |number|optional|Pump Efficiency|Pump efficiency.|(No pattern)|(No format)|UOM:power per power|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.PumpOp[].PumpPressure| |number|optional|Pump Pressure|Pump pressure recorded.|(No pattern)|(No format)|UOM:pressure|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.PumpOp[].PumpNumber| |string|optional|Pump Number|The sequence number of the pump (e.g., pump 1)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.PumpOp[].PumpOutput| |number|optional|Pump Output|Pump output (included for efficiency).|(No pattern)|(No format)|UOM:volume per time|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.PumpOp[].StrokeRate| |number|optional|Pump Stroke Rate|Pump rate (strokes per minute).|(No pattern)|(No format)|UOM:angular velocity|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.PumpOp[].OperationType<br> &rarr; [PumpOpType](../reference-data/PumpOpType.1.0.0.md)| |string|optional|Pump Operation Type|Type of pump operation.|<code>^[\w\-\.]+:reference-data\-\-PumpOpType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [PumpOpType](../reference-data/PumpOpType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.PumpOp[].Comments| |string|optional|Comments|Comments and remarks|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.PumpOp[].PumpDisplacement| |number|optional|Pump Displacement|how much fluid is moved by the pump in one cycle|(No pattern)|(No format)|UOM:volume per rotation|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.PumpOp[].PumpModelName| |string|optional|Pump Model Name|The model name for the pump|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


### 4.11. Table of OperationsReport Data Properties, Section MudVolume[]

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data.MudVolume[]_| |_object_|_optional_|_MudVolume_|_Information related to mud volumes for drilling/operations report_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.MudVolume[].MudVolumeStart| |number|optional|Mud Volume Start|Volume of mud at start of report interval (including pits and hole).|(No pattern)|(No format)|UOM:volume|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.MudVolume[].MudVolumeEnd| |number|optional|Mud Volume End|Volume of mud at the end of the report interval (including pits and hole).|(No pattern)|(No format)|UOM:volume|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.MudVolume[].DateTime| |string|required|Date Time|Date and time of the mud volume|(No pattern)|date-time|Datetime|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.MudVolume[].MudVolumeMeasureDepthTop| |number|optional|Mud Volume Measure Depth Top|Top measured depth for which the mud volume reading was conducted|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.MudVolume[].MudVolumeMeasureDepthBase| |number|optional|Mud Volume Measure Depth Base|Bottom measured depth for which the mud volume reading was conducted|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.MudVolume[].MudVolumeTvdTop| |number|optional|Mud Volume TVD Top|Top  true vertical depth interval over which the mud volume reading was conducted.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.MudVolume[].MudVolumeTvdBase| |number|optional|Mud Volume TVD Base|Bottom true vertical depth interval over which the mud volume reading was conducted.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.MudVolume[].MudVolumeBuilt| |string|optional|Mud Volume Built|Volume of mud built.|(No pattern)|(No format)|UOM:volume|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.MudVolume[].MudVolumeCasing| |number|optional|Mud Volume Casing|Volume of mud contained in casing annulus.|(No pattern)|(No format)|UOM:volume|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.MudVolume[].MudVolumeDumped| |number|optional|Mud Volume Dumped|Volume of mud dumped.|(No pattern)|(No format)|UOM:volume|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.MudVolume[].MudVolumeHole| |number|optional|Mud Volume Hole|Volume of mud contained in the openhole annulus.|(No pattern)|(No format)|UOM:volume|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.MudVolume[].MudVolumeReceived| |number|optional|Mud Volume Received|Volume of mud received from mud warehouse.|(No pattern)|(No format)|UOM:volume|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.MudVolume[].MudVolumeReturned| |number|optional|Mud Volume Returned|Volume of mud returned to mud warehouse.|(No pattern)|(No format)|UOM:volume|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.MudVolume[].MudVolumeRiser| |number|optional|Mud Volume Riser|Volume of mud contained in riser section annulus.|(No pattern)|(No format)|UOM:volume|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.MudVolume[].MudVolumeString| |number|optional|Mud Volume String|Volume of mud contained within active string.|(No pattern)|(No format)|UOM:volume|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.MudVolume[].TotalMudVolume| |number|optional|Total Mud Volume|Actual total mud volume that was measured|(No pattern)|(No format)|UOM:volume|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.MudVolume[].ExpectedMudVolume| |number|optional|Expected Mud Volume|Total mud volume that was expected|(No pattern)|(No format)|UOM:volume|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.MudVolume[].Comments| |string|optional|Comments|Comments and remarks|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


### 4.12. Table of OperationsReport Data Properties, Section Inventory[]

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data.Inventory[]_| |_object_|_optional_|_Inventory_|_Quantity of items inventoried during drilling and/or operations_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.Inventory[].CostItem| |string|optional|Item Cost|Cost for the product for the report interval.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Inventory[].VolumeItem| |number|optional|Volume Item|Item volume per unit.|(No pattern)|(No format)|UOM:volume|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Inventory[].WeightItem| |number|optional|WeightItem|Item weight per unit.|(No pattern)|(No format)|UOM:mass|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Inventory[].ItemName| |number|optional|Item Name|Name or type of inventory item.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Inventory[].PricePerUnit| |number|optional|Item Price Per Unit|Price per item unit, assume same currency for all items.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Inventory[].TotalQuantityAdjustment| |number|optional|Total Quantity Adjustment|Daily quantity adjustment/correction.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Inventory[].TotalQuantityOnLocation| |number|optional|Total Quantity on Location|Amount of the item remaining on location after all adjustments for the report interval.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Inventory[].TotalQuantityReceived| |number|optional|Total Quantity Received|Quantity received at the site.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Inventory[].TotalQuantityReturned| |number|optional|Total Quantity Returned|Quantity returned to base from site.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Inventory[].TotalQuantityStart| |number|optional|Total Quantity Start|Start quantity for report interval.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Inventory[].TotalQuantityUsed| |number|optional|Total Quantity Used|Quantity used for the report interval.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Inventory[].Comments| |string|optional|Comments|Comments and remarks|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Inventory[].ItemDescription| |string|optional|Item Description|Description of the inventory item|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


### 4.13. Table of OperationsReport Data Properties, Section Cost[]

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data.Cost[]_| |_object_|_optional_|_Cost_|_Cost information captured for a defined time period during operations and/or drilling_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.Cost[].Comments| |string|optional|Comments|Comments and remarks|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Cost[].TotalCostAmount| |number|required|Total Cost Amount|Total cost for the item for this period|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Cost[].CostCurrency| |string|required|Cost Currency|Currency used for Cost Amount|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Cost[].CostClass| |string|optional|Cost Class Code|Cost class code.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Cost[].CostCode| |string|optional|Cost Code|Cost code.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Cost[].CostGroup| |string|optional|Cost Group|Cost group code.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Cost[].ItemDescription| |string|optional|Item Description|Description of the cost item.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Cost[].UnitCost| |number|optional|Unit Cost|Cost per item, assume same currency.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Cost[].CostSubCode| |string|optional|Cost Subcode|Cost subcode.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Cost[].IsEstimated| |boolean|optional|Estimated Flag|Is this an estimated cost?|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Cost[].IsCarryOver| |boolean|optional|Carry Over Flag|Is this item carried from day to day?|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Cost[].IsRental| |boolean|optional|Rental Flag|Is this item a rental?|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Cost[].UnitKind| |string|optional|Unit Kind|The kind of cost item specified (e.g., barrel, sack, gallon)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Cost[].UnitSize| |number|optional|Unit Size|Quantity of the unit kind (e.g., 50)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Cost[].TagName| |string|optional|Item Identification Tag|An identification tag for the item. A serial number is a type of identification tag; however, some tags contain many pieces of information. This element only identifies the tag and does not describe the contents.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Cost[].VendorName| |string|optional|Item Vendor Name|Name of the vendor.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Cost[].AFENumber| |string|optional|AFE Number|AFE number that this cost item applies to.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Cost[].InvoiceNumber| |string|optional|Invoice Number|Invoice number for cost item; the bill is sent to the operator.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Cost[].PONumber| |string|optional|Purchase Order Number|Purchase order number provided by the operator.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Cost[].ItemSerialNumber| |string|optional|Item Serial Number|Serial number.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Cost[].TicketNumber| |string|optional|Ticket Number|The field ticket number issued by the service company on location.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Cost[].VendorNumber| |string|optional|Vendor Number|Vendor number.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Cost[].CostPoolName| |string|optional|Cost Pool Name|Name of pool/reservoir that this cost item can be accounted to.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Cost[].TotalQuantityItemsUsed| |integer|optional|Total Quantity Items Used|Number of cost items used that day, e.g., 1 rig dayrate, 30 joints of casing.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Cost[].ActivityPhaseID<br> &rarr; [WellActivityPhaseType](../reference-data/WellActivityPhaseType.1.0.0.md)| |string|optional|Activity Phase|Activity code classification describing higher level steps in the Well Activity|<code>^[\w\-\.]+:reference-data\-\-WellActivityPhaseType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [WellActivityPhaseType](../reference-data/WellActivityPhaseType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--WellActivityPhaseType:LCOMP:|
|data.Cost[].InUse| |boolean|optional|In Use|Used to indicate if Equipment or Service in scope for the Cost Item is being used. Can drive different Standby/In Use Rental Rates where applicable.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Cost[].ProductType<br> &rarr; [WellSiteProductType](../reference-data/WellSiteProductType.1.0.0.md)| |string|optional|Product Type|High Level cost category qualifier|<code>^[\w\-\.]+:reference-data\-\-WellSiteProductType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [WellSiteProductType](../reference-data/WellSiteProductType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--WellSiteProductType:cement:|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


### 4.14. Table of OperationsReport Data Properties, Section HSE[]

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data.HSE[]_| |_object_|_optional_|_Health Safety Environment_|_Health Safety or Environment events that occurred since the last drilling/operation report. Captures data related to HSE events (e.g., tests, inspections, meetings, and drills), test values (e.g., pressure tested to), and/or incidents (e.g., discharges, non-compliance notices received, etc.)._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.HSE[].Comments| |string|optional|Comments|Comments and remarks|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.HSE[].DaysIncidentFree| |integer|optional|Days Incident Free|Incident free duration (commonly in days).|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.HSE[].VolumeFluidDischarged| |number|optional|Volume Fluid Discharged|Daily whole mud discarded.|(No pattern)|(No format)|UOM:volume|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.HSE[].LastAbandonDrillDate| |string|optional|Last Abandon Drill Date|Last abandonment drill.|(No pattern)|date-time|DateTime|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.HSE[].LastBopDrillDate| |string|optional|Last BOP Drill Date|Last blow out preventer drill.|(No pattern)|date-time|DateTime|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.HSE[].LastBopPressureTestDate| |string|optional|Last BOP Pressure Test Date|Last blow out preventer pressure test.|(No pattern)|date-time|DateTime|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.HSE[].LastCasingPressureTestDate| |string|optional|Last Casing Pressure Test Date|Last casing pressure test date and time.|(No pattern)|date-time|DateTime|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.HSE[].LastDiverterDrillDate| |string|optional|Last Diverter Drill Date|Last diverter drill.|(No pattern)|date-time|DateTime|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.HSE[].LastFireBoatDrillDate| |string|optional|Last Fire Boat Drill Date|Last fire or life boat drill.|(No pattern)|date-time|DateTime|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.HSE[].LastRigInspectionDate| |string|optional|Last Rig Inspection Date|Last rig inspection/check.|(No pattern)|date-time|DateTime|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.HSE[].LastSafetyInspectionDate| |string|optional|Last Safety Inspection Date|Last safety inspection.|(No pattern)|date-time|DateTime|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.HSE[].LastSafetyMeetingDate| |string|optional|Last Safety Meeting Date|Last safety meeting.|(No pattern)|date-time|DateTime|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.HSE[].LastTripDrillDate| |string|optional|Last Trip Drill Date|Last trip drill.|(No pattern)|date-time|DateTime|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.HSE[].NextBopPresTestDate| |string|optional|Next BOP Pressure Test Date|Next blow out preventer pressure test.|(No pattern)|date-time|DateTime|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.HSE[].NonComplianceIssued| |boolean|optional|Non-Compliance Issued|Inspection non-compliance notice served?|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.HSE[].TotalStopCards| |integer|optional|Total Stop Cards|Number of health, safety and environment incidents reported.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.HSE[].PressureAnnular| |number|optional|Pressure Annular|Blow out preventer annular preventer pressure tested to.|(No pattern)|(No format)|UOM:pressure|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.HSE[].PressureChokeLine| |number|optional|Pressure Choke Line|Choke line pressure tested to.|(No pattern)|(No format)|UOM:pressure|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.HSE[].PressureChokeMan| |number|optional|Pressure Choke Man|Choke line manifold pressure tested to.|(No pattern)|(No format)|UOM:pressure|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.HSE[].PressureDiverter| |number|optional|Pressure Diverter|Blow out preventer diverter pressure tested to.|(No pattern)|(No format)|UOM:pressure|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.HSE[].PressureKellyHose| |number|optional|Pressure Kelly Hose|Kelly hose pressure tested to.|(No pattern)|(No format)|UOM:pressure|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.HSE[].PressureLastCasing| |number|optional|Pressure Last Casing|Last casing pressure test pressure.|(No pattern)|(No format)|UOM:pressure|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.HSE[].PressureBOPRam| |number|optional|Pressure BOP Ram|Blow out preventer ram pressure tested to.|(No pattern)|(No format)|UOM:pressure|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.HSE[].PressureStandPipeManifold| |number|optional|Pressure Standpipe Manifold|Standpipe manifold pressure tested to.|(No pattern)|(No format)|UOM:pressure|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.HSE[].RegulatoryAgencyInspection| |boolean|optional|Regulatory Agency Inspection|Governmental regulatory inspection agency inspection?|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.HSE[].VolumeCuttingDischarged| |number|optional|Volume Cuttings Discharge|Volume of cuttings discharged.|(No pattern)|(No format)|UOM:volume|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.HSE[].VolumeOilCuttingDischarge| |number|optional|Oil Cuttings Discharge|Oil on cuttings daily discharge.|(No pattern)|(No format)|UOM:volume|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.HSE[].VolumeWasteDischarged| |number|optional|Volume Waste Discharged|Volume of sanitary waste discharged.|(No pattern)|(No format)|UOM:volume|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


### 4.15. Table of OperationsReport Data Properties, Section Incident[]

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data.Incident[]_| |_object_|_optional_|_Incident_|_Description of incidents that have occurred during the last drilling/operations report_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.Incident[].Comments| |string|optional|Comments|Comments and remarks|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Incident[].DateTime| |string|required|Date Time|Date and time that incident occurred|(No pattern)|date-time|DateTime|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Incident[].CauseDescription| |string|optional|Cause Description|Cause description.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Incident[].CostLossEstimate| |number|optional|Cost Loss Estimate|Gross estimate of the cost incurred due to the incident.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Incident[].AccidentDescription| |string|optional|Accident Description|Accident description.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Incident[].LocationDescription| |string|optional|Location Description|Location description.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Incident[].EstimateHoursLost| |number|optional|Estimate Hours Lost|Number of hours lost due to the incident.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Incident[].IsNearMiss| |boolean|optional|Near Miss Flag|Near miss incident occurrence?|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Incident[].TotalFatality| |integer|optional|Total Fatalities|Number of personnel killed due to the incident.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Incident[].TotalMajorInjury| |integer|optional|Total Major Injuries|Number of personnel with major injuries.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Incident[].TotalMinorInjury| |integer|optional|Total Minor Injuries|Number of personnel with minor injuries.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Incident[].RemedialActionDescription| |string|optional|Remedial Action Description|Remedial action description.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Incident[].IncidentReporterName| |string|optional|Incident Reporter Name|Name of the person who prepared the incident report.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Incident[].OrganisationID<br> &rarr; [Organisation](Organisation.1.2.0.md)| |string|optional|Organisation ID|A reference to the organisation for which is the company primarily involved in managing the incident.|<code>^[\w\-\.]+:master-data\-\-Organisation:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [Organisation](Organisation.1.2.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


### 4.16. Table of OperationsReport Data Properties, Section MudLosses[]

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data.MudLosses[]_| |_object_|_optional_|_Mud Losses_|_Mud that has been lost during drilling / operations_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.MudLosses[].Comments| |string|optional|Comments|Comments and remarks|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.MudLosses[].DateTime| |string|required|Date Time|Date and time that the mud loss occurred|(No pattern)|date-time|DateTime|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.MudLosses[].MudLostVolumeMeasureDepthTop| |number|optional|Mud Lost Measure Depth Top|Top measured depth for which the mud loss reading was occurred|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.MudLosses[].MudLostVolumeMeasureDepthBase| |number|optional|Mud Lost Measure Depth Base|Bottom measured depth for which the mud loss reading was occurred|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.MudLosses[].MudLostVolumeTvdTop| |number|optional|Mud Lost TVD Top|Top  true vertical depth interval over which the mud loss reading was occurred|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.MudLosses[].MudLostVolumeTvdBase| |number|optional|Mud Lost TVD Base|Bottom true vertical depth interval over which the mud loss reading was occurred|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.MudLosses[].MudLostVolumeAbandonDownhole| |number|optional|Mud Lost Volume Abandon Downhole|Mud volume lost downhole during abandonment.|(No pattern)|(No format)|UOM:volume|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.MudLosses[].MudLostVolumeBehindCasingDownhole| |number|optional|Mud Lost Volume Behind Casing Downhole|Mud volume lost downhole behind casing.|(No pattern)|(No format)|UOM:volume|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.MudLosses[].MudLostVolumeCirculatingDownhole| |number|optional|Mud Lost Volume Circulating Downhole|Mud volume lost downhole while circulating.|(No pattern)|(No format)|UOM:volume|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.MudLosses[].MudLostVolumeCementingDownhole| |number|optional|Mud Lost Volume Cementing Downhole|Mud volume lost downhole while cementing.|(No pattern)|(No format)|UOM:volume|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.MudLosses[].MudLostVolumeCasingHole| |number|optional|Mud Lost Volume Casing Hole|Mud volume lost at the time of the report. Captures volumes of mud lost for specific activities or onsite locations and total volumes for surface and down hole.|(No pattern)|(No format)|UOM:volume|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.MudLosses[].MudLostVolumeMudCleanerSurface| |number|optional|Mud Lost Volume Cleaner Surface|Volume of mud lost in mud cleaning equipment (at surface).|(No pattern)|(No format)|UOM:volume|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.MudLosses[].MudLostVolumeOtherLocationDownhole| |number|optional|Mud Lost Volume Other Location Downhole|Mud volume lost downhole from other location.|(No pattern)|(No format)|UOM:volume|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.MudLosses[].MudLostVolumeOtherLocationSurface| |number|optional|Mud Lost Volume Other Location Surface|Surface volume lost other location.|(No pattern)|(No format)|UOM:volume|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.MudLosses[].MudLostVolumePitsSurface| |number|optional|Mud Lost Volume Surface|Volume of mud lost in pit room (at surface).|(No pattern)|(No format)|UOM:volume|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.MudLosses[].MudLostVolumeShakerSurface| |number|optional|Mud Lost Volume Shaker Surface|Volume of mud lost at shakers (at surface).|(No pattern)|(No format)|UOM:volume|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.MudLosses[].MudLostVolumeTrippingSurface| |number|optional|Mud Lost Volume Tripping Surface|Volume of mud lost while tripping (at surface).|(No pattern)|(No format)|UOM:volume|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.MudLosses[].TotalMudLostVolumeDownhole| |number|optional|Total Mud Lost Volume Downhole|Total volume of mud lost downhole.|(No pattern)|(No format)|UOM:volume|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.MudLosses[].TotalMudLostVolumeSurface| |number|optional|Total Mud Lost Volume Surface|Total volume of mud lost at surface.|(No pattern)|(No format)|UOM:volume|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


### 4.17. Table of OperationsReport Data Properties, Section JobContact[]

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data.JobContact[]_|_[AbstractContact.1.0.0](../abstract/AbstractContact.1.0.0.md)_|_object_|_optional_|_Abstract Contact_|_Operator personnel contact information on an operations report Fragment Description: An object with properties that describe a specific person or other point-of-contact (like an email distribution list) that is relevant in this context (like a given data set or business project). The contact specified may be either internal or external to the organisation (something denoted via the Organisation object that is referenced). Note that some properties contain personally identifiable information, so it might not be appropriate to populate all properties in all scenarios._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.JobContact[].EmailAddress|[AbstractContact.1.0.0](../abstract/AbstractContact.1.0.0.md)|string|optional|Email Address|Contact email address. Property may be left empty where it is inappropriate to provide personally identifiable information.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|support@company.com|
|data.JobContact[].PhoneNumber|[AbstractContact.1.0.0](../abstract/AbstractContact.1.0.0.md)|string|optional|Phone Number|Contact phone number. Property may be left empty where it is inappropriate to provide personally identifiable information.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|1-555-281-5555|
|data.JobContact[].RoleTypeID<br> &rarr; [ContactRoleType](../reference-data/ContactRoleType.1.0.0.md)|[AbstractContact.1.0.0](../abstract/AbstractContact.1.0.0.md)|string|optional|Role Type ID|The identifier of a reference value for the role of the contact within the associated organisation, such as Account owner, Sales Representative, Technical Support, Project Manager, Party Chief, Client Representative, Senior Observer.|<code>^[\w\-\.]+:reference-data\-\-ContactRoleType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [ContactRoleType](../reference-data/ContactRoleType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.JobContact[].Comment|[AbstractContact.1.0.0](../abstract/AbstractContact.1.0.0.md)|string|optional|Comment|Additional information about the contact|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.JobContact[].OrganisationID<br> &rarr; [Organisation](Organisation.1.2.0.md)|[AbstractContact.1.0.0](../abstract/AbstractContact.1.0.0.md)|string|optional|Organisation ID|Reference to the company the contact is associated with.|<code>^[\w\-\.]+:master-data\-\-Organisation:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [Organisation](Organisation.1.2.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.JobContact[].Name|[AbstractContact.1.0.0](../abstract/AbstractContact.1.0.0.md)|string|optional|Name|Name of the individual contact. Property may be left empty where it is inappropriate to provide personally identifiable information.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


### 4.18. Table of OperationsReport Data Properties, Section GasReading[] and Properties following

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data.GasReading[]_| |_object_|_optional_|_GasReading_|_General information about a gas reading taken during the drill report period_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.GasReading[].DateTime| |string|required|Datetime|Date and time of the gas reading.|(No pattern)|date-time|DateTime|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.GasReading[].TotalGasMax| |number|optional|Total Gas Max|The highest gas reading.|(No pattern)|(No format)|UOM:volume per volume|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.GasReading[].TotalGasMin| |number|optional|Total Gas Min|The lowest gas reading.|(No pattern)|(No format)|UOM:volume per volume|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.GasReading[].TotalGasAverage| |number|optional|Total Gas Average|The average gas reading|(No pattern)|(No format)|UOM:volume per volume|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.GasReading[].GasReadingMeasureDepthTop| |number|optional|Gas Reading Measure Depth Top|Top measured depth for which the gas reading was conducted|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.GasReading[].GasReadingTvdBase| |number|optional|Gas Reading TVD Base|Bottom true vertical depth interval over which the gas reading was conducted.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.GasReading[].Methane| |number|optional|Methane|Methane (C1) concentration|(No pattern)|(No format)|UOM:volume per volume|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.GasReading[].Ethane| |number|optional|Ethane|Ethane (C2) concentration.|(No pattern)|(No format)|UOM:volume per volume|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.GasReading[].Propane| |number|optional|Propane|Propane (C3) concentration.|(No pattern)|(No format)|UOM:volume per volume|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.GasReading[].Isobutane| |number|optional|Isobutane|Iso-butane (iC4) concentration.|(No pattern)|(No format)|UOM:volume per volume|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.GasReading[].Norbutane| |number|optional|Norbutane|Nor-butane (nC4) concentration.|(No pattern)|(No format)|UOM:volume per volume|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.GasReading[].Isopentane| |number|optional|Isopentane|Iso-pentane (iC5) concentration|(No pattern)|(No format)|UOM:volume per volume|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.GasReading[].ReadingType<br> &rarr; [GasReadingType](../reference-data/GasReadingType.1.0.0.md)| |string|optional|Reading Type|Type of gas reading, e.g.circulating, background gas, connection gas, drilling background, gas, drilling gas peak, flow check gas, no readings, other, shut down gas, trip gas, unknown.|<code>^[\w\-\.]+:reference-data\-\-GasReadingType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [GasReadingType](../reference-data/GasReadingType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--GasReadingType:background_gas:|
|data.ConditionHole| |string|optional|Hole Condition|Hole condition description.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.CostDay| |number|optional|Daily Cost|Daily cost.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.CostDayMud| |number|optional|Daily Mud Cost|Daily mud cost.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Forecast24Hr| |string|optional|Next 24hr Activity Forecast|Forecast of activities for the next 24 hrs.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Lithology| |string|optional|Lithology Description|Description of the lithology for the interval.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Customer| |string|optional|Customer|Individual, company, or corporate division that work is being executed on behalf of|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StewardingCompany| |string|optional|Stewarding Company|Company or corporate division that is responsible for executing the work|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.StewardingCompanyTeam| |string|optional|Stewarding Company Team|Team within a company or corporate division that is responsible for executing the work|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.TotalCost| |number|optional|Total Cost|Cumulative cost for the job through the end of current report|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.TargetCost| |number|optional|Target Cost|Authorized cost for the total job|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.TargetDays| |number|optional|Target Days|Planned days for the total job|(No pattern)|(No format)|UOM:time|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.TotalDays| |number|optional|Total Days|Cumulative days for the job through the end of the current report|(No pattern)|(No format)|UOM:time|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.TotalNPT| |number|optional|Total Non-Productive Time|Total days of non-productive time through the end of the current report|(No pattern)|(No format)|UOM:time|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Name| |string|optional|Name|Name of Operations Report|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 5. Table of OperationsReport Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# OperationsReport.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Referred to by | [FormationIntegrityTest.1.0.0](../work-product-component/FormationIntegrityTest.1.0.0.md) | OperationsReportID | one |  |
| Referred to by | [FormationIntegrityTest.1.1.0](../work-product-component/FormationIntegrityTest.1.1.0.md) | OperationsReportID | one |  |
| Referred to by | [FormationIntegrityTest.1.2.0](../work-product-component/FormationIntegrityTest.1.2.0.md) | OperationsReportID | one |  |

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# OperationsReport.1.0.0 Usage (Untyped References)

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Referred to by | [AbstractProjectActivity.1.1.0](../abstract/AbstractProjectActivity.1.1.0.md) | ParentProjectID | one | Untyped relationship |
| Referred to by | [AbstractProjectActivity.1.2.0](../abstract/AbstractProjectActivity.1.2.0.md) | ParentProjectID | one | Untyped relationship |
| Referred to by | [AbstractWPCActivity.1.1.0](../abstract/AbstractWPCActivity.1.1.0.md) | ParentProjectID | one | Untyped relationship |
| Referred to by | [AbstractWPCActivity.1.2.0](../abstract/AbstractWPCActivity.1.2.0.md) | ParentProjectID | one | Untyped relationship |
| Referred to by | [AbstractWPCActivity.1.2.1](../abstract/AbstractWPCActivity.1.2.1.md) | ParentProjectID | one | Untyped relationship |
| Referred to by | [ColumnBasedTable.1.4.0](../work-product-component/ColumnBasedTable.1.4.0.md) | MasterDataID | one | Untyped relationship |
| Referred to by | [DataQuality.1.0.0](../work-product-component/DataQuality.1.0.0.md) | EvaluatedRecordID | one | Untyped relationship |
| Referred to by | [DataQuality.1.1.0](../work-product-component/DataQuality.1.1.0.md) | EvaluatedRecordID | one | Untyped relationship |
| Referred to by | [DataQuality.1.2.0](../work-product-component/DataQuality.1.2.0.md) | EvaluatedRecordID | one | Untyped relationship |
| Referred to by | [DataQuality.1.3.0](../work-product-component/DataQuality.1.3.0.md) | EvaluatedRecordID | one | Untyped relationship |
| Referred to by | [DataQuality.2.0.0](../work-product-component/DataQuality.2.0.0.md) | EvaluatedRecordID | one | Untyped relationship |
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
_**Copyright 2022, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._