<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# UnitQuantity 
A single unit quantity class representing a superclass of mutually comparable quantity kinds. The class may or may not represent a recognized quantity kind (i.e., it may logically be abstract).  Quantities of the same class will have the same quantity dimension.  However, quantities of the same dimension are not necessarily of the same class. The term "unit quantity class" is intended to have the same general  meaning as the term "kind of quantity" as defined by the  "International vocabulary of meteorology - Basic and general concepts and associated terms (VIM)" (JCGM 200:2008) https://www.bipm.org/utils/common/documents/jcgm/JCGM_200_2012.pdf.
* Governance Authorities: srn:osdu:reference-data/OrganisationType:Energistics
* Reference value type, governance model: OPEN
* Link to &rarr; [Authoring Schema UnitQuantity.1.0.0](../../Authoring/reference-data/UnitQuantity.1.0.0.json)
* Link to &rarr; [Generated Schema UnitQuantity.1.0.0](../../Generated/reference-data/UnitQuantity.1.0.0.json)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
## Table of UnitQuantity Properties (Version 1.0.0)
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Skipped for Indexing|Derived|Natural key|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----
id &rarr; [UnitQuantity](UnitQuantity.1.0.0.md)| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|^srn:&lt;namespace&gt;:reference-data\/UnitQuantity:[^:]+$ &rarr; [UnitQuantity](UnitQuantity.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|srn:<namespace>:reference-data/UnitQuantity:3e88ab51-3e48-5f04-8ec4-3e58526cf5ed
kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern <Namespace>:<Source>:<Type>:<VersionMajor>.<VersionMinor>.<VersionPatch>. The versioning scheme follows the semantic versioning, https://semver.org/.|^[A-Za-z0-9-_]+:[A-Za-z0-9-_]+:[A-Za-z0-9-_]+:[0-9]+.[0-9]+.[0-9]+$|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|namespace:osdu:UnitQuantity:2.7.112
groupType| |const string|required|Group Type|The OSDU group-type assigned to this resource object.|reference-data|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|reference-data
version| |integer|optional|Version Number|The version number of this OSDU resource; set by the framework.|(No pattern)|int64|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|1562066009929332
acl.owners[]|[AbstractAccessControlList.1.0.0](../abstract/AbstractAccessControlList.1.0.0.md)|string|required|List of Owners|The list of owners of this data record formatted as an email (core.common.model.storage.validation.ValidationDoc.EMAIL_REGEX).|^[a-zA-Z0-9_+&*-]+(?:\.[a-zA-Z0-9_+&*-]+)*@(?:[a-zA-Z0-9-]+\.)+[a-zA-Z]{2,7}$|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
acl.viewers[]|[AbstractAccessControlList.1.0.0](../abstract/AbstractAccessControlList.1.0.0.md)|string|required|List of Viewers|The list of viewers to which this data record is accessible/visible/discoverable formatted as an email (core.common.model.storage.validation.ValidationDoc.EMAIL_REGEX).|^[a-zA-Z0-9_+&*-]+(?:\.[a-zA-Z0-9_+&*-]+)*@(?:[a-zA-Z0-9-]+\.)+[a-zA-Z]{2,7}$|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
legal.legaltags[]|[AbstractLegalTags.1.0.0](../abstract/AbstractLegalTags.1.0.0.md)|string|optional|Legal Tags|The list of legal tags, which resolve to legal properties (like country of origin, export classification code, etc.) and rules with the help of the Compliance Service.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
legal.otherRelevantDataCountries[]|[AbstractLegalTags.1.0.0](../abstract/AbstractLegalTags.1.0.0.md)|string|required|Other Relevant Data Countries|The list of other relevant data countries as an array of two-letter country codes, see https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2.|^[A-Z]{2,2}$|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
legal.status &rarr; [LegalStatus](LegalStatus.1.0.0.md)|[AbstractLegalTags.1.0.0](../abstract/AbstractLegalTags.1.0.0.md)|string|optional|Legal Status|The legal status. Set by the system after evaluation against the compliance rules associated with the "legaltags" using the Compliance Service.|^srn:&lt;namespace&gt;:reference-data\/LegalStatus:[^:]+:[0-9]*$ &rarr; [LegalStatus](LegalStatus.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
resourceHomeRegionID &rarr; [OSDURegion](OSDURegion.1.0.0.md)| |string|optional|Resource Home Region ID|The name of the home [cloud environment] region for this OSDU resource object.|^srn:&lt;namespace&gt;:reference-data\/OSDURegion:[^:]+:[0-9]*$ &rarr; [OSDURegion](OSDURegion.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
resourceHostRegionIDs[] &rarr; [OSDURegion](OSDURegion.1.0.0.md)| |string|optional|Resource Host Region ID|The name of the host [cloud environment] region(s) for this OSDU resource object.|^srn:&lt;namespace&gt;:reference-data\/OSDURegion:[^:]+:[0-9]*$ &rarr; [OSDURegion](OSDURegion.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
resourceObjectCreationDateTime| |string|optional|Resource Object Creation DateTime|Timestamp of the time at which Version 1 of this OSDU resource object was originated.|(No pattern)|date-time|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
resourceVersionCreationDateTime| |string|optional|Resource Version Creation DateTime|Timestamp of the time when the current version of this resource entered the OSDU.|(No pattern)|date-time|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
resourceCurationStatus &rarr; [ResourceCurationStatus](ResourceCurationStatus.1.0.0.md)| |string|optional|Resource Curation Status|Describes the current Curation status.|^srn:&lt;namespace&gt;:reference-data\/ResourceCurationStatus:[^:]+:[0-9]*$ &rarr; [ResourceCurationStatus](ResourceCurationStatus.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
resourceLifecycleStatus &rarr; [ResourceLifecycleStatus](ResourceLifecycleStatus.1.0.0.md)| |string|optional|Resource Lifecycle Status|Describes the current Resource Lifecycle status.|^srn:&lt;namespace&gt;:reference-data\/ResourceLifecycleStatus:[^:]+:[0-9]*$ &rarr; [ResourceLifecycleStatus](ResourceLifecycleStatus.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
resourceSecurityClassification &rarr; [ResourceSecurityClassification](ResourceSecurityClassification.1.0.0.md)| |string|optional|Resource Security Classification|Classifies the security level of the resource.|^srn:&lt;namespace&gt;:reference-data\/ResourceSecurityClassification:[^:]+:[0-9]*$ &rarr; [ResourceSecurityClassification](ResourceSecurityClassification.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
ancestry.parents[]|[AbstractLegalParentList.1.0.0](../abstract/AbstractLegalParentList.1.0.0.md)|string|optional|Parents|An array of none, one or many entity references in the data ecosystem, which identify the source of data in the legal sense. Example: the 'parents' will be queried when e.g. the subscription of source data services is terminated; access to the derivatives is also terminated.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|[]
meta[].kind|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|const string|required|UOM Reference Kind|The kind of reference, 'Unit' for FrameOfReferenceUOM.|Unit|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|Unit
meta[].name|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|string|optional|UOM Unit Symbol|The unit symbol or name of the unit.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|ft[US]
meta[].persistableReference|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|string|required|UOM Persistable Reference|The self-contained, persistable reference string uniquely identifying the Unit.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|{"abcd":{"a":0.0,"b":1200.0,"c":3937.0,"d":0.0},"symbol":"ft[US]","baseMeasurement":{"ancestry":"L","type":"UM"},"type":"UAD"}
meta[].unitOfMeasureID &rarr; [UnitOfMeasure](UnitOfMeasure.1.0.0.md)|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|string|optional|Unit Of Measure Id|SRN to unit of measure reference.|^srn:&lt;namespace&gt;:reference-data\/UnitOfMeasure:[^:]+:[0-9]*$ &rarr; [UnitOfMeasure](UnitOfMeasure.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|srn:<namespace>:reference-data/UnitOfMeasure:Energistics_UoM_ftUS:
meta[].propertyNames[]|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|string|optional|UOM Property Names|The list of property names, to which this meta data item provides Unit context to. Data structures, which come in a single frame of reference, can register the property name, others require a full path like "Data.StructureA.PropertyB" to define a unique context.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|["HorizontalDeflection.EastWest", "HorizontalDeflection.NorthSouth"]
meta[].kind|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|const string|required|CRS Reference Kind|The kind of reference, constant 'CRS' for FrameOfReferenceCRS.|CRS|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|CRS
meta[].name|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|string|optional|CRS Name|The name of the CRS.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|NAD27 * OGP-Usa Conus / North Dakota South [32021,15851]
meta[].persistableReference|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|string|required|CRS Persistable Reference|The self-contained, persistable reference string uniquely identifying the CRS.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|{"authCode":{"auth":"EPSG","code":"32615"},"type":"LBC","ver":"PE_10_3_1","name":"WGS_1984_UTM_Zone_15N","wkt":"PROJCS[\"WGS_1984_UTM_Zone_15N\",GEOGCS[\"GCS_WGS_1984\",DATUM[\"D_WGS_1984\",SPHEROID[\"WGS_1984\",6378137.0,298.257223563]],PRIMEM[\"Greenwich\",0.0],UNIT[\"Degree\",0.0174532925199433]],PROJECTION[\"Transverse_Mercator\"],PARAMETER[\"False_Easting\",500000.0],PARAMETER[\"False_Northing\",0.0],PARAMETER[\"Central_Meridian\",-93.0],PARAMETER[\"Scale_Factor\",0.9996],PARAMETER[\"Latitude_Of_Origin\",0.0],UNIT[\"Meter\",1.0],AUTHORITY[\"EPSG\",32615]]"}
meta[].coordinateReferenceSystemID &rarr; [CoordinateReferenceSystem](CoordinateReferenceSystem.1.0.0.md)|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|string|optional|Coordinate Reference System Id|SRN to CRS reference.|^srn:&lt;namespace&gt;:reference-data\/CoordinateReferenceSystem:[^:]+:[0-9]*$ &rarr; [CoordinateReferenceSystem](CoordinateReferenceSystem.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|srn:<namespace>:reference-data/CoordinateReferenceSystem:EPSG.32615:
meta[].propertyNames[]|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|string|optional|CRS Property Names|The list of property names, to which this meta data item provides CRS context to. Data structures, which come in a single frame of reference, can register the property name, others require a full path like "Data.StructureA.PropertyB" to define a unique context.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|["KickOffPosition.X", "KickOffPosition.Y"]
meta[].kind|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|const string|required|DateTime Reference Kind|The kind of reference, constant 'DateTime', for FrameOfReferenceDateTime.|DateTime|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|DateTime
meta[].name|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|string|optional|DateTime Name|The name of the DateTime format and reference.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|UTC
meta[].persistableReference|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|string|required|DateTime Persistable Reference|The self-contained, persistable reference string uniquely identifying DateTime reference.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|{"format":"yyyy-MM-ddTHH:mm:ssZ","timeZone":"UTC","type":"DTM"}
meta[].propertyNames[]|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|string|optional|DateTime Property Names|The list of property names, to which this meta data item provides DateTime context to. Data structures, which come in a single frame of reference, can register the property name, others require a full path like "Data.StructureA.PropertyB" to define a unique context.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|["Acquisition.StartTime", "Acquisition.EndTime"]
meta[].kind|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|const string|required|AzimuthReference Reference Kind|The kind of reference, constant 'AzimuthReference', for FrameOfReferenceAzimuthReference.|AzimuthReference|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|AzimuthReference
meta[].name|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|string|optional|AzimuthReference Name|The name of the CRS or the symbol/name of the unit.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|TrueNorth
meta[].persistableReference|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|string|required|AzimuthReference Persistable Reference|The self-contained, persistable reference string uniquely identifying AzimuthReference.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|{"code":"TrueNorth","type":"AZR"}
meta[].propertyNames[]|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|string|optional|AzimuthReference Property Names|The list of property names, to which this meta data item provides AzimuthReference context to. Data structures, which come in a single frame of reference, can register the property name, others require a full path like "Data.StructureA.PropertyB" to define a unique context.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|["Bearing"]
source &rarr; [Organisation](../master-data/Organisation.1.0.0.md)| |string|optional|Data Source|Where did the data resource originate? This could be many kinds of entities, such as company, agency, team or individual.|^srn:&lt;namespace&gt;:master-data\/Organisation:[^:]+:[0-9]*$ &rarr; [Organisation](../master-data/Organisation.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
existenceKind &rarr; [ExistenceKind](ExistenceKind.1.0.0.md)| |string|optional|Existence Kind|Where does this data resource sit in the cradle-to-grave span of its existence?|^srn:&lt;namespace&gt;:reference-data\/ExistenceKind:[^:]+:[0-9]*$ &rarr; [ExistenceKind](ExistenceKind.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
licenseState &rarr; [LicenseState](LicenseState.1.0.0.md)| |string|optional|License State|Indicates what kind of ownership Company has over data.|^srn:&lt;namespace&gt;:reference-data\/LicenseState:[^:]+:[0-9]*$ &rarr; [LicenseState](LicenseState.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## Table of UnitQuantity Data Properties (Version 1.0.0)

Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Skipped for Indexing|Derived|Natural key|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----
data.Name|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Name|The name of the entity instance.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|1|(No example)
data.NameAlias[].AliasName|[AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Alias Name|Alternative Name value of defined name type for an object.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
data.NameAlias[].AliasNameTypeID &rarr; [AliasNameType](AliasNameType.1.0.0.md)|[AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Alias Name Type Id|A classification of alias names such as by role played or type of source, such as regulatory name, regulatory code, company code, international standard name, etc.|^srn:&lt;namespace&gt;:reference-data\/AliasNameType:[^:]+:[0-9]*$ &rarr; [AliasNameType](AliasNameType.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
data.NameAlias[].DefinitionOrganisationID &rarr; [Organisation](../master-data/Organisation.1.0.0.md)|[AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Definition Organisation Id|Organisation that provided the name (the source).|^srn:&lt;namespace&gt;:master-data\/Organisation:[^:]+:[0-9]*$ &rarr; [Organisation](../master-data/Organisation.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
data.NameAlias[].EffectiveDateTime|[AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Effective Date Time|The date and time when an alias name becomes effective.|(No pattern)|date-time|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
data.NameAlias[].TerminationDateTime|[AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Termination Date Time|The data and time when an alias name is no longer in effect.|(No pattern)|date-time|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
data.ID|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Id|Surrogate key to uniquely identify an instance in a domain list.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
data.InactiveIndicator|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|boolean|optional|Inactive Indicator|This is set to T (True) if the instance is no longer in use.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
data.Description|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Description|The text which describes a NAME TYPE in detail.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
data.Code|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Code|The abbreviation or mnemonic for a reference type if defined. Example: WELL and WLBR.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|0|(No example)
data.AttributionAuthority|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Attribution Authority|Name of the authority, or organisation, which governs the entity value and from which it is sourced.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
data.AttributionPublication|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Attribution Publication|Name, URL, or other identifier of the publication, or repository, of the attribution source organisation from which the entity value is sourced.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
data.AttributionRevision|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Attribution Revision|The distinct instance of the attribution publication, by version number, sequence number, date of publication, etc., that was used for the entity value.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
data.UnitDimension| |string|optional|UnitDimension|The UnitQuantity dimensionality using the symbols for dimension as defined in https://www.bipm.org/utils/common/documents/jcgm/JCGM_200_2012.pdf, i.e. L for length, M for mass, T for time, I for electric current, N for amount of substance, J for luminous intensity; except Θ for thermodynamic temperature, which is replaced by the symbol K, the additional symbol D for temperature difference and the additional symbol 0 for no dimension.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|K
data.BaseForConversion| |string|optional|Base Unit|The base unit for unit conversion. The symbol of the unit which is used for conversion for of all members of this class. The corresponding baseForConversion must be a member of this class. To convert from one member to another member, you logically convert from the source member to the base and then convert from the base to the target member.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|K
data.MemberUnits[]| |string|optional|Member Units|Specifies the symbol of a unit of which is a member of this class. Membership indicates that a value of that class can be converted to any other member unit of that class without loss of semantics. This because the conversion formula represents a unitless factor of one.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|["K", "degC", "degF", "degR"]
data.ParentUnitQuantity| |string|optional|Parent Unit Quantity|Optional parent unit quantity code in case a specialized unit quantity is needed. This is typically used to assign display units to particular measurements like cylinder diameter (small) versus geographic distance (large). I this case the persistable reference string will contain the full ancestry, e.g. "L.length.CylinderDiameter".|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|CylinderDiameter
data.PersistableReference| |string|optional|Persistable Reference|The self-contained, stringified JSON reference for the unit. This value can be attached to data values and data records and carry the unit quantity reference independent of a UnitQuantity instance.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|{"ancestry":"K.thermodynamic temperature","type":"UM"}
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# Reference Values for UnitQuantity.1.0.0


Status: Authoring


Name|ID|InactiveIndicator|Code|BaseForConversion|ParentUnitQuantity|PersistableReference|UnitDimension
-----|-----|-----|-----|-----|-----|-----|-----
dimensionless|1|False|1|Euc|1|{&quot;ancestry&quot;:&quot;1&quot;,&quot;type&quot;:&quot;UM&quot;}|1
dimensionless|dimensionless|False|dimensionless|Euc|1|{&quot;ancestry&quot;:&quot;1.dimensionless&quot;,&quot;type&quot;:&quot;UM&quot;}|1
reciprocal temperature|1%2FD|False|1/D|1/deltaK|1/D|{&quot;ancestry&quot;:&quot;1/D&quot;,&quot;type&quot;:&quot;UM&quot;}|1/D
reciprocal temperature|reciprocal+temperature|False|reciprocal temperature|1/deltaK|1/D|{&quot;ancestry&quot;:&quot;1/D.reciprocal temperature&quot;,&quot;type&quot;:&quot;UM&quot;}|1/D
reciprocal length|1%2FL|False|1/L|1/m|1/L|{&quot;ancestry&quot;:&quot;1/L&quot;,&quot;type&quot;:&quot;UM&quot;}|1/L
reciprocal length|reciprocal+length|False|reciprocal length|1/m|1/L|{&quot;ancestry&quot;:&quot;1/L.reciprocal length&quot;,&quot;type&quot;:&quot;UM&quot;}|1/L
reciprocal area|1%2FL2|False|1/L2|1/m2|1/L2|{&quot;ancestry&quot;:&quot;1/L2&quot;,&quot;type&quot;:&quot;UM&quot;}|1/L2
reciprocal area|reciprocal+area|False|reciprocal area|1/m2|1/L2|{&quot;ancestry&quot;:&quot;1/L2.reciprocal area&quot;,&quot;type&quot;:&quot;UM&quot;}|1/L2
reciprocal volume|1%2FL3|False|1/L3|1/m3|1/L3|{&quot;ancestry&quot;:&quot;1/L3&quot;,&quot;type&quot;:&quot;UM&quot;}|1/L3
reciprocal volume|reciprocal+volume|False|reciprocal volume|1/m3|1/L3|{&quot;ancestry&quot;:&quot;1/L3.reciprocal volume&quot;,&quot;type&quot;:&quot;UM&quot;}|1/L3
reciprocal mass|1%2FM|False|1/M|1/kg|1/M|{&quot;ancestry&quot;:&quot;1/M&quot;,&quot;type&quot;:&quot;UM&quot;}|1/M
reciprocal mass|reciprocal+mass|False|reciprocal mass|1/kg|1/M|{&quot;ancestry&quot;:&quot;1/M.reciprocal mass&quot;,&quot;type&quot;:&quot;UM&quot;}|1/M
reciprocal (mass time)|1%2FMT|False|1/MT|1/(kg.s)|1/MT|{&quot;ancestry&quot;:&quot;1/MT&quot;,&quot;type&quot;:&quot;UM&quot;}|1/MT
reciprocal (mass time)|reciprocal+%28mass+time%29|False|reciprocal (mass time)|Bq/kg|1/MT|{&quot;ancestry&quot;:&quot;1/MT.reciprocal (mass time)&quot;,&quot;type&quot;:&quot;UM&quot;}|1/MT
reciprocal time|1%2FT|False|1/T|1/s|1/T|{&quot;ancestry&quot;:&quot;1/T&quot;,&quot;type&quot;:&quot;UM&quot;}|1/T
reciprocal time|reciprocal+time|False|reciprocal time|1/s|1/T|{&quot;ancestry&quot;:&quot;1/T.reciprocal time&quot;,&quot;type&quot;:&quot;UM&quot;}|1/T
plane angle|A|False|A|rad|A|{&quot;ancestry&quot;:&quot;A&quot;,&quot;type&quot;:&quot;UM&quot;}|A
plane angle|plane+angle|False|plane angle|rad|A|{&quot;ancestry&quot;:&quot;A.plane angle&quot;,&quot;type&quot;:&quot;UM&quot;}|A
angle per length|A%2FL|False|A/L|rad/m|A/L|{&quot;ancestry&quot;:&quot;A/L&quot;,&quot;type&quot;:&quot;UM&quot;}|A/L
angle per length|angle+per+length|False|angle per length|rad/m|A/L|{&quot;ancestry&quot;:&quot;A/L.angle per length&quot;,&quot;type&quot;:&quot;UM&quot;}|A/L
angle per volume|A%2FL3|False|A/L3|rad/m3|A/L3|{&quot;ancestry&quot;:&quot;A/L3&quot;,&quot;type&quot;:&quot;UM&quot;}|A/L3
angle per volume|angle+per+volume|False|angle per volume|rad/m3|A/L3|{&quot;ancestry&quot;:&quot;A/L3.angle per volume&quot;,&quot;type&quot;:&quot;UM&quot;}|A/L3
angular velocity|A%2FT|False|A/T|rad/s|A/T|{&quot;ancestry&quot;:&quot;A/T&quot;,&quot;type&quot;:&quot;UM&quot;}|A/T
angular velocity|angular+velocity|False|angular velocity|rad/s|A/T|{&quot;ancestry&quot;:&quot;A/T.angular velocity&quot;,&quot;type&quot;:&quot;UM&quot;}|A/T
angular acceleration|A%2FT2|False|A/T2|rad/s2|A/T2|{&quot;ancestry&quot;:&quot;A/T2&quot;,&quot;type&quot;:&quot;UM&quot;}|A/T2
angular acceleration|angular+acceleration|False|angular acceleration|rad/s2|A/T2|{&quot;ancestry&quot;:&quot;A/T2.angular acceleration&quot;,&quot;type&quot;:&quot;UM&quot;}|A/T2
temperature difference|D|False|D|deltaK|D|{&quot;ancestry&quot;:&quot;D&quot;,&quot;type&quot;:&quot;UM&quot;}|D
temperature difference|temperature+difference|False|temperature difference|deltaK|D|{&quot;ancestry&quot;:&quot;D.temperature difference&quot;,&quot;type&quot;:&quot;UM&quot;}|D
temperature interval per length|D%2FL|False|D/L|deltaK/m|D/L|{&quot;ancestry&quot;:&quot;D/L&quot;,&quot;type&quot;:&quot;UM&quot;}|D/L
temperature interval per length|temperature+interval+per+length|False|temperature interval per length|deltaK/m|D/L|{&quot;ancestry&quot;:&quot;D/L.temperature interval per length&quot;,&quot;type&quot;:&quot;UM&quot;}|D/L
temperature interval per time|D%2FT|False|D/T|deltaK/s|D/T|{&quot;ancestry&quot;:&quot;D/T&quot;,&quot;type&quot;:&quot;UM&quot;}|D/T
temperature interval per time|temperature+interval+per+time|False|temperature interval per time|deltaK/s|D/T|{&quot;ancestry&quot;:&quot;D/T.temperature interval per time&quot;,&quot;type&quot;:&quot;UM&quot;}|D/T
temperature interval per pressure|DLT2%2FM|False|DLT2/M|deltaK/Pa|DLT2/M|{&quot;ancestry&quot;:&quot;DLT2/M&quot;,&quot;type&quot;:&quot;UM&quot;}|DLT2/M
temperature interval per pressure|temperature+interval+per+pressure|False|temperature interval per pressure|deltaK/Pa|DLT2/M|{&quot;ancestry&quot;:&quot;DLT2/M.temperature interval per pressure&quot;,&quot;type&quot;:&quot;UM&quot;}|DLT2/M
thermal resistance|DT3%2FL2M|False|DT3/L2M|deltaK/W|DT3/L2M|{&quot;ancestry&quot;:&quot;DT3/L2M&quot;,&quot;type&quot;:&quot;UM&quot;}|DT3/L2M
thermal resistance|thermal+resistance|False|thermal resistance|deltaK/W|DT3/L2M|{&quot;ancestry&quot;:&quot;DT3/L2M.thermal resistance&quot;,&quot;type&quot;:&quot;UM&quot;}|DT3/L2M
thermal insulance|DT3%2FM|False|DT3/M|deltaK.m2/W|DT3/M|{&quot;ancestry&quot;:&quot;DT3/M&quot;,&quot;type&quot;:&quot;UM&quot;}|DT3/M
thermal insulance|thermal+insulance|False|thermal insulance|deltaK.m2/W|DT3/M|{&quot;ancestry&quot;:&quot;DT3/M.thermal insulance&quot;,&quot;type&quot;:&quot;UM&quot;}|DT3/M
electric current|I|False|I|A|I|{&quot;ancestry&quot;:&quot;I&quot;,&quot;type&quot;:&quot;UM&quot;}|I
electric current|electric+current|False|electric current|A|I|{&quot;ancestry&quot;:&quot;I.electric current&quot;,&quot;type&quot;:&quot;UM&quot;}|I
magnetic field strength|I%2FL|False|I/L|A/m|I/L|{&quot;ancestry&quot;:&quot;I/L&quot;,&quot;type&quot;:&quot;UM&quot;}|I/L
magnetic field strength|magnetic+field+strength|False|magnetic field strength|A/m|I/L|{&quot;ancestry&quot;:&quot;I/L.magnetic field strength&quot;,&quot;type&quot;:&quot;UM&quot;}|I/L
electric current density|I%2FL2|False|I/L2|A/m2|I/L2|{&quot;ancestry&quot;:&quot;I/L2&quot;,&quot;type&quot;:&quot;UM&quot;}|I/L2
electric current density|electric+current+density|False|electric current density|A/m2|I/L2|{&quot;ancestry&quot;:&quot;I/L2.electric current density&quot;,&quot;type&quot;:&quot;UM&quot;}|I/L2
reluctance|I2T2%2FL2M|False|I2T2/L2M|1/H|I2T2/L2M|{&quot;ancestry&quot;:&quot;I2T2/L2M&quot;,&quot;type&quot;:&quot;UM&quot;}|I2T2/L2M
reluctance|reluctance|False|reluctance|1/H|I2T2/L2M|{&quot;ancestry&quot;:&quot;I2T2/L2M.reluctance&quot;,&quot;type&quot;:&quot;UM&quot;}|I2T2/L2M
electric conductance|I2T3%2FL2M|False|I2T3/L2M|S|I2T3/L2M|{&quot;ancestry&quot;:&quot;I2T3/L2M&quot;,&quot;type&quot;:&quot;UM&quot;}|I2T3/L2M
electric conductance|electric+conductance|False|electric conductance|S|I2T3/L2M|{&quot;ancestry&quot;:&quot;I2T3/L2M.electric conductance&quot;,&quot;type&quot;:&quot;UM&quot;}|I2T3/L2M
electric conductivity|I2T3%2FL3M|False|I2T3/L3M|S/m|I2T3/L3M|{&quot;ancestry&quot;:&quot;I2T3/L3M&quot;,&quot;type&quot;:&quot;UM&quot;}|I2T3/L3M
electric conductivity|electric+conductivity|False|electric conductivity|S/m|I2T3/L3M|{&quot;ancestry&quot;:&quot;I2T3/L3M.electric conductivity&quot;,&quot;type&quot;:&quot;UM&quot;}|I2T3/L3M
capacitance|I2T4%2FL2M|False|I2T4/L2M|F|I2T4/L2M|{&quot;ancestry&quot;:&quot;I2T4/L2M&quot;,&quot;type&quot;:&quot;UM&quot;}|I2T4/L2M
capacitance|capacitance|False|capacitance|F|I2T4/L2M|{&quot;ancestry&quot;:&quot;I2T4/L2M.capacitance&quot;,&quot;type&quot;:&quot;UM&quot;}|I2T4/L2M
permittivity|I2T4%2FL3M|False|I2T4/L3M|F/m|I2T4/L3M|{&quot;ancestry&quot;:&quot;I2T4/L3M&quot;,&quot;type&quot;:&quot;UM&quot;}|I2T4/L3M
permittivity|permittivity|False|permittivity|F/m|I2T4/L3M|{&quot;ancestry&quot;:&quot;I2T4/L3M.permittivity&quot;,&quot;type&quot;:&quot;UM&quot;}|I2T4/L3M
electromagnetic moment|IL2|False|IL2|A.m2|IL2|{&quot;ancestry&quot;:&quot;IL2&quot;,&quot;type&quot;:&quot;UM&quot;}|IL2
electromagnetic moment|electromagnetic+moment|False|electromagnetic moment|A.m2|IL2|{&quot;ancestry&quot;:&quot;IL2.electromagnetic moment&quot;,&quot;type&quot;:&quot;UM&quot;}|IL2
dipole moment|ILT|False|ILT|C.m|ILT|{&quot;ancestry&quot;:&quot;ILT&quot;,&quot;type&quot;:&quot;UM&quot;}|ILT
dipole moment|dipole+moment|False|dipole moment|C.m|ILT|{&quot;ancestry&quot;:&quot;ILT.dipole moment&quot;,&quot;type&quot;:&quot;UM&quot;}|ILT
electric charge|IT|False|IT|C|IT|{&quot;ancestry&quot;:&quot;IT&quot;,&quot;type&quot;:&quot;UM&quot;}|IT
electric charge|electric+charge|False|electric charge|C|IT|{&quot;ancestry&quot;:&quot;IT.electric charge&quot;,&quot;type&quot;:&quot;UM&quot;}|IT
electric charge per area|IT%2FL2|False|IT/L2|C/m2|IT/L2|{&quot;ancestry&quot;:&quot;IT/L2&quot;,&quot;type&quot;:&quot;UM&quot;}|IT/L2
electric charge per area|electric+charge+per+area|False|electric charge per area|C/m2|IT/L2|{&quot;ancestry&quot;:&quot;IT/L2.electric charge per area&quot;,&quot;type&quot;:&quot;UM&quot;}|IT/L2
electric charge per volume|IT%2FL3|False|IT/L3|C/m3|IT/L3|{&quot;ancestry&quot;:&quot;IT/L3&quot;,&quot;type&quot;:&quot;UM&quot;}|IT/L3
electric charge per volume|electric+charge+per+volume|False|electric charge per volume|C/m3|IT/L3|{&quot;ancestry&quot;:&quot;IT/L3.electric charge per volume&quot;,&quot;type&quot;:&quot;UM&quot;}|IT/L3
electric charge per mass|IT%2FM|False|IT/M|C/kg|IT/M|{&quot;ancestry&quot;:&quot;IT/M&quot;,&quot;type&quot;:&quot;UM&quot;}|IT/M
electric charge per mass|electric+charge+per+mass|False|electric charge per mass|C/kg|IT/M|{&quot;ancestry&quot;:&quot;IT/M.electric charge per mass&quot;,&quot;type&quot;:&quot;UM&quot;}|IT/M
reciprocal electric potential difference|IT3%2FL2M|False|IT3/L2M|1/V|IT3/L2M|{&quot;ancestry&quot;:&quot;IT3/L2M&quot;,&quot;type&quot;:&quot;UM&quot;}|IT3/L2M
reciprocal electric potential difference|reciprocal+electric+potential+difference|False|reciprocal electric potential difference|1/V|IT3/L2M|{&quot;ancestry&quot;:&quot;IT3/L2M.reciprocal electric potential difference&quot;,&quot;type&quot;:&quot;UM&quot;}|IT3/L2M
luminous intensity|J|False|J|cd|J|{&quot;ancestry&quot;:&quot;J&quot;,&quot;type&quot;:&quot;UM&quot;}|J
luminous intensity|luminous+intensity|False|luminous intensity|cd|J|{&quot;ancestry&quot;:&quot;J.luminous intensity&quot;,&quot;type&quot;:&quot;UM&quot;}|J
luminance|J%2FL2|False|J/L2|cd/m2|J/L2|{&quot;ancestry&quot;:&quot;J/L2&quot;,&quot;type&quot;:&quot;UM&quot;}|J/L2
luminance|luminance|False|luminance|cd/m2|J/L2|{&quot;ancestry&quot;:&quot;J/L2.luminance&quot;,&quot;type&quot;:&quot;UM&quot;}|J/L2
luminous flux|JS|False|JS|lm|JS|{&quot;ancestry&quot;:&quot;JS&quot;,&quot;type&quot;:&quot;UM&quot;}|JS
luminous flux|luminous+flux|False|luminous flux|lm|JS|{&quot;ancestry&quot;:&quot;JS.luminous flux&quot;,&quot;type&quot;:&quot;UM&quot;}|JS
illuminance|JS%2FL2|False|JS/L2|lx|JS/L2|{&quot;ancestry&quot;:&quot;JS/L2&quot;,&quot;type&quot;:&quot;UM&quot;}|JS/L2
illuminance|illuminance|False|illuminance|lx|JS/L2|{&quot;ancestry&quot;:&quot;JS/L2.illuminance&quot;,&quot;type&quot;:&quot;UM&quot;}|JS/L2
quantity of light|JST|False|JST|lm.s|JST|{&quot;ancestry&quot;:&quot;JST&quot;,&quot;type&quot;:&quot;UM&quot;}|JST
quantity of light|quantity+of+light|False|quantity of light|lm.s|JST|{&quot;ancestry&quot;:&quot;JST.quantity of light&quot;,&quot;type&quot;:&quot;UM&quot;}|JST
light exposure|JST%2FL2|False|JST/L2|lx.s|JST/L2|{&quot;ancestry&quot;:&quot;JST/L2&quot;,&quot;type&quot;:&quot;UM&quot;}|JST/L2
light exposure|light+exposure|False|light exposure|lx.s|JST/L2|{&quot;ancestry&quot;:&quot;JST/L2.light exposure&quot;,&quot;type&quot;:&quot;UM&quot;}|JST/L2
luminous efficacy|JST3%2FL2M|False|JST3/L2M|lm/W|JST3/L2M|{&quot;ancestry&quot;:&quot;JST3/L2M&quot;,&quot;type&quot;:&quot;UM&quot;}|JST3/L2M
luminous efficacy|luminous+efficacy|False|luminous efficacy|lm/W|JST3/L2M|{&quot;ancestry&quot;:&quot;JST3/L2M.luminous efficacy&quot;,&quot;type&quot;:&quot;UM&quot;}|JST3/L2M
thermodynamic temperature|K|False|K|K|K|{&quot;ancestry&quot;:&quot;K&quot;,&quot;type&quot;:&quot;UM&quot;}|K
thermodynamic temperature|thermodynamic+temperature|False|thermodynamic temperature|K|K|{&quot;ancestry&quot;:&quot;K.thermodynamic temperature&quot;,&quot;type&quot;:&quot;UM&quot;}|K
length|L|False|L|m|L|{&quot;ancestry&quot;:&quot;L&quot;,&quot;type&quot;:&quot;UM&quot;}|L
length|length|False|length|m|L|{&quot;ancestry&quot;:&quot;L.length&quot;,&quot;type&quot;:&quot;UM&quot;}|L
length per temperature|L%2FD|False|L/D|m/deltaK|L/D|{&quot;ancestry&quot;:&quot;L/D&quot;,&quot;type&quot;:&quot;UM&quot;}|L/D
length per temperature|length+per+temperature|False|length per temperature|m/deltaK|L/D|{&quot;ancestry&quot;:&quot;L/D.length per temperature&quot;,&quot;type&quot;:&quot;UM&quot;}|L/D
length per mass|L%2FM|False|L/M|m/kg|L/M|{&quot;ancestry&quot;:&quot;L/M&quot;,&quot;type&quot;:&quot;UM&quot;}|L/M
length per mass|length+per+mass|False|length per mass|m/kg|L/M|{&quot;ancestry&quot;:&quot;L/M.length per mass&quot;,&quot;type&quot;:&quot;UM&quot;}|L/M
length per time|L%2FT|False|L/T|m/s|L/T|{&quot;ancestry&quot;:&quot;L/T&quot;,&quot;type&quot;:&quot;UM&quot;}|L/T
length per time|length+per+time|False|length per time|m/s|L/T|{&quot;ancestry&quot;:&quot;L/T.length per time&quot;,&quot;type&quot;:&quot;UM&quot;}|L/T
linear acceleration|L%2FT2|False|L/T2|m/s2|L/T2|{&quot;ancestry&quot;:&quot;L/T2&quot;,&quot;type&quot;:&quot;UM&quot;}|L/T2
linear acceleration|linear+acceleration|False|linear acceleration|m/s2|L/T2|{&quot;ancestry&quot;:&quot;L/T2.linear acceleration&quot;,&quot;type&quot;:&quot;UM&quot;}|L/T2
area|L2|False|L2|m2|L2|{&quot;ancestry&quot;:&quot;L2&quot;,&quot;type&quot;:&quot;UM&quot;}|L2
area|area|False|area|m2|L2|{&quot;ancestry&quot;:&quot;L2.area&quot;,&quot;type&quot;:&quot;UM&quot;}|L2
specific heat capacity|L2%2FDT2|False|L2/DT2|J/(kg.deltaK)|L2/DT2|{&quot;ancestry&quot;:&quot;L2/DT2&quot;,&quot;type&quot;:&quot;UM&quot;}|L2/DT2
specific heat capacity|specific+heat+capacity|False|specific heat capacity|J/(kg.deltaK)|L2/DT2|{&quot;ancestry&quot;:&quot;L2/DT2.specific heat capacity&quot;,&quot;type&quot;:&quot;UM&quot;}|L2/DT2
area per mass|L2%2FM|False|L2/M|m2/kg|L2/M|{&quot;ancestry&quot;:&quot;L2/M&quot;,&quot;type&quot;:&quot;UM&quot;}|L2/M
area per mass|area+per+mass|False|area per mass|m2/kg|L2/M|{&quot;ancestry&quot;:&quot;L2/M.area per mass&quot;,&quot;type&quot;:&quot;UM&quot;}|L2/M
area per amount of substance|L2%2FN|False|L2/N|m2/mol|L2/N|{&quot;ancestry&quot;:&quot;L2/N&quot;,&quot;type&quot;:&quot;UM&quot;}|L2/N
area per amount of substance|area+per+amount+of+substance|False|area per amount of substance|m2/mol|L2/N|{&quot;ancestry&quot;:&quot;L2/N.area per amount of substance&quot;,&quot;type&quot;:&quot;UM&quot;}|L2/N
area per time|L2%2FT|False|L2/T|m2/s|L2/T|{&quot;ancestry&quot;:&quot;L2/T&quot;,&quot;type&quot;:&quot;UM&quot;}|L2/T
area per time|area+per+time|False|area per time|m2/s|L2/T|{&quot;ancestry&quot;:&quot;L2/T.area per time&quot;,&quot;type&quot;:&quot;UM&quot;}|L2/T
energy per mass|L2%2FT2|False|L2/T2|J/kg|L2/T2|{&quot;ancestry&quot;:&quot;L2/T2&quot;,&quot;type&quot;:&quot;UM&quot;}|L2/T2
energy per mass|energy+per+mass|False|energy per mass|J/kg|L2/T2|{&quot;ancestry&quot;:&quot;L2/T2.energy per mass&quot;,&quot;type&quot;:&quot;UM&quot;}|L2/T2
(energy per mass) per time|L2%2FT3|False|L2/T3|Sv/s|L2/T3|{&quot;ancestry&quot;:&quot;L2/T3&quot;,&quot;type&quot;:&quot;UM&quot;}|L2/T3
(energy per mass) per time|%28energy+per+mass%29+per+time|False|(energy per mass) per time|Sv/s|L2/T3|{&quot;ancestry&quot;:&quot;L2/T3.(energy per mass) per time&quot;,&quot;type&quot;:&quot;UM&quot;}|L2/T3
moment of inertia|L2M|False|L2M|kg.m2|L2M|{&quot;ancestry&quot;:&quot;L2M&quot;,&quot;type&quot;:&quot;UM&quot;}|L2M
moment of inertia|moment+of+inertia|False|moment of inertia|kg.m2|L2M|{&quot;ancestry&quot;:&quot;L2M.moment of inertia&quot;,&quot;type&quot;:&quot;UM&quot;}|L2M
molar heat capacity|L2M%2FDNT2|False|L2M/DNT2|J/(mol.deltaK)|L2M/DNT2|{&quot;ancestry&quot;:&quot;L2M/DNT2&quot;,&quot;type&quot;:&quot;UM&quot;}|L2M/DNT2
molar heat capacity|molar+heat+capacity|False|molar heat capacity|J/(mol.deltaK)|L2M/DNT2|{&quot;ancestry&quot;:&quot;L2M/DNT2.molar heat capacity&quot;,&quot;type&quot;:&quot;UM&quot;}|L2M/DNT2
heat capacity|L2M%2FDT2|False|L2M/DT2|J/deltaK|L2M/DT2|{&quot;ancestry&quot;:&quot;L2M/DT2&quot;,&quot;type&quot;:&quot;UM&quot;}|L2M/DT2
heat capacity|heat+capacity|False|heat capacity|J/deltaK|L2M/DT2|{&quot;ancestry&quot;:&quot;L2M/DT2.heat capacity&quot;,&quot;type&quot;:&quot;UM&quot;}|L2M/DT2
thermal conductance|L2M%2FDT3|False|L2M/DT3|W/deltaK|L2M/DT3|{&quot;ancestry&quot;:&quot;L2M/DT3&quot;,&quot;type&quot;:&quot;UM&quot;}|L2M/DT3
thermal conductance|thermal+conductance|False|thermal conductance|W/deltaK|L2M/DT3|{&quot;ancestry&quot;:&quot;L2M/DT3.thermal conductance&quot;,&quot;type&quot;:&quot;UM&quot;}|L2M/DT3
inductance|L2M%2FI2T2|False|L2M/I2T2|H|L2M/I2T2|{&quot;ancestry&quot;:&quot;L2M/I2T2&quot;,&quot;type&quot;:&quot;UM&quot;}|L2M/I2T2
inductance|inductance|False|inductance|H|L2M/I2T2|{&quot;ancestry&quot;:&quot;L2M/I2T2.inductance&quot;,&quot;type&quot;:&quot;UM&quot;}|L2M/I2T2
electric resistance|L2M%2FI2T3|False|L2M/I2T3|ohm|L2M/I2T3|{&quot;ancestry&quot;:&quot;L2M/I2T3&quot;,&quot;type&quot;:&quot;UM&quot;}|L2M/I2T3
electric resistance|electric+resistance|False|electric resistance|ohm|L2M/I2T3|{&quot;ancestry&quot;:&quot;L2M/I2T3.electric resistance&quot;,&quot;type&quot;:&quot;UM&quot;}|L2M/I2T3
magnetic flux|L2M%2FIT2|False|L2M/IT2|Wb|L2M/IT2|{&quot;ancestry&quot;:&quot;L2M/IT2&quot;,&quot;type&quot;:&quot;UM&quot;}|L2M/IT2
magnetic flux|magnetic+flux|False|magnetic flux|Wb|L2M/IT2|{&quot;ancestry&quot;:&quot;L2M/IT2.magnetic flux&quot;,&quot;type&quot;:&quot;UM&quot;}|L2M/IT2
electric potential difference|L2M%2FIT3|False|L2M/IT3|V|L2M/IT3|{&quot;ancestry&quot;:&quot;L2M/IT3&quot;,&quot;type&quot;:&quot;UM&quot;}|L2M/IT3
electric potential difference|electric+potential+difference|False|electric potential difference|V|L2M/IT3|{&quot;ancestry&quot;:&quot;L2M/IT3.electric potential difference&quot;,&quot;type&quot;:&quot;UM&quot;}|L2M/IT3
molar energy|L2M%2FNT2|False|L2M/NT2|J/mol|L2M/NT2|{&quot;ancestry&quot;:&quot;L2M/NT2&quot;,&quot;type&quot;:&quot;UM&quot;}|L2M/NT2
molar energy|molar+energy|False|molar energy|J/mol|L2M/NT2|{&quot;ancestry&quot;:&quot;L2M/NT2.molar energy&quot;,&quot;type&quot;:&quot;UM&quot;}|L2M/NT2
radiant intensity|L2M%2FST3|False|L2M/ST3|W/sr|L2M/ST3|{&quot;ancestry&quot;:&quot;L2M/ST3&quot;,&quot;type&quot;:&quot;UM&quot;}|L2M/ST3
radiant intensity|radiant+intensity|False|radiant intensity|W/sr|L2M/ST3|{&quot;ancestry&quot;:&quot;L2M/ST3.radiant intensity&quot;,&quot;type&quot;:&quot;UM&quot;}|L2M/ST3
energy|L2M%2FT2|False|L2M/T2|J|L2M/T2|{&quot;ancestry&quot;:&quot;L2M/T2&quot;,&quot;type&quot;:&quot;UM&quot;}|L2M/T2
energy|energy|False|energy|J|L2M/T2|{&quot;ancestry&quot;:&quot;L2M/T2.energy&quot;,&quot;type&quot;:&quot;UM&quot;}|L2M/T2
energy per time|L2M%2FT3|False|L2M/T3|W|L2M/T3|{&quot;ancestry&quot;:&quot;L2M/T3&quot;,&quot;type&quot;:&quot;UM&quot;}|L2M/T3
energy per time|energy+per+time|False|energy per time|W|L2M/T3|{&quot;ancestry&quot;:&quot;L2M/T3.energy per time&quot;,&quot;type&quot;:&quot;UM&quot;}|L2M/T3
length per pressure|L2T2%2FM|False|L2T2/M|m/Pa|L2T2/M|{&quot;ancestry&quot;:&quot;L2T2/M&quot;,&quot;type&quot;:&quot;UM&quot;}|L2T2/M
length per pressure|length+per+pressure|False|length per pressure|m/Pa|L2T2/M|{&quot;ancestry&quot;:&quot;L2T2/M.length per pressure&quot;,&quot;type&quot;:&quot;UM&quot;}|L2T2/M
volume|L3|False|L3|m3|L3|{&quot;ancestry&quot;:&quot;L3&quot;,&quot;type&quot;:&quot;UM&quot;}|L3
volume|volume|False|volume|m3|L3|{&quot;ancestry&quot;:&quot;L3.volume&quot;,&quot;type&quot;:&quot;UM&quot;}|L3
volume per rotation|L3%2FA|False|L3/A|m3/rad|L3/A|{&quot;ancestry&quot;:&quot;L3/A&quot;,&quot;type&quot;:&quot;UM&quot;}|L3/A
volume per rotation|volume+per+rotation|False|volume per rotation|m3/rad|L3/A|{&quot;ancestry&quot;:&quot;L3/A.volume per rotation&quot;,&quot;type&quot;:&quot;UM&quot;}|L3/A
volume per mass|L3%2FM|False|L3/M|m3/kg|L3/M|{&quot;ancestry&quot;:&quot;L3/M&quot;,&quot;type&quot;:&quot;UM&quot;}|L3/M
volume per mass|volume+per+mass|False|volume per mass|m3/kg|L3/M|{&quot;ancestry&quot;:&quot;L3/M.volume per mass&quot;,&quot;type&quot;:&quot;UM&quot;}|L3/M
molar volume|L3%2FN|False|L3/N|m3/mol|L3/N|{&quot;ancestry&quot;:&quot;L3/N&quot;,&quot;type&quot;:&quot;UM&quot;}|L3/N
molar volume|molar+volume|False|molar volume|m3/mol|L3/N|{&quot;ancestry&quot;:&quot;L3/N.molar volume&quot;,&quot;type&quot;:&quot;UM&quot;}|L3/N
volume per time|L3%2FT|False|L3/T|m3/s|L3/T|{&quot;ancestry&quot;:&quot;L3/T&quot;,&quot;type&quot;:&quot;UM&quot;}|L3/T
volume per time|volume+per+time|False|volume per time|m3/s|L3/T|{&quot;ancestry&quot;:&quot;L3/T.volume per time&quot;,&quot;type&quot;:&quot;UM&quot;}|L3/T
(volume per time) per time|L3%2FT2|False|L3/T2|m3/s2|L3/T2|{&quot;ancestry&quot;:&quot;L3/T2&quot;,&quot;type&quot;:&quot;UM&quot;}|L3/T2
(volume per time) per time|%28volume+per+time%29+per+time|False|(volume per time) per time|m3/s2|L3/T2|{&quot;ancestry&quot;:&quot;L3/T2.(volume per time) per time&quot;,&quot;type&quot;:&quot;UM&quot;}|L3/T2
electrical resistivity|L3M%2FI2T3|False|L3M/I2T3|ohm.m|L3M/I2T3|{&quot;ancestry&quot;:&quot;L3M/I2T3&quot;,&quot;type&quot;:&quot;UM&quot;}|L3M/I2T3
electrical resistivity|electrical+resistivity|False|electrical resistivity|ohm.m|L3M/I2T3|{&quot;ancestry&quot;:&quot;L3M/I2T3.electrical resistivity&quot;,&quot;type&quot;:&quot;UM&quot;}|L3M/I2T3
magnetic dipole moment|L3M%2FIT2|False|L3M/IT2|Wb.m|L3M/IT2|{&quot;ancestry&quot;:&quot;L3M/IT2&quot;,&quot;type&quot;:&quot;UM&quot;}|L3M/IT2
magnetic dipole moment|magnetic+dipole+moment|False|magnetic dipole moment|Wb.m|L3M/IT2|{&quot;ancestry&quot;:&quot;L3M/IT2.magnetic dipole moment&quot;,&quot;type&quot;:&quot;UM&quot;}|L3M/IT2
force area|L3M%2FT2|False|L3M/T2|N.m2|L3M/T2|{&quot;ancestry&quot;:&quot;L3M/T2&quot;,&quot;type&quot;:&quot;UM&quot;}|L3M/T2
force area|force+area|False|force area|N.m2|L3M/T2|{&quot;ancestry&quot;:&quot;L3M/T2.force area&quot;,&quot;type&quot;:&quot;UM&quot;}|L3M/T2
(volume per time) per (pressure length)|L3T%2FM|False|L3T/M|m2/(Pa.s)|L3T/M|{&quot;ancestry&quot;:&quot;L3T/M&quot;,&quot;type&quot;:&quot;UM&quot;}|L3T/M
(volume per time) per (pressure length)|%28volume+per+time%29+per+%28pressure+length%29|False|(volume per time) per (pressure length)|m2/(Pa.s)|L3T/M|{&quot;ancestry&quot;:&quot;L3T/M.(volume per time) per (pressure length)&quot;,&quot;type&quot;:&quot;UM&quot;}|L3T/M
second moment of area|L4|False|L4|m4|L4|{&quot;ancestry&quot;:&quot;L4&quot;,&quot;type&quot;:&quot;UM&quot;}|L4
second moment of area|second+moment+of+area|False|second moment of area|m4|L4|{&quot;ancestry&quot;:&quot;L4.second moment of area&quot;,&quot;type&quot;:&quot;UM&quot;}|L4
(volume per time) length|L4%2FT|False|L4/T|m4/s|L4/T|{&quot;ancestry&quot;:&quot;L4/T&quot;,&quot;type&quot;:&quot;UM&quot;}|L4/T
(volume per time) length|%28volume+per+time%29+length|False|(volume per time) length|m4/s|L4/T|{&quot;ancestry&quot;:&quot;L4/T.(volume per time) length&quot;,&quot;type&quot;:&quot;UM&quot;}|L4/T
(volume per time) per pressure|L4T%2FM|False|L4T/M|m3/(Pa.s)|L4T/M|{&quot;ancestry&quot;:&quot;L4T/M&quot;,&quot;type&quot;:&quot;UM&quot;}|L4T/M
(volume per time) per pressure|%28volume+per+time%29+per+pressure|False|(volume per time) per pressure|m3/(Pa.s)|L4T/M|{&quot;ancestry&quot;:&quot;L4T/M.(volume per time) per pressure&quot;,&quot;type&quot;:&quot;UM&quot;}|L4T/M
volume per pressure|L4T2%2FM|False|L4T2/M|m3/Pa|L4T2/M|{&quot;ancestry&quot;:&quot;L4T2/M&quot;,&quot;type&quot;:&quot;UM&quot;}|L4T2/M
volume per pressure|volume+per+pressure|False|volume per pressure|m3/Pa|L4T2/M|{&quot;ancestry&quot;:&quot;L4T2/M.volume per pressure&quot;,&quot;type&quot;:&quot;UM&quot;}|L4T2/M
mass length|LM|False|LM|kg.m|LM|{&quot;ancestry&quot;:&quot;LM&quot;,&quot;type&quot;:&quot;UM&quot;}|LM
mass length|mass+length|False|mass length|kg.m|LM|{&quot;ancestry&quot;:&quot;LM.mass length&quot;,&quot;type&quot;:&quot;UM&quot;}|LM
thermal conductivity|LM%2FDT3|False|LM/DT3|W/(m.deltaK)|LM/DT3|{&quot;ancestry&quot;:&quot;LM/DT3&quot;,&quot;type&quot;:&quot;UM&quot;}|LM/DT3
thermal conductivity|thermal+conductivity|False|thermal conductivity|W/(m.deltaK)|LM/DT3|{&quot;ancestry&quot;:&quot;LM/DT3.thermal conductivity&quot;,&quot;type&quot;:&quot;UM&quot;}|LM/DT3
magnetic permeability|LM%2FI2T2|False|LM/I2T2|H/m|LM/I2T2|{&quot;ancestry&quot;:&quot;LM/I2T2&quot;,&quot;type&quot;:&quot;UM&quot;}|LM/I2T2
magnetic permeability|magnetic+permeability|False|magnetic permeability|H/m|LM/I2T2|{&quot;ancestry&quot;:&quot;LM/I2T2.magnetic permeability&quot;,&quot;type&quot;:&quot;UM&quot;}|LM/I2T2
electric resistance per length|LM%2FI2T3|False|LM/I2T3|ohm/m|LM/I2T3|{&quot;ancestry&quot;:&quot;LM/I2T3&quot;,&quot;type&quot;:&quot;UM&quot;}|LM/I2T3
electric resistance per length|electric+resistance+per+length|False|electric resistance per length|ohm/m|LM/I2T3|{&quot;ancestry&quot;:&quot;LM/I2T3.electric resistance per length&quot;,&quot;type&quot;:&quot;UM&quot;}|LM/I2T3
magnetic vector potential|LM%2FIT2|False|LM/IT2|Wb/m|LM/IT2|{&quot;ancestry&quot;:&quot;LM/IT2&quot;,&quot;type&quot;:&quot;UM&quot;}|LM/IT2
magnetic vector potential|magnetic+vector+potential|False|magnetic vector potential|Wb/m|LM/IT2|{&quot;ancestry&quot;:&quot;LM/IT2.magnetic vector potential&quot;,&quot;type&quot;:&quot;UM&quot;}|LM/IT2
electric field strength|LM%2FIT3|False|LM/IT3|V/m|LM/IT3|{&quot;ancestry&quot;:&quot;LM/IT3&quot;,&quot;type&quot;:&quot;UM&quot;}|LM/IT3
electric field strength|electric+field+strength|False|electric field strength|V/m|LM/IT3|{&quot;ancestry&quot;:&quot;LM/IT3.electric field strength&quot;,&quot;type&quot;:&quot;UM&quot;}|LM/IT3
momentum|LM%2FT|False|LM/T|kg.m/s|LM/T|{&quot;ancestry&quot;:&quot;LM/T&quot;,&quot;type&quot;:&quot;UM&quot;}|LM/T
momentum|momentum|False|momentum|kg.m/s|LM/T|{&quot;ancestry&quot;:&quot;LM/T.momentum&quot;,&quot;type&quot;:&quot;UM&quot;}|LM/T
force|LM%2FT2|False|LM/T2|N|LM/T2|{&quot;ancestry&quot;:&quot;LM/T2&quot;,&quot;type&quot;:&quot;UM&quot;}|LM/T2
force|force|False|force|N|LM/T2|{&quot;ancestry&quot;:&quot;LM/T2.force&quot;,&quot;type&quot;:&quot;UM&quot;}|LM/T2
reciprocal pressure|LT2%2FM|False|LT2/M|1/Pa|LT2/M|{&quot;ancestry&quot;:&quot;LT2/M&quot;,&quot;type&quot;:&quot;UM&quot;}|LT2/M
reciprocal pressure|reciprocal+pressure|False|reciprocal pressure|1/Pa|LT2/M|{&quot;ancestry&quot;:&quot;LT2/M.reciprocal pressure&quot;,&quot;type&quot;:&quot;UM&quot;}|LT2/M
mass|M|False|M|kg|M|{&quot;ancestry&quot;:&quot;M&quot;,&quot;type&quot;:&quot;UM&quot;}|M
mass|mass|False|mass|kg|M|{&quot;ancestry&quot;:&quot;M.mass&quot;,&quot;type&quot;:&quot;UM&quot;}|M
volumetric heat transfer coefficient|M%2FDLT3|False|M/DLT3|W/(m3.deltaK)|M/DLT3|{&quot;ancestry&quot;:&quot;M/DLT3&quot;,&quot;type&quot;:&quot;UM&quot;}|M/DLT3
volumetric heat transfer coefficient|volumetric+heat+transfer+coefficient|False|volumetric heat transfer coefficient|W/(m3.deltaK)|M/DLT3|{&quot;ancestry&quot;:&quot;M/DLT3.volumetric heat transfer coefficient&quot;,&quot;type&quot;:&quot;UM&quot;}|M/DLT3
heat transfer coefficient|M%2FDT3|False|M/DT3|W/(m2.deltaK)|M/DT3|{&quot;ancestry&quot;:&quot;M/DT3&quot;,&quot;type&quot;:&quot;UM&quot;}|M/DT3
heat transfer coefficient|heat+transfer+coefficient|False|heat transfer coefficient|W/(m2.deltaK)|M/DT3|{&quot;ancestry&quot;:&quot;M/DT3.heat transfer coefficient&quot;,&quot;type&quot;:&quot;UM&quot;}|M/DT3
magnetic flux density per length|M%2FILT2|False|M/ILT2|T/m|M/ILT2|{&quot;ancestry&quot;:&quot;M/ILT2&quot;,&quot;type&quot;:&quot;UM&quot;}|M/ILT2
magnetic flux density per length|magnetic+flux+density+per+length|False|magnetic flux density per length|T/m|M/ILT2|{&quot;ancestry&quot;:&quot;M/ILT2.magnetic flux density per length&quot;,&quot;type&quot;:&quot;UM&quot;}|M/ILT2
magnetic flux density|M%2FIT2|False|M/IT2|T|M/IT2|{&quot;ancestry&quot;:&quot;M/IT2&quot;,&quot;type&quot;:&quot;UM&quot;}|M/IT2
magnetic flux density|magnetic+flux+density|False|magnetic flux density|T|M/IT2|{&quot;ancestry&quot;:&quot;M/IT2.magnetic flux density&quot;,&quot;type&quot;:&quot;UM&quot;}|M/IT2
mass per length|M%2FL|False|M/L|kg/m|M/L|{&quot;ancestry&quot;:&quot;M/L&quot;,&quot;type&quot;:&quot;UM&quot;}|M/L
mass per length|mass+per+length|False|mass per length|kg/m|M/L|{&quot;ancestry&quot;:&quot;M/L.mass per length&quot;,&quot;type&quot;:&quot;UM&quot;}|M/L
mass per area|M%2FL2|False|M/L2|kg/m2|M/L2|{&quot;ancestry&quot;:&quot;M/L2&quot;,&quot;type&quot;:&quot;UM&quot;}|M/L2
mass per area|mass+per+area|False|mass per area|kg/m2|M/L2|{&quot;ancestry&quot;:&quot;M/L2.mass per area&quot;,&quot;type&quot;:&quot;UM&quot;}|M/L2
(mass per time) per area|M%2FL2T|False|M/L2T|kg/(m2.s)|M/L2T|{&quot;ancestry&quot;:&quot;M/L2T&quot;,&quot;type&quot;:&quot;UM&quot;}|M/L2T
(mass per time) per area|%28mass+per+time%29+per+area|False|(mass per time) per area|kg/(m2.s)|M/L2T|{&quot;ancestry&quot;:&quot;M/L2T.(mass per time) per area&quot;,&quot;type&quot;:&quot;UM&quot;}|M/L2T
force per volume|M%2FL2T2|False|M/L2T2|N/m3|M/L2T2|{&quot;ancestry&quot;:&quot;M/L2T2&quot;,&quot;type&quot;:&quot;UM&quot;}|M/L2T2
force per volume|force+per+volume|False|force per volume|N/m3|M/L2T2|{&quot;ancestry&quot;:&quot;M/L2T2.force per volume&quot;,&quot;type&quot;:&quot;UM&quot;}|M/L2T2
mass per volume|M%2FL3|False|M/L3|kg/m3|M/L3|{&quot;ancestry&quot;:&quot;M/L3&quot;,&quot;type&quot;:&quot;UM&quot;}|M/L3
mass per volume|mass+per+volume|False|mass per volume|kg/m3|M/L3|{&quot;ancestry&quot;:&quot;M/L3.mass per volume&quot;,&quot;type&quot;:&quot;UM&quot;}|M/L3
(mass per volume) per length|M%2FL4|False|M/L4|kg/m4|M/L4|{&quot;ancestry&quot;:&quot;M/L4&quot;,&quot;type&quot;:&quot;UM&quot;}|M/L4
(mass per volume) per length|%28mass+per+volume%29+per+length|False|(mass per volume) per length|kg/m4|M/L4|{&quot;ancestry&quot;:&quot;M/L4.(mass per volume) per length&quot;,&quot;type&quot;:&quot;UM&quot;}|M/L4
pressure time per volume|M%2FL4T|False|M/L4T|Pa.s/m3|M/L4T|{&quot;ancestry&quot;:&quot;M/L4T&quot;,&quot;type&quot;:&quot;UM&quot;}|M/L4T
pressure time per volume|pressure+time+per+volume|False|pressure time per volume|Pa.s/m3|M/L4T|{&quot;ancestry&quot;:&quot;M/L4T.pressure time per volume&quot;,&quot;type&quot;:&quot;UM&quot;}|M/L4T
pressure per volume|M%2FL4T2|False|M/L4T2|Pa/m3|M/L4T2|{&quot;ancestry&quot;:&quot;M/L4T2&quot;,&quot;type&quot;:&quot;UM&quot;}|M/L4T2
pressure per volume|pressure+per+volume|False|pressure per volume|Pa/m3|M/L4T2|{&quot;ancestry&quot;:&quot;M/L4T2.pressure per volume&quot;,&quot;type&quot;:&quot;UM&quot;}|M/L4T2
(mass per time) per length|M%2FLT|False|M/LT|Pa.s|M/LT|{&quot;ancestry&quot;:&quot;M/LT&quot;,&quot;type&quot;:&quot;UM&quot;}|M/LT
(mass per time) per length|%28mass+per+time%29+per+length|False|(mass per time) per length|kg/(m.s)|M/LT|{&quot;ancestry&quot;:&quot;M/LT.(mass per time) per length&quot;,&quot;type&quot;:&quot;UM&quot;}|M/LT
energy per volume|M%2FLT2|False|M/LT2|J/m3|M/LT2|{&quot;ancestry&quot;:&quot;M/LT2&quot;,&quot;type&quot;:&quot;UM&quot;}|M/LT2
energy per volume|energy+per+volume|False|energy per volume|J/m3|M/LT2|{&quot;ancestry&quot;:&quot;M/LT2.energy per volume&quot;,&quot;type&quot;:&quot;UM&quot;}|M/LT2
power per volume|M%2FLT3|False|M/LT3|W/m3|M/LT3|{&quot;ancestry&quot;:&quot;M/LT3&quot;,&quot;type&quot;:&quot;UM&quot;}|M/LT3
power per volume|power+per+volume|False|power per volume|W/m3|M/LT3|{&quot;ancestry&quot;:&quot;M/LT3.power per volume&quot;,&quot;type&quot;:&quot;UM&quot;}|M/LT3
mass per amount of substance|M%2FN|False|M/N|kg/mol|M/N|{&quot;ancestry&quot;:&quot;M/N&quot;,&quot;type&quot;:&quot;UM&quot;}|M/N
mass per amount of substance|mass+per+amount+of+substance|False|mass per amount of substance|kg/mol|M/N|{&quot;ancestry&quot;:&quot;M/N.mass per amount of substance&quot;,&quot;type&quot;:&quot;UM&quot;}|M/N
radiance|M%2FST3|False|M/ST3|W/(m2.sr)|M/ST3|{&quot;ancestry&quot;:&quot;M/ST3&quot;,&quot;type&quot;:&quot;UM&quot;}|M/ST3
radiance|radiance|False|radiance|W/(m2.sr)|M/ST3|{&quot;ancestry&quot;:&quot;M/ST3.radiance&quot;,&quot;type&quot;:&quot;UM&quot;}|M/ST3
mass per time|M%2FT|False|M/T|kg/s|M/T|{&quot;ancestry&quot;:&quot;M/T&quot;,&quot;type&quot;:&quot;UM&quot;}|M/T
mass per time|mass+per+time|False|mass per time|kg/s|M/T|{&quot;ancestry&quot;:&quot;M/T.mass per time&quot;,&quot;type&quot;:&quot;UM&quot;}|M/T
energy per area|M%2FT2|False|M/T2|N/m|M/T2|{&quot;ancestry&quot;:&quot;M/T2&quot;,&quot;type&quot;:&quot;UM&quot;}|M/T2
energy per area|energy+per+area|False|energy per area|J/m2|M/T2|{&quot;ancestry&quot;:&quot;M/T2.energy per area&quot;,&quot;type&quot;:&quot;UM&quot;}|M/T2
power per area|M%2FT3|False|M/T3|W/m2|M/T3|{&quot;ancestry&quot;:&quot;M/T3&quot;,&quot;type&quot;:&quot;UM&quot;}|M/T3
power per area|power+per+area|False|power per area|W/m2|M/T3|{&quot;ancestry&quot;:&quot;M/T3.power per area&quot;,&quot;type&quot;:&quot;UM&quot;}|M/T3
pressure squared|M2%2FL2T4|False|M2/L2T4|Pa2|M2/L2T4|{&quot;ancestry&quot;:&quot;M2/L2T4&quot;,&quot;type&quot;:&quot;UM&quot;}|M2/L2T4
pressure squared|pressure+squared|False|pressure squared|Pa2|M2/L2T4|{&quot;ancestry&quot;:&quot;M2/L2T4.pressure squared&quot;,&quot;type&quot;:&quot;UM&quot;}|M2/L2T4
amount of substance|N|False|N|mol|N|{&quot;ancestry&quot;:&quot;N&quot;,&quot;type&quot;:&quot;UM&quot;}|N
amount of substance|amount+of+substance|False|amount of substance|mol|N|{&quot;ancestry&quot;:&quot;N.amount of substance&quot;,&quot;type&quot;:&quot;UM&quot;}|N
amount of substance per area|N%2FL2|False|N/L2|mol/m2|N/L2|{&quot;ancestry&quot;:&quot;N/L2&quot;,&quot;type&quot;:&quot;UM&quot;}|N/L2
amount of substance per area|amount+of+substance+per+area|False|amount of substance per area|mol/m2|N/L2|{&quot;ancestry&quot;:&quot;N/L2.amount of substance per area&quot;,&quot;type&quot;:&quot;UM&quot;}|N/L2
(amount of substance per time) per area|N%2FL2T|False|N/L2T|mol/(s.m2)|N/L2T|{&quot;ancestry&quot;:&quot;N/L2T&quot;,&quot;type&quot;:&quot;UM&quot;}|N/L2T
(amount of substance per time) per area|%28amount+of+substance+per+time%29+per+area|False|(amount of substance per time) per area|mol/(s.m2)|N/L2T|{&quot;ancestry&quot;:&quot;N/L2T.(amount of substance per time) per area&quot;,&quot;type&quot;:&quot;UM&quot;}|N/L2T
amount of substance per volume|N%2FL3|False|N/L3|mol/m3|N/L3|{&quot;ancestry&quot;:&quot;N/L3&quot;,&quot;type&quot;:&quot;UM&quot;}|N/L3
amount of substance per volume|amount+of+substance+per+volume|False|amount of substance per volume|mol/m3|N/L3|{&quot;ancestry&quot;:&quot;N/L3.amount of substance per volume&quot;,&quot;type&quot;:&quot;UM&quot;}|N/L3
amount of substance per time|N%2FT|False|N/T|mol/s|N/T|{&quot;ancestry&quot;:&quot;N/T&quot;,&quot;type&quot;:&quot;UM&quot;}|N/T
amount of substance per time|amount+of+substance+per+time|False|amount of substance per time|mol/s|N/T|{&quot;ancestry&quot;:&quot;N/T.amount of substance per time&quot;,&quot;type&quot;:&quot;UM&quot;}|N/T
solid angle|S|False|S|sr|S|{&quot;ancestry&quot;:&quot;S&quot;,&quot;type&quot;:&quot;UM&quot;}|S
solid angle|solid+angle|False|solid angle|sr|S|{&quot;ancestry&quot;:&quot;S.solid angle&quot;,&quot;type&quot;:&quot;UM&quot;}|S
time|T|False|T|s|T|{&quot;ancestry&quot;:&quot;T&quot;,&quot;type&quot;:&quot;UM&quot;}|T
time|time|False|time|s|T|{&quot;ancestry&quot;:&quot;T.time&quot;,&quot;type&quot;:&quot;UM&quot;}|T
time per length|T%2FL|False|T/L|s/m|T/L|{&quot;ancestry&quot;:&quot;T/L&quot;,&quot;type&quot;:&quot;UM&quot;}|T/L
time per length|time+per+length|False|time per length|s/m|T/L|{&quot;ancestry&quot;:&quot;T/L.time per length&quot;,&quot;type&quot;:&quot;UM&quot;}|T/L
time per volume|T%2FL3|False|T/L3|s/m3|T/L3|{&quot;ancestry&quot;:&quot;T/L3&quot;,&quot;type&quot;:&quot;UM&quot;}|T/L3
time per volume|time+per+volume|False|time per volume|s/m3|T/L3|{&quot;ancestry&quot;:&quot;T/L3.time per volume&quot;,&quot;type&quot;:&quot;UM&quot;}|T/L3
time per mass|T%2FM|False|T/M|s/kg|T/M|{&quot;ancestry&quot;:&quot;T/M&quot;,&quot;type&quot;:&quot;UM&quot;}|T/M
time per mass|time+per+mass|False|time per mass|s/kg|T/M|{&quot;ancestry&quot;:&quot;T/M.time per mass&quot;,&quot;type&quot;:&quot;UM&quot;}|T/M
mass per energy|T2%2FL2|False|T2/L2|kg/J|T2/L2|{&quot;ancestry&quot;:&quot;T2/L2&quot;,&quot;type&quot;:&quot;UM&quot;}|T2/L2
mass per energy|mass+per+energy|False|mass per energy|kg/J|T2/L2|{&quot;ancestry&quot;:&quot;T2/L2.mass per energy&quot;,&quot;type&quot;:&quot;UM&quot;}|T2/L2
reciprocal force|T2%2FLM|False|T2/LM|1/N|T2/LM|{&quot;ancestry&quot;:&quot;T2/LM&quot;,&quot;type&quot;:&quot;UM&quot;}|T2/LM
reciprocal force|reciprocal+force|False|reciprocal force|1/N|T2/LM|{&quot;ancestry&quot;:&quot;T2/LM.reciprocal force&quot;,&quot;type&quot;:&quot;UM&quot;}|T2/LM
non-dimensional|none|False|none|0|none|{&quot;ancestry&quot;:&quot;none&quot;,&quot;type&quot;:&quot;UM&quot;}|none
non-dimensional|non-dimensional|False|non-dimensional|0|none|{&quot;ancestry&quot;:&quot;none.non-dimensional&quot;,&quot;type&quot;:&quot;UM&quot;}|none
volume flow rate per volume flow rate|volume+flow+rate+per+volume+flow+rate|False|volume flow rate per volume flow rate|(m3/s)/(m3/s)|1|{&quot;ancestry&quot;:&quot;1.volume flow rate per volume flow rate&quot;,&quot;type&quot;:&quot;UM&quot;}|1
force per force|force+per+force|False|force per force|N/N|1|{&quot;ancestry&quot;:&quot;1.force per force&quot;,&quot;type&quot;:&quot;UM&quot;}|1
power per power|power+per+power|False|power per power|W/W|1|{&quot;ancestry&quot;:&quot;1.power per power&quot;,&quot;type&quot;:&quot;UM&quot;}|1
digital storage|digital+storage|False|digital storage|bit|1|{&quot;ancestry&quot;:&quot;1.digital storage&quot;,&quot;type&quot;:&quot;UM&quot;}|1
mass per mass|mass+per+mass|False|mass per mass|kg/kg|1|{&quot;ancestry&quot;:&quot;1.mass per mass&quot;,&quot;type&quot;:&quot;UM&quot;}|1
length per length|length+per+length|False|length per length|m/m|1|{&quot;ancestry&quot;:&quot;1.length per length&quot;,&quot;type&quot;:&quot;UM&quot;}|1
area per area|area+per+area|False|area per area|m2/m2|1|{&quot;ancestry&quot;:&quot;1.area per area&quot;,&quot;type&quot;:&quot;UM&quot;}|1
volume per volume|volume+per+volume|False|volume per volume|m3/m3|1|{&quot;ancestry&quot;:&quot;1.volume per volume&quot;,&quot;type&quot;:&quot;UM&quot;}|1
amount of substance per amount of substance|amount+of+substance+per+amount+of+substance|False|amount of substance per amount of substance|mol/mol|1|{&quot;ancestry&quot;:&quot;1.amount of substance per amount of substance&quot;,&quot;type&quot;:&quot;UM&quot;}|1
time per time|time+per+time|False|time per time|s/s|1|{&quot;ancestry&quot;:&quot;1.time per time&quot;,&quot;type&quot;:&quot;UM&quot;}|1
linear thermal expansion|linear+thermal+expansion|False|linear thermal expansion|m/(m.deltaK)|1/D|{&quot;ancestry&quot;:&quot;1/D.linear thermal expansion&quot;,&quot;type&quot;:&quot;UM&quot;}|1/D
volumetric thermal expansion|volumetric+thermal+expansion|False|volumetric thermal expansion|m3/(m3.deltaK)|1/D|{&quot;ancestry&quot;:&quot;1/D.volumetric thermal expansion&quot;,&quot;type&quot;:&quot;UM&quot;}|1/D
area per volume|area+per+volume|False|area per volume|m2/m3|1/L|{&quot;ancestry&quot;:&quot;1/L.area per volume&quot;,&quot;type&quot;:&quot;UM&quot;}|1/L
length per volume|length+per+volume|False|length per volume|m/m3|1/L2|{&quot;ancestry&quot;:&quot;1/L2.length per volume&quot;,&quot;type&quot;:&quot;UM&quot;}|1/L2
signaling event per time|signaling+event+per+time|False|signaling event per time|Bd|1/T|{&quot;ancestry&quot;:&quot;1/T.signaling event per time&quot;,&quot;type&quot;:&quot;UM&quot;}|1/T
activity [of radioactivity]|activity+%5Bof+radioactivity%5D|False|activity [of radioactivity]|Bq|1/T|{&quot;ancestry&quot;:&quot;1/T.activity [of radioactivity]&quot;,&quot;type&quot;:&quot;UM&quot;}|1/T
frequency|frequency|False|frequency|Hz|1/T|{&quot;ancestry&quot;:&quot;1/T.frequency&quot;,&quot;type&quot;:&quot;UM&quot;}|1/T
data transfer speed|data+transfer+speed|False|data transfer speed|bit/s|1/T|{&quot;ancestry&quot;:&quot;1/T.data transfer speed&quot;,&quot;type&quot;:&quot;UM&quot;}|1/T
(volume per time) per volume|%28volume+per+time%29+per+volume|False|(volume per time) per volume|m3/(s.m3)|1/T|{&quot;ancestry&quot;:&quot;1/T.(volume per time) per volume&quot;,&quot;type&quot;:&quot;UM&quot;}|1/T
temperature interval|temperature+interval|False|temperature interval|deltaK|D|{&quot;ancestry&quot;:&quot;D.temperature interval&quot;,&quot;type&quot;:&quot;UM&quot;}|D
volume per area|volume+per+area|False|volume per area|m3/m2|L|{&quot;ancestry&quot;:&quot;L.volume per area&quot;,&quot;type&quot;:&quot;UM&quot;}|L
(volume per time) per area|%28volume+per+time%29+per+area|False|(volume per time) per area|m3/(s.m2)|L/T|{&quot;ancestry&quot;:&quot;L/T.(volume per time) per area&quot;,&quot;type&quot;:&quot;UM&quot;}|L/T
permeability rock|permeability+rock|False|permeability rock|TD[API]|L2|{&quot;ancestry&quot;:&quot;L2.permeability rock&quot;,&quot;type&quot;:&quot;UM&quot;}|L2
volume per length|volume+per+length|False|volume per length|m3/m|L2|{&quot;ancestry&quot;:&quot;L2.volume per length&quot;,&quot;type&quot;:&quot;UM&quot;}|L2
kinematic viscosity|kinematic+viscosity|False|kinematic viscosity|Pa.s.m3/kg|L2/T|{&quot;ancestry&quot;:&quot;L2/T.kinematic viscosity&quot;,&quot;type&quot;:&quot;UM&quot;}|L2/T
thermal diffusivity|thermal+diffusivity|False|thermal diffusivity|W.m2.deltaK/(J.deltaK)|L2/T|{&quot;ancestry&quot;:&quot;L2/T.thermal diffusivity&quot;,&quot;type&quot;:&quot;UM&quot;}|L2/T
(volume per time) per length|%28volume+per+time%29+per+length|False|(volume per time) per length|m3/(s.m)|L2/T|{&quot;ancestry&quot;:&quot;L2/T.(volume per time) per length&quot;,&quot;type&quot;:&quot;UM&quot;}|L2/T
diffusion coefficient|diffusion+coefficient|False|diffusion coefficient|mol.m2/(mol.s)|L2/T|{&quot;ancestry&quot;:&quot;L2/T.diffusion coefficient&quot;,&quot;type&quot;:&quot;UM&quot;}|L2/T
absorbed dose|absorbed+dose|False|absorbed dose|Gy|L2/T2|{&quot;ancestry&quot;:&quot;L2/T2.absorbed dose&quot;,&quot;type&quot;:&quot;UM&quot;}|L2/T2
dose equivalent|dose+equivalent|False|dose equivalent|Sv|L2/T2|{&quot;ancestry&quot;:&quot;L2/T2.dose equivalent&quot;,&quot;type&quot;:&quot;UM&quot;}|L2/T2
moment of force|moment+of+force|False|moment of force|N.m|L2M/T2|{&quot;ancestry&quot;:&quot;L2M/T2.moment of force&quot;,&quot;type&quot;:&quot;UM&quot;}|L2M/T2
heat flow rate|heat+flow+rate|False|heat flow rate|J/s|L2M/T3|{&quot;ancestry&quot;:&quot;L2M/T3.heat flow rate&quot;,&quot;type&quot;:&quot;UM&quot;}|L2M/T3
power|power|False|power|W|L2M/T3|{&quot;ancestry&quot;:&quot;L2M/T3.power&quot;,&quot;type&quot;:&quot;UM&quot;}|L2M/T3
permeability length|permeability+length|False|permeability length|TD[API].m|L3|{&quot;ancestry&quot;:&quot;L3.permeability length&quot;,&quot;type&quot;:&quot;UM&quot;}|L3
mobility|mobility|False|mobility|TD[API]/(Pa.s)|L3T/M|{&quot;ancestry&quot;:&quot;L3T/M.mobility&quot;,&quot;type&quot;:&quot;UM&quot;}|L3T/M
energy length per time area temperature|energy+length+per+time+area+temperature|False|energy length per time area temperature|J.m/(s.m2.deltaK)|LM/DT3|{&quot;ancestry&quot;:&quot;LM/DT3.energy length per time area temperature&quot;,&quot;type&quot;:&quot;UM&quot;}|LM/DT3
energy length per area|energy+length+per+area|False|energy length per area|J.m/m2|LM/T2|{&quot;ancestry&quot;:&quot;LM/T2.energy length per area&quot;,&quot;type&quot;:&quot;UM&quot;}|LM/T2
energy per length|energy+per+length|False|energy per length|J/m|LM/T2|{&quot;ancestry&quot;:&quot;LM/T2.energy per length&quot;,&quot;type&quot;:&quot;UM&quot;}|LM/T2
force length per length|force+length+per+length|False|force length per length|N.m/m|LM/T2|{&quot;ancestry&quot;:&quot;LM/T2.force length per length&quot;,&quot;type&quot;:&quot;UM&quot;}|LM/T2
isothermal compressibility|isothermal+compressibility|False|isothermal compressibility|m3/J|LT2/M|{&quot;ancestry&quot;:&quot;LT2/M.isothermal compressibility&quot;,&quot;type&quot;:&quot;UM&quot;}|LT2/M
dynamic viscosity|dynamic+viscosity|False|dynamic viscosity|Pa.s|M/LT|{&quot;ancestry&quot;:&quot;M/LT.dynamic viscosity&quot;,&quot;type&quot;:&quot;UM&quot;}|M/LT
pressure|pressure|False|pressure|Pa|M/LT2|{&quot;ancestry&quot;:&quot;M/LT2.pressure&quot;,&quot;type&quot;:&quot;UM&quot;}|M/LT2
pressure per time|pressure+per+time|False|pressure per time|Pa/s|M/LT3|{&quot;ancestry&quot;:&quot;M/LT3.pressure per time&quot;,&quot;type&quot;:&quot;UM&quot;}|M/LT3
pressure squared per (force time per area)|pressure+squared+per+%28force+time+per+area%29|False|pressure squared per (force time per area)|Pa2/(Pa.s)|M/LT3|{&quot;ancestry&quot;:&quot;M/LT3.pressure squared per (force time per area)&quot;,&quot;type&quot;:&quot;UM&quot;}|M/LT3
molecular weight|molecular+weight|False|molecular weight|kg/mol|M/N|{&quot;ancestry&quot;:&quot;M/N.molecular weight&quot;,&quot;type&quot;:&quot;UM&quot;}|M/N
force per length|force+per+length|False|force per length|N/m|M/T2|{&quot;ancestry&quot;:&quot;M/T2.force per length&quot;,&quot;type&quot;:&quot;UM&quot;}|M/T2
logarithmic power ratio|logarithmic+power+ratio|False|logarithmic power ratio|B|none|{&quot;ancestry&quot;:&quot;none.logarithmic power ratio&quot;,&quot;type&quot;:&quot;UM&quot;}|none
normalized power|normalized+power|False|normalized power|B.W|none|{&quot;ancestry&quot;:&quot;none.normalized power&quot;,&quot;type&quot;:&quot;UM&quot;}|none
attenuation per frequency interval|attenuation+per+frequency+interval|False|attenuation per frequency interval|B/O|none|{&quot;ancestry&quot;:&quot;none.attenuation per frequency interval&quot;,&quot;type&quot;:&quot;UM&quot;}|none
logarithmic power ratio per length|logarithmic+power+ratio+per+length|False|logarithmic power ratio per length|B/m|none|{&quot;ancestry&quot;:&quot;none.logarithmic power ratio per length&quot;,&quot;type&quot;:&quot;UM&quot;}|none
frequency interval|frequency+interval|False|frequency interval|O|none|{&quot;ancestry&quot;:&quot;none.frequency interval&quot;,&quot;type&quot;:&quot;UM&quot;}|none
potential difference per power drop|potential+difference+per+power+drop|False|potential difference per power drop|V/B|none|{&quot;ancestry&quot;:&quot;none.potential difference per power drop&quot;,&quot;type&quot;:&quot;UM&quot;}|none
API gravity|API+gravity|False|API gravity|dAPI|none|{&quot;ancestry&quot;:&quot;none.API gravity&quot;,&quot;type&quot;:&quot;UM&quot;}|none
API gamma ray|API+gamma+ray|False|API gamma ray|gAPI|none|{&quot;ancestry&quot;:&quot;none.API gamma ray&quot;,&quot;type&quot;:&quot;UM&quot;}|none
API neutron|API+neutron|False|API neutron|nAPI|none|{&quot;ancestry&quot;:&quot;none.API neutron&quot;,&quot;type&quot;:&quot;UM&quot;}|none
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
 
# E-R Diagram UnitQuantity
 
![UnitQuantity.1.0.0](../_diagrams/reference-data/UnitQuantity.1.0.0.png)
 
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
# Copyright Notice
_**Copyright 2020, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._