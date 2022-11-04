<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# CoordinateReferenceSystem 
Used to describe any kind of coordinate reference system. The type is identified by CoordinateReferenceSystemType (used by the system) and Kind facing the end-user. The Code is according to OSDU standard a string, the EPSG standard number is available via the CodeAsNumber property. Description carries EPSG's Remark. AttributionAuthority carries EPSG's DataSource. AliasNames carry the EPSG Alias contents.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--CoordinateReferenceSystem:1.1.0`
* Schema status: PUBLISHED
* Governance Authorities: None
* Reference value type, governance model: LOCAL
* **Migration Guide** [`osdu:wks:reference-data--CoordinateReferenceSystem:1.0.0` &rarr; `osdu:wks:reference-data--CoordinateReferenceSystem:1.1.0`](../../Guides/MigrationGuides/M12/CoordinateReferenceSystem.1.0.0.md)
* Link to &rarr; [Authoring Schema CoordinateReferenceSystem.1.1.0.json](../../Authoring/reference-data/CoordinateReferenceSystem.1.1.0.json)
* Link to &rarr; [Generated Schema CoordinateReferenceSystem.1.1.0.json](../../Generated/reference-data/CoordinateReferenceSystem.1.1.0.json)
* Link to &rarr; [Community Schema Registration Resource CoordinateReferenceSystem.1.1.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu//reference-data/CoordinateReferenceSystem.1.1.0.json)
* Link to &rarr; [Example Record CoordinateReferenceSystem.1.1.0.json](../../Examples/reference-data/CoordinateReferenceSystem.1.1.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.
* Link to worked examples in context &rarr; [Topic: Generic Geometries](../../Examples/WorkedExamples/GenericGeometries/README.md)
* Link to worked examples in context &rarr; [Topic: Geo-Referenced Images](../../Examples/WorkedExamples/GeoReferencedImage/README.md)
* Link to worked examples in context &rarr; [Topic: Usage of `work-product-component--WellboreMarkerSet`](../../Examples/WorkedExamples/WellboreMarkerSet/README.md)
* Link to worked examples in context &rarr; [Topic: Trajectory Usage](../../Examples/WorkedExamples/WellboreTrajectory/README.md)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# E-R Diagrams CoordinateReferenceSystem


## Outgoing Relationships for CoordinateReferenceSystem

![CoordinateReferenceSystem](../_diagrams/reference-data/CoordinateReferenceSystem.1.1.0.png)

 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## CoordinateReferenceSystem Referenced by other Entities

![CoordinateReferenceSystem](../_diagrams/reference-data/CoordinateReferenceSystem.1.1.0.ref.png)

 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## Legend

![Legend](../_diagrams/Legend.png)

 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# CoordinateReferenceSystem Properties

## 1. Table of CoordinateReferenceSystem System Properties (Version 1.1.0)
 
|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:reference-data\-\-CoordinateReferenceSystem:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--CoordinateReferenceSystem:8cfcd4e5-9fda-5a85-93cd-4562b92e6172|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--CoordinateReferenceSystem:1.1.0|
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
 

## 2. Table of CoordinateReferenceSystem Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.0](../abstract/AbstractCommonResources.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## 3. Table of CoordinateReferenceSystem Data Properties, Section AbstractReferenceType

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
|data.CommitDate|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Commit Date|For reference values published and governed by OSDU: The date and time the record was committed into the OSDU member GitLab reference-values repository. The sole purpose of this date is to optimise the OSDU milestone upgrades. It allows the upgrade code to figure out whether or not the record must be PUT into reference value storage.|(No pattern)|date-time|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|2021-02-08T21:36:40-05:00|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## 4. Table of CoordinateReferenceSystem Data Properties, Section IndividualProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.CodeSpace| |string|optional|CRS CodeSpace|The namespace or authority name governing this CRS definition, e.g. EPSG for contents from the EPSG Geodetic Parameter Dataset.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.InformationSource| |string|optional|CRS InformationSource|The InformationSource providing the CRS definition if different from AttributionAuthority.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.RevisionDate| |string|optional|CRS Revision Date|The revision date of this CRS.|(No pattern)|date-time|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Kind| |string|optional|CRS Kind|The kind of CRS, e.g. bound, compound, derived, engineering, geocentric, geographic 2D, geographic 3D, projected, vertical.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.CodeAsNumber| |integer|optional|Code (int32)|The code as number as opposed to the Code defined as a string.|(No pattern)|int32|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.CoordinateReferenceSystemType| |enum string|optional|CRS Type|The type of coordinate reference system. This is an enumeration of concrete sub-types.|<code>BoundCRS&#124;CompoundCRS&#124;DerivedCRS&#124;EngineeringCRS&#124;GeodeticCRS&#124;ProjectedCRS&#124;VerticalCRS</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|BoundCRS|
|_data.HorizontalCRS_| |_object_|_optional_|_Horizontal CRS_|_The horizontal CRS reference of a CompoundCRS. Only populated for CoordinateReferenceSystemType==CompoundCRS._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|_data.HorizontalCRS.AuthorityCode_| |_object_|_optional_|_Horizontal CRS Authority Code_|_The HorizontalCRS authority code, corresponding to the ISO19111 ID and 'projjson' id._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.HorizontalCRS.AuthorityCode.Authority| |string|optional|Horizontal CRS Authority|The authority governing the 'Code'.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|EPSG|
|data.HorizontalCRS.AuthorityCode.Code| |integer|optional|Horizontal CRS Code|The code assigned by the 'Authority'.|(No pattern)|int32|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|32615|
|data.HorizontalCRS.Name| |string|optional|Horizontal CRS Name.|The name of the HorizontalCrs.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|WGS 84 / UTM zone 15N|
|data.HorizontalCRS.HorizontalCRSID &rarr; [CoordinateReferenceSystem](CoordinateReferenceSystem.1.1.0.md)| |string|optional|Horizontal CRS Reference|The relationship to the HorizontalCrs.|<code>^[\w\-\.]+:reference-data\-\-CoordinateReferenceSystem:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [CoordinateReferenceSystem](CoordinateReferenceSystem.1.1.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--CoordinateReferenceSystem:Projected:EPSG::32615:|
|_data.VerticalCRS_| |_object_|_optional_|_Vertical CRS_|_The vertical CRS reference of a CompoundCRS. Only populated for CoordinateReferenceSystemType==CompoundCRS._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|_data.VerticalCRS.AuthorityCode_| |_object_|_optional_|_Vertical CRS Authority Code_|_The VerticalCRS authority code, corresponding to the ISO19111 ID and 'projjson' id._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.VerticalCRS.AuthorityCode.Authority| |string|optional|Vertical CRS Authority|The authority governing the 'Code'.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|EPSG|
|data.VerticalCRS.AuthorityCode.Code| |integer|optional|Vertical CRS Code|The code assigned by the 'Authority'.|(No pattern)|int32|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|5714|
|data.VerticalCRS.Name| |string|optional|Vertical CRS Name.|The name of the VerticalCrs.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|Mean Sea Level|
|data.VerticalCRS.VerticalCRSID &rarr; [CoordinateReferenceSystem](CoordinateReferenceSystem.1.1.0.md)| |string|optional|Vertical CRS Reference|The relationship to the VerticalCrs.|<code>^[\w\-\.]+:reference-data\-\-CoordinateReferenceSystem:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [CoordinateReferenceSystem](CoordinateReferenceSystem.1.1.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--CoordinateReferenceSystem:Vertical:EPSG::5714:|
|_data.Transformation_| |_object_|_optional_|_Bound Transformation_|_The Transformation bound to the BaseCRS in a BoundCRS. Only populated for CoordinateReferenceSystemType==BoundCRS._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|_data.Transformation.AuthorityCode_| |_object_|_optional_|_Transformation Authority Code_|_The Transformation authority code, corresponding to the ISO19111 ID and 'projjson' id._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.Transformation.AuthorityCode.Authority| |string|optional|Transformation Authority|The authority governing the 'Code'.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|EPSG|
|data.Transformation.AuthorityCode.Code| |integer|optional|Transformation Code|The code assigned by the 'Authority'.|(No pattern)|int32|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|1613|
|data.Transformation.Name| |string|optional|Transformation Name.|The name of the Transformation.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|ED50 to WGS 84 (24)|
|data.Transformation.TransformationID &rarr; [CoordinateTransformation](CoordinateTransformation.1.1.0.md)| |string|optional|BoundCRS Transformation Reference|The relationship to the bound transformation.|<code>^[\w\-\.]+:reference-data\-\-CoordinateTransformation:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [CoordinateTransformation](CoordinateTransformation.1.1.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--CoordinateTransformation:EPSG::1613:|
|_data.Datum_| |_object_|_optional_|_Datum_|_The datum of this CRS. Only populated for CoordinateReferenceSystemType in [GeographicCRS, VerticalCRS, EngineeringCRS]._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|_data.Datum.AuthorityCode_| |_object_|_optional_|_Datum Authority Code_|_The Datum authority code, corresponding to the ISO19111 ID and 'projjson' id._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.Datum.AuthorityCode.Authority| |string|optional|Datum Authority|The authority governing the 'Code'.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|EPSG|
|data.Datum.AuthorityCode.Code| |integer|optional|Datum Code|The code assigned by the 'Authority'.|(No pattern)|int32|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|6230|
|data.Datum.Name| |string|optional|Datum Name.|The name of the Datum.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_data.DatumEnsemble_| |_object_|_optional_|_DatumEnsemble_|_The DatumEnsemble for the CRS's datum. Only populated for GeographicCRS._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|_data.DatumEnsemble.AuthorityCode_| |_object_|_optional_|_DatumEnsemble Authority Code_|_The DatumEnsemble authority code, corresponding to the ISO19111 ID and 'projjson' id._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.DatumEnsemble.AuthorityCode.Authority| |string|optional|DatumEnsemble Authority|The authority governing the 'Code'.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|EPSG|
|data.DatumEnsemble.AuthorityCode.Code| |integer|optional|DatumEnsemble Code|The code assigned by the 'Authority'.|(No pattern)|int32|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|6326|
|data.DatumEnsemble.Name| |string|optional|DatumEnsemble Name.|The name of the DatumEnsemble.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|World Geodetic System 1984 ensemble|
|_data.Projection_| |_object_|_optional_|_Projection_|_The projection operation of a ProjectedCRS. Only populated for CoordinateReferenceSystemType==ProjectedCRS._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|_data.Projection.AuthorityCode_| |_object_|_optional_|_Projection Operation Authority Code_|_The Projection Operation authority code, corresponding to the ISO19111 ID and 'projjson' id._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.Projection.AuthorityCode.Authority| |string|optional|Projection Operation Authority|The projection operation  authority governing the 'Code'.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|EPSG|
|data.Projection.AuthorityCode.Code| |integer|optional|Projection Operation Code|The projection operation code assigned by the 'Authority'.|(No pattern)|int32|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|16031|
|data.Projection.Name| |string|optional|Projection Name.|The name of the projection.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|UTM zone 31N|
|_data.BaseCRS_| |_object_|_optional_|_Base CRS_|_The base geographic CRS of this projected CRS. Only populated for CoordinateReferenceSystemType==ProjectedCRS._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|_data.BaseCRS.AuthorityCode_| |_object_|_optional_|_Base CRS Authority Code_|_The BaseCRS authority code, corresponding to the ISO19111 ID and 'projjson' id._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.BaseCRS.AuthorityCode.Authority| |string|optional|Base CRS Authority|The authority governing the 'Code'.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|EPSG|
|data.BaseCRS.AuthorityCode.Code| |integer|optional|Base CRS Code|The code assigned by the 'Authority'.|(No pattern)|int32|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|4230|
|data.BaseCRS.Name| |string|optional|Base CRS Name.|The name of the base CRS.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|ED50|
|data.BaseCRS.BaseCRSID &rarr; [CoordinateReferenceSystem](CoordinateReferenceSystem.1.1.0.md)| |string|optional|BaseCRS Reference|The relationship to the BaseCRS.|<code>^[\w\-\.]+:reference-data\-\-CoordinateReferenceSystem:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [CoordinateReferenceSystem](CoordinateReferenceSystem.1.1.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--CoordinateReferenceSystem:Geographic2D:EPSG:4230:|
|_data.SourceCRS_| |_object_|_optional_|_Source CRS_|_The source CRS of a BoundCRS. Only populated for CoordinateReferenceSystemType==BoundCRS._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|_data.SourceCRS.AuthorityCode_| |_object_|_optional_|_Source CRS Authority Code_|_The SourceCRS authority code, corresponding to the ISO19111 ID and 'projjson' id._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.SourceCRS.AuthorityCode.Authority| |string|optional|Source CRS Authority|The authority governing the 'Code'.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|EPSG|
|data.SourceCRS.AuthorityCode.Code| |integer|optional|Source CRS Code|The code assigned by the 'Authority'.|(No pattern)|int32|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|23031|
|data.SourceCRS.Name| |string|optional|Source CRS Name.|The name of the Source CRS.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|ED50 / UTM zone 31N|
|data.SourceCRS.SourceCRSID &rarr; [CoordinateReferenceSystem](CoordinateReferenceSystem.1.1.0.md)| |string|optional|Source CRS Reference|The relationship to the source CoordinateRefSystem.|<code>^[\w\-\.]+:reference-data\-\-CoordinateReferenceSystem:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [CoordinateReferenceSystem](CoordinateReferenceSystem.1.1.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--CoordinateReferenceSystem:Projected:EPSG::23031:|
|_data.TargetCRS_| |_object_|_optional_|_Target CRS_|_The target CRS of this bound CRS. Only populated for CoordinateReferenceSystemType==BoundCRS._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|_data.TargetCRS.AuthorityCode_| |_object_|_optional_|_Target CRS Authority Code_|_The TargetCRS authority code, corresponding to the ISO19111 ID and 'projjson' id._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.TargetCRS.AuthorityCode.Authority| |string|optional|Target CRS Authority|The authority governing the 'Code'.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|EPSG|
|data.TargetCRS.AuthorityCode.Code| |integer|optional|Target CRS Code|The code assigned by the 'Authority'.|(No pattern)|int32|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|4326|
|data.TargetCRS.Name| |string|optional|Target CRS Name.|The name of the base CRS.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|WGS 84|
|data.TargetCRS.TargetCRSID &rarr; [CoordinateReferenceSystem](CoordinateReferenceSystem.1.1.0.md)| |string|optional|Target CRS Reference|The relationship to the TargetCRS.|<code>^[\w\-\.]+:reference-data\-\-CoordinateReferenceSystem:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [CoordinateReferenceSystem](CoordinateReferenceSystem.1.1.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--CoordinateReferenceSystem:Geographic2D:EPSG::4326:|
|_data.Usages[]_| |_object_|_optional_|_Usage_|_Contextual information about scope and extent/area of use. Fragment Description: Scope and extent information about the described CRS._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|_data.Usages[].AuthorityCode_| |_object_|_optional_|_Usage Authority Code_|_The Usage authority code, corresponding to the ISO19111 ID and 'projjson' id._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.Usages[].AuthorityCode.Authority| |string|optional|Usage Authority|The authority governing the 'Code'.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|EPSG|
|data.Usages[].AuthorityCode.Code| |integer|optional|Usage Code|The code assigned by the 'Authority'.|(No pattern)|int32|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|6394|
|data.Usages[].Name| |string|optional|Usage Name.|The name of the Usage.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|Europe - 0°E to 6°E and ED50 by country|
|_data.Usages[].Extent_| |_object_|_optional_|_Extent_|_Extent or area of use information._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|_data.Usages[].Extent.AuthorityCode_| |_object_|_optional_|_Extent Authority Code_|_The Extent authority code, corresponding to the ISO19111 ID and 'projjson' id._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.Usages[].Extent.AuthorityCode.Authority| |string|optional|Extent Authority|The authority governing the 'Code'.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|EPSG|
|data.Usages[].Extent.AuthorityCode.Code| |integer|optional|Extent Code|The code assigned by the 'Authority'.|(No pattern)|int32|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|1634|
|data.Usages[].Extent.Name| |string|optional|Extent Name.|The name of the Extent.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|Europe - 0°E to 6°E and ED50 by country|
|data.Usages[].Extent.Description| |string|optional|Extent Description.|The description of the Extent.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|Europe - between 0°E and 6°E - Andorra; Denmark (North Sea); Germany offshore; Netherlands offshore; Norway including Svalbard - onshore and offshore; Spain - onshore (mainland and Balearic Islands); United Kingdom (UKCS) offshore.|
|data.Usages[].Extent.BoundingBoxSouthBoundLatitude| |number|optional|South Latitude|Southern latitude limit of the bounding box in degrees based on WGS 84|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|38.56|
|data.Usages[].Extent.BoundingBoxWestBoundLongitude| |number|optional|West Longitude|Western longitude limit of the bounding box in degrees based on WGS 84|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|0.0|
|data.Usages[].Extent.BoundingBoxEastBoundLongitude| |number|optional|East Longitude|Eastern longitude limit of the bounding box in degrees based on WGS 84|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|6.01|
|data.Usages[].Extent.BoundingBoxNorthBoundLatitude| |number|optional|North Latitude|Northern latitude limit of the bounding box in degrees based on WGS 84|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|82.41|
|_data.Usages[].Scope_| |_object_|_optional_|_Scope_|_Scope declaration._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|_data.Usages[].Scope.AuthorityCode_| |_object_|_optional_|_Scope Authority Code_|_The Scope authority code, corresponding to the ISO19111 ID and 'projjson' id._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.Usages[].Scope.AuthorityCode.Authority| |string|optional|Scope Authority|The authority governing the 'Code'.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|EPSG|
|data.Usages[].Scope.AuthorityCode.Code| |integer|optional|Scope Code|The code assigned by the 'Authority'.|(No pattern)|int32|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|1142|
|data.Usages[].Scope.Name| |string|optional|Scope Name.|The name of the Scope.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|Engineering survey, topographic mapping.|
|_data.CoordinateSystem_| |_object_|_optional_|_Coordinate System_|_The coordinate system defining the dimension and individual axes used by the CRS._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|_data.CoordinateSystem.AuthorityCode_| |_object_|_optional_|_CoordinateSystem Authority Code_|_The CoordinateSystem authority code, corresponding to the ISO19111 ID and 'projjson' id._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.CoordinateSystem.AuthorityCode.Authority| |string|optional|CoordinateSystem Authority|The authority governing the 'Code'.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|EPSG|
|data.CoordinateSystem.AuthorityCode.Code| |integer|optional|CoordinateSystem Code|The code assigned by the 'Authority'.|(No pattern)|int32|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|4400|
|data.CoordinateSystem.Name| |string|optional|Coordinate System Name.|The name of the Coordinate System.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|Cartesian 2D CS. Axes: easting, northing (E,N). Orientations: east, north. UoM: m.|
|data.CoordinateSystem.HorizontalAxisUnitID &rarr; [UnitOfMeasure](UnitOfMeasure.1.0.0.md)| |string|optional|Horizontal Axis Unit|The horizontal unit for 2-dimensional or 3-dimensional coordinate systems. This property is not populated for 1-dimensional coordinate systems (Vertical CRSs).|<code>^[\w\-\.]+:reference-data\-\-UnitOfMeasure:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [UnitOfMeasure](UnitOfMeasure.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.CoordinateSystem.VerticalAxisUnitID &rarr; [UnitOfMeasure](UnitOfMeasure.1.0.0.md)| |string|optional|Vertical Axis Unit|The vertical unit for 1-dimensional or 3-dimensional coordinate systems.|<code>^[\w\-\.]+:reference-data\-\-UnitOfMeasure:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [UnitOfMeasure](UnitOfMeasure.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_data.PreferredUsage_| |_object_|_optional_|_Preferred Usage_|_Scope and extent information about the described CRS._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|_data.PreferredUsage.AuthorityCode_| |_object_|_optional_|_Preferred Usage Authority Code_|_The PreferredUsage authority code, corresponding to the ISO19111 ID and 'projjson' id._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.PreferredUsage.AuthorityCode.Authority| |string|optional|Preferred Usage Authority|The authority governing the 'Code'.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|EPSG|
|data.PreferredUsage.AuthorityCode.Code| |integer|optional|Preferred Usage Code|The code assigned by the 'Authority'.|(No pattern)|int32|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|6394|
|data.PreferredUsage.Name| |string|optional|Preferred Usage Name.|The name of the Usage.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|Europe - 0°E to 6°E and ED50 by country|
|_data.PreferredUsage.Extent_| |_object_|_optional_|_Preferred Extent_|_Extent or area of use information._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|_data.PreferredUsage.Extent.AuthorityCode_| |_object_|_optional_|_Preferred Extent Authority Code_|_The Preferred Extent authority code, corresponding to the ISO19111 ID and 'projjson' id._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.PreferredUsage.Extent.AuthorityCode.Authority| |string|optional|Preferred Extent Authority|The authority governing the 'Code'.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|EPSG|
|data.PreferredUsage.Extent.AuthorityCode.Code| |integer|optional|Preferred Extent Code|The code assigned by the 'Authority'.|(No pattern)|int32|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|1634|
|data.PreferredUsage.Extent.Name| |string|optional|Preferred Extent Name.|The name of the Extent.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|Europe - 0°E to 6°E and ED50 by country|
|data.PreferredUsage.Extent.Description| |string|optional|Extent Description.|The description of the Extent.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|Europe - between 0°E and 6°E - Andorra; Denmark (North Sea); Germany offshore; Netherlands offshore; Norway including Svalbard - onshore and offshore; Spain - onshore (mainland and Balearic Islands); United Kingdom (UKCS) offshore.|
|data.PreferredUsage.Extent.BoundingBoxSouthBoundLatitude| |number|optional|Preferred South Latitude|Southern latitude limit of the bounding box in degrees based on WGS 84|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|38.56|
|data.PreferredUsage.Extent.BoundingBoxWestBoundLongitude| |number|optional|Preferred West Longitude|Western longitude limit of the bounding box in degrees based on WGS 84|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|0.0|
|data.PreferredUsage.Extent.BoundingBoxEastBoundLongitude| |number|optional|Preferred East Longitude|Eastern longitude limit of the bounding box in degrees based on WGS 84|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|6.01|
|data.PreferredUsage.Extent.BoundingBoxNorthBoundLatitude| |number|optional|Preferred North Latitude|Northern latitude limit of the bounding box in degrees based on WGS 84|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|82.41|
|_data.PreferredUsage.Scope_| |_object_|_optional_|_Preferred Scope_|_Scope declaration._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|_data.PreferredUsage.Scope.AuthorityCode_| |_object_|_optional_|_Preferred Scope Authority Code_|_The Preferred Scope authority code, corresponding to the ISO19111 ID and 'projjson' id._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.PreferredUsage.Scope.AuthorityCode.Authority| |string|optional|Preferred Scope Authority|The authority governing the 'Code'.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|EPSG|
|data.PreferredUsage.Scope.AuthorityCode.Code| |integer|optional|Preferred Scope Code|The code assigned by the 'Authority'.|(No pattern)|int32|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|1142|
|data.PreferredUsage.Scope.Name| |string|optional|Preferred Scope Name.|The name of the Scope.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|Engineering survey, topographic mapping.|
|data.PersistableReference| |string|optional|Persistable Reference|Used for export and actionable instructions to a conversion/transformation engine. It is initially based on Esri well-known text (WKT). Eventually, when Esri WKT are convertible into ISO WKT and vice versa, the definition can be replaced by https://proj.org/schemas/v0.2/projjson.schema.json.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_data.Wgs84Coordinates_|_[AbstractFeatureCollection.1.0.0](../abstract/AbstractFeatureCollection.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_GeoJSON FeatureCollection_|_The 2-dimensional bounding box derived from the extent (Polygon or MultiPolygon) based on WGS 84 (EPSG:4326). The schema of this substructure is identical to the GeoJSON FeatureCollection https://geojson.org/schema/FeatureCollection.json. The coordinate sequence follows GeoJSON standard, i.e. longitude, latitude. CoordinateReferenceSystems with an extent crossing the anti-meridian are represented by a MultiPolygon. Fragment Description: GeoJSON feature collection as originally published in https://geojson.org/schema/FeatureCollection.json. Attention: the coordinate order is fixed: Longitude first, followed by Latitude, optionally height above MSL (EPSG:5714) as third coordinate._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## 5. Table of CoordinateReferenceSystem Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# Reference Values for CoordinateReferenceSystem.1.1.0

* Status: Published
* Governance: LOCAL
* The table below **is truncated** and shows only 100 of total 2541 values in the reference-values repository's manifest.


|`id` with prefix `namespace:reference-data--CoordinateReferenceSystem:`|Code|CoordinateReferenceSystemType|Kind|Name|PreferredUsage.AuthorityCode.Authority|PreferredUsage.AuthorityCode.Code|PreferredUsage.Extent.AuthorityCode.Authority|PreferredUsage.Extent.AuthorityCode.Code|PreferredUsage.Extent.BoundingBoxEastBoundLongitude|PreferredUsage.Extent.BoundingBoxNorthBoundLatitude|PreferredUsage.Extent.BoundingBoxSouthBoundLatitude|PreferredUsage.Extent.BoundingBoxWestBoundLongitude|PreferredUsage.Extent.Description|PreferredUsage.Extent.Name|PreferredUsage.Name|PreferredUsage.Scope.AuthorityCode.Authority|PreferredUsage.Scope.AuthorityCode.Code|PreferredUsage.Scope.Name|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|Geocentric:EPSG::3887|3887|GeodeticCRS|geocentric|IGRS|EPSG|2873|EPSG|1124|48.75|37.39|29.06|38.79|Iraq - onshore and offshore.|Iraq|Iraq|EPSG|1027|Geodesy.|
|Geocentric:EPSG::4473|4473|GeodeticCRS|geocentric|Cadastre 1997|EPSG|3328|EPSG|3340|45.35|-12.61|-13.05|44.98|Mayotte - onshore.|Mayotte - onshore|Mayotte - onshore|EPSG|1027|Geodesy.|
|Geocentric:EPSG::4897|4897|GeodeticCRS|geocentric|DGN95|EPSG|3698|EPSG|1122|141.46|7.79|-13.95|92.01|Indonesia - onshore and offshore.|Indonesia|Indonesia|EPSG|1027|Geodesy.|
|Geocentric:EPSG::4908|4908|GeodeticCRS|geocentric|GR96|EPSG|3708|EPSG|1107|7.99|87.02|56.38|-75.0|Greenland - onshore and offshore.|Greenland|Greenland|EPSG|1027|Geodesy.|
|Geocentric:EPSG::4936|4936|GeodeticCRS|geocentric|ETRS89|EPSG|3736|EPSG|1298|40.18|84.73|32.88|-16.1|Europe - onshore and offshore: Albania; Andorra; Austria; Belgium; Bosnia and Herzegovina; Bulgaria; Croatia; Cyprus; Czechia; Denmark; Estonia; Faroe Islands; Finland; France; Germany; Gibraltar; Greece; Hungary; Ireland; Italy; Kosovo; Latvia; Liechtenstein; Lithuania; Luxembourg; Malta; Moldova; Monaco; Montenegro; Netherlands; North Macedonia; Norway including Svalbard and Jan Mayen; Poland; Portugal; Romania; San Marino; Serbia; Slovakia; Slovenia; Spain; Sweden; Switzerland; United Kingdom (UK) including Channel Islands and Isle of Man; Vatican City State.|Europe - ETRF by country|Europe - ETRF by country|EPSG|1026|Spatial referencing.|
|Geocentric:EPSG::4938|4938|GeodeticCRS|geocentric|GDA94|EPSG|3738|EPSG|4177|173.34|-8.47|-60.55|93.41|Australia including Lord Howe Island, Macquarie Island, Ashmore and Cartier Islands, Christmas Island, Cocos (Keeling) Islands, Norfolk Island. All onshore and offshore.|Australia - GDA|Australia - GDA|EPSG|1027|Geodesy.|
|Geocentric:EPSG::4940|4940|GeodeticCRS|geocentric|Hartebeesthoek94|EPSG|3740|EPSG|4540|42.85|-22.13|-50.32|13.33|Eswatini (Swaziland); Lesotho; South Africa - onshore and offshore.|Africa - South Africa, Lesotho and Eswatini.|Africa - South Africa, Lesotho and Eswatini.|EPSG|1027|Geodesy.|
|Geocentric:EPSG::4942|4942|GeodeticCRS|geocentric|IRENET95|EPSG|3742|EPSG|1305|-5.34|55.43|51.39|-10.56|Ireland - onshore. United Kingdom (UK) - Northern Ireland (Ulster) - onshore.|Europe - Ireland (Republic and Ulster) - onshore|Europe - Ireland (Republic and Ulster) - onshore|EPSG|1027|Geodesy.|
|Geocentric:EPSG::4944|4944|GeodeticCRS|geocentric|ISN93|EPSG|3744|EPSG|1120|-5.55|69.59|59.96|-30.87|Iceland - onshore and offshore.|Iceland|Iceland|EPSG|1027|Geodesy.|
|Geocentric:EPSG::4946|4946|GeodeticCRS|geocentric|JGD2000|EPSG|3746|EPSG|1129|157.65|46.05|17.09|122.38|Japan - onshore and offshore.|Japan|Japan|EPSG|1027|Geodesy.|
|Geocentric:EPSG::5244|5244|GeodeticCRS|geocentric|GDBD2009|EPSG|3878|EPSG|1055|115.37|6.31|4.01|112.37|Brunei Darussalam - onshore and offshore.|Brunei|Brunei|EPSG|1027|Geodesy.|
|Geocentric:EPSG::7681|7681|GeodeticCRS|geocentric|GSK-2011|EPSG|5425|EPSG|1198|-168.97|85.19|39.87|18.92|Russian Federation - onshore and offshore.|Russia|Russia|EPSG|1027|Geodesy.|
|Geocentric:EPSG::7842|7842|GeodeticCRS|geocentric|GDA2020|EPSG|5501|EPSG|4177|173.34|-8.47|-60.55|93.41|Australia including Lord Howe Island, Macquarie Island, Ashmore and Cartier Islands, Christmas Island, Cocos (Keeling) Islands, Norfolk Island. All onshore and offshore.|Australia - GDA|Australia - GDA|EPSG|1181|Geodesy, cadastre, engineering survey, topographic mapping.|
|Geographic2D:EPSG::3819|3819|GeodeticCRS|geographic 2D|HD1909|EPSG|2825|EPSG|1119|22.9|48.58|45.74|16.11|Hungary.|Hungary|Hungary|EPSG|1027|Geodesy.|
|Geographic2D:EPSG::3889|3889|GeodeticCRS|geographic 2D|IGRS|EPSG|2875|EPSG|1124|48.75|37.39|29.06|38.79|Iraq - onshore and offshore.|Iraq|Iraq|EPSG|1183|Horizontal component of 3D system.|
|Geographic2D:EPSG::4131|4131|GeodeticCRS|geographic 2D|Indian 1960|EPSG|3016|EPSG|4007|110.0|23.4|7.99|102.14|Cambodia - onshore; Vietnam - onshore and offshore Cuu Long basin.|Asia - Cambodia and Vietnam - onshore &amp; Cuu Long basin|Asia - Cambodia and Vietnam - onshore &amp; Cuu Long basin|EPSG|1027|Geodesy.|
|Geographic2D:EPSG::4132|4132|GeodeticCRS|geographic 2D|FD58|EPSG|3017|EPSG|1300|53.61|33.22|26.21|47.13|Iran - Arwaz area and onshore Gulf coast west of 54°E, Lavan Island, offshore Balal field and South Pars blocks 2 and 3.|Iran - FD58|Iran - FD58|EPSG|1027|Geodesy.|
|Geographic2D:EPSG::4141|4141|GeodeticCRS|geographic 2D|Israel 1993|EPSG|3026|EPSG|2603|35.69|33.28|29.45|34.17|Israel - onshore; Palestine Territory - onshore.|Asia - Middle East - Israel and Palestine Territory onshore|Asia - Middle East - Israel and Palestine Territory onshore|EPSG|1027|Geodesy.|
|Geographic2D:EPSG::4143|4143|GeodeticCRS|geographic 2D|Abidjan 1987|EPSG|3028|EPSG|1075|-2.48|10.74|1.02|-8.61|Côte d&#x27;Ivoire (Ivory Coast) - onshore and offshore.|Cote d&#x27;Ivoire (Ivory Coast)|Cote d&#x27;Ivoire (Ivory Coast)|EPSG|1027|Geodesy.|
|Geographic2D:EPSG::4144|4144|GeodeticCRS|geographic 2D|Kalianpur 1937|EPSG|3029|EPSG|1308|101.17|37.07|8.02|60.86|Bangladesh - onshore; India - mainland onshore; Myanmar - onshore and Moattama area offshore; Pakistan - onshore.|Asia - Bangladesh; India; Myanmar; Pakistan - onshore|Asia - Bangladesh; India; Myanmar; Pakistan - onshore|EPSG|1027|Geodesy.|
|Geographic2D:EPSG::4145|4145|GeodeticCRS|geographic 2D|Kalianpur 1962|EPSG|3030|EPSG|1184|77.83|37.07|21.05|60.86|Pakistan - onshore and offshore.|Pakistan|Pakistan|EPSG|1027|Geodesy.|
|Geographic2D:EPSG::4146|4146|GeodeticCRS|geographic 2D|Kalianpur 1975|EPSG|3031|EPSG|3341|97.42|35.51|8.02|68.13|India - mainland onshore.|India - mainland|India - mainland|EPSG|1027|Geodesy.|
|Geographic2D:EPSG::4147|4147|GeodeticCRS|geographic 2D|Hanoi 1972|EPSG|3032|EPSG|3328|109.53|23.4|8.33|102.14|Vietnam - onshore.|Vietnam - onshore|Vietnam - onshore|EPSG|1027|Geodesy.|
|Geographic2D:EPSG::4148|4148|GeodeticCRS|geographic 2D|Hartebeesthoek94|EPSG|3033|EPSG|4540|42.85|-22.13|-50.32|13.33|Eswatini (Swaziland); Lesotho; South Africa - onshore and offshore.|Africa - South Africa, Lesotho and Eswatini.|Africa - South Africa, Lesotho and Eswatini.|EPSG|1183|Horizontal component of 3D system.|
|Geographic2D:EPSG::4149|4149|GeodeticCRS|geographic 2D|CH1903|EPSG|3034|EPSG|1286|10.49|47.81|45.82|5.96|Liechtenstein; Switzerland.|Europe - Liechtenstein and Switzerland|Europe - Liechtenstein and Switzerland|EPSG|1027|Geodesy.|
|Geographic2D:EPSG::4154|4154|GeodeticCRS|geographic 2D|ED50(ED77)|EPSG|3039|EPSG|1123|63.34|39.78|23.34|44.03|Iran - onshore and offshore.|Iran|Iran|EPSG|1027|Geodesy.|
|Geographic2D:EPSG::4159|4159|GeodeticCRS|geographic 2D|ELD79|EPSG|3044|EPSG|1143|26.21|35.23|19.5|9.31|Libya - onshore and offshore.|Libya|Libya|EPSG|1027|Geodesy.|
|Geographic2D:EPSG::4160|4160|GeodeticCRS|geographic 2D|Chos Malal 1914|EPSG|3045|EPSG|4562|-65.86|-31.91|-43.41|-72.14|Argentina - Mendoza province, Neuquen province, western La Pampa province and western Rio Negro province.|Argentina - Mendoza and Neuquen|Argentina - Mendoza and Neuquen|EPSG|1027|Geodesy.|
|Geographic2D:EPSG::4165|4165|GeodeticCRS|geographic 2D|Bissau|EPSG|3050|EPSG|3258|-13.64|12.69|10.87|-16.77|Guinea-Bissau - onshore.|Guinea-Bissau - onshore|Guinea-Bissau - onshore|EPSG|1027|Geodesy.|
|Geographic2D:EPSG::4168|4168|GeodeticCRS|geographic 2D|Accra|EPSG|3053|EPSG|1104|2.1|11.16|1.4|-3.79|Ghana - onshore and offshore.|Ghana|Ghana|EPSG|1027|Geodesy.|
|Geographic2D:EPSG::4173|4173|GeodeticCRS|geographic 2D|IRENET95|EPSG|3058|EPSG|1305|-5.34|55.43|51.39|-10.56|Ireland - onshore. United Kingdom (UK) - Northern Ireland (Ulster) - onshore.|Europe - Ireland (Republic and Ulster) - onshore|Europe - Ireland (Republic and Ulster) - onshore|EPSG|1183|Horizontal component of 3D system.|
|Geographic2D:EPSG::4191|4191|GeodeticCRS|geographic 2D|Albanian 1987|EPSG|3073|EPSG|3212|21.06|42.67|39.64|19.22|Albania - onshore.|Albania - onshore|Albania - onshore|EPSG|1027|Geodesy.|
|Geographic2D:EPSG::4192|4192|GeodeticCRS|geographic 2D|Douala 1948|EPSG|3074|EPSG|2555|10.4|4.99|2.16|8.45|Cameroon - coastal area.|Cameroon - coastal area|Cameroon - coastal area|EPSG|1027|Geodesy.|
|Geographic2D:EPSG::4196|4196|GeodeticCRS|geographic 2D|Ammassalik 1958|EPSG|3078|EPSG|2571|-36.81|65.91|65.52|-38.86|Greenland - Ammassalik area onshore.|Greenland - Ammassalik area|Greenland - Ammassalik area|EPSG|1027|Geodesy.|
|Geographic2D:EPSG::4197|4197|GeodeticCRS|geographic 2D|Garoua|EPSG|3079|EPSG|2590|14.19|9.87|8.92|12.9|Cameroon - Garoua area.|Cameroon - Garoua area|Cameroon - Garoua area|EPSG|1027|Geodesy.|
|Geographic2D:EPSG::4201|4201|GeodeticCRS|geographic 2D|Adindan|EPSG|3083|EPSG|1271|47.99|22.24|3.4|21.82|Eritrea; Ethiopia; South Sudan; Sudan.|Africa - Eritrea, Ethiopia, South Sudan and Sudan|Africa - Eritrea, Ethiopia, South Sudan and Sudan|EPSG|1027|Geodesy.|
|Geographic2D:EPSG::4202|4202|GeodeticCRS|geographic 2D|AGD66|EPSG|3084|EPSG|1279|163.2|-1.3|-47.2|109.23|Australia - onshore and offshore. Papua New Guinea - onshore.|Australasia - Australia and PNG - AGD66|Australasia - Australia and PNG - AGD66|EPSG|1027|Geodesy.|
|Geographic2D:EPSG::4203|4203|GeodeticCRS|geographic 2D|AGD84|EPSG|3085|EPSG|2576|153.61|-9.37|-38.53|109.23|Australia - Queensland, South Australia, Western Australia, federal areas offshore west of 129°E.|Australia - AGD84|Australia - AGD84|EPSG|1027|Geodesy.|
|Geographic2D:EPSG::4204|4204|GeodeticCRS|geographic 2D|Ain el Abd|EPSG|3086|EPSG|1272|55.67|32.16|16.37|34.51|Bahrain, Kuwait and Saudi Arabia - onshore.|Asia - Middle East - Bahrain, Kuwait and Saudi Arabia|Asia - Middle East - Bahrain, Kuwait and Saudi Arabia|EPSG|1027|Geodesy.|
|Geographic2D:EPSG::4205|4205|GeodeticCRS|geographic 2D|Afgooye|EPSG|3087|EPSG|3308|51.47|12.03|-1.71|40.99|Somalia - onshore.|Somalia - onshore|Somalia - onshore|EPSG|1027|Geodesy.|
|Geographic2D:EPSG::4208|4208|GeodeticCRS|geographic 2D|Aratu|EPSG|3090|EPSG|1274|-26.0|4.26|-35.71|-53.38|Brazil - offshore south and east of a line intersecting the coast at 2°55&#x27;S; onshore Tucano basin.|Brazil - Aratu|Brazil - Aratu|EPSG|1027|Geodesy.|
|Geographic2D:EPSG::4209|4209|GeodeticCRS|geographic 2D|Arc 1950|EPSG|3091|EPSG|1276|35.93|-8.19|-26.88|19.99|Botswana; Malawi; Zambia; Zimbabwe.|Africa - Botswana, Malawi, Zambia, Zimbabwe|Africa - Botswana, Malawi, Zambia, Zimbabwe|EPSG|1027|Geodesy.|
|Geographic2D:EPSG::4210|4210|GeodeticCRS|geographic 2D|Arc 1960|EPSG|3092|EPSG|1277|41.91|4.63|-11.75|28.85|Burundi, Kenya, Rwanda, Tanzania and Uganda.|Africa - Burundi, Kenya, Rwanda, Tanzania and Uganda|Africa - Burundi, Kenya, Rwanda, Tanzania and Uganda|EPSG|1027|Geodesy.|
|Geographic2D:EPSG::4211|4211|GeodeticCRS|geographic 2D|Batavia|EPSG|3093|EPSG|3666|117.01|5.97|-8.91|95.16|Indonesia - Bali, Java and western Sumatra onshore, offshore southern Java Sea, Madura Strait and western Bali Sea.|Indonesia - Java, Java Sea and western Sumatra|Indonesia - Java, Java Sea and western Sumatra|EPSG|1027|Geodesy.|
|Geographic2D:EPSG::4213|4213|GeodeticCRS|geographic 2D|Beduaram|EPSG|3095|EPSG|2771|14.9|16.7|12.8|7.81|Niger - southeast|Niger - southeast|Niger - southeast|EPSG|1027|Geodesy.|
|Geographic2D:EPSG::4214|4214|GeodeticCRS|geographic 2D|Beijing 1954|EPSG|3096|EPSG|1067|134.77|53.56|16.7|73.62|China - onshore and offshore.|China|China|EPSG|1027|Geodesy.|
|Geographic2D:EPSG::4218|4218|GeodeticCRS|geographic 2D|Bogota 1975|EPSG|3100|EPSG|3686|-66.87|13.68|-4.23|-79.1|Colombia - mainland and offshore Caribbean.|Colombia - mainland and offshore Caribbean|Colombia - mainland and offshore Caribbean|EPSG|1027|Geodesy.|
|Geographic2D:EPSG::4220|4220|GeodeticCRS|geographic 2D|Camacupa 1948|EPSG|3102|EPSG|1288|24.09|-5.82|-18.02|8.2|Angola - Angola proper - onshore and offshore.|Angola - Angola proper|Angola - Angola proper|EPSG|1136|Oil and gas exploration and production.|
|Geographic2D:EPSG::4221|4221|GeodeticCRS|geographic 2D|Campo Inchauspe|EPSG|3103|EPSG|3843|-53.65|-21.78|-54.93|-73.59|Argentina - mainland onshore and Atlantic offshore Tierra del Fuego.|Argentina - mainland onshore and offshore TdF|Argentina - mainland onshore and offshore TdF|EPSG|1027|Geodesy.|
|Geographic2D:EPSG::4222|4222|GeodeticCRS|geographic 2D|Cape|EPSG|3104|EPSG|1290|32.95|-17.78|-34.88|16.45|Botswana; Eswatini (Swaziland); Lesotho; South Africa - mainland.|Africa - Botswana, Eswatini, Lesotho and South Africa|Africa - Botswana, Eswatini, Lesotho and South Africa|EPSG|1027|Geodesy.|
|Geographic2D:EPSG::4223|4223|GeodeticCRS|geographic 2D|Carthage|EPSG|3105|EPSG|1236|13.67|38.41|30.23|7.49|Tunisia - onshore and offshore.|Tunisia|Tunisia|EPSG|1027|Geodesy.|
|Geographic2D:EPSG::4225|4225|GeodeticCRS|geographic 2D|Corrego Alegre 1970-72|EPSG|3107|EPSG|1293|-34.74|-2.68|-33.78|-58.16|Brazil - onshore - west of 54°W and south of 18°S; also south of 15°S between 54°W and 42°W; also east of 42°W.|Brazil - Corrego Alegre 1970-1972|Brazil - Corrego Alegre 1970-1972|EPSG|1027|Geodesy.|
|Geographic2D:EPSG::4227|4227|GeodeticCRS|geographic 2D|Deir ez Zor|EPSG|3109|EPSG|1623|42.38|37.3|32.31|35.04|Lebanon - onshore. Syrian Arab Republic - onshore.|Asia - Middle East - Lebanon and Syria onshore|Asia - Middle East - Lebanon and Syria onshore|EPSG|1027|Geodesy.|
|Geographic2D:EPSG::4229|4229|GeodeticCRS|geographic 2D|Egypt 1907|EPSG|3111|EPSG|1086|37.91|33.82|21.89|24.7|Egypt - onshore and offshore.|Egypt|Egypt|EPSG|1027|Geodesy.|
|Geographic2D:EPSG::4230|4230|GeodeticCRS|geographic 2D|ED50|EPSG|3112|EPSG|1296|48.61|84.73|25.71|-16.1|Europe - west: Andorra; Cyprus; Denmark - onshore and offshore; Faroe Islands - onshore; France - offshore; Germany - offshore North Sea; Gibraltar; Greece - offshore; Israel - offshore; Italy including San Marino and Vatican City State; Ireland offshore; Malta; Netherlands - offshore; North Sea; Norway including Svalbard - onshore and offshore; Portugal - mainland - offshore; Spain - onshore; Turkey - onshore and offshore; United Kingdom UKCS offshore east of 6°W including Channel Islands (Guernsey and Jersey). Egypt - Western Desert; Iraq - onshore; Jordan.|Europe - ED50 by country|Europe - ED50 by country|EPSG|1027|Geodesy.|
|Geographic2D:EPSG::4232|4232|GeodeticCRS|geographic 2D|Fahud|EPSG|3114|EPSG|4009|59.91|26.42|16.59|51.99|Oman - mainland onshore.|Oman - mainland|Oman - mainland|EPSG|1027|Geodesy.|
|Geographic2D:EPSG::4236|4236|GeodeticCRS|geographic 2D|Hu Tzu Shan 1950|EPSG|3118|EPSG|3315|122.06|25.34|21.87|119.25|Taiwan, Republic of China - onshore - Taiwan Island, Penghu (Pescadores) Islands.|Taiwan - onshore - mainland and Penghu|Taiwan - onshore - mainland and Penghu|EPSG|1027|Geodesy.|
|Geographic2D:EPSG::4237|4237|GeodeticCRS|geographic 2D|HD72|EPSG|3119|EPSG|1119|22.9|48.58|45.74|16.11|Hungary.|Hungary|Hungary|EPSG|1027|Geodesy.|
|Geographic2D:EPSG::4238|4238|GeodeticCRS|geographic 2D|ID74|EPSG|3120|EPSG|4020|141.01|5.97|-10.98|95.16|Indonesia - onshore.|Indonesia - onshore|Indonesia - onshore|EPSG|1027|Geodesy.|
|Geographic2D:EPSG::4239|4239|GeodeticCRS|geographic 2D|Indian 1954|EPSG|3121|EPSG|1304|105.64|28.55|5.63|92.2|Myanmar (Burma) - onshore; Thailand - onshore.|Asia - Myanmar and Thailand onshore|Asia - Myanmar and Thailand onshore|EPSG|1027|Geodesy.|
|Geographic2D:EPSG::4240|4240|GeodeticCRS|geographic 2D|Indian 1975|EPSG|3122|EPSG|3741|105.64|20.46|5.63|97.34|Thailand - onshore plus offshore Gulf of Thailand.|Thailand - onshore and Gulf of Thailand|Thailand - onshore and Gulf of Thailand|EPSG|1027|Geodesy.|
|Geographic2D:EPSG::4242|4242|GeodeticCRS|geographic 2D|JAD69|EPSG|3124|EPSG|3342|-76.17|18.58|17.64|-78.43|Jamaica - onshore.|Jamaica - onshore|Jamaica - onshore|EPSG|1027|Geodesy.|
|Geographic2D:EPSG::4244|4244|GeodeticCRS|geographic 2D|Kandawala|EPSG|3126|EPSG|3310|81.95|9.88|5.86|79.64|Sri Lanka - onshore.|Sri Lanka - onshore|Sri Lanka - onshore|EPSG|1027|Geodesy.|
|Geographic2D:EPSG::4254|4254|GeodeticCRS|geographic 2D|Hito XVIII 1963|EPSG|3136|EPSG|1303|-63.73|-51.65|-55.96|-74.83|Chile - Tierra del Fuego, onshore; Argentina - Tierra del Fuego, onshore and offshore Atlantic west of 66°W.|South America - Tierra del Fuego|South America - Tierra del Fuego|EPSG|1027|Geodesy.|
|Geographic2D:EPSG::4255|4255|GeodeticCRS|geographic 2D|Herat North|EPSG|3137|EPSG|1024|74.92|38.48|29.4|60.5|Afghanistan.|Afghanistan|Afghanistan|EPSG|1027|Geodesy.|
|Geographic2D:EPSG::4258|4258|GeodeticCRS|geographic 2D|ETRS89|EPSG|3140|EPSG|1298|40.18|84.73|32.88|-16.1|Europe - onshore and offshore: Albania; Andorra; Austria; Belgium; Bosnia and Herzegovina; Bulgaria; Croatia; Cyprus; Czechia; Denmark; Estonia; Faroe Islands; Finland; France; Germany; Gibraltar; Greece; Hungary; Ireland; Italy; Kosovo; Latvia; Liechtenstein; Lithuania; Luxembourg; Malta; Moldova; Monaco; Montenegro; Netherlands; North Macedonia; Norway including Svalbard and Jan Mayen; Poland; Portugal; Romania; San Marino; Serbia; Slovakia; Slovenia; Spain; Sweden; Switzerland; United Kingdom (UK) including Channel Islands and Isle of Man; Vatican City State.|Europe - ETRF by country|Europe - ETRF by country|EPSG|1026|Spatial referencing.|
|Geographic2D:EPSG::4283|4283|GeodeticCRS|geographic 2D|GDA94|EPSG|3165|EPSG|4177|173.34|-8.47|-60.55|93.41|Australia including Lord Howe Island, Macquarie Island, Ashmore and Cartier Islands, Christmas Island, Cocos (Keeling) Islands, Norfolk Island. All onshore and offshore.|Australia - GDA|Australia - GDA|EPSG|1183|Horizontal component of 3D system.|
|Geographic2D:EPSG::4289|4289|GeodeticCRS|geographic 2D|Amersfoort|EPSG|3171|EPSG|1275|7.22|53.7|50.75|3.2|Netherlands - onshore, including Waddenzee, Dutch Wadden Islands and 12-mile offshore coastal zone.|Netherlands - onshore|Netherlands - onshore|EPSG|1269|Intermediate CRS in transformation to and from projected CRS.|
|Geographic2D:EPSG::4313|4313|GeodeticCRS|geographic 2D|BD72|EPSG|3193|EPSG|1347|6.4|51.51|49.5|2.5|Belgium - onshore.|Belgium - onshore|Belgium - onshore|EPSG|1027|Geodesy.|
|Geographic2D:EPSG::4314|4314|GeodeticCRS|geographic 2D|DHDN|EPSG|3194|EPSG|2326|13.84|55.09|47.27|5.87|Germany - states of former West Germany onshore - Baden-Wurtemberg, Bayern, Bremen, Hamburg, Hessen, Niedersachsen, Nordrhein-Westfalen, Rheinland-Pfalz, Saarland, Schleswig-Holstein.|Germany - West Germany all states|Germany - West Germany all states|EPSG|1027|Geodesy.|
|Geographic2D:EPSG::4315|4315|GeodeticCRS|geographic 2D|Conakry 1905|EPSG|3195|EPSG|3257|-7.65|12.68|7.19|-15.13|Guinea - onshore.|Guinea - onshore|Guinea - onshore|EPSG|1027|Geodesy.|
|Geographic2D:EPSG::4316|4316|GeodeticCRS|geographic 2D|Dealul Piscului 1930|EPSG|3196|EPSG|3295|29.74|48.27|43.62|20.26|Romania - onshore.|Romania - onshore|Romania - onshore|EPSG|1027|Geodesy.|
|Geographic2D:EPSG::4475|4475|GeodeticCRS|geographic 2D|Cadastre 1997|EPSG|3330|EPSG|3340|45.35|-12.61|-13.05|44.98|Mayotte - onshore.|Mayotte - onshore|Mayotte - onshore|EPSG|1183|Horizontal component of 3D system.|
|Geographic2D:EPSG::4603|4603|GeodeticCRS|geographic 2D|Grenada 1953|EPSG|3437|EPSG|1551|-61.35|12.57|11.94|-61.84|Grenada and southern Grenadine Islands - onshore.|Grenada and southern Grenadines - onshore|Grenada and southern Grenadines - onshore|EPSG|1027|Geodesy.|
|Geographic2D:EPSG::4611|4611|GeodeticCRS|geographic 2D|Hong Kong 1980|EPSG|3445|EPSG|1118|114.51|22.58|22.13|113.76|China - Hong Kong - onshore and offshore.|China - Hong Kong|China - Hong Kong|EPSG|1027|Geodesy.|
|Geographic2D:EPSG::4612|4612|GeodeticCRS|geographic 2D|JGD2000|EPSG|3446|EPSG|1129|157.65|46.05|17.09|122.38|Japan - onshore and offshore.|Japan|Japan|EPSG|1183|Horizontal component of 3D system.|
|Geographic2D:EPSG::4623|4623|GeodeticCRS|geographic 2D|CSG67|EPSG|3457|EPSG|3105|-51.61|5.81|3.43|-54.45|French Guiana - coastal area.|French Guiana - coastal area|French Guiana - coastal area|EPSG|1027|Geodesy.|
|Geographic2D:EPSG::4659|4659|GeodeticCRS|geographic 2D|ISN93|EPSG|3489|EPSG|1120|-5.55|69.59|59.96|-30.87|Iceland - onshore and offshore.|Iceland|Iceland|EPSG|1183|Horizontal component of 3D system.|
|Geographic2D:EPSG::4668|4668|GeodeticCRS|geographic 2D|ED79|EPSG|3498|EPSG|1297|38.0|84.73|34.88|-10.56|Europe - west.|Europe - west|Europe - west|EPSG|1027|Geodesy.|
|Geographic2D:EPSG::4679|4679|GeodeticCRS|geographic 2D|Jouik 1961|EPSG|3509|EPSG|2967|-15.88|21.34|19.37|-17.08|Mauritania - coastal area north of Cape Timiris.|Mauritania - north coast|Mauritania - north coast|EPSG|1198|Hydrography and nautical charting.|
|Geographic2D:EPSG::4682|4682|GeodeticCRS|geographic 2D|Gulshan 303|EPSG|3512|EPSG|1041|92.67|26.64|18.56|88.01|Bangladesh - onshore and offshore.|Bangladesh|Bangladesh|EPSG|1181|Geodesy, cadastre, engineering survey, topographic mapping.|
|Geographic2D:EPSG::4701|4701|GeodeticCRS|geographic 2D|IGCB 1955|EPSG|3531|EPSG|3171|16.28|-4.28|-6.04|12.17|The Democratic Republic of the Congo (Zaire) - Lower Congo (Bas Congo)|Congo DR (Zaire) - Bas Congo|Congo DR (Zaire) - Bas Congo|EPSG|1027|Geodesy.|
|Geographic2D:EPSG::4706|4706|GeodeticCRS|geographic 2D|Egypt Gulf of Suez S-650 TL|EPSG|3536|EPSG|2341|34.27|30.01|27.19|32.34|Egypt - Gulf of Suez.|Egypt - Gulf of Suez|Egypt - Gulf of Suez|EPSG|1136|Oil and gas exploration and production.|
|Geographic2D:EPSG::4747|4747|GeodeticCRS|geographic 2D|GR96|EPSG|3577|EPSG|1107|7.99|87.02|56.38|-75.0|Greenland - onshore and offshore.|Greenland|Greenland|EPSG|1183|Horizontal component of 3D system.|
|Geographic2D:EPSG::4755|4755|GeodeticCRS|geographic 2D|DGN95|EPSG|3585|EPSG|1122|141.46|7.79|-13.95|92.01|Indonesia - onshore and offshore.|Indonesia|Indonesia|EPSG|1183|Horizontal component of 3D system.|
|Geographic2D:EPSG::5246|5246|GeodeticCRS|geographic 2D|GDBD2009|EPSG|3880|EPSG|1055|115.37|6.31|4.01|112.37|Brunei Darussalam - onshore and offshore.|Brunei|Brunei|EPSG|1183|Horizontal component of 3D system.|
|Geographic2D:EPSG::7683|7683|GeodeticCRS|geographic 2D|GSK-2011|EPSG|5427|EPSG|1198|-168.97|85.19|39.87|18.92|Russian Federation - onshore and offshore.|Russia|Russia|EPSG|1183|Horizontal component of 3D system.|
|Geographic2D:EPSG::7844|7844|GeodeticCRS|geographic 2D|GDA2020|EPSG|5503|EPSG|4177|173.34|-8.47|-60.55|93.41|Australia including Lord Howe Island, Macquarie Island, Ashmore and Cartier Islands, Christmas Island, Cocos (Keeling) Islands, Norfolk Island. All onshore and offshore.|Australia - GDA|Australia - GDA|EPSG|1181|Geodesy, cadastre, engineering survey, topographic mapping.|
|Geographic3D:EPSG::3888|3888|GeodeticCRS|geographic 3D|IGRS|EPSG|2874|EPSG|1124|48.75|37.39|29.06|38.79|Iraq - onshore and offshore.|Iraq|Iraq|EPSG|1027|Geodesy.|
|Geographic3D:EPSG::4472|4472|GeodeticCRS|geographic 3D|Cadastre 1997|EPSG|3327|EPSG|3340|45.35|-12.61|-13.05|44.98|Mayotte - onshore.|Mayotte - onshore|Mayotte - onshore|EPSG|1027|Geodesy.|
|Geographic3D:EPSG::4898|4898|GeodeticCRS|geographic 3D|DGN95|EPSG|3699|EPSG|1122|141.46|7.79|-13.95|92.01|Indonesia - onshore and offshore.|Indonesia|Indonesia|EPSG|1027|Geodesy.|
|Geographic3D:EPSG::4909|4909|GeodeticCRS|geographic 3D|GR96|EPSG|3709|EPSG|1107|7.99|87.02|56.38|-75.0|Greenland - onshore and offshore.|Greenland|Greenland|EPSG|1027|Geodesy.|
|Geographic3D:EPSG::4937|4937|GeodeticCRS|geographic 3D|ETRS89|EPSG|3737|EPSG|1298|40.18|84.73|32.88|-16.1|Europe - onshore and offshore: Albania; Andorra; Austria; Belgium; Bosnia and Herzegovina; Bulgaria; Croatia; Cyprus; Czechia; Denmark; Estonia; Faroe Islands; Finland; France; Germany; Gibraltar; Greece; Hungary; Ireland; Italy; Kosovo; Latvia; Liechtenstein; Lithuania; Luxembourg; Malta; Moldova; Monaco; Montenegro; Netherlands; North Macedonia; Norway including Svalbard and Jan Mayen; Poland; Portugal; Romania; San Marino; Serbia; Slovakia; Slovenia; Spain; Sweden; Switzerland; United Kingdom (UK) including Channel Islands and Isle of Man; Vatican City State.|Europe - ETRF by country|Europe - ETRF by country|EPSG|1026|Spatial referencing.|
|Geographic3D:EPSG::4939|4939|GeodeticCRS|geographic 3D|GDA94|EPSG|3739|EPSG|4177|173.34|-8.47|-60.55|93.41|Australia including Lord Howe Island, Macquarie Island, Ashmore and Cartier Islands, Christmas Island, Cocos (Keeling) Islands, Norfolk Island. All onshore and offshore.|Australia - GDA|Australia - GDA|EPSG|1027|Geodesy.|
|Geographic3D:EPSG::4941|4941|GeodeticCRS|geographic 3D|Hartebeesthoek94|EPSG|3741|EPSG|4540|42.85|-22.13|-50.32|13.33|Eswatini (Swaziland); Lesotho; South Africa - onshore and offshore.|Africa - South Africa, Lesotho and Eswatini.|Africa - South Africa, Lesotho and Eswatini.|EPSG|1027|Geodesy.|
|Geographic3D:EPSG::4943|4943|GeodeticCRS|geographic 3D|IRENET95|EPSG|3743|EPSG|1305|-5.34|55.43|51.39|-10.56|Ireland - onshore. United Kingdom (UK) - Northern Ireland (Ulster) - onshore.|Europe - Ireland (Republic and Ulster) - onshore|Europe - Ireland (Republic and Ulster) - onshore|EPSG|1027|Geodesy.|
|Geographic3D:EPSG::4945|4945|GeodeticCRS|geographic 3D|ISN93|EPSG|3745|EPSG|1120|-5.55|69.59|59.96|-30.87|Iceland - onshore and offshore.|Iceland|Iceland|EPSG|1027|Geodesy.|
|Geographic3D:EPSG::4947|4947|GeodeticCRS|geographic 3D|JGD2000|EPSG|3747|EPSG|1129|157.65|46.05|17.09|122.38|Japan - onshore and offshore.|Japan|Japan|EPSG|1027|Geodesy.|
|Geographic3D:EPSG::5245|5245|GeodeticCRS|geographic 3D|GDBD2009|EPSG|3879|EPSG|1055|115.37|6.31|4.01|112.37|Brunei Darussalam - onshore and offshore.|Brunei|Brunei|EPSG|1027|Geodesy.|
|Geographic3D:EPSG::7682|7682|GeodeticCRS|geographic 3D|GSK-2011|EPSG|5426|EPSG|1198|-168.97|85.19|39.87|18.92|Russian Federation - onshore and offshore.|Russia|Russia|EPSG|1027|Geodesy.|
|Geographic3D:EPSG::7843|7843|GeodeticCRS|geographic 3D|GDA2020|EPSG|5502|EPSG|4177|173.34|-8.47|-60.55|93.41|Australia including Lord Howe Island, Macquarie Island, Ashmore and Cartier Islands, Christmas Island, Cocos (Keeling) Islands, Norfolk Island. All onshore and offshore.|Australia - GDA|Australia - GDA|EPSG|1181|Geodesy, cadastre, engineering survey, topographic mapping.|

**_This reference value type contains more than 100 entries and is therefore truncated. See the reference-values repository for the complete list._**

 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# CoordinateReferenceSystem.1.1.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Referred to by | [AbstractAnyCrsFeatureCollection.1.0.0](../abstract/AbstractAnyCrsFeatureCollection.1.0.0.md) | CoordinateReferenceSystemID | one |  |
| Referred to by | [AbstractAnyCrsFeatureCollection.1.0.0](../abstract/AbstractAnyCrsFeatureCollection.1.0.0.md) | VerticalCoordinateReferenceSystemID | one |  |
| Referred to by | [AbstractAnyCrsFeatureCollection.1.1.0](../abstract/AbstractAnyCrsFeatureCollection.1.1.0.md) | CoordinateReferenceSystemID | one |  |
| Referred to by | [AbstractAnyCrsFeatureCollection.1.1.0](../abstract/AbstractAnyCrsFeatureCollection.1.1.0.md) | VerticalCoordinateReferenceSystemID | one |  |
| Referred to by | [AbstractFacilityVerticalMeasurement.1.0.0](../abstract/AbstractFacilityVerticalMeasurement.1.0.0.md) | VerticalCRSID | one |  |
| Referred to by | [AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md) | coordinateReferenceSystemID | one |  |
| Referred to by | [AbstractReferenceLevel.1.0.0](../abstract/AbstractReferenceLevel.1.0.0.md) | VerticalCoordinateReferenceSystemID | one |  |
| Referred to by | [AbstractReferenceValueUpgrade.1.0.0](../abstract/AbstractReferenceValueUpgrade.1.0.0.md) | SupersededBy | one | Untyped relationship |
| Referred to by | [AbstractSpatialReference.1.0.0](../abstract/AbstractSpatialReference.1.0.0.md) | CoordinateReferenceSystemID | one |  |
| Referred to by | [AbstractSpatialReference.1.0.0](../abstract/AbstractSpatialReference.1.0.0.md) | VerticalCoordinateReferenceSystemID | one |  |
| Referred to by | [CoordinateReferenceSystem.1.0.0](CoordinateReferenceSystem.1.0.0.md) | HorizontalCRSID | one |  |
| Referred to by | [CoordinateReferenceSystem.1.0.0](CoordinateReferenceSystem.1.0.0.md) | VerticalCRSID | one |  |
| Referred to by | [CoordinateReferenceSystem.1.0.0](CoordinateReferenceSystem.1.0.0.md) | BaseCRSID | one |  |
| Referred to by | [CoordinateReferenceSystem.1.0.0](CoordinateReferenceSystem.1.0.0.md) | SourceCRSID | one |  |
| Referred to by | [CoordinateReferenceSystem.1.0.0](CoordinateReferenceSystem.1.0.0.md) | TargetCRSID | one |  |
| Referred to by | [CoordinateTransformation.1.0.0](CoordinateTransformation.1.0.0.md) | SourceCRSID | one |  |
| Referred to by | [CoordinateTransformation.1.0.0](CoordinateTransformation.1.0.0.md) | TargetCRSID | one |  |
| Referred to by | [CoordinateTransformation.1.1.0](CoordinateTransformation.1.1.0.md) | SourceCRSID | one |  |
| Referred to by | [CoordinateTransformation.1.1.0](CoordinateTransformation.1.1.0.md) | TargetCRSID | one |  |
| Referred to by | [ExternalReferenceValueMapping.1.0.0](ExternalReferenceValueMapping.1.0.0.md) | ReferenceValueID | one | Untyped relationship |
| Referred to by | [ExternalReferenceValueMapping.1.0.0](ExternalReferenceValueMapping.1.0.0.md) | ComplexMappings[].ReferenceValueID | many (as array) | Untyped relationship |
| Referred to by | [FaultSystem.1.0.0](../work-product-component/FaultSystem.1.0.0.md) | HorizontalCRSID | one |  |
| Referred to by | [FaultSystem.1.1.0](../work-product-component/FaultSystem.1.1.0.md) | HorizontalCRSID | one |  |
| Referred to by | [FaultSystem.1.2.0](../work-product-component/FaultSystem.1.2.0.md) | HorizontalCRSID | one |  |
| Referred to by | [File.OGC.GeoTIFF.1.0.0](../dataset/File.OGC.GeoTIFF.1.0.0.md) | CoordinateReferenceSystemID | one |  |
| Referred to by | [File.OGC.GeoTIFF.1.0.0](../dataset/File.OGC.GeoTIFF.1.0.0.md) | VerticalCoordinateReferenceSystemID | one |  |
| Referred to by | [GenericImage.1.0.0](../work-product-component/GenericImage.1.0.0.md) | AssociatedObjectID | one | Untyped relationship |
| Referred to by | [GeoReferencedImage.1.0.0](../work-product-component/GeoReferencedImage.1.0.0.md) | AssociatedObjectID | one | Untyped relationship |
| Referred to by | [PersistedCollection.1.0.0](../work-product-component/PersistedCollection.1.0.0.md) | MemberIDs[] | many (as array) | Untyped relationship |
| Referred to by | [SeismicLineGeometry.1.0.0](../work-product-component/SeismicLineGeometry.1.0.0.md) | HorizontalCRSID | one |  |
| Referred to by | [SeismicTraceData.1.0.0](../work-product-component/SeismicTraceData.1.0.0.md) | HorizontalCRSID | one |  |
| Referred to by | [SeismicTraceData.1.1.0](../work-product-component/SeismicTraceData.1.1.0.md) | HorizontalCRSID | one |  |
| Referred to by | [SeismicTraceData.1.2.0](../work-product-component/SeismicTraceData.1.2.0.md) | HorizontalCRSID | one |  |
| Referred to by | [SeismicTraceData.1.3.0](../work-product-component/SeismicTraceData.1.3.0.md) | HorizontalCRSID | one |  |
| Referred to by | [VelocityModeling.1.0.0](../work-product-component/VelocityModeling.1.0.0.md) | HorizontalCRSID | one |  |
| Referred to by | [VelocityModeling.1.1.0](../work-product-component/VelocityModeling.1.1.0.md) | HorizontalCRSID | one |  |
| Referred to by | [Well.1.0.0](../master-data/Well.1.0.0.md) | DefaultVerticalCRSID | one |  |
| Referred to by | [Well.1.1.0](../master-data/Well.1.1.0.md) | DefaultVerticalCRSID | one |  |
| Referred to by | [Well.1.2.0](../master-data/Well.1.2.0.md) | DefaultVerticalCRSID | one |  |
| Referred to by | [WellboreTrajectory.1.0.0](../work-product-component/WellboreTrajectory.1.0.0.md) | ProjectedCRSID | one |  |
| Referred to by | [WellboreTrajectory.1.0.0](../work-product-component/WellboreTrajectory.1.0.0.md) | GeographicCRSID | one |  |
| Referred to by | [WellboreTrajectory.1.1.0](../work-product-component/WellboreTrajectory.1.1.0.md) | ProjectedCRSID | one |  |
| Referred to by | [WellboreTrajectory.1.1.0](../work-product-component/WellboreTrajectory.1.1.0.md) | GeographicCRSID | one |  |
 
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