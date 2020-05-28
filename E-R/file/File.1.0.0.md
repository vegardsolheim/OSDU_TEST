# File
The generic file entity.
* Link to [Authoring Schema File.1.0.0](../../Authoring/file/File.1.0.0.json)
* Link to [Generated Schema File.1.0.0](../../Generated/file/File.1.0.0.json)
 
[Back to Overview README](../README.md)
 
## Table of File Properties (Version 1.0.0)
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----
ID| |string|required|Entity ID|The SRN which identifies this OSDU resource object without version.|^srn:&lt;namespace&gt;:file\/File:[^:]+$|(No format)|srn:<namespace>:file/File:6039b91f-04a5-5c02-b4ed-413f565e561c
Kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern <Namespace>:<Source>:<Type>:<VersionMajor>.<VersionMinor>.<VersionPatch>. The versioning scheme follows the semantic versioning, https://semver.org/.|^[A-Za-z0-9-_]+:[A-Za-z0-9-_]+:[A-Za-z0-9-_]+:[0-9]+.[0-9]+.[0-9]+$|(No format)|authority:namespace:File:2.7.112
GroupType| |const string|required|Group Type|The OSDU GroupType assigned to this resource object.|file|(No format)|file
Version| |number|required|Version Number|The version number of this OSDU resource; set by the framework.|(No pattern)|int64|1831253916104085
ACL.Owners[]|[AbstractAccessControlList.1.0.0](../abstract/AbstractAccessControlList.1.0.0.md)|string|required|List of Owners|The list of owners of this data record.|(No pattern)|(No format)|(No example)
ACL.Viewers[]|[AbstractAccessControlList.1.0.0](../abstract/AbstractAccessControlList.1.0.0.md)|string|required|List of Viewers|The list of viewers to which this data record is accessible/visible/discoverable.|(No pattern)|(No format)|(No example)
Legal.LegalTags[]|[AbstractLegalTags.1.0.0](../abstract/AbstractLegalTags.1.0.0.md)|string|required|Legal Tags|The list of legal tags.|(No pattern)|(No format)|(No example)
Legal.OtherRelevantDataCountries[]|[AbstractLegalTags.1.0.0](../abstract/AbstractLegalTags.1.0.0.md)|string|required|Other Relevant Data Countries|The list of other relevant data countries.|^srn:&lt;namespace&gt;:master-data\/GeoPoliticalEntity:[^:]+:[0-9]*$|(No format)|(No example)
Legal.Status|[AbstractLegalTags.1.0.0](../abstract/AbstractLegalTags.1.0.0.md)|string|optional|Legal Status|The legal status.|^srn:&lt;namespace&gt;:reference-data\/LegalStatus:[^:]+:[0-9]*$|(No format)|(No example)
ResourceHomeRegionID| |string|optional|Resource Home Region ID|The name of the home [cloud environment] region for this OSDU resource object.|^srn:&lt;namespace&gt;:reference-data\/OSDURegion:[^:]+:[0-9]*$|(No format)|(No example)
ResourceHostRegionIDs[]| |string|optional|Resource Host Region ID|The name of the host [cloud environment] region(s) for this OSDU resource object.|^srn:&lt;namespace&gt;:reference-data\/OSDURegion:[^:]+:[0-9]*$|(No format)|(No example)
ResourceObjectCreationDateTime| |string|required|Resource Object Creation DateTime|Timestamp of the time at which Version 1 of this OSDU resource object was originated.|(No pattern)|date-time|(No example)
ResourceVersionCreationDateTime| |string|required|Resource Version Creation DateTime|Timestamp of the time when the current version of this resource entered the OSDU.|(No pattern)|date-time|(No example)
ResourceCurationStatus| |string|optional|Resource Curation Status|Describes the current Curation status.|^srn:&lt;namespace&gt;:reference-data\/ResourceCurationStatus:[^:]+:[0-9]*$|(No format)|(No example)
ResourceLifecycleStatus| |string|optional|Resource Lifecycle Status|Describes the current Resource Lifecycle status.|^srn:&lt;namespace&gt;:reference-data\/ResourceLifecycleStatus:[^:]+:[0-9]*$|(No format)|(No example)
ResourceSecurityClassification| |string|optional|Resource Security Classification|Classifies the security level of the resource.|^srn:&lt;namespace&gt;:reference-data\/ResourceSecurityClassification:[^:]+:[0-9]*$|(No format)|(No example)
Ancestry.Parents[]|[AbstractLegalParentList.1.0.0](../abstract/AbstractLegalParentList.1.0.0.md)|string|optional|Parents|An array of none, one or many entity references in the data ecosystem, which identify the source of data in the legal sense. Example: the 'parents' will be queried when e.g. the subscription of source data services is terminated; access to the derivatives is also terminated.|(No pattern)|(No format)|[]
PersistableReferences[].Kind|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|string|required|Reference Kind|The kind of reference, unit, measurement, CRS or azimuth reference.|(No pattern)|(No format)|(No example)
PersistableReferences[].Name|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|string|optional|Name or Symbol|The name of the CRS or the symbol/name of the unit.|(No pattern)|(No format)|NAD27 * OGP-Usa Conus / North Dakota South [32021,15851]
PersistableReferences[].PersistableReference|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|string|required|Persistable Reference|The persistable reference string uniquely identifying the CRS or Unit.|(No pattern)|(No format)|{"scaleOffset":{"scale":0.3048006096012192,"offset":0.0},"symbol":"ftUS","baseMeasurement":{"ancestry":"Length","type":"UM"},"type":"USO"}
PersistableReferences[].PropertyNames[]|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|string|optional|Property Names|The list of property names, to which this meta data item provides Unit/CRS context to. Data structures, which come in a single frame of reference, can register the property name, others require a full path like "data.structureA.propertyB" to define a unique context.|(No pattern)|(No format)|["elevationFromMsl", "totalDepthMdDriller", "wellHeadProjected"]
PersistableReferences[].PropertyValues[]|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|string|optional|Property Values|The list of property values, to which this meta data item provides Unit/CRS context to. Typically a unit symbol is a value to a data structure; this symbol is then registered in this propertyValues array and the persistableReference provides the absolute reference.|(No pattern)|(No format)|["F", "ftUS", "deg"]
PersistableReferences[].Uncertainty|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|number|optional|Uncertainty|The uncertainty of the values measured given the unit or CRS unit.|(No pattern)|(No format)|(No example)
Source| |string|optional|Data Source|Where did the data resource originate? This could be many kinds of entities, such as company, agency, team or individual.|^srn:&lt;namespace&gt;:master-data\/Organisation:[^:]+:[0-9]*$|(No format)|(No example)
ExistenceKind| |string|optional|Existence Kind|Where does this data resource sit in the cradle-to-grave span of its existence?|^srn:&lt;namespace&gt;:reference-data\/ExistenceKind:[^:]+:[0-9]*$|(No format)|(No example)
Data.SchemaFormatTypeID| |string|optional|Schema Format Type Id|Schema Format Type ID|^srn:&lt;namespace&gt;:reference-data\/SchemaFormatType:[^:]+:[0-9]*$|(No format)|(No example)
Data.PreLoadFilePath| |string|optional|Pre Load File Path|File system path to the data file as it existed before loading to the data platform|(No pattern)|(No format)|(No example)
Data.FileSource| |string|optional|File Source|URL or file path for the data in the file|(No pattern)|(No format)|(No example)
Data.FileSize| |integer|optional|File Size|Length of file in bytes|(No pattern)|(No format)|(No example)
Data.EncodingFormatTypeID| |string|optional|Encoding Format Type Id|Encoding Format Type ID|^srn:&lt;namespace&gt;:reference-data\/EncodingFormatType:[^:]+:[0-9]*$|(No format)|(No example)
Data.Endian| |string|optional|Endian|Endianness of binary value.  Enumeration: "BIG", "LITTLE".  If absent, applications will need to interpret from context indicators.|(No pattern)|(No format)|(No example)
Data.LossyCompressionIndicator| |boolean|optional|Lossy Compression Indicator|Boolean that warns that an imperfect compression algorithm has been applied to the bulk binary data.  Details of the compression method need to be discovered from the format properties and file access methods.|(No pattern)|(No format)|(No example)
Data.CompressionMethodTypeID| |string|optional|Compression Method Type Id|Name of a compression algorithm applied to the data as stored.|^srn:&lt;namespace&gt;:reference-data\/CompressionMethodType:[^:]+:[0-9]*$|(No format)|(No example)
Data.CompressionLevel| |number|optional|Compression Level|Number indicating degree of fidelity present in bulk data resulting from compression.  Meaning of number depends on algorithm.|(No pattern)|(No format)|(No example)
Data.Checksum| |string|optional|Checksum|MD5 checksum of file bytes - a 32 byte hexadecimal number|^[0-9a-fA-F]{32}$|(No format)|(No example)
Data.VectorHeaderMapping[].KeyName| |string|optional|Key Name|SRN of a reference value for a name of a property header such as INLINE, CDPX.|^srn:&lt;namespace&gt;:reference-data\/HeaderKeyName:[^:]+:[0-9]*$|(No format)|(No example)
Data.VectorHeaderMapping[].WordFormat| |string|optional|Word Format|SRN of a reference value for binary data types, such as INT, UINT, FLOAT, IBM_FLOAT, ASCII, EBCDIC.|^srn:&lt;namespace&gt;:reference-data\/WordFormatType:[^:]+:[0-9]*$|(No format)|(No example)
Data.VectorHeaderMapping[].WordWidth| |integer|optional|Word Width|Size of the word in bytes.|(No pattern)|(No format)|(No example)
Data.VectorHeaderMapping[].Position| |integer|optional|Position|Beginning byte position of header value, 1 indexed.|(No pattern)|(No format)|(No example)
Data.VectorHeaderMapping[].UoM| |string|optional|Uo M|SRN to units of measure reference if header standard is not followed.|^srn:&lt;namespace&gt;:reference-data\/UnitOfMeasure:[^:]+:[0-9]*$|(No format)|(No example)
Data.VectorHeaderMapping[].ScalarIndicator| |string|optional|Scalar Indicator|Enumerated string indicating whether to use the normal scalar field for scaling this field (STANDARD), no scaling (NOSCALE), or override scalar (OVERRIDE).  Default is current STANDARD (such as SEG-Y rev2).|(No pattern)|(No format)|(No example)
Data.VectorHeaderMapping[].ScalarOverride| |number|optional|Scalar Override|Scalar value (as defined by standard) when a value present in the header needs to be overwritten for this value.|(No pattern)|(No format)|(No example)
 
[Back to Overview README](../README.md)
 
 
# E-R Diagram File
 
![File.1.0.0](../_diagrams/file/File.1.0.0.png)
 
 
[Back to Overview README](../README.md)
 