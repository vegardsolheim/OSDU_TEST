[[_TOC_]]

# Usage of `work-product-component--WellLog:1.2.0`

The example datasets are based on
the [Volve field data village](https://www.equinor.com/en/what-we-do/digitalisation-in-our-dna/volve-field-data-village-download.html) **
is this the correct URL reference to use? ** (courtesy of Equinor) to demonstrate the new capabilities in WellLog:1.2.0.

# Changes compared to `work-product-component--WellLog:1.1.0`

The purpose of the changes were

## 1. CurveSampleTypes

This is necessary for application development to be able to clearly distinguish if the measurement is text string or
integer number for example. As mentioned in [LAS 3.0 File Structure Specifications - p. 23](https://www.cwls.org/wp-content/uploads/2014/09/LAS_3_File_Structure.pdf)
, LAS version 3.0 then allows multiple format types. The OSDU Wellbore DDMS supports these values accordingly (OSDU
Schema Definitions
Issue [# 302](https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/-/issues/302)).

![LAS 3.0 Data Formats](Illustrations/LAS30DataFormats.png)

## 2. Curve Description

The ~C (Curve information) section of a LAS file would, as an absolute minimum, contain the following:

- Mnemonic
- CurveUnit
- CurveDescription

A curve description is technically not a requirement, but generally as the curve mnemonic or the curve's "variable name"
sometimes is truncated into a non-unique or generic name. The additional curve description would often provide that
crucial information needed to resolve the curve or measurement linage.

- What is the origin of that measurement?
- What sort of calibration, transformation, corrections, processing assumptions, filtering, rescaling etc. has been
  applied?

From a raw file, CurveDescription would hence as default be the curve's long name, describing the internal factors
related to the signal and data processing flow.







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

<OsduImportJSON>[`FrameIdentifier` string property](WellLog.in-depth.json#only.data.FrameIdentifier)</OsduImportJSON>

```json
{
  "data": {
    "FrameIdentifier": "0"
  }
}
```

</details>

## 2. ReferenceCurveID

**New:** Introduce a `ReferenceCurveID`, identifying the CurveID, which represents the 'index'. This is typically the MD
curve.

<details>

<summary markdown="span">Example <code>"ReferenceCurveID": "DEPT"</code> depth indexed log</summary>

<OsduImportJSON>[`"ReferenceCurveID": "DEPT"` depth indexed log](WellLog.in-depth.json#only.data.ReferenceCurveID)</OsduImportJSON>

```json
{
  "data": {
    "ReferenceCurveID": "MeasuredDepth"
  }
}
```

</details>       

<details>

<summary markdown="span">Example <code>"ReferenceCurveID": "ETIM"</code> elapsed time indexed log</summary>

<OsduImportJSON>[`"ReferenceCurveID": "ETIM"` elapsed time indexed log](WellLog.in-elapsed-time.json#only.data.ReferenceCurveID)</OsduImportJSON>

```json
{
  "data": {
    "ReferenceCurveID": "ElapsedTime"
  }
}
```

</details>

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

## 3. Indexing Domains other than Depth

Support multiple indexing domains. This is achieved by the **new**
`SamplingDomainTypeID` property, which refers to
[WellLogSamplingDomainType](../../../E-R/reference-data/WellLogSamplingDomainType.1.0.0.md)

<details>

<summary markdown="span">Example <code>"SamplingDomainTypeID"</code> depth indexed log</summary>

<OsduImportJSON>[`"SamplingDomainTypeID"` depth indexed log](WellLog.in-depth.json#only.data.SamplingDomainTypeID)</OsduImportJSON>

```json
{
  "data": {
    "SamplingDomainTypeID": "partition-id:reference-data--WellLogSamplingDomainType:Depth:"
  }
}
```

</details>       

<details>

<summary markdown="span">Example <code>"SamplingDomainTypeID"</code> elapsed time indexed log</summary>

<OsduImportJSON>[`"SamplingDomainTypeID"` elapsed time indexed log](WellLog.in-elapsed-time.json#only.data.SamplingDomainTypeID)</OsduImportJSON>

```json
{
  "data": {
    "SamplingDomainTypeID": "partition-id:reference-data--WellLogSamplingDomainType:TimePast-1970-01-01:"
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

## 4. Sampling

Replace the depth coding by the new flag `IsRegular`.

Given a strict, regular sampling, the following properties have been added:

* **new** `SamplingInterval` (only populated for regular sampling `"IsRegular": true`)</br>
* **new** `SamplingStart`</br>
* **new** `SamplingStop`</br>

The unit context is associated via the meta[] elements, which refer to the property names.

<details>

<summary markdown="span">Example depth indexed log sampling</summary>

<OsduImportJSON>[Example depth indexed log sampling, full record](WellLog.in-depth.json#only.data.SamplingInterval|SamplingStart|SamplingStop)</OsduImportJSON>

```json
{
  "data": {
    "SamplingInterval": 0.0254,
    "SamplingStart": 2182.0,
    "SamplingStop": 2481.0088
  }
}
```

</details>

<details>

<summary markdown="span">Example depth indexed log sampling, unit context</summary>

<OsduImportJSON>[Example depth indexed log sampling, unit context, full record](WellLog.in-depth.json#only.meta[0])</OsduImportJSON>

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

<details>

<summary markdown="span">Example elapsed time indexed log sampling</summary>

<OsduImportJSON>[Example elapsed time indexed log sampling, full record](WellLog.in-elapsed-time.json#only.data.SamplingInterval|SamplingStart|SamplingStop)</OsduImportJSON>

```json
{
  "data": {
    "SamplingInterval": 10.0,
    "SamplingStart": 0.0,
    "SamplingStop": 1200210016
  }
}
```

</details>

<details>

<summary markdown="span">Example elapsed time indexed log sampling, unit context</summary>

<OsduImportJSON>[Example elapsed time indexed log sampling, unit context, full record](WellLog.in-elapsed-time.json#only.meta[1])</OsduImportJSON>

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

<details>

<summary markdown="span">Example seismic time indexed log sampling</summary>

<OsduImportJSON>[Example seismic time indexed log sampling, full record](WellLog.in-seismic-time.json#only.data.SamplingInterval|SamplingStart|SamplingStop)</OsduImportJSON>

```json
{
  "data": {
    "SamplingInterval": 0.1,
    "SamplingStart": 2213.5,
    "SamplingStop": 2471.4
  }
}
```

</details>

<details>

<summary markdown="span">Example seismic time indexed log sampling, unit context</summary>

<OsduImportJSON>[Example seismic time indexed log sampling, unit context, full record](WellLog.in-seismic-time.json#only.meta[1])</OsduImportJSON>

```json
{
  "meta": [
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
  ]
}
```

</details>

## 5. Alternative Index Curves

Indicate multiple index candidates via the new `CandidateReferenceCurveIDs` string array, which lists the `CurveID`s,
which can act as alternative reference or index curves. The hypothetical example below lists all candidates. In simple,
single reference or index curve cases the array can be omitted.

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

## 6. Index Reference Points

Special, extra reference points for index values are clarified.

### 6.1. Vertical References

Vertical references for depth measurements are continued to be defined via the `VerticalMeasurement` referring to
[AbstractFacilityVerticalMeasurement](../../../E-R/abstract/AbstractFacilityVerticalMeasurement.1.0.0.md)
(unchanged). The example below uses an absolute reference from NAP (_VerticalCRS::EPSG::5709_) as used in the TNO
dataset.

<details>

<summary markdown="span">Vertical Reference Example</summary>

<OsduImportJSON>[Vertical Reference Example, full record](WellLog.in-depth.json#only.data.VerticalMeasurement.VerticalCRSID)</OsduImportJSON>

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

For elapsed times with offset **new** property `ZeroTime`: Example elapsed time indexed log. The value is given as date
time string.

<details>

<summary markdown="span">Elapsed, relative time reference example</summary>

<OsduImportJSON>[Elapsed, relative time reference example, full record](WellLog.in-elapsed-time.json#only.data.ZeroTime)</OsduImportJSON>

```json
{
  "data": {
    "ZeroTime": "2020-02-13T09:13:15.55Z"
  }
}
```

</details>

### 6.2 Time References

For elapsed times with absolute reference, the `ZeroTime` is omitted. The absolute reference is implied by
the `WellLogSamplingDomainType`, e.g.
`"SamplingDomainTypeID": "...WellLogSamplingDomainType:TimePast-1970-01-01:"`. The unit context is provided in both
cases via `meta[]`:

<details>

<summary markdown="span">Relative or absolute time reference, unit context</summary>

<OsduImportJSON>[Relative time reference, unit context, full record](WellLog.in-elapsed-time.json#only.meta[1])</OsduImportJSON>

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

### 6.3. Seismic Travel Time References

Seismic travel-times require a separated reference where the travel time is zero. The
**new** `SeismicReferenceDatum` takes this responsibility, represented by
[AbstractFacilityVerticalMeasurement](../../../E-R/abstract/AbstractFacilityVerticalMeasurement.1.0.0.md). See
the [example SRD](WellLog.in-seismic-time.json#L74), which places SRD at NAP (_VerticalCRS::EPSG::5709_).

<details>

<summary markdown="span">Seismic Reference Datum example</summary>

<OsduImportJSON>[Seismic Reference Datum example, full record](WellLog.in-seismic-time.json#only.data.SeismicReferenceElevation)</OsduImportJSON>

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

## 7. Multichannel Curves

Support multichannel curves like images or value series. The **new**
Curve property `NumberOfColumns` can carry e.g. the number of columns in an FMI image. See `NumberOfColumns` in context
of the auto-generated example record:

<details>

<summary markdown="span">NumberOfColumns example</summary>

<OsduImportJSON>[NumberOfColumns example, auto-generated example record](../../../Examples/work-product-component/WellLog.1.1.0.json#only.data.Curves[0].NumberOfColumns)</OsduImportJSON>

```json
{
  "data": {
    "Curves": {
      "NumberOfColumns": 192
    }
  }
}
```

</details>   

## 8. CompanyID

**New** decoration `CompanyID` to allow recording other relationships that those of the `ServiceCompanyID`.

<details>

<summary markdown="span">Company reference example</summary>

<OsduImportJSON>[Company reference example, full record](WellLog.in-depth.json#only.data.CompanyID|ServiceCompanyID)</OsduImportJSON>

```json
{
  "data": {
    "CompanyID": "partition-id:master-data--Organisation:SomeUniqueOrganisationID:",
    "ServiceCompanyID": "partition-id:master-data--Organisation:SomeUniqueOrganisationID:"
  }
}
```

</details>   

# Deprecations

1. `data.VerticalMeasurementID` duplicate of data.VerticalMeasurement.VerticalReferenceID
1. `data.Curves[].DepthCoding` - moved out of Curves into boolean `data.IsRegular`
