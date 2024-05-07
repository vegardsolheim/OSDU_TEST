<a name="TOC"></a>

[[_TOC_]]

# Migration to `osdu:wks:work-product-component--RockImage:1.4.0`

Changes between [osdu:wks:work-product-component--RockImage:1.3.0](../../../E-R/work-product-component/RockImage.1.3.0.md) and [osdu:wks:work-product-component--RockImage:1.4.0](../../../E-R/work-product-component/RockImage.1.4.0.md) are listed below.

[//]: # "The Schema property change table contains manual comments, which must be protected? (Yes/No): No"
[//]: # "Please do not add any comments below this line. The following lines are auto-generated."

# Schema Changes

* Changed Description
  * Old Description: _An image taken of a rock sample such as a core, sidewall core or thin section slide. An image could be a photograph, scan, etc representing a visual representation of the rock sample._
  * New Description: **_An image captured of a sample or specimen, such as a core, sidewall core, or thin section slide. This image, which may be in the form of a photograph, scan, or similar, provides a visual depiction of the sample._**

|Cumulative Name|Value Type|Title|Description|Migration/Recommendation|
|-----|-----|-----|-----|-----|
|~~data.RockSampleIDs[]<br> &rarr; [RockSample](../../../E-R/master-data/RockSample.1.1.0.md)~~|~~string~~|~~RockSampleID~~|~~DEPRECATED: Please refer to and use the Sample record via the SampleID property below.  The rock sample that this image relates to. One or many RockSample are permitted. Preferred relationship~~|Deprecated|
|data.SampleIDs[]<br> &rarr; [Sample](../../../E-R/master-data/Sample.2.1.0.md)|string|Sample IDs|The sample that this image relates to. One or many Sample relationships are permitted. The Sample object captures attributes of a sample/ specimen (rock or fluid) acquired either through an original acquisition event, sub-sampling event, generated from recombination of other samples / specimens or derived through the application of some laboratory process on the parent sample.|Added property|
|~~data.CoringID<br> &rarr; [Coring](../../../E-R/master-data/Coring.1.1.0.md)~~|~~string~~|~~CoringID~~|~~DEPRECATED: Please refer to the Sample.SampleAcquisition[] and Sample.SampleAcquisitionDetail [] components within the SampleID record.   The associated coring activity. Optional relationship if RockSampleID is populated and CoringID is populated~~|Deprecated|

[Back to TOC](#TOC)

---


[//]: # "End of section Schema Changes"

# Links

* [Back to Milestone](README.md)
* [Back to Migration Guides](../README.md)
* [Back to Guides](../../README.md)