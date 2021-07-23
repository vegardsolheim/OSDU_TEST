<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# UnitQuantity 
A single unit quantity class representing a superclass of mutually comparable quantity kinds. The class may or may not represent a recognized quantity kind (i.e., it may logically be abstract).  Quantities of the same class will have the same quantity dimension.  However, quantities of the same dimension are not necessarily of the same class. The term "unit quantity class" is intended to have the same general  meaning as the term "kind of quantity" as defined by the  "International vocabulary of meteorology - Basic and general concepts and associated terms (VIM)" (JCGM 200:2008) https://www.bipm.org/utils/common/documents/jcgm/JCGM_200_2012.pdf.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--UnitQuantity:1.0.0`
* Governance Authorities: Energistics
* Reference value type, governance model: OPEN
* Link to &rarr; [Authoring Schema UnitQuantity.1.0.0.json](../../Authoring/reference-data/UnitQuantity.1.0.0.json)
* Link to &rarr; [Generated Schema UnitQuantity.1.0.0.json](../../Generated/reference-data/UnitQuantity.1.0.0.json)
* Link to &rarr; [Example Record UnitQuantity.1.0.0.json](../../Examples/reference-data/UnitQuantity.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.
* Link to worked examples in context &rarr; [Topic: Frame Of Reference](../../Examples/WorkedExamples/FrameOfReference/README.md)
* Link to worked examples in context &rarr; [Topic: Consistent Application Context using UnitOfMeasureConfiguration](../../Examples/WorkedExamples/UnitOfMeasureConfiguration/README.md)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
## Table of UnitQuantity System Properties (Version 1.0.0)
 
|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:reference-data\-\-UnitQuantity:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--UnitQuantity:e3041c70-0c51-59a3-a953-7bfaeac3dff4|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--UnitQuantity:1.0.0|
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
 

## Table of UnitQuantity Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.0](../abstract/AbstractCommonResources.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## Table of UnitQuantity Data Properties, Section AbstractReferenceType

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
 

## Table of UnitQuantity Data Properties, Section IndividualProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.UnitDimension| |string|optional|UnitDimension|The UnitQuantity dimensionality using the symbols for dimension as defined in https://www.bipm.org/utils/common/documents/jcgm/JCGM_200_2012.pdf, i.e. L for length, M for mass, T for time, I for electric current, N for amount of substance, J for luminous intensity; except Θ for thermodynamic temperature, which is replaced by the symbol K, the additional symbol D for temperature difference and the additional symbol 0 for no dimension.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|K|
|data.BaseForConversion| |string|optional|Base Unit|The base unit for unit conversion. The symbol of the unit which is used for conversion for of all members of this class. The corresponding baseForConversion must be a member of this class. To convert from one member to another member, you logically convert from the source member to the base and then convert from the base to the target member.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|K|
|data.MemberUnits[]| |string|optional|Member Units|Specifies the symbol of a unit of which is a member of this class. Membership indicates that a value of that class can be converted to any other member unit of that class without loss of semantics. This because the conversion formula represents a unitless factor of one.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|["K", "degC", "degF", "degR"]|
|data.ParentUnitQuantity| |string|optional|Parent Unit Quantity|Optional parent unit quantity code in case a specialized unit quantity is needed. This is typically used to assign display units to particular measurements like cylinder diameter (small) versus geographic distance (large). I this case the persistable reference string will contain the full ancestry, e.g. "L.length.CylinderDiameter".|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|CylinderDiameter|
|data.PersistableReference| |string|optional|Persistable Reference|The self-contained, stringified JSON reference for the unit. This value can be attached to data values and data records and carry the unit quantity reference independent of a UnitQuantity instance.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|{"ancestry":"K.thermodynamic temperature","type":"UM"}|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## Table of UnitQuantity Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# Reference Values for UnitQuantity.1.0.0


Status: Published


|Name|ID|InactiveIndicator|Code|AttributionAuthority|AttributionPublication|AttributionRevision|BaseForConversion|MemberUnits[]|ParentUnitQuantity|PersistableReference|UnitDimension|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|angle per length|A/L|False|A/L|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|rad/m|-|A/L|{&quot;ancestry&quot;:&quot;A/L&quot;,&quot;type&quot;:&quot;UM&quot;}|A/L|
|angle per length|angle per length|False|angle per length|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|rad/m|0.01 dega/ft, 1/30 dega/ft, 1/30 dega/m, dega/ft, dega/m, rad/ft, rad/m, rev/ft, rev/m|A/L|{&quot;ancestry&quot;:&quot;A/L.angle per length&quot;,&quot;type&quot;:&quot;UM&quot;}|A/L|
|angle per volume|A/L3|False|A/L3|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|rad/m3|-|A/L3|{&quot;ancestry&quot;:&quot;A/L3&quot;,&quot;type&quot;:&quot;UM&quot;}|A/L3|
|angle per volume|angle per volume|False|angle per volume|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|rad/m3|rad/ft3, rad/m3|A/L3|{&quot;ancestry&quot;:&quot;A/L3.angle per volume&quot;,&quot;type&quot;:&quot;UM&quot;}|A/L3|
|angular acceleration|A/T2|False|A/T2|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|rad/s2|-|A/T2|{&quot;ancestry&quot;:&quot;A/T2&quot;,&quot;type&quot;:&quot;UM&quot;}|A/T2|
|angular acceleration|angular acceleration|False|angular acceleration|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|rad/s2|rad/s2, rpm/s|A/T2|{&quot;ancestry&quot;:&quot;A/T2.angular acceleration&quot;,&quot;type&quot;:&quot;UM&quot;}|A/T2|
|angular velocity|A/T|False|A/T|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|rad/s|-|A/T|{&quot;ancestry&quot;:&quot;A/T&quot;,&quot;type&quot;:&quot;UM&quot;}|A/T|
|angular velocity|angular velocity|False|angular velocity|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|rad/s|dega/h, dega/min, dega/s, rad/s, rev/s, rpm|A/T|{&quot;ancestry&quot;:&quot;A/T.angular velocity&quot;,&quot;type&quot;:&quot;UM&quot;}|A/T|
|area per amount of substance|L2/N|False|L2/N|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|m2/mol|-|L2/N|{&quot;ancestry&quot;:&quot;L2/N&quot;,&quot;type&quot;:&quot;UM&quot;}|L2/N|
|area per mass|L2/M|False|L2/M|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|m2/kg|-|L2/M|{&quot;ancestry&quot;:&quot;L2/M&quot;,&quot;type&quot;:&quot;UM&quot;}|L2/M|
|area per mass|area per mass|False|area per mass|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|m2/kg|cm2/g, ft2/lbm, m2/g, m2/kg|L2/M|{&quot;ancestry&quot;:&quot;L2/M.area per mass&quot;,&quot;type&quot;:&quot;UM&quot;}|L2/M|
|area|L2|False|L2|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|m2|-|L2|{&quot;ancestry&quot;:&quot;L2&quot;,&quot;type&quot;:&quot;UM&quot;}|L2|
|area|area|False|area|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|m2|acre, b, cm2, ft2, ha, in2, km2, m2, mi2, mi[US]2, mm2, section, um2, yd2|L2|{&quot;ancestry&quot;:&quot;L2.area&quot;,&quot;type&quot;:&quot;UM&quot;}|L2|
|capacitance|I2T4/L2M|False|I2T4/L2M|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|F|-|I2T4/L2M|{&quot;ancestry&quot;:&quot;I2T4/L2M&quot;,&quot;type&quot;:&quot;UM&quot;}|I2T4/L2M|
|capacitance|capacitance|False|capacitance|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|F|EF, F, GF, MF, TF, cF, dF, fF, kF, mF, nF, pF, uF|I2T4/L2M|{&quot;ancestry&quot;:&quot;I2T4/L2M.capacitance&quot;,&quot;type&quot;:&quot;UM&quot;}|I2T4/L2M|
|dimensionless|1|False|1|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|Euc|-|1|{&quot;ancestry&quot;:&quot;1&quot;,&quot;type&quot;:&quot;UM&quot;}|1|
|dimensionless|dimensionless|False|dimensionless|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|Euc|%, EEuc, Euc, GEuc, MEuc, TEuc, cEuc, dEuc, fEuc, kEuc, mEuc, nEuc, pEuc, ppk, ppm, uEuc|1|{&quot;ancestry&quot;:&quot;1.dimensionless&quot;,&quot;type&quot;:&quot;UM&quot;}|1|
|dipole moment|ILT|False|ILT|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|C.m|-|ILT|{&quot;ancestry&quot;:&quot;ILT&quot;,&quot;type&quot;:&quot;UM&quot;}|ILT|
|dipole moment|dipole moment|False|dipole moment|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|C.m|C.m|ILT|{&quot;ancestry&quot;:&quot;ILT.dipole moment&quot;,&quot;type&quot;:&quot;UM&quot;}|ILT|
|electric charge per area|IT/L2|False|IT/L2|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|C/m2|-|IT/L2|{&quot;ancestry&quot;:&quot;IT/L2&quot;,&quot;type&quot;:&quot;UM&quot;}|IT/L2|
|electric charge per area|electric charge per area|False|electric charge per area|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|C/m2|C/cm2, C/m2, C/mm2, mC/m2|IT/L2|{&quot;ancestry&quot;:&quot;IT/L2.electric charge per area&quot;,&quot;type&quot;:&quot;UM&quot;}|IT/L2|
|electric charge per mass|IT/M|False|IT/M|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|C/kg|-|IT/M|{&quot;ancestry&quot;:&quot;IT/M&quot;,&quot;type&quot;:&quot;UM&quot;}|IT/M|
|electric charge per mass|electric charge per mass|False|electric charge per mass|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|C/kg|A.s/kg, C/g, C/kg|IT/M|{&quot;ancestry&quot;:&quot;IT/M.electric charge per mass&quot;,&quot;type&quot;:&quot;UM&quot;}|IT/M|
|electric charge per volume|IT/L3|False|IT/L3|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|C/m3|-|IT/L3|{&quot;ancestry&quot;:&quot;IT/L3&quot;,&quot;type&quot;:&quot;UM&quot;}|IT/L3|
|electric charge per volume|electric charge per volume|False|electric charge per volume|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|C/m3|A.s/m3, C/cm3, C/m3, C/mm3|IT/L3|{&quot;ancestry&quot;:&quot;IT/L3.electric charge per volume&quot;,&quot;type&quot;:&quot;UM&quot;}|IT/L3|
|electric charge|IT|False|IT|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|C|-|IT|{&quot;ancestry&quot;:&quot;IT&quot;,&quot;type&quot;:&quot;UM&quot;}|IT|
|electric charge|electric charge|False|electric charge|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|C|A.h, A.s, C, EC, GC, MC, TC, cC, dC, fC, kC, mC, nC, pC, uC|IT|{&quot;ancestry&quot;:&quot;IT.electric charge&quot;,&quot;type&quot;:&quot;UM&quot;}|IT|
|electric conductance|I2T3/L2M|False|I2T3/L2M|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|S|-|I2T3/L2M|{&quot;ancestry&quot;:&quot;I2T3/L2M&quot;,&quot;type&quot;:&quot;UM&quot;}|I2T3/L2M|
|electric conductance|electric conductance|False|electric conductance|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|S|ES, GS, MS, S, TS, cS, dS, fS, kS, mS, nS, pS, uS|I2T3/L2M|{&quot;ancestry&quot;:&quot;I2T3/L2M.electric conductance&quot;,&quot;type&quot;:&quot;UM&quot;}|I2T3/L2M|
|electric conductivity|I2T3/L3M|False|I2T3/L3M|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|S/m|-|I2T3/L3M|{&quot;ancestry&quot;:&quot;I2T3/L3M&quot;,&quot;type&quot;:&quot;UM&quot;}|I2T3/L3M|
|electric conductivity|electric conductivity|False|electric conductivity|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|S/m|S/m, kS/m, mS/cm, mS/m|I2T3/L3M|{&quot;ancestry&quot;:&quot;I2T3/L3M.electric conductivity&quot;,&quot;type&quot;:&quot;UM&quot;}|I2T3/L3M|
|electric current density|I/L2|False|I/L2|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|A/m2|-|I/L2|{&quot;ancestry&quot;:&quot;I/L2&quot;,&quot;type&quot;:&quot;UM&quot;}|I/L2|
|electric current density|electric current density|False|electric current density|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|A/m2|A/cm2, A/ft2, A/m2, A/mm2, mA/cm2, mA/ft2, uA/cm2, uA/in2|I/L2|{&quot;ancestry&quot;:&quot;I/L2.electric current density&quot;,&quot;type&quot;:&quot;UM&quot;}|I/L2|
|electric current|I|False|I|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|A|-|I|{&quot;ancestry&quot;:&quot;I&quot;,&quot;type&quot;:&quot;UM&quot;}|I|
|electric current|electric current|False|electric current|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|A|A, EA, GA, MA, TA, cA, dA, fA, kA, mA, nA, pA, uA|I|{&quot;ancestry&quot;:&quot;I.electric current&quot;,&quot;type&quot;:&quot;UM&quot;}|I|
|electromagnetic moment|IL2|False|IL2|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|A.m2|-|IL2|{&quot;ancestry&quot;:&quot;IL2&quot;,&quot;type&quot;:&quot;UM&quot;}|IL2|
|electromagnetic moment|electromagnetic moment|False|electromagnetic moment|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|A.m2|A.m2|IL2|{&quot;ancestry&quot;:&quot;IL2.electromagnetic moment&quot;,&quot;type&quot;:&quot;UM&quot;}|IL2|
|illuminance|JS/L2|False|JS/L2|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|lx|-|JS/L2|{&quot;ancestry&quot;:&quot;JS/L2&quot;,&quot;type&quot;:&quot;UM&quot;}|JS/L2|
|illuminance|illuminance|False|illuminance|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|lx|footcandle, klx, lm/m2, lx|JS/L2|{&quot;ancestry&quot;:&quot;JS/L2.illuminance&quot;,&quot;type&quot;:&quot;UM&quot;}|JS/L2|
|length per mass|L/M|False|L/M|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|m/kg|-|L/M|{&quot;ancestry&quot;:&quot;L/M&quot;,&quot;type&quot;:&quot;UM&quot;}|L/M|
|length per mass|length per mass|False|length per mass|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|m/kg|ft/lbm, m/kg|L/M|{&quot;ancestry&quot;:&quot;L/M.length per mass&quot;,&quot;type&quot;:&quot;UM&quot;}|L/M|
|length per temperature|L/D|False|L/D|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|m/deltaK|-|L/D|{&quot;ancestry&quot;:&quot;L/D&quot;,&quot;type&quot;:&quot;UM&quot;}|L/D|
|length per temperature|length per temperature|False|length per temperature|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|m/deltaK|ft/deltaF, m/deltaK|L/D|{&quot;ancestry&quot;:&quot;L/D.length per temperature&quot;,&quot;type&quot;:&quot;UM&quot;}|L/D|
|length per time|L/T|False|L/T|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|m/s|-|L/T|{&quot;ancestry&quot;:&quot;L/T&quot;,&quot;type&quot;:&quot;UM&quot;}|L/T|
|length per time|length per time|False|length per time|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|m/s|1000 ft/h, 1000 ft/s, cm/a, cm/s, dm/s, ft/d, ft/h, ft/min, ft/ms, ft/s, ft/us, in/a, in/min, in/s, km/h, km/s, knot, m/d, m/h, m/min, m/ms, m/s, mi/h, mil/a, mm/a, mm/s, nm/s, um/s|L/T|{&quot;ancestry&quot;:&quot;L/T.length per time&quot;,&quot;type&quot;:&quot;UM&quot;}|L/T|
|length|L|False|L|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|m|-|L|{&quot;ancestry&quot;:&quot;L&quot;,&quot;type&quot;:&quot;UM&quot;}|L|
|length|length|False|length|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|m|0.1 ft, 0.1 ft[US], 0.1 in, 0.1 yd, 1/16 in, 1/2 ft, 1/32 in, 1/64 in, 10 ft, 10 in, 10 km, 100 ft, 100 km, 1000 ft, 30 ft, 30 m, Em, Gm, Mm, Tm, angstrom, chain, chain[BnA], chain[BnB], chain[Cla], chain[Ind37], chain[SeT], chain[Se], chain[US], cm, dam, dm, fathom, fm, ft, ft[BnA], ft[BnB], ft[Br36], ft[Br65], ft[Cla], ft[GC], ft[Ind37], ft[Ind62], ft[Ind75], ft[Ind], ft[SeT], ft[Se], ft[US], fur[US], hm, in, in[US], km, link, link[BnA], link[BnB], link[Cla], link[SeT], link[Se], link[US], m, m[Ger], mi, mi[US], mi[nautUK], mi[naut], mil, mm, nm, pm, rod[US], um, yd, yd[BnA], yd[BnB], yd[Cla], yd[Ind37], yd[Ind62], yd[Ind75], yd[Ind], yd[SeT], yd[Se], yd[US]|L|{&quot;ancestry&quot;:&quot;L.length&quot;,&quot;type&quot;:&quot;UM&quot;}|L|
|light exposure|JST/L2|False|JST/L2|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|lx.s|-|JST/L2|{&quot;ancestry&quot;:&quot;JST/L2&quot;,&quot;type&quot;:&quot;UM&quot;}|JST/L2|
|light exposure|light exposure|False|light exposure|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|lx.s|footcandle.s, lx.s|JST/L2|{&quot;ancestry&quot;:&quot;JST/L2.light exposure&quot;,&quot;type&quot;:&quot;UM&quot;}|JST/L2|
|linear acceleration|L/T2|False|L/T2|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|m/s2|-|L/T2|{&quot;ancestry&quot;:&quot;L/T2&quot;,&quot;type&quot;:&quot;UM&quot;}|L/T2|
|linear acceleration|linear acceleration|False|linear acceleration|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|m/s2|Gal, cm/s2, ft/s2, gn, in/s2, m/s2, mGal, mgn|L/T2|{&quot;ancestry&quot;:&quot;L/T2.linear acceleration&quot;,&quot;type&quot;:&quot;UM&quot;}|L/T2|
|luminance|J/L2|False|J/L2|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|cd/m2|-|J/L2|{&quot;ancestry&quot;:&quot;J/L2&quot;,&quot;type&quot;:&quot;UM&quot;}|J/L2|
|luminance|luminance|False|luminance|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|cd/m2|cd/m2|J/L2|{&quot;ancestry&quot;:&quot;J/L2.luminance&quot;,&quot;type&quot;:&quot;UM&quot;}|J/L2|
|luminous efficacy|JST3/L2M|False|JST3/L2M|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|lm/W|-|JST3/L2M|{&quot;ancestry&quot;:&quot;JST3/L2M&quot;,&quot;type&quot;:&quot;UM&quot;}|JST3/L2M|
|luminous efficacy|luminous efficacy|False|luminous efficacy|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|lm/W|lm/W|JST3/L2M|{&quot;ancestry&quot;:&quot;JST3/L2M.luminous efficacy&quot;,&quot;type&quot;:&quot;UM&quot;}|JST3/L2M|
|luminous flux|JS|False|JS|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|lm|-|JS|{&quot;ancestry&quot;:&quot;JS&quot;,&quot;type&quot;:&quot;UM&quot;}|JS|
|luminous flux|luminous flux|False|luminous flux|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|lm|lm|JS|{&quot;ancestry&quot;:&quot;JS.luminous flux&quot;,&quot;type&quot;:&quot;UM&quot;}|JS|
|luminous intensity|J|False|J|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|cd|-|J|{&quot;ancestry&quot;:&quot;J&quot;,&quot;type&quot;:&quot;UM&quot;}|J|
|luminous intensity|luminous intensity|False|luminous intensity|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|cd|cd, kcd|J|{&quot;ancestry&quot;:&quot;J.luminous intensity&quot;,&quot;type&quot;:&quot;UM&quot;}|J|
|magnetic field strength|I/L|False|I/L|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|A/m|-|I/L|{&quot;ancestry&quot;:&quot;I/L&quot;,&quot;type&quot;:&quot;UM&quot;}|I/L|
|magnetic field strength|magnetic field strength|False|magnetic field strength|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|A/m|A/m, A/mm, Oe|I/L|{&quot;ancestry&quot;:&quot;I/L.magnetic field strength&quot;,&quot;type&quot;:&quot;UM&quot;}|I/L|
|permittivity|I2T4/L3M|False|I2T4/L3M|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|F/m|-|I2T4/L3M|{&quot;ancestry&quot;:&quot;I2T4/L3M&quot;,&quot;type&quot;:&quot;UM&quot;}|I2T4/L3M|
|permittivity|permittivity|False|permittivity|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|F/m|F/m, uF/m|I2T4/L3M|{&quot;ancestry&quot;:&quot;I2T4/L3M.permittivity&quot;,&quot;type&quot;:&quot;UM&quot;}|I2T4/L3M|
|plane angle|A|False|A|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|rad|-|A|{&quot;ancestry&quot;:&quot;A&quot;,&quot;type&quot;:&quot;UM&quot;}|A|
|plane angle|plane angle|False|plane angle|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|rad|0.001 seca, Mrad, ccgr, cgr, dega, gon, krad, mila, mina, mrad, rad, rev, seca, urad|A|{&quot;ancestry&quot;:&quot;A.plane angle&quot;,&quot;type&quot;:&quot;UM&quot;}|A|
|quantity of light|JST|False|JST|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|lm.s|-|JST|{&quot;ancestry&quot;:&quot;JST&quot;,&quot;type&quot;:&quot;UM&quot;}|JST|
|quantity of light|quantity of light|False|quantity of light|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|lm.s|lm.s|JST|{&quot;ancestry&quot;:&quot;JST.quantity of light&quot;,&quot;type&quot;:&quot;UM&quot;}|JST|
|reciprocal (mass time)|1/MT|False|1/MT|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|1/(kg.s)|-|1/MT|{&quot;ancestry&quot;:&quot;1/MT&quot;,&quot;type&quot;:&quot;UM&quot;}|1/MT|
|reciprocal (mass time)|reciprocal (mass time)|False|reciprocal (mass time)|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|Bq/kg|1/(kg.s), Bq/kg, pCi/g|1/MT|{&quot;ancestry&quot;:&quot;1/MT.reciprocal (mass time)&quot;,&quot;type&quot;:&quot;UM&quot;}|1/MT|
|reciprocal area|1/L2|False|1/L2|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|1/m2|-|1/L2|{&quot;ancestry&quot;:&quot;1/L2&quot;,&quot;type&quot;:&quot;UM&quot;}|1/L2|
|reciprocal area|reciprocal area|False|reciprocal area|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|1/m2|1/ft2, 1/km2, 1/m2, 1/mi2|1/L2|{&quot;ancestry&quot;:&quot;1/L2.reciprocal area&quot;,&quot;type&quot;:&quot;UM&quot;}|1/L2|
|reciprocal electric potential difference|IT3/L2M|False|IT3/L2M|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|1/V|-|IT3/L2M|{&quot;ancestry&quot;:&quot;IT3/L2M&quot;,&quot;type&quot;:&quot;UM&quot;}|IT3/L2M|
|reciprocal electric potential difference|reciprocal electric potential difference|False|reciprocal electric potential difference|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|1/V|1/V, 1/uV|IT3/L2M|{&quot;ancestry&quot;:&quot;IT3/L2M.reciprocal electric potential difference&quot;,&quot;type&quot;:&quot;UM&quot;}|IT3/L2M|
|reciprocal length|1/L|False|1/L|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|1/m|-|1/L|{&quot;ancestry&quot;:&quot;1/L&quot;,&quot;type&quot;:&quot;UM&quot;}|1/L|
|reciprocal length|reciprocal length|False|reciprocal length|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|1/m|1/angstrom, 1/cm, 1/ft, 1/in, 1/m, 1/mi, 1/mm, 1/nm, 1/yd, 1E-9 1/ft|1/L|{&quot;ancestry&quot;:&quot;1/L.reciprocal length&quot;,&quot;type&quot;:&quot;UM&quot;}|1/L|
|reciprocal mass|1/M|False|1/M|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|1/kg|-|1/M|{&quot;ancestry&quot;:&quot;1/M&quot;,&quot;type&quot;:&quot;UM&quot;}|1/M|
|reciprocal mass|reciprocal mass|False|reciprocal mass|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|1/kg|1/g, 1/kg, 1/lbm|1/M|{&quot;ancestry&quot;:&quot;1/M.reciprocal mass&quot;,&quot;type&quot;:&quot;UM&quot;}|1/M|
|reciprocal temperature|1/D|False|1/D|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|1/deltaK|-|1/D|{&quot;ancestry&quot;:&quot;1/D&quot;,&quot;type&quot;:&quot;UM&quot;}|1/D|
|reciprocal temperature|reciprocal temperature|False|reciprocal temperature|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|1/deltaK|-|1/D|{&quot;ancestry&quot;:&quot;1/D.reciprocal temperature&quot;,&quot;type&quot;:&quot;UM&quot;}|1/D|
|reciprocal time|1/T|False|1/T|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|1/s|-|1/T|{&quot;ancestry&quot;:&quot;1/T&quot;,&quot;type&quot;:&quot;UM&quot;}|1/T|
|reciprocal time|reciprocal time|False|reciprocal time|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|1/s|1/a, 1/d, 1/h, 1/min, 1/ms, 1/s, 1/us, 1/wk|1/T|{&quot;ancestry&quot;:&quot;1/T.reciprocal time&quot;,&quot;type&quot;:&quot;UM&quot;}|1/T|
|reciprocal volume|1/L3|False|1/L3|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|1/m3|-|1/L3|{&quot;ancestry&quot;:&quot;1/L3&quot;,&quot;type&quot;:&quot;UM&quot;}|1/L3|
|reciprocal volume|reciprocal volume|False|reciprocal volume|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|1/m3|1/L, 1/bbl, 1/ft3, 1/gal[UK], 1/gal[US], 1/m3|1/L3|{&quot;ancestry&quot;:&quot;1/L3.reciprocal volume&quot;,&quot;type&quot;:&quot;UM&quot;}|1/L3|
|reluctance|I2T2/L2M|False|I2T2/L2M|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|1/H|-|I2T2/L2M|{&quot;ancestry&quot;:&quot;I2T2/L2M&quot;,&quot;type&quot;:&quot;UM&quot;}|I2T2/L2M|
|reluctance|reluctance|False|reluctance|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|1/H|1/H|I2T2/L2M|{&quot;ancestry&quot;:&quot;I2T2/L2M.reluctance&quot;,&quot;type&quot;:&quot;UM&quot;}|I2T2/L2M|
|specific heat capacity|L2/DT2|False|L2/DT2|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|J/(kg.deltaK)|-|L2/DT2|{&quot;ancestry&quot;:&quot;L2/DT2&quot;,&quot;type&quot;:&quot;UM&quot;}|L2/DT2|
|specific heat capacity|specific heat capacity|False|specific heat capacity|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|J/(kg.deltaK)|Btu[IT]/(lbm.deltaF), Btu[IT]/(lbm.deltaR), J/(g.deltaK), J/(kg.deltaK), cal[th]/(g.deltaK), kJ/(kg.deltaK), kW.h/(kg.deltaC), kcal[th]/(kg.deltaC)|L2/DT2|{&quot;ancestry&quot;:&quot;L2/DT2.specific heat capacity&quot;,&quot;type&quot;:&quot;UM&quot;}|L2/DT2|
|temperature difference|D|False|D|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|deltaK|-|D|{&quot;ancestry&quot;:&quot;D&quot;,&quot;type&quot;:&quot;UM&quot;}|D|
|temperature difference|temperature difference|False|temperature difference|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|deltaK|-|D|{&quot;ancestry&quot;:&quot;D.temperature difference&quot;,&quot;type&quot;:&quot;UM&quot;}|D|
|temperature interval per length|D/L|False|D/L|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|deltaK/m|-|D/L|{&quot;ancestry&quot;:&quot;D/L&quot;,&quot;type&quot;:&quot;UM&quot;}|D/L|
|temperature interval per length|temperature interval per length|False|temperature interval per length|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|deltaK/m|0.01 deltaF/ft, deltaC/ft, deltaC/hm, deltaC/km, deltaC/m, deltaF/ft, deltaF/m, deltaK/km, deltaK/m|D/L|{&quot;ancestry&quot;:&quot;D/L.temperature interval per length&quot;,&quot;type&quot;:&quot;UM&quot;}|D/L|
|temperature interval per pressure|DLT2/M|False|DLT2/M|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|deltaK/Pa|-|DLT2/M|{&quot;ancestry&quot;:&quot;DLT2/M&quot;,&quot;type&quot;:&quot;UM&quot;}|DLT2/M|
|temperature interval per pressure|temperature interval per pressure|False|temperature interval per pressure|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|deltaK/Pa|deltaC/kPa, deltaF/psi, deltaK/Pa|DLT2/M|{&quot;ancestry&quot;:&quot;DLT2/M.temperature interval per pressure&quot;,&quot;type&quot;:&quot;UM&quot;}|DLT2/M|
|temperature interval per time|D/T|False|D/T|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|deltaK/s|-|D/T|{&quot;ancestry&quot;:&quot;D/T&quot;,&quot;type&quot;:&quot;UM&quot;}|D/T|
|temperature interval per time|temperature interval per time|False|temperature interval per time|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|deltaK/s|deltaC/h, deltaC/min, deltaC/s, deltaF/h, deltaF/min, deltaF/s, deltaK/s|D/T|{&quot;ancestry&quot;:&quot;D/T.temperature interval per time&quot;,&quot;type&quot;:&quot;UM&quot;}|D/T|
|thermal insulance|DT3/M|False|DT3/M|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|deltaK.m2/W|-|DT3/M|{&quot;ancestry&quot;:&quot;DT3/M&quot;,&quot;type&quot;:&quot;UM&quot;}|DT3/M|
|thermal insulance|thermal insulance|False|thermal insulance|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|deltaK.m2/W|deltaC.m2.h/kcal[th], deltaF.ft2.h/Btu[IT], deltaK.m2/W, deltaK.m2/kW|DT3/M|{&quot;ancestry&quot;:&quot;DT3/M.thermal insulance&quot;,&quot;type&quot;:&quot;UM&quot;}|DT3/M|
|thermal resistance|DT3/L2M|False|DT3/L2M|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|deltaK/W|-|DT3/L2M|{&quot;ancestry&quot;:&quot;DT3/L2M&quot;,&quot;type&quot;:&quot;UM&quot;}|DT3/L2M|
|thermal resistance|thermal resistance|False|thermal resistance|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|deltaK/W|deltaK/W|DT3/L2M|{&quot;ancestry&quot;:&quot;DT3/L2M.thermal resistance&quot;,&quot;type&quot;:&quot;UM&quot;}|DT3/L2M|
|thermodynamic temperature|K|False|K|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|K|-|K|{&quot;ancestry&quot;:&quot;K&quot;,&quot;type&quot;:&quot;UM&quot;}|K|
|thermodynamic temperature|thermodynamic temperature|False|thermodynamic temperature|Energistics|Energistics Unit of Measure Dictionary V1.0|1.0|K|K, degC, degF, degR|K|{&quot;ancestry&quot;:&quot;K.thermodynamic temperature&quot;,&quot;type&quot;:&quot;UM&quot;}|K|

**_This reference value type contains more than 100 entries and is therefore truncated. See the reference-values repository for the complete list._**

 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# UnitQuantity.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|
|-----|-----|-----|-----|
| Referred to by | [AbstractReferencePropertyType.1.0.0](../abstract/AbstractReferencePropertyType.1.0.0.md) | UnitQuantityID | one |
| Referred to by | [ActivityTemplate.1.0.0](../master-data/ActivityTemplate.1.0.0.md) | Parameters[].UnitQuantityID | many (as array) |
| Referred to by | [Collection.1.0.0](../master-data/Collection.1.0.0.md) | MemberIDs[] | many (as array) |
| Referred to by | [FluidsProgram.1.0.0](../master-data/FluidsProgram.1.0.0.md) | FluidIntervals[].FluidsSystem.FluidProperties[].FluidFacets[].MeasuredPropertyID | many (as array) |
| Referred to by | [ParameterType.1.0.0](ParameterType.1.0.0.md) | QuantityTypeID | one |
| Referred to by | [PropertyType.1.0.0](PropertyType.1.0.0.md) | UnitQuantityID | one |
| Referred to by | [UnitOfMeasure.1.0.0](UnitOfMeasure.1.0.0.md) | UnitQuantityID | one |
| Referred to by | [UnitOfMeasureConfiguration.1.0.0](UnitOfMeasureConfiguration.1.0.0.md) | Configurations[].UnitQuantityID | many (as array) |
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
 
# E-R Diagram UnitQuantity
 
![UnitQuantity.1.0.0](../_diagrams/reference-data/UnitQuantity.1.0.0.png)
 
 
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