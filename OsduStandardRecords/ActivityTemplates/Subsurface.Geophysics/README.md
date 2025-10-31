7


<a name="TOC"></a>
**Table of Contents**

[[_TOC_]]

# Seed to Surface Calculation ACTIVITY TEMPLATE and ACTIVITY

## 1. ACTIVITY TEMPLATES Name and Description

GENERIC NAME :   **_SeedToSurface_** 

USE CASE: By operating a Workflow of a set of ACTIVITY TEMPLATE and realizing the correspondant ACTIVITIES an user  generates a geospatial surface (e.g., seismic horizon) from a sparse set of seed points. This workflow is relevant for both 2D and 3D seismic trace data. 
It uses interpolation algorithms to create a dense grid honoring seismic signal features and optionally ties the surface to well tops. The resulting surface is used in depth conversion, structural framework building with faults, subsurface modeling with reservoir properties, derive volumetrics, and run other complex structural and/or stratigraphic interpretation workflows.Using Tabular data (columns of Values as in excel) is a very popular and generic way to carry Content Data values. 

To operate this generic Workflow we will need to separate it into 4 ACTIVITY TEMPLATE Use cases Today (and one more after for Persisted Collection of seismicFaults ingestion)


## 2. Overview DIAGRAM

![ACTIVITIES](./illustrations/OverviewDiagram.png)

## 3.Input


- Sparse seed points (interpreted horizon picks)
- Seismic trace volume (2D/3D)
- Optional fault polygons and bounding constraints
- Optional well markers for surface tying if the interpretation is in depth domain
- Interpolation algorithm (e.g., Convergent, Zooraster)
- Signal feature adherence (e.g., peak/trough)
- Smoothing parameters

## 4. Operations

- Interpretation of seed points from seismic data
- Selection of interpolation algorithm
- Surface triangulation and gridding
- Application of signal feature constraints
- Optional smoothing
- Optional fault and polygon constraints
- Optional well top tying

## 5. I/O Parameters & Default Values

|   |   |   |   |   |

| Parameter   | Type  |  Exist in OSDU Y/N   |Default   | Description  |
|---|---|---|---|---|
|SeedPoints as Content   | Array:  | **_YES_** as Dataset or R DDMS link to SeismicHorizon:  | Required  |Sparse Horizon picks:   |
|ProjectWorkspace of Type Seismic Interpretation  | Array:  | **_NOT EXISTING Today_** but In discussion  | Required  |grouping concept   |
|  SeismicVolume |  string | **_YES_** in tracedata  | Required   | Reference seismic volume  |
| InterpolationAlgorithm  | string  | **_YES and NO_** Calculation Method in ReferenceData but need to be enriched by reference data types in Data Definition sessions  | "Convergent"   | Algorithm used for surface generation
| SignalFeature  | String  |  **_NO_** Must Be defined in reference data during DD sessions  |  "peak" | Feature adhered to during interpolation  |
| Smoothing  | Boolean   | just a Boolean parameter which must Be defined in reference data during DD sessions   | optional  |Whether surface smoothing is applied
| FaultConstraints  |  array | **_NO_** Must Be defined in reference data during DD sessions | optional   |Fault polygons to constrain surface   |
| BoundingPolygon  | array  | **_NO_** (in OSDU) Exists as PolylineSetRepresentation of CulturalFeature in RDDMS RESQML V2.2| optional  | Bounding area for surface generation  |
| WellMarkers  | array  | **_YES_** (in OSDU) WellBoremarkerSet (for one WellBore). Note : A persistentCollection of wellBoremarkerset should be used to have a group of WellTops **_    YES_** in R DDMS Resqml V2.2 all   “marker Boundary” can be linked to an HorizonInterpretation and the content will be a pointsetRepresentation | optional   | Well Formation tops used for surface tying  |



---

[Back to TOC](#TOC)




## 6. ACTIVITY TEMPLATE JSON Instances

### 6.1 USE CASE 0 : Ingest in an OSDU Platform seed information about picked Horizon.

**_User story :_**


A Project Workspace of Type SeismicInterpretation (Classified as an EPIC in the Capability_portofolio)  has a grouping concept WPC Document   which contains Seismic TraceData (2D and 3D Seismic) and seismicBingrids associated.

Using the information contained into this Grouping Concept, the user  did an Horizon Picking in a 2D or 3D seismic traceData. At the end of this “previously operated” Activity  the user will ask the Application to generate a set of ASCII files containing seed Data organized as Inline,Xline,X,Y,Z/TWT in Columns for some Horizons.

At this step this  WPC grouping concept does not contain any Horizon information, just some catalog WPC and seismicTraceData Content as seismicDDMS entities.
The Export format of these Horizon and their seed could be “EarthVision grid (ASCII), Charisma3D interpretationLines, KingdomInterpretationLines, Seisworks 3D interpretation 

![ACTIVITIES](./illustrations/Examples_of_seed_export_format.png)

**_To operate with this information (an be able to use the data content) an “ingestion” ACTIVITY TEMPLATE need to be operated._**


For each seed, 5 entities OSDU  need to be ingested in the catalog by the end user : an Horizon Feature, an Horizon Interpretation and a SeismicHorizon first. The “seed dataset” (as presented before) needs to be ingested in the storage area with a specific RecordID and “described” By a Dataset TabularData.json object and a Master ColumnBasedTableTemplate which  should be added

In fact these last entities (Dataset Tabulardata.json and Master ColumnBasedTable-Template) can be defined previously by the OSDU platform for a finite list of these dataset standards. To operate, the existing Dataset Search API must be enriched by 3 to 5 end points and delivered with the OSDU core SDK (process started) to explore the Values recorded in the dataset.

This method allows to start from concrete ASCII files which are already used everyDays to exchange seed’s Values between existing application and populate storage record and catalog with necessary components.  The applications are able today to deliver these "de facto standard" files.
The role of the “Ingest seed information about Horizon in a OSDU Platform” ACTIVITY  is to provide the corresponding WPCs , dataset and master data as meta data and content for the Horizon Simple Seed to surface Calculation ACTIVITY.

[ACTIVITY_TEMPLATE_INSTANCE_USE_CASE_0](./JsonPayloads/A_TEMPLATE_USECASE_0_IMPORT.json)

---

[Back to TOC](#TOC)


### 6.2 USE CASE 1 : Horizon Simple Seed to surface Calculation.

**_User story :_**

In a “ProjectWorkspace of Type SeismicInterpretation” The user will query available Horizon Feature in the OSDU Catalog and choose one HorizonInterpretation and one SeismicHorizon containing a link to a Dataset TabularData on which the seed was delivered. 

Then, he will realize a modeling of the Horizon surface by using a estimation algorithm and provides it as an other Representation of the same HorizonInterpretation. This Representation can be  a seismicHorizon or a genericRepresentation with a link to content data (an ASCII file Dataset plus TabularData.json)  or in an Horizon Interpretation and a Representation (Grid2d or TriangulatedSet) in a R DDMS dataspace.  

 [ACTIVITY_TEMPLATE_INSTANCE_USE_CASE_1](./JsonPayloads/A_TEMPLATE_USECASE_1_SIMPLE_SURFACE_CALCULATION.json)

This includes details on INPUT and OUTPUT. These INPUT and OUTPUT will be filled up during the execution of this ACTIVITY TEMPLATE instance , stored at the end of the process in an Activity (Instance) which could be considered as a log of these operations. This will ensure traceability and reproductibility.

**_Question to Abhi ? : why the seismic Volume is required on your side ? is it to associate the SeismicTrace, SeismicBingrid to the seismicHorizon ? This is already known If the two previous Activity input were conducted . In Fact , it is nor necessary to add here the seismic Volume because all this information is already accessible from  the seismicHorizon._**


---

[Back to TOC](#TOC)


### 6.3 USE CASE 2 : Horizon Simple Seed to surface Calculation bounded by a Polygon.

**_User story :_**

In a “ProjectWorkspace of Type SeismicInterpretation” The user will query available Horizon Feature in the OSDU Catalog and choose one HorizonInterpretation and one SeismicHorizon containing a link to a Dataset TabularData on which the seed was delivered. 

Then, he will realize a modeling of the Horizon surface by using a estimation algorithm inside the limit of an Horizontal 2D Polygon and provides it as another Representation of the same HorizonInterpretation. This Represenation can be another seismicHorizon or another genericRepresentation with a link to content data (an ASCII file Dataset plus TabularData.json)  or in an Horizon Interpretation and an Representation (Grid2d or TriangulatedSet) in a R DDMS dataspace. 

 [ACTIVITY_TEMPLATE_INSTANCE_USE_CASE_2](./JsonPayloads/A_TEMPLATE_USECASE_2_SURFACE_CALCULATION_BOUNDED_BY_POLYGON.json)

**_IMPORTANT Note : We do not have a way to define an horizontal 2D Bolygon in the OSDU model know and we need to know how we wil Represent it as content Data._**



---

[Back to TOC](#TOC)


### 6.4 USE CASE 3 : Horizon Simple Seed to surface Calculation bounded by a Polygon and constraint by fault's picks.

**_User story :_**

In a “ProjectWorkspace of Type SeismicInterpretation” The user will query available Horizon Feature in the OSDU Catalog and choose one HorizonInterpretation and one SeismicHorizon containing a link to a Dataset TabularData on which the seed was delivered. 

Then, he would like to realize a modeling of the Horizon surface by using a estimation algorithm inside the limit of an Horizontal 2D Polygon constrainted by fault picks.

**_IMPORTANT Note ! For the time being we do not have a precise way to describe SeismicFault Content Data. what could be the Representation used as input to constraint the surface estimation modeling algorithm and how (which Dataset). A proposal could be to define a SeismicFault Collection and define a say to capture these informations ( E.g a Column basedTable delivered for each SeismicFault). But these information must be discussed and accepted during some data definition sessions._**


As we did with the seismicHorizon we MUST insure the import of the SeismicFault content and associate them into a Collection of "Homogeneous" SeismicFault Set before starting the USE 4 ACtivity Template execution. 

After, a "simple" seismicFault Collection could be used as an one of the inputs of the Activity Template (as presented after) 

The result of the operation realize by this Activity Template will be also producing another seismicHorizon or another genericRepresentation with a link to content data (an ASCII file Dataset plus TabularData.json)  or in an Horizon Interpretation and an Representation (Grid2d or TriangulatedSet) in a R DDMS dataspace. 


 [ACTIVITY_TEMPLATE_INSTANCE_USE_CASE_3](./JsonPayloads/A_TEMPLATE_USECASE_3_SURFACE_CALCULATION_BOUNDED_BY_POLYGON%20AND%20CONSTRAINT%20BY%20FAULTS.jsonA_TEMPLATE_USECASE_3_SURFACE_CALCULATION_BOUNDED_BY_POLYGON_AND_CONSTRAINT_BY_FAULTS.json)


---

[Back to TOC](#TOC)
