[[_TOC_]]

# Geo-References Images

For background see the [Wikipedia article about Geo-referencing](https://en.wikipedia.org/wiki/Georeferencing). It deals
mainly with map references, i.e. images, which can be placed on a map (projection).

OSDU classifies references images as

| Code                     | Name                       | Description                                                                                                                                               |
|--------------------------|----------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|
| HorizontalExactMap       | Horizontal Exact Map       | An image, which is precisely geo-referenced using a bin grid definition (affine transform from pixel to map CRS coordinates).                             |
| HorizontalApproximateMap | Horizontal Approximate Map | An image, which does not deliver an exact affine transform from pixel to map CRS coordinates, but can be placed at least for one corner point on the map. |
| VerticalCurtain          | Vertical Curtain           | A vertical image, which is geo-referenced by a line segment or a polyline (GeoJSON type "LineString").                                                    |
| VerticalColumn           | Vertical Column            | A vertical image geo-referenced at a map position (no horizontal extent).                                                                                 |

## HorizontalExactMap

![HorizontalExactMap.png](illustrations/HorizontalExactMap.png)

### Seismic Time Slice

This [example record](./work-product-component/SeismicImage-Example.json) demonstrates a horizontal seismic slice as
geo-referenced image.

## VerticalCurtain

![VerticalCurtain.png](illustrations/VerticalCurtain.png)

This example demonstrates a vertical spatial reference like a curtain. The curtain is hanging vertically from the
polyline path on the map. The image example is [available here](./dataset/NPD-LithoChartNorthSea.png), the respective
dataset record referring to the image is available here as [File.Image.PNG](./dataset/File.Image.PNG-Example.json). This
dataset, in turn, is referred to b
the [work-product-component--GeoReferencedImage record](./work-product-component/Curtain-Example.json)

# Appendix

JSON schema and reference data values were donated by Shell.

# Relevant Schemas

OSDU-converted schemas are listed below:

Group-Type | Entity Type | Workbook | Shell Name
---|---|---|---
work-product | [`osdu:wks:work-product--SeismicGeoRefImageWorkProduct:1.0.0`](../../../E-R/work-product/SeismicGeoRefImageWorkProduct.1.0.0.md) | [SeismicGeoRefImageWorkProduct](../../../Proposals/work-product/SeismicGeoRefImageWorkProduct.1.0.0.xlsx)  | SeismicGeoRefImageWorkProduct
work-product-component | [`osdu:wks:work-product-component--GeoReferencedImage:1.0.0`](../../../E-R/work-product-component/GeoReferencedImage.1.0.0.md) | [GeoReferencedImage](../../../Proposals/work-product-component/GeoReferencedImage.1.0.0.xlsx) | ImageWorkProductComponent
abstract | [`osdu:wks:AbstractSeismicReferenceDatum:1.0.0`](../../../E-R/abstract/AbstractSeismicReferenceDatum.1.0.0.md) | [AbstractSeismicReferenceDatum](../../../Proposals/abstract/AbstractSeismicReferenceDatum.1.0.0.xlsx) | AbstractSeismicReferenceDatum

GeoTIFF is a Tagged Image File Format (TIFF) image file which contains the spatial referencing information embedded
within the file With companion World Files [see Wikipedia](https://en.wikipedia.org/wiki/World_file)

Raster format | Raster file name | World file name
----|----|----
[GIF](https://en.wikipedia.org/wiki/GIF) | mymap.gif | mymap.gfw
[JPEG](https://en.wikipedia.org/wiki/JPEG) | mymap.jpg | mymap.jgw
[JPEG 2000](https://en.wikipedia.org/wiki/JPEG_2000) | mymap.jp2 | mymap.j2w
[PNG](https://en.wikipedia.org/wiki/Portable_Network_Graphics) | mymap.png | mymap.pgw
[TIFF](https://en.wikipedia.org/wiki/TIFF) | mymap.tif | mymap.tfw

## Donated Types

![Relationships](./illustrations/Relationships.png)

