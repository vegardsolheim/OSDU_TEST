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
| **RESQML**                                                                                                            | **OSDU**                                                                                                                 |
| obj_CategoricalProperty obj_ContinuousProperty obj_DiscreteProperty                                                   | [GenericProperty](../../E-R/work-product-component/GenericProperty.1.0.0.md)                                             |
| obj_FaultInterpretation                                                                                               | [FaultInterpretation](../../E-R/work-product-component/FaultInterpretation.1.0.0.md)                                     |
| obj_GeneticBoundaryFeature obj_OrganizationFeature                                                                    | [LocalBoundaryFeature](../../E-R/work-product-component/LocalBoundaryFeature.1.0.0.md)                                   |
| obj_GridConnectionSetRepresentation                                                                                   | [GridConnectionSetRepresentation](../../E-R/work-product-component/GridConnectionSetRepresentation.1.0.0.md)             |
| obj_HorizonInterpretation                                                                                             | [HorizonInterpretation](../../E-R/work-product-component/HorizonInterpretation.1.0.0.md)                                 |
| obj_IjkGridRepresentation                                                                                             | [IjkGridRepresentation](../../E-R/work-product-component/IjkGridRepresentation.1.0.0.md)                                 |
| obj_LocalDepth3dCrsobj_LocalTime3dCrs                                                                                 | [LocalModelCompoundCrs](../../E-R/work-product-component/LocalModelCompoundCrs.1.0.0.md)                                 |
| obj_StratigraphicUnitFeature                                                                                          | StratigraphicUnitFeature    does not exist, instead StratigraphicUnitInterpretation?                                     |
| obj_PolylineRepresentation obj_PolylineSetRepresentation obj_PointSetRepresentation obj_TriangulatedSetRepresentation | [GenericRepresentation](../../E-R/work-product-component/GenericRepresentation.1.0.0.md)                                 |
| obj_PropertySet obj_RepresentationSetRepresentation                                                                   | [PersistedCollection](../../E-R/work-product-component/PersistedCollection.1.0.0.md)                                     |
| obj_StratigraphicColumn                                                                                               | [StratigraphicColumn](../../E-R/work-product-component/StratigraphicColumn.1.0.0.md)                                     |
| obj_StratigraphicColumnRankInterpretation                                                                             | [StratigraphicColumnRankInterpretation](../../E-R/work-product-component/StratigraphicColumnRankInterpretation.1.1.0.md) |
| obj_StratigraphicUnitInterpretation                                                                                   | [StratigraphicUnitInterpretation](../../E-R/work-product-component/StratigraphicUnitInterpretation.1.0.0.md)             |
| obj_StringTableLookup                                                                                                 | [ColumnBasedTable](../../E-R/work-product-component/ColumnBasedTable.1.0.0.md)                                           |
| obj_SubRepresentation                                                                                                 | [SubRepresentation](../../E-R/work-product-component/SubRepresentation.1.0.0.md)                                         |
| obj_TimeSeries                                                                                                        | [TimeSeries](../../E-R/work-product-component/TimeSeries.1.0.0.md)                                                       |


[Worked Examples](../../Examples/WorkedExamples/Reservoir%20Data/README.md).

---

## Links

1. Return to the [Beginning of the Chapter](#TOC)
2. Next Chapter: [Appendix A References](90-References.md)
3. Browse to the [Schema Usage Guide Table of Contents](../README.md)

---
