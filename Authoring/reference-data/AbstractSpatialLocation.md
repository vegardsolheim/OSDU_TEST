# AbstractSpatialLocation

The changes are based on an analysis prepared by Thomas Gehrmann published on 
[OSDU's Slack channel for geomatics](https://opensdu.slack.com/files/ULQSRA3CK/F012SQ1MHL7/spatialgeometry.pdf).

Changes:
1. added the GeoJSON schema as `AbstracteFeatureCollection` 
  ([markdown](../../E-R/reference-data/AbstractFeatureCollection.md),
  [schema](AbstractFeatureCollection.json))
1. added a non-WGS 84 GeoJSON version as `AbstractAnyCrsFeatureCollection` 
  [markdown](../../E-R/reference-data/AbstractAnyCrsFeatureCollection.md),
  [schema](AbstractAnyCrsFeatureCollection.json)
1. Changes to `AbstractSpatialLocation` :
    1. add two new properties to `AbstractSpatialLocation` 
       [markdown](../../E-R/reference-data/AbstractSpatialLocation.md), 
       [schema](AbstractSpatialLocation.json):
       1. `OriginalCoordinates` referring to `AbstractAnyCrsFeatureCollection` to hold data in
           their original spatial context;
       1. `Wgs84Coordinates` referring to `AbstractFeatureCollection` to hold normalized
           coordinates.
    2. Remove the following properties
       1. `Elevation` - this single value is covered by the 3rd dimension of the 
          `OriginalCoordinates` or
          `Wgs84Coordinates`.
       1. `HeightAboveGroundLevel`- this single value is covered by the 3rd dimension of the 
          `OriginalCoordinates` or
          `Wgs84Coordinates`.
       1. `HeightAboveGroundLevelUOMID` - this reference is covered by 
          `OriginalCoordinates.persistableReferenceUnitZ`
      
## E-R diagram for `AbstractSpatialLocation`
![](../../E-R/reference-data/AbstractSpatialLocation.png)