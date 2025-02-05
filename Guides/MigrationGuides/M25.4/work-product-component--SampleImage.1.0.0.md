<a name="TOC"></a>

[[_TOC_]]

# Migration to `osdu:wks:work-product-component--SampleImage:1.1.0`

Changes between [osdu:wks:work-product-component--SampleImage:1.0.0](../../../E-R/work-product-component/SampleImage.1.0.0.md) and [osdu:wks:work-product-component--SampleImage:1.1.0](../../../E-R/work-product-component/SampleImage.1.1.0.md) are listed below.

[//]: # "The Schema property change table contains manual comments, which must be protected? (Yes/No): No"
[//]: # "Please do not add any comments below this line. The following lines are auto-generated."

# Schema Changes

|Cumulative Name|Value Type|Title|Description|Migration/Recommendation|
|-----|-----|-----|-----|-----|
|~~data.ImageTypeID<br> &rarr; [RockImageType](../../../E-R/reference-data/RockImageType.1.0.0.md)~~|~~string~~|~~Image Type ID~~|~~DEPRECATED Use the ImageParametersID.ImageTypeID reference value instead. The type of image. Examples include Photograph, Computed Tomography, Thin Section, etc.~~|Deprecated|
|~~data.LightingConditionID<br> &rarr; [ImageLightingCondition](../../../E-R/reference-data/ImageLightingCondition.1.0.1.md)~~|~~string~~|~~Lighting Condition ID~~|~~DEPRECATED Use the ImageParameter.LightingConditionID reference value instead. The type of lighting conditions used when capturing the image. Examples include Ultraviolet, White, Natural, etc~~|Deprecated|
|~~data.Magnification~~|~~number~~|~~Magnification~~|~~DEPRECATED Use the ImageParameter.LensMagnification reference value instead. Magnification of the image~~|Deprecated|

[Back to TOC](#TOC)

---


[//]: # "End of section Schema Changes"

# Links

* [Back to Milestone](README.md)
* [Back to Migration Guides](../README.md)
* [Back to Guides](../../README.md)