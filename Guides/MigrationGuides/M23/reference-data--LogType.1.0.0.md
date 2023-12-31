<a name="TOC"></a>

[[_TOC_]]

# Migration to `osdu:wks:reference-data--LogType:1.0.1`

Changes between [osdu:wks:reference-data--LogType:1.0.0](../../../E-R/reference-data/LogType.1.0.0.md) and [osdu:wks:reference-data--LogType:1.0.1](../../../E-R/reference-data/LogType.1.0.1.md) are listed below.

[//]: # "The Schema property change table contains manual comments, which must be protected? (Yes/No): No"
[//]: # "Please do not add any comments below this line. The following lines are auto-generated."

# Schema Changes

* Changed Description
  * Old Description: _Used to describe the type of logs._
  * New Description: **_Used to describe the type of logs, like raw acquired, processed or interpreted._**

* Changed Governance
  * Old Governance: _LOCAL_
  * New Governance: **_OPEN_**

**_No Schema Changes._**

[//]: # "End of section Schema Changes"

# Reference Data Changes

| `id` | Name | Description | Change Notes |
| ----- | ----- | ----- | ----- |
| partition-id:reference-data--LogType:Acquired | Acquired | A  log, sometimes referred to as 'raw', which has been acquired and not processed yet. Such WellLogs are typically associated with a WellLogAcquisitionActivity. | Value added. |
| partition-id:reference-data--LogType:Composite | Composite | A single log created by splicing together two logs of the same type run at different times in the well; or by splicing two different types of log run at the same time. This log type is a kind of interpreted log. | Changes in Description |
| partition-id:reference-data--LogType:Edited | Edited | Logs, which have undergone depth shift, merge and other operations, a kind of processed log. | Changes in Description |
| partition-id:reference-data--LogType:Interpreted | Interpreted | An interpreted log. Such WellLogs are typically associated with a WellLogInterpretationActivity | Changes in Description |
| partition-id:reference-data--LogType:Processed | Processed | A WellLog, which has undergone some sort of editing and/or corrections. Such WellLogs are typically associated with a WellLogProcessingActivity. | Value added. |

# Value Spreadsheet and Manifest

* &rarr; [Reference value workbook LogType.1.0.1.xlsx](../../../ReferenceValues/Published/LogType.1.0.1.xlsx)
* &rarr; [Manifest record LogType.1.0.1.json](../../../ReferenceValues/Manifests/reference-data/OPEN/LogType.1.0.1.json)

[Back to TOC](#TOC)

---

[//]: # "End of section Reference Data Changes"

# Links

* [Back to Milestone](README.md)
* [Back to Migration Guides](../README.md)
* [Back to Guides](../../README.md)