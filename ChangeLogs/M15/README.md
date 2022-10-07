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

## VerticalMeasurementType:1.0.2

Update of NameAlias[] for `KellyBushing`, which had incorrectly a single NameAlias with comma separated values intended
to be alias name objects:

| `id`                                                              | Name          | Description                                                                                                      | Deprecated? |
|-------------------------------------------------------------------|---------------|------------------------------------------------------------------------------------------------------------------|-------------|
| partition-id:reference-data--VerticalMeasurementType:KellyBushing | Kelly bushing | A device on top of the rotary table, used to transmit torque to the kelly (a special section of the drill pipe.) | -           |

[Back to TOC](#TOC)

---