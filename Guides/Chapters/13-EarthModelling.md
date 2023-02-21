<a name="TOC"></a> Previous Chapter: [12 Rock and Fluid Sample Analysis](12-RockAndFluidSampleAnalysis.md)

[[_TOC_]]

# 13 Earth Modelling (Static Subsurface Model Data, Geomodelling)

Predictive subsurface modelling workflows require handling of a variety of datatypes such as seismic interpretations, well markers, structural models, 2D and 3D grids with associated properties. A common characteristic of these data is that they are related and organized in hierarchies such as stratigraphic columns. Maintaining these relationships is crucial when persisting and exchanging such data.

The *RESQML* standard developed originally by the Energistics consortium provides the data model and API to represent data relevant for the reservoir domain. A mapping of meta-data between RESQML objects  and OSDU types has been established, and is used to generate the manifest for general search indexing.

For optimized handling of RESQML-formatted subsurface data, the Reservoir
DDMS (https://community.opengroup.org/osdu/platform/domain-data-mgmt-services/reservoir) supports ingestion, storage and consumption via ETP and REST APIS, and RESQML files. While ETP is a fast web-socket-based protocol enabling deep query, a REST wrapper API is provided for convenience.

## 13.1 The RESQML conceptual data model

RESQML delivers a "knowledge hierarchy" to organize data and transform it into knowledge. OSDU types conating RESQML data carry the repsective term in their name, such as the WPC "HorizonInterpretation".

| **The RESQML conceptual data model**         |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
|----------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Construct/Term**                           | **Definition**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| Feature                                      | Something that has physical existence at some point during the exploration, development, production, or abandonment of a reservoir. For example: It can be a boundary, a rock volume, a basin area, but also extends to a drilled well, a drilling rig, an injected or produced fluid, or a 2D, 3D, or 4D seismic survey. Features are divided into these categories: i) Geological, for objects that exist a priori, in the natural world, for example, rock formations and how they are positioned ii) Technical, for objects that exist by the actions of humans, for example, wells. |
| Interpretation (of a feature)                | RESQML uses the definition of David Gawith, which explains an interpretation as a single consistent description of a feature. An interpretation is subjective and very strongly tied to the intellectual activity of the project team members. The initial curiosity and reasoning of the people on the project team initiates the early pre-screening campaign (remote sensing, surveys). They make hypotheses that consist of as many interpretations as necessary to describe the features.                                                                                           |
| Representation (of a feature interpretation) | A digital description of a feature or an interpretation. For example, currently in RESQML, a horizon interpretation may be represented by a point set, a set of triangulated surfaces, or a set of orthogonal grids. A representation contains the topology and the geometry of the data objects.                                                                                                                                                                                                                                                                                        |
| Properties                                   | A property can be attached to any indexable element of any representation. Properties refer to semantic variables (for example, porosity, permeability, etc.) and the corresponding data values, which are recorded in arrays, which may be stored in HDF5 datasets.                                                                                                                                                                                                                                                                                                                     |

## 13.2 OSDU type mapping

| **Supported RESQML types and their WPC equivalents**                                                                  |                                                                                                                          |
|-----------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------|
| **RESQML 2.0.1**                                                                                                      | **OSDU**                                                                                                                 |
| obj_Activity                                                                                                          | [Activity](../../E-R/work-product-component/Activity.1.1.0.md)                                                           |
| obj_ActivityTemplate                                                                                                  | [ActivityTemplate](../../E-R/master-data/ActivityTemplate.1.0.0.md)                                                      |
| obj_BlockedWellboreRepresentation                                                                                     |                                                                                                                          |
| obj_BoundaryFeature                                                                                                   | [LocalBoundaryFeature](../../E-R/work-product-component/LocalBoundaryFeature.1.0.0.md)                                   |
| obj_BoundaryFeatureInterpretation                                                                                     |                                 |
| obj_CategoricalProperty obj_CommentProperty obj_ContinuousProperty obj_DiscreteProperty (if not on obj_WellboreFrameRepresentation)| [GenericProperty](../../E-R/work-product-component/GenericProperty.1.0.0.md)                          |
| obj_DeviationSurveyRepresentation                                                                                     | [WellboreTrajectory](../../E-R/work-product-component/WellboreTrajectory.1.1.0.md)                                       |
| obj_DoubleTableLookup                                                                                                 | [ColumnBasedTable](../../E-R/work-product-component/ColumnBasedTable.1.0.0.md)                                           |
| obj_EarthModelInterpretation                                                                                          | [EarthModelInterpretation](../../E-R/work-product-component/EarthModelInterpretation.1.0.0.md)                           |
| obj_FaultInterpretation                                                                                               | [FaultInterpretation](../../E-R/work-product-component/FaultInterpretation.1.0.0.md)                                     |
| obj_FluidBoundaryFeature                                                                                              | [LocalBoundaryFeature](../../E-R/work-product-component/LocalBoundaryFeature.1.0.0.md)                                   |
| obj_FrontierFeature                                                                                                   |                                    |
| obj_GenericFeatureInterpretation                                                                                      |                                    |
| obj_GeneticBoundaryFeature                                                                                            | [LocalBoundaryFeature](../../E-R/work-product-component/LocalBoundaryFeature.1.0.0.md)                                   |
| obj_GeobodyBoundaryInterpretation                                                                                     | [GeobodyBoundaryInterpretation](../../E-R/work-product-component/GeobodyBoundaryInterpretation.1.0.0.md)                 |
| obj_GeobodyFeature                                                                                                    | [LocalRockVolumeFeature](../../E-R/work-product-component/LocalRockVolumeFeature.1.0.0.md)                 |
| obj_GeobodyInterpretation                                                                                             | [GeobodyInterpretation](../../E-R/work-product-component/GeobodyInterpretation.1.0.0.md)                 |
| obj_GeologicUnitFeature                                                                                               | [LocalRockVolumeFeature](../../E-R/work-product-component/LocalRockVolumeFeature.1.0.0.md)                 |
| obj_Grid2dRepresentation (if representing a horizon feature on a seismic lattice)                                     | [SeismicHorizon](../../E-R/work-product-component/SeismicHorizon.1.1.0.md)                 |
| obj_Grid2dRepresentation (if representing a seismic lattice technical feature)                                        | [SeismicBinGrid](../../E-R/work-product-component/SeismicBinGrid.1.1.0.md)                 |
| obj_Grid2dRepresentation (if a general one)                                                                           | [GenericRepresentation](../../E-R/work-product-component/GenericRepresentation.1.1.0.md)                 |
| obj_GridConnectionSetRepresentation                                                                                   | [GridConnectionSetRepresentation](../../E-R/work-product-component/GridConnectionSetRepresentation.1.0.0.md)             |
| obj_HorizonInterpretation                                                                                             | [HorizonInterpretation](../../E-R/work-product-component/HorizonInterpretation.1.0.0.md)                                 |
| obj_IjkGridRepresentation                                                                                             | [IjkGridRepresentation](../../E-R/work-product-component/IjkGridRepresentation.1.0.0.md)                                 |
| obj_LocalDepth3dCrs obj_LocalTime3dCrs                                                                                | [LocalModelCompoundCrs](../../E-R/work-product-component/LocalModelCompoundCrs.1.0.0.md)                                 |
| obj_MdDatum                                                                                                           | [AbstractFacilityVerticalMeasurement](../../E-R/abstract/AbstractFacilityVerticalMeasurement.1.0.0.md)                  |
| obj_NonSealedSurfaceFrameworkRepresentation                                                                           | [UnsealedSurfaceFramework](../../E-R/work-product-component/UnsealedSurfaceFramework.1.0.0.md)                  |
| obj_OrganizationFeature                                                                                               | [LocalModelFeature](../../E-R/work-product-component/LocalModelFeature.1.0.0.md)                   |
| obj_StratigraphicUnitFeature                                                                                          | [LocalRockVolumeFeature](../../E-R/work-product-component/LocalRockVolumeFeature.1.0.0.md)                              |
| obj_PlaneSetRepresentation obj_PointSetRepresentation obj_TriangulatedSetRepresentation                               | [GenericRepresentation](../../E-R/work-product-component/GenericRepresentation.1.0.0.md)     |
| obj_PointsProperty                                                                                                    |                                 |
| obj_PolylineRepresentation (if representing a seismic line technical feature)                                         | [SeismicLineGeometry](../../E-R/work-product-component/SeismicLineGeometry.1.0.0.md)                 |
| obj_PolylineRepresentation (if a general one)                                                                         | [GenericRepresentation](../../E-R/work-product-component/GenericRepresentation.1.1.0.md)                 |
| obj_PolylineSetRepresentation (if representing a horizon feature on a seismic line)                                   | [SeismicHorizon](../../E-R/work-product-component/SeismicHorizon.1.1.0.md)                 |
| obj_PolylineSetRepresentation (if representing a fault feature on a seismic support)                                  | [SeismicFault](../../E-R/work-product-component/SeismicFault.1.0.0.md)                 |
| obj_PolylineSetRepresentation (if a general one)                                                                      | [GenericRepresentation](../../E-R/work-product-component/GenericRepresentation.1.1.0.md)                 |
| obj_PropertyKind                                                                                                      | [PropertyType](../../E-R/reference-data/PropertyType.1.0.0.md) |
| obj_PropertySet obj_RepresentationSetRepresentation                                                                   | [PersistedCollection](../../E-R/work-product-component/PersistedCollection.1.0.0.md)   |
| obj_RockFluidOrganizationInterpretation                                                                               | [obj_RockFluidOrganizationInterpretation](../../E-R/work-product-component/obj_RockFluidOrganizationInterpretation.1.0.0.md)|
| obj_RockFluidUnitFeature                                                                                              | [LocalRockVolumeFeature](../../E-R/work-product-component/LocalRockVolumeFeature.1.0.0.md)                            |
| obj_RockFluidUnitInterpretation                                                                                       | may be sometimes [GenericProperty](../../E-R/master-data/AquiferInterpretation.1.0.0.md)                                 |
| obj_SealedSurfaceFrameworkRepresentation                                                                              | [SealedSurfaceFramework](../../E-R/work-product-component/SealedSurfaceFramework.1.0.0.md)                              |
| obj_SealedVolumeFrameworkRepresentation                                                                               | [SealedVolumeFramework](../../E-R/work-product-component/SealedVolumeFramework.1.0.0.md)                              |
| obj_SeismicLatticeFeature                                                                                             |                                    |
| obj_SeismicLineFeature                                                                                                |                                    |
| obj_SeismicLineSetFeature                                                                                             |                                    |
| obj_StratigraphicColumn                                                                                               | [StratigraphicColumn](../../E-R/work-product-component/StratigraphicColumn.1.0.0.md)                                     |
| obj_StratigraphicColumnRankInterpretation                                                                             | [StratigraphicColumnRankInterpretation](../../E-R/work-product-component/StratigraphicColumnRankInterpretation.1.1.0.md) |
| obj_StratigraphicOccurrenceInterpretation                                                                             |                                    |
| obj_StratigraphicUnitFeature                                                                                          | [LocalRockVolumeFeature](../../E-R/work-product-component/LocalRockVolumeFeature.1.0.0.md)             |
| obj_StratigraphicUnitInterpretation                                                                                   | [StratigraphicUnitInterpretation](../../E-R/work-product-component/StratigraphicUnitInterpretation.1.0.0.md)             |
| obj_StreamlinesFeature                                                                                                |                                    |
| StreamlinesRepresentation                                                                                             |                                    |
| obj_StringTableLookup                                                                                                 | [ColumnBasedTable](../../E-R/work-product-component/ColumnBasedTable.1.0.0.md)                                           |
| obj_StructuralOrganizationInterpretation                                                                              | [StructuralOrganizationInterpretation](../../E-R/work-product-component/StructuralOrganizationInterpretation.1.0.0.md)   |
| obj_SubRepresentation                                                                                                 | [SubRepresentation](../../E-R/work-product-component/SubRepresentation.1.0.0.md)                                         |
| obj_TectonicBoundaryFeature                                                                                           | [LocalBoundaryFeature](../../E-R/work-product-component/LocalBoundaryFeature.1.0.0.md)                                   |
| obj_TimeSeries                                                                                                        | [TimeSeries](../../E-R/work-product-component/TimeSeries.1.0.0.md)                                                       |
| obj_UnstructuredGridRepresentation                                                                                    | [UnstructuredGridRepresentation](../../E-R/work-product-component/UnstructuredGridRepresentation.1.0.0.md)               |
| obj_WellboreFeature                                                                                                   | [Wellbore](../../E-R/master-data/Wellbore.1.0.0.md)                  |
| obj_WellboreFrameRepresentation                                                                                       | (MD values) part of [WellLog](../../E-R/work-product-component/WellLog.1.0.0.md)                  |
| obj_WellboreInterpretation                                                                                            |                 |
| obj_CategoricalProperty obj_CommentProperty obj_ContinuousProperty obj_DiscreteProperty (if on obj_WellboreFrameRepresentation)| (sample values) part of [WellLog](../../E-R/work-product-component/WellLog.1.0.0.md)                  |
| obj_WellboreMarkerFrameRepresentation                                                                                 | [WellboreMarkerSet](../../E-R/work-product-component/WellboreMarkerSet.1.2.1.md)                  |
| obj_WellboreTrajectoryRepresentation                                                                                  | [WellboreTrajectory](../../E-R/work-product-component/WellboreTrajectory.1.1.0.md)                                       |


[Worked Examples](../../Examples/WorkedExamples/Reservoir%20Data/README.md).

---

## Links

1. Return to the [Beginning of the Chapter](#TOC)
2. Next Chapter: [Appendix A References](90-References.md)
3. Browse to the [Schema Usage Guide Table of Contents](../README.md)

---
