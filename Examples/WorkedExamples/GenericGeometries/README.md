[[_TOC_]]

# Generic Geometries

As a simple geometry we use a circle-shaped 17-point polygon with the center at 
Easting=500,000 and Northing=5,000,000 m in a ED50 UTM zone 31 projection.

![CircleInFraOnMap.png](Illustrations/CircleInFraOnMap.png)

## GeoJSON  
An introduction to the GeoJSON format is available in [Wikipedia](https://en.wikipedia.org/wiki/GeoJSON). 
OSDU promotes the highest level `FeatureCollection` in for example 
[AbstractSpatialLocation](https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/-/blob/master/E-R/abstract/AbstractSpatialLocation.1.0.0.md) 
`Wgs84Coordinates`, with schema fragment [`AbstractFeatureCollection`](../../../E-R/abstract/AbstractFeatureCollection.1.0.0.md). 

### Embedded GeoJSON versus `dataset--File.GeoJSON`

OSDU master-data, work-product and work-product-component group-type support embedded GeoJSON for
small, simple geometries. Larger geometries must be kept outside the work-product-component Storage record.
This is where `dataset--File.GeoJSON` offers the solution:

![EmbeddedGJvsFileGJ.png](Illustrations/EmbeddedGJvsFileGJ.png)

The use of GeoJSON in Storage records is limited due to the size limitation of Storage records. 
The embedded GeoJSON is intended as a low-resolution geometry approximation 'good enough' for the spatial 
search capabilities on Storage records via Elastic. Large, arbitrary sizes of GeoJSON geometries must be 
handled via [`dataset--File.GeoJSON`](../../../E-R/dataset/File.GeoJSON.1.0.0.md) with SchemaFormatTypeID 
`partition-id:reference-data--SchemaFormatType:GeoJSON.FeatureCollection:`. GIS applications should prefer 
the full resolution `dataset--File.GeoJSON` over the embedded, approximated GeoJSON.

The GeoJSON file as content example is available [here](./GeoJSON/CircleInFra.json). In the interest of
the example the size is minimal - and could easily be represented _inside_ a Storage record. Here, however,
the focus is on demonstrating the relation of work-product-components with datasets and geometry 'files'.
The file is ingested/uploaded using the File Service or Dataset Service.

GeoJSON is by definition always based on the WGS 84 geographic CRS. Therefore, the
dataset does not include the [`AbstractSpatialReference`](../../../E-R/abstract/AbstractSpatialReference.1.0.0.md)

The existence of GeoJSON content is advertised via the 
[following record](./datasets/File.GeoJSON.json) (typically created by the 
File/Dataset service using the Storage service). 


## Esri Shapefile
An introduction to the shapefile format is available in 
[Wikipedia](https://en.wikipedia.org/wiki/Shapefile).
A shapefile is an ensemble of files with particular roles as define in 
the standard.

The ensemble of files for a given shape - same as in the GeoJSON example 
above - can be found [in this folder](./ShapeFileCollection).

The shapefile ensemble is ingested/uploaded by the File service or 
Dataset service.
The existence of the available content is advertised via the 
[following record](./datasets/Esri.Shape.ExampleRecord.json).

In this case the coordinate reference system of the data is a projected CRS,
i.e., 'ED50 / UTM zone 31N'. This definition is also present in the
[file with extension `.prj`](./ShapeFileCollection/CircleInFra.prj). 
This information is however insufficient to support a placement of the 
data on a world map. Therefore, the dataset can be augmented in the 
`data.SpatialReference` section in the dataset 
[record](./datasets/Esri.Shape.ExampleRecord.json#65).
