<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# Agreement 
A contract or other covenant between Company and counterparties which is relevant to the data universe because it includes terms governing use of data.
* Governance Authorities: srn:osdu:reference-data/OrganisationType:osdu
* Link to &rarr; [Authoring Schema Agreement.1.0.0](../../Authoring/master-data/Agreement.1.0.0.json)
* Link to &rarr; [Generated Schema Agreement.1.0.0](../../Generated/master-data/Agreement.1.0.0.json)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
## Table of Agreement Properties (Version 1.0.0)
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----
ID| |string|required|Entity ID|The SRN which identifies this OSDU resource object without version.|^srn:&lt;namespace&gt;:master-data\/Agreement:[^:]+$ &rarr; [Agreement](Agreement.1.0.0.md)|(No format)|srn:&lt;namespace&gt;:master-data/Agreement:727de5db-ff06-53a8-95af-a24816e1e96a
Kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern <Namespace>:<Source>:<Type>:<VersionMajor>.<VersionMinor>.<VersionPatch>. The versioning scheme follows the semantic versioning, https://semver.org/.|^[A-Za-z0-9-_]+:[A-Za-z0-9-_]+:[A-Za-z0-9-_]+:[0-9]+.[0-9]+.[0-9]+$|(No format)|namespace:osdu:Agreement:2.7.112
GroupType| |const string|required|Group Type|The OSDU GroupType assigned to this resource object.|master-data|(No format)|master-data
Version| |number|required|Version Number|The version number of this OSDU resource; set by the framework.|(No pattern)|int64|1831253916104085
ACL.Owners[]|[AbstractAccessControlList.1.0.0](../abstract/AbstractAccessControlList.1.0.0.md)|string|required|List of Owners|The list of owners of this data record.|(No pattern)|(No format)|(No example)
ACL.Viewers[]|[AbstractAccessControlList.1.0.0](../abstract/AbstractAccessControlList.1.0.0.md)|string|required|List of Viewers|The list of viewers to which this data record is accessible/visible/discoverable.|(No pattern)|(No format)|(No example)
Legal.LegalTags[]|[AbstractLegalTags.1.0.0](../abstract/AbstractLegalTags.1.0.0.md)|string|required|Legal Tags|The list of legal tags.|(No pattern)|(No format)|(No example)
Legal.OtherRelevantDataCountries[] &rarr; [GeoPoliticalEntity](GeoPoliticalEntity.1.0.0.md)|[AbstractLegalTags.1.0.0](../abstract/AbstractLegalTags.1.0.0.md)|string|required|Other Relevant Data Countries|The list of other relevant data countries.|^srn:&lt;namespace&gt;:master-data\/GeoPoliticalEntity:[^:]+:[0-9]*$ &rarr; [GeoPoliticalEntity](GeoPoliticalEntity.1.0.0.md)|(No format)|(No example)
Legal.Status &rarr; [LegalStatus](../reference-data/LegalStatus.1.0.0.md)|[AbstractLegalTags.1.0.0](../abstract/AbstractLegalTags.1.0.0.md)|string|optional|Legal Status|The legal status.|^srn:&lt;namespace&gt;:reference-data\/LegalStatus:[^:]+:[0-9]*$ &rarr; [LegalStatus](../reference-data/LegalStatus.1.0.0.md)|(No format)|(No example)
ResourceHomeRegionID &rarr; [OSDURegion](../reference-data/OSDURegion.1.0.0.md)| |string|optional|Resource Home Region ID|The name of the home [cloud environment] region for this OSDU resource object.|^srn:&lt;namespace&gt;:reference-data\/OSDURegion:[^:]+:[0-9]*$ &rarr; [OSDURegion](../reference-data/OSDURegion.1.0.0.md)|(No format)|(No example)
ResourceHostRegionIDs[] &rarr; [OSDURegion](../reference-data/OSDURegion.1.0.0.md)| |string|optional|Resource Host Region ID|The name of the host [cloud environment] region(s) for this OSDU resource object.|^srn:&lt;namespace&gt;:reference-data\/OSDURegion:[^:]+:[0-9]*$ &rarr; [OSDURegion](../reference-data/OSDURegion.1.0.0.md)|(No format)|(No example)
ResourceObjectCreationDateTime| |string|required|Resource Object Creation DateTime|Timestamp of the time at which Version 1 of this OSDU resource object was originated.|(No pattern)|date-time|(No example)
ResourceVersionCreationDateTime| |string|required|Resource Version Creation DateTime|Timestamp of the time when the current version of this resource entered the OSDU.|(No pattern)|date-time|(No example)
ResourceCurationStatus &rarr; [ResourceCurationStatus](../reference-data/ResourceCurationStatus.1.0.0.md)| |string|optional|Resource Curation Status|Describes the current Curation status.|^srn:&lt;namespace&gt;:reference-data\/ResourceCurationStatus:[^:]+:[0-9]*$ &rarr; [ResourceCurationStatus](../reference-data/ResourceCurationStatus.1.0.0.md)|(No format)|(No example)
ResourceLifecycleStatus &rarr; [ResourceLifecycleStatus](../reference-data/ResourceLifecycleStatus.1.0.0.md)| |string|optional|Resource Lifecycle Status|Describes the current Resource Lifecycle status.|^srn:&lt;namespace&gt;:reference-data\/ResourceLifecycleStatus:[^:]+:[0-9]*$ &rarr; [ResourceLifecycleStatus](../reference-data/ResourceLifecycleStatus.1.0.0.md)|(No format)|(No example)
ResourceSecurityClassification &rarr; [ResourceSecurityClassification](../reference-data/ResourceSecurityClassification.1.0.0.md)| |string|optional|Resource Security Classification|Classifies the security level of the resource.|^srn:&lt;namespace&gt;:reference-data\/ResourceSecurityClassification:[^:]+:[0-9]*$ &rarr; [ResourceSecurityClassification](../reference-data/ResourceSecurityClassification.1.0.0.md)|(No format)|(No example)
Ancestry.Parents[]|[AbstractLegalParentList.1.0.0](../abstract/AbstractLegalParentList.1.0.0.md)|string|optional|Parents|An array of none, one or many entity references in the data ecosystem, which identify the source of data in the legal sense. Example: the 'parents' will be queried when e.g. the subscription of source data services is terminated; access to the derivatives is also terminated.|(No pattern)|(No format)|[]
FrameOfReference[].Kind|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|const string|required|UOM Reference Kind|The kind of reference, 'Unit' for FrameOfReferenceUOM.|Unit|(No format)|Unit
FrameOfReference[].Name|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|string|optional|UOM Unit Symbol|The unit symbol or name of the unit.|(No pattern)|(No format)|ft[US]
FrameOfReference[].PersistableReference|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|string|required|UOM Persistable Reference|The self-contained, persistable reference string uniquely identifying the Unit.|(No pattern)|(No format)|{&quot;abcd&quot;:{&quot;a&quot;:0.0,&quot;b&quot;:1200.0,&quot;c&quot;:3937.0,&quot;d&quot;:0.0},&quot;symbol&quot;:&quot;ft[US]&quot;,&quot;baseMeasurement&quot;:{&quot;ancestry&quot;:&quot;L&quot;,&quot;type&quot;:&quot;UM&quot;},&quot;type&quot;:&quot;UAD&quot;}
FrameOfReference[].UnitOfMeasureID &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|string|optional|Unit Of Measure Id|SRN to unit of measure reference.|^srn:&lt;namespace&gt;:reference-data\/UnitOfMeasure:[^:]+:[0-9]*$ &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)|(No format)|srn:&lt;namespace&gt;:reference-data/UnitOfMeasure:Energistics_UoM_ftUS:
FrameOfReference[].PropertyNames[]|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|string|optional|UOM Property Names|The list of property names, to which this meta data item provides Unit context to. Data structures, which come in a single frame of reference, can register the property name, others require a full path like "Data.StructureA.PropertyB" to define a unique context.|(No pattern)|(No format)|[&quot;HorizontalDeflection.EastWest&quot;, &quot;HorizontalDeflection.NorthSouth&quot;]
FrameOfReference[].Kind|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|const string|required|CRS Reference Kind|The kind of reference, constant 'CRS' for FrameOfReferenceCRS.|CRS|(No format)|CRS
FrameOfReference[].Name|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|string|optional|CRS Name|The name of the CRS.|(No pattern)|(No format)|NAD27 * OGP-Usa Conus / North Dakota South [32021,15851]
FrameOfReference[].PersistableReference|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|string|required|CRS Persistable Reference|The self-contained, persistable reference string uniquely identifying the CRS.|(No pattern)|(No format)|{&quot;authCode&quot;:{&quot;auth&quot;:&quot;EPSG&quot;,&quot;code&quot;:&quot;32615&quot;},&quot;type&quot;:&quot;LBC&quot;,&quot;ver&quot;:&quot;PE_10_3_1&quot;,&quot;name&quot;:&quot;WGS_1984_UTM_Zone_15N&quot;,&quot;wkt&quot;:&quot;PROJCS[\&quot;WGS_1984_UTM_Zone_15N\&quot;,GEOGCS[\&quot;GCS_WGS_1984\&quot;,DATUM[\&quot;D_WGS_1984\&quot;,SPHEROID[\&quot;WGS_1984\&quot;,6378137.0,298.257223563]],PRIMEM[\&quot;Greenwich\&quot;,0.0],UNIT[\&quot;Degree\&quot;,0.0174532925199433]],PROJECTION[\&quot;Transverse_Mercator\&quot;],PARAMETER[\&quot;False_Easting\&quot;,500000.0],PARAMETER[\&quot;False_Northing\&quot;,0.0],PARAMETER[\&quot;Central_Meridian\&quot;,-93.0],PARAMETER[\&quot;Scale_Factor\&quot;,0.9996],PARAMETER[\&quot;Latitude_Of_Origin\&quot;,0.0],UNIT[\&quot;Meter\&quot;,1.0],AUTHORITY[\&quot;EPSG\&quot;,32615]]&quot;}
FrameOfReference[].CoordinateReferenceSystemID &rarr; [CoordinateReferenceSystem](../reference-data/CoordinateReferenceSystem.1.0.0.md)|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|string|optional|Coordinate Reference System Id|SRN to CRS reference.|^srn:&lt;namespace&gt;:reference-data\/CoordinateReferenceSystem:[^:]+:[0-9]*$ &rarr; [CoordinateReferenceSystem](../reference-data/CoordinateReferenceSystem.1.0.0.md)|(No format)|srn:&lt;namespace&gt;:reference-data/CoordinateReferenceSystem:EPSG=32615:
FrameOfReference[].PropertyNames[]|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|string|optional|CRS Property Names|The list of property names, to which this meta data item provides CRS context to. Data structures, which come in a single frame of reference, can register the property name, others require a full path like "Data.StructureA.PropertyB" to define a unique context.|(No pattern)|(No format)|[&quot;KickOffPosition.X&quot;, &quot;KickOffPosition.Y&quot;]
FrameOfReference[].Kind|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|const string|required|DateTime Reference Kind|The kind of reference, constant 'DateTime', for FrameOfReferenceDateTime.|DateTime|(No format)|DateTime
FrameOfReference[].Name|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|string|optional|DateTime Name|The name of the DateTime format and reference.|(No pattern)|(No format)|UTC
FrameOfReference[].PersistableReference|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|string|required|DateTime Persistable Reference|The self-contained, persistable reference string uniquely identifying DateTime reference.|(No pattern)|(No format)|{&quot;format&quot;:&quot;yyyy-MM-ddTHH:mm:ssZ&quot;,&quot;timeZone&quot;:&quot;UTC&quot;,&quot;type&quot;:&quot;DTM&quot;}
FrameOfReference[].PropertyNames[]|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|string|optional|DateTime Property Names|The list of property names, to which this meta data item provides DateTime context to. Data structures, which come in a single frame of reference, can register the property name, others require a full path like "Data.StructureA.PropertyB" to define a unique context.|(No pattern)|(No format)|[&quot;Acquisition.StartTime&quot;, &quot;Acquisition.EndTime&quot;]
FrameOfReference[].Kind|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|const string|required|AzimuthReference Reference Kind|The kind of reference, constant 'AzimuthReference', for FrameOfReferenceAzimuthReference.|AzimuthReference|(No format)|AzimuthReference
FrameOfReference[].Name|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|string|optional|AzimuthReference Name|The name of the CRS or the symbol/name of the unit.|(No pattern)|(No format)|TrueNorth
FrameOfReference[].PersistableReference|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|string|required|AzimuthReference Persistable Reference|The self-contained, persistable reference string uniquely identifying AzimuthReference.|(No pattern)|(No format)|{&quot;code&quot;:&quot;TrueNorth&quot;,&quot;type&quot;:&quot;AZR&quot;}
FrameOfReference[].PropertyNames[]|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|string|optional|AzimuthReference Property Names|The list of property names, to which this meta data item provides AzimuthReference context to. Data structures, which come in a single frame of reference, can register the property name, others require a full path like "Data.StructureA.PropertyB" to define a unique context.|(No pattern)|(No format)|[&quot;Bearing&quot;]
Source &rarr; [Organisation](Organisation.1.0.0.md)| |string|optional|Data Source|Where did the data resource originate? This could be many kinds of entities, such as company, agency, team or individual.|^srn:&lt;namespace&gt;:master-data\/Organisation:[^:]+:[0-9]*$ &rarr; [Organisation](Organisation.1.0.0.md)|(No format)|(No example)
ExistenceKind &rarr; [ExistenceKind](../reference-data/ExistenceKind.1.0.0.md)| |string|optional|Existence Kind|Where does this data resource sit in the cradle-to-grave span of its existence?|^srn:&lt;namespace&gt;:reference-data\/ExistenceKind:[^:]+:[0-9]*$ &rarr; [ExistenceKind](../reference-data/ExistenceKind.1.0.0.md)|(No format)|(No example)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## Table of Agreement Data Properties (Version 1.0.0)

Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----
Data.AgreementIdentifier| |string|optional|Agreement Identifier|Natural unique identifier of an agreement.|(No pattern)|(No format)|(No example)
Data.AgreementName| |string|optional|Agreement Name|Familiar name of agreement.  May be a code name for highly restricted agreements.|(No pattern)|(No format)|(No example)
Data.AgreementExternalID| |string|optional|Agreement External Id|Unique identifier of agreement in Company contracts system of record.|(No pattern)|(No format)|(No example)
Data.AgreementExternalSystem| |string|optional|Agreement External System|Name of Company contracts system of record containing authorized version of agreement.|(No pattern)|(No format)|(No example)
Data.AgreementParentID &rarr; [Agreement](Agreement.1.0.0.md)| |string|optional|Agreement Parent Id|Reference to master agreement or other parental agreement in a hierarchy of related agreements.|^srn:&lt;namespace&gt;:master-data\/Agreement:[^:]+:[0-9]+$ &rarr; [Agreement](Agreement.1.0.0.md)|(No format)|(No example)
Data.AgreementTypeID &rarr; [AgreementType](../reference-data/AgreementType.1.0.0.md)| |string|optional|Agreement Type Id|General purpose of agreement, such as license, purchase, trade, NDA.|^srn:&lt;namespace&gt;:reference-data\/AgreementType:[^:]+:[0-9]*$ &rarr; [AgreementType](../reference-data/AgreementType.1.0.0.md)|(No format)|(No example)
Data.EffectiveDate| |string|optional|Effective Date|The Date when the agreement was put in force.|(No pattern)|date-time|(No example)
Data.Counterparties[] &rarr; [Organisation](Organisation.1.0.0.md)| |string|optional|Counterparties|A list of references to legal entities which are party to the agreement in addition to Company.|^srn:&lt;namespace&gt;:master-data\/Organisation:[^:]+:[0-9]*$ &rarr; [Organisation](Organisation.1.0.0.md)|(No format)|(No example)
Data.Terms[].ObligationTypeID &rarr; [ObligationType](../reference-data/ObligationType.1.0.0.md)| |string|optional|Obligation Type Id|Reference to the general class of obligation, such as nondisclosure, termination of use, non-assignment, export restriction, limitation on derivatives.|^srn:&lt;namespace&gt;:reference-data\/ObligationType:[^:]+:[0-9]*$ &rarr; [ObligationType](../reference-data/ObligationType.1.0.0.md)|(No format)|(No example)
Data.Terms[].ObligationDescription| |string|optional|Obligation Description|Lengthy description of a legal restriction imposed on data governed by the agreement.|(No pattern)|(No format)|(No example)
Data.Terms[].StartDate| |string|optional|Start Date|The Date when the obligation becomes enforceable.|(No pattern)|date-time|(No example)
Data.Terms[].EndDate| |string|optional|End Date|The Date when the obligation no longer needs to be fulfilled.|(No pattern)|date-time|(No example)
Data.RestrictedResources[].ResourceID| |string|optional|Resource Id|Reference to an information Resource which is governed by the agreement.|^srn:<namespace>:[A-Za-z-]+\/[A-Za-z0-9]+:[^:]+:[0-9]+$|(No format)|(No example)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
 
# E-R Diagram Agreement
 
![Agreement.1.0.0](../_diagrams/master-data/Agreement.1.0.0.png)
 
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 