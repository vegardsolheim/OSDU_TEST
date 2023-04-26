<a name="TOC"></a>**Table of Contents**

[[_TOC_]]

Changes since: 2023-01-27

# New PPDM Governance

1. See change notes for [CorePreservationType:1.0.1](../../../Guides/MigrationGuides/M17/CorePreservationType.1.0.0.md)
2. See change notes for [ImageLightingCondition:1.0.1](../../../Guides/MigrationGuides/M17/ImageLightingCondition.1.0.0.md)
3. See change notes for [SeismicFaultType:1.0.1](../../../Guides/MigrationGuides/M17/SeismicFaultType.1.0.0.md)
4. See change notes for [SeismicHorizonType:1.0.1](../../../Guides/MigrationGuides/M17/SeismicHorizonType.1.0.0.md)
5. See change notes for [SidewallCoreType:1.0.1](../../../Guides/MigrationGuides/M17/SidewallCoreType.1.0.0.md)
6. See change notes for [VelocityDirectionType:1.0.1](../../../Guides/MigrationGuides/M17/VelocityDirectionType.1.0.0.md)

[Back to TOC](#TOC)

# Governance Change

1. [ActivityCode:1.0.1](../../../Guides/MigrationGuides/M17/ActivityCode.1.0.0.md) Well Planning, &rarr; OPEN
2. [FluidRheologicalModelType:1.0.1](../../../Guides/MigrationGuides/M17/FluidRheologicalModelType.1.0.0.md) OPEN
3. [FluidType:1.0.1](../../../Guides/MigrationGuides/M17/FluidType.1.0.0.md) Well Planning, &rarr; OPEN
4. [PlugType:1.0.1](../../../Guides/MigrationGuides/M17/PlugType.1.0.0.md) Well Planning, &rarr; OPEN
5. [RiskCategory:1.0.1](../../../Guides/MigrationGuides/M17/RiskCategory.1.0.0.md) Well Planning, &rarr; OPEN
6. [RiskDiscipline:1.0.1](../../../Guides/MigrationGuides/M17/RiskDiscipline.1.0.0.md) Well Planning, &rarr; OPEN
7. [RiskHierarchyLevel:1.0.1](../../../Guides/MigrationGuides/M17/RiskHierarchyLevel.1.0.0.md) Well Planning, &rarr; OPEN
8. [RiskSubCategory:1.0.1](../../../Guides/MigrationGuides/M17/RiskSubCategory.1.0.0.md) Well Planning, &rarr; OPEN
9. [WorkflowPersonaType:1.0.1](../../../Guides/MigrationGuides/M17/WorkflowPersonaType.1.0.0.md) TechnicalAssurance, now OPEN governance
10. [WorkflowUsageType:1.0.1](../../../Guides/MigrationGuides/M17/WorkflowUsageType.1.0.0.md) TechnicalAssurance, now OPEN governance

[Back to TOC](#TOC)

# Content Changes

1. [SeismicGeometryType:1.0.1](../../../Guides/MigrationGuides/M17/SeismicGeometryType.1.0.0.md) 4D value deprecation

# New reference Value Lists

## ConveyanceMethod:1.0.0

A new reference value list to support [WellLog:1.3.0](../../../Guides/MigrationGuides/M17/WellLog.1.2.0.md). 
_The conveyance method captures the method used to acquire and convey the log information._

| `id` | Name | Description |
|---|---|---|
|partition-id:reference-data--ConveyanceMethod:CoiledTubingConveyed|Coiled-Tubing Conveyed|Coiled-Tubing conveyed|-|
|partition-id:reference-data--ConveyanceMethod:ElectricWirelineConveyed|Electric Wireline Conveyed |Electric Wireline conveyed (includes single and mono-strand cable)|-|
|partition-id:reference-data--ConveyanceMethod:LoggingWhileDrilling|Logging While Drilling|Logging while drilling|-|
|partition-id:reference-data--ConveyanceMethod:PipeConveyedLogging|Pipe Conveyed Logging|Pipe conveyed logging|-|

[Back to TOC](#TOC)

## DataGovernanceRoleType:1.0.0

Used in conjunction with [AbstractTechnicalAssurance](../../../Guides/MigrationGuides/M17/AbstractTechnicalAssurance.1.0.0.md) and [AbstractContact](../../../Guides/MigrationGuides/M17/AbstractContact.1.0.0.md):
_The data governance role a persona in data management can play as defined by the data governance processes._

| `id` | Name | Description |
|---|---|---|
|partition-id:reference-data--DataGovernanceRoleType:DataCustodian|Data Custodian|One who loads, changes, and fixes the data preparing it for the end user.|-|
|partition-id:reference-data--DataGovernanceRoleType:DataDomainOwner|Data Domain Owner|One who defines and owns data domain strategy for data quality management and data interoperability and acts as the data champions for their domain, inspiring users to follow the data governance framework.|-|
|partition-id:reference-data--DataGovernanceRoleType:DataProvider|Data Provider|An organisation, business or government body that provides, sells,  licences or delivers data for consumption.|-|
|partition-id:reference-data--DataGovernanceRoleType:DataSteward|Data Steward|One who is responsible for the standards and rules around data as well as data quality levels required by business processes.|-|
|partition-id:reference-data--DataGovernanceRoleType:EndUser|End User|One who is a consumer of the data through applications, tools, or processes|-|
|partition-id:reference-data--DataGovernanceRoleType:ExecutiveSponsor|Executive Sponsor|One who drives results to achieve data and digital strategies.|-|
|partition-id:reference-data--DataGovernanceRoleType:GeneralManager|General Manager|One who manages or directs an asset's operations.|-|
|partition-id:reference-data--DataGovernanceRoleType:LegalDataOwner|Data Owner|One who legally owns all technical data within the organisation or affiliate.|-|
|partition-id:reference-data--DataGovernanceRoleType:SME|Subject Matter Expert|One who posesses a deep understanding of a particular subject within a particular field.|-|

[Back to TOC](#TOC)

## WellboreFluidType

A new reference value list to support [WellLog:1.3.0](../../../Guides/MigrationGuides/M17/WellLog.1.2.0.md).
_The type of fluid present in the wellbore at the time of the wellbore activity, not to be confused with WellProductType which is the produced fluid of the wellbore._

| `id` | Name | Description |
|---|---|---|
|partition-id:reference-data--WellboreFluidType:Gas|Gas|Formation gas in the wellbore, as experienced during production logging|-|
|partition-id:reference-data--WellboreFluidType:OilBasedMud|Oil-Based Mud|Synthetic or mineral oil-based mud in the wellbore|-|
|partition-id:reference-data--WellboreFluidType:Oil|Oil|Formation oil in the wellbore, as experienced during production logging|-|
|partition-id:reference-data--WellboreFluidType:UndifferentiatedFluid|Undifferentiated Fluid|Any combination of oil, gas, and water (common, but not limited to, cased-hole logging)|-|
|partition-id:reference-data--WellboreFluidType:UnidentifiedMud|Unidentified Mud|Unidentified mud.  Could be a mixture of oil-based mud, water-based mud, and formation material.|-|
|partition-id:reference-data--WellboreFluidType:WaterBasedMud|Water-Based Mud|Water-based mud in the wellbore|-|
|partition-id:reference-data--WellboreFluidType:Water|Water|Formation water in the wellbore, as experienced during production logging|-|

[Back to TOC](#TOC)


## WellboreOpeningType:1.0.0

A new reference value list to support the classification
of [WellboreOpening:1.1.0](../../../E-R/master-data/WellboreOpening.1.1.0.md) records: _The type of Opening constructed along a Wellbore depth interval to enable flow between the reservoir and production tubing._

| `id` | Name | Description |
|---|---|---|
|partition-id:reference-data--WellboreOpeningType:OpenHole|Open Hole|Where the production casing is set above the reservoir with no cemented casing set through the reservoir interval. Open Hole completion achieves direct communication with the wellbore wall/reservoir to the production tubing (lower completion).|-|
|partition-id:reference-data--WellboreOpeningType:Perforated|Perforated|Opening created from explosive perforating through pipe. Perforating is the process of piercing the casing wall and the cement behind it to provide openings through which formation fluids may enter the borehole.|-|
|partition-id:reference-data--WellboreOpeningType:Screen|Screen|Mechanical Opening created from installation of a screen along the reservoir interval.|-|
|partition-id:reference-data--WellboreOpeningType:SlidingSleeve|Sliding Sleeve|Mechanical Opening created from installation of a sliding sleeve in the production tubing which can be opened (or closed) thus creating a flowpath  to the surface. |-|
|partition-id:reference-data--WellboreOpeningType:Slotted|Slotted Liner|Mechanical Opening created from installation of slotted liner along the reservoir interval. The slots allow hydraulic communication between the reservoir and the production tubing. This type includes holed or preperforated liner.|-|
|partition-id:reference-data--WellboreOpeningType:TubingPunch|Tubing Punch|Tubing punches enable circulation to be achieved between tubing and an annulus open to the reservoir.|-|

[Back to TOC](#TOC)

---

[Back to Milestone Overview](../README.md)