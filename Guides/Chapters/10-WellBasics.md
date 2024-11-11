<a name="TOC"></a> Previous Chapter: [9 Seismic Projects and Related Data](09-SeismicProjectsAndRelatedData.md)

[[_TOC_]]

# 10 Well Domain

## 10.1 Well, Wellbore, Trajectory
This is a placeholder for a more detailed introduction into the Well and Wellbore related schemas. For the time being,
please refer to the following worked examples:
1. [Well, Wellbore, Trajectory](../../Examples/WorkedExamples/WellboreTrajectory)

## 10.2WellLog
This is a placeholder for a more detailed introduction into the Well and Wellbore related schemas. For the time being,
please refer to the following worked examples:
2. [WellLog](../../Examples/WorkedExamples/WellLog)

## 10.3 WellMarkerSet
This is a placeholder for a more detailed introduction into the Well and Wellbore related schemas. For the time being,
please refer to the following worked examples:
3. [WellboreMarkerSet](../../Examples/WorkedExamples/WellboreMarkerSet)

## 10.4 WellboreIntervalSet
This is a placeholder for a more detailed introduction into the Well and Wellbore related schemas. For the time being,
please refer to the following worked examples:
4. [WellboreIntervalSet](../../Examples/WorkedExamples/Reservoir%20Data/Stratigraphy/README.md#wellboreintervalset)

## 10.5 Well Pressure Tests

At this stage of the development - the Well Pressure Tests schemas are aiming at covering the following type of tests:
    * Flow Tests (to be checked with Production Team)
    * Formation Tests 
    * Transient Tests
    * Transient Interference Tests 
Formation Integrity Tests have been already delivered from Well Delivery Team.

As of today - the delivered schemas have been tested and validated agains Formation Tests. Other categories have still to be tested (with potential updates to come).

The example (happy pass) of data used has been built on the top of the [Vovle OpenTest DataSet 15_9-F-1](https://gitlab.opengroup.org/osdu/subcommittees/data-def/projects/well-delivery/docs/-/tree/master/Design%20Documents/WellLogExtensions/Volve_WellLog_examples/formation_pressure/Formation_Pressure_Raw_Time_Depth/15_9-F-1)
Some more complex use cases have been illustrated on the top of AkerBP corporate dataset.

### 10.5.1 Process Management

The first set of deliveries are aiming at supporting the most common workflow - without any derivatives interpretations - meaning:
- Acquisition Description
- Raw Measurements 
- Basic Processing - consisting on selecting a subset of stations - subset of pre-test to compute derived measurements (pressure, mobilities,...) at those stations.

This will involve 2 new schemas and 2 previously existing ones.
- A newly created master-data to capture Acquisition Description
- A newly created work-product-component to capture Raw Measurements
- The existing WellLog WPC schema to capture the output from basic Processing
- The existing Document WPC schema to capture the acquisition & processing report.

This can be summarized as below

| ![WPTPhases.PNG](./Illustrations/10/ProcessingWPT.PNG) |
|:-------------------------------------------------------------------------------------------------:|
|                  Basic Well Pressure Test Workflow and related involved OSDU entities             |

### 10.5.2 Wellbore Data Acquisition

**WARNING:** Wellbore Data Acquistions are currently being designed per type of data - and will be reworked early 2025 to be more genericized.
The following part will detail main differences between Well Pressure Tests & Well Logs - in Well Pressure Tests Acquisition context.

#### 10.5.2.1 Well Pressure Tests Design

##### Generalities

In "Well Pressure Testing" Context - an overall acquisition is designed in an Acquisition Program (currently not covered by OSDU).
This program can be splitted in one or multiple jobs (generally one job is assigned per Contracting Company).

Each job consists of multiple phases, with different set of equipments (probes and gauges).
A Job will consist of multiple donward and upward travels within the hole - with mutiple stops (stations) - and with the possibility to take out the overall string from the ground, from time to time.
Obviously the acquisition string will remain constant between two consecutive 'outting' from the hole - and can be changed (but not necessarily) at each outting.

Consequently, the continuous period between two consecutive 'outtings' will be named **"Run"**. Within a run, each continuous travel within the hole - without change of direction - will be named **"Pass"**. Each Stop at a given depth, to proceed with measurements will be named **"Station"**.

Multiple **"Measurements"** (with different orientations/Azimuths) can be made a single station - some of them being "failed", other ones being "success".

The diagram describes those concepts:

| ![WPTPhases.PNG](./Illustrations/10/WPTPhases.PNG) |
|:-------------------------------------------------------------------------------------------------:|
|                  Overview of Acquisition Phases while acquiring Well Pressure Tests               |

##### Definitions
As such, we can then provide the following definitions:

- **"A Well Pressure Test Acquisition Job"**:_A Well Pressure Test Acquisition Job is a subset of a Well Pressure Test Acquisition Program - usually assigned to a single contracting company and summarizing the overall testing phases (multiple measurement stations, run over multiple passes from one or more runs).
The Acquisition String can change between two different runs - and at each station, only a subset of the "in place" string can be activated - which subset can evolve from one measurement to the other._

- **"A Well Pressure Test Acquisition Run"**:_A Run is defined between two consecutive "outting from the ground" from acquistion string - meaning a single run has necessarily the same probes and gauges installed. A run is made of multilple (at least 2) passes._

- **"A Well Pressure Test Acquisition Pass"**:_A Pass is a subset of a run - composed by a continuous, single direction wise, travel of the acquisition string into within the Well/Wellbore._

- **"A Well Pressure Test Acquisition Station"**:_A Station is defined as a static point within the pass - where one or many tests can be tried out._
    * It worth knowing that specific cases with two different gauges, at two different depths, contributing to the measurement at a single "stop" within the run - will be considered as a single depth. The Master gauge will be used as reference for the station depth - while the acquisition string setting will be captured in the measurement WPC (see below)

| ![./Illustrations/10/LogPhases.PNG](./Illustrations/10/MultiSetting.PNG) |
|:-------------------------------------------------------------------------------------------------:|
|                  Overview of Complex Acquisition Setting - Acquisition Station @3665.84m          |

#### 10.5.2.2 WellLogs Design
##### Generalities
In "Well Loging" Context - an overall acquisition is designed in an Acquisition Program (currently not covered by OSDU).
The events of a well logging project including the mobilising of resources (financial, equipment & people) to the wellsite to conduct a well logging activity and acquire well logging information. May be referred to as the logging job.

The tools **Run** in the hole for the purpose of acquiring well logging measurements. A log run may consist of one or many log **Passes** - which can be defined as an independent, unitary delivery of data/measurements acquired during a log run, typically a set of measurements and derived properties, all sharing one common time and/or depth reference, e.g. a "well log delivery".

| ![./Illustrations/10/LogPhases.PNG](./Illustrations/10/LogPhases.PNG) |
|:-------------------------------------------------------------------------------------------------:|
|                  Overview of Acquisition Phases while acquiring WellLogs                          |

##### Definitions
As such, we can then provide the following definitions:

- **"A WellLogAcquisition (Job)"**:_The events of a well logging project including the mobilising of resources (financial, equipment & people) to the wellsite to conduct a well logging activity and acquire well logging information. May be referred to as the logging job._

- **"A LogRun"**:_The tools run in the hole for the purpose of acquiring well logging measurements. A log run may consist of one or many log passes.A log run is commonly defined as the activity from when a logging tool string (containing a single or multiple, active or passive sensors) is lowered into the wellbore until it is back at the surface.
More precisely, in the case of an MWD/LWD logging operation a run is initiated when the drilling bit is run below the drill floor, or below the (zero) reference datum elevation and ended when the drill bit is back above the same elevation._

- **"A LogPass"**:_A log pass can be defined as either:_
    + _An independent, unitary delivery of data/measurements acquired during a log run, typically a set of measurements and derived properties, all sharing one common time and/or depth reference, e.g. a "well log delivery"._
    + _A specific acquisition or modus operandi where the logging instrumentation (or parts of the string instrumentation) is run in a specific data acquisition configuration._
    + _This entails:_
        * _A suite of logging tools can be run over the same logging interval multiple times in the same configuration resulting in multiple passes_
        * _A suite of logging tools can be run over multiple, but separate intervals resulting in multiple passes._
        * _A single tool (or specific instruments) can be run in different configurations, with different logging speeds or different resolutions resulting in multiple passes._
        * _An operation might be temporarily interrupted for other operations or data acquisitions. This might result in multiple passes._

#### 10.5.2.3 Comparison & Usage Hints

##### Main Differences
- Datawise, the main differences between WellLogs and Well Pressure Tests consists on what the curve represents.
    + In WellLogs, each sample represents a unique measurement made on a specific depth of the borehole. As such, the curve represents, either in Depth or in Time, a set of individual measurements made along the borehole path - and can be pasted on the Trajectory GeoRepresentation.
    + In Well Pressure Test, an acquistion consists multiple time samples recorded at a single depth. A curve represents multiple time samples at a unique position within the well. As such, the curves are recorded in a dimension orthogonal to the Trajectory GeoRepresentation.
- To summarize - A Curve is:
    + In WellLoging, made of a set of
        * Unique measurement....
        * ...made a multiple depths
    + In Well Pressure Testing, made of a set of
        * Multiplpe measurements....
        * ...made at a unique depth
        * (_Despite we may have multiple stations recorded in a single dataset file_)
        * A Typical Exemple can be seen from Volve Dataset [Here](https://gitlab.opengroup.org/osdu/subcommittees/data-def/projects/well-delivery/docs/-/tree/master/Design%20Documents/WellLogExtensions/Volve_WellLog_examples/formation_pressure/Formation_Pressure_Raw_Time_Depth/15_9-F-5)
            - 8 Different Stations - with their individual raw LAS files [1](https://gitlab.opengroup.org/osdu/subcommittees/data-def/projects/well-delivery/docs/-/blob/master/Design%20Documents/WellLogExtensions/Volve_WellLog_examples/formation_pressure/Formation_Pressure_Raw_Time_Depth/15_9-F-5/FM_PRESS_RAW_RUN5_MWD_1.LAS), [2](https://gitlab.opengroup.org/osdu/subcommittees/data-def/projects/well-delivery/docs/-/blob/master/Design%20Documents/WellLogExtensions/Volve_WellLog_examples/formation_pressure/Formation_Pressure_Raw_Time_Depth/15_9-F-5/FM_PRESS_RAW_RUN5_MWD_2.LAS), [3](https://gitlab.opengroup.org/osdu/subcommittees/data-def/projects/well-delivery/docs/-/blob/master/Design%20Documents/WellLogExtensions/Volve_WellLog_examples/formation_pressure/Formation_Pressure_Raw_Time_Depth/15_9-F-5/FM_PRESS_RAW_RUN5_MWD_3.LAS), [4](https://gitlab.opengroup.org/osdu/subcommittees/data-def/projects/well-delivery/docs/-/blob/master/Design%20Documents/WellLogExtensions/Volve_WellLog_examples/formation_pressure/Formation_Pressure_Raw_Time_Depth/15_9-F-5/FM_PRESS_RAW_RUN5_MWD_4.LAS), [5](https://gitlab.opengroup.org/osdu/subcommittees/data-def/projects/well-delivery/docs/-/blob/master/Design%20Documents/WellLogExtensions/Volve_WellLog_examples/formation_pressure/Formation_Pressure_Raw_Time_Depth/15_9-F-5/FM_PRESS_RAW_RUN5_MWD_5.LAS), [6](https://gitlab.opengroup.org/osdu/subcommittees/data-def/projects/well-delivery/docs/-/blob/master/Design%20Documents/WellLogExtensions/Volve_WellLog_examples/formation_pressure/Formation_Pressure_Raw_Time_Depth/15_9-F-5/FM_PRESS_RAW_RUN5_MWD_6.LAS), [7](https://gitlab.opengroup.org/osdu/subcommittees/data-def/projects/well-delivery/docs/-/blob/master/Design%20Documents/WellLogExtensions/Volve_WellLog_examples/formation_pressure/Formation_Pressure_Raw_Time_Depth/15_9-F-5/FM_PRESS_RAW_RUN5_MWD_7.LAS), [8](https://gitlab.opengroup.org/osdu/subcommittees/data-def/projects/well-delivery/docs/-/blob/master/Design%20Documents/WellLogExtensions/Volve_WellLog_examples/formation_pressure/Formation_Pressure_Raw_Time_Depth/15_9-F-5/FM_PRESS_RAW_RUN5_MWD_8.LAS)
            - A Summary File Created using LAS standard [Here](https://gitlab.opengroup.org/osdu/subcommittees/data-def/projects/well-delivery/docs/-/blob/master/Design%20Documents/WellLogExtensions/Volve_WellLog_examples/formation_pressure/Formation_Pressure_Raw_Time_Depth/15_9-F-5/FM_PRESS_RAW_RUN5_MWD_1-8_INF_1.ASC)
            - A Final Report [Here](https://gitlab.opengroup.org/osdu/subcommittees/data-def/projects/well-delivery/docs/-/blob/master/Design%20Documents/WellLogExtensions/Volve_WellLog_examples/formation_pressure/Formation_Pressure_Raw_Time_Depth/15_9-F-5/FM_PRESS_MWD_REPORT_1.PDF)
        
| ![./Illustrations/10/ComparisonsPhases.PNG](./Illustrations/10/ComparisonsPhases.PNG) |
|:-------------------------------------------------------------------------------------------------:|
|    Main Conceptual Differences in "Phasing Acquisition" between Well Pressure Tests Acquisition & Well Logs Acquistions    |

- This differences reflect the difference of Business Usages which are made from one and the other type of Well Data - and the difference of end users consuming them.
    + WellLoging adressing mainly Geology, Petrophysics and Well Drilling Teams
    + Well Pressure Tests adressing mainly Reservoir Management, Well Performance & Production.
- **Geometry-wise:**
    + **A WellLog Curve stands along the borehole trajectory**
    + **A Well Pressure Test Curve stands orthogonoally to the borehole trajectory**

| ![./Illustrations/10/ComparisonsDATA.PNG](./Illustrations/10/ComparisonsDATA.PNG) |
|:-------------------------------------------------------------------------------------------------:|
|    Main Dimensional Differences between Well Pressure Tests Acquisition & Well Logs Acquistions    |

##### Shared Caracteristics
- **Business-wise:**
    + The main common property stands on the realization of this acquisition. Both WellLogs and Well Pressure Tests can be acquired within the same acquisition program - and even with a same Acquisition Job (_NB: to be double checked with SMEs !!!!_)
- **Data-wise:**
    + Despite the difference of "dimension" (in the Trajectory Referential) - Both WellLogs and WellPressureTests are Curves recorder along a Wellbore.
    + **As such, a Well Pressure Test "Station" could be modeled using a "Pass" with a direction considered as "Static"**


### 10.5.3 Well Pressure Test Acquisition - Master-Data

[LINK TO WORKED EXAMPLE]()
### 10.5.4 Well Pressure Test Raw Measurement - Work-Product-Component
[LINK TO WORKED EXAMPLE]()
### 10.5.3 Well Pressure Test Processed WellLog - Work-Product Component
[LINK TO WORKED EXAMPLE]()

---

## Links

1. Return to the [Beginning of the Chapter](#TOC)
2. Next Chapter: [11 Well Planning and Execution](11-WellPlanningExecution.md)
3. Browse to the [Schema Usage Guide Table of Contents](../README.md)

---

