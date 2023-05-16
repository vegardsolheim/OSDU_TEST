<a name="TOC"></a>

[[_TOC_]]

# Migration to `osdu:wks:work-product-component--FormationIntegrityTest:1.2.0`

Changes between [osdu:wks:work-product-component--FormationIntegrityTest:1.1.0](../../../E-R/work-product-component/FormationIntegrityTest.1.1.0.md) and [osdu:wks:work-product-component--FormationIntegrityTest:1.2.0](../../../E-R/work-product-component/FormationIntegrityTest.1.2.0.md) are listed below.

[//]: # "Please do not add any comments below this line. The following lines are auto-generated."

# Schema Changes

|Cumulative Name|Value Type|Title|Description|Migration/Recommendation|
|-----|-----|-----|-----|-----|
|data.WellboreID &rarr; [Wellbore](../../../E-R/master-data/Wellbore.1.3.0.md)|string|WellboreID|Business natural key or code of the Wellbore to which this record belongs|Changes in Title, Example|
|data.HoleSectionID &rarr; [HoleSection](../../../E-R/master-data/HoleSection.1.2.0.md)|string|Hole Section Identifier|Association to Hole Section in which FIT/LOT is performed|Changes in Title, Description|
|data.OperationsReportID &rarr; [OperationsReport](../../../E-R/master-data/OperationsReport.1.3.0.md)|string|OperationsReportID|Operations report where the FIT/LOT test operation is described. Populated from Operations Report - used to pull Rig Name via Rig associated to  Report.|Changes in Title, Description|
|_data.VerticalMeasurement_|_object_|_AbstractFacilityVerticalMeasurement_|_The well vertical measurement elevation reference for  test MD and TVD. Fragment Description: A location along a wellbore, _usually_ associated with some aspect of the drilling of the wellbore, but not with any intersecting _subsurface_ natural surfaces._|Changes in Description|
|data.TestDateTime|string|Test Date/time|Date/time well integrity test was performed.|Changes in Title, Description|
|data.MudBaseType &rarr; [MudBaseType](../../../E-R/reference-data/MudBaseType.1.0.0.md)|string|Mud Base Type|Type of mud base|Changes in Description|
|data.SurfaceMudWeight|number|Surface Mud Weight|Mud Weight at surface at time of test|Changes in Description, Example|
|data.StaticDownholeMudWeight|number|Static Downhole Mud Weight|Static Downhole Mud Weight|Changes in Example|
|data.StaticDownholeMudWeightSource|string|Static Downhole Mud Weight Source|Source of Static Downhole Mud Weight|Changes in Description, Example|
|data.SurfaceCalculatedInflectionPointDHEMW|number|Surface Calculated Inflection Point Downhole Equivalent Mud Weight|Surface calculated Downhole Inflection Point Equivalent Mud Weight|Changes in Example|
|data.SurfaceCalculatedDHEMWMax|number|Surface Calculated DH EMW Max|Surface calculated Downhole Inflection Point Equivalent Mud Weight Maximum|Changes in Example|
|data.SurfaceCalculated5MinDHShutInEMW|number|Surface Calculated 5 Minute Downhole Shut In Equivalent Mud Weight|Surface Calculated 5 Minute Downhole Shut In Equivalent Mud Weight|Changes in Example|
|data.PWDInflectionPointEMW|number|PWD Inflection Point EMW|Pressure While Drilling Inflection Point Equivalent Mud Weight (calculated).|Changes in Example|
|data.PWDMaxPressureEMW|number|PWD Maximum Pressure EMW|Pressure While Drilling Maximum Pressure Equivalent Mud Weight.|Changes in Example|
|data.PWD5MinShutInEMW|number|PWD 5 Minute Shut In EMW|PWD 5 Minute Shut In Equivalent Mud Weight (calculated)|Changes in Example|
|data.PWDAdjustedSurfaceMaxEMW|number|PWD Adjusted Surface Maximum EMW|PWD Adjusted Surface Maximum EMW|Changes in Example|
|data.CementInflectionPointDownholeEMW|number|Cement Inflection Point Downhole EMW|Cement Inflection Point Downhole Equivalent Mud Weight|Changes in Example|
|data.CementMaxPointDownholeEMW|number|Cement Max Point Downhole EMW|Cement Max Point Downhole Equivalent Mud Weight|Changes in Example|
|data.Cement5MinShutInPointDownholeEMW|number|Cement 5 Min ShutIn Point Downhole EMW|Cement 5 Min ShutIn Point Downhole Equivalent Mud Weight|Changes in Example|
|data.VolumePressureResponses[].PressureDataSource &rarr; [FormationIntegrityPressureDataSource](../../../E-R/reference-data/FormationIntegrityPressureDataSource.1.0.0.md)|string|Pressure Data Source|Pressure Data Source|Changes in Title|
|data.VolumePressureResponses[].SequenceNumber|integer|Sequence Number|Sequence Number|Changes in Title|
|data.VolumePressureResponses[].ElapsedTime|number|Elapsed Time|Elapsed Time|Changes in Title|
|data.VolumePressureResponses[].PumpRate|number|Pump Rate|Pump Rate|Changes in Title|
|data.VolumePressureResponses[].PumpedVolume|number|Pumped Volume|Pumped Volume|Changes in Title|
|data.VolumePressureResponses[].SurfacePressure|number|Surface Pressure|Surface Pressure|Changes in Description|
|data.VolumePressureResponses[].SurfacePressureSource &rarr; [FormationIntegritySurfacePressureDataSource](../../../E-R/reference-data/FormationIntegritySurfacePressureDataSource.1.0.0.md)|string|Surface Pressure Source|Source for surface pressure measurement|Changes in Title|
|data.VolumePressureResponses[].PWDElapsedTime|number|PWD Elapsed Time|PWD Elapsed Time|Changes in Description, Frame of Reference|
|data.VolumePressureResponses[].PWDPressure|number|PWD Pressure|PWD Pressure|Changes in Description, Frame of Reference|
|data.VolumePressureResponses[].FlowInRate|number|Flow In Rate|Flow In Rate|Changes in Description|
|data.VolumePressureResponses[].FlowOutRate|number|Flow Out Rate|Flow Out Rate|Changes in Description|
|data.VolumePressureResponses[].ChokeAOpenPercent|number|Choke A Open Percent|Choke A Open in fixed % (percent) unit. No unit conversion supported.|Changes in Description|
|data.VolumePressureResponses[].Remark|string|Remark|Remark|Added property|

[Back to TOC](#TOC)

---


[//]: # "End of section Schema Changes"

# Links

* [Back to Milestone](README.md)
* [Back to Migration Guides](../README.md)
* [Back to Guides](../../README.md)