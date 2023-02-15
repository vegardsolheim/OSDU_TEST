<a name="TOC">Table of Contents</a>

[[_TOC_]]

# Index Extensions

## Well Example

<details>

<summary markdown="span">Well Index Extension</summary>

<OsduImportJSON>[Full Well IndexPropertyPathConfiguration](./Configurations/Well.IndexExtension.json#only.data.Configurations.Paths[])</OsduImportJSON>

```json
{
  "data": {
    "Configurations": {
      "Paths": [
        {
          "RelatedObjectsSpec": {
            "RelatedObjectID": "data.GeoContexts[].GeoPoliticalEntityID",
            "RelatedObjectKind": "osdu:wks:master-data--GeoPoliticalEntity:1.",
            "RelatedConditionMatches": [
              "{{data-partition-id}}:reference-data--GeoPoliticalEntityType:Country:"
            ],
            "RelatedConditionProperty": "data.GeoContexts[].GeoTypeID"
          },
          "ValueExtraction": {
            "ValuePath": "data.GeoPoliticalEntityName"
          }
        }
      ]
    }
  }
}
```

</details>

---

[Back to TOC](#TOC)
