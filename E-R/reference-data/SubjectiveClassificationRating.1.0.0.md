<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# SubjectiveClassificationRating [Status: Accepted]
SubjectiveClassificationRating is used for the categorization of ratings, degrees or interpretations that are subjective and dependent on context, often employed to convey relative qualities or degrees. The meanings of these classifications can fluctuate depending on the context they are used in and may be founded on personal beliefs, individual viewpoints, or experiences, rather than on objective, quantifiable criteria.
These classifications are utilized to categorize ratings based on their intended purpose, which could be quantity/size, quality/desirability, strength/intensity, or confidence/certainty.
It’s important to note that these classifications are not designed for use when describing data or interpretations through statistical or data distribution analysis. Furthermore, they are intended to be distinct from data assurance, which strives for a more objective and confident position, typically adhering to standard operating procedures or control and assurance frameworks.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--SubjectiveClassificationRating:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M23.0, tag v0.26.0
* Governance Authorities: OSDU
* Reference value type, governance model: OPEN
* Reference value workbook [SubjectiveClassificationRating.1.xlsx](../../ReferenceValues/Authoring/SubjectiveClassificationRating.1.xlsx)
* Link to &rarr; Proposal workbook [schema-SubjectiveClassificationRating.1.0.0.xlsx](../../Proposals/reference-data/schema-SubjectiveClassificationRating.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema SubjectiveClassificationRating.1.0.0.json](../../Authoring/reference-data/SubjectiveClassificationRating.1.0.0.json)
* Link to &rarr; [Generated Schema SubjectiveClassificationRating.1.0.0.json](../../Generated/reference-data/SubjectiveClassificationRating.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource SubjectiveClassificationRating.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/reference-data/SubjectiveClassificationRating.1.0.0.json)
* Link to &rarr; [Example Record SubjectiveClassificationRating.1.0.0.json](../../Examples/reference-data/SubjectiveClassificationRating.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams SubjectiveClassificationRating


## Outgoing Relationships for SubjectiveClassificationRating

<details><summary>Expand for Outgoing reference-data Relationships for included Fragments</summary>

| Outgoing reference-data Relationships for included Fragments |
|:----:|
| ![AbstractSystemProperties](../_diagrams/FragmentRelations/AbstractSystemProperties.1.0.0.png) |
| ![AbstractCommonResources](../_diagrams/FragmentRelations/AbstractCommonResources.1.0.0.png) |
| ![AbstractReferenceType](../_diagrams/FragmentRelations/AbstractReferenceType.1.0.0.png) |

</details>

![SubjectiveClassificationRating](../_diagrams/reference-data/SubjectiveClassificationRating.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## SubjectiveClassificationRating Referenced by other Entities

![SubjectiveClassificationRating](../_diagrams/reference-data/SubjectiveClassificationRating.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# SubjectiveClassificationRating Properties

## 1. Table of SubjectiveClassificationRating System Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:reference-data\-\-SubjectiveClassificationRating:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--SubjectiveClassificationRating:443318d4-be14-5b6a-81ae-ad5cfec386f8|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--SubjectiveClassificationRating:1.0.0|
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


## 2. Table of SubjectiveClassificationRating Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.0](../abstract/AbstractCommonResources.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 3. Table of SubjectiveClassificationRating Data Properties, Section AbstractReferenceType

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


## 4. Table of SubjectiveClassificationRating Data Properties, Section IndividualProperties


### 4.1. Table of SubjectiveClassificationRating Data Properties, Section data

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 5. Table of SubjectiveClassificationRating Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Reference Values for SubjectiveClassificationRating

* Status: Authoring
* Governance: OPEN
* The table below shows all 20 values in the reference-values repository's manifest.
* Link to the full reference value manifest for &rarr; [SubjectiveClassificationRating](../../ReferenceValues/Manifests/reference-data/OPEN/SubjectiveClassificationRating.1.json).
* Link to the reference value workbook for &rarr; [SubjectiveClassificationRating.1.xlsx](../../ReferenceValues/Authoring/SubjectiveClassificationRating.1.xlsx).

|`id` with prefix `namespace:reference-data--SubjectiveClassificationRating:`|Code|Name|NameAlias|Description|Source|CommitDate|
|-----|-----|-----|-----|-----|-----|-----|
|Confidence.Confident|Confidence.Confident|Confident|-|Describes the rated degree of confidence or certainty associated with a particular attribute or property, indicating a robust belief or assurance in the outcome of the interpretation. It implies that the existing evidence or information strongly substantiates the conclusion with a high level of confidence. (Recommended general usage: confidence or certainty)|Workbook ReferenceValues/Authoring/SubjectiveClassificationRating.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|Confidence.Likely|Confidence.Likely|Likely|-|Describes the rated degree of confidence or certainty associated with a particular attribute or property, indicating strong probability or confidence in the accuracy of the interpretation. It implies that the available evidence points significantly toward the conclusion being the most probable or reasonable explanation. (Recommended general usage: confidence or certainty)|Workbook ReferenceValues/Authoring/SubjectiveClassificationRating.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|Confidence.LowConfidence|Confidence.LowConfidence|Low Confidence|-|Describes the rated degree of confidence or certainty associated with a particular attribute or property, indicating a lack of strong assurance in the accuracy of the interpretation. It implies that the conclusion may be subject to change or revision based on additional information or a more thorough analysis. (Recommended general usage: confidence or certainty)|Workbook ReferenceValues/Authoring/SubjectiveClassificationRating.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|Confidence.Possible|Confidence.Possible|Possible|-|Describes the rated degree of confidence or certainty associated with a particular attribute or property, indicating there may be other plausible interpretations, and the available information might not be sufficient to make a definitive judgment. It&#x27;s a term commonly used when there is some ambiguity or lack of conclusive evidence in a given situation (Recommended general usage: confidence or certainty)|Workbook ReferenceValues/Authoring/SubjectiveClassificationRating.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|Confidence.Probable|Confidence.Probable|Probable|-|Describes the rated degree of confidence or certainty associated with a particular attribute or property, indicating  a high likelihood or strong probability of the accuracy of the interpretation. It implies that, based on the available evidence or information, the conclusion is highly likely. It may carry  a slightly more formal or technical connotation. In some contexts, &quot;probable&quot; can imply a higher level of certainty than &quot;likely&quot; (Recommended general usage: confidence or certainty)|Workbook ReferenceValues/Authoring/SubjectiveClassificationRating.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|Confidence.Uncertain|Confidence.Uncertain|Uncertain|-|Describes the rated degree of confidence or certainty associated with a particular attribute or property, indicating there may be a lack of confidence in the accuracy of the interpretation due to factors such as incomplete information, ambiguity, or the presence of multiple plausible explanations. It&#x27;s a term used when there is a recognition of the limitations in reaching a firm and conclusive judgment (Recommended general usage: confidence or certainty)|Workbook ReferenceValues/Authoring/SubjectiveClassificationRating.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|Quality.Excellent|Quality.Excellent|Excellent|-|Refers to an attribute, property or quality assessed as being of the highest quality or degree. Denotes a state of exceptional quality, surpassing the expected standard. It implies a high level of merit, superiority, or outstanding performance (Recommended general usage: quality or desirability)|Workbook ReferenceValues/Authoring/SubjectiveClassificationRating.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|Quality.Good|Quality.Good|Good|-|Refers to an attribute, property or quality assessed as having positive qualities, quantity, or degree. It can be used to indicate a subjective judgment of positive quality or desirability (Recommended general usage: quality or desirability)|Workbook ReferenceValues/Authoring/SubjectiveClassificationRating.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|Quality.Poor|Quality.Poor|Poor|-|Refers to an attribute, property or quality assessed as being below the expected standard, or not meeting a satisfactory level. It often implies a deficiency or inadequacy. It can be used to describe a condition, performance, quality, or state that falls short of what is considered acceptable or desirable (Recommended general usage: quality or desirability)|Workbook ReferenceValues/Authoring/SubjectiveClassificationRating.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|Quality.Satisfactory|Quality.Satisfactory|Satisfactory|-|Refers to an attribute, property or quality assessed as having satisfactory qualities, quantity, or degree. It can be used to indicate a subjective judgment of satisfactory quality or desirability (Recommended general usage: quality or desirability)|Workbook ReferenceValues/Authoring/SubjectiveClassificationRating.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|Quantity.High|Quantity.High|High|-|Refers to an attribute, property or quality assessed as indicating a level that is above average or elevated. It suggests a considerable degree or a position toward the upper end of a scale. For example, high temperatures, high demand, or high performance all suggest a level that is more than usual or expected (Recommended general usage: quantity or size)|Workbook ReferenceValues/Authoring/SubjectiveClassificationRating.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|Quantity.Low|Quantity.Low|Low|-|Refers to an attribute, property or quality assessed as indicating a level that is below average or less than what is expected. It suggests a moderate degree or a position toward the lower end of a scale. For example, low temperatures, low income, or low performance all suggest a level that is less than usual or desired (Recommended general usage: quantity or size)|Workbook ReferenceValues/Authoring/SubjectiveClassificationRating.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|Quantity.Medium|Quantity.Medium|Medium|-|Refers to an attribute, property or quality assessed as being of middle size, degree, or quality; an intermediate level. It implies something that falls in the middle range on a scale. Often used to describe size, intensity, or quantity. For example, a medium-sized shirt, medium heat, or medium difficulty suggests something that is neither large nor small, intense nor mild, difficult nor easy (Recommended general usage: quantity or size)|Workbook ReferenceValues/Authoring/SubjectiveClassificationRating.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|Quantity.VeryHigh|Quantity.VeryHigh|Very High|-|Refers to an attribute, property or quality assessed as being of an extremely elevated level, indicating a strong or intense presence. It emphasizes an extreme or exceptional level of the attribute. It can be used when underscoring that something is at the top end of the scale, indicating an extraordinary level. For example, very high temperatures, very high demand, or very high performance all suggest an exceptionally elevated level (Recommended general usage: quantity or size)|Workbook ReferenceValues/Authoring/SubjectiveClassificationRating.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|Quantity.VeryLow|Quantity.VeryLow|Very Low|-|Refers to an attribute, property or quality assessed as being at an extremely low level, suggesting a minimal or almost negligible presence. It can be used when underscoring that something is at the bottom end of the scale, indicating an extreme level of deficiency. For example, very low temperatures, very low income, or very low performance all suggest an exceptionally low level (Recommended general usage: quantity or size)|Workbook ReferenceValues/Authoring/SubjectiveClassificationRating.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|Strength.Moderate|Strength.Moderate|Moderate|-|Refers to an attribute, property or quality assessed as being kept within a certain limit; representing a balanced or average level. Average in intensity, amount, quality or degree for example: We walked at a moderate pace (Recommended general usage: strength or intensity)|Workbook ReferenceValues/Authoring/SubjectiveClassificationRating.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|Strength.Strong|Strength.Strong|Strong|-|Refers to an attribute, property or quality assessed as having a significant or powerful degree of the attribute, property or quality. Indicates a high degree of strength, power, or intensity (Recommended general usage: strength or intensity)|Workbook ReferenceValues/Authoring/SubjectiveClassificationRating.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|Strength.VeryStrong|Strength.VeryStrong|Very Strong|-|Refers to an attribute, property or quality assessed as having an extremely potent or exceptionally forceful presence. It suggests an outstanding high degree of strength, power, or effectiveness (Recommended general usage: strength or intensity)|Workbook ReferenceValues/Authoring/SubjectiveClassificationRating.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|Strength.VeryWeak|Strength.VeryWeak|Very Weak|-|Refers to an attribute, property or quality assessed as being of an extremely low level of strength or intensity; it suggests a lack of strength, power, or intensity. It can be used to describe something that is notably deficient or feeble in terms of the specified quality (Recommended general usage: strength or intensity)|Workbook ReferenceValues/Authoring/SubjectiveClassificationRating.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|
|Strength.Weak|Strength.Weak|Weak|-|Refers to an attribute, property or quality assessed as being below average in strength or intensity. Indicates a lack of strength, power, or intensity. Something described as weak is typically not robust, sturdy, or forceful.  (Recommended general usage: strength or intensity)|Workbook ReferenceValues/Authoring/SubjectiveClassificationRating.1.xlsx; commit SHA 56f7c736.|2024-02-09T16:51:15+00:00|


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# SubjectiveClassificationRating.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Referred to by | [SeismicFault.2.0.0](../work-product-component/SeismicFault.2.0.0.md) | SubjectiveClassificationRatingIDs[] | many (as array) |  |
| Referred to by | [SeismicHorizon.2.0.0](../work-product-component/SeismicHorizon.2.0.0.md) | SubjectiveClassificationRatingIDs[] | many (as array) |  |
| Referred to by | [SeismicHorizon.2.1.0](../work-product-component/SeismicHorizon.2.1.0.md) | SubjectiveClassificationRatingIDs[] | many (as array) |  |
| Referred to by | [WellPressureTestInterpretation.1.0.0](../work-product-component/WellPressureTestInterpretation.1.0.0.md) | InterpretationSubjectiveClassificationRatingID | one |  |
| Referred to by | [WellPressureTestInterpretation.1.0.0](../work-product-component/WellPressureTestInterpretation.1.0.0.md) | InterpretationResults[].ReservoirDatumCalculationSubjectiveClassificationRatingID | one |  |

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# SubjectiveClassificationRating.1.0.0 Usage (Untyped References)

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Referred to by | [AbstractReferenceValueUpgrade.1.0.0](../abstract/AbstractReferenceValueUpgrade.1.0.0.md) | LookUp.AnyReferenceDataRecordID.SupersededBy | one | Untyped relationship |
| Referred to by | [AbstractReferenceValueUpgrade.2.0.0](../abstract/AbstractReferenceValueUpgrade.2.0.0.md) | LookUp.AnyReferenceDataRecordID.SupersededBy | one | Untyped relationship |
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