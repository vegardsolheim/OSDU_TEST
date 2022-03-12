<a name="TOC"></a> Previous Chapter: [3 Vertical Measurements](03-VerticalMeasurements.md)

[[_TOC_]]

# 4 Frame of Reference

The general term Frame of Reference (FoR) includes definitions of:

- Units of Measure
- Coordinate Reference System (CRS)
- Date and time zones, DateTime formatting
- Azimuth reference

With the exception of `Dates` and `DateTimes`, all FoR definitions provide context for numeric properties or arrays of
numbers. The standard JSON Schema has no means to carry the additional FoR context. For `DateTime` properties there is
rudimentary support; however, only stating that the property carries a `DateTime` string;

<details>
<summary markdown="span">the exact format and that the time zone is left open:</summary>

```
  "CreationDateTime": {
    "type": "string",
    "format": "date-time",
    "description": "Creation DateTime"
  }
```  

</details>

## 4.1 Challenge

One of the principles of the OSDU Data Platform is to keep data unconverted in its original FoR context. This enables
the original data to be reprocessed in case of incorrectly specified FoR parameters, avoiding re-ingestion.

### 4.1.1 Normalization

Normalization is the process of converting data values into a standardized form (common units, single coordinate
reference system, consistent format, and so on). Since the OSDU Data Platform holds data in its original, un-normalized
state, it must be possible to normalize data records automatically when requested by consumers. One of the primary
consumers of normalization is the indexer for search, which requires comparable numerical values for all FoR sensitive
data. Other consumers require similar transformations into an application FoR context.

> **Note**<br>
> The normalization is performed by the Storage Service's
> [_"Fetch Records"_](https://community.opengroup.org/osdu/platform/system/storage/-/blob/master/docs/tutorial/StorageService.md#fetch-records)
> API. The normalization is currently **_only_** processing the frame of reference information in the `meta[]` property.
> Traditionally, relationships to reference-data--UnitOfMeasure were embedded in the record. These definitions are
> **_not_** processed.

The frame of reference definition via `meta[]` supports an inhomogeneous context with different units associated to
different properties and in the example below, where `SamplingInterval`, `StartTime` and `EndTime`, and `TraceLength`
are represented in three different units, `us`, `ms` and `s`.

<details>
<summary markdown="span">Example <code>meta[]</code> section in a <code>SeismicTraceData</code> record with different units associated to individual properties.</summary>

<OsduImportJSON>[Complete, though abridged `SeismicTraceData` record](../../Examples/WorkedExamples/SeismicLoadingManifests/Examples/Records/seismic/seismic-wpc-inhomogeneous-for.json#only.meta)</OsduImportJSON>

```json
{
  "meta": [
    {
      "kind": "Unit",
      "name": "us",
      "persistableReference": "{\"abcd\":{\"a\":0.0,\"b\":1e-06,\"c\":1.0,\"d\":0.0},\"symbol\":\"us\",\"baseMeasurement\":{\"ancestry\":\"T\",\"type\":\"UM\"},\"type\":\"UAD\"}",
      "unitOfMeasureID": "partition-id:reference-data--UnitOfMeasure:us:",
      "propertyNames": [
        "SampleInterval"
      ]
    },
    {
      "kind": "Unit",
      "name": "ms",
      "persistableReference": "{\"abcd\":{\"a\":0.0,\"b\":0.001,\"c\":1.0,\"d\":0.0},\"symbol\":\"ms\",\"baseMeasurement\":{\"ancestry\":\"T\",\"type\":\"UM\"},\"type\":\"UAD\"}",
      "unitOfMeasureID": "partition-id:reference-data--UnitOfMeasure:ms:",
      "propertyNames": [
        "StartTime",
        "EndTime"
      ]
    },
    {
      "kind": "Unit",
      "name": "s",
      "persistableReference": "{\"abcd\":{\"a\":0.0,\"b\":1.0,\"c\":1.0,\"d\":0.0},\"symbol\":\"s\",\"baseMeasurement\":{\"ancestry\":\"T\",\"type\":\"UM\"},\"type\":\"UAD\"}",
      "unitOfMeasureID": "partition-id:reference-data--UnitOfMeasure:s:",
      "propertyNames": [
        "TraceLength"
      ]
    }
  ]
}
```

</details>

> **Recommendation 1**<br>
> This demonstrates the power of the `meta[]` section. For the benefit of the consumers, it is, however, strongly
> recommended reducing the complexity by using the _same_ units for the _same_ measurements in one and the _same_
> record.

> **Recommendation 2**<br>
> If an inhomogeneous frame of reference is required, then omit the explicit `UnitOfMeasure` relationships in the
> record - in the example the `TraceDomainUOM` is not present. This avoids confusion.

### 4.1.2 Data Consistency and Validation

Data quality management and validation require additional indicators to constrain a specific FoR context for a property.
Certain depth properties, for example, must be associated with a length unit; should the record instance come with a
unit belonging to a dimension other than length, the record property can be flagged as inconsistent.

## 4.2 OSDU Conventions

The OSDU Data Platform introduces JSON Schema extension tags to fill in the required details. Following the JSON Schema
recommendation the tags are prefixed by “x-”, followed by the extension authority; for example, for FoR the tag is
called `x-osdu-frame-of-reference`. All OSDU extension tags are declared and described in the `OsduJsonExtensions`
reference value type.

The following section explains how the FoR is manifested in the JSON Schema data definition. The section after that
provides examples of how the schema is used with excerpts from sample record JSON documents.

### 4.2.1 FoR in the Schema

The `x-osdu-frame-of-reference` tags are added to the property definitions. The tag values describe the meta-context;
i.e., to which context the property is sensitive. The following contexts are described:

- [4.2.1.1 Unit of Measure Schema](#4211-unit-of-measure-schema)
- [4.2.1.2 Coordinate Reference System (CRS) Schema](#4212-coordinate-reference-system-crs-schema)
- [4.2.1.3 DateTime Schema](#4213-datetime-schema)
- [4.2.1.4 Azimuth Reference Schema](#4214-azimuth-reference-schema)

#### 4.2.1.1 Unit of Measure Schema

Properties sensitive to a unit of measure context are marked with "`x-osdu-frame-of-reference`": "`UOM`". This indicates
the sensitivity to the normalizer. A given data record will contain a unit of measure reference to this property name
providing the detailed context. The schema can further constrain the context by adding a `UnitQuantity`;

<details>

<summary markdown="span">In WellboreTrajectory.8816.completed schema fragment for example:</summary>

<OsduImportJSON>[WellboreTrajectory.8816.completed, Full record](../../Examples/WorkedExamples/WellboreTrajectory.1.1.0/work-product-component/WellboreTrajectory.8816.completed.json#only.data.VerticalMeasurement)</OsduImportJSON>

```json
{
  "data": {
    "VerticalMeasurement": {
      "VerticalMeasurement": 42.51,
      "VerticalMeasurementTypeID": "partition_id:reference-data--VerticalMeasurementType:RT:",
      "VerticalMeasurementPathID": "partition_id:reference-data--VerticalMeasurementPath:ELEV:",
      "VerticalMeasurementUnitOfMeasureID": "partition_id:reference-data--UnitOfMeasure:m:",
      "VerticalCRSID": "partition_id:reference-data--CoordinateReferenceSystem:VerticalCRS::EPSG::5714:"
    }
  }
}
```

</details>

**Special Case**: Arrays of structures may contain explicit references in the array data structures. The unit of measure
context may be shared across multiple properties, which may vary across array elements.

<details>

<summary markdown="span">This schema fragment example from WellLog shows how the numerical property value is paired with the context providing property:</summary>

<OsduImportJSON>[WellLog:1.1.0, Full record](../../Examples/WorkedExamples/WellLog.1.1.0/work-product-component/WellLog.in-depth.json#only.data.Curves[3])</OsduImportJSON>

```json
{
  "data": {
    "Curves": [
      {
        "CurveID": "Density",
        "Mnemonic": "RHOB",
        "CurveUnit": "partition-id:reference-data--UnitOfMeasure:g%2Fcm3:",
        "LogCurveTypeID": "partition-id:reference-data--LogCurveType:Schlumberger:RHOB:",
        "LogCurveFamilyID": "namespace:reference-data--LogCurveFamily:Bulk%20Density%20Correction:",
        "LogCurveMainFamilyID": "namespace:reference-data--LogCurveMainFamily:Density:",
        "TopDepth": 2282.0,
        "BaseDepth": 2460.0
      }
    ]
  }
}
```

</details>

The value "`UOM_via_property:DepthUnit`" refers to a sibling property "`DepthUnit`" to "`TopDepth`" and "`BaseDepth`",
which contains the unit of measure information.

#### 4.2.1.2 Coordinate Reference System (CRS) Schema

Coordinates typically consist of two or three numbers which need to be grouped. The Unit of Measure context is given by
the CRS itself and is not required. A data record may contain more than a single coordinate tuple, which require
separate CRS contexts. The schema marks properties to be CRS context-sensitive by "`x-osdu-frame-of-reference`": "`CRS`"
. Individual coordinates; i.e., unstructured properties, are then marked by their axis. The order does not follow the
CRS axis order but follows the rule X = Easting/Westing/Longitude, Y = Northing/Southing/Latitude, Z-Depth (downwards
increasing), and Z-Height (upwards increasing). A counter allows the grouping of multiple tuples.

<details>
<summary markdown="span">An example set is presented below:</summary>

```json
{
  "X": {
    "description": "Easting coordinate.",
    "type": "number",
    "x-osdu-frame-of-reference": "CRS:0:X"
  },
  "Y": {
    "description": "Northing coordinate.",
    "type": "number",
    "x-osdu-frame-of-reference": "CRS:0:Y"
  },
  "Longitude": {
    "description": "Longitude coordinate.",
    "type": "number",
    "x-osdu-frame-of-reference": "CRS:1:X"
  },
  "Latitude": {
    "description": "Latitude coordinate.",
    "type": "number",
    "x-osdu-frame-of-reference": "CRS:1:Y"
  },
  "Height": {
    "description": "Elevation above MSL.",
    "type": "number",
    "x-osdu-frame-of-reference": "CRS:1:Z-Height"
  }
}

```

</details>

The properties X and Y are grouped by "`x-osdu-frame-of-reference`": "`CRS:0`" into a 2D coordinate tuple. The
properties Longitude, Latitude, and Height are grouped by "`x-osdu-frame-of-reference`": "`CRS:1`" into a 3D coordinate
tuple. The sequence is controlled by the :X, :Y, and :Z-Height.

A given data record will contain a CRS reference to these property names providing the detailed context; see FoR in the
Storage Record below:

**Special Case**: The canonical OSDU schemas generally avoid individual coordinate values. The `AbstractSpatialLocation`
, for example, refers to GeoJSON (`AbstractFeatureCollection`) for the World Geodetic System (WGS) 84[^1] object
geometries and a self-contained `AbstractAnyCrsFeatureCollection`. GeoJSON does not require an explicit CRS context
since GeoJSON is referring to WGS 84 by definition. `AbstractAnyCrsFeatureCollection` carries the CRS definition inside
the structure, which is also directly consumed by the OSDU geodetic engine implementation (CRS converter helper service)
.

#### 4.2.1.3 DateTime Schema

As mentioned earlier, JSON Schema only marks properties as date-time by format. Dates and times are marked in the schema
as "`x-osdu-frame-of-reference`": "`DateTime`";

<details>

<summary markdown="span">In WellboreMarkerOffshoreStandaloneVR schema fragment for example:</summary>

<OsduImportJSON>[WellboreMarkerOffshoreStandaloneVR, Full record](../../Examples/WorkedExamples/VerticalReferenceUsage/Records/WellboreMarkerOffshoreStandaloneVR.json#only.data.Markers)</OsduImportJSON>

```json
{
  "data": {
    "Markers": [
      {
        "MarkerName": "MarkerName",
        "MarkerMeasuredDepth": 1237.1,
        "MarkerDate": "2020-02-13T09:13:15.55Z",
        "MarkerObservationNumber": 1,
        "MarkerTypeID": "partition-id:reference-data--MarkerType:LITHOSTRATIGRAPHY:",
        "FeatureTypeID": "partition-id:reference-data--FeatureType:Top:",
        "FeatureName": "FeatureName",
        "GeologicalAge": "Cretaceous"
      }
    ]
  }
}
```

</details>

The JSON Schema would allow further constraint of the format via the pattern keyword, but that would mean a global
decision and all records would have to follow the same format. Generally, the pattern is not used so as to leave the
actual description to the record.

#### 4.2.1.4 Azimuth Reference Schema

The Azimuth reference is listed here for completeness and future specification. The goal is to describe the Azimuth
context completely for magnetic North, map, or grid North *versus* true North/geographic North.

### 4.2.2 FoR in Records

The system property `meta[]` is part of every OSDU schema and contains the FoR contexts for the record. The schema is
defined in `AbstractMetaItem`. The array members describe one of the four FoR contexts. The discriminator type is
the `kind` property value.

Currently, the properties `kind`, `name`, and `persistableReference` are common for all. `persistableReference` strings
are serialized JSON structures; their schema is defined
in [`AbstractPersistableReference`](../../E-R/abstract/AbstractPersistableReference.1.0.0.md). The optional `name`
property is acting as a human-readable, natural key, and may help in checking and validating the records.
Specialized `meta` array items contain additional references to the OSDU reference value types, such as `UnitOfMeasure`
and `CoordinateReferenceSystem`. The following contexts are described:

- [4.2.2.1 Unit of Measure as meta Element](#4221-unit-of-measure-as-meta-element)
- [4.2.2.2 Coordinate Reference System (CRS) as meta Element](#4222-coordinate-reference-system-crs-as-meta-element)
- [4.2.2.3 DateTime as meta Element](#4223-datetime-as-meta-element)
- [4.2.2.4 Azimuth Reference as meta Element](#4224-azimuth-reference-as-meta-element)

#### 4.2.2.1 Unit of Measure as meta Element

The `meta` array item `kind` is Unit.

<details>

<summary markdown="span">A schema fragment example addressing the data property <code>ShotpointIncrementDistance</code> would look like:</summary>

<OsduImportJSON>[SeismicAcquisitionSurvey:1.0.0, Full record](../../Examples/master-data/SeismicAcquisitionSurvey.1.0.0.json#only.meta[0])</OsduImportJSON>

```json
{
  "meta": [
    {
      "kind": "Unit",
      "name": "m",
      "persistableReference": "{\"abcd\":{\"a\":0.0,\"b\":1.0,\"c\":1.0,\"d\":0.0},\"symbol\":\"m\",\"baseMeasurement\":{\"ancestry\":\"L\",\"type\":\"UM\"},\"type\":\"UAD\"}",
      "unitOfMeasureID": "namespace:reference-data--UnitOfMeasure:m:",
      "propertyNames": [
        "ProjectSpecifications[0].ProjectSpecificationQuantity",
        "ShotpointIncrementDistance",
        "SourceArraySeparationDistance",
        "CableLength",
        "CableSpacingDistance",
        "MinOffsetDistance",
        "MaxOffsetDistance"
      ]
    }
  ]
}
```

</details>

The `propertyNames` connect this definition to the property names, which are put into context by this element - in this
case `ShotpointIncrementDistance`. References to properties in nested data structures are represented in dot-notation,
skipping the default “data”;

<details>

<summary markdown="span">Nested <code>data.ReceiverConfigurations</code> in SeismicAcquisitionSurvey:1.1.0 schema fragment for example:</summary>

<OsduImportJSON>[SeismicAcquisitionSurvey:1.1.0, Full record](../../Examples/master-data/SeismicAcquisitionSurvey.1.1.0.json#only.data.ReceiverConfigurations[0].CableLength)</OsduImportJSON>

```json
{
  "data": {
    "ReceiverConfigurations": {
      "CableLength": 12345.6
    }
  }
}
```

</details>


<details>

<summary markdown="span">The <code>propertyNames</code> reference would then be:</summary>

<OsduImportJSON>[SeismicAcquisitionSurvey:1.1.0, Full record](../../Examples/master-data/SeismicAcquisitionSurvey.1.1.0.json#only.meta[0].propertyNames[7])</OsduImportJSON>

```json
{
  "meta": {
    "propertyNames": [
      "ReceiverConfigurations[].CableLength"
    ]
  }
}
```

</details>

The `persistableReference` carries self-contained conversion instructions; for example, for the normalizer or
applications, which want to present the data in their own context.

The `unitOfMeasureID` represents the relationship to the `UnitOfMeasure` catalog item. At the moment only
the `persistableReference` is actually used. This temporary condition may cause a little confusion with Unit of Measure
symbol names until the normalization code can be caught up to the reference data represented in `unitOfMeasureID`. For
now, the `persistableReference` is detached from the reference data, but the intent is that it can be inferred from the
reference data contained in `unitOfMeasureID`. Then there will not be any ambiguity between the symbol named
in `unitOfMeasureID` and the one named in `persistableReference`. Note that the name represented in `name` is immaterial
– it is simply a label.

#### 4.2.2.2 Coordinate Reference System (CRS) as meta Element

The `meta` array item `kind` is CRS.

<details>

<summary markdown="span">Manifest schema fragment example addressing the <code>propertyNames</code> <code>KickOffPosition.X</code> would look like this:</summary>

<OsduImportJSON>[Manifest, Full record](../../Examples/manifest/Manifest.1.0.0.json#only.ReferenceData[0].meta)</OsduImportJSON>

```json
{
  "ReferenceData": {
    "meta": [
      {
        "kind": "CRS",
        "name": "NAD27 * OGP-Usa Conus / North Dakota South [32021,15851]",
        "persistableReference": "{\"authCode\":{\"auth\":\"EPSG\",\"code\":\"32615\"},\"type\":\"LBC\",\"ver\":\"PE_10_3_1\",\"name\":\"WGS_1984_UTM_Zone_15N\",\"wkt\":\"PROJCS[\\\"WGS_1984_UTM_Zone_15N\\\",GEOGCS[\\\"GCS_WGS_1984\\\",DATUM[\\\"D_WGS_1984\\\",SPHEROID[\\\"WGS_1984\\\",6378137.0,298.257223563]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],PROJECTION[\\\"Transverse_Mercator\\\"],PARAMETER[\\\"False_Easting\\\",500000.0],PARAMETER[\\\"False_Northing\\\",0.0],PARAMETER[\\\"Central_Meridian\\\",-93.0],PARAMETER[\\\"Scale_Factor\\\",0.9996],PARAMETER[\\\"Latitude_Of_Origin\\\",0.0],UNIT[\\\"Meter\\\",1.0],AUTHORITY[\\\"EPSG\\\",32615]]\"}",
        "coordinateReferenceSystemID": "namespace:reference-data--CoordinateReferenceSystem:EPSG.32615:",
        "propertyNames": [
          "KickOffPosition.X",
          "KickOffPosition.Y"
        ]
      }
    ]
  }
}
```

</details>

`propertyNames` connects this definition to the property names, which are put into context by this element – in this
case `KickOffPosition.X` and `KickOffPosition.Y`. The `persistableReference` carries the self-contained,
machine-consumable CRS definitions. For example, this data can be used by the normalizer or applications, which want to
present the data in its own context.

The `coordinateReferenceSystemID` represents the relationship to the CRS catalog item. At the moment, only
the `persistableReference` is actually used.

#### 4.2.2.3 DateTime as meta Element

The `meta` array item `kind` is `DateTime`.

Records can declare values to be:

- `Date` (hours, minutes, seconds, and time zones do not matter; the internal `persistableReference` type code is DAT)
- `DateTime` (the time zone context is critical, resolution up to fractions of milliseconds; the
  internal `persistableReference` type code is DTM)

The `persistableReference` contains the format string for the date or `DateTime` – and a time zone encoding
for `DateTimes`. Time zones are encoded as follows:

- For data in UTC
- With UTC offset; this is “UTC” or the serialized Windows `TimeZoneInfo`

<details>

<summary markdown="span">WellboreTrajectory schema fragment example addressing the <code>kind</code> <code>DateTime</code> looks like this:</summary>

<OsduImportJSON>[WellboreTrajectory, Full record](../../Examples/WorkedExamples/WellPlanning/work-product-component/WellboreTrajectory.json#only.meta[5])</OsduImportJSON>

```json
{
  "meta": [
    {
      "kind": "DateTime",
      "name": "UTC",
      "persistableReference": "",
      "propertyNames": [
        "dTimeGeoMagCalc"
      ]
    }
  ]
}
```

</details>

#### 4.2.2.4 Azimuth Reference as meta Element

The `meta` array item `kind` is the Azimuth reference. The normalizer does not act on this reference yet. The definition
follows the same pattern as for the other `meta` specializations.

<details>
<summary markdown="span">An example for a <code>TrueNorth</code> reference looks like:</summary>

```json
{
  "kind": "AzimuthReference",
  "name": "TN",
  "persistableReference": "{\"code\":\"TrueNorth\",\"type\":\"AZR\"}",
  "propertyNames": [
    " DipAzimuth"
  ]
}
```

</details>

The code `GridNorth` will eventually require a CRS reference, and `MagneticNorth` would require the model reference and
the measurement epoch.

## 4.3 Ingestion, Mapping to Platform Unit of Measure Standard

The OSDU platform standard for _Unit of Measure_ is based on Energistics. Unit quantities and unit of measure
definitions are unambiguous. The level of correctness is higher than previous standards. Data loading, however, is often
exposed to previous, legacy standards. The OSDU platform content must be protected against ambiguous contradicting unit
definitions.

The following system of types specifically designed to describe platform external unit quantity and unit definitions is
designed to assist in mapping the incoming unit of measure context to the platform Energistics standard:

1. [`ExternalCatalogNamespace`](../../E-R/reference-data/ExternalCatalogNamespace.1.0.0.md) defining "bounded contexts"
   of unique symbol look-up and mappings to the platform standard.
2. [`ExternalUnitQuantity`](../../E-R/reference-data/ExternalUnitQuantity.1.0.0.md)
   containing `ExternalCatalogNamespace`
   specific external unit quantity definitions and their mappings to the platform standard `UnitQuantity`.
3. [`ExternalUnitOfMeasure`](../../E-R/reference-data/ExternalUnitOfMeasure.1.0.0.md)
   containing `ExternalCatalogNamespace` specific external unit symbol definitions and their mappings to the platform
   standard 'UnitOfMeasure'.

All reference values are under LOCAL governance, meaning that platform operators and users are requested to provide and
curate the content. OSDU ships an example namespace `LIS-LAS` as example and assistance to the most common ingestion
cases for well logs based on legacy unit definitions.

![Overview-E-R.png](../../Examples/WorkedExamples/UnitOfMeasureLookUp/Illustrations/Overview-E-R.png)

The [worked example](../../Examples/WorkedExamples/UnitOfMeasureLookUp/README.md) illustrates in detail how direct
mappings and conversions prior to ingestion are preformed. Simple, mapped external unit quantities or unit of measures
can simply adopt the mapped relationship to the platform standard.

<details>
<summary markdown="span">Example <code>ExternalUnitOfMeasure</code> record for LIS unit <code>F</code>.</summary>

<OsduImportJSON>[ExternalUnitOfMeasure, complete record](../../Examples/WorkedExamples/UnitOfMeasureLookUp/records/LOCAL/LIS-LAS--F.json#only.data)</OsduImportJSON>

```json
{
  "data": {
    "Name": "foot",
    "ID": "F",
    "Code": "LIS-LAS::F",
    "AttributionAuthority": "Schlumberger",
    "AttributionRevision": "2021-10-08T12:00:00Z",
    "CoefficientA": 0,
    "CoefficientB": 0.3048,
    "CoefficientC": 1,
    "CoefficientD": 0,
    "ExternalUnitQuantityID": "partition-id:reference-data--ExternalUnitQuantity:SLB-OSDD::Length:",
    "MapStateID": "partition-id:reference-data--CatalogMapStateType:identical:",
    "NamespaceID": "partition-id:reference-data--ExternalCatalogNamespace:LIS-LAS:",
    "PersistableReference": "{\"scaleOffset\":{\"scale\":0.3048,\"offset\":0.0},\"symbol\":\"F\",\"baseMeasurement\":{\"ancestry\":\"Length\",\"type\":\"UM\"},\"type\":\"USO\"}",
    "UnitOfMeasureID": "partition-id:reference-data--UnitOfMeasure:ft:",
    "Source": "Workbook Published/ExternalUnitOfMeasure.1.0.0.xlsx; commit SHA 54e89405.",
    "CommitDate": "2022-02-05T15:50:17+01:00"
  }
}
```

</details>

The symbol `F` is mapped as `reference-data--CatalogMapStateType:identical` to the platform standard `ft`. The instance
diagram looks like this:

![Overview-E-R.png](../../Examples/WorkedExamples/UnitOfMeasureLookUp/Illustrations/InstanceDiagram-LIS-LAS--F.png)

---

## Links

1. Return to the [Beginning of the Chapter](#TOC)
2. Next Chapter: [5 Provenance](05-Provenance.md)
3. Browse to the [Schema Usage Guide Table of Contents](../README.md)

---
Footnotes
[^1]: For more information about WGS 84, please refer to: https://en.wikipedia.org/wiki/World_Geodetic_System.
