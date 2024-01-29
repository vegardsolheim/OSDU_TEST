<a name="TOC"></a>

[[_TOC_]]

# Migration to `osdu:wks:reference-data--ProspectType:1.0.0`

Changes between [osdu:wks:reference-data--ProspectType:1.0.0](../../../E-R/reference-data/ProspectType.1.0.0.md) and [osdu:wks:reference-data--ProspectType:1.0.0](../../../E-R/reference-data/ProspectType.1.0.0.md) are listed below.

PPDM govens the content, thus this list is declared OPEN governance in OSDU.

[//]: # "The Schema property change table contains manual comments, which must be protected? (Yes/No): No"
[//]: # "Please do not add any comments below this line. The following lines are auto-generated."

# Schema Changes

* Changed Governance
  * Old Governance: _LOCAL_
  * New Governance: **_OPEN_**

**_No Schema Changes._**

[//]: # "End of section Schema Changes"

# Reference Data Changes

| `id` | Name | Description | Change Notes |
| ----- | ----- | ----- | ----- |
| partition-id:reference-data--ProspectType:Stratigraphic.Backreef | Backreef | Porous carbonate reservoir behind a reef margin. | Changes in Name |
| partition-id:reference-data--ProspectType:Stratigraphic.Beach | Beach | Reservoir is sand beach on a marine margin. | Changes in Name |
| partition-id:reference-data--ProspectType:Stratigraphic.Channel | Channel | Reservoir is sand fill in a river channel. | Changes in Name |
| partition-id:reference-data--ProspectType:Stratigraphic.DeltaSand | Delta sand | Reservoir is river deposits at the marine margin. | Changes in Name |
| partition-id:reference-data--ProspectType:Stratigraphic.Pinchout | Pinchout | Reservoir is porous sand tapering updip into shale. | Changes in Name |
| partition-id:reference-data--ProspectType:Stratigraphic.PinnacleReef | Pinnacle reef | Isolated carbonate reef in marine shale. | Changes in Name |
| partition-id:reference-data--ProspectType:Stratigraphic.Reef | Reef | Porous carbonate reef | Changes in Name |
| partition-id:reference-data--ProspectType:Stratigraphic.ReefMargin | Reef margin | Carbonate reef margin with updip and top seals of marine shale | Changes in Name |
| partition-id:reference-data--ProspectType:Stratigraphic.SandBar | Sand bar | Reservoir is sand bar deposited in a river. | Changes in Name |
| partition-id:reference-data--ProspectType:Stratigraphic.StackedPay | Stacked pay | Multiple hydrocarbon reservoir zones in a thick vertical section. | Changes in Name |
| partition-id:reference-data--ProspectType:Stratigraphic.TurbiditeSand | Turbidite sand | Reservoir is sand moved by gravity flow down the continental margin and deposited as a sand lens in the basin. | Changes in Name |
| partition-id:reference-data--ProspectType:Stratigraphic.Unconformity | Unconformity | Reservoir rock is overlain by non-porous sediments deposited after a major gap in the geological time record. | Changes in Name |
| partition-id:reference-data--ProspectType:Structural.Anticline | Anticline | Reservoir is convex-upward sequence of porous rocks capped by a seal (impermeable rock). | Changes in Name |
| partition-id:reference-data--ProspectType:Structural.Duplex | Duplex | A principal trapping feature is a volume of rock bound by thrust faults below and above. | Value added. |
| partition-id:reference-data--ProspectType:Structural.FaultPlane | Fault plane | Reservoir is porous rock abutting a sealing fault or non-permeable rock across the fault. | Changes in Name |
| partition-id:reference-data--ProspectType:Structural.Horst | Horst | A principal trapping feature is a raised fault block bounded by normal faults. | Value added. |
| partition-id:reference-data--ProspectType:Structural.NormalFault | Normal fault | A principal trapping feature a high-angle fault where the hanging wall moved downward relative to the footwall. | Value added. |
| partition-id:reference-data--ProspectType:Structural.SaltDome | Salt dome | Porous rocks deformed and sealed by a salt diapir moving upward through the strata. | Changes in Name |
| partition-id:reference-data--ProspectType:Structural.SaltWall | Salt wall | The trap is provided by the margin of a salt dome. | Value added. |
| partition-id:reference-data--ProspectType:Structural.StrikeSlipFault | Strike slip fault | A principal trapping feature is a fault surface that is usually near vertical; the opposing sides have moved left or right with very little vertical motion. | Value added. |
| partition-id:reference-data--ProspectType:Structural.Subsalt | Subsalt | Reservoir is tilted or deformed porous sediments beneath a salt layer. | Changes in Name |
| partition-id:reference-data--ProspectType:Structural.Syncline | Syncline | A principal trapping feature is a fold with younger layers closer to the center of the structure. | Value added. |
| partition-id:reference-data--ProspectType:Structural.ThrustFault | Thrust fault | A principal trapping feature is a low-angle fault with older rocks pushed above younger rocks. | Value added. |
| partition-id:reference-data--ProspectType:Structural.ThrustSheet | Thrust sheet | A principal trapping feature is a large sheetlike body of rock that has moved a long distance (several km) above a thrust fault. | Value added. |
| partition-id:reference-data--ProspectType:StructuralStratigraphic.FaultImbricate | Fault imbricate | Porous reservoir capped by top seal and laterally truncated by sealing fault. | Changes in Name |
| partition-id:reference-data--ProspectType:StructuralStratigraphic.Hybrid | Hybrid trap | DEPRECATED: Please use Code="StructuralStratigraphic.HybridTrap" with Name="Hybrid trap" instead. Prospect involves more than one trapping constraint. | **DEPRECATED, superseded by Code: StructuralStratigraphic.HybridTrap**<br>Changes in Name, NameAlias, Description |
| partition-id:reference-data--ProspectType:StructuralStratigraphic.HybridTrap | Hybrid trap | Prospect involves more than one trapping constraint. | Changes in Name |
| partition-id:reference-data--ProspectType:Unconventional.Hydrodynamic | Hydrodynamic | DEPRECATED: Please use Code="Unconventional.HydrodynamicTrap" with Name="Hydrodynamic" instead. Hydrocarbons trapped by a flowing aquifer in reservoir. | **DEPRECATED, superseded by Code: Unconventional.HydrodynamicTrap**<br>Changes in Name, NameAlias, Description |
| partition-id:reference-data--ProspectType:Unconventional.HydrodynamicTrap | Hydrodynamic | Hydrocarbons trapped by a flowing aquifer in reservoir. | Changes in Name, NameAlias |
| partition-id:reference-data--ProspectType:Unconventional.Shale | Shale | Hydrocarbon-bearing shale requiring specialized unconventional completion methods. | Changes in Name |
| partition-id:reference-data--ProspectType:Unconventional.TightSand | Tight sand | Very low porosity sand requiring specialized unconventional completion methods. | Changes in Name |

# Value Spreadsheet and Manifest

* &rarr; [PPDM Association URL<br>_(Requires a PPDM member or guest account)_](https://refval.ppdm.org/dist/ReferenceList.php?searchListname=Prospect_Type)
* &rarr; [Manifest record ProspectType.1.1.0.json](../../../ReferenceValues/Manifests/reference-data/OPEN/ProspectType.1.1.0.json)

[Back to TOC](#TOC)

---

[//]: # "End of section Reference Data Changes"

# Links

* [Back to Milestone](README.md)
* [Back to Migration Guides](../README.md)
* [Back to Guides](../../README.md)