<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# Reservoir Simulation Run <br> [Status: Accepted]
The Reservoir Simulation Run Activity Template captures both relevant computation details of the simulation run, and business data resulting from the Reservoir Simulation run.

* Record ID: `{{NAMESPACE}}:master-data--ActivityTemplate:ReservoirManagement--ReservoirSimulationRun.1`
* Record Version: `1`
* Status: `PUBLISHED`
* First deployed with milestone M26, tag v0.29
* Governance Authorities: OSDU
* Schema Kind: `osdu:wks:master-data--ActivityTemplate:1.1.0`
* Link to &rarr; [Authoring Schema ActivityTemplate.1.1.0.json](../../../Authoring/master-data/ActivityTemplate.1.1.0.json)
* Link to &rarr; [Generated Schema ActivityTemplate.1.1.0.json](../../../Generated/master-data/ActivityTemplate.1.1.0.json)
* Link to &rarr; [Community Schema Registration Resource ActivityTemplate.1.1.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/blob/master/SchemaRegistrationResources/shared-schemas/osdu/master-data/ActivityTemplate.1.1.0.json?ref_type=heads)


[Back to Overview README](../../../E-R/README.md) --- [Back to TOC](#TOC)

---

# Overview Diagram of this Activity Template

![overview diagram](../_diagrams/Subsurface.ReservoirManagement/ReservoirSimulationRun.drawio.png)

**Note:** This diagram is for informational purposes only. For complete details, please refer to the [tables below](#input-and-output-parameters-and-default-values-of-this-activity-template) and the [Activity Template documentation](https://community.opengroup.org/osdu/data/data-definitions/-/blob/master/Examples/WorkedExamples/Activity/README.md). Where arrays of parameters are permitted, the number (or length) of parameter arrays (e.g., index or indices: 0, 1, 2) **must match**. Refer to [Parameter Array Index and Indices Usage](#parameter-array-index-and-indices-usage).

[Back to Overview README](../../../E-R/README.md) --- [Back to TOC](#TOC)

---

# Input and Output Parameters, and Default values of this Activity Template
Notes:
* Default values can be overwritten by the user
* When "Minimum Occurrence" = `1` that means it is a required property. 
* Infinity is represented by a `-1`
* Parameters can have either a `UnitQuantity` or a PWLS `PropertyType`


## 1. Table of Input Parameters


| Parameter Name                           | Parameter Kind | Description                                                                                                                                                                                                                                                                          | Default Value | Data Object Content Type                                      | Unit Quantity    | PWLS Property Name | Minimum Occurrence [Required] | Maximum Occurrence |
|------------------------------------------|----------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------|---------------------------------------------------------------|------------------|--------------------|-------------------------------|--------------------|
| `ReservoirModelScenarioID`               | DataObject     | Identifies the Reservoir Model Scenario that captures the relationship between static model elements constituting the input hypothesis of this Simulation Model.                                                                                                                     |               | `work-product-component--ReservoirModelScenario`              |                  |                    | 0                             | 1                  |
| `ReservoirSimulationModelID`             | DataObject     | Identifies the Reservoir Simulation Model that consolidates input models and relevant data (such as the reservoir static model, rock models, fluid models, and equilibrium models) for the purpose of simulating the reservoir, and describes their respective regional assignments. |               | `work-product-component--ReservoirSimulationModel`            |                  |                    | 1                             | 1                  |
| `ReservoirSimulationRunConfigurationID`  | DataObject     | Identifies of the Job Configuration entity capturing the configuration parameters specific to this run.                                                                                                                                                                              |               | `work-product-component--ReservoirSimulationRunConfiguration` |                  |                    | 0                             | 1                  |
| `SimulationStartDateTime`                | String         | Date and time when the simulation job was started (empty if simulation has not started)                                                                                                                                                                                              |               |                                                               |                  |                    | 1                             | 1                  |
| `SimulationSubmitDateTime`               | String         | Date and time when the simulation job was queued (empty if simulation was not queued)                                                                                                                                                                                                |               |                                                               |                  |                    | 1                             | 1                  |
| `IsRestart`                              | Boolean        | Indicates if this specific simulation job is a child run                                                                                                                                                                                                                             |               |                                                               |                  |                    | 0                             | 1                  |
| `RestartFromDateTime`                    | String         | Date Time when the child run has been restarted, if Is Restart is true                                                                                                                                                                                                               |               |                                                               |                  |                    | 0                             | 1                  |
| `RestartParentJobIdentifier`             | String         | Identifies the parent simulation run, if Is Restart is true                                                                                                                                                                                                                          |               | `work-product-component--Activity`                            |                  |                    | 0                             | 1                  |
| `User`                                   | String         | Unique identifier for the user or service (or other entity) that last ran the model                                                                                                                                                                                                  |               |                                                               |                  |                    | 1                             | 1                  |
| `InputFiles`                             | String         | List of comma-separated input file names used by the simulation run.                                                                                                                                                                                                                 |               |                                                               |                  |                    | 0                             | -1                 |
| `InputFilesSize`                         | Double         | Total combined size of input file(s).                                                                                                                                                                                                                                                |               |                                                               | digital storage  |                    | 0                             | 1                  |

[Back to Overview README](../../../E-R/README.md) --- [Back to TOC](#TOC)


---

## 2. Table of Output Parameters

| Parameter Name                           | Parameter Kind | Description                                                                                                                                                                               | Default Value | Data Object Content Type                           | Unit Quantity    | PWLS Property Name | Minimum Occurrence [Required] | Maximum Occurrence |
|------------------------------------------|----------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------|----------------------------------------------------|------------------|--------------------|-------------------------------|--------------------|
| `ProductionValuesID`                     | DataObject     | Identifies the Production Values WPC capturing the production forecasts resulting of the simulation (mutually exclusive with ReservoirEstimatedVolumesID)                                 |               | `work-product-component--ProductionValues`         |                  |                    | 0                             | 1                  |
| `ReservoirEstimatedVolumeID`             | DataObject     | Identifies the Reservoir Estimated Values WPC capturing the allocated volume estimations per reservoir units resulting of the simulation (mutually exclusive with ProductionValuesID)     |               | `work-product-component--ReservoirEstimatedVolume` |                  |                    | 0                             | 1                  |
| `WallTime`                               | String         | Wall time for simulation run (in seconds)                                                                                                                                                 |               |                                                    | elapsed time     |                    | 0                             | 1                  |
| `CPUTime`                                | String         | CPU time for simulation run (in seconds)                                                                                                                                                  |               |                                                    | elapsed time     |                    | 0                             | 1                  |
| `PeakMemoryUsed`                         | Double         | Peak memory consumed (in MB)                                                                                                                                                              |               |                                                    | digital storage  |                    | 0                             | 1                  |
| `AverageMemoryUsed`                      | Double         | Average memory consumed (in MB)                                                                                                                                                           |               |                                                    | digital storage  |                    | 0                             | 1                  |
| `ErrorMessages`                          | String         | Error messages issued by simulator (if any)                                                                                                                                               |               |                                                    |                  |                    | 0                             | -1                 |
| `SimulationEndDateTime`                  | String         | Date and time when the simulation job was completed (empty if simulation has not completed)                                                                                               |               |                                                    |                  |                    | 1                             | 1                  |
| `SimulationStatus`                       | String         | Identifies the reference type characterizing the current state of the simulation                                                                                                          |               |                                                    |                  |                    | 1                             | 1                  |
| `SimulationResult`                       | String         | Identifies the reference type characterizing the current result of the simulation                                                                                                         |               |                                                    |                  |                    | 1                             | 1                  |
| `SimulationExitCode`                     | String         | Simulation exit code (-1 for n/a, 0 for success otherwise simulator-specific error code)                                                                                                  |               |                                                    |                  |                    | 0                             | -1                 |
| `OutputFiles`                            | String         | List of comma-separated output file names generated by the simulation run.                                                                                                                |               |                                                    |                  |                    | 0                             | -1                 |
| `OutputFilesSize`                        | Double         | Total combined size of output file(s).                                                                                                                                                    |               |                                                    | digital storage  |                    | 0                             | 1                  |
| `QueueJobID`                             | String         | Job ID as issued/allocated by the HPC queue system (queue system type specific)                                                                                                           |               |                                                    |                  |                    | 0                             | 1                  |

[Back to Overview README](../../../E-R/README.md) --- [Back to TOC](#TOC)

---
# Activity Template Usage

This specialised Activity Template, developed by the OSDU Forum, supports and facilitates standardised processes and workflows across organisations. Activity Templates enhance the OSDU Data Platform’s Lineage capability, supporting complex workflows and derived data sets.

The `ExtensionProperties` block is not included with this Activity Template record. Should an organisation choose to customise or extend this provided Activity Template, it is recommended that they create a new record version with a unique and recognisable record `ID`, and register it within their own OSDU Data Platform environment.

The Activity Template record `ID` follows the pattern:`master-data--ActivityTemplate:<OSDU Level 1 Domain>.<OSDU Level 2 Domain>--<Template Name>`.  For example: `master-data--ActivityTemplate:Subsurface.ReservoirManagement--ReservoirSimulationRun`.

Record variables are represented using double curly brackets, e.g., `{{VARIABLE}}`, following the pattern of OSDU Data Platform reference value manifests.

---

### Parameter Array Index and Indices Usage

When working with parameter arrays in this Activity Template, it is essential to maintain consistency in the **number** (or **length**) of arrays across all parameters. Each **index** (or collectively, **indices**) within the arrays represents a specific "sub-activity" or data mapping (e.g., `Index 0` aligns parameters across all arrays for one sub-activity, `Index 1` for the next, and so on). An example of matching array parameters can be seen below:

<details>

<summary markdown="span">Input parameter object <code>ReservoirSimulationModelID</code> for Index 0</summary>



```json
{
  "data": {
    "Parameters": [
      {
        "Title": "ReservoirSimulationModelID",
        "Index": 0,
        "Selection": "Selected by end-user, Reservoir Simulation Model RSM1",
        "DataObjectParameter": "namespace:work-product-component--ReservoirSimulationModel:4ed87e4f-9919-4011-aa39-499953051cce:",
        "ParameterKindID": "namespace:reference-data--ParameterKind:DataObject:",
        "ParameterRoleID": "namespace:reference-data--ParameterRole:Input:"
      }
    ]
  }
}
```

</details>

<details>

<summary markdown="span">Input parameter object <code>User</code> for Index 0</summary>



```json
{
  "data": {
    "Parameters": [
      {
        "Title": "User",
        "Index": 0,
        "Selection": "Default",
        "StringParameter": "john.doe@company.com",
        "ParameterKindID": "namespace:reference-data--ParameterKind:String:",
        "ParameterRoleID": "namespace:reference-data--ParameterRole:Input:"
      }
    ]
  }
}
```

</details>

<details>

<summary markdown="span">Output parameter object <code>WallTime</code> for Index 0</summary>



```json
{
  "data": {
    "Parameters": [
      {
        "Title": "WallTime",
        "Index": 0,
        "Selection": "Computed by simulation run",
        "NumericalParameter": 3600.0,
        "UnitQuantity": "namespace:reference-data--UnitQuantity:time:",
        "ParameterKindID": "namespace:reference-data--ParameterKind:Double:",
        "ParameterRoleID": "namespace:reference-data--ParameterRole:Output:"
      }
    ]
  }
}
```

</details>



[Back to Overview README](../../../E-R/README.md) --- [Back to TOC](#TOC)

---
# Copyright Notice
_**Copyright 2025, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._