# OSDU AbstractResource

 
Cumulative Name|Parent Type|Value Type|Title|Description|Pattern|Format|Example
-----|-----|-----|-----|-----|-----|-----|-----
id| |string|Entity ID|The SRN which identifies this OSDU resource object without version.|(No pattern)|(No format)|urn:www.bigoil.com/nam:master-data/Wellbore:MyWellbore
kind| |string|Entity Kind|The schema identification for the OSDU resource object following the pattern <Namespace>:<Source>:<Type>:<VersionMajor>.<VersionMiddle>.<VersionMinor>|[A-Za-z0-9-_]+:[A-Za-z0-9-_]+:[A-Za-z0-9-_]+:[0-9]+.[0-9]+.[0-9]+|(No format)|(No example)
GroupType| |string|Group Type|The OSDU GroupType assigned to this resource object.|(No pattern)|(No format)|(No example)
version| |number|Version Number|The version number of this OSDU resource; set by the framework.|(No pattern)|int64|1831253916104085
acl.Owners[]|[AbstractAccessControlList](AbstractAccessControlList.md)|string|List of Owners|The list of owners of this data record.|(No pattern)|(No format)|(No example)
acl.Viewers[]|[AbstractAccessControlList](AbstractAccessControlList.md)|string|List of Viewers|The list of viewers to which this data record is accessible/visible/discoverable.|(No pattern)|(No format)|(No example)
legal.LegalTags[]|[AbstractLegalTags](AbstractLegalTags.md)|string|Legal Tags|The list of legal tags.|(No pattern)|(No format)|(No example)
legal.OtherRelevantDataCountries[]|[AbstractLegalTags](AbstractLegalTags.md)|string|Other Relevant Data Countries|The list of other relevant data countries.|srn:master-data/GeoPoliticalEntity:[^:]+:[0-9]*|(No format)|(No example)
legal.Status|[AbstractLegalTags](AbstractLegalTags.md)|string|Legal Status|The legal status.|srn:reference-data/LegalStatus:[^:]+:[0-9]*|(No format)|(No example)
ResourceHomeRegionID referring to [OSDURegion](OSDURegion.md)| |string|Resource Home Region ID|The name of the home [cloud environment] region for this OSDU resource object.|srn:reference-data/OSDURegion:[A-Za-z0-9-]+:[0-9]*|(No format)|(No example)
ResourceHostRegionIDs[]| |string|Resource Host Region ID|The name of the host [cloud environment] region(s) for this OSDU resource object.|srn:reference-data/OSDURegion:[A-Za-z0-9-]+:[0-9]*|(No format)|(No example)
ResourceObjectCreationDateTime| |string|Resource Object Creation DateTime|Timestamp of the time at which Version 1 of this OSDU resource object was originated.|(No pattern)|date-time|(No example)
ResourceVersionCreationDateTime| |string|Resource Version Creation DateTime|Timestamp of the time when the current version of this resource entered the OSDU.|(No pattern)|date-time|(No example)
ResourceCurationStatus| |string|Resource Curation Status|Describes the current Curation status.|(No pattern)|(No format)|(No example)
ResourceLifecycleStatus| |string|Resource Lifecycle Status|Describes the current Resource Lifecycle status.|(No pattern)|(No format)|(No example)
ResourceSecurityClassification| |string|Resource Security Classification|Classifies the security level of the resource.|(No pattern)|(No format)|(No example)
ancestry.Parents[]|[AbstractLegalParentList](AbstractLegalParentList.md)|string|Parents|An array of none, one or many entity references in the data ecosystem, which identify the source of data in the legal sense. Example: the 'parents' will be queried when e.g. the subscription of source data services is terminated; access to the derivatives is also terminated.|(No pattern)|(No format)|[]
PersistableReferences[].Kind|[AbstractMetaItem](AbstractMetaItem.md)|string|Reference Kind|The kind of reference, unit, measurement, CRS or azimuth reference.|(No pattern)|(No format)|(No example)
PersistableReferences[].Name|[AbstractMetaItem](AbstractMetaItem.md)|string|Name or Symbol|The name of the CRS or the symbol/name of the unit.|(No pattern)|(No format)|NAD27 * OGP-Usa Conus / North Dakota South [32021,15851]
PersistableReferences[].PersistableReference|[AbstractMetaItem](AbstractMetaItem.md)|string|Persistable Reference|The persistable reference string uniquely identifying the CRS or Unit.|(No pattern)|(No format)|{"scaleOffset":{"scale":0.3048006096012192,"offset":0.0},"symbol":"ftUS","baseMeasurement":{"ancestry":"Length","type":"UM"},"type":"USO"}
PersistableReferences[].PropertyNames[]|[AbstractMetaItem](AbstractMetaItem.md)|string|Property Names|The list of property names, to which this meta data item provides Unit/CRS context to. Data structures, which come in a single frame of reference, can register the property name, others require a full path like "data.structureA.propertyB" to define a unique context.|(No pattern)|(No format)|["elevationFromMsl", "totalDepthMdDriller", "wellHeadProjected"]
PersistableReferences[].PropertyValues[]|[AbstractMetaItem](AbstractMetaItem.md)|string|Property Values|The list of property values, to which this meta data item provides Unit/CRS context to. Typically a unit symbol is a value to a data structure; this symbol is then registered in this propertyValues array and the persistableReference provides the absolute reference.|(No pattern)|(No format)|["F", "ftUS", "deg"]
PersistableReferences[].Uncertainty|[AbstractMetaItem](AbstractMetaItem.md)|number|Uncertainty|The uncertainty of the values measured given the unit or CRS unit.|(No pattern)|(No format)|(No example)
Source| |string|Data Source|Where did the data resource originate? This could be many kinds of entities, such as company, agency, team or individual.|srn:master-data/Organisation:[A-Za-z0-9-]+:[0-9]*|(No format)|(No example)
ExistenceKind| |string|Existence Kind|Where does this data resource sit in the cradle-to-grave span of its existence?.|(No pattern)|(No format)|(No example)
LicenseState| |string|License State|Indicates what kind of ownership Company has over data.|(No pattern)|(No format)|(No example)
 
[Back to Overview README](../README.md)

# E-R Diagram AbstractResource

![Abstract Resources](./AbstractResource.png)
 
[Back to Overview README](../README.md)
