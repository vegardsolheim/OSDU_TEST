# UnitQuantity
A single unit quantity class representing a superclass of mutually comparable quantity kinds. The class may or may not represent a recognized quantity kind (i.e., it may logically be abstract).  Quantities of the same class will have the same quantity dimension.  However, quantities of the same dimension are not necessarily of the same class. The term "unit quantity class" is intended to have the same general  meaning as the term "kind of quantity" as defined by the  "International vocabulary of metrology - Basic and general concepts and associated terms (VIM)" (JCGM 200:2008) https://www.bipm.org/utils/common/documents/jcgm/JCGM_200_2012.pdf.
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----
ID| |string|required|Entity ID|The SRN which identifies this OSDU resource object without version.|(No pattern)|(No format)|urn:www.bigoil.com/nam:master-data/Wellbore:MyWellbore
Kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern <Namespace>:<Source>:<Type>:<VersionMajor>.<VersionMiddle>.<VersionMinor>|[A-Za-z0-9-_]+:[A-Za-z0-9-_]+:[A-Za-z0-9-_]+:[0-9]+.[0-9]+.[0-9]+|(No format)|(No example)
GroupType| |string|required|Group Type|The OSDU GroupType assigned to this resource object.|(No pattern)|(No format)|(No example)
Version| |number|required|Version Number|The version number of this OSDU resource; set by the framework.|(No pattern)|int64|1831253916104085
ACL.Owners[]|[AbstractAccessControlList](AbstractAccessControlList.md)|string|required|List of Owners|The list of owners of this data record.|(No pattern)|(No format)|(No example)
ACL.Viewers[]|[AbstractAccessControlList](AbstractAccessControlList.md)|string|required|List of Viewers|The list of viewers to which this data record is accessible/visible/discoverable.|(No pattern)|(No format)|(No example)
Legal.LegalTags[]|[AbstractLegalTags](AbstractLegalTags.md)|string|required|Legal Tags|The list of legal tags.|(No pattern)|(No format)|(No example)
Legal.OtherRelevantDataCountries[]|[AbstractLegalTags](AbstractLegalTags.md)|string|required|Other Relevant Data Countries|The list of other relevant data countries.|srn:master-data/GeoPoliticalEntity:[^:]+:[0-9]*|(No format)|(No example)
Legal.Status|[AbstractLegalTags](AbstractLegalTags.md)|string|optional|Legal Status|The legal status.|srn:reference-data/LegalStatus:[^:]+:[0-9]*|(No format)|(No example)
ResourceHomeRegionID| |string|optional|Resource Home Region ID|The name of the home [cloud environment] region for this OSDU resource object.|srn:reference-data/OSDURegion:[A-Za-z0-9-]+:[0-9]*|(No format)|(No example)
ResourceHostRegionIDs[]| |string|optional|Resource Host Region ID|The name of the host [cloud environment] region(s) for this OSDU resource object.|srn:reference-data/OSDURegion:[A-Za-z0-9-]+:[0-9]*|(No format)|(No example)
ResourceObjectCreationDateTime| |string|required|Resource Object Creation DateTime|Timestamp of the time at which Version 1 of this OSDU resource object was originated.|(No pattern)|date-time|(No example)
ResourceVersionCreationDateTime| |string|required|Resource Version Creation DateTime|Timestamp of the time when the current version of this resource entered the OSDU.|(No pattern)|date-time|(No example)
ResourceCurationStatus| |string|optional|Resource Curation Status|Describes the current Curation status.|(No pattern)|(No format)|(No example)
ResourceLifecycleStatus| |string|optional|Resource Lifecycle Status|Describes the current Resource Lifecycle status.|(No pattern)|(No format)|(No example)
ResourceSecurityClassification| |string|optional|Resource Security Classification|Classifies the security level of the resource.|(No pattern)|(No format)|(No example)
Ancestry.Parents[]|[AbstractLegalParentList](AbstractLegalParentList.md)|string|optional|Parents|An array of none, one or many entity references in the data ecosystem, which identify the source of data in the legal sense. Example: the 'parents' will be queried when e.g. the subscription of source data services is terminated; access to the derivatives is also terminated.|(No pattern)|(No format)|[]
PersistableReferences[].Kind|[AbstractMetaItem](AbstractMetaItem.md)|string|required|Reference Kind|The kind of reference, unit, measurement, CRS or azimuth reference.|(No pattern)|(No format)|(No example)
PersistableReferences[].Name|[AbstractMetaItem](AbstractMetaItem.md)|string|optional|Name or Symbol|The name of the CRS or the symbol/name of the unit.|(No pattern)|(No format)|NAD27 * OGP-Usa Conus / North Dakota South [32021,15851]
PersistableReferences[].PersistableReference|[AbstractMetaItem](AbstractMetaItem.md)|string|required|Persistable Reference|The persistable reference string uniquely identifying the CRS or Unit.|(No pattern)|(No format)|{"scaleOffset":{"scale":0.3048006096012192,"offset":0.0},"symbol":"ftUS","baseMeasurement":{"ancestry":"Length","type":"UM"},"type":"USO"}
PersistableReferences[].PropertyNames[]|[AbstractMetaItem](AbstractMetaItem.md)|string|optional|Property Names|The list of property names, to which this meta data item provides Unit/CRS context to. Data structures, which come in a single frame of reference, can register the property name, others require a full path like "data.structureA.propertyB" to define a unique context.|(No pattern)|(No format)|["elevationFromMsl", "totalDepthMdDriller", "wellHeadProjected"]
PersistableReferences[].PropertyValues[]|[AbstractMetaItem](AbstractMetaItem.md)|string|optional|Property Values|The list of property values, to which this meta data item provides Unit/CRS context to. Typically a unit symbol is a value to a data structure; this symbol is then registered in this propertyValues array and the persistableReference provides the absolute reference.|(No pattern)|(No format)|["F", "ftUS", "deg"]
PersistableReferences[].Uncertainty|[AbstractMetaItem](AbstractMetaItem.md)|number|optional|Uncertainty|The uncertainty of the values measured given the unit or CRS unit.|(No pattern)|(No format)|(No example)
Source| |string|optional|Data Source|Where did the data resource originate? This could be many kinds of entities, such as company, agency, team or individual.|srn:master-data/Organisation:[A-Za-z0-9-]+:[0-9]*|(No format)|(No example)
ExistenceKind| |string|optional|Existence Kind|Where does this data resource sit in the cradle-to-grave span of its existence?.|(No pattern)|(No format)|(No example)
LicenseState| |string|optional|License State|Indicates what kind of ownership Company has over data.|(No pattern)|(No format)|(No example)
Data.Name|[AbstractReferenceType](AbstractReferenceType.md)|string|optional|Name|The name of the entity instance.|(No pattern)|(No format)|(No example)
Data.NameAlias[].AliasName|[AbstractAliasNames](AbstractAliasNames.md)|string|optional|Alias Name|Alternative Name value of defined name type for an object.|(No pattern)|(No format)|(No example)
Data.NameAlias[].AliasNameTypeID|[AbstractAliasNames](AbstractAliasNames.md)|string|optional|Alias Name Type Id|A classification of alias names such as by role played or type of source, such as regulatory name, regulatory code, company code, international standard name, etc.|srn:reference-data/AliasNameType:[^:]+:[0-9]*|(No format)|(No example)
Data.NameAlias[].DefinitionOrganisationID|[AbstractAliasNames](AbstractAliasNames.md)|string|optional|Definition Organisation Id|Organisation that provided the name (the source).|srn:master-data/Organisation:[^:]+:[0-9]*|(No format)|(No example)
Data.NameAlias[].EffectiveDateTime|[AbstractAliasNames](AbstractAliasNames.md)|string|optional|Effective Date Time|The date and time when an alias name becomes effective.|(No pattern)|date-time|(No example)
Data.NameAlias[].TerminationDateTime|[AbstractAliasNames](AbstractAliasNames.md)|string|optional|Termination Date Time|The data and time when an alias name is no longer in effect.|(No pattern)|date-time|(No example)
Data.ID|[AbstractReferenceType](AbstractReferenceType.md)|string|optional|Id|Surrogate key to uniquely identify an instance in a domain list.|(No pattern)|(No format)|(No example)
Data.InactiveIndicator|[AbstractReferenceType](AbstractReferenceType.md)|boolean|optional|Inactive Indicator|This is set to T (True) if the instance is no longer in use.|(No pattern)|(No format)|(No example)
Data.Description|[AbstractReferenceType](AbstractReferenceType.md)|string|optional|Description|The text which describes a NAME TYPE in detail.|(No pattern)|(No format)|(No example)
Data.Code|[AbstractReferenceType](AbstractReferenceType.md)|string|optional|Code|The abbreviation or mnemonic for facility type if defined. Example: WELL amd WLBR.|(No pattern)|(No format)|(No example)
Data.UnitDimension| |string|optional|UnitDimension|The UnitQuantity dimensionality using the symbols for dimension as defined in https://www.bipm.org/utils/common/documents/jcgm/JCGM_200_2012.pdf, i.e. L for length, M for mass, T for time, I for electric current, N for amount of substance, J for luminous intensity; except Θ for thermodynamic temperature, which is replaced by the symbol K, the additional symbol D for temperature difference and the additional symbol 0 for no dimension.|(No pattern)|(No format)|K
Data.BaseForConversion| |string|optional|Base Unit|The base unit for unit conversion. The symbol of the unit which is used for conversion for of all members of this class. The corresponding baseForConversion must be a member of this class. To convert from one member to another member, you logically convert from the source member to the base and then convert from the base to the target member.|(No pattern)|(No format)|K
Data.MemberUnits[]| |string|optional|Member Units|Specifies the symbol of a unit of which is a member of this class. Membership indicates that a value of that class can be converted to any other member unit of that class without loss of semantics. This because the conversion formula represents a unitless factor of one.|(No pattern)|(No format)|["K", "degC", "degF", "degR"]
Data.ParentUnitQuantity| |string|optional|Parent Unit Quantity|Optional parent unit quantity code in case a specialized unit quantity is needed. This is typically used to assign display units to particular measurements like cylinder diameter (small) versus geographic distance (large). I this case the persistable reference string will contain the full ancestry, e.g. "L.length.CylinderDiameter".|(No pattern)|(No format)|CylinderDiameter
Data.PersistableReference| |string|optional|Persistable Reference|The self-contained, stringified JSON reference for the unit. This value can be attached to data values and data records and carry the unit quantity reference independent of a UnitQuantity instance.|(No pattern)|(No format)|{"ancestry":"K.thermodynamic temperature","type":"UM"}
 
[Back to Overview README](../README.md)
 
 
# E-R Diagram UnitQuantity
 
![UnitQuantity](UnitQuantity.png)
 
 
[Back to Overview README](../README.md)
 