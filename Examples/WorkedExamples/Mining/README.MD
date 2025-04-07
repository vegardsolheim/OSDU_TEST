**Table of Contents**

[[_TOC_]]

# Mining

## Drillhole Collar
This folder contains a WorkExample for a proposed, Mining domain, [Drillhole Collar schema](records/DrillholeCollar.1.0.0.json)

<details>

<summary markdown="span">DrillholeCollar - Data Schema Fragment</summary>

<OsduImportJSON>[Open the full record.](records/DrillholeCollar.1.0.0.json#only.data.TotalDepth|Azimuth|AzimuthReferenceType|Dip|DrillTypeIntervals|Remarks)</OsduImportJSON>

```json
{
  "data": {
    "TotalDepth": 300.0,
    "Azimuth": 45.0,
    "AzimuthReferenceType": "namespace:reference-data--AzimuthReferenceType:Grid:",
    "Dip": 57.01,
    "DrillTypeIntervals": [
      {
        "Sequence": 1.0,
        "DrillTypeID": "Reverse Circulation",
        "TopDepth": 0,
        "BaseDepth": 150.0,
        "StartDateTime": "2020-02-13T09:13:15.55Z",
        "EndDateTime": "2020-02-13T09:13:15.55Z",
        "RigID": "namespace:master-data--Rig:BigRedsRCDrilling:",
        "Remarks": [
          {
            "RemarkSequenceNumber": 1,
            "Remark": "Minor water flows at 80m",
            "RemarkSource": "Rig site geo",
            "RemarkDate": "2020-02-13"
          }
        ]
      },
      {
        "Sequence": 2.0,
        "DrillTypeID": "Diamond",
        "TopDepth": 150,
        "BaseDepth": 300.0,
        "StartDateTime": "2020-02-13T09:13:15.55Z",
        "EndDateTime": "2020-02-13T09:13:15.55Z",
        "RigID": "namespace:master-data--Rig:BigBensDiamondDrilling:",
        "Remarks": [
          {
            "RemarkSequenceNumber": 1,
            "Remark": "Switched to diamond drilling at 150m due to change in lithology",
            "RemarkSource": "Rig site geo",
            "RemarkDate": "2020-02-13"
          },
          {
            "RemarkSequenceNumber": 2,
            "Remark": "Fault zone encountered at 202m",
            "RemarkSource": "Rig site geo",
            "RemarkDate": "2020-02-13"
          }
        ]
      }
    ],
    "Remarks": [
      {
        "RemarkSequenceNumber": 1,
        "Remark": "very successful drill hole overall. On plan",
        "RemarkSource": "Rig site geo",
        "RemarkDate": "2020-02-13"
      }
    ]
  }
}
```
</details>

The spatial location, including X, Y & Z values are captured in the included AbstractSpatialLocation fragment

<details>

<summary markdown="span">DrillholeCollar - SpatialLocation</summary>

<OsduImportJSON>[Open the full record.](records/DrillholeCollar.1.0.0.json#only.data.AsIngestedCoordinates.features.geometry.type|AsIngestedCoordinates.features.geometry.coordinates|AsIngestedCoordinates.features.bbox|coordinates)</OsduImportJSON>

```json
{
  "data": {
    "AsIngestedCoordinates": {
      "features": {
        "geometry": {
          "type": {
            "features": {
              "geometry": {
                "coordinates": {
                  "features": {
                    "bbox": {},
                    "coordinates": {}
                  }
                },
                "AsIngestedCoordinates": {
                  "features": {
                    "bbox": {},
                    "coordinates": {}
                  }
                }
              }
            }
          },
          "AsIngestedCoordinates": {
            "features": {
              "geometry": {
                "coordinates": {
                  "features": {
                    "bbox": {},
                    "coordinates": {}
                  }
                },
                "AsIngestedCoordinates": {
                  "features": {
                    "bbox": {},
                    "coordinates": {}
                  }
                }
              }
            }
          }
        }
      }
    }
  }
}
```
</details>