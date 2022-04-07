# Milestone 12 Migration

## DataQuality schema changes

The previously defined Data Quality related schemas in OSDU have been updated to include certain additional attributes
to make the Business rule creation, execution, and score generation workflows suitable for broader use cases.

1. Migration of [AbstractQualityMetric.1.0.0 to AbstractQualityMetric.1.1.0](AbstractQualityMetric.1.0.0.md)
2. Migration of [QualityDataRule.1.0.0 to QualityDataRule.1.1.0](QualityDataRule.1.0.0.md) with inclusion of NEW reference-data type [DataRuleDimensionType.1.0.0](../../../E-R/reference-data/DataRuleDimensionType.1.0.0.md)
4. Migration of [QualityDataRuleSet.1.0.0 to QualityDataRuleSet.2.0.0](QualityDataRuleSet.1.0.0.md)
5. Migration of [DataQuality.1.0.0 to DataQuality.1.1.0](DataQuality.1.0.0.md)

Details of the overall usage of different Data Quality schemas are available in [WorkedExamples](../../../Examples/WorkedExamples/DataQuality/README.md).

# Links

* [Back to Migration Guides](../README.md)
* [Back to Guides](../../README.md)