<a name="TOC"></a>

[[_TOC_]]

# Migration to `osdu:wks:reference-data--ResourceSecurityClassification:1.0.0`

Changes between [osdu:wks:reference-data--ResourceSecurityClassification:1.0.0](../../../E-R/reference-data/ResourceSecurityClassification.1.0.0.md) and [osdu:wks:reference-data--ResourceSecurityClassification:1.0.0](../../../E-R/reference-data/ResourceSecurityClassification.1.0.0.md) are listed below.

[//]: # "The Schema property change table contains manual comments, which must be protected? (Yes/No): No"
[//]: # "Please do not add any comments below this line. The following lines are auto-generated."

# Schema Changes

**_No Schema Changes._**

[//]: # "End of section Schema Changes"

# Reference Data Changes

| `id` | Name | Description | Change Notes |
| ----- | ----- | ----- | ----- |
| partition-id:reference-data--ResourceSecurityClassification:CLASSIFIED | CLASSIFIED | DEPRECATED: Original SDU classification label 'classified'. | **DEPRECATED**<br>Changes in InactiveIndicator, Description |
| partition-id:reference-data--ResourceSecurityClassification:CONFIDENTIAL | CONFIDENTIAL | DEPRECATED: Please use Code="Confidential" with Name="Confidential" instead. Original SDU classification label 'confidential'. | **DEPRECATED, superseded by Code: Confidential**<br>Changes in InactiveIndicator, Description |
| partition-id:reference-data--ResourceSecurityClassification:MOST-CONFIDENTIAL | MOST-CONFIDENTIAL | DEPRECATED: Please use Code="Secret" with Name="Secret" instead. Original SDU classification label 'most-confidential'. | **DEPRECATED, superseded by Code: Secret**<br>Changes in InactiveIndicator, Description |
| partition-id:reference-data--ResourceSecurityClassification:RESTRICTED | RESTRICTED | DEPRECATED: Original SDU classification label 'restricted'. | **DEPRECATED**<br>Changes in InactiveIndicator, Description |

# Value Spreadsheet and Manifest

* [Reference value workbook ResourceSecurityClassification.1.0.0.xlsx](../../../ReferenceValues/Published/ResourceSecurityClassification.1.0.0.xlsx)
* [Manifest record ResourceSecurityClassification.1.0.0.json](../../../ReferenceValues/Manifests/reference-data/LOCAL/ResourceSecurityClassification.1.0.0.json)

[Back to TOC](#TOC)

---

[//]: # "End of section Reference Data Changes"

# Links

* [Back to Milestone](README.md)
* [Back to Migration Guides](../README.md)
* [Back to Guides](../../README.md)