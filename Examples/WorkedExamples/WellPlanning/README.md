[[_TOC_]]

# Well Planning Worked Examples

The worked example included with this donation is a scenario where we have a single borehole being drilled in 3 sections
to 3290m in a total of 4 BHA runs.

![AFEDaysVsDepth.png](Illustrations/AFEDaysVsDepth.png)

Once the planning of the project is completed in the drill planning system the output as a DDP (Digital Drilling Plan).

Once transferred to OSDU it is stored as a series of objects as described below.

## Depths in the Well Planning DDMS

All depths in OSDU need to be expressed relative to a Zero Depth Point (ZDP). All depths stored in the Well Planning
DDMS are recorded with respect to the Vertical Reference associated with the WellPlanningWellbore with the type of "
Planned ZDP". For example there are 2 depths in a HoleSection (MeasuredDepthTop and MeasuredDepthBase). To identify the
ZDP value associated with these depths you need to navigate to the side-car WellPlanningWellbore via Wellbore to find
the VerticalMeasurement.

![Navigation to Depth Reference](Illustrations/NavigationToDepthReference.png)

## WellActivityProgram

The main class to hold the information on the DDP is WellActivityProgram. This object holds a link to the Rig that is
planned to perform the activities as well as any risks that you might encounter at the wellbore level. It also holds
details on the multiple phases in this WellActivityProgram. At the Phase level there are links to the planned activities
to accomplish the objective of this phase. In addition, you also have links to the objects that hold the information on
the planned BHA Runs, Planned Lithology you intend to drill through, any Cementjobs planned, the fluid plan for the
program, any evaluation tests planned and any WellBarrierEvaluation tests that are planned as part of this
ActivityProgram. In the worked example below, you can see this WellActivityProgram has all the activities consolidated
into 1 phase which has 4 BHARuns planned.

<details>

<summary markdown="span">WellActivityProgram Example Record</summary>

<OsduImportJSON>[WellActivityProgram Example Record](./master-data/WellActivityProgram.json)</OsduImportJSON>

```json
{
  "id": "namespace:master-data--WellActivityProgram:d928d59e-c58a-452e-9c2b-e1743ff7a517",
  "kind": "osdu:wks:master-data--WellActivityProgram:1.0.0",
  "version": 1646080456132,
  "legal": {
    "legaltags": [
      "Example legaltags"
    ],
    "otherRelevantDataCountries": [
      "US"
    ]
  },
  "acl": {
    "viewers": [
      "someone@company.com"
    ],
    "owners": [
      "someone@company.com"
    ]
  },
  "data": {
    "ExistenceKind": "namespace:reference-data--ExistenceKind:planned:",
    "RigID": "namespace:master-data--Rig:3eb7eadb-439e-f0ed-918f-b8fbf091c75e:1646080400945",
    "Phases": [
      {
        "TypeID": "namespace:reference-data--WellActivityPhaseType:Primary:",
        "WellActivityPlanID": "namespace:master-data--ActivityPlan:1ab94d56-12c1-4406-bdd4-911be2ce21ac:1646080455072",
        "WellboreID": "namespace:master-data--Wellbore:bfa6c73d-4b12-4980-be91-80ce7cdb3291:1646080398012",
        "RiskIDs": [
          "namespace:master-data--Risk:db7697ae-27e2-414d-a487-b79863c81d2f:1646080420775",
          "namespace:master-data--Risk:dfe532ed-11eb-4771-a96d-62263bd81106:1646080451725",
          "namespace:master-data--Risk:537ec368-cef4-454b-a735-29ea839b0a75:1646080452191",
          "namespace:master-data--Risk:c2c6b607-53ad-4412-b588-5eff7f3a5c54:1646080452597",
          "namespace:master-data--Risk:96058261-d41a-4d6d-bae0-3cfddb7e6c13:1646080452928",
          "namespace:master-data--Risk:c7ae46a0-4e30-46ce-acba-ecb22110859c:1646080453554",
          "namespace:master-data--Risk:dae638f8-b3c0-4c0c-a21d-edad4fb1f165:1646080453863",
          "namespace:master-data--Risk:6388af58-0b70-4acf-9b36-d51b25c3dcf9:1646080454192",
          "namespace:master-data--Risk:c3ec9d97-248d-415c-a8bd-3ee8653746ad:1646080454511"
        ],
        "BHARunIDs": [
          "namespace:master-data--BHARun:8edbb259-e01e-4c25-afe9-b99ed1d2d376:1646080404015",
          "namespace:master-data--BHARun:efb3865e-da7b-4c75-ba62-edd7b95c81ed:1646080407025",
          "namespace:master-data--BHARun:4ca984f6-dd40-473d-bd78-42494c8f948e:1646080411604",
          "namespace:master-data--BHARun:74c7e8ac-e8ab-4a0f-ba24-39ac0f59596c:1646080412781"
        ],
        "WellboreArchitectureID": "namespace:master-data--WellboreArchitecture:wa_bfa6c73d-4b12-4980-be91-80ce7cdb3291:1646080413992"
      }
    ],
    "TypeID": "namespace:reference-data--WellActivityProgramType:Primary:"
  }
}
```
</details>

## ActivityPlan

This class contains details on all the activities that are planned to accomplish the objective along with the order in
which they are planned to be accomplished. In the worked example below, the ActivityPlan lists all the activities in
this phase and the order in which they should be performed.

<details>

<summary markdown="span">ActivityPlan Example Record</summary>

<OsduImportJSON>[ActivityPlan Example Record](./master-data/ActivityPlan.json)</OsduImportJSON>

```json
{
  "id": "osdu:master-data--ActivityPlan:1ab94d56-12c1-4406-bdd4-911be2ce21ac",
  "kind": "osdu:wks:master-data--ActivityPlan:1.0.0",
  "version": 1635454835338,
  "legal": {
    "legaltags": [
      "slb-osdu-dev-sis-internal-hq-public-usa-dataset-1"
    ],
    "otherRelevantDataCountries": [
      "US"
    ]
  },
  "acl": {
    "viewers": [
      "data.default.viewers@slb-osdu-dev-sis-internal-hq.enterprisedata.cloud.slb-ds.com"
    ],
    "owners": [
      "data.default.viewers@slb-osdu-dev-sis-internal-hq.enterprisedata.cloud.slb-ds.com"
    ]
  },
  "data": {
    "ExistenceKind": "namespace:reference-data--ExistenceKind:planned:",
    "WellboreID": "namespace:master-data--Wellbore:bfa6c73d-4b12-4980-be91-80ce7cdb3291:1635454816654",
    "WellPlanningActivities": [
      {
        "Name": "Construct well",
        "DepthRange": {
          "HoleDepthStart": 0.0,
          "HoleDepthEnd": 0.0,
          "ActivityDepthStart": 0.0,
          "ActivityDepthEnd": 0.0
        },
        "ActivityCodeID": "namespace:reference-data--ActivityCode:Construct%20well:",
        "ActivityLevel": "namespace:reference-data--ActivityLevel:L2:",
        "ProductiveTimeDuration": 1578316.331342093,
        "NonProductiveTimeDuration": 78915.81656710464,
        "ActivityID": "aa494960-54c2-4f8d-8584-898f7d437cbc"
      },
      {
        "Name": "Interwell rig move",
        "DepthRange": {
          "HoleDepthStart": 0.0,
          "HoleDepthEnd": 0.0,
          "ActivityDepthStart": 0.0,
          "ActivityDepthEnd": 0.0
        },
        "ParentID": "aa494960-54c2-4f8d-8584-898f7d437cbc",
        "ActivityCodeID": "namespace:reference-data--ActivityCode:Interwell%20rig%20move:",
        "ActivityLevel": "namespace:reference-data--ActivityLevel:L3:",
        "ProductiveTimeDuration": 28800.0,
        "NonProductiveTimeDuration": 1440.0,
        "ActivityID": "53b0201a-1f5d-4f29-b068-e00b385e643e"
      },
      {
        "Name": "Rig move to new location",
        "DepthRange": {
          "HoleDepthStart": 0.0,
          "HoleDepthEnd": 0.0,
          "ActivityDepthStart": 0.0,
          "ActivityDepthEnd": 0.0
        },
        "ParentID": "53b0201a-1f5d-4f29-b068-e00b385e643e",
        "ActivityCodeID": "namespace:reference-data--ActivityCode:Rig%20move%20to%20new%20location:",
        "ActivityLevel": "namespace:reference-data--ActivityLevel:L4:",
        "ProductiveTimeDuration": 28800.0,
        "NonProductiveTimeDuration": 1440.0,
        "ActivityID": "80e0f275-abaa-461e-996e-6b079cb82157"
      },
      {
        "Name": "Move rig to new location",
        "DepthRange": {
          "HoleDepthStart": 0.0,
          "HoleDepthEnd": 0.0,
          "ActivityDepthStart": 0.0,
          "ActivityDepthEnd": 0.0
        },
        "ParentID": "80e0f275-abaa-461e-996e-6b079cb82157",
        "ActivityCodeID": "namespace:reference-data--ActivityCode:Move%20rig%20to%20new%20location:",
        "ActivityLevel": "namespace:reference-data--ActivityLevel:L5:",
        "ProductiveTimeDuration": 28800.0,
        "NonProductiveTimeDuration": 1440.0,
        "ActivityID": "285e1fc3-56e9-472c-bbfc-2a80851d6944"
      },
      {
        "Name": "Transport rig to new location",
        "DepthRange": {
          "HoleDepthStart": 9.144,
          "HoleDepthEnd": 9.144,
          "ActivityDepthStart": 0.0,
          "ActivityDepthEnd": 0.0
        },
        "ParentID": "285e1fc3-56e9-472c-bbfc-2a80851d6944",
        "ProductiveTimeDuration": 28800.0,
        "NonProductiveTimeDuration": 1440.0,
        "ActivityID": "74b523ea-5f0a-4192-936b-65b11b64662e"
      },
      {
        "Name": "Construct section | 17.5 in",
        "DepthRange": {
          "HoleDepthStart": 0.0,
          "HoleDepthEnd": 0.0,
          "ActivityDepthStart": 9.144,
          "ActivityDepthEnd": 274.32
        },
        "ParentID": "aa494960-54c2-4f8d-8584-898f7d437cbc",
        "ActivityCodeID": "namespace:reference-data--ActivityCode:Construct%20section:",
        "PredecessorsID": "53b0201a-1f5d-4f29-b068-e00b385e643e",
        "ActivityLevel": "namespace:reference-data--ActivityLevel:L3:",
        "ProductiveTimeDuration": 115590.27358263466,
        "NonProductiveTimeDuration": 5779.5136791317345,
        "ActivityID": "e930edeb-9cb7-4b0b-9d23-8a0e1d35de8b"
      },
      {
        "Name": "Drill section | 30–900 ft",
        "DepthRange": {
          "HoleDepthStart": 0.0,
          "HoleDepthEnd": 0.0,
          "ActivityDepthStart": 9.144,
          "ActivityDepthEnd": 274.32
        },
        "ParentID": "e930edeb-9cb7-4b0b-9d23-8a0e1d35de8b",
        "ActivityCodeID": "namespace:reference-data--ActivityCode:Drill%20section:",
        "ActivityLevel": "namespace:reference-data--ActivityLevel:L4:",
        "ProductiveTimeDuration": 64180.658629363636,
        "NonProductiveTimeDuration": 3209.0329314681826,
        "ActivityID": "8377e344-ab4f-411a-b736-e865005132ff"
      },
      {
        "Name": "Drilling run | 30–900 ft",
        "DepthRange": {
          "HoleDepthStart": 9.144,
          "HoleDepthEnd": 274.32,
          "ActivityDepthStart": 9.144,
          "ActivityDepthEnd": 274.32
        },
        "ParentID": "8377e344-ab4f-411a-b736-e865005132ff",
        "ActivityCodeID": "namespace:reference-data--ActivityCode:Drilling%20run:",
        "ActivityLevel": "namespace:reference-data--ActivityLevel:L5:",
        "ProductiveTimeDuration": 64180.658629363636,
        "NonProductiveTimeDuration": 3209.0329314681826,
        "ActivityID": "8edbb259-e01e-4c25-afe9-b99ed1d2d376"
      },
      {
        "Name": "Make up BHA | 0–30 ft",
        "DepthRange": {
          "HoleDepthStart": 9.144,
          "HoleDepthEnd": 9.144,
          "ActivityDepthStart": 0.0,
          "ActivityDepthEnd": 9.144
        },
        "ParentID": "8edbb259-e01e-4c25-afe9-b99ed1d2d376",
        "ProductiveTimeDuration": 3600.0,
        "NonProductiveTimeDuration": 180.0,
        "ActivityID": "429ff43b-0156-4fc4-863a-b09c62149e69"
      },
      {
        "Name": "Drill to depth | 17.5 in | 30–900 ft",
        "DepthRange": {
          "HoleDepthStart": 9.144,
          "HoleDepthEnd": 274.32,
          "ActivityDepthStart": 9.144,
          "ActivityDepthEnd": 274.32
        },
        "ParentID": "8edbb259-e01e-4c25-afe9-b99ed1d2d376",
        "ProductiveTimeDuration": 52070.92363636364,
        "NonProductiveTimeDuration": 2603.546181818182,
        "ActivityID": "3ca64b4e-6d10-41b1-85d3-2c3d32a8be95"
      },
      {
        "Name": "Circulate to condition hole",
        "DepthRange": {
          "HoleDepthStart": 274.32,
          "HoleDepthEnd": 274.32,
          "ActivityDepthStart": 274.32,
          "ActivityDepthEnd": 274.32
        },
        "ParentID": "8edbb259-e01e-4c25-afe9-b99ed1d2d376",
        "ProductiveTimeDuration": 3600.0,
        "NonProductiveTimeDuration": 180.0,
        "ActivityID": "a77b187b-7a64-47d3-b6d0-a59320f167d0"
      },
      {
        "Name": "Trip out to depth | 900–463.42 ft",
        "DepthRange": {
          "HoleDepthStart": 274.32,
          "HoleDepthEnd": 274.32,
          "ActivityDepthStart": 274.32,
          "ActivityDepthEnd": 141.2509247112
        },
        "ParentID": "8edbb259-e01e-4c25-afe9-b99ed1d2d376",
        "ProductiveTimeDuration": 1309.7349930000003,
        "NonProductiveTimeDuration": 65.48674965000002,
        "ActivityID": "80057aa9-5800-4a86-9c04-02212c524eb1"
      },
      {
        "Name": "Lay down BHA | 463.42–0 ft",
        "DepthRange": {
          "HoleDepthStart": 274.32,
          "HoleDepthEnd": 274.32,
          "ActivityDepthStart": 141.2509247112,
          "ActivityDepthEnd": 0.0
        },
        "ParentID": "8edbb259-e01e-4c25-afe9-b99ed1d2d376",
        "ProductiveTimeDuration": 3600.0,
        "NonProductiveTimeDuration": 180.0,
        "ActivityID": "a8b27270-a289-46c8-a2d4-52f740f53155"
      },
      {
        "Name": "Case section",
        "DepthRange": {
          "HoleDepthStart": 0.0,
          "HoleDepthEnd": 0.0,
          "ActivityDepthStart": 9.144,
          "ActivityDepthEnd": 274.32
        },
        "ParentID": "e930edeb-9cb7-4b0b-9d23-8a0e1d35de8b",
        "ActivityCodeID": "namespace:reference-data--ActivityCode:Case%20section:",
        "PredecessorsID": "8377e344-ab4f-411a-b736-e865005132ff",
        "ActivityLevel": "namespace:reference-data--ActivityLevel:L4:",
        "ProductiveTimeDuration": 51409.614953271026,
        "NonProductiveTimeDuration": 2570.480747663552,
        "ActivityID": "4bc9ed35-51fc-4bac-9c4c-c7f712f9a4d2"
      },
      {
        "Name": "Run casing",
        "DepthRange": {
          "HoleDepthStart": 9.144,
          "HoleDepthEnd": 274.32,
          "ActivityDepthStart": 9.144,
          "ActivityDepthEnd": 274.32
        },
        "ParentID": "4bc9ed35-51fc-4bac-9c4c-c7f712f9a4d2",
        "ActivityCodeID": "namespace:reference-data--ActivityCode:Run%20casing:",
        "ActivityLevel": "namespace:reference-data--ActivityLevel:L5:",
        "ProductiveTimeDuration": 51409.614953271026,
        "NonProductiveTimeDuration": 2570.480747663552,
        "ActivityID": "979a9855-f6be-428f-8d5c-e5a8ad9962fd"
      },
      {
        "Name": "Rig up to run casing",
        "DepthRange": {
          "HoleDepthStart": 274.32,
          "HoleDepthEnd": 274.32,
          "ActivityDepthStart": 0.0,
          "ActivityDepthEnd": 0.0
        },
        "ParentID": "979a9855-f6be-428f-8d5c-e5a8ad9962fd",
        "ProductiveTimeDuration": 3600.0,
        "NonProductiveTimeDuration": 180.0,
        "ActivityID": "c9bbf4c1-15b4-4319-a1ce-b9a808d93d35"
      },
      {
        "Name": "Run in casing to depth | 13.625 in | 0–900 ft",
        "DepthRange": {
          "HoleDepthStart": 274.32,
          "HoleDepthEnd": 274.32,
          "ActivityDepthStart": 0.0,
          "ActivityDepthEnd": 274.32
        },
        "ParentID": "979a9855-f6be-428f-8d5c-e5a8ad9962fd",
        "ProductiveTimeDuration": 40609.614953271026,
        "NonProductiveTimeDuration": 2030.4807476635515,
        "ActivityID": "390061b3-1902-4686-9208-d67c0304e3fb"
      },
      {
        "Name": "Circulate to condition hole",
        "DepthRange": {
          "HoleDepthStart": 274.32,
          "HoleDepthEnd": 274.32,
          "ActivityDepthStart": 274.32,
          "ActivityDepthEnd": 274.32
        },
        "ParentID": "979a9855-f6be-428f-8d5c-e5a8ad9962fd",
        "ProductiveTimeDuration": 3600.0,
        "NonProductiveTimeDuration": 180.0,
        "ActivityID": "f684e6f3-84a5-4e3c-9548-43c550146dd1"
      },
      {
        "Name": "Rig down after casing run",
        "DepthRange": {
          "HoleDepthStart": 274.32,
          "HoleDepthEnd": 274.32,
          "ActivityDepthStart": 274.32,
          "ActivityDepthEnd": 274.32
        },
        "ParentID": "979a9855-f6be-428f-8d5c-e5a8ad9962fd",
        "ProductiveTimeDuration": 3600.0,
        "NonProductiveTimeDuration": 180.0,
        "ActivityID": "bfe6944b-9a36-48d7-846c-6cde2714381a"
      },
      {
        "Name": "Construct section | 12.25 in",
        "DepthRange": {
          "HoleDepthStart": 0.0,
          "HoleDepthEnd": 0.0,
          "ActivityDepthStart": 274.32,
          "ActivityDepthEnd": 1066.8
        },
        "ParentID": "aa494960-54c2-4f8d-8584-898f7d437cbc",
        "ActivityCodeID": "namespace:reference-data--ActivityCode:Construct%20section:",
        "PredecessorsID": "e930edeb-9cb7-4b0b-9d23-8a0e1d35de8b",
        "ActivityLevel": "namespace:reference-data--ActivityLevel:L3:",
        "ProductiveTimeDuration": 335619.1719899368,
        "NonProductiveTimeDuration": 16780.958599496837,
        "ActivityID": "9b83be09-b5c2-4a49-80e3-87e07453f613"
      },
      {
        "Name": "Drill section | 900–3500 ft",
        "DepthRange": {
          "HoleDepthStart": 0.0,
          "HoleDepthEnd": 0.0,
          "ActivityDepthStart": 274.32,
          "ActivityDepthEnd": 1066.8
        },
        "ParentID": "9b83be09-b5c2-4a49-80e3-87e07453f613",
        "ActivityCodeID": "namespace:reference-data--ActivityCode:Drill%20section:",
        "ActivityLevel": "namespace:reference-data--ActivityLevel:L4:",
        "ProductiveTimeDuration": 282892.5344353516,
        "NonProductiveTimeDuration": 14144.626721767578,
        "ActivityID": "9d85ac3d-c3c9-40cf-a6fc-6fa106aa3784"
      },
      {
        "Name": "Drilling run | 900–3500 ft",
        "DepthRange": {
          "HoleDepthStart": 274.32,
          "HoleDepthEnd": 1066.8,
          "ActivityDepthStart": 274.32,
          "ActivityDepthEnd": 1066.8
        },
        "ParentID": "9d85ac3d-c3c9-40cf-a6fc-6fa106aa3784",
        "ActivityCodeID": "namespace:reference-data--ActivityCode:Drilling%20run:",
        "ActivityLevel": "namespace:reference-data--ActivityLevel:L5:",
        "ProductiveTimeDuration": 282892.5344353516,
        "NonProductiveTimeDuration": 14144.626721767578,
        "ActivityID": "efb3865e-da7b-4c75-ba62-edd7b95c81ed"
      },
      {
        "Name": "Make up BHA | 0–900 ft",
        "DepthRange": {
          "HoleDepthStart": 274.32,
          "HoleDepthEnd": 274.32,
          "ActivityDepthStart": 0.0,
          "ActivityDepthEnd": 274.32
        },
        "ParentID": "efb3865e-da7b-4c75-ba62-edd7b95c81ed",
        "ProductiveTimeDuration": 3600.0,
        "NonProductiveTimeDuration": 180.0,
        "ActivityID": "4d24df33-8da2-4af1-a0e0-add24b4d5486"
      },
      {
        "Name": "Drill to depth | 12.25 in | 900–3500 ft",
        "DepthRange": {
          "HoleDepthStart": 274.32,
          "HoleDepthEnd": 1066.8,
          "ActivityDepthStart": 274.32,
          "ActivityDepthEnd": 1066.8
        },
        "ParentID": "efb3865e-da7b-4c75-ba62-edd7b95c81ed",
        "ProductiveTimeDuration": 264455.9894353516,
        "NonProductiveTimeDuration": 13222.799471767581,
        "ActivityID": "d1b9ce3e-f131-4ea9-9968-49fbf51fbaa8"
      },
      {
        "Name": "Circulate to condition hole",
        "DepthRange": {
          "HoleDepthStart": 1066.8,
          "HoleDepthEnd": 1066.8,
          "ActivityDepthStart": 1066.8,
          "ActivityDepthEnd": 1066.8
        },
        "ParentID": "efb3865e-da7b-4c75-ba62-edd7b95c81ed",
        "ProductiveTimeDuration": 3600.0,
        "NonProductiveTimeDuration": 180.0,
        "ActivityID": "28a68147-c5b9-480d-8bd2-e24fc7bfb6a1"
      },
      {
        "Name": "Trip out to depth | 3500–954.49 ft",
        "DepthRange": {
          "HoleDepthStart": 1066.8,
          "HoleDepthEnd": 1066.8,
          "ActivityDepthStart": 1066.8,
          "ActivityDepthEnd": 290.927028
        },
        "ParentID": "efb3865e-da7b-4c75-ba62-edd7b95c81ed",
        "ProductiveTimeDuration": 7636.545000000001,
        "NonProductiveTimeDuration": 381.8272500000001,
        "ActivityID": "b67299e2-ccb5-409f-a93b-f4c98fead111"
      },
      {
        "Name": "Lay down BHA | 954.49–0 ft",
        "DepthRange": {
          "HoleDepthStart": 1066.8,
          "HoleDepthEnd": 1066.8,
          "ActivityDepthStart": 290.927028,
          "ActivityDepthEnd": 0.0
        },
        "ParentID": "efb3865e-da7b-4c75-ba62-edd7b95c81ed",
        "ProductiveTimeDuration": 3600.0,
        "NonProductiveTimeDuration": 180.0,
        "ActivityID": "dfe7ebc4-c484-40ec-8e4e-577a96b863d7"
      },
      {
        "Name": "Case section",
        "DepthRange": {
          "HoleDepthStart": 0.0,
          "HoleDepthEnd": 0.0,
          "ActivityDepthStart": 274.32,
          "ActivityDepthEnd": 1066.8
        },
        "ParentID": "9b83be09-b5c2-4a49-80e3-87e07453f613",
        "ActivityCodeID": "namespace:reference-data--ActivityCode:Case%20section:",
        "PredecessorsID": "9d85ac3d-c3c9-40cf-a6fc-6fa106aa3784",
        "ActivityLevel": "namespace:reference-data--ActivityLevel:L4:",
        "ProductiveTimeDuration": 52726.637554585155,
        "NonProductiveTimeDuration": 2636.3318777292584,
        "ActivityID": "3571ad42-ff5a-402c-b542-bb541f9eee77"
      },
      {
        "Name": "Run casing",
        "DepthRange": {
          "HoleDepthStart": 274.32,
          "HoleDepthEnd": 1066.8,
          "ActivityDepthStart": 274.32,
          "ActivityDepthEnd": 1066.8
        },
        "ParentID": "3571ad42-ff5a-402c-b542-bb541f9eee77",
        "ActivityCodeID": "namespace:reference-data--ActivityCode:Run%20casing:",
        "ActivityLevel": "namespace:reference-data--ActivityLevel:L5:",
        "ProductiveTimeDuration": 52726.637554585155,
        "NonProductiveTimeDuration": 2636.3318777292584,
        "ActivityID": "a15cabb6-ab37-46e9-a3a4-0178179d8015"
      },
      {
        "Name": "Rig up to run casing",
        "DepthRange": {
          "HoleDepthStart": 1066.8,
          "HoleDepthEnd": 1066.8,
          "ActivityDepthStart": 0.0,
          "ActivityDepthEnd": 0.0
        },
        "ParentID": "a15cabb6-ab37-46e9-a3a4-0178179d8015",
        "ProductiveTimeDuration": 3600.0,
        "NonProductiveTimeDuration": 180.0,
        "ActivityID": "470dc680-71e8-41cf-b092-6f579e18bed7"
      },
      {
        "Name": "Run in casing to depth | 9.625 in | 0–3500 ft",
        "DepthRange": {
          "HoleDepthStart": 1066.8,
          "HoleDepthEnd": 1066.8,
          "ActivityDepthStart": 0.0,
          "ActivityDepthEnd": 1066.8
        },
        "ParentID": "a15cabb6-ab37-46e9-a3a4-0178179d8015",
        "ProductiveTimeDuration": 41926.637554585155,
        "NonProductiveTimeDuration": 2096.331877729258,
        "ActivityID": "0909b5b0-a3e7-4e29-8b5c-5f9c58057d19"
      },
      {
        "Name": "Circulate to condition hole",
        "DepthRange": {
          "HoleDepthStart": 1066.8,
          "HoleDepthEnd": 1066.8,
          "ActivityDepthStart": 1066.8,
          "ActivityDepthEnd": 1066.8
        },
        "ParentID": "a15cabb6-ab37-46e9-a3a4-0178179d8015",
        "ProductiveTimeDuration": 3600.0,
        "NonProductiveTimeDuration": 180.0,
        "ActivityID": "32b53658-43e1-4889-84a4-7e93895188de"
      },
      {
        "Name": "Rig down after casing run",
        "DepthRange": {
          "HoleDepthStart": 1066.8,
          "HoleDepthEnd": 1066.8,
          "ActivityDepthStart": 1066.8,
          "ActivityDepthEnd": 1066.8
        },
        "ParentID": "a15cabb6-ab37-46e9-a3a4-0178179d8015",
        "ProductiveTimeDuration": 3600.0,
        "NonProductiveTimeDuration": 180.0,
        "ActivityID": "8468940f-b99e-4b8d-a838-63f645562d59"
      },
      {
        "Name": "Construct section | 8.5 in",
        "DepthRange": {
          "HoleDepthStart": 0.0,
          "HoleDepthEnd": 0.0,
          "ActivityDepthStart": 1066.8,
          "ActivityDepthEnd": 3304.3748975616
        },
        "ParentID": "aa494960-54c2-4f8d-8584-898f7d437cbc",
        "ActivityCodeID": "namespace:reference-data--ActivityCode:Construct%20section:",
        "PredecessorsID": "9b83be09-b5c2-4a49-80e3-87e07453f613",
        "ActivityLevel": "namespace:reference-data--ActivityLevel:L3:",
        "ProductiveTimeDuration": 1098306.8857695216,
        "NonProductiveTimeDuration": 54915.34428847607,
        "ActivityID": "f996ded3-7149-4b32-85bc-79a3d48e26fb"
      },
      {
        "Name": "Drill section | 3500–10841.12 ft",
        "DepthRange": {
          "HoleDepthStart": 0.0,
          "HoleDepthEnd": 0.0,
          "ActivityDepthStart": 1066.8,
          "ActivityDepthEnd": 3304.3748975616
        },
        "ParentID": "f996ded3-7149-4b32-85bc-79a3d48e26fb",
        "ActivityCodeID": "namespace:reference-data--ActivityCode:Drill%20section:",
        "ActivityLevel": "namespace:reference-data--ActivityLevel:L4:",
        "ProductiveTimeDuration": 983161.7864334574,
        "NonProductiveTimeDuration": 49158.089321672865,
        "ActivityID": "edffa8ae-44a3-42f7-9b37-add4eae957d6"
      },
      {
        "Name": "Drilling run | 3500–7600 ft",
        "DepthRange": {
          "HoleDepthStart": 1066.8,
          "HoleDepthEnd": 2316.48,
          "ActivityDepthStart": 1066.8,
          "ActivityDepthEnd": 2316.48
        },
        "ParentID": "edffa8ae-44a3-42f7-9b37-add4eae957d6",
        "ActivityCodeID": "namespace:reference-data--ActivityCode:Drilling%20run:",
        "ActivityLevel": "namespace:reference-data--ActivityLevel:L5:",
        "ProductiveTimeDuration": 528302.0883424253,
        "NonProductiveTimeDuration": 26415.10441712127,
        "ActivityID": "4ca984f6-dd40-473d-bd78-42494c8f948e"
      },
      {
        "Name": "Make up BHA | 0–1458.3 ft",
        "DepthRange": {
          "HoleDepthStart": 1066.8,
          "HoleDepthEnd": 1066.8,
          "ActivityDepthStart": 0.0,
          "ActivityDepthEnd": 444.4902664152
        },
        "ParentID": "4ca984f6-dd40-473d-bd78-42494c8f948e",
        "ProductiveTimeDuration": 3600.0,
        "NonProductiveTimeDuration": 180.0,
        "ActivityID": "10ad4145-9e34-42a6-9ed6-5e396ed51249"
      },
      {
        "Name": "Trip in to depth | 1458.3–3500 ft",
        "DepthRange": {
          "HoleDepthStart": 1066.8,
          "HoleDepthEnd": 1066.8,
          "ActivityDepthStart": 444.4902664152,
          "ActivityDepthEnd": 1066.8
        },
        "ParentID": "4ca984f6-dd40-473d-bd78-42494c8f948e",
        "ProductiveTimeDuration": 6125.095803000001,
        "NonProductiveTimeDuration": 306.2547901500001,
        "ActivityID": "6bb8a829-ef67-4ca7-aae2-5a0149d53a37"
      },
      {
        "Name": "Drill to depth | 8.5 in | 3500–7600 ft",
        "DepthRange": {
          "HoleDepthStart": 1066.8,
          "HoleDepthEnd": 2316.48,
          "ActivityDepthStart": 1066.8,
          "ActivityDepthEnd": 2316.48
        },
        "ParentID": "4ca984f6-dd40-473d-bd78-42494c8f948e",
        "ProductiveTimeDuration": 492951.89673642535,
        "NonProductiveTimeDuration": 24647.59483682127,
        "ActivityID": "a2082480-ff5a-43dc-bd71-90c2cf9b30f9"
      },
      {
        "Name": "Circulate to condition hole",
        "DepthRange": {
          "HoleDepthStart": 2316.48,
          "HoleDepthEnd": 2316.48,
          "ActivityDepthStart": 2316.48,
          "ActivityDepthEnd": 2316.48
        },
        "ParentID": "4ca984f6-dd40-473d-bd78-42494c8f948e",
        "ProductiveTimeDuration": 3600.0,
        "NonProductiveTimeDuration": 180.0,
        "ActivityID": "5251a192-2550-4179-b3bd-5b1214920f61"
      },
      {
        "Name": "Trip out to depth | 7600–1458.3 ft",
        "DepthRange": {
          "HoleDepthStart": 2316.48,
          "HoleDepthEnd": 2316.48,
          "ActivityDepthStart": 2316.48,
          "ActivityDepthEnd": 444.4902664152
        },
        "ParentID": "4ca984f6-dd40-473d-bd78-42494c8f948e",
        "ProductiveTimeDuration": 18425.095803000004,
        "NonProductiveTimeDuration": 921.2547901500002,
        "ActivityID": "ba53ac71-f2ee-411c-a357-debc1aff412d"
      },
      {
        "Name": "Lay down BHA | 1458.3–0 ft",
        "DepthRange": {
          "HoleDepthStart": 2316.48,
          "HoleDepthEnd": 2316.48,
          "ActivityDepthStart": 444.4902664152,
          "ActivityDepthEnd": 0.0
        },
        "ParentID": "4ca984f6-dd40-473d-bd78-42494c8f948e",
        "ProductiveTimeDuration": 3600.0,
        "NonProductiveTimeDuration": 180.0,
        "ActivityID": "e21d228b-ea1e-4fd0-bd75-088d6304709a"
      },
      {
        "Name": "Drilling run | 7600–10841.12 ft",
        "DepthRange": {
          "HoleDepthStart": 2316.48,
          "HoleDepthEnd": 3304.3748975616,
          "ActivityDepthStart": 2316.48,
          "ActivityDepthEnd": 3304.3748975616
        },
        "ParentID": "edffa8ae-44a3-42f7-9b37-add4eae957d6",
        "ActivityCodeID": "namespace:reference-data--ActivityCode:Drilling%20run:",
        "PredecessorsID": "4ca984f6-dd40-473d-bd78-42494c8f948e",
        "ActivityLevel": "namespace:reference-data--ActivityLevel:L5:",
        "ProductiveTimeDuration": 454859.698091032,
        "NonProductiveTimeDuration": 22742.9849045516,
        "ActivityID": "74c7e8ac-e8ab-4a0f-ba24-39ac0f59596c"
      },
      {
        "Name": "Make up BHA | 0–158.53 ft",
        "DepthRange": {
          "HoleDepthStart": 2316.48,
          "HoleDepthEnd": 2316.48,
          "ActivityDepthStart": 0.0,
          "ActivityDepthEnd": 48.3193194648
        },
        "ParentID": "74c7e8ac-e8ab-4a0f-ba24-39ac0f59596c",
        "ProductiveTimeDuration": 3600.0,
        "NonProductiveTimeDuration": 180.0,
        "ActivityID": "9fcb9308-a5ac-46ed-9f42-0aca3be590ba"
      },
      {
        "Name": "Trip in to depth | 158.53–7600 ft",
        "DepthRange": {
          "HoleDepthStart": 2316.48,
          "HoleDepthEnd": 2316.48,
          "ActivityDepthStart": 48.3193194648,
          "ActivityDepthEnd": 2316.48
        },
        "ParentID": "74c7e8ac-e8ab-4a0f-ba24-39ac0f59596c",
        "ProductiveTimeDuration": 22324.416147000004,
        "NonProductiveTimeDuration": 1116.2208073500003,
        "ActivityID": "ba4da7ad-308c-450f-87aa-35c1501637e6"
      },
      {
        "Name": "Drill to depth | 8.5 in | 7600–10841.12 ft",
        "DepthRange": {
          "HoleDepthStart": 2316.48,
          "HoleDepthEnd": 3304.3748975616,
          "ActivityDepthStart": 2316.48,
          "ActivityDepthEnd": 3304.3748975616
        },
        "ParentID": "74c7e8ac-e8ab-4a0f-ba24-39ac0f59596c",
        "ProductiveTimeDuration": 389687.4908210319,
        "NonProductiveTimeDuration": 19484.3745410516,
        "ActivityID": "6891201a-7ce3-4e75-b36a-c056b152347b"
      },
      {
        "Name": "Circulate to condition hole",
        "DepthRange": {
          "HoleDepthStart": 3304.3748975616,
          "HoleDepthEnd": 3304.3748975616,
          "ActivityDepthStart": 3304.3748975616,
          "ActivityDepthEnd": 3304.3748975616
        },
        "ParentID": "74c7e8ac-e8ab-4a0f-ba24-39ac0f59596c",
        "ProductiveTimeDuration": 3600.0,
        "NonProductiveTimeDuration": 180.0,
        "ActivityID": "6d08451b-54df-4fca-abb8-cac405ca760c"
      },
      {
        "Name": "Trip out to depth | 10841.12–158.53 ft",
        "DepthRange": {
          "HoleDepthStart": 3304.3748975616,
          "HoleDepthEnd": 3304.3748975616,
          "ActivityDepthStart": 3304.3748975616,
          "ActivityDepthEnd": 48.3193194648
        },
        "ParentID": "74c7e8ac-e8ab-4a0f-ba24-39ac0f59596c",
        "ProductiveTimeDuration": 32047.791123000006,
        "NonProductiveTimeDuration": 1602.3895561500003,
        "ActivityID": "82421316-1dac-42c7-b690-1cca60b2713d"
      },
      {
        "Name": "Lay down BHA | 158.53–0 ft",
        "DepthRange": {
          "HoleDepthStart": 3304.3748975616,
          "HoleDepthEnd": 3304.3748975616,
          "ActivityDepthStart": 48.3193194648,
          "ActivityDepthEnd": 0.0
        },
        "ParentID": "74c7e8ac-e8ab-4a0f-ba24-39ac0f59596c",
        "ProductiveTimeDuration": 3600.0,
        "NonProductiveTimeDuration": 180.0,
        "ActivityID": "88ca5ab3-6f49-4e39-bbc0-17d74197384e"
      },
      {
        "Name": "Case section",
        "DepthRange": {
          "HoleDepthStart": 0.0,
          "HoleDepthEnd": 0.0,
          "ActivityDepthStart": 1066.8,
          "ActivityDepthEnd": 3304.3748975616
        },
        "ParentID": "f996ded3-7149-4b32-85bc-79a3d48e26fb",
        "ActivityCodeID": "namespace:reference-data--ActivityCode:Case%20section:",
        "PredecessorsID": "edffa8ae-44a3-42f7-9b37-add4eae957d6",
        "ActivityLevel": "namespace:reference-data--ActivityLevel:L4:",
        "ProductiveTimeDuration": 115145.09933606417,
        "NonProductiveTimeDuration": 5757.25496680321,
        "ActivityID": "f10a63e9-6cba-44f2-8529-cff99896bc47"
      },
      {
        "Name": "Run casing",
        "DepthRange": {
          "HoleDepthStart": 1066.8,
          "HoleDepthEnd": 3304.3748975616,
          "ActivityDepthStart": 1066.8,
          "ActivityDepthEnd": 3304.3748975616
        },
        "ParentID": "f10a63e9-6cba-44f2-8529-cff99896bc47",
        "ActivityCodeID": "namespace:reference-data--ActivityCode:Run%20casing:",
        "ActivityLevel": "namespace:reference-data--ActivityLevel:L5:",
        "ProductiveTimeDuration": 115145.09933606417,
        "NonProductiveTimeDuration": 5757.25496680321,
        "ActivityID": "8afb07e4-eae3-49a8-b82d-3b9a23474cbb"
      },
      {
        "Name": "Rig up to run casing",
        "DepthRange": {
          "HoleDepthStart": 3304.3748975616,
          "HoleDepthEnd": 3304.3748975616,
          "ActivityDepthStart": 0.0,
          "ActivityDepthEnd": 0.0
        },
        "ParentID": "8afb07e4-eae3-49a8-b82d-3b9a23474cbb",
        "ProductiveTimeDuration": 3600.0,
        "NonProductiveTimeDuration": 180.0,
        "ActivityID": "f3bbd347-2c12-4716-8145-0e913e29d246"
      },
      {
        "Name": "Run in casing to depth | 7 in | 0–10841.12 ft",
        "DepthRange": {
          "HoleDepthStart": 3304.3748975616,
          "HoleDepthEnd": 3304.3748975616,
          "ActivityDepthStart": 0.0,
          "ActivityDepthEnd": 3304.3748975616
        },
        "ParentID": "8afb07e4-eae3-49a8-b82d-3b9a23474cbb",
        "ProductiveTimeDuration": 104345.09933606417,
        "NonProductiveTimeDuration": 5217.254966803209,
        "ActivityID": "95341c02-cc7e-446a-9f01-71c7e6b4f3de"
      },
      {
        "Name": "Circulate to condition hole",
        "DepthRange": {
          "HoleDepthStart": 3304.3748975616,
          "HoleDepthEnd": 3304.3748975616,
          "ActivityDepthStart": 3304.3748975616,
          "ActivityDepthEnd": 3304.3748975616
        },
        "ParentID": "8afb07e4-eae3-49a8-b82d-3b9a23474cbb",
        "ProductiveTimeDuration": 3600.0,
        "NonProductiveTimeDuration": 180.0,
        "ActivityID": "c154bbcd-67d3-4ff2-a648-dc4ca814daea"
      },
      {
        "Name": "Rig down after casing run",
        "DepthRange": {
          "HoleDepthStart": 3304.3748975616,
          "HoleDepthEnd": 3304.3748975616,
          "ActivityDepthStart": 3304.3748975616,
          "ActivityDepthEnd": 3304.3748975616
        },
        "ParentID": "8afb07e4-eae3-49a8-b82d-3b9a23474cbb",
        "ProductiveTimeDuration": 3600.0,
        "NonProductiveTimeDuration": 180.0,
        "ActivityID": "cb10a7c3-5786-4602-bfe4-d6be9507fa76"
      }
    ],
    "ExtensionProperties": {
      "Name": "Activity Plan",
      "GenerateTime": "2021-10-28T12:54:45.2931043Z"
    }
  },
  "meta": [
    {
      "kind": "Unit",
      "name": "m",
      "persistableReference": "",
      "propertyNames": [
        "HoleDepthStart",
        "HoleDepthEnd",
        "ActivityDepthStart",
        "ActivityDepthEnd"
      ]
    },
    {
      "kind": "Unit",
      "name": "s",
      "persistableReference": "",
      "propertyNames": [
        "ProductiveTimeDuration",
        "NonProductiveTimeDuration"
      ]
    }
  ]
}
```
</details>

## HoleSection

HoleSection is a constant diameter section of the wellbore. In the worked example below, there are 3 HoleSections one of
which can be seen below.

<details>

<summary markdown="span">HoleSection Example Record</summary>

<OsduImportJSON>[HoleSection Example Record](./master-data/HoleSection1.json)</OsduImportJSON>

```json
{
  "id": "osdu:master-data--HoleSection:341b6f97-8dc9-42bc-b825-0049d8753b51",
  "kind": "osdu:wks:master-data--HoleSection:1.0.0",
  "version": 1635454818831,
  "legal": {
    "legaltags": [
      "slb-osdu-dev-sis-internal-hq-public-usa-dataset-1"
    ],
    "otherRelevantDataCountries": [
      "US"
    ]
  },
  "acl": {
    "viewers": [
      "data.default.viewers@slb-osdu-dev-sis-internal-hq.enterprisedata.cloud.slb-ds.com"
    ],
    "owners": [
      "data.default.viewers@slb-osdu-dev-sis-internal-hq.enterprisedata.cloud.slb-ds.com"
    ]
  },
  "data": {
    "ExistenceKind": "namespace:reference-data--ExistenceKind:planned:",
    "WellboreID": "namespace:master-data--Wellbore:bfa6c73d-4b12-4980-be91-80ce7cdb3291:1635454816654",
    "Name": "0.445 m",
    "Size": 0.4445,
    "Comment": "SURFACE",
    "MeasuredDepthTop": 9.144,
    "MeasuredDepthBase": 274.32
  },
  "meta": [
    {
      "kind": "Unit",
      "name": "m",
      "persistableReference": "",
      "propertyNames": [
        "Size"
      ]
    }
  ]
}
```
</details>

## BHARun

BHARun contains all the information required for each BHA run. The main part of BHARun contains the information for the
planned run including a link to the tubular assembly that the run has planned to use. The TubularAssembly is stored in
the standard OSDU TubularAssembly class. You can also use the sub object of RunParameterPlan to store all the planned
drilling parameters you plan to use during the run. If you have multiple plans, then you would create multiple
RunParameterPlans within a single BHARun. The RunParameterPlan is further split into Operational, TorqueOnBottom, RPM,
ROP, WOB and FlowratePump parameters. Each of which is stored using a mechanism that allows each parameter to be
annotated as to if it was calculated or specified along with the unit of measure specified for the parameter. In the
worked example, there are 4 BHA runs planned, one of which can be seen below. Inside this JSON file you can see exactly
how the planned parameters are defined.

<details>

<summary markdown="span">BHARun Example Record</summary>

<OsduImportJSON>[BHARun Example Record](./master-data/BHARun1.json)</OsduImportJSON>

```json
{
  "id": "osdu:master-data--BHARun:4ca984f6-dd40-473d-bd78-42494c8f948e",
  "kind": "osdu:wks:master-data--BHARun:1.0.0",
  "version": 1635454824301,
  "legal": {
    "legaltags": [
      "slb-osdu-dev-sis-internal-hq-public-usa-dataset-1"
    ],
    "otherRelevantDataCountries": [
      "US"
    ]
  },
  "acl": {
    "viewers": [
      "data.default.viewers@slb-osdu-dev-sis-internal-hq.enterprisedata.cloud.slb-ds.com"
    ],
    "owners": [
      "data.default.viewers@slb-osdu-dev-sis-internal-hq.enterprisedata.cloud.slb-ds.com"
    ]
  },
  "data": {
    "ExistenceKind": "namespace:reference-data--ExistenceKind:planned:",
    "WellboreID": "namespace:master-data--Wellbore:bfa6c73d-4b12-4980-be91-80ce7cdb3291:1635454816654",
    "Name": "Drilling run",
    "TubularID": "namespace:work-product-component--TubularAssembly:c04450c2-3255-45fc-9073-a6c1393e2664:1635454823791",
    "StatusBhaID": "namespace:reference-data--BhaStatus:final:",
    "StringRunNumber": 0.0,
    "TripReasonID": "namespace:reference-data--ReasonTripType:none:",
    "RunParameterPlans": [
      {
        "RunStartHoleMeasuredDepth": 1066.8,
        "RunEndHoleMeasuredDepth": 2316.48,
        "OperationParameterPlan": {
          "RealizationStrategy": "linearInterpolation",
          "TorqueOnBottomGroup": {
            "MaximumTorqueOnBottom": {
              "Point": [
                {
                  "ObservationMeasuredDepth": 1066.8,
                  "Value": 8134.9076899884,
                  "ValueUnitID": "namespace:reference-data--UnitOfMeasure:J:",
                  "PointsSources": [
                    {
                      "Name": "Manual Input",
                      "Value": 8134.9076899884,
                      "ValueUnitID": "namespace:reference-data--UnitOfMeasure:J:",
                      "Description": "System default"
                    }
                  ]
                },
                {
                  "ObservationMeasuredDepth": 2316.48,
                  "Value": 8134.9076899884,
                  "ValueUnitID": "namespace:reference-data--UnitOfMeasure:J:",
                  "PointsSources": [
                    {
                      "Name": "Manual Input",
                      "Value": 8134.9076899884,
                      "ValueUnitID": "namespace:reference-data--UnitOfMeasure:J:",
                      "Description": "System default"
                    }
                  ]
                }
              ]
            },
            "MinimumTorqueOnBottom": {
              "Point": [
                {
                  "ObservationMeasuredDepth": 1066.8,
                  "Value": 2711.6358966628,
                  "ValueUnitID": "namespace:reference-data--UnitOfMeasure:J:",
                  "PointsSources": [
                    {
                      "Name": "Manual Input",
                      "Value": 2711.6358966628,
                      "ValueUnitID": "namespace:reference-data--UnitOfMeasure:J:",
                      "Description": "System default"
                    }
                  ]
                },
                {
                  "ObservationMeasuredDepth": 2316.48,
                  "Value": 2711.6358966628,
                  "ValueUnitID": "namespace:reference-data--UnitOfMeasure:J:",
                  "PointsSources": [
                    {
                      "Name": "Manual Input",
                      "Value": 2711.6358966628,
                      "ValueUnitID": "namespace:reference-data--UnitOfMeasure:J:",
                      "Description": "System default"
                    }
                  ]
                }
              ]
            }
          },
          "RPMGroup": {
            "MaximumRPM": {
              "Point": [
                {
                  "ObservationMeasuredDepth": 1066.8,
                  "Value": 12.5663706143592,
                  "ValueUnitID": "namespace:reference-data--UnitOfMeasure:rad%2Fs:",
                  "PointsSources": [
                    {
                      "Name": "Manual Input",
                      "Value": 12.5663706143592,
                      "ValueUnitID": "namespace:reference-data--UnitOfMeasure:rad%2Fs:",
                      "Description": "Batch Input"
                    }
                  ]
                },
                {
                  "ObservationMeasuredDepth": 2316.48,
                  "Value": 12.5663706143592,
                  "ValueUnitID": "namespace:reference-data--UnitOfMeasure:rad%2Fs:",
                  "PointsSources": [
                    {
                      "Name": "Manual Input",
                      "Value": 12.5663706143592,
                      "ValueUnitID": "namespace:reference-data--UnitOfMeasure:rad%2Fs:",
                      "Description": "Batch Input"
                    }
                  ]
                }
              ]
            },
            "MinimumRPM": {
              "Point": [
                {
                  "ObservationMeasuredDepth": 1066.8,
                  "Value": 4.1887902047864,
                  "ValueUnitID": "namespace:reference-data--UnitOfMeasure:rad%2Fs:",
                  "PointsSources": [
                    {
                      "Name": "Tool Spec",
                      "Value": 0.0,
                      "ValueUnitID": "namespace:reference-data--UnitOfMeasure:rad%2Fs:",
                      "Description": "Comp#5: SlimPulse 675 - Bat. On bottom"
                    },
                    {
                      "Name": "Manual Input",
                      "Value": 4.1887902047864,
                      "ValueUnitID": "namespace:reference-data--UnitOfMeasure:rad%2Fs:",
                      "Description": "Batch Input"
                    }
                  ]
                },
                {
                  "ObservationMeasuredDepth": 2316.48,
                  "Value": 4.1887902047864,
                  "ValueUnitID": "namespace:reference-data--UnitOfMeasure:rad%2Fs:",
                  "PointsSources": [
                    {
                      "Name": "Tool Spec",
                      "Value": 0.0,
                      "ValueUnitID": "namespace:reference-data--UnitOfMeasure:rad%2Fs:",
                      "Description": "Comp#5: SlimPulse 675 - Bat. On bottom"
                    },
                    {
                      "Name": "Manual Input",
                      "Value": 4.1887902047864,
                      "ValueUnitID": "namespace:reference-data--UnitOfMeasure:rad%2Fs:",
                      "Description": "Batch Input"
                    }
                  ]
                }
              ]
            },
            "RecommendedRPM": {
              "Point": [
                {
                  "ObservationMeasuredDepth": 1066.8,
                  "Value": 10.471975511966,
                  "ValueUnitID": "namespace:reference-data--UnitOfMeasure:rad%2Fs:",
                  "PointsSources": [
                    {
                      "Name": "Manual Input",
                      "Value": 10.471975511966,
                      "ValueUnitID": "namespace:reference-data--UnitOfMeasure:rad%2Fs:",
                      "Description": "Batch Input"
                    }
                  ]
                },
                {
                  "ObservationMeasuredDepth": 2316.48,
                  "Value": 10.471975511966,
                  "ValueUnitID": "namespace:reference-data--UnitOfMeasure:rad%2Fs:",
                  "PointsSources": [
                    {
                      "Name": "Manual Input",
                      "Value": 10.471975511966,
                      "ValueUnitID": "namespace:reference-data--UnitOfMeasure:rad%2Fs:",
                      "Description": "Batch Input"
                    }
                  ]
                }
              ]
            }
          },
          "ROPGroup": {
            "MaximumROP": {
              "Point": [
                {
                  "ObservationMeasuredDepth": 1066.8,
                  "Value": 0.01016,
                  "ValueUnitID": "namespace:reference-data--UnitOfMeasure:m%2Fs:",
                  "PointsSources": [
                    {
                      "Name": "Manual Input",
                      "Value": 0.01016,
                      "ValueUnitID": "namespace:reference-data--UnitOfMeasure:m%2Fs:",
                      "Description": "Batch Input"
                    }
                  ]
                },
                {
                  "ObservationMeasuredDepth": 2316.48,
                  "Value": 0.01016,
                  "ValueUnitID": "namespace:reference-data--UnitOfMeasure:m%2Fs:",
                  "PointsSources": [
                    {
                      "Name": "Manual Input",
                      "Value": 0.01016,
                      "ValueUnitID": "namespace:reference-data--UnitOfMeasure:m%2Fs:",
                      "Description": "Batch Input"
                    }
                  ]
                }
              ]
            },
            "MinimumROP": {
              "Point": [
                {
                  "ObservationMeasuredDepth": 1066.8,
                  "Value": 8.466666666666668E-4,
                  "ValueUnitID": "namespace:reference-data--UnitOfMeasure:m%2Fs:",
                  "PointsSources": [
                    {
                      "Name": "Manual Input",
                      "Value": 8.466666666666668E-4,
                      "ValueUnitID": "namespace:reference-data--UnitOfMeasure:m%2Fs:",
                      "Description": "Batch Input"
                    }
                  ]
                },
                {
                  "ObservationMeasuredDepth": 2316.48,
                  "Value": 8.466666666666668E-4,
                  "ValueUnitID": "namespace:reference-data--UnitOfMeasure:m%2Fs:",
                  "PointsSources": [
                    {
                      "Name": "Manual Input",
                      "Value": 8.466666666666668E-4,
                      "ValueUnitID": "namespace:reference-data--UnitOfMeasure:m%2Fs:",
                      "Description": "Batch Input"
                    }
                  ]
                }
              ]
            },
            "RecommendedROP": {
              "Point": [
                {
                  "ObservationMeasuredDepth": 1066.8,
                  "Value": 0.008466666666666667,
                  "ValueUnitID": "namespace:reference-data--UnitOfMeasure:m%2Fs:",
                  "PointsSources": [
                    {
                      "Name": "Manual Input",
                      "Value": 0.008466666666666667,
                      "ValueUnitID": "namespace:reference-data--UnitOfMeasure:m%2Fs:",
                      "Description": "Batch Input"
                    }
                  ]
                },
                {
                  "ObservationMeasuredDepth": 2316.48,
                  "Value": 0.008466666666666667,
                  "ValueUnitID": "namespace:reference-data--UnitOfMeasure:m%2Fs:",
                  "PointsSources": [
                    {
                      "Name": "Manual Input",
                      "Value": 0.008466666666666667,
                      "ValueUnitID": "namespace:reference-data--UnitOfMeasure:m%2Fs:",
                      "Description": "Batch Input"
                    }
                  ]
                }
              ]
            }
          },
          "WOBGroup": {
            "MaximumWOB": {
              "Point": [
                {
                  "ObservationMeasuredDepth": 1066.8,
                  "Value": 44482.216152605,
                  "ValueUnitID": "namespace:reference-data--UnitOfMeasure:N:",
                  "PointsSources": [
                    {
                      "Name": "Manual Input",
                      "Value": 44482.216152605,
                      "ValueUnitID": "namespace:reference-data--UnitOfMeasure:N:",
                      "Description": "Batch Input"
                    }
                  ]
                },
                {
                  "ObservationMeasuredDepth": 2316.48,
                  "Value": 44482.216152605,
                  "ValueUnitID": "namespace:reference-data--UnitOfMeasure:N:",
                  "PointsSources": [
                    {
                      "Name": "Manual Input",
                      "Value": 44482.216152605,
                      "ValueUnitID": "namespace:reference-data--UnitOfMeasure:N:",
                      "Description": "Batch Input"
                    }
                  ]
                }
              ]
            },
            "MinimumWOB": {
              "Point": [
                {
                  "ObservationMeasuredDepth": 1066.8,
                  "Value": 22241.1080763025,
                  "ValueUnitID": "namespace:reference-data--UnitOfMeasure:N:",
                  "PointsSources": [
                    {
                      "Name": "Tool Spec",
                      "Value": 0.0,
                      "ValueUnitID": "namespace:reference-data--UnitOfMeasure:N:",
                      "Description": "Comp#5: SlimPulse 675 - Bat. On bottom"
                    },
                    {
                      "Name": "Manual Input",
                      "Value": 22241.1080763025,
                      "ValueUnitID": "namespace:reference-data--UnitOfMeasure:N:",
                      "Description": "Batch Input"
                    }
                  ]
                },
                {
                  "ObservationMeasuredDepth": 2316.48,
                  "Value": 22241.1080763025,
                  "ValueUnitID": "namespace:reference-data--UnitOfMeasure:N:",
                  "PointsSources": [
                    {
                      "Name": "Tool Spec",
                      "Value": 0.0,
                      "ValueUnitID": "namespace:reference-data--UnitOfMeasure:N:",
                      "Description": "Comp#5: SlimPulse 675 - Bat. On bottom"
                    },
                    {
                      "Name": "Manual Input",
                      "Value": 22241.1080763025,
                      "ValueUnitID": "namespace:reference-data--UnitOfMeasure:N:",
                      "Description": "Batch Input"
                    }
                  ]
                }
              ]
            },
            "RecommendedWOB": {
              "Point": [
                {
                  "ObservationMeasuredDepth": 1066.8,
                  "Value": 35585.772922084,
                  "ValueUnitID": "namespace:reference-data--UnitOfMeasure:N:",
                  "PointsSources": [
                    {
                      "Name": "Manual Input",
                      "Value": 35585.772922084,
                      "ValueUnitID": "namespace:reference-data--UnitOfMeasure:N:",
                      "Description": "Batch Input"
                    }
                  ]
                },
                {
                  "ObservationMeasuredDepth": 2316.48,
                  "Value": 35585.772922084,
                  "ValueUnitID": "namespace:reference-data--UnitOfMeasure:N:",
                  "PointsSources": [
                    {
                      "Name": "Manual Input",
                      "Value": 35585.772922084,
                      "ValueUnitID": "namespace:reference-data--UnitOfMeasure:N:",
                      "Description": "Batch Input"
                    }
                  ]
                }
              ]
            }
          },
          "FlowratePumpGroup": {
            "MaximumFlowratePump": {
              "Point": [
                {
                  "ObservationMeasuredDepth": 1066.8,
                  "Value": 0.03785412,
                  "ValueUnitID": "namespace:reference-data--UnitOfMeasure:m3%2Fs:",
                  "PointsSources": [
                    {
                      "Name": "Manual Input",
                      "Value": 0.03785412,
                      "ValueUnitID": "namespace:reference-data--UnitOfMeasure:m3%2Fs:",
                      "Description": "Batch Input"
                    },
                    {
                      "Name": "Tool Spec",
                      "Value": 0.048579,
                      "ValueUnitID": "namespace:reference-data--UnitOfMeasure:m3%2Fs:",
                      "Description": "Comp#5: SlimPulse 675 - Bat. On bottom"
                    }
                  ]
                },
                {
                  "ObservationMeasuredDepth": 2316.48,
                  "Value": 0.03785412,
                  "ValueUnitID": "namespace:reference-data--UnitOfMeasure:m3%2Fs:",
                  "PointsSources": [
                    {
                      "Name": "Manual Input",
                      "Value": 0.03785412,
                      "ValueUnitID": "namespace:reference-data--UnitOfMeasure:m3%2Fs:",
                      "Description": "Batch Input"
                    },
                    {
                      "Name": "Tool Spec",
                      "Value": 0.048579,
                      "ValueUnitID": "namespace:reference-data--UnitOfMeasure:m3%2Fs:",
                      "Description": "Comp#5: SlimPulse 675 - Bat. On bottom"
                    }
                  ]
                }
              ]
            },
            "MinimumFlowratePump": {
              "Point": [
                {
                  "ObservationMeasuredDepth": 1066.8,
                  "Value": 0.0315451,
                  "ValueUnitID": "namespace:reference-data--UnitOfMeasure:m3%2Fs:",
                  "PointsSources": [
                    {
                      "Name": "Tool Spec",
                      "Value": 0.004416,
                      "ValueUnitID": "namespace:reference-data--UnitOfMeasure:m3%2Fs:",
                      "Description": "Comp#5: SlimPulse 675 - Bat. On bottom"
                    },
                    {
                      "Name": "Manual Input",
                      "Value": 0.0315451,
                      "ValueUnitID": "namespace:reference-data--UnitOfMeasure:m3%2Fs:",
                      "Description": "Batch Input"
                    }
                  ]
                },
                {
                  "ObservationMeasuredDepth": 2316.48,
                  "Value": 0.0315451,
                  "ValueUnitID": "namespace:reference-data--UnitOfMeasure:m3%2Fs:",
                  "PointsSources": [
                    {
                      "Name": "Tool Spec",
                      "Value": 0.004416,
                      "ValueUnitID": "namespace:reference-data--UnitOfMeasure:m3%2Fs:",
                      "Description": "Comp#5: SlimPulse 675 - Bat. On bottom"
                    },
                    {
                      "Name": "Manual Input",
                      "Value": 0.0315451,
                      "ValueUnitID": "namespace:reference-data--UnitOfMeasure:m3%2Fs:",
                      "Description": "Batch Input"
                    }
                  ]
                }
              ]
            },
            "RecommendedFlowratePump": {
              "Point": [
                {
                  "ObservationMeasuredDepth": 1066.8,
                  "Value": 0.036592316,
                  "ValueUnitID": "namespace:reference-data--UnitOfMeasure:m3%2Fs:",
                  "PointsSources": [
                    {
                      "Name": "Manual Input",
                      "Value": 0.036592316,
                      "ValueUnitID": "namespace:reference-data--UnitOfMeasure:m3%2Fs:",
                      "Description": "Batch Input"
                    }
                  ]
                },
                {
                  "ObservationMeasuredDepth": 2316.48,
                  "Value": 0.036592316,
                  "ValueUnitID": "namespace:reference-data--UnitOfMeasure:m3%2Fs:",
                  "PointsSources": [
                    {
                      "Name": "Manual Input",
                      "Value": 0.036592316,
                      "ValueUnitID": "namespace:reference-data--UnitOfMeasure:m3%2Fs:",
                      "Description": "Batch Input"
                    }
                  ]
                }
              ]
            }
          }
        }
      }
    ],
    "HoleSectionID": "namespace:master-data--HoleSection:da97410e-b8fb-447e-848b-dbe88ca442b3:1635454823310"
  },
  "meta": [
    {
      "kind": "Unit",
      "name": "m",
      "persistableReference": "",
      "propertyNames": [
        "RunStartHoleMeasuredDepth",
        "RunEndHoleMeasuredDepth",
        "ObservationMeasuredDepth"
      ]
    },
    {
      "kind": "Unit",
      "name": "J",
      "persistableReference": "",
      "propertyNames": [
        "Value"
      ]
    },
    {
      "kind": "Unit",
      "name": "rad/s",
      "persistableReference": "",
      "propertyNames": [
        "Value"
      ]
    },
    {
      "kind": "Unit",
      "name": "m/s",
      "persistableReference": "",
      "propertyNames": [
        "Value"
      ]
    },
    {
      "kind": "Unit",
      "name": "N",
      "persistableReference": "",
      "propertyNames": [
        "Value"
      ]
    },
    {
      "kind": "Unit",
      "name": "m3/s",
      "persistableReference": "",
      "propertyNames": [
        "Value"
      ]
    }
  ]
}
```
</details>

## Fluids Program

A fluid program is the specification of the fluids that will be used in an operation on a HoleSection within a wellbore
along with the depths at which they will be used. A Fluids Program is further broken down into Fluid Intervals which are
used to denote which fluids are used at which depths. This level also includes a link to the Hole Section that the
fluids are to be used on. It also includes a link to the tubular that is installed in the hole section. Each Fluid
Interval has a Fluid System associated with it which in turn has a series of sub objects to contain the properties of
the fluid in the fluid system as well as the BarrelFormulation of the fluids. A worked example of this object can be
found below.

<details>

<summary markdown="span">FluidsProgram Example Record</summary>

<OsduImportJSON>[FluidsProgram Example Record](./master-data/FluidsProgram1.json)</OsduImportJSON>

```json
{
  "id": "osdu:master-data--FluidsProgram:5e053ae4-f03b-438e-bcfd-2a57d7665932",
  "kind": "osdu:wks:master-data--FluidsProgram:1.0.0",
  "version": 1635454822815,
  "legal": {
    "legaltags": [
      "slb-osdu-dev-sis-internal-hq-public-usa-dataset-1"
    ],
    "otherRelevantDataCountries": [
      "US"
    ]
  },
  "acl": {
    "viewers": [
      "data.default.viewers@slb-osdu-dev-sis-internal-hq.enterprisedata.cloud.slb-ds.com"
    ],
    "owners": [
      "data.default.viewers@slb-osdu-dev-sis-internal-hq.enterprisedata.cloud.slb-ds.com"
    ]
  },
  "data": {
    "ExistenceKind": "namespace:reference-data--ExistenceKind:planned:",
    "WellboreID": "namespace:master-data--Wellbore:bfa6c73d-4b12-4980-be91-80ce7cdb3291:1635454816654",
    "FluidIntervals": [
      {
        "IntervalName": "Unknown",
        "IntervalTopMeasuredDepth": 1066.8,
        "IntervalBaseMeasuredDepth": 3335.0756571597562,
        "FluidsSystem": {
          "FluidProperties": []
        }
      }
    ],
    "ExtensionProperties": {
      "drillingFluids": [
        {
          "startMd": 1066.8,
          "endMd": 3335.0756571597562,
          "system": "megadril-obm",
          "mudClass": "oilbased",
          "fluidProperties": [
            {
              "md": 1066.8,
              "suctionTemperature": 310.9277777777778,
              "isWeighted": true,
              "density": {
                "recommendation": 1545.760824185056,
                "min": 1413.9517616576481,
                "max": 1545.760824185056
              },
              "weightReferenceTemperature": 299.8166666666667,
              "baseFluidType": "diesel-2-red-dyed",
              "saltType": "CaCl2",
              "brineSalinity": {
                "recommendation": 20.0,
                "min": 14.000000000000002,
                "max": 20.0
              },
              "excessLime": {
                "recommendation": 14.26505005707877,
                "min": 8.559030034247261,
                "max": 14.26505005707877
              },
              "oilRatio": {
                "recommendation": 80.0,
                "min": 75.0,
                "max": 80.0
              },
              "hthpFluidLoss": {
                "min": 2.222222222222224E-9,
                "max": 3.8888888888888926E-9
              },
              "electricalStability": {
                "min": 500.0,
                "max": 700.0
              },
              "solidsLowGravPc": {
                "min": 4.0,
                "max": 5.0
              },
              "nominalRheology": "Slb.DrillPlan.WitsmlSchema.V8.AutoGenerated.nominalRheologyPvYpFann36",
              "cuttingsInfo": {
                "cuttingsType": "shale",
                "cuttingsDensity": 2.4,
                "cuttingsSize": "small"
              }
            }
          ],
          "volumeInfo": {
            "surfaceActiveVolume": 119.240478,
            "solidsControlEfficiencyPc": 85.0,
            "washoutCoefficientPc": 0.0,
            "targetDrilledSolidsPc": 3.0,
            "fluidVolumeFromPlant": 119.240478,
            "fluidVolumeFromPreviousSection": 0.0,
            "drilledSolidsFromPlantPc": 3.0,
            "drilledSolidsFromPreviousSectionPc": 0.0,
            "contingencyVolume": 0.0,
            "sandTraps": 0.0,
            "surfaceLinesVolume": 0.0,
            "dilutionVolume": 0.0,
            "fluidLosses": 0.0
          },
          "recipe": {
            "productUsage": [
              {
                "productCode": "M0000075",
                "productName": "FRESH WATER",
                "productFunction": "freshwater",
                "productUnit": "galUS",
                "unitSize": 1.0,
                "unitPrice": 0.0,
                "usageFactor": 0.0,
                "packing": "N/A",
                "productSg": 1.0,
                "minConcentration": 152.19021825437486,
                "maxConcentration": 152.19021825437486
              },
              {
                "productCode": "M0004011",
                "productName": "CALCIUM CHLORIDE POWDER",
                "productFunction": "drysalt",
                "productUnit": "lbm",
                "unitSize": 80.0,
                "unitPrice": 0.0,
                "usageFactor": 0.0,
                "packing": "BG",
                "productSg": 2.2,
                "minConcentration": 38.11128410515857,
                "maxConcentration": 38.11128410515857
              },
              {
                "productCode": "M0001629",
                "productName": "VG-PLUS",
                "productFunction": "chemical",
                "productUnit": "lbm",
                "unitSize": 50.0,
                "unitPrice": 0.0,
                "usageFactor": 0.0,
                "packing": "BG",
                "productSg": 1.57,
                "minConcentration": 11.412040045663016,
                "maxConcentration": 11.412040045663016
              },
              {
                "productCode": "M0004603",
                "productName": "DIESEL #2 FUEL (RED DYED)",
                "productFunction": "baseoil",
                "productUnit": "galUS",
                "unitSize": 1.0,
                "unitPrice": 0.0,
                "usageFactor": 0.0,
                "packing": "N/A",
                "productSg": 0.84,
                "minConcentration": 511.35913333469955,
                "maxConcentration": 511.35913333469955
              },
              {
                "productCode": "M0004111",
                "productName": "LIME",
                "productFunction": "lime",
                "productUnit": "lbm",
                "unitSize": 50.0,
                "unitPrice": 0.0,
                "usageFactor": 0.0,
                "packing": "BG",
                "productSg": 2.2,
                "minConcentration": 14.26505005707877,
                "maxConcentration": 14.26505005707877
              },
              {
                "productCode": "M0014024",
                "productName": "MEGAMUL (GBL082)",
                "productFunction": "chemical",
                "productUnit": "galUS",
                "unitSize": 55.0,
                "unitPrice": 0.0,
                "usageFactor": 0.0,
                "packing": "DM",
                "productSg": 1.0,
                "minConcentration": 19.971070079910277,
                "maxConcentration": 19.971070079910277
              },
              {
                "productCode": "M0009473",
                "productName": "M-I WATE (BARITE) BULK",
                "productFunction": "weightagent",
                "productUnit": "tonUS",
                "unitSize": 1.0,
                "unitPrice": 0.0,
                "usageFactor": 0.0,
                "packing": "N/A",
                "productSg": 4.1,
                "minConcentration": 796.2909886098889,
                "maxConcentration": 796.2909886098889
              }
            ]
          }
        }
      ]
    }
  },
  "meta": [
    {
      "kind": "Unit",
      "name": "m",
      "persistableReference": "",
      "propertyNames": [
        "IntervalTopMeasuredDepth",
        "IntervalBaseMeasuredDepth",
        "startMd",
        "endMd",
        "md"
      ]
    },
    {
      "kind": "Unit",
      "name": "K",
      "persistableReference": "",
      "propertyNames": [
        "suctionTemperature",
        "weightReferenceTemperature"
      ]
    },
    {
      "kind": "Unit",
      "name": "kg/m3",
      "persistableReference": "",
      "propertyNames": [
        "recommendation",
        "min",
        "max",
        "minConcentration",
        "maxConcentration"
      ]
    },
    {
      "kind": "Unit",
      "name": "%",
      "persistableReference": "",
      "propertyNames": [
        "recommendation",
        "min",
        "max",
        "solidsControlEfficiencyPc",
        "washoutCoefficientPc",
        "targetDrilledSolidsPc",
        "drilledSolidsFromPlantPc",
        "drilledSolidsFromPreviousSectionPc"
      ]
    },
    {
      "kind": "Unit",
      "name": "m3/s",
      "persistableReference": "",
      "propertyNames": [
        "min",
        "max"
      ]
    },
    {
      "kind": "Unit",
      "name": "V",
      "persistableReference": "",
      "propertyNames": [
        "min",
        "max"
      ]
    },
    {
      "kind": "Unit",
      "name": "Euc",
      "persistableReference": "",
      "propertyNames": [
        "cuttingsDensity"
      ]
    },
    {
      "kind": "Unit",
      "name": "m3",
      "persistableReference": "",
      "propertyNames": [
        "surfaceActiveVolume",
        "fluidVolumeFromPlant",
        "fluidVolumeFromPreviousSection",
        "contingencyVolume",
        "sandTraps",
        "surfaceLinesVolume",
        "dilutionVolume",
        "fluidLosses"
      ]
    }
  ]
}
```
</details>

## GeometricTargetSet

This object contains all the geometric targets that the planned well trajectory is designed to pass through. In the
worked example 3 targets that have been identified for this plan are in the GeometricTargetSet and the worked example
can be found below.

<details>

<summary markdown="span">GeometricTargetSet Example Record</summary>

<OsduImportJSON>[GeometricTargetSet Example Record](./master-data/GeometricTargetSet.json)</OsduImportJSON>

```json
{
  "id": "osdu:master-data--GeometricTargetSet:056af576-8040-4ef9-9c88-f933f02a753a",
  "kind": "osdu:wks:master-data--GeometricTargetSet:1.0.0",
  "version": 1635454828841,
  "legal": {
    "legaltags": [
      "slb-osdu-dev-sis-internal-hq-public-usa-dataset-1"
    ],
    "otherRelevantDataCountries": [
      "US"
    ]
  },
  "acl": {
    "viewers": [
      "data.default.viewers@slb-osdu-dev-sis-internal-hq.enterprisedata.cloud.slb-ds.com"
    ],
    "owners": [
      "data.default.viewers@slb-osdu-dev-sis-internal-hq.enterprisedata.cloud.slb-ds.com"
    ]
  },
  "data": {
    "ExistenceKind": "namespace:reference-data--ExistenceKind:planned:",
    "WellboreID": "namespace:master-data--Wellbore:bfa6c73d-4b12-4980-be91-80ce7cdb3291:1635454816654",
    "WellboreName": "Jorge_Well-01",
    "Targets": [
      {
        "Name": "Target # 1",
        "Type": "namespace:reference-data--TargetType:unknown:",
        "Location": {
          "AsIngestedCoordinates": {
            "type": "AnyCrsFeatureCollection",
            "CoordinateReferenceSystemID": "namespace:reference-data--CoordinateReferenceSystem:BoundProjected:EPSG::32039_EPSG::15851:",
            "VerticalCoordinateReferenceSystemID": "namespace:reference-data--CoordinateReferenceSystem:Vertical:EPSG::5714:",
            "persistableReferenceCrs": "{\"authCode\":{\"auth\":\"OSDU\",\"code\":\"32039079\"},\"lateBoundCRS\":{\"authCode\":{\"auth\":\"EPSG\",\"code\":\"32039\"},\"name\":\"NAD_1927_StatePlane_Texas_Central_FIPS_4203\",\"type\":\"LBC\",\"ver\":\"PE_10_9_1\",\"wkt\":\"PROJCS[\\\"NAD_1927_StatePlane_Texas_Central_FIPS_4203\\\",GEOGCS[\\\"GCS_North_American_1927\\\",DATUM[\\\"D_North_American_1927\\\",SPHEROID[\\\"Clarke_1866\\\",6378206.4,294.9786982]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],PROJECTION[\\\"Lambert_Conformal_Conic\\\"],PARAMETER[\\\"False_Easting\\\",2000000.0],PARAMETER[\\\"False_Northing\\\",0.0],PARAMETER[\\\"Central_Meridian\\\",-100.3333333333333],PARAMETER[\\\"Standard_Parallel_1\\\",30.11666666666667],PARAMETER[\\\"Standard_Parallel_2\\\",31.88333333333333],PARAMETER[\\\"Latitude_Of_Origin\\\",29.66666666666667],UNIT[\\\"Foot_US\\\",0.3048006096012192],AUTHORITY[\\\"EPSG\\\",32039]]\"},\"name\":\"NAD27 * OGP-Usa Conus / Texas CS27 Central zone [32039,15851]\",\"singleCT\":{\"authCode\":{\"auth\":\"EPSG\",\"code\":\"15851\"},\"name\":\"NAD_1927_To_WGS_1984_79_CONUS\",\"type\":\"ST\",\"ver\":\"PE_10_9_1\",\"wkt\":\"GEOGTRAN[\\\"NAD_1927_To_WGS_1984_79_CONUS\\\",GEOGCS[\\\"GCS_North_American_1927\\\",DATUM[\\\"D_North_American_1927\\\",SPHEROID[\\\"Clarke_1866\\\",6378206.4,294.9786982]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],GEOGCS[\\\"GCS_WGS_1984\\\",DATUM[\\\"D_WGS_1984\\\",SPHEROID[\\\"WGS_1984\\\",6378137.0,298.257223563]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],METHOD[\\\"NADCON\\\"],PARAMETER[\\\"Dataset_conus\\\",0.0],OPERATIONACCURACY[5.0],AUTHORITY[\\\"EPSG\\\",15851]]\"},\"type\":\"EBC\",\"ver\":\"PE_10_9_1\"}",
            "persistableReferenceVerticalCrs": "{\"authCode\":{\"auth\":\"EPSG\",\"code\":\"5714\"},\"name\":\"MSL_Height\",\"type\":\"LBC\",\"ver\":\"PE_10_9_1\",\"wkt\":\"VERTCS[\\\"MSL_Height\\\",VDATUM[\\\"Mean_Sea_Level\\\"],PARAMETER[\\\"Vertical_Shift\\\",0.0],PARAMETER[\\\"Direction\\\",1.0],UNIT[\\\"Meter\\\",1.0],AUTHORITY[\\\"EPSG\\\",5714]]\"}",
            "persistableReferenceUnitZ": "{\"abcd\":{\"a\":0.0,\"b\":1.0,\"c\":1.0,\"d\":0.0},\"symbol\":\"m\",\"baseMeasurement\":{\"ancestry\":\"L\",\"type\":\"UM\"},\"type\":\"UAD\"}",
            "features": [
              {
                "type": "AnyCrsFeature",
                "geometry": {
                  "type": "AnyCrsPoint",
                  "coordinates": [
                    870321.0000000008,
                    912834.6299999874,
                    -1119.353616
                  ]
                },
                "properties": {}
              }
            ]
          },
          "Wgs84Coordinates": {
            "type": "FeatureCollection",
            "features": [
              {
                "type": "Feature",
                "geometry": {
                  "type": "Point",
                  "coordinates": [
                    -103.98303847043874,
                    32.125617879844235,
                    -1119.353616
                  ]
                },
                "properties": {}
              }
            ]
          },
          "AppliedOperations": [
            "conversion from NAD_1927_StatePlane_Texas_Central_FIPS_4203 to GCS_North_American_1927; 1 points converted",
            "transformation GCS_North_American_1927 to GCS_WGS_1984 using NAD_1927_To_WGS_1984_79_CONUS; 1 points successfully transformed",
            "No unit conversion for Z-axis"
          ]
        },
        "Geometry": {
          "Shape": "namespace:reference-data--TargetShape:Point:"
        }
      },
      {
        "Name": "Target #2",
        "Type": "namespace:reference-data--TargetType:unknown:",
        "Location": {
          "AsIngestedCoordinates": {
            "type": "AnyCrsFeatureCollection",
            "CoordinateReferenceSystemID": "namespace:reference-data--CoordinateReferenceSystem:BoundProjected:EPSG::32039_EPSG::15851:",
            "VerticalCoordinateReferenceSystemID": "namespace:reference-data--CoordinateReferenceSystem:Vertical:EPSG::5714:",
            "persistableReferenceCrs": "{\"authCode\":{\"auth\":\"OSDU\",\"code\":\"32039079\"},\"lateBoundCRS\":{\"authCode\":{\"auth\":\"EPSG\",\"code\":\"32039\"},\"name\":\"NAD_1927_StatePlane_Texas_Central_FIPS_4203\",\"type\":\"LBC\",\"ver\":\"PE_10_9_1\",\"wkt\":\"PROJCS[\\\"NAD_1927_StatePlane_Texas_Central_FIPS_4203\\\",GEOGCS[\\\"GCS_North_American_1927\\\",DATUM[\\\"D_North_American_1927\\\",SPHEROID[\\\"Clarke_1866\\\",6378206.4,294.9786982]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],PROJECTION[\\\"Lambert_Conformal_Conic\\\"],PARAMETER[\\\"False_Easting\\\",2000000.0],PARAMETER[\\\"False_Northing\\\",0.0],PARAMETER[\\\"Central_Meridian\\\",-100.3333333333333],PARAMETER[\\\"Standard_Parallel_1\\\",30.11666666666667],PARAMETER[\\\"Standard_Parallel_2\\\",31.88333333333333],PARAMETER[\\\"Latitude_Of_Origin\\\",29.66666666666667],UNIT[\\\"Foot_US\\\",0.3048006096012192],AUTHORITY[\\\"EPSG\\\",32039]]\"},\"name\":\"NAD27 * OGP-Usa Conus / Texas CS27 Central zone [32039,15851]\",\"singleCT\":{\"authCode\":{\"auth\":\"EPSG\",\"code\":\"15851\"},\"name\":\"NAD_1927_To_WGS_1984_79_CONUS\",\"type\":\"ST\",\"ver\":\"PE_10_9_1\",\"wkt\":\"GEOGTRAN[\\\"NAD_1927_To_WGS_1984_79_CONUS\\\",GEOGCS[\\\"GCS_North_American_1927\\\",DATUM[\\\"D_North_American_1927\\\",SPHEROID[\\\"Clarke_1866\\\",6378206.4,294.9786982]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],GEOGCS[\\\"GCS_WGS_1984\\\",DATUM[\\\"D_WGS_1984\\\",SPHEROID[\\\"WGS_1984\\\",6378137.0,298.257223563]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],METHOD[\\\"NADCON\\\"],PARAMETER[\\\"Dataset_conus\\\",0.0],OPERATIONACCURACY[5.0],AUTHORITY[\\\"EPSG\\\",15851]]\"},\"type\":\"EBC\",\"ver\":\"PE_10_9_1\"}",
            "persistableReferenceVerticalCrs": "{\"authCode\":{\"auth\":\"EPSG\",\"code\":\"5714\"},\"name\":\"MSL_Height\",\"type\":\"LBC\",\"ver\":\"PE_10_9_1\",\"wkt\":\"VERTCS[\\\"MSL_Height\\\",VDATUM[\\\"Mean_Sea_Level\\\"],PARAMETER[\\\"Vertical_Shift\\\",0.0],PARAMETER[\\\"Direction\\\",1.0],UNIT[\\\"Meter\\\",1.0],AUTHORITY[\\\"EPSG\\\",5714]]\"}",
            "persistableReferenceUnitZ": "{\"abcd\":{\"a\":0.0,\"b\":1.0,\"c\":1.0,\"d\":0.0},\"symbol\":\"m\",\"baseMeasurement\":{\"ancestry\":\"L\",\"type\":\"UM\"},\"type\":\"UAD\"}",
            "features": [
              {
                "type": "AnyCrsFeature",
                "geometry": {
                  "type": "AnyCrsPoint",
                  "coordinates": [
                    868809.9399999961,
                    915863.0999999959,
                    -1141.113288
                  ]
                },
                "properties": {}
              }
            ]
          },
          "Wgs84Coordinates": {
            "type": "FeatureCollection",
            "features": [
              {
                "type": "Feature",
                "geometry": {
                  "type": "Point",
                  "coordinates": [
                    -103.98823788528102,
                    32.13380095986883,
                    -1141.113288
                  ]
                },
                "properties": {}
              }
            ]
          },
          "AppliedOperations": [
            "conversion from NAD_1927_StatePlane_Texas_Central_FIPS_4203 to GCS_North_American_1927; 1 points converted",
            "transformation GCS_North_American_1927 to GCS_WGS_1984 using NAD_1927_To_WGS_1984_79_CONUS; 1 points successfully transformed",
            "No unit conversion for Z-axis"
          ]
        },
        "Geometry": {
          "Shape": "namespace:reference-data--TargetShape:Point:"
        }
      },
      {
        "Name": "CP_SNudge (Katy Nov_USL_KF5.pet)",
        "Type": "namespace:reference-data--TargetType:unknown:",
        "Location": {
          "AsIngestedCoordinates": {
            "type": "AnyCrsFeatureCollection",
            "CoordinateReferenceSystemID": "namespace:reference-data--CoordinateReferenceSystem:BoundProjected:EPSG::32039_EPSG::15851:",
            "VerticalCoordinateReferenceSystemID": "namespace:reference-data--CoordinateReferenceSystem:Vertical:EPSG::5714:",
            "persistableReferenceCrs": "{\"authCode\":{\"auth\":\"OSDU\",\"code\":\"32039079\"},\"lateBoundCRS\":{\"authCode\":{\"auth\":\"EPSG\",\"code\":\"32039\"},\"name\":\"NAD_1927_StatePlane_Texas_Central_FIPS_4203\",\"type\":\"LBC\",\"ver\":\"PE_10_9_1\",\"wkt\":\"PROJCS[\\\"NAD_1927_StatePlane_Texas_Central_FIPS_4203\\\",GEOGCS[\\\"GCS_North_American_1927\\\",DATUM[\\\"D_North_American_1927\\\",SPHEROID[\\\"Clarke_1866\\\",6378206.4,294.9786982]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],PROJECTION[\\\"Lambert_Conformal_Conic\\\"],PARAMETER[\\\"False_Easting\\\",2000000.0],PARAMETER[\\\"False_Northing\\\",0.0],PARAMETER[\\\"Central_Meridian\\\",-100.3333333333333],PARAMETER[\\\"Standard_Parallel_1\\\",30.11666666666667],PARAMETER[\\\"Standard_Parallel_2\\\",31.88333333333333],PARAMETER[\\\"Latitude_Of_Origin\\\",29.66666666666667],UNIT[\\\"Foot_US\\\",0.3048006096012192],AUTHORITY[\\\"EPSG\\\",32039]]\"},\"name\":\"NAD27 * OGP-Usa Conus / Texas CS27 Central zone [32039,15851]\",\"singleCT\":{\"authCode\":{\"auth\":\"EPSG\",\"code\":\"15851\"},\"name\":\"NAD_1927_To_WGS_1984_79_CONUS\",\"type\":\"ST\",\"ver\":\"PE_10_9_1\",\"wkt\":\"GEOGTRAN[\\\"NAD_1927_To_WGS_1984_79_CONUS\\\",GEOGCS[\\\"GCS_North_American_1927\\\",DATUM[\\\"D_North_American_1927\\\",SPHEROID[\\\"Clarke_1866\\\",6378206.4,294.9786982]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],GEOGCS[\\\"GCS_WGS_1984\\\",DATUM[\\\"D_WGS_1984\\\",SPHEROID[\\\"WGS_1984\\\",6378137.0,298.257223563]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],METHOD[\\\"NADCON\\\"],PARAMETER[\\\"Dataset_conus\\\",0.0],OPERATIONACCURACY[5.0],AUTHORITY[\\\"EPSG\\\",15851]]\"},\"type\":\"EBC\",\"ver\":\"PE_10_9_1\"}",
            "persistableReferenceVerticalCrs": "{\"authCode\":{\"auth\":\"EPSG\",\"code\":\"5714\"},\"name\":\"MSL_Height\",\"type\":\"LBC\",\"ver\":\"PE_10_9_1\",\"wkt\":\"VERTCS[\\\"MSL_Height\\\",VDATUM[\\\"Mean_Sea_Level\\\"],PARAMETER[\\\"Vertical_Shift\\\",0.0],PARAMETER[\\\"Direction\\\",1.0],UNIT[\\\"Meter\\\",1.0],AUTHORITY[\\\"EPSG\\\",5714]]\"}",
            "persistableReferenceUnitZ": "{\"abcd\":{\"a\":0.0,\"b\":1.0,\"c\":1.0,\"d\":0.0},\"symbol\":\"m\",\"baseMeasurement\":{\"ancestry\":\"L\",\"type\":\"UM\"},\"type\":\"UAD\"}",
            "features": [
              {
                "type": "AnyCrsFeature",
                "geometry": {
                  "type": "AnyCrsPoint",
                  "coordinates": [
                    870602.7699999982,
                    912115.1999999942,
                    -399.800064
                  ]
                },
                "properties": {}
              }
            ]
          },
          "Wgs84Coordinates": {
            "type": "FeatureCollection",
            "features": [
              {
                "type": "Feature",
                "geometry": {
                  "type": "Point",
                  "coordinates": [
                    -103.98205262630643,
                    32.12366695084148,
                    -399.800064
                  ]
                },
                "properties": {}
              }
            ]
          },
          "AppliedOperations": [
            "conversion from NAD_1927_StatePlane_Texas_Central_FIPS_4203 to GCS_North_American_1927; 1 points converted",
            "transformation GCS_North_American_1927 to GCS_WGS_1984 using NAD_1927_To_WGS_1984_79_CONUS; 1 points successfully transformed",
            "No unit conversion for Z-axis"
          ]
        },
        "Geometry": {
          "Shape": "namespace:reference-data--TargetShape:Point:"
        }
      }
    ]
  }
}
```
</details>

## Rig

The Rig object holds the information on the rig that performed the operation on the Well. In this example, all the work
has been performed by one rig and the rig object can be found below.

<details>

<summary markdown="span">Rig Example Record</summary>

<OsduImportJSON>[Rig Example Record](./master-data/Rig.json)</OsduImportJSON>

```json
{
  "id": "osdu:master-data--Rig:3eb7eadb-439e-f0ed-918f-b8fbf091c75e",
  "kind": "osdu:wks:master-data--Rig:1.0.0",
  "version": 1635454817766,
  "legal": {
    "legaltags": [
      "slb-osdu-dev-sis-internal-hq-public-usa-dataset-1"
    ],
    "otherRelevantDataCountries": [
      "US"
    ]
  },
  "acl": {
    "viewers": [
      "data.default.viewers@slb-osdu-dev-sis-internal-hq.enterprisedata.cloud.slb-ds.com"
    ],
    "owners": [
      "data.default.viewers@slb-osdu-dev-sis-internal-hq.enterprisedata.cloud.slb-ds.com"
    ]
  },
  "data": {
    "ExistenceKind": "namespace:reference-data--ExistenceKind:planned:",
    "TypeRig": "namespace:reference-data--RigType:land:",
    "ExtensionProperties": {
      "YearEntService": 0.0,
      "Name": "DEF-Lower-Capacity",
      "IsOffshore": false,
      "NumDerricks": 0.0,
      "TypeDerrick": "namespace:reference-data--TypeDerrick:triple:",
      "HTDerrick": 7.62,
      "RatingHkld": 1556877.5653411748,
      "WTBlock": 244652.1888393275,
      "NumBlockLines": 0.0,
      "TypeDrawWorks": "namespace:reference-data--TypeDrawWorks:mechanical:",
      "RotSystem": "namespace:reference-data--RotSystem:coiledtubing:",
      "RatingTqRotSys": 61011.807674913,
      "NumBunks": 0.0,
      "BunksPerRoom": 0.0,
      "NumCranes": 0.0,
      "NumAnch": 0.0,
      "NumGuideTens": 0.0,
      "NumRiserTens": 0.0,
      "NumThrusters": 0.0,
      "Azimuthing": false
    }
  },
  "meta": [
    {
      "kind": "Unit",
      "name": "m",
      "persistableReference": "",
      "propertyNames": [
        "HTDerrick"
      ]
    },
    {
      "kind": "Unit",
      "name": "N",
      "persistableReference": "",
      "propertyNames": [
        "RatingHkld",
        "WTBlock"
      ]
    },
    {
      "kind": "Unit",
      "name": "J",
      "persistableReference": "",
      "propertyNames": [
        "RatingTqRotSys"
      ]
    }
  ]
}
```
</details>

## Risk

This object contains the risk or nonproductive time events that may be encountered while drilling this wellbore.
Information that are stored about a Risk are the start and end depths of the risk, it’s cause, consequences and
mitigation of that risk along with the severity and probability of that risk occurring. An example Risk record can be
found below.

<details>

<summary markdown="span">Risk Example Record</summary>

<OsduImportJSON>[Risk Example Record](./master-data/Risk.json)</OsduImportJSON>

```json
{
  "id": "namespace:master-data--Risk:537ec368-cef4-454b-a735-29ea839b0a75",
  "kind": "osdu:wks:master-data--Risk:1.0.0",
  "version": 1646080452191,
  "legal": {
    "legaltags": [
      "Example legaltags"
    ],
    "otherRelevantDataCountries": [
      "US"
    ]
  },
  "acl": {
    "viewers": [
      "someone@company.com"
    ],
    "owners": [
      "someone@company.com"
    ]
  },
  "data": {
    "ExistenceKind": "namespace:reference-data--ExistenceKind:planned:",
    "WellboreID": "namespace:master-data--Wellbore:bfa6c73d-4b12-4980-be91-80ce7cdb3291:1646080398012",
    "Preventions": [
      {
        "Name": "Unknown",
        "Description": "",
        "Status": "namespace:reference-data--RiskResponseStatus:Unknown:",
        "Responsibles": []
      }
    ],
    "ResidualSeverity": 3.0,
    "ResidualProbability": 1.0,
    "RiskCategoryID": "namespace:reference-data--RiskCategory:EquipmentFailure:",
    "RiskSubCategoryID": "namespace:reference-data--RiskSubCategory:HoistingEquipmentFailure:",
    "Name": "Top drive failure",
    "RiskStartDepth": 0.0,
    "RiskEndDepth": 0.0
  },
  "meta": [
    {
      "kind": "Unit",
      "name": "dimensionless",
      "persistableReference": "",
      "propertyNames": [
        "ResidualSeverity",
        "ResidualProbability"
      ]
    },
    {
      "kind": "Unit",
      "name": "m",
      "persistableReference": "",
      "propertyNames": [
        "RiskStartDepth",
        "RiskEndDepth"
      ]
    }
  ]
}
```
</details>

## SurveyProgram

The SurveyProgram object contains the SurveySections for this job. In this example there are 3 survey sections which
correspond to the 3 hole sections that form the objective of this drilling program. The information for these survey
sections, Start and End depths, Survey Company, Tool Type etc. can be seen at the example below.

<details>

<summary markdown="span">SurveyProgram Example Record</summary>

<OsduImportJSON>[SurveyProgram Example Record](./master-data/SurveyProgram.json)</OsduImportJSON>

```json
{
  "id": "osdu:master-data--SurveyProgram:sp_4b44b41a-6373-5373-8971-e16c99ec34f0",
  "kind": "osdu:wks:master-data--SurveyProgram:1.0.0",
  "version": 1635454828206,
  "legal": {
    "legaltags": [
      "slb-osdu-dev-sis-internal-hq-public-usa-dataset-1"
    ],
    "otherRelevantDataCountries": [
      "US"
    ]
  },
  "acl": {
    "viewers": [
      "data.default.viewers@slb-osdu-dev-sis-internal-hq.enterprisedata.cloud.slb-ds.com"
    ],
    "owners": [
      "data.default.viewers@slb-osdu-dev-sis-internal-hq.enterprisedata.cloud.slb-ds.com"
    ]
  },
  "data": {
    "ExistenceKind": "namespace:reference-data--ExistenceKind:planned:",
    "WellboreID": "namespace:master-data--Wellbore:bfa6c73d-4b12-4980-be91-80ce7cdb3291:1635454816654",
    "SurveySections": [
      {
        "Sequence": 1.0,
        "StartMeasuredDepth": 0.0,
        "EndMeasuredDepth": 3358.957180325152,
        "SurveyCompanyID": "namespace:master-data--Organisation:Schlumberger:",
        "SurveyToolName": "NAL_MWD_2.0_DEG",
        "SurveyToolTypeID": "namespace:reference-data--SurveyToolType:Unknown:",
        "IsOverwrite": false,
        "FrequencyMx": 30.48,
        "SurveySectionExistenceKind": "actual"
      }
    ]
  },
  "meta": [
    {
      "kind": "Unit",
      "name": "m",
      "persistableReference": "",
      "propertyNames": [
        "StartMeasuredDepth",
        "EndMeasuredDepth",
        "FrequencyMx"
      ]
    }
  ]
}
```
</details>

## WellboreArchitecture

This is a high-level object that ties the planned HoleSections and InstalledTubulars installed in a wellbore in a single
place. An example WellboreArchitecture file can be found below.

<details>

<summary markdown="span">WellboreArchitecture Example Record</summary>

<OsduImportJSON>[WellboreArchitecture Example Record](./master-data/WellboreArchitecture.json)</OsduImportJSON>

```json
{
  "id": "osdu:master-data--WellboreArchitecture:wa_bfa6c73d-4b12-4980-be91-80ce7cdb3291",
  "kind": "osdu:wks:master-data--WellboreArchitecture:1.0.0",
  "version": 1635454826101,
  "legal": {
    "legaltags": [
      "slb-osdu-dev-sis-internal-hq-public-usa-dataset-1"
    ],
    "otherRelevantDataCountries": [
      "US"
    ]
  },
  "acl": {
    "viewers": [
      "data.default.viewers@slb-osdu-dev-sis-internal-hq.enterprisedata.cloud.slb-ds.com"
    ],
    "owners": [
      "data.default.viewers@slb-osdu-dev-sis-internal-hq.enterprisedata.cloud.slb-ds.com"
    ]
  },
  "data": {
    "ExistenceKind": "namespace:reference-data--ExistenceKind:planned:",
    "WellboreID": "namespace:master-data--Wellbore:bfa6c73d-4b12-4980-be91-80ce7cdb3291:1635454816654",
    "HoleSectionIDs": [
      "namespace:master-data--HoleSection:341b6f97-8dc9-42bc-b825-0049d8753b51:1635454818831",
      "namespace:master-data--HoleSection:494566fd-8058-4f59-bae2-03953ac2707c:1635454821002",
      "namespace:master-data--HoleSection:da97410e-b8fb-447e-848b-dbe88ca442b3:1635454823310"
    ],
    "InstalledTubulars": []
  }
}
```
</details>

## WellboreMarkerSet

This object contains the markers that are of interest to the planned well path. In the worked example there are a total
of 12 markers defined which appear in the WellboreMarkerSet. 
An example WellboreMarkerSet can be found below.

<details>

<summary markdown="span">WellboreMarkerSet Example Record</summary>

<OsduImportJSON>[WellboreMarkerSet Example Record](./work-product-component/WellboreMarkerSet.json)</OsduImportJSON>

```json
{
  "id": "osdu:work-product-component--WellboreMarkerSet:019bf7c3-feb9-49e9-afb5-aa88a7175f3f",
  "kind": "osdu:wks:work-product-component--WellboreMarkerSet:1.1.0",
  "version": 1635454827754,
  "legal": {
    "legaltags": [
      "slb-osdu-dev-sis-internal-hq-public-usa-dataset-1"
    ],
    "otherRelevantDataCountries": [
      "US"
    ]
  },
  "acl": {
    "viewers": [
      "data.default.viewers@slb-osdu-dev-sis-internal-hq.enterprisedata.cloud.slb-ds.com"
    ],
    "owners": [
      "data.default.viewers@slb-osdu-dev-sis-internal-hq.enterprisedata.cloud.slb-ds.com"
    ]
  },
  "data": {
    "ExistenceKind": "namespace:reference-data--ExistenceKind:planned:",
    "WellboreID": "namespace:master-data--Wellbore:bfa6c73d-4b12-4980-be91-80ce7cdb3291:1635454816654",
    "Markers": [
      {
        "MarkerName": "Formation A",
        "MarkerSubSeaVerticalDepth": 243.84
      },
      {
        "MarkerName": "Formation B",
        "MarkerSubSeaVerticalDepth": 335.28000000000003
      },
      {
        "MarkerName": "Formation C",
        "MarkerSubSeaVerticalDepth": 457.20000000000005
      },
      {
        "MarkerName": "Formation D",
        "MarkerSubSeaVerticalDepth": 609.6
      },
      {
        "MarkerName": "Formation E",
        "MarkerSubSeaVerticalDepth": 762.0
      },
      {
        "MarkerName": "Formation F",
        "MarkerSubSeaVerticalDepth": 975.36
      },
      {
        "MarkerName": "Formation G",
        "MarkerSubSeaVerticalDepth": 1158.24
      },
      {
        "MarkerName": "Formation H",
        "MarkerSubSeaVerticalDepth": 1402.0800000000002
      },
      {
        "MarkerName": "Formation I",
        "MarkerSubSeaVerticalDepth": 1584.96
      },
      {
        "MarkerName": "Formation J",
        "MarkerSubSeaVerticalDepth": 1798.3200000000002
      },
      {
        "MarkerName": "Formation K",
        "MarkerSubSeaVerticalDepth": 2097.3288000000002
      },
      {
        "MarkerName": "Formation L",
        "MarkerSubSeaVerticalDepth": 2111.3496
      }
    ]
  },
  "meta": [
    {
      "kind": "Unit",
      "name": "m",
      "persistableReference": "",
      "propertyNames": [
        "MarkerSubSeaVerticalDepth"
      ]
    }
  ]
}
```
</details>

# SideCar objects

A new concept that this donation has introduced is the concept of “sidecar” entities. These are entities that extend the
definition of an existing entity in a specific functional area. In this donation 2 of these entities are introduced
WellPlanningWell and WellPlanningWellbore. The structure of WellPlanningWellbore is seen below and is available
from [here](../../../E-R/master-data/WellPlanningWellbore.1.0.0.md#3-table-of-wellplanningwellbore-data-properties-section-individualproperties)
. As you can see the properties that are added to the main object, Wellbore in this case, are WellPlanning specific. For
the purposes of writing data to this the Wellbore and WellPlanningWellbore should be treated as a single object and as
such the API that accompanies this donation does just that.

## WellPlanningWell

This object contains the WellPlanning specific information for a Well. In this case it is the additional data for the
Well (Geopolitical information and operator information) that is not available from the core OSDU Well object. The
worked example of this class can be found below.

<details>

<summary markdown="span">WellPlanningWell Example Record</summary>

<OsduImportJSON>[WellPlanningWell Example Record](./master-data/WellPlanningWell.json)</OsduImportJSON>

```json
{
  "id": "osdu:master-data--WellPlanningWell:wp_well_920c7e6d-1e9f-496d-ba4f-fe5bf5503d57",
  "kind": "osdu:wks:master-data--WellPlanningWell:1.0.0",
  "version": 1635454816060,
  "legal": {
    "legaltags": [
      "slb-osdu-dev-sis-internal-hq-public-usa-dataset-1"
    ],
    "otherRelevantDataCountries": [
      "US"
    ]
  },
  "acl": {
    "viewers": [
      "data.default.viewers@slb-osdu-dev-sis-internal-hq.enterprisedata.cloud.slb-ds.com"
    ],
    "owners": [
      "data.default.viewers@slb-osdu-dev-sis-internal-hq.enterprisedata.cloud.slb-ds.com"
    ]
  },
  "data": {
    "ExistenceKind": "namespace:reference-data--ExistenceKind:planned:",
    "Name": "Jorge_Well-01",
    "WellID": "namespace:master-data--Well:920c7e6d-1e9f-496d-ba4f-fe5bf5503d57:1635454815323",
    "TimeZone": "+00:00",
    "ExtensionProperties": {
      "Name": "Jorge_Well-01",
      "NameLegal": "Jorge_Well-01",
      "Field": "Big Field",
      "Country": "United States of America (the)",
      "Region": "Big Area",
      "TimeZone": "+00:00",
      "Operator": "Big Oil",
      "StatusWell": "namespace:reference-data--WellStatus:abandoned:",
      "PurposeWell": "namespace:reference-data--WellPurpose:unknown:",
      "FluidWell": "namespace:reference-data--WellFluid:oil:",
      "DirectionWell": "namespace:reference-data--WellDirection:huffnpuff:",
      "GroundElevation": 982.98,
      "WellDatum": [
        {
          "VerticalMeasurementID": "KB",
          "VerticalMeasurement": 9.144000000000005,
          "VerticalMeasurementPathID": "namespace:reference-data--VerticalMeasurementPath:Elevation:",
          "VerticalMeasurementDescription": "RKB"
        },
        {
          "VerticalMeasurementID": "SL",
          "VerticalMeasurementDescription": "Mean Sea Level"
        },
        {
          "VerticalMeasurementID": "GL",
          "VerticalMeasurement": 982.98,
          "VerticalMeasurementPathID": "namespace:reference-data--VerticalMeasurementPath:Elevation:",
          "VerticalMeasurementDescription": "Ground Level"
        }
      ],
      "WellLocation": [
        {
          "Coordinates": [
            {
              "y": 32.123457532416346,
              "x": -103.98126039256375
            }
          ]
        },
        {
          "Coordinates": [
            {
              "x": 870696.75,
              "y": 912081.0
            }
          ]
        },
        {
          "Coordinates": [
            {
              "y": 32.12358147091861,
              "x": -103.98174563044829
            }
          ]
        }
      ]
    }
  },
  "meta": [
    {
      "kind": "Unit",
      "name": "m",
      "persistableReference": "",
      "propertyNames": [
        "GroundElevation",
        "VerticalMeasurement"
      ]
    }
  ]
}
```
</details>

## WellPlanningWellbore

This object contains the WellPlanning specific information for a Wellbore. In this case it is the additional data for
the Wellbore that is not available from the core OSDU Well object. This includes links to the Definitive Trajectory,
SurveyProgram, Targets, WellboreGeometry and the PPFGDataset for the job. The worked example of this class can be found
below.

<details>

<summary markdown="span">WellPlanningWellbore Example Record</summary>

<OsduImportJSON>[WellPlanningWellbore Example Record](./master-data/WellPlanningWellbore.json)</OsduImportJSON>

```json
{
  "id": "osdu:master-data--WellPlanningWellbore:wp_wellbore_bfa6c73d-4b12-4980-be91-80ce7cdb3291",
  "kind": "osdu:wks:master-data--WellPlanningWellbore:1.0.0",
  "version": 1635454817166,
  "legal": {
    "legaltags": [
      "slb-osdu-dev-sis-internal-hq-public-usa-dataset-1"
    ],
    "otherRelevantDataCountries": [
      "US"
    ]
  },
  "acl": {
    "viewers": [
      "data.default.viewers@slb-osdu-dev-sis-internal-hq.enterprisedata.cloud.slb-ds.com"
    ],
    "owners": [
      "data.default.viewers@slb-osdu-dev-sis-internal-hq.enterprisedata.cloud.slb-ds.com"
    ]
  },
  "data": {
    "ExistenceKind": "namespace:reference-data--ExistenceKind:planned:",
    "WellboreID": "namespace:master-data--Wellbore:bfa6c73d-4b12-4980-be91-80ce7cdb3291:1635454816654",
    "WellPlanningWellID": "namespace:master-data--WellPlanningWell:wp_well_920c7e6d-1e9f-496d-ba4f-fe5bf5503d57:1635454816060",
    "SurveyProgramIDs": [
      "namespace:master-data--SurveyProgram:sp_4b44b41a-6373-5373-8971-e16c99ec34f0:1635454828206"
    ],
    "TargetID": "namespace:master-data--GeometricTargetSet:056af576-8040-4ef9-9c88-f933f02a753a:1635454828841",
    "WellboreMarkerSetID": "namespace:work-product-component--WellboreMarkerSet:019bf7c3-feb9-49e9-afb5-aa88a7175f3f:1635454827754",
    "PPFGDatasetID": "namespace:work-product-component--PPFGDataset:ppfg_bfa6c73d-4b12-4980-be91-80ce7cdb3291:1635454829421"
  }
}
```
</details>



