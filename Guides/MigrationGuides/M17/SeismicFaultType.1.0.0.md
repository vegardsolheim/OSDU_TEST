<a name="TOC"></a>

[[_TOC_]]

# Migration to `osdu:wks:reference-data--SeismicFaultType:1.0.1`

**_No schema change_**

The content of this reference list 
[`osdu:wks:reference-data--SeismicFaultType:1.0.1`](../../../E-R/reference-data/SeismicFaultType.1.0.1.md)
is now governed by PPDM. The description has been changed to _The geological type of fault that creates a seismic reflection._ One value got deprecated and superseded.

| `id` | Name | Description | Deprecated? |
|---|---|---|---|
|partition-id:reference-data--SeismicFaultType:Normal|Normal|Dip-slip fault with hanging wall moving down relative to foot wall.|-|
|partition-id:reference-data--SeismicFaultType:Oblique|Oblique|A fault with significant motion in strike and dip directions.|-|
|partition-id:reference-data--SeismicFaultType:Reverse|Reverse|High angle dip-slip fault with hanging wall moving up relative to footwall.|-|
|partition-id:reference-data--SeismicFaultType:Strikeslip|Strike-slip|DEPRECATED: Please use Code="StrikeSlip" with Name="StrikeSlip" instead. Fault with lateral slip.|DEPRECATED|
|partition-id:reference-data--SeismicFaultType:StrikeSlip|Strike-slip|Fault with lateral slip.|-|
|partition-id:reference-data--SeismicFaultType:Thrust|Thrust|Low angle dip-slip fault with hanging wall moving up relative to footwall.|-|

# References

* [Manifest](../../../ReferenceValues/Manifests/reference-data/OPEN/SeismicFaultType.1.0.1.json)
* [PPDM Value List](../../../ReferenceValues/Published/SeismicFaultType.1.0.1.xlsx)


[Back to TOC](#TOC)

---

# Links

* [Back to Milestone](README.md)
* [Back to Migration Guides](../README.md)
* [Back to Guides](../../README.md)
