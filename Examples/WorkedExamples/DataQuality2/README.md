<a name="TOC">Table of Contents</a>

[[_TOC_]]

# Usage of `work-product-component--DataQuality`

Here the entity relationship diagram for the items involved in the use case below:

![OSDU DataQuality Entities](EntityRelationships/OSDU_DataQuality_Entities.png)

## Use Case Example

In the following example use case, multiple data rules can be aggregated into one data rule set for `abstract--WPCGroupType.DDMSDatasets` of TOC Pyrolysis Analysis data, and how the data quality assessment results and metric scores are stored for each data rule and the integrated data rule set in `work-product-component--DataQuality` record. The data rule set results are then used in `abstract--TechnicalAssurance` to describe the Pyrolysis Analysis data suitability for Source Rock Screening.

For such `abstract--WPCGroupType.DDMSDatasets`, rules of **Validity data quality dimension** and **Consistency data quality dimension** can be created to check
for TOC Pyrolysis Analysis measurements having expected values and overall suitability for consumption in source rock screening.

### 1. **Validity** QualityDataRule # 1

<details>

<summary markdown="span">Validity QualityDataRule # 1 to check for "Hydrogen Index HI value should not be negative" JSON Schema Fragment Example</summary>

<OsduImportJSON>[Validity QualityDataRule1, Full](reference-data/QualityDataRule1-Validity-HINotNegative.json#only.data)</OsduImportJSON>

```json
{
  "data": {
    "Name": "Validity rule for HydrogenIndex",
    "ExternalRuleID": "Example ExternalRuleID",
    "DataRuleStatement": "HydrogenIndex should not be negative",
    "DataRuleRevision": "Example DataRuleRevision",
    "DataRuleStatus": "Example DataRuleStatus",
    "DataRuleCreatedOn": "2020-02-13T09:13:15.55Z",
    "DataRuleCreatedBy": "Example DataRuleCreatedBy",
    "DataRulePublishedOn": "2020-02-13T09:13:15.55Z",
    "DataRuleUpdatedOn": "2020-02-13T09:13:15.55Z",
    "DataRuleDimensionTypeID": "partition_id:reference-data--DataRuleDimensionType:Validity:",
    "ExtensionProperties": {}
  }
}
```

</details>

### 2. **Validity** QualityDataRule # 2

<details>

<summary markdown="span">Validity QualityDataRule # 2 to check for "Oxygen Index OI should not be outside allowed range" JSON Schema Fragment Example</summary>

<OsduImportJSON>[Validity QualityDataRule2, Full](reference-data/QualityDataRule2-Validity-OINotOutsideRange.json#only.data)</OsduImportJSON>

```json
{
  "data": {
    "Name": "Validity rule for OxygenIndex",
    "ExternalRuleID": "Example ExternalRuleID",
    "DataRuleStatement": "OxygenIndex should not be outside allowed range",
    "DataRuleRevision": "Example DataRuleRevision",
    "DataRuleStatus": "Example DataRuleStatus",
    "DataRuleCreatedOn": "2020-02-13T09:13:15.55Z",
    "DataRuleCreatedBy": "Example DataRuleCreatedBy",
    "DataRulePublishedOn": "2020-02-13T09:13:15.55Z",
    "DataRuleUpdatedOn": "2020-02-13T09:13:15.55Z",
    "DataRuleDimensionTypeID": "partition_id:reference-data--DataRuleDimensionType:Validity:",
    "ExtensionProperties": {}
  }
}
```

</details>

### 3. **Validity** QualityDataRule # 3

<details>

<summary markdown="span">Validity QualityDataRule # 3 to check for "Organic Matter Production Index PI value should not be outside allowed range" JSON Schema Fragment Example</summary>

<OsduImportJSON>[Validity QualityDataRule3, Full](reference-data/QualityDataRule3-Validity-PINotOutsideRange.json#only.data)</OsduImportJSON>

```json
{
  "data": {
    "Name": "Validity rule for ProductionIndex",
    "ExternalRuleID": "Example ExternalRuleID",
    "DataRuleStatement": "ProductionIndex should not be outside allowed range",
    "DataRuleRevision": "Example DataRuleRevision",
    "DataRuleStatus": "Example DataRuleStatus",
    "DataRuleCreatedOn": "2020-02-13T09:13:15.55Z",
    "DataRuleCreatedBy": "Example DataRuleCreatedBy",
    "DataRulePublishedOn": "2020-02-13T09:13:15.55Z",
    "DataRuleUpdatedOn": "2020-02-13T09:13:15.55Z",
    "DataRuleDimensionTypeID": "partition_id:reference-data--DataRuleDimensionType:Validity:",
    "ExtensionProperties": {}
  }
}
```

</details>

Similarly, rules of **Validity data quality dimension** can be created to check for S1, S2, S3, TMax and TOC having expected
values.

### 4. **Consistency** QualityDataRule # 1

<details>

<summary markdown="span">Consistency QualityDataRule # 1 to check for "TOC and source potential S2 values combination should be consistent" JSON Schema Fragment Example</summary>

<OsduImportJSON>[Consistency QualityDataRule1, Full](reference-data/QualityDataRule1-Consistency-SourcePotentialConsistent.json#only.data)</OsduImportJSON>

```json
{
  "data": {
    "Name": "Consistency rule for SourcePotential",
    "ExternalRuleID": "Example ExternalRuleID",
    "DataRuleStatement": "TOC and source potential S2 values combination should be consistent",
    "DataRuleRevision": "Example DataRuleRevision",
    "DataRuleStatus": "Example DataRuleStatus",
    "DataRuleCreatedOn": "2020-02-13T09:13:15.55Z",
    "DataRuleCreatedBy": "Example DataRuleCreatedBy",
    "DataRulePublishedOn": "2020-02-13T09:13:15.55Z",
    "DataRuleUpdatedOn": "2020-02-13T09:13:15.55Z",
    "DataRuleDimensionTypeID": "partition_id:reference-data--DataRuleDimensionType:Consistency:",
    "ExtensionProperties": {}
  }
}
```

</details>

### 5. QualityDataRuleSet (with 9 different data quality rules)

The above different data quality rules can then be aggregated into a rule-set for `data.EvaluatedKind`
= `osdu:wks:DDMSDatasets`.

<details>

<summary markdown="span">QualityDataRuleSet to check for to check for the dataset score against Source Rock Screening rules JSON Schema Fragment Example</summary>

<OsduImportJSON>[QualityDataRuleSet, Full](reference-data/QualityDataRuleSet1-SourceRockScreening.json#only.data)</OsduImportJSON>

```json
{
  "data": {
    "Name": "Ruleset for osdu:wks:DDMSDatasets",
    "DataRuleSetIDs": [],
    "DataRules": [
      {
        "DataRuleID": "namespace:reference-data--QualityDataRule:CGG.ValidityHI:",
        "DataRulePurposeClass": "namespace:reference-data--DataRulePurposeType:Warning:"
      },
      {
        "DataRuleID": "namespace:reference-data--QualityDataRule:CGG.ValidityOI:",
        "DataRulePurposeClass": "namespace:reference-data--DataRulePurposeType:Warning:"
      },
      {
        "DataRuleID": "namespace:reference-data--QualityDataRule:CGG.ValidityPI:",
        "DataRulePurposeClass": "namespace:reference-data--DataRulePurposeType:Warning:"
      },
      {
        "DataRuleID": "namespace:reference-data--QualityDataRule:CGG.ValidityS1:",
        "DataRulePurposeClass": "namespace:reference-data--DataRulePurposeType:Warning:"
      },
      {
        "DataRuleID": "namespace:reference-data--QualityDataRule:CGG.ValidityS2:",
        "DataRulePurposeClass": "namespace:reference-data--DataRulePurposeType:Warning:"
      },
      {
        "DataRuleID": "namespace:reference-data--QualityDataRule:CGG.ValidityS3:",
        "DataRulePurposeClass": "namespace:reference-data--DataRulePurposeType:Warning:"
      },
      {
        "DataRuleID": "namespace:reference-data--QualityDataRule:CGG.ValidityTMax:",
        "DataRulePurposeClass": "namespace:reference-data--DataRulePurposeType:Warning:"
      },
      {
        "DataRuleID": "namespace:reference-data--QualityDataRule:CGG.ValidityTOC:",
        "DataRulePurposeClass": "namespace:reference-data--DataRulePurposeType:Warning:"
      },
      {
        "DataRuleID": "namespace:reference-data--QualityDataRule:CGG.ConsistencySourcePotential:",
        "DataRulePurposeClass": "namespace:reference-data--DataRulePurposeType:Warning:"
      }
    ],
    "EvaluatedKind": "osdu:wks:DDMSDatasets:",
    "ExtensionProperties": {}
  }
}
```

</details>

### 6. `work-product-component--DataQuality` 

A record generated with `data.DataRules`, `data.AssessmentResults` and `data.DimenstionMetrics`  from aggregating multiple data rules into a single data rule-set.

When the above rules are executed for the DDMSDatasets with TOC Pyrolysis Analysis data,
a `work-product-component--DataQuality` record is generated, which contains the details about the rules executed, the score of each rule, the aggregation rule-set and the
overall quality score for the record as per the aggregation of those rules. 
In this example of TOC Pyrolysis Data, let us say the following rules of validity have passed ("ValidityHI", "ValidityOI", "ValidityPI", "ValidityS1", "ValidityS2", "ValidityS3"), while the remaining rules have failed ("ValidityTMax", "ValidityTOC"). Let us also say that the consistency rule has failed ("ConsistencySourcePotential"). The weight attribute for each data rule is here important to the overall score calculations as data would have a lower quality score if S2 and TMax values are misleading, hence they were assigned higher weights. 
Since 6 rules out of 9 are passing, but "ValidyTMax" and "ConsistencySourcePotential" that failed have a higher weight, the source rock screening `data.Score` can be then calculated with `WeightedAverageAssessment` as the `data.MethodID` to be 57.5%. The `data.DimensionMetrics.Score` for each `DataRuleDimensionTypeID` can be calculated the same way to be 0% with a weight of 0.15 for Consistency and 67.65% with a weight of 0.85 for Validity.

<details>

<summary markdown="span"><code>work-product-component--DataQuality</code> record generated with <code>data.Score</code> = 57.5% after rule-set execution JSON Schema Fragment Example</summary>

<OsduImportJSON>[`work-product-component-DataQuality` with `data.Score` from Aggregated Single QualityDataRuleSet, Full](work-product-component/DataQuality1.json#only.data)</OsduImportJSON>

```json
{
  "data": {
    "Datasets": [
      "namespace:dataset--AnyDataset:SomeUniqueAnyDatasetID:"
    ],
    "Artefacts": [
      {
        "RoleID": "namespace:reference-data--ArtefactRole:AdaptedContent:",
        "ResourceKind": "namespace:source_name:group_type--IndividualType:0.0.0",
        "ResourceID": "namespace:dataset--AnyDataset:SomeUniqueAnyDatasetID:"
      }
    ],
    "IsExtendedLoad": true,
    "IsDiscoverable": true,
    "EvaluatedRecordID": "namespace:work-product-component--SampleAnalyses:53cf0bae-355b-461b-9d60-a6800d451315:",
    "EvaluatedDDMSDatasets": [
      "urn://wddms-3/uuid:20840361-adc0-4842-999b-5639bd07bb38"
    ],
    "EvaluatedKind": "osdu:wks:group-type--EntityType:2",
    "DataRuleSetID": "namespace:reference-data--QualityDataRuleSet:CGG.SourceRockScreening:",
    "StartDateTime": "2020-02-13T09:13:15.55Z",
    "DataRules": [
      {
        "DataRuleID": "namespace:reference-data--QualityDataRule:CGG.ValidityHI:",
        "DataRulePurposeTypeID": "namespace:reference-data--DataRulePurposeType:Warning:",
        "DataRuleStatement": "HydrogenIndex should not be negative",
        "Weight": 0.075,
        "DataRuleDimensionTypeID": "namespace:reference-data--DataRuleDimensionType:Validity:"
      },
      {
        "DataRuleID": "namespace:reference-data--QualityDataRule:CGG.ValidityOI:",
        "DataRulePurposeTypeID": "namespace:reference-data--DataRulePurposeType:Warning:",
        "DataRuleStatement": "OxygenIndex should not be outside allowed range",
        "Weight": 0.075,
        "DataRuleDimensionTypeID": "namespace:reference-data--DataRuleDimensionType:Validity:"
      },
      {
        "DataRuleID": "namespace:reference-data--QualityDataRule:CGG.ValidityPI:",
        "DataRulePurposeTypeID": "namespace:reference-data--DataRulePurposeType:Warning:",
        "DataRuleStatement": "ProductionIndex should not be outside allowed range",
        "Weight": 0.075,
        "DataRuleDimensionTypeID": "namespace:reference-data--DataRuleDimensionType:Validity:"
      },
      {
        "DataRuleID": "namespace:reference-data--QualityDataRule:CGG.ValidityS1:",
        "DataRulePurposeTypeID": "namespace:reference-data--DataRulePurposeType:Warning:",
        "DataRuleStatement": "S1 should not be outside allowed range",
        "Weight": 0.075,
        "DataRuleDimensionTypeID": "namespace:reference-data--DataRuleDimensionType:Validity:"
      },
      {
        "DataRuleID": "namespace:reference-data--QualityDataRule:CGG.ValidityS2:",
        "DataRulePurposeTypeID": "namespace:reference-data--DataRulePurposeType:Warning:",
        "DataRuleStatement": "S2 should not be outside allowed range",
        "Weight": 0.2,
        "DataRuleDimensionTypeID": "namespace:reference-data--DataRuleDimensionType:Validity:"
      },
      {
        "DataRuleID": "namespace:reference-data--QualityDataRule:CGG.ValidityS3:",
        "DataRulePurposeTypeID": "namespace:reference-data--DataRulePurposeType:Warning:",
        "DataRuleStatement": "S3 should not be outside allowed range",
        "Weight": 0.075,
        "DataRuleDimensionTypeID": "namespace:reference-data--DataRuleDimensionType:Validity:"
      },
      {
        "DataRuleID": "namespace:reference-data--QualityDataRule:CGG.ValidityTMax:",
        "DataRulePurposeTypeID": "namespace:reference-data--DataRulePurposeType:Warning:",
        "DataRuleStatement": "TMax should not be outside allowed range",
        "Weight": 0.2,
        "DataRuleDimensionTypeID": "namespace:reference-data--DataRuleDimensionType:Validity:"
      },
      {
        "DataRuleID": "namespace:reference-data--QualityDataRule:CGG.ValidityTOC:",
        "DataRulePurposeTypeID": "namespace:reference-data--DataRulePurposeType:Warning:",
        "DataRuleStatement": "TOC should not be negative and TOC should not be outside allowed range",
        "Weight": 0.075,
        "DataRuleDimensionTypeID": "namespace:reference-data--DataRuleDimensionType:Validity:"
      },
      {
        "DataRuleID": "namespace:reference-data--QualityDataRule:CGG.ConsistencySourcePotential:",
        "DataRulePurposeTypeID": "namespace:reference-data--DataRulePurposeType:Warning:",
        "DataRuleStatement": "TOC and source potential S2 values combination should be consistent",
        "Weight": 0.15,
        "DataRuleDimensionTypeID": "namespace:reference-data--DataRuleDimensionType:Consistency:"
      }
    ],
    "AssessmentResults": [
      {
        "DataRuleID": "namespace:reference-data--QualityDataRule:CGG.ValidityHI:",
        "ExecutionTime": 23.0,
        "AssessmentStateID": "namespace:reference-data--QualityAssessmentState:Pass:",
        "ExtensionProperties": {}
      },
      {
        "DataRuleID": "namespace:reference-data--QualityDataRule:CGG.ValidityOI:",
        "ExecutionTime": 23.0,
        "AssessmentStateID": "namespace:reference-data--QualityAssessmentState:Pass:",
        "ExtensionProperties": {}
      },
      {
        "DataRuleID": "namespace:reference-data--QualityDataRule:CGG.ValidityPI:",
        "ExecutionTime": 23.0,
        "AssessmentStateID": "namespace:reference-data--QualityAssessmentState:Pass:",
        "ExtensionProperties": {}
      },
      {
        "DataRuleID": "namespace:reference-data--QualityDataRule:CGG.ValidityS1:",
        "ExecutionTime": 23.0,
        "AssessmentStateID": "namespace:reference-data--QualityAssessmentState:Pass:",
        "ExtensionProperties": {}
      },
      {
        "DataRuleID": "namespace:reference-data--QualityDataRule:CGG.ValidityS2:",
        "ExecutionTime": 23.0,
        "AssessmentStateID": "namespace:reference-data--QualityAssessmentState:Pass:",
        "ExtensionProperties": {}
      },
      {
        "DataRuleID": "namespace:reference-data--QualityDataRule:CGG.ValidityS2:",
        "ExecutionTime": 23.0,
        "AssessmentStateID": "namespace:reference-data--QualityAssessmentState:Pass:",
        "ExtensionProperties": {}
      },
      {
        "DataRuleID": "namespace:reference-data--QualityDataRule:CGG.ValidityS3:",
        "ExecutionTime": 23.0,
        "AssessmentStateID": "namespace:reference-data--QualityAssessmentState:Pass:",
        "ExtensionProperties": {}
      },
      {
        "DataRuleID": "namespace:reference-data--QualityDataRule:CGG.ValidityTMax:",
        "ExecutionTime": 23.0,
        "AssessmentStateID": "namespace:reference-data--QualityAssessmentState:Fail:",
        "ExtensionProperties": {}
      },
      {
        "DataRuleID": "namespace:reference-data--QualityDataRule:CGG.ValidityTOC:",
        "ExecutionTime": 23.0,
        "AssessmentStateID": "namespace:reference-data--QualityAssessmentState:Pass:",
        "ExtensionProperties": {}
      },
      {
        "DataRuleID": "namespace:reference-data--QualityDataRule:CGG.ConsistencySourcePotential:",
        "ExecutionTime": 23.0,
        "AssessmentStateID": "namespace:reference-data--QualityAssessmentState:Fail:",
        "ExtensionProperties": {}
      }
    ],
    "MethodID": "namespace:reference-data--QualityAssessmentMethod:WeightedAverageAssessment:",
    "Score": 57.5,
    "DimensionMetrics": [
      {
        "DataRuleDimensionTypeID": "namespace:reference-data--DataRuleDimensionType:Validity:",
        "Score": 67.65,
        "Weight": 0.85
      },
      {
        "DataRuleDimensionTypeID": "namespace:reference-data--DataRuleDimensionType:Consistency:",
        "Score": 0,
        "Weight": 0.15
      }
    ]
  }
}
```

</details>

Since the source rock screening data rule-set did not pass for all the data rules, the TOC Pyrolysis data is considered suitable for general geochemistry usages, for example, calculating other data derivatives, but deemed unacceptable for **Source Rock Screening** and **Source Rock Characterization** `WorkflowUsage`.

example Technical Assurance results using the Source Rock Screening data rule-set.

<details>

<summary markdown="span"><code>TechnicalAssurances[]</code> fragment</summary>

```json
{
  "TechnicalAssurances": [
    {
      "TechnicalAssuranceTypeID": "namespace:reference-data--TechnicalAssuranceType:Suitable:",
      "Reviewers": [
        {
          "RoleTypeID": "namespace:reference-data--ContactRoleType:Geochemist:",
          "OrganisationID": "namespace:master-data--Organisation:SomeUniqueOrganisationID:",
          "Name": "Example Name"
        }
      ],
      "AcceptableUsage": [
        {
          "WorkflowUsage": "namespace:reference-data--WorkflowUsageType:GeneralGeochemistryAnalysis:",
          "WorkflowPersona": "namespace:reference-data--WorkflowPersonaType:Geochemist:",
          "QualityDataRuleSetID": "namespace:reference-data--QualityDataRuleSet:CGG.SourceRockScreening:"
        }
      ],
      "UnacceptableUsage": [
        {
          "WorkflowUsage": "namespace:reference-data--WorkflowUsageType:SourceRockScreening:",
          "WorkflowPersona": "namespace:reference-data--WorkflowPersonaType:Geochemist:",
          "QualityDataRuleSetID": "namespace:reference-data--QualityDataRuleSet:CGG.SourceRockScreening:"
        },
        {
          "WorkflowUsage": "namespace:reference-data--WorkflowUsageType:SourceRockCharacterisation:",
          "WorkflowPersona": "namespace:reference-data--WorkflowPersonaType:PetroleumSystemAnalyst:",
          "QualityDataRuleSetID": "namespace:reference-data--QualityDataRuleSet:CGG.SourceRockScreening:"
        }
      ],
      "EffectiveDate": "2020-02-13",
      "Comment": "This is free form text from reviewer, e.g. restrictions on use"
    }
  ]
}
```

</details>

