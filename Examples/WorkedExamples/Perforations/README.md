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
    "ResourceHomeRegionID": "namespace:reference-data--OSDURegion:AWSEastUSA:",
    "ResourceHostRegionIDs": [
      "namespace:reference-data--OSDURegion:AWSEastUSA:"
    ],
    "ResourceCurationStatus": "namespace:reference-data--ResourceCurationStatus:CREATED:",
    "ResourceLifecycleStatus": "namespace:reference-data--ResourceLifecycleStatus:LOADING:",
    "ResourceSecurityClassification": "namespace:reference-data--ResourceSecurityClassification:RESTRICTED:",
    "Source": "Example Data Source",
    "ExistenceKind": "namespace:reference-data--ExistenceKind:Actual:",
    "NameAliases": [],
    "GeoContexts": [],
    "SpatialLocation": {},
    "VersionCreationReason": "Example VersionCreationReason",
    "TechnicalAssuranceTypeID": "namespace:reference-data--TechnicalAssuranceType:Certified:",
    "WellboreID": "namespace:master-data--Wellbore:SomeUniqueWellboreID:",
    "Name": "My PerfJob",
    "VerticalMeasurement": {
      "VerticalMeasurement": 42.51,
      "VerticalMeasurementTypeID": "partition-id:reference-data--VerticalMeasurementType:RotaryTable:",
      "VerticalMeasurementPathID": "partition-id:reference-data--VerticalMeasurementPath:ELEV:",
      "VerticalMeasurementUnitOfMeasureID": "partition-id:reference-data--UnitOfMeasure:m:",
      "VerticalCRSID": "partition-id:reference-data--CoordinateReferenceSystem:Vertical:EPSG::5714:"
    },
    "WellboreTubularID": "namespace:work-product-component--TubularAssembly:TubularAssembly-911bb71f-06ab-4deb-8e68-b8c9229dc76b:",
    "ContractorID": "namespace:master-data--Organisation:Halliburton:",
    "ContractorSupervisor": "Joe Bloggs",
    "MethodID": "namespace:reference-data--PerforationIntervalType:Abrasive-HP-FluidJet:",
    "ConveyedMethodID": "namespace:reference-data--PerforationConveyedMethod:ElecLine:",
    "IsTractorUsed": true,
    "JobStartDateTime": "2022-04-18",
    "JobEndDateTime": "2022-04-19",
    "BottomHoleTemperature": 218.0,
    "SurfacePressureInitial": 14.5,
    "ReservoirTVD": 4500.0,
    "ReservoirPressureEstimated": 2300.0,
    "AnticipatedReservoirPressure": 12345.6,
    "AnnulusFluidTypeID": "namespace:reference-data--AnnularFluidType:Mud:",
    "AnnulusFluidDensity": 9.8,
    "AnnulusFluidTopTVD": 200.0,
    "Underbalanced": false,
    "HydrostaticReservoirPressureDifference": 200.0,
    "FinalSurfacePressure": 12345.6,
    "SurfacePressureFinalDateTime": "2020-02-13T09:13:15.55Z",
    "AfterPillFluidLossRate": 12345.6,
    "PostJobFluidLossRate": 12345.6,
    "PillVolume": 10.0,
    "PillTypeID": "namespace:reference-data--PerforationPillType:HydroxyethylCellulose:",
    "ReferenceLogDate": "2020-02-13T09:13:15.55Z",
    "ReferenceLogID": "namespace:work-product-component--WellLog:WellLog-911bb71f-06ab-4deb-8e68-b8c9229dc76b:",
    "ReferenceLogDescription": "Example Reference Log Description",
    "PerfJobMDTop": 12345.6,
    "PerfJobMDBase": 12345.6,
    "PerfGrossIntervalLength": 12345.6,
    "PerfNetIntervalLength": 12345.6,
    "NoIntervals": 2,
    "TotalShots": 2,
    "ShotDensityAverage": 12345.6,
    "CentralizationMethodID": "namespace:reference-data--PerforationCentralizationMethodType:None:",
    "Comment": "Example Job Comments",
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
    "ResourceHomeRegionID": "namespace:reference-data--OSDURegion:AWSEastUSA:",
    "ResourceHostRegionIDs": [
      "namespace:reference-data--OSDURegion:AWSEastUSA:"
    ],
    "ResourceCurationStatus": "namespace:reference-data--ResourceCurationStatus:CREATED:",
    "ResourceLifecycleStatus": "namespace:reference-data--ResourceLifecycleStatus:LOADING:",
    "ResourceSecurityClassification": "namespace:reference-data--ResourceSecurityClassification:RESTRICTED:",
    "Source": "Example Data Source",
    "ExistenceKind": "namespace:reference-data--ExistenceKind:Actual:",
    "NameAliases": [],
    "GeoContexts": [],
    "SpatialLocation": {},
    "VersionCreationReason": "Example VersionCreationReason",
    "TechnicalAssuranceTypeID": "namespace:reference-data--TechnicalAssuranceType:Certified:",
    "Name": "My PerfInterval",
    "WellboreID": "namespace:master-data--Wellbore:SomeUniqueWellboreID:",
    "PerforationJobID": "namespace:master-data--PerforationJob:SomeUniquePerforationJobID:",
    "SequenceNumber": 2,
    "ClusterRefNo": 12345.6,
    "IntervalDateTime": "2020-02-13T09:13:15.55Z",
    "IntervalTypeID": "namespace:reference-data--PerforationIntervalType:Abrasive%20HP%20Fluid%20Jet:",
    "VerticalMeasurement": {
      "VerticalMeasurement": 42.51,
      "VerticalMeasurementTypeID": "partition-id:reference-data--VerticalMeasurementType:RotaryTable:",
      "VerticalMeasurementPathID": "partition-id:reference-data--VerticalMeasurementPath:ELEV:",
      "VerticalMeasurementUnitOfMeasureID": "partition-id:reference-data--UnitOfMeasure:m:",
      "VerticalCRSID": "partition-id:reference-data--CoordinateReferenceSystem:Vertical:EPSG::5714:"
    },
    "IntervalTopMD": 12345.6,
    "IntervalBaseMD": 12345.6,
    "IntervalLength": 12345.6,
    "WirelineDiameterTypeID": "namespace:reference-data--PerforationIntervalWLSize:0.082:",
    "IntervalReasonTypeID": "namespace:reference-data--PerforationIntervalReason:CementSqueeze:",
    "GunDiameter": 12345.6,
    "GunCarrierManufacturerID": "namespace:master-data--Organisation:ACME:",
    "GunCarrierTypeID": "namespace:reference-data--PerforationGunCarrierType:HollowCarrier:",
    "GunCarrierModelID": "namespace:reference-data--PerforationGunCarrierModel:38C-CleanPACK-HMX-HSD:",
    "GunCarrierCategoryTypeID": "namespace:reference-data--PerforationGunCarrierCategory:Retrievable:",
    "GunCarrierPhasing": "namespace:reference-data--PerforationGunPhasingType:20-deg:",
    "GunFiringHeadTypeID": "namespace:reference-data--PerforationGunFiringHeadType:Hydraulic:",
    "GunMetallurgyTypeID": "namespace:reference-data--PerforationGunMetallurgyType:JST110Q:",
    "ChargeManufacturerID": "namespace:master-data--Organisation:ACME:",
    "ChargeTypeID": "namespace:reference-data--PerforationGunChargeType:ResearchDepartmentCompositionX:",
    "ChargeShapeID": "namespace:reference-data--PerforationGunChargeShape:DeepPenetrating:",
    "ChargeSize": "namespace:reference-data--PerforationGunChargeSize:1:",
    "GunSwellDiameter": 12345.6,
    "ShotDensity": 12345.6,
    "EntranceHoleDiameter": 12345.6,
    "PenetrationDepth": 12345.6,
    "IsAdditionalShot": true,
    "Misfires": 2,
    "ReservoirTemperature": 12345.6,
    "CasingCollarLocatorMD": 12345.6,
    "CCLTopShotDistance": 12345.6,
    "FluidBeforeMD": 12345.6,
    "FluidAfterMD": 12345.6,
    "GaugeMD": 12345.6,
    "BHPressureTypeID": "namespace:reference-data--BottomHolePressureType:Gauge:",
    "DuringPerfGaugePressure": 12345.6,
    "InitialSurfPressure": 12345.6,
    "FinalSurfPressure": 12345.6,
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
    "ExtensionProperties": {}
  }
}
```
</details>

---
[Back to TOC](#TOC)