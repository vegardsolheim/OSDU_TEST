[[_TOC_]]

# Seismic Manifest Loading

## Ingestion Use Case

The use case is the following:

1. A SEG-Y revision 0 bulk file is uploaded to the cloud.
2. A [manifest](Examples/Manifests/seismic-manifest.json) is prepared. This manifest conforms to the manifest schema as
  define in
  [this DD schema repo branch](../../../Generated/manifest/Manifest.1.0.0.json)
  .

<details>

<summary markdown="span">seismic-manifest</summary>

<OsduImportJSON>[seismic-manifest](Examples/Manifests/seismic-manifest.json)</OsduImportJSON>

```json
{
  "kind": "osdu:wks:Manifest:1.0.0",
  "ReferenceData": [],
  "MasterData": [],
  "Data": {
    "WorkProduct": {
      "kind": "osdu:wks:work-product--WorkProduct:1.0.0",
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
      "meta": [],
      "data": {
        "Source": "Equinor",
        "ResourceSecurityClassification": "partition-id:reference-data--ResourceSecurityClassification:RESTRICTED:",
        "ExistenceKind": "partition-id:reference-data--ExistenceKind:Actual:",
        "Components": [
          "surrogate-key:wpc-1"
        ],
        "Name": "ST0202R08-PS_PSDM_FULL_OFFSET_DEPTH",
        "Description": "ST0202R08-PS_PSDM_FULL_OFFSET_DEPTH.MIG_FIN.POST_STACK.3D.JS-017534.segy"
      }
    },
    "WorkProductComponents": [
      {
        "id": "surrogate-key:wpc-1",
        "kind": "osdu:wks:work-product-component--SeismicTraceData:1.0.0",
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
        "meta": [
          {
            "kind": "Unit",
            "name": "m",
            "persistableReference": "{\"scaleOffset\":{\"scale\":1.0,\"offset\":0.0},\"symbol\":\"m\",\"baseMeasurement\":{\"ancestry\":\"L\",\"type\":\"UM\"},\"type\":\"USO\"}",
            "coordinateReferenceSystemID": "partition-id:reference-data--UnitOfMeasure:m:",
            "propertyNames": [
              "StartDepth",
              "EndDepth",
              "TraceLength"
            ]
          },
          {
            "kind": "Unit",
            "name": "ms",
            "persistableReference": "{\"abcd\":{\"a\":0.0,\"b\":0.001,\"c\":1.0,\"d\":0.0},\"symbol\":\"ms\",\"baseMeasurement\":{\"ancestry\":\"T\",\"type\":\"UM\"},\"type\":\"UAD\"}",
            "coordinateReferenceSystemID": "partition-id:reference-data--UnitOfMeasure:ms:",
            "propertyNames": [
              "StartTime",
              "EndTime"
            ]
          },
          {
            "kind": "Unit",
            "name": "m/s",
            "persistableReference": "{\"scaleOffset\":{\"scale\":1.0,\"offset\":0.0},\"symbol\":\"m/s\",\"baseMeasurement\":{\"ancestry\":\"L/T\",\"type\":\"UM\"},\"type\":\"USO\"}",
            "coordinateReferenceSystemID": "partition-id:reference-data--UnitOfMeasure:m%2Fs:",
            "propertyNames": [
              "ReplacementVelocity"
            ]
          }
        ],
        "data": {
          "Source": "Example Data Source",
          "ExistenceKind": "partition-id:reference-data--ExistenceKind:Actual:",
          "Datasets": [
            "surrogate-key:file-1"
          ],
          "BinGridID": "partition-id:work-product-component--SeismicBinGrid:ExampleSeismicBinGrid-911bb71f-06ab-4deb-8e68-b8c9229dc76b:",
          "HorizontalCRSID": "partition-id:reference-data--CoordinateReferenceSystem:BoundCRS::OSDU::23031024:",
          "Preferred3DInterpretationSetID": "partition-id:master-data--Seismic3DInterpretationSet:ExampleSeismic3DInterpretationSurvey:",
          "Preferred2DInterpretationSetID": "partition-id:master-data--Seismic2DInterpretationSet:ExampleSeismic2DInterpretationSurvey:",
          "SeismicAttributeTypeID": "partition-id:reference-data--SeismicAttributeType:ExampleSeismicAttributeType:",
          "SeismicProcessingStageTypeID": "partition-id:reference-data--SeismicProcessingStageType:ExampleSeismicProcessingStageType:",
          "PrincipalAcquisitionProjectID": "partition-id:master-data--SeismicAcquisitionSurvey:ST0202R08:",
          "ProcessingProjectID": "partition-id:master-data--SeismicProcessingProject:ST0202R08:",
          "SeismicTraceDataDimensionalityTypeID": "partition-id:reference-data--SeismicTraceDataDimensionalityType:3D:",
          "SeismicMigrationTypeID": "partition-id:reference-data--SeismicMigrationType:PSDM-Kirch:",
          "SeismicStackingTypeID": "partition-id:reference-data--SeismicStackingType:Full:",
          "SeismicFilteringTypeID": "partition-id:reference-data--SeismicFilteringType:Taup:",
          "Phase": "0",
          "Polarity": "Normal",
          "Difference": false,
          "StartTime": 0.0,
          "EndTime": 10200.0,
          "VerticalMeasurementTypeID": "partition-id:reference-data--VerticalMeasurementType:DepthMigratedDepth:",
          "ReplacementVelocity": 12345.6,
          "ShiftApplied": 12345.6,
          "Precision": {
            "WordFormat": "partition-id:reference-data--WordFormatType:IEEE_FLOAT:",
            "WordWidth": 4
          },
          "ProcessingParameters": [
            {
              "ProcessingParameterTypeID": "partition-id:reference-data--ProcessingParameterType:ExampleProcessingParameterType:",
              "ProcessingParameterValue": "Example ProcessingParameterValue"
            }
          ],
          "SeismicWaveTypeID": "partition-id:reference-data--SeismicWaveType:ExampleSeismicWaveType:",
          "ExtensionProperties": {}
        }
      }
    ],
    "Datasets": [
      {
        "id": "surrogate-key:file-1",
        "kind": "osdu:wks:dataset--FileCollection.SEGY:1.0.0",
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
        "data": {
          "ExistenceKind": "partition-id:reference-data--ExistenceKind:Actual:",
          "ResourceCurationStatus": "partition-id:reference-data--ResourceCurationStatus:CREATED:",
          "ResourceLifecycleStatus": "partition-id:reference-data--ResourceLifecycleStatus:LOADING:",
          "ResourceSecurityClassification": "partition-id:reference-data--ResourceSecurityClassification:RESTRICTED:",
          "Source": "Example Data Source",
          "Name": "Dataset X221/15",
          "Description": "As originally delivered by ACME.com.",
          "TotalSize": "13245217273",
          "SchemaFormatTypeID": "partition-id:reference-data--SchemaFormatType:SEG.SEG-Y.Rev0:",
          "Endian": "BIG",
          "DatasetProperties": {
            "FileCollectionPath": "s3://default_bucket/opendes/data/vds-dataset/",
            "IndexFilePath": "s3://default_bucket/opendes/data/vds-dataset/vds-dataset.index",
            "FileSourceInfos": [
              {
                "FileSource": "s3://default_bucket/opendes/data/vds-dataset/vds-file-1",
                "PreloadFilePath": "s3://staging-area/r7/raw-data/provided/documents/vds-file-1",
                "Name": "vds-file-1",
                "FileSize": "439452464"
              },
              {
                "FileSource": "s3://default_bucket/opendes/data/vds-dataset/vds-file-2",
                "PreloadFilePath": "s3://staging-area/r7/raw-data/provided/documents/vds-file-2",
                "Name": "vds-file-2",
                "FileSize": "433645463"
              }
            ],
            "Checksum": "d41d8cd98f00b204e9800998ecf8427e"
          },
          "VectorHeaderMapping": [
            {
              "KeyName": "partition-id:reference-data--HeaderKeyName:INLINE:",
              "WordFormat": "partition-id:reference-data--WordFormatType:INT32:",
              "WordWidth": 4,
              "Position": 189,
              "ScalarIndicator": "NOSCALE"
            },
            {
              "KeyName": "partition-id:reference-data--HeaderKeyName:XLINE:",
              "WordFormat": "partition-id:reference-data--WordFormatType:INT32:",
              "WordWidth": 4,
              "Position": 193,
              "ScalarIndicator": "NOSCALE"
            },
            {
              "KeyName": "partition-id:reference-data--HeaderKeyName:CDPY:",
              "WordFormat": "partition-id:reference-data--WordFormatType:UINT:",
              "WordWidth": 4,
              "Position": 181
            },
            {
              "KeyName": "partition-id:reference-data--HeaderKeyName:CDPX:",
              "WordFormat": "partition-id:reference-data--WordFormatType:UINT:",
              "WordWidth": 4,
              "Position": 185
            }
          ],
          "ExtensionProperties": {}
        }
      }
    ]
  }
}

```

</details>   

<details>

<summary markdown="span">manifest schema in DD schema repo branch</summary>

<OsduImportJSON>[manifest schema](../../../Generated/manifest/Manifest.1.0.0.json)</OsduImportJSON>

</details>

3. The manifest is passed as payload to the ingestion service (API to be defined), the body of the POST message is likely
  to refer to the manifest schema, which is flexible enough to carry any type of metadata record bound for ingestion
4. The ingestion service receives the request, including
  [manifest](Examples/Manifests/seismic-manifest.json) payload.

<details>

<summary markdown="span">manifest</summary>

<OsduImportJSON>[manifest](Examples/Manifests/seismic-manifest.json)</OsduImportJSON>

```json
{
  "kind": "osdu:wks:Manifest:1.0.0",
  "ReferenceData": [],
  "MasterData": [],
  "Data": {
    "WorkProduct": {
      "kind": "osdu:wks:work-product--WorkProduct:1.0.0",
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
      "meta": [],
      "data": {
        "Source": "Equinor",
        "ResourceSecurityClassification": "partition-id:reference-data--ResourceSecurityClassification:RESTRICTED:",
        "ExistenceKind": "partition-id:reference-data--ExistenceKind:Actual:",
        "Components": [
          "surrogate-key:wpc-1"
        ],
        "Name": "ST0202R08-PS_PSDM_FULL_OFFSET_DEPTH",
        "Description": "ST0202R08-PS_PSDM_FULL_OFFSET_DEPTH.MIG_FIN.POST_STACK.3D.JS-017534.segy"
      }
    },
    "WorkProductComponents": [
      {
        "id": "surrogate-key:wpc-1",
        "kind": "osdu:wks:work-product-component--SeismicTraceData:1.0.0",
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
        "meta": [
          {
            "kind": "Unit",
            "name": "m",
            "persistableReference": "{\"scaleOffset\":{\"scale\":1.0,\"offset\":0.0},\"symbol\":\"m\",\"baseMeasurement\":{\"ancestry\":\"L\",\"type\":\"UM\"},\"type\":\"USO\"}",
            "coordinateReferenceSystemID": "partition-id:reference-data--UnitOfMeasure:m:",
            "propertyNames": [
              "StartDepth",
              "EndDepth",
              "TraceLength"
            ]
          },
          {
            "kind": "Unit",
            "name": "ms",
            "persistableReference": "{\"abcd\":{\"a\":0.0,\"b\":0.001,\"c\":1.0,\"d\":0.0},\"symbol\":\"ms\",\"baseMeasurement\":{\"ancestry\":\"T\",\"type\":\"UM\"},\"type\":\"UAD\"}",
            "coordinateReferenceSystemID": "partition-id:reference-data--UnitOfMeasure:ms:",
            "propertyNames": [
              "StartTime",
              "EndTime"
            ]
          },
          {
            "kind": "Unit",
            "name": "m/s",
            "persistableReference": "{\"scaleOffset\":{\"scale\":1.0,\"offset\":0.0},\"symbol\":\"m/s\",\"baseMeasurement\":{\"ancestry\":\"L/T\",\"type\":\"UM\"},\"type\":\"USO\"}",
            "coordinateReferenceSystemID": "partition-id:reference-data--UnitOfMeasure:m%2Fs:",
            "propertyNames": [
              "ReplacementVelocity"
            ]
          }
        ],
        "data": {
          "Source": "Example Data Source",
          "ExistenceKind": "partition-id:reference-data--ExistenceKind:Actual:",
          "Datasets": [
            "surrogate-key:file-1"
          ],
          "BinGridID": "partition-id:work-product-component--SeismicBinGrid:ExampleSeismicBinGrid-911bb71f-06ab-4deb-8e68-b8c9229dc76b:",
          "HorizontalCRSID": "partition-id:reference-data--CoordinateReferenceSystem:BoundCRS::OSDU::23031024:",
          "Preferred3DInterpretationSetID": "partition-id:master-data--Seismic3DInterpretationSet:ExampleSeismic3DInterpretationSurvey:",
          "Preferred2DInterpretationSetID": "partition-id:master-data--Seismic2DInterpretationSet:ExampleSeismic2DInterpretationSurvey:",
          "SeismicAttributeTypeID": "partition-id:reference-data--SeismicAttributeType:ExampleSeismicAttributeType:",
          "SeismicProcessingStageTypeID": "partition-id:reference-data--SeismicProcessingStageType:ExampleSeismicProcessingStageType:",
          "PrincipalAcquisitionProjectID": "partition-id:master-data--SeismicAcquisitionSurvey:ST0202R08:",
          "ProcessingProjectID": "partition-id:master-data--SeismicProcessingProject:ST0202R08:",
          "SeismicTraceDataDimensionalityTypeID": "partition-id:reference-data--SeismicTraceDataDimensionalityType:3D:",
          "SeismicMigrationTypeID": "partition-id:reference-data--SeismicMigrationType:PSDM-Kirch:",
          "SeismicStackingTypeID": "partition-id:reference-data--SeismicStackingType:Full:",
          "SeismicFilteringTypeID": "partition-id:reference-data--SeismicFilteringType:Taup:",
          "Phase": "0",
          "Polarity": "Normal",
          "Difference": false,
          "StartTime": 0.0,
          "EndTime": 10200.0,
          "VerticalMeasurementTypeID": "partition-id:reference-data--VerticalMeasurementType:DepthMigratedDepth:",
          "ReplacementVelocity": 12345.6,
          "ShiftApplied": 12345.6,
          "Precision": {
            "WordFormat": "partition-id:reference-data--WordFormatType:IEEE_FLOAT:",
            "WordWidth": 4
          },
          "ProcessingParameters": [
            {
              "ProcessingParameterTypeID": "partition-id:reference-data--ProcessingParameterType:ExampleProcessingParameterType:",
              "ProcessingParameterValue": "Example ProcessingParameterValue"
            }
          ],
          "SeismicWaveTypeID": "partition-id:reference-data--SeismicWaveType:ExampleSeismicWaveType:",
          "ExtensionProperties": {}
        }
      }
    ],
    "Datasets": [
      {
        "id": "surrogate-key:file-1",
        "kind": "osdu:wks:dataset--FileCollection.SEGY:1.0.0",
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
        "data": {
          "ExistenceKind": "partition-id:reference-data--ExistenceKind:Actual:",
          "ResourceCurationStatus": "partition-id:reference-data--ResourceCurationStatus:CREATED:",
          "ResourceLifecycleStatus": "partition-id:reference-data--ResourceLifecycleStatus:LOADING:",
          "ResourceSecurityClassification": "partition-id:reference-data--ResourceSecurityClassification:RESTRICTED:",
          "Source": "Example Data Source",
          "Name": "Dataset X221/15",
          "Description": "As originally delivered by ACME.com.",
          "TotalSize": "13245217273",
          "SchemaFormatTypeID": "partition-id:reference-data--SchemaFormatType:SEG.SEG-Y.Rev0:",
          "Endian": "BIG",
          "DatasetProperties": {
            "FileCollectionPath": "s3://default_bucket/opendes/data/vds-dataset/",
            "IndexFilePath": "s3://default_bucket/opendes/data/vds-dataset/vds-dataset.index",
            "FileSourceInfos": [
              {
                "FileSource": "s3://default_bucket/opendes/data/vds-dataset/vds-file-1",
                "PreloadFilePath": "s3://staging-area/r7/raw-data/provided/documents/vds-file-1",
                "Name": "vds-file-1",
                "FileSize": "439452464"
              },
              {
                "FileSource": "s3://default_bucket/opendes/data/vds-dataset/vds-file-2",
                "PreloadFilePath": "s3://staging-area/r7/raw-data/provided/documents/vds-file-2",
                "Name": "vds-file-2",
                "FileSize": "433645463"
              }
            ],
            "Checksum": "d41d8cd98f00b204e9800998ecf8427e"
          },
          "VectorHeaderMapping": [
            {
              "KeyName": "partition-id:reference-data--HeaderKeyName:INLINE:",
              "WordFormat": "partition-id:reference-data--WordFormatType:INT32:",
              "WordWidth": 4,
              "Position": 189,
              "ScalarIndicator": "NOSCALE"
            },
            {
              "KeyName": "partition-id:reference-data--HeaderKeyName:XLINE:",
              "WordFormat": "partition-id:reference-data--WordFormatType:INT32:",
              "WordWidth": 4,
              "Position": 193,
              "ScalarIndicator": "NOSCALE"
            },
            {
              "KeyName": "partition-id:reference-data--HeaderKeyName:CDPY:",
              "WordFormat": "partition-id:reference-data--WordFormatType:UINT:",
              "WordWidth": 4,
              "Position": 181
            },
            {
              "KeyName": "partition-id:reference-data--HeaderKeyName:CDPX:",
              "WordFormat": "partition-id:reference-data--WordFormatType:UINT:",
              "WordWidth": 4,
              "Position": 185
            }
          ],
          "ExtensionProperties": {}
        }
      }
    ]
  }
}

```

</details>

Validate the payload contents,

<details>

<summary markdown="span">1. Validate the manifest against the manifest schema</summary>

<OsduImportJSON>[manifest schema](../../../Generated/manifest/Manifest.1.0.0.json)</OsduImportJSON>

</details>

<details>

<summary markdown="span">2. Iterate over the items in the manifest, for each item</summary>

</details>

   1. Resolve the item `kind` with the Schema Service to obtain the item schema. </br>
   1. Validate the item against the item resolved schema.
    1. Iterate over the items in the manifest, for each item
        1. Determine whether a specific workflow has been registered with the `kind`.
            * if yes, invoke the workflow with the item in context
            * else, invoke a default workflow, which simply sends the item to the Storage Service.

5. Assume there is a workflow registered for the combination `osdu:wks:work-product-component.SeismicTraceData:1.0.0`
  and `osdu:wks:dataset--.FileCollection.SEGY:1.0.0`. Then this workflow
    1. Creates the `FileCollection.SEGY` dataset metadata records in Storage.
    1. Augments the `SeismicTraceData` work-product-component and replaces `
       surrogate-key:file-1` with the `id`
       received from the dataset metadata creation in i).
    1. Creates the `SeismicTraceData` work-product-component metadata in Storage.
    1. Augments the `WorkProduct` and replaces `surrogate-key:wpc-1` with the `id` received from Storage during
       the `SeismicTraceData` metadata creation in iii.
    1. Creates the `WorkProduct` metadata in storage.
    1. Invokes sub-workflow to create the OVDS dataset (Artefact creation).
    1. The artefact is registered as `FileCollection.Bluware.OVDS` dataset with the Storage service.
    1. Augments the `SeismicTraceData` work-product-component and adds the artefact dataset id to the Artefacts array
       received from the previous workflow in vii.
    1. Invokes enrichment to compute live-trace outline, statistics, header extraction, etc.
    1. Augments the `SeismicTraceData` work-product-component with the results from the enrichment in ix.

## Outcome

Outcome (WorkProduct instance is omitted):

1. SeismicTraceData wpc [record, enriched](Examples/Records/seismic/seismic-wpc.json)

<details>

<summary markdown="span">1. SeismicTraceData wpc record, enriched</summary>

<OsduImportJSON>[SeismicTraceData wpc record](Examples/Records/seismic/seismic-wpc.json)</OsduImportJSON>

```json
{
  "id": "partition-id:work-product-component--SeismicTraceData:1f855537-dea8-5b2a-a6d6-63fc9a0bbac1",
  "kind": "osdu:wks:work-product-component--SeismicTraceData:1.0.0",
  "version": 1605873241000221,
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
  "ancestry": {
    "parents": []
  },
  "meta": [
    {
      "kind": "Unit",
      "name": "m",
      "persistableReference": "{\"scaleOffset\":{\"scale\":1.0,\"offset\":0.0},\"symbol\":\"m\",\"baseMeasurement\":{\"ancestry\":\"L\",\"type\":\"UM\"},\"type\":\"USO\"}",
      "coordinateReferenceSystemID": "partition-id:reference-data--UnitOfMeasure:m:",
      "propertyNames": [
        "StartDepth",
        "EndDepth",
        "TraceLength"
      ]
    },
    {
      "kind": "Unit",
      "name": "ms",
      "persistableReference": "{\"abcd\":{\"a\":0.0,\"b\":0.001,\"c\":1.0,\"d\":0.0},\"symbol\":\"ms\",\"baseMeasurement\":{\"ancestry\":\"T\",\"type\":\"UM\"},\"type\":\"UAD\"}",
      "coordinateReferenceSystemID": "partition-id:reference-data--UnitOfMeasure:ms:",
      "propertyNames": [
        "StartTime",
        "EndTime"
      ]
    },
    {
      "kind": "Unit",
      "name": "m/s",
      "persistableReference": "{\"scaleOffset\":{\"scale\":1.0,\"offset\":0.0},\"symbol\":\"m/s\",\"baseMeasurement\":{\"ancestry\":\"L/T\",\"type\":\"UM\"},\"type\":\"USO\"}",
      "coordinateReferenceSystemID": "partition-id:reference-data--UnitOfMeasure:m%2Fs:",
      "propertyNames": [
        "ReplacementVelocity"
      ]
    }
  ],
  "data": {
    "Source": "Example Data Source",
    "ExistenceKind": "partition-id:reference-data--ExistenceKind:Actual:",
    "Datasets": [
      "partition-id:dataset--FileCollection.SEGY:eba9adc4-f274-4cea-9df8-abc9916bb4fd:"
    ],
    "Artefacts": [
      {
        "RoleID": "partition-id:reference-data--ArtefactRole:OpenVDSDataSet:",
        "ResourceKind": "osdu:wks:dataset--FileCollection.Bluware.OpenVDS:1.0.0",
        "ResourceID": "partition-id:dataset--FileCollection.Bluware.OpenVDS:c7b49f00-e6de-4992-9614-326a06876034:"
      }
    ],
    "IsExtendedLoad": true,
    "IsDiscoverable": true,
    "Name": "ST0202R08-PS_PSDM_FULL_OFFSET_DEPTH",
    "Description": "Example Description",
    "CreationDateTime": "2020-02-13T09:13:15.55Z",
    "Tags": [
      "Example Tags"
    ],
    "SpatialPoint": {},
    "SpatialArea": {
      "SpatialLocationCoordinatesDate": "2020-02-13T09:13:15.55Z",
      "QuantitativeAccuracyBandID": "partition-id:reference-data--QuantitativeAccuracyBand:ExampleQuantitativeAccuracyBand:",
      "QualitativeSpatialAccuracyTypeID": "partition-id:reference-data--QualitativeSpatialAccuracyType:ExampleQualitativeSpatialAccuracyType:",
      "CoordinateQualityCheckPerformedBy": "Example CoordinateQualityCheckPerformedBy",
      "CoordinateQualityCheckDateTime": "2020-02-13T09:13:15.55Z",
      "CoordinateQualityCheckRemarks": [
        "Example CoordinateQualityCheckRemarks"
      ],
      "SpatialParameterTypeID": "partition-id:reference-data--SpatialParameterType:ExampleSpatialParameterType:",
      "SpatialGeometryTypeID": "partition-id:reference-data--SpatialGeometryType:ExampleSpatialGeometryType:"
    },
    "GeoContexts": [
      {
        "BasinID": "partition-id:master-data--Basin:ExampleBasin:",
        "GeoTypeID": "partition-id:reference-data--BasinType:ExampleBasinType:"
      }
    ],
    "SubmitterName": "Example SubmitterName",
    "BusinessActivities": [
      "Example BusinessActivities"
    ],
    "AuthorIDs": [
      "Example AuthorIDs"
    ],
    "LineageAssertions": [
      {
        "ID": "partition-id:any-group-type--AnyIndividualType:SomeUniqueAnyIndividualTypeID:",
        "LineageRelationshipType": "partition-id:reference-data--LineageRelationshipType:Direct:"
      }
    ],
    "LiveTraceOutline": {
      "SpatialLocationCoordinatesDate": "2020-02-13T09:13:15.55Z",
      "QuantitativeAccuracyBandID": "partition-id:reference-data--QuantitativeAccuracyBand:ExampleQuantitativeAccuracyBand:",
      "QualitativeSpatialAccuracyTypeID": "partition-id:reference-data--QualitativeSpatialAccuracyType:ExampleQualitativeSpatialAccuracyType:",
      "CoordinateQualityCheckPerformedBy": "Example CoordinateQualityCheckPerformedBy",
      "CoordinateQualityCheckDateTime": "2020-02-13T09:13:15.55Z",
      "CoordinateQualityCheckRemarks": [
        "Example CoordinateQualityCheckRemarks"
      ],
      "AsIngestedCoordinates": {
        "type": "AnyCrsFeatureCollection",
        "CoordinateReferenceSystemID": "partition-id:reference-data--CoordinateReferenceSystem:BoundCRS::OSDU::23031024:",
        "VerticalCoordinateReferenceSystemID": "partition-id:reference-data--CoordinateReferenceSystem:VerticalCRS.EPSG.5773:",
        "persistableReferenceCrs": "{\"authCode\":{\"auth\":\"OSDU\",\"code\":\"23031024\"},\"type\":\"EBC\",\"ver\":\"PE_10_3_1\",\"name\":\"ED50 * EPSG-Nor S62 2001 / UTM zone 31N [23031,1613]\",\"lateBoundCRS\":{\"authCode\":{\"auth\":\"EPSG\",\"code\":\"23031\"},\"type\":\"LBC\",\"ver\":\"PE_10_3_1\",\"name\":\"ED50 / UTM zone 31N\",\"wkt\":\"PROJCS[\\\"ED_1950_UTM_Zone_31N\\\",GEOGCS[\\\"GCS_European_1950\\\",DATUM[\\\"D_European_1950\\\",SPHEROID[\\\"International_1924\\\",6378388.0,297.0]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],PROJECTION[\\\"Transverse_Mercator\\\"],PARAMETER[\\\"False_Easting\\\",500000.0],PARAMETER[\\\"False_Northing\\\",0.0],PARAMETER[\\\"Central_Meridian\\\",3.0],PARAMETER[\\\"Scale_Factor\\\",0.9996],PARAMETER[\\\"Latitude_Of_Origin\\\",0.0],UNIT[\\\"Meter\\\",1.0],AUTHORITY[\\\"EPSG\\\",23031]]\"},\"singleCT\":{\"authCode\":{\"auth\":\"EPSG\",\"code\":\"1613\"},\"type\":\"ST\",\"ver\":\"PE_10_3_1\",\"name\":\"ED50 to WGS 84 (24)\",\"wkt\":\"GEOGTRAN[\\\"ED_1950_To_WGS_1984_24\\\",GEOGCS[\\\"GCS_European_1950\\\",DATUM[\\\"D_European_1950\\\",SPHEROID[\\\"International_1924\\\",6378388.0,297.0]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],GEOGCS[\\\"GCS_WGS_1984\\\",DATUM[\\\"D_WGS_1984\\\",SPHEROID[\\\"WGS_1984\\\",6378137.0,298.257223563]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],METHOD[\\\"Position_Vector\\\"],PARAMETER[\\\"X_Axis_Translation\\\",-90.365],PARAMETER[\\\"Y_Axis_Translation\\\",-101.13],PARAMETER[\\\"Z_Axis_Translation\\\",-123.384],PARAMETER[\\\"X_Axis_Rotation\\\",0.333],PARAMETER[\\\"Y_Axis_Rotation\\\",0.077],PARAMETER[\\\"Z_Axis_Rotation\\\",0.894],PARAMETER[\\\"Scale_Difference\\\",1.994],AUTHORITY[\\\"EPSG\\\",1613]]\"}}",
        "persistableReferenceVerticalCrs": "{\"authCode\":{\"auth\":\"EPSG\",\"code\":\"5773\"},\"type\":\"LBC\",\"ver\":\"PE_10_3_1\",\"name\":\"EGM96_Geoid\",\"wkt\":\"VERTCS[\\\"EGM96_Geoid\\\",VDATUM[\\\"EGM96_Geoid\\\"],PARAMETER[\\\"Vertical_Shift\\\",0.0],PARAMETER[\\\"Direction\\\",1.0],UNIT[\\\"Meter\\\",1.0],AUTHORITY[\\\"EPSG\\\",5773]]\"}",
        "persistableReferenceUnitZ": "{\"scaleOffset\":{\"scale\":1.0,\"offset\":0.0},\"symbol\":\"m\",\"baseMeasurement\":{\"ancestry\":\"Length\",\"type\":\"UM\"},\"type\":\"USO\"}",
        "features": [
          {
            "type": "AnyCrsFeature",
            "properties": {},
            "geometry": {
              "type": "AnyCrsPolygon",
              "coordinates": [
                [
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
                  ],
                  [
                    438727.0,
                    6475514.4
                  ]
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
              "type": "Polygon",
              "coordinates": [
                [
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
                  ],
                  [
                    1.823767236,
                    58.42946998
                  ]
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
        "conversion from ED_1950_UTM_Zone_31N to GCS_European_1950; 5 points converted",
        "transformation GCS_European_1950 to GCS_WGS_1984 using ED_1950_To_WGS_1984_24; 5 points successfully transformed"
      ],
      "SpatialParameterTypeID": "partition-id:reference-data--SpatialParameterType:Outline:",
      "SpatialGeometryTypeID": "partition-id:reference-data--SpatialGeometryType:Polygon:"
    },
    "BinGridID": "partition-id:work-product-component--SeismicBinGrid:ExampleSeismicBinGrid-911bb71f-06ab-4deb-8e68-b8c9229dc76b:",
    "HorizontalCRSID": "partition-id:reference-data--CoordinateReferenceSystem:BoundCRS::OSDU::23031024:",
    "Preferred3DInterpretationSetID": "partition-id:master-data--Seismic3DInterpretationSet:ExampleSeismic3DInterpretationSurvey:",
    "Preferred2DInterpretationSetID": "partition-id:master-data--Seismic2DInterpretationSet:ExampleSeismic2DInterpretationSurvey:",
    "Seismic2DName": "",
    "SeismicAttributeTypeID": "partition-id:reference-data--SeismicAttributeType:ExampleSeismicAttributeType:",
    "SeismicProcessingStageTypeID": "partition-id:reference-data--SeismicProcessingStageType:ExampleSeismicProcessingStageType:",
    "PrincipalAcquisitionProjectID": "partition-id:master-data--SeismicAcquisitionSurvey:ST0202R08:",
    "ProcessingProjectID": "partition-id:master-data--SeismicProcessingProject:ST0202R08:",
    "SeismicTraceDataDimensionalityTypeID": "partition-id:reference-data--SeismicTraceDataDimensionalityType:3D:",
    "SeismicDomainTypeID": "partition-id:reference-data--SeismicDomainType:Depth:",
    "SeismicMigrationTypeID": "partition-id:reference-data--SeismicMigrationType:PSDM-Kirch:",
    "SeismicStackingTypeID": "partition-id:reference-data--SeismicStackingType:Full:",
    "SeismicFilteringTypeID": "partition-id:reference-data--SeismicFilteringType:Taup:",
    "Phase": "0",
    "Polarity": "Normal",
    "SampleInterval": 5.0,
    "SampleCount": 901,
    "Difference": false,
    "StartTime": 0.0,
    "EndTime": 10200.0,
    "StartDepth": 0.0,
    "EndDepth": 4500.0,
    "TraceCount": 232925,
    "TraceLength": 4500.0,
    "TraceDomainUOM": "partition-id:reference-data--UnitOfMeasure:m:",
    "InlineMin": 9985.0,
    "InlineMax": 10369.0,
    "CrosslineMin": 1932.0,
    "CrosslineMax": 2536.0,
    "InlineIncrement": 1.0,
    "CrosslineIncrement": 1.0,
    "FirstShotPoint": 12345.6,
    "LastShotPoint": 12345.6,
    "FirstCMP": 12345.6,
    "LastCMP": 12345.6,
    "VerticalDatumOffset": 0,
    "VerticalMeasurementTypeID": "partition-id:reference-data--VerticalMeasurementType:DepthMigratedDepth:",
    "ReplacementVelocity": 1480.0,
    "ShiftApplied": 0,
    "Precision": {
      "WordFormat": "partition-id:reference-data--WordFormatType:IEEE_FLOAT:",
      "WordWidth": 4
    },
    "ProcessingParameters": [
      {
        "ProcessingParameterTypeID": "partition-id:reference-data--ProcessingParameterType:ExampleProcessingParameterType:",
        "ProcessingParameterValue": "Example ProcessingParameterValue"
      }
    ],
    "CoveragePercent": 12345.6,
    "TextualFileHeader": [
      "C35 HEADER WORD POSITIONS:C36 INLINE: 189-192             ;  X-LINE: 193-196;C37 BINX (CDPX): 181-184,        BINY (CDPY): 185-188,C38 MERID.: 3.0E,SPHEROID: INT.;  ROTATION (AMS): 1245600000"
    ],
    "RangeAmplitudeMax": 12345.6,
    "RangeAmplitudeMin": 12345.6,
    "StackAngleRangeMax": 12345.6,
    "StackAngleRangeMin": 12345.6,
    "StackAzimuthRangeMax": 12345.6,
    "StackAzimuthRangeMin": 12345.6,
    "StackOffsetRangeMax": 12345.6,
    "StackOffsetRangeMin": 12345.6,
    "SeismicWaveTypeID": "partition-id:reference-data--SeismicWaveType:ExampleSeismicWaveType:",
    "ExtensionProperties": {}
  }
}
```

</details>   

1. Original SEG-Y file [record](Examples/Records/seismic/seismic-segy-file.json)

<details>

<summary markdown="span">2. Original SEG-Y file record</summary>

<OsduImportJSON>[Original SEG-Y file record](Examples/Records/seismic/seismic-segy-file.json)</OsduImportJSON>

```json
{
  "id": "partition-id:dataset--FileCollection.SEGY:eba9adc4-f274-4cea-9df8-abc9916bb4fd",
  "kind": "osdu:wks:dataset--FileCollection.SEGY:1.0.0",
  "version": 1605860768554777,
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
  "ancestry": {
    "parents": []
  },
  "meta": [],
  "data": {
    "ResourceCurationStatus": "partition-id:reference-data--ResourceCurationStatus:CREATED:",
    "ResourceLifecycleStatus": "partition-id:reference-data--ResourceLifecycleStatus:LOADING:",
    "ResourceSecurityClassification": "partition-id:reference-data--ResourceSecurityClassification:RESTRICTED:",
    "Source": "Example Data Source",
    "ExistenceKind": "partition-id:reference-data--ExistenceKind:Prototype:",
    "Name": "ST0202R08-PS_PSDM_FULL_OFFSET_DEPTH",
    "Description": "As originally delivered by ACME.com.",
    "TotalSize": "13245217273",
    "SchemaFormatTypeID": "partition-id:reference-data--SchemaFormatType:SEG.SEG-Y.Rev0:",
    "Endian": "BIG",
    "DatasetProperties": {
      "FileCollectionPath": "s3://default_bucket/opendes/data/vds-dataset/",
      "IndexFilePath": "s3://default_bucket/opendes/data/vds-dataset/vds-dataset.index",
      "FileSourceInfos": [
        {
          "FileSource": "s3://default_bucket/opendes/data/vds-dataset/vds-file-1",
          "PreloadFilePath": "s3://staging-area/r7/raw-data/provided/documents/vds-file-1",
          "Name": "vds-file-1",
          "FileSize": "439452464"
        },
        {
          "FileSource": "s3://default_bucket/opendes/data/vds-dataset/vds-file-2",
          "PreloadFilePath": "s3://staging-area/r7/raw-data/provided/documents/vds-file-2",
          "Name": "vds-file-2",
          "FileSize": "433645463"
        }
      ],
      "Checksum": "d41d8cd98f00b204e9800998ecf8427e"
    },
    "VectorHeaderMapping": [
      {
        "KeyName": "partition-id:reference-data--HeaderKeyName:INLINE:",
        "WordFormat": "partition-id:reference-data--WordFormatType:INT32:",
        "WordWidth": 4,
        "Position": 189,
        "ScalarIndicator": "NOSCALE"
      },
      {
        "KeyName": "partition-id:reference-data--HeaderKeyName:XLINE:",
        "WordFormat": "partition-id:reference-data--WordFormatType:INT32:",
        "WordWidth": 4,
        "Position": 193,
        "ScalarIndicator": "NOSCALE"
      },
      {
        "KeyName": "partition-id:reference-data--HeaderKeyName:CDPY:",
        "WordFormat": "partition-id:reference-data--WordFormatType:UINT:",
        "WordWidth": 4,
        "Position": 181
      },
      {
        "KeyName": "partition-id:reference-data--HeaderKeyName:CDPX:",
        "WordFormat": "partition-id:reference-data--WordFormatType:UINT:",
        "WordWidth": 4,
        "Position": 185
      }
    ],
    "ExtensionProperties": {}
  }
}
```

</details>   

1. Artefact OVDS dataset [record](Examples/Records/seismic/seismic-ovds-file.json)

<details>

<summary markdown="span">3. Artefact OVDS dataset record</summary>

<OsduImportJSON>[Artefact OVDS dataset record](Examples/Records/seismic/seismic-ovds-file.json)</OsduImportJSON>

```json
{
  "id": "partition-id:dataset--FileCollection.Bluware.OpenVDS:c7b49f00-e6de-4992-9614-326a06876034",
  "kind": "osdu:wks:dataset--FileCollection.Bluware.OpenVDS:1.0.0",
  "version": 1605832053000,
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
  "ancestry": {
    "parents": [
      "partition-id:dataset--FileCollection.SEGY:eba9adc4-f274-4cea-9df8-abc9916bb4fd:1605860768554777"
    ]
  },
  "meta": [],
  "data": {
    "SchemaFormatTypeID": "partition-id:reference-data--SchemaFormatType:ExampleSchemaFormatType:",
    "TotalSize": "3859233985032",
    "EncodingFormatTypeID": "partition-id:reference-data--EncodingFormatType:ExampleEncodingFormatType:",
    "Endian": "BIG",
    "VectorHeaderMapping": [],
    "DatasetProperties": {
      "FileCollectionPath": "s3://default_bucket/opendes/data/vds-dataset/",
      "IndexFilePath": "s3://default_bucket/opendes/data/vds-dataset/vds-dataset.index",
      "FileSourceInfos": [
        {
          "FileSource": "s3://default_bucket/opendes/data/vds-dataset/vds-file-1",
          "PreloadFilePath": "s3://staging-area/r7/raw-data/provided/documents/vds-file-1",
          "Name": "vds-file-1",
          "FileSize": "3859233985032",
          "Checksum": "d41d8cd98f00b204e9800998ecf8427e",
          "ChecksumAlgorithm": "MD5"
        }
      ],
      "Checksum": "d41d8cd98f00b204e9800998ecf8427e"
    },
    "ExtensionProperties": {}
  }
}
```

</details>   

## Schemas

Here the schemas involved in this exercise:

1. [Manifest](../../../Generated/manifest/Manifest.1.0.0.json)

<details>

<summary markdown="span">1. Manifest</summary>

<OsduImportJSON>[Manifest](../../../Generated/manifest/Manifest.1.0.0.json)</OsduImportJSON>

```json
{
  "x-osdu-license": "Copyright 2021, The Open Group \\nLicensed under the Apache License, Version 2.0 (the \"License\"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an \"AS IS\" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License.",
  "$id": "https://schema.osdu.opengroup.org/json/manifest/Manifest.1.0.0.json",
  "$schema": "http://json-schema.org/draft-07/schema#",
  "x-osdu-schema-source": "osdu:wks:Manifest:1.0.0",
  "title": "Load Manifest Schema",
  "description": "Load manifest applicable for all types defined as 'kind', i.e. registered as schemas with the Schema Service. It supports loading of individual 'records' of any group-type or combinations. The load sequence follows a well-defined sequence. The 'ReferenceData' array is processed first (if populated). The 'MasterData' array is processed second (if populated) second. The 'Data' structure is processed last (if populated). Inside the 'Data' property the 'Datasets' array is processed first, followed by the 'WorkProductComponents' array, the 'WorkProduct' is processed last. Any arrays are ordered. should there be interdependencies, the dependent items must be placed behind their relationship targets, e.g. a master-data Well record must placed in the 'MasterData' array before its Wellbores.",
  "type": "object",
  "properties": {
    "kind": {
      "description": "The schema identification for the manifest record following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.",
      "title": "Manifest  Kind",
      "type": "string",
      "pattern": "^[\\w\\-\\.]+:[\\w\\-\\.]+:[\\w\\-\\.]+:[0-9]+.[0-9]+.[0-9]+$",
      "example": "osdu:wks:Manifest:1.0.0"
    },
    "ReferenceData": {
      "description": "Reference-data are submitted as an array of records.",
      "type": "array",
      "items": {
        "$ref": "GenericReferenceData.1.0.0.json"
      }
    },
    "MasterData": {
      "description": "Master-data are submitted as an array of records.",
      "type": "array",
      "items": {
        "$ref": "GenericMasterData.1.0.0.json"
      }
    },
    "Data": {
      "description": "Manifest schema for work-product, work-product-component, dataset ensembles. The items in 'Datasets' are processed first since they are referenced by 'WorkProductComponents' ('data.DatasetIDs[]' and 'data.Artefacts[].ResourceID'). The WorkProduct is processed last collecting the WorkProductComponents.",
      "type": "object",
      "properties": {
        "WorkProduct": {
          "description": "The work-product component capturing the work-product-component records belonging to this loading/ingestion transaction.",
          "$ref": "GenericWorkProduct.1.0.0.json"
        },
        "WorkProductComponents": {
          "description": "The list of work-product-components records. The record ids are internal surrogate keys enabling the association of work-product-component records with the work-product records.",
          "type": "array",
          "items": {
            "$ref": "GenericWorkProductComponent.1.0.0.json"
          }
        },
        "Datasets": {
          "description": "The list of 'Datasets' or data containers holding the actual data. The record ids are usually internal surrogate keys enabling the association of dataset records with work-product-component records, namely via 'DatasetIDs' and 'Artefacts.ResourceID' (both referring to 'dataset' group-type entity types).",
          "type": "array",
          "items": {
            "$ref": "GenericDataset.1.0.0.json"
          }
        }
      }
    }
  },
  "x-osdu-inheriting-from-kind": []
}
```

</details>   

1. [SeismicTraceData](../../../Generated/work-product-component/SeismicTraceData.1.0.0.json)

<details>

<summary markdown="span">2. SeismicTraceData</summary>

<OsduImportJSON>[SeismicTraceData](../../../Generated/work-product-component/SeismicTraceData.1.0.0.json)</OsduImportJSON>

```json
{
  "x-osdu-license": "Copyright 2022, The Open Group \\nLicensed under the Apache License, Version 2.0 (the \"License\"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an \"AS IS\" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License.",
  "$id": "https://schema.osdu.opengroup.org/json/work-product-component/SeismicTraceData.1.0.0.json",
  "$schema": "http://json-schema.org/draft-07/schema#",
  "x-osdu-schema-source": "osdu:wks:work-product-component--SeismicTraceData:1.0.0",
  "title": "SeismicTraceData",
  "description": "A single logical dataset containing seismic samples.",
  "type": "object",
  "properties": {
    "id": {
      "description": "Previously called ResourceID or SRN which identifies this OSDU resource object without version.",
      "title": "Entity ID",
      "type": "string",
      "pattern": "^[\\w\\-\\.]+:work-product-component\\-\\-SeismicTraceData:[\\w\\-\\.\\:\\%]+$",
      "example": "namespace:work-product-component--SeismicTraceData:0410593c-c897-5cdb-a617-1b75c7670f99"
    },
    "kind": {
      "description": "The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.",
      "title": "Entity Kind",
      "type": "string",
      "pattern": "^[\\w\\-\\.]+:[\\w\\-\\.]+:[\\w\\-\\.]+:[0-9]+.[0-9]+.[0-9]+$",
      "example": "osdu:wks:work-product-component--SeismicTraceData:1.0.0"
    },
    "version": {
      "description": "The version number of this OSDU resource; set by the framework.",
      "title": "Version Number",
      "type": "integer",
      "format": "int64",
      "example": 1562066009929332
    },
    "acl": {
      "description": "The access control tags associated with this entity.",
      "title": "Access Control List",
      "$ref": "../abstract/AbstractAccessControlList.1.0.0.json"
    },
    "legal": {
      "description": "The entity's legal tags and compliance status. The actual contents associated with the legal tags is managed by the Compliance Service.",
      "title": "Legal Tags",
      "$ref": "../abstract/AbstractLegalTags.1.0.0.json"
    },
    "tags": {
      "title": "Tag Dictionary",
      "description": "A generic dictionary of string keys mapping to string value. Only strings are permitted as keys and values.",
      "type": "object",
      "additionalProperties": {
        "type": "string"
      },
      "example": {
        "NameOfKey": "String value"
      }
    },
    "createTime": {
      "description": "Timestamp of the time at which initial version of this OSDU resource object was created. Set by the System. The value is a combined date-time string in ISO-8601 given in UTC.",
      "title": "Resource Object Creation DateTime",
      "type": "string",
      "format": "date-time",
      "example": "2020-12-16T11:46:20.163Z"
    },
    "createUser": {
      "title": "Resource Object Creation User Reference",
      "description": "The user reference, which created the first version of this resource object. Set by the System.",
      "type": "string",
      "example": "some-user@some-company-cloud.com"
    },
    "modifyTime": {
      "description": "Timestamp of the time at which this version of the OSDU resource object was created. Set by the System. The value is a combined date-time string in ISO-8601 given in UTC.",
      "title": "Resource Object Version Creation DateTime",
      "type": "string",
      "format": "date-time",
      "example": "2020-12-16T11:52:24.477Z"
    },
    "modifyUser": {
      "title": "Resource Object Version Creation User Reference",
      "description": "The user reference, which created this version of this resource object. Set by the System.",
      "type": "string",
      "example": "some-user@some-company-cloud.com"
    },
    "ancestry": {
      "description": "The links to data, which constitute the inputs, from which this record instance is derived.",
      "title": "Ancestry",
      "$ref": "../abstract/AbstractLegalParentList.1.0.0.json"
    },
    "meta": {
      "description": "The Frame of Reference meta data section linking the named properties to self-contained definitions.",
      "title": "Frame of Reference Meta Data",
      "type": "array",
      "items": {
        "$ref": "../abstract/AbstractMetaItem.1.0.0.json"
      }
    },
    "data": {
      "allOf": [
        {
          "$ref": "../abstract/AbstractCommonResources.1.0.0.json"
        },
        {
          "$ref": "../abstract/AbstractWPCGroupType.1.0.0.json"
        },
        {
          "$ref": "../abstract/AbstractWorkProductComponent.1.0.0.json"
        },
        {
          "type": "object",
          "properties": {
            "LiveTraceOutline": {
              "description": "Polygon showing the coverage of live traces in the trace dataset",
              "$ref": "../abstract/AbstractSpatialLocation.1.0.0.json"
            },
            "BinGridID": {
              "type": "string",
              "description": "Reference to the WPC which describes the node positions of the processed bin centers.  These are indexed from the trace file using inline and crossline. ",
              "pattern": "^[\\w\\-\\.]+:work-product-component\\-\\-SeismicBinGrid:[\\w\\-\\.\\:\\%]+:[0-9]*$",
              "x-osdu-relationship": [
                {
                  "GroupType": "work-product-component",
                  "EntityType": "SeismicBinGrid"
                }
              ]
            },
            "HorizontalCRSID": {
              "description": "Coordinate reference system of positions in trace header, which matches what is described in BinGrid but is repeated here for convenience and in case bin grid is not defined.  In case of conflict with Bin Grid, this value applies to the coordinates as written into CMPX, CMPY headers. Nevertheless, Bin Grid should be used for mapping purposes.",
              "type": "string",
              "pattern": "^[\\w\\-\\.]+:reference-data\\-\\-CoordinateReferenceSystem:[\\w\\-\\.\\:\\%]+:[0-9]*$",
              "x-osdu-relationship": [
                {
                  "GroupType": "reference-data",
                  "EntityType": "CoordinateReferenceSystem"
                }
              ]
            },
            "SeismicLineGeometryID": {
              "type": "string",
              "description": "Reference to Seismic Line Geometry for 2D seismic processing which describes the node positions of the processed bin centers.  These are indexed from the trace file using CMP (not trace number).",
              "pattern": "^[\\w\\-\\.]+:work-product-component\\-\\-SeismicLineGeometry:[\\w\\-\\.\\:\\%]+:[0-9]*$",
              "x-osdu-relationship": [
                {
                  "GroupType": "work-product-component",
                  "EntityType": "SeismicLineGeometry"
                }
              ]
            },
            "TraceRelationFileID": {
              "type": "string",
              "description": "The SRN of a file within the WPC that shows the relationship between trace index and CMP number if the trace data file CMP header is unreliable (for 2D).",
              "pattern": "^[\\w\\-\\.]+:dataset\\-\\-[\\w\\-\\.]+:[\\w\\-\\.\\:\\%]+:[0-9]*$",
              "x-osdu-relationship": [
                {
                  "GroupType": "dataset"
                }
              ]
            },
            "PrincipalAcquisitionProjectID": {
              "type": "string",
              "description": "For most datasets, the acquisition project that generated the underlying field data.  For merges, probably absent (see processing project for set of acquisition projects used in processing this dataset).",
              "pattern": "^[\\w\\-\\.]+:master-data\\-\\-SeismicAcquisitionSurvey:[\\w\\-\\.\\:\\%]+:[0-9]*$",
              "x-osdu-relationship": [
                {
                  "GroupType": "master-data",
                  "EntityType": "SeismicAcquisitionSurvey"
                }
              ]
            },
            "ProcessingProjectID": {
              "type": "string",
              "description": "The processing project from which this trace dataset was produced.  Absent for field data.",
              "pattern": "^[\\w\\-\\.]+:master-data\\-\\-SeismicProcessingProject:[\\w\\-\\.\\:\\%]+:[0-9]*$",
              "x-osdu-relationship": [
                {
                  "GroupType": "master-data",
                  "EntityType": "SeismicProcessingProject"
                }
              ]
            },
            "Preferred3DInterpretationSetID": {
              "type": "string",
              "description": "For a 3D volume (including linear subsets), the id of the Seismic3DInterpretationSet which can be considered the master for the area and of which this trace dataset is a privileged member.  It defines the set of trace datasets of a particular bin grid that form the best set for interpretation (not an acquisition survey).",
              "pattern": "^[\\w\\-\\.]+:master-data\\-\\-Seismic3DInterpretationSet:[\\w\\-\\.\\:\\%]+:[0-9]*$",
              "x-osdu-relationship": [
                {
                  "GroupType": "master-data",
                  "EntityType": "Seismic3DInterpretationSet"
                }
              ]
            },
            "Preferred2DInterpretationSetID": {
              "type": "string",
              "description": "For a 2D line section, SRN of the Seismic2DInterpretationSet which can be considered the master for the area and of which this trace dataset is a privileged member.  It defines the set of trace datasets of a particular cohesive set of 2D processing geometries in a survey area that form the best set for interpretation (not an acquisition survey).",
              "pattern": "^[\\w\\-\\.]+:master-data\\-\\-Seismic2DInterpretationSet:[\\w\\-\\.\\:\\%]+:[0-9]*$",
              "x-osdu-relationship": [
                {
                  "GroupType": "master-data",
                  "EntityType": "Seismic2DInterpretationSet"
                }
              ]
            },
            "SeismicTraceDataDimensionalityTypeID": {
              "type": "string",
              "pattern": "^[\\w\\-\\.]+:reference-data\\-\\-SeismicTraceDataDimensionalityType:[\\w\\-\\.\\:\\%]+:[0-9]*$",
              "description": "The dimensionality of trace data sets (not as acquired but as in the dataset), such as 2D, 3D, 4D.",
              "x-osdu-relationship": [
                {
                  "GroupType": "reference-data",
                  "EntityType": "SeismicTraceDataDimensionalityType"
                }
              ]
            },
            "SeismicDomainTypeID": {
              "type": "string",
              "pattern": "^[\\w\\-\\.]+:reference-data\\-\\-SeismicDomainType:[\\w\\-\\.\\:\\%]+:[0-9]*$",
              "description": "ID of the nature of the vertical axis in the trace data set, usually Depth or Time.",
              "x-osdu-relationship": [
                {
                  "GroupType": "reference-data",
                  "EntityType": "SeismicDomainType"
                }
              ]
            },
            "Seismic2DName": {
              "type": "string",
              "description": "2D line name or survey name for the 2D group"
            },
            "SeismicMigrationTypeID": {
              "type": "string",
              "pattern": "^[\\w\\-\\.]+:reference-data\\-\\-SeismicMigrationType:[\\w\\-\\.\\:\\%]+:[0-9]*$",
              "description": "ID of the Seismic Migration Data Type",
              "x-osdu-relationship": [
                {
                  "GroupType": "reference-data",
                  "EntityType": "SeismicMigrationType"
                }
              ]
            },
            "SeismicStackingTypeID": {
              "type": "string",
              "pattern": "^[\\w\\-\\.]+:reference-data\\-\\-SeismicStackingType:[\\w\\-\\.\\:\\%]+:[0-9]*$",
              "description": "ID of the Seismic Stacking Type",
              "x-osdu-relationship": [
                {
                  "GroupType": "reference-data",
                  "EntityType": "SeismicStackingType"
                }
              ]
            },
            "SeismicAttributeTypeID": {
              "type": "string",
              "pattern": "^[\\w\\-\\.]+:reference-data\\-\\-SeismicAttributeType:[\\w\\-\\.\\:\\%]+:[0-9]*$",
              "description": "ID of the Seismic Trace Data Type",
              "x-osdu-relationship": [
                {
                  "GroupType": "reference-data",
                  "EntityType": "SeismicAttributeType"
                }
              ]
            },
            "SeismicFilteringTypeID": {
              "type": "string",
              "pattern": "^[\\w\\-\\.]+:reference-data\\-\\-SeismicFilteringType:[\\w\\-\\.\\:\\%]+:[0-9]*$",
              "description": "ID of the Seismic Filtering Type",
              "x-osdu-relationship": [
                {
                  "GroupType": "reference-data",
                  "EntityType": "SeismicFilteringType"
                }
              ]
            },
            "Phase": {
              "type": "string",
              "description": "Amount of phase rotation applied to data"
            },
            "Polarity": {
              "type": "string",
              "description": "Reflection polarity of embedded wavelet.  Normal, Reverse, Plus 90, Minus 90 according to SEG standard."
            },
            "SeismicProcessingStageTypeID": {
              "type": "string",
              "pattern": "^[\\w\\-\\.]+:reference-data\\-\\-SeismicProcessingStageType:[\\w\\-\\.\\:\\%]+:[0-9]*$",
              "description": "It specifies if the seismic is as acquired, or has been manipulated by a process or workflow before arriving at its current state.",
              "x-osdu-relationship": [
                {
                  "GroupType": "reference-data",
                  "EntityType": "SeismicProcessingStageType"
                }
              ]
            },
            "SampleInterval": {
              "type": "number",
              "description": "Vertical sampling interval of data.",
              "x-osdu-frame-of-reference": "UOM_via_property:TraceDomainUOM"
            },
            "SampleCount": {
              "type": "integer",
              "description": "Number of samples in the vertical direction."
            },
            "Difference": {
              "type": "boolean",
              "description": "Indicates if the volume is a product of the difference between 4D surveys"
            },
            "StartTime": {
              "type": "number",
              "description": "The sample axis value in the vertical dimension at which Time formatted data starts. Use SeismicDomainType to know which of time or depth pairs is the actual range vs. what is estimated.",
              "x-osdu-frame-of-reference": "UOM:time"
            },
            "EndTime": {
              "type": "number",
              "description": "The sample axis value in the vertical dimension at which Time formatted data starts. Use SeismicDomainType to know which of time or depth pairs is the actual range vs. what is estimated.",
              "x-osdu-frame-of-reference": "UOM:time"
            },
            "StartDepth": {
              "type": "number",
              "description": "The sample axis value in the vertical dimension at which Depth formatted data starts. Use SeismicDomainType to know which of time or depth pairs is the actual range vs. what is estimated.",
              "x-osdu-frame-of-reference": "UOM:length"
            },
            "EndDepth": {
              "type": "number",
              "description": "The sample axis value in the vertical dimension at which Depth formatted data ends. Use SeismicDomainType to know which of time or depth pairs is the actual range vs. what is estimated.",
              "x-osdu-frame-of-reference": "UOM:length"
            },
            "TraceCount": {
              "type": "integer",
              "description": "How many traces are in the volume"
            },
            "TraceLength": {
              "type": "number",
              "description": "Maximum trace length calculated using depth or time start and end points as appropriate according to SeismicDomainType.",
              "x-osdu-frame-of-reference": "UOM_via_property:TraceDomainUOM"
            },
            "TraceDomainUOM": {
              "type": "string",
              "pattern": "^[\\w\\-\\.]+:reference-data\\-\\-UnitOfMeasure:[\\w\\-\\.\\:\\%]+:[0-9]*$",
              "description": "UOM for vertical trace domain values",
              "x-osdu-relationship": [
                {
                  "GroupType": "reference-data",
                  "EntityType": "UnitOfMeasure"
                }
              ]
            },
            "FirstShotPoint": {
              "type": "number",
              "description": "The shotpoint that came before all others"
            },
            "LastShotPoint": {
              "type": "number",
              "description": "The last shotpoint represented by the data"
            },
            "FirstCMP": {
              "type": "number",
              "description": "First Common Mid Point"
            },
            "LastCMP": {
              "type": "number",
              "description": "Last Common Mid Point"
            },
            "InlineMin": {
              "type": "number",
              "description": "Smallest Inline/Line/Track value"
            },
            "InlineMax": {
              "type": "number",
              "description": "Largest Inline/Line/Track value"
            },
            "CrosslineMin": {
              "type": "number",
              "description": "Smallest Xline/Cross line/Bin Value"
            },
            "CrosslineMax": {
              "type": "number",
              "description": "Largest Xline/Cross line/Bin Value"
            },
            "InlineIncrement": {
              "type": "number",
              "description": "Sampling interval of inlines in this dataset (difference in labels between neighboring inlines)."
            },
            "CrosslineIncrement": {
              "type": "number",
              "description": "Sampling interval of crosslines in this dataset (difference in labels between neighboring crosslines)."
            },
            "VerticalDatumOffset": {
              "type": "number",
              "description": "Datum value, the elevation of zero time/depth on the vertical axis in the domain of SeismicDomainType relative to the vertical reference datum used (usually MSL). Positive is upward from zero elevation to seismic datum).",
              "x-osdu-frame-of-reference": "UOM:length"
            },
            "VerticalMeasurementTypeID": {
              "type": "string",
              "pattern": "^[\\w\\-\\.]+:reference-data\\-\\-VerticalMeasurementType:[\\w\\-\\.\\:\\%]+:[0-9]*$",
              "description": "Identifies a vertical reference datum type. E.g. mean sea level, ground level, mudline.",
              "x-osdu-relationship": [
                {
                  "GroupType": "reference-data",
                  "EntityType": "VerticalMeasurementType"
                }
              ]
            },
            "ReplacementVelocity": {
              "type": "number",
              "description": "Value used to produce vertical static shifts in data",
              "x-osdu-frame-of-reference": "UOM:length per time"
            },
            "ShiftApplied": {
              "type": "number",
              "description": "Indicates how much the data has been shifted from the Vertical Datum (seismic reference datum) in the domain and units of SeismicDomainType and in the sense that a positive number causes a sample to move downward in physical space (lower elevation).",
              "x-osdu-frame-of-reference": "UOM_via_property:TraceDomainUOM"
            },
            "Precision": {
              "description": "Sample data format in terms of sample value precision 8bit Integer, 16bit Floating Point etc.",
              "type": "object",
              "properties": {
                "WordFormat": {
                  "description": "SRN of a reference value for binary data types, such as INT, UINT, FLOAT, IBM_FLOAT, ASCII, EBCDIC.",
                  "type": "string",
                  "pattern": "^[\\w\\-\\.]+:reference-data\\-\\-WordFormatType:[\\w\\-\\.\\:\\%]+:[0-9]*$",
                  "x-osdu-relationship": [
                    {
                      "GroupType": "reference-data",
                      "EntityType": "WordFormatType"
                    }
                  ]
                },
                "WordWidth": {
                  "description": "Size of the word in bytes.",
                  "type": "integer"
                }
              }
            },
            "ProcessingParameters": {
              "type": "array",
              "x-osdu-indexing": {
                "type": "flattened"
              },
              "description": "Processing Parameters to simply capture process history until full provenance model can be implemented.",
              "items": {
                "type": "object",
                "properties": {
                  "ProcessingParameterTypeID": {
                    "type": "string",
                    "description": "Processing Parameter Type",
                    "pattern": "^[\\w\\-\\.]+:reference-data\\-\\-ProcessingParameterType:[\\w\\-\\.\\:\\%]+:[0-9]*$",
                    "x-osdu-relationship": [
                      {
                        "GroupType": "reference-data",
                        "EntityType": "ProcessingParameterType"
                      }
                    ]
                  },
                  "ProcessingParameterValue": {
                    "type": "string",
                    "description": "The quantity for the processing parameter. May include units, ordering, and other descriptions."
                  }
                }
              }
            },
            "CoveragePercent": {
              "type": "number",
              "description": "Actual nominal fold of the trace data set as processed, expressed as the mode in percentage points (60 fold = 6000%)."
            },
            "TextualFileHeader": {
              "description": "Character metadata from headers inside file, such as the EBCDIC header of SEGY.  This is an array to capture each stanza separately.",
              "type": "array",
              "items": {
                "type": "string"
              }
            },
            "RangeAmplitudeMax": {
              "type": "number",
              "description": "The actual maximum amplitude value found in the dataset.",
              "x-osdu-frame-of-reference": "UOM:"
            },
            "RangeAmplitudeMin": {
              "type": "number",
              "description": "The actual minimum amplitude value found in the dataset.",
              "x-osdu-frame-of-reference": "UOM:"
            },
            "StackAngleRangeMax": {
              "type": "number",
              "description": "The stacking angle range maximum used during processing of this trace data set.",
              "x-osdu-frame-of-reference": "UOM:plane angle"
            },
            "StackAngleRangeMin": {
              "type": "number",
              "description": "The stacking angle range minimum used during processing of this trace data set.",
              "x-osdu-frame-of-reference": "UOM:plane angle"
            },
            "StackAzimuthRangeMax": {
              "type": "number",
              "description": "The stacking azimuth range maximum used during processing of this trace data set.",
              "x-osdu-frame-of-reference": "UOM:plane angle"
            },
            "StackAzimuthRangeMin": {
              "type": "number",
              "description": "The stacking azimuth range minimum used during processing of this trace data set.",
              "x-osdu-frame-of-reference": "UOM:plane angle"
            },
            "StackOffsetRangeMax": {
              "type": "number",
              "description": "The stacking offset range maximum used during processing of this trace data set.",
              "x-osdu-frame-of-reference": "UOM:length"
            },
            "StackOffsetRangeMin": {
              "type": "number",
              "description": "The stacking offset range minimum used during processing of this trace data set.",
              "x-osdu-frame-of-reference": "UOM:length"
            },
            "SeismicWaveTypeID": {
              "type": "string",
              "description": "The observed wave mode type in this trace data set (P, Sv, etc).",
              "pattern": "^[\\w\\-\\.]+:reference-data\\-\\-SeismicWaveType:[\\w\\-\\.\\:\\%]+:[0-9]*$",
              "x-osdu-relationship": [
                {
                  "GroupType": "reference-data",
                  "EntityType": "SeismicWaveType"
                }
              ]
            }
          },
          "title": "IndividualProperties"
        },
        {
          "type": "object",
          "properties": {
            "ExtensionProperties": {
              "type": "object"
            }
          },
          "title": "ExtensionProperties"
        }
      ]
    }
  },
  "required": [
    "kind",
    "acl",
    "legal"
  ],
  "additionalProperties": false,
  "x-osdu-supported-file-formats": [
    "SEGY",
    "OpenVDS",
    "OpenZGY"
  ],
  "x-osdu-virtual-properties": {
    "data.VirtualProperties.DefaultLocation": {
      "type": "object",
      "priority": [
        {
          "path": "data.LiveTraceOutline"
        },
        {
          "path": "data.SpatialArea"
        },
        {
          "path": "data.SpatialPoint"
        }
      ]
    },
    "data.VirtualProperties.DefaultName": {
      "type": "string",
      "priority": [
        {
          "path": "data.Name"
        }
      ]
    }
  },
  "x-osdu-inheriting-from-kind": [
    {
      "name": "WorkProductComponent",
      "kind": "osdu:wks:AbstractWPCGroupType:1.0.0"
    }
  ]
}
```

</details>   

1. [FileCollection.SEGY](../../../Generated/dataset/FileCollection.SEGY.1.0.0.json)

<details>

<summary markdown="span">3. FileCollection.SEGY</summary>

<OsduImportJSON>[FileCollection.SEGY](../../../Generated/dataset/FileCollection.SEGY.1.0.0.json)</OsduImportJSON>

```json
{
  "x-osdu-license": "Copyright 2022, The Open Group \\nLicensed under the Apache License, Version 2.0 (the \"License\"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an \"AS IS\" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License.",
  "$id": "https://schema.osdu.opengroup.org/json/dataset/FileCollection.SEGY.1.0.0.json",
  "$schema": "http://json-schema.org/draft-07/schema#",
  "x-osdu-schema-source": "osdu:wks:dataset--FileCollection.SEGY:1.0.0",
  "title": "FileCollection.SEGY",
  "description": "A generic representation for  SEGY dataset represented as set of files, e.g. representing original tape reels.",
  "type": "object",
  "properties": {
    "id": {
      "description": "Previously called ResourceID or SRN which identifies this OSDU resource object without version.",
      "title": "Entity ID",
      "type": "string",
      "pattern": "^[\\w\\-\\.]+:dataset\\-\\-FileCollection.SEGY:[\\w\\-\\.\\:\\%]+$",
      "example": "namespace:dataset--FileCollection.SEGY:b47f793a-dc9c-5d11-8d59-6cc611a98926"
    },
    "kind": {
      "description": "The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.",
      "title": "Entity Kind",
      "type": "string",
      "pattern": "^[\\w\\-\\.]+:[\\w\\-\\.]+:[\\w\\-\\.]+:[0-9]+.[0-9]+.[0-9]+$",
      "example": "osdu:wks:dataset--FileCollection.SEGY:1.0.0"
    },
    "version": {
      "description": "The version number of this OSDU resource; set by the framework.",
      "title": "Version Number",
      "type": "integer",
      "format": "int64",
      "example": 1562066009929332
    },
    "acl": {
      "description": "The access control tags associated with this entity.",
      "title": "Access Control List",
      "$ref": "../abstract/AbstractAccessControlList.1.0.0.json"
    },
    "legal": {
      "description": "The entity's legal tags and compliance status. The actual contents associated with the legal tags is managed by the Compliance Service.",
      "title": "Legal Tags",
      "$ref": "../abstract/AbstractLegalTags.1.0.0.json"
    },
    "tags": {
      "title": "Tag Dictionary",
      "description": "A generic dictionary of string keys mapping to string value. Only strings are permitted as keys and values.",
      "type": "object",
      "additionalProperties": {
        "type": "string"
      },
      "example": {
        "NameOfKey": "String value"
      }
    },
    "createTime": {
      "description": "Timestamp of the time at which initial version of this OSDU resource object was created. Set by the System. The value is a combined date-time string in ISO-8601 given in UTC.",
      "title": "Resource Object Creation DateTime",
      "type": "string",
      "format": "date-time",
      "example": "2020-12-16T11:46:20.163Z"
    },
    "createUser": {
      "title": "Resource Object Creation User Reference",
      "description": "The user reference, which created the first version of this resource object. Set by the System.",
      "type": "string",
      "example": "some-user@some-company-cloud.com"
    },
    "modifyTime": {
      "description": "Timestamp of the time at which this version of the OSDU resource object was created. Set by the System. The value is a combined date-time string in ISO-8601 given in UTC.",
      "title": "Resource Object Version Creation DateTime",
      "type": "string",
      "format": "date-time",
      "example": "2020-12-16T11:52:24.477Z"
    },
    "modifyUser": {
      "title": "Resource Object Version Creation User Reference",
      "description": "The user reference, which created this version of this resource object. Set by the System.",
      "type": "string",
      "example": "some-user@some-company-cloud.com"
    },
    "ancestry": {
      "description": "The links to data, which constitute the inputs, from which this record instance is derived.",
      "title": "Ancestry",
      "$ref": "../abstract/AbstractLegalParentList.1.0.0.json"
    },
    "meta": {
      "description": "The Frame of Reference meta data section linking the named properties to self-contained definitions.",
      "title": "Frame of Reference Meta Data",
      "type": "array",
      "items": {
        "$ref": "../abstract/AbstractMetaItem.1.0.0.json"
      }
    },
    "data": {
      "allOf": [
        {
          "$ref": "../abstract/AbstractCommonResources.1.0.0.json"
        },
        {
          "$ref": "../abstract/AbstractDataset.1.0.0.json"
        },
        {
          "$ref": "../abstract/AbstractFileCollection.1.0.0.json"
        },
        {
          "$ref": "../abstract/AbstractVectorHeaderMapping.1.0.0.json"
        },
        {
          "type": "object",
          "properties": {
            "SEGYRevision": {
              "type": "string",
              "title": "SEG-Y Revision",
              "description": "The SEG-Y standard revision the SEG-Y file set is conforming to.",
              "example": "rev 0"
            }
          },
          "title": "IndividualProperties"
        },
        {
          "type": "object",
          "properties": {
            "ExtensionProperties": {
              "type": "object"
            }
          },
          "title": "ExtensionProperties"
        }
      ]
    }
  },
  "required": [
    "kind",
    "acl",
    "legal"
  ],
  "additionalProperties": false,
  "x-osdu-review-status": "Accepted",
  "x-osdu-virtual-properties": {
    "data.VirtualProperties.DefaultName": {
      "type": "string",
      "priority": [
        {
          "path": "data.Name"
        }
      ]
    }
  },
  "x-osdu-inheriting-from-kind": [
    {
      "name": "Dataset",
      "kind": "osdu:wks:AbstractDataset:1.0.0"
    },
    {
      "name": "FileCollection",
      "kind": "osdu:wks:AbstractFileCollection:1.0.0"
    }
  ]
}
```

</details>   

1. [FileCollection.Bluware.OVDS](../../../Generated/dataset/FileCollection.Bluware.OpenVDS.1.0.0.json)

<details>

<summary markdown="span">4. FileCollection.Bluware.OVDS</summary>

<OsduImportJSON>[FileCollection.Bluware.OVDS](../../../Generated/dataset/FileCollection.Bluware.OpenVDS.1.0.0.json)</OsduImportJSON>

```json
{
  "x-osdu-license": "Copyright 2022, The Open Group \\nLicensed under the Apache License, Version 2.0 (the \"License\"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an \"AS IS\" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License.",
  "$id": "https://schema.osdu.opengroup.org/json/dataset/FileCollection.Bluware.OpenVDS.1.0.0.json",
  "$schema": "http://json-schema.org/draft-07/schema#",
  "x-osdu-schema-source": "osdu:wks:dataset--FileCollection.Bluware.OpenVDS:1.0.0",
  "title": "FileCollection.Bluware.OpenVDS",
  "description": "The dataset representation for optimized seismic access using the OpenVDS (Open Volume Data Store) framework.",
  "type": "object",
  "properties": {
    "id": {
      "description": "Previously called ResourceID or SRN which identifies this OSDU resource object without version.",
      "title": "Entity ID",
      "type": "string",
      "pattern": "^[\\w\\-\\.]+:dataset\\-\\-FileCollection.Bluware.OpenVDS:[\\w\\-\\.\\:\\%]+$",
      "example": "namespace:dataset--FileCollection.Bluware.OpenVDS:db7e8d3e-4a3f-5007-aa82-a5cf427fb8b4"
    },
    "kind": {
      "description": "The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.",
      "title": "Entity Kind",
      "type": "string",
      "pattern": "^[\\w\\-\\.]+:[\\w\\-\\.]+:[\\w\\-\\.]+:[0-9]+.[0-9]+.[0-9]+$",
      "example": "osdu:wks:dataset--FileCollection.Bluware.OpenVDS:1.0.0"
    },
    "version": {
      "description": "The version number of this OSDU resource; set by the framework.",
      "title": "Version Number",
      "type": "integer",
      "format": "int64",
      "example": 1562066009929332
    },
    "acl": {
      "description": "The access control tags associated with this entity.",
      "title": "Access Control List",
      "$ref": "../abstract/AbstractAccessControlList.1.0.0.json"
    },
    "legal": {
      "description": "The entity's legal tags and compliance status. The actual contents associated with the legal tags is managed by the Compliance Service.",
      "title": "Legal Tags",
      "$ref": "../abstract/AbstractLegalTags.1.0.0.json"
    },
    "tags": {
      "title": "Tag Dictionary",
      "description": "A generic dictionary of string keys mapping to string value. Only strings are permitted as keys and values.",
      "type": "object",
      "additionalProperties": {
        "type": "string"
      },
      "example": {
        "NameOfKey": "String value"
      }
    },
    "createTime": {
      "description": "Timestamp of the time at which initial version of this OSDU resource object was created. Set by the System. The value is a combined date-time string in ISO-8601 given in UTC.",
      "title": "Resource Object Creation DateTime",
      "type": "string",
      "format": "date-time",
      "example": "2020-12-16T11:46:20.163Z"
    },
    "createUser": {
      "title": "Resource Object Creation User Reference",
      "description": "The user reference, which created the first version of this resource object. Set by the System.",
      "type": "string",
      "example": "some-user@some-company-cloud.com"
    },
    "modifyTime": {
      "description": "Timestamp of the time at which this version of the OSDU resource object was created. Set by the System. The value is a combined date-time string in ISO-8601 given in UTC.",
      "title": "Resource Object Version Creation DateTime",
      "type": "string",
      "format": "date-time",
      "example": "2020-12-16T11:52:24.477Z"
    },
    "modifyUser": {
      "title": "Resource Object Version Creation User Reference",
      "description": "The user reference, which created this version of this resource object. Set by the System.",
      "type": "string",
      "example": "some-user@some-company-cloud.com"
    },
    "ancestry": {
      "description": "The links to data, which constitute the inputs, from which this record instance is derived.",
      "title": "Ancestry",
      "$ref": "../abstract/AbstractLegalParentList.1.0.0.json"
    },
    "meta": {
      "description": "The Frame of Reference meta data section linking the named properties to self-contained definitions.",
      "title": "Frame of Reference Meta Data",
      "type": "array",
      "items": {
        "$ref": "../abstract/AbstractMetaItem.1.0.0.json"
      }
    },
    "data": {
      "allOf": [
        {
          "$ref": "../abstract/AbstractCommonResources.1.0.0.json"
        },
        {
          "$ref": "../abstract/AbstractDataset.1.0.0.json"
        },
        {
          "$ref": "../abstract/AbstractFileCollection.1.0.0.json"
        },
        {
          "type": "object",
          "properties": {
            "ImportTimeStamp": {
              "type": "string",
              "title": "Import Time Stamp",
              "description": "The time in ISO-8601 format when the data was imported to VDS.",
              "format": "date-time",
              "example": "2020-12-16T11:52:24.477Z"
            }
          },
          "title": "IndividualProperties"
        },
        {
          "type": "object",
          "properties": {
            "ExtensionProperties": {
              "type": "object"
            }
          },
          "title": "ExtensionProperties"
        }
      ]
    }
  },
  "required": [
    "kind",
    "acl",
    "legal"
  ],
  "additionalProperties": false,
  "x-osdu-review-status": "Accepted",
  "x-osdu-supported-file-formats": [
    "OVDS"
  ],
  "x-osdu-governance-authorities": [
    "Bluware"
  ],
  "x-osdu-virtual-properties": {
    "data.VirtualProperties.DefaultName": {
      "type": "string",
      "priority": [
        {
          "path": "data.Name"
        }
      ]
    }
  },
  "x-osdu-inheriting-from-kind": [
    {
      "name": "Dataset",
      "kind": "osdu:wks:AbstractDataset:1.0.0"
    },
    {
      "name": "FileCollection",
      "kind": "osdu:wks:AbstractFileCollection:1.0.0"
    }
  ]
}
```

</details>   
