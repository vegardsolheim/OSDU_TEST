<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# Organisation [Status: Accepted]
A legal or administrative body, institution, or company, or any of its divisions.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:master-data--Organisation:1.2.0`
* Schema status: PUBLISHED
* First deployed with milestone M19, tag v0.22.0
* Governance Authorities: OSDU
* **Migration Guide (M19)** [`osdu:wks:master-data--Organisation:1.1.0` &rarr; `osdu:wks:master-data--Organisation:1.2.0`](../../Guides/MigrationGuides/M19/master-data--Organisation.1.1.0.md)
* Link to &rarr; Proposal workbook [Organisation.1.2.0.xlsx](../../Proposals/master-data/Organisation.1.2.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema Organisation.1.2.0.json](../../Authoring/master-data/Organisation.1.2.0.json)
* Link to &rarr; [Generated Schema Organisation.1.2.0.json](../../Generated/master-data/Organisation.1.2.0.json)
* Link to &rarr; [Community Schema Registration Resource Organisation.1.2.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/master-data/Organisation.1.2.0.json)
* Link to &rarr; [Example Record Organisation.1.2.0.json](../../Examples/master-data/Organisation.1.2.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.
* Link to worked examples in context &rarr; [Topic: Hierarchical Organisations](../../Examples/WorkedExamples/Organisation/README.md)

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Data Domain for master-data--Organisation

* Governing Domain: &rarr; [Generic Organisation](../_SubDomains/Domain-Generic.Organisation.md)
* Consuming Domains:
  * &rarr; [Production](../_SubDomains/Domain-Production.md)
  * &rarr; [Production ProductionAccounting](../_SubDomains/Domain-Production.ProductionAccounting.md)
  * &rarr; [Production ProductionForecast](../_SubDomains/Domain-Production.ProductionForecast.md)
* Back to [Domain overview](../Domains.md).
* Back to [OSDU Forum Getting Started](https://osduforum.org/getting-started/osdu-data-definition-documentation).

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams Organisation


## Outgoing Relationships for Organisation

<details><summary>Expand for Outgoing reference-data Relationships for included Fragments</summary>

| Outgoing reference-data Relationships for included Fragments |
|:----:|
| ![AbstractSystemProperties](../_diagrams/FragmentRelations/AbstractSystemProperties.1.0.0.png) |
| ![AbstractCommonResources](../_diagrams/FragmentRelations/AbstractCommonResources.1.0.0.png) |
| ![AbstractMaster](../_diagrams/FragmentRelations/AbstractMaster.1.2.0.png) |

</details>

![Organisation](../_diagrams/master-data/Organisation.1.2.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Organisation Referenced by other Entities

![Organisation](../_diagrams/master-data/Organisation.1.2.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Organisation Properties

## 1. Table of Organisation System Properties (Version 1.2.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:master-data\-\-Organisation:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:master-data--Organisation:89137461-c8e6-5e41-8370-96229199da70|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:master-data--Organisation:1.2.0|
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


## 2. Table of Organisation Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.0](../abstract/AbstractCommonResources.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 3. Table of Organisation Data Properties, Section AbstractMaster

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md)_|_object_|_optional_|_Abstract Master_|_Properties shared with all master-data schema instances._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|_data.NameAliases[]_|_[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)_|_object_|_optional_|_AbstractAliasNames_|_Alternative names, including historical, by which this master data is/has been known (it should include all the identifiers). Fragment Description: A list of alternative names for an object.  The preferred name is in a separate, scalar property.  It may or may not be repeated in the alias list, though a best practice is to include it if the list is present, but to omit the list if there are no other names.  Note that the abstract entity is an array so the $ref to it is a simple property reference._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_nested_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.NameAliases[].AliasName|[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Alias Name|Alternative Name value of defined name type for an object.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.NameAliases[].AliasNameTypeID<br> &rarr; [AliasNameType](../reference-data/AliasNameType.1.0.0.md)|[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Alias Name Type Id|A classification of alias names such as by role played or type of source, such as regulatory name, regulatory code, company code, international standard name, etc.|<code>^[\w\-\.]+:reference-data\-\-AliasNameType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [AliasNameType](../reference-data/AliasNameType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.NameAliases[].DefinitionOrganisationID<br> &rarr; [reference-data--StandardsOrganisation](../reference-data/StandardsOrganisation.1.0.0.md)<br> &rarr; [master-data--Organisation](Organisation.1.2.0.md)|[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Definition Organisation Id|The StandardsOrganisation (reference-data) or Organisation (master-data) that provided the name (the source).|<code>^[\w\-\.]+:(reference-data\-\-StandardsOrganisation&#124;master-data\-\-Organisation):[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [reference-data--StandardsOrganisation](../reference-data/StandardsOrganisation.1.0.0.md) &rarr; [master-data--Organisation](Organisation.1.2.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.NameAliases[].EffectiveDateTime|[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Effective Date Time|The date and time when an alias name becomes effective.|(No pattern)|date-time|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.NameAliases[].TerminationDateTime|[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Termination Date Time|The data and time when an alias name is no longer in effect.|(No pattern)|date-time|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_data.GeoContexts[]_|_[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractGeoContext.1.0.0](../abstract/AbstractGeoContext.1.0.0.md) oneOf[0] [AbstractGeoPoliticalContext.1.0.0](../abstract/AbstractGeoPoliticalContext.1.0.0.md)_|_object_|_optional_|_AbstractGeoPoliticalContext_|_List of geographic entities which provide context to the master data. This may include multiple types or multiple values of the same type. Fragment Description: A geographic context to an entity. It can be either a reference to a GeoPoliticalEntity, Basin, Field, Play or Prospect. Fragment Description: A single, typed geo-political entity reference, which is 'abstracted' to AbstractGeoContext and then aggregated by GeoContexts properties._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_nested_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.GeoContexts[].GeoPoliticalEntityID<br> &rarr; [GeoPoliticalEntity](GeoPoliticalEntity.1.1.0.md)|[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractGeoContext.1.0.0](../abstract/AbstractGeoContext.1.0.0.md) oneOf[0] [AbstractGeoPoliticalContext.1.0.0](../abstract/AbstractGeoPoliticalContext.1.0.0.md)|string|optional|Geo Political Entity Id|Reference to GeoPoliticalEntity.|<code>^[\w\-\.]+:master-data\-\-GeoPoliticalEntity:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [GeoPoliticalEntity](GeoPoliticalEntity.1.1.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.GeoContexts[].GeoTypeID<br> &rarr; [GeoPoliticalEntityType](../reference-data/GeoPoliticalEntityType.1.0.0.md)|[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractGeoContext.1.0.0](../abstract/AbstractGeoContext.1.0.0.md) oneOf[0] [AbstractGeoPoliticalContext.1.0.0](../abstract/AbstractGeoPoliticalContext.1.0.0.md)|string|optional|Geo Type Id|The GeoPoliticalEntityType reference of the GeoPoliticalEntity (via GeoPoliticalEntityID) for application convenience.|<code>^[\w\-\.]+:reference-data\-\-GeoPoliticalEntityType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [GeoPoliticalEntityType](../reference-data/GeoPoliticalEntityType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|{"RelationshipPropertyName": "GeoPoliticalEntityID", "TargetPropertyName": "GeoPoliticalEntityTypeID"}|(No natural key)|(No example)|
|_data.GeoContexts[]_|_[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractGeoContext.1.0.0](../abstract/AbstractGeoContext.1.0.0.md) oneOf[1] [AbstractGeoBasinContext.1.0.0](../abstract/AbstractGeoBasinContext.1.0.0.md)_|_object_|_optional_|_AbstractGeoBasinContext_|_A single, typed basin entity reference, which is 'abstracted' to AbstractGeoContext and then aggregated by GeoContexts properties._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_nested_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.GeoContexts[].BasinID<br> &rarr; [Basin](Basin.1.2.0.md)|[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractGeoContext.1.0.0](../abstract/AbstractGeoContext.1.0.0.md) oneOf[1] [AbstractGeoBasinContext.1.0.0](../abstract/AbstractGeoBasinContext.1.0.0.md)|string|optional|Basin Id|Reference to Basin.|<code>^[\w\-\.]+:master-data\-\-Basin:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [Basin](Basin.1.2.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.GeoContexts[].GeoTypeID<br> &rarr; [BasinType](../reference-data/BasinType.1.0.0.md)|[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractGeoContext.1.0.0](../abstract/AbstractGeoContext.1.0.0.md) oneOf[1] [AbstractGeoBasinContext.1.0.0](../abstract/AbstractGeoBasinContext.1.0.0.md)|string|optional|Geo Type Id|The BasinType reference of the Basin (via BasinID) for application convenience.|<code>^[\w\-\.]+:reference-data\-\-BasinType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [BasinType](../reference-data/BasinType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|{"RelationshipPropertyName": "BasinID", "TargetPropertyName": "BasinTypeID"}|(No natural key)|(No example)|
|_data.GeoContexts[]_|_[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractGeoContext.1.0.0](../abstract/AbstractGeoContext.1.0.0.md) oneOf[2] [AbstractGeoFieldContext.1.0.0](../abstract/AbstractGeoFieldContext.1.0.0.md)_|_object_|_optional_|_AbstractGeoFieldContext_|_A single, typed field entity reference, which is 'abstracted' to AbstractGeoContext and then aggregated by GeoContexts properties._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_nested_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.GeoContexts[].FieldID<br> &rarr; [Field](Field.1.1.0.md)|[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractGeoContext.1.0.0](../abstract/AbstractGeoContext.1.0.0.md) oneOf[2] [AbstractGeoFieldContext.1.0.0](../abstract/AbstractGeoFieldContext.1.0.0.md)|string|optional|Field Id|Reference to Field.|<code>^[\w\-\.]+:master-data\-\-Field:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [Field](Field.1.1.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.GeoContexts[].GeoTypeID|[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractGeoContext.1.0.0](../abstract/AbstractGeoContext.1.0.0.md) oneOf[2] [AbstractGeoFieldContext.1.0.0](../abstract/AbstractGeoFieldContext.1.0.0.md)|const string|optional|Geo Type Id|The fixed type 'Field' for this AbstractGeoFieldContext.|<code>Field</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|Field|
|_data.GeoContexts[]_|_[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractGeoContext.1.0.0](../abstract/AbstractGeoContext.1.0.0.md) oneOf[3] [AbstractGeoPlayContext.1.0.0](../abstract/AbstractGeoPlayContext.1.0.0.md)_|_object_|_optional_|_AbstractGeoPlayContext_|_A single, typed Play entity reference, which is 'abstracted' to AbstractGeoContext and then aggregated by GeoContexts properties._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_nested_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.GeoContexts[].PlayID<br> &rarr; [Play](Play.1.1.0.md)|[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractGeoContext.1.0.0](../abstract/AbstractGeoContext.1.0.0.md) oneOf[3] [AbstractGeoPlayContext.1.0.0](../abstract/AbstractGeoPlayContext.1.0.0.md)|string|optional|Play Id|Reference to the play.|<code>^[\w\-\.]+:master-data\-\-Play:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [Play](Play.1.1.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.GeoContexts[].GeoTypeID<br> &rarr; [PlayType](../reference-data/PlayType.1.0.0.md)|[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractGeoContext.1.0.0](../abstract/AbstractGeoContext.1.0.0.md) oneOf[3] [AbstractGeoPlayContext.1.0.0](../abstract/AbstractGeoPlayContext.1.0.0.md)|string|optional|Geo Type Id|The PlayType reference of the Play (via PlayID) for application convenience.|<code>^[\w\-\.]+:reference-data\-\-PlayType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [PlayType](../reference-data/PlayType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|{"RelationshipPropertyName": "PlayID", "TargetPropertyName": "PlayTypeID"}|(No natural key)|(No example)|
|_data.GeoContexts[]_|_[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractGeoContext.1.0.0](../abstract/AbstractGeoContext.1.0.0.md) oneOf[4] [AbstractGeoProspectContext.1.0.0](../abstract/AbstractGeoProspectContext.1.0.0.md)_|_object_|_optional_|_AbstractGeoProspectContext_|_A single, typed Prospect entity reference, which is 'abstracted' to AbstractGeoContext and then aggregated by GeoContexts properties._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_nested_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.GeoContexts[].ProspectID<br> &rarr; [Prospect](Prospect.1.1.0.md)|[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractGeoContext.1.0.0](../abstract/AbstractGeoContext.1.0.0.md) oneOf[4] [AbstractGeoProspectContext.1.0.0](../abstract/AbstractGeoProspectContext.1.0.0.md)|string|optional|Prospect Id|Reference to the prospect.|<code>^[\w\-\.]+:master-data\-\-Prospect:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [Prospect](Prospect.1.1.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.GeoContexts[].GeoTypeID<br> &rarr; [ProspectType](../reference-data/ProspectType.1.1.0.md)|[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractGeoContext.1.0.0](../abstract/AbstractGeoContext.1.0.0.md) oneOf[4] [AbstractGeoProspectContext.1.0.0](../abstract/AbstractGeoProspectContext.1.0.0.md)|string|optional|Geo Type Id|The ProspectType reference of the Prospect (via ProspectID) for application convenience.|<code>^[\w\-\.]+:reference-data\-\-ProspectType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [ProspectType](../reference-data/ProspectType.1.1.0.md)|(No format)|(No frame of reference)|(No indexing hint)|{"RelationshipPropertyName": "ProspectID", "TargetPropertyName": "ProspectTypeID"}|(No natural key)|(No example)|
|_data.SpatialLocation_|_[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractSpatialLocation.1.1.0](../abstract/AbstractSpatialLocation.1.1.0.md)_|_object_|_optional_|_AbstractSpatialLocation_|_The spatial location information such as coordinates, CRS information (left empty when not appropriate). Fragment Description: A geographic object which can be described by a set of points._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.SpatialLocation.SpatialLocationCoordinatesDate|[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractSpatialLocation.1.1.0](../abstract/AbstractSpatialLocation.1.1.0.md)|string|optional|Spatial Location Coordinates Date|Date when coordinates were measured or retrieved.|(No pattern)|date-time|DateTime|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.SpatialLocation.QuantitativeAccuracyBandID<br> &rarr; [QuantitativeAccuracyBand](../reference-data/QuantitativeAccuracyBand.1.0.0.md)|[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractSpatialLocation.1.1.0](../abstract/AbstractSpatialLocation.1.1.0.md)|string|optional|Quantitative Accuracy Band Id|An approximate quantitative assessment of the quality of a location (accurate to > 500 m (i.e. not very accurate)), to < 1 m, etc.|<code>^[\w\-\.]+:reference-data\-\-QuantitativeAccuracyBand:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [QuantitativeAccuracyBand](../reference-data/QuantitativeAccuracyBand.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.SpatialLocation.QualitativeSpatialAccuracyTypeID<br> &rarr; [QualitativeSpatialAccuracyType](../reference-data/QualitativeSpatialAccuracyType.1.0.1.md)|[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractSpatialLocation.1.1.0](../abstract/AbstractSpatialLocation.1.1.0.md)|string|optional|Qualitative Spatial Accuracy Type Id|A qualitative description of the quality of a spatial location, e.g. unverifiable, not verified, basic validation.|<code>^[\w\-\.]+:reference-data\-\-QualitativeSpatialAccuracyType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [QualitativeSpatialAccuracyType](../reference-data/QualitativeSpatialAccuracyType.1.0.1.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.SpatialLocation.CoordinateQualityCheckPerformedBy|[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractSpatialLocation.1.1.0](../abstract/AbstractSpatialLocation.1.1.0.md)|string|optional|Coordinate Quality Check Performed By|The user who performed the Quality Check.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.SpatialLocation.CoordinateQualityCheckDateTime|[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractSpatialLocation.1.1.0](../abstract/AbstractSpatialLocation.1.1.0.md)|string|optional|Coordinate Quality Check Date Time|The date of the Quality Check.|(No pattern)|date-time|DateTime|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.SpatialLocation.CoordinateQualityCheckRemarks[]|[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractSpatialLocation.1.1.0](../abstract/AbstractSpatialLocation.1.1.0.md)|string|optional|Coordinate Quality Check Remarks|Freetext remarks on Quality Check.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_data.SpatialLocation.AsIngestedCoordinates_|_[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractSpatialLocation.1.1.0](../abstract/AbstractSpatialLocation.1.1.0.md) [AbstractAnyCrsFeatureCollection.1.1.0](../abstract/AbstractAnyCrsFeatureCollection.1.1.0.md) (nested structure, follow link for details)_|_object_|_optional_|_AbstractAnyCrsFeatureCollection_|_The original or 'as ingested' coordinates (Point, MultiPoint, LineString, MultiLineString, Polygon or MultiPolygon). The name 'AsIngestedCoordinates' was chosen to contrast it to 'OriginalCoordinates', which carries the uncertainty whether any coordinate operations took place before ingestion. In cases where the original CRS is different from the as-ingested CRS, the AppliedOperations can also contain the list of operations applied to the coordinate prior to ingestion. The data structure is similar to GeoJSON FeatureCollection, however in a CRS context explicitly defined within the AbstractAnyCrsFeatureCollection. The coordinate sequence follows GeoJSON standard, i.e. 'eastward/longitude', 'northward/latitude' {, 'upward/height' unless overridden by an explicit direction in the AsIngestedCoordinates.VerticalCoordinateReferenceSystemID}. Fragment Description: A schema like GeoJSON FeatureCollection with a non-WGS 84 CRS context; based on https://geojson.org/schema/FeatureCollection.json. Attention: the coordinate order is fixed: Longitude/Easting/Westing/X first, followed by Latitude/Northing/Southing/Y, optionally height as third coordinate._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|_data.SpatialLocation.Wgs84Coordinates_|_[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractSpatialLocation.1.1.0](../abstract/AbstractSpatialLocation.1.1.0.md) [AbstractFeatureCollection.1.0.0](../abstract/AbstractFeatureCollection.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_GeoJSON FeatureCollection_|_The normalized coordinates (Point, MultiPoint, LineString, MultiLineString, Polygon or MultiPolygon) based on WGS 84 (EPSG:4326 for 2-dimensional coordinates, EPSG:4326 + EPSG:5714 (MSL) for 3-dimensional coordinates). This derived coordinate representation is intended for global discoverability only. The schema of this substructure is identical to the GeoJSON FeatureCollection https://geojson.org/schema/FeatureCollection.json. The coordinate sequence follows GeoJSON standard, i.e. longitude, latitude {, height} Fragment Description: GeoJSON feature collection as originally published in https://geojson.org/schema/FeatureCollection.json. Attention: the coordinate order is fixed: Longitude first, followed by Latitude, optionally height above MSL (EPSG:5714) as third coordinate._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.SpatialLocation.AppliedOperations[]|[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractSpatialLocation.1.1.0](../abstract/AbstractSpatialLocation.1.1.0.md)|string|optional|Operations Applied|The audit trail of operations applied to the coordinates from the original state to the current state. The list may contain operations applied prior to ingestion as well as the operations applied to produce the Wgs84Coordinates. The text elements refer to ESRI style CRS and Transformation names, which may have to be translated to EPSG standard names.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|["conversion from ED_1950_UTM_Zone_31N to GCS_European_1950; 1 points converted", "transformation GCS_European_1950 to GCS_WGS_1984 using ED_1950_To_WGS_1984_24; 1 points successfully transformed"]|
|data.SpatialLocation.SpatialParameterTypeID<br> &rarr; [SpatialParameterType](../reference-data/SpatialParameterType.1.0.0.md)|[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractSpatialLocation.1.1.0](../abstract/AbstractSpatialLocation.1.1.0.md)|string|optional|Spatial Parameter Type Id|A type of spatial representation of an object, often general (e.g. an Outline, which could be applied to Field, Reservoir, Facility, etc.) or sometimes specific (e.g. Onshore Outline, State Offshore Outline, Federal Offshore Outline, 3 spatial representations that may be used by Countries).|<code>^[\w\-\.]+:reference-data\-\-SpatialParameterType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [SpatialParameterType](../reference-data/SpatialParameterType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.SpatialLocation.SpatialGeometryTypeID<br> &rarr; [SpatialGeometryType](../reference-data/SpatialGeometryType.1.0.0.md)|[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractSpatialLocation.1.1.0](../abstract/AbstractSpatialLocation.1.1.0.md)|string|optional|Spatial Geometry Type Id|Indicates the expected look of the SpatialParameterType, e.g. Point, MultiPoint, LineString, MultiLineString, Polygon, MultiPolygon. The value constrains the type of geometries in the GeoJSON Wgs84Coordinates and AsIngestedCoordinates.|<code>^[\w\-\.]+:reference-data\-\-SpatialGeometryType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [SpatialGeometryType](../reference-data/SpatialGeometryType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.VersionCreationReason|[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md)|string|optional|Version Creation Reason|This describes the reason that caused the creation of a new version of this master data.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|~~data.TechnicalAssuranceTypeID<br> &rarr; [TechnicalAssuranceType](../reference-data/TechnicalAssuranceType.1.0.0.md)~~|~~[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md)~~|~~string~~|~~optional~~|~~Technical Assurance Type ID~~|~~DEPRECATED: (in favor of more nuanced TechnicalAssurances[] array) Describes a master-data record's overall suitability for general business consumption based on data quality. Clarifications: Since Certified is the highest classification of suitable quality, any further change or versioning of a Certified record should be carefully considered and justified. If a Technical Assurance value is not populated then one can assume the data has not been evaluated or its quality is unknown (=Unevaluated). Technical Assurance values are not intended to be used for the identification of a single "preferred" or "definitive" record by comparison with other records.~~|~~<code>^[\w\-\.]+:reference-data\-\-TechnicalAssuranceType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [TechnicalAssuranceType](../reference-data/TechnicalAssuranceType.1.0.0.md)~~|~~(No format)~~|~~(No frame of reference)~~|~~(No indexing hint)~~|~~(Not derived)~~|~~(No natural key)~~|~~namespace:reference-data--TechnicalAssuranceType:Certified:~~|
|_data.TechnicalAssurances[]_|_[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractTechnicalAssurance.1.2.0](../abstract/AbstractTechnicalAssurance.1.2.0.md)_|_object_|_optional_|_AbstractTechnicalAssurance_|_Describes a record's overall suitability for general business consumption in context of one or more workflows/personas based on data quality and reviewer's decisions. Clarifications: Since Certified is the highest classification of suitable quality, any further change or versioning of a Certified record should be carefully considered and justified. If a Technical Assurance value is not populated then one can assume the data has not been evaluated or its quality is unknown (=Unevaluated). Technical Assurance values are not intended to be used for the identification of a single "preferred" or "definitive" record by comparison with other records. Fragment Description: Describes a record's overall suitability for general business consumption based on level of trust._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_nested_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.TechnicalAssurances[].TechnicalAssuranceTypeID<br> &rarr; [TechnicalAssuranceType](../reference-data/TechnicalAssuranceType.1.0.0.md)|[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractTechnicalAssurance.1.2.0](../abstract/AbstractTechnicalAssurance.1.2.0.md)|string|required|Technical Assurance Type ID|Describes a record's overall suitability for general business consumption based on data quality. Clarifications: Since Certified is the highest classification of suitable quality, any further change or versioning of a Certified record should be carefully considered and justified. If a Technical Assurance value is not populated then one can assume the data has not been evaluated or its quality is unknown (=Unevaluated). Technical Assurance values are not intended to be used for the identification of a single "preferred" or "definitive" record by comparison with other records.|<code>^[\w\-\.]+:reference-data\-\-TechnicalAssuranceType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [TechnicalAssuranceType](../reference-data/TechnicalAssuranceType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--TechnicalAssuranceType:Trusted:|
|_data.TechnicalAssurances[].Reviewers[]_|_[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractTechnicalAssurance.1.2.0](../abstract/AbstractTechnicalAssurance.1.2.0.md) [AbstractContact.1.1.0](../abstract/AbstractContact.1.1.0.md)_|_object_|_optional_|_Abstract Contact_|_The individuals, or roles, that reviewed and determined the technical assurance value Fragment Description: An object with properties that describe a specific person or other point-of-contact (like an email distribution list) that is relevant in this context (like a given data set or business project). The contact specified may be either internal or external to the organisation (something denoted via the Organisation object that is referenced). Note that some properties contain personally identifiable information, so it might not be appropriate to populate all properties in all scenarios._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_flattened_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.TechnicalAssurances[].Reviewers[].EmailAddress|[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractTechnicalAssurance.1.2.0](../abstract/AbstractTechnicalAssurance.1.2.0.md) [AbstractContact.1.1.0](../abstract/AbstractContact.1.1.0.md)|string|optional|Email Address|Contact email address. Property may be left empty where it is inappropriate to provide personally identifiable information.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|support@company.com|
|data.TechnicalAssurances[].Reviewers[].PhoneNumber|[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractTechnicalAssurance.1.2.0](../abstract/AbstractTechnicalAssurance.1.2.0.md) [AbstractContact.1.1.0](../abstract/AbstractContact.1.1.0.md)|string|optional|Phone Number|Contact phone number. Property may be left empty where it is inappropriate to provide personally identifiable information.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|1-555-281-5555|
|data.TechnicalAssurances[].Reviewers[].RoleTypeID<br> &rarr; [ContactRoleType](../reference-data/ContactRoleType.1.0.0.md)|[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractTechnicalAssurance.1.2.0](../abstract/AbstractTechnicalAssurance.1.2.0.md) [AbstractContact.1.1.0](../abstract/AbstractContact.1.1.0.md)|string|optional|Role Type ID|The identifier of a reference value for the role of the contact within the associated organisation, such as Account owner, Sales Representative, Technical Support, Project Manager, Party Chief, Client Representative, Senior Observer.|<code>^[\w\-\.]+:reference-data\-\-ContactRoleType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [ContactRoleType](../reference-data/ContactRoleType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.TechnicalAssurances[].Reviewers[].DataGovernanceRoleTypeID<br> &rarr; [DataGovernanceRoleType](../reference-data/DataGovernanceRoleType.1.0.0.md)|[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractTechnicalAssurance.1.2.0](../abstract/AbstractTechnicalAssurance.1.2.0.md) [AbstractContact.1.1.0](../abstract/AbstractContact.1.1.0.md)|string|optional|DataGovernanceRoleTypeID|The data governance role assigned to this contact if and only if the context has a data governance role (in context of TechnicalAssurance). The value is kept absent in all other cases.|<code>^[\w\-\.]+:reference-data\-\-DataGovernanceRoleType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [DataGovernanceRoleType](../reference-data/DataGovernanceRoleType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.TechnicalAssurances[].Reviewers[].WorkflowPersonaTypeID<br> &rarr; [WorkflowPersonaType](../reference-data/WorkflowPersonaType.1.0.1.md)|[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractTechnicalAssurance.1.2.0](../abstract/AbstractTechnicalAssurance.1.2.0.md) [AbstractContact.1.1.0](../abstract/AbstractContact.1.1.0.md)|string|optional|WorkflowPersonaTypeID|The persona in context of workflows associated with this contact, as used in TechnicalAssurance.|<code>^[\w\-\.]+:reference-data\-\-WorkflowPersonaType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [WorkflowPersonaType](../reference-data/WorkflowPersonaType.1.0.1.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.TechnicalAssurances[].Reviewers[].Comment|[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractTechnicalAssurance.1.2.0](../abstract/AbstractTechnicalAssurance.1.2.0.md) [AbstractContact.1.1.0](../abstract/AbstractContact.1.1.0.md)|string|optional|Comment|Additional information about the contact|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.TechnicalAssurances[].Reviewers[].OrganisationID<br> &rarr; [Organisation](Organisation.1.2.0.md)|[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractTechnicalAssurance.1.2.0](../abstract/AbstractTechnicalAssurance.1.2.0.md) [AbstractContact.1.1.0](../abstract/AbstractContact.1.1.0.md)|string|optional|Organisation ID|Reference to the company the contact is associated with.|<code>^[\w\-\.]+:master-data\-\-Organisation:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [Organisation](Organisation.1.2.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.TechnicalAssurances[].Reviewers[].Name|[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractTechnicalAssurance.1.2.0](../abstract/AbstractTechnicalAssurance.1.2.0.md) [AbstractContact.1.1.0](../abstract/AbstractContact.1.1.0.md)|string|optional|Name|Name of the individual contact. Property may be left empty where it is inappropriate to provide personally identifiable information.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_data.TechnicalAssurances[].AcceptableUsage[]_|_[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractTechnicalAssurance.1.2.0](../abstract/AbstractTechnicalAssurance.1.2.0.md)_|_object_|_optional_|_AcceptableUsage_|_List of workflows and/or personas that the technical assurance value is valid for (e.g., This data is trusted for Seismic Processing) Fragment Description: Describes the workflows and/or personas that the technical assurance value is valid for (e.g., This data has a technical assurance property of "trusted" and it is suitable for Seismic Interpretation)._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_flattened_|_(Not derived)_|_(No natural key)_|_[{"WorkflowUsageTypeID": "namespace:reference-data--WorkflowUsageType:SeismicProcessing:", "WorkflowPersonaTypeID": "namespace:reference-data--WorkflowPersonaType:SeismicProcessor:", "DataQualityRuleSetID": "namespace:reference-data--DataQualityRuleSet:SeismicProcessingQCRuleSet:", "DataQualityID": "namespace:work-product-component--DataQuality:6a433d16-07c8-4f4d-9ddc-5608e2ec4234:1562066077849221", "ValueChainStatusTypeID": "namespace:reference-data--ValueChainStatusType:Exploration:"}]_|
|data.TechnicalAssurances[].AcceptableUsage[].WorkflowUsageTypeID<br> &rarr; [WorkflowUsageType](../reference-data/WorkflowUsageType.1.0.1.md)|[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractTechnicalAssurance.1.2.0](../abstract/AbstractTechnicalAssurance.1.2.0.md)|string|optional|Workflow Usage Type ID|Name of the business activities, processes, and/or workflows that the record's technical assurance value is valid for.|<code>^[\w\-\.]+:reference-data\-\-WorkflowUsageType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [WorkflowUsageType](../reference-data/WorkflowUsageType.1.0.1.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--WorkflowUsageType:SeismicProcessing:|
|data.TechnicalAssurances[].AcceptableUsage[].WorkflowPersonaTypeID<br> &rarr; [WorkflowPersonaType](../reference-data/WorkflowPersonaType.1.0.1.md)|[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractTechnicalAssurance.1.2.0](../abstract/AbstractTechnicalAssurance.1.2.0.md)|string|optional|Workflow Persona Type ID|Name of the role or personas that the record's technical assurance value is valid for.|<code>^[\w\-\.]+:reference-data\-\-WorkflowPersonaType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [WorkflowPersonaType](../reference-data/WorkflowPersonaType.1.0.1.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--WorkflowPersonaType:SeismicProcessor:|
|data.TechnicalAssurances[].AcceptableUsage[].DataQualityRuleSetID<br> &rarr; [DataQualityRuleSet](../reference-data/DataQualityRuleSet.1.0.1.md)|[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractTechnicalAssurance.1.2.0](../abstract/AbstractTechnicalAssurance.1.2.0.md)|string|optional|Data Quality Rule Set ID|The DataQualityRuleSet, which had to pass successfully to achieve this level of technical assurance.|<code>^[\w\-\.]+:reference-data\-\-DataQualityRuleSet:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [DataQualityRuleSet](../reference-data/DataQualityRuleSet.1.0.1.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.TechnicalAssurances[].AcceptableUsage[].DataQualityID<br> &rarr; [DataQuality](../work-product-component/DataQuality.2.0.0.md)|[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractTechnicalAssurance.1.2.0](../abstract/AbstractTechnicalAssurance.1.2.0.md)|string|optional|data Quality ID|The relationship to a work-product-component--DataQuality assessment record, which was used as the basis for this decision.|<code>^[\w\-\.]+:work-product-component\-\-DataQuality:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [DataQuality](../work-product-component/DataQuality.2.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.TechnicalAssurances[].AcceptableUsage[].ValueChainStatusTypeID<br> &rarr; [ValueChainStatusType](../reference-data/ValueChainStatusType.1.0.1.md)|[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractTechnicalAssurance.1.2.0](../abstract/AbstractTechnicalAssurance.1.2.0.md)|string|optional|Value Chain Status Type ID|The stage of business where the record is acceptable for workflow usage.|<code>^[\w\-\.]+:reference-data\-\-ValueChainStatusType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [ValueChainStatusType](../reference-data/ValueChainStatusType.1.0.1.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|~~data.TechnicalAssurances[].AcceptableUsage[].WorkflowUsage<br> &rarr; [WorkflowUsageType](../reference-data/WorkflowUsageType.1.0.1.md)~~|~~[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractTechnicalAssurance.1.2.0](../abstract/AbstractTechnicalAssurance.1.2.0.md)~~|~~string~~|~~optional~~|~~Workflow Usage~~|~~DEPRECATED: superseded by WorkflowUsageTypeID. Name of the business activities, processes, and/or workflows that the record is technical assurance value is valid for.~~|~~<code>^[\w\-\.]+:reference-data\-\-WorkflowUsageType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [WorkflowUsageType](../reference-data/WorkflowUsageType.1.0.1.md)~~|~~(No format)~~|~~(No frame of reference)~~|~~(No indexing hint)~~|~~(Not derived)~~|~~(No natural key)~~|~~namespace:reference-data--WorkflowUsageType:SeismicProcessing:~~|
|~~data.TechnicalAssurances[].AcceptableUsage[].WorkflowPersona<br> &rarr; [WorkflowPersonaType](../reference-data/WorkflowPersonaType.1.0.1.md)~~|~~[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractTechnicalAssurance.1.2.0](../abstract/AbstractTechnicalAssurance.1.2.0.md)~~|~~string~~|~~optional~~|~~Workflow Persona~~|~~DEPRECATED: superseded by WorkflowPersonaTypeID. Name of the role or personas that the record is technical assurance value is valid for.~~|~~<code>^[\w\-\.]+:reference-data\-\-WorkflowPersonaType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [WorkflowPersonaType](../reference-data/WorkflowPersonaType.1.0.1.md)~~|~~(No format)~~|~~(No frame of reference)~~|~~(No indexing hint)~~|~~(Not derived)~~|~~(No natural key)~~|~~namespace:reference-data--WorkflowPersonaType:SeismicProcessor:~~|
|~~data.TechnicalAssurances[].AcceptableUsage[].QualityDataRuleSetID<br> &rarr; [QualityDataRuleSet](../reference-data/QualityDataRuleSet.2.0.1.md)~~|~~[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractTechnicalAssurance.1.2.0](../abstract/AbstractTechnicalAssurance.1.2.0.md)~~|~~string~~|~~optional~~|~~Quality Data Rule Set ID~~|~~DEPRECATED: superseded by DataQualityRuleSetID referring to DataQualityRuleSet. The QualityDataRuleSet, which had to pass successfully to achieve this level of technical assurance.~~|~~<code>^[\w\-\.]+:reference-data\-\-QualityDataRuleSet:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [QualityDataRuleSet](../reference-data/QualityDataRuleSet.2.0.1.md)~~|~~(No format)~~|~~(No frame of reference)~~|~~(No indexing hint)~~|~~(Not derived)~~|~~(No natural key)~~|~~(No example)~~|
|_data.TechnicalAssurances[].UnacceptableUsage[]_|_[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractTechnicalAssurance.1.2.0](../abstract/AbstractTechnicalAssurance.1.2.0.md)_|_object_|_optional_|_UnacceptableUsage_|_List of workflows and/or personas that the technical assurance value is not valid for (e.g., This data is not trusted for seismic interpretation) Fragment Description: Describes the workflows and/or personas that the technical assurance value is not valid for (e.g., This data has a technical assurance property of "trusted", but it is not suitable for Seismic Interpretation)._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_flattened_|_(Not derived)_|_(No natural key)_|_[{"WorkflowUsageTypeID": "namespace:reference-data--WorkflowUsageType:SeismicInterpretation:", "WorkflowPersonaTypeID": "namespace:reference-data--WorkflowPersonaType:SeismicInterpreter:", "DataQualityRuleSetID": "namespace:reference-data--DataQualityRuleSet:SeismicInterpretationQCRuleSet:", "DataQualityID": "namespace:work-product-component--DataQuality:d79bf97c-ff7c-4b82-89b5-c88520c15017:1562066009929332", "ValueChainStatusTypeID": "namespace:reference-data--ValueChainStatusType:FieldDevelopment:"}]_|
|data.TechnicalAssurances[].UnacceptableUsage[].WorkflowUsageTypeID<br> &rarr; [WorkflowUsageType](../reference-data/WorkflowUsageType.1.0.1.md)|[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractTechnicalAssurance.1.2.0](../abstract/AbstractTechnicalAssurance.1.2.0.md)|string|optional|Workflow Usage Type ID|Name of the business activities, processes, and/or workflows that the record's technical assurance value is not valid for.|<code>^[\w\-\.]+:reference-data\-\-WorkflowUsageType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [WorkflowUsageType](../reference-data/WorkflowUsageType.1.0.1.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--WorkflowUsageType:SeismicProcessing:|
|data.TechnicalAssurances[].UnacceptableUsage[].WorkflowPersonaTypeID<br> &rarr; [WorkflowPersonaType](../reference-data/WorkflowPersonaType.1.0.1.md)|[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractTechnicalAssurance.1.2.0](../abstract/AbstractTechnicalAssurance.1.2.0.md)|string|optional|Workflow Persona Type ID|Name of the role or personas that the record is technical assurance value is not valid for.|<code>^[\w\-\.]+:reference-data\-\-WorkflowPersonaType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [WorkflowPersonaType](../reference-data/WorkflowPersonaType.1.0.1.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--WorkflowPersonaType:SeismicProcessor:|
|data.TechnicalAssurances[].UnacceptableUsage[].DataQualityRuleSetID<br> &rarr; [DataQualityRuleSet](../reference-data/DataQualityRuleSet.1.0.1.md)|[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractTechnicalAssurance.1.2.0](../abstract/AbstractTechnicalAssurance.1.2.0.md)|string|optional|Data Quality Rule Set ID|The DataQualityRuleSet, which did not pass successfully to achieve this level of technical assurance.|<code>^[\w\-\.]+:reference-data\-\-DataQualityRuleSet:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [DataQualityRuleSet](../reference-data/DataQualityRuleSet.1.0.1.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.TechnicalAssurances[].UnacceptableUsage[].DataQualityID<br> &rarr; [DataQuality](../work-product-component/DataQuality.2.0.0.md)|[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractTechnicalAssurance.1.2.0](../abstract/AbstractTechnicalAssurance.1.2.0.md)|string|optional|data Quality ID|The relationship to a work-product-component--DataQuality assessment record, which was used as the basis for this decision.|<code>^[\w\-\.]+:work-product-component\-\-DataQuality:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [DataQuality](../work-product-component/DataQuality.2.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.TechnicalAssurances[].UnacceptableUsage[].ValueChainStatusTypeID<br> &rarr; [ValueChainStatusType](../reference-data/ValueChainStatusType.1.0.1.md)|[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractTechnicalAssurance.1.2.0](../abstract/AbstractTechnicalAssurance.1.2.0.md)|string|optional|Value Chain Status Type ID|The stage of business where the record is not acceptable for workflow usage.|<code>^[\w\-\.]+:reference-data\-\-ValueChainStatusType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [ValueChainStatusType](../reference-data/ValueChainStatusType.1.0.1.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|~~data.TechnicalAssurances[].UnacceptableUsage[].WorkflowUsage<br> &rarr; [WorkflowUsageType](../reference-data/WorkflowUsageType.1.0.1.md)~~|~~[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractTechnicalAssurance.1.2.0](../abstract/AbstractTechnicalAssurance.1.2.0.md)~~|~~string~~|~~optional~~|~~Workflow Usage~~|~~DEPRECATED: superseded by WorkflowUsageTypeID. Name of the business activities, processes, and/or workflows that the record is technical assurance value is not valid for.~~|~~<code>^[\w\-\.]+:reference-data\-\-WorkflowUsageType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [WorkflowUsageType](../reference-data/WorkflowUsageType.1.0.1.md)~~|~~(No format)~~|~~(No frame of reference)~~|~~(No indexing hint)~~|~~(Not derived)~~|~~(No natural key)~~|~~namespace:reference-data--WorkflowUsageType:SeismicInterpretation:~~|
|~~data.TechnicalAssurances[].UnacceptableUsage[].WorkflowPersona<br> &rarr; [WorkflowPersonaType](../reference-data/WorkflowPersonaType.1.0.1.md)~~|~~[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractTechnicalAssurance.1.2.0](../abstract/AbstractTechnicalAssurance.1.2.0.md)~~|~~string~~|~~optional~~|~~Workflow Persona~~|~~DEPRECATED: superseded by WorkflowPersonaTypeID. Name of the role or personas that the record is technical assurance value is not valid for.~~|~~<code>^[\w\-\.]+:reference-data\-\-WorkflowPersonaType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [WorkflowPersonaType](../reference-data/WorkflowPersonaType.1.0.1.md)~~|~~(No format)~~|~~(No frame of reference)~~|~~(No indexing hint)~~|~~(Not derived)~~|~~(No natural key)~~|~~namespace:reference-data--WorkflowPersonaType:SeismicInterpreter:~~|
|~~data.TechnicalAssurances[].UnacceptableUsage[].QualityDataRuleSetID<br> &rarr; [QualityDataRuleSet](../reference-data/QualityDataRuleSet.2.0.1.md)~~|~~[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractTechnicalAssurance.1.2.0](../abstract/AbstractTechnicalAssurance.1.2.0.md)~~|~~string~~|~~optional~~|~~Quality Data Rule Set ID~~|~~DEPRECATED: superseded by DataQualityRuleSetID referring to DataQualityRuleSet. The QualityDataRuleSet, which did not pass successfully to achieve this level of technical assurance.~~|~~<code>^[\w\-\.]+:reference-data\-\-QualityDataRuleSet:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [QualityDataRuleSet](../reference-data/QualityDataRuleSet.2.0.1.md)~~|~~(No format)~~|~~(No frame of reference)~~|~~(No indexing hint)~~|~~(Not derived)~~|~~(No natural key)~~|~~(No example)~~|
|data.TechnicalAssurances[].EffectiveDate|[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractTechnicalAssurance.1.2.0](../abstract/AbstractTechnicalAssurance.1.2.0.md)|string|optional|Effective Date|Date when the technical assurance determination for this record has taken place|(No pattern)|date|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|2020-02-13|
|data.TechnicalAssurances[].Comment|[AbstractMaster.1.2.0](../abstract/AbstractMaster.1.2.0.md) [AbstractTechnicalAssurance.1.2.0](../abstract/AbstractTechnicalAssurance.1.2.0.md)|string|optional|Comment|Any additional context to support the determination of technical assurance|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|This is free form text from reviewer, e.g. restrictions on use|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 4. Table of Organisation Data Properties, Section IndividualProperties


### 4.1. Table of Organisation Data Properties, Section data

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.OrganisationID| |string|optional|External Organisation Identifier|Native identifier from a Master Data Management System or other trusted source external to OSDU - stored here in order to allow for multi-system connection and synchronization. If used, the "Source" property should identify that source system.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.OrganisationName| |string|optional|Organisation Name|Text which identifies an organisation.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


### 4.2. Table of Organisation Data Properties, Section OrganisationNameAliases[] and Properties following

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|~~_data.OrganisationNameAliases[]_~~|~~_[AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)_~~|~~_object_~~|~~_optional_~~|~~_AbstractAliasNames_~~|~~_DEPRECATED: please use data.NameAliases. Alternative names, including historical, by which this organisation entity is/has been known. Fragment Description: A list of alternative names for an object.  The preferred name is in a separate, scalar property.  It may or may not be repeated in the alias list, though a best practice is to include it if the list is present, but to omit the list if there are no other names.  Note that the abstract entity is an array so the $ref to it is a simple property reference._~~|~~_(No pattern)_~~|~~_(No format)_~~|~~_(No frame of reference)_~~|~~_object (default)_~~|~~_(Not derived)_~~|~~_(No natural key)_~~|~~_(No example)_~~|
|~~data.OrganisationNameAliases[].AliasName~~|~~[AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)~~|~~string~~|~~optional~~|~~Alias Name~~|~~Alternative Name value of defined name type for an object.~~|~~(No pattern)~~|~~(No format)~~|~~(No frame of reference)~~|~~(No indexing hint)~~|~~(Not derived)~~|~~(No natural key)~~|~~(No example)~~|
|~~data.OrganisationNameAliases[].AliasNameTypeID<br> &rarr; [AliasNameType](../reference-data/AliasNameType.1.0.0.md)~~|~~[AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)~~|~~string~~|~~optional~~|~~Alias Name Type Id~~|~~A classification of alias names such as by role played or type of source, such as regulatory name, regulatory code, company code, international standard name, etc.~~|~~<code>^[\w\-\.]+:reference-data\-\-AliasNameType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [AliasNameType](../reference-data/AliasNameType.1.0.0.md)~~|~~(No format)~~|~~(No frame of reference)~~|~~(No indexing hint)~~|~~(Not derived)~~|~~(No natural key)~~|~~(No example)~~|
|~~data.OrganisationNameAliases[].DefinitionOrganisationID<br> &rarr; [reference-data--StandardsOrganisation](../reference-data/StandardsOrganisation.1.0.0.md)<br> &rarr; [master-data--Organisation](Organisation.1.2.0.md)~~|~~[AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)~~|~~string~~|~~optional~~|~~Definition Organisation Id~~|~~The StandardsOrganisation (reference-data) or Organisation (master-data) that provided the name (the source).~~|~~<code>^[\w\-\.]+:(reference-data\-\-StandardsOrganisation&#124;master-data\-\-Organisation):[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [reference-data--StandardsOrganisation](../reference-data/StandardsOrganisation.1.0.0.md) &rarr; [master-data--Organisation](Organisation.1.2.0.md)~~|~~(No format)~~|~~(No frame of reference)~~|~~(No indexing hint)~~|~~(Not derived)~~|~~(No natural key)~~|~~(No example)~~|
|~~data.OrganisationNameAliases[].EffectiveDateTime~~|~~[AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)~~|~~string~~|~~optional~~|~~Effective Date Time~~|~~The date and time when an alias name becomes effective.~~|~~(No pattern)~~|~~date-time~~|~~(No frame of reference)~~|~~(No indexing hint)~~|~~(Not derived)~~|~~(No natural key)~~|~~(No example)~~|
|~~data.OrganisationNameAliases[].TerminationDateTime~~|~~[AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)~~|~~string~~|~~optional~~|~~Termination Date Time~~|~~The data and time when an alias name is no longer in effect.~~|~~(No pattern)~~|~~date-time~~|~~(No frame of reference)~~|~~(No indexing hint)~~|~~(Not derived)~~|~~(No natural key)~~|~~(No example)~~|
|data.InternalOrganisationIndicator| |boolean|optional|Internal Organisation Indicator|Indicates if the organisation is internal to the enterprise.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.OrganisationPurposeDescription| |string|optional|Organisation Purpose Description|The reason why the organization was formed.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.OrganisationDescription| |string|optional|Organisation Description|Textual description of the nature of the organisation.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.EffectiveDate| |string|optional|Effective Date|The date and time at which a given organisation becomes effective.|(No pattern)|date-time|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.TerminationDate| |string|optional|Termination Date|The date and time at which a given organisation is no longer in effect.|(No pattern)|date-time|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.OrganisationTypeID<br> &rarr; [OrganisationType](../reference-data/OrganisationType.1.0.0.md)| |string|optional|Organisation Type Id|Category the organisational structure fits into. Possible values - Operating Unit, Operating sub Unit, A Business, A Department, Government Agency, etc.|<code>^[\w\-\.]+:reference-data\-\-OrganisationType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [OrganisationType](../reference-data/OrganisationType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.ParentOrganisationID<br> &rarr; [Organisation](Organisation.1.2.0.md)| |string|optional|Parent Organisation ID|If populated, this is the parent organisation of the current organisation.|<code>^[\w\-\.]+:master-data\-\-Organisation:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [Organisation](Organisation.1.2.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 5. Table of Organisation Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Organisation.1.2.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Referred to by | [AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md) | DefinitionOrganisationID | one |  |
| Referred to by | [AbstractContact.1.0.0](../abstract/AbstractContact.1.0.0.md) | OrganisationID | one |  |
| Referred to by | [AbstractContact.1.1.0](../abstract/AbstractContact.1.1.0.md) | OrganisationID | one |  |
| Referred to by | [AbstractFacility.1.0.0](../abstract/AbstractFacility.1.0.0.md) | InitialOperatorID | one |  |
| Referred to by | [AbstractFacility.1.0.0](../abstract/AbstractFacility.1.0.0.md) | CurrentOperatorID | one |  |
| Referred to by | [AbstractFacility.1.0.0](../abstract/AbstractFacility.1.0.0.md) | DataSourceOrganisationID | one |  |
| Referred to by | [AbstractFacility.1.1.0](../abstract/AbstractFacility.1.1.0.md) | InitialOperatorID | one |  |
| Referred to by | [AbstractFacility.1.1.0](../abstract/AbstractFacility.1.1.0.md) | CurrentOperatorID | one |  |
| Referred to by | [AbstractFacility.1.1.0](../abstract/AbstractFacility.1.1.0.md) | DataSourceOrganisationID | one |  |
| Referred to by | [AbstractFacilityOperator.1.0.0](../abstract/AbstractFacilityOperator.1.0.0.md) | FacilityOperatorOrganisationID | one |  |
| Referred to by | [AbstractFacilityOperator.1.1.0](../abstract/AbstractFacilityOperator.1.1.0.md) | FacilityOperatorOrganisationID | one |  |
| Referred to by | [AbstractProject.1.0.0](../abstract/AbstractProject.1.0.0.md) | Operator | one |  |
| Referred to by | [AbstractProject.1.0.0](../abstract/AbstractProject.1.0.0.md) | Contractors[].ContractorOrganisationID | one |  |
| Referred to by | [AbstractProject.1.0.0](../abstract/AbstractProject.1.0.0.md) | Personnel[].CompanyOrganisationID | one |  |
| Referred to by | [AbstractProppantAgent.1.0.0](../abstract/AbstractProppantAgent.1.0.0.md) | SupplierID | one |  |
| Referred to by | [AbstractStorageLocation.1.0.0](../abstract/AbstractStorageLocation.1.0.0.md) | StorageOrganisationID | one |  |
| Referred to by | [Agreement.1.0.0](Agreement.1.0.0.md) | Counterparties[] | many (as array) |  |
| Referred to by | [Agreement.1.1.0](Agreement.1.1.0.md) | Counterparties[] | many (as array) |  |
| Referred to by | [BiostratigraphicStudy.1.0.0](../work-product-component/BiostratigraphicStudy.1.0.0.md) | AnalysisOrganisationID | one |  |
| Referred to by | [BlowoutPreventer.1.0.0](BlowoutPreventer.1.0.0.md) | ManufacturerID | one |  |
| Referred to by | [BlowoutPreventerComponent.1.0.0](BlowoutPreventerComponent.1.0.0.md) | ManufacturerID | one |  |
| Referred to by | [BusinessAssociate.1.0.0](BusinessAssociate.1.0.0.md) | OrganisationID | one |  |
| Referred to by | [CasingComponentCatalog.1.0.0](../reference-data/CasingComponentCatalog.1.0.0.md) | ManufacturerID | one |  |
| Referred to by | [CasingComponentCatalog.1.0.0](../reference-data/CasingComponentCatalog.1.0.0.md) | SupplierID | one |  |
| Referred to by | [CatalogMaterialGrade.1.0.0](../reference-data/CatalogMaterialGrade.1.0.0.md) | ManufacturerID | one |  |
| Referred to by | [CementJob.1.0.0](../work-product-component/CementJob.1.0.0.md) | ContractorID | one |  |
| Referred to by | [CementJob.1.0.0](../work-product-component/CementJob.1.0.0.md) | CementStages[].CementingFluid[].FluidSupplier | one |  |
| Referred to by | [CementJob.1.0.0](../work-product-component/CementJob.1.0.0.md) | CementStages[].PlugManufacturer | one |  |
| Referred to by | [CementJob.1.1.0](../work-product-component/CementJob.1.1.0.md) | ContractorID | one |  |
| Referred to by | [CementJob.1.1.0](../work-product-component/CementJob.1.1.0.md) | CementStages[].CementingFluid[].FluidSupplier | one |  |
| Referred to by | [CementJob.1.1.0](../work-product-component/CementJob.1.1.0.md) | CementStages[].PlugManufacturer | one |  |
| Referred to by | [CementJob.1.2.0](../work-product-component/CementJob.1.2.0.md) | ContractorID | one |  |
| Referred to by | [CementJob.1.2.0](../work-product-component/CementJob.1.2.0.md) | CementStages[].CementingFluid[].FluidSupplier | one |  |
| Referred to by | [CementJob.1.2.0](../work-product-component/CementJob.1.2.0.md) | CementStages[].PlugManufacturer | one |  |
| Referred to by | [CementJob.1.3.0](../work-product-component/CementJob.1.3.0.md) | ContractorID | one |  |
| Referred to by | [CementJob.1.3.0](../work-product-component/CementJob.1.3.0.md) | CementStages[].CementingFluid[].FluidSupplier | one |  |
| Referred to by | [CementJob.1.3.0](../work-product-component/CementJob.1.3.0.md) | CementStages[].CementingFluid[].CementAdditives[].AdditiveVendorID | one |  |
| Referred to by | [CementJob.1.3.0](../work-product-component/CementJob.1.3.0.md) | CementStages[].PlugManufacturer | one |  |
| Referred to by | [ConnectedSourceRegistryEntry.1.0.0](ConnectedSourceRegistryEntry.1.0.0.md) | SourceOrganisationID | one |  |
| Referred to by | [ConnectedSourceRegistryEntry.1.1.0](ConnectedSourceRegistryEntry.1.1.0.md) | SourceOrganisationID | one |  |
| Referred to by | [ConnectedSourceRegistryEntry.1.2.0](ConnectedSourceRegistryEntry.1.2.0.md) | SourceOrganisationID | one |  |
| Referred to by | [ConnectedSourceRegistryEntry.1.3.0](ConnectedSourceRegistryEntry.1.3.0.md) | SourceOrganisationID | one |  |
| Referred to by | [ConnectedSourceRegistryEntry.1.4.0](ConnectedSourceRegistryEntry.1.4.0.md) | SourceOrganisationID | one |  |
| Referred to by | [ConnectedSourceRegistryEntry.1.5.0](ConnectedSourceRegistryEntry.1.5.0.md) | SourceOrganisationID | one |  |
| Referred to by | [Coring.1.0.0](Coring.1.0.0.md) | ServiceCompanyID | one |  |
| Referred to by | [Coring.1.1.0](Coring.1.1.0.md) | ServiceCompanyID | one |  |
| Referred to by | [Coring.1.1.1](Coring.1.1.1.md) | ServiceCompanyID | one | Deprecated |
| Referred to by | [Document.2.0.0](../work-product-component/Document.2.0.0.md) | ProducedByOrganisationID | one |  |
| Referred to by | [Document.2.0.0](../work-product-component/Document.2.0.0.md) | ProducedForOrganisationID | one |  |
| Referred to by | [FlowTest.1.0.0](../work-product-component/FlowTest.1.0.0.md) | TestedByID | one |  |
| Referred to by | [FluidsProgram.1.0.0](FluidsProgram.1.0.0.md) | FluidsSupplierID | one |  |
| Referred to by | [FluidsProgram.1.1.0](FluidsProgram.1.1.0.md) | FluidsSupplierID | one |  |
| Referred to by | [FluidsProgram.1.2.0](FluidsProgram.1.2.0.md) | FluidsSupplierID | one |  |
| Referred to by | [FluidsProgram.1.3.0](FluidsProgram.1.3.0.md) | FluidsSupplierID | one |  |
| Referred to by | [FluidsReport.1.0.0](FluidsReport.1.0.0.md) | Fluid[].CompanyID | one |  |
| Referred to by | [FluidsReport.1.1.0](FluidsReport.1.1.0.md) | Fluid[].CompanyID | one |  |
| Referred to by | [FluidsReport.1.2.0](FluidsReport.1.2.0.md) | Fluid[].CompanyID | one |  |
| Referred to by | [GravityMagneticAcquisitionSurvey.1.0.0](GravityMagneticAcquisitionSurvey.1.0.0.md) | ServiceCompanyID | one |  |
| Referred to by | [OperationsReport.1.0.0](OperationsReport.1.0.0.md) | DrillActivity[].OperatorID | one |  |
| Referred to by | [OperationsReport.1.0.0](OperationsReport.1.0.0.md) | DrillActivity[].ServiceProviderID | one |  |
| Referred to by | [OperationsReport.1.0.0](OperationsReport.1.0.0.md) | CustomerId | one |  |
| Referred to by | [OperationsReport.1.0.0](OperationsReport.1.0.0.md) | StewardingCompanyID | one |  |
| Referred to by | [OperationsReport.1.0.0](OperationsReport.1.0.0.md) | StewardingCompanyTeamID | one |  |
| Referred to by | [OperationsReport.1.0.0](OperationsReport.1.0.0.md) | Personnel[].OrganizationID | one |  |
| Referred to by | [OperationsReport.1.0.0](OperationsReport.1.0.0.md) | Incident[].OrganisationID | one |  |
| Referred to by | [OperationsReport.1.1.0](OperationsReport.1.1.0.md) | DrillActivity[].OperatorID | one | Deprecated |
| Referred to by | [OperationsReport.1.1.0](OperationsReport.1.1.0.md) | DrillActivity[].ServiceProviderID | one | Deprecated |
| Referred to by | [OperationsReport.1.1.0](OperationsReport.1.1.0.md) | OperationsActivity[].OperatorID | one |  |
| Referred to by | [OperationsReport.1.1.0](OperationsReport.1.1.0.md) | OperationsActivity[].ServiceProviderID | one |  |
| Referred to by | [OperationsReport.1.1.0](OperationsReport.1.1.0.md) | CustomerId | one | Deprecated |
| Referred to by | [OperationsReport.1.1.0](OperationsReport.1.1.0.md) | StewardingCompanyID | one | Deprecated |
| Referred to by | [OperationsReport.1.1.0](OperationsReport.1.1.0.md) | StewardingCompanyTeamID | one | Deprecated |
| Referred to by | [OperationsReport.1.1.0](OperationsReport.1.1.0.md) | Personnel[].OrganizationID | one |  |
| Referred to by | [OperationsReport.1.1.0](OperationsReport.1.1.0.md) | Incident[].OrganisationID | one |  |
| Referred to by | [OperationsReport.1.2.0](OperationsReport.1.2.0.md) | DrillActivity[].OperatorID | one | Deprecated |
| Referred to by | [OperationsReport.1.2.0](OperationsReport.1.2.0.md) | DrillActivity[].ServiceProviderID | one | Deprecated |
| Referred to by | [OperationsReport.1.2.0](OperationsReport.1.2.0.md) | OperationsActivity[].OperatorID | one |  |
| Referred to by | [OperationsReport.1.2.0](OperationsReport.1.2.0.md) | OperationsActivity[].ServiceProviderID | one |  |
| Referred to by | [OperationsReport.1.2.0](OperationsReport.1.2.0.md) | CustomerId | one | Deprecated |
| Referred to by | [OperationsReport.1.2.0](OperationsReport.1.2.0.md) | StewardingCompanyID | one | Deprecated |
| Referred to by | [OperationsReport.1.2.0](OperationsReport.1.2.0.md) | StewardingCompanyTeamID | one | Deprecated |
| Referred to by | [OperationsReport.1.2.0](OperationsReport.1.2.0.md) | Personnel[].OrganizationID | one |  |
| Referred to by | [OperationsReport.1.2.0](OperationsReport.1.2.0.md) | Incident[].OrganisationID | one |  |
| Referred to by | [OperationsReport.1.3.0](OperationsReport.1.3.0.md) | DrillActivity[].OperatorID | one | Deprecated |
| Referred to by | [OperationsReport.1.3.0](OperationsReport.1.3.0.md) | DrillActivity[].ServiceProviderID | one | Deprecated |
| Referred to by | [OperationsReport.1.3.0](OperationsReport.1.3.0.md) | OperationsActivity[].OperatorID | one |  |
| Referred to by | [OperationsReport.1.3.0](OperationsReport.1.3.0.md) | OperationsActivity[].ServiceProviderID | one |  |
| Referred to by | [OperationsReport.1.3.0](OperationsReport.1.3.0.md) | CustomerId | one | Deprecated |
| Referred to by | [OperationsReport.1.3.0](OperationsReport.1.3.0.md) | StewardingCompanyID | one | Deprecated |
| Referred to by | [OperationsReport.1.3.0](OperationsReport.1.3.0.md) | StewardingCompanyTeamID | one | Deprecated |
| Referred to by | [OperationsReport.1.3.0](OperationsReport.1.3.0.md) | Personnel[].OrganizationID | one |  |
| Referred to by | [OperationsReport.1.3.0](OperationsReport.1.3.0.md) | Incident[].OrganisationID | one |  |
| Referred to by | [OperationsReport.1.4.0](OperationsReport.1.4.0.md) | DrillActivity[].OperatorID | one | Deprecated |
| Referred to by | [OperationsReport.1.4.0](OperationsReport.1.4.0.md) | DrillActivity[].ServiceProviderID | one | Deprecated |
| Referred to by | [OperationsReport.1.4.0](OperationsReport.1.4.0.md) | OperationsActivity[].OperatorID | one |  |
| Referred to by | [OperationsReport.1.4.0](OperationsReport.1.4.0.md) | OperationsActivity[].ServiceProviderID | one |  |
| Referred to by | [OperationsReport.1.4.0](OperationsReport.1.4.0.md) | CustomerId | one | Deprecated |
| Referred to by | [OperationsReport.1.4.0](OperationsReport.1.4.0.md) | StewardingCompanyID | one | Deprecated |
| Referred to by | [OperationsReport.1.4.0](OperationsReport.1.4.0.md) | StewardingCompanyTeamID | one | Deprecated |
| Referred to by | [OperationsReport.1.4.0](OperationsReport.1.4.0.md) | Personnel[].OrganizationID | one |  |
| Referred to by | [OperationsReport.1.4.0](OperationsReport.1.4.0.md) | Incident[].OrganisationID | one |  |
| Referred to by | [Organisation.1.1.0](Organisation.1.1.0.md) | ParentOrganisationID | one |  |
| Referred to by | [PerforationInterval.1.0.0](PerforationInterval.1.0.0.md) | GunCarrierManufacturerID | one |  |
| Referred to by | [PerforationInterval.1.0.0](PerforationInterval.1.0.0.md) | ChargeManufacturerID | one |  |
| Referred to by | [PerforationInterval.1.1.0](PerforationInterval.1.1.0.md) | GunCarrierManufacturerID | one |  |
| Referred to by | [PerforationInterval.1.1.0](PerforationInterval.1.1.0.md) | ChargeManufacturerID | one |  |
| Referred to by | [PerforationInterval.1.2.0](PerforationInterval.1.2.0.md) | GunCarrierManufacturerID | one |  |
| Referred to by | [PerforationInterval.1.2.0](PerforationInterval.1.2.0.md) | ChargeManufacturerID | one |  |
| Referred to by | [PerforationJob.1.0.0](PerforationJob.1.0.0.md) | ContractorID | one |  |
| Referred to by | [PerforationJob.1.1.0](PerforationJob.1.1.0.md) | ContractorID | one |  |
| Referred to by | [PerforationJob.1.2.0](PerforationJob.1.2.0.md) | ContractorID | one |  |
| Referred to by | [PlannedCementJob.1.0.0](PlannedCementJob.1.0.0.md) | ContractorID | one |  |
| Referred to by | [PlannedCementJob.1.1.0](PlannedCementJob.1.1.0.md) | ContractorID | one |  |
| Referred to by | [PlannedCementJob.1.2.0](PlannedCementJob.1.2.0.md) | ContractorID | one |  |
| Referred to by | [PlannedCementJob.1.3.0](PlannedCementJob.1.3.0.md) | ContractorID | one |  |
| Referred to by | [PlannedCementJob.1.4.0](PlannedCementJob.1.4.0.md) | ContractorID | one |  |
| Referred to by | [PlannedCementJob.1.4.0](PlannedCementJob.1.4.0.md) | CementStages[].CementingFluid.CementAdditives[].AdditiveVendorID | one |  |
| Referred to by | [PPFGDataset.1.0.0](../work-product-component/PPFGDataset.1.0.0.md) | ServiceCompanyID | one |  |
| Referred to by | [PPFGDataset.1.1.0](../work-product-component/PPFGDataset.1.1.0.md) | ServiceCompanyID | one |  |
| Referred to by | [PPFGDataset.1.2.0](../work-product-component/PPFGDataset.1.2.0.md) | ServiceCompanyID | one |  |
| Referred to by | [ProcessedInSAR.1.0.0](../work-product-component/ProcessedInSAR.1.0.0.md) | ServiceCompanyID | one |  |
| Referred to by | [ProcessedInSAR.1.1.0](../work-product-component/ProcessedInSAR.1.1.0.md) | ServiceCompanyID | one |  |
| Referred to by | [ProcessedInSAR.1.2.0](../work-product-component/ProcessedInSAR.1.2.0.md) | ServiceCompanyID | one |  |
| Referred to by | [Rig.1.0.0](Rig.1.0.0.md) | OwnerID | one |  |
| Referred to by | [Rig.1.1.0](Rig.1.1.0.md) | OwnerID | one |  |
| Referred to by | [Rig.1.2.0](Rig.1.2.0.md) | OwnerID | one |  |
| Referred to by | [Risk.1.0.0](Risk.1.0.0.md) | AffectedPersonnel | one |  |
| Referred to by | [Risk.1.1.0](Risk.1.1.0.md) | AffectedPersonnel | one |  |
| Referred to by | [Risk.1.2.0](Risk.1.2.0.md) | AffectedPersonnel | one |  |
| Referred to by | [RockImage.1.0.0](../work-product-component/RockImage.1.0.0.md) | ServiceCompanyID | one |  |
| Referred to by | [RockImage.1.1.0](../work-product-component/RockImage.1.1.0.md) | ServiceCompanyID | one |  |
| Referred to by | [RockImage.1.2.0](../work-product-component/RockImage.1.2.0.md) | ServiceCompanyID | one |  |
| Referred to by | [RockImage.1.3.0](../work-product-component/RockImage.1.3.0.md) | ServiceCompanyID | one |  |
| Referred to by | [RockImage.1.3.1](../work-product-component/RockImage.1.3.1.md) | ServiceCompanyID | one | Deprecated |
| Referred to by | [RockSample.1.0.0](RockSample.1.0.0.md) | SampleOwnerID | one |  |
| Referred to by | [RockSample.1.1.0](RockSample.1.1.0.md) | SampleOwnerID | one |  |
| Referred to by | [RockSample.1.1.1](RockSample.1.1.1.md) | SampleOwnerID | one | Deprecated |
| Referred to by | [RockSampleAnalysis.1.0.0](../work-product-component/RockSampleAnalysis.1.0.0.md) | AnalysisOrganisationID | one |  |
| Referred to by | [RockSampleAnalysis.1.1.0](../work-product-component/RockSampleAnalysis.1.1.0.md) | AnalysisOrganisationID | one |  |
| Referred to by | [RockSampleAnalysis.1.2.0](../work-product-component/RockSampleAnalysis.1.2.0.md) | AnalysisOrganisationID | one |  |
| Referred to by | [RockSampleAnalysis.1.3.0](../work-product-component/RockSampleAnalysis.1.3.0.md) | AnalysisOrganisationID | one |  |
| Referred to by | [RockSampleAnalysis.1.3.1](../work-product-component/RockSampleAnalysis.1.3.1.md) | AnalysisOrganisationID | one | Deprecated |
| Referred to by | [Sample.2.0.0](Sample.2.0.0.md) | SampleAcquisition.CollectionServiceCompanyID | one |  |
| Referred to by | [Sample.2.0.0](Sample.2.0.0.md) | SampleAcquisition.HandlingServiceCompanyID | one |  |
| Referred to by | [Sample.2.1.0](Sample.2.1.0.md) | SampleAcquisition.CollectionServiceCompanyID | one |  |
| Referred to by | [Sample.2.1.0](Sample.2.1.0.md) | SampleAcquisition.HandlingServiceCompanyID | one |  |
| Referred to by | [Sample.3.0.0](Sample.3.0.0.md) | SampleAcquisition.CollectionServiceCompanyID | one |  |
| Referred to by | [Sample.3.0.0](Sample.3.0.0.md) | SampleAcquisition.HandlingServiceCompanyID | one |  |
| Referred to by | [SampleChainOfCustodyEvent.1.0.0](SampleChainOfCustodyEvent.1.0.0.md) | CustodyEventLocationID | one |  |
| Referred to by | [SampleChainOfCustodyEvent.1.1.0](SampleChainOfCustodyEvent.1.1.0.md) | CustodyEventLocationID | one |  |
| Referred to by | [SampleContainer.1.0.0](SampleContainer.1.0.0.md) | ManufacturerID | one |  |
| Referred to by | [SampleContainer.1.0.0](SampleContainer.1.0.0.md) | OwnerID | one |  |
| Referred to by | [SampleImage.1.0.0](../work-product-component/SampleImage.1.0.0.md) | ServiceCompanyID | one |  |
| Referred to by | [SampleImage.1.1.0](../work-product-component/SampleImage.1.1.0.md) | ServiceCompanyID | one |  |
| Referred to by | [SamplesAnalysesReport.1.0.0](../work-product-component/SamplesAnalysesReport.1.0.0.md) | LaboratoryIDs[] | many (as array) |  |
| Referred to by | [SamplesAnalysis.1.0.0](../work-product-component/SamplesAnalysis.1.0.0.md) | LaboratoryIDs[] | many (as array) |  |
| Referred to by | [SamplesAnalysis.2.0.0](../work-product-component/SamplesAnalysis.2.0.0.md) | LaboratoryIDs[] | many (as array) |  |
| Referred to by | [StimulationJob.1.0.0](../work-product-component/StimulationJob.1.0.0.md) | ContractorID | one |  |
| Referred to by | [StimulationJob.1.1.0](../work-product-component/StimulationJob.1.1.0.md) | ContractorID | one |  |
| Referred to by | [StimulationStage.1.0.0](../work-product-component/StimulationStage.1.0.0.md) | JobStep[].Fluid.SupplierID | one |  |
| Referred to by | [SurveyProgram.1.0.0](SurveyProgram.1.0.0.md) | SurveySections[].SurveyCompanyID | one |  |
| Referred to by | [SurveyProgram.1.1.0](SurveyProgram.1.1.0.md) | SurveySections[].SurveyCompanyID | one |  |
| Referred to by | [SurveyProgram.1.2.0](SurveyProgram.1.2.0.md) | SurveySections[].SurveyCompanyID | one |  |
| Referred to by | [TubularAssembly.2.1.0](TubularAssembly.2.1.0.md) | ContractorID | one |  |
| Referred to by | [TubularComponent.1.0.0](../work-product-component/TubularComponent.1.0.0.md) | ManufacturerID | one |  |
| Referred to by | [TubularComponent.1.0.0](../work-product-component/TubularComponent.1.0.0.md) | SupplierID | one |  |
| Referred to by | [TubularComponent.1.1.0](../work-product-component/TubularComponent.1.1.0.md) | ManufacturerID | one |  |
| Referred to by | [TubularComponent.1.1.0](../work-product-component/TubularComponent.1.1.0.md) | SupplierID | one |  |
| Referred to by | [TubularComponent.1.2.0](../work-product-component/TubularComponent.1.2.0.md) | ManufacturerID | one |  |
| Referred to by | [TubularComponent.1.2.0](../work-product-component/TubularComponent.1.2.0.md) | SupplierID | one |  |
| Referred to by | [TubularComponent.1.3.0](../work-product-component/TubularComponent.1.3.0.md) | ManufacturerID | one |  |
| Referred to by | [TubularComponent.1.3.0](../work-product-component/TubularComponent.1.3.0.md) | SupplierID | one |  |
| Referred to by | [TubularComponent.2.0.0](TubularComponent.2.0.0.md) | ManufacturerID | one |  |
| Referred to by | [TubularComponent.2.0.0](TubularComponent.2.0.0.md) | SupplierID | one |  |
| Referred to by | [TubularComponent.2.1.0](TubularComponent.2.1.0.md) | ManufacturerID | one |  |
| Referred to by | [TubularComponent.2.1.0](TubularComponent.2.1.0.md) | SupplierID | one |  |
| Referred to by | [TubularComponent.2.2.0](TubularComponent.2.2.0.md) | ManufacturerID | one |  |
| Referred to by | [TubularComponent.2.2.0](TubularComponent.2.2.0.md) | SupplierID | one |  |
| Referred to by | [TubularComponent.2.3.0](TubularComponent.2.3.0.md) | ManufacturerID | one |  |
| Referred to by | [TubularComponent.2.3.0](TubularComponent.2.3.0.md) | SupplierID | one |  |
| Referred to by | [TubularComponent.2.4.0](TubularComponent.2.4.0.md) | ManufacturerID | one |  |
| Referred to by | [TubularComponent.2.4.0](TubularComponent.2.4.0.md) | SupplierID | one |  |
| Referred to by | [TubularUmbilical.2.0.0](TubularUmbilical.2.0.0.md) | ManufacturerID | one |  |
| Referred to by | [UserProfile.1.0.0](UserProfile.1.0.0.md) | UserCompanyID | one |  |
| Referred to by | [UserProfile.1.0.0](UserProfile.1.0.0.md) | UserDataGovernanceRoles[].OrganisationID | one |  |
| Referred to by | [WellboreTrajectory.1.0.0](../work-product-component/WellboreTrajectory.1.0.0.md) | ServiceCompanyID | one |  |
| Referred to by | [WellboreTrajectory.1.1.0](../work-product-component/WellboreTrajectory.1.1.0.md) | ServiceCompanyID | one |  |
| Referred to by | [WellboreTrajectory.1.1.0](../work-product-component/WellboreTrajectory.1.1.0.md) | CompanyID | one |  |
| Referred to by | [WellboreTrajectory.1.2.0](../work-product-component/WellboreTrajectory.1.2.0.md) | ServiceCompanyID | one |  |
| Referred to by | [WellboreTrajectory.1.2.0](../work-product-component/WellboreTrajectory.1.2.0.md) | CompanyID | one |  |
| Referred to by | [WellboreTrajectory.1.3.0](../work-product-component/WellboreTrajectory.1.3.0.md) | ServiceCompanyID | one |  |
| Referred to by | [WellboreTrajectory.1.3.0](../work-product-component/WellboreTrajectory.1.3.0.md) | CompanyID | one |  |
| Referred to by | [WellboreTrajectory.1.4.0](../work-product-component/WellboreTrajectory.1.4.0.md) | ServiceCompanyID | one |  |
| Referred to by | [WellboreTrajectory.1.4.0](../work-product-component/WellboreTrajectory.1.4.0.md) | CompanyID | one |  |
| Referred to by | [WellFluidsReport.2.0.0](../work-product-component/WellFluidsReport.2.0.0.md) | Fluid[].CompanyID | one |  |
| Referred to by | [WellLog.1.0.0](../work-product-component/WellLog.1.0.0.md) | ServiceCompanyID | one |  |
| Referred to by | [WellLog.1.1.0](../work-product-component/WellLog.1.1.0.md) | ServiceCompanyID | one |  |
| Referred to by | [WellLog.1.1.0](../work-product-component/WellLog.1.1.0.md) | CompanyID | one |  |
| Referred to by | [WellLog.1.2.0](../work-product-component/WellLog.1.2.0.md) | ServiceCompanyID | one |  |
| Referred to by | [WellLog.1.2.0](../work-product-component/WellLog.1.2.0.md) | CompanyID | one |  |
| Referred to by | [WellLog.1.3.0](../work-product-component/WellLog.1.3.0.md) | ServiceCompanyID | one |  |
| Referred to by | [WellLog.1.3.0](../work-product-component/WellLog.1.3.0.md) | CompanyID | one |  |
| Referred to by | [WellLog.1.4.0](../work-product-component/WellLog.1.4.0.md) | ServiceCompanyID | one |  |
| Referred to by | [WellLog.1.4.0](../work-product-component/WellLog.1.4.0.md) | CompanyID | one |  |
| Referred to by | [WellLog.1.5.0](../work-product-component/WellLog.1.5.0.md) | ServiceCompanyID | one | Deprecated |
| Referred to by | [WellLog.1.5.0](../work-product-component/WellLog.1.5.0.md) | CompanyID | one | Deprecated |
| Referred to by | [WellLogAcquisition.1.0.0](WellLogAcquisition.1.0.0.md) | LogRuns[].ContractorCompanyID | one |  |
| Referred to by | [WellOperationsReport.2.0.0](../work-product-component/WellOperationsReport.2.0.0.md) | OperationsActivity[].OperatorID | one |  |
| Referred to by | [WellOperationsReport.2.0.0](../work-product-component/WellOperationsReport.2.0.0.md) | OperationsActivity[].ServiceProviderID | one |  |
| Referred to by | [WellOperationsReport.2.0.0](../work-product-component/WellOperationsReport.2.0.0.md) | Personnel[].OrganizationID | one |  |
| Referred to by | [WellOperationsReport.2.0.0](../work-product-component/WellOperationsReport.2.0.0.md) | Incident[].OrganisationID | one |  |
| Referred to by | [WellOperationsReport.2.1.0](../work-product-component/WellOperationsReport.2.1.0.md) | OperationsActivity[].OperatorID | one |  |
| Referred to by | [WellOperationsReport.2.1.0](../work-product-component/WellOperationsReport.2.1.0.md) | OperationsActivity[].ServiceProviderID | one |  |
| Referred to by | [WellOperationsReport.2.1.0](../work-product-component/WellOperationsReport.2.1.0.md) | Personnel[].OrganizationID | one |  |
| Referred to by | [WellOperationsReport.2.1.0](../work-product-component/WellOperationsReport.2.1.0.md) | Incident[].OrganisationID | one |  |
| Referred to by | [WellOpsNonProductiveTime.1.0.0](../work-product-component/WellOpsNonProductiveTime.1.0.0.md) | ResponsibleCompanyID | one |  |
| Referred to by | [WellOpsNonProductiveTime.1.0.0](../work-product-component/WellOpsNonProductiveTime.1.0.0.md) | EquipmentManufacturerID | one |  |

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Organisation.1.2.0 Usage (Untyped References)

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
_**Copyright 2023, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._