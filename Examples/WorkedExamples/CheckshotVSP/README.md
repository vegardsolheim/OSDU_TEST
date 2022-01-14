# Time Depth Curves

[[_TOC_]]

# Time-Depth  Curve Definitions

- **TZ curve**  : A simple time to depth relationship used for conversions of well data (depth) to time  (seismic)
  domain. They also form inputs to velocity models time to depth conversions by providing well calibration points.
- **Creation**:   TZ-curves can be generated from a range of data types such as check shot or VSP by picking first break
  times at various receivers, or derived from borehole data such as sonic logs.
- **Units**: Time can be measured in milliseconds, seconds, or microseconds and can represent one-way or two-way times.
  Depths are in feet/inches, or meters/centimeters.

# Travel Time representations in a TZ curve

![TZ_types.png](Illustrations/TZ_types.PNG)

# User Stories

## Data Manager

- Load TZ curve history including
- Data used in derivation
- Processed or unprocessed
- Datum
- Resampled or irregular sampling
- Drift curve values and travel time representation

## User

- Search wells with TZ curves, checkshots
- Deliver the following:

- Raw Checkshots
- Processed TZ curves
- TZ curve processing history
- TZ curve datums
- Smoothed or raw curved

# TZ Curve Properties

- TZ curves are derived from check shot or VSP data, or from integrated sonic logs
- Check shot data generally has a very sparse and irregular vertical sampling
- VSP can have very fine sampling but generally regular
- Either case needs some processing before use.
    - Seismic well tie in general needs regular sampling but not over sampled.
- Values are edited for bad or erroneous measurements
- Curves are smoothed before use and resampled. Care needs to be taken not to break the time to depth relationship
  during processing.
- There are tools that use a 'least squares' approach to smoothing and resampling that limits the amount of drift from
  the original curve. Drift curves are produced as a QC for this.
- During velocity model building pseudo well locations are often generated to help extrapolation/interpolation from
  sparse locations to a 3D model and may need to be saved for future model building.
- TZ curves contain only 2 columns to establish the time to depth relationship and is attached to a known well or well
  location.
- It is important to understand what the curve is representing.

# Time Depth Curve Resampled and Smoothed

The original and smoothed/resampled curve are compared:

![original_smoothed.png](Illustrations/orig_and_smoothed.PNG)

The smoothed curve is constrained to a misfit of 4 ms.

# Time-Depth curve  Manifests

- The original manifest contains the checkshot times in curve "OWT" (one-way time). The IsRegular flag is false.

<details>

<summary markdown="span">load_log.1.1.0_NPD-2105.json</summary>

<OsduImportJSON>[load_log.1.1.0_NPD-2105.json](manifests/load_log.1.1.0_NPD-2105.json)</OsduImportJSON>

```json
{
  "kind": "osdu:wks:Manifest:1.0.0",
  "Data": {
    "WorkProduct": {
      "kind": "osdu:wks:work-product--WorkProduct:1.0.0",
      "data": {
        "ResourceSecurityClassification": "partition-id:reference-data--ResourceSecurityClassification:RESTRICTED:",
        "Components": [
          "surrogate-key:wpc-1"
        ],
        "Name": "checkshot_orig_15_0_19_SR.csv",
        "Description": "original checkshots"
      },
      "acl": {
        "owners": [],
        "viewers": []
      },
      "legal": {
        "legaltags": [],
        "otherRelevantDataCountries": []
      }
    },
    "WorkProductComponents": [
      {
        "id": "surrogate-key:wpc-1",
        "kind": "osdu:wks:work-product-component--WellLog:1.1.0",
        "tags": {
          "Searchkey": "time-depth",
          "TimeDepthSource": "checkshot"
        },
        "meta": [
          {
            "kind": "Unit",
            "name": "m",
            "persistableReference": "{\"abcd\":{\"a\":0.0,\"b\":1.0,\"c\":1.0,\"d\":0.0},\"symbol\":\"m\",\"baseMeasurement\":{\"ancestry\":\"L\",\"type\":\"UM\"},\"type\":\"UAD\"}",
            "unitOfMeasureID": "partition-id:reference-data--UnitOfMeasure:m:",
            "propertyNames": [
              "TopMeasuredDepth",
              "BottomMeasuredDepth",
              "SamplingStart",
              "SamplingStop",
              "Curves[].TopDepth",
              "Curves[].BaseDepth"
            ]
          }
        ],
        "data": {
          "ResourceSecurityClassification": "partition-id:reference-data--ResourceSecurityClassification:RESTRICTED:",
          "Datasets": [
            "surrogate-key:file-1"
          ],
          "Name": "checkshot_orig_15_0_19_SR_data.csv",
          "Description": "original checkshots",
          "WellboreID": "partition-id:master-data--Wellbore:NPD-2105:",
          "WellLogTypeID": "partition-id:reference-data--LogType:Raw:",
          "TopMeasuredDepth": 0.0,
          "BottomMeasuredDepth": 3064.5,
          "LogSource": "Statoil",
          "Curves": [
            {
              "CurveID": "TVD",
              "IsProcessed": true,
              "TopDepth": 0.0,
              "BaseDepth": 3064.5,
              "DepthUnit": "partition-id:reference-data--UnitOfMeasure:m:",
              "CurveUnit": "partition-id:reference-data--UnitOfMeasure:m:",
              "Mnemonic": "TVD",
              "LogCurveTypeID": "partition-id:reference-data--LogCurveType:TVD:",
              "LogCurveMainFamilyID": "partition-id:reference-data--LogCurveMainFamily:Depth:",
              "LogCurveFamilyID": "partition-id:reference-data--LogCurveFamily:TVD:",
              "NumberOfColumns": 1
            },
            {
              "CurveID": "OneWay",
              "IsProcessed": true,
              "TopDepth": 0.0,
              "BaseDepth": 3064.5,
              "DepthUnit": "partition-id:reference-data--UnitOfMeasure:m:",
              "CurveUnit": "partition-id:reference-data--UnitOfMeasure:ms:",
              "Mnemonic": "OneWay",
              "LogCurveTypeID": "partition-id:reference-data--LogCurveType:Schlumberger:OneWayTime:",
              "LogCurveMainFamilyID": "partition-id:reference-data--LogCurveMainFamily:TimeDepth:",
              "LogCurveFamilyID": "partition-id:reference-data--LogCurveFamily:CheckshotOneWayTime:",
              "NumberOfColumns": 1
            }
          ],
          "ReferenceCurveID": "TVD",
          "SamplingStart": 0.0,
          "SamplingStop": 3064.5,
          "SamplingDomainTypeID": "partition-id:reference-data--WellLogSamplingDomainType:TVD:",
          "CompanyID": "partition-id:master-data--Organisation:Statoil:",
          "SeismicReferenceElevation": {
            "VerticalMeasurement": 0.0,
            "VerticalMeasurementTypeID": "partition-id:reference-data--VerticalMeasurementType:SRD:",
            "VerticalMeasurementPathID": "partition-id:reference-data--VerticalMeasurementPath:ELEV:",
            "VerticalMeasurementUnitOfMeasureID": "partition-id:reference-data--UnitOfMeasure:m:",
            "VerticalCRSID": "partition-id:reference-data--CoordinateReferenceSystem:EPSG::5715:",
            "VerticalMeasurementDescription": "\"mean sea level\""
          },
          "IsRegular": false
        },
        "acl": {
          "owners": [],
          "viewers": []
        },
        "legal": {
          "legaltags": [],
          "otherRelevantDataCountries": []
        }
      }
    ],
    "Datasets": [
      {
        "id": "surrogate-key:file-1",
        "kind": "osdu:wks:dataset--File.Generic:1.0.0",
        "data": {
          "EncodingFormatTypeID": "partition-id:reference-data--EncodingFormatType:ASCII:",
          "DatasetProperties": {
            "FileSourceInfo": {
              "FileSource": "s3://osdu-seismic-test-data/volve/checkshots/checkshot_orig_15_0_19_SR_data.csv",
              "PreloadFilePath": "s3://osdu-seismic-test-data/volve/checkshots/checkshot_orig_15_0_19_SR_data.csv"
            }
          }
        },
        "acl": {
          "owners": [],
          "viewers": []
        },
        "legal": {
          "legaltags": [],
          "otherRelevantDataCountries": []
        }
      }
    ]
  }
}

```

</details>

- The resampled and smoothed curve manifest has the IsRegular flag set true, and has the SamplingIncrement set to 20.

<details>

<summary markdown="span">load_log.1.1.0_NPD-2105_resamp.json</summary>

<OsduImportJSON>[load_log.1.1.0_NPD-2105_resamp.json](manifests/load_log.1.1.0_NPD-2105_resamp.json)</OsduImportJSON>

```json
{
  "kind": "osdu:wks:Manifest:1.0.0",
  "Data": {
    "WorkProduct": {
      "kind": "osdu:wks:work-product--WorkProduct:1.0.0",
      "data": {
        "ResourceSecurityClassification": "osdu:reference-data--ResourceSecurityClassification:RESTRICTED:",
        "Components": [
          "surrogate-key:wpc-1"
        ],
        "Name": "checkshot_resamp_15_0_19_SR.csv",
        "Description": "Resampled and smoothed checkshots"
      },
      "acl": {
        "owners": [],
        "viewers": []
      },
      "legal": {
        "legaltags": [],
        "otherRelevantDataCountries": []
      }
    },
    "WorkProductComponents": [
      {
        "id": "surrogate-key:wpc-1",
        "kind": "osdu:wks:work-product-component--WellLog:1.1.0",
        "tags": {
          "Searchkey": "time-depth curve",
          "TimeDepthSource": "Checkshot"
        },
        "meta": [
          {
            "kind": "Unit",
            "name": "m",
            "persistableReference": "{\"abcd\":{\"a\":0.0,\"b\":1.0,\"c\":1.0,\"d\":0.0},\"symbol\":\"m\",\"baseMeasurement\":{\"ancestry\":\"L\",\"type\":\"UM\"},\"type\":\"UAD\"}",
            "unitOfMeasureID": "osdu:reference-data--UnitOfMeasure:m:",
            "propertyNames": [
              "TopMeasuredDepth",
              "BottomMeasuredDepth",
              "SamplingStart",
              "SamplingStop",
              "Curves[].TopDepth",
              "Curves[].BaseDepth"
            ]
          }
        ],
        "data": {
          "ResourceSecurityClassification": "osdu:reference-data--ResourceSecurityClassification:RESTRICTED:",
          "Datasets": [
            "surrogate-key:file-1"
          ],
          "Name": "checkshot_resamp_15_0_19_SR.data.csv",
          "Description": "Time Depth curve from resampled and smoothed checkshots",
          "WellboreID": "osdu:master-data--Wellbore:NPD-2105:",
          "WellLogTypeID": "osdu:reference-data--LogType:Raw:",
          "TopMeasuredDepth": 0.0,
          "BottomMeasuredDepth": 2905.0,
          "LogSource": "Statoil",
          "Curves": [
            {
              "CurveID": "TVD",
              "IsProcessed": true,
              "TopDepth": 0.0,
              "BaseDepth": 2905.0,
              "DepthUnit": "osdu:reference-data--UnitOfMeasure:m:",
              "CurveUnit": "osdu:reference-data--UnitOfMeasure:m:",
              "Mnemonic": "TVD",
              "LogCurveTypeID": "osdu:reference-data--LogCurveType:TVD:",
              "LogCurveMainFamilyID": "osdu:reference-data--LogCurveMainFamily:Depth:",
              "LogCurveFamilyID": "osdu:reference-data--LogCurveFamily:TVD:",
              "NumberOfColumns": 1
            },
            {
              "CurveID": "OWT",
              "IsProcessed": true,
              "TopDepth": 0.0,
              "BaseDepth": 3064.5,
              "DepthUnit": "partition-id:reference-data--UnitOfMeasure:m:",
              "CurveUnit": "partition-id:reference-data--UnitOfMeasure:ms:",
              "Mnemonic": "OneWay",
              "LogCurveTypeID": "partition-id:reference-data--LogCurveType:Schlumberger:SeismicTimeSmoothed:",
              "LogCurveMainFamilyID": "partition-id:reference-data--LogCurveMainFamily:TimeDepth:",
              "LogCurveFamilyID": "partition-id:reference-data--LogCurveFamily:OneWayTime:",
              "NumberOfColumns": 1
            }
          ],
          "ReferenceCurveID": "TVD",
          "SamplingInterval": 20.0,
          "SamplingStart": 0.0,
          "SamplingStop": 2905.0,
          "SamplingDomainTypeID": "osdu:reference-data--WellLogSamplingDomainType:TVD:",
          "CompanyID": "osdu:master-data--Organisation:Statoil:",
          "SeismicReferenceElevation": {
            "VerticalMeasurement": 0.0,
            "VerticalMeasurementTypeID": "osdu:reference-data--VerticalMeasurementType:SRD:",
            "VerticalMeasurementPathID": "osdu:reference-data--VerticalMeasurementPath:ELEV:",
            "VerticalMeasurementUnitOfMeasureID": "osdu:reference-data--UnitOfMeasure:m:",
            "VerticalCRSID": "osdu:reference-data--CoordinateReferenceSystem:EPSG::5715:",
            "VerticalMeasurementDescription": "\"mean sea level\""
          },
          "IsRegular": true
        },
        "acl": {
          "owners": [],
          "viewers": []
        },
        "legal": {
          "legaltags": [],
          "otherRelevantDataCountries": []
        }
      }
    ],
    "Datasets": [
      {
        "id": "surrogate-key:file-1",
        "kind": "osdu:wks:dataset--File.Generic:1.0.0",
        "data": {
          "EncodingFormatTypeID": "osdu:reference-data--EncodingFormatType:ASCII:",
          "DatasetProperties": {
            "FileSourceInfo": {
              "FileSource": "s3://osdu-seismic-test-data/volve/checkshots/checkshot_resamp_15_0_19_SR.data.csv",
              "PreloadFilePath": "s3://osdu-seismic-test-data/volve/checkshots/checkshot_resamp_15_0_19_SR.data.csv"
            }
          }
        },
        "acl": {
          "owners": [],
          "viewers": []
        },
        "legal": {
          "legaltags": [],
          "otherRelevantDataCountries": []
        }
      }
    ]
  }
}

```

</details>