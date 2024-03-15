<a name="TOC"></a>

[[_TOC_]]

# Migration to `osdu:wks:work-product-component--WellLog:1.5.0`

Changes between [osdu:wks:work-product-component--WellLog:1.4.0](../../../E-R/work-product-component/WellLog.1.4.0.md) and [osdu:wks:work-product-component--WellLog:1.5.0](../../../E-R/work-product-component/WellLog.1.5.0.md) are listed below.

[//]: # "The Schema property change table contains manual comments, which must be protected? (Yes/No): No"
[//]: # "Please do not add any comments below this line. The following lines are auto-generated."

# Schema Changes

|Cumulative Name|Value Type|Title|Description|Migration/Recommendation|
|-----|-----|-----|-----|-----|
|~~data.ServiceCompanyID<br> &rarr; [Organisation](../../../E-R/master-data/Organisation.1.2.0.md)~~|~~string~~|~~Service Company Id~~|~~DEPRECATED: Use Well Log Acquisition. The relationship to a Service Company, typically the producer or logging contractor.~~|Deprecated|
|~~data.LogActivity~~|~~string~~|~~Log Activity~~|~~DEPRECATED: Use Well Log Acquisition. Log Activity, used to describe the type of pass such as Calibration Pass - Main Pass - Repeated Pass~~|Deprecated|
|~~data.LogRun~~|~~string~~|~~Log Run~~|~~DEPRECATED: Use Well Log Acquisition. Log Run - describe the run of the log - can be a number, but may be also a alphanumeric description such as a version name~~|Deprecated|
|~~data.LoggingService~~|~~string~~|~~Logging Service~~|~~DEPRECATED: Use Well Log Acquisition. Logging Service - mainly a short concatenation of the names of the tools~~|Deprecated|
|~~data.ToolStringDescription~~|~~string~~|~~Tool String Description~~|~~DEPRECATED: Use Well Log Acquisition.Tool String Description - a long concatenation of the tools used for logging services such as GammaRay+NeutronPorosity~~|Deprecated|
|~~data.LoggingDirection~~|~~string~~|~~Logging Direction~~|~~DEPRECATED: Use Well Log Acquisition. Specifies whether curves were collected downward or upward~~|Deprecated|
|~~data.PassNumber~~|~~integer~~|~~Pass Number~~|~~DEPRECATED: Use Well Log Acquisition. Indicates if the Pass is the Main one (1) or a repeated one - and it's level repetition~~|Deprecated|
|~~data.ActivityType~~|~~string~~|~~Activity Type~~|~~DEPRECATED: Use Well Log Acquisition. General method or circumstance of logging - MWD, completion, ...~~|Deprecated|
|~~data.WellboreFluidTypeID<br> &rarr; [WellboreFluidType](../../../E-R/reference-data/WellboreFluidType.1.0.0.md)~~|~~string~~|~~Wellbore Fluid Type ID~~|~~DEPRECATED: Use Well Log Acquisition. Type of fluid in the wellbore at time of logging (oil, water based mud, water, ...)~~|Deprecated|
|~~data.ConveyanceMethodID<br> &rarr; [ConveyanceMethod](../../../E-R/reference-data/ConveyanceMethod.1.0.0.md)~~|~~string~~|~~Conveyance Method ID~~|~~DEPRECATED: Use Well Log Acquisition. The conveyance method used to acquire the log data - if not an acquired log leave empty/absent.~~|Deprecated|
|~~data.HoleTypeLogging~~|~~string~~|~~Hole Type Logging~~|~~DEPRECATED: Use Well Log Acquisition. Description of the hole related type of logging - POSSIBLE VALUE : OpenHole / CasedHole / CementedHole~~|Deprecated|
|data.WellLogAcquisitionID<br> &rarr; [WellLogAcquisition](../../../E-R/master-data/WellLogAcquisition.1.0.0.md)|string|Well Log Acquisition ID|The Well Log Acquisition related to this Well Log. The Well Log Acquisition object captures information related to the well log acquisition.|Added property|
|data.WellLogProcessingIDs[]<br> &rarr; [WellLogProcessing](../../../E-R/work-product-component/WellLogProcessing.1.0.0.md)|string|Well Log Processing IDs|The Well Log Processing IDs related to this Well Log. The Well Log Processing object captures the processing inputs, outputs and parameters used in the processing of this well log. There may be one or more Well Log Processing records associated.|Added property|

[Back to TOC](#TOC)

---


[//]: # "End of section Schema Changes"

# Links

* [Back to Milestone](README.md)
* [Back to Migration Guides](../README.md)
* [Back to Guides](../../README.md)