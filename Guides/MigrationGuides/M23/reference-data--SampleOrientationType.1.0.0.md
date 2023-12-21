<a name="TOC"></a>

[[_TOC_]]

# Migration to `osdu:wks:reference-data--SampleOrientationType:1.0.0`

Changes between [osdu:wks:reference-data--SampleOrientationType:1.0.0](../../../E-R/reference-data/SampleOrientationType.1.0.0.md) and [osdu:wks:reference-data--SampleOrientationType:1.0.0](../../../E-R/reference-data/SampleOrientationType.1.0.0.md) are listed below.

[//]: # "The Schema property change table contains manual comments, which must be protected? (Yes/No): No"
[//]: # "Please do not add any comments below this line. The following lines are auto-generated."

# Schema Changes

* Changed Description
  * Old Description: _The sample orientation direction, which describes the core sample's relationship to the bedding or drilling direction._
  * New Description: **_The orientation of the long axis of a rock sample, relative to the bedding in the source or to the wellbore path._**

**_No Schema Changes._**

[//]: # "End of section Schema Changes"

# Reference Data Changes

| `id` | Name | Description | Change Notes |
| ----- | ----- | ----- | ----- |
| partition-id:reference-data--SampleOrientationType:Angle | Angle | Samples cut at an angle other than horizontal or perpendicular usually for purposes of geomechanical testing. Commonly applies to 'Angle to bedding.' | Value added. |
| partition-id:reference-data--SampleOrientationType:Axial | Axial | DEPRECATED: Please use Code="VerticalToBorehole" with Name="Vertical to borehole" instead. The rock sample is oriented along the drilling direction, not aligned with the bedding plane as in Horizontal and Vertical. | **DEPRECATED, superseded by Code: VerticalToBorehole**<br>Changes in InactiveIndicator, Description, AttributionAuthority |
| partition-id:reference-data--SampleOrientationType:AxialPerpendicular | Axial perpendicular | The rock sample is oriented perpendicular to the drilling direction, not aligned with the bedding plane as in Horizontal and Vertical. | Changes in Name, InactiveIndicator, AttributionAuthority |
| partition-id:reference-data--SampleOrientationType:Horizontal | Horizontal | No Description | Changes in InactiveIndicator, AttributionAuthority |
| partition-id:reference-data--SampleOrientationType:HorizontalToBedding | Horizontal to bedding | Samples including plugs that are cut parallel to the bedding planes evident in the core. | Value added. |
| partition-id:reference-data--SampleOrientationType:HorizontalToBorehole | Horizontal to borehole | Samples including plugs cut horizontally to the long axis of a conventional core and all rotary sidewall cores which are collected horizontal to borehole. | Value added. |
| partition-id:reference-data--SampleOrientationType:Vertical | Vertical | No Description | Changes in InactiveIndicator, AttributionAuthority |
| partition-id:reference-data--SampleOrientationType:VerticalToBedding | Vertical to bedding | Samples including plugs that are cut perpendicular to the bedding planes evident in the core. | Value added. |
| partition-id:reference-data--SampleOrientationType:VerticalToBorehole | Vertical to borehole | Samples including plugs that are cut parallel to the long axis of a conventional core or mini plugs that are cut from horizontal rotary sidewall core plugs. | Value added. |

# Value Spreadsheet and Manifest

* &rarr; [PPDM Association URL<br>_(Requires a PPDM member or guest account)_](https://refval.ppdm.org/dist/ReferenceList.php?searchListname=Sample_Orientation_Type)
* &rarr; [Manifest record SampleOrientationType.1.0.1.json](../../../ReferenceValues/Manifests/reference-data/FIXED/SampleOrientationType.1.0.1.json)

[Back to TOC](#TOC)

---

[//]: # "End of section Reference Data Changes"

# Links

* [Back to Milestone](README.md)
* [Back to Migration Guides](../README.md)
* [Back to Guides](../../README.md)