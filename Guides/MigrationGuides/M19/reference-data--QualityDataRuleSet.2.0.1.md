<a name="TOC"></a>

[[_TOC_]]

# Migration to `osdu:wks:reference-data--QualityDataRuleSet:2.1.0`

Changes between [osdu:wks:reference-data--QualityDataRuleSet:2.0.1](../../../E-R/reference-data/QualityDataRuleSet.2.0.1.md) and [osdu:wks:reference-data--QualityDataRuleSet:2.1.0](../../../E-R/reference-data/QualityDataRuleSet.2.0.1.md) are listed below.

[//]: # The Schema property change table contains manual comments, which must be protected? (Yes/No): No
[//]: # "Please do not add any comments below this line. The following lines are auto-generated."

# Schema Changes

* Changed Description
  * Old Description: _DEPRECATED: superseded by DataQualityRuleSet. A set of data quality rules to assess a specific aspect in the trustworthiness of data._
  * New Description: **_A set of data quality rules to assess a specific aspect in the trustworthiness of data._**

|Cumulative Name|Value Type|Title|Description|Migration/Recommendation|
|-----|-----|-----|-----|-----|
|data.DataRuleSetIDs[] &rarr; [QualityDataRuleSet](../../../E-R/reference-data/QualityDataRuleSet.2.0.1.md)|string|Data Rule Set I Ds|An aggregation of other DataRuleSet instances, which are more specialized.|Added property|
|data.DataRules[].DataRuleID &rarr; [QualityDataRule](../../../E-R/reference-data/QualityDataRule.1.1.1.md)|string|Data Rule Id|The reference to the individual QualityDataRule aggregated by this QualityDataRuleSet.|Changes in: Description|
|data.DataRules[].Weight|number|Weight|The weight factor assigned to this rule in the current QualityDataRuleSet.|Added property|

[Back to TOC](#TOC)

---


[//]: # "End of section Schema Changes"

# Reference Data Changes

# Reference Data Changes

**_Error obtaining change data._**

[//]: # "End of section Reference Data Changes"

# Links

* [Back to Milestone](README.md)
* [Back to Migration Guides](../README.md)
* [Back to Guides](../../README.md)