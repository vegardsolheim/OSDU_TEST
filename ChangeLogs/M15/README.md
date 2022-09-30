<a name="TOC"></a>**Table of Contents**

[[_TOC_]]

Changes since: 2022-09-23

* [Detailed Change Log](ChangesAfter-2022-09-23.md) for reference values.

# IngestionSequence

Deprecated reference-value lists are removed from the
[IngestionSequence](../../Manifests/reference-data/IngestionSequence.json). The manifests are still listed in the
overview [README](../../Manifests/README.md) and can be ingested should there be references from non-OSDU records.

# BitType:1.0.1

Update of NameAlias[] for `BitType:RollerCone` and (deprecated) `BitType:roller%20cone`:

| `id`                                               | Name        | Description                                                                                                                                                      | Deprecated? |
|----------------------------------------------------|-------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------|
| partition-id:reference-data--BitType:RollerCone    | Roller cone | The bit has conical teeth, usually on 3 rollers (tricone.) Bicone is much less common.                                                                           | -           |
| partition-id:reference-data--BitType:roller%20cone | Roller cone | DEPRECATED: Please use Code="RollerCone" with Name="Roller cone" instead. The bit has conical teeth, usually on 3 rollers (tricone.) Bicone is much less common. | DEPRECATED  |


[Back to TOC](#TOC)

# VerticalMeasurementType:1.0.2

Update of NameAlias[] for `KellyBushing`, which had incorrectly a single NameAlias with comma separated values intended
to be alias name objects:

| `id`                                                              | Name          | Description                                                                                                      | Deprecated? |
|-------------------------------------------------------------------|---------------|------------------------------------------------------------------------------------------------------------------|-------------|
| partition-id:reference-data--VerticalMeasurementType:KellyBushing | Kelly bushing | A device on top of the rotary table, used to transmit torque to the kelly (a special section of the drill pipe.) | -           |


[Back to TOC](#TOC)

