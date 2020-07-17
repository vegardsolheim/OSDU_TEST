[[_TOC_]]

# Frame Of Reference

## Principles
### Preserve Original Frame of Reference
Any conversion can compromise the precision of the data. The OSDU ecosystem 
shall preserve data in their native context
* Unit of Measure
* Coordinate Reference System
* Date or Date Time and time zone
* Azimuth Reference

It is the data loader's responsibility to populate data records with this context. 
If this is not possible the data become unavailable to general workflows.

### Enable Cross-computation, Comparability, Analytics-Ready
The first principle is an obstacle to consumers. It is error prone to expect that
consumers remember to convert data before using them. Instead, the ecosystem must
offer a service, which provides a normalized view.
* Unit of Measure &rarr; base unit, usually the SI base unit {scale=1.0, offset=0.0} 
  or {A=0, B=1, C=1, D=0}
* Coordinate Reference System  &rarr; EPSG 4326 (2D) or EPSG 4326 + EPSG 5714 (3D) 
* Date or Date Time and time zone  &rarr; UTC
* Azimuth Reference  &rarr; True North

Indexing and Analytics __must__ consume normalized data.

It is the __Normalizer__'s responsibility to perform this activity. On error, 
consumers, e.g. indexer and analytics, must be protected from consuming 
non-normalized data.

### Low Demand on Ingestion
It shall be possible to load data with incomplete or entirely absent Frame of 
Reference information. The ecosystem must be robust enough to protect consumers 
from incompletely referenced data. Numbers, coordinates, times,... must be 
reliable.

This includes non-OSDU endorsed schemas, which describe source schemas incompatible
with the OSDU governed entity schemas. Enrichment processes must ensure that the 
frame of reference context is carried forward.

## Consequences
1. It must be possible to find the Frame of Reference for a data record's 
   properties unambiguously. Required by __Normalizer__ and consumers operating 
   in non-normalized frame of references. 
1. The __Normalizer__ must know, which record properties are subject to 
   normalization. Required by the __Normalizer__ when the record's 
   frame of reference is incomplete: fail the normalization
   
# Implementation [Proposal]
## Overview
![Sketch](FrameOfReference.png)
1. Schemas contain tags, which identify properties that are subject to frame of 
   reference conversions. The __Normalizer__ consumes the tags to ensure completeness.
1. The record contains a `FrameOfReference` block outside the Data block, which aggregates 
   the Frame of reference definitions. The definitions 
   ([AbstractMetaItem](../../E-R/abstract/AbstractMetaItem.1.0.0.md)) link to the record
   property names and provide the self-contained `PersistableReference` string.
1. Comparison with the schema's property tags, it is possible to report missing
   items in the `FrameOfReference`.
1. Individual unit of measure of CRS identifiers next to the property names are not 
   longer required ad _can_ be removed from the schema.

## Property Tagging - Schema Level
Properties, which are subject to frame of reference conversions are marked with
the `x-osdu-frame-of-reference`:
* Unit of Measure
  * The property is tagged by (example)<br>`"x-osdu-frame-of-reference": "UOM:volume per volume"`
  * The value provides the [UnitQuantity](../../E-R/reference-data/UnitQuantity.1.0.0.md) 
    constraint.
  * Unconstrained properties are tagged with<br>
    `"x-osdu-frame-of-reference": "UOM:"`
* Coordinate Reference System
  * The property is tagged by<br>
    `"x-osdu-frame-of-reference": "CRS"` for structured spatial structures, e.g.
    `AbstractAnyCrsFeatureCollection` (see work in progress in
    [AbstractSpatialLocation branch](https://gitlab.opengroup.org/osdu/data-definitions/schema/-/blob/AbstractSpatialLocation/E-R/abstract/AbstractAnyCrsFeatureCollection.1.0.0.md)).
  * Not so much relevant to OSDU schemas: native schemas may carry coordinates as 
    individual properties. In this case the tagging identifies the axis:
    * `"x-osdu-frame-of-reference": "CRS:X"` for first coordinate, e.g.. 
      X, East, Longitude. 
      __Note:__ The unit is implicitly defined via the CRS.
    * `"x-osdu-frame-of-reference": "CRS:Y"` for second coordinate, e.g. 
      Y, North, Latitude.
      __Note:__ The unit is implicitly defined via the CRS.
    * `"x-osdu-frame-of-reference": "CRS:Z-Elevation"` for the third 
      coordinate as elevation 
      (upwards positive). __Note:__ The unit is implicitly defined via 
      the CRS if the CRS is a 3D. For 2D CRSs the Z-unit can be declared 
      via a separate `Unit` item in the record.
    * `"x-osdu-frame-of-reference": "CRS:Z-Depth"` for the third coordinate
      as depth 
      (downwards positive). __Note:__ The unit is implicitly defined via 
      the CRS if the CRS is a 3D. For 2D CRSs the Z-unit can be declared 
      via a separate `Unit` item in the record.
* Date or Date Time and time zone
  * The property is tagged by<br>
    `"x-osdu-frame-of-reference": "DateTime"`.
* Azimuth Reference
  * The property is tagged by<br>
    `"x-osdu-frame-of-reference": "AzimuthReference"`.<br>
    This tag implies the unit quantity `plane angle`. The actual unit
    must be declared in the record with a `Unit` item in addition
    to the `AzimuthReference`.
 
 The tags added to the schema are later associated with the record level 
 FrameOfReference definitions to let the __Normalizer__ perform the 
 normalization work and validate completeness.
 
 #### Example 1: Tagged Schema
 ```json
{
  "properties": {
    "Porosity": {
      "description": "The porosity estimated at the location.",
      "type": "number",
      "x-osdu-frame-of-reference": "UOM:volume per volume"
    },
    "MeasurementTime": {
      "description": "The date and time of the measurement.",
      "type": "string",
      "x-osdu-frame-of-reference": "DateTime"
    },
    "Dip": {
      "description": "The dip of the horizon intersection.",
      "type": "number",
      "x-osdu-frame-of-reference": "UOM:plane angle"
    },
    "Azimuth": {
      "description": "The azimuth of the horizon intersection.",
      "type": "number",
      "x-osdu-frame-of-reference": "AzimuthReference"
    },
    "X": {
      "description": "x is Easting or Longitude.",
      "type": "number",
      "x-osdu-frame-of-reference": "CRS:X"
    },
    "Y": {
      "description": "y is Northing or Latitude.",
      "type": "number",
      "x-osdu-frame-of-reference": "CRS:Y"
    },
    "Z": {
      "description": "Z as elevation, positive upwards.",
      "type": "number",
      "x-osdu-frame-of-reference": "CRS:Z-Elevation"
    },
    "Iterations": {
      "description": "Number of iterations required. (Example of a property without frame of reference requirements.",
      "type": "number"
    }
  }
}
```
#### Example 2: Record Values
With this schema the record value example (`Data` block, here omitted for brevity)
```json
{
  "Porosity": 12.3,
  "MeasurementTime": "2019-04-02  17:25",
  "Dip": 5,
  "Azimuth": 225,
  "X": 640738.0298781245,
  "Y": 6542631.853116875,
  "Z": 49.21,
  "Iterations": 11.5
}
```

enables the __Normalizer__ find the relevant Frame of Reference information in the 
_and_ validate that enough context is provided.

## `FrameOfReference` Block, Record Level
The purpose of this schema component is to enable the association of a 
unit, CRS, date-time or azimuth to a named property in the record.

This schema fragment is included as part of the 
[AbstractResource](../../Templates/_TemplatesUsedByScripts/AbstractResource.json),
which is included in _all_ entity schemas.

The `FrameOfReference` property refers to an array of 
[AbstractMetaItem](../../E-R/abstract/AbstractMetaItem.1.0.0.md), which
is a `oneOf` construct defining 
* Unit of Measure  &rarr;  Kind `UOM`
* Coordinate Reference System &rarr; Kind `CRS`
* Date or Date Time and time zone &rarr; Kind `DateTime`
* Azimuth Reference &rarr; Kind `AzimuthReference`

Given the Example 2: Record Values, it is known that `Porosity`,
`MeasurementTime`, `Dip`, `Azimuth`, `X`, `Y`, `Z` are subject to 
frame of reference normalization. Each of the properties must be 
found mentioned in one of the `AbstractMetaItem` members in 
`FrameOfReference`.

#### Example 3: Record with `FrameOfReference`

```json
{
  "Data": {
    "Porosity": 12.3,
    "MeasurementTime": "2019-04-02  17:25",
    "Dip": 5,
    "Azimuth": 225,
    "X": 640738.0298781245,
    "Y": 6542631.853116875,
    "Z": 49.21,
    "Iterations": 11.5
  },
  "FrameOfReference": [
    {
      "Kind": "Unit",
      "Name": "%",
      "PersistableReference": "{\"abcd\":{\"a\":0.0,\"b\":0.01,\"c\":1.0,\"d\":0.0},\"symbol\":\"%\",\"baseMeasurement\":{\"ancestry\":\"1\",\"type\":\"UM\"},\"type\":\"UAD\"}",
      "UnitOfMeasureID": "srn:<namespace>:reference-data/UnitOfMeasure:Energistics_UoM_%25:",
      "PropertyNames": [
        "Porosity"
      ]
    },
    {
      "Kind": "Unit",
      "Name": "ft",
      "PersistableReference": "{\"abcd\":{\"a\":0.0,\"b\":0.3048,\"c\":1.0,\"d\":0.0},\"symbol\":\"ft\",\"baseMeasurement\":{\"ancestry\":\"L\",\"type\":\"UM\"},\"type\":\"UAD\"}",
      "UnitOfMeasureID": "srn:<namespace>:reference-data/UnitOfMeasure:Energistics_UoM_ft:",
      "PropertyNames": [
        "Z"
      ]
    },
    {
      "Kind": "Unit",
      "Name": "dega",
      "PersistableReference": "{\"abcd\":{\"a\":0.0,\"b\":3.14159265358979,\"c\":180.0,\"d\":0.0},\"symbol\":\"dega\",\"baseMeasurement\":{\"ancestry\":\"A\",\"type\":\"UM\"},\"type\":\"UAD\"}",
      "UnitOfMeasureID": "srn:<namespace>:reference-data/UnitOfMeasure:Energistics_UoM_dega:",
      "PropertyNames": [
        "Dip",
        "Azimuth"
      ]
    },
    {
      "Kind": "CRS",
      "Name": "WGS 84 / UTM zone 31N",
      "PersistableReference": "{\"authCode\":{\"auth\":\"EPSG\",\"code\":\"32615\"},\"type\":\"LBC\",\"ver\":\"PE_10_3_1\",\"name\":\"WGS_1984_UTM_Zone_31N\",\"wkt\":\"PROJCS[\\\"WGS_1984_UTM_Zone_15N\\\",GEOGCS[\\\"GCS_WGS_1984\\\",DATUM[\\\"D_WGS_1984\\\",SPHEROID[\\\"WGS_1984\\\",6378137.0,298.257223563]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],PROJECTION[\\\"Transverse_Mercator\\\"],PARAMETER[\\\"False_Easting\\\",500000.0],PARAMETER[\\\"False_Northing\\\",0.0],PARAMETER[\\\"Central_Meridian\\\",3.0],PARAMETER[\\\"Scale_Factor\\\",0.9996],PARAMETER[\\\"Latitude_Of_Origin\\\",0.0],UNIT[\\\"Meter\\\",1.0],AUTHORITY[\\\"EPSG\\\",32631]]\"}",
      "CoordinateReferenceSystemID": "srn:<namespace>:reference-data/CoordinateReferenceSystem:EPSG=32631:",
      "PropertyNames": [
        "X",
        "Y",
        "Z"
      ]
    },
    {
      "Kind": "DateTime",
      "Name": "UTC-ISO8601",
      "PersistableReference": "{\"format\":\"yyyy-MM-dd  HH:mm\",\"timeZone\":\"UTC\",\"type\":\"DTM\"}",
      "PropertyNames": [
        "MeasurementTime"
      ]
    },
    {
      "Kind": "AzimuthReference",
      "Name": "TN",
      "PersistableReference": "{\"code\":\"TrueNorth\",\"type\":\"AZR\"}",
      "PropertyNames": [
        "Azimuth"
      ]
    }
  ]
}
```

Example in words:
1. The `Porosity` value 12.3 gets its context from `FrameOfReference[0]` 
   and would appear normalized as 0.123 Euc.
1. The `MeasurementTime` value "2019-04-02  17:25 gets its context from
   `FrameOfReference[4]` 
   and would appear normalized as "2019-04-02T17:25:00Z"
1. The `Dip` value 5 gets its context from
   `FrameOfReference[2]` 
   and would appear normalized as 0.0872664626 rad.
1. The `Azimuth` value 225 gets it context from 
   `FrameOfReference[2]` and `FrameOfReference[5]`
   and would appear normalized as 3.9269908170 rad. The normalized
   reference is TrueNorth, which means no rotation is applied.
1. The `X`, `Y` and `Z` values get their context from
   `FrameOfReference[3]`; `Z` gets additional context from 
   `FrameOfReference[1]` because the CRS is only 2D and implies only
   `X` and `Y`. The normalized values would be:
   * `"X": 5.45` dega
   * `"Y": 59.0` dega
   * `"Z": 15` m
1. The `Iterations` value is not altered.

It should be noted that a 'good normalizer' would return the normalized record
with an altered `FrameOfReference` block, where all `PersistableReference`
values are swapped out with the normalized `PersistableReference`. Example for 
the `Dip` and `Azimuth` Unit AbstractMetaItem:

```
Before Normalization:
"{\"abcd\":{\"a\":0.0,\"b\":3.14159265358979,\"c\":180.0,\"d\":0.0},\"symbol\":\"dega\",\"baseMeasurement\":{\"ancestry\":\"A\",\"type\":\"UM\"},\"type\":\"UAD\"}"
After Normalization:
"{\"scaleOffset\":{\"scale\":1.0,\"offset\":0.0},\"symbol\":\"rad\",\"baseMeasurement\":{\"ancestry\":\"A\",\"type\":\"UM\"},\"type\":\"USO\"}"
```

This would ensure that repeated normalizations will not alter the values 
again. 

# Optimizations
1. Currently the `PersistableReference` is required by the
   OpenDataEcosystem. It guarantees that the data context is 
   _always_ accessible and self-contained because it is embedded
   in the data record. Over time this requirement can be replaced
   by ID references to reference-data (represented by `UnitOfMeasureID`
   and `CoordinateReferenceSystemID`). This reduces the size of the 
   `FrameOfReference` but introduces the risk that the references 
   become unresolvable during data sharing.
1. The `FrameOfReference` definition allows maximum flexibility and 
   variability. Often data sources deliver data in a consistent 
   `FrameOfReference`, which means the definition can be externalized.
   This can be achieved by creating reference-data type, e.g.
   `reference-data/FrameOfReference.1.0.0` and create an alternative 
   reference from [AbstractResource](../../Templates/_TemplatesUsedByScripts/AbstractResource.json), 
   as described below:
   
```json
{
    "FrameOfReference": {
      "description": "The meta data section linking the named properties to self-contained definitions. If this property is empty, the FrameOfReferenceID property must be populated.",
      "title": "Frame of Reference Meta Data",
      "type": "array",
      "items": {
        "$ref": "../abstract/AbstractMetaItem.1.0.0.json"
      }
    },
    "FrameOfReferenceID": {
      "description": "In case of shared FrameOfReference definitions, this reference identifies the record ID containing the FrameOfReference definition to be applied to this record. If this property is empty or absent, the FrameOfReference array must be populated.",
      "title": "FrameOfReference ID",
      "type": "string",
      "pattern": "^srn:<namespace>:reference-data\\/FrameOfReference:[^:]+:[0-9]*$"
    }
}
```

