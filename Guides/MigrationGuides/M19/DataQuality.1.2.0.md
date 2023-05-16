<a name="TOC"></a>

[[_TOC_]]

# Migration to `osdu:wks:work-product-component--DataQuality:1.3.0`

Changes between [osdu:wks:work-product-component--DataQuality:1.2.0](../../../E-R/work-product-component/DataQuality.1.2.0.md) and [osdu:wks:work-product-component--DataQuality:1.3.0](../../../E-R/work-product-component/DataQuality.1.3.0.md) are listed below.

[//]: # "Please do not add any comments below this line. The following lines are auto-generated."

# Schema Changes

|Cumulative Name|Value Type|Title|Description|Migration/Recommendation|
|-----|-----|-----|-----|-----|
|data.EvaluatedDDMSDatasets[]|string|Evaluated DDMS Datasets|If the quality assessment dealt with dataset content, then this array of URIs will contain the references to the optimized DDMS content used in the assessment. The reference is expected to be a member of the EvaluatedRecordID's data.DDMSDatasets[] list of URIs.|Added property|
|data.EvaluatedKind|string|Evaluated Kind|The EvaluatedRecordID's kind.|Added property|
|data.DataRuleSetID &rarr; [QualityDataRuleSet](../../../E-R/reference-data/QualityDataRuleSet.2.1.0.md)|string|Data Rule Set ID|The QualityDataRuleSet aggregating other rule sets and/or individual QualityDataRule instances, individually weighted in the context of the QualityDataRuleSet. From version 2.1.0 on this property is practically mandatory.|Added property|
|data.StartDateTime|string|Start Date Time|The date-time at which the quality assessment started.|Added property|
|_data.DataRules[]_|_object_|_DataRule_|_The data rules part of this assessment. Fragment Description: The QualityDataRule and the QualityDataRule properties captured at the time of assessment._|Added property|
|data.DataRules[].DataRuleID &rarr; [QualityDataRule](../../../E-R/reference-data/QualityDataRule.1.1.0.md)|string|Data Rule ID|The reference to the individual QualityDataRule record ID, mandatory.|Added property|
|data.DataRules[].DataRulePurposeTypeID &rarr; [DataRulePurposeType](../../../E-R/reference-data/DataRulePurposeType.1.0.0.md)|string|Data Rule Purpose Type ID|The rule's purpose in the context of this QualityDataRuleSet as captured during the assessment.|Added property|
|data.DataRules[].DataRuleStatement|string|Data Rule Statement|The rule's statement as captured during the assessment.|Added property|
|data.DataRules[].Weight|number|Weight|The rule's weight in the context of the QualityDataRuleSet as captured during the assessment.|Added property|
|data.DataRules[].DataRuleDimensionTypeID &rarr; [DataRuleDimensionType](../../../E-R/reference-data/DataRuleDimensionType.1.0.0.md)|string|Data Rule Dimension Type ID|The rule's dimension type reference as captured during the assessment.|Added property|
|_data.AssessmentResults[]_|_object_|_AssessmentResult_|_The assessment results for each rule. Fragment Description: The assessment of an executed QualityDataRule._|Added property|
|data.AssessmentResults[].DataRuleID &rarr; [QualityDataRule](../../../E-R/reference-data/QualityDataRule.1.1.0.md)|string|Data Rule ID|The reference to the individual QualityDataRule record ID, mandatory.|Added property|
|data.AssessmentResults[].ExecutionTime|number|Execution Time|The time it took to perform the assessment of this rule.|Added property|
|data.AssessmentResults[].AssessmentStateID &rarr; [QualityAssessmentState](../../../E-R/reference-data/QualityAssessmentState.1.0.0.md)|string|Assessment State ID|The assessment state for this rule.|Added property|
|_data.AssessmentResults[].ExtensionProperties_|_object_|_Extension Properties_|_An extension point to add parameters, which are not searchable._|Added property|
|data.AssessmentResults[].ExtensionProperties|object|Extension Properties|An extension point to add parameters, which are not searchable.|Added property|
|data.MethodID &rarr; [QualityAssessmentMethod](../../../E-R/reference-data/QualityAssessmentMethod.1.0.0.md)|string|Method ID|The reference to the assessment calculation method.|Added property|
|data.Score|number|Score|The assessment score in % aggregated for this dimension type.|Added property|
|_data.DimensionMetrics[]_|_object_|_DimensionMetric_|_The individual scores per dimension. Fragment Description: The assessment score per data rule dimension type and its weight._|Added property|
|data.DimensionMetrics[].DataRuleDimensionTypeID &rarr; [DataRuleDimensionType](../../../E-R/reference-data/DataRuleDimensionType.1.0.0.md)|string|Data Rule Dimension Type ID|The reference to the DataRuleDimensionType, to which score and weight are associated.|Added property|
|data.DimensionMetrics[].Score|number|Score|The assessment score in % aggregated for this dimension type.|Added property|
|data.DimensionMetrics[].Weight|number|Weight|The weight factor for this score for the overall score,|Added property|
|~~_data.BusinessRules_~~|~~_object_~~|~~_AbstractBusinessRule_~~|~~_DEPRECATED: The BusinessRules on which this quality evaluation is based on combined with the run status results. Fragment Description: The business rule is a collection of one or more data rule sets with their run status as well as a collection of individual rules with their run status._~~|Deprecated|
|~~_data.BusinessRules.DataRuleSets[]_~~|~~_object_~~|~~_DataRuleSets_~~|~~_The list of data rule sets that is relevant for this business process. Each data rule set reference is associated with a run-status._~~|Deprecated|
|~~data.BusinessRules.DataRuleSets[].DataRuleSetID &rarr; [QualityDataRuleSet](../../../E-R/reference-data/QualityDataRuleSet.2.1.0.md)~~|~~string~~|~~DataRuleSet ID~~|~~The relationship to the QualityDataRuleSet.~~|Deprecated|
|~~data.BusinessRules.DataRuleSets[].DataRuleSetRunStatus~~|~~boolean~~|~~DataRuleSet Run Status~~|~~True if data ruleset rule has passed, False if data ruleset rule dit not pass.~~|Deprecated|
|~~_data.BusinessRules.DataRules[]_~~|~~_object_~~|~~_DataRules_~~|~~_The list of individual data rules that is relevant for this business process. Each data rule reference is associated with a run-status._~~|Deprecated|
|~~data.BusinessRules.DataRules[].DataRuleID &rarr; [QualityDataRule](../../../E-R/reference-data/QualityDataRule.1.1.0.md)~~|~~string~~|~~DataRule ID~~|~~The relationship to the individual QualityDataRule.~~|Deprecated|
|~~data.BusinessRules.DataRules[].DataRuleRunStatus~~|~~boolean~~|~~DataRule Run Status~~|~~True if data rule has passed, False if data rule did not pass.~~|Deprecated|
|~~_data.QualityMetric_~~|~~_object_~~|~~_AbstractQualityMetric_~~|~~_DEPRECATED: The list of evaluated quality metrics for the evaluated data record including scores per quality rule dimension type. Fragment Description: Generic quality metric schema fragment containing the universal properties for data profiling and data metrics of OSDU objects._~~|Deprecated|
|~~data.QualityMetric.RunDateTime~~|~~string~~|~~Run Date Time~~|~~Run timestamp of the Business data quality ruleset.~~|Deprecated|
|~~data.QualityMetric.MetadataCountTotal~~|~~number~~|~~Metadata Count Total~~|~~Total number of metadata attributes for object in scope.~~|Deprecated|
|~~data.QualityMetric.MetadataNull~~|~~number~~|~~Metadata Null~~|~~The count of total number where metadata is not populated.~~|Deprecated|
|~~data.QualityMetric.MetadataCountFormat~~|~~number~~|~~Metadata Count Format~~|~~Total number of attributes defined in reference value lists.~~|Deprecated|
|~~data.QualityMetric.MetadataFormat~~|~~number~~|~~Metadata Format~~|~~The count of total number where attribute follows the defined reference value lists.~~|Deprecated|
|~~data.QualityMetric.MetadataCountPattern~~|~~number~~|~~Metadata Count Pattern~~|~~Total number of attributes with a pattern.~~|Deprecated|
|~~data.QualityMetric.MetadataPattern~~|~~number~~|~~Metadata Pattern~~|~~The count of total number of attributes that follow pattern.~~|Deprecated|
|~~data.QualityMetric.MetadataCountRequired~~|~~number~~|~~Metadata Count Required~~|~~Total number required attributes.~~|Deprecated|
|~~data.QualityMetric.MetadataCountRequiredTrue~~|~~number~~|~~Metadata Count Required True~~|~~The count of required metadata that are not populated.~~|Deprecated|
|~~data.QualityMetric.MetadataCountAdditionalProperty~~|~~number~~|~~Metadata Count Additional Property~~|~~Total number of additional properties.~~|Deprecated|
|~~data.QualityMetric.MetadataAdditionalPropertiesTrue~~|~~number~~|~~Metadata Additional Properties True~~|~~The count of total number of additional properties that are not populated.~~|Deprecated|
|~~data.QualityMetric.MetadataScore~~|~~number~~|~~Metadata Score~~|~~The score in % for the evaluated record.~~|Deprecated|

[Back to TOC](#TOC)

---


[//]: # "End of section Schema Changes"

# Links

* [Back to Milestone](README.md)
* [Back to Migration Guides](../README.md)
* [Back to Guides](../../README.md)