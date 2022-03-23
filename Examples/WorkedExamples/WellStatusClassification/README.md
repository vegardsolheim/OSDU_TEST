<a name="TOC"></a>

[[_TOC_]]

# Well Status and Classification 

At the moment only [Well](../../../E-R/master-data/Well.1.1.0.md) has been changed to support the new way of classifying.

The records below have been stripped of all irrelevant properties for this exercise.

## Option 1 Flat



<details>

<summary markdown="span">Well:1.1.0 record with flat status properties (Option 1)</summary>

<OsduImportJSON>[Well:1.1.0 Option 1, flat, full record](master-data/Well.1.1.0-Option1.json#only.data)</OsduImportJSON>

```json
{
  "data": {
    "VersionCreationReason": "Demonstrate Option 1, flat well status and classification properties under data.",
    "FacilityTypeID": "namespace:reference-data--FacilityType:Well:",
    "OperatingEnvironmentID": "namespace:reference-data--OperatingEnvironment:Onshore:",
    "FacilityStates": [
      {
        "EffectiveDateTime": "2020-02-13T09:13:15.55Z",
        "TerminationDateTime": "2020-02-13T09:13:15.55Z",
        "FacilityStateTypeID": "namespace:reference-data--FacilityStateType:Closed:"
      }
    ],
    "BusinessIntentionID": "namespace:reference-data--WellBusinessIntention:Appraise:",
    "RoleID": "namespace:reference-data--WellRole:Inject.MultipleProducts:",
    "InterestTypeID": "namespace:reference-data--WellInterestType:Yes:",
    "HistoricalInterests": [
      {
        "InterestTypeID": "namespace:reference-data--WellInterestType:Yes:",
        "EffectiveDateTime": "2020-02-13T09:13:15.55Z",
        "TerminationDateTime": "2020-02-13T09:13:15.55Z"
      }
    ],
    "BusinessInterestFinancialOperatedFormerly": true,
    "BusinessInterestFinancialNonOperatedFormerly": true,
    "BusinessInterestObligatoryFormerly": true,
    "BusinessInterestTechnicalFormerly": true,
    "ConditionID": "namespace:reference-data--WellCondition:Active:",
    "OutcomeID": "namespace:reference-data--WellBusinessIntentionOutcome:Achieved:",
    "StatusSummaryID": "namespace:reference-data--WellStatusSummary:SomeUniqueWellStatusSummaryID:",
    "ExtensionProperties": {}
  }
}
```

</details>


## Option 2 Nested

<details>

<summary markdown="span">Well:1.1.0 record with nested status properties (Option 2)</summary>

<OsduImportJSON>[Well:1.1.0 Option 2, nested, full record](master-data/Well.1.1.0-Option2.json#only.data)</OsduImportJSON>

```json
{
  "data": {
    "VersionCreationReason": "Demonstrate Option 2, nested well status and classification properties under data.",
    "FacilityTypeID": "namespace:reference-data--FacilityType:Well:",
    "OperatingEnvironmentID": "namespace:reference-data--OperatingEnvironment:Onshore:",
    "FacilityStates": [
      {
        "EffectiveDateTime": "2020-02-13T09:13:15.55Z",
        "TerminationDateTime": "2020-02-13T09:13:15.55Z",
        "FacilityStateTypeID": "namespace:reference-data--FacilityStateType:Closed:"
      }
    ],
    "InterestTypeID": "namespace:reference-data--WellInterestType:Yes:",
    "StatusAndClassification": {
      "BusinessIntentionID": "namespace:reference-data--WellBusinessIntention:Appraise:",
      "RoleID": "namespace:reference-data--WellRole:Inject.MultipleProducts:",
      "InterestTypeID": "namespace:reference-data--WellInterestType:Yes:",
      "HistoricalInterests": [
        {
          "InterestTypeID": "namespace:reference-data--WellInterestType:Yes:",
          "EffectiveDateTime": "2020-02-13T09:13:15.55Z",
          "TerminationDateTime": "2020-02-13T09:13:15.55Z"
        }
      ],
      "BusinessInterestFinancialOperatedFormerly": true,
      "BusinessInterestFinancialNonOperatedFormerly": true,
      "BusinessInterestObligatoryFormerly": true,
      "BusinessInterestTechnicalFormerly": true,
      "ConditionID": "namespace:reference-data--WellCondition:Active:",
      "OutcomeID": "namespace:reference-data--WellBusinessIntentionOutcome:Achieved:",
      "StatusSummaryID": "namespace:reference-data--WellStatusSummary:SomeUniqueWellStatusSummaryID:"
    },
    "ExtensionProperties": {}
  }
}
```
</details>
