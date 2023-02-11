<a name="TOC"></a>**Table of Contents**

[[_TOC_]]

Changes since: 2023-01-27

# New PPDM Governance

## CorePreservationType:1.0.1

See change notes for [CorePreservationType:1.0.1](../../../Guides/MigrationGuides/M17/CorePreservationType.1.0.0.md)

## SeismicFaultType:1.0.1

See change notes for [SeismicFaultType:1.0.1](../../../Guides/MigrationGuides/M17/SeismicFaultType.1.0.0.md)

## SeismicHorizonType:1.0.1

See change notes for [SeismicHorizonType:1.0.1](../../../Guides/MigrationGuides/M17/SeismicHorizonType.1.0.0.md)

## SidewallCoreType:1.0.1

See change notes for [SidewallCoreType:1.0.1](../../../Guides/MigrationGuides/M17/SidewallCoreType.1.0.0.md)

## VelocityDirectionType:1.0.1

See change notes for [VelocityDirectionType:1.0.1](../../../Guides/MigrationGuides/M17/VelocityDirectionType.1.0.0.md)

# WellboreOpeningType:1.0.0

A new reference value list to support the classification
of [WellboreOpening:1.1.0](../../../E-R/master-data/WellboreOpening.1.1.0.md) records: _The type of Opening constructed
along a Wellbore depth interval._

| `id`                                                           | Name           | Description                                                                                                                                                                                                                            |
|----------------------------------------------------------------|----------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| partition-id:reference-data--WellboreOpeningType:OpenHole      | Open Hole      | Production casing set above the reservoir with no cemented casing set through the reservoir interval. Open Hole completion achieves direct communication with the wellbore wall/reservoir to the production tubing (lower completion)  |-|
| partition-id:reference-data--WellboreOpeningType:Perforated    | Perforated     | Opening created from explosive perforating through pipe. Perforating is the process of piercing the casing wall and the cement behind it to provide openings through which formation fluids may enter the borehole.                    |-|
| partition-id:reference-data--WellboreOpeningType:Screen        | Screen         | Mechanical Opening created from installation of a wire wrap screen along the reservoir interval.                                                                                                                                       |-|
| partition-id:reference-data--WellboreOpeningType:SlidingSleeve | Sliding Sleeve | Mechanical Opening created from installation of a sliding sleeve in the production tubing which can be opened (or closed) by wireline thus creating a flowpath  to surface.                                                            |-|
| partition-id:reference-data--WellboreOpeningType:Slotted       | Slotted Liner  | Mechanical Opening created from installation of slotted liner along the reservoir interval. The slots allow hydraulic communication between the reservoir and the production annulus. This type includes holed or preperforated liner. |-|
| partition-id:reference-data--WellboreOpeningType:TubingPunch   | Tubing Punch   | Tubing punches enable circulation to be achieved between tubing and annulus without damaging external casing                                                                                                                           |-|

[Back to TOC](#TOC)

---

[Back to Milestone Overview](../README.md)