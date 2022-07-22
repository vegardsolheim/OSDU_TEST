<a name="TOC"></a>

[[_TOC_]]

# Perforations

Here goes a user story involving the perf job and interval.

## Conceptual Model

![ConceptualModelPerforationJob and PerforationInterval.png](Illustrations/ConceptualModelPerforationJob-Interval.png)

## PerforationJob

[PerforationJob documentation](../../../E-R/master-data/PerforationJob.1.0.0.md)

The examples included here are partially incomplete - in particular when numbers 1234.5 appear. The same is true for
reference values, where often the first in the list is picked.

<details>

<summary markdown="span">PerforationJob:1.0.0 Example Record</summary>

<OsduImportJSON>[PerforationJob:1.0.0, full record](master-data/PerforationJob-Sample.json#only.data)</OsduImportJSON>

```json
{
  "data": {
    "ResourceHomeRegionID": "partition-id:reference-data--OSDURegion:AWSEastUSA:",
    "ResourceHostRegionIDs": [
      "partition-id:reference-data--OSDURegion:AWSEastUSA:"
    ],
    "ResourceCurationStatus": "partition-id:reference-data--ResourceCurationStatus:CREATED:",
    "ResourceLifecycleStatus": "partition-id:reference-data--ResourceLifecycleStatus:LOADING:",
    "ResourceSecurityClassification": "partition-id:reference-data--ResourceSecurityClassification:RESTRICTED:",
    "Source": "Example Data Source",
    "ExistenceKind": "partition-id:reference-data--ExistenceKind:Actual:",
    "NameAliases": [],
    "GeoContexts": [],
    "VersionCreationReason": "Example VersionCreationReason",
    "TechnicalAssuranceTypeID": "partition-id:reference-data--TechnicalAssuranceType:Certified:",
    "WellboreID": "partition-id:master-data--Wellbore:8816:",
    "Name": "My PerfJob",
    "VerticalMeasurement": {
      "VerticalMeasurement": 42.51,
      "VerticalMeasurementTypeID": "partition-id:reference-data--VerticalMeasurementType:RotaryTable:",
      "VerticalMeasurementPathID": "partition-id:reference-data--VerticalMeasurementPath:ELEV:",
      "VerticalMeasurementUnitOfMeasureID": "partition-id:reference-data--UnitOfMeasure:m:",
      "VerticalCRSID": "partition-id:reference-data--CoordinateReferenceSystem:Vertical:EPSG::5714:"
    },
    "WellboreTubularID": "partition-id:work-product-component--TubularAssembly:TubularAssembly-911bb71f-06ab-4deb-8e68-b8c9229dc76b:",
    "ContractorID": "partition-id:master-data--Organisation:Halliburton:",
    "ContractorSupervisor": "Joe Bloggs",
    "MethodID": "partition-id:reference-data--PerforationIntervalType:Abrasive-HP-FluidJet:",
    "ConveyedMethodID": "partition-id:reference-data--PerforationConveyedMethod:ElecLine:",
    "IsTractorUsed": true,
    "JobStartDateTime": "2022-04-18",
    "JobEndDateTime": "2022-04-19",
    "BottomHoleTemperature": 218.0,
    "SurfacePressureInitial": 14.5,
    "ReservoirTVD": 4500.0,
    "ReservoirPressureEstimated": 2300.0,
    "AnticipatedReservoirPressure": 2500.0,
    "AnnulusFluidTypeID": "partition-id:reference-data--AnnularFluidType:Mud:",
    "AnnulusFluidDensity": 9.8,
    "AnnulusFluidTopTVD": 200.0,
    "Underbalanced": false,
    "HydrostaticReservoirPressureDifference": 200.0,
    "FinalSurfacePressure": 1000.0,
    "SurfacePressureFinalDateTime": "2020-02-13T09:13:15.55Z",
    "AfterPillFluidLossRate": 0.0001,
    "PostJobFluidLossRate": 0.0001,
    "PillVolume": 10.0,
    "PillTypeID": "partition-id:reference-data--PerforationPillType:HydroxyethylCellulose:",
    "ReferenceLogDate": "2020-02-13T09:13:15.55Z",
    "ReferenceLogID": "partition-id:work-product-component--WellLog:WellLog-911bb71f-06ab-4deb-8e68-b8c9229dc76b:",
    "ReferenceLogDescription": "Example Reference Log Description",
    "PerfJobMDTop": 2312.0,
    "PerfJobMDBase": 2339.0,
    "PerfGrossIntervalLength": 27.0,
    "PerfNetIntervalLength": 5.0,
    "NoIntervals": 2,
    "TotalShots": 10,
    "ShotDensityAverage": 2,
    "CentralizationMethodID": "partition-id:reference-data--PerforationCentralizationMethodType:None:",
    "Comment": "Example Job Comments",
    "SpatialLocation": {
      "AsIngestedCoordinates": {
        "type": "AnyCrsFeatureCollection",
        "CoordinateReferenceSystemID": "partition-id:reference-data--CoordinateReferenceSystem:BoundProjected:EPSG::23031_EPSG::1133:",
        "persistableReferenceCrs": "{\"authCode\":{\"auth\":\"OSDU\",\"code\":\"23031001\"},\"lateBoundCRS\":{\"authCode\":{\"auth\":\"EPSG\",\"code\":\"23031\"},\"name\":\"ED_1950_UTM_Zone_31N\",\"type\":\"LBC\",\"ver\":\"PE_10_9_1\",\"wkt\":\"PROJCS[\\\"ED_1950_UTM_Zone_31N\\\",GEOGCS[\\\"GCS_European_1950\\\",DATUM[\\\"D_European_1950\\\",SPHEROID[\\\"International_1924\\\",6378388.0,297.0]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],PROJECTION[\\\"Transverse_Mercator\\\"],PARAMETER[\\\"False_Easting\\\",500000.0],PARAMETER[\\\"False_Northing\\\",0.0],PARAMETER[\\\"Central_Meridian\\\",3.0],PARAMETER[\\\"Scale_Factor\\\",0.9996],PARAMETER[\\\"Latitude_Of_Origin\\\",0.0],UNIT[\\\"Meter\\\",1.0],AUTHORITY[\\\"EPSG\\\",23031]]\"},\"name\":\"ED50 * DMA-mean / UTM zone 31N [23031,1133]\",\"singleCT\":{\"authCode\":{\"auth\":\"EPSG\",\"code\":\"1133\"},\"name\":\"ED_1950_To_WGS_1984_1\",\"type\":\"ST\",\"ver\":\"PE_10_9_1\",\"wkt\":\"GEOGTRAN[\\\"ED_1950_To_WGS_1984_1\\\",GEOGCS[\\\"GCS_European_1950\\\",DATUM[\\\"D_European_1950\\\",SPHEROID[\\\"International_1924\\\",6378388.0,297.0]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],GEOGCS[\\\"GCS_WGS_1984\\\",DATUM[\\\"D_WGS_1984\\\",SPHEROID[\\\"WGS_1984\\\",6378137.0,298.257223563]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],METHOD[\\\"Geocentric_Translation\\\"],PARAMETER[\\\"X_Axis_Translation\\\",-87.0],PARAMETER[\\\"Y_Axis_Translation\\\",-98.0],PARAMETER[\\\"Z_Axis_Translation\\\",-121.0],AUTHORITY[\\\"EPSG\\\",1133]]\"},\"type\":\"EBC\",\"ver\":\"PE_10_9_1\"}",
        "persistableReferenceUnitZ": "{\"scaleOffset\":{\"scale\":1.0,\"offset\":0.0},\"symbol\":\"m\",\"baseMeasurement\":{\"ancestry\":\"Length\",\"type\":\"UM\"},\"type\":\"USO\"}",
        "features": [
          {
            "type": "AnyCrsFeature",
            "properties": {},
            "geometry": {
              "type": "AnyCrsPoint",
              "coordinates": [
                622011.96,
                5910706.37
              ]
            }
          }
        ]
      },
      "Wgs84Coordinates": {
        "type": "FeatureCollection",
        "features": [
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                4.83073672457101,
                53.32956038067355
              ]
            },
            "properties": {}
          }
        ]
      },
      "AppliedOperations": [
        "conversion from ED_1950_UTM_Zone_31N to GCS_European_1950; 1 points converted",
        "transformation GCS_European_1950 to GCS_WGS_1984 using ED_1950_To_WGS_1984_1; 1 points successfully transformed"
      ]
    },
    "ExtensionProperties": {}
  }
}
```
</details>

## PerforationInterval

[PerforationInterval documentation](../../../E-R/master-data/PerforationInterval.1.0.0.md)

The examples included here are partially incomplete - in particular when numbers 1234.5 appear. The same is true for
reference values, where often the first in the list is picked.

<details>

<summary markdown="span">PerforationInterval:1.0.0 Example Record</summary>

<OsduImportJSON>[PerforationInterval:1.0.0, full record](master-data/PerforationInterval-Sample.json#only.data)</OsduImportJSON>

```json
{
  "data": {
    "ResourceHomeRegionID": "partition-id:reference-data--OSDURegion:AWSEastUSA:",
    "ResourceHostRegionIDs": [
      "partition-id:reference-data--OSDURegion:AWSEastUSA:"
    ],
    "ResourceCurationStatus": "partition-id:reference-data--ResourceCurationStatus:CREATED:",
    "ResourceLifecycleStatus": "partition-id:reference-data--ResourceLifecycleStatus:LOADING:",
    "ResourceSecurityClassification": "partition-id:reference-data--ResourceSecurityClassification:RESTRICTED:",
    "Source": "Example Data Source",
    "ExistenceKind": "partition-id:reference-data--ExistenceKind:Actual:",
    "NameAliases": [],
    "GeoContexts": [],
    "VersionCreationReason": "Example VersionCreationReason",
    "TechnicalAssuranceTypeID": "partition-id:reference-data--TechnicalAssuranceType:Certified:",
    "Name": "My PerfInterval",
    "WellboreID": "partition-id:master-data--Wellbore:8816:",
    "PerforationJobID": "partition-id:master-data--PerforationJob:PerforationSampleJobID:",
    "SequenceNumber": 2,
    "ClusterRefNo": 12345.6,
    "IntervalDateTime": "2020-02-13T09:13:15.55Z",
    "IntervalTypeID": "partition-id:reference-data--PerforationIntervalType:Abrasive-HP-FluidJet:",
    "VerticalMeasurement": {
      "VerticalMeasurement": 42.51,
      "VerticalMeasurementTypeID": "partition-id:reference-data--VerticalMeasurementType:RotaryTable:",
      "VerticalMeasurementPathID": "partition-id:reference-data--VerticalMeasurementPath:ELEV:",
      "VerticalMeasurementUnitOfMeasureID": "partition-id:reference-data--UnitOfMeasure:m:",
      "VerticalCRSID": "partition-id:reference-data--CoordinateReferenceSystem:Vertical:EPSG::5714:"
    },
    "IntervalTopMD": 2312.0,
    "IntervalBaseMD": 2317.0,
    "IntervalLength": 5,
    "WirelineDiameterTypeID": "partition-id:reference-data--PerforationIntervalWLSize:0.082:",
    "IntervalReasonTypeID": "partition-id:reference-data--PerforationIntervalReason:CementSqueeze:",
    "GunDiameter": 1.0,
    "GunCarrierManufacturerID": "partition-id:master-data--Organisation:ACME:",
    "GunCarrierTypeID": "partition-id:reference-data--PerforationGunCarrierType:HollowCarrier:",
    "GunCarrierModelID": "partition-id:reference-data--PerforationGunCarrierModel:38C-CleanPACK-HMX-HSD:",
    "GunCarrierCategoryTypeID": "partition-id:reference-data--PerforationGunCarrierCategory:Retrievable:",
    "GunCarrierPhasing": "partition-id:reference-data--PerforationGunPhasingType:20-deg:",
    "GunFiringHeadTypeID": "partition-id:reference-data--PerforationGunFiringHeadType:Hydraulic:",
    "GunMetallurgyTypeID": "partition-id:reference-data--PerforationGunMetallurgyType:JST110Q:",
    "ChargeManufacturerID": "partition-id:master-data--Organisation:ACME:",
    "ChargeTypeID": "partition-id:reference-data--PerforationGunChargeType:ResearchDepartmentCompositionX:",
    "ChargeShapeID": "partition-id:reference-data--PerforationGunChargeShape:DeepPenetrating:",
    "ChargeSize": "partition-id:reference-data--PerforationGunChargeSize:1:",
    "GunSwellDiameter": 1.2,
    "ShotDensity": 2,
    "EntranceHoleDiameter": 7.5,
    "PenetrationDepth": 0.4,
    "IsAdditionalShot": false,
    "Misfires": 0,
    "ReservoirTemperature": 210.0,
    "CasingCollarLocatorMD": 2105.0,
    "CCLTopShotDistance": 12345.6,
    "FluidBeforeMD": 12345.6,
    "FluidAfterMD": 12345.6,
    "GaugeMD": 12345.6,
    "BHPressureTypeID": "partition-id:reference-data--BottomHolePressureType:Gauge:",
    "DuringPerfGaugePressure": 12345.6,
    "InitialSurfPressure": 1000.0,
    "FinalSurfPressure": 1200.0,
    "MPPPressure": 12345.6,
    "FluidLossBeforeRate": 12345.6,
    "FluidLossAfterRate": 12345.6,
    "FrictionFactor": 12345.6,
    "FrictionPressure": 12345.6,
    "DischargeCoefficient": 12345.6,
    "CrushZoneDiameter": 12345.6,
    "CrushDamageRatio": 12345.6,
    "TechnicalResult": "Example Technical Result",
    "IntervalComments": "Example Interval Comments",
    "SpatialLocation": {
      "AsIngestedCoordinates": {
        "type": "AnyCrsFeatureCollection",
        "CoordinateReferenceSystemID": "partition-id:reference-data--CoordinateReferenceSystem:BoundProjected:EPSG::23031_EPSG::1133:",
        "persistableReferenceCrs": "{\"authCode\":{\"auth\":\"OSDU\",\"code\":\"23031001\"},\"lateBoundCRS\":{\"authCode\":{\"auth\":\"EPSG\",\"code\":\"23031\"},\"name\":\"ED_1950_UTM_Zone_31N\",\"type\":\"LBC\",\"ver\":\"PE_10_9_1\",\"wkt\":\"PROJCS[\\\"ED_1950_UTM_Zone_31N\\\",GEOGCS[\\\"GCS_European_1950\\\",DATUM[\\\"D_European_1950\\\",SPHEROID[\\\"International_1924\\\",6378388.0,297.0]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],PROJECTION[\\\"Transverse_Mercator\\\"],PARAMETER[\\\"False_Easting\\\",500000.0],PARAMETER[\\\"False_Northing\\\",0.0],PARAMETER[\\\"Central_Meridian\\\",3.0],PARAMETER[\\\"Scale_Factor\\\",0.9996],PARAMETER[\\\"Latitude_Of_Origin\\\",0.0],UNIT[\\\"Meter\\\",1.0],AUTHORITY[\\\"EPSG\\\",23031]]\"},\"name\":\"ED50 * DMA-mean / UTM zone 31N [23031,1133]\",\"singleCT\":{\"authCode\":{\"auth\":\"EPSG\",\"code\":\"1133\"},\"name\":\"ED_1950_To_WGS_1984_1\",\"type\":\"ST\",\"ver\":\"PE_10_9_1\",\"wkt\":\"GEOGTRAN[\\\"ED_1950_To_WGS_1984_1\\\",GEOGCS[\\\"GCS_European_1950\\\",DATUM[\\\"D_European_1950\\\",SPHEROID[\\\"International_1924\\\",6378388.0,297.0]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],GEOGCS[\\\"GCS_WGS_1984\\\",DATUM[\\\"D_WGS_1984\\\",SPHEROID[\\\"WGS_1984\\\",6378137.0,298.257223563]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],METHOD[\\\"Geocentric_Translation\\\"],PARAMETER[\\\"X_Axis_Translation\\\",-87.0],PARAMETER[\\\"Y_Axis_Translation\\\",-98.0],PARAMETER[\\\"Z_Axis_Translation\\\",-121.0],AUTHORITY[\\\"EPSG\\\",1133]]\"},\"type\":\"EBC\",\"ver\":\"PE_10_9_1\"}",
        "persistableReferenceUnitZ": "{\"scaleOffset\":{\"scale\":1.0,\"offset\":0.0},\"symbol\":\"m\",\"baseMeasurement\":{\"ancestry\":\"Length\",\"type\":\"UM\"},\"type\":\"USO\"}",
        "features": [
          {
            "type": "AnyCrsFeature",
            "properties": {},
            "geometry": {
              "type": "AnyCrsPoint",
              "coordinates": [
                622011.96,
                5910706.37
              ]
            }
          }
        ]
      },
      "Wgs84Coordinates": {
        "type": "FeatureCollection",
        "features": [
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                4.83073672457101,
                53.32956038067355
              ]
            },
            "properties": {}
          }
        ]
      },
      "AppliedOperations": [
        "conversion from ED_1950_UTM_Zone_31N to GCS_European_1950; 1 points converted",
        "transformation GCS_European_1950 to GCS_WGS_1984 using ED_1950_To_WGS_1984_1; 1 points successfully transformed"
      ]
    },
    "ExtensionProperties": {}
  }
}
```
</details>

---
[Back to TOC](#TOC)