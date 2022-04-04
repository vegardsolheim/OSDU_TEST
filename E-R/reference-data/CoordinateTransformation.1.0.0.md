<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# CoordinateTransformation 
Used to describe a coordinate operation between two geodetic CRSs. The type is identified by CoordinateTransformationType (used by the system) and Kind facing the end-user. The Code is according to OSDU standard a string, the EPSG standard number is available via the CodeAsNumber property. Description carries EPSG's Remark. AttributionAuthority carries EPSG's DataSource. AliasNames carry the EPSG Alias contents.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--CoordinateTransformation:1.0.0`
* Governance Authorities: None
* Reference value type, governance model: LOCAL
* Link to &rarr; [Authoring Schema CoordinateTransformation.1.0.0.json](../../Authoring/reference-data/CoordinateTransformation.1.0.0.json)
* Link to &rarr; [Generated Schema CoordinateTransformation.1.0.0.json](../../Generated/reference-data/CoordinateTransformation.1.0.0.json)
* Link to &rarr; [Example Record CoordinateTransformation.1.0.0.json](../../Examples/reference-data/CoordinateTransformation.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.
* Link to worked examples in context &rarr; [Topic: Summary of Geomatics in OSDU Schemas](../../Examples/WorkedExamples/Geomatics/README.md)
* Link to worked examples in context &rarr; [Topic: Usage of `work-product-component--WellboreMarkerSet:1.1.0`](../../Examples/WorkedExamples/WellboreMarkerSet/README.md)
* Link to worked examples in context &rarr; [Topic: Trajectory Usage](../../Examples/WorkedExamples/WellboreTrajectory/README.md)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
## 1. Table of CoordinateTransformation System Properties (Version 1.0.0)
 
|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:reference-data\-\-CoordinateTransformation:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--CoordinateTransformation:88a85be1-ed8f-5069-91df-661128f45708|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--CoordinateTransformation:1.0.0|
|version| |integer|optional|Version Number|The version number of this OSDU resource; set by the framework.|(No pattern)|int64|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|1562066009929332|
|_acl_|_[AbstractAccessControlList.1.0.0](../abstract/AbstractAccessControlList.1.0.0.md)_|_object_|_required_|_Access Control List_|_The access control tags associated with this entity. Fragment Description: The access control tags associated with this entity. This structure is included by the SystemProperties "acl", which is part of all OSDU records. Not extensible._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|acl.owners[]|[AbstractAccessControlList.1.0.0](../abstract/AbstractAccessControlList.1.0.0.md)|string|required|List of Owners|The list of owners of this data record formatted as an email (core.common.model.storage.validation.ValidationDoc.EMAIL_REGEX).|<code>^[a-zA-Z0-9_+&amp;*-]+(?:\.[a-zA-Z0-9_+&amp;*-]+)*@(?:[a-zA-Z0-9-]+\.)+[a-zA-Z]{2,7}$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|acl.viewers[]|[AbstractAccessControlList.1.0.0](../abstract/AbstractAccessControlList.1.0.0.md)|string|required|List of Viewers|The list of viewers to which this data record is accessible/visible/discoverable formatted as an email (core.common.model.storage.validation.ValidationDoc.EMAIL_REGEX).|<code>^[a-zA-Z0-9_+&amp;*-]+(?:\.[a-zA-Z0-9_+&amp;*-]+)*@(?:[a-zA-Z0-9-]+\.)+[a-zA-Z]{2,7}$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_legal_|_[AbstractLegalTags.1.0.0](../abstract/AbstractLegalTags.1.0.0.md)_|_object_|_required_|_Legal Meta Data_|_The entity's legal tags and compliance status. The actual contents associated with the legal tags is managed by the Compliance Service. Fragment Description: Legal meta data like legal tags, relevant other countries, legal status. This structure is included by the SystemProperties "legal", which is part of all OSDU records. Not extensible._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|legal.legaltags[]|[AbstractLegalTags.1.0.0](../abstract/AbstractLegalTags.1.0.0.md)|string|required|Legal Tags|The list of legal tags, which resolve to legal properties (like country of origin, export classification code, etc.) and rules with the help of the Compliance Service.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|legal.otherRelevantDataCountries[]|[AbstractLegalTags.1.0.0](../abstract/AbstractLegalTags.1.0.0.md)|string|required|Other Relevant Data Countries|The list of other relevant data countries as an array of two-letter country codes, see https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2.|<code>^[A-Z]{2}$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|legal.status|[AbstractLegalTags.1.0.0](../abstract/AbstractLegalTags.1.0.0.md)|string|optional|Legal Status|The legal status. Set by the system after evaluation against the compliance rules associated with the "legaltags" using the Compliance Service.|<code>^(compliant&#124;uncompliant)$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_tags_| |_object_|_optional_|_Tag Dictionary_|_A generic dictionary of string keys mapping to string value. Only strings are permitted as keys and values._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_{"NameOfKey": "String value"}_|
|tags| |object|optional|Tag Dictionary|A generic dictionary of string keys mapping to string value. Only strings are permitted as keys and values.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|{"NameOfKey": "String value"}|
|createTime| |string|optional|Resource Object Creation DateTime|Timestamp of the time at which initial version of this OSDU resource object was created. Set by the System. The value is a combined date-time string in ISO-8601 given in UTC.|(No pattern)|date-time|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|2020-12-16T11:46:20.163Z|
|createUser| |string|optional|Resource Object Creation User Reference|The user reference, which created the first version of this resource object. Set by the System.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|some-user@some-company-cloud.com|
|modifyTime| |string|optional|Resource Object Version Creation DateTime|Timestamp of the time at which this version of the OSDU resource object was created. Set by the System. The value is a combined date-time string in ISO-8601 given in UTC.|(No pattern)|date-time|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|2020-12-16T11:52:24.477Z|
|modifyUser| |string|optional|Resource Object Version Creation User Reference|The user reference, which created this version of this resource object. Set by the System.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|some-user@some-company-cloud.com|
|_ancestry_|_[AbstractLegalParentList.1.0.0](../abstract/AbstractLegalParentList.1.0.0.md)_|_object_|_optional_|_Parent List_|_The links to data, which constitute the inputs, from which this record instance is derived. Fragment Description: A list of entity id:version references to record instances recorded in the data platform, from which the current record is derived and from which the legal tags must be derived. This structure is included by the SystemProperties "ancestry", which is part of all OSDU records. Not extensible._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|ancestry.parents[]|[AbstractLegalParentList.1.0.0](../abstract/AbstractLegalParentList.1.0.0.md)|string|optional|Parents|An array of none, one or many entity references of 'direct parents' in the data platform, which mark the current record as a derivative. In contrast to other relationships, the source record version is required. During record creation or update the ancestry.parents[] relationships are used to collect the legal tags from the sources and aggregate them in the legal.legaltags[] array. As a consequence, should e.g., one or more of the legal tags of the source data expire, the access to the derivatives is also terminated. For details, see ComplianceService tutorial, 'Creating derivative Records'.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.\:\%]+:[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|[]|
|_meta[]_|_[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_Frame of Reference Meta Data Item_|_The Frame of Reference meta data section linking the named properties to self-contained definitions. Fragment Description: A meta data item, which allows the association of named properties or property values to a Unit/Measurement/CRS/Azimuth/Time context._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## 2. Table of CoordinateTransformation Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.0](../abstract/AbstractCommonResources.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## 3. Table of CoordinateTransformation Data Properties, Section AbstractReferenceType

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)_|_object_|_optional_|_AbstractReferenceType_|_Generic reference object containing the universal properties of reference data, especially the ones commonly thought of as Types_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.Name|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Name|The name of the entity instance.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|1|(No example)|
|_data.NameAlias[]_|_[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md) [AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)_|_object_|_optional_|_AbstractAliasNames_|_Alternative names, including historical, by which this entity instance is/has been known. Fragment Description: A list of alternative names for an object.  The preferred name is in a separate, scalar property.  It may or may not be repeated in the alias list, though a best practice is to include it if the list is present, but to omit the list if there are no other names.  Note that the abstract entity is an array so the $ref to it is a simple property reference._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_nested_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.NameAlias[].AliasName|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md) [AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Alias Name|Alternative Name value of defined name type for an object.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.NameAlias[].AliasNameTypeID &rarr; [AliasNameType](AliasNameType.1.0.0.md)|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md) [AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Alias Name Type Id|A classification of alias names such as by role played or type of source, such as regulatory name, regulatory code, company code, international standard name, etc.|<code>^[\w\-\.]+:reference-data\-\-AliasNameType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [AliasNameType](AliasNameType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.NameAlias[].DefinitionOrganisationID|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md) [AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Definition Organisation Id|The StandardsOrganisation (reference-data) or Organisation (master-data) that provided the name (the source).|<code>^[\w\-\.]+:(reference-data\-\-StandardsOrganisation&#124;master-data\-\-Organisation):[\w\-\.\:\%]+:[0-9]*$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.NameAlias[].EffectiveDateTime|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md) [AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Effective Date Time|The date and time when an alias name becomes effective.|(No pattern)|date-time|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.NameAlias[].TerminationDateTime|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md) [AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Termination Date Time|The data and time when an alias name is no longer in effect.|(No pattern)|date-time|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.ID|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|External Identifier|Native identifier from a Master Data Management System or other trusted source external to OSDU - stored here in order to allow for multi-system connection and synchronization. If used, the "Source" property should identify that source system.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.InactiveIndicator|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|boolean|optional|Inactive Indicator|By default reference values are considered as 'active'. An absent 'InactiveIndicator' property value means the reference value is in active use. When 'InactiveIndicator' is set true the reverence value is no longer in use and should no longer be offered as a choice.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Description|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Description|The text which describes a NAME TYPE in detail.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Code|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Code|The abbreviation or mnemonic for a reference type if defined. Example: WELL and WLBR.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|0|(No example)|
|data.AttributionAuthority|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Attribution Authority|Name of the authority, or organisation, which governs the entity value and from which it is sourced.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.AttributionPublication|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Attribution Publication|Name, URL, or other identifier of the publication, or repository, of the attribution source organisation from which the entity value is sourced.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.AttributionRevision|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Attribution Revision|The distinct instance of the attribution publication, by version number, sequence number, date of publication, etc., that was used for the entity value.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.CommitDate|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Commit Date|For reference values published and governed by OSDU: The date and time the record was committed into the OSDU member GitLab reference-values repository. The sole purpose of this date is to optimise the OSDU milestone upgrades. It allows the upgrade code to figure out whether or not the record must be PUT into reference value storage.|(No pattern)|date-time|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|2021-02-08T21:36:40-05:00|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## 4. Table of CoordinateTransformation Data Properties, Section IndividualProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_| |_object_|_optional_|_IndividualProperties_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.CoordTfmVersion| |string|optional|Transformation Version Name|The name of the transformation version or variant|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|EPSG-Nor S62 2001|
|data.Variant| |integer|optional|Variant Number|The Transformation variant number.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|24|
|data.Accuracy| |number|optional|Transformation Accuracy|The accuracy of the transformation expressed in meters.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|1.0|
|_data.Method_| |_object_|_optional_|_Transformation Method_|_The Transformation method; "Concatenated" for CoordinateTransformationType == ConcatenatedOperation; EPSG method code and name for CoordinateTransformationType == Transformation._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|_data.Method.AuthorityCode_| |_object_|_optional_|_Method Authority Code_|_The method authority code, corresponding to the ISO19111 ID and 'projjson' id._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.Method.AuthorityCode.Authority| |string|optional|Method Authority|The authority governing the 'Code'.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|EPSG|
|data.Method.AuthorityCode.Code| |integer|optional|Method Code|EPSG Method code in case of CoordinateTransformationType == Transformation|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|9606|
|data.Method.Name| |string|optional|Transformation Method Name|The Transformation method name; "Concatenated" for CoordinateTransformationType == ConcatenatedOperation; EPSG method code and name for CoordinateTransformationType == Transformation.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|Position Vector transformation (geog2D domain)|
|data.CodeSpace| |string|optional|Transformation CodeSpace|The namespace or authority name governing this Transformation definition, e.g. EPSG for contents from the EPSG Geodetic Parameter Dataset.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_data.ConcatenatedTransformations[]_| |_object_|_optional_|_ConcatenatedTransformation_|_Only populated for CoordinateTransformationType == ConcatenatedOperation: the ordered list of chained transformations._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|_data.ConcatenatedTransformations[].AuthorityCode_| |_object_|_optional_|_Concatenated Transformation Authority Code_|_The Transformation authority code, corresponding to the ISO19111 ID and 'projjson' id._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.ConcatenatedTransformations[].AuthorityCode.Authority| |string|optional|Transformation Authority|The transformation authority governing the 'Code'.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|EPSG|
|data.ConcatenatedTransformations[].AuthorityCode.Code| |integer|optional|Transformation Code|The transformation code assigned by the 'Authority'.|(No pattern)|int32|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|1613|
|data.ConcatenatedTransformations[].Name| |string|optional|Transformation Name|The Transformation name as part of this concatenated operation list.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|Position Vector transformation (geog2D domain)|
|data.ConcatenatedTransformations[].TransformationID &rarr; [CoordinateTransformation](CoordinateTransformation.1.0.0.md)| |string|optional|Transformation Reference|The relationship to the single Transformation item in the list of concatenated transformations.|<code>^[\w\-\.]+:reference-data\-\-CoordinateTransformation:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [CoordinateTransformation](CoordinateTransformation.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--CoordinateTransformation:EPSG::1613:|
|data.InformationSource| |string|optional|Transformation InformationSource|The InformationSource providing the Transformation definition if different from AttributionAuthority.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|EPSG Guidance Note #10|
|data.RevisionDate| |string|optional|Transformation Revision Date|The revision date of this Transformation.|(No pattern)|date-time|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|2020-03-14T00:00:00Z|
|data.Kind| |string|optional|Transformation Kind|The kind of Transformation, e.g. Transformation, Concatenated Transformation.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|Transformation|
|data.CodeAsNumber| |integer|optional|Code (int32)|The code as number as opposed to the Code defined as a string.|(No pattern)|int32|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|1613|
|data.CoordinateTransformationType| |enum string|optional|CRS Type|The type of coordinate transformation. This is an enumeration of concrete sub-types. Transformation is a single operation between a source and a target geodetic CRS; ConcatenatedOperation is a chained set of Transformations.|<code>Transformation&#124;ConcatenatedOperation</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|Transformation|
|_data.SourceCRS_| |_object_|_optional_|_Source CRS_|_The source CRS of the Transformation._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|_data.SourceCRS.AuthorityCode_| |_object_|_optional_|_Source CRS Authority Code_|_The source CRS authority code, corresponding to the ISO19111 ID and 'projjson' id._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.SourceCRS.AuthorityCode.Authority| |string|optional|Source CRS Authority|The authority governing the 'Code'.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|EPSG|
|data.SourceCRS.AuthorityCode.Code| |integer|optional|Source CRS Code|The code assigned by the 'Authority'.|(No pattern)|int32|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|4230|
|data.SourceCRS.Name| |string|optional|Source CRS Name.|The name of the source CRS.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|ED50|
|data.SourceCRS.SourceCRSID &rarr; [CoordinateReferenceSystem](CoordinateReferenceSystem.1.0.0.md)| |string|optional|Source CRS Reference|The relationship to the source CoordinateReferenceSystem.|<code>^[\w\-\.]+:reference-data\-\-CoordinateReferenceSystem:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [CoordinateReferenceSystem](CoordinateReferenceSystem.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--CoordinateReferenceSystem:Geographic2D:EPSG::4230:|
|_data.TargetCRS_| |_object_|_optional_|_Target CRS_|_The target CRS of this Transformation._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|_data.TargetCRS.AuthorityCode_| |_object_|_optional_|_Target CRS Authority Code_|_The target CRS authority code, corresponding to the ISO19111 ID and 'projjson' id._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.TargetCRS.AuthorityCode.Authority| |string|optional|Target CRS Authority|The authority governing the 'Code'.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|EPSG|
|data.TargetCRS.AuthorityCode.Code| |integer|optional|Target CRS Code|The code assigned by the 'Authority'.|(No pattern)|int32|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|4326|
|data.TargetCRS.Name| |string|optional|Target CRS Name.|The name of the target CRS.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|WGS 84|
|data.TargetCRS.TargetCRSID &rarr; [CoordinateReferenceSystem](CoordinateReferenceSystem.1.0.0.md)| |string|optional|Target CRS Reference|The relationship to the target CRS.|<code>^[\w\-\.]+:reference-data\-\-CoordinateReferenceSystem:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [CoordinateReferenceSystem](CoordinateReferenceSystem.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--CoordinateReferenceSystem:Geographic2D:EPSG::4326:|
|_data.Usages[]_| |_object_|_optional_|_Usage_|_Contextual information about scope and extent/area of use. Fragment Description: Scope and extent information about the described transformation._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|_data.Usages[].AuthorityCode_| |_object_|_optional_|_Usage Authority Code_|_The Usage authority code, corresponding to the ISO19111 ID and 'projjson' id._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.Usages[].AuthorityCode.Authority| |string|optional|Usage Authority|The authority governing the 'Code'.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|EPSG|
|data.Usages[].AuthorityCode.Code| |integer|optional|Usage Code|The code assigned by the 'Authority'.|(No pattern)|int32|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|6394|
|data.Usages[].Name| |string|optional|Usage Name.|The name of the Usage.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|Europe - 0°E to 6°E and ED50 by country|
|_data.Usages[].Extent_| |_object_|_optional_|_Extent_|_Extent or area of use information._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|_data.Usages[].Extent.AuthorityCode_| |_object_|_optional_|_Extent Authority Code_|_The Extent authority code, corresponding to the ISO19111 ID and 'projjson' id._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.Usages[].Extent.AuthorityCode.Authority| |string|optional|Extent Authority|The authority governing the 'Code'.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|EPSG|
|data.Usages[].Extent.AuthorityCode.Code| |integer|optional|Extent Code|The code assigned by the 'Authority'.|(No pattern)|int32|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|2334|
|data.Usages[].Extent.Name| |string|optional|Extent Name.|The name of the Extent.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|Norway - North Sea - offshore south of 62°N|
|data.Usages[].Extent.Description| |string|optional|Extent Description.|The description of the Extent.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|Norway - North Sea - offshore south of 62°N|
|data.Usages[].Extent.BoundingBoxSouthBoundLatitude| |number|optional|South Latitude|Southern latitude limit of the bounding box in degrees based on WGS 84|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|56.08|
|data.Usages[].Extent.BoundingBoxWestBoundLongitude| |number|optional|West Longitude|Western longitude limit of the bounding box in degrees based on WGS 84|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|1.37|
|data.Usages[].Extent.BoundingBoxEastBoundLongitude| |number|optional|East Longitude|Eastern longitude limit of the bounding box in degrees based on WGS 84|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|11.14|
|data.Usages[].Extent.BoundingBoxNorthBoundLatitude| |number|optional|North Latitude|Northern latitude limit of the bounding box in degrees based on WGS 84|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|62.0|
|_data.Usages[].Scope_| |_object_|_optional_|_Scope_| |_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|_data.Usages[].Scope.AuthorityCode_| |_object_|_optional_|_Scope Authority Code_|_The Scope authority code, corresponding to the ISO19111 ID and 'projjson' id._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.Usages[].Scope.AuthorityCode.Authority| |string|optional|Scope Authority|The authority governing the 'Code'.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|EPSG|
|data.Usages[].Scope.AuthorityCode.Code| |integer|optional|Scope Code|The code assigned by the 'Authority'.|(No pattern)|int32|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|1253|
|data.Usages[].Scope.Name| |string|optional|Scope Name.|The name of the Scope.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|Approximation at the 1m level.|
|_data.PreferredUsage_| |_object_|_optional_|_Preferred Usage_|_Scope and extent information about the described transformation._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|_data.PreferredUsage.AuthorityCode_| |_object_|_optional_|_Preferred Usage Authority Code_|_The Preferred Usage authority code, corresponding to the ISO19111 ID and 'projjson' id._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.PreferredUsage.AuthorityCode.Authority| |string|optional|Preferred Usage Authority|The authority governing the 'Code'.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|EPSG|
|data.PreferredUsage.AuthorityCode.Code| |integer|optional|Preferred Usage Code|The code assigned by the 'Authority'.|(No pattern)|int32|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|6394|
|data.PreferredUsage.Name| |string|optional|Preferred Usage Name.|The name of the Usage.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|Europe - 0°E to 6°E and ED50 by country|
|_data.PreferredUsage.Extent_| |_object_|_optional_|_Preferred Extent_|_Extent or area of use information._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|_data.PreferredUsage.Extent.AuthorityCode_| |_object_|_optional_|_Preferred Extent Authority Code_|_The Preferred Extent authority code, corresponding to the ISO19111 ID and 'projjson' id._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.PreferredUsage.Extent.AuthorityCode.Authority| |string|optional|Preferred Extent Authority|The authority governing the 'Code'.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|EPSG|
|data.PreferredUsage.Extent.AuthorityCode.Code| |integer|optional|Preferred Extent Code|The code assigned by the 'Authority'.|(No pattern)|int32|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|2334|
|data.PreferredUsage.Extent.Name| |string|optional|Preferred Extent Name.|The name of the Extent.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|Norway - North Sea - offshore south of 62°N|
|data.PreferredUsage.Extent.Description| |string|optional|Preferred Extent Description.|The description of the Extent.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|Norway - North Sea - offshore south of 62°N|
|data.PreferredUsage.Extent.BoundingBoxSouthBoundLatitude| |number|optional|Preferred Extent South Latitude|Southern latitude limit of the bounding box in degrees based on WGS 84|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|56.08|
|data.PreferredUsage.Extent.BoundingBoxWestBoundLongitude| |number|optional|Preferred Extent West Longitude|Western longitude limit of the bounding box in degrees based on WGS 84|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|1.37|
|data.PreferredUsage.Extent.BoundingBoxEastBoundLongitude| |number|optional|Preferred Extent East Longitude|Eastern longitude limit of the bounding box in degrees based on WGS 84|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|11.14|
|data.PreferredUsage.Extent.BoundingBoxNorthBoundLatitude| |number|optional|Preferred Extent North Latitude|Northern latitude limit of the bounding box in degrees based on WGS 84|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|62.0|
|_data.PreferredUsage.Scope_| |_object_|_optional_|_Preferred Scope_| |_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|_data.PreferredUsage.Scope.AuthorityCode_| |_object_|_optional_|_Preferred Scope Authority Code_|_The Scope authority code, corresponding to the ISO19111 ID and 'projjson' id._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.PreferredUsage.Scope.AuthorityCode.Authority| |string|optional|Preferred Scope Authority|The authority governing the 'Code'.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|EPSG|
|data.PreferredUsage.Scope.AuthorityCode.Code| |integer|optional|Preferred Scope Code|The code assigned by the 'Authority'.|(No pattern)|int32|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|1253|
|data.PreferredUsage.Scope.Name| |string|optional|Preferred Scope Name.|The name of the Scope.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|Approximation at the 1m level.|
|data.PersistableReference| |string|optional|Persistable Reference|Used for export and actionable instructions to a conversion/transformation engine. It is initially based on Esri well-known text (WKT). Eventually, when Esri WKT are convertible into ISO WKT and vice versa, the definition can be replaced by https://proj.org/schemas/v0.2/projjson.schema.json.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|{"authCode":{"auth":"EPSG","code":"1613"},"name":"ED_1950_To_WGS_1984_24","type":"ST","ver":"PE_10_9_1","wkt":"GEOGTRAN[\"ED_1950_To_WGS_1984_24\",GEOGCS[\"GCS_European_1950\",DATUM[\"D_European_1950\",SPHEROID[\"International_1924\",6378388.0,297.0]],PRIMEM[\"Greenwich\",0.0],UNIT[\"Degree\",0.0174532925199433]],GEOGCS[\"GCS_WGS_1984\",DATUM[\"D_WGS_1984\",SPHEROID[\"WGS_1984\",6378137.0,298.257223563]],PRIMEM[\"Greenwich\",0.0],UNIT[\"Degree\",0.0174532925199433]],METHOD[\"Position_Vector\"],PARAMETER[\"X_Axis_Translation\",-90.365],PARAMETER[\"Y_Axis_Translation\",-101.13],PARAMETER[\"Z_Axis_Translation\",-123.384],PARAMETER[\"X_Axis_Rotation\",0.333],PARAMETER[\"Y_Axis_Rotation\",0.077],PARAMETER[\"Z_Axis_Rotation\",0.894],PARAMETER[\"Scale_Difference\",1.994],OPERATIONACCURACY[1.0],AUTHORITY[\"EPSG\",1613]]"}|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## 5. Table of CoordinateTransformation Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# Reference Values for CoordinateTransformation.1.0.0

* Status: Published
* Governance: LOCAL
* The table below **is truncated** and shows only 100 of total 353 values in the reference-values repository's manifest.


|`id` with prefix `namespace:reference-data--CoordinateTransformation:`|Code|Name|PreferredUsage.AuthorityCode.Authority|PreferredUsage.AuthorityCode.Code|PreferredUsage.Extent.AuthorityCode.Authority|PreferredUsage.Extent.AuthorityCode.Code|PreferredUsage.Extent.BoundingBoxEastBoundLongitude|PreferredUsage.Extent.BoundingBoxNorthBoundLatitude|PreferredUsage.Extent.BoundingBoxSouthBoundLatitude|PreferredUsage.Extent.BoundingBoxWestBoundLongitude|PreferredUsage.Extent.Name|PreferredUsage.Name|PreferredUsage.Scope.AuthorityCode.Authority|PreferredUsage.Scope.AuthorityCode.Code|PreferredUsage.Scope.Name|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|EPSG::1055|1055|Ain el Abd to WGS 84 (3)|EPSG|7976|EPSG|3267|48.48|30.09|28.53|46.54|Kuwait - onshore|Kuwait - onshore|EPSG|1041|Transformation of coordinates at 1m level of accuracy.|
|EPSG::1100|1100|Adindan to WGS 84 (1)|EPSG|8021|EPSG|1271|47.99|22.24|3.4|21.82|Africa - Eritrea, Ethiopia, South Sudan and Sudan|Africa - Eritrea, Ethiopia, South Sudan and Sudan|EPSG|1160|Military survey.|
|EPSG::1104|1104|Adindan to WGS 84 (5)|EPSG|8025|EPSG|1153|4.26|25.01|10.14|-12.25|Mali|Mali|EPSG|1160|Military survey.|
|EPSG::1107|1107|Afgooye to WGS 84 (1)|EPSG|8028|EPSG|3308|51.47|12.03|-1.71|40.99|Somalia - onshore|Somalia - onshore|EPSG|1160|Military survey.|
|EPSG::1108|1108|AGD66 to WGS 84 (1)|EPSG|8029|EPSG|2575|153.69|-9.86|-43.7|112.85|Australia - onshore|Australia - onshore|EPSG|1160|Military survey.|
|EPSG::1109|1109|AGD84 to WGS 84 (1)|EPSG|8030|EPSG|2576|153.61|-9.37|-38.53|109.23|Australia - AGD84|Australia - AGD84|EPSG|1160|Military survey.|
|EPSG::1110|1110|Ain el Abd to WGS 84 (1)|EPSG|8031|EPSG|3943|50.85|26.34|25.53|50.39|Bahrain - onshore|Bahrain - onshore|EPSG|1160|Military survey.|
|EPSG::1111|1111|Ain el Abd to WGS 84 (2)|EPSG|8032|EPSG|3303|55.67|32.16|16.37|34.51|Saudi Arabia - onshore|Saudi Arabia - onshore|EPSG|1160|Military survey.|
|EPSG::1113|1113|Arc 1950 to WGS 84 (1)|EPSG|8034|EPSG|2312|35.93|-8.19|-30.66|19.99|Africa - Botswana, Eswatini, Lesotho, Malawi, Zambia, Zimbabwe|Africa - Botswana, Eswatini, Lesotho, Malawi, Zambia, Zimbabwe|EPSG|1160|Military survey.|
|EPSG::1114|1114|Arc 1950 to WGS 84 (2)|EPSG|8035|EPSG|1051|29.38|-17.78|-26.88|19.99|Botswana|Botswana|EPSG|1160|Military survey.|
|EPSG::1122|1122|Arc 1960 to WGS 84 (1)|EPSG|8043|EPSG|2311|41.91|4.63|-11.75|29.34|Africa - Kenya and Tanzania|Africa - Kenya and Tanzania|EPSG|1160|Military survey.|
|EPSG::1125|1125|Bogota 1975 to WGS 84 (1)|EPSG|8046|EPSG|3686|-66.87|13.68|-4.23|-79.1|Colombia - mainland and offshore Caribbean|Colombia - mainland and offshore Caribbean|EPSG|1160|Military survey.|
|EPSG::1127|1127|Campo Inchauspe to WGS 84 (1)|EPSG|8048|EPSG|3843|-53.65|-21.78|-54.93|-73.59|Argentina - mainland onshore and offshore TdF|Argentina - mainland onshore and offshore TdF|EPSG|1160|Military survey.|
|EPSG::1128|1128|Cape to WGS 84 (1)|EPSG|8049|EPSG|3309|32.95|-22.13|-34.88|16.45|South Africa - onshore|South Africa - onshore|EPSG|1160|Military survey.|
|EPSG::1129|1129|Cape to WGS 84 (2)|EPSG|8050|EPSG|3309|32.95|-22.13|-34.88|16.45|South Africa - onshore|South Africa - onshore|EPSG|1252|(null/copy) Approximation for medium and low accuracy applications assuming equality between plate-fixed static and earth-fixed dynamic CRSs, ignoring static/dynamic CRS differences.|
|EPSG::1130|1130|Carthage to WGS 84 (1)|EPSG|8051|EPSG|1236|13.67|38.41|30.23|7.49|Tunisia|Tunisia|EPSG|1160|Military survey.|
|EPSG::1132|1132|Corrego Alegre 1970-72 to WGS 84 (1)|EPSG|8053|EPSG|1293|-34.74|-2.68|-33.78|-58.16|Brazil - Corrego Alegre 1970-1972|Brazil - Corrego Alegre 1970-1972|EPSG|1160|Military survey.|
|EPSG::1133|1133|ED50 to WGS 84 (1)|EPSG|8054|EPSG|2420|31.59|71.21|34.88|-9.56|Europe - west (DMA ED50 mean)|Europe - west (DMA ED50 mean)|EPSG|1160|Military survey.|
|EPSG::1134|1134|ED50 to WGS 84 (2)|EPSG|8055|EPSG|2421|17.17|57.8|42.33|-4.87|Europe - west central (by country)|Europe - west central (by country)|EPSG|1160|Military survey.|
|EPSG::1135|1135|ED50 to WGS 84 (3)|EPSG|8056|EPSG|2345|55.67|37.39|16.37|34.17|Asia - Middle East - Iraq; Israel; Jordan; Lebanon; Kuwait; Saudi Arabia; Syria|Asia - Middle East - Iraq; Israel; Jordan; Lebanon; Kuwait; Saudi Arabia; Syria|EPSG|1160|Military survey.|
|EPSG::1142|1142|ED50 to WGS 84 (10)|EPSG|8063|EPSG|2339|9.89|41.31|38.82|8.08|Italy - Sardinia onshore|Italy - Sardinia onshore|EPSG|1160|Military survey.|
|EPSG::1144|1144|ED50 to WGS 84 (12)|EPSG|8065|EPSG|3275|14.63|36.05|35.74|14.27|Malta - onshore|Malta - onshore|EPSG|1160|Military survey.|
|EPSG::1145|1145|ED50 to WGS 84 (13)|EPSG|8066|EPSG|2338|3.39|43.82|35.26|-9.56|Europe - Portugal and Spain|Europe - Portugal and Spain|EPSG|1160|Military survey.|
|EPSG::1146|1146|ED87 to WGS 84 (1)|EPSG|8067|EPSG|2330|11.14|62.01|51.03|-5.05|Europe - North Sea|Europe - North Sea|EPSG|1024|Not known.|
|EPSG::1147|1147|ED50 to ED87 (2)|EPSG|8068|EPSG|2332|38.0|84.73|65.0|-3.35|Norway - offshore north of 65°N; Svalbard|Norway - offshore north of 65°N; Svalbard|EPSG|1027|Geodesy.|
|EPSG::1236|1236|AGD84 to WGS 84 (2)|EPSG|8157|EPSG|2576|153.61|-9.37|-38.53|109.23|Australia - AGD84|Australia - AGD84|EPSG|1204|Preliminary estimate.|
|EPSG::1275|1275|ED50 to WGS 84 (17)|EPSG|8196|EPSG|1096|10.38|51.56|41.15|-9.86|France|France|EPSG|1252|(null/copy) Approximation for medium and low accuracy applications assuming equality between plate-fixed static and earth-fixed dynamic CRSs, ignoring static/dynamic CRS differences.|
|EPSG::1278|1278|AGD66 to GDA94 (1)|EPSG|8199|EPSG|2575|153.69|-9.86|-43.7|112.85|Australia - onshore|Australia - onshore|EPSG|1045|Transformation of coordinates at 5m level of accuracy.|
|EPSG::1284|1284|Arc 1960 to WGS 84 (2)|EPSG|8205|EPSG|3264|41.91|4.63|-4.72|33.9|Kenya - onshore|Kenya - onshore|EPSG|1160|Military survey.|
|EPSG::1285|1285|Arc 1960 to WGS 84 (3)|EPSG|8206|EPSG|3316|40.48|-0.99|-11.75|29.34|Tanzania - onshore|Tanzania - onshore|EPSG|1160|Military survey.|
|EPSG::1311|1311|ED50 to WGS 84 (18)|EPSG|8232|EPSG|2342|10.86|63.89|47.42|-16.1|Europe - common offshore|Europe - common offshore|EPSG|1136|Oil and gas exploration and production.|
|EPSG::1319|1319|Camacupa 1948 to WGS 84 (2)|EPSG|8240|EPSG|2317|12.84|-6.01|-7.01|12.08|Angola - offshore block 2|Angola - offshore block 2|EPSG|1136|Oil and gas exploration and production.|
|EPSG::1321|1321|Camacupa 1948 to WGS 84 (4)|EPSG|8242|EPSG|2320|13.86|-6.01|-17.26|8.2|Angola - offshore blocks 7 8 24 + WGC spec|Angola - offshore blocks 7 8 24 + WGC spec|EPSG|1136|Oil and gas exploration and production.|
|EPSG::1322|1322|Camacupa 1948 to WGS 84 (5)|EPSG|8243|EPSG|2318|12.5|-6.66|-7.34|11.74|Angola - offshore block 3|Angola - offshore block 3|EPSG|1136|Oil and gas exploration and production.|
|EPSG::1323|1323|Camacupa 1948 to WGS 84 (6)|EPSG|8244|EPSG|2319|13.39|-9.41|-10.09|12.66|Angola - offshore block 7|Angola - offshore block 7|EPSG|1136|Oil and gas exploration and production.|
|EPSG::1324|1324|Camacupa 1948 to WGS 84 (7)|EPSG|8245|EPSG|2322|13.39|-6.03|-10.09|10.83|Angola - offshore blocks 3 7 15 and 17|Angola - offshore blocks 3 7 15 and 17|EPSG|1136|Oil and gas exploration and production.|
|EPSG::1326|1326|Camacupa 1948 to WGS 84 (9)|EPSG|8247|EPSG|2323|12.75|-6.03|-8.34|11.08|Angola - offshore blocks 1 16 and 18|Angola - offshore blocks 1 16 and 18|EPSG|1136|Oil and gas exploration and production.|
|EPSG::1327|1327|Camacupa 1948 to WGS 84 (10)|EPSG|8248|EPSG|2324|12.84|-6.01|-8.59|10.41|Angola - offshore blocks 2 3 17-18 and 31-33|Angola - offshore blocks 2 3 17-18 and 31-33|EPSG|1136|Oil and gas exploration and production.|
|EPSG::1440|1440|ED50 to WGS 84 (19)|EPSG|8361|EPSG|3254|28.3|41.75|34.88|19.57|Greece - onshore|Greece - onshore|EPSG|1136|Oil and gas exploration and production.|
|EPSG::1470|1470|Abidjan 1987 to WGS 84 (1)|EPSG|8391|EPSG|1075|-2.48|10.74|1.02|-8.61|Cote d&#x27;Ivoire (Ivory Coast)|Cote d&#x27;Ivoire (Ivory Coast)|EPSG|1216|Oil and gas exploration.|
|EPSG::1517|1517|Conakry 1905 to WGS 84 (1)|EPSG|8438|EPSG|3257|-7.65|12.68|7.19|-15.13|Guinea - onshore|Guinea - onshore|EPSG|1024|Not known.|
|EPSG::1527|1527|Campo Inchauspe to WGS 84 (2)|EPSG|8448|EPSG|2325|-68.25|-37.5|-38.75|-69.5|Argentina - Neuquen province Auca Mahuida area|Argentina - Neuquen province Auca Mahuida area|EPSG|1136|Oil and gas exploration and production.|
|EPSG::1528|1528|Chos Malal 1914 to Campo Inchauspe (1)|EPSG|8449|EPSG|2325|-68.25|-37.5|-38.75|-69.5|Argentina - Neuquen province Auca Mahuida area|Argentina - Neuquen province Auca Mahuida area|EPSG|1136|Oil and gas exploration and production.|
|EPSG::1538|1538|Carthage to WGS 84 (2)|EPSG|8459|EPSG|1489|13.67|38.41|33.22|7.81|Tunisia - offshore|Tunisia - offshore|EPSG|1136|Oil and gas exploration and production.|
|EPSG::1547|1547|Bissau to WGS 84 (1)|EPSG|8468|EPSG|3258|-13.64|12.69|10.87|-16.77|Guinea-Bissau - onshore|Guinea-Bissau - onshore|EPSG|1160|Military survey.|
|EPSG::1569|1569|Accra to WGS 84 (1)|EPSG|8490|EPSG|1104|2.1|11.16|1.4|-3.79|Ghana|Ghana|EPSG|1160|Military survey.|
|EPSG::15710|15710|Aratu to WGS 84 (10)|EPSG|11721|EPSG|2963|-37.11|-20.45|-25.91|-42.04|Brazil - Campos|Brazil - Campos|EPSG|1136|Oil and gas exploration and production.|
|EPSG::15711|15711|Aratu to WGS 84 (11)|EPSG|11722|EPSG|2962|-40.2|-22.66|-28.41|-48.8|Brazil - Santos|Brazil - Santos|EPSG|1136|Oil and gas exploration and production.|
|EPSG::15712|15712|Aratu to WGS 84 (12)|EPSG|11723|EPSG|2964|-35.18|-17.59|-22.04|-40.37|Brazil - Espirito Santo and Mucuri|Brazil - Espirito Santo and Mucuri|EPSG|1136|Oil and gas exploration and production.|
|EPSG::15741|15741|Deir ez Zor to WGS 84 (2)|EPSG|11752|EPSG|2329|40.81|35.9|34.49|39.3|Syria - Deir area|Syria - Deir area|EPSG|1136|Oil and gas exploration and production.|
|EPSG::15742|15742|Deir ez Zor to WGS 84 (5)|EPSG|11753|EPSG|3314|42.38|37.3|32.31|35.61|Syria - onshore|Syria - onshore|EPSG|1136|Oil and gas exploration and production.|
|EPSG::15753|15753|ED50 to ED87 (1)|EPSG|11764|EPSG|2330|11.14|62.01|51.03|-5.05|Europe - North Sea|Europe - North Sea|EPSG|1024|Not known.|
|EPSG::15754|15754|Aratu to WGS 84 (1)|EPSG|11765|EPSG|2307|-35.18|-17.59|-28.41|-48.8|Brazil - Campos; Espirito Santo and Santos basins|Brazil - Campos; Espirito Santo and Santos basins|EPSG|1136|Oil and gas exploration and production.|
|EPSG::15785|15785|AGD84 to WGS 84 (9)|EPSG|11796|EPSG|2576|153.61|-9.37|-38.53|109.23|Australia - AGD84|Australia - AGD84|EPSG|1252|(null/copy) Approximation for medium and low accuracy applications assuming equality between plate-fixed static and earth-fixed dynamic CRSs, ignoring static/dynamic CRS differences.|
|EPSG::15786|15786|AGD66 to WGS 84 (17)|EPSG|11797|EPSG|2575|153.69|-9.86|-43.7|112.85|Australia - onshore|Australia - onshore|EPSG|1252|(null/copy) Approximation for medium and low accuracy applications assuming equality between plate-fixed static and earth-fixed dynamic CRSs, ignoring static/dynamic CRS differences.|
|EPSG::15788|15788|AGD66 to WGS 84 (16)|EPSG|11799|EPSG|2575|153.69|-9.86|-43.7|112.85|Australia - onshore|Australia - onshore|EPSG|1252|(null/copy) Approximation for medium and low accuracy applications assuming equality between plate-fixed static and earth-fixed dynamic CRSs, ignoring static/dynamic CRS differences.|
|EPSG::15789|15789|AGD84 to WGS 84 (8)|EPSG|11800|EPSG|2576|153.61|-9.37|-38.53|109.23|Australia - AGD84|Australia - AGD84|EPSG|1252|(null/copy) Approximation for medium and low accuracy applications assuming equality between plate-fixed static and earth-fixed dynamic CRSs, ignoring static/dynamic CRS differences.|
|EPSG::15849|15849|Beduaram to WGS 84 (2)|EPSG|11860|EPSG|2771|14.9|16.7|12.8|7.81|Niger - southeast|Niger - southeast|EPSG|1136|Oil and gas exploration and production.|
|EPSG::15869|15869|DHDN to WGS 84 (3)|EPSG|11880|EPSG|1343|15.04|54.74|50.2|9.92|Germany - East Germany all states|Germany - East Germany all states|EPSG|1252|(null/copy) Approximation for medium and low accuracy applications assuming equality between plate-fixed static and earth-fixed dynamic CRSs, ignoring static/dynamic CRS differences.|
|EPSG::15873|15873|Douala 1948 to WGS 84 (1)|EPSG|11884|EPSG|2555|10.4|4.99|2.16|8.45|Cameroon - coastal area|Cameroon - coastal area|EPSG|1136|Oil and gas exploration and production.|
|EPSG::15912|15912|DGN95 to WGS 84 (1)|EPSG|11923|EPSG|1122|141.46|7.79|-13.95|92.01|Indonesia|Indonesia|EPSG|1252|(null/copy) Approximation for medium and low accuracy applications assuming equality between plate-fixed static and earth-fixed dynamic CRSs, ignoring static/dynamic CRS differences.|
|EPSG::15918|15918|Beijing 1954 to WGS 84 (1)|EPSG|11929|EPSG|3466|110.007|39.0|35.0|107.0|China - Ordos basin|China - Ordos basin|EPSG|1136|Oil and gas exploration and production.|
|EPSG::15919|15919|Beijing 1954 to WGS 84 (2)|EPSG|11930|EPSG|3469|125.06|37.4|31.23|119.23|China - offshore - Yellow Sea|China - offshore - Yellow Sea|EPSG|1136|Oil and gas exploration and production.|
|EPSG::15920|15920|Beijing 1954 to WGS 84 (3)|EPSG|11931|EPSG|3470|116.76|22.89|18.31|110.13|China - offshore - Pearl River basin|China - offshore - Pearl River basin|EPSG|1136|Oil and gas exploration and production.|
|EPSG::15921|15921|Beijing 1954 to WGS 84 (4)|EPSG|11932|EPSG|3507|88.0|41.99|37.0|77.45|China - Tarim - 77.5°E to 88°E and 37°N to 42°N|China - Tarim - 77.5°E to 88°E and 37°N to 42°N|EPSG|1136|Oil and gas exploration and production.|
|EPSG::1597|1597|Bogota 1975 to WGS 84 (2)|EPSG|8518|EPSG|2315|-72.25|5.68|4.75|-73.0|Colombia - Cusiana|Colombia - Cusiana|EPSG|1136|Oil and gas exploration and production.|
|EPSG::15980|15980|AGD66 to WGS 84 (18)|EPSG|11990|EPSG|3559|163.2|-8.88|-47.2|109.23|Australia - offshore|Australia - offshore|EPSG|1252|(null/copy) Approximation for medium and low accuracy applications assuming equality between plate-fixed static and earth-fixed dynamic CRSs, ignoring static/dynamic CRS differences.|
|EPSG::1609|1609|BD72 to WGS 84 (1)|EPSG|8530|EPSG|1347|6.4|51.51|49.5|2.5|Belgium - onshore|Belgium - onshore|EPSG|1252|(null/copy) Approximation for medium and low accuracy applications assuming equality between plate-fixed static and earth-fixed dynamic CRSs, ignoring static/dynamic CRS differences.|
|EPSG::1612|1612|ED50 to WGS 84 (23)|EPSG|8533|EPSG|2601|38.0|84.73|62.0|-3.35|Norway - offshore north of 62°N; Svalbard|Norway - offshore north of 62°N; Svalbard|EPSG|1252|(null/copy) Approximation for medium and low accuracy applications assuming equality between plate-fixed static and earth-fixed dynamic CRSs, ignoring static/dynamic CRS differences.|
|EPSG::1613|1613|ED50 to WGS 84 (24)|EPSG|8534|EPSG|2334|11.14|62.0|56.08|1.37|Norway - North Sea - offshore south of 62°N|Norway - North Sea - offshore south of 62°N|EPSG|1253|Approximation at the 1m level.|
|EPSG::1627|1627|ED50 to WGS 84 (25)|EPSG|8548|EPSG|3237|15.24|57.8|54.51|8.0|Denmark - onshore|Denmark - onshore|EPSG|1252|(null/copy) Approximation for medium and low accuracy applications assuming equality between plate-fixed static and earth-fixed dynamic CRSs, ignoring static/dynamic CRS differences.|
|EPSG::1629|1629|ED50 to WGS 84 (26)|EPSG|8550|EPSG|1105|-4.89|36.16|36.0|-5.42|Gibraltar|Gibraltar|EPSG|1252|(null/copy) Approximation for medium and low accuracy applications assuming equality between plate-fixed static and earth-fixed dynamic CRSs, ignoring static/dynamic CRS differences.|
|EPSG::1631|1631|ED50 to WGS 84 (27)|EPSG|8552|EPSG|2335|4.39|40.15|38.59|1.12|Spain - Balearic Islands|Spain - Balearic Islands|EPSG|1252|(null/copy) Approximation for medium and low accuracy applications assuming equality between plate-fixed static and earth-fixed dynamic CRSs, ignoring static/dynamic CRS differences.|
|EPSG::1633|1633|ED50 to WGS 84 (28)|EPSG|8554|EPSG|2336|3.39|43.56|35.26|-7.54|Spain - mainland except northwest|Spain - mainland except northwest|EPSG|1252|(null/copy) Approximation for medium and low accuracy applications assuming equality between plate-fixed static and earth-fixed dynamic CRSs, ignoring static/dynamic CRS differences.|
|EPSG::1635|1635|ED50 to WGS 84 (29)|EPSG|8556|EPSG|2337|-4.5|43.82|41.5|-9.37|Spain - mainland northwest|Spain - mainland northwest|EPSG|1252|(null/copy) Approximation for medium and low accuracy applications assuming equality between plate-fixed static and earth-fixed dynamic CRSs, ignoring static/dynamic CRS differences.|
|EPSG::1668|1668|AGD66 to WGS 84 (15)|EPSG|8589|EPSG|2284|138.0|-10.86|-26.01|128.99|Australia - Northern Territory|Australia - Northern Territory|EPSG|1252|(null/copy) Approximation for medium and low accuracy applications assuming equality between plate-fixed static and earth-fixed dynamic CRSs, ignoring static/dynamic CRS differences.|
|EPSG::1669|1669|AGD84 to WGS 84 (7)|EPSG|8590|EPSG|2576|153.61|-9.37|-38.53|109.23|Australia - AGD84|Australia - AGD84|EPSG|1252|(null/copy) Approximation for medium and low accuracy applications assuming equality between plate-fixed static and earth-fixed dynamic CRSs, ignoring static/dynamic CRS differences.|
|EPSG::1672|1672|Amersfoort to WGS 84 (2)|EPSG|8593|EPSG|1275|7.22|53.7|50.75|3.2|Netherlands - onshore|Netherlands - onshore|EPSG|1252|(null/copy) Approximation for medium and low accuracy applications assuming equality between plate-fixed static and earth-fixed dynamic CRSs, ignoring static/dynamic CRS differences.|
|EPSG::1766|1766|CH1903 to WGS 84 (2)|EPSG|8687|EPSG|1286|10.49|47.81|45.82|5.96|Europe - Liechtenstein and Switzerland|Europe - Liechtenstein and Switzerland|EPSG|1252|(null/copy) Approximation for medium and low accuracy applications assuming equality between plate-fixed static and earth-fixed dynamic CRSs, ignoring static/dynamic CRS differences.|
|EPSG::1777|1777|DHDN to WGS 84 (2)|EPSG|8698|EPSG|2326|13.84|55.09|47.27|5.87|Germany - West Germany all states|Germany - West Germany all states|EPSG|1252|(null/copy) Approximation for medium and low accuracy applications assuming equality between plate-fixed static and earth-fixed dynamic CRSs, ignoring static/dynamic CRS differences.|
|EPSG::1784|1784|ED50 to WGS 84 (30)|EPSG|8705|EPSG|1237|44.83|43.45|34.42|25.62|Turkey|Turkey|EPSG|1252|(null/copy) Approximation for medium and low accuracy applications assuming equality between plate-fixed static and earth-fixed dynamic CRSs, ignoring static/dynamic CRS differences.|
|EPSG::1800|1800|Ammassalik 1958 to WGS 84 (1)|EPSG|8721|EPSG|2571|-36.81|65.91|65.52|-38.86|Greenland - Ammassalik area|Greenland - Ammassalik area|EPSG|1153|Topographic mapping.|
|EPSG::1803|1803|AGD66 to GDA94 (11)|EPSG|8724|EPSG|2575|153.69|-9.86|-43.7|112.85|Australia - onshore|Australia - onshore|EPSG|1035|Transformation of coordinates at 0.5m level of accuracy.|
|EPSG::1804|1804|AGD84 to GDA94 (5)|EPSG|14199|EPSG|2576|153.61|-9.37|-38.53|109.23|Australia - AGD84|Australia - AGD84|EPSG|1031|Transformation of coordinates at 0.1m level of accuracy.|
|EPSG::1813|1813|Batavia to WGS 84 (2)|EPSG|8734|EPSG|2577|110.01|-4.07|-6.89|105.77|Indonesia - Java Sea - offshore northwest Java|Indonesia - Java Sea - offshore northwest Java|EPSG|1136|Oil and gas exploration and production.|
|EPSG::1814|1814|Batavia to WGS 84 (3)|EPSG|8735|EPSG|2588|117.01|-6.8|-8.46|112.8|Indonesia - Bali Sea west|Indonesia - Bali Sea west|EPSG|1136|Oil and gas exploration and production.|
|EPSG::1839|1839|Beduaram to WGS 72BE (1)|EPSG|8760|EPSG|2771|14.9|16.7|12.8|7.81|Niger - southeast|Niger - southeast|EPSG|1136|Oil and gas exploration and production.|
|EPSG::1906|1906|CSG67 to WGS 84 (1)|EPSG|8827|EPSG|3105|-51.61|5.81|3.43|-54.45|French Guiana - coastal area|French Guiana - coastal area|EPSG|1050|Transformation of coordinates at 10m level of accuracy.|
|EPSG::1995|1995|Dealul Piscului 1930 to WGS 84 (1)|EPSG|8916|EPSG|3295|29.74|48.27|43.62|20.26|Romania - onshore|Romania - onshore|EPSG|1136|Oil and gas exploration and production.|
|EPSG::4290|4290|Cadastre 1997 to WGS 84 (1)|EPSG|9067|EPSG|3340|45.35|-12.61|-13.05|44.98|Mayotte - onshore|Mayotte - onshore|EPSG|1252|(null/copy) Approximation for medium and low accuracy applications assuming equality between plate-fixed static and earth-fixed dynamic CRSs, ignoring static/dynamic CRS differences.|
|EPSG::4833|4833|Amersfoort to WGS 84 (4)|EPSG|9126|EPSG|1275|7.22|53.7|50.75|3.2|Netherlands - onshore|Netherlands - onshore|EPSG|1252|(null/copy) Approximation for medium and low accuracy applications assuming equality between plate-fixed static and earth-fixed dynamic CRSs, ignoring static/dynamic CRS differences.|
|EPSG::4837|4837|Amersfoort to ED50 (1)|EPSG|9130|EPSG|1275|7.22|53.7|50.75|3.2|Netherlands - onshore|Netherlands - onshore|EPSG|1136|Oil and gas exploration and production.|
|EPSG::5059|5059|Aratu to WGS 84 (17)|EPSG|9197|EPSG|3692|-35.31|-11.18|-13.57|-39.09|Brazil - Reconcavo and Jacuipe|Brazil - Reconcavo and Jacuipe|EPSG|1252|(null/copy) Approximation for medium and low accuracy applications assuming equality between plate-fixed static and earth-fixed dynamic CRSs, ignoring static/dynamic CRS differences.|
|EPSG::5429|5429|Alicante height to EVRF2000 height (1)|EPSG|9397|EPSG|4188|3.39|43.82|35.95|-9.37|Spain and Gibraltar - onshore|Spain and Gibraltar - onshore|EPSG|1059|Change of height to a different vertical reference surface.|
|EPSG::5661|5661|ED50 to ETRS89 (14)|EPSG|9492|EPSG|3732|3.39|42.86|40.49|0.16|Spain - Catalonia onshore|Spain - Catalonia onshore|EPSG|1079|Transformation of coordinates at 0.05m level of accuracy.|
|EPSG::5662|5662|AGD66 to PNG94 (1)|EPSG|9493|EPSG|4013|144.75|-5.59|-8.28|142.24|Papua New Guinea - PFTB|Papua New Guinea - PFTB|EPSG|1136|Oil and gas exploration and production.|
|EPSG::6943|6943|AGD66 to WGS 84 (21)|EPSG|9846|EPSG|4214|150.96|-2.53|-10.76|140.85|Papua New Guinea - mainland onshore|Papua New Guinea - mainland onshore|EPSG|1252|(null/copy) Approximation for medium and low accuracy applications assuming equality between plate-fixed static and earth-fixed dynamic CRSs, ignoring static/dynamic CRS differences.|
|EPSG::7000|7000|Amersfoort to ETRS89 (7)|EPSG|9881|EPSG|1275|7.22|53.7|50.75|3.2|Netherlands - onshore|Netherlands - onshore|EPSG|1086|Approximation of horizontal component of official 3D RDNAPTRANS(TM) transformation, which since 1st October 2000 has defined Amersfoort geodetic datum.|
|EPSG::8047|8047|ED50 to WGS 84 (15)|EPSG|10400|EPSG|2332|38.0|84.73|65.0|-3.35|Norway - offshore north of 65°N; Svalbard|Norway - offshore north of 65°N; Svalbard|EPSG|1136|Oil and gas exploration and production.|
|EPSG::8517|8517|Chos Malal 1914 to WGS 84 (1)|EPSG|10634|EPSG|2325|-68.25|-37.5|-38.75|-69.5|Argentina - Neuquen province Auca Mahuida area|Argentina - Neuquen province Auca Mahuida area|EPSG|1136|Oil and gas exploration and production.|
|EPSG::8653|8653|ED50 to WGS 84 (14)|EPSG|10745|EPSG|2330|11.14|62.01|51.03|-5.05|Europe - North Sea|Europe - North Sea|EPSG|1136|Oil and gas exploration and production.|

**_This reference value type contains more than 100 entries and is therefore truncated. See the reference-values repository for the complete list._**

 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# CoordinateTransformation.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Referred to by | [CoordinateReferenceSystem.1.0.0](CoordinateReferenceSystem.1.0.0.md) | TransformationID | one |  |
| Referred to by | [GenericImage.1.0.0](../work-product-component/GenericImage.1.0.0.md) | AssociatedObjectID | one | Untyped relationship |
| Referred to by | [GeoReferencedImage.1.0.0](../work-product-component/GeoReferencedImage.1.0.0.md) | AssociatedObjectID | one | Untyped relationship |
| Referred to by | [PersistedCollection.1.0.0](../work-product-component/PersistedCollection.1.0.0.md) | MemberIDs[] | many (as array) | Untyped relationship |
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
 
# E-R Diagram CoordinateTransformation
 
![CoordinateTransformation.1.0.0](../_diagrams/reference-data/CoordinateTransformation.1.0.0.png)
 
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
 
# About the Report
 
The report presents the un-wrapped schema, i.e. any schema fragment inclusions are chased and included. The nested structure of the schema is represented by a "." notation. Example:
```
{
  "PropertyBlock": {
    "NestedProperty": "Value"
  }
}
```
This results into the "Cumulative Name" `PropertyBlock.NestedProperty`.
The documentation of the `PropertyBlock` object will appear in _italic_.
 
DEPRECATED properties or sub-structures are marked with ~~strike through text~~.
 
Arrays are indicated in "Cumulative Name" by `[]`.
 
In some places the schema uses the `oneOf` JSON schema keyword. The array members represent schema options or alternatives. Only one option is realized in a specific record. For the documentation the alternatives are listed in the "Parent Type" column with the `oneOf[n]` label; "n" represents the running number of the option in the `oneOf` array.
 
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
# Copyright Notice
_**Copyright 2022, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._