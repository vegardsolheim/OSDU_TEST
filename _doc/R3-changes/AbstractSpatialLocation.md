[[_TOC_]]

# AbstractSpatialLocation

The changes are based on an analysis prepared by Thomas Gehrmann published on 
[OSDU's Slack channel for geomatics](https://opensdu.slack.com/files/ULQSRA3CK/F012SQ1MHL7/spatialgeometry.pdf).

## Changes
1. Added to `CoordinateReferenceSystem` as a reference type 
  ([markdown](../../E-R/reference-data/CoordinateReferenceSystem.1.0.0.md), 
  [schema](../../Authoring/reference-data/CoordinateReferenceSystem.1.0.0.json))
1. added the GeoJSON schema as `AbstractFeatureCollection` 
  ([markdown](../../E-R/abstract/AbstractFeatureCollection.1.0.0.md),
  [schema](../../Authoring/abstract/AbstractFeatureCollection.1.0.0.json))
1. added a non-WGS 84 GeoJSON version as `AbstractAnyCrsFeatureCollection` 
  [markdown](../../E-R/abstract/AbstractAnyCrsFeatureCollection.1.0.0.md),
  [schema](../../Authoring/abstract/AbstractAnyCrsFeatureCollection.1.0.0.json)
1. Changes to `AbstractSpatialLocation` 
  ([markdown](../../E-R/abstract/AbstractSpatialLocation.1.0.0.md), 
  [schema](../../Authoring/abstract/AbstractSpatialLocation.1.0.0.json)):
    1. add new properties to `AbstractSpatialLocation`:
       1. `AsIngestedCoordinates` referring to `AbstractAnyCrsFeatureCollection` to hold data in
           their original spatial context as ingested - allowing to capture a coordinate operation 
           history prior to ingestion in `OperationsApplied`;
       1. `Wgs84Coordinates` referring to `AbstractFeatureCollection` to hold normalized
           coordinates.
       1. `OperationsApplied` capturing the human readable audit trail of operations applied
          to the coordinates up to `Wgs84Coordinates`, potentially including operations prior to 
          ingestion.
       1. `CoordinateReferenceSystemID` referring to `CoordinateReferenceSystem`, which 
          is a member of the new reference catalog type (the CRS catalog). This replaces the 
          explicit `HorizontalCRSID` and `VerticalCRSID`. 
    2. Remove the following properties
       1. `Elevation` - this single value is covered by the 3rd dimension of the 
          `AsIngestedCoordinates` or
          `Wgs84Coordinates`.
       1. `HeightAboveGroundLevel`- this single value is covered by the 3rd dimension of the 
          `OriginalCoordinates` or
          `Wgs84Coordinates`.
       1. `HeightAboveGroundLevelUOMID` - this reference is covered by 
          `AsIngestedCoordinates.persistableReferenceUnitZ`
       1. `HorizontalCRSID` - superseded by `CoordinateReferenceSystemID`.
       1. `VerticalCRSID` - superseded by `CoordinateReferenceSystemID`. In cases where records 
          have populated  `HorizontalCRSID` and `VerticalCRSID` it is expected that the 
          `CoordinateReferenceSystemID` is of type `CompoundCRS`, which in turn contains a 
          horizontal and a vertical CRS.
      
## E-R diagram for `AbstractSpatialLocation`
![](../../E-R/_diagrams/abstract/AbstractSpatialLocation.1.0.0.png)

# CoordinateReferenceSystem
We need a bridge head to integrate with an EPSG repository - currently assumed to be outside
of OSDU. The current types 
* [HorizontalCRS](https://gitlab.opengroup.org/osdu/data-definitions/schema/-/blob/de6133fefdc86aefea366dbdc1694a61013540a8/Authoring/reference-data/HorizontalCRS.1.0.0.json) and
* [VerticalCRS](https://gitlab.opengroup.org/osdu/data-definitions/schema/-/blob/de6133fefdc86aefea366dbdc1694a61013540a8/Authoring/reference-data/VerticalCRS.1.0.0.json) 

carry no contents, except code and name. This is not enough to feed the spatial engines.
Therefore the CoordinateReferenceSystem type has been created, which aims to serve the 
generalization CoordinateReferenceSystem in EPSG terms.

At the moment all top-level properties of the specializations are aggregated. Only the 
relevant properties are populated depending on the `CoordinateReferenceSystemType`, which 
is enumerated to be: 
* `BoundCRS`
* `CompoundCRS`
* `DerivedCRS`
* `EngineeringCRS`
* `GeodeticCRS`
* `ProjectedCRS`
* `VerticalCRS`

The type names are derived from the EPSG beta API, https://apps.epsg.org/api/swagger/ui/index#/.
The `CoordinateReferenceSystem` schema is documented here:
* [Documentation markdown](../../E-R/reference-data/CoordinateReferenceSystem.1.0.0.md)
* [Authored schema](../../Authoring/reference-data/CoordinateReferenceSystem.1.0.0.json)

An example record (what would be in the `Data` block) - the "ED50 / UTM zone 31N" - is provided 
[here](CRS_23031_example.json). Relationships are navigable, provided they are filled in,
e.g. for this projected CRS the relationship to the `BaseCRS` CRS 4230.

![](../../E-R/_diagrams/reference-data/CoordinateReferenceSystem.1.0.0.png)


# Open Questions
* Is the CoordinateReferenceSystem bridge to the EPSG repository good enough? The answer is 
  assumed yes because _references_ to `CoordinateReferenceSystem` go via an OSDU ID. The level 
  of detail _behind_ the top-level `CoordinateReferenceSystem` is hidden, e.g. Ellipsoid, etc.
* Contrary to the recommendation in the 
  [analysis](https://opensdu.slack.com/files/ULQSRA3CK/F012SQ1MHL7/spatialgeometry.pdf) the 
  `SpatialLocationCoordinatesDate` has not been moved into the `AbstractAnyCrsFeatureCollection`. 
  This is due to the unclear usage pattern **In which operation is the epoch required?** 
  * Case 1: vintage WGS 84 measurements require the correct epoch to be transformed to the local
    datum. Being based on WGS 84 means that the data are transported by standard GeoJSON, 
    which doesn't carry the epoch.
  * Case 2: data based on local datum need to be transformed to normalized coordinates based on
    WGS 84 using today's epoch and not the original epoch (acquisition time).
* Combinations of shape types (`Point`, `MultiPoint`, `LineString`, `MultiLineString`, `Polygon`, 
  `MultiPolygon`): 
  During the meeting it was mentioned that many downstream processes require homogeneous types. 
  * Also the latest GeoJSON standard discourages the use of GeometryCollection. 
  * However, it is still possible to combine multiple `Features` with different types in he same 
    `FeatureCollection`. Would it be better to standardize on a single `Feature` instead of a 
    `FeatureCollection`?
* 'Constant' elevation - is there a use case for 2-dimensional geometries, which have a constant
  elevation?
* Height versus elevation: Is it acceptable to require that the 3rd coordinate (vertical) is 
  in reference to the vertical CRS in the compound CRS associated with the geometry? This is
  carried conversion-ready in the `AbstractAnyCrsFeatureCollection.persistableReferenceCRS`?.  