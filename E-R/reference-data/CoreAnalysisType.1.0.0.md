<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# CoreAnalysisType [Status: Pending]
The classification of a CoreAnalysis.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--CoreAnalysisType:1.0.0`
* Governance Authorities: OSDU
* Reference value type, governance model: OPEN
* Link to &rarr; [Proposal workbook CoreAnalysisType.1.0.0.xlsx](../../Proposals/reference-data/CoreAnalysisType.1.0.0.xlsx)
* Link to &rarr; [Authoring Schema CoreAnalysisType.1.0.0.json](../../Authoring/reference-data/CoreAnalysisType.1.0.0.json)
* Link to &rarr; [Generated Schema CoreAnalysisType.1.0.0.json](../../Generated/reference-data/CoreAnalysisType.1.0.0.json)
* Link to &rarr; [Example Record CoreAnalysisType.1.0.0.json](../../Examples/reference-data/CoreAnalysisType.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
## 1. Table of CoreAnalysisType System Properties (Version 1.0.0)
 
|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:reference-data\-\-CoreAnalysisType:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--CoreAnalysisType:635a764c-49d8-5709-a5fd-11fad5631bf7|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--CoreAnalysisType:1.0.0|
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
 

## 2. Table of CoreAnalysisType Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.0](../abstract/AbstractCommonResources.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## 3. Table of CoreAnalysisType Data Properties, Section AbstractReferenceType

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
 

## 4. Table of CoreAnalysisType Data Properties, Section IndividualProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.ParentID &rarr; [CoreAnalysisType](CoreAnalysisType.1.0.0.md)| |string|optional|Parent Core Analysis Type ID|The super-type of this CoreAnalysisType. Absent for super types.|<code>^[\w\-\.]+:reference-data\-\-CoreAnalysisType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [CoreAnalysisType](CoreAnalysisType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## 5. Table of CoreAnalysisType Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# Reference Values for CoreAnalysisType.1.0.0

* Status: Authoring
* Governance: OPEN
* The table below shows all 33 values in the reference-values repository's manifest.


|`id` with prefix `namespace:reference-data--CoreAnalysisType:`|Code|Name|Description|Source|CommitDate|AttributionPublication|NameAlias[].AliasName|ParentID|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|Biostratigraphy|Biostratigraphy|Biostratigraphy|Core analysis category Biostratigraphy.|Workbook Authoring/CoreAnalysisType.1.0.0.xlsx; commit SHA 678189c3.|2021-06-17T14:22:00+02:00|-|None|-|
|Geochemistry|Geochemistry|Geochemistry|Core analysis category Geochemistry.|Workbook Authoring/CoreAnalysisType.1.0.0.xlsx; commit SHA 678189c3.|2021-06-17T14:22:00+02:00|-|None|-|
|Geology|Geology|Geology|Core analysis category Geology.|Workbook Authoring/CoreAnalysisType.1.0.0.xlsx; commit SHA 678189c3.|2021-06-17T14:22:00+02:00|-|None|-|
|Geomechanics|Geomechanics|Geomechanics|Core analysis category Geomechanics.|Workbook Authoring/CoreAnalysisType.1.0.0.xlsx; commit SHA 678189c3.|2021-06-17T14:22:00+02:00|-|None|-|
|LPSA|LPSA|Laser Particle Size Analysis|A technique for analyzing the grain-size distribution of a core sample. A cleaned, disaggregated sample is dispersed in a carrier fluid. The grains cause diffraction of a laser beam directed through the fluid. The angle of scattering is inversely proportional to the particle size, while the intensity of scattering is proportional to the number of particles. Laser diffraction also may be referred to as laser sieve analysis.|Workbook Authoring/CoreAnalysisType.1.0.0.xlsx; commit SHA 678189c3.|2021-06-17T14:22:00+02:00|https://glossary.oilfield.slb.com/en/terms/l/laser_diffraction|LPSA|-|
|Mineralogy:CationExchangeCapacity-AmmoniumAcetate|Mineralogy:CationExchangeCapacity-AmmoniumAcetate|Cation Exchange Capacity - Ammonium Acetate|-|Workbook Authoring/CoreAnalysisType.1.0.0.xlsx; commit SHA 678189c3.|2021-06-17T14:22:00+02:00|-|None|{{NAMESPACE}}:reference-data--CoreAnalysisType:Mineralogy:|
|Mineralogy:ElementalAnalysis-EDS|Mineralogy:ElementalAnalysis-EDS|Elemental analysis - EDS|-|Workbook Authoring/CoreAnalysisType.1.0.0.xlsx; commit SHA 678189c3.|2021-06-17T14:22:00+02:00|-|None|{{NAMESPACE}}:reference-data--CoreAnalysisType:Mineralogy:|
|Mineralogy:MineralogicalAnalysis-Mineralog-FTIR|Mineralogy:MineralogicalAnalysis-Mineralog-FTIR|Mineralogical Analysis - Mineralog (FTIR)|-|Workbook Authoring/CoreAnalysisType.1.0.0.xlsx; commit SHA 678189c3.|2021-06-17T14:22:00+02:00|-|None|{{NAMESPACE}}:reference-data--CoreAnalysisType:Mineralogy:|
|Mineralogy:X-RayDiffraction-Bulk|Mineralogy:X-RayDiffraction-Bulk|X-ray diffraction - Bulk|-|Workbook Authoring/CoreAnalysisType.1.0.0.xlsx; commit SHA 678189c3.|2021-06-17T14:22:00+02:00|-|None|{{NAMESPACE}}:reference-data--CoreAnalysisType:Mineralogy:|
|Mineralogy:X-RayDiffraction-Clay|Mineralogy:X-RayDiffraction-Clay|X-ray diffraction - Clay|-|Workbook Authoring/CoreAnalysisType.1.0.0.xlsx; commit SHA 678189c3.|2021-06-17T14:22:00+02:00|-|None|{{NAMESPACE}}:reference-data--CoreAnalysisType:Mineralogy:|
|Mineralogy:X-RayDiffraction-QXRD|Mineralogy:X-RayDiffraction-QXRD|X-ray diffraction - QXRD|-|Workbook Authoring/CoreAnalysisType.1.0.0.xlsx; commit SHA 678189c3.|2021-06-17T14:22:00+02:00|-|None|{{NAMESPACE}}:reference-data--CoreAnalysisType:Mineralogy:|
|Mineralogy|Mineralogy|Mineralogy|Core analysis category Mineralogy.|Workbook Authoring/CoreAnalysisType.1.0.0.xlsx; commit SHA 678189c3.|2021-06-17T14:22:00+02:00|-|None|-|
|PVT|PVT|Pressure Volume Temperature|The measurement of pressure, volume, temperature. The term is used in fluid properties measurements.|Workbook Authoring/CoreAnalysisType.1.0.0.xlsx; commit SHA 678189c3.|2021-06-17T14:22:00+02:00|https://glossary.oilfield.slb.com/en/terms/p/pvt|None|-|
|Petrology:OrganicPetrographyAndUVFluorescence|Petrology:OrganicPetrographyAndUVFluorescence|Organic Petrography and UV Fluorescence|-|Workbook Authoring/CoreAnalysisType.1.0.0.xlsx; commit SHA 678189c3.|2021-06-17T14:22:00+02:00|-|None|{{NAMESPACE}}:reference-data--CoreAnalysisType:Petrology:|
|Petrology:RockCatalog-SEM%20image|Petrology:RockCatalog-SEM image|Rock catalog - SEM image|-|Workbook Authoring/CoreAnalysisType.1.0.0.xlsx; commit SHA 678189c3.|2021-06-17T14:22:00+02:00|-|None|{{NAMESPACE}}:reference-data--CoreAnalysisType:Petrology:|
|Petrology:RockCatalog-SEM-Image-PoreCast|Petrology:RockCatalog-SEM-Image-PoreCast|Rock catalog - SEM image - Pore cast|-|Workbook Authoring/CoreAnalysisType.1.0.0.xlsx; commit SHA 678189c3.|2021-06-17T14:22:00+02:00|-|None|{{NAMESPACE}}:reference-data--CoreAnalysisType:Petrology:|
|Petrology:RockCatalog-ThinSectionImage|Petrology:RockCatalog-ThinSectionImage|Rock catalog - Thin section image|-|Workbook Authoring/CoreAnalysisType.1.0.0.xlsx; commit SHA 678189c3.|2021-06-17T14:22:00+02:00|-|None|{{NAMESPACE}}:reference-data--CoreAnalysisType:Petrology:|
|Petrology:RockCatalog-WholeThinSectionImage|Petrology:RockCatalog-WholeThinSectionImage|Rock catalog - Whole thin section image|-|Workbook Authoring/CoreAnalysisType.1.0.0.xlsx; commit SHA 678189c3.|2021-06-17T14:22:00+02:00|-|None|{{NAMESPACE}}:reference-data--CoreAnalysisType:Petrology:|
|Petrology:SEM-Image|Petrology:SEM-Image|SEM - Image|-|Workbook Authoring/CoreAnalysisType.1.0.0.xlsx; commit SHA 678189c3.|2021-06-17T14:22:00+02:00|-|None|{{NAMESPACE}}:reference-data--CoreAnalysisType:Petrology:|
|Petrology:ThinSection-ClayCoat|Petrology:ThinSection-ClayCoat|Thin Section - Clay Coat|-|Workbook Authoring/CoreAnalysisType.1.0.0.xlsx; commit SHA 678189c3.|2021-06-17T14:22:00+02:00|-|None|{{NAMESPACE}}:reference-data--CoreAnalysisType:Petrology:|
|Petrology:ThinSection-ImageEpifluorescent|Petrology:ThinSection-ImageEpifluorescent|Thin Section - Image (epifluorescent)|-|Workbook Authoring/CoreAnalysisType.1.0.0.xlsx; commit SHA 678189c3.|2021-06-17T14:22:00+02:00|-|None|{{NAMESPACE}}:reference-data--CoreAnalysisType:Petrology:|
|Petrology:ThinSection-ImagePlaneLight|Petrology:ThinSection-ImagePlaneLight|Thin Section - Image (plane light)|-|Workbook Authoring/CoreAnalysisType.1.0.0.xlsx; commit SHA 678189c3.|2021-06-17T14:22:00+02:00|-|None|{{NAMESPACE}}:reference-data--CoreAnalysisType:Petrology:|
|Petrology:ThinSection-PetrographicAnalysis|Petrology:ThinSection-PetrographicAnalysis|Thin Section - Petrographic Analysis|-|Workbook Authoring/CoreAnalysisType.1.0.0.xlsx; commit SHA 678189c3.|2021-06-17T14:22:00+02:00|-|None|{{NAMESPACE}}:reference-data--CoreAnalysisType:Petrology:|
|Petrology:ThinSection-PetrographicGrainSize|Petrology:ThinSection-PetrographicGrainSize|Thin Section - Petrographic grain size|-|Workbook Authoring/CoreAnalysisType.1.0.0.xlsx; commit SHA 678189c3.|2021-06-17T14:22:00+02:00|-|None|{{NAMESPACE}}:reference-data--CoreAnalysisType:Petrology:|
|Petrology:ThinSection-PetrographicPointCount|Petrology:ThinSection-PetrographicPointCount|Thin Section - Petrographic point count|-|Workbook Authoring/CoreAnalysisType.1.0.0.xlsx; commit SHA 678189c3.|2021-06-17T14:22:00+02:00|-|None|{{NAMESPACE}}:reference-data--CoreAnalysisType:Petrology:|
|Petrology:WholeThinSectionImage|Petrology:WholeThinSectionImage|Whole Thin Section Image|-|Workbook Authoring/CoreAnalysisType.1.0.0.xlsx; commit SHA 678189c3.|2021-06-17T14:22:00+02:00|-|None|{{NAMESPACE}}:reference-data--CoreAnalysisType:Petrology:|
|Petrology|Petrology|Petrology|Core analysis category Petrology.|Workbook Authoring/CoreAnalysisType.1.0.0.xlsx; commit SHA 678189c3.|2021-06-17T14:22:00+02:00|-|None|-|
|Petrophysics:ElectricLog-CurveData|Petrophysics:ElectricLog-CurveData|Electric Log - Curve Data|-|Workbook Authoring/CoreAnalysisType.1.0.0.xlsx; commit SHA 678189c3.|2021-06-17T14:22:00+02:00|-|None|{{NAMESPACE}}:reference-data--CoreAnalysisType:Petrophysics:|
|Petrophysics:ElectricLog-PetrophysicalEvaluation|Petrophysics:ElectricLog-PetrophysicalEvaluation|Electric Log - Petrophysical Evaluation|-|Workbook Authoring/CoreAnalysisType.1.0.0.xlsx; commit SHA 678189c3.|2021-06-17T14:22:00+02:00|-|None|{{NAMESPACE}}:reference-data--CoreAnalysisType:Petrophysics:|
|Petrophysics|Petrophysics|Petrophysics|Core analysis category Petrophysics.|Workbook Authoring/CoreAnalysisType.1.0.0.xlsx; commit SHA 678189c3.|2021-06-17T14:22:00+02:00|-|None|-|
|RCA|RCA|Routine Core Analysis|The set of measurements normally carried out on core plugs or whole core. These generally include porosity, grain density, horizontal permeability, fluid saturation and a lithologic description. Routine core analyses often include a core gamma log and measurements of vertical permeability. Measurements are made at room temperature and at either atmospheric confining pressure, formation confining pressure, or both. Routine core analysis is distinct from special core analysis (SCAL). Recommended practices for routine core analysis are available in the API document RP40.|Workbook Authoring/CoreAnalysisType.1.0.0.xlsx; commit SHA 678189c3.|2021-06-17T14:22:00+02:00|https://glossary.oilfield.slb.com/en/terms/r/routine_core_analysis|None|-|
|SCAL|SCAL|Special Core Analysis|Special Core Analysis.|Workbook Authoring/CoreAnalysisType.1.0.0.xlsx; commit SHA 678189c3.|2021-06-17T14:22:00+02:00|https://glossary.oilfield.slb.com/en/terms/s/scal|None|-|
|Stratigraphy|Stratigraphy|Stratigraphy|Core analysis category Stratigraphy.|Workbook Authoring/CoreAnalysisType.1.0.0.xlsx; commit SHA 678189c3.|2021-06-17T14:22:00+02:00|-|None|-|


 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# CoreAnalysisType.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Referred to by | [CoreAnalysis.1.0.0](../work-product-component/CoreAnalysis.1.0.0.md) | CoreAnalysisTypeID | one |  |
| Referred to by | [CoreAnalysis.1.0.0](../work-product-component/CoreAnalysis.1.0.0.md) | CoreAnalysisTypeID | one |  |
| Referred to by | [GenericImage.1.0.0](../work-product-component/GenericImage.1.0.0.md) | AssociatedObjectID | one | Untyped relationship |
| Referred to by | [GeoReferencedImage.1.0.0](../work-product-component/GeoReferencedImage.1.0.0.md) | AssociatedObjectID | one | Untyped relationship |
| Referred to by | [PersistedCollection.1.0.0](../work-product-component/PersistedCollection.1.0.0.md) | MemberIDs[] | many (as array) | Untyped relationship |
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
 
# E-R Diagram CoreAnalysisType
 
![CoreAnalysisType.1.0.0](../_diagrams/reference-data/CoreAnalysisType.1.0.0.png)
 
 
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