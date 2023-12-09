<a name="TOC"></a>

[[_TOC_]]

# Migration to `osdu:wks:reference-data--PermeabilityMeasurementType:1.0.0`

Changes between [osdu:wks:reference-data--PermeabilityMeasurementType:1.0.0](../../../E-R/reference-data/PermeabilityMeasurementType.1.0.0.md) and [osdu:wks:reference-data--PermeabilityMeasurementType:1.0.0](../../../E-R/reference-data/PermeabilityMeasurementType.1.0.0.md) are listed below.

[//]: # "The Schema property change table contains manual comments, which must be protected? (Yes/No): No"
[//]: # "Please do not add any comments below this line. The following lines are auto-generated."

# Schema Changes

* Changed Description
  * Old Description: _The kind of permeability measurement applied in, e.g., routine core analysis._
  * New Description: **_The method used in routine core analysis to measure the ability of gas or fluid to flow through a sample._**

**_No Schema Changes._**

[//]: # "End of section Schema Changes"

# Reference Data Changes

| `id` | Name | Description | Change Notes |
| ----- | ----- | ----- | ----- |
| partition-id:reference-data--PermeabilityMeasurementType:Gas | Gas | The property of rock samples that allows the passage of a gas (air, nitrogen, or helium) through the body in the presence of a differential pressure and usually should be corrected for non-Darcy effects. | Changes in AttributionAuthority |
| partition-id:reference-data--PermeabilityMeasurementType:Klinkenberg | Klinkenberg | Slippage-corrected gas permeability by either several measurements of gas permeability at different mean pressure and extrapolation to infinite pressure or measuring one single gas permeability and using a empirical correlation (e.g., Jones, 1987) | Changes in AttributionAuthority |
| partition-id:reference-data--PermeabilityMeasurementType:PressureDecay | Pressure decay | A type of unsteady state gas permeability technique resulting in a maximum permeability to gas in crushed rock samples | Value added. |
| partition-id:reference-data--PermeabilityMeasurementType:Probe | Probe | (Or Profile) Highly resolved measurements of permeability which is performed on slabbed cores especially in formations where conventional plug analysis cannot adequately capture the degree of heterogeneity | Changes in Description, AttributionAuthority |
| partition-id:reference-data--PermeabilityMeasurementType:PulseDecay | Pulse decay | Method designed for low permeability rock samples in an as-received state resulting in a relative permeability | Value added. |
| partition-id:reference-data--PermeabilityMeasurementType:SteadyState | Steady state | A physical condition in permeability measurement in which the flow rate of fluid passing through the core sample is steady (no change with time) for a constant applied ∆P at the ends of the sample | Value added. |
| partition-id:reference-data--PermeabilityMeasurementType:UnsteadyState | Unsteady state | A physical condition in permeability measurement in which the flow rate of fluid passing through the core sample is not steady (changes with time) | Value added. |

# Value Spreadsheet and Manifest

* &rarr; [PPDM Association URL<br>_(Requires a PPDM member or guest account)_](https://refval.ppdm.org/dist/ReferenceList.php?searchListname=Permeability_Measurement_Method)
* &rarr; [Manifest record PermeabilityMeasurementType.1.0.1.json](../../../ReferenceValues/Manifests/reference-data/OPEN/PermeabilityMeasurementType.1.0.1.json)

[Back to TOC](#TOC)

---

[//]: # "End of section Reference Data Changes"

# Links

* [Back to Milestone](README.md)
* [Back to Migration Guides](../README.md)
* [Back to Guides](../../README.md)