# ParameterType
Used to describe the type of parameters.
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----
ID| |string|required|Entity ID|The SRN which identifies this OSDU resource object without version.|^srn:&lt;namespace&gt;:reference-data\/ParameterType:[^:]+$|(No format)|srn:<namespace>:reference-data/ParameterType:3270eac8-328e-5a29-9df5-ee46ed84ada3
Kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern <Namespace>:<Source>:<Type>:<VersionMajor>.<VersionMiddle>.<VersionMinor>|^[A-Za-z0-9-_]+:[A-Za-z0-9-_]+:[A-Za-z0-9-_]+:[0-9]+.[0-9]+.[0-9]+$|(No format)|authority:namespace:ParameterType:2.7.112
GroupType| |const string|required|Group Type|The OSDU GroupType assigned to this resource object.|reference-data|(No format)|reference-data
Version| |number|required|Version Number|The version number of this OSDU resource; set by the framework.|(No pattern)|int64|1831253916104085
ACL.Owners[]|[AbstractAccessControlList](AbstractAccessControlList.md)|string|required|List of Owners|The list of owners of this data record.|(No pattern)|(No format)|(No example)
ACL.Viewers[]|[AbstractAccessControlList](AbstractAccessControlList.md)|string|required|List of Viewers|The list of viewers to which this data record is accessible/visible/discoverable.|(No pattern)|(No format)|(No example)
Legal.LegalTags[]|[AbstractLegalTags](AbstractLegalTags.md)|string|required|Legal Tags|The list of legal tags.|(No pattern)|(No format)|(No example)
Legal.OtherRelevantDataCountries[]|[AbstractLegalTags](AbstractLegalTags.md)|string|required|Other Relevant Data Countries|The list of other relevant data countries.|^srn:&lt;namespace&gt;:master-data\/GeoPoliticalEntity:[^:]+:[0-9]*$|(No format)|(No example)
Legal.Status|[AbstractLegalTags](AbstractLegalTags.md)|string|optional|Legal Status|The legal status.|^srn:&lt;namespace&gt;:reference-data\/LegalStatus:[^:]+:[0-9]*$|(No format)|(No example)
ResourceHomeRegionID| |string|optional|Resource Home Region ID|The name of the home [cloud environment] region for this OSDU resource object.|^srn:&lt;namespace&gt;:reference-data\/OSDURegion:[A-Za-z0-9-]+:[0-9]*$|(No format)|(No example)
ResourceHostRegionIDs[]| |string|optional|Resource Host Region ID|The name of the host [cloud environment] region(s) for this OSDU resource object.|^srn:&lt;namespace&gt;:reference-data\/OSDURegion:[A-Za-z0-9-]+:[0-9]*$|(No format)|(No example)
ResourceObjectCreationDateTime| |string|required|Resource Object Creation DateTime|Timestamp of the time at which Version 1 of this OSDU resource object was originated.|(No pattern)|date-time|(No example)
ResourceVersionCreationDateTime| |string|required|Resource Version Creation DateTime|Timestamp of the time when the current version of this resource entered the OSDU.|(No pattern)|date-time|(No example)
ResourceCurationStatus| |string|optional|Resource Curation Status|Describes the current Curation status.|^srn:&lt;namespace&gt;:reference-data\/ResourceCurationStatus:[A-Za-z0-9-]+:[0-9]*$|(No format)|(No example)
ResourceLifecycleStatus| |string|optional|Resource Lifecycle Status|Describes the current Resource Lifecycle status.|^srn:&lt;namespace&gt;:reference-data\/ResourceLifecycleStatus:[A-Za-z0-9-]+:[0-9]*$|(No format)|(No example)
ResourceSecurityClassification| |string|optional|Resource Security Classification|Classifies the security level of the resource.|^srn:&lt;namespace&gt;:reference-data\/ResourceSecurityClassification:[A-Za-z0-9-]+:[0-9]*$|(No format)|(No example)
Ancestry.Parents[]|[AbstractLegalParentList](AbstractLegalParentList.md)|string|optional|Parents|An array of none, one or many entity references in the data ecosystem, which identify the source of data in the legal sense. Example: the 'parents' will be queried when e.g. the subscription of source data services is terminated; access to the derivatives is also terminated.|(No pattern)|(No format)|[]
PersistableReferences[].Kind|[AbstractMetaItem](AbstractMetaItem.md)|string|required|Reference Kind|The kind of reference, unit, measurement, CRS or azimuth reference.|(No pattern)|(No format)|(No example)
PersistableReferences[].Name|[AbstractMetaItem](AbstractMetaItem.md)|string|optional|Name or Symbol|The name of the CRS or the symbol/name of the unit.|(No pattern)|(No format)|NAD27 * OGP-Usa Conus / North Dakota South [32021,15851]
PersistableReferences[].PersistableReference|[AbstractMetaItem](AbstractMetaItem.md)|string|required|Persistable Reference|The persistable reference string uniquely identifying the CRS or Unit.|(No pattern)|(No format)|{"scaleOffset":{"scale":0.3048006096012192,"offset":0.0},"symbol":"ftUS","baseMeasurement":{"ancestry":"Length","type":"UM"},"type":"USO"}
PersistableReferences[].PropertyNames[]|[AbstractMetaItem](AbstractMetaItem.md)|string|optional|Property Names|The list of property names, to which this meta data item provides Unit/CRS context to. Data structures, which come in a single frame of reference, can register the property name, others require a full path like "data.structureA.propertyB" to define a unique context.|(No pattern)|(No format)|["elevationFromMsl", "totalDepthMdDriller", "wellHeadProjected"]
PersistableReferences[].PropertyValues[]|[AbstractMetaItem](AbstractMetaItem.md)|string|optional|Property Values|The list of property values, to which this meta data item provides Unit/CRS context to. Typically a unit symbol is a value to a data structure; this symbol is then registered in this propertyValues array and the persistableReference provides the absolute reference.|(No pattern)|(No format)|["F", "ftUS", "deg"]
PersistableReferences[].Uncertainty|[AbstractMetaItem](AbstractMetaItem.md)|number|optional|Uncertainty|The uncertainty of the values measured given the unit or CRS unit.|(No pattern)|(No format)|(No example)
Source| |string|optional|Data Source|Where did the data resource originate? This could be many kinds of entities, such as company, agency, team or individual.|^srn:&lt;namespace&gt;:master-data\/Organisation:[A-Za-z0-9-]+:[0-9]*$|(No format)|(No example)
ExistenceKind| |string|optional|Existence Kind|Where does this data resource sit in the cradle-to-grave span of its existence?|^srn:&lt;namespace&gt;:reference-data\/ExistenceKind:[A-Za-z0-9-]+:[0-9]*$|(No format)|(No example)
Data.Name|[AbstractReferenceType](AbstractReferenceType.md)|string|optional|Name|The name of the entity instance.|(No pattern)|(No format)|(No example)
Data.NameAlias[].AliasName|[AbstractAliasNames](AbstractAliasNames.md)|string|optional|Alias Name|Alternative Name value of defined name type for an object.|(No pattern)|(No format)|(No example)
Data.NameAlias[].AliasNameTypeID|[AbstractAliasNames](AbstractAliasNames.md)|string|optional|Alias Name Type Id|A classification of alias names such as by role played or type of source, such as regulatory name, regulatory code, company code, international standard name, etc.|^srn:&lt;namespace&gt;:reference-data\/AliasNameType:[^:]+:[0-9]*$|(No format)|(No example)
Data.NameAlias[].DefinitionOrganisationID|[AbstractAliasNames](AbstractAliasNames.md)|string|optional|Definition Organisation Id|Organisation that provided the name (the source).|^srn:&lt;namespace&gt;:master-data\/Organisation:[^:]+:[0-9]*$|(No format)|(No example)
Data.NameAlias[].EffectiveDateTime|[AbstractAliasNames](AbstractAliasNames.md)|string|optional|Effective Date Time|The date and time when an alias name becomes effective.|(No pattern)|date-time|(No example)
Data.NameAlias[].TerminationDateTime|[AbstractAliasNames](AbstractAliasNames.md)|string|optional|Termination Date Time|The data and time when an alias name is no longer in effect.|(No pattern)|date-time|(No example)
Data.ID|[AbstractReferenceType](AbstractReferenceType.md)|string|optional|Id|Surrogate key to uniquely identify an instance in a domain list.|(No pattern)|(No format)|(No example)
Data.InactiveIndicator|[AbstractReferenceType](AbstractReferenceType.md)|boolean|optional|Inactive Indicator|This is set to T (True) if the instance is no longer in use.|(No pattern)|(No format)|(No example)
Data.Description|[AbstractReferenceType](AbstractReferenceType.md)|string|optional|Description|The text which describes a NAME TYPE in detail.|(No pattern)|(No format)|(No example)
Data.Code|[AbstractReferenceType](AbstractReferenceType.md)|string|optional|Code|The abbreviation or mnemonic for a reference type if defined. Example: WELL amd WLBR.|(No pattern)|(No format)|(No example)
Data.AttributionAuthority|[AbstractReferenceType](AbstractReferenceType.md)|string|optional|Attribution Authority|Name of the authority, or organisation, which governs the entity value and from which it is sourced.|(No pattern)|(No format)|(No example)
Data.AttributionPublication|[AbstractReferenceType](AbstractReferenceType.md)|string|optional|Attribution Publication|Name, URL, or other identifier of the publication, or repository, of the attribution source organisation from which the entity value is sourced.|(No pattern)|(No format)|(No example)
Data.AttributionRevision|[AbstractReferenceType](AbstractReferenceType.md)|string|optional|Attribution Revision|The distinct instance of the attribution publication, by version number, sequence number, date of publication, etc., that was used for the entity value.|(No pattern)|(No format)|(No example)
Data.QuantityTypeID| |string|optional|Quantity Type Id|The quantity types examples are volumetric thermal expansion,linear thermal expansion, length|(No pattern)|(No format)|(No example)
Data.DefaultUnitOfMeasureID referring to [UnitOfMeasure](UnitOfMeasure.md)| |string|optional|Default Unit Of Measure Id|The unit of measure for quantity.|^srn:&lt;namespace&gt;:reference-data\/UnitOfMeasure:[^:]+:[0-9]*$|(No format)|(No example)
Data.ParameterTypeDefaultValueQuantity| |number|optional|Parameter Type Default Value Quantity|This generic data element represents a parameterized numeric value.|(No pattern)|(No format)|(No example)
Data.ParameterTypeDefaultValueText| |string|optional|Parameter Type Default Value Text|This generic data element represents a parameterized text (long) value.|(No pattern)|(No format)|(No example)
Data.ParameterTypeDefaultValueDate| |string|optional|Parameter Type Default Value Date|A general purpose field to identify a data in the form of DDMMYYYY.|(No pattern)|date|(No example)
Data.ParameterTypeDefaultValueTime| |string|optional|Parameter Type Default Value Time|A general purpose field to identify a time in the form of hh24:mm:ss; hh:mm:ss am/pm.|(No pattern)|time|(No example)
Data.ParameterTypeDefaultValueDateTime| |string|optional|Parameter Type Default Value Date Time|DateTime is a date value that represents a point in time on a calendar that is expressed in centuries.|(No pattern)|date-time|(No example)
Data.ParameterTypeDefaultValueIndicator| |boolean|optional|Parameter Type Default Value Indicator|Indicates whether something is applicable to to the Entity. This can be Y or N.|(No pattern)|(No format)|(No example)
Data.ParameterTypeDefaultLengthCount| |number|optional|Parameter Type Default Length Count|The total number of digits or strings by default allowed for the Parameter Type's value.|(No pattern)|(No format)|(No example)
Data.ParameterTypeDefaultPrecisionCount| |number|optional|Parameter Type Default Precision Count|The total precision by default allowed for the Parameter Type's value.|(No pattern)|(No format)|(No example)
Data.ParameterTypeDecimalPlaceCount| |number|optional|Parameter Type Decimal Place Count|The number of digits in the Length Quantity that are to the right of the decimal place.|(No pattern)|(No format)|(No example)
Data.ParameterTypeMaximumValueQuantity| |number|optional|Parameter Type Maximum Value Quantity|The most commonly used highest number that is used to constrain the values of the Parameter Type.|(No pattern)|(No format)|(No example)
Data.ParameterTypeMinimumValueQuantity| |number|optional|Parameter Type Minimum Value Quantity|The most commonly used lowest number that is used to constrain the values of the Parameter Type.|(No pattern)|(No format)|(No example)
 
[Back to Overview README](../README.md)
 
 
# E-R Diagram ParameterType
 
![ParameterType](ParameterType.png)
 
 
[Back to Overview README](../README.md)
 