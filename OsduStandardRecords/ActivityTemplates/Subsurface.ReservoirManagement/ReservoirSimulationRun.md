<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# Reservoir Simulation Run <br> [Status: Accepted]
The Reservoir Simulation Run Activity Template captures both relevant computation details of the simulation run, and business data resulting from the Reservoir Simulation run.

* Record ID: `{{NAMESPACE}}:master-data--ActivityTemplate:Subsurface.ReservoirManagement--ReservoirSimulationRun.1`
* Record Version: `1`
* Status: `ACCEPTED`
* Governance Authorities: OSDU
* Schema Kind: `osdu:wks:master-data--ActivityTemplate:1.1.0`
* Link to &rarr; [Authoring Schema ActivityTemplate.1.1.0.json](../../../Authoring/master-data/ActivityTemplate.1.1.0.json)
* Link to &rarr; [Generated Schema ActivityTemplate.1.1.0.json](../../../Generated/master-data/ActivityTemplate.1.1.0.json)
* Link to &rarr; [Community Schema Registration Resource ActivityTemplate.1.1.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/blob/master/SchemaRegistrationResources/shared-schemas/osdu/master-data/ActivityTemplate.1.1.0.json?ref_type=heads)

[Back to Overview README](../../../E-R/README.md) --- [Back to TOC](#TOC)

---

# Overview Diagram of this Activity Template

![overview diagram](../_diagrams/Subsurface.ReservoirManagement/ReservoirSimulationRun.png)

**Note:** This diagram is for informational purposes only. For complete details, please refer to the [tables below](#input-and-output-parameters-and-default-values-of-this-activity-template) and the [Activity Template documentation](https://community.opengroup.org/osdu/data/data-definitions/-/blob/master/Examples/WorkedExamples/Activity/README.md). Where arrays of parameters are permitted, the number (or length) of parameter arrays (e.g., index or indices: 0, 1, 2) **must match**. Refer to [Parameter Array Index and Indices Usage](#parameter-array-index-and-indices-usage).

[Back to Overview README](../../../E-R/README.md) --- [Back to TOC](#TOC)

---

# Input and Output Parameters, and Default values of this Activity Template
Notes:
* Default values can be overwritten by the user
* Minimum Occurrence of `1` is a required property. Infinity is represented by a `-1`
* Parameters can have either a `UnitQuantity` or a PWLS `PropertyType`


## 1. Table of Input Parameters


| Parameter Name                  | Parameter Kind | Description                                                                                                        | Default Value | Data Object Content Type              | Unit Quantity | PWLS Property Name | Minimum Occurrence [Required] | Maximum Occurrence |
|---------------------------------|----------------|--------------------------------------------------------------------------------------------------------------------|---------------|---------------------------------------|---------------|--------------------|-------------------------------|--------------------|
| `ReservoirModelScenarioID       ` | DataObject     |                                                                                                                    |               | `work-product-component--ReservoirModelScenario` |               |                    | 0                             | 1                  |
| `ReservoirSimulationModelID     ` | DataObject     |                                                                                                                    |               | `work-product-component--ReservoirSimulationModel` |               |                    | 1                             | 1                  |
| `ReservoirSimulationRunConfigurationID` | DataObject     |                                                                                                                    |               | `work-product-component--ReservoirSimulationRunConfiguration` |               |                    | 0                             | 1                  |
| `SimulationStartDateTime        ` | String         |                                                                                                                    |               |                                       |               |                    | 1                             | 1                  |
| `SimulationSubmitDateTime       ` | String         |                                                                                                                    |               |                                       |               |                    | 1                             | 1                  |
| `IsRestart                      ` | Boolean        |                                                                                                                    |               |                                       |               |                    | 0                             | 1                  |
| `RestartFromDateTime            ` | String         |                                                                                                                    |               |                                       |               |                    | 0                             | 1                  |
| `RestartParentJobIdentifier     ` | String         |                                                                                                                    |               | `work-product-component--Activity`    |               |                    | 0                             | 1                  |
| `User                           ` | String         |                                                                                                                    |               |                                       |               |                    | 1                             | 1                  |
| `InputFiles                     ` | String         |                                                                                                                    |               |                                       |               |                    | 0                             | 1                  |
| `InputFilesSize                 ` | Double         |                                                                                                                    |               |                                       |               |                    | 0                             | 1                  |

[Back to Overview README](../../../E-R/README.md) --- [Back to TOC](#TOC)


---

## 2. Table of Output Parameters

| Parameter Name                  | Parameter Kind | Description                                                                                                        | Default Value | Data Object Content Type              | Unit Quantity | PWLS Property Name | Minimum Occurrence [Required] | Maximum Occurrence |
|---------------------------------|----------------|--------------------------------------------------------------------------------------------------------------------|---------------|---------------------------------------|---------------|--------------------|-------------------------------|--------------------|
| `InputFiles                     ` | String         |                                                                                                                    |               |                                       |               |                    | 0                             | 1                  |
| `ProductionValuesID             ` | DataObject     |                                                                                                                    |               | `work-product-component--ProductionValues` |               |                    | 0                             | 1                  |
| `ReservoirEstimatedVolumeID     ` | DataObject     |                                                                                                                    |               | `work-product-component--ReservoirEstimatedVolume` |               |                    | 0                             | 1                  |
| `WallTime                       ` | Double         |                                                                                                                    |               |                                       |               |                    | 0                             | 1                  |
| `CPUTime                        ` | Double         |                                                                                                                    |               |                                       |               |                    | 0                             | 1                  |
| `PeakMemoryUsed                 ` | Double         |                                                                                                                    |               |                                       |               |                    | 0                             | 1                  |
| `AverageMemoryUsed              ` | Double         |                                                                                                                    |               |                                       |               |                    | 0                             | 1                  |
| `ErrorMessages                  ` | String         |                                                                                                                    |               |                                       |               |                    | 0                             | Infinity           |
| `SimulationEndDateTime          ` | String         |                                                                                                                    |               |                                       |               |                    | 1                             | 1                  |
| `SimulationStatus               ` | String         |                                                                                                                    |               |                                       |               |                    | 1                             | 1                  |
| `SimulationResult               ` | String         |                                                                                                                    |               |                                       |               |                    | 1                             | 1                  |
| `SimulationExitCode             ` | String         |                                                                                                                    |               |                                       |               |                    | 0                             | Infinity           |
| `OutputFiles                    ` | String         |                                                                                                                    |               |                                       |               |                    | 0                             | 1                  |
| `OutputFilesSize                ` | Double         |                                                                                                                    |               |                                       |               |                    | 0                             | 1                  |
| `QueueJobID                     ` | String         |                                                                                                                    |               |                                       |               |                    | 0                             | 1                  |

[Back to Overview README](../../../E-R/README.md) --- [Back to TOC](#TOC)

---

# Activity Template Usage

This specialised Activity Template, developed by the OSDU Forum, supports and facilitates standardised processes and workflows across organisations. Activity Templates enhance the OSDU Data Platform's Lineage capability, supporting complex workflows and derived data sets.

The `ExtensionProperties` block is not included with this Activity Template record. Should an organisation choose to customise or extend this provided Activity Template, it is recommended that they create a new record version with a unique and recognisable record `ID`, and register it within their own OSDU Data Platform environment.

The Activity Template record `ID` follows the pattern:`master-data--ActivityTemplate:<OSDU Level 1 Domain>.<OSDU Level 2 Domain>--<Template Name>`.  For example: `master-data--ActivityTemplate:Subsurface.ReservoirManagement--<TemplateName>`.

Record variables are represented using double curly brackets, e.g., `{{VARIABLE}}`, following the pattern of OSDU Data Platform reference value manifests.

---

### Parameter Array Index and Indices Usage

When working with parameter arrays in this Activity Template, it is essential to maintain consistency in the **number** (or **length**) of arrays across all parameters. Each **index** (or collectively, **indices**) within the arrays represents a specific "sub-activity" or data mapping (e.g., `Index 0` aligns parameters across all arrays for one sub-activity, `Index 1` for the next, and so on).

[Back to Overview README](../../../E-R/README.md) --- [Back to TOC](#TOC)


---
# Copyright Notice
_**Copyright 2025, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._