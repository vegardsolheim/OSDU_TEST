<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# PPFGCurveMnemonic 
The mnemonic of the PPFG Curve is the value as received either from Raw Providers or from Internal Processing team.
* Governance Authorities: srn:osdu:reference-data/OrganisationType:osdu
* Reference value type, governance model: LOCAL
* Link to &rarr; [Authoring Schema PPFGCurveMnemonic.1.0.0](../../Authoring/reference-data/PPFGCurveMnemonic.1.0.0.json)
* Link to &rarr; [Generated Schema PPFGCurveMnemonic.1.0.0](../../Generated/reference-data/PPFGCurveMnemonic.1.0.0.json)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
## Table of PPFGCurveMnemonic System Properties (Version 1.0.0)
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Skipped for Indexing|Derived|Natural key|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----
id &rarr; [PPFGCurveMnemonic](PPFGCurveMnemonic.1.0.0.md)| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|^srn:&lt;namespace&gt;:reference-data\/PPFGCurveMnemonic:[^:]+$ &rarr; [PPFGCurveMnemonic](PPFGCurveMnemonic.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|srn:<namespace>:reference-data/PPFGCurveMnemonic:cacf1e30-530e-51f0-bfe8-3c95fad8053d
kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern <Namespace>:<Source>:<Type>:<VersionMajor>.<VersionMinor>.<VersionPatch>. The versioning scheme follows the semantic versioning, https://semver.org/.|^[A-Za-z0-9-_]+:[A-Za-z0-9-_]+:[A-Za-z0-9-_]+:[0-9]+.[0-9]+.[0-9]+$|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|namespace:osdu:PPFGCurveMnemonic:2.7.112
groupType| |const string|required|Group Type|The OSDU group-type assigned to this resource object.|reference-data|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|reference-data
version| |integer|optional|Version Number|The version number of this OSDU resource; set by the framework.|(No pattern)|int64|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|1562066009929332
acl.owners[]|[AbstractAccessControlList.1.0.0](../abstract/AbstractAccessControlList.1.0.0.md)|string|required|List of Owners|The list of owners of this data record formatted as an email (core.common.model.storage.validation.ValidationDoc.EMAIL_REGEX).|^[a-zA-Z0-9_+&*-]+(?:\.[a-zA-Z0-9_+&*-]+)*@(?:[a-zA-Z0-9-]+\.)+[a-zA-Z]{2,7}$|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
acl.viewers[]|[AbstractAccessControlList.1.0.0](../abstract/AbstractAccessControlList.1.0.0.md)|string|required|List of Viewers|The list of viewers to which this data record is accessible/visible/discoverable formatted as an email (core.common.model.storage.validation.ValidationDoc.EMAIL_REGEX).|^[a-zA-Z0-9_+&*-]+(?:\.[a-zA-Z0-9_+&*-]+)*@(?:[a-zA-Z0-9-]+\.)+[a-zA-Z]{2,7}$|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
legal.legaltags[]|[AbstractLegalTags.1.0.0](../abstract/AbstractLegalTags.1.0.0.md)|string|required|Legal Tags|The list of legal tags, which resolve to legal properties (like country of origin, export classification code, etc.) and rules with the help of the Compliance Service.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
legal.otherRelevantDataCountries[]|[AbstractLegalTags.1.0.0](../abstract/AbstractLegalTags.1.0.0.md)|string|required|Other Relevant Data Countries|The list of other relevant data countries as an array of two-letter country codes, see https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2.|^[A-Z]{2}$|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
legal.status &rarr; [LegalStatus](LegalStatus.1.0.0.md)|[AbstractLegalTags.1.0.0](../abstract/AbstractLegalTags.1.0.0.md)|string|optional|Legal Status|The legal status. Set by the system after evaluation against the compliance rules associated with the "legaltags" using the Compliance Service.|^srn:&lt;namespace&gt;:reference-data\/LegalStatus:[^:]+:[0-9]*$ &rarr; [LegalStatus](LegalStatus.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
resourceHomeRegionID &rarr; [OSDURegion](OSDURegion.1.0.0.md)| |string|optional|Resource Home Region ID|The name of the home [cloud environment] region for this OSDU resource object.|^srn:&lt;namespace&gt;:reference-data\/OSDURegion:[^:]+:[0-9]*$ &rarr; [OSDURegion](OSDURegion.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
resourceHostRegionIDs[] &rarr; [OSDURegion](OSDURegion.1.0.0.md)| |string|optional|Resource Host Region ID|The name of the host [cloud environment] region(s) for this OSDU resource object.|^srn:&lt;namespace&gt;:reference-data\/OSDURegion:[^:]+:[0-9]*$ &rarr; [OSDURegion](OSDURegion.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
resourceObjectCreationDateTime| |string|optional|Resource Object Creation DateTime|Timestamp of the time at which Version 1 of this OSDU resource object was originated.|(No pattern)|date-time|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
resourceVersionCreationDateTime| |string|optional|Resource Version Creation DateTime|Timestamp of the time when the current version of this resource entered the OSDU.|(No pattern)|date-time|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
resourceCurationStatus &rarr; [ResourceCurationStatus](ResourceCurationStatus.1.0.0.md)| |string|optional|Resource Curation Status|Describes the current Curation status.|^srn:&lt;namespace&gt;:reference-data\/ResourceCurationStatus:[^:]+:[0-9]*$ &rarr; [ResourceCurationStatus](ResourceCurationStatus.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
resourceLifecycleStatus &rarr; [ResourceLifecycleStatus](ResourceLifecycleStatus.1.0.0.md)| |string|optional|Resource Lifecycle Status|Describes the current Resource Lifecycle status.|^srn:&lt;namespace&gt;:reference-data\/ResourceLifecycleStatus:[^:]+:[0-9]*$ &rarr; [ResourceLifecycleStatus](ResourceLifecycleStatus.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
resourceSecurityClassification &rarr; [ResourceSecurityClassification](ResourceSecurityClassification.1.0.0.md)| |string|optional|Resource Security Classification|Classifies the security level of the resource.|^srn:&lt;namespace&gt;:reference-data\/ResourceSecurityClassification:[^:]+:[0-9]*$ &rarr; [ResourceSecurityClassification](ResourceSecurityClassification.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
ancestry.parents[]|[AbstractLegalParentList.1.0.0](../abstract/AbstractLegalParentList.1.0.0.md)|string|optional|Parents|An array of none, one or many entity references in the data ecosystem, which identify the source of data in the legal sense. Example: the 'parents' will be queried when e.g. the subscription of source data services is terminated; access to the derivatives is also terminated.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|[]
meta[].kind|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md) oneOf[0]|const string|required|UOM Reference Kind|The kind of reference, 'Unit' for FrameOfReferenceUOM.|Unit|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|Unit
meta[].name|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md) oneOf[0]|string|optional|UOM Unit Symbol|The unit symbol or name of the unit.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|ft[US]
meta[].persistableReference|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md) oneOf[0]|string|required|UOM Persistable Reference|The self-contained, persistable reference string uniquely identifying the Unit.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|{"abcd":{"a":0.0,"b":1200.0,"c":3937.0,"d":0.0},"symbol":"ft[US]","baseMeasurement":{"ancestry":"L","type":"UM"},"type":"UAD"}
meta[].unitOfMeasureID &rarr; [UnitOfMeasure](UnitOfMeasure.1.0.0.md)|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md) oneOf[0]|string|optional|Unit Of Measure Id|SRN to unit of measure reference.|^srn:&lt;namespace&gt;:reference-data\/UnitOfMeasure:[^:]+:[0-9]*$ &rarr; [UnitOfMeasure](UnitOfMeasure.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|srn:<namespace>:reference-data/UnitOfMeasure:Energistics_UoM_ftUS:
meta[].propertyNames[]|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md) oneOf[0]|string|optional|UOM Property Names|The list of property names, to which this meta data item provides Unit context to. Data structures, which come in a single frame of reference, can register the property name, others require a full path like "Data.StructureA.PropertyB" to define a unique context.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|["HorizontalDeflection.EastWest", "HorizontalDeflection.NorthSouth"]
meta[].kind|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md) oneOf[1]|const string|required|CRS Reference Kind|The kind of reference, constant 'CRS' for FrameOfReferenceCRS.|CRS|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|CRS
meta[].name|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md) oneOf[1]|string|optional|CRS Name|The name of the CRS.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|NAD27 * OGP-Usa Conus / North Dakota South [32021,15851]
meta[].persistableReference|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md) oneOf[1]|string|required|CRS Persistable Reference|The self-contained, persistable reference string uniquely identifying the CRS.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|{"authCode":{"auth":"EPSG","code":"32615"},"type":"LBC","ver":"PE_10_3_1","name":"WGS_1984_UTM_Zone_15N","wkt":"PROJCS[\"WGS_1984_UTM_Zone_15N\",GEOGCS[\"GCS_WGS_1984\",DATUM[\"D_WGS_1984\",SPHEROID[\"WGS_1984\",6378137.0,298.257223563]],PRIMEM[\"Greenwich\",0.0],UNIT[\"Degree\",0.0174532925199433]],PROJECTION[\"Transverse_Mercator\"],PARAMETER[\"False_Easting\",500000.0],PARAMETER[\"False_Northing\",0.0],PARAMETER[\"Central_Meridian\",-93.0],PARAMETER[\"Scale_Factor\",0.9996],PARAMETER[\"Latitude_Of_Origin\",0.0],UNIT[\"Meter\",1.0],AUTHORITY[\"EPSG\",32615]]"}
meta[].coordinateReferenceSystemID &rarr; [CoordinateReferenceSystem](CoordinateReferenceSystem.1.0.0.md)|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md) oneOf[1]|string|optional|Coordinate Reference System Id|SRN to CRS reference.|^srn:&lt;namespace&gt;:reference-data\/CoordinateReferenceSystem:[^:]+:[0-9]*$ &rarr; [CoordinateReferenceSystem](CoordinateReferenceSystem.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|srn:<namespace>:reference-data/CoordinateReferenceSystem:EPSG.32615:
meta[].propertyNames[]|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md) oneOf[1]|string|optional|CRS Property Names|The list of property names, to which this meta data item provides CRS context to. Data structures, which come in a single frame of reference, can register the property name, others require a full path like "Data.StructureA.PropertyB" to define a unique context.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|["KickOffPosition.X", "KickOffPosition.Y"]
meta[].kind|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md) oneOf[2]|const string|required|DateTime Reference Kind|The kind of reference, constant 'DateTime', for FrameOfReferenceDateTime.|DateTime|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|DateTime
meta[].name|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md) oneOf[2]|string|optional|DateTime Name|The name of the DateTime format and reference.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|UTC
meta[].persistableReference|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md) oneOf[2]|string|required|DateTime Persistable Reference|The self-contained, persistable reference string uniquely identifying DateTime reference.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|{"format":"yyyy-MM-ddTHH:mm:ssZ","timeZone":"UTC","type":"DTM"}
meta[].propertyNames[]|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md) oneOf[2]|string|optional|DateTime Property Names|The list of property names, to which this meta data item provides DateTime context to. Data structures, which come in a single frame of reference, can register the property name, others require a full path like "Data.StructureA.PropertyB" to define a unique context.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|["Acquisition.StartTime", "Acquisition.EndTime"]
meta[].kind|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md) oneOf[3]|const string|required|AzimuthReference Reference Kind|The kind of reference, constant 'AzimuthReference', for FrameOfReferenceAzimuthReference.|AzimuthReference|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|AzimuthReference
meta[].name|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md) oneOf[3]|string|optional|AzimuthReference Name|The name of the CRS or the symbol/name of the unit.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|TrueNorth
meta[].persistableReference|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md) oneOf[3]|string|required|AzimuthReference Persistable Reference|The self-contained, persistable reference string uniquely identifying AzimuthReference.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|{"code":"TrueNorth","type":"AZR"}
meta[].propertyNames[]|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md) oneOf[3]|string|optional|AzimuthReference Property Names|The list of property names, to which this meta data item provides AzimuthReference context to. Data structures, which come in a single frame of reference, can register the property name, others require a full path like "Data.StructureA.PropertyB" to define a unique context.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|["Bearing"]
source| |string|optional|Data Source|The entity that produced the record, or from which it is received; could be an organization, agency, system, internal team, or individual. For informational purposes only, the list of sources is not governed.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
existenceKind &rarr; [ExistenceKind](ExistenceKind.1.0.0.md)| |string|optional|Existence Kind|Where does this data resource sit in the cradle-to-grave span of its existence?|^srn:&lt;namespace&gt;:reference-data\/ExistenceKind:[^:]+:[0-9]*$ &rarr; [ExistenceKind](ExistenceKind.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## Table of PPFGCurveMnemonic Data Properties (Version 1.0.0)

Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Skipped for Indexing|Derived|Natural key|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----
data.Name|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Name|The name of the entity instance.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|1|(No example)
data.NameAlias[].AliasName|[AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Alias Name|Alternative Name value of defined name type for an object.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
data.NameAlias[].AliasNameTypeID &rarr; [AliasNameType](AliasNameType.1.0.0.md)|[AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Alias Name Type Id|A classification of alias names such as by role played or type of source, such as regulatory name, regulatory code, company code, international standard name, etc.|^srn:&lt;namespace&gt;:reference-data\/AliasNameType:[^:]+:[0-9]*$ &rarr; [AliasNameType](AliasNameType.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
data.NameAlias[].DefinitionOrganisationID &rarr; [Organisation](../master-data/Organisation.1.0.0.md)|[AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Definition Organisation Id|Organisation that provided the name (the source).|^srn:&lt;namespace&gt;:master-data\/Organisation:[^:]+:[0-9]*$ &rarr; [Organisation](../master-data/Organisation.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
data.NameAlias[].EffectiveDateTime|[AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Effective Date Time|The date and time when an alias name becomes effective.|(No pattern)|date-time|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
data.NameAlias[].TerminationDateTime|[AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Termination Date Time|The data and time when an alias name is no longer in effect.|(No pattern)|date-time|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
data.ID|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Id|Surrogate key to uniquely identify an instance in a domain list.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
data.InactiveIndicator|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|boolean|optional|Inactive Indicator|By default reference values are considered as 'active'. An absent 'InactiveIndicator' property value means the reference value is in active use. When 'InactiveIndicator' is set true the reverence value is no longer in use and should no longer be offered as a choice.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
data.Description|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Description|The text which describes a NAME TYPE in detail.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
data.Code|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Code|The abbreviation or mnemonic for a reference type if defined. Example: WELL and WLBR.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|0|(No example)
data.AttributionAuthority|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Attribution Authority|Name of the authority, or organisation, which governs the entity value and from which it is sourced.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
data.AttributionPublication|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Attribution Publication|Name, URL, or other identifier of the publication, or repository, of the attribution source organisation from which the entity value is sourced.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
data.AttributionRevision|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Attribution Revision|The distinct instance of the attribution publication, by version number, sequence number, date of publication, etc., that was used for the entity value.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# Reference Values for PPFGCurveMnemonic.1.0.0


Status: Authoring


Name|Description|AttributionAuthority
-----|-----|-----
TVD|True Vertical Depth|OSDU
MD|Measured Depth|OSDU
TWT|Two Way Time|OSDU
PNORM|Normal Hydrostatic Pressure|OSDU
PP|Pore  Pressure|OSDU
PP LOG|Pore Pressure Estimated from Log|OSDU
PP DP|Pore Pressure Estimated from Drilling Parameter|OSDU
PP CG|Pore Pressure Estimated from Connection Gas |OSDU
PP DG|Pore Pressure Estimated from Drill Gas |OSDU
PP DT|Pore Pressure Estimated from Sonic|OSDU
PP RES|Pore Pressure Estimated from Resistivity|OSDU
PP RHOB|Pore Pressure Estimated from Density|OSDU
PP PHIT|Pore Pressure Estimated from Total Porosity|OSDU
PP DXC|Pore Pressure from Corrected Drilling Exponent|OSDU
PP MSE|Pore Pressure from Mechanical Specific Energy|OSDU
PP BM|Pore Pressure from Basin Model|OSDU
PP VSEIS|Pore Pressure Estimated from Seismic Velocity |OSDU
PP ZADJ|Structurally Adjusted Pore Pressure|OSDU
PP MEAS|Measured Formation Pressure|OSDU
FP|Fracture Pressure|OSDU
FIP|Fracture Initiation Pressure|OSDU
FPP|Fracture Propagation Pressure|OSDU
FBP|Fracture Breakdown Pressure|OSDU
FCP|Fracture Closure Pressure|OSDU
LPS|Least Principle Stress|OSDU
IPS|Intermediate Principle Stress|OSDU
MPS|Maximum Principle Stress|OSDU
SHmax|Max Horizontal Stress|OSDU
Shmin|Minimum Horizontal Stress|OSDU
SV|Vertical Stress|OSDU
MS|Mean Stress|OSDU
OB|Overburden Pressure|OSDU
SHAZ|Maximum Horizontal Stress Azimuth|OSDU
ES|Effective Stress|OSDU
ESN|Normal Effective Stress|OSDU
VES|Vertical Effective Stress|OSDU
MES|Mean Effective Stress|OSDU
OP|Overpressure|OSDU
PSNORM|Subnormal Pressure|OSDU
BOAngle|Breakout width, in degrees (angle)|OSDU
SFP|Shear Failure Pressure (Collapse Pressure)|OSDU
SFPG|Shear Failure Pressure Gradient (Collapse Pressure Gradient)|OSDU
FA|Friction Angle (Failure Criteria)|OSDU
UCS|Unconfined Compressive Strength    |OSDU
PNORMG|Normal Hydrostatic Pressure Gradient|OSDU
PPG|Pore Pressure Gradient|OSDU
PPG EST|Pore Pressure Gradient Estimated from Log|OSDU
PPG DP|Pore Pressure Gradient Estimated from Drilling Parameter|OSDU
PPG DG|Pore Pressure Gradient Estimated from Drill Gas |OSDU
PPG CG|Pore Pressure Gradient Estimated from Connection Gas|OSDU
PPG DT|Pore Pressure Gradient Estimated from Sonic|OSDU
PPG RES|Pore Pressure Gradient Estimated from Resistivity|OSDU
PPG RHOB|Pore Pressure Gradient Estimated from Density|OSDU
PPG PHIT|Pore Pressure Gradient Estimated from Total Porosity|OSDU
PPG DxC|Pore Pressure Gradient from Corrected Drilling Exponent|OSDU
PPG MSE|Pore Pressure Gradient from Mechanical Specific Energy|OSDU
PPG VSEIS|Pore Pressure Gradient Estimated from Seismic Velocity |OSDU
PPG BM|Pore Pressure Gradient from Basin Model|OSDU
PPG ZADJ|Structurally Adjusted Pore Pressure Gradient|OSDU
PPG MEAS|Measured Formation Pressure Gradient|OSDU
FG|Fracture Gradient|OSDU
FIPG|Fracture Initiation Pressure Gradient|OSDU
FPPG|Fracture Propagation Pressure Gradient|OSDU
FBPG|Fracture Breakdown Gradient|OSDU
FCPG|Fracture Closure Gradient|OSDU
FG ACHIV|Achievable Fracture Gradient|OSDU
FG STREN|Strengthened Fracture Gradient|OSDU
FG BM|Modelled Fracture Gradient|OSDU
LPSG|Least Principle Stress Gradient|OSDU
IPSG|Intermediate Principle Stress Gradient|OSDU
MPSG|Maximum Principle Stress Gradient|OSDU
SHmaxG|Max Horizontal Stress Gradient|OSDU
ShminG|Minimum Horizontal Stress Gradient|OSDU
SVG|Vertical Stress Gradient|OSDU
MSG|Mean Stress Gradient|OSDU
OBG|Overburden Gradient|OSDU
ESG|Effective Stress Gradient|OSDU
NESG|Normal Effective Stress Gradient|OSDU
VESG|Vertical Effective Stress Gradient|OSDU
MESG|Mean Effective Stress Gradient|OSDU
OPG|Overpressure Gradient|OSDU
NCT|Normal Compaction Trendline |OSDU
NCT DT|Normal Compaction Trendline - Sonic|OSDU
NCT RES|Normal Compaction Trendline - Resistivity|OSDU
NCT RHOB|Normal Compaction Trendline - Density|OSDU
NCT DXC|Normal Compaction Trendline - Corrected Drilling Exponent|OSDU
NCT MSE|Normal Compaction Trendline - Mechanical Specific Energy|OSDU
NCT PHIT|Normal Compaction Trendline - Total Porosity|OSDU
PFW|Pore-Frac Window|OSDU
MRGN|Margin|OSDU
SDM|Safe Drilling Margin|OSDU
MPD BP|MPD Back Pressure|OSDU
TEMP BHA|Temperature BHA |OSDU
TEMP A|Temperature Annular |OSDU
FTEMP|Formation Temperature|OSDU
TEMP C|Corrected Temperature|OSDU
SEDRT|Sedimentation Rate|OSDU
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# PPFGCurveMnemonic.1.0.0 Usage

Usage Kind|Target Entity|Target Property|Cardinality
-----|-----|-----|-----
referred to by | [PPFGDataset.1.0.0](../work-product-component/PPFGDataset.1.0.0.md) | Curves.CurveFamilyMnemonicID | many (as array)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
 
# E-R Diagram PPFGCurveMnemonic
 
![PPFGCurveMnemonic.1.0.0](../_diagrams/reference-data/PPFGCurveMnemonic.1.0.0.png)
 
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
# Copyright Notice
_**Copyright 2020, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._