<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# DataQualityRule [Status: Accepted]
A reference value describing a data quality rule.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--DataQualityRule:1.1.0`
* Schema status: PUBLISHED
* First deployed with milestone M25.4, tag v0.28.4
* Governance Authorities: OSDU
* Reference value type, governance model: LOCAL
* Reference value workbook [DataQualityRule.1.xlsx](../../ReferenceValues/Published/DataQualityRule.1.xlsx)
* **Migration Guide (M25.4)** [`osdu:wks:reference-data--DataQualityRule:1.0.0` &rarr; `osdu:wks:reference-data--DataQualityRule:1.1.0`](../../Guides/MigrationGuides/M25.4/reference-data--DataQualityRule.1.0.0.md)
* Link to &rarr; Proposal workbook [schema-DataQualityRule.1.1.0.xlsx](../../Proposals/reference-data/schema-DataQualityRule.1.1.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema DataQualityRule.1.1.0.json](../../Authoring/reference-data/DataQualityRule.1.1.0.json)
* Link to &rarr; [Generated Schema DataQualityRule.1.1.0.json](../../Generated/reference-data/DataQualityRule.1.1.0.json)
* Link to &rarr; [Community Schema Registration Resource DataQualityRule.1.1.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/reference-data/DataQualityRule.1.1.0.json)
* Link to &rarr; [Example Record DataQualityRule.1.1.0.json](../../Examples/reference-data/DataQualityRule.1.1.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.
* Link to worked examples in context &rarr; [Topic: Minimum Data Requirements](../../Examples/WorkedExamples/DataQuality2/MDR/README.md)
* Link to worked examples in context &rarr; [Topic: Usage of `work-product-component--DataQuality`](../../Examples/WorkedExamples/DataQuality2/README.md)

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams DataQualityRule


## Outgoing Relationships for DataQualityRule

<details><summary>Expand for Outgoing reference-data Relationships for included Fragments</summary>

| Outgoing reference-data Relationships for included Fragments |
|:----:|
| ![AbstractSystemProperties](../_diagrams/FragmentRelations/AbstractSystemProperties.1.0.0.png) |
| ![AbstractCommonResources](../_diagrams/FragmentRelations/AbstractCommonResources.1.0.1.png) |
| ![AbstractReferenceType](../_diagrams/FragmentRelations/AbstractReferenceType.1.0.0.png) |

</details>

![DataQualityRule](../_diagrams/reference-data/DataQualityRule.1.1.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## DataQualityRule Referenced by other Entities

![DataQualityRule](../_diagrams/reference-data/DataQualityRule.1.1.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# DataQualityRule Properties

## 1. Table of DataQualityRule System Properties (Version 1.1.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:reference-data\-\-DataQualityRule:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--DataQualityRule:f63017e7-6515-5b95-b6fd-046e62ab8362|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--DataQualityRule:1.1.0|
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


## 2. Table of DataQualityRule Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.1](../abstract/AbstractCommonResources.1.0.1.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 3. Table of DataQualityRule Data Properties, Section AbstractReferenceType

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


## 4. Table of DataQualityRule Data Properties, Section IndividualProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.ExternalRuleID| |string|optional|External Rule ID|Unique identifier to an external data rule, e.g. PPDM rule ID number as string.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DataRuleStatement| |string|optional|Data Rule Statement|The data rule's statement in natural language.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DataRuleRevision| |string|optional|Data Rule Revision|The data rule revision version (e.g. number) as string.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DataRuleStatus| |string|optional|Data Rule Status|Status of the business rule such as Published.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DataRuleCreatedOn| |string|optional|Data Rule Created On|Date of creation of data rule independent of OSDU.|(No pattern)|date-time|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DataRuleCreatedBy| |string|optional|Data Rule Created By|User that created the rule independent of OSDU.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DataRulePublishedOn| |string|optional|Data Rule Published On|Timestamp of the time when the data rule was published independent of OSDU.|(No pattern)|date-time|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DataRuleUpdatedOn| |string|optional|Data Rule Updated On|Timestamp of the time when the data rule was updated independent of OSDU.|(No pattern)|date-time|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.DataRuleDimensionTypeID<br> &rarr; [DataRuleDimensionType](DataRuleDimensionType.1.0.0.md)| |string|optional|Data Rule Dimension Type Identifier|Dimension of the Rule indicating the rule purpose like completeness, validity etc.|<code>^[\w\-\.]+:reference-data\-\-DataRuleDimensionType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [DataRuleDimensionType](DataRuleDimensionType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|partition_id:reference-data--DataRuleDimensionType:Completeness:|
|data.EvaluatedKind| |string|optional|Evaluated Kind|The kind of the data this ruleset applies to. Version-specific and non-version-specific kind can be defined. For example, osdu:wks:master-data--Well:1 (requiring only the major version and permits any minor and patch version); osdu:wks:master-data--Wellbore:1.0.0 (this is version-specific); osdu:wks:work-product-component--WellLog (this is unspecific accepting any version). Also note: a total wildcard would have to end with a :  like this: osdu:wks:group-type--EntityType:.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:([0-9]+)?(\.)?([0-9]+)?(\.)?([0-9]+)?$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:group-type--EntityType:2|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 5. Table of DataQualityRule Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Reference Values for DataQualityRule

* Status: Published
* Governance: LOCAL
* The table below shows all 34 values in the reference-values repository's manifest.
* Link to the full reference value manifest for &rarr; [DataQualityRule](../../ReferenceValues/Manifests/reference-data/LOCAL/DataQualityRule.1.json).
* Link to the reference value workbook for &rarr; [DataQualityRule.1.xlsx](../../ReferenceValues/Published/DataQualityRule.1.xlsx).

|`id` with prefix `namespace:reference-data--DataQualityRule:`|Code|Name|NameAlias|Description|AttributionAuthority|DataRuleCreatedBy|DataRuleDimensionTypeID|DataRuleRevision|DataRuleStatement|DataRuleStatus|Source|CommitDate|AttributionPublication|ExternalRuleID|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|OperatorNamespace.MDR.SeismicBinGrid.P6BinGridOriginI|OperatorNamespace.MDR.SeismicBinGrid.P6BinGridOriginI|P6BinGridOriginI|-|P6BinGridOriginI must be populated and  must not be absent or null.|XOM|-|DataRuleDimensionType:Completeness:|-|P6BinGridOriginI != null|-|Workbook ReferenceValues/Published/DataQualityRule.1.xlsx; commit SHA 0a3f4e2c.|2024-03-26T08:10:58+00:00|Example via Slack Proposal|-|
|OperatorNamespace.MDR.SeismicBinGrid.P6BinGridOriginJ|OperatorNamespace.MDR.SeismicBinGrid.P6BinGridOriginJ|P6BinGridOriginJ|-|P6BinGridOriginJ must be populated and  must not be absent or null.|XOM|-|DataRuleDimensionType:Completeness:|-|P6BinGridOriginJ != null|-|Workbook ReferenceValues/Published/DataQualityRule.1.xlsx; commit SHA 0a3f4e2c.|2024-03-26T08:10:58+00:00|Example via Slack Proposal|-|
|PPDM.BinGridRotationRange|PPDM.BinGridRotationRange|A seismic bin grid angle of rotation is less than 360 degrees.|-|The bin grid orientation can be related to the map grid North by the clockwise rotation of the J axis.|PPDM|-|DataRuleDimensionType:Conformance:|-|SeismicBinGrid.P6MapGridBearingOfBinGridJAxis &gt;=0 and SeismicBinGrid.P6MapGridBearingOfBinGridJAxis &lt; 360|Preliminary|Workbook ReferenceValues/Published/DataQualityRule.1.xlsx; commit SHA 0a3f4e2c.|2024-03-26T08:10:58+00:00|PPDM Rules Library|3052|
|PPDM.FacilityGeoPoliticalContextDefined|PPDM.FacilityGeoPoliticalContextDefined|The geopolitical context for a facility must not be null.|-|The name or code for administrative (country), licensing, surveying, or operating area must be populated for any facility.|PPDM|-|DataRuleDimensionType:Conformance:|-|GeoPoliticalContext must not be NULL.|Preliminary|Workbook ReferenceValues/Published/DataQualityRule.1.xlsx; commit SHA 0a3f4e2c.|2024-03-26T08:10:58+00:00|PPDM Rules Library|60|
|PPDM.SeismicAcquisitionClientCompanyDefined|PPDM.SeismicAcquisitionClientCompanyDefined|The seismic survey client company should not be null|-|The company that contracted for the seismic survey is valuable information|PPDM|-|DataRuleDimensionType:Conformance:|-|SeismicAcquisitionProject.Operator is not null|Preliminary|Workbook ReferenceValues/Published/DataQualityRule.1.xlsx; commit SHA 0a3f4e2c.|2024-03-26T08:10:58+00:00|PPDM Rules Library|28|
|PPDM.SeismicAcquisitionDatesConsistent|PPDM.SeismicAcquisitionDatesConsistent|Seismic acquisition start date is less than completed date|-|As in all date pairs, the start date is less than the end date|PPDM|-|DataRuleDimensionType:Conformance:|-|SeismicAcquisitionProject.ProjectBeginDate &lt; SeismicAcquisitionProject.ProjectEndDate|Preliminary|Workbook ReferenceValues/Published/DataQualityRule.1.xlsx; commit SHA 0a3f4e2c.|2024-03-26T08:10:58+00:00|PPDM Rules Library|904|
|PPDM.SeismicAcquisitionSurveyingCompanyDefined|PPDM.SeismicAcquisitionSurveyingCompanyDefined|The name of the company that conducted a seismic survey should not be null|-|The company that acquired the seismic data in the field is valuable information|PPDM|-|DataRuleDimensionType:Conformance:|-|SeismicAcquisitionProject.Contractors.ContractorOrganisationID is not null and SeismicAcquisitionProject.ContractorsContractorTypeID = Recording|Preliminary|Workbook ReferenceValues/Published/DataQualityRule.1.xlsx; commit SHA 0a3f4e2c.|2024-03-26T08:10:58+00:00|PPDM Rules Library|27|
|PPDM.SeismicActivityEndTimeTimeZoneDefined|PPDM.SeismicActivityEndTimeTimeZoneDefined|The end time of a seismic activity must have the time zone.|-|Clock time can be wrong or uncertain without the time zone.|PPDM|-|DataRuleDimensionType:Conformance:|-|if match (SeismicProcessingProject.ProjectEndDate, &quot;T&quot;) then match( SeismicProcessingProject.ProjectEndDate, &quot;T*[Z-]&quot; )|Preliminary|Workbook ReferenceValues/Published/DataQualityRule.1.xlsx; commit SHA 0a3f4e2c.|2024-03-26T08:10:58+00:00|PPDM Rules Library|2421|
|PPDM.SeismicBinGridCornerPointsDefined|PPDM.SeismicBinGridCornerPointsDefined|In defining a seismic bin grid each corner must have a latitude and a longitude|-|As a minimum set of spatial information about a geographic area, the key locations should be reported. A rectangular bin grid can be defined by 3 corners. The details of the shape and extent may be stored elsewhere.|PPDM|-|DataRuleDimensionType:Conformance:|-|Count( SeismicBinGrid.ABCDBinGridSpatialLocation.Coordinates ) = 4|Preliminary|Workbook ReferenceValues/Published/DataQualityRule.1.xlsx; commit SHA 0a3f4e2c.|2024-03-26T08:10:58+00:00|PPDM Rules Library|2357|
|PPDM.SeismicBinGridMinInlineLessThanMaxInline|PPDM.SeismicBinGridMinInlineLessThanMaxInline|The inline minimum number for a seismic bin grid is less than the inline maximum number|-|For any value tracked, the minimum should be less than the average which is less than the maximum|PPDM|-|DataRuleDimensionType:Conformance:|-|SeismicBinGrid.ABCDBinGridLocalCoordinates.Coordinates.X[0] = SeismicBinGrid.ABCDBinGridLocalCoordinates.Coordinates.X[1] and SeismicBinGrid.ABCDBinGridLocalCoordinates.Coordinates.X[1] &lt; SeismicBinGrid.ABCDBinGridLocalCoordinates.Coordinates.X[2] and SeismicBinGrid.ABCDBinGridLocalCoordinates.Coordinates.X[2] = SeismicBinGrid.ABCDBinGridLocalCoordinates.Coordinates.X[3] and SeismicBinGrid.ABCDBinGridLocalCoordinates.Coordinates.Y[0] &lt; SeismicBinGrid.ABCDBinGridLocalCoordinates.Coordinates.X[1] and SeismicBinGrid.ABCDBinGridLocalCoordinates.Coordinates.Y[1] &gt; SeismicBinGrid.ABCDBinGridLocalCoordinates.Coordinates.X[2] and SeismicBinGrid.ABCDBinGridLocalCoordinates.Coordinates.Y[0] &lt; SeismicBinGrid.ABCDBinGridLocalCoordinates.Coordinates.X[1] and SeismicBinGrid.ABCDBinGridLocalCoordinates.Coordinates.Y[2] &lt; SeismicBinGrid.ABCDBinGridLocalCoordinates.Coordinates.X[3]|Preliminary|Workbook ReferenceValues/Published/DataQualityRule.1.xlsx; commit SHA 0a3f4e2c.|2024-03-26T08:10:58+00:00|PPDM Rules Library|2618|
|PPDM.SeismicReferenceElevationDefined|PPDM.SeismicReferenceElevationDefined|For a group of seismic points, the datum to which the elevations or depths have been referenced should be recorded.|-|Seismic point groups should have the reference datum specified.|PPDM|-|DataRuleDimensionType:Conformance:|-|if SeismicTraceData.VerticalDatumOffset is not null then SeismicTraceData.VerticalMeasurementTypeID is not null|Preliminary|Workbook ReferenceValues/Published/DataQualityRule.1.xlsx; commit SHA 0a3f4e2c.|2024-03-26T08:10:58+00:00|PPDM Rules Library|1852|
|PPDM.WellBasinDefined|PPDM.WellBasinDefined|The basin name or code for a well should not be null.|-|The name or code for a geologic basin is useful information for any well|PPDM|-|DataRuleDimensionType:Conformance:|-|For a well facility the name or code for AbstractGeoBasinContext must not be null|Preliminary|Workbook ReferenceValues/Published/DataQualityRule.1.xlsx; commit SHA 0a3f4e2c.|2024-03-26T08:10:58+00:00|PPDM Rules Library|92|
|PPDM.WellboreProfileTypeDefined|PPDM.WellboreProfileTypeDefined|Well profile type should not be null. Remark: with enum = INFORMATION|-|The well profile described the general construction of a well or wellbore, e.g. vertical, deviated, horizontal|PPDM|-|DataRuleDimensionType:Conformance:|-|For a wellbore TrajectoryType must not be null for drilled wellbores|Preliminary|Workbook ReferenceValues/Published/DataQualityRule.1.xlsx; commit SHA 0a3f4e2c.|2024-03-26T08:10:58+00:00|PPDM Rules Library|127|
|PPDM.WellCompleted-CompletionDateDefined|PPDM.WellCompleted-CompletionDateDefined|If a well has a status of completed, the completion date must not be null|-|A completion date is necessary information for any completed well|PPDM|-|DataRuleDimensionType:Conformance:|-|If WELLBORE.FacilityState indicates production then FacilityEventType.LAST_COMPLETION must be not be null|Preliminary|Workbook ReferenceValues/Published/DataQualityRule.1.xlsx; commit SHA 0a3f4e2c.|2024-03-26T08:10:58+00:00|PPDM Rules Library|53|
|PPDM.WellFinalDrillDateLaterThan1900|PPDM.WellFinalDrillDateLaterThan1900|Well final drill date should be greater than 1900|-|A date that is too old is an indicator of bad data. The date should be adjusted to the locality of interest|PPDM|-|DataRuleDimensionType:Conformance:|-|For a well FacilityEventType TD Reached must be later than 1900|Preliminary|Workbook ReferenceValues/Published/DataQualityRule.1.xlsx; commit SHA 0a3f4e2c.|2024-03-26T08:10:58+00:00|PPDM Rules Library|183|
|PPDM.WellGroundLevelIsReasonable|PPDM.WellGroundLevelIsReasonable|Ground elevation should be less than 2000 m. Remark: Make it a bigger number, to be on the safe side|-|The elevation must be reasonable for the well&#x27;s geographic locality|PPDM|-|DataRuleDimensionType:Conformance:|-|VerticalMeasurement for a wellbore must be less than 2000 meters when VerticalMeasurementType is Ground Level|Preliminary|Workbook ReferenceValues/Published/DataQualityRule.1.xlsx; commit SHA 0a3f4e2c.|2024-03-26T08:10:58+00:00|PPDM Rules Library|100|
|PPDM.WellGroundLevelLessThanKellyBushing|PPDM.WellGroundLevelLessThanKellyBushing|The ground elevation must be less than the kelly bushing elevation (KB).|-|The kelly bushing (KB) is a part of the drilling rig and therefore is always above the ground surface.|PPDM|-|DataRuleDimensionType:Conformance:|-|VerticalMeasurementType Ground Level must be less than VerticalMeasurementType Kelly Bushing|Preliminary|Workbook ReferenceValues/Published/DataQualityRule.1.xlsx; commit SHA 0a3f4e2c.|2024-03-26T08:10:58+00:00|PPDM Rules Library|95|
|PPDM.WellLocationTypeDefined|PPDM.WellLocationTypeDefined|Well location type should not be null. Remark: with enum = INFORMATION|-|A location associated with a well could be any point in 3D space, on the surface or in the subsurface. The geographic coordinates or other survey information for a well should be explicitly connected to a type of location e.g. well origin, subsea slot.|PPDM|-|DataRuleDimensionType:Conformance:|-|For a well AbstractSpatialLocation must be populated|Preliminary|Workbook ReferenceValues/Published/DataQualityRule.1.xlsx; commit SHA 0a3f4e2c.|2024-03-26T08:10:58+00:00|PPDM Rules Library|117|
|PPDM.WellNameIsDefined|PPDM.WellNameIsDefined|Well name should not be null|-|Most wells are labelled with a name even if they also have other identifiers|PPDM|-|DataRuleDimensionType:Conformance:|-|FacilityName must not be null|Preliminary|Workbook ReferenceValues/Published/DataQualityRule.1.xlsx; commit SHA 0a3f4e2c.|2024-03-26T08:10:58+00:00|PPDM Rules Library|188|
|PPDM.WellOffshoreRelativeDrillFloorElevationIsReasonable|PPDM.WellOffshoreRelativeDrillFloorElevationIsReasonable|The drilling floor elevation for an offshore well should be between 1 and 40 m.|-|The drilling floor elevation for an offshore well should be between 1 and 40 m.|PPDM|-|DataRuleDimensionType:Conformance:|-|VerticalMeasurement for a wellbore must be between  1 meter and 40 meters if OperatingEnvironment indicates offshore and VerticalMeasurementType is Derrick Floor, Kelly Bushing, or Rotary Table|Preliminary|Workbook ReferenceValues/Published/DataQualityRule.1.xlsx; commit SHA 0a3f4e2c.|2024-03-26T08:10:58+00:00|PPDM Rules Library|76|
|PPDM.WellProducing-ProductionDateDefined|PPDM.WellProducing-ProductionDateDefined|If the well status indicates production, the on-production date must not be null|-|If a well or wellbore has reported production, there must be a date for the start of this production|PPDM|-|DataRuleDimensionType:Conformance:|-|If WELLBORE.FacilityState indicates production then FacilityEventType.ON_PRODUCTION must be not be null|Preliminary|Workbook ReferenceValues/Published/DataQualityRule.1.xlsx; commit SHA 0a3f4e2c.|2024-03-26T08:10:58+00:00|PPDM Rules Library|5|
|PPDM.WellRigReleaseDateYoungerThanSpudDate|PPDM.WellRigReleaseDateYoungerThanSpudDate|Spud date must be less than rig release date.|-|The rule checks for the logical sequence of dates. The drilling rig cannot be released until after drilling has started (spud.)|PPDM|-|DataRuleDimensionType:Conformance:|-|For a well FacilityEventType Spud must be less than FacilityEventType Rig Release|Preliminary|Workbook ReferenceValues/Published/DataQualityRule.1.xlsx; commit SHA 0a3f4e2c.|2024-03-26T08:10:58+00:00|PPDM Rules Library|151|
|PPDM.WellSpudDateIsReasonable|PPDM.WellSpudDateIsReasonable|Spud date must be less than current date|-|The start of drilling (spud) is always a past event, unless predicted at the planning stage|PPDM|-|DataRuleDimensionType:Conformance:|-|For a well FacilityEventType Spud must not be later than current date|Preliminary|Workbook ReferenceValues/Published/DataQualityRule.1.xlsx; commit SHA 0a3f4e2c.|2024-03-26T08:10:58+00:00|PPDM Rules Library|146|
|PPDM.WellSpudDateLaterThan1900|PPDM.WellSpudDateLaterThan1900|The well spud date should be later than year 1900.|-|This is a simple test for to check for an obvious error in date format or range. It is a range validity rule. A date before 1859 is probably a data entry error or a date format error. The rule can be adapted to a specific region where the date of the earliest well is known, e.g. Ohio 1859, Norway 1966.|PPDM|-|DataRuleDimensionType:Conformance:|-|For a well FacilityEventType any date must not be before year 1900 and not later than year 2100|Preliminary|Workbook ReferenceValues/Published/DataQualityRule.1.xlsx; commit SHA 0a3f4e2c.|2024-03-26T08:10:58+00:00|PPDM Rules Library|145|
|PPDM.WellTotalDepthIsReasonable|PPDM.WellTotalDepthIsReasonable|Total Depth must be a positive number greater than zero and less than 50,000 feet or 15240 meters.|-|Ensure that well total depth is not a negative number and falls within generally agreed upon maximum depth based on technology|PPDM|-|DataRuleDimensionType:Conformance:|-|VerticalMeasurement for a wellbore must be less than 50,000 feet or 15240 meters when VerticalMeasurementType is Total Depth|Preliminary|Workbook ReferenceValues/Published/DataQualityRule.1.xlsx; commit SHA 0a3f4e2c.|2024-03-26T08:10:58+00:00|PPDM Rules Library|66|
|VendorNamespace.ConformanceHI|VendorNamespace.ConformanceHI|Conformance rule for HydrogenIndex|-|TOC Pyrolysis analysis Hydrogen Index value should not be negative|CGG|RG|DataRuleDimensionType:Conformance:|0.0.0|HydrogenIndex should not be negative|Active|Workbook ReferenceValues/Published/DataQualityRule.1.xlsx; commit SHA 0a3f4e2c.|2024-03-26T08:10:58+00:00|-|-|
|VendorNamespace.ConformanceOI|VendorNamespace.ConformanceOI|Conformance rule for OxygenIndex|-|TOC Pyrolysis analysis Oxygen Index value should not be outside allowed range|CGG|RG|DataRuleDimensionType:Conformance:|0.0.0|OxygenIndex should not be outside allowed range|Active|Workbook ReferenceValues/Published/DataQualityRule.1.xlsx; commit SHA 0a3f4e2c.|2024-03-26T08:10:58+00:00|-|-|
|VendorNamespace.ConformancePI|VendorNamespace.ConformancePI|Conformance rule for ProductionIndex|-|TOC Pyrolysis analysis Production Index value should not be outside allowed range|CGG|RG|DataRuleDimensionType:Conformance:|0.0.0|ProductionIndex should not be outside allowed range|Active|Workbook ReferenceValues/Published/DataQualityRule.1.xlsx; commit SHA 0a3f4e2c.|2024-03-26T08:10:58+00:00|-|-|
|VendorNamespace.ConformanceS1|VendorNamespace.ConformanceS1|Conformance of S1|-|TOC Pyrolysis analysis S1 value should not be negative|CGG|RG|DataRuleDimensionType:Conformance:|0.0.0|S1 is not less than zero|Active|Workbook ReferenceValues/Published/DataQualityRule.1.xlsx; commit SHA 0a3f4e2c.|2024-03-26T08:10:58+00:00|-|-|
|VendorNamespace.ConformanceS2|VendorNamespace.ConformanceS2|Conformance of S2|-|TOC Pyrolysis analysis S2 value should not be negative|CGG|RG|DataRuleDimensionType:Conformance:|0.0.0|S2 is not less than zero|Active|Workbook ReferenceValues/Published/DataQualityRule.1.xlsx; commit SHA 0a3f4e2c.|2024-03-26T08:10:58+00:00|-|-|
|VendorNamespace.ConformanceS3|VendorNamespace.ConformanceS3|Conformance of S3|-|TOC Pyrolysis analysis S3 value should not be negative|CGG|RG|DataRuleDimensionType:Conformance:|0.0.0|S3 is not less than zero|Active|Workbook ReferenceValues/Published/DataQualityRule.1.xlsx; commit SHA 0a3f4e2c.|2024-03-26T08:10:58+00:00|-|-|
|VendorNamespace.ConformanceTMax|VendorNamespace.ConformanceTMax|Conformance of Maximum Temperature|-|TOC Pyrolysis analysis maximum temperature value should not be outside allowed range|CGG|RG|DataRuleDimensionType:Conformance:|0.0.0|Maximum Temperature is between 395 and 520|Active|Workbook ReferenceValues/Published/DataQualityRule.1.xlsx; commit SHA 0a3f4e2c.|2024-03-26T08:10:58+00:00|-|-|
|VendorNamespace.ConformanceTOC|VendorNamespace.ConformanceTOC|Conformance of TOC|-|TOC Pyrolysis analysis TOC value should not be outside allowed range|CGG|RG|DataRuleDimensionType:Conformance:|0.0.0|TOC is between 0 and 100|Active|Workbook ReferenceValues/Published/DataQualityRule.1.xlsx; commit SHA 0a3f4e2c.|2024-03-26T08:10:58+00:00|-|-|
|VendorNamespace.ConsistencySourcePotential|VendorNamespace.ConsistencySourcePotential|Consistency rule for SourcePotential|-|TOC Pyrolysis analysis TOC and source potential S2 values combination should be consistent|CGG|RG|DataRuleDimensionType:Consistency:|0.0.0|TOC and source potential S2 values combination should be consistent|Active|Workbook ReferenceValues/Published/DataQualityRule.1.xlsx; commit SHA 0a3f4e2c.|2024-03-26T08:10:58+00:00|-|-|


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# DataQualityRule.1.1.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Referred to by | [DataQuality.2.0.0](../work-product-component/DataQuality.2.0.0.md) | DataRules[].DataQualityRuleID | one |  |
| Referred to by | [DataQualityRuleSet.1.0.0](DataQualityRuleSet.1.0.0.md) | DataRules[].DataRuleID | one |  |
| Referred to by | [DataQualityRuleSet.1.0.1](DataQualityRuleSet.1.0.1.md) | DataRules[].DataRuleID | one |  |

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# DataQualityRule.1.1.0 Usage (Untyped References)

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
_**Copyright 2025, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._