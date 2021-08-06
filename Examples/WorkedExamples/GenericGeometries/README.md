[[_TOC_]]

# Generic Geometries

As a simple geometry we use a circle-shaped 17-point polygon with the center at 
Easting=500,000 and Northing=5,000,000 m in a ED50 UTM zone 31 projection.

![img.png](Illustrations/CircleinFraOnMap.png)

## GeoJSON  
An introduction to the GeoJSON format is available in [Wikipedia](https://en.wikipedia.org/wiki/GeoJSON). 
OSDU promotes the highest level `FeatureCollection` in for example `AbstractSpatialLocation`, with schema
fragment [`AbstractFeatureCollection`](../../../E-R/abstract/AbstractFeatureCollection.1.0.0.md). The use
of GeoJSON in Storage records is however limited. Arbitrary sizes of GeoJSON geometries must be handles via 
`datasets`, either `dataset--File` or `dataset--FileCollection` variants.

The GeoJSON file as content example is available [here](./GeoJSON/CircleInFra.json). In the interest of
the example the size is minimal - and could easily be represented _inside_ a Storage record. Here, however,
the focus is on demonstrating the relation of work-product-components with datasets and geometry 'files'.

GeoJSON is by definition always based on the WGS 84 geographic CRS. Therefore, the
dataset does not include the [`AbstractSpatialReference`](../../../E-R/abstract/AbstractSpatialReference.1.0.0.md)

## Esri Shapefile
* The Esri shapefile collection is located [here](./ShapeFileCollection)