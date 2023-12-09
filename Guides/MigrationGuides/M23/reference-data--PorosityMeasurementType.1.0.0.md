<a name="TOC"></a>

[[_TOC_]]

# Migration to `osdu:wks:reference-data--PorosityMeasurementType:1.0.0`

Changes between [osdu:wks:reference-data--PorosityMeasurementType:1.0.0](../../../E-R/reference-data/PorosityMeasurementType.1.0.0.md) and [osdu:wks:reference-data--PorosityMeasurementType:1.0.0](../../../E-R/reference-data/PorosityMeasurementType.1.0.0.md) are listed below.

[//]: # "The Schema property change table contains manual comments, which must be protected? (Yes/No): No"
[//]: # "Please do not add any comments below this line. The following lines are auto-generated."

# Schema Changes

* Changed Description
  * Old Description: _The kind of porosity measurement applied in, e.g., routine core analysis._
  * New Description: **_The method of porosity measurement used to determine basic rock properties by routine core analysis (RCA) and crushed rock analysis. Not for special core analysis._**

**_No Schema Changes._**

[//]: # "End of section Schema Changes"

# Reference Data Changes

| `id` | Name | Description | Change Notes |
| ----- | ----- | ----- | ----- |
| partition-id:reference-data--PorosityMeasurementType:BrineSaturation | Brine saturation | Brine fills the connected pore volume. Porosity is determined as brine volume divided by bulk volume. | Changes in Name, NameAlias, Description, AttributionAuthority |
| partition-id:reference-data--PorosityMeasurementType:HeliumInjection | Helium injection | Helium fills the connected pore volume. Porosity is determined as helium volume divided by bulk volume. | Changes in Name, NameAlias, Description, AttributionAuthority |
| partition-id:reference-data--PorosityMeasurementType:Other | Other | Historical or unusual method; details should be captured in remarks | Value added. |
| partition-id:reference-data--PorosityMeasurementType:SummationOfFluids | Summation of fluids | The pore volume is computed by measuring and summing oil, gas, and water volumes present in a freshly recovered core sample. Porosity is determined by dividing pore volume by bulk volume of the rock sample. | Value added. |

# Value Spreadsheet and Manifest

* &rarr; [PPDM Association URL<br>_(Requires a PPDM member or guest account)_](https://refval.ppdm.org/dist/ReferenceList.php?searchListname=%20Porosity_Measurement_Method)
* &rarr; [Manifest record PorosityMeasurementType.1.0.1.json](../../../ReferenceValues/Manifests/reference-data/OPEN/PorosityMeasurementType.1.0.1.json)

[Back to TOC](#TOC)

---

[//]: # "End of section Reference Data Changes"

# Links

* [Back to Milestone](README.md)
* [Back to Migration Guides](../README.md)
* [Back to Guides](../../README.md)