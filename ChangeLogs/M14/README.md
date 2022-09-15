<a name="TOC"></a>**Table of Contents**

[[_TOC_]]

Changes since: 2022-07-22

* [Detailed Change Log](ChangesAfter-2022-07-22.md) for reference values.

# CoordinateReferenceSystem Name Changes

As a consequence of issue [reference-values#149](https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/reference-values/-/issues/149)
421 out of 1277 BoundCRS names were corrected. The full list of old versus new names [is available here](CRS-Catalog-Changes.md).

# Wellbore Completion Related Reference Value Types

## Perforation Related Reference Value Types

With M13 a number of provisional reference value lists were added and kept in the Authoring folder with the intent to be
reviewed and consolidated. This work has been completed for M14. Some codes have been changed or removed when deemed not
required. Since the values were still in the authoring phase, codes were not deprecated with superseding values.

| Governance Mode | Reference Data Type<br>with link to Manifest                                                                                         | Description                                                                                                                               |
|-----------------|--------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------|
| FIXED           | [PerforationGunCarrierCategory:1.0.0](../../Manifests/reference-data/FIXED/PerforationGunCarrierCategory.1.0.0.json)                 | The Perforating Gun Category used in a perforation interval.                                                                              |
| FIXED           | [PerforationGunCarrierType:1.0.0](../../Manifests/reference-data/FIXED/PerforationGunCarrierType.1.0.0.json)                         | The Perforating Gun Carrier Type  used in a perforation interval.                                                                         |
| OPEN            | [AnnularFluidType:1.0.0](../../Manifests/reference-data/OPEN/AnnularFluidType.1.0.0.json)                                            | Type of fluid in wellbore at time of perforation job.                                                                                     |
| OPEN            | [BottomHolePressureType.1.0.0.json](../../Manifests/reference-data/OPEN/BottomHolePressureType.1.0.0.json)                           | The Method used to calculate or measure bottomhole pressure during perforation job.                                                       |
| OPEN            | [PerforationCentralizationMethodType.1.0.0.json](../../Manifests/reference-data/OPEN/PerforationCentralizationMethodType.1.0.0.json) | The Perforating Gun Centralization Method Type used in a perforation interval.                                                            |
| OPEN            | [PerforationConveyedMethod.1.0.0.json](../../Manifests/reference-data/OPEN/PerforationConveyedMethod.1.0.0.json)                     | Equipment type used to run perforation equipment downhole.                                                                                |
| OPEN            | [PerforationGunChargeShape.1.0.0.json](../../Manifests/reference-data/OPEN/PerforationGunChargeShape.1.0.0.json)                     | The Perforating Gun Charge Shape used in a perforation interval.                                                                          |
| OPEN            | [PerforationGunChargeSize.1.0.0.json](../../Manifests/reference-data/OPEN/PerforationGunChargeSize.1.0.0.json)                       | The Perforating Gun Charge Size used in a perforation interval. The value is a number as string, always measured in grams (g = 0.001 kg). |
| OPEN            | [PerforationGunChargeType.1.0.0.json](../../Manifests/reference-data/OPEN/PerforationGunChargeType.1.0.0.json)                       | The Perforating Gun Charge Type used in a perforation interval.                                                                           |
| OPEN            | [PerforationGunFiringHeadType.1.0.0.json](../../Manifests/reference-data/OPEN/PerforationGunFiringHeadType.1.0.0.json)               | The Perforating Gun Firing Head Type used in a perforation interval.                                                                      |
| OPEN            | [PerforationGunMetallurgyType.1.0.0.json](../../Manifests/reference-data/OPEN/PerforationGunMetallurgyType.1.0.0.json)               | The Perforating Gun Metallurgy Type used in a perforation interval.                                                                       |
| OPEN            | [PerforationGunPhasingType.1.0.0.json](../../Manifests/reference-data/OPEN/PerforationGunPhasingType.1.0.0.json)                     | The Perforating Gun Phasing (the angle between perforations), always measured in degrees of arc.                                          |
| OPEN            | [PerforationIntervalReason.1.0.0.json](../../Manifests/reference-data/OPEN/PerforationIntervalReason.1.0.0.json)                     | Reason why the perforation interval was constructed.                                                                                      |
| OPEN            | [PerforationIntervalType.1.0.0.json](../../Manifests/reference-data/OPEN/PerforationIntervalType.1.0.0.json)                         | The method type used during the perforation of an interval.                                                                               |
| OPEN            | [PerforationIntervalWLSize.1.0.0.json](../../Manifests/reference-data/OPEN/PerforationIntervalWLSize.1.0.0.json)                     | Wireline Diameter as string value, always measured in inches  (=0.0254 m).                                                                |
| LOCAL           | [PerforationGunCarrierModel:1.0.0](../../Manifests/reference-data/LOCAL/PerforationGunCarrierModel.1.0.0.json)                       | The Perforating Gun Carrier Model used in a perforation interval.                                                                         |
| LOCAL           | [PerforationPillType.1.0.0.json](../../Manifests/reference-data/LOCAL/PerforationPillType.1.0.0.json)                                | Liquid pill pumped to optimise perforation job, e.g., debris prevention.                                                                  |

[Back to TOC](#TOC)

---

## IsolatedIntervalType

_The classification of an IsolatedInterval (aka. Completion). Values are CasedHole.FullString, CaseHole.ProductionLiner
and OpenHole._

The governance mode is FIXED, [IsolatedIntervalType.1.0.0.json manifest](../../Manifests/reference-data/FIXED/IsolatedIntervalType.1.0.0.json)

| `id`                                                                        | Name                       | Description                                     |
|-----------------------------------------------------------------------------|----------------------------|-------------------------------------------------|
| partition-id:reference-data--IsolatedIntervalType:CasedHole.FullString      | CasedHole, FullString      | Completion by Cased Hole, Full String.          |-|
| partition-id:reference-data--IsolatedIntervalType:CasedHole.ProductionLiner | CasedHole, ProductionLiner | Completion by Cased Hole with Production Liner. |-|
| partition-id:reference-data--IsolatedIntervalType:OpenHole                  | OpenHole                   | Open-hole completion.                           |-|

[Back to TOC](#TOC)

---

## WellboreOpeningStateType

_Wellbore Opening State Type describes a major phase that is significant to regulators and/or business stakeholders._

The governance mode is OPEN, [WellboreOpeningStateType.1.0.0.json manifest](../../Manifests/reference-data/OPEN/WellboreOpeningStateType.1.0.0.json)

| `id`                                                           | Name    | Description                                                                                                                                                                                                                                                               |
|----------------------------------------------------------------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| partition-id:reference-data--WellboreOpeningStateType:Closed   | Closed  | The WellboreOpening is in Closed state. Flow is disabled.                                                                                                                                                                                                                 |-|
| partition-id:reference-data--WellboreOpeningStateType:Open     | Open    | The WellboreOpening is in Open state. Flow is enabled.                                                                                                                                                                                                                    |-|
| partition-id:reference-data--WellboreOpeningStateType:Squeezed | Squeeze | The WellboreOpening undergoes careful application of pump pressure to force a treatment fluid or slurry into a planned treatment zone. In most cases, a squeeze treatment will be performed at downhole injection pressure below that of the formation fracture pressure. |-|


[Back to TOC](#TOC)

---

# SeismicProcessingStageType

This reference value list is now taken over by PPDM. As a consequence, three new values were added and two value were
deprecated because PPDM thought they belonged to a different activity rather than a stage.

|Deprecated `id` | Superseded by ìd` | Superseded Name | Description |
|---|---|---|---|
|partition-id:reference-data--SeismicProcessingStageType:ModelingResult|Not endorsed by PPDM|-|Indicates that the Seismic processing is at the Modeling Result stage|
|partition-id:reference-data--SeismicProcessingStageType:SyntheticModel|Not endorsed by PPDM|-|Indicates that the Seismic processing is at the Synthetic modeling stage|

**_New Values_**

| `id`                                                                  | Description                                                                                                                                                                                                                                                                    |
|-----------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
 | partition_id:reference-data--SeismicProcessingStageType:Deconvolution | A process designed to restore a waveshape to the form it had before it underwent a linear filtering action (convolution)                                                                                                                                                       |
| partition_id:reference-data--SeismicProcessingStageType:Demultiple    | Corrections applied to seismic data to compensate for the effects of multiple reflections                                                                                                                                                                                      |
| partition_id:reference-data--SeismicProcessingStageType:Demultiplex   | Corrections applied to seismic data to compensate for the effects ofvariations in elevation, near-surface low-velocity-layer (weathering) thickness, weathering velocity, and/or reference to a datumTo separate the individual component channels that have been multiplexed. |
| partition_id:reference-data--SeismicProcessingStageType:Statics       | Often called statics, a bulk shift of a seismic trace in time during seismic processing. A common static correction is the weathering correction, which compensates for a layer of low seismic velocity material near the surface of the Earth.                                |

[Back to TOC](#TOC)

---
