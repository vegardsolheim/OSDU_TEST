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

Update of NameAlias[] for `BitType:RollerCone` and (deprecated) `BitType:roller%20cone`:

| `id`                                               | Name        | Description                                                                                                                                                      | Deprecated? |
|----------------------------------------------------|-------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------|
| partition-id:reference-data--BitType:RollerCone    | Roller cone | The bit has conical teeth, usually on 3 rollers (tricone.) Bicone is much less common.                                                                           | -           |
| partition-id:reference-data--BitType:roller%20cone | Roller cone | DEPRECATED: Please use Code="RollerCone" with Name="Roller cone" instead. The bit has conical teeth, usually on 3 rollers (tricone.) Bicone is much less common. | DEPRECATED  |

[Back to TOC](#TOC)

---
## CoordinateTransformation:1.1.0 (CRS_CT)

CoordinateTransformation records did not carry populated `Description` values extracted from the EPSG GeoRepository
Remarks. This has been corrected in M15. The changes are decorative. Similarly, some well-known text definitions
not (yet) supported by some CRS engines have been added using the EsriWktDynamicGenerator.

315 out of 353 CoordinateTransformation records got updated. The same amount of change was introduced into the sorted
CRS_CT.json combining CoordinateReferenceSystem:1.1.0 and CoordinateTransformation:1.1.0.

## VerticalMeasurementType:1.0.2

Update of NameAlias[] for `KellyBushing`, which had incorrectly a single NameAlias with comma separated values intended
to be alias name objects:

| `id`                                                              | Name          | Description                                                                                                      | Deprecated? |
|-------------------------------------------------------------------|---------------|------------------------------------------------------------------------------------------------------------------|-------------|
| partition-id:reference-data--VerticalMeasurementType:KellyBushing | Kelly bushing | A device on top of the rotary table, used to transmit torque to the kelly (a special section of the drill pipe.) | -           |

[Back to TOC](#TOC)

---