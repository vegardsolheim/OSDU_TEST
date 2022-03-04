<a name="TOC"></a>

[[_TOC_]]

# Rock Sample Analysis, Kentish Knock South 1

The examples are built based on the [Kentish_Knock_South_1_WCR_Basic_Data_Rev_0.pdf](https://gitlab.opengroup.org/osdu/subcommittees/data-def/projects/Petrophysics/docs/-/blob/master/Design%20Documents/Kentish%20Knock%20South%201%20-%20Example%20Well/Kentish_Knock_South_1_WCR_Basic_Data_Rev_0.pdf)
located int the Petrophysics work-stream repository in the OSDU Member GitLab.

![Illustrations/KKS1-location.png](Illustrations/KKS1-location.png)

## Example records

### Well

&rarr; [`master-data--Well` record](./master-data/well-kks1.json) with surface location from report page 217.

### Wellbore

&rarr; [`master-data--Wellbore` record](./master-data/wellbore-kks1.json) with bottom hole location from report page 12.

### Cores

Please refer to the Core schema [documentation master-data--Coring:1.0.0](../../../E-R/master-data/Coring.1.0.0.md). 

#### Vertical References and Depths

The schema does not qualify the kind of depth in the property names, e.g. `TopDepth`, `BottomDepth`. The details are
defined with the `data.VerticalMeasurement` property. In this structure the `VerticalMeasurementPathID` (typically `MD`
and assumed if absent) and `VerticalMeasurementSourceID` are defined to provide the required context to the depth
values. This pattern is used throughout the subdomain of Core, RockSample and RockSampleAnalysis. An example is
provided with this Core record fragment:

<details>

<summary markdown="span">Core, <code>VerticalMeasurement</code> example.</summary>

<OsduImportJSON>[Core 1, Full record](./master-data/Core-kks1-1.json#only.data.VerticalMeasurement)</OsduImportJSON>

```json
{
  "data": {
    "VerticalMeasurement": {
      "VerticalReferenceID": "ZDP",
      "VerticalMeasurement": 0.0,
      "VerticalMeasurementPathID": "partition-id:reference-data--VerticalMeasurementPath:MD:",
      "VerticalMeasurementSourceID": "partition-id:reference-data--VerticalMeasurementSource:DRL:",
      "VerticalMeasurementDescription": "Same vertical reference as wellbore ZDP, Measured Depth, Drillers Depth."
    }
  }
}
```
</details>

Translated this means:

1. The depth values are referring to the Wellbore's vertical measurement "ZDP" (`"VerticalReferenceID": "ZDP"`).
2. There is no shift (`"VerticalMeasurement": 0.0`), the depth values directly refer to "ZDP"
3. The depth values are in Driller's
   depth (`"VerticalMeasurementSourceID": "partition-id:reference-data--VerticalMeasurementSource:DRL:"`)
4. It is good practice summarising this in the `VerticalMeasurementDescription` for human consumption.

#### Core 1

&rarr; [`master-data--Coring` Core 1](./master-data/Core-kks1-1.json) report page 182 with sections from core inventory page 466.

<details>

<summary markdown="span">Core 1 with 18 m section parameters.</summary>

<OsduImportJSON>[Core 3, Full record](./master-data/Core-kks1-1.json#only.data.ServiceCompanyID|Name|TopDepth|BottomDepth|RunNumber|CoreDiameter|CoringFluidTypeID|ConventionalCoring)</OsduImportJSON>

```json
{
  "data": {
    "ServiceCompanyID": "partition-id:master-data--Organisation:Baker_Hughes_Inteq_BHI:",
    "Name": "KKS1 Core #1",
    "TopDepth": 2413.0,
    "BottomDepth": 2431.0,
    "RunNumber": 1,
    "CoreDiameter": 5.125,
    "CoringFluidTypeID": "partition-id:reference-data--CoringFluidType:OilBased:",
    "ConventionalCoring": {
      "CoreTypeID": "partition-id:reference-data--ConventionalCoreType:CONV:",
      "IsOriented": false,
      "CoreBarrelSize": 6.25,
      "CoreSections": [
        {
          "CoreSectionID": "1A",
          "RecoveredAmount": 0.6783,
          "RecoveryDate": "2012-12-19T12:00:00.00+08:00",
          "TopDepth": 2413.0,
          "BottomDepth": 2414.0
        },
        {
          "CoreSectionID": "1B",
          "RecoveredAmount": 0.6783,
          "RecoveryDate": "2012-12-19T12:00:00.00+08:00",
          "TopDepth": 2414.0,
          "BottomDepth": 2414.5
        },
        {
          "CoreSectionID": "1C",
          "RecoveredAmount": 0.6783,
          "RecoveryDate": "2012-12-19T12:00:00.00+08:00",
          "TopDepth": 2414.5,
          "BottomDepth": 2415.11
        },
        {
          "CoreSectionID": "2A",
          "RecoveredAmount": 0.6783,
          "RecoveryDate": "2012-12-19T12:00:00.00+08:00",
          "TopDepth": 2415.11,
          "BottomDepth": 2416.0
        },
        {
          "CoreSectionID": "2B",
          "RecoveredAmount": 0.6783,
          "RecoveryDate": "2012-12-19T12:00:00.00+08:00",
          "TopDepth": 2416.0,
          "BottomDepth": 2417.0
        },
        {
          "CoreSectionID": "2C",
          "RecoveredAmount": 0.6783,
          "RecoveryDate": "2012-12-19T12:00:00.00+08:00",
          "TopDepth": 2417.0,
          "BottomDepth": 2418.0
        },
        {
          "CoreSectionID": "2D",
          "RecoveredAmount": 0.6783,
          "RecoveryDate": "2012-12-19T12:00:00.00+08:00",
          "TopDepth": 2418.0,
          "BottomDepth": 2419.0
        },
        {
          "CoreSectionID": "2E",
          "RecoveredAmount": 0.6783,
          "RecoveryDate": "2012-12-19T12:00:00.00+08:00",
          "TopDepth": 2419.0,
          "BottomDepth": 2420.0
        },
        {
          "CoreSectionID": "2F",
          "RecoveredAmount": 0.6783,
          "RecoveryDate": "2012-12-19T12:00:00.00+08:00",
          "TopDepth": 2420.0,
          "BottomDepth": 2421.0
        },
        {
          "CoreSectionID": "2G",
          "RecoveredAmount": 0.6783,
          "RecoveryDate": "2012-12-19T12:00:00.00+08:00",
          "TopDepth": 2421.0,
          "BottomDepth": 2422.0
        },
        {
          "CoreSectionID": "3A",
          "RecoveredAmount": 0.6783,
          "RecoveryDate": "2012-12-19T12:00:00.00+08:00",
          "TopDepth": 2422.0,
          "BottomDepth": 2423.0
        },
        {
          "CoreSectionID": "3B",
          "RecoveredAmount": 0.6783,
          "RecoveryDate": "2012-12-19T12:00:00.00+08:00",
          "TopDepth": 2423.0,
          "BottomDepth": 2424.0
        },
        {
          "CoreSectionID": "3C",
          "RecoveredAmount": 0.6783,
          "RecoveryDate": "2012-12-19T12:00:00.00+08:00",
          "TopDepth": 2424.0,
          "BottomDepth": 2424.23
        },
        {
          "CoreSectionID": "4A",
          "RecoveredAmount": 0.6783,
          "RecoveryDate": "2012-12-19T12:00:00.00+08:00",
          "TopDepth": 2424.23,
          "BottomDepth": 2425.21
        }
      ]
    }
  }
}
```

</details>

#### Core 2

&rarr; [`master-data--Coring` Core 2](./master-data/Core-kks1-2.json) report page 193 with sections from core inventory page 465.

#### Core 3

&rarr; [`master-data--Coring` Core 3](./master-data/Core-kks1-3.json) report page 204 with sections from core inventory page 465, 466.

<details>

<summary markdown="span">Core 3 with CoreSections element 1B.</summary>

<OsduImportJSON>[Core 3, Full record](./master-data/Core-kks1-3.json#only.data.ConventionalCoring.CoreSections[1])</OsduImportJSON>

```json
{
  "data": {
    "ConventionalCoring": {
      "CoreSections": [
        {
          "CoreSectionID": "1B",
          "RecoveredAmount": 0.9516,
          "RecoveryDate": "2012-12-22T12:00:00.00+08:00",
          "TopDepth": 2451.0,
          "BottomDepth": 2452.0
        }
      ]
    }
  }
}
```

</details>

[Back to TOC](#TOC)

### RockSamples

In total 113 plugs were cut from the core slabs (see page 26 of the report).

#### Plug 10A

Please refer to the Core schema [documentation master-data--RockSample:1.0.0](../../../E-R/master-data/RockSample.1.0.0.md). 

Currently, there is only one RockSample created, an arbitrary "plug" taken out of the inventory of plugs, see page 467
in the report. The report does not identify a top and a bottom depth, neither a plug size. The `TopDepth`
and `BottomDepth` are set to the same value.

<details>

<summary markdown="span">Core 1, Plug Sample 10A data section</summary>

<OsduImportJSON>[Core 1, plug 10A, Full record](./master-data/RockSample-kks1-Core1-10A.json#only.data)</OsduImportJSON>

```json
{
  "data": {
    "TechnicalAssuranceID": "partition-id:reference-data--TechnicalAssuranceType:Certified:",
    "GeoContexts": [
      {
        "GeoPoliticalEntityID": "partition-id:master-data--GeoPoliticalEntity:3298:",
        "GeoTypeID": "partition-id:reference-data--GeoPoliticalEntityType:BlockID:"
      },
      {
        "BasinID": "partition-id:master-data--Basin:Carnarvon:",
        "GeoTypeID": "partition-id:reference-data--BasinType:PassiveMargin:"
      },
      {
        "BasinID": "partition-id:master-data--Field:Gorgon:",
        "GeoTypeID": "Field"
      }
    ],
    "SpatialLocation": {
      "CoordinateQualityCheckRemarks": [
        "Wgs84Coordinates copied from parent Wellbore ProjectedBottomHoleLocation."
      ],
      "Wgs84Coordinates": {
        "type": "FeatureCollection",
        "features": [
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                112.81362197200383,
                -19.781020115817476
              ]
            },
            "properties": {}
          }
        ]
      },
      "AppliedOperations": [
        "conversion from GDA_1994_MGA_Zone_49 to GCS_GDA_1994; 1 points converted",
        "transformation GCS_GDA_1994 to GCS_WGS_1984 using GDA_1994_To_WGS_1984; 1 points successfully transformed"
      ],
      "SpatialGeometryTypeID": "partition-id:reference-data--SpatialGeometryType:Point:"
    },
    "VersionCreationReason": "Example VersionCreationReason",
    "RockSampleIdentifier": "10A",
    "WellboreID": "partition-id:master-data--Wellbore:KKS1:",
    "CoringID": "partition-id:master-data--Coring:KKS1-Core-1:",
    "Name": "KKS1 Core #1, Sample 10A",
    "VerticalMeasurement": {
      "VerticalReferenceID": "ZDP",
      "VerticalMeasurement": 0.0,
      "VerticalMeasurementPathID": "partition-id:reference-data--VerticalMeasurementPath:MD:",
      "VerticalMeasurementSourceID": "partition-id:reference-data--VerticalMeasurementSource:DRL:",
      "VerticalMeasurementDescription": "Same vertical reference as wellbore ZDP, Measured Depth, Drillers Depth."
    },
    "SampleNo": "10A",
    "DataSource": "Kentish Knock South 1 Completion Report",
    "DesignatedSource": "Example DesignatedSource",
    "SampleTypeID": "partition-id:reference-data--RockSampleType:PLUG:",
    "TopDepth": 2423.26,
    "BottomDepth": 2423.26,
    "DigitAvailableIndicator": true,
    "SampleAmount": 1.5,
    "SampleAcquiredDate": "2012-12-19T12:00:00.00+08:00",
    "SampleStorageLocations": [
      {
        "StorageLocationDescription": "Example StorageLocationDescription",
        "StorageDate": "2020-02-13T09:13:15.55Z",
        "StorageFacilityID": "partition-id:master-data--RockStorageFacility:SomeUniqueRockStorageFacilityID:",
        "StorageOrganisationID": "partition-id:master-data--Organisation:SomeUniqueOrganisationID:"
      }
    ],
    "SampleRemarks": [
      {
        "RemarkObservationNo": 1,
        "Remark": "No remark",
        "DataSource": "Kentish Knock South 1 Completion Report"
      }
    ],
    "ExtensionProperties": {}
  }
}
```

</details>



[Back to TOC](#TOC)