<a name="TOC"></a>

[[_TOC_]]

# Migration to `osdu:wks:reference-data--SeismicAttributeType:1.1.0`

Changes between [osdu:wks:reference-data--SeismicAttributeType:1.0.0](../../../E-R/reference-data/SeismicAttributeType.1.0.0.md) and [osdu:wks:reference-data--SeismicAttributeType:1.1.0](../../../E-R/reference-data/SeismicAttributeType.1.1.0.md) are listed below.

[//]: # "The Schema property change table contains manual comments, which must be protected? (Yes/No): No"
[//]: # "Please do not add any comments below this line. The following lines are auto-generated."

# Schema Changes

* Changed Governance
  * Old Governance: _LOCAL_
  * New Governance: **_OPEN_**

|Cumulative Name|Value Type|Title|Description|Migration/Recommendation|
|-----|-----|-----|-----|-----|
|_data_|_object_|_IndividualProperties_|_(No description)_|Changes in: Included Schema Fragment Version, Title, Description|
|_data.PropertyType_|_object_|_AbstractPropertyType_|_A more detailed property definition via Energistics PWLS 3 PropertyType. It provides a finer scope of the attribute type via the related UnitQuantity and PropertyType description. Fragment Description: A nested object holding the relationship to a PropertyType by id (uuid) and a derived, human-readable name._|Added property|
|data.PropertyType.PropertyTypeID<br> &rarr; [PropertyType](../../../E-R/reference-data/PropertyType.1.0.0.md)|string|Property Type ID|The relationship to the PropertyType reference data item, typically containing an Energistics PWLS 3 uuid. For better traceability and usability the property name is to be populated in the Name property.|Added property|
|data.PropertyType.Name|string|Name|The name of the PropertyType, de-normalized, derived from the record referenced in PropertyTypeID.|Added property|

[Back to TOC](#TOC)

---


[//]: # "End of section Schema Changes"

# Reference Data Changes

| `id` | Name | Description | Change Notes |
| ----- | ----- | ----- | ----- |
| partition-id:reference-data--SeismicAttributeType:Amplitude | Amplitude | Undifferentiated seismic data. | Changes in PropertyType |
| partition-id:reference-data--SeismicAttributeType:Coherence | Coherence | Measure of similarity. | Changes in PropertyType |
| partition-id:reference-data--SeismicAttributeType:Phase | Phase | Undifferentiated phase vector data. | Changes in PropertyType |
| partition-id:reference-data--SeismicAttributeType:Seismic | Time domain seismic data | DEPRECATED: Please use Code="SeismicDomainType:Time" with Name="Time" instead. Undifferentiated seismic data in time. | **DEPRECATED, superseded by Code: SeismicDomainType:Time**<br>Changes in InactiveIndicator, Description |

# Value Spreadsheet and Manifest

* &rarr; [Reference value workbook SeismicAttributeType.1.1.0.xlsx](../../../ReferenceValues/Published/SeismicAttributeType.1.1.0.xlsx)
* &rarr; [Manifest record SeismicAttributeType.1.1.0.json](../../../ReferenceValues/Manifests/reference-data/OPEN/SeismicAttributeType.1.1.0.json)

[Back to TOC](#TOC)

---

[//]: # "End of section Reference Data Changes"

# Links

* [Back to Milestone](README.md)
* [Back to Migration Guides](../README.md)
* [Back to Guides](../../README.md)