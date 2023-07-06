<a name="TOC"></a>

[[_TOC_]]

# Migration to `osdu:wks:reference-data--ParentMatchingRuleSets:1.1.0`

Changes between [osdu:wks:reference-data--ParentMatchingRuleSets:1.0.0](../../../E-R/reference-data/ParentMatchingRuleSets.1.0.0.md) and [osdu:wks:reference-data--ParentMatchingRuleSets:1.1.0](../../../E-R/reference-data/ParentMatchingRuleSets.1.1.0.md) are listed below.

[//]: # "The Schema property change table contains manual comments, which must be protected? (Yes/No): No"
[//]: # "Please do not add any comments below this line. The following lines are auto-generated."

# Schema Changes

|Cumulative Name|Value Type|Title|Description|Migration/Recommendation|
|-----|-----|-----|-----|-----|
|~~data.MatchingRuleSets[].Conditions[].TargetKind~~|~~string~~|~~Target Kind~~|~~DEPRECATED: Not used, previously: The target kind to query for.~~|Deprecated|
|_data.MatchingRuleSets[].ReplaceAttributes[]_|_object_|_ReplaceAttribute_|_The specifications for system attribute replacements. Fragment Description: A source and target system attribute specification to replace values._|Added property|
|data.MatchingRuleSets[].ReplaceAttributes[].SourceSystemAttribute|string|SourceSystemAttribute|The source system attribute delivering the value to replace.|Added property|
|data.MatchingRuleSets[].ReplaceAttributes[].TargetSystemAttribute|string|TargetSystemAttribute|The target system attribute receiving the value to replace.|Added property|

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