<a name="TOC"></a>

[[_TOC_]]

# Migration to `osdu:wks:work-product-component--WellLog:2.0.0`

Changes between [osdu:wks:work-product-component--WellLog:1.5.0](../../../E-R/work-product-component/WellLog.1.5.0.md) and [osdu:wks:work-product-component--WellLog:2.0.0](../../../E-R/work-product-component/WellLog.2.0.0.md) are listed below.

[//]: # "The Schema property change table contains manual comments, which must be protected? (Yes/No): No"
[//]: # "Please do not add any comments below this line. The following lines are auto-generated."

# Schema Changes


**_WARNING: This schema version migration has to deal with breaking changes! Removed properties are listed in table below._**

|Cumulative Name|Value Type|Title|Description|Migration/Recommendation|
|-----|-----|-----|-----|-----|
|~~data.TopMeasuredDepth~~|~~number~~|~~Top Measured Depth~~|~~DEPRECATED: Use the `SamplingStart` property. The `SamplingStart` is defined as the start value or first value of the ReferenceCurveID, typically the smallest value that represents the depth or time of the logging. Informational Top Measured Depth of the Well Log. Always populate SamplingStart and SamplingStop, which represents the real sampling of the WellLog, including  non-depth sampling.~~|**_Breaking Change: REMOVED_**|
|~~data.BottomMeasuredDepth~~|~~number~~|~~Bottom Measured Depth~~|~~DEPRECATED: Use the `SamplingStop` property. The `SamplingStop` is defined as the stop value or largest value of the ReferenceCurveID, typically the largest value that represents the depth or time of the logging. Informational Bottom Measured Depth of the Well Log. Always populate SamplingStart and SamplingStop, which represents the real sampling of the WellLog, including  non-depth sampling.~~|**_Breaking Change: REMOVED_**|
|~~data.ServiceCompanyID<br> &rarr; [Organisation](../../../E-R/master-data/Organisation.1.2.0.md)~~|~~string~~|~~Service Company Id~~|~~DEPRECATED: Use the Well Log Acquisition schema `Project.Contractors[]` array, or the `LogRuns[].ContractorCompanyID` property if a specific log run is unique to another contractor. The relationship to a Service Company, typically the producer or logging contractor.~~|**_Breaking Change: REMOVED_**|
|~~data.LogSource~~|~~string~~|~~Log Source~~|~~DEPRECATED: Use the `source` of the individual record. OSDU Native Log Source - will be updated for later releases - not to be used yet~~|**_Breaking Change: REMOVED_**|
|~~data.LogActivity~~|~~string~~|~~Log Activity~~|~~DEPRECATED: Use the Well Log Acquisition schema `LogRuns[].LogPasses[].PassTypeID` property. This is now a reference value. Log Activity, used to describe the type of pass such as Calibration Pass - Main Pass - Repeated Pass~~|**_Breaking Change: REMOVED_**|
|~~data.LogRun~~|~~string~~|~~Log Run~~|~~DEPRECATED: Use the Well Log Acquisition schema `LogRun[]` array and the`LogRunID`. Log Run - describe the run of the log - can be a number, but may be also a alphanumeric description such as a version name~~|**_Breaking Change: REMOVED_**|
|~~data.LogVersion~~|~~string~~|~~Log Version~~|~~DEPRECATED: Refer to the `version` of the individual record. Log Version~~|**_Breaking Change: REMOVED_**|
|~~data.LoggingService~~|~~string~~|~~Logging Service~~|~~DEPRECATED:  Use the Well Log Acquisition schema `LogRun[].GenericToolTypeIDs[]` reference value list to capture the generic tool types or logging services for a particular Log Run. Tool mnemonics can also be captured using the `LogRun[].ToolMnemonicIDs[]` reference value list. Logging Service - mainly a short concatenation of the names of the tools~~|**_Breaking Change: REMOVED_**|
|~~data.ToolStringDescription~~|~~string~~|~~Tool String Description~~|~~DEPRECATED:  Use the Well Log Acquisition schema `LogRun[].GenericToolTypeIDs[]` to capture the generic tool types used in a particular Log Run. Tool mnemonics can also be captured using the `LogRun[].ToolMnemonicIDs[]` reference value list. Tool String Description - a long concatenation of the tools used for logging services such as GammaRay+NeutronPorosity~~|**_Breaking Change: REMOVED_**|
|~~data.LoggingDirection~~|~~string~~|~~Logging Direction~~|~~DEPRECATED:  Use the Well Log Acquisition schema `LogRun[].LogPasses[].LoggingDirectionID` reference value. Specifies whether curves were collected downward or upward~~|**_Breaking Change: REMOVED_**|
|~~data.PassNumber~~|~~integer~~|~~Pass Number~~|~~DEPRECATED:  Use the Well Log Acquisition schema `LogRuns[].LogPasses[].PassTypeID` property. This is now a reference value to a specific pass such as "Main Pass" or "Repeated Pass", etc. Indicates if the Pass is the Main one (1) or a repeated one - and it's level repetition~~|**_Breaking Change: REMOVED_**|
|~~data.DrillingFluidProperty~~|~~string~~|~~Drilling Fluid Property~~|~~DEPRECATED: Use Well Log Acquisition schema `WellboreFluidTypeID` property. Type of mud at time of logging (oil, water based,...)~~|**_Breaking Change: REMOVED_**|
|~~data.WellboreFluidTypeID<br> &rarr; [WellboreFluidType](../../../E-R/reference-data/WellboreFluidType.1.0.0.md)~~|~~string~~|~~Wellbore Fluid Type ID~~|~~DEPRECATED: Use Well Log Acquisition schema `WellboreFluidTypeID` property. Type of mud at time of logging (oil, water based,...)~~|**_Breaking Change: REMOVED_**|
|~~data.ConveyanceMethodID<br> &rarr; [ConveyanceMethod](../../../E-R/reference-data/ConveyanceMethod.1.0.0.md)~~|~~string~~|~~Conveyance Method ID~~|~~DEPRECATED: Use Well Log Acquisition schema `LogRuns[].ConveyanceMethodID` property. The conveyance method used to acquire the log data - if not an acquired log leave empty/absent.~~|**_Breaking Change: REMOVED_**|
|~~data.HoleTypeLogging~~|~~string~~|~~Hole Type Logging~~|~~DEPRECATED: Use Well Log Acquisition schema `LogRuns[].LogPasses[].HoleTypeID` property. This is now a reference value list. Description of the hole related type of logging - POSSIBLE VALUE : OpenHole / CasedHole / CementedHole~~|**_Breaking Change: REMOVED_**|
|~~data.VerticalMeasurementID~~|~~string~~|~~Vertical Measurement Id~~|~~DEPRECATED: Use data.VerticalMeasurement.VerticalReferenceID instead. References an entry in the Vertical Measurement array for the Wellbore identified by WellboreID, which defines the vertical reference datum for all curve measured depths. Either VerticalMeasurementID or VerticalMeasurement are populated.~~|**_Breaking Change: REMOVED_**|
|~~data.Curves[].CurveVersion~~|~~string~~|~~Curve Version~~|~~DEPRECATED: Refer to the `version` of the individual record. Log Version~~|**_Breaking Change: REMOVED_**|
|~~data.Curves[].IsProcessed~~|~~boolean~~|~~Is Processed~~|~~DEPRECATED: Highly subjective and difficult to ascertain what "Processed" means. Indicates if the curve has been processed or re-processed. This could include both wellsite downhole processing during acquisition or post-job processing from the office~~|**_Breaking Change: REMOVED_**|
|~~data.Curves[].DepthCoding~~|~~string~~|~~Depth Coding~~|~~DEPRECATED: Use the `Curves[].IsRegularlySampled` property instead. The Coding of the depth.~~|**_Breaking Change: REMOVED_**|
|~~data.Curves[].Interpolate~~|~~boolean~~|~~Interpolate~~|~~DEPRECATED: Any curve can be interpreted. Whether curve can be interpolated or not~~|**_Breaking Change: REMOVED_**|
|~~data.Curves[].TopDepth~~|~~number~~|~~Top Depth~~|~~DEPRECATED: Use `SamplingStart` for consistency. The curves minimum "depth", i.e., the reference value at which the curve has its first non-absent value. The curve may contain further absent values in between TopDepth and BaseDepth. Note that the SamplingDomainType may not be a depth as the property name indicates.~~|**_Breaking Change: REMOVED_**|
|~~data.Curves[].BaseDepth~~|~~number~~|~~Base Depth~~|~~DEPRECATED: Use `SamplingStop` for consistency. The curves maximum "depth" i.e., the reference value at which the curve has its last non-absent value. The curve may contain further absent values in between TopDepth and BaseDepth. Note that the SamplingDomainType may not be a depth as the property name indicates.~~|**_Breaking Change: REMOVED_**|
|data.Curves[].SamplingStart|number|Sampling Start|The start or smallest value of the ReferenceCurveID, typically the start depth or time of the logging.|**_Breaking Change: REMOVED_**|
|data.Curves[].SamplingStop|number|Sampling Stop|The stop or largest value of the ReferenceCurveID, typically the stop depth or time of the logging.|**_Breaking Change: REMOVED_**|
|data.Curves[].DepthUnit<br> &rarr; [UnitOfMeasure](../../../E-R/reference-data/UnitOfMeasure.1.0.0.md)|string|Depth Unit|Unit of Measure for TopDepth and BaseDepth.|**_Breaking Change: REMOVED_**|
|~~data.Curves[].LogCurveTypeID<br> &rarr; [LogCurveType](../../../E-R/reference-data/LogCurveType.1.1.0.md)~~|~~string~~|~~Log Curve Type Id~~|~~DEPRECATED:  Please use the `LogCurveMainCurveFamily` and the `LogCurveFamily` properties. This property is duplication. The related record id of the Log Curve Type - which is the standard mnemonic chosen by the company - OSDU provides an initial list~~|**_Breaking Change: REMOVED_**|
|~~data.CompanyID<br> &rarr; [Organisation](../../../E-R/master-data/Organisation.1.2.0.md)~~|~~string~~|~~Company ID~~|~~DEPRECATED: Use the Well Log Acquisition schema `Project.Contractors[]` array, or the `LogRuns[].ContractorCompanyID` property if a specific log run is unique to another contractor. The relationship to company who engaged the service company (ServiceCompanyID) to perform the logging.~~|**_Breaking Change: REMOVED_**|
|~~data.LogRemark~~|~~string~~|~~Log Remark~~|~~DEPRECATED: Use the `Remarks` property which utilizes the AbstractRemark fragment, capturing more information about a remark or comment. Log remark provides contextual information during the actual log object acquisition. Explains how the measurement in the wellbore is taken on a point in time or depth. Additional information may be included such as bad weather, tool failure, etc. Usually a part of the log header, log remark contains info specific for an acquisition run, specific for a given logging tool (multiple measurements) and/or a specific interval. In essence, log remark represents the external factors and operational environment, directly or indirectly affecting the measurement quality/uncertainty (dynamically over time/depth) - adding both noise and bias to the measurements.~~|**_Breaking Change: REMOVED_**|

[Back to TOC](#TOC)

---


[Back to TOC](#TOC)

---


[//]: # "End of section Schema Changes"

# Links

* [Back to Milestone](README.md)
* [Back to Migration Guides](../README.md)
* [Back to Guides](../../README.md)