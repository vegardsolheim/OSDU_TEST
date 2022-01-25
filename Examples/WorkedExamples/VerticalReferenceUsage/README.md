# Vertical References Usage

[[_TOC_]]

## Usage

### `osdu:wks:master-data--Wellbore:1.0.0`

Below the Wellbore `VerticalMeasurements[]` array. Each array object can have the following properties:

Cumulative Name|Value Type|Description
---------------|----------|-----------
data.VerticalMeasurements[].VerticalMeasurementID|string|The ID for a distinct vertical measurement within the Wellbore VerticalMeasurements array so that it may be referenced by other vertical measurements if necessary.
data.VerticalMeasurements[].EffectiveDateTime|string|The date and time at which a vertical measurement instance becomes effective.
data.VerticalMeasurements[].VerticalMeasurement|number|The value of the elevation or depth. Depth is positive downwards from a vertical reference or geodetic datum along a path, which can be vertical; elevation is positive upwards from a geodetic datum along a vertical path. Either can be negative.
data.VerticalMeasurements[].TerminationDateTime|string|The date and time at which a vertical measurement instance is no longer in effect.
data.VerticalMeasurements[].VerticalMeasurementTypeID &rarr; [VerticalMeasurementType](../../../E-R/reference-data/VerticalMeasurementType.1.0.0.md)|string|Specifies the type of vertical measurement (TD, Plugback, Kickoff, Drill Floor, Rotary Table...).
data.VerticalMeasurements[].VerticalMeasurementPathID &rarr; [VerticalMeasurementPath](../../../E-R/reference-data/VerticalMeasurementPath.1.0.0.md)|string|Specifies Measured Depth, True Vertical Depth, or Elevation. key)
data.VerticalMeasurements[].VerticalMeasurementSourceID &rarr; [VerticalMeasurementSource](../../../E-R/reference-data/VerticalMeasurementSource.1.0.0.md)|string|Specifies Driller vs Logger.
data.VerticalMeasurements[].WellboreTVDTrajectoryID &rarr; [WellboreTrajectory](../../../E-R/work-product-component/WellboreTrajectory.1.0.0.md)|string|Specifies what directional survey or wellpath was used to calculate the TVD.
data.VerticalMeasurements[].VerticalMeasurementUnitOfMeasureID &rarr; [UnitOfMeasure](../../../E-R/reference-data/UnitOfMeasure.1.0.0.md)|string|The unit of measure for the vertical measurement. If a unit of measure and a vertical CRS are provided, the unit of measure provided is taken over the unit of measure from the CRS.
data.VerticalMeasurements[].VerticalCRSID &rarr; [CoordinateReferenceSystem](../../../E-R/reference-data/CoordinateReferenceSystem.1.0.0.md)|string|A vertical coordinate reference system defines the origin for height or depth values. It is expected that either VerticalCRSID or VerticalReferenceID reference is provided in a given vertical measurement array object, but not both.
data.VerticalMeasurements[].VerticalReferenceID|string|The reference point from which the relative vertical measurement is made. This is only populated if the measurement has no VerticalCRSID specified. The value entered must be the VerticalMeasurementID for another vertical measurement array object in this resource, and as a chain of measurements, they must resolve ultimately to a Vertical CRS. It is expected that a VerticalCRSID or a VerticalReferenceID is provided in a given vertical measurement array object, but not both.
data.VerticalMeasurements[].VerticalMeasurementDescription|string|Text which describes a vertical measurement in detail.

### `osdu:wks:work-product-component--WellboreMarkerSet:1.0.0` (as WPC Example)

Traditionally WellboreMarkerSet only carried a pointer `VerticalReferenceID`. When loading data (
work-product-components)
it was assumed that all required vertical references were already recorded with the `Wellbore` so that the references
could be established.

If this is not the case the Wellbore instance must be augmented prior to loading the work-product-components with new
vertical references.

To overcome this the work-product-components change to include a `AbstractFacilityVerticalMeasurement` named
`VerticalMeasurement` replacing the `VerticalMeasurementID`. References to Wellbore VerticalMeasurements[] are still
possible via data.`VerticalMeasurement.VerticalMeasurementID`.

Cumulative Name|Parent Type|Value Type|Description
---------------|-----------|----------|-----------
data.VerticalMeasurement.EffectiveDateTime|string|The date and time at which a vertical measurement instance becomes effective.
data.VerticalMeasurement.VerticalMeasurement|number|The value of the elevation or depth. Depth is positive downwards from a vertical reference or geodetic datum along a path, which can be vertical; elevation is positive upwards from a geodetic datum along a vertical path. Either can be negative.
data.VerticalMeasurement.TerminationDateTime|string|The date and time at which a vertical measurement instance is no longer in effect.
data.VerticalMeasurement.VerticalMeasurementTypeID &rarr; [VerticalMeasurementType](../../../E-R/reference-data/VerticalMeasurementType.1.0.0.md)|string|Specifies the type of vertical measurement (TD, Plugback, Kickoff, Drill Floor, Rotary Table...).
data.VerticalMeasurement.VerticalMeasurementPathID &rarr; [VerticalMeasurementPath](../../../E-R/reference-data/VerticalMeasurementPath.1.0.0.md)|string|Specifies Measured Depth, True Vertical Depth, or Elevation. key)
data.VerticalMeasurement.VerticalMeasurementSourceID &rarr; [VerticalMeasurementSource](../../../E-R/reference-data/VerticalMeasurementSource.1.0.0.md)|string|Specifies Driller vs Logger.
data.VerticalMeasurement.WellboreTVDTrajectoryID &rarr; [WellboreTrajectory](../../../E-R/work-product-component/WellboreTrajectory.1.0.0.md)|string|Specifies what directional survey or wellpath was used to calculate the TVD.
data.VerticalMeasurement.VerticalMeasurementUnitOfMeasureID &rarr; [UnitOfMeasure](../../../E-R/reference-data/UnitOfMeasure.1.0.0.md)|string|The unit of measure for the vertical measurement. If a unit of measure and a vertical CRS are provided, the unit of measure provided is taken over the unit of measure from the CRS.
data.VerticalMeasurement.VerticalCRSID &rarr; [CoordinateReferenceSystem](../../../E-R/reference-data/CoordinateReferenceSystem.1.0.0.md)|string|A vertical coordinate reference system defines the origin for height or depth values. It is expected that either VerticalCRSID or VerticalReferenceID reference is provided in a given vertical measurement array object, but not both.
data.VerticalMeasurement.VerticalReferenceID|string|The reference point from which the relative vertical measurement is made. This is only populated if the measurement has no VerticalCRSID specified. The value entered must be the VerticalMeasurementID for another vertical measurement array object in this resource, and as a chain of measurements, they must resolve ultimately to a Vertical CRS. It is expected that a VerticalCRSID or a VerticalReferenceID is provided in a given vertical measurement array object, but not both.
data.VerticalMeasurement.VerticalMeasurementDescription|string|Text which describes a vertical measurement in detail.

### Scope of `VerticalMeasurementPathID`

The `VerticalMeasurementPathID` property carries the notion of a direction. Examples:

* `VerticalMeasurementPath:ELEV` is an Elevation positive upwards (a height),
* `VerticalMeasurementPath:TVD` is True Vertical Depth positive downwards (a depth).

The direction only applies to the `VerticalMeasurement`. It does not apply to the data referring to this
`AbstractFacilityVerticalMeasurement`.

# Examples

The examples are based on the appendix C in
[Geomatics Conceptual Technical Solutions Architecture draft](https://gitlab.opengroup.org/osdu/subcommittees/ea/projects/geomatics/docs/-/blob/master/Design%20Documents/TechnicalSolutionArchitecture/Geomatics_Conceptual_Technical_Solution_Architecture_DRAFT.docx0)
. Courtesy Bert Kampes.

## Offshore Example

![Offshore Example](pics/OffshoreExample.png)

### Records

* [Well](Records/WellOffshore.json) only keeps the shared references, in this case only the MSL reference. The internal
  ID is `MSL EPSG:5714`
  The [`VerticalCRS::EPSG::5714`](Records/WellOffshore.json#L12) id refers to a CoordinateReferenceSystem record
  describing Mean Sea Level Height reference surface.
* [Wellbore](Records/WellboreOffshore.json)
  contains a list of vertical depths, some of them reusable by work-product-components.
    1. The root element is
       [`MSL EPSG:5714`](Records/WellboreOffshore.json#L10), which represents the Mean Sea Level height reference.
    1. Drill floor is represented with [`DF 25 m`](Records/WellboreOffshore.json#L17).
    1. Seafloor is represented with [`SF 76.5 m`](Records/WellboreOffshore.json#L25).
    1. TVDSS is represented with [`TD TVDVRS`](Records/WellboreOffshore.json#L33).
    1. TD from DF is represented with [`TD TVDZDP`](Records/WellboreOffshore.json#L41).
* [WellboreMarkerSet](Records/WellboreMarkerOffshoreReferencingWellboreVR.json#L7)
  a well marker set, which refers through the parent `Wellbore` to the
  [`DF 25 m`](Records/WellboreOffshore.json#L17)
  named element in the `VerticalMeasurements` array.
* [WellboreMarkerSet](Records/WellboreMarkerOffshoreStandaloneVR.json)
  a well marker set, which is independent of the parent `Wellbore`'s `VerticalMeasurements` array. Instead, it contains
  a [different vertical reference point](Records/WellboreMarkerOffshoreStandaloneVR.json#L7) - with the same vertical
  position as in the previous example.

<details>

<summary markdown="span">Well offshore example record</summary>

<OsduImportJSON>[Well offshore example record](Records/WellOffshore.json)</OsduImportJSON>

```json
{
  "id": "partition-id:master-data--Well:WellOffshore-1",
  "kind": "osdu:wks:master-data--Well:1.0.0",
  "data": {
    "FacilityTypeID": "partition-id:reference-data--FacilityType:Well:",
    "VerticalMeasurements": [
      {
        "VerticalMeasurementID": "MSL EPSG:5714",
        "VerticalMeasurement": 0,
        "VerticalMeasurementTypeID": "partition-id:reference-data--VerticalMeasurementType:MSL:",
        "VerticalMeasurementPathID": "partition-id:reference-data--VerticalMeasurementPath:ELEV:",
        "VerticalCRSID": "partition-id:reference-data--CoordinateReferenceSystem:VerticalCRS::EPSG::5714:"
      }
    ]
  },
  "meta": [
    {
      "kind": "Unit",
      "name": "m",
      "persistableReference": "{\"abcd\":{\"a\":0.0,\"b\":1.0,\"c\":1.0,\"d\":0.0},\"symbol\":\"m\",\"baseMeasurement\":{\"ancestry\":\"L\",\"type\":\"UM\"},\"type\":\"UAD\"}",
      "unitOfMeasureID": "partition_id:reference-data--UnitOfMeasure:m:",
      "propertyNames": [
        "VerticalMeasurements[].VerticalMeasurement"
      ]
    }
  ],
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
  }
}
```

</details>

<details>

<summary markdown="span">Well offshore schema fragment example with <code>VerticalCRS::EPSG::5714</code> VerticalCRSID</summary>

<OsduImportJSON>[Well offshore example, Full record](Records/WellOffshore.json#only.data.VerticalMeasurements[0].VerticalCRSID)</OsduImportJSON>

```json
{
  "data": {
    "VerticalMeasurements": {
      "VerticalCRSID": "partition-id:reference-data--CoordinateReferenceSystem:VerticalCRS::EPSG::5714:"
    }
  }
}
```

</details>

<details>

<summary markdown="span">Wellbore offshore example record</summary>

<OsduImportJSON>[Wellbore offshore example record](Records/WellboreOffshore.json)</OsduImportJSON>

```json
{
  "id": "partition-id:master-data--Wellbore:WellboreOffshore-1",
  "kind": "osdu:wks:master-data--Wellbore:1.0.0",
  "data": {
    "FacilityTypeID": "partition-id:reference-data--FacilityType:Wellbore:",
    "WellID": "partition-id:master-data--Well:WellOffshore-1:",
    "SequenceNumber": 1,
    "VerticalMeasurements": [
      {
        "VerticalMeasurementID": "MSL EPSG:5714",
        "VerticalMeasurement": 0,
        "VerticalMeasurementTypeID": "partition-id:reference-data--VerticalMeasurementType:MSL:",
        "VerticalMeasurementPathID": "partition-id:reference-data--VerticalMeasurementPath:ELEV:",
        "VerticalCRSID": "partition-id:reference-data--CoordinateReferenceSystem:VerticalCRS::EPSG::5714:"
      },
      {
        "VerticalMeasurementID": "DF 25 m",
        "VerticalMeasurement": 25.0,
        "VerticalMeasurementUnitOfMeasureID": "partition-id:reference-data--UnitOfMeasure:m:",
        "VerticalMeasurementTypeID": "partition-id:reference-data--VerticalMeasurementType:DL:",
        "VerticalMeasurementPathID": "partition-id:reference-data--VerticalMeasurementPath:ELEV:",
        "VerticalReferenceID": "MSL EPSG:5714"
      },
      {
        "VerticalMeasurementID": "SF 76.5 m",
        "VerticalMeasurement": 76.5,
        "VerticalMeasurementUnitOfMeasureID": "partition-id:reference-data--UnitOfMeasure:m:",
        "VerticalMeasurementTypeID": "partition-id:reference-data--VerticalMeasurementType:MLS:",
        "VerticalMeasurementPathID": "partition-id:reference-data--VerticalMeasurementPath:TVD:",
        "VerticalReferenceID": "MSL EPSG:5714"
      },
      {
        "VerticalMeasurementID": "TD TVDVRS",
        "VerticalMeasurement": 1300.0,
        "VerticalMeasurementUnitOfMeasureID": "partition-id:reference-data--UnitOfMeasure:m:",
        "VerticalMeasurementTypeID": "partition-id:reference-data--VerticalMeasurementType:TD:",
        "VerticalMeasurementPathID": "partition-id:reference-data--VerticalMeasurementPath:TVD:",
        "VerticalReferenceID": "MSL EPSG:5714"
      },
      {
        "VerticalMeasurementID": "TD TVDZDP",
        "VerticalMeasurement": 1325.0,
        "VerticalMeasurementUnitOfMeasureID": "partition-id:reference-data--UnitOfMeasure:m:",
        "VerticalMeasurementTypeID": "partition-id:reference-data--VerticalMeasurementType:TD:",
        "VerticalMeasurementPathID": "partition-id:reference-data--VerticalMeasurementPath:TVD:",
        "VerticalReferenceID": "DF 25 m"
      }
    ]
  },
  "meta": [
    {
      "kind": "Unit",
      "name": "m",
      "persistableReference": "{\"abcd\":{\"a\":0.0,\"b\":1.0,\"c\":1.0,\"d\":0.0},\"symbol\":\"m\",\"baseMeasurement\":{\"ancestry\":\"L\",\"type\":\"UM\"},\"type\":\"UAD\"}",
      "unitOfMeasureID": "partition_id:reference-data--UnitOfMeasure:m:",
      "propertyNames": [
        "VerticalMeasurements[].VerticalMeasurement"
      ]
    }
  ],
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
  }
}
```

</details>

<details>

<summary markdown="span">Wellbore offshore schema fragment example with <code>MSL EPSG:5714</code> as the Mean Sea Level height reference for the VerticalMeasurementID</summary>

<OsduImportJSON>[Wellbore offshore example, Full record](Records/WellboreOffshore.json#only.data.VerticalMeasurements[0].VerticalMeasurementID)</OsduImportJSON>

```json
{
  "data": {
    "VerticalMeasurements": {
      "VerticalMeasurementID": "MSL EPSG:5714"
    }
  }
}
```

</details>

<details>

<summary markdown="span">Wellbore offshore schema fragment example with <code>DF 25 m</code> as the Drill floor for the VerticalMeasurementID</summary>

<OsduImportJSON>[Wellbore offshore example, Full record](Records/WellboreOffshore.json#only.data.VerticalMeasurements[1].VerticalMeasurementID)</OsduImportJSON>

```json
{
  "data": {
    "VerticalMeasurements": {
      "VerticalMeasurementID": "DF 25 m"
    }
  }
}
```

</details>

<details>

<summary markdown="span">Wellbore offshore schema fragment example with <code>SF 76.5 m</code> as the Seafloor for the VerticalMeasurementID</summary>

<OsduImportJSON>[Wellbore offshore example, Full record](Records/WellboreOffshore.json#only.data.VerticalMeasurements[2].VerticalMeasurementID)</OsduImportJSON>

```json
{
  "data": {
    "VerticalMeasurements": {
      "VerticalMeasurementID": "SF 76.5 m"
    }
  }
}
```

</details>

<details>

<summary markdown="span">Wellbore offshore schema fragment example with <code>TD TVDVRS</code> as the TVDSS for the VerticalMeasurementID</summary>

<OsduImportJSON>[Wellbore offshore example, Full record](Records/WellboreOffshore.json#only.data.VerticalMeasurements[3].VerticalMeasurementID)</OsduImportJSON>

```json
{
  "data": {
    "VerticalMeasurements": {
      "VerticalMeasurementID": "TD TVDVRS"
    }
  }
}
```

</details>

<details>

<summary markdown="span">Wellbore offshore schema fragment example with <code>TD TVDZDP</code> as the TD from DF for the VerticalMeasurementID</summary>

<OsduImportJSON>[Wellbore offshore example, Full record](Records/WellboreOffshore.json#only.data.VerticalMeasurements[4].VerticalMeasurementID)</OsduImportJSON>

```json
{
  "data": {
    "VerticalMeasurements": {
      "VerticalMeasurementID": "TD TVDZDP"
    }
  }
}
```

</details>

<details>

<summary markdown="span">WellboreMarkerSet offshore schema fragment example, which refers through the parent <code>`Wellbore`</code> to the to the <code>DF 25 m</code> named element in the <code>VerticalMeasurements</code> array</summary>

<OsduImportJSON>[WellboreMarkerSet offshore example, Full record](Records/WellboreMarkerOffshoreReferencingWellboreVR.json#only.data.VerticalMeasurement.VerticalReferenceID)</OsduImportJSON>

```json
{
  "data": {
    "VerticalMeasurement": {
      "VerticalReferenceID": "DF 25 m"
    }
  }
}
```

</details>

<details>

<summary markdown="span">WellboreMarkerSet offshore schema fragment example with different vertical reference point</summary>

<OsduImportJSON>[WellboreMarkerSet offshore example, Full record](Records/WellboreMarkerOffshoreStandaloneVR.json#only.data.VerticalMeasurement.VerticalMeasurement)</OsduImportJSON>

```json
{
  "data": {
    "VerticalMeasurement": {
      "VerticalMeasurement": 27.5
    }
  }
}
```

</details>

### Vertical Reference Chains

The following chains are constructed:

1. [`DF 25 m`](Records/WellboreOffshore.json#L18) &rarr; [`MSL EPSG:5714`](Records/WellboreOffshore.json#L10)
1. [`SF 76.5 m`](Records/WellboreOffshore.json#L26) &rarr; [`MSL EPSG:5714`](Records/WellboreOffshore.json#L10) - this
   is an invented number, not found in the figure above
1. [`TD TVDVRS`](Records/WellboreOffshore.json#L34) &rarr; [`MSL EPSG:5714`](Records/WellboreOffshore.json#L10) - Total
   Depth TVD below MSL
1. [`TD TVDZDP`](Records/WellboreOffshore.json#L42) &rarr; [`DF 25 m`](Records/WellboreOffshore.json#L17)
   &rarr; [`MSL EPSG:5714`](Records/WellboreOffshore.json#L10) - Total Depth TVD below DF

<details>

<summary markdown="span">Wellbore offshore schema fragment example with <code>DF 25 m</code> Drill floor and <code>MSL EPSG:5714</code> Mean Sea Level height reference chain</summary>

<OsduImportJSON>[Wellbore offshore example, Full record](Records/WellboreOffshore.json#only.data.VerticalMeasurements[1])</OsduImportJSON>

```json
{
  "data": {
    "VerticalMeasurements": [
      {
        "VerticalMeasurementID": "DF 25 m",
        "VerticalMeasurement": 25.0,
        "VerticalMeasurementUnitOfMeasureID": "partition-id:reference-data--UnitOfMeasure:m:",
        "VerticalMeasurementTypeID": "partition-id:reference-data--VerticalMeasurementType:DL:",
        "VerticalMeasurementPathID": "partition-id:reference-data--VerticalMeasurementPath:ELEV:",
        "VerticalReferenceID": "MSL EPSG:5714"
      }
    ]
  }
}
```

</details>

<details>

<summary markdown="span">Wellbore offshore schema fragment example with <code>SF 76.5 m</code> Seafloor and <code>MSL EPSG:5714</code> Mean Sea Level height reference chain</summary>

<OsduImportJSON>[Wellbore offshore example, Full record](Records/WellboreOffshore.json#only.data.VerticalMeasurements[2])</OsduImportJSON>

```json
{
  "data": {
    "VerticalMeasurements": [
      {
        "VerticalMeasurementID": "SF 76.5 m",
        "VerticalMeasurement": 76.5,
        "VerticalMeasurementUnitOfMeasureID": "partition-id:reference-data--UnitOfMeasure:m:",
        "VerticalMeasurementTypeID": "partition-id:reference-data--VerticalMeasurementType:MLS:",
        "VerticalMeasurementPathID": "partition-id:reference-data--VerticalMeasurementPath:TVD:",
        "VerticalReferenceID": "MSL EPSG:5714"
      }
    ]
  }
}
```

</details>

<details>

<summary markdown="span">Wellbore offshore schema fragment example with <code>TD TVDVRS</code> TVDSS and <code>MSL EPSG:5714</code> Mean Sea Level height reference chain</summary>

<OsduImportJSON>[Wellbore offshore example, Full record](Records/WellboreOffshore.json#only.data.VerticalMeasurements[3])</OsduImportJSON>

```json
{
  "data": {
    "VerticalMeasurements": [
      {
        "VerticalMeasurementID": "TD TVDVRS",
        "VerticalMeasurement": 1300.0,
        "VerticalMeasurementUnitOfMeasureID": "partition-id:reference-data--UnitOfMeasure:m:",
        "VerticalMeasurementTypeID": "partition-id:reference-data--VerticalMeasurementType:TD:",
        "VerticalMeasurementPathID": "partition-id:reference-data--VerticalMeasurementPath:TVD:",
        "VerticalReferenceID": "MSL EPSG:5714"
      }
    ]
  }
}
```

</details>

<details>

<summary markdown="span">Wellbore offshore schema fragment example with <code>TD TVDZDP</code> TD from DF and <code>DF 25 m</code> Drill Floor and <code>MSL EPSG:5714</code> Mean Sea Level height reference chain</summary>

<OsduImportJSON>[Wellbore offshore example, Full record](Records/WellboreOffshore.json#only.data.VerticalMeasurements[4])</OsduImportJSON>

```json
{
  "data": {
    "VerticalMeasurements": [
      {
        "VerticalMeasurementID": "TD TVDZDP",
        "VerticalMeasurement": 1325.0,
        "VerticalMeasurementUnitOfMeasureID": "partition-id:reference-data--UnitOfMeasure:m:",
        "VerticalMeasurementTypeID": "partition-id:reference-data--VerticalMeasurementType:TD:",
        "VerticalMeasurementPathID": "partition-id:reference-data--VerticalMeasurementPath:TVD:",
        "VerticalReferenceID": "DF 25 m"
      }
    ]
  }
}
```

</details>

## Onshore Example

![Onshore Example](pics/OnshoreExample.png)

### Records

* [Well](Records/WellOnshore.json) only keeps the shared references, in this case only the MSL reference and Ground
  Level. The internal IDs are `NAVD88 EPSG:5703` and `GL 984.3 ft`. The `VerticalCRS:EPSG:5703` id refers to a
  CoordinateReferenceSystem record describing Mean Sea Level Height for the North American Vertical Datum of 1988 (
  vertical reference surface VRS in the figure above). <br> `GL 984.3 ft` is defining the well's reference point WRP.
  This reference is also expressed as absolute reference.
* [Wellbore](Records/WellboreOffshore.json) contains a list of vertical depths, some of them reusable by
  work-product-components.
    1. The root element is [`NAVD88 EPSG:5703`](Records/WellboreOnshore.json#L11), which represents the NADV88 height
       reference as in the parent well (VRS in the figure above).
    1. Ground Level [`GL 300 m`](Records/WellboreOnshore.json#L19) (WRP in the figure above).
    1. Rotary Table [`RT 10 m`](Records/WellboreOnshore.json#L27) (ZDP in the figure above).
    1. TD from VRS [`TD TVDVRS`](Records/WellboreOnshore.json#L35).
    1. TD from RT [`TD TVDZDP`](Records/WellboreOnshore.json#L43).

<details>

<summary markdown="span">Well onshore example record</summary>

<OsduImportJSON>[Well onshore example record](Records/WellOnshore.json)</OsduImportJSON>

```json
{
  "id": "partition-id:master-data--Well:WellOnshore-1",
  "kind": "osdu:wks:master-data--Well:1.0.0",
  "data": {
    "FacilityTypeID": "partition-id:reference-data--FacilityType:Well:",
    "VerticalMeasurements": [
      {
        "VerticalMeasurementID": "NAVD88 EPSG:5703",
        "VerticalMeasurement": 0,
        "VerticalMeasurementUnitOfMeasureID": "partition-id:reference-data--UnitOfMeasure:Energistics:m:",
        "VerticalMeasurementTypeID": "partition-id:reference-data--VerticalMeasurementType:MSL:",
        "VerticalMeasurementPathID": "partition-id:reference-data--VerticalMeasurementPath:ELEV:",
        "VerticalCRSID": "partition-id:reference-data--CoordinateReferenceSystem:VerticalCRS::EPSG::5703:"
      },
      {
        "VerticalMeasurementID": "GL 984.3 ft",
        "VerticalMeasurement": 984.3,
        "VerticalMeasurementUnitOfMeasureID": "partition-id:reference-data--UnitOfMeasure:Energistics:ft:",
        "VerticalMeasurementTypeID": "partition-id:reference-data--VerticalMeasurementType:GL:",
        "VerticalMeasurementPathID": "partition-id:reference-data--VerticalMeasurementPath:ELEV:",
        "VerticalCRSID": "partition-id:reference-data--CoordinateReferenceSystem:VerticalCRS::EPSG::5703:"
      }
    ]
  },
  "meta": [
    {
      "kind": "Unit",
      "name": "m",
      "persistableReference": "{\"abcd\":{\"a\":0.0,\"b\":1.0,\"c\":1.0,\"d\":0.0},\"symbol\":\"m\",\"baseMeasurement\":{\"ancestry\":\"L\",\"type\":\"UM\"},\"type\":\"UAD\"}",
      "unitOfMeasureID": "partition_id:reference-data--UnitOfMeasure:m:",
      "propertyNames": [
        "VerticalMeasurements[].VerticalMeasurement"
      ]
    }
  ],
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
  }
}
```

</details>

<details>

<summary markdown="span">Wellbore onshore schema fragment example with <code>NAVD88 EPSG:5703</code> NADV88 height reference as in the parent well</summary>

<OsduImportJSON>[Wellbore onshore example record](Records/WellboreOnshore.json#only.data.VerticalMeasurements[0].VerticalMeasurement)</OsduImportJSON>

```json
{
  "data": {
    "VerticalMeasurements": {
      "VerticalMeasurement": 0
    }
  }
}
```

</details>

<details>

<summary markdown="span">Wellbore onshore schema fragment example with <code>GL 300 m</code> Ground Level</summary>

<OsduImportJSON>[Wellbore onshore example record](Records/WellboreOnshore.json#only.data.VerticalMeasurements[1].VerticalMeasurement)</OsduImportJSON>

```json
{
  "data": {
    "VerticalMeasurements": {
      "VerticalMeasurement": 300.0
    }
  }
}
```

</details>

<details>

<summary markdown="span">Wellbore onshore schema fragment example with <code>RT 10 m</code> Rotary Table</summary>

<OsduImportJSON>[Wellbore onshore example record](Records/WellboreOnshore.json#only.data.VerticalMeasurements[2].VerticalMeasurement)</OsduImportJSON>

```json
{
  "data": {
    "VerticalMeasurements": {
      "VerticalMeasurement": 10.0
    }
  }
}
```

</details>

<details>

<summary markdown="span">Wellbore onshore schema fragment example with <code>TD TVDVRS</code> TD from VRS</summary>

<OsduImportJSON>[Wellbore onshore example record](Records/WellboreOnshore.json#only.data.VerticalMeasurements[3].VerticalMeasurement)</OsduImportJSON>

```json
{
  "data": {
    "VerticalMeasurements": {
      "VerticalMeasurement": 1200.0
    }
  }
}
```

</details>

<details>

<summary markdown="span">Wellbore onshore schema fragment example with <code>TD TVDZDP</code> TD from RT</summary>

<OsduImportJSON>[Wellbore onshore example record](Records/WellboreOnshore.json#only.data.VerticalMeasurements[4].VerticalMeasurement)</OsduImportJSON>

```json
{
  "data": {
    "VerticalMeasurements": {
      "VerticalMeasurement": 1510.0
    }
  }
}
```

</details>

### Vertical Reference Chains

1. [`RT 10 m`](Records/WellboreOnshore.json#L27) &rarr; [`GL 300 m`](Records/WellboreOnshore.json#L19)
   &rarr; absolutely referencing CRS `EPSG:5703`
1. [`TD TVDVRS`](Records/WellboreOnshore.json#L35) &rarr; [`NAVD88 EPSG:5703`](Records/WellboreOnshore.json#L11) - TVDSS
1. [`TD TVDZDP`](Records/WellboreOnshore.json#L43) &rarr; [`RT 10 m`](Records/WellboreOnshore.json#L27) &rarr;
   [`NAVD88 EPSG:5703`](Records/WellboreOnshore.json#L11) - Total Depth TVD below RT

<details>

<summary markdown="span">Wellbore onshore schema fragment example with <code>RT 10 m</code> Rotary Table and <code>GL 300 m</code> Ground Level chain</summary>

<OsduImportJSON>[Wellbore onshore example record](Records/WellboreOnshore.json#only.data.VerticalMeasurements[2])</OsduImportJSON>

```json
{
  "data": {
    "VerticalMeasurements": [
      {
        "VerticalMeasurementID": "RT 10 m",
        "VerticalMeasurement": 10.0,
        "VerticalMeasurementUnitOfMeasureID": "partition-id:reference-data--UnitOfMeasure:m:",
        "VerticalMeasurementTypeID": "partition-id:reference-data--VerticalMeasurementType:RT:",
        "VerticalMeasurementPathID": "partition-id:reference-data--VerticalMeasurementPath:ELEV:",
        "VerticalReferenceID": "GL 300 m"
      }
    ]
  }
}
```

</details>

<details>

<summary markdown="span">Wellbore onshore schema fragment example with <code>TD TVDVRS</code> TVDSS and <code>NAVD88 EPSG:5703</code> NADV88 height reference as
in the parent well chain</summary>

<OsduImportJSON>[Wellbore onshore example record](Records/WellboreOnshore.json#only.data.VerticalMeasurements[3])</OsduImportJSON>

```json
{
  "data": {
    "VerticalMeasurements": [
      {
        "VerticalMeasurementID": "TD TVDVRS",
        "VerticalMeasurement": 1200.0,
        "VerticalMeasurementUnitOfMeasureID": "partition-id:reference-data--UnitOfMeasure:m:",
        "VerticalMeasurementTypeID": "partition-id:reference-data--VerticalMeasurementType:TD:",
        "VerticalMeasurementPathID": "partition-id:reference-data--VerticalMeasurementPath:TVD:",
        "VerticalReferenceID": "NAVD88 EPSG:5703"
      }
    ]
  }
}
```

</details>

<details>

<summary markdown="span">Wellbore onshore schema fragment example with <code>TD TVDZDP</code> TD from RT and <code>RT 10 m</code> Rotary Table and <code>NAVD88 EPSG:5703</code> NADV88 height reference as in the parent well chain</summary>

<OsduImportJSON>[Wellbore onshore example record](Records/WellboreOnshore.json#only.data.VerticalMeasurements[4])</OsduImportJSON>

```json
{
  "data": {
    "VerticalMeasurements": [
      {
        "VerticalMeasurementID": "TD TVDZDP",
        "VerticalMeasurement": 1510.0,
        "VerticalMeasurementUnitOfMeasureID": "partition-id:reference-data--UnitOfMeasure:m:",
        "VerticalMeasurementTypeID": "partition-id:reference-data--VerticalMeasurementType:TD:",
        "VerticalMeasurementPathID": "partition-id:reference-data--VerticalMeasurementPath:TVD:",
        "VerticalReferenceID": "RT 10 m"
      }
    ]
  }
}
```

</details>
