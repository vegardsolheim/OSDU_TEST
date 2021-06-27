[[_TOC_]]

# Geo-References Images
For background see thie [Wikipedia article about Geo-referencing](https://en.wikipedia.org/wiki/Georeferencing).

JSON schema and reference data values were donated by Shell.

# Relevant Schemas
OSDU-converted schemas are listed below:

Group-Type | Entity Type | Workbook | Shell Name
---|---|---|---
work-product | [`osdu:wks:work-product--SeismicGeoRefImageWorkProduct:1.0.0`](../../../E-R/work-product/SeismicGeoRefImageWorkProduct.1.0.0.md) | [SeismicGeoRefImageWorkProduct](../../../Proposals/work-product/SeismicGeoRefImageWorkProduct.1.0.0.xlsx)  | SeismicGeoRefImageWorkProduct
work-product-component | [`osdu:wks:work-product-component--GeoReferencedImage:1.0.0`](../../../E-R/work-product-component/GeoReferencedImage.1.0.0.md) | [GeoReferencedImage](../../../Proposals/work-product-component/GeoReferencedImage.1.0.0.xlsx) | ImageWorkProductComponent
abstract | [`osdu:wks:AbstractSeismicReferenceDatum:1.0.0`](../../../E-R/abstract/AbstractSeismicReferenceDatum.1.0.0.md) | [AbstractSeismicReferenceDatum](../../../Proposals/abstract/AbstractSeismicReferenceDatum.1.0.0.xlsx) | AbstractSeismicReferenceDatum

GeoTIFF is a Tagged Image File Format (TIFF) image file which contains the spatial referencing information embedded within the file
With companion World Files [see Wikipedia](https://en.wikipedia.org/wiki/World_file)


Raster format | Raster file name | World file name
----|----|----
[GIF](https://en.wikipedia.org/wiki/GIF) | mymap.gif | mymap.gfw
[JPEG](https://en.wikipedia.org/wiki/JPEG) | mymap.jpg | mymap.jgw
[JPEG 2000](https://en.wikipedia.org/wiki/JPEG_2000) | mymap.jp2 | mymap.j2w
[PNG](https://en.wikipedia.org/wiki/Portable_Network_Graphics) | mymap.png | mymap.pgw
[TIFF](https://en.wikipedia.org/wiki/TIFF) | mymap.tif | mymap.tfw

## Donated Types
![Relationships](./illustrations/Relationships.png)
