<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# CoordinateReferenceSystem 
Used to describe any kind of coordinate reference system. The type is identified by CoordinateReferenceSystemType (used by the system) and Kind facing the end-user. The Code is according to OSDU standard a string, the EPSG standard number is available via the CodeAsNumber property. Description carries EPSG's Remark. AttributionAuthority carries EPSG's DataSource. AliasNames carry the EPSG Alias contents.
* Link to &rarr; [Authoring Schema CoordinateReferenceSystem.1.0.0](../../Authoring/reference-data/CoordinateReferenceSystem.1.0.0.json)
* Link to &rarr; [Generated Schema CoordinateReferenceSystem.1.0.0](../../Generated/reference-data/CoordinateReferenceSystem.1.0.0.json)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
## Table of CoordinateReferenceSystem Properties (Version 1.0.0)
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----
id &rarr; [CoordinateReferenceSystem](CoordinateReferenceSystem.1.0.0.md)| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|^srn:&lt;namespace&gt;:reference-data\/CoordinateReferenceSystem:[^:]+$ &rarr; [CoordinateReferenceSystem](CoordinateReferenceSystem.1.0.0.md)|(No format)|srn:&lt;namespace&gt;:reference-data/CoordinateReferenceSystem:c0e20b5e-86fa-55a4-96e0-e2c3ba7e717f
kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern <Namespace>:<Source>:<Type>:<VersionMajor>.<VersionMinor>.<VersionPatch>. The versioning scheme follows the semantic versioning, https://semver.org/.|^[A-Za-z0-9-_]+:[A-Za-z0-9-_]+:[A-Za-z0-9-_]+:[0-9]+.[0-9]+.[0-9]+$|(No format)|namespace:osdu:CoordinateReferenceSystem:2.7.112
groupType| |const string|required|Group Type|The OSDU group-type assigned to this resource object.|reference-data|(No format)|reference-data
version| |integer|optional|Version Number|The version number of this OSDU resource; set by the framework.|(No pattern)|int64|1562066009929332
acl.owners[]|[AbstractAccessControlList.1.0.0](../abstract/AbstractAccessControlList.1.0.0.md)|string|required|List of Owners|The list of owners of this data record formatted as an email (core.common.model.storage.validation.ValidationDoc.EMAIL_REGEX).|^[a-zA-Z0-9_+&*-]+(?:\.[a-zA-Z0-9_+&*-]+)*@(?:[a-zA-Z0-9-]+\.)+[a-zA-Z]{2,7}$|(No format)|(No example)
acl.viewers[]|[AbstractAccessControlList.1.0.0](../abstract/AbstractAccessControlList.1.0.0.md)|string|required|List of Viewers|The list of viewers to which this data record is accessible/visible/discoverable formatted as an email (core.common.model.storage.validation.ValidationDoc.EMAIL_REGEX).|^[a-zA-Z0-9_+&*-]+(?:\.[a-zA-Z0-9_+&*-]+)*@(?:[a-zA-Z0-9-]+\.)+[a-zA-Z]{2,7}$|(No format)|(No example)
legal.legaltags[]|[AbstractLegalTags.1.0.0](../abstract/AbstractLegalTags.1.0.0.md)|string|optional|Legal Tags|The list of legal tags, which resolve to legal properties (like country of origin, export classification code, etc.) and rules with the help of the Compliance Service.|(No pattern)|(No format)|(No example)
legal.otherRelevantDataCountries[]|[AbstractLegalTags.1.0.0](../abstract/AbstractLegalTags.1.0.0.md)|string|required|Other Relevant Data Countries|The list of other relevant data countries as an array of two-letter country codes, see https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2.|^[A-Z]{2,2}$|(No format)|(No example)
legal.status &rarr; [LegalStatus](LegalStatus.1.0.0.md)|[AbstractLegalTags.1.0.0](../abstract/AbstractLegalTags.1.0.0.md)|string|optional|Legal Status|The legal status. Set by the system after evaluation against the compliance rules associated with the "legaltags" using the Compliance Service.|^srn:&lt;namespace&gt;:reference-data\/LegalStatus:[^:]+:[0-9]*$ &rarr; [LegalStatus](LegalStatus.1.0.0.md)|(No format)|(No example)
resourceHomeRegionID &rarr; [OSDURegion](OSDURegion.1.0.0.md)| |string|optional|Resource Home Region ID|The name of the home [cloud environment] region for this OSDU resource object.|^srn:&lt;namespace&gt;:reference-data\/OSDURegion:[^:]+:[0-9]*$ &rarr; [OSDURegion](OSDURegion.1.0.0.md)|(No format)|(No example)
resourceHostRegionIDs[] &rarr; [OSDURegion](OSDURegion.1.0.0.md)| |string|optional|Resource Host Region ID|The name of the host [cloud environment] region(s) for this OSDU resource object.|^srn:&lt;namespace&gt;:reference-data\/OSDURegion:[^:]+:[0-9]*$ &rarr; [OSDURegion](OSDURegion.1.0.0.md)|(No format)|(No example)
resourceObjectCreationDateTime| |string|optional|Resource Object Creation DateTime|Timestamp of the time at which Version 1 of this OSDU resource object was originated.|(No pattern)|date-time|(No example)
resourceVersionCreationDateTime| |string|optional|Resource Version Creation DateTime|Timestamp of the time when the current version of this resource entered the OSDU.|(No pattern)|date-time|(No example)
resourceCurationStatus &rarr; [ResourceCurationStatus](ResourceCurationStatus.1.0.0.md)| |string|optional|Resource Curation Status|Describes the current Curation status.|^srn:&lt;namespace&gt;:reference-data\/ResourceCurationStatus:[^:]+:[0-9]*$ &rarr; [ResourceCurationStatus](ResourceCurationStatus.1.0.0.md)|(No format)|(No example)
resourceLifecycleStatus &rarr; [ResourceLifecycleStatus](ResourceLifecycleStatus.1.0.0.md)| |string|optional|Resource Lifecycle Status|Describes the current Resource Lifecycle status.|^srn:&lt;namespace&gt;:reference-data\/ResourceLifecycleStatus:[^:]+:[0-9]*$ &rarr; [ResourceLifecycleStatus](ResourceLifecycleStatus.1.0.0.md)|(No format)|(No example)
resourceSecurityClassification &rarr; [ResourceSecurityClassification](ResourceSecurityClassification.1.0.0.md)| |string|optional|Resource Security Classification|Classifies the security level of the resource.|^srn:&lt;namespace&gt;:reference-data\/ResourceSecurityClassification:[^:]+:[0-9]*$ &rarr; [ResourceSecurityClassification](ResourceSecurityClassification.1.0.0.md)|(No format)|(No example)
ancestry.parents[]|[AbstractLegalParentList.1.0.0](../abstract/AbstractLegalParentList.1.0.0.md)|string|optional|Parents|An array of none, one or many entity references in the data ecosystem, which identify the source of data in the legal sense. Example: the 'parents' will be queried when e.g. the subscription of source data services is terminated; access to the derivatives is also terminated.|(No pattern)|(No format)|[]
meta[].kind|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|const string|required|UOM Reference Kind|The kind of reference, 'Unit' for FrameOfReferenceUOM.|Unit|(No format)|Unit
meta[].name|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|string|optional|UOM Unit Symbol|The unit symbol or name of the unit.|(No pattern)|(No format)|ft[US]
meta[].persistableReference|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|string|required|UOM Persistable Reference|The self-contained, persistable reference string uniquely identifying the Unit.|(No pattern)|(No format)|{&quot;abcd&quot;:{&quot;a&quot;:0.0,&quot;b&quot;:1200.0,&quot;c&quot;:3937.0,&quot;d&quot;:0.0},&quot;symbol&quot;:&quot;ft[US]&quot;,&quot;baseMeasurement&quot;:{&quot;ancestry&quot;:&quot;L&quot;,&quot;type&quot;:&quot;UM&quot;},&quot;type&quot;:&quot;UAD&quot;}
meta[].unitOfMeasureID &rarr; [UnitOfMeasure](UnitOfMeasure.1.0.0.md)|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|string|optional|Unit Of Measure Id|SRN to unit of measure reference.|^srn:&lt;namespace&gt;:reference-data\/UnitOfMeasure:[^:]+:[0-9]*$ &rarr; [UnitOfMeasure](UnitOfMeasure.1.0.0.md)|(No format)|srn:&lt;namespace&gt;:reference-data/UnitOfMeasure:Energistics_UoM_ftUS:
meta[].propertyNames[]|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|string|optional|UOM Property Names|The list of property names, to which this meta data item provides Unit context to. Data structures, which come in a single frame of reference, can register the property name, others require a full path like "Data.StructureA.PropertyB" to define a unique context.|(No pattern)|(No format)|[&quot;HorizontalDeflection.EastWest&quot;, &quot;HorizontalDeflection.NorthSouth&quot;]
meta[].kind|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|const string|required|CRS Reference Kind|The kind of reference, constant 'CRS' for FrameOfReferenceCRS.|CRS|(No format)|CRS
meta[].name|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|string|optional|CRS Name|The name of the CRS.|(No pattern)|(No format)|NAD27 * OGP-Usa Conus / North Dakota South [32021,15851]
meta[].persistableReference|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|string|required|CRS Persistable Reference|The self-contained, persistable reference string uniquely identifying the CRS.|(No pattern)|(No format)|{&quot;authCode&quot;:{&quot;auth&quot;:&quot;EPSG&quot;,&quot;code&quot;:&quot;32615&quot;},&quot;type&quot;:&quot;LBC&quot;,&quot;ver&quot;:&quot;PE_10_3_1&quot;,&quot;name&quot;:&quot;WGS_1984_UTM_Zone_15N&quot;,&quot;wkt&quot;:&quot;PROJCS[\&quot;WGS_1984_UTM_Zone_15N\&quot;,GEOGCS[\&quot;GCS_WGS_1984\&quot;,DATUM[\&quot;D_WGS_1984\&quot;,SPHEROID[\&quot;WGS_1984\&quot;,6378137.0,298.257223563]],PRIMEM[\&quot;Greenwich\&quot;,0.0],UNIT[\&quot;Degree\&quot;,0.0174532925199433]],PROJECTION[\&quot;Transverse_Mercator\&quot;],PARAMETER[\&quot;False_Easting\&quot;,500000.0],PARAMETER[\&quot;False_Northing\&quot;,0.0],PARAMETER[\&quot;Central_Meridian\&quot;,-93.0],PARAMETER[\&quot;Scale_Factor\&quot;,0.9996],PARAMETER[\&quot;Latitude_Of_Origin\&quot;,0.0],UNIT[\&quot;Meter\&quot;,1.0],AUTHORITY[\&quot;EPSG\&quot;,32615]]&quot;}
meta[].coordinateReferenceSystemID &rarr; [CoordinateReferenceSystem](CoordinateReferenceSystem.1.0.0.md)|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|string|optional|Coordinate Reference System Id|SRN to CRS reference.|^srn:&lt;namespace&gt;:reference-data\/CoordinateReferenceSystem:[^:]+:[0-9]*$ &rarr; [CoordinateReferenceSystem](CoordinateReferenceSystem.1.0.0.md)|(No format)|srn:&lt;namespace&gt;:reference-data/CoordinateReferenceSystem:EPSG=32615:
meta[].propertyNames[]|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|string|optional|CRS Property Names|The list of property names, to which this meta data item provides CRS context to. Data structures, which come in a single frame of reference, can register the property name, others require a full path like "Data.StructureA.PropertyB" to define a unique context.|(No pattern)|(No format)|[&quot;KickOffPosition.X&quot;, &quot;KickOffPosition.Y&quot;]
meta[].kind|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|const string|required|DateTime Reference Kind|The kind of reference, constant 'DateTime', for FrameOfReferenceDateTime.|DateTime|(No format)|DateTime
meta[].name|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|string|optional|DateTime Name|The name of the DateTime format and reference.|(No pattern)|(No format)|UTC
meta[].persistableReference|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|string|required|DateTime Persistable Reference|The self-contained, persistable reference string uniquely identifying DateTime reference.|(No pattern)|(No format)|{&quot;format&quot;:&quot;yyyy-MM-ddTHH:mm:ssZ&quot;,&quot;timeZone&quot;:&quot;UTC&quot;,&quot;type&quot;:&quot;DTM&quot;}
meta[].propertyNames[]|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|string|optional|DateTime Property Names|The list of property names, to which this meta data item provides DateTime context to. Data structures, which come in a single frame of reference, can register the property name, others require a full path like "Data.StructureA.PropertyB" to define a unique context.|(No pattern)|(No format)|[&quot;Acquisition.StartTime&quot;, &quot;Acquisition.EndTime&quot;]
meta[].kind|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|const string|required|AzimuthReference Reference Kind|The kind of reference, constant 'AzimuthReference', for FrameOfReferenceAzimuthReference.|AzimuthReference|(No format)|AzimuthReference
meta[].name|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|string|optional|AzimuthReference Name|The name of the CRS or the symbol/name of the unit.|(No pattern)|(No format)|TrueNorth
meta[].persistableReference|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|string|required|AzimuthReference Persistable Reference|The self-contained, persistable reference string uniquely identifying AzimuthReference.|(No pattern)|(No format)|{&quot;code&quot;:&quot;TrueNorth&quot;,&quot;type&quot;:&quot;AZR&quot;}
meta[].propertyNames[]|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|string|optional|AzimuthReference Property Names|The list of property names, to which this meta data item provides AzimuthReference context to. Data structures, which come in a single frame of reference, can register the property name, others require a full path like "Data.StructureA.PropertyB" to define a unique context.|(No pattern)|(No format)|[&quot;Bearing&quot;]
source &rarr; [Organisation](../master-data/Organisation.1.0.0.md)| |string|optional|Data Source|Where did the data resource originate? This could be many kinds of entities, such as company, agency, team or individual.|^srn:&lt;namespace&gt;:master-data\/Organisation:[^:]+:[0-9]*$ &rarr; [Organisation](../master-data/Organisation.1.0.0.md)|(No format)|(No example)
existenceKind &rarr; [ExistenceKind](ExistenceKind.1.0.0.md)| |string|optional|Existence Kind|Where does this data resource sit in the cradle-to-grave span of its existence?|^srn:&lt;namespace&gt;:reference-data\/ExistenceKind:[^:]+:[0-9]*$ &rarr; [ExistenceKind](ExistenceKind.1.0.0.md)|(No format)|(No example)
licenseState &rarr; [LicenseState](LicenseState.1.0.0.md)| |string|optional|License State|Indicates what kind of ownership Company has over data.|^srn:&lt;namespace&gt;:reference-data\/LicenseState:[^:]+:[0-9]*$ &rarr; [LicenseState](LicenseState.1.0.0.md)|(No format)|(No example)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## Table of CoordinateReferenceSystem Data Properties (Version 1.0.0)

Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----
data.Name|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Name|The name of the entity instance.|(No pattern)|(No format)|(No example)
data.NameAlias[].AliasName|[AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Alias Name|Alternative Name value of defined name type for an object.|(No pattern)|(No format)|(No example)
data.NameAlias[].AliasNameTypeID &rarr; [AliasNameType](AliasNameType.1.0.0.md)|[AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Alias Name Type Id|A classification of alias names such as by role played or type of source, such as regulatory name, regulatory code, company code, international standard name, etc.|^srn:&lt;namespace&gt;:reference-data\/AliasNameType:[^:]+:[0-9]*$ &rarr; [AliasNameType](AliasNameType.1.0.0.md)|(No format)|(No example)
data.NameAlias[].DefinitionOrganisationID &rarr; [Organisation](../master-data/Organisation.1.0.0.md)|[AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Definition Organisation Id|Organisation that provided the name (the source).|^srn:&lt;namespace&gt;:master-data\/Organisation:[^:]+:[0-9]*$ &rarr; [Organisation](../master-data/Organisation.1.0.0.md)|(No format)|(No example)
data.NameAlias[].EffectiveDateTime|[AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Effective Date Time|The date and time when an alias name becomes effective.|(No pattern)|date-time|(No example)
data.NameAlias[].TerminationDateTime|[AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Termination Date Time|The data and time when an alias name is no longer in effect.|(No pattern)|date-time|(No example)
data.ID|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Id|Surrogate key to uniquely identify an instance in a domain list.|(No pattern)|(No format)|(No example)
data.InactiveIndicator|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|boolean|optional|Inactive Indicator|This is set to T (True) if the instance is no longer in use.|(No pattern)|(No format)|(No example)
data.Description|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Description|The text which describes a NAME TYPE in detail.|(No pattern)|(No format)|(No example)
data.Code|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Code|The abbreviation or mnemonic for a reference type if defined. Example: WELL and WLBR.|(No pattern)|(No format)|(No example)
data.AttributionAuthority|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Attribution Authority|Name of the authority, or organisation, which governs the entity value and from which it is sourced.|(No pattern)|(No format)|(No example)
data.AttributionPublication|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Attribution Publication|Name, URL, or other identifier of the publication, or repository, of the attribution source organisation from which the entity value is sourced.|(No pattern)|(No format)|(No example)
data.AttributionRevision|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Attribution Revision|The distinct instance of the attribution publication, by version number, sequence number, date of publication, etc., that was used for the entity value.|(No pattern)|(No format)|(No example)
data.CodeSpace| |string|optional|CRS CodeSpace|The namespace or authority name governing this CRS definition, e.g. EPSG for contents from the EPSG Geodetic Parameter Dataset.|(No pattern)|(No format)|(No example)
data.InformationSource| |string|optional|CRS InformationSource|The InformationSource providing the CRS definition if different from AttributionAuthority.|(No pattern)|(No format)|(No example)
data.RevisionDate| |string|optional|CRS Revision Date|The revision date of this CRS.|(No pattern)|date-time|(No example)
data.Kind| |string|optional|CRS Kind|The kind of CRS, e.g. bound, compound, derived, engineering, geocentric, geographic 2D, geographic 3D, projected, vertical.|(No pattern)|(No format)|(No example)
data.CodeAsNumber| |integer|optional|Code (int32)|The code as number as opposed to the Code defined as a string.|(No pattern)|int32|(No example)
data.CoordinateReferenceSystemType| |string|optional|CRS Type|The type of coordinate reference system. This is an enumeration of concrete sub-types.|(No pattern)|(No format)|(No example)
data.HorizontalCRS.AuthorityCode.Authority| |string|optional|Horizontal CRS Authority|The authority governing the 'Code'.|(No pattern)|(No format)|EPSG
data.HorizontalCRS.AuthorityCode.Code| |integer|optional|Horizontal CRS Code|The code assigned by the 'Authority'.|(No pattern)|int32|32615
data.HorizontalCRS.Name| |string|optional|Horizontal CRS Name.|The name of the HorizontalCrs.|(No pattern)|(No format)|WGS 84 / UTM zone 15N
data.HorizontalCRS.HorizontalCRSID &rarr; [CoordinateReferenceSystem](CoordinateReferenceSystem.1.0.0.md)| |string|optional|Horizontal CRS Reference|The relationship to the HorizontalCrs.|^srn:&lt;namespace&gt;:reference-data\/CoordinateReferenceSystem:[^:]+:[0-9]*$ &rarr; [CoordinateReferenceSystem](CoordinateReferenceSystem.1.0.0.md)|(No format)|srn:&lt;namespace&gt;:reference-data/CoordinateReferenceSystem:ProjectedCrs_EPSG_32615:
data.VerticalCRS.AuthorityCode.Authority| |string|optional|Vertical CRS Authority|The authority governing the 'Code'.|(No pattern)|(No format)|EPSG
data.VerticalCRS.AuthorityCode.Code| |integer|optional|Vertical CRS Code|The code assigned by the 'Authority'.|(No pattern)|int32|5714
data.VerticalCRS.Name| |string|optional|Vertical CRS Name.|The name of the VerticalCrs.|(No pattern)|(No format)|Mean Sea Level
data.VerticalCRS.VerticalCRSID &rarr; [CoordinateReferenceSystem](CoordinateReferenceSystem.1.0.0.md)| |string|optional|Vertical CRS Reference|The relationship to the VerticalCrs.|^srn:&lt;namespace&gt;:reference-data\/CoordinateReferenceSystem:[^:]+:[0-9]*$ &rarr; [CoordinateReferenceSystem](CoordinateReferenceSystem.1.0.0.md)|(No format)|srn:&lt;namespace&gt;:reference-data/CoordinateReferenceSystem:VerticalCrs_EPSG_5714:
data.Transformation.AuthorityCode.Authority| |string|optional|Transformation Authority|The authority governing the 'Code'.|(No pattern)|(No format)|EPSG
data.Transformation.AuthorityCode.Code| |integer|optional|Transformation Code|The code assigned by the 'Authority'.|(No pattern)|int32|1613
data.Transformation.Name| |string|optional|Transformation Name.|The name of the Transformation.|(No pattern)|(No format)|ED50 to WGS 84 (24)
data.Datum.AuthorityCode.Authority| |string|optional|Datum Authority|The authority governing the 'Code'.|(No pattern)|(No format)|EPSG
data.Datum.AuthorityCode.Code| |integer|optional|Datum Code|The code assigned by the 'Authority'.|(No pattern)|int32|6230
data.Datum.Name| |string|optional|Datum Name.|The name of the Datum.|(No pattern)|(No format)|(No example)
data.DatumEnsemble.AuthorityCode.Authority| |string|optional|DatumEnsemble Authority|The authority governing the 'Code'.|(No pattern)|(No format)|EPSG
data.DatumEnsemble.AuthorityCode.Code| |integer|optional|DatumEnsemble Code|The code assigned by the 'Authority'.|(No pattern)|int32|6326
data.DatumEnsemble.Name| |string|optional|DatumEnsemble Name.|The name of the DatumEnsemble.|(No pattern)|(No format)|World Geodetic System 1984 ensemble
data.Projection.AuthorityCode.Authority| |string|optional|Projection Operation Authority|The projection operation  authority governing the 'Code'.|(No pattern)|(No format)|EPSG
data.Projection.AuthorityCode.Code| |integer|optional|Projection Operation Code|The projection operation code assigned by the 'Authority'.|(No pattern)|int32|16031
data.Projection.Name| |string|optional|Projection Name.|The name of the projection.|(No pattern)|(No format)|UTM zone 31N
data.BaseCRS.AuthorityCode.Authority| |string|optional|Base CRS Authority|The authority governing the 'Code'.|(No pattern)|(No format)|EPSG
data.BaseCRS.AuthorityCode.Code| |integer|optional|Base CRS Code|The code assigned by the 'Authority'.|(No pattern)|int32|4230
data.BaseCRS.Name| |string|optional|Base CRS Name.|The name of the base CRS.|(No pattern)|(No format)|ED50
data.BaseCRS.BaseCRSID &rarr; [CoordinateReferenceSystem](CoordinateReferenceSystem.1.0.0.md)| |string|optional|BaseCRS Reference|The relationship to the BaseCRS.|^srn:&lt;namespace&gt;:reference-data\/CoordinateReferenceSystem:[^:]+:[0-9]*$ &rarr; [CoordinateReferenceSystem](CoordinateReferenceSystem.1.0.0.md)|(No format)|srn:&lt;namespace&gt;:reference-data/CoordinateReferenceSystem:GeodeticCrs_EPSG_4230:
data.SourceCRS.AuthorityCode.Authority| |string|optional|Source CRS Authority|The authority governing the 'Code'.|(No pattern)|(No format)|EPSG
data.SourceCRS.AuthorityCode.Code| |integer|optional|Source CRS Code|The code assigned by the 'Authority'.|(No pattern)|int32|23031
data.SourceCRS.Name| |string|optional|Source CRS Name.|The name of the Source CRS.|(No pattern)|(No format)|ED50 / UTM zone 31N
data.SourceCRS.SourceCRSID &rarr; [CoordinateReferenceSystem](CoordinateReferenceSystem.1.0.0.md)| |string|optional|Source CRS Reference|The relationship to the source CoordinateRefSystem.|^srn:&lt;namespace&gt;:reference-data\/CoordinateReferenceSystem:[^:]+:[0-9]*$ &rarr; [CoordinateReferenceSystem](CoordinateReferenceSystem.1.0.0.md)|(No format)|srn:&lt;namespace&gt;:reference-data/CoordinateReferenceSystem:ProjectedCrs_EPSG_23031:
data.TargetCRS.AuthorityCode.Authority| |string|optional|Target CRS Authority|The authority governing the 'Code'.|(No pattern)|(No format)|EPSG
data.TargetCRS.AuthorityCode.Code| |integer|optional|Target CRS Code|The code assigned by the 'Authority'.|(No pattern)|int32|4326
data.TargetCRS.Name| |string|optional|Target CRS Name.|The name of the base CRS.|(No pattern)|(No format)|WGS 84
data.TargetCRS.TargetCRSID &rarr; [CoordinateReferenceSystem](CoordinateReferenceSystem.1.0.0.md)| |string|optional|Target CRS Reference|The relationship to the TargetCRS.|^srn:&lt;namespace&gt;:reference-data\/CoordinateReferenceSystem:[^:]+:[0-9]*$ &rarr; [CoordinateReferenceSystem](CoordinateReferenceSystem.1.0.0.md)|(No format)|srn:&lt;namespace&gt;:reference-data/CoordinateReferenceSystem:GeodeticCrs_EPSG_4326:
data.Usages[].AuthorityCode.Authority| |string|optional|Usage Authority|The authority governing the 'Code'.|(No pattern)|(No format)|EPSG
data.Usages[].AuthorityCode.Code| |integer|optional|Usage Code|The code assigned by the 'Authority'.|(No pattern)|int32|6394
data.Usages[].Name| |string|optional|Usage Name.|The name of the Usage.|(No pattern)|(No format)|Europe - 0°E to 6°E and ED50 by country
data.Usages[].Extent.AuthorityCode.Authority| |string|optional|Extent Authority|The authority governing the 'Code'.|(No pattern)|(No format)|EPSG
data.Usages[].Extent.AuthorityCode.Code| |integer|optional|Extent Code|The code assigned by the 'Authority'.|(No pattern)|int32|1634
data.Usages[].Extent.Name| |string|optional|Extent Name.|The name of the Extent.|(No pattern)|(No format)|Europe - 0°E to 6°E and ED50 by country
data.Usages[].Extent.BoundingBoxSouthBoundLatitude| |number|optional|South Latitude|Southern latitude limit of the bounding box in degrees based on WGS 84|(No pattern)|(No format)|38.56
data.Usages[].Extent.BoundingBoxWestBoundLongitude| |number|optional|West Longitude|Western latitude limit of the bounding box in degrees based on WGS 84|(No pattern)|(No format)|0.0
data.Usages[].Extent.BoundingBoxEastBoundLongitude| |number|optional|East Longitude|Eastern latitude limit of the bounding box in degrees based on WGS 84|(No pattern)|(No format)|6.01
data.Usages[].Extent.BoundingBoxNorthBoundLatitude| |number|optional|North Latitude|Northern latitude limit of the bounding box in degrees based on WGS 84|(No pattern)|(No format)|82.41
data.Usages[].Scope.AuthorityCode.Authority| |string|optional|Scope Authority|The authority governing the 'Code'.|(No pattern)|(No format)|EPSG
data.Usages[].Scope.AuthorityCode.Code| |integer|optional|Scope Code|The code assigned by the 'Authority'.|(No pattern)|int32|1142
data.Usages[].Scope.Name| |string|optional|Scope Name.|The name of the Scope.|(No pattern)|(No format)|Engineering survey, topographic mapping.
data.CoordinateSystem.AuthorityCode.Authority| |string|optional|CoordinateSystem Authority|The authority governing the 'Code'.|(No pattern)|(No format)|EPSG
data.CoordinateSystem.AuthorityCode.Code| |integer|optional|CoordinateSystem Code|The code assigned by the 'Authority'.|(No pattern)|int32|4400
data.CoordinateSystem.Name| |string|optional|Coordinate System Name.|The name of the Coordinate System.|(No pattern)|(No format)|Cartesian 2D CS. Axes: easting, northing (E,N). Orientations: east, north. UoM: m.
data.PreferredUsage.AuthorityCode.Authority| |string|optional|Preferred Usage Authority|The authority governing the 'Code'.|(No pattern)|(No format)|EPSG
data.PreferredUsage.AuthorityCode.Code| |integer|optional|Preferred Usage Code|The code assigned by the 'Authority'.|(No pattern)|int32|6394
data.PreferredUsage.Name| |string|optional|Preferred Usage Name.|The name of the Usage.|(No pattern)|(No format)|Europe - 0°E to 6°E and ED50 by country
data.PreferredUsage.Extent.AuthorityCode.Authority| |string|optional|Preferred Extent Authority|The authority governing the 'Code'.|(No pattern)|(No format)|EPSG
data.PreferredUsage.Extent.AuthorityCode.Code| |integer|optional|Preferred Extent Code|The code assigned by the 'Authority'.|(No pattern)|int32|1634
data.PreferredUsage.Extent.Name| |string|optional|Preferred Extent Name.|The name of the Extent.|(No pattern)|(No format)|Europe - 0°E to 6°E and ED50 by country
data.PreferredUsage.Extent.BoundingBoxSouthBoundLatitude| |number|optional|Preferred South Latitude|Southern latitude limit of the bounding box in degrees based on WGS 84|(No pattern)|(No format)|38.56
data.PreferredUsage.Extent.BoundingBoxWestBoundLongitude| |number|optional|Preferred West Longitude|Western latitude limit of the bounding box in degrees based on WGS 84|(No pattern)|(No format)|0.0
data.PreferredUsage.Extent.BoundingBoxEastBoundLongitude| |number|optional|Preferred East Longitude|Eastern latitude limit of the bounding box in degrees based on WGS 84|(No pattern)|(No format)|6.01
data.PreferredUsage.Extent.BoundingBoxNorthBoundLatitude| |number|optional|Preferred North Latitude|Northern latitude limit of the bounding box in degrees based on WGS 84|(No pattern)|(No format)|82.41
data.PreferredUsage.Scope.AuthorityCode.Authority| |string|optional|Preferred Scope Authority|The authority governing the 'Code'.|(No pattern)|(No format)|EPSG
data.PreferredUsage.Scope.AuthorityCode.Code| |integer|optional|Preferred Scope Code|The code assigned by the 'Authority'.|(No pattern)|int32|1142
data.PreferredUsage.Scope.Name| |string|optional|Preferred Scope Name.|The name of the Scope.|(No pattern)|(No format)|Engineering survey, topographic mapping.
data.PersistableReference| |string|optional|Persistable Reference|Used for export and actionable instructions to a conversion/transformation engine. It is initially based on Esri well-known text (WKT). Eventually, when Esri WKT are convertible into ISO WKT and vice versa, the definition can be replaced by https://proj.org/schemas/v0.2/projjson.schema.json.|(No pattern)|(No format)|(No example)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
 
# E-R Diagram CoordinateReferenceSystem
 
![CoordinateReferenceSystem.1.0.0](../_diagrams/reference-data/CoordinateReferenceSystem.1.0.0.png)
 
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
# Copyright Notice
_**Copyright 2020, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._