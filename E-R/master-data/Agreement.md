# Agreement
A contract or other covenant between Company and counterparties which is relevant to the data universe because it includes terms governing use of data.
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----
ID| |string|required|Entity ID|The SRN which identifies this OSDU resource object without version.|^srn:&lt;namespace&gt;:master-data\/Agreement:[^:]+$|(No format)|srn:<namespace>:master-data/Agreement:727de5db-ff06-53a8-95af-a24816e1e96a
Kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern <Namespace>:<Source>:<Type>:<VersionMajor>.<VersionMiddle>.<VersionMinor>|^[A-Za-z0-9-_]+:[A-Za-z0-9-_]+:[A-Za-z0-9-_]+:[0-9]+.[0-9]+.[0-9]+$|(No format)|authority:namespace:Agreement:2.7.112
GroupType| |const string|required|Group Type|The OSDU GroupType assigned to this resource object.|master-data|(No format)|master-data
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
Data.AgreementIdentifier| |string|optional|Agreement Identifier|Natural unique identifier of an agreement.|(No pattern)|(No format)|(No example)
Data.AgreementName| |string|optional|Agreement Name|Familiar name of agreement.  May be a code name for highly restricted agreements.|(No pattern)|(No format)|(No example)
Data.AgreementExternalID| |string|optional|Agreement External Id|Unique identifier of agreement in Company contracts system of record.|(No pattern)|(No format)|(No example)
Data.AgreementExternalSystem| |string|optional|Agreement External System|Name of Company contracts system of record containing authorized version of agreement.|(No pattern)|(No format)|(No example)
Data.AgreementParentID referring to [Agreement](Agreement.md)| |string|optional|Agreement Parent Id|Reference to master agreement or other parental agreement in a hierarchy of related agreements.|^srn:&lt;namespace&gt;:master-data\/Agreement:[^:]+:[0-9]+$|(No format)|(No example)
Data.AgreementTypeID referring to [AgreementType](../reference-data/AgreementType.md)| |string|optional|Agreement Type Id|General purpose of agreement, such as license, purchase, trade, NDA.|^srn:&lt;namespace&gt;:reference-data\/AgreementType:[^:]+:[0-9]*$|(No format)|(No example)
Data.EffectiveDate| |string|optional|Effective Date|The Date when the agreement was put in force.|(No pattern)|date-time|(No example)
Data.Counterparties[]| |string|optional|Counterparties|A list of references to legal entities which are party to the agreement in addition to Company.|^srn:&lt;namespace&gt;:master-data\/Organisation:[^:]+:[0-9]*$|(No format)|(No example)
Data.Terms[].ObligationTypeID| |string|optional|Obligation Type Id|Reference to the general class of obligation, such as nondisclosure, termination of use, non-assignment, export restriction, limitation on derivatives.|^srn:&lt;namespace&gt;:reference-data\/ObligationType:[^:]+:[0-9]*$|(No format)|(No example)
Data.Terms[].ObligationDescription| |string|optional|Obligation Description|Lengthy description of a legal restriction imposed on data governed by the agreement.|(No pattern)|(No format)|(No example)
Data.Terms[].StartDate| |string|optional|Start Date|The Date when the obligation becomes enforceable.|(No pattern)|date-time|(No example)
Data.Terms[].EndDate| |string|optional|End Date|The Date when the obligation no longer needs to be fulfilled.|(No pattern)|date-time|(No example)
Data.RestrictedResources[].ResourceID| |string|optional|Resource Id|Reference to an information Resource which is governed by the agreement.|^srn:&lt;namespace&gt;:[A-Za-z-]+\/[A-Za-z0-9]+:[^:]+:[0-9]+$|(No format)|(No example)
 
[Back to Overview README](../README.md)
 
 
# E-R Diagram Agreement
 
![Agreement](Agreement.png)
 
 
[Back to Overview README](../README.md)
 