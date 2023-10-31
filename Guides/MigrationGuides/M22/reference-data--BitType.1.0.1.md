<a name="TOC"></a>

[[_TOC_]]

# Migration to `osdu:wks:reference-data--BitType:1.0.2`

Changes between [osdu:wks:reference-data--BitType:1.0.1](../../../E-R/reference-data/BitType.1.0.1.md) and [osdu:wks:reference-data--BitType:1.0.2](../../../E-R/reference-data/BitType.1.0.2.md) are listed below.

[//]: # "The Schema property change table contains manual comments, which must be protected? (Yes/No): No"
[//]: # "Please do not add any comments below this line. The following lines are auto-generated."

# Schema Changes

* Changed Governance
  * Old Governance: _FIXED_
  * New Governance: **_OPEN_**


**_WARNING: This schema version migration has to deal with breaking changes! Removed properties are listed in table below._**

|Cumulative Name|Value Type|Title|Description|Migration/Recommendation|
|-----|-----|-----|-----|-----|
|data.NameAlias[].AliasNameTypeID &rarr; [AliasNameType](../../../E-R/reference-data/AliasNameType.1.0.0.md)|string|Alias Name Type Id|A classification of alias names such as by role played or type of source, such as regulatory name, regulatory code, company code, international standard name, etc.|**_Breaking Change: REMOVED_**|
|data.NameAlias[].DefinitionOrganisationID &rarr; [StandardsOrganisation](../../../E-R/reference-data/StandardsOrganisation.1.0.0.md) &rarr; [Organisation](../../../E-R/master-data/Organisation.1.2.0.md)|string|Definition Organisation Id|The StandardsOrganisation (reference-data) or Organisation (master-data) that provided the name (the source).|**_Breaking Change: REMOVED_**|

[Back to TOC](#TOC)

---

|Cumulative Name|Value Type|Title|Description|Migration/Recommendation|
|-----|-----|-----|-----|-----|
|data.NameAlias[].AliasNameTypeID<br> &rarr; [AliasNameType](../../../E-R/reference-data/AliasNameType.1.0.0.md)|string|Alias Name Type Id|A classification of alias names such as by role played or type of source, such as regulatory name, regulatory code, company code, international standard name, etc.|Added property|
|data.NameAlias[].DefinitionOrganisationID<br> &rarr; [reference-data--StandardsOrganisation](../../../E-R/reference-data/StandardsOrganisation.1.0.0.md)<br> &rarr; [master-data--Organisation](../../../E-R/master-data/Organisation.1.2.0.md)|string|Definition Organisation Id|The StandardsOrganisation (reference-data) or Organisation (master-data) that provided the name (the source).|Added property|

[Back to TOC](#TOC)

---


[//]: # "End of section Schema Changes"

# Reference Data Changes

**_No Reference Value Changes._**

# Value Spreadsheet and Manifest

* [Reference value workbook BitType.1.0.2.xlsx](../../../ReferenceValues/Published/BitType.1.0.2.xlsx)
* [Manifest record BitType.1.0.2.json](../../../ReferenceValues/Manifests/reference-data/OPEN/BitType.1.0.2.json)

[Back to TOC](#TOC)

---

[//]: # "End of section Reference Data Changes"

# Links

* [Back to Milestone](README.md)
* [Back to Migration Guides](../README.md)
* [Back to Guides](../../README.md)