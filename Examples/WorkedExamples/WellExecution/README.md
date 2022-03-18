<a name="TOC"></a>

[[_TOC_]]

# Operations Report Overview

## Example of an Operations Report
This is what a typical operations report might look like:
![Example of an Operations Report](Illustrations/OpsReportExample.png)

# Typical Usage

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

## What an Operations Report is NOT

An Operations Report is not the **_PLAN_** of operations for a particular scope of work. For this, use
WellActivityProgram.

An Operations Report is not intended to capture multiple days for a single well or activities that span across multiple
wells. An aggregation object (tentatively styled as "WellActivity") will be provided in a future release and may be used
for this purpose.

[Back to TOC](#TOC)

# Operations Report Elements

## Main

Primarily for identifying the Start and End Date/Time for the report and relationships to other master objects. Some of
the "header" information on an Operations Report will be sourced from the corresponding Well or Wellbore object rather
than being stored in the Operations Report directly.

> **_NOTE:_** A number of the elements currently associated with the "Main" Ops Report element either need to be moved 
> to subordinate objects, or elevated to the future WellActivity object mentioned previously. Specifically, items 
> referencing the customer, stewarding company and team, total authorized costs and target days should be associated 
> with the WellActivity object.

[Back to TOC](#TOC)

## Status Info

Status Info contains information related to the overall period that the report covers. Start and end depths, report
summary and anticipated activity for the next report period, personnel counts and key contacts, and other status summary
information goes here.

[Back to TOC](#TOC)

## Drill Activity

Most operations reports will have an associated "time log" that details specific activities with the start and end time,
duration, and a narrative text comment. These activities may also have metadata related to depths, proprietary activity
codes, and flags for whether an activity was on the critical path and whether it was considered productive or
non-productive.

The Drill Activity object also has other properties that are particularly relevant to drilling operations, but this
object is definitely NOT restricted to just drilling operations.

> **_NOTE:_** Proprietary activity codes specific to a given operator may be cross-referenced to individual activity 
> entries using the ProprietaryActivityCode object.

[Back to TOC](#TOC)

## Timed Comment

The Timed Comment object is included to allow capture of comments at specific times during the reporting period. This is
NOT intended to be used as a replacement for the operations report's time log (Drill Activity) object.

[Back to TOC](#TOC)

## Bit Record

On days, where one or more bits are run, the Bit Record object may be used to capture details of the bit run and the
IADC dull grading codes.

[Back to TOC](#TOC)

## Weather

A common aspect of the Operations Report is capturing details of the weather conditions as this may have significant
impact on operations and safety. The Weather object is used to capture details related to the current weather conditions
at report time.

[Back to TOC](#TOC)

## Personnel

While high-level personnel data is captured on the StatusInfo object, some organizations may need to report personnel
headcounts and hours by organization or by service type. The Personnel object allows for this more detailed capture of
personnel info.

[Back to TOC](#TOC)

## Job Contact

Some organizations capture contact information for key personnel on site and include this detail on an Operations Report
so that the information is on hand should these contacts need to be reached by phone or email. This information may be
captured in the Job Contact object.

[Back to TOC](#TOC)

## Mud Volume

On a drilling operation, it is important to keep track of mud volumes in order to identify downhole problems and to
maintain sufficient mud on hand to react in the case of emergencies. The Mud Volume object provides the ability to
report the mud volumes for the reporting period.

[Back to TOC](#TOC)

## Mud Losses

From a material balance perspective, it is important to know where losses are occurring in the mud system. This is
captured in the Mud Losses object.

[Back to TOC](#TOC)

## Pump Operation

Mud Pump operational parameters are recorded in the Pump Operation object.

[Back to TOC](#TOC)

## Gas Reading

Gas Readings provide an indication of hydrocarbons from the reservoir as drilling operations progress. The Gas Reading
object is where these are recorded.

[Back to TOC](#TOC)

## Inventory

The Inventory object is used to track consumables on location for an operation.

[Back to TOC](#TOC)

## Cost

The Cost object is used to capture daily one-off and recurring costs for an operation.

[Back to TOC](#TOC)

## HSE (Health, Safety and Environment)

The HSE object is used to track key safety statistics, operating pressures, and inspection and safety meeting dates. It
is used to track Incident Free days, but is NOT for capturing details of a safety incident; for this, the Incident
object should be used.

[Back to TOC](#TOC)

## Incident

The Incident object should be used to capture the details of any safety or operational incident that occurs during the
reporting period.

[Back to TOC](#TOC)

## Well Alias

This object may be relocated to be with the Well object in a future release.

[Back to TOC](#TOC)

## Wellbore Alias

This object may be relocated to be with the Wellbore object in a future release.

[Back to TOC](#TOC)

# Other Elements Referenced by Operations Report

## Fluids Report

A Fluids Report record is created for each fluid check performed during the period that the operations report covers.
This record contains information about the properties of the fluid including information on where and when and under 
what conditions the sample was taken.

[Back to TOC](#TOC)

# Worked Examples
For examples of how these objects are represented within OSDU, here are some populated examples:
  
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

- OperationsReport:1.0.0 - [(will be provided in a later milestone)](./master-data/OperationsReport.1.0.0.json)

[Back to TOC](#TOC)
