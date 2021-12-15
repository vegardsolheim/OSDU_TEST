<a name="TOC"></a>

[[_TOC_]]

# Geo-References Images

For background see the [Wikipedia article about Geo-referencing](https://en.wikipedia.org/wiki/Georeferencing). It deals
mainly with map references, i.e. images, which can be placed on a map (projection).

OSDU classifies references images
via [`osdu:wks:reference-data--GeoReferencedImageType:1.0.0`](../../../E-R/reference-data/GeoReferencedImageType.1.0.0.md)
as

| Code                     | Name                       | Description                                                                                                                                               |
|--------------------------|----------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|
| HorizontalExactMap       | Horizontal Exact Map       | An image, which is precisely geo-referenced using a bin grid definition (affine transform from pixel to map CRS coordinates).                             |
| HorizontalApproximateMap | Horizontal Approximate Map | An image, which does not deliver an exact affine transform from pixel to map CRS coordinates, but can be placed at least for one corner point on the map. |
| VerticalCurtain          | Vertical Curtain           | A vertical image, which is geo-referenced by a line segment or a polyline (GeoJSON type "LineString").                                                    |
| VerticalColumn           | Vertical Column            | A vertical image geo-referenced at a map position (no horizontal extent).                                                                                 |

[Back to TOC](#TOC)

## HorizontalExactMap

The model relationships for a horizontal map are shown in this diagram assuming a JPEG file type:

![Model](illustrations/HorizontalExactMap.png)

[Back to TOC](#TOC)

### Digital Map Example

For this example we are using a USGS chart from Pennsylvania, which is a public demo dataset available via
https://download.osgeo.org/geotiff/samples/usgs/. The thumbnail for the tif image looks like this:

![Thumbnail](illustrations/o41078a1-thumbnail.png)

The [`work-product-component--GeoReferencedImage`](work-product-component/ExactMap.json) record refers to

1. [`dataset--File.Image.TIFF`](dataset/File.Image.TIFF-Example.json) with
   actual [image here](https://download.osgeo.org/geotiff/samples/usgs/o41078a1.tif), and
2. [`dataset--File.Image.WorldFile`](dataset/File.Image.WorldFile-Example.json) referring to content as
   in [this file](dataset/o41078a1.lgo.txt).

The world file provides the exact context to set up the BinGrid:

```json
{
  "P6TransformationMethod": 1049,
  "P6BinGridOriginI": 0,
  "P6BinGridOriginJ": 0,
  "P6BinGridOriginEasting": 740726.437,
  "P6BinGridOriginNorthing": 4557390.415,
  "P6ScaleFactorOfBinGrid": 1.0,
  "P6BinWidthOnIaxis": 2.4384,
  "P6BinWidthOnJaxis": 2.4384,
  "P6MapGridBearingOfBinGridJaxis": 180.0,
  "P6BinNodeIncrementOnIaxis": 1.0,
  "P6BinNodeIncrementOnJaxis": 1.0
}
```

The CoordinateReferenceSystem definition is given by `PCS = 32617 (WGS 84 / UTM zone 17N)`, with
[this matching reference data record](reference-data/EPSG-32617.json). The image size is 5032 pixels in horizontal and
6793 pixels in vertical direction.

With this the AsIngestedCoordinates can be computed and checked against the corner coordinates.  
The outline on the world map looks like this:

![Outline](illustrations/o41078a1-outline.png)

[Back to TOC](#TOC)

### Seismic Time Slice - Images with Vertical Location

This [example record](./work-product-component/SeismicImage-Example-embeddedSRD.json) demonstrates a horizontal seismic
slice as geo-referenced image with embedded vertical reference, i.e., the time/depth zero reference level. This is
conveniently used for ad-hoc references. The reference description looks like:

```json
{
  "EmbeddedReferenceLevel": {
    "SeismicDatumName": "MSL",
    "SeismicDatumDescription": "Mean Sea Level height 0",
    "VerticalCRSID": "partition-id:reference-data--CoordinateReferenceSystem:VerticalCRS::EPSG::5714:",
    "SeismicDatumOffset": 0,
    "SeismicReplacementVelocity": 1480.0
  }
}
```

Alternatively, it is possible to create a
reusable `master-data--ReferenceLevel` [record](master-data/ReferenceLevel-SharedSRD.json) - like in this case a generic
seismic reference datum (SRD) aligned with Mean Sea Level. In
the `GeoReferencedImage` [example record](work-product-component/SeismicImage-Example-sharedSRD.json) this will look
like this:

```json
{
  "SharedReferenceLevelID": "partition-id:master-data--ReferenceLevel:SRD-at-MSL:"
}
```

The following figure summarises the horizontal and vertica references in the `GeoReferencedImage` - it can carry the
full definition if ad-hoc reference are used: `AbstractBinGrid` and `AbstractReferenceLevel` - or relationships to
external `SeismicBinGrid` and/or `ReferenceLevel` records.

![SharedAndEmbeddedReferences.png](illustrations/SharedAndEmbeddedReferences.png)

[Back to TOC](#TOC)

## VerticalCurtain

![VerticalCurtain.png](illustrations/VerticalCurtain.png)

This example demonstrates a vertical spatial reference like a curtain. The curtain is hanging vertically from the
polyline path on the map. The image example is [available here](./dataset/NPD-LithoChartNorthSea.png), the respective
dataset record referring to the image is available here as [File.Image.PNG](./dataset/File.Image.PNG-Example.json). This
dataset, in turn, is referred to by
the [work-product-component--GeoReferencedImage record](./work-product-component/Curtain-Example.json)

[Back to TOC](#TOC)

# Appendix

# Relevant Schemas

| Group-Type             | Entity Type Documentation                                                                                                      | Proposal Workbook                                                                             |
|------------------------|--------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------|
| abstract               | [`osdu:wks:AbstractReferenceLevel:1.0.0`](../../../E-R/abstract/AbstractReferenceLevel.1.0.0.md)                               | [AbstractReferenceLevel](../../../Proposals/abstract/AbstractReferenceLevel.1.0.0.xlsx)       |
| dataset                | [`osdu:wks:dataset--File.Image.JPEG:1.0.0`](../../../E-R/dataset/File.Image.JPEG.1.0.0.md)                                     | [File.Image.JPEG](../../../Proposals/dataset/File.Image.JPEG.1.0.0.xlsx)                      |
| dataset                | [`osdu:wks:dataset--File.Image.PNG:1.0.0`](../../../E-R/dataset/File.Image.PNG.1.0.0.md)                                       | [File.Image.PNG](../../../Proposals/dataset/File.Image.PNG.1.0.0.xlsx)                        |
| dataset                | [`osdu:wks:dataset--File.Image.TIFF:1.0.0`](../../../E-R/dataset/File.Image.TIFF.1.0.0.md)                                     | [File.Image.TIFF](../../../Proposals/dataset/File.Image.TIFF.1.0.0.xlsx)                      |
| dataset                | [`osdu:wks:dataset--File.Image.WorldFile:1.0.0`](../../../E-R/dataset/File.Image.WorldFile.1.0.0.md)                           | [File.Image.WorldFile](../../../Proposals/dataset/File.Image.WorldFile.1.0.0.xlsx)            |
| dataset                | [`osdu:wks:dataset--File.OGC.GeoTIFF:1.0.0`](../../../E-R/dataset/File.OGC.GeoTIFF.1.0.0.md)                                   | [File.OGC.GeoTIFF](../../../Proposals/dataset/File.OGC.GeoTIFF.1.0.0.xlsx)                    |
| master-data            | [`osdu:wks:master-data--ReferenceLevel:1.0.0`](../../../E-R/master-data/ReferenceLevel.1.0.0.md)                               | [ReferenceLevel](../../../Proposals/master-data/ReferenceLevel.1.0.0.xlsx)                    | 
| reference-data         | [`osdu:wks:reference-data--GeoReferencedImageType:1.0.0`](../../../E-R/reference-data/GeoReferencedImageType.1.0.0.md)         | [GeoReferencedImageType](../../../Proposals/reference-data/GeoReferencedImageType.1.0.0.xlsx) |
| work-product-component | [`osdu:wks:work-product-component--GeoReferencedImage:1.0.0`](../../../E-R/work-product-component/GeoReferencedImage.1.0.0.md) | [GeoReferencedImage](../../../Proposals/work-product-component/GeoReferencedImage.1.0.0.xlsx) | 

GeoTIFF is a Tagged Image File Format (TIFF) image file which contains the spatial referencing information embedded
within the file With companion World Files [see Wikipedia](https://en.wikipedia.org/wiki/World_file)

| Raster format                                                  | Raster file name | World file name |
|----------------------------------------------------------------|------------------|-----------------|
| [GIF](https://en.wikipedia.org/wiki/GIF)                       | mymap.gif        | mymap.gfw       |
| [JPEG](https://en.wikipedia.org/wiki/JPEG)                     | mymap.jpg        | mymap.jgw       |
| [JPEG 2000](https://en.wikipedia.org/wiki/JPEG_2000)           | mymap.jp2        | mymap.j2w       |
| [PNG](https://en.wikipedia.org/wiki/Portable_Network_Graphics) | mymap.png        | mymap.pgw       |
| [TIFF](https://en.wikipedia.org/wiki/TIFF)                     | mymap.tif        | mymap.tfw       |


