<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# ChronoStratigraphy [Status: Accepted]
Chronostratigraphic classification
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--ChronoStratigraphy:1.0.0`
* Governance Authorities: osdu
* Reference value type, governance model: OPEN
* Link to &rarr; [Proposal workbook ChronoStratigraphy.1.0.0.xlsx](../../Proposals/reference-data/ChronoStratigraphy.1.0.0.xlsx)
* Link to &rarr; [Authoring Schema ChronoStratigraphy.1.0.0.json](../../Authoring/reference-data/ChronoStratigraphy.1.0.0.json)
* Link to &rarr; [Generated Schema ChronoStratigraphy.1.0.0.json](../../Generated/reference-data/ChronoStratigraphy.1.0.0.json)
* Link to &rarr; [Example Record ChronoStratigraphy.1.0.0.json](../../Examples/reference-data/ChronoStratigraphy.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
## 1. Table of ChronoStratigraphy System Properties (Version 1.0.0)
 
|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:reference-data\-\-ChronoStratigraphy:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--ChronoStratigraphy:9f70a2fe-5cf2-50ba-ac0c-6849d85bacb6|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--ChronoStratigraphy:1.0.0|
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
 

## 2. Table of ChronoStratigraphy Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.0](../abstract/AbstractCommonResources.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## 3. Table of ChronoStratigraphy Data Properties, Section AbstractReferenceType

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
 

## 4. Table of ChronoStratigraphy Data Properties, Section IndividualProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## 5. Table of ChronoStratigraphy Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# Reference Values for ChronoStratigraphy.1.0.0

* Status: Authoring
* Governance: OPEN


|`id` with prefix `namespace:reference-data--ChronoStratigraphy:`|Name|Description|Code|AttributionAuthority|ID|Source|
|-----|-----|-----|-----|-----|-----|-----|
|Phanerozoic_Cenozoic_Neogene_Miocene_Aquitanian|Aquitanian|Age|Phanerozoic_Cenozoic_Neogene_Miocene_Aquitanian|stratigraphy.org|Phanerozoic_Cenozoic_Neogene_Miocene_Aquitanian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Neogene_Miocene_Burdigalian|Burdigalian|Age|Phanerozoic_Cenozoic_Neogene_Miocene_Burdigalian|stratigraphy.org|Phanerozoic_Cenozoic_Neogene_Miocene_Burdigalian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Neogene_Miocene_Langhian|Langhian|Age|Phanerozoic_Cenozoic_Neogene_Miocene_Langhian|stratigraphy.org|Phanerozoic_Cenozoic_Neogene_Miocene_Langhian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Neogene_Miocene_Messinian|Messinian|Age|Phanerozoic_Cenozoic_Neogene_Miocene_Messinian|stratigraphy.org|Phanerozoic_Cenozoic_Neogene_Miocene_Messinian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Neogene_Miocene_Serravallian|Serravallian|Age|Phanerozoic_Cenozoic_Neogene_Miocene_Serravallian|stratigraphy.org|Phanerozoic_Cenozoic_Neogene_Miocene_Serravallian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Neogene_Miocene_Tortonian|Tortonian|Age|Phanerozoic_Cenozoic_Neogene_Miocene_Tortonian|stratigraphy.org|Phanerozoic_Cenozoic_Neogene_Miocene_Tortonian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Neogene_Miocene|Miocene|Epoch|Phanerozoic_Cenozoic_Neogene_Miocene|stratigraphy.org|Phanerozoic_Cenozoic_Neogene_Miocene|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Neogene_Pliocene_Piacenzian|Piacenzian|Age|Phanerozoic_Cenozoic_Neogene_Pliocene_Piacenzian|stratigraphy.org|Phanerozoic_Cenozoic_Neogene_Pliocene_Piacenzian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Neogene_Pliocene_Zanclean|Zanclean|Age|Phanerozoic_Cenozoic_Neogene_Pliocene_Zanclean|stratigraphy.org|Phanerozoic_Cenozoic_Neogene_Pliocene_Zanclean|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Neogene_Pliocene|Pliocene|Epoch|Phanerozoic_Cenozoic_Neogene_Pliocene|stratigraphy.org|Phanerozoic_Cenozoic_Neogene_Pliocene|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Neogene|Neogene|Period|Phanerozoic_Cenozoic_Neogene|stratigraphy.org|Phanerozoic_Cenozoic_Neogene|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Paleogene_Eocene_Bartonian|Bartonian|Age|Phanerozoic_Cenozoic_Paleogene_Eocene_Bartonian|stratigraphy.org|Phanerozoic_Cenozoic_Paleogene_Eocene_Bartonian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Paleogene_Eocene_Lutetian|Lutetian|Age|Phanerozoic_Cenozoic_Paleogene_Eocene_Lutetian|stratigraphy.org|Phanerozoic_Cenozoic_Paleogene_Eocene_Lutetian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Paleogene_Eocene_Priabonian|Priabonian|Age|Phanerozoic_Cenozoic_Paleogene_Eocene_Priabonian|stratigraphy.org|Phanerozoic_Cenozoic_Paleogene_Eocene_Priabonian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Paleogene_Eocene_Ypresian|Ypresian|Age|Phanerozoic_Cenozoic_Paleogene_Eocene_Ypresian|stratigraphy.org|Phanerozoic_Cenozoic_Paleogene_Eocene_Ypresian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Paleogene_Eocene|Eocene|Epoch|Phanerozoic_Cenozoic_Paleogene_Eocene|stratigraphy.org|Phanerozoic_Cenozoic_Paleogene_Eocene|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Paleogene_Oligocene_Chattian|Chattian|Age|Phanerozoic_Cenozoic_Paleogene_Oligocene_Chattian|stratigraphy.org|Phanerozoic_Cenozoic_Paleogene_Oligocene_Chattian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Paleogene_Oligocene_Rupelian|Rupelian|Age|Phanerozoic_Cenozoic_Paleogene_Oligocene_Rupelian|stratigraphy.org|Phanerozoic_Cenozoic_Paleogene_Oligocene_Rupelian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Paleogene_Oligocene|Oligocene|Epoch|Phanerozoic_Cenozoic_Paleogene_Oligocene|stratigraphy.org|Phanerozoic_Cenozoic_Paleogene_Oligocene|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Paleogene_Paleocene_Danian|Danian|Age|Phanerozoic_Cenozoic_Paleogene_Paleocene_Danian|stratigraphy.org|Phanerozoic_Cenozoic_Paleogene_Paleocene_Danian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Paleogene_Paleocene_Selandian|Selandian|Age|Phanerozoic_Cenozoic_Paleogene_Paleocene_Selandian|stratigraphy.org|Phanerozoic_Cenozoic_Paleogene_Paleocene_Selandian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Paleogene_Paleocene_Thanetian|Thanetian|Age|Phanerozoic_Cenozoic_Paleogene_Paleocene_Thanetian|stratigraphy.org|Phanerozoic_Cenozoic_Paleogene_Paleocene_Thanetian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Paleogene_Paleocene|Paleocene|Epoch|Phanerozoic_Cenozoic_Paleogene_Paleocene|stratigraphy.org|Phanerozoic_Cenozoic_Paleogene_Paleocene|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Paleogene|Paleogene|Period|Phanerozoic_Cenozoic_Paleogene|stratigraphy.org|Phanerozoic_Cenozoic_Paleogene|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Quaternary_Holocene_Holocene|Holocene|Age|Phanerozoic_Cenozoic_Quaternary_Holocene_Holocene|stratigraphy.org|Phanerozoic_Cenozoic_Quaternary_Holocene_Holocene|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Quaternary_Holocene|Holocene|Epoch|Phanerozoic_Cenozoic_Quaternary_Holocene|stratigraphy.org|Phanerozoic_Cenozoic_Quaternary_Holocene|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Quaternary_Pleistocene_Calabrian|Calabrian|Age|Phanerozoic_Cenozoic_Quaternary_Pleistocene_Calabrian|stratigraphy.org|Phanerozoic_Cenozoic_Quaternary_Pleistocene_Calabrian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Quaternary_Pleistocene_Gelasian|Gelasian|Age|Phanerozoic_Cenozoic_Quaternary_Pleistocene_Gelasian|stratigraphy.org|Phanerozoic_Cenozoic_Quaternary_Pleistocene_Gelasian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Quaternary_Pleistocene_MiddlePleistocene|Middle Pleistocene|Age|Phanerozoic_Cenozoic_Quaternary_Pleistocene_MiddlePleistocene|stratigraphy.org|Phanerozoic_Cenozoic_Quaternary_Pleistocene_MiddlePleistocene|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Quaternary_Pleistocene_UpperPleistocene|Upper Pleistocene|Age|Phanerozoic_Cenozoic_Quaternary_Pleistocene_UpperPleistocene|stratigraphy.org|Phanerozoic_Cenozoic_Quaternary_Pleistocene_UpperPleistocene|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Quaternary_Pleistocene|Pleistocene|Epoch|Phanerozoic_Cenozoic_Quaternary_Pleistocene|stratigraphy.org|Phanerozoic_Cenozoic_Quaternary_Pleistocene|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Quaternary|Quaternary|Period|Phanerozoic_Cenozoic_Quaternary|stratigraphy.org|Phanerozoic_Cenozoic_Quaternary|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic|Cenozoic|Era|Phanerozoic_Cenozoic|stratigraphy.org|Phanerozoic_Cenozoic|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Carboniferous_LowerMississippian|Lower Mississippian|Epoch|Phanerozoic_Mesozoic_Carboniferous_LowerMississippian|stratigraphy.org|Phanerozoic_Mesozoic_Carboniferous_LowerMississippian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Carboniferous_LowerPennsylvanian_Bashkirian|Bashkirian|Age|Phanerozoic_Mesozoic_Carboniferous_LowerPennsylvanian_Bashkirian|stratigraphy.org|Phanerozoic_Mesozoic_Carboniferous_LowerPennsylvanian_Bashkirian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Carboniferous_LowerPennsylvanian|Lower Pennsylvanian|Epoch|Phanerozoic_Mesozoic_Carboniferous_LowerPennsylvanian|stratigraphy.org|Phanerozoic_Mesozoic_Carboniferous_LowerPennsylvanian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Carboniferous_MiddleMississippian|Middle Mississippian|Epoch|Phanerozoic_Mesozoic_Carboniferous_MiddleMississippian|stratigraphy.org|Phanerozoic_Mesozoic_Carboniferous_MiddleMississippian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Carboniferous_MiddlePennsylvanian_Moscovian|Moscovian|Age|Phanerozoic_Mesozoic_Carboniferous_MiddlePennsylvanian_Moscovian|stratigraphy.org|Phanerozoic_Mesozoic_Carboniferous_MiddlePennsylvanian_Moscovian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Carboniferous_MiddlePennsylvanian|Middle Pennsylvanian|Epoch|Phanerozoic_Mesozoic_Carboniferous_MiddlePennsylvanian|stratigraphy.org|Phanerozoic_Mesozoic_Carboniferous_MiddlePennsylvanian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Carboniferous_UpperMississippian_Serpukhovian|Serpukhovian|Age|Phanerozoic_Mesozoic_Carboniferous_UpperMississippian_Serpukhovian|stratigraphy.org|Phanerozoic_Mesozoic_Carboniferous_UpperMississippian_Serpukhovian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Carboniferous_UpperMississippian|Upper Mississippian|Epoch|Phanerozoic_Mesozoic_Carboniferous_UpperMississippian|stratigraphy.org|Phanerozoic_Mesozoic_Carboniferous_UpperMississippian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Carboniferous_UpperPennsylvanian_Gzhelian|Gzhelian|Age|Phanerozoic_Mesozoic_Carboniferous_UpperPennsylvanian_Gzhelian|stratigraphy.org|Phanerozoic_Mesozoic_Carboniferous_UpperPennsylvanian_Gzhelian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Carboniferous_UpperPennsylvanian_Kasimovian|Kasimovian|Age|Phanerozoic_Mesozoic_Carboniferous_UpperPennsylvanian_Kasimovian|stratigraphy.org|Phanerozoic_Mesozoic_Carboniferous_UpperPennsylvanian_Kasimovian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Carboniferous_UpperPennsylvanian|Upper Pennsylvanian|Epoch|Phanerozoic_Mesozoic_Carboniferous_UpperPennsylvanian|stratigraphy.org|Phanerozoic_Mesozoic_Carboniferous_UpperPennsylvanian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Carboniferous|Carboniferous|Period|Phanerozoic_Mesozoic_Carboniferous|stratigraphy.org|-|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA d7ffc28d.|
|Phanerozoic_Mesozoic_Creataceous_LowerCreataceous_Albian|Albian|Age|Phanerozoic_Mesozoic_Creataceous_LowerCreataceous_Albian|stratigraphy.org|Phanerozoic_Mesozoic_Creataceous_LowerCreataceous_Albian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Creataceous_LowerCreataceous_Aptian|Aptian|Age|Phanerozoic_Mesozoic_Creataceous_LowerCreataceous_Aptian|stratigraphy.org|Phanerozoic_Mesozoic_Creataceous_LowerCreataceous_Aptian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Creataceous_LowerCreataceous_Barremian|Barremian|Age|Phanerozoic_Mesozoic_Creataceous_LowerCreataceous_Barremian|stratigraphy.org|Phanerozoic_Mesozoic_Creataceous_LowerCreataceous_Barremian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Creataceous_LowerCreataceous_Berriasian|Berriasian|Age|Phanerozoic_Mesozoic_Creataceous_LowerCreataceous_Berriasian|stratigraphy.org|Phanerozoic_Mesozoic_Creataceous_LowerCreataceous_Berriasian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Creataceous_LowerCreataceous_Hauterivian|Hauterivian|Age|Phanerozoic_Mesozoic_Creataceous_LowerCreataceous_Hauterivian|stratigraphy.org|Phanerozoic_Mesozoic_Creataceous_LowerCreataceous_Hauterivian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Creataceous_LowerCreataceous_Valanginian|Valanginian|Age|Phanerozoic_Mesozoic_Creataceous_LowerCreataceous_Valanginian|stratigraphy.org|Phanerozoic_Mesozoic_Creataceous_LowerCreataceous_Valanginian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Creataceous_LowerCreataceous|Lower Creataceous|Epoch|Phanerozoic_Mesozoic_Creataceous_LowerCreataceous|stratigraphy.org|Phanerozoic_Mesozoic_Creataceous_LowerCreataceous|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Creataceous_UpperCreataceous_Campanian|Campanian|Age|Phanerozoic_Mesozoic_Creataceous_UpperCreataceous_Campanian|stratigraphy.org|Phanerozoic_Mesozoic_Creataceous_UpperCreataceous_Campanian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Creataceous_UpperCreataceous_Cenomanian|Cenomanian|Age|Phanerozoic_Mesozoic_Creataceous_UpperCreataceous_Cenomanian|stratigraphy.org|Phanerozoic_Mesozoic_Creataceous_UpperCreataceous_Cenomanian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Creataceous_UpperCreataceous_Coniacian|Coniacian|Age|Phanerozoic_Mesozoic_Creataceous_UpperCreataceous_Coniacian|stratigraphy.org|Phanerozoic_Mesozoic_Creataceous_UpperCreataceous_Coniacian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Creataceous_UpperCreataceous_Maastrichtian|Maastrichtian|Age|Phanerozoic_Mesozoic_Creataceous_UpperCreataceous_Maastrichtian|stratigraphy.org|Phanerozoic_Mesozoic_Creataceous_UpperCreataceous_Maastrichtian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Creataceous_UpperCreataceous_Santonian|Santonian|Age|Phanerozoic_Mesozoic_Creataceous_UpperCreataceous_Santonian|stratigraphy.org|Phanerozoic_Mesozoic_Creataceous_UpperCreataceous_Santonian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Creataceous_UpperCreataceous_Turonian|Turonian|Age|Phanerozoic_Mesozoic_Creataceous_UpperCreataceous_Turonian|stratigraphy.org|Phanerozoic_Mesozoic_Creataceous_UpperCreataceous_Turonian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Creataceous_UpperCreataceous|Upper Creataceous|Epoch|Phanerozoic_Mesozoic_Creataceous_UpperCreataceous|stratigraphy.org|Phanerozoic_Mesozoic_Creataceous_UpperCreataceous|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Creataceous|Creataceous|Period|Phanerozoic_Mesozoic_Creataceous|stratigraphy.org|Phanerozoic_Mesozoic_Creataceous|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Jurassic_LowerJurassic_Hettangian|Hettangian|Age|Phanerozoic_Mesozoic_Jurassic_LowerJurassic_Hettangian|stratigraphy.org|Phanerozoic_Mesozoic_Jurassic_LowerJurassic_Hettangian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Jurassic_LowerJurassic_Pliensbachian|Pliensbachian|Age|Phanerozoic_Mesozoic_Jurassic_LowerJurassic_Pliensbachian|stratigraphy.org|Phanerozoic_Mesozoic_Jurassic_LowerJurassic_Pliensbachian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Jurassic_LowerJurassic_Sinemurian|Sinemurian|Age|Phanerozoic_Mesozoic_Jurassic_LowerJurassic_Sinemurian|stratigraphy.org|Phanerozoic_Mesozoic_Jurassic_LowerJurassic_Sinemurian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Jurassic_LowerJurassic_Toarcian|Toarcian|Age|Phanerozoic_Mesozoic_Jurassic_LowerJurassic_Toarcian|stratigraphy.org|Phanerozoic_Mesozoic_Jurassic_LowerJurassic_Toarcian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Jurassic_LowerJurassic|Lower Jurassic|Epoch|Phanerozoic_Mesozoic_Jurassic_LowerJurassic|stratigraphy.org|Phanerozoic_Mesozoic_Jurassic_LowerJurassic|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Jurassic_MiddleJurassic_Aalenian|Aalenian|Age|Phanerozoic_Mesozoic_Jurassic_MiddleJurassic_Aalenian|stratigraphy.org|Phanerozoic_Mesozoic_Jurassic_MiddleJurassic_Aalenian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Jurassic_MiddleJurassic_Bajocian|Bajocian|Age|Phanerozoic_Mesozoic_Jurassic_MiddleJurassic_Bajocian|stratigraphy.org|Phanerozoic_Mesozoic_Jurassic_MiddleJurassic_Bajocian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Jurassic_MiddleJurassic_Bathonian|Bathonian|Age|Phanerozoic_Mesozoic_Jurassic_MiddleJurassic_Bathonian|stratigraphy.org|Phanerozoic_Mesozoic_Jurassic_MiddleJurassic_Bathonian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Jurassic_MiddleJurassic_Callovian|Callovian|Age|Phanerozoic_Mesozoic_Jurassic_MiddleJurassic_Callovian|stratigraphy.org|Phanerozoic_Mesozoic_Jurassic_MiddleJurassic_Callovian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Jurassic_MiddleJurassic|Middle Jurassic|Epoch|Phanerozoic_Mesozoic_Jurassic_MiddleJurassic|stratigraphy.org|Phanerozoic_Mesozoic_Jurassic_MiddleJurassic|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Jurassic_UpperJurassic_Kimmeridgian|Kimmeridgian|Age|Phanerozoic_Mesozoic_Jurassic_UpperJurassic_Kimmeridgian|stratigraphy.org|Phanerozoic_Mesozoic_Jurassic_UpperJurassic_Kimmeridgian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Jurassic_UpperJurassic_Oxfordian|Oxfordian|Age|Phanerozoic_Mesozoic_Jurassic_UpperJurassic_Oxfordian|stratigraphy.org|Phanerozoic_Mesozoic_Jurassic_UpperJurassic_Oxfordian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Jurassic_UpperJurassic_Tithonian|Tithonian|Age|Phanerozoic_Mesozoic_Jurassic_UpperJurassic_Tithonian|stratigraphy.org|Phanerozoic_Mesozoic_Jurassic_UpperJurassic_Tithonian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Jurassic_UpperJurassic|Upper Jurassic|Epoch|Phanerozoic_Mesozoic_Jurassic_UpperJurassic|stratigraphy.org|Phanerozoic_Mesozoic_Jurassic_UpperJurassic|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Jurassic|Jurassic|Period|Phanerozoic_Mesozoic_Jurassic|stratigraphy.org|Phanerozoic_Mesozoic_Jurassic|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Permian_Cisuralian_Artinskian|Artinskian|Age|Phanerozoic_Mesozoic_Permian_Cisuralian_Artinskian|stratigraphy.org|Phanerozoic_Mesozoic_Permian_Cisuralian_Artinskian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Permian_Cisuralian_Asselian|Asselian|Age|Phanerozoic_Mesozoic_Permian_Cisuralian_Asselian|stratigraphy.org|Phanerozoic_Mesozoic_Permian_Cisuralian_Asselian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Permian_Cisuralian_Kungurian|Kungurian|Age|Phanerozoic_Mesozoic_Permian_Cisuralian_Kungurian|stratigraphy.org|Phanerozoic_Mesozoic_Permian_Cisuralian_Kungurian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Permian_Cisuralian_Sakmarian|Sakmarian|Age|Phanerozoic_Mesozoic_Permian_Cisuralian_Sakmarian|stratigraphy.org|Phanerozoic_Mesozoic_Permian_Cisuralian_Sakmarian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Permian_Cisuralian|Cisuralian|Epoch|Phanerozoic_Mesozoic_Permian_Cisuralian|stratigraphy.org|Phanerozoic_Mesozoic_Permian_Cisuralian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Permian_Guadalupian_Capitanian|Capitanian|Age|Phanerozoic_Mesozoic_Permian_Guadalupian_Capitanian|stratigraphy.org|Phanerozoic_Mesozoic_Permian_Guadalupian_Capitanian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Permian_Guadalupian_Roadian|Roadian|Age|Phanerozoic_Mesozoic_Permian_Guadalupian_Roadian|stratigraphy.org|Phanerozoic_Mesozoic_Permian_Guadalupian_Roadian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Permian_Guadalupian_Wordian|Wordian|Age|Phanerozoic_Mesozoic_Permian_Guadalupian_Wordian|stratigraphy.org|Phanerozoic_Mesozoic_Permian_Guadalupian_Wordian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Permian_Guadalupian|Guadalupian|Epoch|Phanerozoic_Mesozoic_Permian_Guadalupian|stratigraphy.org|Phanerozoic_Mesozoic_Permian_Guadalupian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Permian_Lopingian_Changhsingian|Changhsingian|Age|Phanerozoic_Mesozoic_Permian_Lopingian_Changhsingian|stratigraphy.org|Phanerozoic_Mesozoic_Permian_Lopingian_Changhsingian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Permian_Lopingian_Wuchiapingian|Wuchiapingian|Age|Phanerozoic_Mesozoic_Permian_Lopingian_Wuchiapingian|stratigraphy.org|Phanerozoic_Mesozoic_Permian_Lopingian_Wuchiapingian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Permian_Lopingian|Lopingian|Epoch|Phanerozoic_Mesozoic_Permian_Lopingian|stratigraphy.org|Phanerozoic_Mesozoic_Permian_Lopingian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Permian|Permian|Period|Phanerozoic_Mesozoic_Permian|stratigraphy.org|-|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA d7ffc28d.|
|Phanerozoic_Mesozoic_Triassic_LowerTriassic_Induan|Induan|Age|Phanerozoic_Mesozoic_Triassic_LowerTriassic_Induan|stratigraphy.org|Phanerozoic_Mesozoic_Triassic_LowerTriassic_Induan|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Triassic_LowerTriassic_Olenekian|Olenekian|Age|Phanerozoic_Mesozoic_Triassic_LowerTriassic_Olenekian|stratigraphy.org|Phanerozoic_Mesozoic_Triassic_LowerTriassic_Olenekian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Triassic_LowerTriassic|Lower Triassic|Epoch|Phanerozoic_Mesozoic_Triassic_LowerTriassic|stratigraphy.org|Phanerozoic_Mesozoic_Triassic_LowerTriassic|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Triassic_MiddleTriassic_Anisian|Anisian|Age|Phanerozoic_Mesozoic_Triassic_MiddleTriassic_Anisian|stratigraphy.org|Phanerozoic_Mesozoic_Triassic_MiddleTriassic_Anisian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Triassic_MiddleTriassic_Ladinian|Ladinian|Age|Phanerozoic_Mesozoic_Triassic_MiddleTriassic_Ladinian|stratigraphy.org|Phanerozoic_Mesozoic_Triassic_MiddleTriassic_Ladinian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Triassic_MiddleTriassic|Middle Triassic|Epoch|Phanerozoic_Mesozoic_Triassic_MiddleTriassic|stratigraphy.org|Phanerozoic_Mesozoic_Triassic_MiddleTriassic|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Triassic_UpperTriassic_Carnian|Carnian|Age|Phanerozoic_Mesozoic_Triassic_UpperTriassic_Carnian|stratigraphy.org|Phanerozoic_Mesozoic_Triassic_UpperTriassic_Carnian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Triassic_UpperTriassic_Norian|Norian|Age|Phanerozoic_Mesozoic_Triassic_UpperTriassic_Norian|stratigraphy.org|Phanerozoic_Mesozoic_Triassic_UpperTriassic_Norian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Triassic_UpperTriassic_Rhaetian|Rhaetian|Age|Phanerozoic_Mesozoic_Triassic_UpperTriassic_Rhaetian|stratigraphy.org|Phanerozoic_Mesozoic_Triassic_UpperTriassic_Rhaetian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Triassic_UpperTriassic|Upper Triassic|Epoch|Phanerozoic_Mesozoic_Triassic_UpperTriassic|stratigraphy.org|Phanerozoic_Mesozoic_Triassic_UpperTriassic|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Triassic|Triassic|Period|Phanerozoic_Mesozoic_Triassic|stratigraphy.org|Phanerozoic_Mesozoic_Triassic|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic|Mesozoic|Era|Phanerozoic_Mesozoic|stratigraphy.org|Phanerozoic_Mesozoic|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic|Phanerozoic|Eon|Phanerozoic|stratigraphy.org|Phanerozoic|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|

**_This reference value type contains more than 100 entries and is therefore truncated. See the reference-values repository for the complete list._**

 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# ChronoStratigraphy.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|
|-----|-----|-----|-----|
| Referred to by | [PersistedCollection.1.0.0](../work-product-component/PersistedCollection.1.0.0.md) | MemberIDs[] | many (as array) |
| Referred to by | [PlannedLithology.1.0.0](../work-product-component/PlannedLithology.1.0.0.md) | GeologyIntervals[].ChronostratigraphicIDs[] | many (as array) |
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
 
# E-R Diagram ChronoStratigraphy
 
![ChronoStratigraphy.1.0.0](../_diagrams/reference-data/ChronoStratigraphy.1.0.0.png)
 
 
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