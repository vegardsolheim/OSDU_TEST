# DataCollection
A data collection entity.
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----
ID| |string|required|Entity ID|The SRN which identifies this OSDU resource object without version.|^srn:&lt;namespace&gt;:data-collection\/DataCollection:[^:]+$|(No format)|srn:<namespace>:data-collection/DataCollection:38d256ba-2ac2-501d-8a05-4be98c245e0e
Kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern <Namespace>:<Source>:<Type>:<VersionMajor>.<VersionMiddle>.<VersionMinor>|^[A-Za-z0-9-_]+:[A-Za-z0-9-_]+:[A-Za-z0-9-_]+:[0-9]+.[0-9]+.[0-9]+$|(No format)|authority:namespace:DataCollection:2.7.112
GroupType| |const string|required|Group Type|The OSDU GroupType assigned to this resource object.|data-collection|(No format)|data-collection
Version| |number|required|Version Number|The version number of this OSDU resource; set by the framework.|(No pattern)|int64|1831253916104085
ACL.Owners[]|[AbstractAccessControlList](../reference-data/AbstractAccessControlList.md)|string|required|List of Owners|The list of owners of this data record.|(No pattern)|(No format)|(No example)
ACL.Viewers[]|[AbstractAccessControlList](../reference-data/AbstractAccessControlList.md)|string|required|List of Viewers|The list of viewers to which this data record is accessible/visible/discoverable.|(No pattern)|(No format)|(No example)
Legal.LegalTags[]|[AbstractLegalTags](../reference-data/AbstractLegalTags.md)|string|required|Legal Tags|The list of legal tags.|(No pattern)|(No format)|(No example)
Legal.OtherRelevantDataCountries[]|[AbstractLegalTags](../reference-data/AbstractLegalTags.md)|string|required|Other Relevant Data Countries|The list of other relevant data countries.|^srn:&lt;namespace&gt;:master-data\/GeoPoliticalEntity:[^:]+:[0-9]*$|(No format)|(No example)
Legal.Status|[AbstractLegalTags](../reference-data/AbstractLegalTags.md)|string|optional|Legal Status|The legal status.|^srn:&lt;namespace&gt;:reference-data\/LegalStatus:[^:]+:[0-9]*$|(No format)|(No example)
ResourceHomeRegionID| |string|optional|Resource Home Region ID|The name of the home [cloud environment] region for this OSDU resource object.|^srn:&lt;namespace&gt;:reference-data\/OSDURegion:[A-Za-z0-9-]+:[0-9]*$|(No format)|(No example)
ResourceHostRegionIDs[]| |string|optional|Resource Host Region ID|The name of the host [cloud environment] region(s) for this OSDU resource object.|^srn:&lt;namespace&gt;:reference-data\/OSDURegion:[A-Za-z0-9-]+:[0-9]*$|(No format)|(No example)
ResourceObjectCreationDateTime| |string|required|Resource Object Creation DateTime|Timestamp of the time at which Version 1 of this OSDU resource object was originated.|(No pattern)|date-time|(No example)
ResourceVersionCreationDateTime| |string|required|Resource Version Creation DateTime|Timestamp of the time when the current version of this resource entered the OSDU.|(No pattern)|date-time|(No example)
ResourceCurationStatus| |string|optional|Resource Curation Status|Describes the current Curation status.|^srn:&lt;namespace&gt;:reference-data\/ResourceCurationStatus:[A-Za-z0-9-]+:[0-9]*$|(No format)|(No example)
ResourceLifecycleStatus| |string|optional|Resource Lifecycle Status|Describes the current Resource Lifecycle status.|^srn:&lt;namespace&gt;:reference-data\/ResourceLifecycleStatus:[A-Za-z0-9-]+:[0-9]*$|(No format)|(No example)
ResourceSecurityClassification| |string|optional|Resource Security Classification|Classifies the security level of the resource.|^srn:&lt;namespace&gt;:reference-data\/ResourceSecurityClassification:[A-Za-z0-9-]+:[0-9]*$|(No format)|(No example)
Ancestry.Parents[]|[AbstractLegalParentList](../reference-data/AbstractLegalParentList.md)|string|optional|Parents|An array of none, one or many entity references in the data ecosystem, which identify the source of data in the legal sense. Example: the 'parents' will be queried when e.g. the subscription of source data services is terminated; access to the derivatives is also terminated.|(No pattern)|(No format)|[]
PersistableReferences[].Kind|[AbstractMetaItem](../reference-data/AbstractMetaItem.md)|string|required|Reference Kind|The kind of reference, unit, measurement, CRS or azimuth reference.|(No pattern)|(No format)|(No example)
PersistableReferences[].Name|[AbstractMetaItem](../reference-data/AbstractMetaItem.md)|string|optional|Name or Symbol|The name of the CRS or the symbol/name of the unit.|(No pattern)|(No format)|NAD27 * OGP-Usa Conus / North Dakota South [32021,15851]
PersistableReferences[].PersistableReference|[AbstractMetaItem](../reference-data/AbstractMetaItem.md)|string|required|Persistable Reference|The persistable reference string uniquely identifying the CRS or Unit.|(No pattern)|(No format)|{"scaleOffset":{"scale":0.3048006096012192,"offset":0.0},"symbol":"ftUS","baseMeasurement":{"ancestry":"Length","type":"UM"},"type":"USO"}
PersistableReferences[].PropertyNames[]|[AbstractMetaItem](../reference-data/AbstractMetaItem.md)|string|optional|Property Names|The list of property names, to which this meta data item provides Unit/CRS context to. Data structures, which come in a single frame of reference, can register the property name, others require a full path like "data.structureA.propertyB" to define a unique context.|(No pattern)|(No format)|["elevationFromMsl", "totalDepthMdDriller", "wellHeadProjected"]
PersistableReferences[].PropertyValues[]|[AbstractMetaItem](../reference-data/AbstractMetaItem.md)|string|optional|Property Values|The list of property values, to which this meta data item provides Unit/CRS context to. Typically a unit symbol is a value to a data structure; this symbol is then registered in this propertyValues array and the persistableReference provides the absolute reference.|(No pattern)|(No format)|["F", "ftUS", "deg"]
PersistableReferences[].Uncertainty|[AbstractMetaItem](../reference-data/AbstractMetaItem.md)|number|optional|Uncertainty|The uncertainty of the values measured given the unit or CRS unit.|(No pattern)|(No format)|(No example)
Source| |string|optional|Data Source|Where did the data resource originate? This could be many kinds of entities, such as company, agency, team or individual.|^srn:&lt;namespace&gt;:master-data\/Organisation:[A-Za-z0-9-]+:[0-9]*$|(No format)|(No example)
ExistenceKind| |string|optional|Existence Kind|Where does this data resource sit in the cradle-to-grave span of its existence?|^srn:&lt;namespace&gt;:reference-data\/ExistenceKind:[A-Za-z0-9-]+:[0-9]*$|(No format)|(No example)
Data.Resources[]| |string|required|Resources|List of Resources|^srn:&lt;namespace&gt;:(?:work-product(?:-component)?&#124;data-collection)\/[A-Za-z0-9]+:[^:]+:[0-9]*$|(No format)|(No example)
Data.Name| |string|required|Name|Name|(No pattern)|(No format)|(No example)
Data.Description| |string|optional|Description|Description|(No pattern)|(No format)|(No example)
Data.CreationDateTime| |string|optional|Creation Date Time|Creation DateTime|(No pattern)|date-time|(No example)
Data.Tags[]| |string|optional|Tags|Array of Tag Names|(No pattern)|(No format)|(No example)
Data.SubmitterName| |string|optional|Submitter Name|Submitter Name|(No pattern)|(No format)|(No example)
Data.AuthorIDs[]| |string|optional|Author I Ds|Array of Author IDs|(No pattern)|(No format)|(No example)
Data.OwnerID| |string|required|Owner Id|ID of the User who owns the Collection|(No pattern)|(No format)|(No example)
Data.WorkSpaceID| |string|optional|Work Space Id|Collection Workspace|^srn:&lt;namespace&gt;:workspace\/[A-Za-z0-9]+:[^:]+:[0-9]*$|(No format)|(No example)
 
[Back to Overview README](../README.md)
 
 
# E-R Diagram DataCollection
 
![DataCollection](DataCollection.png)
 
 
[Back to Overview README](../README.md)
 