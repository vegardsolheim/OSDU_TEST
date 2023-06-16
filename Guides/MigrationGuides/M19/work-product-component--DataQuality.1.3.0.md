<a name="TOC"></a>

[[_TOC_]]

# Migration to `osdu:wks:work-product-component--DataQuality:2.0.0`

Changes between [osdu:wks:work-product-component--DataQuality:1.3.0](../../../E-R/work-product-component/DataQuality.1.3.0.md) and [osdu:wks:work-product-component--DataQuality:2.0.0](../../../E-R/work-product-component/DataQuality.2.0.0.md) are listed below.

[//]: # The Schema property change table contains manual comments, which must be protected? (Yes/No): No
[//]: # "Please do not add any comments below this line. The following lines are auto-generated."

# Schema Changes

* Changed Description
  * Old Description: _This is used to store result from a run of Data Quality Metric Evaluation engine. Captures summary information, such as which Business rule-set(s) and rule(s) have been used, when this was run and by whom. Detailed result (such as which rule failed, for which meta data item and what was offending value causing the rule to fail) is meant to be made available in a file that is linked to this work-product component. Through Lineage Assertion, this can relate to the entities which were used for the run of Evaluation engine, such as a collection of wells whose meta data were inspected by using a set of rules._
  * New Description: **_This is used to store result from a run of Data Quality Metric Evaluation engine. Captures summary information, such as which rule-set(s) and rule(s) have been used, when this was run and by whom. Detailed result (such as which rule failed, for which meta data item and what was offending value causing the rule to fail) is meant to be made available in a file that is linked to this work-product component. Through Lineage Assertion, this can relate to the entities which were used for the run of Evaluation engine, such as a collection of wells whose meta data were inspected by using a set of rules._**

|Cumulative Name|Value Type|Title|Description|Migration/Recommendation|
|-----|-----|-----|-----|-----|
|data.EvaluatedDDMSDatasets[]|string|Evaluated DDMS Datasets|If the quality assessment dealt with dataset content, then this array of URIs will contain the references to the optimized DDMS content used in the assessment. The reference is expected to be a member of the EvaluatedRecordID's data.DDMSDatasets[] list of URIs.|Added property|
|data.EvaluatedKind|string|Evaluated Kind|The EvaluatedRecordID's kind.|Added property|
|data.DataQualityRuleSetID &rarr; [DataQualityRuleSet](../../../E-R/reference-data/DataQualityRuleSet.1.0.0.md)|string|Data Quality Rule Set ID|The DataQualityRuleSet aggregating other rule sets and/or individual DataQualityRule instances, individually weighted in the context of the DataQualityRuleSet. This property is practically mandatory.|Added property|
|data.StartDateTime|string|Start Date Time|The date-time at which the quality assessment started.|Added property|
|_data.DataRules[]_|_object_|_DataRule_|_The data rules part of this assessment. Fragment Description: The QualityDataRule and the QualityDataRule properties captured at the time of assessment._|Added property|
|data.DataRules[].DataQualityRuleID &rarr; [DataQualityRule](../../../E-R/reference-data/DataQualityRule.1.0.0.md)|string|Data Quality Rule ID|The reference to the individual DataQualityRule record ID, mandatory.|Added property|
|data.DataRules[].DataRulePurposeTypeID &rarr; [DataRulePurposeType](../../../E-R/reference-data/DataRulePurposeType.1.0.0.md)|string|Data Rule Purpose Type ID|The rule's purpose in the context of this QualityDataRuleSet as captured during the assessment.|Added property|
|data.DataRules[].DataRuleStatement|string|Data Rule Statement|The rule's statement as captured during the assessment.|Added property|
|data.DataRules[].Weight|number|Weight|The rule's weight in the context of the QualityDataRuleSet as captured during the assessment.|Added property|
|data.DataRules[].DataRuleDimensionTypeID &rarr; [DataRuleDimensionType](../../../E-R/reference-data/DataRuleDimensionType.1.0.0.md)|string|Data Rule Dimension Type ID|The rule's dimension type reference as captured during the assessment.|Added property|
|data.DataRules[].StatusID &rarr; [QualityDataRuleStatus](../../../E-R/reference-data/QualityDataRuleStatus.1.0.0.md)|string|Status ID|The rules evaluation status, e.g., Active, Inactive, Development.|Added property|
|data.DataRules[].ExecutionTime|number|Execution Time|The time it took to perform the assessment of this rule.|Added property|
|_data.DataRules[].AssessmentResults[]_|_object_|_AssessmentResult_|_The assessment results for this this rule. Fragment Description: The assessment of an executed QualityDataRule._|Added property|
|data.DataRules[].AssessmentResults[].AssessmentStateID &rarr; [QualityAssessmentState](../../../E-R/reference-data/QualityAssessmentState.1.0.0.md)|string|Assessment State ID|The assessment state for this rule.|Added property|
|data.DataRules[].AssessmentResults[].AssessmentResultID|string|Assessment Result ID|The unique identifier of an assessment result in the AssessmentResults[] array. This identifier becomes relevant if the assessments run over arrays of objects. Typically the 'local object identifier' of the assessed object will be used. Example: WellLog has Curves[], then Curves[].CurveID would be used as AssessmentResultID.|Added property|
|_data.DataRules[].AssessmentResults[].ExtensionProperties_|_object_|_Extension Properties_|_An extension point to add properties, which are not searchable._|Added property|
|data.DataRules[].AssessmentResults[].ExtensionProperties|object|Extension Properties|An extension point to add properties, which are not searchable.|Added property|
|data.MethodID &rarr; [QualityAssessmentMethod](../../../E-R/reference-data/QualityAssessmentMethod.1.0.0.md)|string|Method ID|The reference to the assessment calculation method.|Added property|
|data.Score|number|Score|The assessment score in % aggregated for this dimension type.|Added property|
|_data.DimensionMetrics[]_|_object_|_DimensionMetric_|_The individual scores per dimension. Fragment Description: The assessment score per data rule dimension type and its weight._|Added property|
|data.DimensionMetrics[].DataRuleDimensionTypeID &rarr; [DataRuleDimensionType](../../../E-R/reference-data/DataRuleDimensionType.1.0.0.md)|string|Data Rule Dimension Type ID|The reference to the DataRuleDimensionType, to which score and weight are associated.|Added property|
|data.DimensionMetrics[].Score|number|Score|The assessment score in % aggregated for this dimension type.|Added property|
|data.DimensionMetrics[].Weight|number|Weight|The weight factor for this score for the overall score,|Added property|

[Back to TOC](#TOC)

---


[//]: # "End of section Schema Changes"

# Links

* [Back to Milestone](README.md)
* [Back to Migration Guides](../README.md)
* [Back to Guides](../../README.md)