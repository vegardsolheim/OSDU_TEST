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
 
## Table of SeismicAttributeType Properties (Version 1.0.0)
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----
ID| |string|required|Entity ID|The SRN which identifies this OSDU resource object without version.|^srn:&lt;namespace&gt;:reference-data\/SeismicAttributeType:[^:]+$ &rarr; [SeismicAttributeType](SeismicAttributeType.1.0.0.md)|(No format)|srn:&lt;namespace&gt;:reference-data/SeismicAttributeType:3f2532b5-28b8-5fec-b539-6012ce7cb55d
Kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern <Namespace>:<Source>:<Type>:<VersionMajor>.<VersionMinor>.<VersionPatch>. The versioning scheme follows the semantic versioning, https://semver.org/.|^[A-Za-z0-9-_]+:[A-Za-z0-9-_]+:[A-Za-z0-9-_]+:[0-9]+.[0-9]+.[0-9]+$|(No format)|namespace:osdu:SeismicAttributeType:2.7.112
GroupType| |const string|required|Group Type|The OSDU GroupType assigned to this resource object.|reference-data|(No format)|reference-data
Version| |integer|required|Version Number|The version number of this OSDU resource; set by the framework.|(No pattern)|int64|1831253916104085
ACL.Owners[]|[AbstractAccessControlList.1.0.0](../abstract/AbstractAccessControlList.1.0.0.md)|string|required|List of Owners|The list of owners of this data record.|(No pattern)|(No format)|(No example)
ACL.Viewers[]|[AbstractAccessControlList.1.0.0](../abstract/AbstractAccessControlList.1.0.0.md)|string|required|List of Viewers|The list of viewers to which this data record is accessible/visible/discoverable.|(No pattern)|(No format)|(No example)
Legal.LegalTags[]|[AbstractLegalTags.1.0.0](../abstract/AbstractLegalTags.1.0.0.md)|string|required|Legal Tags|The list of legal tags.|(No pattern)|(No format)|(No example)
Legal.OtherRelevantDataCountries[] &rarr; [GeoPoliticalEntity](../master-data/GeoPoliticalEntity.1.0.0.md)|[AbstractLegalTags.1.0.0](../abstract/AbstractLegalTags.1.0.0.md)|string|required|Other Relevant Data Countries|The list of other relevant data countries.|^srn:&lt;namespace&gt;:master-data\/GeoPoliticalEntity:[^:]+:[0-9]*$ &rarr; [GeoPoliticalEntity](../master-data/GeoPoliticalEntity.1.0.0.md)|(No format)|(No example)
Legal.Status &rarr; [LegalStatus](LegalStatus.1.0.0.md)|[AbstractLegalTags.1.0.0](../abstract/AbstractLegalTags.1.0.0.md)|string|optional|Legal Status|The legal status.|^srn:&lt;namespace&gt;:reference-data\/LegalStatus:[^:]+:[0-9]*$ &rarr; [LegalStatus](LegalStatus.1.0.0.md)|(No format)|(No example)
ResourceHomeRegionID &rarr; [OSDURegion](OSDURegion.1.0.0.md)| |string|optional|Resource Home Region ID|The name of the home [cloud environment] region for this OSDU resource object.|^srn:&lt;namespace&gt;:reference-data\/OSDURegion:[^:]+:[0-9]*$ &rarr; [OSDURegion](OSDURegion.1.0.0.md)|(No format)|(No example)
ResourceHostRegionIDs[] &rarr; [OSDURegion](OSDURegion.1.0.0.md)| |string|optional|Resource Host Region ID|The name of the host [cloud environment] region(s) for this OSDU resource object.|^srn:&lt;namespace&gt;:reference-data\/OSDURegion:[^:]+:[0-9]*$ &rarr; [OSDURegion](OSDURegion.1.0.0.md)|(No format)|(No example)
ResourceObjectCreationDateTime| |string|required|Resource Object Creation DateTime|Timestamp of the time at which Version 1 of this OSDU resource object was originated.|(No pattern)|date-time|(No example)
ResourceVersionCreationDateTime| |string|required|Resource Version Creation DateTime|Timestamp of the time when the current version of this resource entered the OSDU.|(No pattern)|date-time|(No example)
ResourceCurationStatus &rarr; [ResourceCurationStatus](ResourceCurationStatus.1.0.0.md)| |string|optional|Resource Curation Status|Describes the current Curation status.|^srn:&lt;namespace&gt;:reference-data\/ResourceCurationStatus:[^:]+:[0-9]*$ &rarr; [ResourceCurationStatus](ResourceCurationStatus.1.0.0.md)|(No format)|(No example)
ResourceLifecycleStatus &rarr; [ResourceLifecycleStatus](ResourceLifecycleStatus.1.0.0.md)| |string|optional|Resource Lifecycle Status|Describes the current Resource Lifecycle status.|^srn:&lt;namespace&gt;:reference-data\/ResourceLifecycleStatus:[^:]+:[0-9]*$ &rarr; [ResourceLifecycleStatus](ResourceLifecycleStatus.1.0.0.md)|(No format)|(No example)
ResourceSecurityClassification &rarr; [ResourceSecurityClassification](ResourceSecurityClassification.1.0.0.md)| |string|optional|Resource Security Classification|Classifies the security level of the resource.|^srn:&lt;namespace&gt;:reference-data\/ResourceSecurityClassification:[^:]+:[0-9]*$ &rarr; [ResourceSecurityClassification](ResourceSecurityClassification.1.0.0.md)|(No format)|(No example)
Ancestry.Parents[]|[AbstractLegalParentList.1.0.0](../abstract/AbstractLegalParentList.1.0.0.md)|string|optional|Parents|An array of none, one or many entity references in the data ecosystem, which identify the source of data in the legal sense. Example: the 'parents' will be queried when e.g. the subscription of source data services is terminated; access to the derivatives is also terminated.|(No pattern)|(No format)|[]
PersistableReferences[].Kind|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|string|required|Reference Kind|The kind of reference, unit, measurement, CRS or azimuth reference.|(No pattern)|(No format)|(No example)
PersistableReferences[].Name|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|string|optional|Name or Symbol|The name of the CRS or the symbol/name of the unit.|(No pattern)|(No format)|NAD27 * OGP-Usa Conus / North Dakota South [32021,15851]
PersistableReferences[].PersistableReference|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|string|required|Persistable Reference|The persistable reference string uniquely identifying the CRS or Unit.|(No pattern)|(No format)|{&quot;scaleOffset&quot;:{&quot;scale&quot;:0.3048006096012192,&quot;offset&quot;:0.0},&quot;symbol&quot;:&quot;ftUS&quot;,&quot;baseMeasurement&quot;:{&quot;ancestry&quot;:&quot;Length&quot;,&quot;type&quot;:&quot;UM&quot;},&quot;type&quot;:&quot;USO&quot;}
PersistableReferences[].PropertyNames[]|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|string|optional|Property Names|The list of property names, to which this meta data item provides Unit/CRS context to. Data structures, which come in a single frame of reference, can register the property name, others require a full path like "data.structureA.propertyB" to define a unique context.|(No pattern)|(No format)|[&quot;elevationFromMsl&quot;, &quot;totalDepthMdDriller&quot;, &quot;wellHeadProjected&quot;]
PersistableReferences[].PropertyValues[]|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|string|optional|Property Values|The list of property values, to which this meta data item provides Unit/CRS context to. Typically a unit symbol is a value to a data structure; this symbol is then registered in this propertyValues array and the persistableReference provides the absolute reference.|(No pattern)|(No format)|[&quot;F&quot;, &quot;ftUS&quot;, &quot;deg&quot;]
PersistableReferences[].Uncertainty|[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md)|number|optional|Uncertainty|The uncertainty of the values measured given the unit or CRS unit.|(No pattern)|(No format)|(No example)
Source &rarr; [Organisation](../master-data/Organisation.1.0.0.md)| |string|optional|Data Source|Where did the data resource originate? This could be many kinds of entities, such as company, agency, team or individual.|^srn:&lt;namespace&gt;:master-data\/Organisation:[^:]+:[0-9]*$ &rarr; [Organisation](../master-data/Organisation.1.0.0.md)|(No format)|(No example)
ExistenceKind &rarr; [ExistenceKind](ExistenceKind.1.0.0.md)| |string|optional|Existence Kind|Where does this data resource sit in the cradle-to-grave span of its existence?|^srn:&lt;namespace&gt;:reference-data\/ExistenceKind:[^:]+:[0-9]*$ &rarr; [ExistenceKind](ExistenceKind.1.0.0.md)|(No format)|(No example)
LicenseState &rarr; [LicenseState](LicenseState.1.0.0.md)| |string|optional|License State|Indicates what kind of ownership Company has over data.|^srn:&lt;namespace&gt;:reference-data\/LicenseState:[^:]+:[0-9]*$ &rarr; [LicenseState](LicenseState.1.0.0.md)|(No format)|(No example)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## Table of SeismicAttributeType Data Properties (Version 1.0.0)

Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----
Data.Name|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Name|The name of the entity instance.|(No pattern)|(No format)|(No example)
Data.NameAlias[].AliasName|[AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Alias Name|Alternative Name value of defined name type for an object.|(No pattern)|(No format)|(No example)
Data.NameAlias[].AliasNameTypeID &rarr; [AliasNameType](AliasNameType.1.0.0.md)|[AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Alias Name Type Id|A classification of alias names such as by role played or type of source, such as regulatory name, regulatory code, company code, international standard name, etc.|^srn:&lt;namespace&gt;:reference-data\/AliasNameType:[^:]+:[0-9]*$ &rarr; [AliasNameType](AliasNameType.1.0.0.md)|(No format)|(No example)
Data.NameAlias[].DefinitionOrganisationID &rarr; [Organisation](../master-data/Organisation.1.0.0.md)|[AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Definition Organisation Id|Organisation that provided the name (the source).|^srn:&lt;namespace&gt;:master-data\/Organisation:[^:]+:[0-9]*$ &rarr; [Organisation](../master-data/Organisation.1.0.0.md)|(No format)|(No example)
Data.NameAlias[].EffectiveDateTime|[AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Effective Date Time|The date and time when an alias name becomes effective.|(No pattern)|date-time|(No example)
Data.NameAlias[].TerminationDateTime|[AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Termination Date Time|The data and time when an alias name is no longer in effect.|(No pattern)|date-time|(No example)
Data.ID|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Id|Surrogate key to uniquely identify an instance in a domain list.|(No pattern)|(No format)|(No example)
Data.InactiveIndicator|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|boolean|optional|Inactive Indicator|This is set to T (True) if the instance is no longer in use.|(No pattern)|(No format)|(No example)
Data.Description|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Description|The text which describes a NAME TYPE in detail.|(No pattern)|(No format)|(No example)
Data.Code|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Code|The abbreviation or mnemonic for a reference type if defined. Example: WELL and WLBR.|(No pattern)|(No format)|(No example)
Data.AttributionAuthority|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Attribution Authority|Name of the authority, or organisation, which governs the entity value and from which it is sourced.|(No pattern)|(No format)|(No example)
Data.AttributionPublication|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Attribution Publication|Name, URL, or other identifier of the publication, or repository, of the attribution source organisation from which the entity value is sourced.|(No pattern)|(No format)|(No example)
Data.AttributionRevision|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Attribution Revision|The distinct instance of the attribution publication, by version number, sequence number, date of publication, etc., that was used for the entity value.|(No pattern)|(No format)|(No example)
 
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
 
 
# E-R Diagram SeismicAttributeType
 
![SeismicAttributeType.1.0.0](../_diagrams/reference-data/SeismicAttributeType.1.0.0.png)
 
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
# Copyright Notice
_**Copyright 2020, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._