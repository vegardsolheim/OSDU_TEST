<a name="TOC"></a>

[[_TOC_]]

# Milestone 16 Migration

## dataset File and FileCollection

It is now possible to capture checksums computed for the first N bytes of the file. This is achieved by an
additional property in [AbstractFileSourceInfo](./AbstractFileSourceInfo.1.0.0.md). It affects the following entities, 
which derive from [AbstractFile:1.1.0](../../../E-R/abstract/AbstractFile.1.1.0.md) or 
[AbstractFileCollection:1.1.0](../../../E-R/abstract/AbstractFileCollection.1.1.0.md):

1. [File.Generic:1.1.0](./File.Generic.1.0.0.md)
2. [File.GeoJSON:1.1.0](./File.GeoJSON.1.0.0.md)
3. [File.Image.JPEG:1.1.0](./File.Image.JPEG.1.0.0.md) 
4. [File.Image.PNG:1.1.0](./File.Image.PNG.1.0.0.md)
5. [File.Image.TIFF:1.1.0](./File.Image.TIFF.1.0.0.md)
6. [File.Image.WorldFile:1.1.0](./File.Image.WorldFile.1.0.0.md)
7. [File.OGC.GeoTIFF:1.1.0](./File.OGC.GeoTIFF.1.0.0.md)
8. [File.WITSML:1.1.0](./File.WITSML.1.0.0.md)
9. [FileCollection.Bluware.OpenVDS:1.1.0](./FileCollection.Bluware.OpenVDS.1.0.0.md)
10. [FileCollection.Esri.Shape:1.1.0](./FileCollection.Esri.Shape.1.0.0.md)
11. [FileCollection.Generic:1.1.0](./FileCollection.Generic.1.0.0.md)
12. [FileCollection.SEGY:1.1.0](./FileCollection.SEGY.1.0.0.md)
13. [FileCollection.Slb.OpenZGY:1.1.0](./FileCollection.Slb.OpenZGY.1.0.0.md)


[Back to TOC](#TOC)

---

# Links

* [Back to Migration Guides](../README.md)
* [Back to Guides](../../README.md)
