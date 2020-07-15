# Data Quality

## Current Proposed Schemas

1. `DataQuality`, a tandem **work-product-component** record to the evaluated data record, see
    [markdown](../../E-R/work-product-component/DataQuality.1.0.0.md) and
    [schema](../../Authoring/work-product-component/DataQuality.1.0.0.json).
    * relates to the evaluated data record, which belongs to either of the
      following GroupTypes: `master-data`, `data-collection`, `work-product`
      or `work-product-component`.
    * contains an `AbstractBusinessRule`, which refers to rule/rule sets and their 
      run status (result) 
      [markdown](../../E-R/abstract/AbstractBusinessRule.1.0.0.md) and
      [schema](../../Authoring/abstract/AbstractBusinessRule.1.0.0.json).
    * contains an `AbstractQualityMetric` structure, a schema fragment, see 
      [markdown](../../E-R/abstract/AbstractQualityMetric.1.0.0.md) and
      [schema](../../Authoring/abstract/AbstractQualityMetric.1.0.0.json).
1. `AbstractBusinessRule`, the business rule, see
    [markdown](../../E-R/abstract/AbstractBusinessRule.1.0.0.md) and
    [schema](../../Authoring/abstract/AbstractBusinessRule.1.0.0.json). 
    * Such an `AbstractBusinessRule` aggregates relationships to 
      * `QualityDataRuleSet` items with their run status (on the set level), see
      [markdown](../../E-R/reference-data/QualityDataRuleSet.1.0.0.md), 
      [schema](../../Authoring/reference-data/QualityDataRuleSet.1.0.0.json)
      * individual `QualityDataRule` items with their individual run status, see
      [markdown](../../E-R/reference-data/QualityDataRule.1.0.0.md), 
      [schema](../../Authoring/reference-data/QualityDataRule.1.0.0.json).
1. `QualityDataRule`, an individual data quality rule (**reference-data**), see
    [markdown](../../E-R/reference-data/QualityDataRule.1.0.0.md) and
    [schema](../../Authoring/reference-data/QualityDataRule.1.0.0.json).
1. `QualityDataRuleSet`, a set of individual data quality rules (**reference-data**), see
    [markdown](../../E-R/reference-data/QualityDataRuleSet.1.0.0.md) and
    [schema](../../Authoring/reference-data/QualityDataRuleSet.1.0.0.json).
    

![DataQuality](../../E-R/_diagrams/work-product-component/DataQuality.1.0.0.png)
