<a name="TOC">Table of Contents</a>

[[_TOC_]]

# Direct Hydrocarbon Indicator Chance of Validity (DHI COV) 

## 1. Initial Case

Some narrative?

In the expandable section below, please find one of the DHICOV specific parameters called out. This may be an ad-hoc
parameter recording, or, as in this case, a parameter also declared in the activity template.

<details>

<summary markdown="span">Relationship to ActivityTemplate,<br>Parameter Example, Initial Case, "Predicted Reservoir Age</summary>

<OsduImportJSON>[Full example record for DHI COV Initial case ActivityTemplate](master-data/DHICOV_InitialCase.json#only.data.ActivityTemplateID|Parameters[3])</OsduImportJSON>

```json
{
  "data": {
    "ActivityTemplateID": "namespace:master-data--ActivityTemplate:DHICOV_InitialCase_Template:",
    "Parameters": [
      {
        "Title": "Predicted Reservoir Age",
        "Index": 4,
        "Selection": "Required Project Activity Element for DHICOV",
        "DataObjectParameter": "namespace:reference-data-ChronoStratigraphy:GTS2020.Phanerozoic.Mesozoic.Cretaceous.LateCretaceous:",
        "ParameterKindID": "namespace:reference-data--ParameterKind:DataObject:"
      }
    ]
  }
}
```

</details>

The activity template parameter definition will look like:

<details>

<summary markdown="span">ActivityTemplate Parameter Example, Initial Case, "Predicted Reservoir Age"</summary>

<OsduImportJSON>[Full ActivityTemplate example record for DHI COV Initial case](master-data/DHICOV_InitialCase_template.json#only.data.Parameters[3])</OsduImportJSON>

```json
{
  "data": {
    "Parameters": [
      {
        "Title": "Predicted Reservoir Age",
        "AllowedParameterKind": "partition-id:reference-data--ParameterKind:DataObject:",
        "IsInput": true,
        "IsOutput": false,
        "DataObjectContentType": [
          "reference-data-ChronoStratigraphy"
        ],
        "MaxOccurs": 1,
        "MinOccurs": 1
      }
    ]
  }
}
```

</details>


## 2. TechnicalDecision

## 3. Business Decision

## 4. Business Outcome

---

[&rarr; Back to TOC](#TOC)