<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# WellPressureDetailedTestCategory [Status: Accepted]
Indicates which detailed type of test (DST, miniDST, sampling,…) has been conducted within a well pressure test
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--WellPressureDetailedTestCategory:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M25.2, tag v0.28.2
* Governance Authorities: OSDU
* Reference value type, governance model: OPEN
* Reference value workbook [WellPressureDetailedTestCategory.1.xlsx](../../ReferenceValues/Authoring/WellPressureDetailedTestCategory.1.xlsx)
* Link to &rarr; Proposal workbook [schema-WellPressureDetailedTestCategory.1.0.0.xlsx](../../Proposals/reference-data/schema-WellPressureDetailedTestCategory.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema WellPressureDetailedTestCategory.1.0.0.json](../../Authoring/reference-data/WellPressureDetailedTestCategory.1.0.0.json)
* Link to &rarr; [Generated Schema WellPressureDetailedTestCategory.1.0.0.json](../../Generated/reference-data/WellPressureDetailedTestCategory.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource WellPressureDetailedTestCategory.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/reference-data/WellPressureDetailedTestCategory.1.0.0.json)
* Link to &rarr; [Example Record WellPressureDetailedTestCategory.1.0.0.json](../../Examples/reference-data/WellPressureDetailedTestCategory.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams WellPressureDetailedTestCategory


## Outgoing Relationships for WellPressureDetailedTestCategory

<details><summary>Expand for Outgoing reference-data Relationships for included Fragments</summary>

| Outgoing reference-data Relationships for included Fragments |
|:----:|
| ![AbstractSystemProperties](../_diagrams/FragmentRelations/AbstractSystemProperties.1.0.0.png) |
| ![AbstractCommonResources](../_diagrams/FragmentRelations/AbstractCommonResources.1.0.0.png) |
| ![AbstractReferenceType](../_diagrams/FragmentRelations/AbstractReferenceType.1.0.0.png) |

</details>

![WellPressureDetailedTestCategory](../_diagrams/reference-data/WellPressureDetailedTestCategory.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## WellPressureDetailedTestCategory Referenced by other Entities

![WellPressureDetailedTestCategory](../_diagrams/reference-data/WellPressureDetailedTestCategory.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# WellPressureDetailedTestCategory Properties

## 1. Table of WellPressureDetailedTestCategory System Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:reference-data\-\-WellPressureDetailedTestCategory:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--WellPressureDetailedTestCategory:1f4d710e-bbb2-52de-af08-f337f77fef9b|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--WellPressureDetailedTestCategory:1.0.0|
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


## 2. Table of WellPressureDetailedTestCategory Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.0](../abstract/AbstractCommonResources.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 3. Table of WellPressureDetailedTestCategory Data Properties, Section AbstractReferenceType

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


## 4. Table of WellPressureDetailedTestCategory Data Properties, Section IndividualProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 5. Table of WellPressureDetailedTestCategory Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Reference Values for WellPressureDetailedTestCategory

* Status: Authoring
* Governance: OPEN
* The table below shows all 41 values in the reference-values repository's manifest.
* Link to the full reference value manifest for &rarr; [WellPressureDetailedTestCategory](../../ReferenceValues/Manifests/reference-data/OPEN/WellPressureDetailedTestCategory.1.json).
* Link to the reference value workbook for &rarr; [WellPressureDetailedTestCategory.1.xlsx](../../ReferenceValues/Authoring/WellPressureDetailedTestCategory.1.xlsx).

|`id` with prefix `namespace:reference-data--WellPressureDetailedTestCategory:`|Code|Name|NameAlias|Description|ID|AttributionAuthority|Source|CommitDate|InactiveIndicator|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|Annular_Build_Up_Test|Annular_Build_Up_Test|Annular Build Up Test|-|-|Annular_Build_Up_Test|-|Workbook ReferenceValues/Authoring/WellPressureDetailedTestCategory.1.xlsx; commit SHA 3071b281.|2024-11-15T07:25:12+00:00|-|
|BottomHolePressure.ClosedIn|BottomHolePressure.ClosedIn|Closed In Bottom Hole Pressure|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"CIBHP"<br>&nbsp;&nbsp;}<br>]|Gradient well test where bottom hole pressure is measured with the well closed in.|BottomHolePressure.ClosedIn|-|Workbook ReferenceValues/Authoring/WellPressureDetailedTestCategory.1.xlsx; commit SHA 3071b281.|2024-11-15T07:25:12+00:00|-|
|BottomHolePressure.Flowing|BottomHolePressure.Flowing|Flowing Bottom Hole Pressure|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"FBHP"<br>&nbsp;&nbsp;}<br>]|Gradient well test were bottom hole pressure is measured while well is flowing,  in combination with production logging.|BottomHolePressure.Flowing|-|Workbook ReferenceValues/Authoring/WellPressureDetailedTestCategory.1.xlsx; commit SHA 3071b281.|2024-11-15T07:25:12+00:00|-|
|BuildUp.Flowing|BuildUp.Flowing|Flowing Build Up|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"FBU"<br>&nbsp;&nbsp;}<br>]|Flowing Build-Up|BuildUp.Flowing|-|Workbook ReferenceValues/Authoring/WellPressureDetailedTestCategory.1.xlsx; commit SHA 3071b281.|2024-11-15T07:25:12+00:00|-|
|BuildUp.LongTerm|BuildUp.LongTerm|Long Term Build Up|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"LTBU"<br>&nbsp;&nbsp;}<br>]|Long Term Build-Up|BuildUp.LongTerm|-|Workbook ReferenceValues/Authoring/WellPressureDetailedTestCategory.1.xlsx; commit SHA 3071b281.|2024-11-15T07:25:12+00:00|-|
|BuildUp.Single|BuildUp.Single|Single Build Up|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"PBU"<br>&nbsp;&nbsp;}<br>]|Pressure build-up - single rate|BuildUp.Single|-|Workbook ReferenceValues/Authoring/WellPressureDetailedTestCategory.1.xlsx; commit SHA 3071b281.|2024-11-15T07:25:12+00:00|-|
|BuildUp_Tests|BuildUp_Tests|BuildUp Tests|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"BU"<br>&nbsp;&nbsp;}<br>]|Build-up tests are used to determine the effective drainage radius of a well and obtain information about the permeability of the producing formation. The well is shut in for a period of time after it has flowed at a constant rate, and the rise of bottomhole pressure is recorded. This test can be determined whether skin or borehole damage exists.|BuildUp_Tests|-|Workbook ReferenceValues/Authoring/WellPressureDetailedTestCategory.1.xlsx; commit SHA 3071b281.|2024-11-15T07:25:12+00:00|-|
|Closed_Chamber_Test|Closed_Chamber_Test|Closed Chamber Test|-|-|Closed_Chamber_Test|-|Workbook ReferenceValues/Authoring/WellPressureDetailedTestCategory.1.xlsx; commit SHA 3071b281.|2024-11-15T07:25:12+00:00|-|
|Drawdown_Tests|Drawdown_Tests|Drawdown Tests|-|Drawdown tests evaluate the limits of a reservoir and the production and bottomhole pressure reduction of a well on the neighboring wells to determine the extent of the reservoir.|Drawdown_Tests|OSDU|Workbook ReferenceValues/Authoring/WellPressureDetailedTestCategory.1.xlsx; commit SHA 3071b281.|2024-11-15T07:25:12+00:00|-|
|DrillStem_Tests|DrillStem_Tests|DrillStem Tests|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"DST"<br>&nbsp;&nbsp;}<br>]|Drillstem Tests (DST) are tests that are conducted through the drillstem taken by means of special testing equipment attached to the drillstem to determine if fluid components in commercial quantities have been encountered in a wellbore. Although the drillstem test is a temporary well completion, it is not necessary to set casing or to remove the drilling fluid from the wellbore to conduct the test. Therefore, DST tests gather data on the potential productivity of a formation. DSTs are usually carried out as part of drilling operations to determine the economic and technical viability of a productive completion. A DST test is a test that temporarily completes a recently drilled well to the formation in order to determine the actual flow of a potential reservoir. It is used to calculate formation pressure, permeability, and the amount of formation damage. This is done because logs are indirect and can be misleading. The Society of Petroleum Engineers requires that the commercial productivity of reserves be supported by actual production or formation tests. They can be open holed or cased holed and must be done for a particular time period from 20 minutes to three days. Important measurements are initial/final hydrostatic pressure, flow pressure, and shut-in pressure. The test is recorded on a pressure-buildup curve. There are four stages: initial flow, initial shut-in, final flow, final shut-in. Flow rates are controlled by an adjustable choke. Samples are collected and sent to a separator where gas is metered and liquids gauged. If the fluid does not flow to the surface, the height of the liquid is measured in the drillstem. Back-Pressure can be applied by filling the formation with a cushion, such as water.|DrillStem_Tests|OSDU|Workbook ReferenceValues/Authoring/WellPressureDetailedTestCategory.1.xlsx; commit SHA 3071b281.|2024-11-15T07:25:12+00:00|-|
|Echo|Echo|Echo|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"ECHO"<br>&nbsp;&nbsp;}<br>]|Gradient well test of a depleted oil well whereby the depth of the static fluid level in the well is determined by acoustic echo sounding.|Echo|-|Workbook ReferenceValues/Authoring/WellPressureDetailedTestCategory.1.xlsx; commit SHA 3071b281.|2024-11-15T07:25:12+00:00|-|
|FallOff_Test|FallOff_Test|FallOff Test|-|Falloff tests are like buildup tests, but they are conducted on injection wells. The injection rate is held constant, the well is shut in, and the decrease of bottomhole pressure is recorded.|FallOff_Test|-|Workbook ReferenceValues/Authoring/WellPressureDetailedTestCategory.1.xlsx; commit SHA 3071b281.|2024-11-15T07:25:12+00:00|-|
|Flow_Test|Flow_Test|Flow Test|-|A flow measurement captured for a discrete period using a test measurement vessel or other measurement device (well test separator, wellhead MPFM, etc.) to obtain individual flow rates. During the testing period pressure, temperature, and fluid samples may be obtained so that an estimated 24-hour flow rate at standard conditions can be calculated. This theoretical volume will typically be used for hydrocarbon allocation and well surveillance purposes. Those tests can also be run as multi-point tests when the well is not shut-in, but it is flowed at many (unlimited) different rates to plot delta-p or delta-p-squared vs. rate. Tests can be run either for water, gas and oil and can be used for integrity or well performance, damage|Flow_Test|-|Workbook ReferenceValues/Authoring/WellPressureDetailedTestCategory.1.xlsx; commit SHA 3071b281.|2024-11-15T07:25:12+00:00|-|
|Formation_Test|Formation_Test|Formation Test|-|Formation tests are used to evaluate possible producing zones encountered in a well. They are used to obtain fluid flow and reservoir pressure data. They are less expensive than DSTs. They are usually performed in a mud-filled open hole, after the total-depth is reached, but before running casing, on an electrical-conducting wireline test tool. They use a rubber packer seal, probe to go into formation, pressure builds up. These tests are repeated at successive locations providing a measure of reservoir pressure versus depth. Multiple zones can be tested on a single run into the hole. Types of tools used for formation test are formation tester, repeat formation tester, formation interval tester, modular formation dynamics tester, formation multi tester, and sequential formation tester tool.|Formation_Test|-|Workbook ReferenceValues/Authoring/WellPressureDetailedTestCategory.1.xlsx; commit SHA 3071b281.|2024-11-15T07:25:12+00:00|-|
|Initial_Production_Test|Initial_Production_Test|Initial Production Test|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"IP"<br>&nbsp;&nbsp;}<br>]|Initial potential tests are used to determine the maximum rate at which fluids may be injected into or produced from a well when the well is first completed. It is also repeated periodically during the life of the well, especially after work-overs.|Initial_Production_Test|-|Workbook ReferenceValues/Authoring/WellPressureDetailedTestCategory.1.xlsx; commit SHA 3071b281.|2024-11-15T07:25:12+00:00|-|
|Injection_Log_Test|Injection_Log_Test|Injection Log Test|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"ILT"<br>&nbsp;&nbsp;}<br>]|-|Injection_Log_Test|-|Workbook ReferenceValues/Authoring/WellPressureDetailedTestCategory.1.xlsx; commit SHA 3071b281.|2024-11-15T07:25:12+00:00|-|
|Injection_Test|Injection_Test|Injection Test|-|Injection tests are like drawdown tests, but they are conducted on injection wells.|Injection_Test|-|Workbook ReferenceValues/Authoring/WellPressureDetailedTestCategory.1.xlsx; commit SHA 3071b281.|2024-11-15T07:25:12+00:00|-|
|LongTermMemoryGauge|LongTermMemoryGauge|Long Term Memory Gauge|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"LTMG"<br>&nbsp;&nbsp;}<br>]|Unqualified gradient well test using long term memory gauge.|LongTermMemoryGauge|-|Workbook ReferenceValues/Authoring/WellPressureDetailedTestCategory.1.xlsx; commit SHA 3071b281.|2024-11-15T07:25:12+00:00|-|
|MiniDST|MiniDST|MiniDST|-|-|MiniDST|-|Workbook ReferenceValues/Authoring/WellPressureDetailedTestCategory.1.xlsx; commit SHA 3071b281.|2024-11-15T07:25:12+00:00|-|
|MiniFrac|MiniFrac|MiniFrac|-|-|MiniFrac|-|Workbook ReferenceValues/Authoring/WellPressureDetailedTestCategory.1.xlsx; commit SHA 3071b281.|2024-11-15T07:25:12+00:00|-|
|Modular_Formation_Dynamics_Tests|Modular_Formation_Dynamics_Tests|Modular Formation Dynamics Tests|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"MDT"<br>&nbsp;&nbsp;}<br>]|Modular formation dynamics tests (MDT) offer multiple sampling during a single wireline run and rapid pressure measurements. MDT tests comprise a number of modules, and they can be configured to collect many different kinds of data|Modular_Formation_Dynamics_Tests|-|Workbook ReferenceValues/Authoring/WellPressureDetailedTestCategory.1.xlsx; commit SHA 3071b281.|2024-11-15T07:25:12+00:00|-|
|MultiWell_Interference_Test|MultiWell_Interference_Test|MultiWell Interference Test|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"Interference&nbsp;Test"<br>&nbsp;&nbsp;}<br>]|Interference test are like buildup/drawdown tests. You change the pressure on one well in order to see what happens to another well. They measure the pressure variation with time recorded in observation wells resulting from changes in rates in production or injection wells. In commercially viable reservoirs, it usually takes considerable time for production at one well to measurably affect the pressure at an adjacent well. Consequently, interference testing has been uncommon because of the cost and the difficulty in maintaining fixed flow rates over an extended time period. With the increasing number of permanent gauge installations, interference testing may become more common than in the past. [Oilfield Review]|MultiWell_Interference_Test|-|Workbook ReferenceValues/Authoring/WellPressureDetailedTestCategory.1.xlsx; commit SHA 3071b281.|2024-11-15T07:25:12+00:00|-|
|MultiWell_Pulse_Test|MultiWell_Pulse_Test|MultiWell Pulse Test|-|-|MultiWell_Pulse_Test|-|Workbook ReferenceValues/Authoring/WellPressureDetailedTestCategory.1.xlsx; commit SHA 3071b281.|2024-11-15T07:25:12+00:00|-|
|PermanentDownHoleGauge|PermanentDownHoleGauge|Permanent Down Hole Gauge|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"PDHG"<br>&nbsp;&nbsp;}<br>]|Transient well test with permanent downhole gauge and an electrical submersible pump.|PermanentDownHoleGauge|-|Workbook ReferenceValues/Authoring/WellPressureDetailedTestCategory.1.xlsx; commit SHA 3071b281.|2024-11-15T07:25:12+00:00|-|
|Potential%20and%20Productivity%20Test|~~Potential and Productivity Test~~|~~Potential and Productivity Test~~|~~-~~|~~Potential or productivity tests are used to determine the maximum rate at which fluids may be injected into or produced from a well. It is the first dependable indication of the likely productivity of the well. It marks the change of the well from a drilling status to a production or other kind of status. These tests may be conducted over a series of rates with the intention of extrapolating to a maximum rate, or with all surface control valves wide open to measure the maximum rate. Measures produce oil, water, gas, tubing pressure, choke size, etc. If the well is artificially lifted, the specifications of the lift equipment are included.~~|~~Potential and Productivity Test~~|~~-~~|~~Workbook ReferenceValues/Authoring/WellPressureDetailedTestCategory.1.xlsx; commit SHA 3071b281.~~|~~2024-11-15T07:25:12+00:00~~|~~True~~|
|Pressure_Transient_Tests|Pressure_Transient_Tests|Pressure Transient Tests|-|Pressure transient tests usually involve changing the rate that formation fluids enter the borehole and recording the resulting downhole pressure versus time. These tests are carried out in a well for the purpose of deriving information about the characteristics of the earth surrounding the interval being tested. During this procedure, measurements are made relating to the production or injection of fluids from or into a well for a given length of time for an established set of conditions. These measurements are made to assist in the estimation or prediction of production or injection capability. A well transient pressure test usually consists of causing sequences of rate stabilization and fluctuation in a controlled manner, including terminating flow, and monitoring the variation in pressures that result. These activities may occur in a single well or in multiple wells simultaneously. Furthermore, they are used to determine the effect that a change in pressure in one well may have on other wells in the same field.|Pressure_Transient_Tests|-|Workbook ReferenceValues/Authoring/WellPressureDetailedTestCategory.1.xlsx; commit SHA 3071b281.|2024-11-15T07:25:12+00:00|-|
|PressureGradient.Flowing|PressureGradient.Flowing|Flowing Pressure Gradient|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"FPG"<br>&nbsp;&nbsp;}<br>]|Well test where the pressure gradient in the wellbore is measured while flowing.|PressureGradient.Flowing|-|Workbook ReferenceValues/Authoring/WellPressureDetailedTestCategory.1.xlsx; commit SHA 3071b281.|2024-11-15T07:25:12+00:00|-|
|PressureGradient.Static|PressureGradient.Static|Static Pressure Gradient|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"SPG"<br>&nbsp;&nbsp;}<br>]|Gradient well test measuring pressure under static conditions.|PressureGradient.Static|-|Workbook ReferenceValues/Authoring/WellPressureDetailedTestCategory.1.xlsx; commit SHA 3071b281.|2024-11-15T07:25:12+00:00|-|
|PressureTemperateGradient.Static|PressureTemperateGradient.Static|Static Pressure Temperate Gradient|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"SPTG"<br>&nbsp;&nbsp;}<br>]|Gradient well test well test whereby  the pressure and temperature gradient is measured under static conditions.|PressureTemperateGradient.Static|-|Workbook ReferenceValues/Authoring/WellPressureDetailedTestCategory.1.xlsx; commit SHA 3071b281.|2024-11-15T07:25:12+00:00|-|
|PressureTemperatureGradient.Flowing|PressureTemperatureGradient.Flowing|Flowin Pressure Temperature Gradient|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"FPTG"<br>&nbsp;&nbsp;}<br>]|Gradient well test where pressure and temperature gradient are measured while well is flowing.|PressureTemperatureGradient.Flowing|-|Workbook ReferenceValues/Authoring/WellPressureDetailedTestCategory.1.xlsx; commit SHA 3071b281.|2024-11-15T07:25:12+00:00|-|
|PressureWhileDrilling.Flowing|PressureWhileDrilling.Flowing|Flowing Pressure While Drilling|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"FPWD"<br>&nbsp;&nbsp;}<br>]|Generic term also covering Formation Pressure While Drilling, Formation Testing While Drilling, Logging While Drilling Formation-Pressure Testing or Logging While Drilling Formation Tester|PressureWhileDrilling.Flowing|-|Workbook ReferenceValues/Authoring/WellPressureDetailedTestCategory.1.xlsx; commit SHA 3071b281.|2024-11-15T07:25:12+00:00|-|
|PressureWhileDrilling|PressureWhileDrilling|Pressure While Drilling|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"PWD"<br>&nbsp;&nbsp;}<br>]|Pressure While Drilling|PressureWhileDrilling|-|Workbook ReferenceValues/Authoring/WellPressureDetailedTestCategory.1.xlsx; commit SHA 3071b281.|2024-11-15T07:25:12+00:00|-|
|Production%20Test|~~Production Test~~|~~Production Test~~|~~-~~|~~Production tests help determine how much and how fast a well will produce. The company representative may run production tests before or after setting casing, cementing, and perforating. Each test reveals certain information about a particular well and its reservoir. Accuracy is, of course, very important, and the data form these tests form the case history of a well. Production tests measure oil production rates, water production, gas/oil ratio, oil cut, API gravity, casing and tubing pressure, choke size, and separator pressure and temperature. They are used to determine wellbore damage and reservoir pressure in the well drainage. Therefore, the tests must be run long enough to compute these values.~~|~~Production Test~~|~~-~~|~~Workbook ReferenceValues/Authoring/WellPressureDetailedTestCategory.1.xlsx; commit SHA 3071b281.~~|~~2024-11-15T07:25:12+00:00~~|~~True~~|
|Production_Log_Test|Production_Log_Test|Production Log Test|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"PLT"<br>&nbsp;&nbsp;}<br>]|-|Production_Log_Test|-|Workbook ReferenceValues/Authoring/WellPressureDetailedTestCategory.1.xlsx; commit SHA 3071b281.|2024-11-15T07:25:12+00:00|-|
|Repeat_Formation_Test|Repeat_Formation_Test|Repeat Formation Test|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"RFT"<br>&nbsp;&nbsp;}<br>]|Repeat formation tests (RFT) measure the pressures at specific depths. The tester is a tool that the crew runs into the well on a conductor line. The tool perforates one or two holes in the casing. A valve opens a testing chamber to let in fluid and records its pressure. Finally, a sample chamber opens and draws in a few gallons or liters of formation fluid to bring to the surface. This test is good for quick readings of pressures, confirming porosity and permeability data from other logs, and predicting general productivity. (Can get up to 2 samples, but many different pressure readings).|Repeat_Formation_Test|-|Workbook ReferenceValues/Authoring/WellPressureDetailedTestCategory.1.xlsx; commit SHA 3071b281.|2024-11-15T07:25:12+00:00|-|
|RepeatFormationTest.CasedHole|RepeatFormationTest.CasedHole|Cased Hole Repeat Formation Test|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"CHRFT"<br>&nbsp;&nbsp;}<br>]|Cased-hole RFT|RepeatFormationTest.CasedHole|-|Workbook ReferenceValues/Authoring/WellPressureDetailedTestCategory.1.xlsx; commit SHA 3071b281.|2024-11-15T07:25:12+00:00|-|
|Sampling|Sampling|Sampling|-|-|Sampling|-|Workbook ReferenceValues/Authoring/WellPressureDetailedTestCategory.1.xlsx; commit SHA 3071b281.|2024-11-15T07:25:12+00:00|-|
|ShutIn_Stand_Pipe_Tests|ShutIn_Stand_Pipe_Tests|ShutIn Stand Pipe Tests|-|-|ShutIn_Stand_Pipe_Tests|-|Workbook ReferenceValues/Authoring/WellPressureDetailedTestCategory.1.xlsx; commit SHA 3071b281.|2024-11-15T07:25:12+00:00|-|
|Swab_Test|Swab_Test|Swab Test|-|-|Swab_Test|-|Workbook ReferenceValues/Authoring/WellPressureDetailedTestCategory.1.xlsx; commit SHA 3071b281.|2024-11-15T07:25:12+00:00|-|
|TubingHeadPressure.ClosedIn|TubingHeadPressure.ClosedIn|Closed In Tubing Head Pressure|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"CITHP"<br>&nbsp;&nbsp;}<br>]|Gradient well test where tubing head pressure is measured with well closed in.|TubingHeadPressure.ClosedIn|-|Workbook ReferenceValues/Authoring/WellPressureDetailedTestCategory.1.xlsx; commit SHA 3071b281.|2024-11-15T07:25:12+00:00|-|
|TubingHeadPressure.Flowing|TubingHeadPressure.Flowing|Flowing Tubing Head Pressure|[<br>&nbsp;&nbsp;{<br>&nbsp;&nbsp;&nbsp;&nbsp;"AliasName":&nbsp;"FTHP"<br>&nbsp;&nbsp;}<br>]|Flowing Tubing Head Pressure|TubingHeadPressure.Flowing|-|Workbook ReferenceValues/Authoring/WellPressureDetailedTestCategory.1.xlsx; commit SHA 3071b281.|2024-11-15T07:25:12+00:00|-|


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# WellPressureDetailedTestCategory.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Referred to by | [WellPressureTestRawMeasurement.1.0.0](../work-product-component/WellPressureTestRawMeasurement.1.0.0.md) | Measurements[].DetailedTestTypeID | one |  |
| Referred to by | [WellPressureTestRawMeasurement.1.1.0](../work-product-component/WellPressureTestRawMeasurement.1.1.0.md) | Measurements[].DetailedTestTypeID | one |  |

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# WellPressureDetailedTestCategory.1.0.0 Usage (Untyped References)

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