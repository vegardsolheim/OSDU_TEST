[[_TOC_]]

# Usage of `work-product-component--WellLog:1.2.0`

The dataset examples (no_15!9-f-11_b_LWD85section_LAS2 and no_15!9-f-11_b_LWD85section_LAS3 LAS files) used in this
documentation are based on the [Volve field data village](https://data.equinor.com/) (courtesy of Equinor) to
demonstrate the new capabilities in
[`work-product-component--WellLog:1.2.0`](../../../E-R/work-product-component/WellLog.1.2.0.md).

There could be different types of Sampling / Interpolation Method in a WellLog dataset, such as from the Well **
NO_15/9-19_BT2**:

- **Continuous Sets (Logs)** (blue-colored callout in picture), e.g. Gamma Ray, Resistivity, Total Porosity.
- **Point Sets** (teal-colored callout in picture), e.g. Core Grain Density, Core Permeability, Core Porosity, Formation
  Pressure, Formation Pressure Mobility.
- **Interval Sets** (red-colored callout in picture), e.g. Core Section Intervals, Zonation.

![Well NO_15/9-19_BT2](Illustrations/Well_NO_15_9-19_BT2.png)

**TODO Thomas will add links - Note: Advanced representations are also available
in [WellboreMarkerSet](../Reservoir%20Data/Stratigraphy/README.md#wellboremarkerset)
and [WellboreIntervalSet](../Reservoir%20Data/Stratigraphy/README.md##wellboreintervalset) entity types' examples
documentation.**

For simplification purpose, we use the Continuous Logs type of Sampling / Interpolation Method, which are exemplified
in ~Curves **ABDC10M**, **ABDC11M**, and **ABDC12M** from the Well **NO_15/9-F-11_B** in the Volve field LAS dataset
examples in this documentation.

![Well NO_15/9-F-11_B](Illustrations/Well_NO_15_9-F-11_B.png)

# Changes compared to `work-product-component--WellLog:1.1.0`

The purpose of the new changes were

## 1. CurveSampleTypes

This is necessary for application development to be able to clearly distinguish if the measurement is text string or
integer number for example. As mentioned
in [LAS 3.0 File Structure Specifications, p. 23](https://www.cwls.org/wp-content/uploads/2014/09/LAS_3_File_Structure.pdf)
, LAS version 3.0 then allows multiple format types.

![LAS 3.0 Data Formats](Illustrations/LAS30DataFormats.png)

The OSDU Wellbore DDMS supports the following values accordingly (OSDU Schema Definitions
Issue [# 302](https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/-/issues/302)).

- float
- int
- double
- string
- datetime
- boolean

In [no_15!9-f-11_b_LWD85section_LAS3 (**LAS 3.0**, truncated)](datasets/no_15!9-f-11_b_LWD85section_LAS3_truncated.las)
Volve field LAS dataset example, the below Curves are indicated as `float` (**F**
inside a matched set of {} braces).

![In LAS 3.0 Curves with Floating point](Illustrations/LAS30~CurveSectionFloat.png)

For `CurveID` = **ABDC10M**, **ABDC11M**, and **ABDC12M** with `float` data format indicator in the Volve field LAS 3.0
dataset example, please find below highlighting, for each Curve example, the corresponding JSON schema fragment
with `CurveSampleTypeID` = `float`.

<details>

<summary markdown="span"><code>CurveID</code> = ABDC10M with <code>CurveSampleTypeID</code> = <code>float</code> JSON Schema Fragment Example</summary>

<OsduImportJSON>[WellLog Volve LAS dataset JSON, Full](work-product-component/WellLog.Volve.LAS20.json#only.data.Curves[0].CurveSampleTypeID)</OsduImportJSON>

```json
{
  "data": {
    "Curves": {
      "CurveSampleTypeID": "partition-id:reference-data--CurveSampleType:float:"
    }
  }
}
```

</details>

<details>

<summary markdown="span"><code>CurveID</code> = ABDC11M with <code>CurveSampleTypeID</code> = <code>float</code> JSON Schema Fragment Example</summary>

<OsduImportJSON>[WellLog Volve LAS dataset JSON, Full](work-product-component/WellLog.Volve.LAS20.json#only.data.Curves[1].CurveSampleTypeID)</OsduImportJSON>

```json
{
  "data": {
    "Curves": {
      "CurveSampleTypeID": "partition-id:reference-data--CurveSampleType:float:"
    }
  }
}
```

</details>

<details>

<summary markdown="span"><code>CurveID</code> = ABDC12M with <code>CurveSampleTypeID</code> = <code>float</code> JSON Schema Fragment Example</summary>

<OsduImportJSON>[WellLog Volve LAS dataset JSON, Full](work-product-component/WellLog.Volve.LAS20.json#only.data.Curves[2].CurveSampleTypeID)</OsduImportJSON>

```json
{
  "data": {
    "Curves": {
      "CurveSampleTypeID": "partition-id:reference-data--CurveSampleType:float:"
    }
  }
}
```

</details>

Additional notes:

1. With respect to LAS 3.0's `Exponential` data format, the OSDU Wellbore DDMS LAS parser handles this and ends in
   a `float`.
2. As for LAS 3.0's `deg/min/sec` data format, assuming this is a coordinate representation, there are two options:

- The LAS parser understands the format and parses it as a decimal degree/grad `double` value, or
- The LAS parser does not understand it and takes it as `string`.

## 2. CurveDescription

The **~C** (**Curve** information) section of a LAS file would, as an absolute minimum, contain the following:

- Mnemonic
- Curve Unit
- Curve Description

A curve description is technically not a requirement, but generally as the curve mnemonic or the curve's "variable name"
sometimes is truncated into a non-unique or generic name. The additional curve description would often provide that
crucial information needed to resolve the curve or measurement linage.

- What is the origin of that measurement?
- What sort of calibration, transformation, corrections, processing assumptions, filtering, rescaling etc. has been
  applied?

From a raw file, CurveDescription would hence as default be the curve's long name, describing the internal factors
related to the signal and data processing flow.

Mnemonic, Curve Unit and Curve Description as seen in LAS dataset files:

- In [no_15!9-f-11_b_LWD85section_LAS2 (**LAS
  2.0**, truncated)](datasets/no_15!9-f-11_b_LWD85section_LAS2_truncated.las) dataset example

![In LAS 2.0](Illustrations/LAS20~CurveSection.png)

- In [no_15!9-f-11_b_LWD85section_LAS3 (**LAS
  3.0**, truncated)](datasets/no_15!9-f-11_b_LWD85section_LAS3_truncated.las) dataset example

![In LAS 3.0](Illustrations/LAS30~CurveSection.png)

For `CurveID` = **ABDC10M**, **ABDC11M**, and **ABDC12M** in the Volve field LAS 3.0 dataset example, please find below
highlighting, for each Curve example, the corresponding JSON schema fragment with `CurveDescription` and `CurveUnit`
information as well.

<details>

<summary markdown="span"><code>CurveID</code> = ABDC10M with <code>CurveDescription</code> and <code>CurveUnit</code> JSON Schema Fragment Example</summary>

<OsduImportJSON>[WellLog Volve LAS dataset JSON, Full](work-product-component/WellLog.Volve.LAS20.json#only.data.Curves[0])</OsduImportJSON>

```json
{
  "data": {
    "Curves": [
      {
        "CurveID": "ABDC10M",
        "NullValue": true,
        "Interpolate": true,
        "TopDepth": 3227.8,
        "BaseDepth": 4747.5,
        "DepthUnit": "partition-id:reference-data--UnitOfMeasure:m:",
        "CurveUnit": "partition-id:reference-data--UnitOfMeasure:g%2Fcm3:",
        "Mnemonic": "ABDC10M",
        "LogCurveTypeID": "partition-id:reference-data--LogCurveType:BakerHughesInteq:ABDC10M:",
        "LogCurveMainFamilyID": "partition-id:reference-data--LogCurveMainFamily:Density:",
        "LogCurveFamilyID": "partition-id:reference-data--LogCurveFamily:Bulk%20Density:",
        "NumberOfColumns": 1,
        "CurveSampleTypeID": "partition-id:reference-data--CurveSampleType:float:",
        "CurveDescription": "Azimuthal Bulk Density - Compensated - Sector 10"
      }
    ]
  }
}
```

</details>

<details>

<summary markdown="span"><code>CurveID</code> = ABDC11M with <code>CurveDescription</code> and <code>CurveUnit</code> JSON Schema Fragment Example</summary>

<OsduImportJSON>[WellLog Volve LAS dataset JSON, Full](work-product-component/WellLog.Volve.LAS20.json#only.data.Curves[1])</OsduImportJSON>

```json
{
  "data": {
    "Curves": [
      {
        "CurveID": "ABDC11M",
        "NullValue": true,
        "Interpolate": true,
        "TopDepth": 3227.8,
        "BaseDepth": 4747.5,
        "DepthUnit": "partition-id:reference-data--UnitOfMeasure:m:",
        "CurveUnit": "partition-id:reference-data--UnitOfMeasure:g%2Fcm3:",
        "Mnemonic": "ABDC11M",
        "LogCurveTypeID": "partition-id:reference-data--LogCurveType:BakerHughesInteq:ABDC11M:",
        "LogCurveMainFamilyID": "partition-id:reference-data--LogCurveMainFamily:Density:",
        "LogCurveFamilyID": "partition-id:reference-data--LogCurveFamily:Bulk%20Density:",
        "NumberOfColumns": 1,
        "CurveSampleTypeID": "partition-id:reference-data--CurveSampleType:float:",
        "CurveDescription": "Azimuthal Bulk Density - Compensated - Sector 11"
      }
    ]
  }
}
```

</details>

<details>

<summary markdown="span"><code>CurveID</code> = ABDC12M with <code>CurveDescription</code> and <code>CurveUnit</code> JSON Schema Fragment Example</summary>

<OsduImportJSON>[WellLog Volve LAS dataset JSON, Full](work-product-component/WellLog.Volve.LAS20.json#only.data.Curves[2])</OsduImportJSON>

```json
{
  "data": {
    "Curves": [
      {
        "CurveID": "ABDC12M",
        "NullValue": true,
        "Interpolate": true,
        "TopDepth": 3227.8,
        "BaseDepth": 4747.5,
        "DepthUnit": "partition-id:reference-data--UnitOfMeasure:m:",
        "CurveUnit": "partition-id:reference-data--UnitOfMeasure:g%2Fcm3:",
        "Mnemonic": "ABDC12M",
        "LogCurveTypeID": "partition-id:reference-data--LogCurveType:BakerHughesInteq:ABDC12M:",
        "LogCurveMainFamilyID": "partition-id:reference-data--LogCurveMainFamily:Density:",
        "LogCurveFamilyID": "partition-id:reference-data--LogCurveFamily:Bulk%20Density:",
        "NumberOfColumns": 192,
        "CurveSampleTypeID": "partition-id:reference-data--CurveSampleType:float:",
        "CurveDescription": "Azimuthal Bulk Density - Compensated - Sector 12"
      }
    ]
  }
}
```

</details>

## 3. LogRemark

Log remarks are also sometimes provided in the raw formats, typically as free text in the **~O** (**Other** Information)
section of a LAS file. Log remarks are however not required in a log format file.

- In LAS 2.0

![In LAS 2.0 Log Remark](Illustrations/LAS20~OtherInformationSection.png)

LogRemarks are commonly used to describe the external factors affecting the response, resolution, quality, accuracy and
precision of one or several log curves or measurements, typically over a specified well interval.

Below is JSON schema fragment example having `LogRemark` in the Volve field LAS 2.0 dataset example.

<details>

<summary markdown="span"><code>LogRemark</code> in JSON Schema Fragment Example</summary>

<OsduImportJSON>[WellLog Volve LAS dataset JSON, Full](work-product-component/WellLog.Volve.LAS20.json#only.data.LogRemark)</OsduImportJSON>

```json
{
  "data": {
    "LogRemark": "Set comment test. Poor data quality expected from depth interval xxx0 to xxx6 mMD, as indicated by large caliper overgauge."
  }
}
```

</details>

Both CurveDescription and LogRemark are hence needed, but the terms should not be mixed up.

