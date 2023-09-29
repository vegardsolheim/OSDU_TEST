<a name="TOC"></a>

**Table of Contents**

[[_TOC_]]


# Other Reports

* List of all Superseded Entity Versions: [Superseded Entity Version Documentation](SupersededREADME.md)
* Example File Formats: [`work-product-component` types with example bulk file formats](work-product-component/README.md)
* Indexer Hints Summary: [schemas with arrays of objects and hints for the indexer](IndexerHintsReport.md)
* Summary of Virtual Properties: [Schemas and their selected default map location priority and default name](VirtualPropertiesReport.md)
* Table of Changes/Additions of Entities: [Changes by OSDU milestone](ChangeReport.md)

---

[Back to TOC](#TOC)

# List of the Latest Entity Versions

Legend: each bullet links to the entity type documentation &mdash; followed by the _Entity type description as defined in the schema._


## "abstract" Schemas

Total number of schemas in this group-type: 69
* [AbstractAccessControlList.1.0.0](abstract/AbstractAccessControlList.1.0.0.md) &mdash; _The access control tags associated with this entity. This structure is included by the SystemProperties "acl", which is part of all OSDU records. Not extensible._
* [AbstractActivityParameter.1.1.0](abstract/AbstractActivityParameter.1.1.0.md) &mdash; _General parameter value used in one instance of activity.[Without inheritance, combined specializations.]_
* [AbstractActivityState.1.0.0](abstract/AbstractActivityState.1.0.0.md) &mdash; _One step/interval in an Activity's or ProjectActivity's state._
* [AbstractAliasNames.1.0.0](abstract/AbstractAliasNames.1.0.0.md) &mdash; _A list of alternative names for an object.  The preferred name is in a separate, scalar property.  It may or may not be repeated in the alias list, though a best practice is to include it if the list is present, but to omit the list if there are no other names.  Note that the abstract entity is an array so the $ref to it is a simple property reference._
* [AbstractAnyCrsFeatureCollection.1.1.0](abstract/AbstractAnyCrsFeatureCollection.1.1.0.md) &mdash; _A schema like GeoJSON FeatureCollection with a non-WGS 84 CRS context; based on https://geojson.org/schema/FeatureCollection.json. Attention: the coordinate order is fixed: Longitude/Easting/Westing/X first, followed by Latitude/Northing/Southing/Y, optionally height as third coordinate._
* [AbstractBinGrid.1.1.0](abstract/AbstractBinGrid.1.1.0.md) &mdash; _The shared properties for a bin grid._
* [AbstractBusinessRule.1.0.0](abstract/AbstractBusinessRule.1.0.0.md) &mdash; _The business rule is a collection of one or more data rule sets with their run status as well as a collection of individual rules with their run status._
* [AbstractColumnBasedTable.1.1.0](abstract/AbstractColumnBasedTable.1.1.0.md) &mdash; _The ColumnBasedTable is a set of columns, which have equal length (data.ColumnSize) included by types carrying embedded table properties. Columns have a Property Kind, UnitOfMeasure and Facet. There are KeyColumns (index columns) and Columns (for look-up values). Examples are KrPc, PVT and Facies tables._
* [AbstractColumnLayerGridPatch.1.0.0](abstract/AbstractColumnLayerGridPatch.1.0.0.md) &mdash; _The group of elements which all column grid layers (ijk or unstructured) contain_
* [AbstractCommonResources.1.0.1](abstract/AbstractCommonResources.1.0.1.md) &mdash; _Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._
* [AbstractCompressionInfo.1.1.0](abstract/AbstractCompressionInfo.1.1.0.md) &mdash; _A schema fragment containing information about the compression applied. This is typically included for types supporting compression in the dataset group-type._
* [AbstractContact.1.1.0](abstract/AbstractContact.1.1.0.md) &mdash; _An object with properties that describe a specific person or other point-of-contact (like an email distribution list) that is relevant in this context (like a given data set or business project). The contact specified may be either internal or external to the organisation (something denoted via the Organisation object that is referenced). Note that some properties contain personally identifiable information, so it might not be appropriate to populate all properties in all scenarios._
* [AbstractContactUserProfile.1.0.0](abstract/AbstractContactUserProfile.1.0.0.md) &mdash; _A schema fragment, which can hold explicit contact information (contact by value) and a relationship to a UserProfile (contact by reference). Both ways of capturing contact information can be used simultaneously : the 'by value' may capture the state of the contact at the time of recording, while the 'by reference' relationship to UserProfile captures the current state of the contact._
* [AbstractContent.1.0.0](abstract/AbstractContent.1.0.0.md) &mdash; _The common properties used in content schemas._
* [AbstractCoordinates.1.0.0](abstract/AbstractCoordinates.1.0.0.md) &mdash; _A geographic position on the surface of the earth._
* [AbstractDataset.1.0.0](abstract/AbstractDataset.1.0.0.md) &mdash; _Schema fragment holding properties common for all datasets._
* [AbstractFacet.1.0.0](abstract/AbstractFacet.1.0.0.md) &mdash; _A tuple FacetType, FacetRole, both calling specific referencesFacetType: Enumeration of the type of additional context about the nature of a property type (it may include conditions, direction, qualifiers, or statistics). FacetRole: Additional context about the nature of a property type. The purpose of such attribute is to minimize the need to create specialized property types by mutualizing some well known qualifiers such as "maximum", "minimum" which apply to a lot of different property types._
* [AbstractFacility.1.1.0](abstract/AbstractFacility.1.1.0.md) &mdash; _The schema fragment included by facilities. A facility is a grouping of equipment that is located within a specific geographic boundary or site and that is used in the context of energy-related activities such as exploration, extraction, generation, storage, processing, disposal, supply, or transfer. Clarifications: (1) A facility may be surface or subsurface located. (2) Usually facility equipment is commonly owned or operated. (3) Industry definitions may vary and differ from this one. This schema fragment is included by Well, Wellbore, Rig, as well as Tank Batteries, Compression Stations, Storage Facilities, Wind Farms, Wind Turbines, Mining Facilities, etc., once these types are included in to the OSDU._
* [AbstractFacilityEvent.1.1.0](abstract/AbstractFacilityEvent.1.1.0.md) &mdash; _A significant occurrence in the life of a facility, which often changes its state, or the state of one of its components. It can describe a point-in-time (event) or a time interval of a specific type (FacilityEventType)._
* [AbstractFacilityOperator.1.1.0](abstract/AbstractFacilityOperator.1.1.0.md) &mdash; _The organisation that was responsible for a facility at some point in time._
* [AbstractFacilitySpecification.1.0.0](abstract/AbstractFacilitySpecification.1.0.0.md) &mdash; _A property, characteristic, or attribute about a facility that is not described explicitly elsewhere._
* [AbstractFacilityState.1.1.0](abstract/AbstractFacilityState.1.1.0.md) &mdash; _The life cycle status of a facility at some point in time._
* [AbstractFacilityVerticalMeasurement.1.0.0](abstract/AbstractFacilityVerticalMeasurement.1.0.0.md) &mdash; _A location along a wellbore, _usually_ associated with some aspect of the drilling of the wellbore, but not with any intersecting _subsurface_ natural surfaces._
* [AbstractFeatureCollection.1.0.0](abstract/AbstractFeatureCollection.1.0.0.md) &mdash; _GeoJSON feature collection as originally published in https://geojson.org/schema/FeatureCollection.json. Attention: the coordinate order is fixed: Longitude first, followed by Latitude, optionally height above MSL (EPSG:5714) as third coordinate._
* [AbstractFile.1.0.0](abstract/AbstractFile.1.0.0.md) &mdash; _The schema fragment representing single files_
* [AbstractFileCollection.1.0.0](abstract/AbstractFileCollection.1.0.0.md) &mdash; _The schema fragment representing file collections._
* [AbstractFileSourceInfo.1.0.0](abstract/AbstractFileSourceInfo.1.0.0.md) &mdash; _A schema fragment to describe file source information._
* [AbstractGenericReservoirUnit.1.0.0](abstract/AbstractGenericReservoirUnit.1.0.0.md) &mdash; _This abstract entity gathers all the properties universally required to describe any kind of reservoir - at any level considered (Reservoir, Reservoir Segment,….)_
* [AbstractGeoBasinContext.1.0.0](abstract/AbstractGeoBasinContext.1.0.0.md) &mdash; _A single, typed basin entity reference, which is 'abstracted' to AbstractGeoContext and then aggregated by GeoContexts properties._
* [AbstractGeoContext.1.0.0](abstract/AbstractGeoContext.1.0.0.md) &mdash; _A geographic context to an entity. It can be either a reference to a GeoPoliticalEntity, Basin, Field, Play or Prospect._
* [AbstractGeoFieldContext.1.0.0](abstract/AbstractGeoFieldContext.1.0.0.md) &mdash; _A single, typed field entity reference, which is 'abstracted' to AbstractGeoContext and then aggregated by GeoContexts properties._
* [AbstractGeoJson.PropertiesBinGridCorners.1.0.0](abstract/AbstractGeoJson.PropertiesBinGridCorners.1.0.0.md) &mdash; _A compact BinGrid corner point annotation, which is used to validate orthogonality and linearity of a BinGrid. It associates the BinGrid corner coordinates to the inline and crossline number._
* [AbstractGeoJson.PropertiesSeismic2DLineNavigation.1.0.0](abstract/AbstractGeoJson.PropertiesSeismic2DLineNavigation.1.0.0.md) &mdash; _The schema fragment for OSDU seismic 2D line navigation annotation in GeoJSON or GeoJSON like structures._
* [AbstractGeologicUnitInterpretation.1.0.0](abstract/AbstractGeologicUnitInterpretation.1.0.0.md) &mdash; _Common properties for entities describing an opinion of a volume-based geologic feature or unit._
* [AbstractGeoPlayContext.1.0.0](abstract/AbstractGeoPlayContext.1.0.0.md) &mdash; _A single, typed Play entity reference, which is 'abstracted' to AbstractGeoContext and then aggregated by GeoContexts properties._
* [AbstractGeoPoliticalContext.1.0.0](abstract/AbstractGeoPoliticalContext.1.0.0.md) &mdash; _A single, typed geo-political entity reference, which is 'abstracted' to AbstractGeoContext and then aggregated by GeoContexts properties._
* [AbstractGeoProspectContext.1.0.0](abstract/AbstractGeoProspectContext.1.0.0.md) &mdash; _A single, typed Prospect entity reference, which is 'abstracted' to AbstractGeoContext and then aggregated by GeoContexts properties._
* [AbstractGridRepresentation.1.0.0](abstract/AbstractGridRepresentation.1.0.0.md) &mdash; _The group of elements contained by all different kind of grids_
* [AbstractIjkGridFlowSimulationBoundaryConnection.1.0.0](abstract/AbstractIjkGridFlowSimulationBoundaryConnection.1.0.0.md) &mdash; _This structure intends to define the reservoir boundary connection in an IJK grid such as aquifer connection. It can be reused in various Ijk Grid flow simulation related representations which need some boundary connections._
* [AbstractIjkGridPatch.1.0.0](abstract/AbstractIjkGridPatch.1.0.0.md) &mdash; _Definition of a collection of hexahedra which are organized and indexable by means of 3 (almost orthogonal) directions and called I, J and K. Only an abstract group type in order to be reused in GPGrid._
* [AbstractInterpretation.1.1.0](abstract/AbstractInterpretation.1.1.0.md) &mdash; _The group of properties shared by different kinds of interpretations_
* [AbstractLegalParentList.1.0.0](abstract/AbstractLegalParentList.1.0.0.md) &mdash; _A list of entity id:version references to record instances recorded in the data platform, from which the current record is derived and from which the legal tags must be derived. This structure is included by the SystemProperties "ancestry", which is part of all OSDU records. Not extensible._
* [AbstractLegalTags.1.0.0](abstract/AbstractLegalTags.1.0.0.md) &mdash; _Legal meta data like legal tags, relevant other countries, legal status. This structure is included by the SystemProperties "legal", which is part of all OSDU records. Not extensible._
* [AbstractMaster.1.2.0](abstract/AbstractMaster.1.2.0.md) &mdash; _Properties shared with all master-data schema instances._
* [AbstractMetaItem.1.0.0](abstract/AbstractMetaItem.1.0.0.md) &mdash; _A meta data item, which allows the association of named properties or property values to a Unit/Measurement/CRS/Azimuth/Time context._
* [AbstractPersistableReference.1.0.0](abstract/AbstractPersistableReference.1.0.0.md) &mdash; _So-called persistable reference strings carry a serialized JSON structure simply for convenience of transport; the carrier does not need to understand the internal details. This schema declares the structure of this self-contained reference value payload. PersistableReferences come in various specializations. All variants contain a property "type", which can be used to parse into a specific class. The JSON string-serialized structures are used e.g. in abstract/AbstractMetaItem and in some reference-data entities._
* [AbstractProject.1.0.0](abstract/AbstractProject.1.0.0.md) &mdash; _A Project is a business activity that consumes financial and human resources and produces (digital) work products._
* [AbstractProjectActivity.1.2.0](abstract/AbstractProjectActivity.1.2.0.md) &mdash; _The activity abstraction for projects and surveys (master-data)._
* [AbstractPropertyType.1.0.0](abstract/AbstractPropertyType.1.0.0.md) &mdash; _A nested object holding the relationship to a PropertyType by id (uuid) and a derived, human-readable name._
* [AbstractQualityMetric.1.1.0](abstract/AbstractQualityMetric.1.1.0.md) &mdash; _Generic quality metric schema fragment containing the universal properties for data profiling and data metrics of OSDU objects._
* [AbstractReferenceLevel.1.0.0](abstract/AbstractReferenceLevel.1.0.0.md) &mdash; _A reference level or horizontal reference surface definition, which can be used embedded in other schemas._
* [AbstractReferencePropertyType.1.2.0](abstract/AbstractReferencePropertyType.1.2.0.md) &mdash; _The purpose of this schema is best understood in the context of a columnar dataset: the AbstractReferencePropertyType describes a column in a columnar dataset by declaring its value type (number, string), a UnitQuantity if the value type is a number, a kind if the string value is actually a relationship to a e.g. reference-data type._
* [AbstractReferenceType.1.0.0](abstract/AbstractReferenceType.1.0.0.md) &mdash; _Generic reference object containing the universal properties of reference data, especially the ones commonly thought of as Types_
* [AbstractReferenceValueUpgrade.1.0.0](abstract/AbstractReferenceValueUpgrade.1.0.0.md) &mdash; _Schema for reference-value upgrade usages and value look-up tables._
* [AbstractRemark.1.0.0](abstract/AbstractRemark.1.0.0.md) &mdash; _A remark object, pairing a remark text with a source, e.g. an author, and a date, which is typically included in an array. The RemarkSequenceNumber acts as unique key in this case._
* [AbstractRepresentation.1.0.0](abstract/AbstractRepresentation.1.0.0.md) &mdash; _The group of properties shared by all different kinds of representations._
* [AbstractSeismicPrecision.1.0.0](abstract/AbstractSeismicPrecision.1.0.0.md) &mdash; _A structure describing the numeric precision of a seismic dataset._
* [AbstractSpatialLocation.1.1.0](abstract/AbstractSpatialLocation.1.1.0.md) &mdash; _A geographic object which can be described by a set of points._
* [AbstractSpatialReference.1.0.0](abstract/AbstractSpatialReference.1.0.0.md) &mdash; _A schema fragment providing a spatial reference context, i.e. relationship(s) to CoordinateReferenceSystem instances and persistable reference strings (self-contained, engine consumable CRS definitions)._
* [AbstractStorageLocation.1.0.0](abstract/AbstractStorageLocation.1.0.0.md) &mdash; _A record about the storage location of an item, e.g. a rock or fluid sample, seismic tape, where (facility), by whom (organisation), when (dates) and how (description)._
* [AbstractSystemProperties.1.0.0](abstract/AbstractSystemProperties.1.0.0.md) &mdash; _System properties to be injected at root level by the OsduSchemaComposer script._
* [AbstractTechnicalAssurance.1.2.0](abstract/AbstractTechnicalAssurance.1.2.0.md) &mdash; _Describes a record's overall suitability for general business consumption based on level of trust._
* [AbstractUnstructuredColumnLayerGridPatch.1.0.0](abstract/AbstractUnstructuredColumnLayerGridPatch.1.0.0.md) &mdash; _Definition of a collection of polyhedra which are only organized by column. Only an abstract group type in order to be reused in GPGrid._
* [AbstractUnstructuredGridPatch.1.0.0](abstract/AbstractUnstructuredGridPatch.1.0.0.md) &mdash; _Definition of a collection of polyhedra which are not organized in any dimension. Only an abstract group type in order to be reused in GPGrid._
* [AbstractVectorHeaderMapping.1.1.0](abstract/AbstractVectorHeaderMapping.1.1.0.md) &mdash; _Array of objects which define the meaning and format of a tabular structure used in a binary file as a header.  The initial use case is the trace headers of a SEG-Y file.  Note that some of this information may be repeated in the SEG-Y EBCDIC header._
* [AbstractWellboreDrillingReason.1.1.0](abstract/AbstractWellboreDrillingReason.1.1.0.md) &mdash; _Purpose for drilling a wellbore, which often is an indication of the level of risk._
* [AbstractWorkProductComponent.1.1.0](abstract/AbstractWorkProductComponent.1.1.0.md) &mdash; _Generic reference object containing the universal properties of a Work Product Component for inclusion in data type specific Work Product Component objects_
* [AbstractWPCActivity.1.2.1](abstract/AbstractWPCActivity.1.2.1.md) &mdash; _The activity abstraction included by work-product-component group-type entities, which want to expose generic 'Activity' behaviour._
* [AbstractWPCGroupType.1.2.0](abstract/AbstractWPCGroupType.1.2.0.md) &mdash; _Generic reference object containing the universal group-type properties of a Work Product Component for inclusion in data type specific Work Product Component objects_

---

[Back to TOC](#TOC)

## "content" Group-Type Schemas

Total number of schemas in this group-type: 2

&rarr; [Usage Guide documentation for group type `content`, Chapter 2.6.4 Content](../Guides/Chapters/02-GroupType.md#264-content)

* [SeismicHistogram.1.0.0](content/SeismicHistogram.1.0.0.md) &mdash; _A content record related to a SeismicTraceData or SeismicFieldTraceData record containing a statistical summary and one or more histograms._
* [SeismicTraceNavigation.1.0.0](content/SeismicTraceNavigation.1.0.0.md) &mdash; _The OSDU standard content schema for seismic trace navigation, typically for post-stack seismic 2D lines._

---

[Back to TOC](#TOC)

## "data-collection" Schemas

Total number of schemas in this group-type: 1
* [DataCollection.1.0.0](data-collection/DataCollection.1.0.0.md) &mdash; _Transient collection of object references used e.g. to exchange context between running applications. DataCollection is not intended to be persisted._

---

[Back to TOC](#TOC)

## "dataset" Group-Type Schemas

Total number of schemas in this group-type: 26

&rarr; [Usage Guide documentation for group type `dataset`, Chapter 2.3 Dataset](../Guides/Chapters/02-GroupType.md#23-dataset)

* [ConnectedSource.Generic.1.0.0](dataset/ConnectedSource.Generic.1.0.0.md) &mdash; _The dataset linked to a connected source._
* [ETPDataspace.1.0.0](dataset/ETPDataspace.1.0.0.md) &mdash; _Describes the location and attributes of a Dataspace accessible through ETP (Energistics Transfer Protocol) APIs, for ETP 1.2 and above_
* [File.CompressedVectorHeaders.1.0.0](dataset/File.CompressedVectorHeaders.1.0.0.md) &mdash; _A File type carrying compression and vector header mapping information._
* [File.EML.1.0.0](dataset/File.EML.1.0.0.md) &mdash; _An EML file is the XML expression of an EML Entity : EnergyML Common Technical Architecture (CTA) Entity like Activity Template, Activity, Graphical Attributes (Energistics industry-specific standard)._
* [File.Generic.1.0.0](dataset/File.Generic.1.0.0.md) &mdash; _The Generic File template._
* [File.GeoJSON.1.0.0](dataset/File.GeoJSON.1.0.0.md) &mdash; _GeoJSON is an open standard format designed for representing simple geographical features, optionally along with their non-spatial attributes. It is based on the JSON format; the schema is available via https://geojson.org/schema/FeatureCollection.json. The features include points, line strings, polygons, and multi-part collections of these types. Coordinates are exclusively expressed in EPSG::4326._
* [File.HDF5.1.0.0](dataset/File.HDF5.1.0.0.md) &mdash; _The Hierarchical Data Format version 5 (HDF5), is an open source file format that supports large, complex, heterogeneous data. HDF5 uses a "file directory" like structure that allows you to organize data within the file in many different structured ways, as you might do with files on your computer. The HDF5 format also allows for embedding of metadata making it self-describing. If this File.HDF5 file is part of an EPC+HDF5 combo, this dataset should **not** be used but the FileCollection.EPC must be used instead._
* [File.Image.JPEG.1.0.0](dataset/File.Image.JPEG.1.0.0.md) &mdash; _An image file in JPEG format, https://en.wikipedia.org/wiki/JPEG._
* [File.Image.PNG.1.0.0](dataset/File.Image.PNG.1.0.0.md) &mdash; _An image file in Portable Network Graphics (PNG) format, https://en.wikipedia.org/wiki/Portable_Network_Graphics._
* [File.Image.TIFF.1.0.0](dataset/File.Image.TIFF.1.0.0.md) &mdash; _An image file in Tagged Image File Format (TIFF), https://en.wikipedia.org/wiki/TIFF._
* [File.Image.WorldFile.1.0.0](dataset/File.Image.WorldFile.1.0.0.md) &mdash; _A file accompanying a File.Image.JPEG, File.Image.PNG or File.Image.TIFF containing the original pixel to 'world' coordinate transformation instructions. Typical file extensions are .jgw, .j2w, .pgw, .tfw, depending on the image type in context._
* [File.OGC.GeoTIFF.1.0.0](dataset/File.OGC.GeoTIFF.1.0.0.md) &mdash; _File.OGC.GeoTIFF represents a standard, tagged image file format defined by the Open Geospatial Consortium. The geospatial metadata are included or 'inlined' in the file. The geospatial information includes map projection, coordinate systems, ellipsoids, datums, and everything else necessary to establish the exact spatial reference for the file._
* [File.PRODML.1.0.0](dataset/File.PRODML.1.0.0.md) &mdash; _A PRODML file is the expression of a PRODML Entity (Energistics industry-specific standard). PRODML is a set of standards for optimizing producing oil and gas wells, with a focus on data from the reservoir-wellbore boundary to the custody transfer point. PRODML files follow xml conventions._
* [File.SeismicHistogram.1.0.0](dataset/File.SeismicHistogram.1.0.0.md) &mdash; _Typically an artefact of a SeismicTraceData or SeismicFieldTraceData record containing a statistical summary and one or more histograms._
* [File.SeismicLineGeometry.1.0.0](dataset/File.SeismicLineGeometry.1.0.0.md) &mdash; _A dedicated dataset type referring to seismic 2D line geometry. The associated file format is content--TraceNavigation._
* [File.WITSML.1.0.0](dataset/File.WITSML.1.0.0.md) &mdash; _Schema describing a WITSML file resource._
* [FileCollection.Bluware.OpenVDS.1.1.0](dataset/FileCollection.Bluware.OpenVDS.1.1.0.md) &mdash; _The dataset representation for optimized seismic access using the OpenVDS (Open Volume Data Store) framework._
* [FileCollection.EPC.1.0.0](dataset/FileCollection.EPC.1.0.0.md) &mdash; _Energistics Packaging Convention  (EPC) supports complex, multi-file datasets. This file collection allows to keep the EPC file with its external parts (in most cases a single HDF5 file) all together._
* [FileCollection.Esri.Shape.1.0.0](dataset/FileCollection.Esri.Shape.1.0.0.md) &mdash; _A dataset representing a shapefile format, i.e. a collection of files with specific extensions. A shapefile is a geospatial vector data format for geographic information system (GIS) software. It is developed and regulated by Esri as a mostly open specification for data interoperability among Esri and other GIS software products. The shapefile format can spatially describe vector features: points, lines, and polygons, representing, for example, water wells, rivers, and lakes. Each item usually has attributes that describe it, such as name or properties. The role of the files in the collection is identified by the standard file extension, e.g. '.dbf', '.shp', '.shx', etc._
* [FileCollection.Generic.1.0.0](dataset/FileCollection.Generic.1.0.0.md) &mdash; _The generic file collection template._
* [FileCollection.SEGA.1.0.0](dataset/FileCollection.SEGA.1.0.0.md) &mdash; _A representation for a SEG Format A dataset represented as a set of files or tape reels containing seismic field trace recordings or processed traces. The format description is provided by the 1967 paper  https://seg.org/Portals/0/SEG/News%20and%20Resources/Technical%20Standards/seg_a_b_ex.pdf._
* [FileCollection.SEGB.1.0.0](dataset/FileCollection.SEGB.1.0.0.md) &mdash; _A representation for a SEG Format B dataset represented as a set of files or tape reels containing seismic field trace recordings or processed traces. The format description is provided by the 1967 paper  https://seg.org/Portals/0/SEG/News%20and%20Resources/Technical%20Standards/seg_a_b_ex.pdf._
* [FileCollection.SEGD.1.1.0](dataset/FileCollection.SEGD.1.1.0.md) &mdash; _A generic representation for  SEGD dataset represented as set of files, e.g. representing original tape reels._
* [FileCollection.SEGY.1.2.0](dataset/FileCollection.SEGY.1.2.0.md) &mdash; _A generic representation for  SEGY dataset represented as set of files, e.g. representing original tape reels._
* [FileCollection.Slb.OpenZGY.1.1.0](dataset/FileCollection.Slb.OpenZGY.1.1.0.md) &mdash; _The dataset representation for optimized seismic access to the OpenZGY framework developed by Schlumberger, storing seismic 3D data for seismic interpretation._
* [PhysicalMedia.1.0.0](dataset/PhysicalMedia.1.0.0.md) &mdash; _A dataset record representing physical (non-digital) media, for example tape reels, tape cassettes, paper hard copies, prints, which are located in some warehouse represented by a StorageFacility._

---

[Back to TOC](#TOC)

## "manifest" Schemas

Total number of schemas in this group-type: 6
* [GenericDataset.1.0.0](manifest/GenericDataset.1.0.0.md) &mdash; _An auto-generated placeholder schema representing dataset group-type records in data loading/ingestion/creation manifests. Do not use this kind for actual records._
* [GenericMasterData.1.0.0](manifest/GenericMasterData.1.0.0.md) &mdash; _An auto-generated placeholder schema representing master-data group-type records in data loading/ingestion/creation manifests. Do not use this kind for actual records._
* [GenericReferenceData.1.0.0](manifest/GenericReferenceData.1.0.0.md) &mdash; _An auto-generated placeholder schema representing reference-data group-type records in data loading/ingestion/creation manifests. Do not use this kind for actual records._
* [GenericWorkProduct.1.0.0](manifest/GenericWorkProduct.1.0.0.md) &mdash; _An auto-generated placeholder schema representing work-product group-type records in data loading/ingestion/creation manifests. Do not use this kind for actual records._
* [GenericWorkProductComponent.1.0.0](manifest/GenericWorkProductComponent.1.0.0.md) &mdash; _An auto-generated placeholder schema representing work-product-component group-type records in data loading/ingestion/creation manifests. Do not use this kind for actual records._
* [Manifest.1.0.0](manifest/Manifest.1.0.0.md) &mdash; _Load manifest applicable for all types defined as 'kind', i.e. registered as schemas with the Schema Service. It supports loading of individual 'records' of any group-type or combinations. The load sequence follows a well-defined sequence. The 'ReferenceData' array is processed first (if populated). The 'MasterData' array is processed second (if populated) second. The 'Data' structure is processed last (if populated). Inside the 'Data' property the 'Datasets' array is processed first, followed by the 'WorkProductComponents' array, the 'WorkProduct' is processed last. Any arrays are ordered. should there be interdependencies, the dependent items must be placed behind their relationship targets, e.g. a master-data Well record must placed in the 'MasterData' array before its Wellbores._

---

[Back to TOC](#TOC)

## "master-data" Group-Type Schemas

Total number of schemas in this group-type: 52

&rarr; [Usage Guide documentation for group type `master-data`, Chapter 2.1 Master Data](../Guides/Chapters/02-GroupType.md#21-master-data)

* [ActivityPlan.1.2.0](master-data/ActivityPlan.1.2.0.md) &mdash; _Information about a series of well-planning activities._
* [ActivityTemplate.1.1.0](master-data/ActivityTemplate.1.1.0.md) &mdash; _Description of one type of activity, e.g., a work-step in a workflow._
* [ActivityTemplateArc.1.1.0](master-data/ActivityTemplateArc.1.1.0.md) &mdash; _An 'arc' establishing a link between ActivityTemplate output and input parameters._
* [Agreement.1.1.0](master-data/Agreement.1.1.0.md) &mdash; _A contract or other covenant between Company and counterparties which is relevant to the data universe because it includes terms governing use of data._
* [Basin.1.2.0](master-data/Basin.1.2.0.md) &mdash; _A natural geographic area covering a single depositional system._
* [BHARun.1.1.0](master-data/BHARun.1.1.0.md) &mdash; _A single bottom hole assembly run. This represents the period beginning when the BHA enters the hole until it leaves the hole._
* [BoundaryFeature.1.1.0](master-data/BoundaryFeature.1.1.0.md) &mdash; _An interface between two geological objects, such as horizons and faults. It is a surface object._
* [CasingDesign.1.1.0](master-data/CasingDesign.1.1.0.md) &mdash; _The design of the Casing in a wellbore_
* [ConnectedSourceDataJob.1.4.0](master-data/ConnectedSourceDataJob.1.4.0.md) &mdash; _Scheduling, data fetch, and ingestion configuration for automated jobs against a registered connected data source._
* [ConnectedSourceRegistryEntry.1.3.0](master-data/ConnectedSourceRegistryEntry.1.3.0.md) &mdash; _System-level object containing business and technical metadata for an external OSDU-compliant data source, used for registration of that source within the OSDU external data framework._
* [Coring.1.1.0](master-data/Coring.1.1.0.md) &mdash; _The activity of acquiring a core from within a wellbore. The two predominant types are by drilling, or by sidewall. In drilling a cylindrical sample of rock is collected using a core bit in conjunction with a core barrel and core catcher. Sidewall cores are taken from the side of the borehole, usually by a wireline tool. Sidewall cores may be taken using percussion or mechanical drilling._
* [EvaluationPlan.1.1.0](master-data/EvaluationPlan.1.1.0.md) &mdash; _A planned evaluation on a drilling operation_
* [Field.1.1.0](master-data/Field.1.1.0.md) &mdash; _A mineral deposit that has been exploited for commercial purposes._
* [FluidsProgram.1.1.0](master-data/FluidsProgram.1.1.0.md) &mdash; _The planned or actual drilling fluid program per hole section or depth interval._
* [FluidsReport.1.2.0](master-data/FluidsReport.1.2.0.md) &mdash; _Used to capture an analysis of the drilling mud, completion fluid or other fluids pumped during well construction. Printed snapshots, e.g. PDF files, are captured as work-product-component--Document, which relate via data.LineageAssertions._
* [GeometricTargetSet.1.1.0](master-data/GeometricTargetSet.1.1.0.md) &mdash; _Targets (in the geometrical point of view) for a drilling plan_
* [GeoPoliticalEntity.1.1.0](master-data/GeoPoliticalEntity.1.1.0.md) &mdash; _A named geographical area which is defined and administered by an official entity._
* [GravityMagneticAcquisitionSurvey.1.0.0](master-data/GravityMagneticAcquisitionSurvey.1.0.0.md) &mdash; _A gravity and magnetics acquisition survey is a type of a geophysical survey acquisition and a business project that deploys resources to the field to record (passive) gravity and or magnetic geophysical measurement data.Several types of gravity and magnetic data can be acquired simultaneously from the same survey, and different acquisition platforms can be used to acquire the data, for example, land, air, marine, satellite and borehole.It may be referred to as a field survey, acquisition survey, or field program._
* [HoleSection.1.3.0](master-data/HoleSection.1.3.0.md) &mdash; _A section of a wellbore drilled with a constant bit and/or under-reamer diameter_
* [IsolatedInterval.1.2.0](master-data/IsolatedInterval.1.2.0.md) &mdash; _A hydraulic/pressure isolated interval in one or more Wellbores that functions to produce or inject fluids. The isolated interval must be capable of isolating a fluid flow for continuous measurement._
* [ModelFeature.1.1.0](master-data/ModelFeature.1.1.0.md) &mdash; _A ModelFeature is an explicit description of the relationships between geologic features such as rock volume features (e.g. stratigraphic units, geobodies, phase unit) and boundary features (e.g., genetic, tectonic, and fluid boundaries)._
* [OperationsReport.1.4.0](master-data/OperationsReport.1.4.0.md) &mdash; _A standard report of all drilling, completion or well work events conducted on a well during a given period, usually a 24-hour day, not necessarily aligned with the local time zone. Printed snapshots, e.g. PDF files, are captured as work-product-component--Document, which relate via data.LineageAssertions._
* [Organisation.1.2.0](master-data/Organisation.1.2.0.md) &mdash; _A legal or administrative body, institution, or company, or any of its divisions._
* [PerforationInterval.1.1.0](master-data/PerforationInterval.1.1.0.md) &mdash; _A Perforation Interval is associated to a Perforation Job. An interval is the Top & Base depth range that a specific Perforating Gun suite was fired in unison to produce Openings. An interval should be created for each Gun suite fired. A interval should also be created for a specific Tubing Punch firing also._
* [PerforationJob.1.1.0](master-data/PerforationJob.1.1.0.md) &mdash; _A Perforation Job describes an activity performed on a well for the purpose of firing perforation guns or puncher inside Casing, Liner or Tubing to create a flow path between the reservoir outside the pipe and the production annulus within the pipe. A Squeeze job is a remedial effort performed to create a temporary flow path to allow cement to be pumped outside the casing to repair the annular seal. Perf Intervals result in the creation of equivalent Wellbore Openings where they are managed as part of the Completion. A Squeeze job would not result in creation of Wellbore Openings as these are temporary to better seal that interval._
* [PlannedCementJob.1.2.0](master-data/PlannedCementJob.1.2.0.md) &mdash; _A single cement job description for the purpose of planning._
* [Play.1.1.0](master-data/Play.1.1.0.md) &mdash; _A named area that likely contains a combination of certain geological factors making it prospective for mineral exploration. It is often considered to be a set of prospects with a common set of characteristics._
* [Prospect.1.1.0](master-data/Prospect.1.1.0.md) &mdash; _A named area or location, likely containing commercial deposits of a mineral, that is a candidate for extraction.  This normally means a candidate drilling location.._
* [ReferenceLevel.1.1.0](master-data/ReferenceLevel.1.1.0.md) &mdash; _A reference level or horizontal reference surface, which can be re-used by many other entities. The area of use is indicated by data.SpatialLocation - as a polygon or as a point if used in context of a Well or Wellbore._
* [Reservoir.1.0.0](master-data/Reservoir.1.0.0.md) &mdash; _A reservoir is a subsurface rock formation which 1) is a volume of porous and permeable rock and 2) contains an individual and separate natural accumulation of moveable fluids that are confined by impermeable rock formations. Fluids may be produced from a reservoir and injected into a reservoir for increased recovery, storage or disposal._
* [ReservoirSegment.1.0.0](master-data/ReservoirSegment.1.0.0.md) &mdash; _A reservoir segment is an earth volume within a reservoir (e.g., reservoir zone, reservoir pattern, subsidence bowl, drainage region of one or more wells, etc.). Each reservoir segment is a unique and spatially non-overlapping part of a reservoir.A comprehensive set of Segments can be built with a PersistedCollection._
* [Rig.1.2.0](master-data/Rig.1.2.0.md) &mdash; _Definition of a drilling rig._
* [RigUtilization.1.1.0](master-data/RigUtilization.1.1.0.md) &mdash; _The utilization of a rig during the drilling phase of a section_
* [Risk.1.2.0](master-data/Risk.1.2.0.md) &mdash; _The exposure to the possibility of loss, injury, or other adverse or unwelcome circumstance; a chance or situation involving such a possibility. For example, the possible loss, injury, or other adverse or unwelcome circumstance encountered during the run of a drilling program or a single drilling string run._
* [RockSample.1.1.0](master-data/RockSample.1.1.0.md) &mdash; _A rock sample retrieved from an outcrop or Well.  It can be core, sample cut from core, cutting, outcrop, slide etc._
* [RockVolumeFeature.1.1.0](master-data/RockVolumeFeature.1.1.0.md) &mdash; _A volume of rock that is identified based on some specific attribute, like its mineral content or other physical characteristic. It exists typically in the scope of a model._
* [Seismic2DInterpretationSet.1.2.0](master-data/Seismic2DInterpretationSet.1.2.0.md) &mdash; _A seismic 2D interpretation set is a collection of logical processed lines and associated trace datasets that represent an important and uniform set for interpretation.  It does not comprise all of the datasets with a common processing geometry, nor all of the lines/datasets from a processing project, nor all of the lines/datasets from an acquisition project, because some are not suitable for interpretation.  An interpretation survey may include 2D lines and datasets from more than one acquisition or processing project.  Consequently, it is not an acquisition survey nor a processing survey.  It is not an application project, which is a collection of all the various objects an application and user care about for some analysis (seismic, wells, etc.).  It inherits properties shared by project entities because it can serve to capture the archiving of a master or authorized project activity.  Interpretation objects (horizons) are hung from an interpretation project to give context and to derive spatial location based on the processing geometry of the associated 2D lines. Trace datasets and seismic horizons are associated through LineageAssertion, although a master collection of trace datasets and horizons are explicitly related through a child relationship property._
* [Seismic3DInterpretationSet.1.2.0](master-data/Seismic3DInterpretationSet.1.2.0.md) &mdash; _A seismic 3D interpretation survey is a collection of trace datasets with a common bin grid that are important for interpretation.  It does not comprise all of the datasets with a common bin grid, nor all of the datasets from a processing project, nor all of the datasets from an acquisition project, because some are not suitable for interpretation.  An interpretation survey may include datasets from more than one acquisition or processing project.  Consequently, it is not an acquisition survey nor a processing survey.  It is not an application project, which is a collection of all the various objects an application and user care about for some analysis (seismic, wells, etc.).  It inherits properties shared by project entities because it can serve to capture the archiving of a master or authorized project activity. Interpretation objects (horizons) are hung from an interpretation survey to give context and to derive spatial location based on the common bin grid.  Trace datasets and seismic horizons are associated through LineageAssertion, although a master collection of trace datasets and horizons are explicitly related through a child relationship property._
* [SeismicAcquisitionSurvey.1.4.0](master-data/SeismicAcquisitionSurvey.1.4.0.md) &mdash; _A seismic acquisition project is a type of business project that deploys resources to the field to record seismic data.  It may be referred to as a field survey, acquisition survey, or field program.  It is not the same as the geometry of the deployed equipment (nav), which is a work product component._
* [SeismicProcessingProject.1.3.0](master-data/SeismicProcessingProject.1.3.0.md) &mdash; _A seismic processing project is a type of business project which manages the creation of processed seismic work products. It is not the same as the geometry of the processed traces (binning or bin grid), which is a work product component, although it typically defines a single binning.  A processing project may merge data from multiple field surveys, so it is not required to be equated to a single field survey.  Original processing and re-processing activities generate separate and independent processing projects._
* [StorageFacility.1.2.0](master-data/StorageFacility.1.2.0.md) &mdash; _A generic storage facility for e.g., core and rock or fluid samples, seismic tapes, etc._
* [SurveyProgram.1.2.0](master-data/SurveyProgram.1.2.0.md) &mdash; _The plan for obtaining directional survey data by survey sections, acquired during a drilling campaign or later post-drilling work._
* [UserProfile.1.0.0](master-data/UserProfile.1.0.0.md) &mdash; _A user profile for an individual using the OSDU data platform. This profile represents one given instance of the user activation._
* [Well.1.3.0](master-data/Well.1.3.0.md) &mdash; _The origin of a set of wellbores._
* [WellActivity.1.2.0](master-data/WellActivity.1.2.0.md) &mdash; _A Well Activity is a operation performed on a well to accomplish a predetermined objective. This may be as short as a few hours in duration, or may last several days, weeks or even months. It will have one or more associated daily Operations Reports, and may have other associated data as well._
* [WellActivityProgram.1.1.0](master-data/WellActivityProgram.1.1.0.md) &mdash; _A complete description of an Activity Program for a unique or a set of Well(s) and/or Wellbore(s)_
* [WellBarrierElementTest.1.1.0](master-data/WellBarrierElementTest.1.1.0.md) &mdash; _Describes a complete sequence to test for the Well Integrity_
* [Wellbore.1.5.0](master-data/Wellbore.1.5.0.md) &mdash; _A hole in the ground extending from a point at the earth's surface to the maximum point of penetration._
* [WellboreArchitecture.1.1.0](master-data/WellboreArchitecture.1.1.0.md) &mdash; _Describes the physical structures for a borehole_
* [WellboreOpening.1.2.0](master-data/WellboreOpening.1.2.0.md) &mdash; _A measured depth range within a Wellbore that is constructed to put the Wellbore annulus in contact with one or more stratigraphic zones for the purpose of injection, production or service. WellboreOpening interval ranges are always stratigraphically aligned, regardless of type._
* [WellPlanningWell.1.1.0](master-data/WellPlanningWell.1.1.0.md) &mdash; _Information about a single well. A well is a unique surface location from which wellbores are drilled into the Earth for the purpose of either (1) finding or producing underground resources; or (2) providing services related to the production of underground resources._
* [WellPlanningWellbore.1.1.0](master-data/WellPlanningWellbore.1.1.0.md) &mdash; _A hole in the ground extending from a point at the earth's surface to the maximum point of penetration._

---

[Back to TOC](#TOC)

## "reference-data" Group-Type Schemas

Total number of schemas in this group-type: 349

&rarr; [Usage Guide documentation for group type `reference-data`, Chapter 2.2 Reference Data](../Guides/Chapters/02-GroupType.md#22-reference-data)

* [ActivityCode.1.0.1](reference-data/ActivityCode.1.0.1.md) &mdash; _A list of hierarchical Well Operations Reporting Codes. OSDU Data Definition delivered content is considered a default, which can be extended by operators. Extensions should avoid re-defining OSDU codes by applying namespace prefixes; populating the AttributionAuthority is also recommended._
* [ActivityLevel.1.0.0](reference-data/ActivityLevel.1.0.0.md) &mdash; _Proposed reference values: L1, L2, L3, L4, L5, L6_
* [ActivityOutcome.1.0.0](reference-data/ActivityOutcome.1.0.0.md) &mdash; _Possible outcomes from a drilling activity_
* [ActivityOutcomeDetail.1.0.0](reference-data/ActivityOutcomeDetail.1.0.0.md) &mdash; _Detailed outcomes from a drilling activity_
* [ActivityStatus.1.0.0](reference-data/ActivityStatus.1.0.0.md) &mdash; _Workflow status for the state of the Activity, e.g., Planned, InProgress, Completed and more. This is a OPEN value list. State transitions follow the activity's life cycle._
* [ActivityType.1.0.1](reference-data/ActivityType.1.0.1.md) &mdash; _~~DEPRECATED: please use TubularAssemblyActivityType instead. Used to describe the type of activity the data results - such as RunActivity, PullActivity,...~~_
* [ActualIndicatorType.1.0.0](reference-data/ActualIndicatorType.1.0.0.md) &mdash; _~~DEPRECATED: (not used anywhere) Object that describes the actual planning status of an object - such as Tubular Assembly - to indicate if it is planned, concrete, prototyped or any other relevant status.~~_
* [AdditiveRole.1.0.0](reference-data/AdditiveRole.1.0.0.md) &mdash; _The chief purpose or reason for adding a substance to a fluid used in a downhole operation._
* [AdditiveType.1.0.1](reference-data/AdditiveType.1.0.1.md) &mdash; _A liquid, solid or gaseous substance used to manipulate the function or properties of a fluid._
* [AgreementType.1.0.0](reference-data/AgreementType.1.0.0.md) &mdash; _A kind of document, record or other publication containing the terms of an agreed understanding, undertaking, contract or mutual consent between two or more parties._
* [AirborneClearanceMethod.1.0.0](reference-data/AirborneClearanceMethod.1.0.0.md) &mdash; _The airborne survey ground clearance method, for example, constant or drape._
* [AirborneInstrumentation.1.0.0](reference-data/AirborneInstrumentation.1.0.0.md) &mdash; _The instruments or equipment used to measure the specified flying height. This can be one or several different types of equipment, for example, laser scanner, GPS, radar altimeter._
* [AliasNameType.1.0.0](reference-data/AliasNameType.1.0.0.md) &mdash; _Used to describe the type of name aliases._
* [AliasNameTypeClass.1.0.0](reference-data/AliasNameTypeClass.1.0.0.md) &mdash; _Used to describe the type of alias name types. AliasNameTypeClass is intended to be used to categorize alias name types by their general purpose, with values like "Standard Identifier", "System Identifier", and "Moniker". Combined with the AliasNameType, and DefinitionOrganisation one can define a complete context for a particular identifier or name. For example, a standard identifier of type Regulatory ID, from API, is the US standards regulatory ID; a standard identifier of type company ID, from BigOil, is BigOil's Standard ID; System Identifiers would be particular to systems of record, or other systems, and Monikers, things like display names, plot labels, etc._
* [AnisotropyType.1.0.0](reference-data/AnisotropyType.1.0.0.md) &mdash; _Describes the anisotropy model assumed and solved for such as Isotropic, VTI, HTI, TTI, Orthorhombic._
* [AnnularFluidType.1.0.0](reference-data/AnnularFluidType.1.0.0.md) &mdash; _Type of fluid in wellbore at time of perforation job._
* [ArtefactRole.1.0.0](reference-data/ArtefactRole.1.0.0.md) &mdash; _A representation of some or all of an original product adapted to a purpose._
* [ArtificialLiftType.1.0.0](reference-data/ArtificialLiftType.1.0.0.md) &mdash; _Used to reflect the type of Artificial Lift the data went out - 'Surface Pump', 'Submersible Pump',..._
* [AzimuthReferenceType.1.0.0](reference-data/AzimuthReferenceType.1.0.0.md) &mdash; _The definition of north in a spatial reference survey. A reference table identifying valid north references used in surveying to define angular measurements_
* [BasinType.1.0.0](reference-data/BasinType.1.0.0.md) &mdash; _A geologic region where an accumulation of deposited sediments has depressed or is preserved within the crust._
* [BhaStatus.1.0.0](reference-data/BhaStatus.1.0.0.md) &mdash; _The status of the Bottom Hole Assembly. Proposed reference values: final, progress, plan, unknown_
* [BinGridDefinitionMethodType.1.0.0](reference-data/BinGridDefinitionMethodType.1.0.0.md) &mdash; _Mathematical model describing generation of nodes for a regular grid.  Either 4 corner points using perspective transformation or P6 for origin and direction using affine operation._
* [BiostratigraphicCountMethods.1.0.0](reference-data/BiostratigraphicCountMethods.1.0.0.md) &mdash; _Methodology used  for counting fossil occurrences._
* [BiostratigraphicDiscipline.1.0.0](reference-data/BiostratigraphicDiscipline.1.0.0.md) &mdash; _List of biostratigraphic disciplines which are defined by the fossil group analysed, e.g., palynology._
* [BiostratigraphicEventType.1.0.0](reference-data/BiostratigraphicEventType.1.0.0.md) &mdash; _Definitions of various types of biostratigraphic events, such as the first downhole occurrence of an event taxa._
* [Biozone.1.0.0](reference-data/Biozone.1.0.0.md) &mdash; _Biostratigraphically defined type of WellboreIntervalSet defined by marker bio-events. Reference list of published biozones with defined age per zone. Various biozone schemas can be assigned per region._
* [BitDullCode.1.0.0](reference-data/BitDullCode.1.0.0.md) &mdash; _The IADC bit dull codes_
* [BitReasonPulled.1.0.0](reference-data/BitReasonPulled.1.0.0.md) &mdash; _The IADC list of reasons why a bit might have been pulled_
* [BitType.1.0.1](reference-data/BitType.1.0.1.md) &mdash; _The general type of drilling bit used to create a wellbore interval._
* [BottomHolePressureType.1.0.0](reference-data/BottomHolePressureType.1.0.0.md) &mdash; _The Method used to calculate or measure bottomhole pressure during perforation job._
* [BoundaryRelationType.1.0.0](reference-data/BoundaryRelationType.1.0.0.md) &mdash; _Describes the boundary relation of a body with surrounding stratigraphic units: unconformable, conformable_
* [CalculationMethodType.1.0.0](reference-data/CalculationMethodType.1.0.0.md) &mdash; _The method to calculate a wellbore path from the discrete station measurements of a wellbore directional survey._
* [CatalogMapStateType.1.0.0](reference-data/CatalogMapStateType.1.0.0.md) &mdash; _A qualification of a mapping between catalog items. Mappings can be between 'identical' items, similar but not identical items or not supported._
* [CellShapeType.1.0.0](reference-data/CellShapeType.1.0.0.md) &mdash; _An enumeration of cell shape types based on the RESQML model, i.e. tetrahedral, pyramidal, prism, hexahedral, polyhedral._
* [CementConstantGasMethod.1.0.0](reference-data/CementConstantGasMethod.1.0.0.md) &mdash; _Constant gas ratio method for measuring average density._
* [CementEvalLogType.1.0.0](reference-data/CementEvalLogType.1.0.0.md) &mdash; _The type of Cement evaluation logging tool._
* [CementExcessVolCalcMethod.1.0.0](reference-data/CementExcessVolCalcMethod.1.0.0.md) &mdash; _The method used to derive the planned excess volume of Cement slurry pumped. The method is not limited to measurements or software simulations._
* [CementFluidProductName.1.0.0](reference-data/CementFluidProductName.1.0.0.md) &mdash; _The vendor product name of the Cementing Fluid._
* [CementFluidType.1.0.0](reference-data/CementFluidType.1.0.0.md) &mdash; _High-level type definition of the main fluid types used during a Cement job (includes circulation pre- and post-pumping of Cement slurry)._
* [CementGasFoamType.1.0.0](reference-data/CementGasFoamType.1.0.0.md) &mdash; _Type of Gas foam Cement (for foam Cementing jobs)._
* [CementJobQuality.1.0.0](reference-data/CementJobQuality.1.0.0.md) &mdash; _Cement Job Quality Assessment - A post-job assessment of the quality of the cement job (open assessment method)._
* [CementJobType.1.0.0](reference-data/CementJobType.1.0.0.md) &mdash; _A single cement job. Possible Values: Primary, Plug, Squeeze, Unknown_
* [CementMassUnitType.1.0.0](reference-data/CementMassUnitType.1.0.0.md) &mdash; _Cement Mass unit type to be defined to give necessary context to other volume and mass calculations._
* [CementMixFluidType.1.0.0](reference-data/CementMixFluidType.1.0.0.md) &mdash; _High-level definition of the Cement slurry mixing fluid type._
* [CementMudType.1.0.0](reference-data/CementMudType.1.0.0.md) &mdash; _Sub-level type definition of one (of potentially several) mud systems used during the cement job._
* [CementPlacementMethod.1.0.0](reference-data/CementPlacementMethod.1.0.0.md) &mdash; _Further details on the Cement plug placement methods (pump and pull, or balanced)  or chosen circulation path (reverse or forward)._
* [CementPlugBaseSupportType.1.0.0](reference-data/CementPlugBaseSupportType.1.0.0.md) &mdash; _The technology used to support the base of the Plug slurry._
* [CementPlugStatusType.1.0.0](reference-data/CementPlugStatusType.1.0.0.md) &mdash; _A status attribute of the Cement plug (whether it is installed in place or has since changed status, including drill out, dressed, etc.)._
* [CementPlugType.1.0.0](reference-data/CementPlugType.1.0.0.md) &mdash; _The type of stage Cement if of type 'plug'. Closely tied with the Cement plug objective._
* [CementPumpEquipmentType.1.0.0](reference-data/CementPumpEquipmentType.1.0.0.md) &mdash; _Equipment pumping the fluid (whether stationary or mobile)._
* [CementPumpThroughEquipmentType.1.0.0](reference-data/CementPumpThroughEquipmentType.1.0.0.md) &mdash; _Main surface pump-through equipment (also referred to as 'line-up')._
* [CementShoeTestType.1.0.0](reference-data/CementShoeTestType.1.0.0.md) &mdash; _Type of (pressure) test to determine the strength of the Cement surrounding the shoe (after drill-out)._
* [CementSlurryClass.1.0.0](reference-data/CementSlurryClass.1.0.0.md) &mdash; _Cement slurry classes from Class A-H and unique blends like Diacell, Microsphere Blend._
* [CementSlurryMixMethod.1.0.0](reference-data/CementSlurryMixMethod.1.0.0.md) &mdash; _The method used to mix the Cement Slurry._
* [CementSlurryType.1.0.0](reference-data/CementSlurryType.1.0.0.md) &mdash; _High-level definition of the slurry type, which often relates to the objective of the Cement slurry._
* [CementSqueezeMethod.1.0.0](reference-data/CementSqueezeMethod.1.0.0.md) &mdash; _Method used to achieve squeeze._
* [CementSqueezeObjective.1.0.0](reference-data/CementSqueezeObjective.1.0.0.md) &mdash; _Cement Squeeze Objective - Defines the objective of the Cement Squeeze job._
* [CementSqueezeType.1.0.0](reference-data/CementSqueezeType.1.0.0.md) &mdash; _The method used to perform the Cement squeeze._
* [CementStageType.1.0.0](reference-data/CementStageType.1.0.0.md) &mdash; _Defines the Cement job stage(s). Allows combination of several stages for one Cement Job. Most conventional jobs constitute one stage._
* [CementTOCLocateMethod.1.0.0](reference-data/CementTOCLocateMethod.1.0.0.md) &mdash; _Method of determining/measuring or estimating/calculating the Top Of Cement (TOC). TOC is the top of the Cement column._
* [CementToolType.1.0.0](reference-data/CementToolType.1.0.0.md) &mdash; _Tool type used during Cementing._
* [ChronoStratigraphicScheme.1.0.0](reference-data/ChronoStratigraphicScheme.1.0.0.md) &mdash; _ChronoStratigraphicScheme defines a scheme, which groups ChronoStratigraphy records into a consistent set. The schemes are associated to well-known publications._
* [ChronoStratigraphy.1.1.0](reference-data/ChronoStratigraphy.1.1.0.md) &mdash; _The reference value type for Chronostratigraphic classification. The purpose of chronostratigraphic classification is to organize systematically the rocks forming the Earth's crust into named units (chronostratigraphic units) that represent intervals of geologic time (geochronologic units) to serve as references in narratives about Earth history including the evolution of life. Records of this kind represent chronostratigraphic units, i.e., bodies of rocks that include all rocks representative of a specific interval of geologic time, and only this time span. Chronostratigraphic units are bounded by isochronous horizons which mark specific moments of geological time. The rank (via data.ChronostratigraphicHierarchy) and relative magnitude of the units in the chronostratigraphic hierarchy are a function of the durations they represent._
* [CollectionPurpose.1.0.0](reference-data/CollectionPurpose.1.0.0.md) &mdash; _A governed purpose code for collections, e.g. 'Flow simulation output properties', 'Study', or similar._
* [ColumnBasedTableType.1.0.0](reference-data/ColumnBasedTableType.1.0.0.md) &mdash; _ColumnBasedTableType holds the values for the various possible and non exhaustive column based table types._
* [ColumnShapeType.1.0.0](reference-data/ColumnShapeType.1.0.0.md) &mdash; _An enumeration for column shape types based on RESQML, i.e. triangular, quadrilateral, polygonal._
* [CompressionMethodType.1.0.0](reference-data/CompressionMethodType.1.0.0.md) &mdash; _A scheme for packing data into a smaller digital space._
* [ContactRoleType.1.0.0](reference-data/ContactRoleType.1.0.0.md) &mdash; _Role of the contact within the associated organisation, such as Account owner, Sales Representative, Technical Support, Project Manager, Party Chief, Client Representative, Senior Observer._
* [ContractorType.1.0.0](reference-data/ContractorType.1.0.0.md) &mdash; _The role of a contractor providing services, such as Recording, Line Clearing, Positioning, Data Processing._
* [ConventionalCoreType.1.0.1](reference-data/ConventionalCoreType.1.0.1.md) &mdash; _An interval of rock core extracted from the bottom of a wellbore._
* [ConveyanceMethod.1.0.0](reference-data/ConveyanceMethod.1.0.0.md) &mdash; _The conveyance method captures the method used to acquire and convey the log information._
* [CoordinateReferenceSystem.1.1.0](reference-data/CoordinateReferenceSystem.1.1.0.md) &mdash; _Used to describe any kind of coordinate reference system. The type is identified by CoordinateReferenceSystemType (used by the system) and Kind facing the end-user. The Code is according to OSDU standard a string, the EPSG standard number is available via the CodeAsNumber property. Description carries EPSG's Remark. AttributionAuthority carries EPSG's DataSource. AliasNames carry the EPSG Alias contents._
* [CoordinateTransformation.1.1.0](reference-data/CoordinateTransformation.1.1.0.md) &mdash; _Used to describe a coordinate operation between two geodetic CRSs. The type is identified by CoordinateTransformationType (used by the system) and Kind facing the end-user. The Code is according to OSDU standard a string, the EPSG standard number is available via the CodeAsNumber property. Description carries EPSG's Remark. AttributionAuthority carries EPSG's DataSource. AliasNames carry the EPSG Alias contents._
* [CorePreservationType.1.0.1](reference-data/CorePreservationType.1.0.1.md) &mdash; _The technique to preserve or stabilize the core sample on removal from the core barrel or at the time of sample extraction._
* [Currency.1.0.0](reference-data/Currency.1.0.0.md) &mdash; _Used to describe the type of currencies._
* [CurveIndexDimensionType.1.0.0](reference-data/CurveIndexDimensionType.1.0.0.md) &mdash; _~~DEPRECATED: (not used anywhere) Describes the physical dimension a curve index is defined from - can be Depth, Time, Counter,...~~_
* [CurveSampleType.1.0.0](reference-data/CurveSampleType.1.0.0.md) &mdash; _The value type of well log curve samples, e.g. Float, double, string._
* [DataGovernanceRoleType.1.0.0](reference-data/DataGovernanceRoleType.1.0.0.md) &mdash; _The data governance role a persona in data management can play as defined by the data governance processes._
* [DataQualityRule.1.0.0](reference-data/DataQualityRule.1.0.0.md) &mdash; _A reference value describing a data quality rule._
* [DataQualityRuleSet.1.0.0](reference-data/DataQualityRuleSet.1.0.0.md) &mdash; _A set of data quality rules to assess a specific aspect in the trustworthiness of data. It can_
* [DataQualityRuleStatus.1.0.0](reference-data/DataQualityRuleStatus.1.0.0.md) &mdash; _The status of a DataQualityRule in assessments controlling whether or not the rule is evaluated or under development._
* [DataRuleDimensionType.1.0.0](reference-data/DataRuleDimensionType.1.0.0.md) &mdash; _A set of data quality rules to assess a specific aspect in the trustworthiness of data._
* [DataRulePurposeType.1.0.0](reference-data/DataRulePurposeType.1.0.0.md) &mdash; _Reference value used by QualityDataRule to indicate the purpose and expected reaction on pass or failure._
* [DepositionGeometryType.1.0.0](reference-data/DepositionGeometryType.1.0.0.md) &mdash; _The Deposition Geometry classification (corresponding to Energistics RESQML DepositionMode). Examples are parallel to top, parallel to bottom, etc._
* [DimensionType.1.0.0](reference-data/DimensionType.1.0.0.md) &mdash; _Geometry along which a velocity model is defined, such as line (could be checkshot), surface, volume, time series (for 4D/time lapse). Ex. 1D, 2D, 3D, 1D_TL, 2D_TL, and 3D_TL._
* [DiscoverabilityBySearch.1.0.0](reference-data/DiscoverabilityBySearch.1.0.0.md) &mdash; _The enumeration of different levels of query discoverability from simple queries, flattened array queries, nested array queries or no discoverability at all (no-indexed arrays of objects)._
* [DiscretisationSchemeType.1.0.0](reference-data/DiscretisationSchemeType.1.0.0.md) &mdash; _Describes geometrically where in a discretised cell representation of a velocity number field the value applies, such as vertex, cell center, average across cell._
* [DocumentType.1.0.0](reference-data/DocumentType.1.0.0.md) &mdash; _A piece of printed or electronic material containing communication or evidence that is intended for persistent or permanent record._
* [DomainType.1.0.0](reference-data/DomainType.1.0.0.md) &mdash; _The vertical domain type of models, interpretations and representations._
* [DrillingActivityClassType.1.0.0](reference-data/DrillingActivityClassType.1.0.0.md) &mdash; _The type of drilling activity classes_
* [DrillingReasonType.1.0.0](reference-data/DrillingReasonType.1.0.0.md) &mdash; _Used to describe the type of drilling reasons._
* [EncodingFormatType.1.0.0](reference-data/EncodingFormatType.1.0.0.md) &mdash; _Used to describe the type of encoding formats._
* [ExistenceKind.1.0.0](reference-data/ExistenceKind.1.0.0.md) &mdash; _ExistenceKind describes at which stage the instance is in the cradle-to-grave span of its existence. Typical values are: "Proposed", "Planned", "Active", "Inactive", "Marked for Disposal"._
* [ExternalCatalogNamespace.1.0.0](reference-data/ExternalCatalogNamespace.1.0.0.md) &mdash; _A namespace for a group of catalog records. This is used in conjunction with external catalogs to group records of a particular kind belonging together to achieve unique code and name look-ups._
* [ExternalReferenceValueMapping.1.0.0](reference-data/ExternalReferenceValueMapping.1.0.0.md) &mdash; _This entity is used to provide a mapping of external reference values to the current platform instance reference values. The scope can be global or specific to an external entity type. It can provide simple mappings or complex mappings, which maps the source value to multiple property values — well status and classification is an example for such complex mappings._
* [ExternalUnitOfMeasure.1.0.0](reference-data/ExternalUnitOfMeasure.1.0.0.md) &mdash; _A unit of measure description belonging to an external system, which is intended to be mapped or related to a platform-standard UnitOfMeasure record. Mappings can be exact or not. This is expressed by he MapStatus. MapStatus:identical means that the external unit reference can be swapped out by the platform standard reference. MapStatus:corrected indicates same concept but differences in the conversion parameters. Data must be treated or re-labeled; the decision can only be taken on a case by case basis. Finally  MapStatus:unsupported means that there is no equivalent platform standard reference. An ExternalUnitOfMeasure record can be seen as an 'alias' for the UnitOfMeasureID it refers to. Adding NameAliases to UnitOfMeasure is, however, not recommended because local overrides may be lost when new OSDU updates are shipped._
* [ExternalUnitQuantity.1.0.0](reference-data/ExternalUnitQuantity.1.0.0.md) &mdash; _An external unit quantity definition to map to a platform standard UnitQuantity record. An ExternalUnitQuantity record can be seen as an 'alias' for the UnitQuantityID it refers to. Adding NameAliases to UnitQuantity is, however, not recommended because local overrides may be lost when new OSDU updates are shipped._
* [FacetRole.1.0.0](reference-data/FacetRole.1.0.0.md) &mdash; _The role of a facet, e.g. maximum threshold, cumulative, surface condition, reservoir condition, oil, water, gas, condensate._
* [FacetType.1.0.0](reference-data/FacetType.1.0.0.md) &mdash; _Enumerations of the type of qualifier that applies to a property type to provide additional context about the nature of the property. For example, may include conditions, direction, qualifiers, or statistics. Facets are used in RESQML to provide qualifiers to existing property types, which minimizes the need to create specialized property types._
* [FacilityEventType.1.0.0](reference-data/FacilityEventType.1.0.0.md) &mdash; _Used to describe the type of facility events._
* [FacilityStateType.1.0.0](reference-data/FacilityStateType.1.0.0.md) &mdash; _Life Cycle [Facility State Type] is a set of major phases that are significant to regulators and/or business stakeholders. Life Cycle may apply to a well or its components [or other facility]._
* [FacilityType.1.0.0](reference-data/FacilityType.1.0.0.md) &mdash; _Used to identify and describe the type of facility. A facility is a grouping of equipment that is located within a specific geographic boundary or site and that is used in the context of energy-related activities such as exploration, extraction, generation, storage, processing, disposal, supply, or transfer. Clarifications: (1) A facility may be surface or subsurface located. (2) Usually facility equipment is commonly owned or operated. (3) Industry definitions may vary and differ from this one._
* [FaultThrowType.1.0.0](reference-data/FaultThrowType.1.0.0.md) &mdash; _Classification of the fault throw type, e.g. reverse, normal etc._
* [FeatureType.1.0.0](reference-data/FeatureType.1.0.0.md) &mdash; _Used to describe the type of features._
* [FluidAdditiveConcentrationType.1.0.0](reference-data/FluidAdditiveConcentrationType.1.0.0.md) &mdash; _Fluid Additive Concentration Type - Percentage concentration of additive in fluid and basis for that percentage representation._
* [FluidAdditiveConcUnitOfMeasure.1.0.0](reference-data/FluidAdditiveConcUnitOfMeasure.1.0.0.md) &mdash; _Fluid Additive Concentration Unit of Measure - Unit of measurement for the selected Additive concentration._
* [FluidAdditiveFormulationType.1.0.0](reference-data/FluidAdditiveFormulationType.1.0.0.md) &mdash; _Fluid Additive Formulation Type - Whether wet or dry._
* [FluidAdditiveName.1.0.0](reference-data/FluidAdditiveName.1.0.0.md) &mdash; _Any additive added to any fluid defined as part of the cement job._
* [FluidAdditiveUnitOfMeasure.1.0.0](reference-data/FluidAdditiveUnitOfMeasure.1.0.0.md) &mdash; _Fluid Additive Unit Of Measure - Definition of the additive unit of measure._
* [FluidContactType.1.0.0](reference-data/FluidContactType.1.0.0.md) &mdash; _Describes the kind of contact of this boundary._
* [FluidDensityMeasurementMethod.1.0.0](reference-data/FluidDensityMeasurementMethod.1.0.0.md) &mdash; _Fluid density measurement methods whether downhole or surface, automatic or manual._
* [FluidPhaseType.1.0.0](reference-data/FluidPhaseType.1.0.0.md) &mdash; _The fluid phase present in a geological unit's pore space. Examples: aquifer, gas cap, oil column, etc._
* [FluidPropertyFacetName.1.0.0](reference-data/FluidPropertyFacetName.1.0.0.md) &mdash; _Reference list of facet names, includes items such as such as  Minimum, Maximum  and Average_
* [FluidPropertyName.1.0.0](reference-data/FluidPropertyName.1.0.0.md) &mdash; _Fluid properties such as Ph, Pv, Yp, Oil/Water Ratio_
* [FluidRheologicalModelType.1.0.1](reference-data/FluidRheologicalModelType.1.0.1.md) &mdash; _Mathematical model used in cement calculations_
* [FluidRheometerTempDirection.1.0.0](reference-data/FluidRheometerTempDirection.1.0.0.md) &mdash; _The temperature trend when rheometer readings are taken._
* [FluidRole.1.0.0](reference-data/FluidRole.1.0.0.md) &mdash; _Purpose the fluid will play in the wellbore, such as Cement Displacement, Hole Cleaning, Sweep, Completion Fluid_
* [FluidType.1.0.1](reference-data/FluidType.1.0.1.md) &mdash; _Type of drilling or completions fluid_
* [FormationIntegrityPressureDataSource.1.0.0](reference-data/FormationIntegrityPressureDataSource.1.0.0.md) &mdash; _The data source location of the measured values acquired during a Formation Integrity Test._
* [FormationIntegritySurfacePressureDataSource.1.0.0](reference-data/FormationIntegritySurfacePressureDataSource.1.0.0.md) &mdash; _The measurement source for Formation Integrity Surface Pressure readings._
* [FormationIntegrityTestResult.1.0.0](reference-data/FormationIntegrityTestResult.1.0.0.md) &mdash; _The set of outcome types from a completed Formation Integrity Test._
* [FormationIntegrityTestType.1.0.0](reference-data/FormationIntegrityTestType.1.0.0.md) &mdash; _The list of different types of Formation Integrity Tests that can be performed._
* [FormationPressureTestType.1.0.0](reference-data/FormationPressureTestType.1.0.0.md) &mdash; _FIT, LOT, XLOT etc. Proposed reference values: Formation Integrity Test, Leak Off Test, Extended Leak Off Test_
* [FossilPreservation.1.0.0](reference-data/FossilPreservation.1.0.0.md) &mdash; _Descriptive terms for the quality and condition of fossils within a sample._
* [FossilRecovery.1.0.0](reference-data/FossilRecovery.1.0.0.md) &mdash; _Descriptive terms for the quantity of fossils within a sample._
* [GasReadingType.1.0.0](reference-data/GasReadingType.1.0.0.md) &mdash; _Type of gas readings associated with an operations report_
* [GeologicalFormation.1.0.0](reference-data/GeologicalFormation.1.0.0.md) &mdash; _The name given to a body of rock having a consistent set of physical (litho-stratigraphic), temporal (chrono-stratigraphic) or fossil (bio-stratigraphic) characteristics that distinguishes it from adjacent bodies of rock, and which occupies a particular position in the layers of rock in a geographical region._
* [GeologicUnitShapeType.1.0.0](reference-data/GeologicUnitShapeType.1.0.0.md) &mdash; _GeologicUnitShapeType holds the values for 3D shape classifications corresponding to the Energistics Shape3dExt._
* [GeoPoliticalEntityType.1.0.0](reference-data/GeoPoliticalEntityType.1.0.0.md) &mdash; _Used to describe the type of geopolitical entities._
* [GeoReferencedImageType.1.0.0](reference-data/GeoReferencedImageType.1.0.0.md) &mdash; _The type of a geo-referenced image, like, e.g., horizontal map, vertical curtain._
* [GrainDensityMeasurementType.1.0.1](reference-data/GrainDensityMeasurementType.1.0.1.md) &mdash; _The type of measurement used to calculate the mass of solid material within a sample relative to the volume of the sample._
* [GrainSizeAnalysisMethod.1.0.0](reference-data/GrainSizeAnalysisMethod.1.0.0.md) &mdash; _A reference-value record describing a GrainSizeAnalysis method._
* [GrainSizeClassification.1.0.0](reference-data/GrainSizeClassification.1.0.0.md) &mdash; _The textual label of a grain size classification interval. GrainSizeClassification codes are referred to by GrainSizeClassificationSchemes, which will associate an actual grain size range and optionally ASTM sieve number to a GrainSizeClassification._
* [GrainSizeClassificationScheme.1.0.0](reference-data/GrainSizeClassificationScheme.1.0.0.md) &mdash; _GrainSizeClassificationScheme contains a table of particle size to GrainSizeClassification associations as well as optionally ASTM sieve numbers._
* [GravityMagneticAcquisitionPlatform.1.0.0](reference-data/GravityMagneticAcquisitionPlatform.1.0.0.md) &mdash; _The acquisition platform method for this survey, for example, airborne, marine, land, satellite, borehole, ocean bottom, UAV, etc._
* [GravityMagneticDataAcquisitionType.1.0.0](reference-data/GravityMagneticDataAcquisitionType.1.0.0.md) &mdash; _The type of gravity and magnetics geophysical data acquired in this survey, for example, gravity, magnetic, full tensor gradiometry/airborne gravity gradiometry.This could be one or several acquisition types that were acquired simultaneously in the same survey._
* [HeaderKeyName.1.0.0](reference-data/HeaderKeyName.1.0.0.md) &mdash; _Reference data for header names of standard fields used in storage file formats, such as CDPX, INLINE in SEGY._
* [IjkCellFace.1.0.0](reference-data/IjkCellFace.1.0.0.md) &mdash; _An enumeration of the face of a cell in an IJK grid._
* [ImageLightingCondition.1.0.1](reference-data/ImageLightingCondition.1.0.1.md) &mdash; _The light used to illuminate a rock sample._
* [IndexableElement.1.0.0](reference-data/IndexableElement.1.0.0.md) &mdash; _IndexableElement follows the RESQML pattern. IndexableElement is used to 1) contain geometry within a representation, 2) attach properties to a representation, 3) identify portions of a representation when expressing a representation identity, and 4) construct a sub-representation from an existing representation. Several specialized indexable elements, e.g., hinge node faces, have been included to add higher order geometry to a grid representation, and are not available for other purposes._
* [IndexPropertyPathConfiguration.1.0.0](reference-data/IndexPropertyPathConfiguration.1.0.0.md) &mdash; _IndexPropertyPathConfiguration contains the de-normalization configuration settings for the Search index. The record id contains the kind so that there is a unique relationship between the kind and the kind's index extensions._
* [InSARApplication.1.0.0](reference-data/InSARApplication.1.0.0.md) &mdash; _The primary business application of the InSAR data set_
* [InSARFrequencyBand.1.0.0](reference-data/InSARFrequencyBand.1.0.0.md) &mdash; _The reference value type defining the frequency band of the radar used for the image acquisition_
* [InSARImageMode.1.0.0](reference-data/InSARImageMode.1.0.0.md) &mdash; _The reference value type defining the radar imaging mode utilised for image acquisition_
* [InSARPolarisation.1.0.0](reference-data/InSARPolarisation.1.0.0.md) &mdash; _the reference value type defining the radar polarisation utilised for the image acquisition. The polarisation being the direction of the electromagnetic wave._
* [InSARProcessingType.1.0.0](reference-data/InSARProcessingType.1.0.0.md) &mdash; _Describes what main process or workflow manipulated the data before arriving at its current state or that it is as acquired_
* [InterpolationMethod.1.0.0](reference-data/InterpolationMethod.1.0.0.md) &mdash; _Mathematical form of velocity interpolation between discretely sample nodes, such as linear in space, bicubic spline, linear in time, trilinear, horizon-based, constant vertically up, constant vertically down, constant vertically both ways._
* [IsolatedIntervalCementOption.1.0.0](reference-data/IsolatedIntervalCementOption.1.0.0.md) &mdash; _Cement option used for the isolated interval, for example, Cemented, Uncemented._
* [IsolatedIntervalClassification.1.0.0](reference-data/IsolatedIntervalClassification.1.0.0.md) &mdash; _Isolated interval classification, for example, Single Completion, Dual Completion, Mixed Water Injection, Produced Water Injection, Reservoir Surveillance, Sour Gas Producer, Sour Oil Producer, Sweet Gas Producer, Sweet Oil Producer._
* [IsolatedIntervalIsolationMechanism.1.0.0](reference-data/IsolatedIntervalIsolationMechanism.1.0.0.md) &mdash; _Isolated interval isolation mechanism, for example, Swellable Packers, Cement, Hydraulic Swell Packers, Inflatable Packers, etc._
* [IsolatedIntervalType.1.0.0](reference-data/IsolatedIntervalType.1.0.0.md) &mdash; _The classification of an IsolatedInterval (aka. Completion). Values are CasedHole.FullString, CaseHole.ProductionLiner and OpenHole._
* [IsolatedIntervalZoneAccessMechanism.1.0.0](reference-data/IsolatedIntervalZoneAccessMechanism.1.0.0.md) &mdash; _Isolated interval zone access mechanism, for example, Abrasive Jet, Casing Deployed Perforations, Pump down, Plug & Perf, Tubing Conveyed Perforation, Sliding Sleeves, etc._
* [KDirectionType.1.0.0](reference-data/KDirectionType.1.0.0.md) &mdash; _An enumeration for the K-Direction based on the RESQML model, i.e. up, down, not monotonic._
* [LaheeClass.1.0.0](reference-data/LaheeClass.1.0.0.md) &mdash; _A traditional, commonly accepted, scheme to categorize wells by the general degree of risk assumed by the operator at the time of drilling._
* [LegalStatus.1.0.0](reference-data/LegalStatus.1.0.0.md) &mdash; _The status of a legal status evaluation. Typical values are "compliant" and "incompliant"._
* [LicenseState.1.0.0](reference-data/LicenseState.1.0.0.md) &mdash; _The record's license state. Typical values are: "Proprietary", "Licensed", "Unlicensed"._
* [LineageRelationshipType.1.0.0](reference-data/LineageRelationshipType.1.0.0.md) &mdash; _Used by LineageAssertion to describe the nature of the line of descent of a work product component from a prior Resource, such as DIRECT, INDIRECT, REFERENCE.  It is not for proximity (number of nodes away), it is not to cover all the relationships in a full ontology or graph, and it is not to describe the type of activity that created the asserting Work Product or Work Product Component.  LineageAssertion does not encompass a full provenance, process history, or activity model._
* [LinerType.1.0.0](reference-data/LinerType.1.0.0.md) &mdash; _This reference table describes the type of liner used in the borehole. For example, slotted, gravel packed or pre-perforated etc._
* [LithologyType.1.0.0](reference-data/LithologyType.1.0.0.md) &mdash; _Geological description for the type of lithology_
* [LithoStratigraphy.1.0.0](reference-data/LithoStratigraphy.1.0.0.md) &mdash; _Name of lithostratigraphy, regionally dependent_
* [LogCurveBusinessValue.1.0.0](reference-data/LogCurveBusinessValue.1.0.0.md) &mdash; _Used to describe the log curve business values._
* [LogCurveFamily.1.1.0](reference-data/LogCurveFamily.1.1.0.md) &mdash; _LogCurveFamily is the detailed Geological Physical Quantity Measured - such as neutron porosity._
* [LogCurveMainFamily.1.0.0](reference-data/LogCurveMainFamily.1.0.0.md) &mdash; _LogCurveMainFamily is the Geological Physical Quantity Measured - such as porosity _
* [LogCurveType.1.1.0](reference-data/LogCurveType.1.1.0.md) &mdash; _LogCurveType is the standard mnemonic chosen by the company - OSDU provides an initial list._
* [LogType.1.0.0](reference-data/LogType.1.0.0.md) &mdash; _Used to describe the type of logs._
* [MarkerPropertyType.1.0.0](reference-data/MarkerPropertyType.1.0.0.md) &mdash; _The wellbore marker property catalog for e.g. WellboreMarkerSet data.AvailableMarkerProperties. Similar to LogCurveType and the TrajectoryStationPropertyType which describes well-known properties (or curves or channels in an array view), which can be accessed via the Wellbore Domain Data Management Services._
* [MarkerType.1.0.1](reference-data/MarkerType.1.0.1.md) &mdash; _Type of stratigraphic body for which a geologist picks a wellbore intersection depth._
* [MaterialType.1.0.0](reference-data/MaterialType.1.0.0.md) &mdash; _~~DEPRECATED: Used to describe the type of materials. This catalog contains a mixture of very different materials and has been replaced by TubularMaterialType and WellProductType.~~_
* [MudBaseType.1.0.0](reference-data/MudBaseType.1.0.0.md) &mdash; _The base fluid type of the Mud/Drilling Fluid in well at time of the Formation Integrity test._
* [MudClass.1.0.0](reference-data/MudClass.1.0.0.md) &mdash; _The status of the fluid liquid. Proposed reference values: water based, oil based, other, pneumatic, unknown_
* [OAuth2FlowType.1.0.0](reference-data/OAuth2FlowType.1.0.0.md) &mdash; _Flows, or grants, supported within the OAuth 2.0 authorization framework._
* [ObjectiveType.1.0.0](reference-data/ObjectiveType.1.0.0.md) &mdash; _Purpose or intended use of a work product component, such as Stacking, Depth Migration, Time Migration, Time-depth Conversion._
* [ObligationType.1.0.0](reference-data/ObligationType.1.0.0.md) &mdash; _An article or clause [OSDU calls this Obligation Type] that introduces a condition or term which the fulfillment of an agreement depends (provides operational and/or earning requirements) A kind of commitment or duty that in specific scenarios requires a particular course of action as defined in an agreement._
* [OperatingEnvironment.1.0.0](reference-data/OperatingEnvironment.1.0.0.md) &mdash; _The geographic environment in which operations occur or data is collected._
* [OrderingCriteriaType.1.0.0](reference-data/OrderingCriteriaType.1.0.0.md) &mdash; _Enumeration used to specify the order of  GeologicalUnitOccurrenceInterpretation_
* [OrganisationType.1.0.0](reference-data/OrganisationType.1.0.0.md) &mdash; _A general category of an enterprise,  government or other industrial group._
* [OsduDomain.1.0.0](reference-data/OsduDomain.1.0.0.md) &mdash; _A multi-level domain hierarchy with a domain definition in description._
* [OSDUJsonExtensions.1.0.0](reference-data/OSDUJsonExtensions.1.0.0.md) &mdash; _These records build the catalog of OSDU JSON extensions tags, which are known to the system._
* [OSDURegion.1.0.0](reference-data/OSDURegion.1.0.0.md) &mdash; _Used to describe the OSDU regions._
* [ParameterKind.1.0.0](reference-data/ParameterKind.1.0.0.md) &mdash; _ParameterKind describes the value type of the parameter. Known values are integer, double, string, timestamp, subActivity, dataObject._
* [ParameterRole.1.0.0](reference-data/ParameterRole.1.0.0.md) &mdash; _Reference value type describing how an activity  parameter was used by an activity, such as input, output, control, constraint, agent, predecessor activity, successor activity._
* [ParameterType.1.0.0](reference-data/ParameterType.1.0.0.md) &mdash; _Used to describe the type of parameters._
* [ParentMatchingRuleSets.1.2.0](reference-data/ParentMatchingRuleSets.1.2.0.md) &mdash; _Given a namespace, source and target schema kinds, provide matching rule sets to configure external to target object matching._
* [PerforationCentralizationMethodType.1.0.0](reference-data/PerforationCentralizationMethodType.1.0.0.md) &mdash; _The Perforating Gun Centralization Method Type used in a perforation interval._
* [PerforationConveyedMethod.1.0.0](reference-data/PerforationConveyedMethod.1.0.0.md) &mdash; _Equipment type used to run perforation equipment downhole._
* [PerforationGunCarrierCategory.1.0.0](reference-data/PerforationGunCarrierCategory.1.0.0.md) &mdash; _The Perforating Gun Category used in a perforation interval._
* [PerforationGunCarrierModel.1.0.0](reference-data/PerforationGunCarrierModel.1.0.0.md) &mdash; _The Perforating Gun Carrier Model used in a perforation interval._
* [PerforationGunCarrierType.1.0.0](reference-data/PerforationGunCarrierType.1.0.0.md) &mdash; _The Perforating Gun Carrier Type  used in a perforation interval._
* [PerforationGunChargeShape.1.0.0](reference-data/PerforationGunChargeShape.1.0.0.md) &mdash; _The Perforating Gun Charge Shape used in a perforation interval._
* [PerforationGunChargeSize.1.0.0](reference-data/PerforationGunChargeSize.1.0.0.md) &mdash; _The Perforating Gun Charge Size used in a perforation interval. The value is a number as string, always measured in grams (g = 0.001 kg)._
* [PerforationGunChargeType.1.0.0](reference-data/PerforationGunChargeType.1.0.0.md) &mdash; _The Perforating Gun Charge Type used in a perforation interval._
* [PerforationGunFiringHeadType.1.0.0](reference-data/PerforationGunFiringHeadType.1.0.0.md) &mdash; _The Perforating Gun Firing Head Type used in a perforation interval._
* [PerforationGunMetallurgyType.1.0.0](reference-data/PerforationGunMetallurgyType.1.0.0.md) &mdash; _The Perforating Gun Metallurgy Type used in a perforation interval._
* [PerforationGunPhasingType.1.0.1](reference-data/PerforationGunPhasingType.1.0.1.md) &mdash; _The angle between shots of a well perforation tool._
* [PerforationIntervalReason.1.0.0](reference-data/PerforationIntervalReason.1.0.0.md) &mdash; _Reason why the perforation interval was constructed._
* [PerforationIntervalType.1.0.0](reference-data/PerforationIntervalType.1.0.0.md) &mdash; _The method type used during the perforation of an interval._
* [PerforationIntervalWLSize.1.0.0](reference-data/PerforationIntervalWLSize.1.0.0.md) &mdash; _Wireline Diameter as string value, always measured in inches  (=0.0254 m)._
* [PerforationPillType.1.0.0](reference-data/PerforationPillType.1.0.0.md) &mdash; _Liquid pill pumped to optimise perforation job, e.g., debris prevention._
* [PermeabilityMeasurementType.1.0.0](reference-data/PermeabilityMeasurementType.1.0.0.md) &mdash; _The kind of permeability measurement applied in, e.g., routine core analysis._
* [PersonnelOrganisationRole.1.0.0](reference-data/PersonnelOrganisationRole.1.0.0.md) &mdash; _Type of Organisational Role that a person can perform_
* [PersonnelServiceType.1.0.0](reference-data/PersonnelServiceType.1.0.0.md) &mdash; _Type of drilling service that a person can perform_
* [PetroleumSystemElementType.1.0.0](reference-data/PetroleumSystemElementType.1.0.0.md) &mdash; _Petroleum system risk element such as Reservoir, Source, Seal, Structure (geometry)._
* [PillarShapeType.1.0.0](reference-data/PillarShapeType.1.0.0.md) &mdash; _An enumeration of the pillar shape type based on the RESQML model, i.e., vertical, straight, curved._
* [PlayType.1.0.0](reference-data/PlayType.1.0.0.md) &mdash; _Play Type [Well Play Type] is the focus or area conducive to hydrocarbon discovery and includes the related activities for the development and production of the reservoir._
* [PlugType.1.0.1](reference-data/PlugType.1.0.1.md) &mdash; _Purpose of Cement Plug such as wellbore abandonment, side-tracking or kick-off._
* [PorosityMeasurementType.1.0.0](reference-data/PorosityMeasurementType.1.0.0.md) &mdash; _The kind of porosity measurement applied in, e.g., routine core analysis._
* [PPFGContextType.1.0.0](reference-data/PPFGContextType.1.0.0.md) &mdash; _Reflects the context of the PPFG acquired data (may be Pre-Drill/Post-Drill...)_
* [PPFGCurveFamily.1.0.0](reference-data/PPFGCurveFamily.1.0.0.md) &mdash; _The PPFG Curve Family reflects the 'Detailed' Geological Physical Quantity Measured - such Pore Pressure in Shale_
* [PPFGCurveLithoType.1.0.0](reference-data/PPFGCurveLithoType.1.0.0.md) &mdash; _Reflects the lithological unit a PPFG curve is representing_
* [PPFGCurveMainFamily.1.0.0](reference-data/PPFGCurveMainFamily.1.0.0.md) &mdash; _Reflects the Geological Physical Quantity measured within the PPFG Curve - can be 'Pore Pressure', 'FractureGradient', 'HorizontalStress'..._
* [PPFGCurveMnemonic.1.0.0](reference-data/PPFGCurveMnemonic.1.0.0.md) &mdash; _The mnemonic of the PPFG Curve is the value as received either from Raw Providers or from Internal Processing team._
* [PPFGCurveProbability.1.0.0](reference-data/PPFGCurveProbability.1.0.0.md) &mdash; _The PPFG Curve Family reflects the level of probability associated to the Curve - defined by any company - could be 'Most Likely', 'Min Case',..._
* [PPFGCurveProcessingType.1.0.0](reference-data/PPFGCurveProcessingType.1.0.0.md) &mdash; _Describes the level of processing each PPFG curve went through_
* [PPFGCurveTransformModelType.1.0.0](reference-data/PPFGCurveTransformModelType.1.0.0.md) &mdash; _Name of the empirical calibrated model used for pressure calculation from a petrophysical curve (sonic or resistivity logs) - such as "Eaton" and  "Bowers",... _
* [PreferredSchemaVersion.1.0.0](reference-data/PreferredSchemaVersion.1.0.0.md) &mdash; _A configuration record to identify a minimum, maximum and a preferred schema version for a given schema kind fragment defined by major version number, e.g., `osdu:wks:group-type--EntityType:2.`. This kind fragment is the `data.Code` and part of the `id`  of the reference-data--PreferredSchemaVersion record._
* [PressureMeasurementType.1.0.0](reference-data/PressureMeasurementType.1.0.0.md) &mdash; _The enumeration for PressureMeasurement types like Ambient or Overburden._
* [ProcessingParameterType.1.0.0](reference-data/ProcessingParameterType.1.0.0.md) &mdash; _A variable that can be changed independently and often arbitrarily between calculations but which remains constant during any calculation. (SEG)_
* [ProjectRole.1.0.0](reference-data/ProjectRole.1.0.0.md) &mdash; _The role of an individual supporting a Project, such as Project Manager, Party Chief, Client Representative, Senior Observer._
* [ProjectStateType.1.0.0](reference-data/ProjectStateType.1.0.0.md) &mdash; _The Project life cycle state from planning to completion._
* [PropertyFieldRepresentationType.1.0.0](reference-data/PropertyFieldRepresentationType.1.0.0.md) &mdash; _The type of topology used to represent the discrete velocity observations, such as Grid or Mesh._
* [PropertyNameType.1.0.0](reference-data/PropertyNameType.1.0.0.md) &mdash; _Name of a measured or observed property, such as Vp, Vs, epsilon, delta, eta._
* [PropertyType.1.0.0](reference-data/PropertyType.1.0.0.md) &mdash; _PropertyType is part of Energistics PWLS 3, which defines a detailed hierarchy of properties linked to the Energistics UnitQuantity/UnitOfMeasure._
* [ProspectType.1.0.0](reference-data/ProspectType.1.0.0.md) &mdash; _A kind of potential trap that must be evaluated by drilling to determine whether it contains commercial quantities of petroleum._
* [PumpOpType.1.0.0](reference-data/PumpOpType.1.0.0.md) &mdash; _Type of pump operations performed in the operations report_
* [QualitativeSpatialAccuracyType.1.0.0](reference-data/QualitativeSpatialAccuracyType.1.0.0.md) &mdash; _The level of confidence that the spatial feature is correctly located._
* [QualityAssessmentMethod.1.0.0](reference-data/QualityAssessmentMethod.1.0.0.md) &mdash; _Platform-known assessment method types with their descriptions._
* [QualityAssessmentState.1.0.0](reference-data/QualityAssessmentState.1.0.0.md) &mdash; _A reference value capturing Quality assessments: Passed, Failed, Error or Unevaluated._
* [QualityDataRule.1.1.1](reference-data/QualityDataRule.1.1.1.md) &mdash; _~~DEPRECATED: superseded by DataQualityRule. Generic reference object quality rule~~_
* [QualityDataRuleSet.2.0.1](reference-data/QualityDataRuleSet.2.0.1.md) &mdash; _~~DEPRECATED: superseded by DataQualityRuleSet. A set of data quality rules to assess a specific aspect in the trustworthiness of data.~~_
* [QuantitativeAccuracyBand.1.0.0](reference-data/QuantitativeAccuracyBand.1.0.0.md) &mdash; _A number to express the proximity of a measurement to the true value._
* [ReasonTripType.1.0.0](reference-data/ReasonTripType.1.0.0.md) &mdash; _BHA trip reason such as Change Bottomhole Assembly, Downhole Motor Failure, Drill Stem Failure_
* [ReferenceValueUpgradeLookUp.1.0.0](reference-data/ReferenceValueUpgradeLookUp.1.0.0.md) &mdash; _ReferenceValueUpgradeLookUp provides a list of reference-data usages, associated to a look-up table from deprecated to superseded reference values._
* [RepresentationRole.1.0.0](reference-data/RepresentationRole.1.0.0.md) &mdash; _A specification of the role, which the representation in context plays. For example: 'Map', 'Pick', 'FaultCenterLine', 'InnerRing', 'OuterRing'._
* [RepresentationType.1.0.0](reference-data/RepresentationType.1.0.0.md) &mdash; _The type of a representation, such as, for example, 'PointSet', 'Polyline', 'PolylineSet', 'TriangulatedSurface', etc._
* [ReservoirEstimatedVolumePropertyType.1.0.0](reference-data/ReservoirEstimatedVolumePropertyType.1.0.0.md) &mdash; _The list of estimated in-place or technical recoverable volume property types. Used by ReservoirEstimatedVolume._
* [ReservoirEstimatedVolumeType.1.0.0](reference-data/ReservoirEstimatedVolumeType.1.0.0.md) &mdash; _The discriminator type to scope work-product-component--ReservoirEstimatedVolumes to either in-place or technical recoverable volume._
* [ReservoirSegmentType.1.0.0](reference-data/ReservoirSegmentType.1.0.0.md) &mdash; _List of brief reservoir segment description such as intent/purpose/use_
* [ReservoirStatusType.1.0.0](reference-data/ReservoirStatusType.1.0.0.md) &mdash; _List of reservoir status values, describing past and current state of the reservoir entity (Active / Abandoned / First Production / Discovery / First Injection)._
* [ReservoirType.1.0.0](reference-data/ReservoirType.1.0.0.md) &mdash; _The type of hydrocarbon reservoir described (Could be conventional or oil sands deposit - Could also refers to the reason: administrative reasons or for geologic definitions._
* [ResourceCurationStatus.1.0.0](reference-data/ResourceCurationStatus.1.0.0.md) &mdash; _Used to describe the resource curation statuses._
* [ResourceLifecycleStatus.1.0.0](reference-data/ResourceLifecycleStatus.1.0.0.md) &mdash; _Used to describe the resource lifecycle statuses, where the resource is in the process to ingest and release it._
* [ResourceSecurityClassification.1.0.1](reference-data/ResourceSecurityClassification.1.0.1.md) &mdash; _~~DEPRECATED: This security classification is merely decorative; the security classification associated to the legal.legaltags[] is evaluated by platform services instead. Please refer to the platform Security and Compliance Legal service which maintains the securityClassification property on legal tags. Previously:  Used to describe the resource security classifications.~~_
* [RigType.1.0.0](reference-data/RigType.1.0.0.md) &mdash; _Types of Drilling Rigs. Possible reference values: Barge, Coiled Tubing, Floater, Jackup, Land, Platform, Semi_Submersible, Unknown_
* [RiskCategory.1.0.1](reference-data/RiskCategory.1.0.1.md) &mdash; _Proposed reference values: hydraulics, mechanical, time related, wellbore stability, directional drilling, bit, equipment failure, completion, casing, other, HSE, unknown_
* [RiskConsequenceCategory.1.0.0](reference-data/RiskConsequenceCategory.1.0.0.md) &mdash; _Consequence category of the risk for possible effects on Asset, Business & Reputation, Environment, Health & Safety…_
* [RiskConsequenceSubCategory.1.0.0](reference-data/RiskConsequenceSubCategory.1.0.0.md) &mdash; _References the consequence sub-category of the risk. Possible effects arising were a risk event to occur._
* [RiskDiscipline.1.0.1](reference-data/RiskDiscipline.1.0.1.md) &mdash; _Organisational unit accountable for maintaining appropriate focus on a risk and its management and for appropriate consultation with stakeholders_
* [RiskHierarchyLevel.1.0.1](reference-data/RiskHierarchyLevel.1.0.1.md) &mdash; _Area within organisation where risks will be most applicable, includes Well-level, Field-level, Region-level, Global-level_
* [RiskResponseStatus.1.0.0](reference-data/RiskResponseStatus.1.0.0.md) &mdash; _Describes the status of the action such as In progress, done, cancelled…_
* [RiskSubCategory.1.0.1](reference-data/RiskSubCategory.1.0.1.md) &mdash; _The reference values for risk sub-categories following the WITSML standard._
* [RiskType.1.0.0](reference-data/RiskType.1.0.0.md) &mdash; _Proposed reference values: risk, event, near miss, best practice, lessons learned, other, unknown_
* [RockImageType.1.0.0](reference-data/RockImageType.1.0.0.md) &mdash; _The type of image taken of a rock sample. For example a photograph or CT image_
* [RockSampleAnalysisType.1.0.0](reference-data/RockSampleAnalysisType.1.0.0.md) &mdash; _A reference value catalog containing the names of the nested analysis objects in the work-product-component--RockSampleAnalysis. Examples are RoutineCoreAnalysis, GrainSizeAnalysis. Using these values it will be possible to query for RockSampleAnalysis records containing a specific kind of analysis. This list is fixed and governed by OSDU._
* [RockSampleType.1.0.0](reference-data/RockSampleType.1.0.0.md) &mdash; _The classification of rock samples._
* [SampleOrientationType.1.0.0](reference-data/SampleOrientationType.1.0.0.md) &mdash; _The sample orientation direction, which describes the core sample's relationship to the bedding or drilling direction._
* [SatelliteGeometry.1.0.0](reference-data/SatelliteGeometry.1.0.0.md) &mdash; _the reference value type defining the orbit or flight direction of the satellite over the image area_
* [SatelliteMission.1.0.0](reference-data/SatelliteMission.1.0.0.md) &mdash; _The reference value type defining the satellite mission and the operational period_
* [SaturationMethodType.1.0.1](reference-data/SaturationMethodType.1.0.1.md) &mdash; _The method used to measure water saturation in routine core analysis._
* [SchemaFormatType.1.0.0](reference-data/SchemaFormatType.1.0.0.md) &mdash; _Used to describe the type of schema formats._
* [SchemaUpgradeChain.1.0.0](reference-data/SchemaUpgradeChain.1.0.0.md) &mdash; _Given a kind (via the Code/id), list the SchemaUpgradeSpecification ids, to which upgrade specifications exist and list the source kinds, which can ultimately be upgraded to the current (target) kind._
* [SchemaUpgradeSpecification.1.0.0](reference-data/SchemaUpgradeSpecification.1.0.0.md) &mdash; _A reference list containing schema upgrade specifications feeding the OSDU schema upgrade service._
* [SectionType.1.0.1](reference-data/SectionType.1.0.1.md) &mdash; _~~DEPRECATED: Please use TubularSectionType instead. Used to describe the type of sections.~~_
* [SecuritySchemeType.1.0.0](reference-data/SecuritySchemeType.1.0.0.md) &mdash; _A type of security scheme, such as OAuth2, used to generate access credentials to a resource._
* [SEGY-HeaderMappingTemplate.1.0.0](reference-data/SEGY-HeaderMappingTemplate.1.0.0.md) &mdash; _The template for SEG-Y trace header mappings to facilitate SEG-Y trace header parsing and trace header value extraction, for, e.g., navigation._
* [SeismicAcquisitionType.1.0.0](reference-data/SeismicAcquisitionType.1.0.0.md) &mdash; _The SeismicAcquisitionType, e.g. Conventional, Wide Azimuth, Multi Azimuth etc._
* [SeismicAttributeType.1.0.0](reference-data/SeismicAttributeType.1.0.0.md) &mdash; _Describes the meaning of the seismic sample measurements such as amplitude, phase, dip, azimuth._
* [SeismicBinGridType.1.0.0](reference-data/SeismicBinGridType.1.0.0.md) &mdash; _Activity responsible for creating node list such as Acquisition, Processing, Velocity.  Usually Processing._
* [SeismicDomainType.1.0.0](reference-data/SeismicDomainType.1.0.0.md) &mdash; _Nature of the vertical axis in the trace data set, usually Depth or Time.  Indicates which pair of start/end values in trace data is the reliable, precise pair._
* [SeismicEnergySourceType.1.0.1](reference-data/SeismicEnergySourceType.1.0.1.md) &mdash; _The method of introducing seismic energy  into the earth. This list is about types of sources, not about types of seismic energy._
* [SeismicFaultType.1.0.1](reference-data/SeismicFaultType.1.0.1.md) &mdash; _The geological type of fault that creates a seismic reflection._
* [SeismicFilteringType.1.0.0](reference-data/SeismicFilteringType.1.0.0.md) &mdash; _Class of final applied filters, for ex. high cut, low cut, spiking deconvolution, multiple elimination._
* [SeismicGatherType.1.0.0](reference-data/SeismicGatherType.1.0.0.md) &mdash; _The type of gathers represented in seismic pre-stack datasets._
* [SeismicGeometryType.1.0.2](reference-data/SeismicGeometryType.1.0.2.md) &mdash; _The general geometrical layout of sources and receivers in a seismic acquisition survey._
* [SeismicHorizonType.1.0.1](reference-data/SeismicHorizonType.1.0.1.md) &mdash; _The position on a seismic waveform where a reflection horizon is picked._
* [SeismicMigrationType.1.0.1](reference-data/SeismicMigrationType.1.0.1.md) &mdash; _Methods to rearrange seismic information elements so that reflections and diffractions are plotted at their true locations._
* [SeismicPhase.1.0.0](reference-data/SeismicPhase.1.0.0.md) &mdash; _Seismic phase describes the phase of the seismic wavelet.  The seismic wavelet contains a broad range of frequencies. A zero phase wavelet is symmetric around  time zero, while mixed phase or minimum-phase are asymmetric._
* [SeismicPickingType.1.0.1](reference-data/SeismicPickingType.1.0.1.md) &mdash; _The method that is used to make the seismic picks._
* [SeismicPolarity.1.0.0](reference-data/SeismicPolarity.1.0.0.md) &mdash; _Seismic polarity describes the appearance of the seismic response to an isolated impedance contrast._
* [SeismicProcessingStageType.1.0.1](reference-data/SeismicProcessingStageType.1.0.1.md) &mdash; _A set of activities in a workflow for processing seismic data in preparation for interpretation._
* [SeismicReceiverType.1.0.0](reference-data/SeismicReceiverType.1.0.0.md) &mdash; _A catalog member defining a receiver type in seismic data acquisition._
* [SeismicStackingType.1.0.0](reference-data/SeismicStackingType.1.0.0.md) &mdash; _Class of trace stacking state - the dimension stacked along, like partial (offset), full, angle, azimuth.  May be qualified with range indicator such as Near, Mid, Far._
* [SeismicTraceDataDimensionalityType.1.0.0](reference-data/SeismicTraceDataDimensionalityType.1.0.0.md) &mdash; _The dimensionality of trace data sets (not as acquired but as in the dataset), such as 2D, 3D, 4D._
* [SeismicTraceSortOrder.1.0.0](reference-data/SeismicTraceSortOrder.1.0.0.md) &mdash; _The types of sorting orders for pre-stack seismic datasets. It describes the trace order of the persisted dataset._
* [SeismicWaveType.1.0.1](reference-data/SeismicWaveType.1.0.1.md) &mdash; _The kind of elastic wave resulting from a seismic energy impulse._
* [SequenceStratigraphicSchemaType.1.0.0](reference-data/SequenceStratigraphicSchemaType.1.0.0.md) &mdash; _Sequence Stratigraphic Schema type, valid if Stratigraphic Column role type is set to Chronostratigraphic_
* [SequenceStratigraphySurfaceType.1.0.0](reference-data/SequenceStratigraphySurfaceType.1.0.0.md) &mdash; _Describes the horizon sequence stratigraphic information (flooding, ravinement, maximum flooding, transgressive)._
* [SidewallCoreType.1.0.1](reference-data/SidewallCoreType.1.0.1.md) &mdash; _A type of sidewall core based on the method of collection._
* [SoilGasAnalysisType.1.0.0](reference-data/SoilGasAnalysisType.1.0.0.md) &mdash; _Analytical method used by laboratory to complete soil gas analysis testing_
* [SoilGasApplication.1.0.0](reference-data/SoilGasApplication.1.0.0.md) &mdash; _The soil gas application or situational setting that the data is being used for or acquired within. Examples include carbon capture & storage, depleted oil or gas field, water reservoir, producing oil or gas, fracking, etc_
* [SoilGasSamplingMethod.1.0.0](reference-data/SoilGasSamplingMethod.1.0.0.md) &mdash; _Methodology detailing how the soil gas sample was acquired_
* [SpatialGeometryType.1.0.0](reference-data/SpatialGeometryType.1.0.0.md) &mdash; _Used to describe the type of spatial geometries._
* [SpatialParameterType.1.0.0](reference-data/SpatialParameterType.1.0.0.md) &mdash; _Used to describe the type of spatial parameters._
* [StandardsOrganisation.1.0.0](reference-data/StandardsOrganisation.1.0.0.md) &mdash; _The reference-data type holding a StandardsOrganisation, e.g. ISO, IOGP, Energistics, etc. The main purpose is to define organisations, which provide alias names to reference-data._
* [StratigraphicColumnRankUnitType.1.1.0](reference-data/StratigraphicColumnRankUnitType.1.1.0.md) &mdash; _The reference value type defining a column position in a stratigraphic chart, which is ordered by rank (increasing from left to right)._
* [StratigraphicColumnValidityAreaType.1.0.0](reference-data/StratigraphicColumnValidityAreaType.1.0.0.md) &mdash; _Member where the custom stratigraphic column has been produced._
* [StratigraphicRoleType.1.0.0](reference-data/StratigraphicRoleType.1.0.0.md) &mdash; _The role or type of stratigraphy, e.g., Chronostratigraphic, Lithostratigraphic, etc._
* [StringClass.1.0.0](reference-data/StringClass.1.0.0.md) &mdash; _Used to describe the string classes._
* [SurveyToolType.1.0.0](reference-data/SurveyToolType.1.0.0.md) &mdash; _Standardized Type of survey tool used. The content is generally derived from the ISCWSA Set of Generic Tool Codes._
* [TargetShape.1.0.0](reference-data/TargetShape.1.0.0.md) &mdash; _Target shape such as point, rectangular etc._
* [TargetType.1.0.0](reference-data/TargetType.1.0.0.md) &mdash; _Target Category such as geological target or driller target_
* [TechnicalAssuranceType.1.0.0](reference-data/TechnicalAssuranceType.1.0.0.md) &mdash; _The reference value type describing a record's overall suitability for general business consumption based on data quality. Clarifications: Since Certified is the highest classification of suitable quality, any further change or versioning of a Certified record should be carefully considered and justified. If a Technical Assurance value is not populated then one can assume the data has not been evaluated or its quality is unknown  (=Unevaluated). Technical Assurance values are not intended to be used for the identification of a single "preferred" or "definitive" record by comparison with other records._
* [TectonicSettingType.1.0.0](reference-data/TectonicSettingType.1.0.0.md) &mdash; _Reference object to offer a list of values to describe the Tectonic Setting - which is a scenario used for Planning and Pore Pressure Practitioners - such as 'Strike Slip'_
* [TestSubType.1.0.0](reference-data/TestSubType.1.0.0.md) &mdash; _Well Barrier Element test sub-types for the barrier component being tested such as Subsea BOP interval test, Surface BOP test, Surface PCE test, Wireline PCE Test_
* [TestType.1.0.0](reference-data/TestType.1.0.0.md) &mdash; _Well Barrier Element test types_
* [TrajectoryStationPropertyType.1.0.0](reference-data/TrajectoryStationPropertyType.1.0.0.md) &mdash; _The trajectory station property catalog for e.g. WellboreTrajectory AvailableTrajectoryStationProperties. Similar to LogCurveType the TrajectoryStationPropertyType describes well-known properties (or curves or channels in an array view), which can be accessed via the Wellbore Domain Data Management Services._
* [TubularAssemblyActivityType.1.0.0](reference-data/TubularAssemblyActivityType.1.0.0.md) &mdash; _Used to describe the type of activity on TubularAssembly, such as RunActivity, PullActivity,…_
* [TubularAssemblyStatusType.1.0.0](reference-data/TubularAssemblyStatusType.1.0.0.md) &mdash; _Used to describe the status of the Tubular Assembly, such as Pulled, Installed,....._
* [TubularAssemblyType.1.0.0](reference-data/TubularAssemblyType.1.0.0.md) &mdash; _Used to describe the type of tubular assemblies._
* [TubularComponentConnectionType.1.0.0](reference-data/TubularComponentConnectionType.1.0.0.md) &mdash; _Used to describe the type of tubular component connections._
* [TubularComponentGrade.1.0.0](reference-data/TubularComponentGrade.1.0.0.md) &mdash; _Id of tubing grade - eg. the tensile strength of the tubing material. A system of classifying the material specifications for steel alloys used in the manufacture of tubing._
* [TubularComponentPinBoxType.1.0.0](reference-data/TubularComponentPinBoxType.1.0.0.md) &mdash; _The type of collar used to couple the tubular with another tubing string._
* [TubularComponentType.1.1.0](reference-data/TubularComponentType.1.1.0.md) &mdash; _Specifies the types of components that can be used in a tubular string. These are used to specify the type of component and multiple components are used to define a tubular string (Tubular)._
* [TubularExtCompAttachMechanism.1.0.0](reference-data/TubularExtCompAttachMechanism.1.0.0.md) &mdash; _List of methods used to attach external components to a tubular assembly._
* [TubularExtCompAttachPattern.1.0.0](reference-data/TubularExtCompAttachPattern.1.0.0.md) &mdash; _List of external component placement patterns which describe frequency of the equipment being installed onto the tubular assembly._
* [TubularExtCompType.1.0.0](reference-data/TubularExtCompType.1.0.0.md) &mdash; _List of tubular assembly external component (equipment) types for drilling, casing/liner and completion assemblies._
* [TubularMaterialType.1.0.0](reference-data/TubularMaterialType.1.0.0.md) &mdash; _The general or specific description of the material used to make tubular goods (casing, pipe, etc.)_
* [TubularSectionType.1.0.0](reference-data/TubularSectionType.1.0.0.md) &mdash; _Used to describe the type of tubular sections._
* [TubularUmbilicalServiceType.1.0.0](reference-data/TubularUmbilicalServiceType.1.0.0.md) &mdash; _Used to describe the service the umbilical is designed for (such as "Standard", "H2S Sour Service",...)._
* [TubularUmbilicalType.1.0.0](reference-data/TubularUmbilicalType.1.0.0.md) &mdash; _Used to describe the type of tubular umbilical._
* [UnitOfMeasure.1.0.0](reference-data/UnitOfMeasure.1.0.0.md) &mdash; _Used to describe the unit of measures._
* [UnitOfMeasureConfiguration.1.0.0](reference-data/UnitOfMeasureConfiguration.1.0.0.md) &mdash; _A UnitOfMeasure configuration allowing to associate preferred units and default units to specific UnitQuantity values. UnitQuantity provides the full list of units, UnitOfMeasureConfiguration scopes the lists to a domain's/app's/user's requirements._
* [UnitQuantity.1.0.0](reference-data/UnitQuantity.1.0.0.md) &mdash; _A single unit quantity class representing a superclass of mutually comparable quantity kinds. The class may or may not represent a recognized quantity kind (i.e., it may logically be abstract).  Quantities of the same class will have the same quantity dimension.  However, quantities of the same dimension are not necessarily of the same class. The term "unit quantity class" is intended to have the same general  meaning as the term "kind of quantity" as defined by the  "International vocabulary of meteorology - Basic and general concepts and associated terms (VIM)" (JCGM 200:2008) https://www.bipm.org/utils/common/documents/jcgm/JCGM_200_2012.pdf._
* [ValueChainStatusType.1.0.1](reference-data/ValueChainStatusType.1.0.1.md) &mdash; _Phase of the value chain to which the referring item has been associated with, e.g., Exploration, Field Development, Production or Late Life._
* [VelocityAnalysisMethod.1.0.1](reference-data/VelocityAnalysisMethod.1.0.1.md) &mdash; _The process of selecting the optimal wave speed (velocity) to stack or migrate seismic traces._
* [VelocityDirectionType.1.0.1](reference-data/VelocityDirectionType.1.0.1.md) &mdash; _The assumed direction of the stacking geometry in a velocity model._
* [VelocityType.1.0.0](reference-data/VelocityType.1.0.0.md) &mdash; _Name describing the statistic represented by the velocity model such as RMS, Average, Interval, Instantaneous._
* [VerticalMeasurementPath.1.0.1](reference-data/VerticalMeasurementPath.1.0.1.md) &mdash; _The type of distance of a point relative to a defined reference point._
* [VerticalMeasurementSource.1.0.0](reference-data/VerticalMeasurementSource.1.0.0.md) &mdash; _Used to describe the type of vertical measurement sources._
* [VerticalMeasurementType.1.0.2](reference-data/VerticalMeasurementType.1.0.2.md) &mdash; _A horizontal plane of reference for well depth and elevation measurements._
* [WeatherType.1.0.0](reference-data/WeatherType.1.0.0.md) &mdash; _Type of weather observed during the operations reporting period_
* [WellActivityPhaseType.1.0.0](reference-data/WellActivityPhaseType.1.0.0.md) &mdash; _Key milestones in a well activity program, usually based on the major sections of the well or non well-related work_
* [WellActivityProgramType.1.0.0](reference-data/WellActivityProgramType.1.0.0.md) &mdash; _Type of well activity program. Can be "Primary" or "Contingency"_
* [WellActivityType.1.0.0](reference-data/WellActivityType.1.0.0.md) &mdash; _The type of well activity being conducted._
* [WellboreFluidType.1.0.0](reference-data/WellboreFluidType.1.0.0.md) &mdash; _The type of fluid present in the wellbore at the time of the wellbore activity, not to be confused with WellProductType which is the produced fluid of the wellbore._
* [WellboreOpeningStateType.1.0.0](reference-data/WellboreOpeningStateType.1.0.0.md) &mdash; _Wellbore Opening State Type describes the physical state history of the Wellbore Opening that is significant for monitoring the completion and inform regulators and/or business stakeholders. Values are Open, Closed and Squeezed._
* [WellboreOpeningType.1.0.0](reference-data/WellboreOpeningType.1.0.0.md) &mdash; _The type of Opening constructed along a Wellbore depth interval to enable flow between the reservoir and production tubing._
* [WellboreReason.1.0.1](reference-data/WellboreReason.1.0.1.md) &mdash; _A general description of the technical or operational reason for drilling a wellbore._
* [WellboreTrajectoryType.1.0.0](reference-data/WellboreTrajectoryType.1.0.0.md) &mdash; _Profile Type [Well Profile Type, Wellbore Trajectory Type] is the general geometry of the wellbore relative to the vertical plane. The specific criteria may vary by operator or regulator. The facet value may change if conditions encountered during drilling are not what was planned or permitted._
* [WellBusinessIntention.1.0.0](reference-data/WellBusinessIntention.1.0.0.md) &mdash; _Business Intention [Well Business Intention] is the general purpose for which resources are approved for drilling a new well or subsequent wellbore(s)._
* [WellBusinessIntentionOutcome.1.0.0](reference-data/WellBusinessIntentionOutcome.1.0.0.md) &mdash; _Outcome [Well Business Intention Outcome] is the result of attempting to accomplish the Business Intention [Well Business Intention]._
* [WellCondition.1.0.0](reference-data/WellCondition.1.0.0.md) &mdash; _Condition [Well Condition] is the operational state of a well component relative to the Role [Well Role]._
* [WellFluidDirection.1.0.0](reference-data/WellFluidDirection.1.0.0.md) &mdash; _Fluid Direction [Well Fluid Direction] is the flow direction of the wellhead stream. The facet value can change over the life of the well._
* [WellheadConnection.1.0.0](reference-data/WellheadConnection.1.0.0.md) &mdash; _Current wellhead connection_
* [WellInterestType.1.0.0](reference-data/WellInterestType.1.0.0.md) &mdash; _Well Business Interest [Well Interest Type] describes whether a company currently considers a well entity or its data to be a real or planned asset, and if so, the nature of and motivation for that company's interest._
* [WellLogSamplingDomainType.1.0.0](reference-data/WellLogSamplingDomainType.1.0.0.md) &mdash; _The reference type for the well log, e.g. the domain of the reference curve. The most common value is Depth but it can also be calendar time, e.g. TimePast-1970-01-01 or SeismicTwoWayTravelTime._
* [WellProductType.1.0.0](reference-data/WellProductType.1.0.0.md) &mdash; _Product Type [Well Product Type] is the physical product(s) that can be attributed to any well component._
* [WellRole.1.0.0](reference-data/WellRole.1.0.0.md) &mdash; _Role [Well Role] is the current purpose, whether planned or actual. If there are multiple Roles among a well’s components, the well may be assigned the facet value with the highest significance. The value of Role may change over the Life Cycle._
* [WellSiteProductType.1.0.0](reference-data/WellSiteProductType.1.0.0.md) &mdash; _Type of product produced in context of the well site._
* [WellStatusSummary.1.0.0](reference-data/WellStatusSummary.1.0.0.md) &mdash; _Identifies the status of a well component in a way that may combine and-or summarize concepts found in other status facets. For example, a Well Status Summary of Gas Injector Shut-in, which contains commonly desired business information, combines concepts from Product Type, Fluid Direction, and Condition._
* [WellTechnologyApplied.1.0.0](reference-data/WellTechnologyApplied.1.0.0.md) &mdash; _Well technology benchmarking categories, e.g. Coil tubing, Hammer drilling, etc._
* [WordFormatType.1.0.0](reference-data/WordFormatType.1.0.0.md) &mdash; _Reference data for primitive data format types which describe the computer interpretation of a storage word, such as Integer, Float._
* [WorkflowPersonaType.1.0.1](reference-data/WorkflowPersonaType.1.0.1.md) &mdash; _Name of the role or personas that the record is technical assurance value is valid or not valid for._
* [WorkflowUsageType.1.0.1](reference-data/WorkflowUsageType.1.0.1.md) &mdash; _Describes the workflows that the technical assurance value is valid or not valid for._

---

[Back to TOC](#TOC)

## "type" Schemas

Total number of schemas in this group-type: 1
* [Type.1.0.0](type/Type.1.0.0.md) &mdash; _The generic type entity._

---

[Back to TOC](#TOC)

## "work-product-component" Group-Type Schemas

Total number of schemas in this group-type: 68

&rarr; [Usage Guide documentation for group type `work-product-component`, Chapter 2.4 Work Product Component](../Guides/Chapters/02-GroupType.md#24-work-product-component)

* [Activity.1.4.0](work-product-component/Activity.1.4.0.md) &mdash; _Instance of a given activity_
* [AquiferInterpretation.1.2.0](work-product-component/AquiferInterpretation.1.2.0.md) &mdash; _An interpretation of a RockVolumeFeature as water-bearing rocks_
* [CementJob.1.0.0](work-product-component/CementJob.1.0.0.md) &mdash; _An actual single cement job post-job report/description/summary._
* [ColumnBasedTable.1.2.0](work-product-component/ColumnBasedTable.1.2.0.md) &mdash; _A ColumnBasedTable is a set of columns, which have equal length (data.ColumnSize). Columns have a Property Kind, UnitOfMeasure and Facet. There are KeyColumns (index columns) and Columns (for look-up values). Examples are KrPc, PVT and Facies tables._
* [DataQuality.2.0.0](work-product-component/DataQuality.2.0.0.md) &mdash; _This is used to store the result from a run of a Data Quality Metric Evaluation engine. Captures summary information, such as which rule-set(s) and rule(s) have been used, when this was run and by whom. Detailed results may be associated with a dataset._
* [Document.1.2.0](work-product-component/Document.1.2.0.md) &mdash; _A document can be any document that is required to be stored in an electronic format. Examples of this could be daily drilling reports, drilling schematics, or material quality analysis reports._
* [EarthModelInterpretation.1.2.0](work-product-component/EarthModelInterpretation.1.2.0.md) &mdash; _A single, consistent interpretation of an entire earth model._
* [FaultInterpretation.1.2.0](work-product-component/FaultInterpretation.1.2.0.md) &mdash; _Geologic information associated to fault-related objects  (marker, fault sticks, modeled objects like triangulated surface)_
* [FaultSystem.1.4.0](work-product-component/FaultSystem.1.4.0.md) &mdash; _A set of picked faults. In the earth modeling domain this entity corresponds to a PersistedCollection containing GenericRepresentation or SeismicFault items._
* [FluidBoundaryInterpretation.1.2.0](work-product-component/FluidBoundaryInterpretation.1.2.0.md) &mdash; _FluidBoundary information  associated to Fluid boundary-related objects  (planes, triangulated surfaces)_
* [FormationIntegrityTest.1.2.0](work-product-component/FormationIntegrityTest.1.2.0.md) &mdash; _A downhole pressure test performed in open hole to measure formation strength._
* [GenericImage.1.2.0](work-product-component/GenericImage.1.2.0.md) &mdash; _A generic image work-product-component, which associates an image dataset, typically a JPEG, PNG or TIFF file to a master-data or work-product-component item. GenericImage should not be used for geo-referenced images or core images, which have their own dedicated types._
* [GenericProperty.1.2.0](work-product-component/GenericProperty.1.2.0.md) &mdash; _The reservoir property representation record, derived from the RESQML AbstractProperty. In RESQML, all subsurface or surface values tied to specific topological locations (or IndexableElements) in a model are carried by any concrete data object that derives from abstract property (contained in the properties package) attached to one or more representations. A representation can have several properties and provides the indexable elements for these lists of values (for more information see IndexableElement)._
* [GenericRepresentation.1.2.0](work-product-component/GenericRepresentation.1.2.0.md) &mdash; _1D or 2D representations of Geologic Objects such as fault sticks, horizon surfaces, etc._
* [GeobodyBoundaryInterpretation.1.2.0](work-product-component/GeobodyBoundaryInterpretation.1.2.0.md) &mdash; _Geologic information associated to geobody boundary-related objects  (marker, seismic picks, modeled objects like triangulated surface)_
* [GeobodyInterpretation.1.2.0](work-product-component/GeobodyInterpretation.1.2.0.md) &mdash; _One of potentially many geobody interpretations as a single consistent description of a local rock volume feature. An interpretation is subjective and very strongly tied to the intellectual activity of the project team members._
* [GeologicUnitOccurrenceInterpretation.1.2.0](work-product-component/GeologicUnitOccurrenceInterpretation.1.2.0.md) &mdash; _Interpretation of a sequence of geologic units actually observed (interpreted)  along or inside a representation, the representation can be •	1D such as a well or an arbitrary line•	2D like a cross section•	3D like a entire model or a group of fault blocksIt is typically based on a stratigraphic column rank but can include more units (example intrusive bodies), duplicated units (repeated sequence along a well or lines), or less units (Eroded or non-deposited).An ordering criteria indicates the reason for the order (age, apparent depth or measured depth)._
* [GeoReferencedImage.1.3.0](work-product-component/GeoReferencedImage.1.3.0.md) &mdash; _An image representation which contains a coordinate reference system or relates the image map or aerial photo image to a coordinate reference system. With this reference it is possible to compute world coordinates for each image pixel position. The mapping from pixel to world coordinates is often provided by companion file, a so-called world file, see: https://en.wikipedia.org/wiki/World_file._
* [GpGridRepresentation.1.2.0](work-product-component/GpGridRepresentation.1.2.0.md) &mdash; _General Purpose Grid. This Grid is the only one to be able to mix different grid representations (ijk, unstructured column layer, unstructured) into a single one without having to use grid refinement._
* [GridConnectionSetRepresentation.1.2.0](work-product-component/GridConnectionSetRepresentation.1.2.0.md) &mdash; _A list of cell (and optionally local face) connections in a grid._
* [HorizonInterpretation.1.2.0](work-product-component/HorizonInterpretation.1.2.0.md) &mdash; _Geologic information associated to horizon-related object types (marker, seismic picks, modeled objects etc…)_
* [IjkGridNumericalAquiferRepresentation.1.2.0](work-product-component/IjkGridNumericalAquiferRepresentation.1.2.0.md) &mdash; _A numerical aquifer representation defines the geometry of the aquifer as IJK grid cell indices._
* [IjkGridRepresentation.1.2.0](work-product-component/IjkGridRepresentation.1.2.0.md) &mdash; _Definition of a collection of hexahedra which are organized and indexable by means of 3 (almost orthogonal) directions and called I, J and K._
* [LocalBoundaryFeature.1.2.0](work-product-component/LocalBoundaryFeature.1.2.0.md) &mdash; _An interface between two geological objects, such as horizons and faults in the scope of a model. It is a surface object. The scope can be widened by establishing a relationship to a master-data--BoundaryFeature instance._
* [LocalModelCompoundCrs.1.2.0](work-product-component/LocalModelCompoundCrs.1.2.0.md) &mdash; _This WPC intends to be a placeholder for storing metadata about the CRS in a Reservoir study. No attribute is present yet but could be added in next releases. The main intent is for now to be able to reference the same CRS (whatever how it is defined) from several representations._
* [LocalModelFeature.1.2.0](work-product-component/LocalModelFeature.1.2.0.md) &mdash; _A LocalModelFeature is an explicit description of the relationships between geologic features such as rock volume features (e.g. stratigraphic units, geobodies, phase unit) and boundary features (e.g., genetic, tectonic, and fluid boundaries)._
* [LocalRockVolumeFeature.1.2.0](work-product-component/LocalRockVolumeFeature.1.2.0.md) &mdash; _A volume of rock that is identified based on some specific attribute, like its mineral content or other physical characteristic. It exists typically in the scope of a model, can be associated with a master-data--RockVolumeFeature for regional correlations._
* [NotionalSeismicLine.1.2.0](work-product-component/NotionalSeismicLine.1.2.0.md) &mdash; _The set of geometries comprising a full seismic transect (referenced through parent-child relationships).  This entity encompasses the concept of a logical processed line.  The parts comprising it cover things like extensions and boundary crossings.  It is largely a data management object to help collect all the geometries pertaining to a transect.  It is not needed for interpretation.  The universal WPC Name property is essential for describing the principal, preferred line name for the full transect._
* [PersistedCollection.1.2.0](work-product-component/PersistedCollection.1.2.0.md) &mdash; _A persisted collection of objects ingested in the data platform. The collection can aggregate objects of different nature, including master data, work-product-components and reference data. A PersistedCollection can also contain other PersistedCollection(s)._
* [PlannedLithology.1.2.0](work-product-component/PlannedLithology.1.2.0.md) &mdash; _Describes the sequence of expected lithologic intervals for the Wellbore_
* [PPFGDataset.1.2.0](work-product-component/PPFGDataset.1.2.0.md) &mdash; _Pore Pressure and Fracture (Pressure) Gradient (PPFG) data describes the predicted (Pre-drill) and actual (Post-drill) depth-related variations in overburden stress, pore pressure, fracture pressure and minimum principal stress within a wellbore and conveys the range of uncertainty in these values given various plausible geological scenarios. PPFG predictions are fundamental inputs for well design and construction and estimates of pore and fracture pressure are typically provided to the well planning and execution teams._
* [ProcessedInSAR.1.2.0](work-product-component/ProcessedInSAR.1.2.0.md) &mdash; _Interferometric Synthetic Aperture Radar (InSAR) is a representation of surface or ground deformation from satellite radar image data over time_
* [ReservoirCompartmentInterpretation.1.2.0](work-product-component/ReservoirCompartmentInterpretation.1.2.0.md) &mdash; _A portion of a reservoir rock which is differentiated laterally from other portions of the same reservoir stratum. This differentiation could be due to being in a different fault block or a different channel or other stratigraphic or structural aspect. A reservoir compartment may or may not be in contact with other reservoir compartments._
* [ReservoirEstimatedVolumes.1.0.0](work-product-component/ReservoirEstimatedVolumes.1.0.0.md) &mdash; _Details on hydrocarbons estimated in place or estimated ultimate technical recoverables at some reservoir entity level. The scope is given by the related ParentObjectID, which is either a Field, Reservoir or ReservoirSegment._
* [ReservoirModelScenario.1.0.0](work-product-component/ReservoirModelScenario.1.0.0.md) &mdash; _Represents a comprehensive set of objects – aiming to represent a specific model hypothesis from a real studied reservoir context_
* [RockFluidOrganizationInterpretation.1.2.0](work-product-component/RockFluidOrganizationInterpretation.1.2.0.md) &mdash; _A collection of RockFluid unit interpretations which are part of a same organization i.e. which are inter related._
* [RockFluidUnitInterpretation.1.2.0](work-product-component/RockFluidUnitInterpretation.1.2.0.md) &mdash; _A type of rock fluid feature-interpretation , this class identifies a rock fluid feature by its phase._
* [RockImage.1.3.0](work-product-component/RockImage.1.3.0.md) &mdash; _An image taken of a rock sample such as a core, sidewall core or thin section slide. An image could be a photograph, scan, etc representing a visual representation of the rock sample._
* [RockSampleAnalysis.1.3.0](work-product-component/RockSampleAnalysis.1.3.0.md) &mdash; _The meta-data about a rock sample analysis related to core or outcrop rock samples._
* [SealedSurfaceFramework.1.2.0](work-product-component/SealedSurfaceFramework.1.2.0.md) &mdash; _Sealed structural model representations associated to geometric elements such as faults, horizons, and intrusions on a scale of meters to kilometers._
* [SealedVolumeFramework.1.2.0](work-product-component/SealedVolumeFramework.1.2.0.md) &mdash; _Sealed volume model representations associated to geometric elements such as faults, horizons, and intrusions on a scale of meters to kilometers._
* [SeismicAcquisitionDocuments.1.1.0](work-product-component/SeismicAcquisitionDocuments.1.1.0.md) &mdash; _Files produced during the course of Seismic Acquisition, including observer logs, source and receiver information tables, and unprocessed navigation._
* [SeismicBinGrid.1.3.0](work-product-component/SeismicBinGrid.1.3.0.md) &mdash; _A representation of the surface positions for each subsurface node in a set of processed trace data work product components with common positions.  Different sampling (spacing) and extents (ranges) in the trace data may be handled by the same bin grid._
* [SeismicFault.1.2.0](work-product-component/SeismicFault.1.2.0.md) &mdash; _A representation of a single fault picked on the basis of seismic data. The record carries information about the seismic geometry context. It can be part of an UnsealedSurfaceFramework._
* [SeismicFieldTraceData.1.1.0](work-product-component/SeismicFieldTraceData.1.1.0.md) &mdash; _A logical dataset containing seismic traces. The traces are the original recordings, prior to processing._
* [SeismicHorizon.1.3.0](work-product-component/SeismicHorizon.1.3.0.md) &mdash; _A set of picks related to seismic processing geometry which define a surface.  The geometry used is referenced by the Interpretation Project._
* [SeismicLineGeometry.1.2.0](work-product-component/SeismicLineGeometry.1.2.0.md) &mdash; _The 2D processing geometry of a 2D seismic line.  This is not the navigation (acquisition surface geometry). The fully sampled geometry is contained in the work product component's file.  This shows the relationship between CMP, X, Y, and station label. The ends and bends version for mapping purposes is in the work product component's spatial area.  The Name universal property is essential for describing the Line Name._
* [SeismicTraceData.1.5.1](work-product-component/SeismicTraceData.1.5.1.md) &mdash; _A single logical dataset containing seismic samples._
* [SoilGasMonitoring.1.1.0](work-product-component/SoilGasMonitoring.1.1.0.md) &mdash; _Soil Gas Monitoring is a type of environmental monitoring. Environment monitoring consists of tools, techniques and processes designed to observe an environment and characterise its quality for the purpose of accurately quantifying the impact an activity has on an environment. Other environmental monitoring types or techniques include air, water, contamination and erosion monitoring. And data is typically comprised of baseline and subsequent temporal data sets._
* [StratigraphicColumn.1.2.0](work-product-component/StratigraphicColumn.1.2.0.md) &mdash; _Representation describing the vertical location of rock units in a particular area_
* [StratigraphicColumnRankInterpretation.1.3.0](work-product-component/StratigraphicColumnRankInterpretation.1.3.0.md) &mdash; _A global hierarchy containing an ordered list of stratigraphic unit interpretations_
* [StratigraphicUnitInterpretation.1.2.0](work-product-component/StratigraphicUnitInterpretation.1.2.0.md) &mdash; _One of potentially many boundary interpretations as a single consistent description of a local boundary feature. An interpretation is subjective and very strongly tied to the intellectual activity of the project team members._
* [StructuralOrganizationInterpretation.1.2.0](work-product-component/StructuralOrganizationInterpretation.1.2.0.md) &mdash; _Structural Model Interpretations related to geometric elements such as faults, horizons, and intrusions on a scale of meters to kilometers._
* [SubRepresentation.1.2.0](work-product-component/SubRepresentation.1.2.0.md) &mdash; _An ordered list of indexable elements and/or indexable element pairs of existing representations_
* [TimeSeries.1.2.0](work-product-component/TimeSeries.1.2.0.md) &mdash; _Stores an ordered list of times, for example used for time-dependent properties (saturation) or geometries (varying reservoir geometry through time)._
* [TubularAssembly.1.3.0](work-product-component/TubularAssembly.1.3.0.md) &mdash; _Well Tubular data contains information on the tubular assemblies and their components for the well, wellbore, or wellbore completion (as appropriate). The tubulars can be tubing, casing or liners or other related equipment which is installed into the well. Tubulars can also be equipment which is lowered into the well in the context of drilling, which is then pulled back out._
* [TubularComponent.1.3.0](work-product-component/TubularComponent.1.3.0.md) &mdash; _Well Tubular data contains information on the tubular assemblies and their components for the well, wellbore, or wellbore completion (as appropriate). The tubulars can be tubing, casing or liners or other related equipment which is installed into the well. Tubulars can also be equipment which is lowered into the well in the context of drilling, which is then pulled back out._
* [TubularExternalComponent.1.1.0](work-product-component/TubularExternalComponent.1.1.0.md) &mdash; _An External Component aka Jewellery is any equipment attached to the outside of a tubular assembly. Examples include Casing Centralizers or Scratchers, Friction Reduction Devices for a Drillstring, Clamps for Umbilical Lines._
* [TubularUmbilical.1.2.0](work-product-component/TubularUmbilical.1.2.0.md) &mdash; _An umbilical is any control, power or sensor cable or tube run through an outlet on the wellhead down to a particular receptacle on a downhole component (power or hydraulic line) or simply to a specific depth (sensors). Examples include Gas lift injection tube, Subsea valve control line, ESP power cable, iWire for external gauges, external Fiber Optic Sensor cable. Umbilicals are run outside of the casing or completion assembly and are typically attached by clamps. Umbilicals are run in hole same time as the host assembly. Casing Umbilicals may be cemented in place e.g. Fiber Optic._
* [UnsealedSurfaceFramework.1.3.0](work-product-component/UnsealedSurfaceFramework.1.3.0.md) &mdash; _Unsealed structural model representations associated to geometric elements such as faults, horizons, and intrusions on a scale of meters to kilometers._
* [UnstructuredColumnLayerGridRepresentation.1.2.0](work-product-component/UnstructuredColumnLayerGridRepresentation.1.2.0.md) &mdash; _Definition of a collection of polyhedra which are only organized by column._
* [UnstructuredGridRepresentation.1.2.0](work-product-component/UnstructuredGridRepresentation.1.2.0.md) &mdash; _Definition of a collection of polyhedra which are not organized in any dimension._
* [VelocityModeling.1.3.0](work-product-component/VelocityModeling.1.3.0.md) &mdash; _An earth model describing seismic velocities._
* [VoidageGroupInterpretation.1.2.0](work-product-component/VoidageGroupInterpretation.1.2.0.md) &mdash; _A group of several reservoir compartments which can be associated to RockFluidOrganisationInterpretations and/or to GeologicUnitOrganizationInterpretations._
* [WellboreIntervalSet.1.2.0](work-product-component/WellboreIntervalSet.1.2.0.md) &mdash; _Define the geologic unit (including stratigraphic units) or fluid intervals along the wellbore, independent or based on markers  (defined in one or several WellboreMarkerSets)._
* [WellboreMarkerSet.1.4.0](work-product-component/WellboreMarkerSet.1.4.0.md) &mdash; _Wellbore Markers identify the depth in a wellbore, measured below a reference elevation, at which a person or an automated process identifies a noteworthy observation, which is usually a change in the rock that intersects that wellbore. Formation Marker data includes attributes/properties that put these depths in context. Formation Markers are sometimes known as picks or formation tops._
* [WellboreTrajectory.1.3.0](work-product-component/WellboreTrajectory.1.3.0.md) &mdash; _Work Product Component describing an individual instance of a wellbore trajectory data object. Also called a deviation survey, wellbore trajectory is data that is used to calculate the position and spatial uncertainty of a planned or actual wellbore in 2-dimensional and 3-dimensional space._
* [WellLog.1.4.0](work-product-component/WellLog.1.4.0.md) &mdash; _A well log is a data type that correlates a particular measurement or multiple measurements in a wellbore against depth and/or time within that wellbore. When plotted visually, well logs are typically long line graphs (called "curves") but may sometimes be discrete points or intervals. This schema object is intended for digital well logs, not raster log files or raster calibration files, but may be used for the latter in the absence of a defined OSDU schema for these use cases._

---

[Back to TOC](#TOC)

## "work-product" Group-Type Schemas

Total number of schemas in this group-type: 1

&rarr; [Usage Guide documentation for group type `work-product`, Chapter 2.5 Work Product](../Guides/Chapters/02-GroupType.md#25-work-product)

* [WorkProduct.1.0.0](work-product/WorkProduct.1.0.0.md) &mdash; _A collection of work product components such as might be produced by a business activity and which is delivered to the data platform for loading._

---

[Back to TOC](#TOC)