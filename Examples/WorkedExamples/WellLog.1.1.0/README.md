# Usage of `work-product-component--WellLog:1.1.0`

The example data sets are inspired by a TNO WellLog manifest content taken from
[here](https://gitlab.opengroup.org/osdu/r3-data-loading/-/blob/master/4-instances/TNO/work-products/well%20logs/load_log_1013_akm11_1978_comp_las.json)
. the list of curves has been augmented by hypothetical elapsed time and seismic travel time channels to demonstrate the
new capabilities in WellLog:1.1.0.

# Changes compared to `work-product-component--WellLog:1.0.0`

The purpose of the changes were

1. Clarify dataset versus frame, and the relationship to a WellLog record.
   ![Dataset vs WellLog](WellLogUsage.png)
   A dataset may contain multiple sets of curves. Each set of curves shares a reference, or an index. Such a multi-frame
   dataset causes the creation of multiple `work-product-component--WellLog`  instances. Each has a common reference
   (or index) curve.</br>
   As a consequence multiple `work-product-component--WellLog` refer to the same dataset, e.g. `dataset--File.LAS`
   . </br>
   **New:**
   This is achieved by a `FrameIdentifier` string property. If the source dataset only contains a single frame,
   the `FrameIdentifier` is omitted.

<details>

<summary markdown="span"><code>FrameIdentifier</code> string property</summary>

<OsduImportJSON>[`FrameIdentifier` string property](WellLog.in-depth.json#only.data.TopMeasuredDepth)</OsduImportJSON>

```json
{
  "data": {
    "TopMeasuredDepth": 2182.0
  }
}
```

</details>

**TO DO - Check with Thomas if WellLog.in-depth.json#L78 (original relative path), which is data.TopMeasuredDepth, is
meant for `FrameIdentifier` string property?**

1. **New:** Introduce a `ReferenceCurveID`, identifying the CurveID, which represents the 'index'. This is typically the
   MD curve.

<details>

<summary markdown="span">Example <code>"ReferenceCurveID": "DEPT"</code> depth indexed log</summary>

<OsduImportJSON>[`"ReferenceCurveID": "DEPT"` depth indexed log](WellLog.in-depth.json#only.data.BottomMeasuredDepth)</OsduImportJSON>

```json
{
  "data": {
    "BottomMeasuredDepth": 2481.0088
  }
}
```

</details>       

<details>

<summary markdown="span">Example <code>"ReferenceCurveID": "ETIM"</code> elapsed time indexed log</summary>

<OsduImportJSON>[`"ReferenceCurveID": "ETIM"` elapsed time indexed log](WellLog.in-elapsed-time.json#only.data.BottomMeasuredDepth)</OsduImportJSON>

```json
{
  "data": {
    "BottomMeasuredDepth": 2481.0088
  }
}
```

</details>

**TO DO - Check with Thomas if WellLog.in-elapsed-time.json#L87 (original relative path), which is
data.BottomMeasuredDepth, is meant for `"ReferenceCurveID": "ETIM"` elapsed time indexed log?**

<details>

<summary markdown="span">Example <code>"ReferenceCurveID": "TIME"</code> seismic time indexed log</summary>

<OsduImportJSON>[`"ReferenceCurveID": "TIME"` seismic time indexed log](WellLog.in-seismic-time.json#only.data.ReferenceCurveID)</OsduImportJSON>

```json
{
  "data": {
    "ReferenceCurveID": "TravelTime"
  }
}
```

</details>

**TO DO - Check with Thomas if WellLog.in-seismic-time.json#L87 (original relative path), which is
data.ReferenceCurveID, is meant for `"ReferenceCurveID": "TIME"` seismic time indexed log?**

1. Support multiple indexing domains. This is achieved by the **new**
   `SamplingDomainTypeID` property, which refers to
   [WellLogSamplingDomainType](../../../E-R/reference-data/WellLogSamplingDomainType.1.0.0.md)

<details>

<summary markdown="span">Example <code>"SamplingDomainTypeID"</code> depth indexed log</summary>

<OsduImportJSON>[`"SamplingDomainTypeID"` depth indexed log](WellLog.in-depth.json#only.data.SamplingStart)</OsduImportJSON>

```json
{
  "data": {
    "SamplingStart": 2182.0
  }
}
```

</details>       

<details>

<summary markdown="span">Example <code>"SamplingDomainTypeID"</code> elapsed time indexed log</summary>

<OsduImportJSON>[`"SamplingDomainTypeID"` elapsed time indexed log](WellLog.in-elapsed-time.json#only.data.SamplingStart)</OsduImportJSON>

```json
{
  "data": {
    "SamplingStart": 0.0
  }
}
```

</details>

<details>

<summary markdown="span">Example <code>"SamplingDomainTypeID"</code> seismic time indexed log</summary>

<OsduImportJSON>[`"SamplingDomainTypeID"` seismic time indexed log](WellLog.in-seismic-time.json#only.data.SamplingDomainTypeID)</OsduImportJSON>

```json
{
  "data": {
    "SamplingDomainTypeID": "partition-id:reference-data--WellLogSamplingDomainType:SeismicTwoWayTravelTime:"
  }
}
```

</details>

1. Replace the depth coding by the new flag `IsRegular`.

1. Given a strict sampling, the following properties have been added:</br>
   **new** `SamplingInterval` (only populated for regular sampling `"IsRegular": true`)</br>
   **new** `SamplingStart`</br>
   **new** `SamplingStop`</br>
   The unit context is associated via the meta[] elements, which refer to the property names.
    1. Example sampling [depth indexed log](WellLog.in-depth.json#L82) with
       [unit context](WellLog.in-depth.json#L41)

<details>

<summary markdown="span">sampling depth indexed log</summary>

<OsduImportJSON>[sampling depth indexed log](WellLog.in-depth.json#only.data.SamplingInterval)</OsduImportJSON>

```json
{
  "data": {
    "SamplingInterval": 0.0254
  }
}
```

</details>

<details>

<summary markdown="span">unit context</summary>

<OsduImportJSON>[unit context](WellLog.in-depth.json#only.meta[0])</OsduImportJSON>

```json
{
  "meta": [
    {
      "kind": "Unit",
      "name": "m",
      "persistableReference": "{\"abcd\":{\"a\":0.0,\"b\":1.0,\"c\":1.0,\"d\":0.0},\"symbol\":\"m\",\"baseMeasurement\":{\"ancestry\":\"L\",\"type\":\"UM\"},\"type\":\"UAD\"}",
      "unitOfMeasureID": "partition-id:reference-data--UnitOfMeasure:m:",
      "propertyNames": [
        "TopMeasuredDepth",
        "BottomMeasuredDepth",
        "SamplingInterval",
        "SamplingStart",
        "SamplingStop",
        "Curves[].TopDepth",
        "Curves[].BaseDepth"
      ]
    }
  ]
}
```

</details>

** TO DO - Check with Thomas -> cannot resolve WellLog.in-depth.json#only.meta[0].propertyNames[2] **

    1. Example sampling [elapsed time indexed log](WellLog.in-elapsed-time.json#L90) with
       [unit context](WellLog.in-elapsed-time.json#L49)

<details>

<summary markdown="span">sampling elapsed time indexed log</summary>

<OsduImportJSON>[sampling elapsed time indexed log](WellLog.in-elapsed-time.json#only.data.SamplingInterval)</OsduImportJSON>

```json
{
  "data": {
    "SamplingInterval": 10.0
  }
}
```

</details>

<details>

<summary markdown="span">unit context</summary>

<OsduImportJSON>[unit context](WellLog.in-elapsed-time.json#only.meta[1])</OsduImportJSON>

```json
{
  "meta": [
    {
      "kind": "Unit",
      "name": "us",
      "persistableReference": "{\"abcd\":{\"a\":0.0,\"b\":1e-06,\"c\":1.0,\"d\":0.0},\"symbol\":\"us\",\"baseMeasurement\":{\"ancestry\":\"T\",\"type\":\"UM\"},\"type\":\"UAD\"}",
      "unitOfMeasureID": "partition-id:reference-data--UnitOfMeasure:us:",
      "propertyNames": [
        "SamplingInterval",
        "SamplingStart",
        "SamplingStop",
        "Curves[].TopDepth",
        "Curves[].BaseDepth"
      ]
    }
  ]
}
```

</details>

** TO DO - Check with Thomas -> cannot resolve WellLog.in-elapsed-time.json#only.meta[1].propertyNames[0] **

    1. Example sampling [seismic time indexed log](WellLog.in-seismic-time.json#L88) with
       [unit context](WellLog.in-seismic-time.json#L49)

** TO DO - need update from Thomas for recursive extract under meta for WellLog.in-seismic-time.json#L49 **

1. Indicate multiple index candidates via the new `CandidateReferenceCurveIDs` string array, which lists the `CurveID`s,
   which can act as alternative reference or index curves. The hypothetical example below lists all candidates. In
   simple, single reference or index curve cases the array can be omitted.

<details>

<summary markdown="span">hypothetical example</summary>

<OsduImportJSON>[hypothetical example](WellLog.in-depth.json#only.data.CandidateReferenceCurveIDs)</OsduImportJSON>

```json
{
  "data": {
    "CandidateReferenceCurveIDs": [
      "MeasuredDepth",
      "ElapsedLoggingTime",
      "TravelTime"
    ]
  }
}
```

</details>

1. Special, extra reference points for index values are clarified.
    1. Vertical references for depth measurements are continued to be defined via the
       `VerticalMeasurement` referring to
       [AbstractFacilityVerticalMeasurement](../../../E-R/abstract/AbstractFacilityVerticalMeasurement.1.0.0.md)
       (unchanged). The example below uses an absolute reference from NAP as used in the TNO dataset. </br>

<details>

<summary markdown="span">example</summary>

<OsduImportJSON>[example](WellLog.in-depth.json#only.data.VerticalMeasurement.VerticalCRSID)</OsduImportJSON>

```json
{
  "data": {
    "VerticalMeasurement": {
      "VerticalCRSID": "partition-id:reference-data--CoordinateReferenceSystem:VerticalCRS::EPSG::5709:"
    }
  }
}
```

</details>

    1. For elapsed times with offset **new** property `ZeroTime`:
       Example elapsed time indexed log. The value is given as date time string.

<details>

<summary markdown="span">example elapsed time indexed log</summary>

<OsduImportJSON>[example elapsed time indexed log](WellLog.in-elapsed-time.json#only.data.ZeroTime)</OsduImportJSON>

```json
{
  "data": {
    "ZeroTime": "2020-02-13T09:13:15.55Z"
  }
}
```

</details>

    1. For elapsed times with absolute reference, the `ZeroTime` is omitted. The absolute reference is implied by
       the `WellLogSamplingDomainType`, </br>e.g.
       `"SamplingDomainTypeID": "...WellLogSamplingDomainType:TimePast-1970-01-01:"`.
       The [unit context](WellLog.in-elapsed-time.json#L49) is provided via `meta[]`.

<details>

<summary markdown="span">unit context</summary>

<OsduImportJSON>[unit context](WellLog.in-elapsed-time.json#only.meta[1])</OsduImportJSON>

</details>

** TO DO - need update from Thomas for recursive extract under meta for WellLog.in-elapsed-time.json#L49 **

    1. Seismic travel-times require a separated reference where the travel time is zero. The
       **new** `SeismicReferenceDatum` takes this responsibility, represented by
       [AbstractFacilityVerticalMeasurement](../../../E-R/abstract/AbstractFacilityVerticalMeasurement.1.0.0.md). See
       the [example SRD](WellLog.in-seismic-time.json#L74), which places SRD at NAP.

<details>

<summary markdown="span">example SRD</summary>

<OsduImportJSON>[example SRD](WellLog.in-seismic-time.json#only.data.SeismicReferenceElevation)</OsduImportJSON>

```json
{
  "data": {
    "SeismicReferenceElevation": {
      "VerticalMeasurement": 0.0,
      "VerticalMeasurementTypeID": "partition-id:reference-data--VerticalMeasurementType:SRD:",
      "VerticalMeasurementPathID": "partition-id:reference-data--VerticalMeasurementPath:ELEV:",
      "VerticalMeasurementSourceID": "partition-id:reference-data--VerticalMeasurementSource:LOG:",
      "VerticalMeasurementUnitOfMeasureID": "partition-id:reference-data--UnitOfMeasure:m:",
      "VerticalCRSID": "partition-id:reference-data--CoordinateReferenceSystem:VerticalCRS::EPSG::5709:",
      "VerticalMeasurementDescription": "Example for an absolute reference at Normaal Amsterdams Peil, EPSG 5709."
    }
  }
}
```

</details>

1. Support multi-channel curves like images or value series. The **new**
   Curve property `NumberOfColumns` can carry e.g. the number of columns in an FMI image.
   See [auto-generated example](../../../Examples/work-product-component/WellLog.1.1.0.json#L322).

<details>

<summary markdown="span">auto-generated example</summary>

<OsduImportJSON>[auto-generated example](../../../Examples/work-product-component/WellLog.1.1.0.json#only.data.Curves[0])</OsduImportJSON>

```json
{
  "data": {
    "Curves": [
      {
        "CurveID": "Example CurveID",
        "DateStamp": "2020-02-13T09:13:15.55Z",
        "CurveVersion": "Example CurveVersion",
        "CurveQuality": "Example CurveQuality",
        "InterpreterName": "Example InterpreterName",
        "IsProcessed": true,
        "NullValue": true,
        "Interpolate": true,
        "TopDepth": 12345.6,
        "BaseDepth": 12345.6,
        "DepthUnit": "namespace:reference-data--UnitOfMeasure:m:",
        "CurveUnit": "namespace:reference-data--UnitOfMeasure:m:",
        "Mnemonic": "Example Mnemonic",
        "LogCurveTypeID": "namespace:reference-data--LogCurveType:BakerHughesInteq:A08A:",
        "LogCurveBusinessValueID": "namespace:reference-data--LogCurveBusinessValue:High:",
        "LogCurveMainFamilyID": "namespace:reference-data--LogCurveMainFamily:Acoustic:",
        "LogCurveFamilyID": "namespace:reference-data--LogCurveFamily:Acoustic%20Amplitude:",
        "NumberOfColumns": 192
      }
    ]
  }
}
```

</details>   

** TO DO - need update from Thomas for recursive extract for
../../../Examples/work-product-component/WellLog.1.1.0.json#L322 **

1. **New** decoration `CompanyID` to allow recording other relationships that those of the `ServiceCompanyID`.

<details>

<summary markdown="span">Depth Indexed WellLog Example Record</summary>

<OsduImportJSON>[Depth Indexed WellLog Example Record](WellLog.in-depth.json)</OsduImportJSON>

```json
{
  "id": "partition-id:work-product-component--WellLog:c2c79f1c-90ca-5c92-b8df-04dbe438f414",
  "kind": "osdu:wks:work-product-component--WellLog:1.1.0",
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
        "TopMeasuredDepth",
        "BottomMeasuredDepth",
        "SamplingInterval",
        "SamplingStart",
        "SamplingStop",
        "Curves[].TopDepth",
        "Curves[].BaseDepth"
      ]
    }
  ],
  "data": {
    "WellLogTypeID": "partition-id:reference-data--LogType:Raw:",
    "WellboreID": "partition-id:master-data--Wellbore:1013:",
    "Name": "1013_akm11_1978_comp.las",
    "Description": "Inspired by https://gitlab.opengroup.org/osdu/r3-data-loading/-/blob/master/4-instances/TNO/work-products/well%20logs/load_log_1013_akm11_1978_comp_las.json",
    "ServiceCompanyID": "partition-id:master-data--Organisation:SomeUniqueOrganisationID:",
    "HoleTypeLogging": "OPENHOLE",
    "Datasets": [
      "partition-id:dataset--File.LAS2:1013_akm11_1978_comp.las:"
    ],
    "VerticalMeasurement": {
      "VerticalMeasurement": 11.5,
      "VerticalMeasurementTypeID": "partition-id:reference-data--VerticalMeasurementType:RT:",
      "VerticalMeasurementPathID": "partition-id:reference-data--VerticalMeasurementPath:ELEV:",
      "VerticalMeasurementUnitOfMeasureID": "partition-id:reference-data--UnitOfMeasure:m:",
      "VerticalCRSID": "partition-id:reference-data--CoordinateReferenceSystem:VerticalCRS::EPSG::5709:",
      "VerticalMeasurementSourceID": "partition-id:reference-data--VerticalMeasurementSource:LOG:",
      "VerticalMeasurementDescription": "Example for an absolute reference 11.5 m above Normaal Amsterdams Peil, EPSG 5709."
    },
    "SeismicReferenceElevation": {
      "VerticalMeasurement": 0.0,
      "VerticalMeasurementTypeID": "partition-id:reference-data--VerticalMeasurementType:SRD:",
      "VerticalMeasurementPathID": "partition-id:reference-data--VerticalMeasurementPath:ELEV:",
      "VerticalMeasurementSourceID": "partition-id:reference-data--VerticalMeasurementSource:LOG:",
      "VerticalMeasurementUnitOfMeasureID": "partition-id:reference-data--UnitOfMeasure:m:",
      "VerticalCRSID": "partition-id:reference-data--CoordinateReferenceSystem:VerticalCRS::EPSG::5709:",
      "VerticalMeasurementDescription": "Example for an absolute reference at Normaal Amsterdams Peil, EPSG 5709."
    },
    "ResourceSecurityClassification": "partition-id:reference-data--ResourceSecurityClassification:RESTRICTED:",
    "TopMeasuredDepth": 2182.0,
    "BottomMeasuredDepth": 2481.0088,
    "FrameIdentifier": "0",
    "ReferenceCurveID": "MeasuredDepth",
    "SamplingInterval": 0.0254,
    "SamplingStart": 2182.0,
    "SamplingStop": 2481.0088,
    "SamplingDomainTypeID": "partition-id:reference-data--WellLogSamplingDomainType:Depth:",
    "CompanyID": "partition-id:master-data--Organisation:SomeUniqueOrganisationID:",
    "CandidateReferenceCurveIDs": [
      "MeasuredDepth",
      "ElapsedLoggingTime",
      "TravelTime"
    ],
    "ZeroTime": "2020-02-13T09:13:15.55Z",
    "IsRegular": true,
    "Curves": [
      {
        "CurveID": "MeasuredDepth",
        "Mnemonic": "MD",
        "CurveUnit": "partition-id:reference-data--UnitOfMeasure:m:",
        "LogCurveTypeID": "partition-id:reference-data--LogCurveType:Schlumberger:MD:",
        "LogCurveFamilyID": "namespace:reference-data--LogCurveFamily:Measured%20Depth:"
      },
      {
        "CurveID": "GR",
        "Mnemonic": "GR",
        "CurveUnit": "partition-id:reference-data--UnitOfMeasure:GAPI:",
        "LogCurveTypeID": "partition-id:reference-data--LogCurveType:Schlumberger:GR:",
        "LogCurveFamilyID": "namespace:reference-data--LogCurveFamily:Gamma%20Ray:",
        "LogCurveMainFamilyID": "namespace:reference-data--LogCurveMainFamily:Gamma%20Ray:"
      },
      {
        "CurveID": "Sonic",
        "Mnemonic": "DT",
        "CurveUnit": "partition-id:reference-data--UnitOfMeasure:us%2Fft:",
        "LogCurveTypeID": "partition-id:reference-data--LogCurveType:Schlumberger:DT:",
        "LogCurveFamilyID": "namespace:reference-data--LogCurveFamily:Acoustic%20Slowness:",
        "LogCurveMainFamilyID": "namespace:reference-data--LogCurveMainFamily:Geophysics:"
      },
      {
        "CurveID": "Density",
        "Mnemonic": "RHOB",
        "CurveUnit": "partition-id:reference-data--UnitOfMeasure:g%2Fcm3:",
        "LogCurveTypeID": "partition-id:reference-data--LogCurveType:Schlumberger:RHOB:",
        "LogCurveFamilyID": "namespace:reference-data--LogCurveFamily:Bulk%20Density%20Correction:",
        "LogCurveMainFamilyID": "namespace:reference-data--LogCurveMainFamily:Density:",
        "TopDepth": 2282.0,
        "BaseDepth": 2460.0
      },
      {
        "CurveID": "DensityCorrection",
        "Mnemonic": "DRHO",
        "CurveUnit": "partition-id:reference-data--UnitOfMeasure:g%2Fcm3:",
        "LogCurveTypeID": "partition-id:reference-data--LogCurveType:Schlumberger:DRHO:",
        "LogCurveFamilyID": "namespace:reference-data--LogCurveFamily:Bulk%20Density:",
        "LogCurveMainFamilyID": "namespace:reference-data--LogCurveMainFamily:Density:",
        "TopDepth": 2282.0,
        "BaseDepth": 2460.0
      },
      {
        "CurveID": "NeutronPorosity",
        "Mnemonic": "NPHI",
        "CurveUnit": "partition-id:reference-data--UnitOfMeasure:m3%2Fm3:",
        "LogCurveTypeID": "partition-id:reference-data--LogCurveType:Schlumberger:NPHI:",
        "LogCurveFamilyID": "namespace:reference-data--LogCurveFamily:Neutron%20Porosity:",
        "LogCurveMainFamilyID": "namespace:reference-data--LogCurveMainFamily:Porosity:",
        "TopDepth": 2282.0,
        "BaseDepth": 2460.0
      },
      {
        "CurveID": "ElapsedLoggingTime",
        "Mnemonic": "ETIM",
        "LogCurveTypeID": "partition-id:reference-data--LogCurveType:Schlumberger:ETIM:",
        "CurveUnit": "partition-id:reference-data--UnitOfMeasure:us:",
        "LogCurveFamilyID": "namespace:reference-data--LogCurveFamily:Time:"
      },
      {
        "CurveID": "TravelTime",
        "Mnemonic": "TIME",
        "LogCurveTypeID": "partition-id:reference-data--LogCurveType:Schlumberger:TIME:",
        "CurveUnit": "partition-id:reference-data--UnitOfMeasure:ms:",
        "LogCurveFamilyID": "namespace:reference-data--LogCurveFamily:Two-Way%20Time:"
      }
    ],
    "ExtensionProperties": {}
  }
}
```

</details>

<details>

<summary markdown="span">Elapsed Time Indexed WellLog Example Record</summary>

<OsduImportJSON>[Elapsed Time Indexed WellLog Example Record](WellLog.in-elapsed-time.json)</OsduImportJSON>

```json
{
  "id": "partition-id:work-product-component--WellLog:c2c79f1c-90ca-5c92-b8df-04dbe438f414",
  "kind": "osdu:wks:work-product-component--WellLog:1.1.0",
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
        "TopMeasuredDepth",
        "BottomMeasuredDepth"
      ]
    },
    {
      "kind": "Unit",
      "name": "us",
      "persistableReference": "{\"abcd\":{\"a\":0.0,\"b\":1e-06,\"c\":1.0,\"d\":0.0},\"symbol\":\"us\",\"baseMeasurement\":{\"ancestry\":\"T\",\"type\":\"UM\"},\"type\":\"UAD\"}",
      "unitOfMeasureID": "partition-id:reference-data--UnitOfMeasure:us:",
      "propertyNames": [
        "SamplingInterval",
        "SamplingStart",
        "SamplingStop",
        "Curves[].TopDepth",
        "Curves[].BaseDepth"
      ]
    }
  ],
  "data": {
    "WellLogTypeID": "partition-id:reference-data--LogType:Raw:",
    "WellboreID": "partition-id:master-data--Wellbore:1013:",
    "Name": "1013_akm11_1978_comp.las",
    "Description": "Inspired by https://gitlab.opengroup.org/osdu/r3-data-loading/-/blob/master/4-instances/TNO/work-products/well%20logs/load_log_1013_akm11_1978_comp_las.json",
    "ServiceCompanyID": "partition-id:master-data--Organisation:SomeUniqueOrganisationID:",
    "HoleTypeLogging": "OPENHOLE",
    "Datasets": [
      "partition-id:dataset--File.LAS2:1013_akm11_1978_comp.las:"
    ],
    "VerticalMeasurement": {
      "VerticalMeasurement": 11.5,
      "VerticalMeasurementTypeID": "partition-id:reference-data--VerticalMeasurementType:RT:",
      "VerticalMeasurementPathID": "partition-id:reference-data--VerticalMeasurementPath:ELEV:",
      "VerticalMeasurementUnitOfMeasureID": "partition-id:reference-data--UnitOfMeasure:m:",
      "VerticalCRSID": "partition-id:reference-data--CoordinateReferenceSystem:VerticalCRS::EPSG::5709:",
      "VerticalMeasurementSourceID": "partition-id:reference-data--VerticalMeasurementSource:LOG:",
      "VerticalMeasurementDescription": "Example for an absolute reference 11.5 m above Normaal Amsterdams Peil, EPSG 5709."
    },
    "SeismicReferenceElevation": {
      "VerticalMeasurement": 0.0,
      "VerticalMeasurementTypeID": "partition-id:reference-data--VerticalMeasurementType:SRD:",
      "VerticalMeasurementPathID": "partition-id:reference-data--VerticalMeasurementPath:ELEV:",
      "VerticalMeasurementSourceID": "partition-id:reference-data--VerticalMeasurementSource:LOG:",
      "VerticalMeasurementUnitOfMeasureID": "partition-id:reference-data--UnitOfMeasure:m:",
      "VerticalCRSID": "partition-id:reference-data--CoordinateReferenceSystem:VerticalCRS::EPSG::5709:",
      "VerticalMeasurementDescription": "Example for an absolute reference at Normaal Amsterdams Peil, EPSG 5709."
    },
    "ResourceSecurityClassification": "partition-id:reference-data--ResourceSecurityClassification:RESTRICTED:",
    "TopMeasuredDepth": 2182.0,
    "BottomMeasuredDepth": 2481.0088,
    "FrameIdentifier": "0",
    "ReferenceCurveID": "ElapsedTime",
    "SamplingInterval": 10.0,
    "SamplingStart": 0.0,
    "SamplingStop": 1200210016,
    "SamplingDomainTypeID": "partition-id:reference-data--WellLogSamplingDomainType:TimePast-1970-01-01:",
    "CompanyID": "partition-id:master-data--Organisation:SomeUniqueOrganisationID:",
    "CandidateReferenceCurveIDs": [
      "MeasuredDepth",
      "ElapsedLoggingTime",
      "TravelTime"
    ],
    "ZeroTime": "2020-02-13T09:13:15.55Z",
    "IsRegular": true,
    "Curves": [
      {
        "CurveID": "MD",
        "Mnemonic": "MD",
        "CurveUnit": "partition-id:reference-data--UnitOfMeasure:m:",
        "LogCurveTypeID": "partition-id:reference-data--LogCurveType:Schlumberger:MD:",
        "LogCurveFamilyID": "namespace:reference-data--LogCurveFamily:Measured%20Depth:"
      },
      {
        "CurveID": "GR",
        "Mnemonic": "GR",
        "CurveUnit": "partition-id:reference-data--UnitOfMeasure:GAPI:",
        "LogCurveTypeID": "partition-id:reference-data--LogCurveType:Schlumberger:GR:",
        "LogCurveFamilyID": "namespace:reference-data--LogCurveFamily:Gamma%20Ray:",
        "LogCurveMainFamilyID": "namespace:reference-data--LogCurveMainFamily:Gamma%20Ray:"
      },
      {
        "CurveID": "Sonic",
        "Mnemonic": "DT",
        "CurveUnit": "partition-id:reference-data--UnitOfMeasure:us%2Fft:",
        "LogCurveTypeID": "partition-id:reference-data--LogCurveType:Schlumberger:DT:",
        "LogCurveFamilyID": "namespace:reference-data--LogCurveFamily:Acoustic%20Slowness:",
        "LogCurveMainFamilyID": "namespace:reference-data--LogCurveMainFamily:Geophysics:"
      },
      {
        "CurveID": "Density",
        "Mnemonic": "RHOB",
        "CurveUnit": "partition-id:reference-data--UnitOfMeasure:g%2Fcm3:",
        "LogCurveTypeID": "partition-id:reference-data--LogCurveType:Schlumberger:RHOB:",
        "LogCurveFamilyID": "namespace:reference-data--LogCurveFamily:Bulk%20Density%20Correction:",
        "LogCurveMainFamilyID": "namespace:reference-data--LogCurveMainFamily:Density:",
        "TopDepth": 106527391.0,
        "BaseDepth": 1200180316.0
      },
      {
        "CurveID": "DensityCorrection",
        "Mnemonic": "DRHO",
        "CurveUnit": "partition-id:reference-data--UnitOfMeasure:g%2Fcm3:",
        "LogCurveTypeID": "partition-id:reference-data--LogCurveType:Schlumberger:DRHO:",
        "LogCurveFamilyID": "namespace:reference-data--LogCurveFamily:Bulk%20Density:",
        "LogCurveMainFamilyID": "namespace:reference-data--LogCurveMainFamily:Density:",
        "TopDepth": 1069385702.0,
        "BaseDepth": 1200170516.0
      },
      {
        "CurveID": "NeutronPorosity",
        "Mnemonic": "NPHI",
        "CurveUnit": "partition-id:reference-data--UnitOfMeasure:m3%2Fm3:",
        "LogCurveTypeID": "partition-id:reference-data--LogCurveType:Schlumberger:NPHI:",
        "LogCurveFamilyID": "namespace:reference-data--LogCurveFamily:Neutron%20Porosity:",
        "LogCurveMainFamilyID": "namespace:reference-data--LogCurveMainFamily:Porosity:",
        "TopDepth": 1065211244.0,
        "BaseDepth": 1200192283.0
      },
      {
        "CurveID": "ElapsedLoggingTime",
        "Mnemonic": "ETIM",
        "LogCurveTypeID": "partition-id:reference-data--LogCurveType:Schlumberger:ETIM:",
        "CurveUnit": "partition-id:reference-data--UnitOfMeasure:us:",
        "LogCurveFamilyID": "namespace:reference-data--LogCurveFamily:Time:"
      },
      {
        "CurveID": "TravelTime",
        "Mnemonic": "TIME",
        "LogCurveTypeID": "partition-id:reference-data--LogCurveType:Schlumberger:TIME:",
        "CurveUnit": "partition-id:reference-data--UnitOfMeasure:ms:",
        "LogCurveFamilyID": "namespace:reference-data--LogCurveFamily:Two-Way%20Time:"
      }
    ],
    "ExtensionProperties": {}
  }
}
```

</details>

<details>

<summary markdown="span">Seismic Time Indexed WellLog Example Record</summary>

<OsduImportJSON>[Seismic Time Indexed WellLog Example Record](WellLog.in-seismic-time.json)</OsduImportJSON>

```json
{
  "id": "partition-id:work-product-component--WellLog:c2c79f1c-90ca-5c92-b8df-04dbe438f414",
  "kind": "osdu:wks:work-product-component--WellLog:1.1.0",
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
        "TopMeasuredDepth",
        "BottomMeasuredDepth"
      ]
    },
    {
      "kind": "Unit",
      "name": "ms",
      "persistableReference": "{\"abcd\":{\"a\":0.0,\"b\":0.001,\"c\":1.0,\"d\":0.0},\"symbol\":\"ms\",\"baseMeasurement\":{\"ancestry\":\"T\",\"type\":\"UM\"},\"type\":\"UAD\"}",
      "unitOfMeasureID": "partition-id:reference-data--UnitOfMeasure:ms:",
      "propertyNames": [
        "SamplingInterval",
        "SamplingStart",
        "SamplingStop"
      ]
    }
  ],
  "data": {
    "WellLogTypeID": "partition-id:reference-data--LogType:Raw:",
    "WellboreID": "partition-id:master-data--Wellbore:1013:",
    "Name": "1013_akm11_1978_comp.las",
    "Description": "Inspired by https://gitlab.opengroup.org/osdu/r3-data-loading/-/blob/master/4-instances/TNO/work-products/well%20logs/load_log_1013_akm11_1978_comp_las.json",
    "ServiceCompanyID": "partition-id:master-data--Organisation:SomeUniqueOrganisationID:",
    "HoleTypeLogging": "OPENHOLE",
    "Datasets": [
      "partition-id:dataset--File.LAS2:1013_akm11_1978_comp.las:"
    ],
    "VerticalMeasurement": {
      "VerticalMeasurement": 11.5,
      "VerticalMeasurementTypeID": "partition-id:reference-data--VerticalMeasurementType:RT:",
      "VerticalMeasurementPathID": "partition-id:reference-data--VerticalMeasurementPath:ELEV:",
      "VerticalMeasurementUnitOfMeasureID": "partition-id:reference-data--UnitOfMeasure:m:",
      "VerticalCRSID": "partition-id:reference-data--CoordinateReferenceSystem:VerticalCRS::EPSG::5709:",
      "VerticalMeasurementSourceID": "partition-id:reference-data--VerticalMeasurementSource:LOG:",
      "VerticalMeasurementDescription": "Example for an absolute reference 11.5 m above Normaal Amsterdams Peil, EPSG 5709."
    },
    "SeismicReferenceElevation": {
      "VerticalMeasurement": 0.0,
      "VerticalMeasurementTypeID": "partition-id:reference-data--VerticalMeasurementType:SRD:",
      "VerticalMeasurementPathID": "partition-id:reference-data--VerticalMeasurementPath:ELEV:",
      "VerticalMeasurementSourceID": "partition-id:reference-data--VerticalMeasurementSource:LOG:",
      "VerticalMeasurementUnitOfMeasureID": "partition-id:reference-data--UnitOfMeasure:m:",
      "VerticalCRSID": "partition-id:reference-data--CoordinateReferenceSystem:VerticalCRS::EPSG::5709:",
      "VerticalMeasurementDescription": "Example for an absolute reference at Normaal Amsterdams Peil, EPSG 5709."
    },
    "ResourceSecurityClassification": "partition-id:reference-data--ResourceSecurityClassification:RESTRICTED:",
    "TopMeasuredDepth": 2182.0,
    "BottomMeasuredDepth": 2481.0088,
    "FrameIdentifier": "0",
    "ReferenceCurveID": "TravelTime",
    "SamplingInterval": 0.1,
    "SamplingStart": 2213.5,
    "SamplingStop": 2471.4,
    "SamplingDomainTypeID": "partition-id:reference-data--WellLogSamplingDomainType:SeismicTwoWayTravelTime:",
    "CompanyID": "partition-id:master-data--Organisation:SomeUniqueOrganisationID:",
    "CandidateReferenceCurveIDs": [
      "MeasuredDepth",
      "ElapsedLoggingTime",
      "TravelTime"
    ],
    "ZeroTime": "2020-02-13T09:13:15.55Z",
    "IsRegular": true,
    "Curves": [
      {
        "CurveID": "MeasuredDepth",
        "Mnemonic": "MD",
        "CurveUnit": "partition-id:reference-data--UnitOfMeasure:m:",
        "LogCurveTypeID": "partition-id:reference-data--LogCurveType:Schlumberger:MD:",
        "LogCurveFamilyID": "namespace:reference-data--LogCurveFamily:Measured%20Depth:"
      },
      {
        "CurveID": "GR",
        "Mnemonic": "GR",
        "CurveUnit": "partition-id:reference-data--UnitOfMeasure:GAPI:",
        "LogCurveTypeID": "partition-id:reference-data--LogCurveType:Schlumberger:GR:",
        "LogCurveFamilyID": "namespace:reference-data--LogCurveFamily:Gamma%20Ray:",
        "LogCurveMainFamilyID": "namespace:reference-data--LogCurveMainFamily:Gamma%20Ray:"
      },
      {
        "CurveID": "Sonic",
        "Mnemonic": "DT",
        "CurveUnit": "partition-id:reference-data--UnitOfMeasure:us%2Fft:",
        "LogCurveTypeID": "partition-id:reference-data--LogCurveType:Schlumberger:DT:",
        "LogCurveFamilyID": "namespace:reference-data--LogCurveFamily:Acoustic%20Slowness:",
        "LogCurveMainFamilyID": "namespace:reference-data--LogCurveMainFamily:Geophysics:"
      },
      {
        "CurveID": "Density",
        "Mnemonic": "RHOB",
        "CurveUnit": "partition-id:reference-data--UnitOfMeasure:g%2Fcm3:",
        "LogCurveTypeID": "partition-id:reference-data--LogCurveType:Schlumberger:RHOB:",
        "LogCurveFamilyID": "namespace:reference-data--LogCurveFamily:Bulk%20Density%20Correction:",
        "LogCurveMainFamilyID": "namespace:reference-data--LogCurveMainFamily:Density:",
        "TopDepth": 2298.0,
        "BaseDepth": 2411.0
      },
      {
        "CurveID": "DensityCorrection",
        "Mnemonic": "DRHO",
        "CurveUnit": "partition-id:reference-data--UnitOfMeasure:g%2Fcm3:",
        "LogCurveTypeID": "partition-id:reference-data--LogCurveType:Schlumberger:DRHO:",
        "LogCurveFamilyID": "namespace:reference-data--LogCurveFamily:Bulk%20Density:",
        "LogCurveMainFamilyID": "namespace:reference-data--LogCurveMainFamily:Density:",
        "TopDepth": 2301.0,
        "BaseDepth": 2398.0
      },
      {
        "CurveID": "NeutronPorosity",
        "Mnemonic": "NPHI",
        "CurveUnit": "partition-id:reference-data--UnitOfMeasure:m3%2Fm3:",
        "LogCurveTypeID": "partition-id:reference-data--LogCurveType:Schlumberger:NPHI:",
        "LogCurveFamilyID": "namespace:reference-data--LogCurveFamily:Neutron%20Porosity:",
        "LogCurveMainFamilyID": "namespace:reference-data--LogCurveMainFamily:Porosity:",
        "TopDepth": 2280.0,
        "BaseDepth": 2417.0
      },
      {
        "CurveID": "ElapsedLoggingTime",
        "Mnemonic": "ETIM",
        "LogCurveTypeID": "partition-id:reference-data--LogCurveType:Schlumberger:ETIM:",
        "CurveUnit": "partition-id:reference-data--UnitOfMeasure:us:",
        "LogCurveFamilyID": "namespace:reference-data--LogCurveFamily:Time:"
      },
      {
        "CurveID": "TravelTime",
        "Mnemonic": "TIME",
        "LogCurveTypeID": "partition-id:reference-data--LogCurveType:Schlumberger:TIME:",
        "CurveUnit": "partition-id:reference-data--UnitOfMeasure:ms:",
        "LogCurveFamilyID": "namespace:reference-data--LogCurveFamily:Two-Way%20Time:"
      }
    ],
    "ExtensionProperties": {}
  }
}
```

</details>

# Deprecations

1. `data.VerticalMeasurementID` duplicate of data.VerticalMeasurement.VerticalReferenceID
1. `data.Curves[].DepthCoding` - moved out of Curves into boolean `data.IsRegular`
