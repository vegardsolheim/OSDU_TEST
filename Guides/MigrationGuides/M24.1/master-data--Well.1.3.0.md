<a name="TOC"></a>

[[_TOC_]]

# Migration to `osdu:wks:master-data--Well:1.4.0`

Changes between [osdu:wks:master-data--Well:1.3.0](../../../E-R/master-data/Well.1.3.0.md) and [osdu:wks:master-data--Well:1.4.0](../../../E-R/master-data/Well.1.4.0.md) are listed below.

[//]: # "The Schema property change table contains manual comments, which must be protected? (Yes/No): No"
[//]: # "Please do not add any comments below this line. The following lines are auto-generated."

# Schema Changes

|Cumulative Name|Value Type|Title|Description|Migration/Recommendation|
|-----|-----|-----|-----|-----|
|_data.LocationUncertainty_|_object_|_AbstractLocationUncertainty_|_Uncertainty for well location Fragment Description: Enter a meaningful description for AbstractLocationUncertainty._|Added property|
|data.LocationUncertainty.HorizontalUncertainty|number|Horizontal Uncertainty|The interval (about a given value) that will contain the true value of the measurement at the indicated confidence level. For example, if horizontal uncertainty is 1.5, the horizontal unit is meter and confidence level is 95, this is indicating that the actual horizontal position is expected to fall within a radius of 1.5 meters of the reported horizontal position 95% of the time.|Added property|
|data.LocationUncertainty.VerticalUncertainty|number|Vertical Uncertainty|The interval (about a given value) that will contain the true value of the measurement at the indicated confidence level. For example, if vertical uncertainty is 2, the vertical unit is meter and the confidence level is 95, this is indicating that the actual depth is expected to fall within 2 meters above or below the reported value 95% of the time.|Added property|
|data.LocationUncertainty.ConfidenceLevel|integer|Confidence Level|Confidence level expressed as percentage and indicates the degree of confidence that the prediction will hold. For example, if horizontal uncertainty is 1.5, the horizontal unit is meter and confidence level is 95, this is indicating that the actual horizontal position is expected to fall within a radius of 1.5 meters of the reported horizontal position 95% of the time.|Added property|

[Back to TOC](#TOC)

---


[//]: # "End of section Schema Changes"

# Links

* [Back to Milestone](README.md)
* [Back to Migration Guides](../README.md)
* [Back to Guides](../../README.md)