<a name="TOC"></a>

[[_TOC_]]

# Migration to `osdu:wks:reference-data--ResourceLifecycleStatus:1.0.0`

Changes between [osdu:wks:reference-data--ResourceLifecycleStatus:1.0.0](../../../E-R/reference-data/ResourceLifecycleStatus.1.0.0.md) and [osdu:wks:reference-data--ResourceLifecycleStatus:1.0.0](../../../E-R/reference-data/ResourceLifecycleStatus.1.0.0.md) are listed below.

[//]: # "The Schema property change table contains manual comments, which must be protected? (Yes/No): No"
[//]: # "Please do not add any comments below this line. The following lines are auto-generated."

# Schema Changes

**_No Schema Changes._**

[//]: # "End of section Schema Changes"

# Reference Data Changes

| `id` | Name | Description | Change Notes |
| ----- | ----- | ----- | ----- |
| partition-id:reference-data--ResourceLifecycleStatus:Accepted | Accepted | When the ingestion process has completed successfully. | Value added. |
| partition-id:reference-data--ResourceLifecycleStatus:ACCEPTED | ACCEPTED | DEPRECATED: Please use Code="Accepted" with Name="Accepted" instead. When the ingestion process has completed successfully. | **DEPRECATED, superseded by Code: Accepted**<br>Changes in InactiveIndicator, Description |
| partition-id:reference-data--ResourceLifecycleStatus:Loading | Loading | When the ingestion process received a request to create a resource. | Value added. |
| partition-id:reference-data--ResourceLifecycleStatus:LOADING | LOADING | DEPRECATED: Please use Code="Loading" with Name="Loading" instead. When the ingestion process received a request to create a resource. | **DEPRECATED, superseded by Code: Loading**<br>Changes in InactiveIndicator, Description |
| partition-id:reference-data--ResourceLifecycleStatus:Received | Received | After 'Received', the resource records are created and the content file is placed into storage.  | Value added. |
| partition-id:reference-data--ResourceLifecycleStatus:RECIEVED | RECIEVED | DEPRECATED: Please use Code="Received" with Name="Received" instead. After RECEIVED, the resource records are created and the content file is placed into storage.  | **DEPRECATED, superseded by Code: Received**<br>Changes in InactiveIndicator, Description |
| partition-id:reference-data--ResourceLifecycleStatus:Rescinded | Rescinded | When a resource is logically deleted from the data platform.  This means that the data, metadata, and content (e.g. file(s) and/or DDMS content) should not be used.  | Value added. |
| partition-id:reference-data--ResourceLifecycleStatus:RESCINDED | RESCINDED | DEPRECATED: Please use Code="Rescinded" with Name="Rescinded" instead. When a resource is logically deleted from the data platform.  This means that the data, metadata, and content file(s) should not be used.  | **DEPRECATED, superseded by Code: Rescinded**<br>Changes in InactiveIndicator, Description |

# Value Spreadsheet and Manifest

* [Reference value workbook ResourceLifecycleStatus.1.0.0.xlsx](../../../ReferenceValues/Published/ResourceLifecycleStatus.1.0.0.xlsx)
* [Manifest record ResourceLifecycleStatus.1.0.0.json](../../../ReferenceValues/Manifests/reference-data/FIXED/ResourceLifecycleStatus.1.0.0.json)

[Back to TOC](#TOC)

---

[//]: # "End of section Reference Data Changes"

# Links

* [Back to Milestone](README.md)
* [Back to Migration Guides](../README.md)
* [Back to Guides](../../README.md)