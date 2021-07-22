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
 
## Table of ChronoStratigraphy System Properties (Version 1.0.0)
 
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
 

## Table of ChronoStratigraphy Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.0](../abstract/AbstractCommonResources.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## Table of ChronoStratigraphy Data Properties, Section AbstractReferenceType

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
 

## Table of ChronoStratigraphy Data Properties, Section IndividualProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## Table of ChronoStratigraphy Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# Reference Values for ChronoStratigraphy.1.0.0


Status: Authoring


|Name|Description|Code|AttributionAuthority|Action|State|
|-----|-----|-----|-----|-----|-----|
|Aalenian|Age|Phanerozoic_Mesozoic_Jurassic_MiddleJurassic_Aalenian|stratigraphy.org|Add|Accepted|
|Albian|Age|Phanerozoic_Mesozoic_Creataceous_LowerCreataceous_Albian|stratigraphy.org|Add|Accepted|
|Anisian|Age|Phanerozoic_Mesozoic_Triassic_MiddleTriassic_Anisian|stratigraphy.org|Add|Accepted|
|Aptian|Age|Phanerozoic_Mesozoic_Creataceous_LowerCreataceous_Aptian|stratigraphy.org|Add|Accepted|
|Aquitanian|Age|Phanerozoic_Cenozoic_Neogene_Miocene_Aquitanian|stratigraphy.org|Add|Accepted|
|Artinskian|Age|Phanerozoic_Mesozoic_Permian_Cisuralian_Artinskian|stratigraphy.org|Add|Accepted|
|Asselian|Age|Phanerozoic_Mesozoic_Permian_Cisuralian_Asselian|stratigraphy.org|Add|Accepted|
|Bajocian|Age|Phanerozoic_Mesozoic_Jurassic_MiddleJurassic_Bajocian|stratigraphy.org|Add|Accepted|
|Barremian|Age|Phanerozoic_Mesozoic_Creataceous_LowerCreataceous_Barremian|stratigraphy.org|Add|Accepted|
|Bartonian|Age|Phanerozoic_Cenozoic_Paleogene_Eocene_Bartonian|stratigraphy.org|Add|Accepted|
|Bashkirian|Age|Phanerozoic_Mesozoic_Carboniferous_LowerPennsylvanian_Bashkirian|stratigraphy.org|Add|Accepted|
|Bathonian|Age|Phanerozoic_Mesozoic_Jurassic_MiddleJurassic_Bathonian|stratigraphy.org|Add|Accepted|
|Berriasian|Age|Phanerozoic_Mesozoic_Creataceous_LowerCreataceous_Berriasian|stratigraphy.org|Add|Accepted|
|Burdigalian|Age|Phanerozoic_Cenozoic_Neogene_Miocene_Burdigalian|stratigraphy.org|Add|Accepted|
|Calabrian|Age|Phanerozoic_Cenozoic_Quaternary_Pleistocene_Calabrian|stratigraphy.org|Add|Accepted|
|Callovian|Age|Phanerozoic_Mesozoic_Jurassic_MiddleJurassic_Callovian|stratigraphy.org|Add|Accepted|
|Campanian|Age|Phanerozoic_Mesozoic_Creataceous_UpperCreataceous_Campanian|stratigraphy.org|Add|Accepted|
|Capitanian|Age|Phanerozoic_Mesozoic_Permian_Guadalupian_Capitanian|stratigraphy.org|Add|Accepted|
|Carboniferous |Period|Phanerozoic_Mesozoic_Carboniferous |stratigraphy.org|Add|Accepted|
|Carnian|Age|Phanerozoic_Mesozoic_Triassic_UpperTriassic_Carnian|stratigraphy.org|Add|Accepted|
|Cenomanian|Age|Phanerozoic_Mesozoic_Creataceous_UpperCreataceous_Cenomanian|stratigraphy.org|Add|Accepted|
|Cenozoic|Era|Phanerozoic_Cenozoic|stratigraphy.org|Add|Accepted|
|Changhsingian|Age|Phanerozoic_Mesozoic_Permian_Lopingian_Changhsingian|stratigraphy.org|Add|Accepted|
|Chattian|Age|Phanerozoic_Cenozoic_Paleogene_Oligocene_Chattian|stratigraphy.org|Add|Accepted|
|Cisuralian|Epoch|Phanerozoic_Mesozoic_Permian_Cisuralian|stratigraphy.org|Add|Accepted|
|Coniacian|Age|Phanerozoic_Mesozoic_Creataceous_UpperCreataceous_Coniacian|stratigraphy.org|Add|Accepted|
|Creataceous|Period|Phanerozoic_Mesozoic_Creataceous|stratigraphy.org|Add|Accepted|
|Danian|Age|Phanerozoic_Cenozoic_Paleogene_Paleocene_Danian|stratigraphy.org|Add|Accepted|
|Eocene|Epoch|Phanerozoic_Cenozoic_Paleogene_Eocene|stratigraphy.org|Add|Accepted|
|Gelasian|Age|Phanerozoic_Cenozoic_Quaternary_Pleistocene_Gelasian|stratigraphy.org|Add|Accepted|
|Guadalupian|Epoch|Phanerozoic_Mesozoic_Permian_Guadalupian|stratigraphy.org|Add|Accepted|
|Gzhelian|Age|Phanerozoic_Mesozoic_Carboniferous_UpperPennsylvanian_Gzhelian|stratigraphy.org|Add|Accepted|
|Hauterivian|Age|Phanerozoic_Mesozoic_Creataceous_LowerCreataceous_Hauterivian|stratigraphy.org|Add|Accepted|
|Hettangian|Age|Phanerozoic_Mesozoic_Jurassic_LowerJurassic_Hettangian|stratigraphy.org|Add|Accepted|
|Holocene|Age|Phanerozoic_Cenozoic_Quaternary_Holocene_Holocene|stratigraphy.org|Add|Accepted|
|Holocene|Epoch|Phanerozoic_Cenozoic_Quaternary_Holocene|stratigraphy.org|Add|Accepted|
|Induan|Age|Phanerozoic_Mesozoic_Triassic_LowerTriassic_Induan|stratigraphy.org|Add|Accepted|
|Jurassic|Period|Phanerozoic_Mesozoic_Jurassic|stratigraphy.org|Add|Accepted|
|Kasimovian|Age|Phanerozoic_Mesozoic_Carboniferous_UpperPennsylvanian_Kasimovian|stratigraphy.org|Add|Accepted|
|Kimmeridgian|Age|Phanerozoic_Mesozoic_Jurassic_UpperJurassic_Kimmeridgian|stratigraphy.org|Add|Accepted|
|Kungurian|Age|Phanerozoic_Mesozoic_Permian_Cisuralian_Kungurian|stratigraphy.org|Add|Accepted|
|Ladinian|Age|Phanerozoic_Mesozoic_Triassic_MiddleTriassic_Ladinian|stratigraphy.org|Add|Accepted|
|Langhian|Age|Phanerozoic_Cenozoic_Neogene_Miocene_Langhian|stratigraphy.org|Add|Accepted|
|Lopingian|Epoch|Phanerozoic_Mesozoic_Permian_Lopingian|stratigraphy.org|Add|Accepted|
|Lower Creataceous|Epoch|Phanerozoic_Mesozoic_Creataceous_LowerCreataceous|stratigraphy.org|Add|Accepted|
|Lower Jurassic|Epoch|Phanerozoic_Mesozoic_Jurassic_LowerJurassic|stratigraphy.org|Add|Accepted|
|Lower Mississippian|Epoch|Phanerozoic_Mesozoic_Carboniferous_LowerMississippian|stratigraphy.org|Add|Accepted|
|Lower Pennsylvanian|Epoch|Phanerozoic_Mesozoic_Carboniferous_LowerPennsylvanian|stratigraphy.org|Add|Accepted|
|Lower Triassic|Epoch|Phanerozoic_Mesozoic_Triassic_LowerTriassic|stratigraphy.org|Add|Accepted|
|Lutetian|Age|Phanerozoic_Cenozoic_Paleogene_Eocene_Lutetian|stratigraphy.org|Add|Accepted|
|Maastrichtian|Age|Phanerozoic_Mesozoic_Creataceous_UpperCreataceous_Maastrichtian|stratigraphy.org|Add|Accepted|
|Mesozoic|Era|Phanerozoic_Mesozoic|stratigraphy.org|Add|Accepted|
|Messinian|Age|Phanerozoic_Cenozoic_Neogene_Miocene_Messinian|stratigraphy.org|Add|Accepted|
|Middle Jurassic|Epoch|Phanerozoic_Mesozoic_Jurassic_MiddleJurassic|stratigraphy.org|Add|Accepted|
|Middle Mississippian|Epoch|Phanerozoic_Mesozoic_Carboniferous_MiddleMississippian|stratigraphy.org|Add|Accepted|
|Middle Pennsylvanian|Epoch|Phanerozoic_Mesozoic_Carboniferous_MiddlePennsylvanian|stratigraphy.org|Add|Accepted|
|Middle Pleistocene|Age|Phanerozoic_Cenozoic_Quaternary_Pleistocene_MiddlePleistocene|stratigraphy.org|Add|Accepted|
|Middle Triassic|Epoch|Phanerozoic_Mesozoic_Triassic_MiddleTriassic|stratigraphy.org|Add|Accepted|
|Miocene|Epoch|Phanerozoic_Cenozoic_Neogene_Miocene|stratigraphy.org|Add|Accepted|
|Moscovian|Age|Phanerozoic_Mesozoic_Carboniferous_MiddlePennsylvanian_Moscovian|stratigraphy.org|Add|Accepted|
|Neogene|Period|Phanerozoic_Cenozoic_Neogene|stratigraphy.org|Add|Accepted|
|Norian|Age|Phanerozoic_Mesozoic_Triassic_UpperTriassic_Norian|stratigraphy.org|Add|Accepted|
|Olenekian|Age|Phanerozoic_Mesozoic_Triassic_LowerTriassic_Olenekian|stratigraphy.org|Add|Accepted|
|Oligocene|Epoch|Phanerozoic_Cenozoic_Paleogene_Oligocene|stratigraphy.org|Add|Accepted|
|Oxfordian|Age|Phanerozoic_Mesozoic_Jurassic_UpperJurassic_Oxfordian|stratigraphy.org|Add|Accepted|
|Paleocene|Epoch|Phanerozoic_Cenozoic_Paleogene_Paleocene|stratigraphy.org|Add|Accepted|
|Paleogene|Period|Phanerozoic_Cenozoic_Paleogene|stratigraphy.org|Add|Accepted|
|Permian |Period|Phanerozoic_Mesozoic_Permian |stratigraphy.org|Add|Accepted|
|Phanerozoic|Eon|Phanerozoic|stratigraphy.org|Add|Accepted|
|Piacenzian|Age|Phanerozoic_Cenozoic_Neogene_Pliocene_Piacenzian|stratigraphy.org|Add|Accepted|
|Pleistocene|Epoch|Phanerozoic_Cenozoic_Quaternary_Pleistocene|stratigraphy.org|Add|Accepted|
|Pliensbachian|Age|Phanerozoic_Mesozoic_Jurassic_LowerJurassic_Pliensbachian|stratigraphy.org|Add|Accepted|
|Pliocene|Epoch|Phanerozoic_Cenozoic_Neogene_Pliocene|stratigraphy.org|Add|Accepted|
|Priabonian|Age|Phanerozoic_Cenozoic_Paleogene_Eocene_Priabonian|stratigraphy.org|Add|Accepted|
|Quaternary|Period|Phanerozoic_Cenozoic_Quaternary|stratigraphy.org|Add|Accepted|
|Rhaetian|Age|Phanerozoic_Mesozoic_Triassic_UpperTriassic_Rhaetian|stratigraphy.org|Add|Accepted|
|Roadian|Age|Phanerozoic_Mesozoic_Permian_Guadalupian_Roadian|stratigraphy.org|Add|Accepted|
|Rupelian|Age|Phanerozoic_Cenozoic_Paleogene_Oligocene_Rupelian|stratigraphy.org|Add|Accepted|
|Sakmarian|Age|Phanerozoic_Mesozoic_Permian_Cisuralian_Sakmarian|stratigraphy.org|Add|Accepted|
|Santonian|Age|Phanerozoic_Mesozoic_Creataceous_UpperCreataceous_Santonian|stratigraphy.org|Add|Accepted|
|Selandian|Age|Phanerozoic_Cenozoic_Paleogene_Paleocene_Selandian|stratigraphy.org|Add|Accepted|
|Serpukhovian|Age|Phanerozoic_Mesozoic_Carboniferous_UpperMississippian_Serpukhovian|stratigraphy.org|Add|Accepted|
|Serravallian|Age|Phanerozoic_Cenozoic_Neogene_Miocene_Serravallian|stratigraphy.org|Add|Accepted|
|Sinemurian|Age|Phanerozoic_Mesozoic_Jurassic_LowerJurassic_Sinemurian|stratigraphy.org|Add|Accepted|
|Thanetian|Age|Phanerozoic_Cenozoic_Paleogene_Paleocene_Thanetian|stratigraphy.org|Add|Accepted|
|Tithonian|Age|Phanerozoic_Mesozoic_Jurassic_UpperJurassic_Tithonian|stratigraphy.org|Add|Accepted|
|Toarcian|Age|Phanerozoic_Mesozoic_Jurassic_LowerJurassic_Toarcian|stratigraphy.org|Add|Accepted|
|Tortonian|Age|Phanerozoic_Cenozoic_Neogene_Miocene_Tortonian|stratigraphy.org|Add|Accepted|
|Triassic|Period|Phanerozoic_Mesozoic_Triassic|stratigraphy.org|Add|Accepted|
|Turonian|Age|Phanerozoic_Mesozoic_Creataceous_UpperCreataceous_Turonian|stratigraphy.org|Add|Accepted|
|Upper Creataceous|Epoch|Phanerozoic_Mesozoic_Creataceous_UpperCreataceous|stratigraphy.org|Add|Accepted|
|Upper Jurassic|Epoch|Phanerozoic_Mesozoic_Jurassic_UpperJurassic|stratigraphy.org|Add|Accepted|
|Upper Mississippian|Epoch|Phanerozoic_Mesozoic_Carboniferous_UpperMississippian|stratigraphy.org|Add|Accepted|
|Upper Pennsylvanian|Epoch|Phanerozoic_Mesozoic_Carboniferous_UpperPennsylvanian|stratigraphy.org|Add|Accepted|
|Upper Pleistocene|Age|Phanerozoic_Cenozoic_Quaternary_Pleistocene_UpperPleistocene|stratigraphy.org|Add|Accepted|
|Upper Triassic|Epoch|Phanerozoic_Mesozoic_Triassic_UpperTriassic|stratigraphy.org|Add|Accepted|
|Valanginian|Age|Phanerozoic_Mesozoic_Creataceous_LowerCreataceous_Valanginian|stratigraphy.org|Add|Accepted|
|Wordian|Age|Phanerozoic_Mesozoic_Permian_Guadalupian_Wordian|stratigraphy.org|Add|Accepted|
|Wuchiapingian|Age|Phanerozoic_Mesozoic_Permian_Lopingian_Wuchiapingian|stratigraphy.org|Add|Accepted|
|Ypresian|Age|Phanerozoic_Cenozoic_Paleogene_Eocene_Ypresian|stratigraphy.org|Add|Accepted|
|Zanclean|Age|Phanerozoic_Cenozoic_Neogene_Pliocene_Zanclean|stratigraphy.org|Add|Accepted|

**_This reference value type contains more than 100 entries and is therefore truncated. See the reference-values repository for the complete list._**

 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# ChronoStratigraphy.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|
|-----|-----|-----|-----|
| Referred to by | [Collection.1.0.0](../master-data/Collection.1.0.0.md) | MemberIDs[] | many (as array) |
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