<a name="TOC">Table of Contents</a>

[[_TOC_]]

# Summary of Geomatics relevant Changes in R3

## Catalogs
OSDU R3 will _**not**_ mirror the full EPSG GeoRepository data model. 
Instead two catalogs are introduced:
### CoordinateReferenceSystem
*  [`CoordinateReferenceSystem`](../../E-R/reference-data/CoordinateReferenceSystem.1.0.0.md)
   is capable of holding the most important spatial reference information
   and enable simple search. This supports use case
   [Geomatics Use Case 1, steps 2,3](./GeomaticsOSDU.md#uc1-23-interactions-with-geodetic-definitions-catalog-api) 
   . This entity describes any of the following sub-types:
    * `BoundCRS`
    * `CompoundCRS`
    * `DerivedCRS`
    * `EngineeringCRS`
    * `GeodeticCRS`
    * `ProjectedCRS`
    * `VerticalCRS`

### CoordinateTransformation
* [`CoordinateTransformation`](../../E-R/reference-data/CoordinateTransformation.1.0.0.md)
   enables references to transformations from BoundCRS and creates the prerequisites
   for a transformation selection
   [Geomatics Use Case 2, step 2](./GeomaticsOSDU.md#uc2-2-ct-selection).
   The entity describes the following sub-types:
   * `Transformation` aka single coordinate operations
   * `ConcatenatedOperation`, i.e. a chained sequence of single transformations.
 
Please consider the catalog entities above as part of the Frame of Reference definition.
The details are explained in a separate [FrameOfReference documentation](FrameOfReference.md) 
 
### Coupling to data Model  
The two types provide the complete relationship surface to the rest of the
OSDU data schema. The full EPSG data model can be introduced without changing
the consumers, i.e. entity schemas referring to `CoordinateReferenceSystem`.

The coupling points to `CoordinateReferenceSystem` are via 
* [`AbstractSpatialLocation.CoordinateReferenceSystemID`](../../E-R/abstract/AbstractSpatialLocation.1.0.0.md)
* [`AbstractMetaItem.CoordinateReferenceSystemID`](../../E-R/abstract/AbstractMetaItem.1.0.0.md)
* [`AbstractFacilityVerticalMeasurement.VerticalCRSID`](../../E-R/abstract/AbstractFacilityVerticalMeasurement.1.0.0.md)
* [`Well.Data.DefaultVerticalCRSID`](../../E-R/master-data/Well.1.0.0.md)
* [`FaultSystem.Data.HorizontalCRSID`](../../E-R/work-product-component/FaultSystem.1.0.0.md)
* [`SeismicLineGeometry.Data.HorizontalCRSID`](../../E-R/work-product-component/SeismicLineGeometry.1.0.0.md)
* [`SeismicTraceData.Data.HorizontalCRSID`](../../E-R/work-product-component/SeismicTraceData.1.0.0.md)
* [`VelocityModeling.Data.HorizontalCRSID`](../../E-R/work-product-component/VelocityModeling.1.0.0.md)

### Coupling to Geodetic API
The Geodetic API _**does not**_ yet depend on the CRS descriptions in the catalog records.
Instead `CoordinateReferenceSystem` and `CoordinateTransform` contain
a complete, self-contained, engine-consumable CRS or transform definitions.
The definition uses ESRI WKT to ensure backwards compatibility with legacy systems.
ESRI WKT is generally accepted by many spatial engine implementations.

This ESRI WKT dependency can be overcome once solid forward and backwards translations are 
available. 

### Catalog Contents
OSDU will not deliver contents for the CoordinateReferenceSystem and 
CoordinateTransformation catalogs, except examples. This allows operators 
to populate the catalogs withe their own naming and usage recommendations.

[&rarr; Back to Table of Contents](#TOC)

# Geo-Spatial Representation 
This addresses [Use Case 1, step 4](./GeomaticsOSDU.md#uc1-4-tag-data-with-spatial-context).
The standard representation of geo-spatial data is
[`AbstractSpatialLocation`](../../E-R/abstract/AbstractSpatialLocation.1.0.0.md).
It relies on GeoJSON and GeoJSON-like schemas capable of holding
* `Point`
* `MultiPoint`
* `LineString`
* `MultiLineString`
* `Polygon` (Ring)
* `MultiPolygon`

geometries. The contract comes with additional rules 
1. implied by GeoJSON: the order of coordinates is fixed and not depending on the
   coordinate order defined by the EPSG CRS: 
   _**Longitude/Easting/Westing/X first, followed by Latitude/Northing/Southing/Y**_
1. added by OSDU: the optional third coordinate is not referring to EPSG 84 
   ellipsoidal height but to EPSG:5714 MSL height unless another vertical CRS 
   is specified via the CompoundCRS.

## FeatureCollection
GeoJSON is exclusively `WGS 84` and replicated in
[`AbstractFeatureCollection`](../../E-R/abstract/AbstractFeatureCollection.1.0.0.md),
which is an exact copy of the published [GeoJSON schema](https://geojson.org/schema/FeatureCollection.json).


## AnyCrsFeatureCollection
GeoJSON is WGS 84 _**only**_. To overcome this limitation and disambiguate the 
data structure from GeoJSON a copy of GeoJSON has been defined as 
[`AbstractAnyCrsFeatureCollection`](../../E-R/abstract/AbstractAnyCrsFeatureCollection.1.0.0.md).  
The alterations are:
1. `AbstractAnyCrsFeatureCollection.persistableReferenceCRS` contains the
   complete, self-contained, engine-consumable CRS. There is a sibling
   `CoordinateReferenceSystemID`, which represents the catalog reference.
1. optional `AbstractAnyCrsFeatureCollection.persistableReferenceVerticalCRS`
   referring to an explicit vertical CRS avoiding the creating of CompoundCRS.
   There is a sibling `VerticalCoordinateReferenceSystemID`, which represents 
   the catalog reference for the optional VerticalCRS ID.
1. `AbstractAnyCrsFeatureCollection.persistableReferenceUnitZ` for an optional 
   definition of the third coordinate's unit if only a 2D CRS is provided.
1. Disambiguated values for the geometry types:
    * `AnyCrsPoint`
    * `AnyCrsMultiPoint`
    * `AnyCrsLineString`
    * `AnyCrsMultiLineString`
    * `AnyCrsPolygon`
    * `AnyCrsMultiPolygon`

Details in [this change documentation](AbstractSpatialLocation.md).
   
[&rarr; Back to Table of Contents](#TOC)

# Geodesy API (Engine)

The Geodesy API supports 
[Use Case 1, step 6](./GeomaticsOSDU.md#uc1-6-coordinate-operations-support) and
[Use Case 2, step 3,4](./GeomaticsOSDU.md#uc1-6-uc2-34-consumed-by-geodesy-api).

The current Geodesy API (powered by [Apache SIS](https://sis.apache.org/))
consumes the "complete, self-contained, persistable reference strings" 
containing ESRI WKT. It is independent of the CRS catalog until the
WKT translation issues are resolved, see [Coupling to Geodetic API](#coupling_to_geodetic_api).

## Capabilities
The API offers
1. point conversion `/convert`
1. GeoJSON `AbstractAnyCrsFeatureCollection` &harr; `AbstractFeatureCollection`
   using `/convertGeoJson`
1. MD, Inclination, Azimuth Trajectory computations, including azimuth, scale and 
   optionally coning correction (LMP) using `/convertTrajectory`
   
## Limitations
The API (see [Capabilities](#capabilities)) operates with two CRS definitions, 
one defining the source `fromCRS` and one for the target `toCRS`. This works
well with BoundCRS or late-bound CRS based on the same GeodeticCRS. 

To support [Use Case 2, step 3,4 with selection from step 2](./GeomaticsOSDU.md#uc2-2-ct-selection)
it is required to create a transient BoundCRS persistableReference string,
which binds the selected transformation to one of the source or target CRSs.

In the next iteration of the Geodetic API development an optional transformation 
needs to be added to the request structure. If defined, the specified 
transformation takes precedence over any bound transformation.

The Apache SIS engine implementation only supports EPSG standard transformations
and depend on this being defined in the ESRI WKT, e.g. `AUTHORITY[\"EPSG\",1613]]`

[&rarr; Back to Table of Contents](#TOC)
