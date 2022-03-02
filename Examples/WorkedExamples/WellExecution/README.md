[[_TOC_]]

# Operations Report Worked Example
![Operations Report](Illustrations/Header.png)

# Typical Usage
An Operations report may be used as a daily report for drilling or well maintenance activities. 
In the case of a drilling report, the appropriate section for the day's activities would be populated.
![Typical Usage](Illustrations/Typical Usage.png)

# Fluids Report
A Fluids Report record is created for each fluid check performed during the period that the operations report covers.
This record contains information about the properties of the fluid including information on where and when and under 
what conditions the sample was taken.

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
