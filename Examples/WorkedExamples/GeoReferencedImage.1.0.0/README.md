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

<details>

<summary markdown="span"><code>work-product-component--GeoReferencedImage</code> record</summary>

<OsduImportJSON>[`work-product-component--GeoReferencedImage` record](work-product-component/ExactMap.json)</OsduImportJSON>

```json
{
  "id": "partition-id:work-product-component--GeoReferencedImage:d1ab7738-7535-56ca-b726-2f95e0e2e522",
  "kind": "osdu:wks:work-product-component--GeoReferencedImage:1.0.0",
  "version": 1562066009929332,
  "acl": {
    "owners": [
      "someone@company.com"
    ],
    "viewers": [
      "someone@company.com"
    ]
  },
  "legal": {
    "legaltags": [
      "Example legaltags"
    ],
    "otherRelevantDataCountries": [
      "US"
    ],
    "status": "compliant"
  },
  "tags": {
    "NameOfKey": "String value"
  },
  "createTime": "2020-12-16T11:46:20.163Z",
  "createUser": "some-user@some-company-cloud.com",
  "modifyTime": "2020-12-16T11:52:24.477Z",
  "modifyUser": "some-user@some-company-cloud.com",
  "ancestry": {
    "parents": []
  },
  "meta": [],
  "data": {
    "Source": "Example Data Source",
    "ExistenceKind": "partition-id:reference-data--ExistenceKind:Actual:",
    "Datasets": [
      "partition-id:dataset--File.Image.TIFF:b856aa77-b4fc-4e76-b482-e056eb765b4e:",
      "partition-id:dataset--File.Image.WorldFile:c4323916-d7bc-4777-9243-98654aba6d78:"
    ],
    "Artefacts": [],
    "IsExtendedLoad": true,
    "IsDiscoverable": true,
    "Name": "Example Name",
    "Description": "Example Description",
    "CreationDateTime": "2020-02-13T09:13:15.55Z",
    "Tags": [],
    "SpatialArea": {
      "QualitativeSpatialAccuracyTypeID": "partition-id:reference-data--QualitativeSpatialAccuracyType:Confirmed:",
      "AsIngestedCoordinates": {
        "type": "AnyCrsFeatureCollection",
        "CoordinateReferenceSystemID": "partition-id:reference-data--CoordinateReferenceSystem:ProjectedCRS::EPSG::32617:",
        "persistableReferenceCrs": "{\"authCode\":{\"auth\":\"EPSG\",\"code\":\"32617\"},\"name\":\"WGS_1984_UTM_Zone_17N\",\"type\":\"LBC\",\"ver\":\"PE_10_3_1\",\"wkt\":\"PROJCS[\\\"WGS_1984_UTM_Zone_17N\\\",GEOGCS[\\\"GCS_WGS_1984\\\",DATUM[\\\"D_WGS_1984\\\",SPHEROID[\\\"WGS_1984\\\",6378137.0,298.257223563]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],PROJECTION[\\\"Transverse_Mercator\\\"],PARAMETER[\\\"False_Easting\\\",500000.0],PARAMETER[\\\"False_Northing\\\",0.0],PARAMETER[\\\"Central_Meridian\\\",-81.0],PARAMETER[\\\"Scale_Factor\\\",0.9996],PARAMETER[\\\"Latitude_Of_Origin\\\",0.0],UNIT[\\\"Meter\\\",1.0],AUTHORITY[\\\"EPSG\\\",32617]]\"}",
        "features": [
          {
            "type": "AnyCrsFeature",
            "properties": {},
            "geometry": {
              "type": "AnyCrsPolygon",
              "coordinates": [
                [
                  [
                    740726.437,
                    4557390.415
                  ],
                  [
                    740726.437,
                    4540826.3638
                  ],
                  [
                    752996.4658,
                    4540826.3638
                  ],
                  [
                    752996.4658,
                    4557390.415
                  ],
                  [
                    740726.437,
                    4557390.415
                  ]
                ]
              ]
            }
          }
        ],
        "bbox": [
          740726.437,
          4540826.3638,
          752996.4658,
          4557390.415
        ]
      },
      "Wgs84Coordinates": {
        "features": [
          {
            "geometry": {
              "coordinates": [
                [
                  [
                    -78.13209673252226,
                    41.1321361683222
                  ],
                  [
                    -78.13856753701776,
                    40.98311159610902
                  ],
                  [
                    -77.99290507122409,
                    40.97940090798378
                  ],
                  [
                    -77.9861060528178,
                    41.12840607204585
                  ],
                  [
                    -78.13209673252226,
                    41.1321361683222
                  ]
                ]
              ],
              "type": "Polygon"
            },
            "properties": {},
            "type": "Feature"
          }
        ],
        "properties": {},
        "type": "FeatureCollection",
        "bbox": [
          -78.13856753701776,
          40.97940090798378,
          -77.9861060528178,
          41.1321361683222
        ]
      },
      "AppliedOperations": [
        "conversion from WGS_1984_UTM_Zone_17N to GCS_WGS_1984; 5 points converted"
      ],
      "SpatialParameterTypeID": "partition-id:reference-data--SpatialParameterType:Outline:",
      "SpatialGeometryTypeID": "partition-id:reference-data--SpatialGeometryType:Polygon:"
    },
    "GeoContexts": [
      {
        "GeoPoliticalEntityID": "partition-id:master-data--GeoPoliticalEntity:Pennsylvania:",
        "GeoTypeID": "partition-id:reference-data--GeoPoliticalEntityType:State:"
      }
    ],
    "SubmitterName": "Example SubmitterName",
    "BusinessActivities": [],
    "AuthorIDs": [],
    "LineageAssertions": [],
    "EmbeddedBinGrid": {
      "BinGridName": "Map Grid",
      "BinGridDefinitionMethodTypeID": "partition-id:reference-data--BinGridDefinitionMethodType:P6:",
      "ABCDBinGridLocalCoordinates": [
        {
          "X": 0,
          "Y": 0
        },
        {
          "X": 0,
          "Y": 6793
        },
        {
          "X": 5032,
          "Y": 6793
        },
        {
          "X": 5032,
          "Y": 0
        }
      ],
      "ABCDBinGridSpatialLocation": {
        "AsIngestedCoordinates": {
          "type": "AnyCrsFeatureCollection",
          "CoordinateReferenceSystemID": "partition-id:reference-data--CoordinateReferenceSystem:ProjectedCRS::EPSG::32617:",
          "persistableReferenceCrs": "{\"authCode\":{\"auth\":\"EPSG\",\"code\":\"32617\"},\"name\":\"WGS_1984_UTM_Zone_17N\",\"type\":\"LBC\",\"ver\":\"PE_10_3_1\",\"wkt\":\"PROJCS[\\\"WGS_1984_UTM_Zone_17N\\\",GEOGCS[\\\"GCS_WGS_1984\\\",DATUM[\\\"D_WGS_1984\\\",SPHEROID[\\\"WGS_1984\\\",6378137.0,298.257223563]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],PROJECTION[\\\"Transverse_Mercator\\\"],PARAMETER[\\\"False_Easting\\\",500000.0],PARAMETER[\\\"False_Northing\\\",0.0],PARAMETER[\\\"Central_Meridian\\\",-81.0],PARAMETER[\\\"Scale_Factor\\\",0.9996],PARAMETER[\\\"Latitude_Of_Origin\\\",0.0],UNIT[\\\"Meter\\\",1.0],AUTHORITY[\\\"EPSG\\\",32617]]\"}",
          "features": [
            {
              "type": "AnyCrsFeature",
              "properties": {},
              "geometry": {
                "type": "AnyCrsMultiPoint",
                "coordinates": [
                  [
                    740726.437,
                    4557390.415
                  ],
                  [
                    740726.437,
                    4540826.3638
                  ],
                  [
                    752996.4658,
                    4540826.3638
                  ],
                  [
                    752996.4658,
                    4557390.415
                  ]
                ]
              }
            }
          ],
          "bbox": [
            740726.437,
            4540826.3638,
            752996.4658,
            4557390.415
          ]
        }
      },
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
    },
    "ImageTypeID": "partition-id:reference-data--GeoReferencedImageType:HorizontalExactMap:",
    "ExtensionProperties": {}
  }
}
```

</details>

1. [`dataset--File.Image.TIFF`](dataset/File.Image.TIFF-Example.json) with
   actual [image here](https://download.osgeo.org/geotiff/samples/usgs/o41078a1.tif), and

<details>

<summary markdown="span"><code>dataset--File.Image.TIFF</code> record</summary>

<OsduImportJSON>[`dataset--File.Image.TIFF` record](dataset/File.Image.TIFF-Example.json)</OsduImportJSON>

```json
{
  "id": "partition-id:dataset--File.Image.TIFF:b856aa77-b4fc-4e76-b482-e056eb765b4e",
  "kind": "osdu:wks:dataset--File.Image.TIFF:1.0.0",
  "version": 1628848344926332,
  "acl": {
    "owners": [
      "someone@company.com"
    ],
    "viewers": [
      "someone@company.com"
    ]
  },
  "legal": {
    "legaltags": [
      "Example legaltags"
    ],
    "otherRelevantDataCountries": [
      "US"
    ],
    "status": "compliant"
  },
  "tags": {
    "NameOfKey": "String value"
  },
  "createTime": "2021-08-13T09:46:20.163Z",
  "createUser": "some-user@some-company-cloud.com",
  "modifyTime": "2021-08-13T09:52:24.477Z",
  "modifyUser": "some-user@some-company-cloud.com",
  "ancestry": {
    "parents": []
  },
  "meta": [],
  "data": {
    "ResourceHomeRegionID": "partition-id:reference-data--OSDURegion:AWSEastUSA:",
    "ResourceHostRegionIDs": [
      "partition-id:reference-data--OSDURegion:AWSEastUSA:"
    ],
    "Source": "USGS map example from https://download.osgeo.org/geotiff/samples/usgs/",
    "ExistenceKind": "partition-id:reference-data--ExistenceKind:Prototype:",
    "Name": "Karthaus, PA, USA",
    "Description": "Digitized map example from OSGEO (originally from USGS)",
    "TotalSize": "6238706",
    "EncodingFormatTypeID": "partition-id:reference-data--EncodingFormatType:image%2Ftiff:",
    "SchemaFormatTypeID": "partition-id:reference-data--SchemaFormatType:Image.TIFF:",
    "Endian": "BIG",
    "DatasetProperties": {
      "FileSourceInfo": {
        "FileSource": "s3://default_bucket/r1/data/provided/documents/geo-reference-image/samples/usgs/o41078a1.tif",
        "PreloadFilePath": "https://download.osgeo.org/geotiff/samples/usgs/o41078a1.tif",
        "Name": "o41078a1.tif",
        "FileSize": "6238706",
        "EncodingFormatTypeID": "partition-id:reference-data--EncodingFormatType:image%2Ftiff:",
        "Checksum": "d41d8cd98f00b204e9800998ecf8427e",
        "ChecksumAlgorithm": "SHA-256"
      }
    },
    "ExtensionProperties": {}
  }
}
```

</details>

2. [`dataset--File.Image.WorldFile`](dataset/File.Image.WorldFile-Example.json) referring to content as
   in [this file](dataset/o41078a1.lgo.txt).

<details>

<summary markdown="span"><code>dataset--File.Image.WorldFile</code> record</summary>

<OsduImportJSON>[`dataset--File.Image.WorldFile` record](dataset/File.Image.WorldFile-Example.json)</OsduImportJSON>

```json
{
  "id": "partition-id:dataset--File.Image.WorldFile:c4323916-d7bc-4777-9243-98654aba6d78",
  "kind": "osdu:wks:dataset--File.Image.WorldFile:1.0.0",
  "version": 1562066009929332,
  "acl": {
    "owners": [
      "someone@company.com"
    ],
    "viewers": [
      "someone@company.com"
    ]
  },
  "legal": {
    "legaltags": [
      "Example legaltags"
    ],
    "otherRelevantDataCountries": [
      "US"
    ],
    "status": "compliant"
  },
  "tags": {
    "NameOfKey": "String value"
  },
  "createTime": "2020-12-16T11:46:20.163Z",
  "createUser": "some-user@some-company-cloud.com",
  "modifyTime": "2020-12-16T11:52:24.477Z",
  "modifyUser": "some-user@some-company-cloud.com",
  "ancestry": {
    "parents": []
  },
  "meta": [],
  "data": {
    "Source": "USGS world file example from https://download.osgeo.org/geotiff/samples/usgs/",
    "ExistenceKind": "partition-id:reference-data--ExistenceKind:Actual:",
    "Name": "World-file for o41078a1.tif",
    "TotalSize": "1496",
    "Endian": "BIG",
    "DatasetProperties": {
      "FileSourceInfo": {
        "FileSource": "s3://default_bucket/r1/data/provided/documents/geo-reference-image/samples/usgs/o41078a1.lgo.txt",
        "PreloadFilePath": "https://download.osgeo.org/geotiff/samples/usgs/o41078a1.lgo",
        "Name": "o41078a1.lgo.txt",
        "FileSize": "1496"
      }
    },
    "Checksum": "d41d8cd98f00b204e9800998ecf8427e",
    "SpatialReference": {
      "CoordinateReferenceSystemID": "partition-id:reference-data--CoordinateReferenceSystem:BoundCRS.OSDU::32021::15851:",
      "PersistableReferenceCRS": "{\"authCode\":{\"auth\":\"EPSG\",\"code\":\"32617\"},\"name\":\"WGS_1984_UTM_Zone_17N\",\"type\":\"LBC\",\"ver\":\"PE_10_3_1\",\"wkt\":\"PROJCS[\\\"WGS_1984_UTM_Zone_17N\\\",GEOGCS[\\\"GCS_WGS_1984\\\",DATUM[\\\"D_WGS_1984\\\",SPHEROID[\\\"WGS_1984\\\",6378137.0,298.257223563]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],PROJECTION[\\\"Transverse_Mercator\\\"],PARAMETER[\\\"False_Easting\\\",500000.0],PARAMETER[\\\"False_Northing\\\",0.0],PARAMETER[\\\"Central_Meridian\\\",-81.0],PARAMETER[\\\"Scale_Factor\\\",0.9996],PARAMETER[\\\"Latitude_Of_Origin\\\",0.0],UNIT[\\\"Meter\\\",1.0],AUTHORITY[\\\"EPSG\\\",32617]]\"}"
    },
    "ExtensionProperties": {}
  }
}
```

</details>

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

<details>

<summary markdown="span">this matching reference data record</summary>

<OsduImportJSON>[this matching reference data record](reference-data/EPSG-32617.json)</OsduImportJSON>

```json
{
  "id": "partition-id:reference-data--CoordinateReferenceSystem:ProjectedCRS::EPSG::32617",
  "kind": "osdu:wks:reference-data--CoordinateReferenceSystem:1.0.0",
  "acl": {
    "owners": [
      "{{DATA_OWNERS_GROUP}}"
    ],
    "viewers": [
      "{{DATA_VIEWERS_GROUP}}"
    ]
  },
  "legal": {
    "legaltags": [
      "{{LEGAL_TAG}}"
    ],
    "otherRelevantDataCountries": [
      "{{ISO_3166_ALPHA_2_CODE}}"
    ]
  },
  "data": {
    "BaseCRS": {
      "AuthorityCode": {
        "Authority": "EPSG",
        "Code": 4326
      },
      "BaseCRSID": "partition-id:reference-data--CoordinateReferenceSystem:GeodeticCRS::EPSG::4326:",
      "Name": "WGS 84"
    },
    "Code": "32617",
    "CodeAsNumber": 32617,
    "CodeSpace": "EPSG",
    "CoordinateReferenceSystemType": "ProjectedCRS",
    "CoordinateSystem": {
      "AuthorityCode": {
        "Authority": "EPSG",
        "Code": 4400
      },
      "Name": "Cartesian 2D CS. Axes: easting, northing (E,N). Orientations: east, north. UoM: m.",
      "HorizontalAxisUnitID": "partition-id:reference-data--UnitOfMeasure:m:"
    },
    "Datum": {},
    "ID": "ProjectedCRS::EPSG::32617",
    "Kind": "projected",
    "Name": "WGS 84 / UTM zone 17N",
    "PersistableReference": "{\"authCode\":{\"auth\":\"EPSG\",\"code\":\"32617\"},\"name\":\"WGS_1984_UTM_Zone_17N\",\"type\":\"LBC\",\"ver\":\"PE_10_3_1\",\"wkt\":\"PROJCS[\\\"WGS_1984_UTM_Zone_17N\\\",GEOGCS[\\\"GCS_WGS_1984\\\",DATUM[\\\"D_WGS_1984\\\",SPHEROID[\\\"WGS_1984\\\",6378137.0,298.257223563]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],PROJECTION[\\\"Transverse_Mercator\\\"],PARAMETER[\\\"False_Easting\\\",500000.0],PARAMETER[\\\"False_Northing\\\",0.0],PARAMETER[\\\"Central_Meridian\\\",-81.0],PARAMETER[\\\"Scale_Factor\\\",0.9996],PARAMETER[\\\"Latitude_Of_Origin\\\",0.0],UNIT[\\\"Meter\\\",1.0],AUTHORITY[\\\"EPSG\\\",32617]]\"}",
    "PreferredUsage": {
      "AuthorityCode": {
        "Authority": "EPSG",
        "Code": 7528
      },
      "Extent": {
        "AuthorityCode": {
          "Authority": "EPSG",
          "Code": 2032
        },
        "BoundingBoxEastBoundLongitude": -78.0,
        "BoundingBoxNorthBoundLatitude": 84.0,
        "BoundingBoxSouthBoundLatitude": 0.0,
        "BoundingBoxWestBoundLongitude": -84.0,
        "Name": "World - N hemisphere - 84\u00b0W to 78\u00b0W - by country"
      },
      "Name": "World - N hemisphere - 84\u00b0W to 78\u00b0W - by country",
      "Scope": {
        "AuthorityCode": {
          "Authority": "EPSG",
          "Code": 1142
        },
        "Name": "Engineering survey, topographic mapping."
      }
    },
    "Projection": {
      "AuthorityCode": {
        "Authority": "EPSG",
        "Code": 16017
      },
      "Name": "UTM zone 17N"
    },
    "RevisionDate": "2020-03-14T00:00:00Z",
    "Usages": [
      {
        "AuthorityCode": {
          "Authority": "EPSG",
          "Code": 7528
        },
        "Extent": {
          "AuthorityCode": {
            "Authority": "EPSG",
            "Code": 2032
          },
          "BoundingBoxEastBoundLongitude": -78.0,
          "BoundingBoxNorthBoundLatitude": 84.0,
          "BoundingBoxSouthBoundLatitude": 0.0,
          "BoundingBoxWestBoundLongitude": -84.0,
          "Name": "World - N hemisphere - 84\u00b0W to 78\u00b0W - by country"
        },
        "Name": "World - N hemisphere - 84\u00b0W to 78\u00b0W - by country",
        "Scope": {
          "AuthorityCode": {
            "Authority": "EPSG",
            "Code": 1142
          },
          "Name": "Engineering survey, topographic mapping."
        }
      }
    ]
  }
}

```

</details>

With this the AsIngestedCoordinates can be computed and checked against the corner coordinates.  
The outline on the world map looks like this:

![Outline](illustrations/o41078a1-outline.png)

[Back to TOC](#TOC)

### Seismic Time Slice - Images with Vertical Location

This [example record](./work-product-component/SeismicImage-Example-embeddedSRD.json) demonstrates a horizontal seismic
slice as geo-referenced image with embedded vertical reference, i.e., the time/depth zero reference level. This is
conveniently used for ad-hoc references.

<details>

<summary markdown="span">example record</summary>

<OsduImportJSON>[example record](./work-product-component/SeismicImage-Example-embeddedSRD.json)</OsduImportJSON>

```json
{
  "id": "partition-id:work-product-component--GeoReferencedImage:d1ab7738-7535-56ca-b726-2f95e0e2e522",
  "kind": "osdu:wks:work-product-component--GeoReferencedImage:1.0.0",
  "version": 1562066009929332,
  "acl": {
    "owners": [
      "someone@company.com"
    ],
    "viewers": [
      "someone@company.com"
    ]
  },
  "legal": {
    "legaltags": [
      "Example legaltags"
    ],
    "otherRelevantDataCountries": [
      "US"
    ],
    "status": "compliant"
  },
  "tags": {
    "NameOfKey": "String value"
  },
  "createTime": "2020-12-16T11:46:20.163Z",
  "createUser": "some-user@some-company-cloud.com",
  "modifyTime": "2020-12-16T11:52:24.477Z",
  "modifyUser": "some-user@some-company-cloud.com",
  "ancestry": {
    "parents": []
  },
  "meta": [
    {
      "kind": "Unit",
      "name": "m",
      "persistableReference": "{\"abcd\":{\"a\":0.0,\"b\":1.0,\"c\":1.0,\"d\":0.0},\"symbol\":\"m\",\"baseMeasurement\":{\"ancestry\":\"L\",\"type\":\"UM\"},\"type\":\"UAD\"}",
      "unitOfMeasureID": "partition-id:reference-data--UnitOfMeasure:m:",
      "propertyNames": [
        "EmbeddedReferenceLevel.SeismicDatumOffset"
      ]
    },
    {
      "kind": "Unit",
      "name": "ms",
      "persistableReference": "{\"abcd\":{\"a\":0.0,\"b\":0.001,\"c\":1.0,\"d\":0.0},\"symbol\":\"ms\",\"baseMeasurement\":{\"ancestry\":\"T\",\"type\":\"UM\"},\"type\":\"UAD\"}",
      "unitOfMeasureID": "partition-id:reference-data--UnitOfMeasure:m:",
      "propertyNames": [
        "VerticalLevel"
      ]
    },
    {
      "kind": "Unit",
      "name": "m/s",
      "persistableReference": "{\"abcd\":{\"a\":0.0,\"b\":1.0,\"c\":1.0,\"d\":0.0},\"symbol\":\"m/s\",\"baseMeasurement\":{\"ancestry\":\"L/T\",\"type\":\"UM\"},\"type\":\"UAD\"}",
      "unitOfMeasureID": "partition-id:reference-data--UnitOfMeasure:m%2Fs:",
      "propertyNames": [
        "EmbeddedReferenceLevel.SeismicReplacementVelocity"
      ]
    }
  ],
  "data": {
    "Datasets": [
      "dataset--File.GenericImage.JPEG:22dca0b5-943d-52cb-9312-8e6c6fb9b25d:"
    ],
    "Artefacts": [],
    "IsExtendedLoad": false,
    "IsDiscoverable": true,
    "Name": "Seismic Slice",
    "Tags": [],
    "SpatialArea": {
      "SpatialLocationCoordinatesDate": "2020-02-13T09:13:15.55Z",
      "QuantitativeAccuracyBandID": "partition-id:reference-data--QuantitativeAccuracyBand:Length.LessThan1m:",
      "QualitativeSpatialAccuracyTypeID": "partition-id:reference-data--QualitativeSpatialAccuracyType:Confirmed:",
      "CoordinateQualityCheckPerformedBy": "Example CoordinateQualityCheckPerformedBy",
      "CoordinateQualityCheckDateTime": "2020-02-13T09:13:15.55Z",
      "CoordinateQualityCheckRemarks": [
        "Example CoordinateQualityCheckRemarks"
      ],
      "AsIngestedCoordinates": {
        "type": "AnyCrsFeatureCollection",
        "CoordinateReferenceSystemID": "partition-id:reference-data--CoordinateReferenceSystem:BoundCRS::OSDU::23031024:",
        "persistableReferenceCrs": "{\"authCode\":{\"auth\":\"OSDU\",\"code\":\"23031024\"},\"type\":\"EBC\",\"ver\":\"PE_10_3_1\",\"name\":\"ED50 * EPSG-Nor S62 2001 / UTM zone 31N [23031,1613]\",\"lateBoundCRS\":{\"authCode\":{\"auth\":\"EPSG\",\"code\":\"23031\"},\"type\":\"LBC\",\"ver\":\"PE_10_3_1\",\"name\":\"ED50 / UTM zone 31N\",\"wkt\":\"PROJCS[\\\"ED_1950_UTM_Zone_31N\\\",GEOGCS[\\\"GCS_European_1950\\\",DATUM[\\\"D_European_1950\\\",SPHEROID[\\\"International_1924\\\",6378388.0,297.0]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],PROJECTION[\\\"Transverse_Mercator\\\"],PARAMETER[\\\"False_Easting\\\",500000.0],PARAMETER[\\\"False_Northing\\\",0.0],PARAMETER[\\\"Central_Meridian\\\",3.0],PARAMETER[\\\"Scale_Factor\\\",0.9996],PARAMETER[\\\"Latitude_Of_Origin\\\",0.0],UNIT[\\\"Meter\\\",1.0],AUTHORITY[\\\"EPSG\\\",23031]]\"},\"singleCT\":{\"authCode\":{\"auth\":\"EPSG\",\"code\":\"1613\"},\"type\":\"ST\",\"ver\":\"PE_10_3_1\",\"name\":\"ED50 to WGS 84 (24)\",\"wkt\":\"GEOGTRAN[\\\"ED_1950_To_WGS_1984_24\\\",GEOGCS[\\\"GCS_European_1950\\\",DATUM[\\\"D_European_1950\\\",SPHEROID[\\\"International_1924\\\",6378388.0,297.0]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],GEOGCS[\\\"GCS_WGS_1984\\\",DATUM[\\\"D_WGS_1984\\\",SPHEROID[\\\"WGS_1984\\\",6378137.0,298.257223563]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],METHOD[\\\"Position_Vector\\\"],PARAMETER[\\\"X_Axis_Translation\\\",-90.365],PARAMETER[\\\"Y_Axis_Translation\\\",-101.13],PARAMETER[\\\"Z_Axis_Translation\\\",-123.384],PARAMETER[\\\"X_Axis_Rotation\\\",0.333],PARAMETER[\\\"Y_Axis_Rotation\\\",0.077],PARAMETER[\\\"Z_Axis_Rotation\\\",0.894],PARAMETER[\\\"Scale_Difference\\\",1.994],AUTHORITY[\\\"EPSG\\\",1613]]\"}}",
        "features": [
          {
            "type": "AnyCrsFeature",
            "properties": {},
            "geometry": {
              "type": "AnyCrsMultiPoint",
              "coordinates": [
                [
                  438727.0,
                  6475514.4
                ],
                [
                  431401.3,
                  6477341.0
                ],
                [
                  432562.5,
                  6481998.4
                ],
                [
                  439888.3,
                  6480171.9
                ]
              ]
            }
          }
        ],
        "bbox": [
          431401.3,
          6475514.4,
          439888.3,
          6481998.4
        ]
      },
      "Wgs84Coordinates": {
        "type": "FeatureCollection",
        "features": [
          {
            "type": "Feature",
            "properties": {},
            "geometry": {
              "type": "MultiPoint",
              "coordinates": [
                [
                  1.823767236,
                  58.42946998
                ],
                [
                  1.949673713,
                  58.4141567
                ],
                [
                  1.968324105,
                  58.45614207
                ],
                [
                  1.84227351,
                  58.47147214
                ]
              ]
            }
          }
        ],
        "bbox": [
          1.823767236,
          58.4141567,
          1.968324105,
          58.45614207
        ]
      },
      "AppliedOperations": [
        "conversion from ED_1950_UTM_Zone_31N to GCS_European_1950; 4 points converted",
        "transformation GCS_European_1950 to GCS_WGS_1984 using ED_1950_To_WGS_1984_24; 4 points successfully transformed"
      ],
      "SpatialParameterTypeID": "partition-id:reference-data--SpatialParameterType:Outline:",
      "SpatialGeometryTypeID": "partition-id:reference-data--SpatialGeometryType:MultiPoint:"
    },
    "GeoContexts": [
      {
        "FieldID": "partition-id:master-data--Field:Volve:",
        "GeoTypeID": "Field"
      }
    ],
    "LineageAssertions": [
      {
        "ID": "partition-id:work-product-component--SeismicTraceData:1f855537-dea8-5b2a-a6d6-63fc9a0bbac1:",
        "LineageRelationshipType": "partition-id:reference-data--LineageRelationshipType:Direct:"
      }
    ],
    "SharedBinGridID": "partition-id:work-product-component--SeismicBinGrid:911bb71f-06ab-4deb-8e68-b8c9229dc76b:",
    "EmbeddedReferenceLevel": {
      "Height": 0.0,
      "VerticalCoordinateReferenceSystemID": "partition-id:reference-data--CoordinateReferenceSystem:VerticalCRS::EPSG::5714:",
      "VerticalMeasurementTypeID": "namespace:reference-data--VerticalMeasurementType:SRD:",
      "VerticalMeasurementPathID": "namespace:reference-data--VerticalMeasurementPath:ELEV:",
      "VerticalUncertainty": 0.3,
      "SeismicReplacementVelocity": 1480.0
    },
    "AssociatedObjectID": "partition-id:work-product-component--SeismicTraceData:1f855537-dea8-5b2a-a6d6-63fc9a0bbac1:",
    "ImageTypeID": "partition-id:reference-data--GeoReferencedImageType:HorizontalMap:",
    "VerticalLevel": 2000,
    "ExtensionProperties": {}
  }
}
```

</details>

The reference description looks like:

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
seismic reference datum (SRD) aligned with Mean Sea Level.

<details>

<summary markdown="span"><code>master-data--ReferenceLevel</code> record</summary>

<OsduImportJSON>[`master-data--ReferenceLevel` record](master-data/ReferenceLevel-SharedSRD.json)</OsduImportJSON>

```json
{
  "id": "partition-id:master-data--ReferenceLevel:SRD-at-MSL",
  "kind": "osdu:wks:master-data--ReferenceLevel:1.0.0",
  "version": 1562066009929332,
  "acl": {
    "owners": [
      "someone@company.com"
    ],
    "viewers": [
      "someone@company.com"
    ]
  },
  "legal": {
    "legaltags": [
      "Example legaltags"
    ],
    "otherRelevantDataCountries": [
      "US"
    ]
  },
  "tags": {},
  "createTime": "2020-12-16T11:46:20.163Z",
  "createUser": "some-user@some-company-cloud.com",
  "modifyTime": "2020-12-16T11:52:24.477Z",
  "modifyUser": "some-user@some-company-cloud.com",
  "ancestry": {
    "parents": []
  },
  "meta": [
    {
      "kind": "Unit",
      "name": "m",
      "persistableReference": "{\"abcd\":{\"a\":0.0,\"b\":1.0,\"c\":1.0,\"d\":0.0},\"symbol\":\"m\",\"baseMeasurement\":{\"ancestry\":\"L\",\"type\":\"UM\"},\"type\":\"UAD\"}",
      "unitOfMeasureID": "partition-id:reference-data--UnitOfMeasure:m:",
      "propertyNames": [
        "Height",
        "VerticalUncertainty"
      ]
    },
    {
      "kind": "Unit",
      "name": "m/s",
      "persistableReference": "{\"abcd\":{\"a\":0.0,\"b\":1.0,\"c\":1.0,\"d\":0.0},\"symbol\":\"m/s\",\"baseMeasurement\":{\"ancestry\":\"L/T\",\"type\":\"UM\"},\"type\":\"UAD\"}",
      "unitOfMeasureID": "partition-id:reference-data--UnitOfMeasure:m%2Fs:",
      "propertyNames": [
        "SeismicReplacementVelocity"
      ]
    }
  ],
  "data": {
    "ExistenceKind": "partition-id:reference-data--ExistenceKind:Actual:",
    "SpatialLocation": {
      "Wgs84Coordinates": {
        "type": "FeatureCollection",
        "features": [
          {
            "type": "Feature",
            "properties": {},
            "geometry": {
  "type": "Polygon",
  "coordinates": [
    [
      [
        -180.0,
        -90.0
      ],
      [
        180.0,
        -90.0
      ],
     [
        180.0,
        90.0
      ],
      [
        -180.0,
        90.0
      ],
      [
        -180.0,
        -90.0
      ]
    ]
  ]
}
          }
        ]
      },
      "SpatialParameterTypeID": "partition-id:reference-data--SpatialParameterType:Outline:",
      "SpatialGeometryTypeID": "partition-id:reference-data--SpatialGeometryType:Polygon:"
    },
    "Name": "SRD at MSL",
    "Description": "The seismic reference datum at Mean Sea Level.",
    "Height": 0.0,
    "VerticalCoordinateReferenceSystemID": "partition-id:reference-data--CoordinateReferenceSystem:VerticalCRS::EPSG::5714:",
    "VerticalMeasurementTypeID": "partition-id:reference-data--VerticalMeasurementType:SRD:",
    "WellboreTVDTrajectoryID": "partition-id:work-product-component--WellboreTrajectory:WellboreTrajectory-911bb71f-06ab-4deb-8e68-b8c9229dc76b:",
    "VerticalUncertainty": 0.3,
    "SeismicReplacementVelocity": 1480.0,
    "ExtensionProperties": {}
  }
}
```

</details>

In the `GeoReferencedImage` [example record](work-product-component/SeismicImage-Example-sharedSRD.json) this will look
like this:

```json
{
  "SharedReferenceLevelID": "partition-id:master-data--ReferenceLevel:SRD-at-MSL:"
}
```

<details>

<summary markdown="span"><code>GeoReferencedImage</code> example record</summary>

<OsduImportJSON>[`GeoReferencedImage` example record](work-product-component/SeismicImage-Example-sharedSRD.json)</OsduImportJSON>

```json
{
  "id": "partition-id:work-product-component--GeoReferencedImage:5b29bf34-0d54-49fb-873e-cf42fbb91d40",
  "kind": "osdu:wks:work-product-component--GeoReferencedImage:1.0.0",
  "version": 1562066009929332,
  "acl": {
    "owners": [
      "someone@company.com"
    ],
    "viewers": [
      "someone@company.com"
    ]
  },
  "legal": {
    "legaltags": [
      "Example legaltags"
    ],
    "otherRelevantDataCountries": [
      "US"
    ],
    "status": "compliant"
  },
  "tags": {
    "NameOfKey": "String value"
  },
  "createTime": "2020-12-16T11:46:20.163Z",
  "createUser": "some-user@some-company-cloud.com",
  "modifyTime": "2020-12-16T11:52:24.477Z",
  "modifyUser": "some-user@some-company-cloud.com",
  "ancestry": {
    "parents": []
  },
  "meta": [
    {
      "kind": "Unit",
      "name": "ms",
      "persistableReference": "{\"abcd\":{\"a\":0.0,\"b\":0.001,\"c\":1.0,\"d\":0.0},\"symbol\":\"ms\",\"baseMeasurement\":{\"ancestry\":\"T\",\"type\":\"UM\"},\"type\":\"UAD\"}",
      "unitOfMeasureID": "partition-id:reference-data--UnitOfMeasure:m:",
      "propertyNames": [
        "VerticalLevel"
      ]
    }
  ],
  "data": {
    "Datasets": [
      "dataset--File.GenericImage.JPEG:22dca0b5-943d-52cb-9312-8e6c6fb9b25d:"
    ],
    "Artefacts": [],
    "IsExtendedLoad": false,
    "IsDiscoverable": true,
    "Name": "Seismic Slice",
    "Tags": [],
    "SpatialArea": {
      "SpatialLocationCoordinatesDate": "2020-02-13T09:13:15.55Z",
      "QuantitativeAccuracyBandID": "partition-id:reference-data--QuantitativeAccuracyBand:Length.LessThan1m:",
      "QualitativeSpatialAccuracyTypeID": "partition-id:reference-data--QualitativeSpatialAccuracyType:Confirmed:",
      "CoordinateQualityCheckPerformedBy": "Example CoordinateQualityCheckPerformedBy",
      "CoordinateQualityCheckDateTime": "2020-02-13T09:13:15.55Z",
      "CoordinateQualityCheckRemarks": [
        "Example CoordinateQualityCheckRemarks"
      ],
      "AsIngestedCoordinates": {
        "type": "AnyCrsFeatureCollection",
        "CoordinateReferenceSystemID": "partition-id:reference-data--CoordinateReferenceSystem:BoundCRS::OSDU::23031024:",
        "persistableReferenceCrs": "{\"authCode\":{\"auth\":\"OSDU\",\"code\":\"23031024\"},\"type\":\"EBC\",\"ver\":\"PE_10_3_1\",\"name\":\"ED50 * EPSG-Nor S62 2001 / UTM zone 31N [23031,1613]\",\"lateBoundCRS\":{\"authCode\":{\"auth\":\"EPSG\",\"code\":\"23031\"},\"type\":\"LBC\",\"ver\":\"PE_10_3_1\",\"name\":\"ED50 / UTM zone 31N\",\"wkt\":\"PROJCS[\\\"ED_1950_UTM_Zone_31N\\\",GEOGCS[\\\"GCS_European_1950\\\",DATUM[\\\"D_European_1950\\\",SPHEROID[\\\"International_1924\\\",6378388.0,297.0]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],PROJECTION[\\\"Transverse_Mercator\\\"],PARAMETER[\\\"False_Easting\\\",500000.0],PARAMETER[\\\"False_Northing\\\",0.0],PARAMETER[\\\"Central_Meridian\\\",3.0],PARAMETER[\\\"Scale_Factor\\\",0.9996],PARAMETER[\\\"Latitude_Of_Origin\\\",0.0],UNIT[\\\"Meter\\\",1.0],AUTHORITY[\\\"EPSG\\\",23031]]\"},\"singleCT\":{\"authCode\":{\"auth\":\"EPSG\",\"code\":\"1613\"},\"type\":\"ST\",\"ver\":\"PE_10_3_1\",\"name\":\"ED50 to WGS 84 (24)\",\"wkt\":\"GEOGTRAN[\\\"ED_1950_To_WGS_1984_24\\\",GEOGCS[\\\"GCS_European_1950\\\",DATUM[\\\"D_European_1950\\\",SPHEROID[\\\"International_1924\\\",6378388.0,297.0]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],GEOGCS[\\\"GCS_WGS_1984\\\",DATUM[\\\"D_WGS_1984\\\",SPHEROID[\\\"WGS_1984\\\",6378137.0,298.257223563]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],METHOD[\\\"Position_Vector\\\"],PARAMETER[\\\"X_Axis_Translation\\\",-90.365],PARAMETER[\\\"Y_Axis_Translation\\\",-101.13],PARAMETER[\\\"Z_Axis_Translation\\\",-123.384],PARAMETER[\\\"X_Axis_Rotation\\\",0.333],PARAMETER[\\\"Y_Axis_Rotation\\\",0.077],PARAMETER[\\\"Z_Axis_Rotation\\\",0.894],PARAMETER[\\\"Scale_Difference\\\",1.994],AUTHORITY[\\\"EPSG\\\",1613]]\"}}",
        "features": [
          {
            "type": "AnyCrsFeature",
            "properties": {},
            "geometry": {
              "type": "AnyCrsMultiPoint",
              "coordinates": [
                [
                  438727.0,
                  6475514.4
                ],
                [
                  431401.3,
                  6477341.0
                ],
                [
                  432562.5,
                  6481998.4
                ],
                [
                  439888.3,
                  6480171.9
                ]
              ]
            }
          }
        ],
        "bbox": [
          431401.3,
          6475514.4,
          439888.3,
          6481998.4
        ]
      },
      "Wgs84Coordinates": {
        "type": "FeatureCollection",
        "features": [
          {
            "type": "Feature",
            "properties": {},
            "geometry": {
              "type": "MultiPoint",
              "coordinates": [
                [
                  1.823767236,
                  58.42946998
                ],
                [
                  1.949673713,
                  58.4141567
                ],
                [
                  1.968324105,
                  58.45614207
                ],
                [
                  1.84227351,
                  58.47147214
                ]
              ]
            }
          }
        ],
        "bbox": [
          1.823767236,
          58.4141567,
          1.968324105,
          58.45614207
        ]
      },
      "AppliedOperations": [
        "conversion from ED_1950_UTM_Zone_31N to GCS_European_1950; 4 points converted",
        "transformation GCS_European_1950 to GCS_WGS_1984 using ED_1950_To_WGS_1984_24; 4 points successfully transformed"
      ],
      "SpatialParameterTypeID": "partition-id:reference-data--SpatialParameterType:Outline:",
      "SpatialGeometryTypeID": "partition-id:reference-data--SpatialGeometryType:MultiPoint:"
    },
    "GeoContexts": [
      {
        "FieldID": "partition-id:master-data--Field:Volve:",
        "GeoTypeID": "Field"
      }
    ],
    "LineageAssertions": [
      {
        "ID": "partition-id:work-product-component--SeismicTraceData:1f855537-dea8-5b2a-a6d6-63fc9a0bbac1:",
        "LineageRelationshipType": "partition-id:reference-data--LineageRelationshipType:Direct:"
      }
    ],
    "SharedBinGridID": "partition-id:work-product-component--SeismicBinGrid:911bb71f-06ab-4deb-8e68-b8c9229dc76b:",
    "SharedReferenceLevelID": "partition-id:master-data--ReferenceLevel:SRD-at-MSL:",
    "AssociatedObjectID": "partition-id:work-product-component--SeismicTraceData:1f855537-dea8-5b2a-a6d6-63fc9a0bbac1:",
    "ImageTypeID": "partition-id:reference-data--GeoReferencedImageType:HorizontalMap:",
    "VerticalLevel": 2000,
    "ExtensionProperties": {}
  }
}
```

</details>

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

<details>

<summary markdown="span">File.Image.PNG dataset record</summary>

<OsduImportJSON>[File.Image.PNG dataset record](./dataset/File.Image.PNG-Example.json)</OsduImportJSON>

```json
{
  "id": "partition-id:dataset--File.GenericImage.PNG:22dca0b5-943d-52cb-9312-8e6c6fb9b25d",
  "kind": "osdu:wks:dataset--File.GenericImage.PNG:1.0.0",
  "version": 1628848344926332,
  "acl": {
    "owners": [
      "someone@company.com"
    ],
    "viewers": [
      "someone@company.com"
    ]
  },
  "legal": {
    "legaltags": [
      "Example legaltags"
    ],
    "otherRelevantDataCountries": [
      "US"
    ],
    "status": "compliant"
  },
  "tags": {
    "NameOfKey": "String value"
  },
  "createTime": "2021-08-13T09:46:20.163Z",
  "createUser": "some-user@some-company-cloud.com",
  "modifyTime": "2021-08-13T09:52:24.477Z",
  "modifyUser": "some-user@some-company-cloud.com",
  "ancestry": {
    "parents": []
  },
  "meta": [],
  "data": {
    "ExistenceKind": "partition-id:reference-data--ExistenceKind:Actual:",
    "Name": "NPD-LithoChartNorthSea",
    "Description": "As originally delivered by ACME.com.",
    "TotalSize": "13245217273",
    "EncodingFormatTypeID": "partition-id:reference-data--EncodingFormatType:image%2Fpng:",
    "SchemaFormatTypeID": "partition-id:reference-data--SchemaFormatType:Image.PNG:",
    "Endian": "BIG",
    "DatasetProperties": {
      "FileSourceInfo": {
        "FileSource": "s3://default_bucket/r1/data/provided/documents/geo-referenced-curtains/NPD-LithoChartNorthSea.png",
        "PreloadFilePath": "s3://staging-area/r7/raw-data/provided/documents/geo-referenced-curtains/NPD-LithoChartNorthSea.png",
        "PreloadFileCreateUser": "somebody@acme.org",
        "PreloadFileCreateDate": "2019-12-16T11:46:20.163Z",
        "PreloadFileModifyUser": "somebody.else@acme.org",
        "PreloadFileModifyDate": "2019-12-20T17:20:05.356Z",
        "Name": "NPD-LithoChartNorthSea.png",
        "FileSize": "95463",
        "EncodingFormatTypeID": "partition-id:reference-data--EncodingFormatType:image%2Fpng:",
        "Checksum": "d41d8cd98f00b204e9800998ecf8427e",
        "ChecksumAlgorithm": "SHA-256"
      }
    },
    "Checksum": "d41d8cd98f00b204e9800998ecf8427e",
    "ExtensionProperties": {}
  }
}
```

</details>

<details>

<summary markdown="span">work-product-component--GeoReferencedImage record</summary>

<OsduImportJSON>[work-product-component--GeoReferencedImage record](./work-product-component/Curtain-Example.json)</OsduImportJSON>

```json
{
  "id": "partition-id:work-product-component--GeoReferencedImage:d1ab7738-7535-56ca-b726-2f95e0e2e522",
  "kind": "osdu:wks:work-product-component--GeoReferencedImage:1.0.0",
  "version": 1562076009929332,
  "acl": {
    "owners": [
      "someone@company.com"
    ],
    "viewers": [
      "someone@company.com"
    ]
  },
  "legal": {
    "legaltags": [
      "Example legaltags"
    ],
    "otherRelevantDataCountries": [
      "US"
    ],
    "status": "compliant"
  },
  "tags": {
    "NameOfKey": "String value"
  },
  "createTime": "2020-12-16T11:46:20.163Z",
  "createUser": "some-user@some-company-cloud.com",
  "modifyTime": "2020-12-16T11:52:24.477Z",
  "modifyUser": "some-user@some-company-cloud.com",
  "ancestry": {
    "parents": []
  },
  "meta": [
    {
      "kind": "Unit",
      "name": "m",
      "persistableReference": "{\"abcd\":{\"a\":0.0,\"b\":1.0,\"c\":1.0,\"d\":0.0},\"symbol\":\"m\",\"baseMeasurement\":{\"ancestry\":\"L\",\"type\":\"UM\"},\"type\":\"UAD\"}",
      "unitOfMeasureID": "partition-id:reference-data--UnitOfMeasure:m:",
      "propertyNames": [
        "SeismicReferenceDatum.SeismicDatumOffset"
      ]
    },
    {
      "kind": "Unit",
      "name": "m/s",
      "persistableReference": "{\"abcd\":{\"a\":0.0,\"b\":1.0,\"c\":1.0,\"d\":0.0},\"symbol\":\"m/s\",\"baseMeasurement\":{\"ancestry\":\"L/T\",\"type\":\"UM\"},\"type\":\"UAD\"}",
      "unitOfMeasureID": "partition-id:reference-data--UnitOfMeasure:m%2Fs:",
      "propertyNames": [
        "SeismicReferenceDatum.SeismicReplacementVelocity"
      ]
    }
  ],
  "data": {
    "Source": "Example Data Source",
    "ExistenceKind": "partition-id:reference-data--ExistenceKind:Prototype:",
    "Datasets": [
      "partition-id:dataset--File.GenericImage.PNG:22dca0b5-943d-52cb-9312-8e6c6fb9b25d:"
    ],
    "Artefacts": [],
    "IsExtendedLoad": true,
    "IsDiscoverable": true,
    "Name": "NPD Lithostratigraphic Chart Norwegian North Sea",
    "Description": "Example Description",
    "CreationDateTime": "2020-02-13T09:13:15.55Z",
    "Tags": [
      "Example Tags"
    ],
    "SpatialArea": {
      "Wgs84Coordinates": {
        "type": "FeatureCollection",
        "features": [
          {
            "type": "Feature",
            "properties": {
              "CurtainHorizontalPixelPositions": [
                0,
                122,
                212,
                303,
                396,
                483,
                574,
                642
              ]
            },
            "geometry": {
              "type": "LineString",
              "coordinates": [
                [
                  6.13037109375,
                  57.27904276497778
                ],
                [
                  6.13037109375,
                  57.27904276497778
                ],
                [
                  2.79052734375,
                  57.71588512774503
                ],
                [
                  2.1752929687499996,
                  59.02924933736396
                ],
                [
                  2.5927734375,
                  59.833775202184206
                ],
                [
                  2.7685546874999996,
                  61.19621314083867
                ],
                [
                  3.44970703125,
                  60.909073282636484
                ],
                [
                  3.44970703125,
                  60.909073282636484
                ]
              ]
            }
          }
        ]
      },
      "SpatialGeometryTypeID": "partition-id:reference-data--SpatialGeometryType:LineString:"
    },
    "GeoContexts": [
      {
        "BasinID": "partition-id:master-data--Basin:SomeUniqueBasinID:",
        "GeoTypeID": "partition-id:reference-data--BasinType:ArcWrenchOceanContinent:"
      }
    ],
    "SubmitterName": "Example SubmitterName",
    "BusinessActivities": [
      "Example Business Activity"
    ],
    "AuthorIDs": [
      "NPD"
    ],
    "LineageAssertions": [
      {
        "ID": "partition-id:work-product-component--Document:NPD-NorthSea-Stratigraphy-1f855537-dea8-5b2a-a6d6-63fc9a0bbac1:",
        "LineageRelationshipType": "partition-id:reference-data--LineageRelationshipType:Direct:"
      }
    ],
    "AssociatedObjectID": "partition-id:work-product--AnyWorkProduct:AnyWorkProduct-911bb71f-06ab-4deb-8e68-b8c9229dc76b:",
    "ImageTypeID": "partition-id:reference-data--GeoReferencedImageType:HorizontalMap:",
    "ExtensionProperties": {}
  }
}
```
</details>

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


