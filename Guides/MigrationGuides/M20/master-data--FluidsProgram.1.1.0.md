<a name="TOC"></a>

[[_TOC_]]

# Migration to `osdu:wks:master-data--FluidsProgram:1.2.0`

Changes between [osdu:wks:master-data--FluidsProgram:1.1.0](../../../E-R/master-data/FluidsProgram.1.1.0.md) and [osdu:wks:master-data--FluidsProgram:1.2.0](../../../E-R/master-data/FluidsProgram.1.2.0.md) are listed below.

[//]: # "The Schema property change table contains manual comments, which must be protected? (Yes/No): No"
[//]: # "Please do not add any comments below this line. The following lines are auto-generated."

# Schema Changes


**_WARNING: This schema version migration has to deal with breaking changes! Removed properties are listed in table below._**

|Cumulative Name|Value Type|Title|Description|Migration/Recommendation|
|-----|-----|-----|-----|-----|
|data.FluidIntervals[].FluidTypeID &rarr; [FluidType](../../../E-R/reference-data/FluidType.1.0.2.md)|string|Fluid Type ID|A fixed list of reference values describing the high level type of the drilling fluid|**_Breaking Change: REMOVED_**|
|data.FluidIntervals[].FluidsSystem.FluidPurposeID &rarr; [FluidRole](../../../E-R/reference-data/FluidRole.1.0.1.md)|string|Fluid Purpose ID|The purpose the mud will play in this hole section (can be Sweep, Displacement Mud).|**_Breaking Change: REMOVED_**|

[Back to TOC](#TOC)

---

|Cumulative Name|Value Type|Title|Description|Migration/Recommendation|
|-----|-----|-----|-----|-----|
|data.FluidIntervals[].FluidTypeID &rarr; [WellFluidType](../../../E-R/reference-data/WellFluidType.1.0.0.md) &rarr; [FluidType](../../../E-R/reference-data/FluidType.1.0.2.md)|string|Fluid Type ID|A fixed list of reference values describing the high level type of the drilling fluid|Added property|
|data.FluidIntervals[].FluidsSystem.FluidPurposeID &rarr; [WellFluidRole](../../../E-R/reference-data/WellFluidRole.1.0.0.md) &rarr; [FluidRole](../../../E-R/reference-data/FluidRole.1.0.1.md)|string|Fluid Purpose ID|The purpose the mud will play in this hole section (can be Sweep, Displacement Mud).|Added property|

[Back to TOC](#TOC)

---


[//]: # "End of section Schema Changes"

# Links

* [Back to Milestone](README.md)
* [Back to Migration Guides](../README.md)
* [Back to Guides](../../README.md)