<a name="TOC"></a>

[[_TOC_]]
# Well Execution


## Operations Report Overview

### Example of an Operations Report
This is what a typical operations report might look like:
![Example of an Operations Report](Illustrations/OpsReportExample.png)

### Typical Usage

An Operations Report is primarily intended to be used as a daily report for drilling or well maintenance activities,
although it is flexible to use for any time duration and for other work activities beyond drilling or well maintenance.

![Typical Usage](Illustrations/Typical_Usage.png)

In the case of drilling or wellwork operations, the Operations Report would contain an entry at the main level along
with the appropriate sections that correspond to the day's activities.

An Operations Report may reference one or more wellbores but usually only a single well. 

> **_NOTE:_** Currently the model only allows for a single wellbore reference, and no well reference. This is expected to 
> be corrected in the next iteration of the model with the introduction of a Well Activity object linking a collection 
> of Operations Reports to a Well.

> **_NOTE:_** When the Operations Report object was initially created, there was a heavy focus on drilling activity. 
> Some of the object and property names are overly "drilling-centric" today - an oversight that is expected to be 
> addressed in future releases.

[Back to TOC](#TOC)

### What an Operations Report is NOT

An Operations Report is not the **_PLAN_** of operations for a particular scope of work. For this, use
WellActivityProgram.

An Operations Report is not intended to capture multiple days for a single well or activities that span across multiple
wells. An aggregation object (tentatively styled as "WellActivity") will be provided in a future release and may be used
for this purpose.

[Back to TOC](#TOC)

### Operations Report Elements

#### Top Level

Primarily for identifying the Start and End Date/Time for the report and relationships to other master objects. Some of
the "header" information on an Operations Report will be sourced from the corresponding Well or Wellbore object rather
than being stored in the Operations Report directly.

> **_NOTE:_** A number of the elements currently associated with the "Main" Ops Report element either need to be moved 
> to subordinate objects, or elevated to the future WellActivity object mentioned previously. Specifically, items 
> referencing the customer, stewarding company and team, total authorized costs and target days should be associated 
> with the WellActivity object.

##### Start Date Time
Start Date/Time for the report
```json
{
"data": {
   "StartDateTime": "2022-01-22T06:00:00.00Z"
 }
}
```

##### End Date Time
End Date/Time for the report
```json
{
"data": {
   "StartDateTime": "2022-01-22T06:00:00.00Z"
 }
}
```

##### Wellbore Object
```json
{
"data": {
   "WellboreID": "namespace:master-data--Wellbore:GSK:"
 }
}
```

##### Customer
```json
{
"data": {
   "Customer": "DC"
 }
}
```

##### Stewarding Company
```json
{
"data": {
   "StewardingCompany": "DC"
 }
}
```

##### Stewarding Company Team
```json
{
"data": {
   "StewardingCompanyTeam": "KMM"
 }
}
```

##### Total Cost
```json
{
"data": {
   "TotalCost": 32967
 }
}
```

##### Total Days
```json
{
"data": {
   "TotalDays": 5.98
 }
}
```

##### Total NPT
```json
{
"data": {
   "TotalNPT": 0.00
 }
}
```

##### Cost Day
```json
{
"data": {
   "CostDay": 2945
 }
}
```

##### Name
```json
{
"data": {
   "Name": "SDFN"
 }
}
```

```json
{
  "data": {
   "StartDateTime": "2022-01-22T06:00:00.00Z",
    "EndDateTime": "2022-01-23T00:00:00.00Z",
    "WellboreID": "namespace:master-data--Wellbore:GSK:",
    "Customer": "DC",
    "StewardingCompany": "DC",
    "StewardingCompanyTeam": "KMM",
    "TotalCost": 32967,
    "TotalDays": 5.98,
    "TotalNPT": 0.00,
    "CostDay": 2945,
    "Name": "SDFN"
  }
}
```

<details>

<summary markdown="span">"Main" JSON Schema Fragment Example</summary>

<OsduImportJSON>[OperationsReport:1.0.0 JSON, Full](master-data/OperationsReport.1.0.0.json#only.data)</OsduImportJSON>

```json
{
  "data": {
    "StartDateTime": "2022-01-22T06:00:00.00Z",
    "EndDateTime": "2022-02-23T00:00:00.00Z",
    "DrillActivity": [
      {
        "StartDateTime": "2022-01-22T06:00:00.00Z",
        "EndDateTime": "2022-01-22T08:00:00.00Z",
        "Duration": "2022-02-22T02:00:00.00Z",
        "ActivityCodeID": "partition-id:reference-data--ActivityCode:Safetymeeting_wa_sw_cs_cw_wcic:",
        "TypeActivityClassID": "partition-id:reference-data--DrillingActivityClassType:planned:",
        "ActivityOutcomeID": "partition-id:reference-data--ActivityOutcome:OK:",
        "ActivityOutcomeDetailID": "partition-id:reference-data--ActivityOutcomeDetail:success:",
        "IsProductive": true,
        "Comments": "Morning meetings - GSK morning meeting. Wellwork operations daily call. Watched Surfer safety video."
      },
      {
        "StartDateTime": "2022-01-22T08:00:00.00Z",
        "EndDateTime": "2022-01-22T10:45:00.00Z",
        "Duration": "2022-02-22T02:75:00.00Z",
        "ActivityCodeID": "partition-id:reference-data--ActivityCode:wait:",
        "IsProductive": true,
        "Comments": "Waited on surfer on other operations."
      },
      {
        "StartDateTime": "2022-01-22T10:45:00.00Z",
        "EndDateTime": "2022-01-22T11:30:00.00Z",
        "Duration": "2022-02-22T00:45:00.00Z",
        "ActivityCodeID": "partition-id:reference-data--ActivityCode:m_cw_wcic:",
        "IsProductive": true,
        "Comments": "Personnel transited from AA to CC via BB. "
      },
      {
        "StartDateTime": "2022-01-22T11:30:00.00Z",
        "EndDateTime": "2022-01-22T11:45:00.00Z",
        "Duration": "2022-02-22T00:15:00.00Z",
        "ActivityCodeID": "partition-id:reference-data--ActivityCode:Safetymeeting_wa_sw_cs_cw_wcic:",
        "IsProductive": true,
        "Comments": "Held tool box talk."
      },
      {
        "StartDateTime": "2022-01-22T11:45:00.00Z",
        "EndDateTime": "2022-01-22T15:45:00.00Z",
        "Duration": "2022-02-22T04:00:00.00Z",
        "ActivityCodeID": "partition-id:reference-data--ActivityCode:Makeupslicklinetoolstring_dr_ds_cs_cw_wcic:",
        "IsProductive": true,
        "Comments": "RU PCE on GSK. OilQuest hydraulic mast was used. SITP=350psi. PCP = 150psi. SCP=30psi. Pressure tested PCE with wellbore pressure, 350 psi. No leaks. Applied 4500psi on SCSSV with hydraulic hand pump. Allowed for 15 minutes, no pressure loss BHA to run 2.25 \" gauge cutter Tool OD Length (in) Rope socket (QLS) 1-1/2 \" 9 Roller Stem (QLS) 1-1/2 \" 60 Roller Stem (QLS) 1-1/2 \" 36 Knuckle joint (QLS) 1-1/2 \" 12 Spang jar (20 strokes) (QLS) 1-1/2 \" 72 (open) x/over 1-1/2 \" 6 2.25 \" GC (SR) 1-1/2 \" 9 Total length 204 in (17.0 ft)."
      },
      {
        "StartDateTime": "2022-01-22T15:45:00.00Z",
        "EndDateTime": "2022-01-22T16:45:00.00Z",
        "Duration": "2022-02-22T01:00:00.00Z",
        "ActivityCodeID": "partition-id:reference-data--ActivityCode:Runinslicklinetodepth_driftr_ds_cs_cw_wcic:",
        "IsProductive": true,
        "Comments": "RIH w/2.25\u201d gauge cutter to 1069 ft md/ 1000 ft wd. POOH due to time constraint. Target depth is F-Nipple at 7729 ft md. Secured well. Depressurized PCE. "
      },
      {
        "StartDateTime": "2022-01-22T16:45:00.00Z",
        "EndDateTime": "2022-01-22T18:00:00.00Z",
        "Duration": "2022-02-22T01:00:00.00Z",
        "ActivityCodeID": "partition-id:reference-data--ActivityCode:d_cw_wcic:",
        "IsProductive": true,
        "Comments": "Personnel transited from CC to AA via BB."
      },
      {
        "StartDateTime": "2022-01-22T18:00:00.00Z",
        "EndDateTime": "2022-01-22T06:00:00.00Z",
        "Duration": "2022-02-22T01:00:00.00Z",
        "ActivityCodeID": "partition-id:reference-data--ActivityCode:shutdown:",
        "IsProductive": true,
        "Comments": "Shutdown for night. "
      }
    ],
    "WellboreID": "partition-id:master-data--Wellbore:GSK:",
    "WellAlias": {
      "Identifier": "MN_ABC_2",
      "Description": "GSK",
      "Authority": "Producing KMM"
    },
    "WellboreAlias": [
      {
        "Identifier": "MN_ABC_2",
        "Description": "GSK",
        "Authority": "Producing KMM"
      }
    ],
    "StatusInfo": [
      {
        "StatusDateTime": "2022-01-22T06:00:00.00Z",
        "Summary24Hr": "RU PCE. RIH w/ 2.25 gauge cutter to 1069 ft md/ 1000 ft wd. POOH due to time constraint. Target depth is F-Nipple at 7729 ft md.",
        "Forecast24Hr": "Continue GSK well plug installation procedure.",
        "Rig": "Slickline Unit",
        "Engineer": "Well Ops Supervisor, XYZ OIL CORP, Harry, F, 1234"
      }
    ],
    "FluidsIDs": [
      "partition-id:master-data--FluidsReport:SomeUniqueFluidsReportID:"
    ],
    "PorePressure": [
      "partition-id:work-product-component--PPFGDataset:PPFGDataset-911bb71f-06ab-4deb-8e68-b8c9229dc76b:"
    ],
    "TimedComments": [
      {
        "Comment": "Example Comment",
        "CommentTime": "2022-02-13T09:13:15.55Z"
      }
    ],
    "CustomerId": "partition-id:master-data--Organisation:4:",
    "StewardingCompanyID": "partition-id:master-data--Organisation:2:",
    "StewardingCompanyTeamID": "partition-id:master-data--Organisation:3:",
    "Personnel": [
      {
        "OrganizationID": "partition-id:master-data--Organisation:1:",
        "HeadCount": 1,
        "TotalTime": 0.0,
        "ServiceType": "partition-id:reference-data--PersonnelServiceType:Supervision:",
        "Comments": "Harry - Days Offshore - 21 Service"
      },
      {
        "OrganizationID": "partition-id:master-data--Organisation:2:",
        "HeadCount": 4,
        "TotalTime": 0.0,
        "ServiceType": "partition-id:reference-data--PersonnelServiceType:Supervision:",
        "Comments": "Slickline - Days Offshore: 10"
      }
    ],
    "HSE": [
      {
        "Comments": "Safety Topic: Exercise"
      }
    ],
    "JobContact": [
      {
        "PhoneNumber": "1-222-555-7777",
        "RoleTypeID": "partition-id:reference-data--ContactRoleType:TechnicalSupport:",
        "Name": "Benson"
      },
      {
        "PhoneNumber": "1-222-555-8888",
        "RoleTypeID": "partition-id:reference-data--ContactRoleType:SeniorObserver:",
        "Name": "Stephen"
      }
    ],
    "CostDay": 2945,
    "Customer": "DC",
    "StewardingCompany": "DC",
    "StewardingCompanyTeam": "KMM",
    "Forecast24Hr": "Continue GSK well plug installation procedure",
    "TotalCost": 32967,
    "TotalDays": 5.98,
    "TotalNPT": 0.0,
    "Name": "SDFN"
  }
}
```
</details>

[Back to TOC](#TOC)

#### Status Info

Status Info contains information related to the overall period that the report covers. Start and end depths, report
summary and anticipated activity for the next report period, personnel counts and key contacts, and other status summary
information goes here.

```json
{
"data": {
"StatusInfo": 
{
    "StatusDateTime": "2022-01-22T06:00:00.00Z",
    "Summary24Hr": "RU PCE. RIH w/ 2.25 gauge cutter to 1069 ft md/ 1000 ft wd. POOH due to time constraint. Target depth is F-Nipple at 7729 ft md.",
    "Forecast24Hr": "Continue GSK well plug installation procedure.",
    "Rig": "Slickline Unit",
    "Engineer": "Well Ops Supervisor, XYZ OIL CORP, Harry, F, 1234"
 }
}
}
```

<details>

<summary markdown="span"><code>StatusInfo</code> for <code>Rig</code> = Slickline Unit JSON Schema Fragment Example</summary>

<OsduImportJSON>[OperationsReport:1.0.0 JSON, Full](master-data/OperationsReport.1.0.0.json#only.data.StatusInfo)</OsduImportJSON>

```json
{
  "data": {
    "StatusInfo": [
      {
        "StatusDateTime": "2022-01-22T06:00:00.00Z",
        "Summary24Hr": "RU PCE. RIH w/ 2.25 gauge cutter to 1069 ft md/ 1000 ft wd. POOH due to time constraint. Target depth is F-Nipple at 7729 ft md.",
        "Forecast24Hr": "Continue GSK well plug installation procedure.",
        "Rig": "Slickline Unit",
        "Engineer": "Well Ops Supervisor, XYZ OIL CORP, Harry, F, 1234"
      }
    ]
  }
}
```
</details>


[Back to TOC](#TOC)

#### Drill Activity

Most operations reports will have an associated "time log" that details specific activities with the start and end time,
duration, and a narrative text comment. These activities may also have metadata related to depths, proprietary activity
codes, and flags for whether an activity was on the critical path and whether it was considered productive or
non-productive.

The Drill Activity object also has other properties that are particularly relevant to drilling operations, but this
object is definitely NOT restricted to just drilling operations.

> **_NOTE:_** Proprietary activity codes specific to a given operator may be cross-referenced to individual activity 
> entries using the ProprietaryActivityCode object.

```json
{
"data": {
"DrillActivity": [
{
        "StartDateTime": "2022-01-22T06:00:00.00Z",
        "EndDateTime": "2022-01-22T08:00:00.00Z",
        "Duration": "2022-02-22T02:00:00.00Z",
        "ActivityCodeID": "partition_id:reference-data--ActivityCode:Safetymeeting_wa_sw_cs_cw_wcic:",
        "TypeActivityClassID": "namespace:reference-data--DrillingActivityClassType:planned:",
        "ActivityOutcomeID": "namespace:reference-data--ActivityOutcome:OK:",
        "ActivityOutcomeDetailID": "namespace:reference-data--ActivityOutcomeDetail:success:",
        "IsProductive": true,
        "Comments": "Morning meetings - GSK morning meeting. Wellwork operations daily call. Watched Surfer safety video."
      },
      {
        "StartDateTime": "2022-01-22T08:00:00.00Z",
        "EndDateTime": "2022-01-22T10:45:00.00Z",
        "Duration": "2022-02-22T02:75:00.00Z",
        "ActivityCodeID": "partition_id:reference-data--ActivityCode:m_cw_wcic:",
        "IsProductive": true,
        "Comments": "Waited on surfer on other operations."
     },
     {
        "StartDateTime": "2022-01-22T10:45:00.00Z",
        "EndDateTime": "2022-01-22T11:30:00.00Z",
        "Duration": "2022-02-22T00:45:00.00Z",
        "ActivityCodeID": "partition_id:reference-data--ActivityCode:m_cw_wcic:",
        "IsProductive": true,
        "Comments": "Personnel transited from AA to CC via BB. "
     },
     {
      "StartDateTime": "2022-01-22T11:30:00.00Z",
      "EndDateTime": "2022-01-22T11:45:00.00Z",
      "Duration": "2022-02-22T00:15:00.00Z",
      "ActivityCodeID": "partition_id:reference-data--ActivityCode:Safetymeeting_wa_sw_cs_cw_wcic:",
      "IsProductive": true,
      "Comments": "Held tool box talk. "
   },
   {
      "StartDateTime": "2022-01-22T11:45:00.00Z",
      "EndDateTime": "2022-01-22T15:45:00.00Z",
      "Duration": "2022-02-22T04:00:00.00Z",
      "ActivityCodeID": "partition_id:reference-data--ActivityCode:Makeupslicklinetoolstring_dr_ds_cs_cw_wcic:",
      "IsProductive": true,
      "Comments": "RU PCE on GSK. OilQuest hydraulic mast was used. SITP=350psi. PCP = 150psi. SCP=30psi. Pressure tested PCE with wellbore pressure, 350 psi. No leaks. Applied 4500psi on SCSSV with hydraulic hand pump. Allowed for 15 minutes, no pressure loss BHA to run 2.25 \" gauge cutter Tool OD Length (in) Rope socket (QLS) 1-1/2 \" 9 Roller Stem (QLS) 1-1/2 \" 60 Roller Stem (QLS) 1-1/2 \" 36 Knuckle joint (QLS) 1-1/2 \" 12 Spang jar (20 strokes) (QLS) 1-1/2 \" 72 (open) x/over 1-1/2 \" 6 2.25 \" GC (SR) 1-1/2 \" 9 Total length 204 in (17.0 ft)."
   },
   {
      "StartDateTime": "2022-01-22T15:45:00.00Z",
      "EndDateTime": "2022-01-22T16:45:00.00Z",
      "Duration": "2022-02-22T01:00:00.00Z",
      "ActivityCodeID": "partition_id:reference-data--ActivityCode:Runinslicklinetodepth_driftr_ds_cs_cw_wcic:",
      "IsProductive": true,
      "Comments": "RIH w/2.25” gauge cutter to 1069 ft md/ 1000 ft wd. POOH due to time constraint. Target depth is F-Nipple at 7729 ft md. Secured well. Depressurized PCE. "
   },
   {
      "StartDateTime": "2022-01-22T16:45:00.00Z",
      "EndDateTime": "2022-01-22T18:00:00.00Z",
      "Duration": "2022-02-22T01:00:00.00Z",
      "ActivityCodeID": "partition_id:reference-data--ActivityCode:m_cw_wcic:",
      "IsProductive": true,
      "Comments": "Personnel transited from CC to AA via BB."
   },
   {
      "StartDateTime": "2022-01-22T18:00:00.00Z",
      "EndDateTime": "2022-01-22T06:00:00.00Z",
      "Duration": "2022-02-22T01:00:00.00Z",
      "ActivityCodeID": "partition_id:reference-data--ActivityCode:cnds_cw_wcic:",
      "IsProductive": true,
      "Comments": "Shutdown for night. "
   }
],
}
}
```

<details>

<summary markdown="span">Listing of All <code>DrillActivity</code> JSON Schema Fragment Example</summary>

<OsduImportJSON>[OperationsReport:1.0.0 JSON, Full](master-data/OperationsReport.1.0.0.json#only.data.DrillActivity)</OsduImportJSON>

```json
{
  "data": {
    "DrillActivity": [
      {
        "StartDateTime": "2022-01-22T06:00:00.00Z",
        "EndDateTime": "2022-01-22T08:00:00.00Z",
        "Duration": "2022-02-22T02:00:00.00Z",
        "ActivityCodeID": "partition-id:reference-data--ActivityCode:Safetymeeting_wa_sw_cs_cw_wcic:",
        "TypeActivityClassID": "partition-id:reference-data--DrillingActivityClassType:planned:",
        "ActivityOutcomeID": "partition-id:reference-data--ActivityOutcome:OK:",
        "ActivityOutcomeDetailID": "partition-id:reference-data--ActivityOutcomeDetail:success:",
        "IsProductive": true,
        "Comments": "Morning meetings - GSK morning meeting. Wellwork operations daily call. Watched Surfer safety video."
      },
      {
        "StartDateTime": "2022-01-22T08:00:00.00Z",
        "EndDateTime": "2022-01-22T10:45:00.00Z",
        "Duration": "2022-02-22T02:75:00.00Z",
        "ActivityCodeID": "partition-id:reference-data--ActivityCode:wait:",
        "IsProductive": true,
        "Comments": "Waited on surfer on other operations."
      },
      {
        "StartDateTime": "2022-01-22T10:45:00.00Z",
        "EndDateTime": "2022-01-22T11:30:00.00Z",
        "Duration": "2022-02-22T00:45:00.00Z",
        "ActivityCodeID": "partition-id:reference-data--ActivityCode:m_cw_wcic:",
        "IsProductive": true,
        "Comments": "Personnel transited from AA to CC via BB. "
      },
      {
        "StartDateTime": "2022-01-22T11:30:00.00Z",
        "EndDateTime": "2022-01-22T11:45:00.00Z",
        "Duration": "2022-02-22T00:15:00.00Z",
        "ActivityCodeID": "partition-id:reference-data--ActivityCode:Safetymeeting_wa_sw_cs_cw_wcic:",
        "IsProductive": true,
        "Comments": "Held tool box talk."
      },
      {
        "StartDateTime": "2022-01-22T11:45:00.00Z",
        "EndDateTime": "2022-01-22T15:45:00.00Z",
        "Duration": "2022-02-22T04:00:00.00Z",
        "ActivityCodeID": "partition-id:reference-data--ActivityCode:Makeupslicklinetoolstring_dr_ds_cs_cw_wcic:",
        "IsProductive": true,
        "Comments": "RU PCE on GSK. OilQuest hydraulic mast was used. SITP=350psi. PCP = 150psi. SCP=30psi. Pressure tested PCE with wellbore pressure, 350 psi. No leaks. Applied 4500psi on SCSSV with hydraulic hand pump. Allowed for 15 minutes, no pressure loss BHA to run 2.25 \" gauge cutter Tool OD Length (in) Rope socket (QLS) 1-1/2 \" 9 Roller Stem (QLS) 1-1/2 \" 60 Roller Stem (QLS) 1-1/2 \" 36 Knuckle joint (QLS) 1-1/2 \" 12 Spang jar (20 strokes) (QLS) 1-1/2 \" 72 (open) x/over 1-1/2 \" 6 2.25 \" GC (SR) 1-1/2 \" 9 Total length 204 in (17.0 ft)."
      },
      {
        "StartDateTime": "2022-01-22T15:45:00.00Z",
        "EndDateTime": "2022-01-22T16:45:00.00Z",
        "Duration": "2022-02-22T01:00:00.00Z",
        "ActivityCodeID": "partition-id:reference-data--ActivityCode:Runinslicklinetodepth_driftr_ds_cs_cw_wcic:",
        "IsProductive": true,
        "Comments": "RIH w/2.25\u201d gauge cutter to 1069 ft md/ 1000 ft wd. POOH due to time constraint. Target depth is F-Nipple at 7729 ft md. Secured well. Depressurized PCE. "
      },
      {
        "StartDateTime": "2022-01-22T16:45:00.00Z",
        "EndDateTime": "2022-01-22T18:00:00.00Z",
        "Duration": "2022-02-22T01:00:00.00Z",
        "ActivityCodeID": "partition-id:reference-data--ActivityCode:d_cw_wcic:",
        "IsProductive": true,
        "Comments": "Personnel transited from CC to AA via BB."
      },
      {
        "StartDateTime": "2022-01-22T18:00:00.00Z",
        "EndDateTime": "2022-01-22T06:00:00.00Z",
        "Duration": "2022-02-22T01:00:00.00Z",
        "ActivityCodeID": "partition-id:reference-data--ActivityCode:shutdown:",
        "IsProductive": true,
        "Comments": "Shutdown for night. "
      }
    ]
  }
}
```
</details>

<details>

<summary markdown="span"><code>DrillActivity</code> for <code>ActivityCodeID</code> = Runinslicklinetodepth_driftr_ds_cs_cw_wcic JSON Schema Fragment Example</summary>

<OsduImportJSON>[OperationsReport:1.0.0 JSON, Full](master-data/OperationsReport.1.0.0.json#only.data.DrillActivity[5])</OsduImportJSON>

```json
{
  "data": {
    "DrillActivity": [
      {
        "StartDateTime": "2022-01-22T15:45:00.00Z",
        "EndDateTime": "2022-01-22T16:45:00.00Z",
        "Duration": "2022-02-22T01:00:00.00Z",
        "ActivityCodeID": "partition-id:reference-data--ActivityCode:Runinslicklinetodepth_driftr_ds_cs_cw_wcic:",
        "IsProductive": true,
        "Comments": "RIH w/2.25\u201d gauge cutter to 1069 ft md/ 1000 ft wd. POOH due to time constraint. Target depth is F-Nipple at 7729 ft md. Secured well. Depressurized PCE. "
      }
    ]
  }
}
```
</details>



[Back to TOC](#TOC)

#### Timed Comment

The Timed Comment object is included to allow capture of comments at specific times during the reporting period. This is
NOT intended to be used as a replacement for the operations report's time log (Drill Activity) object.

[Back to TOC](#TOC)

#### Bit Record

On days, where one or more bits are run, the Bit Record object may be used to capture details of the bit run and the
IADC dull grading codes.

[Back to TOC](#TOC)

#### Weather

A common aspect of the Operations Report is capturing details of the weather conditions as this may have significant
impact on operations and safety. The Weather object is used to capture details related to the current weather conditions
at report time.

[Back to TOC](#TOC)

#### Personnel

While high-level personnel data is captured on the StatusInfo object, some organizations may need to report personnel
headcounts and hours by organization or by service type. The Personnel object allows for this more detailed capture of
personnel info.

```json
{
"data": {
"Personnel": [
      {
        "OrganizationID": "namespace:master-data--Organisation:1:",
        "HeadCount": 1,
        "TotalTime": 0.00,
        "ServiceType": "namespace:reference-data--PersonnelServiceType:Supervision:",
        "Comments": "Harry - Days Offshore - 21 Service"
      },
      {
        "OrganizationID": "namespace:master-data--Organisation:2:",
        "HeadCount": 4,
        "TotalTime": 0.00,
        "ServiceType": "namespace:reference-data--PersonnelServiceType:Supervision:",
        "Comments": "Slickline - Days Offshore: 10"
      }
    ],
}
}
```

<details>

<summary markdown="span"><code>Personnel</code> data as captured in Status Info JSON Schema Fragment Example</summary>

<OsduImportJSON>[OperationsReport:1.0.0 JSON, Full](master-data/OperationsReport.1.0.0.json#only.data.Personnel)</OsduImportJSON>

```json
{
  "data": {
    "Personnel": [
      {
        "OrganizationID": "partition-id:master-data--Organisation:1:",
        "HeadCount": 1,
        "TotalTime": 0.0,
        "ServiceType": "partition-id:reference-data--PersonnelServiceType:Supervision:",
        "Comments": "Harry - Days Offshore - 21 Service"
      },
      {
        "OrganizationID": "partition-id:master-data--Organisation:2:",
        "HeadCount": 4,
        "TotalTime": 0.0,
        "ServiceType": "partition-id:reference-data--PersonnelServiceType:Supervision:",
        "Comments": "Slickline - Days Offshore: 10"
      }
    ]
  }
}
```
</details>

[Back to TOC](#TOC)

#### Job Contact

Some organizations capture contact information for key personnel on site and include this detail on an Operations Report
so that the information is on hand should these contacts need to be reached by phone or email. This information may be
captured in the Job Contact object.

 ```json
{
"data": {
"JobContact": [
      {
        "PhoneNumber": "1-222-555-7777",
        "RoleTypeID": "namespace:reference-data--ContactRoleType:Well Operations Supt:",
        "Name": "Benson"
      },
      {
        "PhoneNumber": "1-222-555-8888",
        "RoleTypeID": "namespace:reference-data--ContactRoleType:Wells Engineer:",
        "Name": "Stephen"
      }
    ],
}
}
```

<details>

<summary markdown="span"><code>JobContact</code> information for Key Personnel On Site JSON Schema Fragment Example</summary>

<OsduImportJSON>[OperationsReport:1.0.0 JSON, Full](master-data/OperationsReport.1.0.0.json#only.data.JobContact)</OsduImportJSON>

```json
{
  "data": {
    "JobContact": [
      {
        "PhoneNumber": "1-222-555-7777",
        "RoleTypeID": "partition-id:reference-data--ContactRoleType:TechnicalSupport:",
        "Name": "Benson"
      },
      {
        "PhoneNumber": "1-222-555-8888",
        "RoleTypeID": "partition-id:reference-data--ContactRoleType:SeniorObserver:",
        "Name": "Stephen"
      }
    ]
  }
}
```
</details>

[Back to TOC](#TOC)

#### Mud Volume

On a drilling operation, it is important to keep track of mud volumes in order to identify downhole problems and to
maintain sufficient mud on hand to react in the case of emergencies. The Mud Volume object provides the ability to
report the mud volumes for the reporting period.

[Back to TOC](#TOC)

#### Mud Losses

From a material balance perspective, it is important to know where losses are occurring in the mud system. This is
captured in the Mud Losses object.

[Back to TOC](#TOC)

#### Pump Operation

Mud Pump operational parameters are recorded in the Pump Operation object.

[Back to TOC](#TOC)

#### Gas Reading

Gas Readings provide an indication of hydrocarbons from the reservoir as drilling operations progress. The Gas Reading
object is where these are recorded.

[Back to TOC](#TOC)

#### Inventory

The Inventory object is used to track consumables on location for an operation.

[Back to TOC](#TOC)

#### Cost

The Cost object is used to capture daily one-off and recurring costs for an operation.

[Back to TOC](#TOC)

#### HSE (Health, Safety and Environment)

The HSE object is used to track key safety statistics, operating pressures, and inspection and safety meeting dates. It
is used to track Incident Free days, but is NOT for capturing details of a safety incident; for this, the Incident
object should be used.

```json
{
"data": {
"HSE": [
      {
        "Comments": "Safety Topic: Exercise",
      }
    ],
}
}
```

<details>

<summary markdown="span"><code>HSE</code> related to Safety Topic: Exercise JSON Schema Fragment Example</summary>

<OsduImportJSON>[OperationsReport:1.0.0 JSON, Full](master-data/OperationsReport.1.0.0.json#only.data.HSE)</OsduImportJSON>

```json
{
  "data": {
    "HSE": [
      {
        "Comments": "Safety Topic: Exercise"
      }
    ]
  }
}
```
</details>

[Back to TOC](#TOC)

#### Incident

The Incident object should be used to capture the details of any safety or operational incident that occurs during the
reporting period.

[Back to TOC](#TOC)

#### Well Alias

This object may be relocated to be with the Well object in a future release.
```json
{
"data": {
    "WellAlias": {
      "Identifier": "MN_ABC_2",
      "Description": "GSK",
      "Authority": "Mobil Producing KMM"
    },
  }
}
```    

<details>

<summary markdown="span"><code>WellAlias.Identifier</code> = MN_ABC_2 JSON Schema Fragment Example</summary>

<OsduImportJSON>[OperationsReport:1.0.0 JSON, Full](master-data/OperationsReport.1.0.0.json#only.data.WellAlias)</OsduImportJSON>

```json
{
  "data": {
    "WellAlias": {
      "Identifier": "MN_ABC_2",
      "Description": "GSK",
      "Authority": "Producing KMM"
    }
  }
}
```
</details>

[Back to TOC](#TOC)

#### Wellbore Alias

This object may be relocated to be with the Wellbore object in a future release.

```json
{
"data": {
    "WellboreAlias": [
      {
        "Identifier": "MN_ABC_2.1",
        "Description": "GSK",
        "Authority": "Mobil Producing KMM"
      }
  }
}
```

<details>

<summary markdown="span"><code>WellboreAlias.Identifier</code> = MN_ABC_2.1 JSON Schema Fragment Example</summary>

<OsduImportJSON>[OperationsReport:1.0.0 JSON, Full](master-data/OperationsReport.1.0.0.json#only.data.WellboreAlias)</OsduImportJSON>

```json
{
  "data": {
    "WellboreAlias": [
      {
        "Identifier": "MN_ABC_2",
        "Description": "GSK",
        "Authority": "Producing KMM"
      }
    ]
  }
}
```
</details>

[Back to TOC](#TOC)

### Other Elements Referenced by Operations Report

#### Fluids Report

A Fluids Report record is created for each fluid check performed during the period that the operations report covers.
This record contains information about the properties of the fluid including information on where and when and under 
what conditions the sample was taken.

<details>

<summary markdown="span"><code>master-data--FluidsReport:1.0.0</code> with <code>data.Fluid[].BrandName</code> Property Example Record</summary>

<OsduImportJSON>[`master-data--FluidsReport:1.1.0` with `data.Fluid[].BrandName` Property, Full](./master-data/FluidsReport.1.1.0.json#only.data.Fluid[0].BrandName)</OsduImportJSON>

```json
{
  "data": {
    "Fluid": {
      "BrandName": "Supply Company Magic Mud"
    }
  }
}
```
</details>

[Back to TOC](#TOC)

## BHARun Worked Example
The following is an example of BHARun:
  
<details>

<summary markdown="span"><code>master-data--BHARun:1.0.0</code> with <code>data.HoleSectionID</code> relationship Example Record</summary>

<OsduImportJSON>[`master-data--BHARun:1.0.0` with `data.HoleSectionID` relationship, Full](./master-data/BHARun-with-HoleSection.json#only.data.HoleSectionID)</OsduImportJSON>

```json
{
  "data": {
    "HoleSectionID": "namespace:master-data--HoleSection:da97410e-b8fb-447e-848b-dbe88ca442b3:1646080410496"
  }
}
```
</details>



[Back to TOC](#TOC)
