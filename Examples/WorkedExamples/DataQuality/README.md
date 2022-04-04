<a name="TOC">Table of Contents</a>

[[_TOC_]]

# Usage of `work-product-component--DataQuality`

Identifying the fit-for-purpose data is important for any consumer of a data platform. This can be done by creating
quality rules for the data for performing different quality checks.

OSDU has defined a number of schemas for the creation of Business rule(s) and rule-set(s) as required, and the generated
work-product-component indicating the overall quality of the data for the evaluated OSDU data type record.

- [`work-product-component--DataQuality:1.1.0`](../../../E-R/work-product-component/DataQuality.1.1.0.md) is used to
  store the results from a run of Data Quality Metric Evaluation engine. It captures summary information, such as which
  Business rule-set(s) and rule(s) have been used, when this was run and by whom. It also captures the evaluated quality
  metrics for the evaluated OSDU data type record.
    - [`AbstractBusinessRules:1.0.0`](../../../E-R/abstract/AbstractBusinessRule.1.0.0.md) schema fragment defines the
      Business Rule, which is a collection of one or more data quality rule-sets with their run status, as well as a
      collection of individual data quality rules with their run status.
    - [`AbstractQualityMetric:1.1.0`](../../../E-R/abstract/AbstractQualityMetric.1.1.0.md) schema fragment contains the
      properties for data profiling and data metrics of OSDU data types.
- [`reference-data--QualityDataRule:1.1.0`](../../../E-R/reference-data/QualityDataRule.1.1.0.md) is used to create data
  quality rule(s), and the output of rule(s) execution is stored
  in [work-product-component--DataQuality](../../../E-R/work-product-component/DataQuality.1.1.0.md).
- [`reference-data--QualityDataRuleSet:2.0.0`](../../../E-R/reference-data/QualityDataRuleSet.2.0.0.md) is used as a
  collection of multiple data quality rules.

The entity relationships are shown in the diagram below:

![Entity Relationships](EntityRelationships/OSDU_DataQuality_Entities.png)

The different data elements
of [`work-product-component--DataQuality:1.1.0`](../../../E-R/work-product-component/DataQuality.1.1.0.md) have
undergone revision.

This document outlines the specific revision in the different schemas and relationship
to `work-product-component--DataQuality`. This document also provides example of how multiple data quality rules can be
created for a `master-data--Wellbore` OSDU data type, and how the data quality metric score is stored in
`work-product-component--DataQuality` record after the rules are executed.

## Changes compared to `work-product-component--DataQuality:1.0.0`

The purpose of the new changes were:

### 1. [`AbstractQualityMetric:1.1.0`](../../../E-R/abstract/AbstractQualityMetric.1.1.0.md) &rarr; data.QualityMetric.MetadataScore

This example illustrates how quality rules can be created for a wellbore schema and how the quality score is stored in
work-product-component DataQuality record after the rules are executed.

Below is a snippet of a data block of a master-data-Wellbore record. Complete record [here](master-data/wellbore.json)

```
"data": {
    "FacilityID": "Example External Facility Identifier",
    "FacilityTypeID": "namespace:reference-data--FacilityType:Well:",
    "FacilityOperators": [
      {
        "FacilityOperatorID": "Example Facility Operator ID",
        "FacilityOperatorOrganisationID": "namespace:master-data--Organisation:SomeUniqueOrganisationID:",
        "EffectiveDateTime": "2020-02-13T09:13:15.55Z",
        "TerminationDateTime": "2020-02-13T09:13:15.55Z"
      }
    ],
    "FacilityName": "Example FacilityName",
    "FacilityStates": [
      {
        "EffectiveDateTime": "2020-02-13T09:13:15.55Z",
        "TerminationDateTime": "2020-02-13T09:13:15.55Z",
        "FacilityStateTypeID": "namespace:reference-data--FacilityStateType:Planning:"
      }
    ],
    "FacilityEvents": [
      {
        "FacilityEventTypeID": "namespace:reference-data--FacilityEventType:Abandon:",
        "EffectiveDateTime": "2020-02-13T09:13:15.55Z",
        "TerminationDateTime": "2020-02-13T09:13:15.55Z"
      }
    ],
    "VerticalMeasurements": [
      {
        "VerticalMeasurementID": "Example VerticalMeasurementID",
        "EffectiveDateTime": "2020-02-13T09:13:15.55Z",
        "VerticalMeasurement": 1456,
        "TerminationDateTime": "2020-02-13T09:13:15.55Z",
        "VerticalMeasurementTypeID": "namespace:reference-data--VerticalMeasurementType:PBD:"
      },
      {
        "VerticalMeasurementID": "Example VerticalMeasurementID",
        "EffectiveDateTime": "2020-02-13T09:13:15.55Z",
        "VerticalMeasurement": 250,
        "TerminationDateTime": "2020-02-13T09:13:15.55Z",
        "VerticalMeasurementTypeID": "namespace:reference-data--VerticalMeasurementType:KB:"
      }
    ],
    "kind":"osdu:wks:master-data-Wellbore:1.0.0",
    "id":"namespace:master-data--Wellbore:c7c421a7-f496-5aef-8093-298c32bfdea9"
}
```

For such a wellbore record, the completeness rules for Quality check that can be created which check for two attributes
not being null.

Rule 1 can have check on FacilityName not being null. Complete record [here](reference-data/QualityDataRule1.json)

```
"data":
{
    "Name": "Completeness rule for FacilityName",
    "DataRuleStatement": "FacilityName should not be null",
    "DataRuleRevision": "Example DataRuleRevision",
    "DataRuleStatus": "Example DataRuleStatus",
    "DataRuleDimensionTypeID": "namespace:reference-data--DataRuleDimensionType:Completeness:",
    "id": "namespace:reference-data--QualityDataRule:CompletenessRule1"
}
```

Rule 2. Complete record [here](reference-data/QualityDataRule2.json)

```
"data":
{
    "Name": "Completeness rule for FacilityTypeID",
    "DataRuleStatement": "FacilityTypeID should not be null",
    "DataRuleRevision": "Example DataRuleRevision",
    "DataRuleStatus": "Example DataRuleStatus",
    "DataRuleDimensionTypeID": "namespace:reference-data--DataRuleDimensionType:Completeness:",
    "id": "namespace:reference-data--QualityDataRule:CompletenessRule2"
}
```

The validity rules which can be created for two attributes having expected values can be like below:

Rule 3. Complete record [here](reference-data/QualityDataRule3.json)

```
"data":
{
    "Name": "Validity rule for VerticalMeasurement",
    "DataRuleStatement": "VerticalMeasurements.VerticalMeasurement should be greater than 1000m when VerticalMeasurements.VerticalMeasurementTypeID is namespace:reference-data--VerticalMeasurementType:PBD",
    "DataRuleRevision": "Example DataRuleRevision",
    "DataRuleStatus": "Example DataRuleStatus",
    "DataRuleDimensionTypeID": "namespace:reference-data--DataRuleDimensionType:Validity:",
    "id": "namespace:reference-data--QualityDataRule:ValidityRule1"
}
```

Rule 4. Complete record [here](reference-data/QualityDataRule4.json)

```
"data":
{
    "Name": "Validity rule for VerticalMeasurement",
    "DataRuleStatement": "VerticalMeasurements.VerticalMeasurement should be less than 200m when VerticalMeasurements.VerticalMeasurementTypeID is namespace:reference-data--VerticalMeasurementType:KB",
    "DataRuleRevision": "Example DataRuleRevision",
    "DataRuleStatus": "Example DataRuleStatus",
    "DataRuleDimensionTypeID": "namespace:reference-data--DataRuleDimensionType:Validity:",
    "id": "namespace:reference-data--QualityDataRule:ValidityRule2"
}
```

These 4 rules can be combined into a ruleset. Complete record [here](reference-data/QualityDataRuleSet.json)

```
"data":
{
    "Name": "Ruleset for osdu:wks:master-data--Wellbore:1.0.0",
    "DataRules": [
      {
        "DataRuleID": "namespace:reference-data--QualityDataRule:CompletenessRule1",
        "DataRulePurposeClass": "namespace:reference-data--DataRulePurposeType:Information:"
      },
      {
        "DataRuleID": "namespace:reference-data--QualityDataRule:CompletenessRule2",
        "DataRulePurposeClass": "namespace:reference-data--DataRulePurposeType:Information:"
      },
      {
        "DataRuleID": "namespace:reference-data--QualityDataRule:ValidityRule1",
        "DataRulePurposeClass": "namespace:reference-data--DataRulePurposeType:Error:"
      },
      {
        "DataRuleID": "namespace:reference-data--QualityDataRule:ValidityRule2",
        "DataRulePurposeClass": "namespace:reference-data--DataRulePurposeType:Error:"
      }
    ],
    "EvaluatedKind": "osdu:wks:master-data-Wellbore:1.0.0",
    "id": "namespace:reference-data--QualityDataRuleSet:ddb4a48e-4a6c-5b24-8163-b73157564deb",
}
```

When these rules are executed for the given wellbore entity record, a DataQuality record is generated which contains the
details about the quality rules executed and overall quality score for the record as per those rules. For the example
wellbore record, both the completeness rules and ValidityRule1 will pass. validityRule2 will fail as VerticalMeasurement
in the record is greater than 200m. Since 3 rules out of 4 are passing, QualityMetric.MetadataScore will be 75%.

The generated DataQuality record after ruleset execution would be like below. Complete
record [here](work-product-component/DataQuality.json)

```
{
    "EvaluatedRecordID": "namespace:master-data--Wellbore:c7c421a7-f496-5aef-8093-298c32bfdea9",
    "BusinessRules": {
      "DataRuleSets": [
        {
          "DataRuleSetID": "namespace:reference-data--QualityDataRuleSet:ddb4a48e-4a6c-5b24-8163-b73157564deb",
          "DataRuleSetRunStatus": true
        }
      ],
      "DataRules": [
        {
            "DataRuleID": "namespace:reference-data--QualityDataRule:CompletenessRule1",
            "DataRuleRunStatus": true
        },
        {
            "DataRuleID": "namespace:reference-data--QualityDataRule:CompletenessRule2",
            "DataRuleRunStatus": true
        },
        {
            "DataRuleID": "namespace:reference-data--QualityDataRule:ValidityRule1",
            "DataRuleRunStatus": true
        },
        {
            "DataRuleID": "namespace:reference-data--QualityDataRule:ValidityRule2",
            "DataRuleRunStatus": false
        }
      ]
    },
    "QualityMetric": {
      "RunDateTime": "2022-03-27T09:13:15.55Z",
      "MetadataScore": 75
    }
}
```

## Use Case for having different Scoring for Multiple DataRuleSets

example.... ...

