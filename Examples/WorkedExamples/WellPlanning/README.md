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

</details>

## ActivityPlan

This class contains details on all the activities that are planned to accomplish the objective along with the order in
which they are planned to be accomplished. In the worked example below, the ActivityPlan lists all the activities in
this phase and the order in which they should be performed.

<details>

<summary markdown="span">ActivityPlan Example Record</summary>

<OsduImportJSON>[ActivityPlan Example Record](./master-data/ActivityPlan.json)</OsduImportJSON>

</details>

## HoleSection

HoleSection is a constant diameter section of the wellbore. In the worked example below, there are 3 HoleSections one of
which can be seen [here](./master-data/HoleSection1.json).

<details>

<summary markdown="span">HoleSection Example Record</summary>

<OsduImportJSON>[HoleSection Example Record](./master-data/HoleSection1.json)</OsduImportJSON>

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

</details>

## GeometricTargetSet

This object contains all the geometric targets that the planned well trajectory is designed to pass through. In the
worked example 3 targets that have been identified for this plan are in the GeometricTargetSet and the worked example
can be found below.

<details>

<summary markdown="span">GeometricTargetSet Example Record</summary>

<OsduImportJSON>[GeometricTargetSet Example Record](./master-data/GeometricTargetSet.json)</OsduImportJSON>

</details>

## Rig

The Rig object holds the information on the rig that performed the operation on the Well. In this example, all the work
has been performed by one rig and the rig object can be found below.

<details>

<summary markdown="span">Rig Example Record</summary>

<OsduImportJSON>[Rig Example Record](./master-data/Rig.json)</OsduImportJSON>

</details>

## Risk

This object contains the risk or nonproductive time events that may be encountered while drilling this wellbore.
Information that are stored about a Risk are the start and end depths of the risk, it’s cause, consequences and
mitigation of that risk along with the severity and probability of that risk occurring. An example Risk record can be
found below.

<details>

<summary markdown="span">Risk Example Record</summary>

<OsduImportJSON>[Risk Example Record](./master-data/Risk.json)</OsduImportJSON>

</details>

## SurveyProgram

The SurveyProgram object contains the SurveySections for this job. In this example there are 3 survey sections which
correspond to the 3 hole sections that form the objective of this drilling program. The information for these survey
sections, Start and End depths, Survey Company, Tool Type etc. can be seen at the example below.

<details>

<summary markdown="span">SurveyProgram Example Record</summary>

<OsduImportJSON>[SurveyProgram Example Record](./master-data/SurveyProgram.json)</OsduImportJSON>

</details>

## WellboreArchitecture

This is a high-level object that ties the planned HoleSections and InstalledTubulars installed in a wellbore in a single
place. An example WellboreArchitecture file can be found below.

<details>

<summary markdown="span">WellboreArchitecture Example Record</summary>

<OsduImportJSON>[WellboreArchitecture Example Record](./master-data/WellboreArchitecture.json)</OsduImportJSON>

</details>

## WellboreMarkerSet

This object contains the markers that are of interest to the planned well path. In the worked example there are a total
of 12 markers defined which appear in the WellboreMarkerSet. An example WellboreMarkerSet can be found below.

<details>

<summary markdown="span">WellboreMarkerSet Example Record</summary>

<OsduImportJSON>[WellboreMarkerSet Example Record](./master-data/WellboreMarkerSet.json)</OsduImportJSON>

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

</details>

## WellPlanningWellbore

This object contains the WellPlanning specific information for a Wellbore. In this case it is the additional data for
the Wellbore that is not available from the core OSDU Well object. This includes links to the Definitive Trajectory,
SurveyProgram, Targets, WellboreGeometry and the PPFGDataset for the job. The worked example of this class can be found
below.

<details>

<summary markdown="span">WellPlanningWellbore Example Record</summary>

<OsduImportJSON>[WellPlanningWellbore Example Record](./master-data/WellPlanningWellbore.json)</OsduImportJSON>

</details>



