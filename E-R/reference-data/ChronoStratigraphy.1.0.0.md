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
* The table below **is truncated** and shows only 100 of total 180 values in the reference-values repository's manifest.


|`id` with prefix `namespace:reference-data--ChronoStratigraphy:`|Code|Name|Description|AttributionAuthority|ID|Source|
|-----|-----|-----|-----|-----|-----|-----|
|Phanerozoic_Cenozoic_Neogene_Miocene_Aquitanian|Phanerozoic_Cenozoic_Neogene_Miocene_Aquitanian|Aquitanian|Age|stratigraphy.org|Phanerozoic_Cenozoic_Neogene_Miocene_Aquitanian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Neogene_Miocene_Burdigalian|Phanerozoic_Cenozoic_Neogene_Miocene_Burdigalian|Burdigalian|Age|stratigraphy.org|Phanerozoic_Cenozoic_Neogene_Miocene_Burdigalian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Neogene_Miocene_Langhian|Phanerozoic_Cenozoic_Neogene_Miocene_Langhian|Langhian|Age|stratigraphy.org|Phanerozoic_Cenozoic_Neogene_Miocene_Langhian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Neogene_Miocene_Messinian|Phanerozoic_Cenozoic_Neogene_Miocene_Messinian|Messinian|Age|stratigraphy.org|Phanerozoic_Cenozoic_Neogene_Miocene_Messinian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Neogene_Miocene_Serravallian|Phanerozoic_Cenozoic_Neogene_Miocene_Serravallian|Serravallian|Age|stratigraphy.org|Phanerozoic_Cenozoic_Neogene_Miocene_Serravallian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Neogene_Miocene_Tortonian|Phanerozoic_Cenozoic_Neogene_Miocene_Tortonian|Tortonian|Age|stratigraphy.org|Phanerozoic_Cenozoic_Neogene_Miocene_Tortonian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Neogene_Miocene|Phanerozoic_Cenozoic_Neogene_Miocene|Miocene|Epoch|stratigraphy.org|Phanerozoic_Cenozoic_Neogene_Miocene|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Neogene_Pliocene_Piacenzian|Phanerozoic_Cenozoic_Neogene_Pliocene_Piacenzian|Piacenzian|Age|stratigraphy.org|Phanerozoic_Cenozoic_Neogene_Pliocene_Piacenzian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Neogene_Pliocene_Zanclean|Phanerozoic_Cenozoic_Neogene_Pliocene_Zanclean|Zanclean|Age|stratigraphy.org|Phanerozoic_Cenozoic_Neogene_Pliocene_Zanclean|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Neogene_Pliocene|Phanerozoic_Cenozoic_Neogene_Pliocene|Pliocene|Epoch|stratigraphy.org|Phanerozoic_Cenozoic_Neogene_Pliocene|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Neogene|Phanerozoic_Cenozoic_Neogene|Neogene|Period|stratigraphy.org|Phanerozoic_Cenozoic_Neogene|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Paleogene_Eocene_Bartonian|Phanerozoic_Cenozoic_Paleogene_Eocene_Bartonian|Bartonian|Age|stratigraphy.org|Phanerozoic_Cenozoic_Paleogene_Eocene_Bartonian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Paleogene_Eocene_Lutetian|Phanerozoic_Cenozoic_Paleogene_Eocene_Lutetian|Lutetian|Age|stratigraphy.org|Phanerozoic_Cenozoic_Paleogene_Eocene_Lutetian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Paleogene_Eocene_Priabonian|Phanerozoic_Cenozoic_Paleogene_Eocene_Priabonian|Priabonian|Age|stratigraphy.org|Phanerozoic_Cenozoic_Paleogene_Eocene_Priabonian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Paleogene_Eocene_Ypresian|Phanerozoic_Cenozoic_Paleogene_Eocene_Ypresian|Ypresian|Age|stratigraphy.org|Phanerozoic_Cenozoic_Paleogene_Eocene_Ypresian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Paleogene_Eocene|Phanerozoic_Cenozoic_Paleogene_Eocene|Eocene|Epoch|stratigraphy.org|Phanerozoic_Cenozoic_Paleogene_Eocene|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Paleogene_Oligocene_Chattian|Phanerozoic_Cenozoic_Paleogene_Oligocene_Chattian|Chattian|Age|stratigraphy.org|Phanerozoic_Cenozoic_Paleogene_Oligocene_Chattian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Paleogene_Oligocene_Rupelian|Phanerozoic_Cenozoic_Paleogene_Oligocene_Rupelian|Rupelian|Age|stratigraphy.org|Phanerozoic_Cenozoic_Paleogene_Oligocene_Rupelian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Paleogene_Oligocene|Phanerozoic_Cenozoic_Paleogene_Oligocene|Oligocene|Epoch|stratigraphy.org|Phanerozoic_Cenozoic_Paleogene_Oligocene|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Paleogene_Paleocene_Danian|Phanerozoic_Cenozoic_Paleogene_Paleocene_Danian|Danian|Age|stratigraphy.org|Phanerozoic_Cenozoic_Paleogene_Paleocene_Danian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Paleogene_Paleocene_Selandian|Phanerozoic_Cenozoic_Paleogene_Paleocene_Selandian|Selandian|Age|stratigraphy.org|Phanerozoic_Cenozoic_Paleogene_Paleocene_Selandian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Paleogene_Paleocene_Thanetian|Phanerozoic_Cenozoic_Paleogene_Paleocene_Thanetian|Thanetian|Age|stratigraphy.org|Phanerozoic_Cenozoic_Paleogene_Paleocene_Thanetian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Paleogene_Paleocene|Phanerozoic_Cenozoic_Paleogene_Paleocene|Paleocene|Epoch|stratigraphy.org|Phanerozoic_Cenozoic_Paleogene_Paleocene|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Paleogene|Phanerozoic_Cenozoic_Paleogene|Paleogene|Period|stratigraphy.org|Phanerozoic_Cenozoic_Paleogene|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Quaternary_Holocene_Holocene|Phanerozoic_Cenozoic_Quaternary_Holocene_Holocene|Holocene|Age|stratigraphy.org|Phanerozoic_Cenozoic_Quaternary_Holocene_Holocene|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Quaternary_Holocene|Phanerozoic_Cenozoic_Quaternary_Holocene|Holocene|Epoch|stratigraphy.org|Phanerozoic_Cenozoic_Quaternary_Holocene|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Quaternary_Pleistocene_Calabrian|Phanerozoic_Cenozoic_Quaternary_Pleistocene_Calabrian|Calabrian|Age|stratigraphy.org|Phanerozoic_Cenozoic_Quaternary_Pleistocene_Calabrian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Quaternary_Pleistocene_Gelasian|Phanerozoic_Cenozoic_Quaternary_Pleistocene_Gelasian|Gelasian|Age|stratigraphy.org|Phanerozoic_Cenozoic_Quaternary_Pleistocene_Gelasian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Quaternary_Pleistocene_MiddlePleistocene|Phanerozoic_Cenozoic_Quaternary_Pleistocene_MiddlePleistocene|Middle Pleistocene|Age|stratigraphy.org|Phanerozoic_Cenozoic_Quaternary_Pleistocene_MiddlePleistocene|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Quaternary_Pleistocene_UpperPleistocene|Phanerozoic_Cenozoic_Quaternary_Pleistocene_UpperPleistocene|Upper Pleistocene|Age|stratigraphy.org|Phanerozoic_Cenozoic_Quaternary_Pleistocene_UpperPleistocene|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Quaternary_Pleistocene|Phanerozoic_Cenozoic_Quaternary_Pleistocene|Pleistocene|Epoch|stratigraphy.org|Phanerozoic_Cenozoic_Quaternary_Pleistocene|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic_Quaternary|Phanerozoic_Cenozoic_Quaternary|Quaternary|Period|stratigraphy.org|Phanerozoic_Cenozoic_Quaternary|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Cenozoic|Phanerozoic_Cenozoic|Cenozoic|Era|stratigraphy.org|Phanerozoic_Cenozoic|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Carboniferous_LowerMississippian|Phanerozoic_Mesozoic_Carboniferous_LowerMississippian|Lower Mississippian|Epoch|stratigraphy.org|Phanerozoic_Mesozoic_Carboniferous_LowerMississippian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Carboniferous_LowerPennsylvanian_Bashkirian|Phanerozoic_Mesozoic_Carboniferous_LowerPennsylvanian_Bashkirian|Bashkirian|Age|stratigraphy.org|Phanerozoic_Mesozoic_Carboniferous_LowerPennsylvanian_Bashkirian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Carboniferous_LowerPennsylvanian|Phanerozoic_Mesozoic_Carboniferous_LowerPennsylvanian|Lower Pennsylvanian|Epoch|stratigraphy.org|Phanerozoic_Mesozoic_Carboniferous_LowerPennsylvanian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Carboniferous_MiddleMississippian|Phanerozoic_Mesozoic_Carboniferous_MiddleMississippian|Middle Mississippian|Epoch|stratigraphy.org|Phanerozoic_Mesozoic_Carboniferous_MiddleMississippian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Carboniferous_MiddlePennsylvanian_Moscovian|Phanerozoic_Mesozoic_Carboniferous_MiddlePennsylvanian_Moscovian|Moscovian|Age|stratigraphy.org|Phanerozoic_Mesozoic_Carboniferous_MiddlePennsylvanian_Moscovian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Carboniferous_MiddlePennsylvanian|Phanerozoic_Mesozoic_Carboniferous_MiddlePennsylvanian|Middle Pennsylvanian|Epoch|stratigraphy.org|Phanerozoic_Mesozoic_Carboniferous_MiddlePennsylvanian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Carboniferous_UpperMississippian_Serpukhovian|Phanerozoic_Mesozoic_Carboniferous_UpperMississippian_Serpukhovian|Serpukhovian|Age|stratigraphy.org|Phanerozoic_Mesozoic_Carboniferous_UpperMississippian_Serpukhovian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Carboniferous_UpperMississippian|Phanerozoic_Mesozoic_Carboniferous_UpperMississippian|Upper Mississippian|Epoch|stratigraphy.org|Phanerozoic_Mesozoic_Carboniferous_UpperMississippian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Carboniferous_UpperPennsylvanian_Gzhelian|Phanerozoic_Mesozoic_Carboniferous_UpperPennsylvanian_Gzhelian|Gzhelian|Age|stratigraphy.org|Phanerozoic_Mesozoic_Carboniferous_UpperPennsylvanian_Gzhelian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Carboniferous_UpperPennsylvanian_Kasimovian|Phanerozoic_Mesozoic_Carboniferous_UpperPennsylvanian_Kasimovian|Kasimovian|Age|stratigraphy.org|Phanerozoic_Mesozoic_Carboniferous_UpperPennsylvanian_Kasimovian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Carboniferous_UpperPennsylvanian|Phanerozoic_Mesozoic_Carboniferous_UpperPennsylvanian|Upper Pennsylvanian|Epoch|stratigraphy.org|Phanerozoic_Mesozoic_Carboniferous_UpperPennsylvanian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Carboniferous|Phanerozoic_Mesozoic_Carboniferous|Carboniferous|Period|stratigraphy.org|-|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA d7ffc28d.|
|Phanerozoic_Mesozoic_Creataceous_LowerCreataceous_Albian|Phanerozoic_Mesozoic_Creataceous_LowerCreataceous_Albian|Albian|Age|stratigraphy.org|Phanerozoic_Mesozoic_Creataceous_LowerCreataceous_Albian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Creataceous_LowerCreataceous_Aptian|Phanerozoic_Mesozoic_Creataceous_LowerCreataceous_Aptian|Aptian|Age|stratigraphy.org|Phanerozoic_Mesozoic_Creataceous_LowerCreataceous_Aptian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Creataceous_LowerCreataceous_Barremian|Phanerozoic_Mesozoic_Creataceous_LowerCreataceous_Barremian|Barremian|Age|stratigraphy.org|Phanerozoic_Mesozoic_Creataceous_LowerCreataceous_Barremian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Creataceous_LowerCreataceous_Berriasian|Phanerozoic_Mesozoic_Creataceous_LowerCreataceous_Berriasian|Berriasian|Age|stratigraphy.org|Phanerozoic_Mesozoic_Creataceous_LowerCreataceous_Berriasian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Creataceous_LowerCreataceous_Hauterivian|Phanerozoic_Mesozoic_Creataceous_LowerCreataceous_Hauterivian|Hauterivian|Age|stratigraphy.org|Phanerozoic_Mesozoic_Creataceous_LowerCreataceous_Hauterivian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Creataceous_LowerCreataceous_Valanginian|Phanerozoic_Mesozoic_Creataceous_LowerCreataceous_Valanginian|Valanginian|Age|stratigraphy.org|Phanerozoic_Mesozoic_Creataceous_LowerCreataceous_Valanginian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Creataceous_LowerCreataceous|Phanerozoic_Mesozoic_Creataceous_LowerCreataceous|Lower Creataceous|Epoch|stratigraphy.org|Phanerozoic_Mesozoic_Creataceous_LowerCreataceous|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Creataceous_UpperCreataceous_Campanian|Phanerozoic_Mesozoic_Creataceous_UpperCreataceous_Campanian|Campanian|Age|stratigraphy.org|Phanerozoic_Mesozoic_Creataceous_UpperCreataceous_Campanian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Creataceous_UpperCreataceous_Cenomanian|Phanerozoic_Mesozoic_Creataceous_UpperCreataceous_Cenomanian|Cenomanian|Age|stratigraphy.org|Phanerozoic_Mesozoic_Creataceous_UpperCreataceous_Cenomanian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Creataceous_UpperCreataceous_Coniacian|Phanerozoic_Mesozoic_Creataceous_UpperCreataceous_Coniacian|Coniacian|Age|stratigraphy.org|Phanerozoic_Mesozoic_Creataceous_UpperCreataceous_Coniacian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Creataceous_UpperCreataceous_Maastrichtian|Phanerozoic_Mesozoic_Creataceous_UpperCreataceous_Maastrichtian|Maastrichtian|Age|stratigraphy.org|Phanerozoic_Mesozoic_Creataceous_UpperCreataceous_Maastrichtian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Creataceous_UpperCreataceous_Santonian|Phanerozoic_Mesozoic_Creataceous_UpperCreataceous_Santonian|Santonian|Age|stratigraphy.org|Phanerozoic_Mesozoic_Creataceous_UpperCreataceous_Santonian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Creataceous_UpperCreataceous_Turonian|Phanerozoic_Mesozoic_Creataceous_UpperCreataceous_Turonian|Turonian|Age|stratigraphy.org|Phanerozoic_Mesozoic_Creataceous_UpperCreataceous_Turonian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Creataceous_UpperCreataceous|Phanerozoic_Mesozoic_Creataceous_UpperCreataceous|Upper Creataceous|Epoch|stratigraphy.org|Phanerozoic_Mesozoic_Creataceous_UpperCreataceous|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Creataceous|Phanerozoic_Mesozoic_Creataceous|Creataceous|Period|stratigraphy.org|Phanerozoic_Mesozoic_Creataceous|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Jurassic_LowerJurassic_Hettangian|Phanerozoic_Mesozoic_Jurassic_LowerJurassic_Hettangian|Hettangian|Age|stratigraphy.org|Phanerozoic_Mesozoic_Jurassic_LowerJurassic_Hettangian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Jurassic_LowerJurassic_Pliensbachian|Phanerozoic_Mesozoic_Jurassic_LowerJurassic_Pliensbachian|Pliensbachian|Age|stratigraphy.org|Phanerozoic_Mesozoic_Jurassic_LowerJurassic_Pliensbachian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Jurassic_LowerJurassic_Sinemurian|Phanerozoic_Mesozoic_Jurassic_LowerJurassic_Sinemurian|Sinemurian|Age|stratigraphy.org|Phanerozoic_Mesozoic_Jurassic_LowerJurassic_Sinemurian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Jurassic_LowerJurassic_Toarcian|Phanerozoic_Mesozoic_Jurassic_LowerJurassic_Toarcian|Toarcian|Age|stratigraphy.org|Phanerozoic_Mesozoic_Jurassic_LowerJurassic_Toarcian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Jurassic_LowerJurassic|Phanerozoic_Mesozoic_Jurassic_LowerJurassic|Lower Jurassic|Epoch|stratigraphy.org|Phanerozoic_Mesozoic_Jurassic_LowerJurassic|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Jurassic_MiddleJurassic_Aalenian|Phanerozoic_Mesozoic_Jurassic_MiddleJurassic_Aalenian|Aalenian|Age|stratigraphy.org|Phanerozoic_Mesozoic_Jurassic_MiddleJurassic_Aalenian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Jurassic_MiddleJurassic_Bajocian|Phanerozoic_Mesozoic_Jurassic_MiddleJurassic_Bajocian|Bajocian|Age|stratigraphy.org|Phanerozoic_Mesozoic_Jurassic_MiddleJurassic_Bajocian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Jurassic_MiddleJurassic_Bathonian|Phanerozoic_Mesozoic_Jurassic_MiddleJurassic_Bathonian|Bathonian|Age|stratigraphy.org|Phanerozoic_Mesozoic_Jurassic_MiddleJurassic_Bathonian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Jurassic_MiddleJurassic_Callovian|Phanerozoic_Mesozoic_Jurassic_MiddleJurassic_Callovian|Callovian|Age|stratigraphy.org|Phanerozoic_Mesozoic_Jurassic_MiddleJurassic_Callovian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Jurassic_MiddleJurassic|Phanerozoic_Mesozoic_Jurassic_MiddleJurassic|Middle Jurassic|Epoch|stratigraphy.org|Phanerozoic_Mesozoic_Jurassic_MiddleJurassic|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Jurassic_UpperJurassic_Kimmeridgian|Phanerozoic_Mesozoic_Jurassic_UpperJurassic_Kimmeridgian|Kimmeridgian|Age|stratigraphy.org|Phanerozoic_Mesozoic_Jurassic_UpperJurassic_Kimmeridgian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Jurassic_UpperJurassic_Oxfordian|Phanerozoic_Mesozoic_Jurassic_UpperJurassic_Oxfordian|Oxfordian|Age|stratigraphy.org|Phanerozoic_Mesozoic_Jurassic_UpperJurassic_Oxfordian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Jurassic_UpperJurassic_Tithonian|Phanerozoic_Mesozoic_Jurassic_UpperJurassic_Tithonian|Tithonian|Age|stratigraphy.org|Phanerozoic_Mesozoic_Jurassic_UpperJurassic_Tithonian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Jurassic_UpperJurassic|Phanerozoic_Mesozoic_Jurassic_UpperJurassic|Upper Jurassic|Epoch|stratigraphy.org|Phanerozoic_Mesozoic_Jurassic_UpperJurassic|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Jurassic|Phanerozoic_Mesozoic_Jurassic|Jurassic|Period|stratigraphy.org|Phanerozoic_Mesozoic_Jurassic|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Permian_Cisuralian_Artinskian|Phanerozoic_Mesozoic_Permian_Cisuralian_Artinskian|Artinskian|Age|stratigraphy.org|Phanerozoic_Mesozoic_Permian_Cisuralian_Artinskian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Permian_Cisuralian_Asselian|Phanerozoic_Mesozoic_Permian_Cisuralian_Asselian|Asselian|Age|stratigraphy.org|Phanerozoic_Mesozoic_Permian_Cisuralian_Asselian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Permian_Cisuralian_Kungurian|Phanerozoic_Mesozoic_Permian_Cisuralian_Kungurian|Kungurian|Age|stratigraphy.org|Phanerozoic_Mesozoic_Permian_Cisuralian_Kungurian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Permian_Cisuralian_Sakmarian|Phanerozoic_Mesozoic_Permian_Cisuralian_Sakmarian|Sakmarian|Age|stratigraphy.org|Phanerozoic_Mesozoic_Permian_Cisuralian_Sakmarian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Permian_Cisuralian|Phanerozoic_Mesozoic_Permian_Cisuralian|Cisuralian|Epoch|stratigraphy.org|Phanerozoic_Mesozoic_Permian_Cisuralian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Permian_Guadalupian_Capitanian|Phanerozoic_Mesozoic_Permian_Guadalupian_Capitanian|Capitanian|Age|stratigraphy.org|Phanerozoic_Mesozoic_Permian_Guadalupian_Capitanian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Permian_Guadalupian_Roadian|Phanerozoic_Mesozoic_Permian_Guadalupian_Roadian|Roadian|Age|stratigraphy.org|Phanerozoic_Mesozoic_Permian_Guadalupian_Roadian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Permian_Guadalupian_Wordian|Phanerozoic_Mesozoic_Permian_Guadalupian_Wordian|Wordian|Age|stratigraphy.org|Phanerozoic_Mesozoic_Permian_Guadalupian_Wordian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Permian_Guadalupian|Phanerozoic_Mesozoic_Permian_Guadalupian|Guadalupian|Epoch|stratigraphy.org|Phanerozoic_Mesozoic_Permian_Guadalupian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Permian_Lopingian_Changhsingian|Phanerozoic_Mesozoic_Permian_Lopingian_Changhsingian|Changhsingian|Age|stratigraphy.org|Phanerozoic_Mesozoic_Permian_Lopingian_Changhsingian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Permian_Lopingian_Wuchiapingian|Phanerozoic_Mesozoic_Permian_Lopingian_Wuchiapingian|Wuchiapingian|Age|stratigraphy.org|Phanerozoic_Mesozoic_Permian_Lopingian_Wuchiapingian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Permian_Lopingian|Phanerozoic_Mesozoic_Permian_Lopingian|Lopingian|Epoch|stratigraphy.org|Phanerozoic_Mesozoic_Permian_Lopingian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Permian|Phanerozoic_Mesozoic_Permian|Permian|Period|stratigraphy.org|-|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA d7ffc28d.|
|Phanerozoic_Mesozoic_Triassic_LowerTriassic_Induan|Phanerozoic_Mesozoic_Triassic_LowerTriassic_Induan|Induan|Age|stratigraphy.org|Phanerozoic_Mesozoic_Triassic_LowerTriassic_Induan|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Triassic_LowerTriassic_Olenekian|Phanerozoic_Mesozoic_Triassic_LowerTriassic_Olenekian|Olenekian|Age|stratigraphy.org|Phanerozoic_Mesozoic_Triassic_LowerTriassic_Olenekian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Triassic_LowerTriassic|Phanerozoic_Mesozoic_Triassic_LowerTriassic|Lower Triassic|Epoch|stratigraphy.org|Phanerozoic_Mesozoic_Triassic_LowerTriassic|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Triassic_MiddleTriassic_Anisian|Phanerozoic_Mesozoic_Triassic_MiddleTriassic_Anisian|Anisian|Age|stratigraphy.org|Phanerozoic_Mesozoic_Triassic_MiddleTriassic_Anisian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Triassic_MiddleTriassic_Ladinian|Phanerozoic_Mesozoic_Triassic_MiddleTriassic_Ladinian|Ladinian|Age|stratigraphy.org|Phanerozoic_Mesozoic_Triassic_MiddleTriassic_Ladinian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Triassic_MiddleTriassic|Phanerozoic_Mesozoic_Triassic_MiddleTriassic|Middle Triassic|Epoch|stratigraphy.org|Phanerozoic_Mesozoic_Triassic_MiddleTriassic|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Triassic_UpperTriassic_Carnian|Phanerozoic_Mesozoic_Triassic_UpperTriassic_Carnian|Carnian|Age|stratigraphy.org|Phanerozoic_Mesozoic_Triassic_UpperTriassic_Carnian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Triassic_UpperTriassic_Norian|Phanerozoic_Mesozoic_Triassic_UpperTriassic_Norian|Norian|Age|stratigraphy.org|Phanerozoic_Mesozoic_Triassic_UpperTriassic_Norian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Triassic_UpperTriassic_Rhaetian|Phanerozoic_Mesozoic_Triassic_UpperTriassic_Rhaetian|Rhaetian|Age|stratigraphy.org|Phanerozoic_Mesozoic_Triassic_UpperTriassic_Rhaetian|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Triassic_UpperTriassic|Phanerozoic_Mesozoic_Triassic_UpperTriassic|Upper Triassic|Epoch|stratigraphy.org|Phanerozoic_Mesozoic_Triassic_UpperTriassic|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic_Triassic|Phanerozoic_Mesozoic_Triassic|Triassic|Period|stratigraphy.org|Phanerozoic_Mesozoic_Triassic|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic_Mesozoic|Phanerozoic_Mesozoic|Mesozoic|Era|stratigraphy.org|Phanerozoic_Mesozoic|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|
|Phanerozoic|Phanerozoic|Phanerozoic|Eon|stratigraphy.org|Phanerozoic|Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA f4265de2.|

**_This reference value type contains more than 100 entries and is therefore truncated. See the reference-values repository for the complete list._**

 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# ChronoStratigraphy.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Referred to by | [PersistedCollection.1.0.0](../work-product-component/PersistedCollection.1.0.0.md) | MemberIDs[] | many (as array) | Untyped relationship |
| Referred to by | [PlannedLithology.1.0.0](../work-product-component/PlannedLithology.1.0.0.md) | GeologyIntervals[].ChronostratigraphicIDs[] | many (as array) |  |
 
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