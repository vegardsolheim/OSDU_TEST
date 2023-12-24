<a name="TOC"></a>

[[_TOC_]]

# Geo Labels

We need a narrative here.

## Example GeologLabels Heavy Oil

<details>
<summary markdown="span">GeoLabelSet Label "Area"</summary>

<OsduImportJSON>[Open the full example record.](records/GeoLabelSet.SAND-1.json#only.data.LabelAndValues[0])</OsduImportJSON>

```json
{
  "data": {
    "LabelAndValues": [
      {
        "GeoLabelTypeID": "{{NAMESPACE}}:reference-data--GeoLabelType:Area:",
        "ValueAsNumber": 60.97
      }
    ]
  }
}
```
</details>

<details>
<summary markdown="span">GeoLabelSet, Label "Area", Unit specification km2</summary>

<OsduImportJSON>[Open the full example record.](records/GeoLabelSet.SAND-1.json#only.meta[0])</OsduImportJSON>

```json
{
  "meta": [
    {
      "kind": "Unit",
      "name": "km2",
      "persistableReference": "{\"abcd\":{\"a\":0.0,\"b\":1000000.0,\"c\":1.0,\"d\":0.0},\"symbol\":\"km2\",\"baseMeasurement\":{\"ancestry\":\"L2\",\"type\":\"UM\"},\"type\":\"UAD\"}",
      "unitOfMeasureID": "osdu:reference-data--UnitOfMeasure:km2:",
      "propertyNames": [
        "LabelAndValues[0].ValueAsNumber"
      ]
    }
  ]
}
```
</details>