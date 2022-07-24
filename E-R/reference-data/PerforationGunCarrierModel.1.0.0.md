<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# PerforationGunCarrierModel [Status: Accepted]
The Perforating Gun Carrier Model used in a perforation interval.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--PerforationGunCarrierModel:1.0.0`
* Schema status: PUBLISHED
* Governance Authorities: OSDU
* Reference value type, governance model: LOCAL
* Link to &rarr; [Proposal workbook PerforationGunCarrierModel.1.0.0.xlsx](../../Proposals/reference-data/PerforationGunCarrierModel.1.0.0.xlsx) — (the link is only navigable in the Member GitLab)
* Link to &rarr; [Authoring Schema PerforationGunCarrierModel.1.0.0.json](../../Authoring/reference-data/PerforationGunCarrierModel.1.0.0.json)
* Link to &rarr; [Generated Schema PerforationGunCarrierModel.1.0.0.json](../../Generated/reference-data/PerforationGunCarrierModel.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource PerforationGunCarrierModel.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu//reference-data/PerforationGunCarrierModel.1.0.0.json)
* Link to &rarr; [Example Record PerforationGunCarrierModel.1.0.0.json](../../Examples/reference-data/PerforationGunCarrierModel.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
## 1. Table of PerforationGunCarrierModel System Properties (Version 1.0.0)
 
|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:reference-data\-\-PerforationGunCarrierModel:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--PerforationGunCarrierModel:86e6dd78-498b-5412-a338-8d3d15135ba2|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--PerforationGunCarrierModel:1.0.0|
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
 

## 2. Table of PerforationGunCarrierModel Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.0](../abstract/AbstractCommonResources.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## 3. Table of PerforationGunCarrierModel Data Properties, Section AbstractReferenceType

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
 

## 4. Table of PerforationGunCarrierModel Data Properties, Section IndividualProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## 5. Table of PerforationGunCarrierModel Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# Reference Values for PerforationGunCarrierModel.1.0.0

* Status: Authoring
* Governance: LOCAL
* The table below shows all 88 values in the reference-values repository's manifest.


|`id` with prefix `namespace:reference-data--PerforationGunCarrierModel:`|Code|Name|Description|Source|CommitDate|NameAlias[].AliasName|
|-----|-----|-----|-----|-----|-----|-----|
|38C-CleanPACK-HMX-HSD|38C-CleanPACK-HMX-HSD|38C CleanPACK, HMX, HSD|38C CleanPACK, HMX, HSD|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|38CCleanPACK-RDX-HSD|38CCleanPACK-RDX-HSD|38C CleanPACK, RDX, HSD|38C CleanPACK, RDX, HSD|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|AlphaJet4202|AlphaJet4202|Alpha Jet 4202|Alpha Jet 4202|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|AlphaJet4207|AlphaJet4207|Alpha Jet 4207|Alpha Jet 4207|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|AlphaJet4209|AlphaJet4209|Alpha Jet 4209|Alpha Jet 4209|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|B.H.Charge|B.H.Charge|B.H. Charge|B.H. Charge|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|BarDi-Kone|BarDi-Kone|Bar Di-Kone|Bar Di-Kone|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|BlueJet|BlueJet|Blue Jet|Blue Jet|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|BurrfreeGun|BurrfreeGun|Burrfree Gun|Burrfree Gun|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|CapsuleGun|CapsuleGun|Capsule Gun|Capsule Gun|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|CarrierBigHole|CarrierBigHole|Carrier Big Hole|Carrier Big Hole|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|CarrierHollowSteel|CarrierHollowSteel|Carrier Hollow Steel|Carrier Hollow Steel|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|Carrier|Carrier|Carrier|Carrier|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA 232666a6.|2022-07-12T18:00:07+02:00|Carrier|
|CasedHoleFormationTester|CasedHoleFormationTester|Cased Hole Formation Tester|Cased Hole Formation Tester|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|ChemicalCutter|ChemicalCutter|Chemical Cutter|Chemical Cutter|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|Connex|Connex|Connex|Connex|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA 232666a6.|2022-07-12T18:00:07+02:00|Connex|
|D.P.II|D.P.II|D.P. II|D.P. II|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|D.P.Posi-Jet|D.P.Posi-Jet|D.P. Posi-Jet|D.P. Posi-Jet|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|D.P.|D.P.|D.P.|D.P.|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA 232666a6.|2022-07-12T18:00:07+02:00|D.P.|
|DML-XXIII|DML-XXIII|DML XXIII|DML XXIII|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|DominatorGun|DominatorGun|Dominator Gun|Dominator Gun|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|DynaCap|DynaCap|Dyna Cap|Dyna Cap|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|DynaStrip|DynaStrip|Dyna Strip|Dyna Strip|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|EnerjetII|EnerjetII|Enerjet II|Enerjet II|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|Enerjet|Enerjet|Enerjet|Enerjet|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA 232666a6.|2022-07-12T18:00:07+02:00|Enerjet|
|Flojet|Flojet|Flojet|Flojet|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA 232666a6.|2022-07-12T18:00:07+02:00|Flojet|
|HighShotDensityGun|HighShotDensityGun|High Shot Density Gun|High Shot Density Gun|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|HollowCarrierGun|HollowCarrierGun|Hollow Carrier Gun|Hollow Carrier Gun|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|HSC-X-PML|HSC-X-PML|HSC X PML|HSC X PML|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|HSC-XXIII-PML|HSC-XXIII-PML|HSC XXIII PML|HSC XXIII PML|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|HyperdomeII|HyperdomeII|Hyperdome II|Hyperdome II|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|Hyperjet-III|Hyperjet-III|Hyperjet III|Hyperjet III|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|Hyperjet-II|Hyperjet-II|Hyperjet II|Hyperjet II|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|Hyperjet|Hyperjet|Hyperjet|Hyperjet|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA 232666a6.|2022-07-12T18:00:07+02:00|Hyperjet|
|JSC-XXIII-PML|JSC-XXIII-PML|JSC XXIII PML|JSC XXIII PML|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|JUMBO-II-Jet|JUMBO-II-Jet|JUMBO II Jet|JUMBO II Jet|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|MechanicalTubingPunch|MechanicalTubingPunch|Mechanical Tubing Punch|Mechanical Tubing Punch|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|NCFV-JumboJet|NCFV-JumboJet|NCF V Jumbo Jet|NCF V Jumbo Jet|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|Omega|Omega|Omega|Omega|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA 232666a6.|2022-07-12T18:00:07+02:00|Omega|
|Omnikone|Omnikone|Omnikone|Omnikone|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA 232666a6.|2022-07-12T18:00:07+02:00|Omnikone|
|PivotGun|PivotGun|Pivot Gun|Pivot Gun|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|Powerflow2306-HMX-HSD|Powerflow2306-HMX-HSD|Powerflow 2306, HMX, HSD|Powerflow 2306, HMX, HSD|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|PowerGun|PowerGun|Power Gun|Power Gun|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|Powerjet1606-HMX-HSD|Powerjet1606-HMX-HSD|Powerjet 1606, HMX, HSD|Powerjet 1606, HMX, HSD|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|Powerjet2006-HMX-HSD|Powerjet2006-HMX-HSD|Powerjet 2006, HMX, HSD|Powerjet 2006, HMX, HSD|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|Powerjet2306-HMX-HSD|Powerjet2306-HMX-HSD|Powerjet 2306, HMX, HSD|Powerjet 2306, HMX, HSD|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|Powerjet2506-HMX-HSD|Powerjet2506-HMX-HSD|Powerjet 2506, HMX, HSD|Powerjet 2506, HMX, HSD|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|Powerjet2906-HMX-HSD|Powerjet2906-HMX-HSD|Powerjet 2906, HMX, HSD|Powerjet 2906, HMX, HSD|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|Powerjet3406-HMX-HSD|Powerjet3406-HMX-HSD|Powerjet 3406, HMX, HSD|Powerjet 3406, HMX, HSD|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|Powerjet4505-HMX-HSD|Powerjet4505-HMX-HSD|Powerjet 4505, HMX, HSD|Powerjet 4505, HMX, HSD|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|PowerjetNova3406|PowerjetNova3406|Powerjet Nova 3406|Powerjet Nova 3406|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|PowerjetOmega2006-HMX-HSD|PowerjetOmega2006-HMX-HSD|Powerjet Omega 2006, HMX, HSD|Powerjet Omega 2006, HMX, HSD|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|PowerjetOmega2906-HMX-HSD|PowerjetOmega2906-HMX-HSD|Powerjet Omega 2906, HMX, HSD|Powerjet Omega 2906, HMX, HSD|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|PowerjetOmega3506-HMX-HSD-Gas%29|PowerjetOmega3506-HMX-HSD-Gas)|Powerjet Omega 3506, HMX, HSD (Gas)|Powerjet Omega 3506, HMX, HSD (Gas)|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|PowerjetOmega3506-HMX-HSD|PowerjetOmega3506-HMX-HSD|Powerjet Omega 3506, HMX, HSD|Powerjet Omega 3506, HMX, HSD|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|PowerjetOmega4512-HMX-HSD|PowerjetOmega4512-HMX-HSD|Powerjet Omega 4512, HMX, HSD|Powerjet Omega 4512, HMX, HSD|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|PowerSpiralEJ-HMX-Powerspiral|PowerSpiralEJ-HMX-Powerspiral|PowerSpiral EJ, HMX, Powerspiral|PowerSpiral EJ, HMX, Powerspiral|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|Predator|Predator|Predator|Predator|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA 232666a6.|2022-07-12T18:00:07+02:00|Predator|
|PuncherGun|PuncherGun|Puncher Gun|Puncher Gun|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|R.T.|R.T.|R.T.|R.T.|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA 232666a6.|2022-07-12T18:00:07+02:00|R.T.|
|RadioActiveBulletGun|RadioActiveBulletGun|Radio Active Bullet Gun|Radio Active Bullet Gun|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|RTG-PML-RC|RTG-PML-RC|RTG PML RC|RTG PML RC|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|RTG-PML|RTG-PML|RTG PML|RTG PML|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|ScallopBigHole|ScallopBigHole|Scallop Big Hole|Scallop Big Hole|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|Scallop|Scallop|Scallop|Scallop|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA 232666a6.|2022-07-12T18:00:07+02:00|Scallop|
|ShogunStrip|ShogunStrip|Shogun Strip|Shogun Strip|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|Silverjet|Silverjet|Silverjet|Silverjet|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA 232666a6.|2022-07-12T18:00:07+02:00|Silverjet|
|Slimkone|Slimkone|Slimkone|Slimkone|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA 232666a6.|2022-07-12T18:00:07+02:00|Slimkone|
|SMM|SMM|SMM|SMM|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA 232666a6.|2022-07-12T18:00:07+02:00|SMM|
|SSB-B.H.|SSB-B.H.|SSB B.H.|SSB B.H.|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|SSB-III|SSB-III|SSB III|SSB III|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|SSB-II|SSB-II|SSB II|SSB II|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|Stripjet|Stripjet|Stripjet|Stripjet|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA 232666a6.|2022-07-12T18:00:07+02:00|Stripjet|
|TrueJetDML|TrueJetDML|True Jet DML|True Jet DML|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|TubingConveyedGun-HMX-15g|TubingConveyedGun-HMX-15g|Tubing Conveyed Gun (HMX) 15g|Tubing Conveyed Gun (HMX) 15g|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|TubingConveyedGun-HMX-22g|TubingConveyedGun-HMX-22g|Tubing Conveyed Gun (HMX) 22g|Tubing Conveyed Gun (HMX) 22g|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|TubingConveyedGun-HMX-25g|TubingConveyedGun-HMX-25g|Tubing Conveyed Gun (HMX) 25g|Tubing Conveyed Gun (HMX) 25g|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|TubingConveyedGun-HMX-35g|TubingConveyedGun-HMX-35g|Tubing Conveyed Gun (HMX) 35g|Tubing Conveyed Gun (HMX) 35g|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|TubingConveyedGun-PYX-12g|TubingConveyedGun-PYX-12g|Tubing Conveyed Gun (PYX) 12g|Tubing Conveyed Gun (PYX) 12g|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|TubingConveyedGun-RDX-12.5g|TubingConveyedGun-RDX-12.5g|Tubing Conveyed Gun (RDX) 12.5g|Tubing Conveyed Gun (RDX) 12.5g|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|TubingConveyedGun-RDX-22g|TubingConveyedGun-RDX-22g|Tubing Conveyed Gun (RDX) 22g|Tubing Conveyed Gun (RDX) 22g|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|TubingConveyedGun-RDX-26g|TubingConveyedGun-RDX-26g|Tubing Conveyed Gun (RDX) 26g|Tubing Conveyed Gun (RDX) 26g|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|TubingConveyedGun-RDX-32g|TubingConveyedGun-RDX-32g|Tubing Conveyed Gun (RDX) 32g|Tubing Conveyed Gun (RDX) 32g|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|TubingConveyedGun-RDX-35g|TubingConveyedGun-RDX-35g|Tubing Conveyed Gun (RDX) 35g|Tubing Conveyed Gun (RDX) 35g|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|TubingConveyedGunTypeUnknown|TubingConveyedGunTypeUnknown|Tubing Conveyed Gun Type Unknown|Tubing Conveyed Gun Type Unknown|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|Ultrajet25A|Ultrajet25A|Ultrajet 25A|Ultrajet 25A|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|
|Unijet|Unijet|Unijet|Unijet|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA 232666a6.|2022-07-12T18:00:07+02:00|Unijet|
|UnknownJetType|UnknownJetType|Unknown Jet Type|Unknown Jet Type|Workbook Authoring/PerforationGunCarrierModel.1.0.0.xlsx; commit SHA ce633bb8.|2022-07-15T13:22:17+02:00|None|


 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# PerforationGunCarrierModel.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Referred to by | [DenormalizationAndCounterConfiguration.1.0.0](DenormalizationAndCounterConfiguration.1.0.0.md) | Configurations[].PrioritizedIDs[] | many (as array) | Untyped relationship |
| Referred to by | [GenericImage.1.0.0](../work-product-component/GenericImage.1.0.0.md) | AssociatedObjectID | one | Untyped relationship |
| Referred to by | [GeoReferencedImage.1.0.0](../work-product-component/GeoReferencedImage.1.0.0.md) | AssociatedObjectID | one | Untyped relationship |
| Referred to by | [PerforationInterval.1.0.0](../master-data/PerforationInterval.1.0.0.md) | GunCarrierModelID | one |  |
| Referred to by | [PersistedCollection.1.0.0](../work-product-component/PersistedCollection.1.0.0.md) | MemberIDs[] | many (as array) | Untyped relationship |
 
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