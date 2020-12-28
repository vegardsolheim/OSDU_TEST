<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# TubularComponentGrade 
Id of tubing grade - eg. the tensile strength of the tubing material. A system of classifying the material specifications for steel alloys used in the manufacture of tubing.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data.TubularComponentGrade:1.0.0`
* Governance Authorities: None
* Reference value type, governance model: LOCAL
* Link to &rarr; [Authoring Schema TubularComponentGrade.1.0.0](../../Authoring/reference-data/TubularComponentGrade.1.0.0.json)
* Link to &rarr; [Generated Schema TubularComponentGrade.1.0.0](../../Generated/reference-data/TubularComponentGrade.1.0.0.json)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
## Table of TubularComponentGrade System Properties (Version 1.0.0)
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Skipped for Indexing|Derived|Natural key|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----
id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:reference-data\/TubularComponentGrade:.+$</code>|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|namespace:reference-data/TubularComponentGrade:3c952590-39d1-56ec-9eb1-979289c09461
kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|osdu:wks:reference-data.TubularComponentGrade:1.0.0
version| |integer|optional|Version Number|The version number of this OSDU resource; set by the framework.|(No pattern)|int64|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|1562066009929332
_acl_|_[AbstractAccessControlList.1.0.0](../abstract/AbstractAccessControlList.1.0.0.md)_|_object_|_required_|_Access Control List_|_The access control tags associated with this entity. This structure is included by the SystemProperties "acl", which is part of all OSDU records. Not extensible._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(Not skipped for indexing)_|_(Not derived)_|_(No natural key)_|_(No example)_
acl.owners[]|[AbstractAccessControlList.1.0.0](../abstract/AbstractAccessControlList.1.0.0.md)|string|required|List of Owners|The list of owners of this data record formatted as an email (core.common.model.storage.validation.ValidationDoc.EMAIL_REGEX).|<code>^[a-zA-Z0-9_+&amp;*-]+(?:\.[a-zA-Z0-9_+&amp;*-]+)*@(?:[a-zA-Z0-9-]+\.)+[a-zA-Z]{2,7}$</code>|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
acl.viewers[]|[AbstractAccessControlList.1.0.0](../abstract/AbstractAccessControlList.1.0.0.md)|string|required|List of Viewers|The list of viewers to which this data record is accessible/visible/discoverable formatted as an email (core.common.model.storage.validation.ValidationDoc.EMAIL_REGEX).|<code>^[a-zA-Z0-9_+&amp;*-]+(?:\.[a-zA-Z0-9_+&amp;*-]+)*@(?:[a-zA-Z0-9-]+\.)+[a-zA-Z]{2,7}$</code>|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
_legal_|_[AbstractLegalTags.1.0.0](../abstract/AbstractLegalTags.1.0.0.md)_|_object_|_required_|_Legal Meta Data_|_Legal meta data like legal tags, relevant other countries, legal status. This structure is included by the SystemProperties "legal", which is part of all OSDU records. Not extensible._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(Not skipped for indexing)_|_(Not derived)_|_(No natural key)_|_(No example)_
legal.legaltags[]|[AbstractLegalTags.1.0.0](../abstract/AbstractLegalTags.1.0.0.md)|string|required|Legal Tags|The list of legal tags, which resolve to legal properties (like country of origin, export classification code, etc.) and rules with the help of the Compliance Service.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
legal.otherRelevantDataCountries[]|[AbstractLegalTags.1.0.0](../abstract/AbstractLegalTags.1.0.0.md)|string|required|Other Relevant Data Countries|The list of other relevant data countries as an array of two-letter country codes, see https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2.|<code>^[A-Z]{2}$</code>|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
legal.status|[AbstractLegalTags.1.0.0](../abstract/AbstractLegalTags.1.0.0.md)|string|optional|Legal Status|The legal status. Set by the system after evaluation against the compliance rules associated with the "legaltags" using the Compliance Service.|<code>^(compliant&#124;uncompliant)$</code>|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
resourceHomeRegionID &rarr; [OSDURegion](OSDURegion.1.0.0.md)| |string|optional|Resource Home Region ID|The name of the home [cloud environment] region for this OSDU resource object.|<code>^[\w\-\.]+:reference-data\/OSDURegion:.+:[0-9]*$</code> &rarr; [OSDURegion](OSDURegion.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
resourceHostRegionIDs[] &rarr; [OSDURegion](OSDURegion.1.0.0.md)| |string|optional|Resource Host Region ID|The name of the host [cloud environment] region(s) for this OSDU resource object.|<code>^[\w\-\.]+:reference-data\/OSDURegion:.+:[0-9]*$</code> &rarr; [OSDURegion](OSDURegion.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
createTime| |string|optional|Resource Object Creation DateTime|Timestamp of the time at which initial version of this OSDU resource object was created. Set by the System. The value is a combined date-time string in ISO-8601 given in UTC.|(No pattern)|date-time|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|2020-12-16T11:46:20.163Z
createUser| |string|optional|Resource Object Creation User Reference|The user reference, which created the first version of this resource object. Set by the System.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|some-user@some-company-cloud.com
modifyTime| |string|optional|Resource Object Version Creation DateTime|Timestamp of the time at which this version of the OSDU resource object was created. Set by the System. The value is a combined date-time string in ISO-8601 given in UTC.|(No pattern)|date-time|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|2020-12-16T11:52:24.477Z
modifyUser| |string|optional|Resource Object Version Creation User Reference|The user reference, which created this version of this resource object. Set by the System.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|some-user@some-company-cloud.com
resourceCurationStatus &rarr; [ResourceCurationStatus](ResourceCurationStatus.1.0.0.md)| |string|optional|Resource Curation Status|Describes the current Curation status.|<code>^[\w\-\.]+:reference-data\/ResourceCurationStatus:.+:[0-9]*$</code> &rarr; [ResourceCurationStatus](ResourceCurationStatus.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
resourceLifecycleStatus &rarr; [ResourceLifecycleStatus](ResourceLifecycleStatus.1.0.0.md)| |string|optional|Resource Lifecycle Status|Describes the current Resource Lifecycle status.|<code>^[\w\-\.]+:reference-data\/ResourceLifecycleStatus:.+:[0-9]*$</code> &rarr; [ResourceLifecycleStatus](ResourceLifecycleStatus.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
resourceSecurityClassification &rarr; [ResourceSecurityClassification](ResourceSecurityClassification.1.0.0.md)| |string|optional|Resource Security Classification|Classifies the security level of the resource.|<code>^[\w\-\.]+:reference-data\/ResourceSecurityClassification:.+:[0-9]*$</code> &rarr; [ResourceSecurityClassification](ResourceSecurityClassification.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
_ancestry_|_[AbstractLegalParentList.1.0.0](../abstract/AbstractLegalParentList.1.0.0.md)_|_object_|_optional_|_Parent List_|_A list of entity IDs in the data ecosystem, which act as legal parents to the current entity. This structure is included by the SystemProperties "ancestry", which is part of all OSDU records. Not extensible._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(Not skipped for indexing)_|_(Not derived)_|_(No natural key)_|_(No example)_
ancestry.parents[]|[AbstractLegalParentList.1.0.0](../abstract/AbstractLegalParentList.1.0.0.md)|string|optional|Parents|An array of none, one or many entity references in the data ecosystem, which identify the source of data in the legal sense. Example: the 'parents' will be queried when e.g. the subscription of source data services is terminated; access to the derivatives is also terminated.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|[]
_meta[]_|_[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_Frame of Reference Meta Data Item_|_A meta data item, which allows the association of named properties or property values to a Unit/Measurement/CRS/Azimuth/Time context._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(Not skipped for indexing)_|_(Not derived)_|_(No natural key)_|_(No example)_
source| |string|optional|Data Source|The entity that produced the record, or from which it is received; could be an organization, agency, system, internal team, or individual. For informational purposes only, the list of sources is not governed.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
existenceKind &rarr; [ExistenceKind](ExistenceKind.1.0.0.md)| |string|optional|Existence Kind|Where does this data resource sit in the cradle-to-grave span of its existence?|<code>^[\w\-\.]+:reference-data\/ExistenceKind:.+:[0-9]*$</code> &rarr; [ExistenceKind](ExistenceKind.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## Table of TubularComponentGrade Data Properties (Version 1.0.0)

Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Skipped for Indexing|Derived|Natural key|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----
_data_|_[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)_|_object_|_optional_|_AbstractReferenceType_|_Generic reference object containing the universal properties of reference data, especially the ones commonly thought of as Types_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(Not skipped for indexing)_|_(Not derived)_|_(No natural key)_|_(No example)_
data.Name|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Name|The name of the entity instance.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|1|(No example)
_data.NameAlias[]_|_[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md) [AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)_|_object_|_optional_|_AbstractAliasNames_|_A list of alternative names for an object.  The preferred name is in a separate, scalar property.  It may or may not be repeated in the alias list, though a best practice is to include it if the list is present, but to omit the list if there are no other names.  Note that the abstract entity is an array so the $ref to it is a simple property reference._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(Not skipped for indexing)_|_(Not derived)_|_(No natural key)_|_(No example)_
data.NameAlias[].AliasName|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md) [AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Alias Name|Alternative Name value of defined name type for an object.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
data.NameAlias[].AliasNameTypeID &rarr; [AliasNameType](AliasNameType.1.0.0.md)|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md) [AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Alias Name Type Id|A classification of alias names such as by role played or type of source, such as regulatory name, regulatory code, company code, international standard name, etc.|<code>^[\w\-\.]+:reference-data\/AliasNameType:.+:[0-9]*$</code> &rarr; [AliasNameType](AliasNameType.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
data.NameAlias[].DefinitionOrganisationID &rarr; [Organisation](../master-data/Organisation.1.0.0.md)|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md) [AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Definition Organisation Id|Organisation that provided the name (the source).|<code>^[\w\-\.]+:master-data\/Organisation:.+:[0-9]*$</code> &rarr; [Organisation](../master-data/Organisation.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
data.NameAlias[].EffectiveDateTime|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md) [AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Effective Date Time|The date and time when an alias name becomes effective.|(No pattern)|date-time|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
data.NameAlias[].TerminationDateTime|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md) [AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Termination Date Time|The data and time when an alias name is no longer in effect.|(No pattern)|date-time|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
data.ID|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Id|Surrogate key to uniquely identify an instance in a domain list.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
data.InactiveIndicator|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|boolean|optional|Inactive Indicator|By default reference values are considered as 'active'. An absent 'InactiveIndicator' property value means the reference value is in active use. When 'InactiveIndicator' is set true the reverence value is no longer in use and should no longer be offered as a choice.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
data.Description|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Description|The text which describes a NAME TYPE in detail.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
data.Code|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Code|The abbreviation or mnemonic for a reference type if defined. Example: WELL and WLBR.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|0|(No example)
data.AttributionAuthority|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Attribution Authority|Name of the authority, or organisation, which governs the entity value and from which it is sourced.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
data.AttributionPublication|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Attribution Publication|Name, URL, or other identifier of the publication, or repository, of the attribution source organisation from which the entity value is sourced.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
data.AttributionRevision|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Attribution Revision|The distinct instance of the attribution publication, by version number, sequence number, date of publication, etc., that was used for the entity value.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# Reference Values for TubularComponentGrade.1.0.0


Status: Authoring


Name
-----
CRA C-276-125 15Cr60Ni16Mo, ISO 13680
CRA C-276-140 15Cr60Ni16Mo, ISO 13680
JFE HP1-13Cr-95 (Super13Cr4Ni1Mo)
JFE HP1-13Cr-110 (Super13Cr4Ni1Mo)
SM 13CrM-110 (Super13Cr5Ni1Mo)
L360 or X52, ISO 3183/API 5L
Coil X56C, API 5CP
SM 13CrS-110 (Super13Cr5Ni2Mo)
JFE HP2-13Cr-95 (Super13Cr5Ni2Mo)
JFE HP2-13Cr-110 (Super13Cr5Ni2Mo)
SM 22Cr-125 (Dup22Cr5Ni3Mo)
SM 25CrW-125 (Dup25Cr7Ni4Mo)
Coil X60C, API 5CP
Coil X65C, API 5CP
L390 or X56, ISO 3183/API 5L
P110, ISO 11960/API 5CT
L245 or B, ISO 3183/API 5L
L415 or X60, ISO 3183/API 5L
L290 or X42, ISO 3183/API 5L
N80 Type Q, ISO 11960/API 5CT
L450 or X65, ISO 3183/API 5L
L485 or X80, ISO 3183/API 5L
Coil X70C, API 5CP
CRA Alloy 28-125 27Cr31Ni4Mo, ISO 13680
SM 2535-110 (2535-110 25Cr32Ni3Mo)
Dup25Cr7Ni3Mo-125, ISO 13680
Dup25Cr7Ni4Mo-110, ISO 13680
Dup25Cr7Ni4Mo-125, ISO 13680
Dup25Cr7Ni4Mo-140, ISO 13680
Dup26Cr6Ni3Mo-110, ISO 13680
C75, ISO 11960/API 5CT Custom
L80 9Cr, ISO 11960/API 5CT
Dup26Cr6Ni3Mo-125, ISO 13680
SM 2535-125 (CRA 2535-125 25Cr32Ni3Mo)
SM 2242-125 (CRA 825-125 21Cr42Ni3Mo)
15-15LC Gr100, API 7 (Non-Mag SS) Custom
X-95, ISO 11961/API 5D/7
R95, ISO 11960/API 5CT
Tool Joint-120, ISO 11961/API 5D/7
L485 or X70, ISO 3183/API 5L
C90, ISO 11960/API 5CT
C95, ISO 11960/API 5CT
H40, ISO 11960/API 5CT
J55, ISO 11960/API 5CT
P105, ISO 11960/API 5CT Custom
C105, ISO 11960/API 5CT Custom
4145 Gr120, AISI/ ASTM  A29
13Cr1Ni-80, ISO 13680
13Cr1Ni-95, ISO 13680
13Cr1Ni-110, ISO 13680
Super13Cr4Ni1Mo-80, ISO 13680 Custom
Super13Cr5Ni2Mo-80, ISO 13680
Super13Cr5Ni2Mo-90, ISO 13680
Super13Cr5Ni2Mo-95, ISO 13680
Super13Cr5Ni2Mo-110, ISO 13680
Super13Cr5Ni3Mo-125, ISO 13680 Custom
Dup25Cr7Ni3Mo-110, ISO 13680
CRA 2535-110 25Cr32Ni3Mo, ISO 13680
CRA 2550-125 25Cr50Ni6Mo, ISO 13680
CRA 2550-130 25Cr50Ni6Mo, ISO 13680
CRA 2550-140 25Cr50Ni6Mo, ISO 13680
CRA G3-125 22Cr50Ni7Mo, ISO 13680
CRA G3-140 22Cr50Ni7Mo, ISO 13680
Drill Collars-100, API 7 (Steel)
Drill Collars-110, API 7 (Steel)
SM 2731-110 (CRA Alloy 28-110 27Cr31Ni4Mo)
CRA Alloy 28-110 27Cr31Ni4Mo, ISO 13680
C100, ISO 11960/API 5CT Custom
Coil X80C, API 5CP
S-135, ISO 11961/API 5D/7
Coil X90C, API 5CP
L80 13Cr, ISO 11960/API 5CT
13Cr Gr80 S42000, ISO 13680 Custom
13Cr Gr85 S42000, ISO 13680 Custom
13Cr Gr95 S42000, ISO 13680 Custom
CRA 2535-125 25Cr32Ni3Mo, ISO 13680
CRA 825-125 21Cr42Ni3Mo, ISO 13680
Dup22Cr5Ni3Mo-110, ISO 13680
Dup22Cr5Ni3Mo-125, ISO 13680
Dup22Cr5Ni3Mo-140, ISO 13680
Super13Cr4Ni1Mo-110, ISO 13680 Custom
Super13Cr4Ni1Mo-95, ISO 13680 Custom
Super13Cr5Ni1Mo-110, ISO 13680 Custom
Super13Cr5Ni1Mo-80, ISO 13680 Custom
Super13Cr5Ni1Mo-95, ISO 13680 Custom
Alloy 25 Gr100, API 7 (Non-Mag BeCu) Custom
Alloy 25 Gr110, API 7 (Non-Mag BeCu) Custom
CRA 2035-110 22Cr35Ni4Mo, ISO 13680
CRA 2035-125 22Cr35Ni4Mo, ISO 13680
CRA 2035-140 22Cr35Ni4Mo, ISO 13680
L80 1Cr, ISO 11960/API 5CT Custom
C110, ISO 11960/API 5CT
K55, ISO 11960/API 5CT
L80, ISO 11960/API 5CT
N80, ISO 11960/API 5CT
Q125, ISO 11960/API 5CT
T95, ISO 11960/API 5CT
4145 Gr100, AISI/ ASTM  A29
ASTM A106 GrB, ASTM A106
E-75, ISO 11961/API 5D/7
G-105, ISO 11961/API 5D/7

**_This reference value type contains more than 100 entries and is therefore truncated. See the reference-values repository for the complete list._**

 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# Reference Values for TubularComponentGrade.1.0.0


Status: Authoring


Name
-----
CRA C-276-125 15Cr60Ni16Mo, ISO 13680
CRA C-276-140 15Cr60Ni16Mo, ISO 13680
JFE HP1-13Cr-95 (Super13Cr4Ni1Mo)
JFE HP1-13Cr-110 (Super13Cr4Ni1Mo)
SM 13CrM-110 (Super13Cr5Ni1Mo)
L360 or X52, ISO 3183/API 5L
Coil X56C, API 5CP
SM 13CrS-110 (Super13Cr5Ni2Mo)
JFE HP2-13Cr-95 (Super13Cr5Ni2Mo)
JFE HP2-13Cr-110 (Super13Cr5Ni2Mo)
SM 22Cr-125 (Dup22Cr5Ni3Mo)
SM 25CrW-125 (Dup25Cr7Ni4Mo)
Coil X60C, API 5CP
Coil X65C, API 5CP
L390 or X56, ISO 3183/API 5L
P110, ISO 11960/API 5CT
L245 or B, ISO 3183/API 5L
L415 or X60, ISO 3183/API 5L
L290 or X42, ISO 3183/API 5L
N80 Type Q, ISO 11960/API 5CT
L450 or X65, ISO 3183/API 5L
L485 or X80, ISO 3183/API 5L
Coil X70C, API 5CP
CRA Alloy 28-125 27Cr31Ni4Mo, ISO 13680
SM 2535-110 (2535-110 25Cr32Ni3Mo)
Dup25Cr7Ni3Mo-125, ISO 13680
Dup25Cr7Ni4Mo-110, ISO 13680
Dup25Cr7Ni4Mo-125, ISO 13680
Dup25Cr7Ni4Mo-140, ISO 13680
Dup26Cr6Ni3Mo-110, ISO 13680
C75, ISO 11960/API 5CT Custom
L80 9Cr, ISO 11960/API 5CT
Dup26Cr6Ni3Mo-125, ISO 13680
SM 2535-125 (CRA 2535-125 25Cr32Ni3Mo)
SM 2242-125 (CRA 825-125 21Cr42Ni3Mo)
15-15LC Gr100, API 7 (Non-Mag SS) Custom
X-95, ISO 11961/API 5D/7
R95, ISO 11960/API 5CT
Tool Joint-120, ISO 11961/API 5D/7
L485 or X70, ISO 3183/API 5L
C90, ISO 11960/API 5CT
C95, ISO 11960/API 5CT
H40, ISO 11960/API 5CT
J55, ISO 11960/API 5CT
P105, ISO 11960/API 5CT Custom
C105, ISO 11960/API 5CT Custom
4145 Gr120, AISI/ ASTM  A29
13Cr1Ni-80, ISO 13680
13Cr1Ni-95, ISO 13680
13Cr1Ni-110, ISO 13680
Super13Cr4Ni1Mo-80, ISO 13680 Custom
Super13Cr5Ni2Mo-80, ISO 13680
Super13Cr5Ni2Mo-90, ISO 13680
Super13Cr5Ni2Mo-95, ISO 13680
Super13Cr5Ni2Mo-110, ISO 13680
Super13Cr5Ni3Mo-125, ISO 13680 Custom
Dup25Cr7Ni3Mo-110, ISO 13680
CRA 2535-110 25Cr32Ni3Mo, ISO 13680
CRA 2550-125 25Cr50Ni6Mo, ISO 13680
CRA 2550-130 25Cr50Ni6Mo, ISO 13680
CRA 2550-140 25Cr50Ni6Mo, ISO 13680
CRA G3-125 22Cr50Ni7Mo, ISO 13680
CRA G3-140 22Cr50Ni7Mo, ISO 13680
Drill Collars-100, API 7 (Steel)
Drill Collars-110, API 7 (Steel)
SM 2731-110 (CRA Alloy 28-110 27Cr31Ni4Mo)
CRA Alloy 28-110 27Cr31Ni4Mo, ISO 13680
C100, ISO 11960/API 5CT Custom
Coil X80C, API 5CP
S-135, ISO 11961/API 5D/7
Coil X90C, API 5CP
L80 13Cr, ISO 11960/API 5CT
13Cr Gr80 S42000, ISO 13680 Custom
13Cr Gr85 S42000, ISO 13680 Custom
13Cr Gr95 S42000, ISO 13680 Custom
CRA 2535-125 25Cr32Ni3Mo, ISO 13680
CRA 825-125 21Cr42Ni3Mo, ISO 13680
Dup22Cr5Ni3Mo-110, ISO 13680
Dup22Cr5Ni3Mo-125, ISO 13680
Dup22Cr5Ni3Mo-140, ISO 13680
Super13Cr4Ni1Mo-110, ISO 13680 Custom
Super13Cr4Ni1Mo-95, ISO 13680 Custom
Super13Cr5Ni1Mo-110, ISO 13680 Custom
Super13Cr5Ni1Mo-80, ISO 13680 Custom
Super13Cr5Ni1Mo-95, ISO 13680 Custom
Alloy 25 Gr100, API 7 (Non-Mag BeCu) Custom
Alloy 25 Gr110, API 7 (Non-Mag BeCu) Custom
CRA 2035-110 22Cr35Ni4Mo, ISO 13680
CRA 2035-125 22Cr35Ni4Mo, ISO 13680
CRA 2035-140 22Cr35Ni4Mo, ISO 13680
L80 1Cr, ISO 11960/API 5CT Custom
C110, ISO 11960/API 5CT
K55, ISO 11960/API 5CT
L80, ISO 11960/API 5CT
N80, ISO 11960/API 5CT
Q125, ISO 11960/API 5CT
T95, ISO 11960/API 5CT
4145 Gr100, AISI/ ASTM  A29
ASTM A106 GrB, ASTM A106
E-75, ISO 11961/API 5D/7
G-105, ISO 11961/API 5D/7
1340 Gr55, AISI/ ASTM  A29
15-15LC Gr110, API 7 (Non-Mag SS) Custom
4145 Gr110, AISI/ ASTM  A29
M65, ISO 11960/API 5CT
Coil X52C, API 5CP
L320 or X46, ISO 3183/API 5L
WS-1 CS
WS-2 13Cr
WS-3 9Cr1Mo
WS-4 SST
WS-5 718
WS-6 925
WS-7 17-4 PH
WS-8 4140
WS-9 42Cr4Mo
SM 2731-125 (CRA Alloy 28-125 27Cr31Ni4Mo)
V-150
UD-165
SM-110XS, ISO 13679: CALIV
SM-130CY, ISO 13679: CALIV
VM110SS
SM 125-TT
VM95SS
4140-110
VM140-CY
VM125 HC
EX-80
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# TubularComponentGrade.1.0.0 Usage

Usage Kind|Target Entity|Target Property|Cardinality
-----|-----|-----|-----
referred to by | [TubularComponent.1.0.0](../work-product-component/TubularComponent.1.0.0.md) | TubularComponentTubingGradeID | one
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
 
# E-R Diagram TubularComponentGrade
 
![TubularComponentGrade.1.0.0](../_diagrams/reference-data/TubularComponentGrade.1.0.0.png)
 
 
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
 
Arrays are indicated in "Cumulative Name" by `[]`.
 
In some places the schema uses the `oneOf` JSON schema keyword. The array members represent schema options or alternatives. Only one option is realized in a specific record. For the documentation the alternatives are listed in the "Parent Type" column with the `oneOf[n]` label; "n" represents the running number of the option in the `oneOf` array.
 
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
# Copyright Notice
_**Copyright 2020, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._