<a name="TOC">Table of Contents</a>

[[_TOC_]]

# Index Extensions

![](Illustrations/IndexPropertypathConfiguration.png)

## Well Example

The configuration adds three new queryable properties to the index for master-data--Well.1 (limited to major version 1):
1. SpudDate - in-record `ValueExtraction` with condition 
2. WellUWI - in-record `ValueExtraction` with condition
3. CountryNames - `ExtractAllMatches` via `RelatedObjectsSpec`

<details>

<summary markdown="span">Well Index Extension; add <code>SpudDate</code></summary>

<OsduImportJSON>[Full Well IndexPropertyPathConfiguration](./Configurations/Well.IndexExtension.json#only.data.Name|Configurations[0])</OsduImportJSON>

```json
{
  "data": {
    "Name": "Well-IndexPropertyPathConfiguration",
    "Configurations": [
      {
        "Name": "SpudDate",
        "Policy": "ExtractFirstMatch",
        "Paths": [
          {
            "ValueExtraction": {
              "RelatedConditionMatches": [
                "partition-id:reference-data--FacilityEventType:Spud:"
              ],
              "RelatedConditionProperty": "FacilityEvents[].FacilityEventTypeID",
              "ValuePath": "FacilityEvents[].FacilityEventTypeID"
            }
          }
        ],
        "UseCase": "As a user I want to discover and match or sort Wells by their spud date. I am aware that there are nuances, however, I am able to satisfied to query on a single FacilityEventType to look up value in the FacilityEvents array."
      }
    ]
  }
}
```

</details>

<details>

<summary markdown="span">Well Index Extension; add <code>WellUWI</code></summary>

<OsduImportJSON>[Full Well IndexPropertyPathConfiguration](./Configurations/Well.IndexExtension.json#only.data.Name|Configurations[1])</OsduImportJSON>

```json
{
  "data": {
    "Name": "Well-IndexPropertyPathConfiguration",
    "Configurations": [
      {
        "Name": "WellUWI",
        "Policy": "ExtractFirstMatch",
        "Paths": [
          {
            "ValueExtraction": {
              "RelatedConditionMatches": [
                "partition-id:reference-data--AliasNameType:UniqueIdentifier:",
                "partition-id:reference-data--AliasNameType:RegulatoryName:",
                "partition-id:reference-data--AliasNameType:PreferredName:",
                "partition-id:reference-data--AliasNameType:CommonName:",
                "partition-id:reference-data--AliasNameType:ShortName:"
              ],
              "RelatedConditionProperty": "NameAliases[].AliasNameTypeID",
              "ValuePath": "NameAliases[].AliasName"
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

<details>

<summary markdown="span">Well Index Extension; add <code>CountryNames</code></summary>

<OsduImportJSON>[Full Well IndexPropertyPathConfiguration](./Configurations/Well.IndexExtension.json#only.data.Name|Configurations[2])</OsduImportJSON>

```json
{
  "data": {
    "Name": "Well-IndexPropertyPathConfiguration",
    "Configurations": [
      {
        "Name": "CountryNames",
        "Policy": "ExtractAllMatches",
        "Paths": [
          {
            "RelatedObjectsSpec": {
              "RelationshipDirection": "ChildToParent",
              "RelatedObjectID": "GeoContexts[].GeoPoliticalEntityID",
              "RelatedObjectKind": "osdu:wks:master-data--GeoPoliticalEntity:1.",
              "RelatedConditionMatches": [
                "partition-id:reference-data--GeoPoliticalEntityType:Country:"
              ],
              "RelatedConditionProperty": "GeoContexts[].GeoTypeID"
            },
            "ValueExtraction": {
              "ValuePath": "GeoPoliticalEntityName"
            }
          }
        ],
        "UseCase": "As a user I want to find objects by a country name, with the understanding that an object may extend over country boundaries."
      }
    ]
  }
}
```

</details>


---

[Back to TOC](#TOC)

## Wellbore Example

The configuration adds three new queryable properties to the index for master-data--Wellbore.1 (limited to major version 1):
1. WellUWI - this time taken from the index extension of the parent Well
2. SpudDate - this can independent of the parent Well
3. WellLogCurveMnemonics - collect the curve mnemonics from **_all_** the children WellLogs 


<details>

<summary markdown="span">Well Index Extension; add <code>SpudDate</code></summary>

<OsduImportJSON>[Full Wellbore IndexPropertyPathConfiguration](./Configurations/Wellbore.IndexExtension.json#only.data.Name|Configurations[0])</OsduImportJSON>

```json
{
  "data": {
    "Name": "Wellbore-IndexPropertyPathConfiguration",
    "Configurations": [
      {
        "Name": "SpudDate",
        "Policy": "ExtractFirstMatch",
        "Paths": [
          {
            "ValueExtraction": {
              "RelatedConditionMatches": [
                "partition-id:reference-data--FacilityEventType:Spud:"
              ],
              "RelatedConditionProperty": "FacilityEvents[].FacilityEventTypeID",
              "ValuePath": "FacilityEvents[].FacilityEventTypeID"
            }
          }
        ],
        "UseCase": "As a user I want to discover and match or sort Wellbores by their spud date. I am aware that there are nuances, however, I am able to satisfied to query on a single FacilityEventType to look up value in the FacilityEvents array."
      }
    ]
  }
}
```

</details>

<details>

<summary markdown="span">Well Index Extension; add <code>WellUWI</code></summary>

<OsduImportJSON>[Full Wellbore IndexPropertyPathConfiguration](./Configurations/Wellbore.IndexExtension.json#only.data.Name|Configurations[1])</OsduImportJSON>

```json
{
  "data": {
    "Name": "Wellbore-IndexPropertyPathConfiguration",
    "Configurations": [
      {
        "Name": "WellUWI",
        "Policy": "ExtractFirstMatch",
        "Paths": [
          {
            "RelatedObjectsSpec": {
              "RelationshipDirection": "ChildToParent",
              "RelatedObjectID": "WellID",
              "RelatedObjectKind": "osdu:wks:master-data--Well:1."
            },
            "ValueExtraction": {
              "ValuePath": "WellUWI"
            }
          }
        ],
        "UseCase": "As a user I want to discover and match Wellbores by their parent's UWI. I am aware that this is not globally reliable, however, I have arrived at a reasonable UWI selection at the parent Well."
      }
    ]
  }
}
```

</details>

<details>

<summary markdown="span">Well Index Extension; add <code>WellLogCurveMnemonics</code></summary>

<OsduImportJSON>[Full Wellbore IndexPropertyPathConfiguration](./Configurations/Wellbore.IndexExtension.json#only.data.Name|Configurations[2])</OsduImportJSON>

```json
{
  "data": {
    "Name": "Wellbore-IndexPropertyPathConfiguration",
    "Configurations": [
      {
        "Name": "WellLogCurveMnemonics",
        "Policy": "ExtractAllMatches",
        "Paths": [
          {
            "RelatedObjectsSpec": {
              "RelationshipDirection": "ParentToChildren",
              "RelatedObjectID": "WellboreID",
              "RelatedObjectKind": "osdu:wks:work-product-component--WellLog:1."
            },
            "ValueExtraction": {
              "ValuePath": "Curves[].Mnemonic"
            }
          }
        ],
        "UseCase": "As a user I want to find Wellbores by well log mnemonics."
      }
    ]
  }
}
```

</details>

---

[Back to TOC](#TOC)

## WellLog Example

<details>

<summary markdown="span">WellLog Index Extension, <code>WellboreName</code></summary>

<OsduImportJSON>[Full WellLog IndexPropertyPathConfiguration](./Configurations/WellLog.IndexExtension.json#only.data.Configurations[0])</OsduImportJSON>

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
              "RelationshipDirection": "ChildToParent",
              "RelatedObjectKind": "osdu:wks:master-data--Wellbore:1.",
              "RelatedObjectID": "data.WellboreID"
            },
            "ValueExtraction": {
              "RelatedConditionMatches": [
                "partition-id:reference-data--AliasNameType:PreferredName:",
                "partition-id:reference-data--AliasNameType:CommonName:",
                "partition-id:reference-data--AliasNameType:RegulatoryName:",
                "partition-id:reference-data--AliasNameType:ShortName:"
              ],
              "RelatedConditionProperty": "NameAliases[].AliasNameTypeID",
              "ValuePath": "NameAliases[].AliasName"
            }
          },
          {
            "RelatedObjectsSpec": {
              "RelationshipDirection": "ChildToParent",
              "RelatedObjectKind": "osdu:wks:master-data--Wellbore:1.",
              "RelatedObjectID": "data.WellboreID"
            },
            "ValueExtraction": {
              "ValuePath": "data.VirtualProperties.DefaultName"
            }
          },
          {
            "RelatedObjectsSpec": {
              "RelationshipDirection": "ChildToParent",
              "RelatedObjectKind": "osdu:wks:master-data--Wellbore:1.",
              "RelatedObjectID": "data.WellboreID"
            },
            "ValueExtraction": {
              "ValuePath": "FacilityName"
            }
          }
        ],
        "UseCase": "As a user I want to discover WellLog instances by the wellbore's name value."
      }
    ]
  }
}
```

</details>

<details>

<summary markdown="span">WellLog Index Extension, <code>TechnicalAssuranceReviewerNames</code></summary>

<OsduImportJSON>[Full WellLog IndexPropertyPathConfiguration](./Configurations/WellLog.IndexExtension.json#only.data.Configurations[1])</OsduImportJSON>

```json
{
  "data": {
    "Configurations": [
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
      }
    ]
  }
}
```

</details>

<details>

<summary markdown="span">WellLog Index Extension, <code>TechnicalAssuranceReviewerOrganisationNames</code></summary>

<OsduImportJSON>[Full WellLog IndexPropertyPathConfiguration](./Configurations/WellLog.IndexExtension.json#only.data.Configurations[2])</OsduImportJSON>

```json
{
  "data": {
    "Configurations": [
      {
        "Name": "TechnicalAssuranceReviewerOrganisationNames",
        "Policy": "ExtractAllMatches",
        "Paths": [
          {
            "RelatedObjectsSpec": {
              "RelationshipDirection": "ChildToParent",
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
