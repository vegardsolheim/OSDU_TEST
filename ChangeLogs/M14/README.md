<a name="TOC"></a>**Table of Contents**

[[_TOC_]]

Changes since: 2022-07-22

* [Detailed Change Log](ChangesAfter-2022-07-22.md) for reference values.

# Perforation Related Reference Value Types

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

# ActivityStatus

This new reference value list allows the state classification. The reference list is under OSDU's FIXED governance to
ensure interoperability. The following new values are defined:

| `id`                                                               | Name                    | Description                                                                                                                                    |
|--------------------------------------------------------------------|-------------------------|------------------------------------------------------------------------------------------------------------------------------------------------|
| partition-id:reference-data--ActivityStatus:Abandoned              | Abandoned               | The activity state transitioned from InProgress or Suspended to an aborted state. The activity is unsuccessfully completed.                    |-|
| partition-id:reference-data--ActivityStatus:Completed              | Completed               | The ongoing (InProgress) activity transitioned into the finished, completed state. Optionally the next state can be a QC phase, Retrospective. |-|
| partition-id:reference-data--ActivityStatus:InProgress             | In Progress             | A Planned activity has changes state to InProgress, which means the activity is ongoing but neither Completed, Suspended nor Abandoned.        |-|
| partition-id:reference-data--ActivityStatus:Planned                | Planned                 | The activity is in planned state, the first of all states in the activity life cycle.                                                          |-|
| partition-id:reference-data--ActivityStatus:RetrospectiveCompleted | Retrospective Completed | The activity transitions from Retrospective to RetrospectiveComplete. This is the final state of an activity.                                  |-|
| partition-id:reference-data--ActivityStatus:Retrospective          | Retrospective           | The previous activity state was Completed or Abandoned. This optional state reviews the outcome with respect to the expected outcome.          |-|
| partition-id:reference-data--ActivityStatus:Suspended              | Suspended               | The activity was previously in InProgress state but has been paused temporarily. The next state transition is to InProgress or Abandoned.      |-|
(

[Back to TOC](#TOC)

---

# Rock Sample Analysis

The OSDU Petrophysics work stream introduces four **_new_** reference value types:

## GrainSizeAnalysisMethod

**_New in M14:_** _A reference-value record describing a GrainSizeAnalysis method._

| `id`                                                               | Name           | Description                                                                                                                                                |
|--------------------------------------------------------------------|----------------|------------------------------------------------------------------------------------------------------------------------------------------------------------|
| partition-id:reference-data--GrainSizeAnalysisMethod:LPSA          | LPSA           | Laser particle size analysis, LPSA, is an optical sieve technique.                                                                                         |-|
| partition-id:reference-data--GrainSizeAnalysisMethod:SieveAnalysis | Sieve Analysis | A method using a set of sieves with decreasing opening sizes, simply shaking the sample in sieves until the amount retained becomes more or less constant. |-|

[Back to TOC](#TOC)

---

## GrainSizeClassification

**_New in M14:_** _The textual label of a grain size classification interval. GrainSizeClassification codes are referred to by GrainSizeClassificationSchemes, which will associate an actual grain size range and optionally ASTM sieve number to a GrainSizeClassification._

| `id`                                                                                   | Name               | Description                                                   |
|----------------------------------------------------------------------------------------|--------------------|---------------------------------------------------------------|
| partition-id:reference-data--GrainSizeClassification:ISO.Boulder                       | Boulder            | ISO 14668-1 scale: Grain size between 200 mm and 630 mm.      |-|
| partition-id:reference-data--GrainSizeClassification:ISO.Clay                          | Clay               | ISO 14668-1 scale: Grain size below 0.002 mm.                 |-|
| partition-id:reference-data--GrainSizeClassification:ISO.Cobble                        | Cobble             | ISO 14668-1 scale: Grain size between 63 mm and 200 mm.       |-|
| partition-id:reference-data--GrainSizeClassification:ISO.Gravel.CoarseGravel           | Coarse gravel      | ISO 14668-1 scale: Grain size between 20 mm and 63 mm.        |-|
| partition-id:reference-data--GrainSizeClassification:ISO.Gravel.FineGravel             | Fine gravel        | ISO 14668-1 scale: Grain size between 2.0 mm and 6.3 mm.      |-|
| partition-id:reference-data--GrainSizeClassification:ISO.Gravel.MediumGravel           | Medium gravel      | ISO 14668-1 scale: Grain size between 6.3 mm and 20 mm.       |-|
| partition-id:reference-data--GrainSizeClassification:ISO.Gravel                        | Gravel             | ISO 14668-1 scale: Grain size between 2.0 mm and 63 mm.       |-|
| partition-id:reference-data--GrainSizeClassification:ISO.LargeBoulder                  | Large boulder      | ISO 14668-1 scale: Grain size greater than 630 mm.            |-|
| partition-id:reference-data--GrainSizeClassification:ISO.Sand.CoarseSand               | Coarse sand        | ISO 14668-1 scale: Grain size between 0.63 mm and 2.0 mm.     |-|
| partition-id:reference-data--GrainSizeClassification:ISO.Sand.FineSand                 | Fine sand          | ISO 14668-1 scale: Grain size between 0.063 mm and 0.2 mm.    |-|
| partition-id:reference-data--GrainSizeClassification:ISO.Sand.MediumSand               | Medium sand        | ISO 14668-1 scale: Grain size between 0.2 mm and 0.63 mm.     |-|
| partition-id:reference-data--GrainSizeClassification:ISO.Sand                          | Sand               | ISO 14668-1 scale: Grain size between 0.0063 mm and 2.0 mm.   |-|
| partition-id:reference-data--GrainSizeClassification:ISO.Silt.CoarseSilt               | Coarse silt        | ISO 14668-1 scale: Grain size between 0.02 mm and 0.063 mm.   |-|
| partition-id:reference-data--GrainSizeClassification:ISO.Silt.FineSilt                 | Fine silt          | ISO 14668-1 scale: Grain size between 0.002 mm and 0.0063 mm. |-|
| partition-id:reference-data--GrainSizeClassification:ISO.Silt.MediumSilt               | Medium silt        | ISO 14668-1 scale: Grain size between 0.0063 mm and 0.02 mm.  |-|
| partition-id:reference-data--GrainSizeClassification:ISO.Silt                          | Silt               | ISO 14668-1 scale: Grain size between 0.0002 mm and 0.063 mm. |-|
| partition-id:reference-data--GrainSizeClassification:Wentworth.Boulder                 | Boulder            | Wentworth scale: Grain size larger than 256 mm                |-|
| partition-id:reference-data--GrainSizeClassification:Wentworth.Clay                    | Clay               | Wentworth scale: Grain size between 0.98 μm and 3.9 μm.       |-|
| partition-id:reference-data--GrainSizeClassification:Wentworth.CoarseSand              | Coarse sand        | Wentworth scale: Grain size between 0.5 mm and 1 mm.          |-|
| partition-id:reference-data--GrainSizeClassification:Wentworth.Cobble                  | Cobble             | Wentworth scale: Grain size between 64 mm and 256 mm.         |-|
| partition-id:reference-data--GrainSizeClassification:Wentworth.Colloid                 | Colloid            | Wentworth scale: Grain size between 0.95 nm and 977 nm.       |-|
| partition-id:reference-data--GrainSizeClassification:Wentworth.FineSand                | Fine sand          | Wentworth scale: Grain size between 0.125 mm and 0.250 mm.    |-|
| partition-id:reference-data--GrainSizeClassification:Wentworth.MediumSand              | Medium sand        | Wentworth scale: Grain size between 0.25 mm and 0.5 mm.       |-|
| partition-id:reference-data--GrainSizeClassification:Wentworth.Pebble.CoarseGravel     | Coarse gravel      | Wentworth scale: Grain size between 16 mm and 32 mm.          |-|
| partition-id:reference-data--GrainSizeClassification:Wentworth.Pebble.FineGravel       | Fine gravel        | Wentworth scale: Grain size between 4 mm and 8 mm.            |-|
| partition-id:reference-data--GrainSizeClassification:Wentworth.Pebble.MediumGravel     | Medium gravel      | Wentworth scale: Grain size between 8 mm and 16 mm.           |-|
| partition-id:reference-data--GrainSizeClassification:Wentworth.Pebble.VeryCoarseGravel | Very coarse gravel | Wentworth scale: Grain size between 32 mm and 64 mm.          |-|
| partition-id:reference-data--GrainSizeClassification:Wentworth.Pebble.VeryFineGravel   | Very fine gravel   | Wentworth scale: Grain size between 2 mm and 4 mm.            |-|
| partition-id:reference-data--GrainSizeClassification:Wentworth.Pebble                  | Pebble             | Wentworth scale: Grain size between 2 mm and 64 mm.           |-|
| partition-id:reference-data--GrainSizeClassification:Wentworth.Silt                    | Silt               | Wentworth scale: Grain size between 0.0039 mm and 0.0625 mm.  |-|
| partition-id:reference-data--GrainSizeClassification:Wentworth.VeryCoarseSand          | Very coarse sand   | Wentworth scale: Grain size between 1mm and 2 mm.             |-|
| partition-id:reference-data--GrainSizeClassification:Wentworth.VeryFineSand            | Very fine sand     | Wentworth scale: Grain size between 0.0625 mm and 0.125 mm.   |-|

[Back to TOC](#TOC)

---

## GrainSizeClassificationScheme

**_New in M14:_** _GrainSizeClassificationScheme contains a table of particle size to GrainSizeClassification associations as well as optionally ASTM sieve numbers._

| `id`                                                                                          | Name                                  | Description                                                                                                                                                                  |
|-----------------------------------------------------------------------------------------------|---------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| partition-id:reference-data--GrainSizeClassificationScheme:CompleteISO-Scheme                 | Complete ISO GrainSize Scheme         | A scheme based on the finest level of ISO grain size classifications. The sieve numbers refer to the next finest ASTM sieve number, when not exactly matching the ISO sizes. |-|
| partition-id:reference-data--GrainSizeClassificationScheme:WesternAustraliaOffshore-6-Classes | WesternAustralia (offshore) 6 Classes | The classification schema using 6 classes, typically applied in offshore Western Australia.                                                                                  |-|

[Back to TOC](#TOC)

---

## RockSampleAnalysisType

**_New in M14:_** _A reference value catalog containing the names of the nested analysis objects in the work-product-component--RockSampleAnalysis. Examples are RoutineCoreAnalysis, GrainSizeAnalysis. Using these values it will be possible to query for RockSampleAnalysis records containing a specific kind of analysis. This list is fixed and governed by OSDU._

| `id`                                                                    | Name                | Description                                                                                                                                                                                                              |
|-------------------------------------------------------------------------|---------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| partition-id:reference-data--RockSampleAnalysisType:GrainSizeAnalysis   | GrainSizeAnalysis   | Indicates the presence of a GrainSizeAnalysis data structure in a work-product-component--RockSampleAnalysis record. The analysis details including grain size distributions are kept in associated datasets.            |-|
| partition-id:reference-data--RockSampleAnalysisType:RoutineCoreAnalysis | RoutineCoreAnalysis | Indicates the presence of a RoutineCoreAnalysis data structure in a work-product-component-RockSampleAnalysis containing porosity, grain density, permeability measurement with their associated measurement conditions. |-|


[Back to TOC](#TOC)

---
