<a name="TOC"></a>**Table of Contents**

[[_TOC_]]

Changes since: 2022-07-22

* [Detailed Change Log](ChangesAfter-2022-07-22.md) for reference values.

# PPDM: SeismicProcessingStageType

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

# Seismic Domain

New reference value lists:

## SeismicPhase (new)

| `id`                                                   | Name          | Description                                                                                  |
|--------------------------------------------------------|---------------|----------------------------------------------------------------------------------------------|
| partition-id:reference-data--SeismicPhase:MaximumPhase | Maximum Phase | If a wavelet has maximum energy is maximum at the end of the wavelet, it is maximum phase.   |-|
| partition-id:reference-data--SeismicPhase:MinimumPhase | Minimum Phase | If a wavelet has maximum energy at time=0 and no energy before time=0, it is minimum phase.  |-|
| partition-id:reference-data--SeismicPhase:ZeroPhase    | Zero Phase.   | A wavelet that is symmetric around time=0 and has it peak amplitude at time=0 is zero-phase. |-|

## SeismicPolarity (new)

| `id`                                                     | Name        | Description                                                                                                                                                                                                                                     |
|----------------------------------------------------------|-------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| partition-id:reference-data--SeismicPolarity:NegativeEU  | NegativeEU  | For a positive reflection, the seismic response to a boundary across which there is an increase in acoustic impedance, a minimum-phase wavelet  begins with a down-kick; the center of a positive symmetrical (zero-phase) wavelet  is a peak.  |-|
| partition-id:reference-data--SeismicPolarity:NegativeSEG | NegativeSEG | For a positive reflection, the seismic response to a boundary across which there is an increase in acoustic impedance, a minimum-phase wavelet  begins with an up-kick; the center of a positive symmetrical (zero-phase) wavelet  is a trough. |-|
| partition-id:reference-data--SeismicPolarity:PositiveEU  | PositiveEU  | For a positive reflection, the seismic response to a boundary across which there is an increase in acoustic impedance, a minimum-phase wavelet  begins with an up-kick; the center of a positive symmetrical (zero-phase) wavelet  is a trough. |-|
| partition-id:reference-data--SeismicPolarity:PositiveSEG | PositiveSEG | For a positive reflection, the seismic response to a boundary across which there is an increase in acoustic impedance, a minimum-phase wavelet  begins with a down-kick; the center of a positive symmetrical (zero-phase) wavelet  is a peak.  |-|

## SeismicTraceSortOrder (extended)

Two new values  were added:

| `id`                                                                                             | Name                                              | Description                                                                                                                                                                                                                                                                                                                                                                | Note      |
|--------------------------------------------------------------------------------------------------|---------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------|
| partition-id:reference-data--SeismicTraceSortOrder:CMP.AbsoluteOffset                            | CMP/Absolute Offset                               | Traces are sorted by common mid or image point and increasing absolute source-receiver offset.                                                                                                                                                                                                                                                                             | -         |
| partition-id:reference-data--SeismicTraceSortOrder:CMP.Azimuth.Offset                            | CMP/Azimuth/Offset                                | For a common mid or image point, traces are sorted by increasing common azimuth and increasing offset (requires azimuth binning).                                                                                                                                                                                                                                          | -         |
| partition-id:reference-data--SeismicTraceSortOrder:CMP.Offset.Azimuth                            | CMP/Offset/Azimuth                                | For a common mid or image point, traces are sorted by increasing common offset and increasing azimuth (requires offset binning).                                                                                                                                                                                                                                           | -         |
| partition-id:reference-data--SeismicTraceSortOrder:CrossLine                                     | CrossLine                                         | 1. The direction at right angles to the direction in which the data were acquired. 2. Generally the direction parallel to that of the source lines in 3D surveys, where receiver lines are perpendicular to source lines, the direction of the receiver lines. 3. A vertical section extracted from a 3D data volume in the crossline direction. 4. A cross-spread (q.v.). | **_New_** |
| partition-id:reference-data--SeismicTraceSortOrder:CrossSpreadSort                               | Cross Spread Sort                                 | Traces are sorted by increasing source line and source point and increasing detect line and detect point.                                                                                                                                                                                                                                                                  | -         |
| partition-id:reference-data--SeismicTraceSortOrder:DetectLine.DetectPoint.SourceLine.SourcePoint | Detect Line/Detect Point/Source Line/Source Point | Traces are sorted by detect line, detect point, source line and source point for multiple common receiver gathers in land/OBS acquisition case.                                                                                                                                                                                                                            | -         |
| partition-id:reference-data--SeismicTraceSortOrder:DetectPoint.SourceLine.SourcePoint            | Detect Point/Source Line/Source Point             | Traces are sorted by detect point, source line and source point for single common receiver gather in land/OBS acquisition case.                                                                                                                                                                                                                                            | -         |
| partition-id:reference-data--SeismicTraceSortOrder:InLine                                        | InLine                                            | For 3D data, the inline direction is (a) that in which the survey was acquired, where 3D data were acquired as a series of parallel lines, or (b) the direction of the line of sources, where acquired by perpendicular source and receiver lines, or (c) an arbitrary direction where acquired in other ways.                                                             | **_New_** |
| partition-id:reference-data--SeismicTraceSortOrder:Receiver.Cable.Shot                           | Receiver/Cable/Shot                               | Traces are sorted by receiver, cable and shot number in marine acquisition case.                                                                                                                                                                                                                                                                                           | -         |
| partition-id:reference-data--SeismicTraceSortOrder:Shot.DetectLine.DetectPoint                   | Shot/Detect Line/Detect Point                     | Traces are sorted by shot number, detect line or cable and detector point or receiver, depending on land or marine acquisition.                                                                                                                                                                                                                                            | -         |
