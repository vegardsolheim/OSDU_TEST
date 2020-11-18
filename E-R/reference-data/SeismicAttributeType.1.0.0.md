<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# SeismicAttributeType 
Describes the meaning of the seismic sample measurements such as amplitude, phase, dip, azimuth.
* Governance Authorities: srn:osdu:reference-data/OrganisationType:osdu
* Reference value type, governance model: LOCAL
* Link to &rarr; [Authoring Schema SeismicAttributeType.1.0.0](../../Authoring/reference-data/SeismicAttributeType.1.0.0.json)
* Link to &rarr; [Generated Schema SeismicAttributeType.1.0.0](../../Generated/reference-data/SeismicAttributeType.1.0.0.json)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
## Table of SeismicAttributeType System Properties (Version 1.0.0)
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Skipped for Indexing|Derived|Natural key|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----
id &rarr; [SeismicAttributeType](SeismicAttributeType.1.0.0.md)| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|^srn:&lt;namespace&gt;:reference-data\/SeismicAttributeType:[^:]+$ &rarr; [SeismicAttributeType](SeismicAttributeType.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|srn:<namespace>:reference-data/SeismicAttributeType:3f2532b5-28b8-5fec-b539-6012ce7cb55d
kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern <Namespace>:<Source>:<Type>:<VersionMajor>.<VersionMinor>.<VersionPatch>. The versioning scheme follows the semantic versioning, https://semver.org/.|^[A-Za-z0-9-_]+:[A-Za-z0-9-_]+:[A-Za-z0-9-_]+:[0-9]+.[0-9]+.[0-9]+$|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|namespace:osdu:SeismicAttributeType:2.7.112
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
 

## Table of SeismicAttributeType Data Properties (Version 1.0.0)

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
 

# Reference Values for SeismicAttributeType.1.0.0


Status: Published


Name|AttributionAuthority|AttributionPublication|AttributionRevision
-----|-----|-----|-----
Amplitude|OSDU|-|-
Phase|OSDU|-|-
Dip|OSDU|-|-
Azimuth|OSDU|-|-
Coherence|OSDU|-|-
Curvature|OSDU|-|-
Amplitude - Peak|OSDU|-|-
Amplitude - Average|OSDU|-|-
Amplitude - Envelope|OSDU|-|-
Amplitude - RMS|OSDU|-|-
Amplitude - Instantaneous|OSDU|-|-
Frequency - Instantaneous|OSDU|-|-
Phase - Instantaneous|OSDU|-|-
AVO - Intercept|OSDU|-|-
AVO - Gradient|OSDU|-|-
Time domain seismic data|SEG|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0
Uphole|SEG|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0
Sweep|SEG|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0
Timing|SEG|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0
Waterbreak|SEG|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0
Near-field gun signature|SEG|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0
Far-field gun signature|SEG|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0
Seismic pressure sensor|SEG|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0
Multicomponent seismic sensor – Vertical component|SEG|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0
Multicomponent seismic sensor – Cross-line component|SEG|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0
Multicomponent seismic sensor – In-line component|SEG|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0
Rotated multicomponent seismic sensor – Vertical component|SEG|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0
Rotated multicomponent seismic sensor – Transverse component|SEG|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0
Rotated multicomponent seismic sensor – Radial component|SEG|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0
Vibrator reaction mass|SEG|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0
Vibrator baseplate|SEG|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0
Vibrator estimated ground force|SEG|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0
Vibrator reference|SEG|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0
Time-velocity pairs|SEG|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0
Time-depth pairs|SEG|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0
Depth-velocity pairs|SEG|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0
Depth domain seismic data|SEG|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0
Gravity potential|SEG|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0
Electric field – Vertical component|SEG|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0
Electric field – Cross-line component|SEG|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0
Electric field – In-line component|SEG|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0
Rotated electric field – Vertical component|SEG|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0
Rotated electric field – Transverse component|SEG|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0
Rotated electric field – Radial component|SEG|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0
Magnetic field – Vertical component|SEG|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0
Magnetic field – Cross-line component|SEG|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0
Magnetic field – In-line component|SEG|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0
Rotated magnetic field – Vertical component|SEG|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0
Rotated magnetic field – Transverse component|SEG|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0
Rotated magnetic field – Radial component|SEG|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0
Rotational sensor – Pitch|SEG|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0
Rotational sensor – Roll|SEG|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0
Rotational sensor – Yaw|SEG|SEG-Y_r2.0: SEG-Y revision 2.0 Data Exchange format|Revision 2.0
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# SeismicAttributeType.1.0.0 Usage

Usage Kind|Target Entity|Target Property|Cardinality
-----|-----|-----|-----
referred to by | [SeismicHorizon.1.0.0](../work-product-component/SeismicHorizon.1.0.0.md) | SeismicAttributes.SeismicAttributeTypeID | many (as array)
referred to by | [SeismicTraceData.1.0.0](../work-product-component/SeismicTraceData.1.0.0.md) | SeismicAttributeTypeID | one
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
 
# E-R Diagram SeismicAttributeType
 
![SeismicAttributeType.1.0.0](../_diagrams/reference-data/SeismicAttributeType.1.0.0.png)
 
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
# Copyright Notice
_**Copyright 2020, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._