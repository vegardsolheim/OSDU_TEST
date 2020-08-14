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

### Enable Cross-computation, Comparability, Analytics-Readiness
The first principle is an obstacle to consumers. It is error prone to expect that
consumers remember to convert data before using them. Instead, the ecosystem must
offer a service, which provides a normalized view.
* Unit of Measure &rarr; base unit, usually the SI base unit {scale=1.0, offset=0.0} 
  or {A=0, B=1, C=1, D=0}
* Coordinate Reference System  &rarr; "WGS 84" EPSG:4326 (2D) or "WGS 84" EPSG:4326 + "MSL height" EPSG:5714 (3D) 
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
1. The record contains a `meta` block outside the `data` block, which aggregates 
   the Frame of reference definitions. The definitions 
   ([AbstractMetaItem](../../E-R/abstract/AbstractMetaItem.1.0.0.md)) link to the record
   property names and provide the self-contained `PersistableReference` string.
1. Comparison with the schema's property tags, it is possible to report missing
   items in the `meta`.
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
  * Properties in arrays may get their context from a UnitOfMeasure reference from
    a sibling property. <br/>
    `"x-osdu-frame-of-reference": UOM_via_property:UnitOfMeasureID` <br/>
    where `UnitOfMeasureID` is the property name containing the unit reference.
    This option is currently not yet supported by the normalizer.
* Coordinate Reference System
  * The property is tagged by<br>
    `"x-osdu-frame-of-reference": "CRS:"` for structured spatial structures, e.g.
    `AbstractAnyCrsFeatureCollection` (see work in progress in
    [AbstractSpatialLocation branch](https://gitlab.opengroup.org/osdu/data-definitions/schema/-/blob/AbstractSpatialLocation/E-R/abstract/AbstractAnyCrsFeatureCollection.1.0.0.md)).
  * Not so much relevant to OSDU schemas: native schemas may carry coordinates as 
    individual properties. These properties need to be grouped, representing
    e.g. multiple locations or the same location with different references. The 
    instructions to the normalizer are built as follows: (1) key ´CRS´, followed by 
    (2) a sequence number grouping the coordinates belonging to the same location, 
    followed by (3) the axis identifier. The elements are separated by the colon `:`
    * `"x-osdu-frame-of-reference": "CRS:0:X"` for first coordinate, e.g.. 
      X, East, Longitude. 
      __Note:__ The unit is defined via the CRS.
    * `"x-osdu-frame-of-reference": "CRS:0:Y"` for second coordinate, e.g. 
      Y, North, Latitude.
      __Note:__ The unit is defined via the CRS.
    * `"x-osdu-frame-of-reference": "CRS:0:Z-Height"` for the third 
      coordinate as height 
      (upwards positive). __Note:__ The unit is defined via 
      the CRS if the CRS is a 3D. For 2D CRSs the Z-unit must be declared 
      via a separate `Unit` item in the record.
    * `"x-osdu-frame-of-reference": "CRS:0:Z-Depth"` for the third coordinate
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
 
 The tags added to the schema are later associated with the record level `meta`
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
      "x-osdu-frame-of-reference": "CRS:0:X"
    },
    "Y": {
      "description": "y is Northing or Latitude.",
      "type": "number",
      "x-osdu-frame-of-reference": "CRS:0:Y"
    },
    "Z": {
      "description": "Z as height, positive upwards.",
      "type": "number",
      "x-osdu-frame-of-reference": "CRS:0:Z-Height"
    },
    "Iterations": {
      "description": "Number of iterations required. (Example of a property without frame of reference requirements.",
      "type": "number"
    }
  }
}
```
#### Example 2: Record Values
With this schema the record value example (`data` block, here omitted for brevity)
```json
{
  "Porosity": 12.3,
  "MeasurementTime": "2019-04-02  17:25",
  "Dip": 5,
  "Azimuth": 225,
  "X": 658017.24,
  "Y": 6542464.14,
  "Z": 49.21,
  "Iterations": 11.5
}
```

enables the __Normalizer__ find the relevant Frame of Reference information in the 
_and_ validate that enough context is provided.

## `meta` Block, Record Level
The purpose of this schema component is to enable the association of a 
unit, CRS, date-time or azimuth to a named property in the record.

This schema fragment is included as part of the 
[SystemProperties](../../Templates/_TemplatesUsedByScripts/SystemProperties.json),
which is included in _all_ entity schemas.

The `meta` property (Frame of Reference) refers to an array of 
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
`meta`.

#### Example 3: Record with `meta` as FrameOfReference definition

```json
{
  "data": {
    "Porosity": 12.3,
    "MeasurementTime": "2019-04-02  17:25",
    "Dip": 5,
    "Azimuth": 225,
    "X": 658017.24,
    "Y": 6542464.14,
    "Z": 49.21,
    "Iterations": 11.5
  },
  "meta": [
    {
      "kind": "Unit",
      "name": "%",
      "persistableReference": "{\"abcd\":{\"a\":0.0,\"b\":0.01,\"c\":1.0,\"d\":0.0},\"symbol\":\"%\",\"baseMeasurement\":{\"ancestry\":\"1\",\"type\":\"UM\"},\"type\":\"UAD\"}",
      "unitOfMeasureID": "srn:<namespace>:reference-data/UnitOfMeasure:Energistics_UoM_%25:",
      "propertyNames": [
        "Porosity"
      ]
    },
    {
      "kind": "Unit",
      "name": "ft",
      "persistableReference": "{\"abcd\":{\"a\":0.0,\"b\":0.3048,\"c\":1.0,\"d\":0.0},\"symbol\":\"ft\",\"baseMeasurement\":{\"ancestry\":\"L\",\"type\":\"UM\"},\"type\":\"UAD\"}",
      "unitOfMeasureID": "srn:<namespace>:reference-data/UnitOfMeasure:Energistics_UoM_ft:",
      "propertyNames": [
        "Z"
      ]
    },
    {
      "kind": "Unit",
      "name": "dega",
      "persistableReference": "{\"abcd\":{\"a\":0.0,\"b\":3.14159265358979,\"c\":180.0,\"d\":0.0},\"symbol\":\"dega\",\"baseMeasurement\":{\"ancestry\":\"A\",\"type\":\"UM\"},\"type\":\"UAD\"}",
      "unitOfMeasureID": "srn:<namespace>:reference-data/UnitOfMeasure:Energistics_UoM_dega:",
      "propertyNames": [
        "Azimuth",
        "Dip"
      ]
    },
    {
      "kind": "CRS",
      "name": "ED50 * EPSG-Nor S62 2001 / UTM zone 31N [23031,1613]",
      "persistableReference": "{\"lateBoundCRS\":{\"wkt\":\"PROJCS[\\\"ED_1950_UTM_Zone_31N\\\",GEOGCS[\\\"GCS_European_1950\\\",DATUM[\\\"D_European_1950\\\",SPHEROID[\\\"International_1924\\\",6378388.0,297.0]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],PROJECTION[\\\"Transverse_Mercator\\\"],PARAMETER[\\\"False_Easting\\\",500000.0],PARAMETER[\\\"False_Northing\\\",0.0],PARAMETER[\\\"Central_Meridian\\\",3.0],PARAMETER[\\\"Scale_Factor\\\",0.9996],PARAMETER[\\\"Latitude_Of_Origin\\\",0.0],UNIT[\\\"Meter\\\",1.0],AUTHORITY[\\\"EPSG\\\",23031]]\",\"ver\":\"PE_10_3_1\",\"name\":\"ED_1950_UTM_Zone_31N\",\"authCode\":{\"auth\":\"EPSG\",\"code\":\"23031\"},\"type\":\"LBC\"},\"singleCT\":{\"wkt\":\"GEOGTRAN[\\\"ED_1950_To_WGS_1984_24\\\",GEOGCS[\\\"GCS_European_1950\\\",DATUM[\\\"D_European_1950\\\",SPHEROID[\\\"International_1924\\\",6378388.0,297.0]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],GEOGCS[\\\"GCS_WGS_1984\\\",DATUM[\\\"D_WGS_1984\\\",SPHEROID[\\\"WGS_1984\\\",6378137.0,298.257223563]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],METHOD[\\\"Position_Vector\\\"],PARAMETER[\\\"X_Axis_Translation\\\",-90.365],PARAMETER[\\\"Y_Axis_Translation\\\",-101.13],PARAMETER[\\\"Z_Axis_Translation\\\",-123.384],PARAMETER[\\\"X_Axis_Rotation\\\",0.333],PARAMETER[\\\"Y_Axis_Rotation\\\",0.077],PARAMETER[\\\"Z_Axis_Rotation\\\",0.894],PARAMETER[\\\"Scale_Difference\\\",1.994],AUTHORITY[\\\"EPSG\\\",1613]]\",\"ver\":\"PE_10_3_1\",\"name\":\"ED_1950_To_WGS_1984_24\",\"authCode\":{\"auth\":\"EPSG\",\"code\":\"1613\"},\"type\":\"ST\"},\"ver\":\"PE_10_3_1\",\"name\":\"ED50 * EPSG-Nor S62 2001 / UTM zone 31N [23031,1613]\",\"authCode\":{\"auth\":\"SLB\",\"code\":\"23031024\"},\"type\":\"EBC\"}",
      "coordinateReferenceSystemID": "srn:<namespace>:reference-data/CoordinateReferenceSystem:SLB=23031024:",
      "propertyNames": [
        "X",
        "Y",
        "Z"
      ]
    },
    {
      "kind": "DateTime",
      "name": "UTC-ISO8601",
      "persistableReference": "{\"format\":\"yyyy-MM-dd  HH:mm\",\"timeZone\":\"UTC\",\"type\":\"DTM\"}",
      "propertyNames": [
        "MeasurementTime"
      ]
    },
    {
      "kind": "AzimuthReference",
      "name": "TN",
      "persistableReference": "{\"code\":\"TrueNorth\",\"type\":\"AZR\"}",
      "propertyNames": [
        "Azimuth"
      ]
    }
  ]
}
```

Example in words:
1. The `Porosity` value 12.3 gets its context from `meta[0]` 
   and would appear normalized as 0.123 Euc.
1. The `MeasurementTime` value "2019-04-02  17:25 gets its context from
   `meta[4]` 
   and would appear normalized as "2019-04-02T17:25:00Z"
1. The `Dip` value 5 gets its context from
   `meta[2]` 
   and would appear normalized as 0.0872664626 rad.
1. The `Azimuth` value 225 gets it context from 
   `meta[2]` and `meta[5]`
   and would appear normalized as 3.9269908170 rad. The normalized
   reference is TrueNorth, which means no rotation is applied.
1. The `X`, `Y` and `Z` values get their context from
   `meta[3]`; 
   `Z` gets additional context from 
   `meta[1]` because the CRS is only 2D and implies only
   `X` and `Y`. See [details below](#CRS_Operation). 
   The normalized values would be:
   * `"X": 5.748556725798516` dega
   * `"Y": 58.99057196925515` dega
   * `"Z": 15` m
1. The `Iterations` value is not altered.

<a name="CRS_Operation">Details about the CRS normalization operation</a>:

`meta[3]` declares 
`"ED50 * EPSG-Nor S62 2001 / UTM zone 31N [23031,1613]"` as 
coordinate reference system. This is a Bound CRS, i.e. a CRS bound 
to a transformation to WGS 84. The CRS 
`"ED50 * EPSG-Nor S62 2001 / UTM zone 31N [23031,1613]"` 
is based on ED50 and requires a transformation to WGS 84. The bound
CT EPSG:1613 is available for this operation.

The Geodetic API response contains the following audit log:
```json
{
  "operationsApplied": [
    "conversion from ED_1950_UTM_Zone_31N to GCS_European_1950; 1 points converted",
    "transformation GCS_European_1950 to GCS_WGS_1984 using ED_1950_To_WGS_1984_24; 1 points successfully transformed"
  ]
}
```


# Optimizations
1. Currently the `persistableReference` is required by the
   OpenDataEcosystem. It guarantees that the data context is 
   _always_ accessible and self-contained because it is embedded
   in the data record. Over time this requirement can be replaced
   by ID references to reference-data (represented by `unitOfMeasureID`
   and `coordinateReferenceSystemID`). This reduces the size of the 
   `meta` but introduces the risk that the references 
   become unresolvable during data sharing.
1. The  `meta`  Frame of Reference definition allows maximum flexibility and 
   variability. Often data sources deliver data in a consistent 
   Frame of Reference, which means the definition can be externalized.
   This can be achieved by creating reference-data type, e.g.
   `reference-data/FrameOfReference.1.0.0` and create an alternative 
   reference from [SystemProperties](../../Templates/_TemplatesUsedByScripts/SystemProperties.json), 
   as described below:
   
```json
{
    "meta": {
      "description": "The meta data section linking the named properties to self-contained definitions. If this property is empty, the FrameOfReferenceID property must be populated.",
      "title": "Frame of Reference Meta Data",
      "type": "array",
      "items": {
        "$ref": "../abstract/AbstractMetaItem.1.0.0.json"
      }
    },
    "frameOfReferenceID": {
      "description": "In case of shared FrameOfReference definitions, this reference identifies the record ID containing the FrameOfReference definition to be applied to this record. If this property is empty or absent, the FrameOfReference array must be populated.",
      "title": "Frame Of Reference ID",
      "type": "string",
      "pattern": "^srn:<namespace>:reference-data\\/FrameOfReference:[^:]+:[0-9]*$"
    }
}
```

# Detailed Change Log: "UOM reference removal"
Replace explicit relationships to `reference-data/UnitOfMeasure` paired with values, instead 
tag the value (type number) with the `x-osdu-frame-of-reference` tag, constrain the UnitQuantity 
where possible.

There are a number of occurrences of  `reference-data/UnitOfMeasure` references in arrays. This means 
that it is possible that a value with the same name is assigned to different units belonging to 
potentially different unit quantities. These relationships are kept unchanged. However, properties, 
which depend on the nexted, variable unit context are marked with `UOM_via_property:` followed by
the property name holding the unit reference.

## abstract GroupType
1. [AbstractFacilitySpecification](../../Authoring/abstract/AbstractFacilitySpecification.1.0.0.json)
   * `FacilitySpecificationQuantity` &rarr; `UOM_via_property:UnitOfMeasureID` 
1. [AbstractFacilityVerticalMeasurement](../../Authoring/abstract/AbstractFacilityVerticalMeasurement.1.0.0.json)
   * `VerticalMeasurement` &rarr; `UOM_via_property:VerticalMeasurementUnitOfMeasureID"`
1. [AbstractProject](../../Authoring/abstract/AbstractProject.1.0.0.json)
   * `ProjectSpecificationQuantity` &rarr; `UOM_via_property:UnitOfMeasureID`
1. [AbstractSpatialLocation](../../Authoring/abstract/AbstractSpatialLocation.1.0.0.json) (itself used in arrays)
   * `HeightAboveGroundLevel` &rarr; `UOM_via_property:HeightAboveGroundLevelUOMID`
  
Special cases:
* [AbstractMetaItem](../../Authoring/abstract/AbstractMetaItem.1.0.0.json) - this _**must**_ carry the reference.
* Added [AbstractPersistableReference](../../Authoring/abstract/AbstractPersistableReference.1.0.0.json).
  This structure is not included anywhere in OSDU schemas; the schema is relevant to Frame Of Reference because
  it is used in string-serialized form as `persistableReference`, e.g. in
  [AbstractMetaItem](../../Authoring/abstract/AbstractMetaItem.1.0.0.json).

## file GroupType
1. [File](../../Authoring/file/File.1.0.0.json)
   * unchanged: `UoM` - in array
## master-data GroupType
1. [SeismicAcquisitionProject](../../Authoring/master-data/SeismicAcquisitionProject.1.0.0.json) <br/>Changes
   * `ShotpointIncrementDistance` &rarr; `UOM:length`
   * `SourceArraySeparationDistance` &rarr; `UOM:length`
   * `SampleInterval` &rarr; `UOM:time` - acquisition is always in time.
   * `RecordLength` &rarr; `UOM:time` - acquisition is always in time.
   * `ShootingAzimuthAngle` &rarr; `UOM:plane angle`
   * `CableLength` &rarr; `UOM:length`
   * `CableSpacingDistance` &rarr; `UOM:length`
   * `MinOffsetDistance` &rarr; `UOM:length`
   * `MaxOffsetDistance` &rarr; `UOM:length`
## reference-data
1. [ParameterType](../../Authoring/reference-data/ParameterType.1.0.0.json)
   * unchanged: `DefaultUnitOfMeasureID`
   * `ParameterTypeDefaultValueQuantity` &rarr; `UOM_via_property:DefaultUnitOfMeasureID` 
   * `ParameterTypeDefaultValueDate` &rarr; `DateTime`
   * `ParameterTypeDefaultValueTime` &rarr; `DateTime`
   * `ParameterTypeDefaultValueDateTime`  &rarr; `DateTime`
   * `ParameterTypeMaximumValueQuantity` &rarr; `UOM_via_property:DefaultUnitOfMeasureID`
   * `ParameterTypeMinimumValueQuantity` &rarr; `UOM_via_property:DefaultUnitOfMeasureID`
## work-product-component GroupType
1. [FaultSystem](../../Authoring/work-product-component/FaultSystem.1.0.0.json)
   * `VerticalDatumOffset` &rarr; `UOM:length`
   * `ReplacementVelocity` &rarr; `UOM:velocity`
   
In array:
   * `SeismicFaultLength` &rarr; `UOM_via_property:SeismicFaultLengthUOM`
   * `SeismicFaultSurfaceArea` &rarr; `UOM_via_property:SeismicFaultSurfaceAreaUOM`
   * `VerticalFaultDipAngle` &rarr; `UOM_via_property:VerticalFaultDipAngleUOM`
   * `FaultHeaveNumber` &rarr; `UOM_via_property:FaultHeaveNumberUOM`
   * `FaultNetSlipNumber` &rarr; `UOM_via_property:FaultNetSlipNumberUOM`
   * `StratigraphicFaultOffset` &rarr; `UOM_via_property:StratigraphicFaultOffsetUOM`
   * unchanged: `SeismicDomainUOM` - in array
1. [PPFGDataset](../../Authoring/work-product-component/PPFGDataset.1.0.0.json)
   * `StepIncrement` &rarr; `UOM_via_property:IndexUOM` - in array
   * `PressureDatum` &rarr; `UOM:pressure` - in array, assumed same for all curves.
   * unchanged: `IndexUOM` - in array
   * unchanged: `CurveUOM` - in array
1. [SeismicHorizon](../../Authoring/work-product-component/SeismicHorizon.1.0.0.json)
   * unchanged: `SeismicDomainUOM`
   * `VerticalDatumOffset` &rarr; `UOM:length`
   * `ReplacementVelocity` &rarr; `UOM:velocity`
   * `SeismicAttributeMaxNumber` &rarr; `UOM_via_property:SeismicAttributeUOM`
   * `SeismicAttributeMinNumber` &rarr; `UOM_via_property:SeismicAttributeUOM`
   * `SeismicAttributeMeanNumber` &rarr; `UOM_via_property:SeismicAttributeUOM`
1. [SeismicTraceData](../../Authoring/work-product-component/SeismicTraceData.1.0.0.json)
   * unchanged: `TraceDomainUOM`
   * `VerticalDatumOffset` &rarr; `UOM:length`
   * `ReplacementVelocity` &rarr; `UOM:velocity`
   * `StartTime` &rarr; `UOM:time`   
   * `EndTime` &rarr; `UOM:time`   
   * `StartDepth` &rarr; `UOM:length`   
   * `EndDepth` &rarr; `UOM:length`
   * `RangeAmplitudeMax` &rarr; `UOM:`
   * `RangeAmplitudeMin` &rarr; `UOM:`
   * `StackAngleRangeMax` &rarr; `UOM:plane angle`
   * `StackAngleRangeMin` &rarr; `UOM:plane angle`
   * `StackAzimuthRangeMax` &rarr; `UOM:plane angle`
   * `StackAzimuthRangeMin` &rarr; `UOM:plane angle`
   * `StackOffsetRangeMax` &rarr; `UOM:length`
   * `StackOffsetRangeMin` &rarr; `UOM:length`
   * `SampleInterval` &rarr; `UOM_via_property:TraceDomainUOM`
   * `ShiftApplied` &rarr; `UOM_via_property:TraceDomainUOM`
   * `TraceLength` &rarr; `UOM_via_property:TraceDomainUOM`
   
     applies.
1. [TubularAssembly](../../Authoring/work-product-component/TubularAssembly.1.0.0.json)`
   * `TubularAssemblyNominalSize` &rarr; `UOM:length`
   * `TubularAssemblyTotalLength` &rarr; `UOM:length`
   * `DriftDiameter` &rarr; `UOM:length`
   * `MinimumInnerDiameter` &rarr; `UOM:length`
   * `PilotHoleSize` &rarr; `UOM:length`
   * `SeaFloorPenetrationLength` &rarr; `UOM:length`
   * `AssemblyTopMD` &rarr; `UOM:length`
   * `AssemblyBaseMD` &rarr; `UOM:length`
   * `AssemblyTopReportedTVD` &rarr; `UOM:length`
   * `AssemblyBaseReportedTVD` &rarr; `UOM:length`
1. [VelocityModeling](../../Authoring/work-product-component/VelocityModeling.1.0.0.json)
   * unchanged: `PropertyUOMID`
   * unchanged: `SeismicDomainUOM`
   * `VerticalDatumOffset` &rarr; `UOM:length`
   * `ReplacementVelocity` &rarr; `UOM:velocity`
   * `RecordLength` &rarr; `UOM_via_property:SeismicDomainUoM`
     applies.    
1. [WellboreMarker](../../Authoring/work-product-component/WellboreMarker.1.0.0.json)
`WellboreMarker` implies homogeneous units per value (-column): implied by the `DepthUnit`. However,
it doesn't define the units for plane angle and geologic age.
   * `DepthUnit` _**removed**_. 
   * `MarkerMeasuredDepth` &rarr; `UOM:length`
   * `MarkerDate` &rarr; `DateTime`
   * `PositiveVerticalDelta` &rarr; `UOM:length`
   * `NegativeVerticalDelta` &rarr; `UOM:length`
   * `SurfaceDipAngle` &rarr; `UOM:plane angle`
   * `SurfaceDipAzimuth` &rarr; `UOM:plane angle`   
   * `GeologicalAge` &rarr; `UOM:geologic age` - this UnitQuantity does not exist in Energistics. 
     This is to avoid normalization into seconds. My suggestion is to use a base unit of millions 
     of years, which cannot be correctly converted to seconds anyway. **_Action:_** decide and add 
     custom UnitQuantity and corresponding UnitOfMeasure instances Ma, ka with base unit Ma. 
1. [WellboreTrajectory](../../Authoring/work-product-component/WellboreTrajectory.1.0.0.json)
   * This entity is being prepared in a separate branch. To ease the merge the 
     processing of `TopDepthMD`/`TopDepthMDUnitID` is postponed.
1. [WellLog](../../Authoring/work-product-component/WellLog.1.0.0.json)
   * `TopMeasuredDepth` &rarr; `UOM:length` this was a nested Depth, UnitOfMeasure pair, which has been 
     simplified after a [Slack poll](https://opensdu.slack.com/archives/CDYMJMCTG/p1597310100304400). 
   * `BottomMeasuredDepth` &rarr; `UOM:length` this was a nested Depth, UnitOfMeasure pair, which has been 
     simplified after a [Slack poll](https://opensdu.slack.com/archives/CDYMJMCTG/p1597310100304400).
   * `DateStamp` &rarr; `DateTime`
   * `BaseDepth` &rarr; `UOM_via_property:DepthUnit`
   * `TopDepth` &rarr; `UOM_via_property:DepthUnit`
   * unchanged: `DepthUnit` in the Curves array
   * unchanged: `CurveUnit` in the Curves array


# Review
## Doug Gregory [Chevron]
1. The Dip property is missing in the `PropertyNames` list for the dega unit item, 
   `meta[2]`. <br/>
    **Thomas Gehrmann [SLB]:** _This has now been fixed._

## Bert Kampes [Shell]
1. for CRS; note although bingrid is not modeled as engineering CRS directly in 
   OSDU, though it has p6 parameters (I preferred ABCD tiepoints in both spaces), 
   it does use AbstractCoordinates for inline, crossline (in that order).  If 
   coordinates are replaced by AnyCrsGeoJSON - how do we deal with inl,xln; and 
   perhaps more generic with plant coordinates. (very generically, wellbore local 
   coordinates are engineering CRS and be seen as a derived (from) projected CRS, 
   but not modeled as such as it seems simpler the way it is done traditionally.
   <br/>
   **Thomas Gehrmann [SLB]:** _The inl,xln are separate arrays as declared in
   [AbstractBinGrid](../../E-R/abstract/AbstractBinGrid.1.0.0.md), see 
   `AbstractBinGrid.ABCDBinGridLocalCoordinates`, which refer to simple
   [AbstractCoordinates](../../E-R/abstract/AbstractCoordinates.1.0.0.md).
   The same can be done for wellbore local engineering coordinates._
2. There is a comment "for 2D CRS the Z-unit...".  That comes across slightly 
   weird, what would Z be or be referenced to? For a height property with a entity, 
   maybe ground level or waterdepths with a survey at given 2D location, maybe 
   that should be seen as a measurement or an attribute and not as 1D or 3rd 
   coordinate. But in any case if it is relative distance, e.g. positive from 
   MSL surface, in a user specified unit, then there should be properties also 
   for unit and the vertical reference surface when storing the original frame 
   of reference?  In P7 we first had groundlevel, waterdepth, zero-depth points 
   as attributes with the well(bore) but ended up simpler making them all 3D 
   point locations in a CRS with 3 coordinates.  It certainly is not current 
   practice to tag datasets with the vertical CRS, because many people seem to 
   think there is only 1 elevation (like many people perhaps used to think there 
   is only one lat,lon) but it would be good if we have the opportunity to move 
   away from not specifying the vertical datum or assuming some undefined MSL 
   even though that may work for many applications that are fine with consistency 
   to decimeters).
   <br/>
   **Thomas Gehrmann [SLB]:** _This all depends on the CRS dimension. The 
   vertical reference is either explicitly by the vertical CRS in the compound
   2D + 1D CRS or implicitly by MSL height EPSG:5714. Then the 3rd coordinate 
   refers to that reference. This does not allow for value relative to a local 
   ground level.
   If data referring to local vertical datums need to be stored then they should 
   not be modelled as 3D coordinate but rather a 2D coordinate and a separate
   vertical value - as e.g. in [Well](../../E-R/master-data/Well.1.0.0.md), 
   `Data.VerticalMeasurements[]` as  
   [AbstractFacilityVerticalMeasurement](../../E-R/abstract/AbstractFacilityVerticalMeasurement.1.0.0.md)._
3. CRS: "unit is implicitly defined"; I'd say either identified, but rather 
   "the unit is (explicitly?) defined by the CRS".  In any case, if we have the 
   CRS object with full explicit definition available in SDU, one property would 
   be it CS, which axes would have the unit.  If a more thin reference data with 
   CRS Name, (codespace::)Code, ..., then it would be smart to also include 
   "Unit" so it is easily accessible (as Energistics symbol assuming that is the 
   SRN for units). CRS:Z-Elevation.  Need to land on Z-Height or Z-Elevation.  
   In EPSG it is Height; I am not sure about ISO. The "E" for East and 
   Elevation perhaps, or the potential confusion of a building elevation 
   (the facade); though I admit as non-native English speaker I tend to use 
   elevation meaning from the vertical reference surface.  Also conscious 
   that drilling community used things like DFE, GLE commonly and they 
   "sound good".
   <br/>
   **Thomas Gehrmann [SLB]:** _I replaced Elevation with Height to be EPSG-IOGP
   consistent._
4. the example shows bad practice with 10 decimal places for "X" and "Y" in 
   original frame of reference  (3 is plenty  for storing projected coordinates 
   in OSDU, 4 perhaps or some iterations when computing.  My argument is also 
   that we should not increase internet traffic), but then normalized example 
   in dega shows 2 and 0 decimal places.  Assuming these are WGS 84 lat,lon, 
   we should store/show them to 8 decimal places (for mm), possibly 9; but 
   not 15 as one often sees in geojson or so to absurd levels.  The engine 
   should do this rounding, for anycrs format should recommend or force this.
   The Data shows the XYZ, the "example in words" shows XYZ as numbers 
   (normalized?) but I don't see the relation between them how they would 
   have been normalized; should this not be a real example?
   If it needs to be trackable how the normalization was done from original 
   frame to new frame, then the CT must be recorded that was used 
   (assuming no boundCRSs in OSDU).
   <br/>
   **Thomas Gehrmann [SLB]:** _Changed. The example is of course made up. It
   is now the location of my home office in ED50 UTM31 in cm precision. 
   I did not change the resolution of the converted values. 
   I'd rather leave the rounding 
   to the consumers. These values are coming out of the Geodesy API._
5. in IOGP we had some discussions on PI.  We landed on 15 decimal places 
   if I recall correctly.  I did not understand why but it was important 
   somehow to WKT.  Your example for degree conversion uses 15 significant 
   figures, 14 dp, which I am fine with - i just wondered if there was a 
   standard for writing out pi in energistics or unit ABCD factors (and why 
   use 15 figures if a double may be 15/16).
   <br/>
   **Thomas Gehrmann [SLB]:** _The 'standard' is practically given by 
   the JSON serialization as controlled by the library in use. Typically
   they do not round to avoid round-tripping issues.
   The Energistics unit of measure catalog comes
   with a symbolic `PI`; at some point you need to convert this into a number
   to perform conversions. The current list can be found in 
   [UnitOfMeasure](../../E-R/reference-data/UnitOfMeasure.1.0.0.md#reference-values-for-unitofmeasure100) 
   (Please be patient while the large table loads.)
   technically the JSON serialization uses a default precision._   
6. Optimizations: certainly I support the notion of unitID and CRS_ID 
   (and CT_ID) - these are very stable; and it can happen to have a custom 
   ID for a unit (like we have "unknown" I believe for specific circumstance) 
   or operators may have custom CRS - the ID is in my mind the way to go.  
   For UnitID, I understand we use the Energistics as "hub" in the UoM service 
   and use the Energistics symbol as ID, e.g., "ft[US]" as string to identify 
   the thing that is "US survey foot" with certain ABCD factors to the base 
   unit.  I was not sure if ID implied an integer or can be a string, and can 
   then be energistics symbols?
   <br/>
   **Thomas Gehrmann [SLB]:**  _My assumption is that we use Energistics. The 
   UnitOfMeasure catalog is extensible and it is very well possible to load the 
   EPSG unit aliases._
7. @Phil Summerfield [ExxonMobil] Low demand on ingestion.  I do like this, 
   but it would be good to discuss. Typically we'd say it is required to have 
   the CRS and coordinates checked before entering in a corporate database.  
   OSDU seems opposite - put it all in a lake, tag it, and then have some 
   protection against it being used. Maybe counting on other processes to fix 
   the data ("enrichment"), but then certain other properties or information 
   can be automated or used.  Is there no draft area, staging area? It seems 
   concerning to me to just put data in, with adage garbage in, garbage out 
   (though I can imagine applications that work fine analyzing a lot of data 
   where 5% of locations is random, and still coming to a useful analysis; 
   if we manage our operator data I'd require we know the accurate locations 
   of our assets we are responsible for.  How does this work in OSDU?  is the 
   phrase "low demand on ingestion" just a phrase, or a strong principle? 
   Does it apply to coordinates of operator assets that have HSE implications?   
   It might be helpful to have some examples here, as it reads a bit 
   concerning - though I can see it if labeled clearly and prevented from 
   being used until it is "enriched" - in my experience those "after processes" 
   have a hard time to work; better to get it right first time, like software 
   documentation, it generally does not get done after the program is 
   written... Same for coordinate QC.
   <br/>
   **Thomas Gehrmann [SLB]:** _Please understand that there is a difference
   between raw ingested records, which don't even comply with the OSDU entity
   schemas, and OSDU entity schemas. These raw data will never be directly 
   consumed by applications.
   It is my understanding that the `ResourceCurationStatus`, which is part 
   of **every** record, is used to filter out records not ready for consumption.
   To enforce this we have two mechanisms, (1) to set up eventually automated
   [quality management rules](DataQuality.md) 
   and (2) role based entitlements. The latter is 
   an initiative, which is still ongoing._
1. Also potentially something to add to text on normalization or consider: 
   is it possible that the ring orientation and "ring order" of multi polygons 
   needs to be normalized, or the plotting order?  For example in a bin grid 
   4 corner points are stored for a rectangle with the WPC, but not in a 
   drawing order, but defining axis 1 as A>B and axis 2 as A>C, then the 
   last point is complementing. During normalization and for visualization 
   (if bin grids are visualized, I am not sure why except for a geodesist- 
   I'd show the outline of the trace data) then during normalization the 
   order would be changed probably (we do).
   <br/>
   **Thomas Gehrmann [SLB]:** _The ring order means something. And 
   GeoJSON/AnyCrsGeoJSON has adopted the standard rule. The ABCD points in
   [AbstractBinGrid](../../E-R/abstract/AbstractBinGrid.1.0.0.md) must 
   conform to the same convention. This is according to the 
   [correction to the GeoJSON standard rfc7946](https://www.rfc-editor.org/errata/rfc7946) 
   "A linear ring MUST follow the right-hand rule 
   with respect to the area it bounds, i.e., exterior rings are clockwise, 
   and holes are counterclockwise."._
