<a name="TOC"></a>**Table of Contents**

[[_TOC_]]

Changes since: 2022-09-23

* [Detailed Change Log](ChangesAfter-2022-09-23.md) for reference values.

# IngestionSequence

Deprecated reference-value lists are removed from the
[IngestionSequence](../../Manifests/reference-data/IngestionSequence.json). The manifests are still listed in the
overview [README](../../Manifests/README.md) and can be ingested should there be references from non-OSDU records.

# Reference Value Changes

## BitType:1.0.1

Update of NameAlias[] for `BitType:RollerCone`:

| `id`                                               | Name        | Description                                                                                                                                                      | Deprecated? |
|----------------------------------------------------|-------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------|
| partition-id:reference-data--BitType:RollerCone    | Roller cone | The bit has conical teeth, usually on 3 rollers (tricone.) Bicone is much less common.                                                                           | -           |

Deprecated values:

| Deprecated `id`                                             | Superseded by ìd`                               | Superseded Name | Description                                                                                                                                                      |
|-------------------------------------------------------------|-------------------------------------------------|-----------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| partition-id:reference-data--BitType:PDC%20core             | partition-id:reference-data--BitType:PDC        | PDC             | DEPRECATED: Please use Code="PDC" with Name="PDC" instead. polycrystalline diamond compact fixed cutter bit                                                      |
| partition-id:reference-data--BitType:diamond%20core         | partition-id:reference-data--BitType:Core       | Core            | DEPRECATED: Please use Code="Core" with Name="Core" instead. Diamond core bit                                                                                    |
| partition-id:reference-data--BitType:diamond                | Not endorsed by PPDM                            | -               | Diamond bit                                                                                                                                                      |
| partition-id:reference-data--BitType:insert%20roller%20cone | partition-id:reference-data--BitType:RollerCone | Roller cone     | DEPRECATED: Please use Code="RollerCone" with Name="Roller cone" instead. Insert roller cone bit                                                                 |
| partition-id:reference-data--BitType:roller%20cone          | partition-id:reference-data--BitType:RollerCone | Roller cone     | DEPRECATED: Please use Code="RollerCone" with Name="Roller cone" instead. The bit has conical teeth, usually on 3 rollers (tricone.) Bicone is much less common. |
| partition-id:reference-data--BitType:unknown                | partition-id:reference-data--BitType:Unknown    | Unknown         | DEPRECATED: Please use Code="Unknown" with Name="Unknown" instead. The type of bit is unreported or unknown.                                                     |



[Back to TOC](#TOC)

---
## CoordinateTransformation:1.1.0 (CRS_CT)

CoordinateTransformation records did not carry populated `Description` values extracted from the EPSG GeoRepository
Remarks. This has been corrected in M15. The changes are decorative. Similarly, some well-known text definitions
not (yet) supported by some CRS engines have been added using the EsriWktDynamicGenerator.

315 out of 353 CoordinateTransformation records got updated. The same amount of change was introduced into the sorted
CRS_CT.json combining CoordinateReferenceSystem:1.1.0 and CoordinateTransformation:1.1.0.

[Back to TOC](#TOC)

---

## SeismicEnergySourceType:1.0.1

The content of this reference list is now governed by PPDM. The schema is patched to carry PPDM's definition of this
reference value type. The major difference is a hierarchical organization of sources and the addition of many more
specialized types. All previous 4 values are deprecated, 19 new values are added. Due to the enhanced completeness the 
governance is now changed to OPEN.

| Deprecated `id`                                                | Superseded by ìd`                                                       | Superseded Name    | Description                                                                                                                                                                                |
|----------------------------------------------------------------|-------------------------------------------------------------------------|--------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| partition-id:reference-data--SeismicEnergySourceType:Airgun    | partition-id:reference-data--SeismicEnergySourceType:AirGun             | AirGun             | DEPRECATED: Please use Code="AirGun" with Name="AirGun" instead. Compressed air is released from a chamber towed by a ship. Originally developed by Bolt Technology.                       |
| partition-id:reference-data--SeismicEnergySourceType:Dynamite  | partition-id:reference-data--SeismicEnergySourceType:Explosion.Dynamite | Explosion.Dynamite | DEPRECATED: Please use Code="Explosion.Dynamite" with Name="Explosion.Dynamite" instead. A high energy chemical explosive.                                                                 |
| partition-id:reference-data--SeismicEnergySourceType:Vibroseis | partition-id:reference-data--SeismicEnergySourceType:Vibrator.Vibroseis | Vibrator.Vibroseis | DEPRECATED: Please use Code="Vibrator.Vibroseis" with Name="Vibrator.Vibroseis" instead. Uses oscillating mass coupled to Earth's surface onshore.                                         |
| partition-id:reference-data--SeismicEnergySourceType:Watergun  | partition-id:reference-data--SeismicEnergySourceType:Implosion.WaterGun | Implosion.WaterGun | DEPRECATED: Please use Code="Implosion.WaterGun" with Name="Implosion.WaterGun" instead. A seismic source that propels a slug of water into the water mass, producing an implosive effect. |

[Back to TOC](#TOC)

---

## SEGY-HeaderMappingTemplate:1.0.0

A new reference-value list: _The template for SEG-Y trace header mappings to facilitate SEG-Y trace header parsing and trace header value extraction, for, e.g., navigation._

The governance is LOCAL, the values shipped by OSDU are only expected to serve as examples. The following examples are provided as suggestions:

| `id`                                                                         | Name                    | Description                                                                                                |
|------------------------------------------------------------------------------|-------------------------|------------------------------------------------------------------------------------------------------------|
| partition-id:reference-data--SEGY-HeaderMappingTemplate:Corrected3DMetric    | Corrected 3D Metric     | A SEG-Y template to read from corrected header positions since the original values were found incorrect.   |
| partition-id:reference-data--SEGY-HeaderMappingTemplate:MetricUTM3D          | Metric UTM 3D           | A SEG-Y Template for metric UTM coordinates and 100 scaling, developed for Volve.                          |
| partition-id:reference-data--SEGY-HeaderMappingTemplate:PetrelLegacy3DFeet   | Petrel Legacy 3D Feet   | A SEG-Y template using an (incorrect) non-standard start time location for international feet coordinates. |
| partition-id:reference-data--SEGY-HeaderMappingTemplate:PetrelLegacy3DMetric | Petrel Legacy 3D Metric | A SEG-Y template using an (incorrect) non-standard start time location for metric coordinates.             |
| partition-id:reference-data--SEGY-HeaderMappingTemplate:PetrelLegacy3DUSFeet | Petrel Legacy 3D USFeet | A SEG-Y template using an (incorrect) non-standard start time location for US-feet coordinates.            |
| partition-id:reference-data--SEGY-HeaderMappingTemplate:Popular3DFeet        | Popular 3D Feet         | A popular SEG-Y header position template for international feet coordinates.                               |
| partition-id:reference-data--SEGY-HeaderMappingTemplate:Popular3DMetric      | Popular 3D Metric       | A popular SEG-Y header position template for metric coordinates.                                           |
| partition-id:reference-data--SEGY-HeaderMappingTemplate:Popular3DUSFeet      | Popular 3D US-Feet      | A popular SEG-Y header position template for US feet coordinates.                                          |

[Back to TOC](#TOC)

---

## VerticalMeasurementPath:1.0.1

The schema was patched to version 1.0.1 to align with PPDM's type description.

| Deprecated `id`                                           | Superseded by ìd`                                                      | Superseded Name   | Description                                                                                                                                                                                                                                                                                                                              |
|-----------------------------------------------------------|------------------------------------------------------------------------|-------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| partition-id:reference-data--VerticalMeasurementPath:ELEV | Not endorsed by PPDM                                                   | -                 | Measurement is in the positive vertical direction and therefore represents an elevation                                                                                                                                                                                                                                                  |
| partition-id:reference-data--VerticalMeasurementPath:MD   | partition-id:reference-data--VerticalMeasurementPath:MeasuredDepth     | MeasuredDepth     | DEPRECATED: Please use Code="MeasuredDepth" with Name="MeasuredDepth" instead. Measured depth is the measured distance along a wellbore path from the reference point. Unless the wellbore is perfectly aligned to the vertical plane, measured depth is not strictly a vertical measurement.                                            |
| partition-id:reference-data--VerticalMeasurementPath:TVD  | partition-id:reference-data--VerticalMeasurementPath:TrueVerticalDepth | TrueVerticalDepth | DEPRECATED: Please use Code="TrueVerticalDepth" with Name="TrueVerticalDepth" instead. True vertical depth is the distance in the vertical plane from the horizontal plane of the reference datum to a point within a wellbore. TVD is not reported for wells that are deemed to be vertical and/or have no wellbore directional survey. |


[Back to TOC](#TOC)

---

## VerticalMeasurementType:1.0.2

Update of NameAlias[] for `KellyBushing`, which had incorrectly a single NameAlias with comma separated values intended
to be alias name objects:

| `id`                                                              | Name          | Description                                                                                                      | Deprecated? |
|-------------------------------------------------------------------|---------------|------------------------------------------------------------------------------------------------------------------|-------------|
| partition-id:reference-data--VerticalMeasurementType:KellyBushing | Kelly bushing | A device on top of the rotary table, used to transmit torque to the kelly (a special section of the drill pipe.) | -           |

[Back to TOC](#TOC)

---
