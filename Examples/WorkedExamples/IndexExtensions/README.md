<a name="TOC">Table of Contents</a>

[[_TOC_]]

# Index Extensions

## Well Example

<details>

<summary markdown="span">Well Index Extension</summary>

<OsduImportJSON>[Full Well IndexPropertyPathConfiguration](./Configurations/Well.IndexExtension.json#only.data.Configurations[])</OsduImportJSON>

```json
{
  "data": {
    "Configurations": [
      {
        "Name": "CountryNames",
        "Policy": "ExtractAllMatches",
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
        ],
        "UseCase": "As a user I want to find objects by a country name, with the understanding that an object may extend over country boundaries."
      },
      {
        "Name": "WellUWI",
        "Policy": "ExtractFirstMatch",
        "Paths": [
          {
            "ValueExtraction": {
              "RelatedConditionMatches": [
                "{{data-partition-id}}:reference-data--AliasNameType:UniqueIdentifier:",
                "{{data-partition-id}}:reference-data--AliasNameType:RegulatoryName:",
                "{{data-partition-id}}:reference-data--AliasNameType:PreferredName:",
                "{{data-partition-id}}:reference-data--AliasNameType:CommonName:",
                "{{data-partition-id}}:reference-data--AliasNameType:ShortName:"
              ],
              "RelatedConditionProperty": "data.NameAliases[].AliasNameTypeID",
              "ValuePath": "data.NameAliases[].AliasName"
            }
          }
        ],
        "UseCase": "As a user I want to discover and match Wells by their UWI. I am aware that this is not globally reliable, however, I am able to specify a prioritized AliasNameType list to look up value in the NameAliases array."
      }
    ]
  }
}
```

</details>

---

[Back to TOC](#TOC)

# WellLog Example

<details>

<summary markdown="span">WellLog Index Extension</summary>

<OsduImportJSON>[Full WellLog IndexPropertyPathConfiguration](./Configurations/WellLog.IndexExtension.json#only.data.Configurations[])</OsduImportJSON>

```json
{
  "data": {
    "Configurations": [
      {
        "Name": "WellboreName",
        "Policy": "ExtractFirstMatch",
        "Paths": [
          {
            "RelatedObjectsSpec": {
              "RelatedObjectKind": "osdu:wks:master-data--Wellbore:1.",
              "RelatedObjectID": "data.WellboreID"
            },
            "ValueExtraction": {
              "ValuePath": "data.VirtualProperties.DefaultName"
            }
          },
          {
            "RelatedObjectsSpec": {
              "RelatedObjectKind": "osdu:wks:master-data--Wellbore:1.",
              "RelatedObjectID": "data.WellboreID"
            },
            "ValueExtraction": {
              "ValuePath": "data.FacilityName"
            }
          }
        ],
        "UseCase": "As a user I want to discover WellLog instances by the wellbore's name value."
      },
      {
        "Name": "SpatialLocation",
        "Policy": "ExtractFirstMatch",
        "Paths": [
          {
            "RelatedObjectsSpec": {
              "RelatedObjectKind": "osdu:wks:master-data--Wellbore:1.",
              "RelatedObjectID": "data.WellboreID"
            },
            "ValueExtraction": {
              "ValuePath": "data.VirtualProperties.DefaultLocation"
            }
          },
          {
            "RelatedObjectsSpec": {
              "RelatedObjectKind": "osdu:wks:master-data--Wellbore:1.",
              "RelatedObjectID": "data.WellboreID"
            },
            "ValueExtraction": {
              "ValuePath": "data.ProjectedBottomHoleLocation"
            }
          },
          {
            "RelatedObjectsSpec": {
              "RelatedObjectKind": "osdu:wks:master-data--Wellbore:1.",
              "RelatedObjectID": "data.WellboreID"
            },
            "ValueExtraction": {
              "ValuePath": "data.GeographicBottomHoleLocation"
            }
          },
          {
            "RelatedObjectsSpec": {
              "RelatedObjectKind": "osdu:wks:master-data--Wellbore:1.",
              "RelatedObjectID": "data.WellboreID"
            },
            "ValueExtraction": {
              "ValuePath": "data.SpatialLocation"
            }
          }
        ],
        "UseCase": "As a user I want to discover WellLog instances by spatial location."
      },
      {
        "Name": "TechnicalAssuranceReviewerNames",
        "Policy": "ExtractAllMatches",
        "Paths": [
          {
            "ValueExtraction": {
              "ValuePath": "data.TechnicalAssurances[].Reviewers[].Name"
            }
          }
        ],
        "UseCase": "As a user I want to discover WellLog instances by the Technical Assurance reviewer name."
      },
      {
        "Name": "TechnicalAssuranceReviewerOrganisationNames",
        "Policy": "ExtractAllMatches",
        "Paths": [
          {
            "RelatedObjectsSpec": {
              "RelatedObjectKind": "osdu:wks:master-data--Organisation:1.",
              "RelatedObjectID": "data.TechnicalAssurances[].Reviewers[].OrganisationID"
            },
            "ValueExtraction": {
              "ValuePath": "data.OrganisationName"
            }
          }
        ],
        "UseCase": "As a user I want to discover WellLog instances by the Technical Assurance Organisation name."
      }
    ]
  }
}
```

</details>

---

[Back to TOC](#TOC)
