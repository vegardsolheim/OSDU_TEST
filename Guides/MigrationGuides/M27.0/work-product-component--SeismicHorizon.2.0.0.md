<a name="TOC"></a>

[[_TOC_]]

# Migration to `osdu:wks:work-product-component--SeismicHorizon:2.1.0`

Changes between [osdu:wks:work-product-component--SeismicHorizon:2.0.0](../../../E-R/work-product-component/SeismicHorizon.2.0.0.md) and [osdu:wks:work-product-component--SeismicHorizon:2.1.0](../../../E-R/work-product-component/SeismicHorizon.2.1.0.md) are listed below.

[//]: # "The Schema property change table contains manual comments, which must be protected? (Yes/No): No"
[//]: # "Please do not add any comments below this line. The following lines are auto-generated."

# Schema Changes

|Cumulative Name|Value Type|Title|Description|Migration/Recommendation|
|-----|-----|-----|-----|-----|
|data.ControlPointsIDs[]<br> &rarr; [SeismicHorizonControlPoints](../../../E-R/work-product-component/SeismicHorizonControlPoints.1.0.0.md)|string|Control Points IDs|References to SeismicHorizonControlPoints records containing the seed points used to guide horizon tracking when PickingType is 'Seed' or 'Mixed'. Each referenced record represents a set of sparse interpreter picks (or ML training labels) that served as input to automated tracking algorithms. Multiple control point sets may be referenced when the horizon was iteratively refined or when combining picks from different interpreters or interpretation phases. This lineage relationship enables traceability from the final tracked horizon surface back to the original sparse control data.|Added property|

[Back to TOC](#TOC)

---


[//]: # "End of section Schema Changes"

# Links

* [Back to Milestone](README.md)
* [Back to Migration Guides](../README.md)
* [Back to Guides](../../README.md)