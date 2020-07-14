[[_TOC_]]

# Geomatics OSDU 

The [two Use Cases](https://opensdu.slack.com/files/ULQSRA3CK/F016UGV5QUT/geomaticsusecase.docx)
(posted on Slack) are the foundation for this solution analysis. 
The proposal tries to sketch a short-term feasible implementation, which allows
an iterative development towards a more ideal implementation addressing the desires of 
the geomatics community.

# Use Case 1 - Global Map Visibility
#### Reference Diagram Use Case 1 
![GeomaticsUseCase1](./GeomaticsUseCase1.png)
## (UC1-2,3) Interactions with Geodetic Definitions Catalog API
After the initial ingestion (1), data have to be associated to a CRS reference
so that the persisted, original coordinates are well defined and ready for coordinate 
operations should they be required.

There is an enormous bandwidth of precision in the incoming data CRS definitions
reaching from just CRS names, EPSG numbers to exact definitions in modern exchange formats
(e.g. Energistics MLs, IOGP Pn/11).

The _Geodetic Definitions Catalog API_ can play a role in (2), (3) by supporting queries 
by name, EPSG codes and area of use. The standard contents is provided by IOGP's 
[EPSG GeoRepository API](https://apps.epsg.org/api/swagger/ui/index). Custom contents
is added by OSDU customers.

### Initial CRS Catalog schema
The initial minimal catalog structure is proposed in the 
[CoordinateReferenceSystem](../../E-R/reference-data/CoordinateReferenceSystem.1.0.0.md).

#### Class Diagram
![Class Diagram CRS](./CoordinateReferenceSystem.png)

The schema is inspired by the 
[projjson model](https://github.com/OSGeo/PROJ/blob/b16b966b7484efd74a7364bd455ed3015d1009d6/data/projjson.schema.json#L222) and the 
EPSG GeoRepository generic [CoordRefSystem](https://apps.epsg.org/api/swagger/ui/index#!/CoordRefSystem/CoordRefSystem_Export)
which supports any specialization of a CoordinateReferenceSystem. The naming 
is mostly taken from the GeoRepository API. The schema
includes all properties of the specializations but individual records will 
only hold the relevant values.

#### Some deviations and Justifications
* `BoundCoordRefSystem.BaseCoordRefSystem` &rarr; `BoundCoordRefSystem.SourceCoordRefSystem` <br/>using 
  ISO/projjson naming and leaving BaseCoordRefSystem free for the 
  geographic/geodetic CRS for projected CRSs
* Added `BoundCoordRefSystem.TargetCoordRefSystem` - which is the target GeodeticCoordRefSystem
  declared in the `BoundCrs.Transformation`
* `AuthorityCode` is used throughout following ISO19111 ID. This is done to be able 
  to use the authority as a namespace separation for customizations.
* `CoordinateReferenceSystemType` as a discriminator for the specific schema 
  portions when specializations like in the
  [projjson model](https://github.com/OSGeo/PROJ/blob/b16b966b7484efd74a7364bd455ed3015d1009d6/data/projjson.schema.json#L222) and the 
  are introduced (this will __not__ be a breaking change).

Two example CRS catalog records are presented 
* [a projected CRS, EPSG:23031](./CRS_23031_example.json)
* [a bound CRS, EPSG:23031 bound to EPSG:1613](./CRS_23031024_example.json) 

###  Roadmap CRS Catalog
1. Add cartographic transformations (CT) as separate reference catalog type. This
   will enable CT selection support and CT customization. The approach can be as 
   superficial as in the `CoordinateReferenceSystem`reference type, i.e.
   linking an internal reference ID to an actionable transformation definition
   (`PersistableReference`).
1. Add the rest of the EPSG/ISO data model for spatial references to the 
   `reference-data` definitions.
1. Provide synchronization from the EPSG GeoRepository to the OSDU reference 
   data.

## (UC1-4) Tag Data with Spatial Context
Raw data schemas, which do not use OSDU primitive 
[`AbstractSpatialLocation`](../../E-R/abstract/AbstractSpatialLocation.1.0.0.md)
must be tagged with a 
[`AbstractMetaItem`](../../E-R/abstract/AbstractMetaItem.1.0.0.md) with 
`"Kind": "CRS"` and backward references to the coordinate properties in 
the `PropertyNames` array. Details are described in 
[FrameOfReference](./FrameOfReference.md). 

__Note that this is still a proposal, 
which needs to be ratified with the Data Definition Core Concepts work stream.__

## (UC1-6) Coordinate Operations Support
OSDU R3 needs to be able to produce a CRS definition, which is complete enough
to feed the _Geodesy API_ and the underlying geodesy engine implementation.

We accept the constraint to be backwards compatible with Esri systems and recognize 
that a safe translation ISO WKT  &rarr; Esri WKT and Esri WKT  &rarr;  ISO WKT is 
not available.

### Non-ISO Additions
The initial incarnation of the catalog will be incomplete compared to the
full EPSG registry. Over time this can be resolved by adding the EPSG data 
model to the OSDU schema. The ISO detail the EPSG GeoRepository delivers is
not immediately consumable by Esri compliant engines and data sources and 
sinks.

Therefore an Esri legacy compatible self-contained representation is added
(`PersistableReference`), see 
[PersistableReference in line 528](../../Authoring/reference-data/CoordinateReferenceSystem.1.0.0.json). 

#### (UC1-6, UC2-3,4) Consumed by Geodesy API
This is a stringified JSON structure containing Esri WKT (aka WKT1). This
self-contained structure is accepted by the R3 open source geodetic engine
implementation by INT using Apache SIS. The same self-contained structure 
is also accepted by the proprietary Esri implementation (deployed by 
Schlumberger).

#### Operation Pipeline

The `fromCRS` and `toCRS` self-contained `PersistableReference` strings enable
the engine to perform the coordinate operation pipeline as described in UC2-3.2.c:
1. De-projection from native CRS to native base geographic CRS (only if projected CRS)
1. Transformation from native base geodetic CRS to canvas base geodetic CRS if the 
   differ.
   1. Either via bound-CRS transformations or
   1. Via transformation identified by UC2-2.
1. Projection to canvas CRS (only if projected CRS).

#### (UC1-6, UC2-3,4) Roadmap Geodesy API
1. Add a `convertPoint`/`convertGeoJson` to the Geodesy API signature that accepts
   1. `fromCRS` the input CRS, now also unbound;
   1. `toCRS` the target CRS, now also unbound;
   1. `transformation`, the CT, which connects the `GeodeticCoordSystem` 
       in `fromCRS` and `toCRS`.
   1. the array of points or GeoJSON.
1. Eventually this representation can be replaced by 
   * `projjson` or ISO19111 WKT
   * or a direct connection to the catalog. <br/>
     Both depend on the capability of 
     safe translations between ISO WKT &rarr; Esri WKT and Esri WKT  &rarr; 
     ISO WKT.

# Use Case 2 - Local Map Generation
#### Reference Diagram Use Case 2 
![GeomaticsUseCase2](./GeomaticsUseCase2.png)

This use case relies on the already covered 
1. Data tagging (UC2-1) to recover the native spatial reference of the data, 
   [see (UC1-4) Tag Data with Spatial Context](GeomaticsOSDU.md#uc1-4-tag-data-with-spatial-context);
1. Geodesy API usage/consumption, 
   [see (UC1-6) Coordinate Operations Support](GeomaticsOSDU.md#uc1-6-coordinate-operations-support).
   
## (UC2-2) CT Selection
This use case demands a new capability to select a direct transformation between
two geodetic CRSs. It implies the existence of a reference data catalog for 
cartographic transformations (this does not exist yet).

#### Roadmap
1. Add reference-data/CartographicTransformation, which corresponds to the EPSG
   GeoRepository access to 
   * single transformations
     [Transformation Get](https://apps.epsg.org/api/swagger/ui/index#!/Transformation/Transformation_Get).
   * concatenated transformations 
     [ConcatenatedOperation Get](https://apps.epsg.org/api/swagger/ui/index#!/ConcatenatedOperation/ConcatenatedOperation_Get)
   <br/>This catalog of `CartographicTransformation` must carry enough context to support the guided selection
   required in (UC2-2) 
1. A method must be developed to select a CT deterministically, given the 
   source and target `GeodeticCoordRefSystem`.
   * Derived from Usage? There are know cases where this fails.
   * Fall-back to a prioritized list (governed by geomatics)? This implies 
     another reference-data catalog.
   