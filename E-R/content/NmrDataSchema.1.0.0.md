<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# NmrDataSchema [Status: Pending]
No Description
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:content--NmrDataSchema:1.0.0`
* Schema status: DEVELOPMENT
* First deployed with milestone M25.1, tag v0.28.1
* Link to &rarr; Proposal workbook [NmrDataSchema.1.0.0.xlsx](../../Proposals/content/NmrDataSchema.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema NmrDataSchema.1.0.0.json](../../Authoring/content/NmrDataSchema.1.0.0.json)
* Link to &rarr; [Generated Schema NmrDataSchema.1.0.0.json](../../Generated/content/NmrDataSchema.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource NmrDataSchema.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/content/NmrDataSchema.1.0.0.json)
* Link to &rarr; [Example Record NmrDataSchema.1.0.0.json](../../Examples/content/NmrDataSchema.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams NmrDataSchema


## Outgoing Relationships for NmrDataSchema

![NmrDataSchema](../_diagrams/content/NmrDataSchema.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## NmrDataSchema Referenced by other Entities

![NmrDataSchema](../_diagrams/content/NmrDataSchema.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# NmrDataSchema Properties

## Table of NmrDataSchema Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|SamplesAnalysisID<br> &rarr; [SamplesAnalysis](../work-product-component/SamplesAnalysis.1.0.0.md)| |string|required|Samples Analysis Id|(No description)|<code>^[\w\-\.]+:work-product-component\-\-SamplesAnalysis:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [SamplesAnalysis](../work-product-component/SamplesAnalysis.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|SampleID<br> &rarr; [Sample](../master-data/Sample.2.1.0.md)| |string|required|Sample Id|(No description)|<code>^[\w\-\.]+:master-data\-\-Sample:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [Sample](../master-data/Sample.2.1.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_NMRTest[]_| |_object_|_optional_|_NMRTest_|_-_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|NMRTest[].TestCondition| |string|optional|Test Condition|The sample condition at which the NMR test was conducted|<code>^[\w\-\.]+:reference-data\-\-NMRTestCondition:[\w\-\.\:\%]+:[0-9]*$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_NMRTest[].NMRTestSteps[]_| |_object_|_optional_|_NMR Test Steps_|_The dynamic core nmr test steps_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|_NMRTest[].NMRTestSteps[].CumulativeWaterSaturation_| |_object_|_optional_|_CumulativeWaterSaturation_|_Cumulative water saturation_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|NMRTest[].NMRTestSteps[].CumulativeWaterSaturation.Value| |number|optional|Value|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|NMRTest[].NMRTestSteps[].CumulativeWaterSaturation.UnitOfMeasure<br> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)| |string|optional|Unit Of Measure|(No description)|<code>^[\w\-\.]+:reference-data\-\-UnitOfMeasure:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_NMRTest[].NMRTestSteps[].CumulativeVolume_| |_object_|_optional_|_CumulativeVolume_|_Cumulative volume of fluid calculated based on amplitude measurement_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|NMRTest[].NMRTestSteps[].CumulativeVolume.Value| |number|optional|Value|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|NMRTest[].NMRTestSteps[].CumulativeVolume.UnitOfMeasure<br> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)| |string|optional|Unit Of Measure|(No description)|<code>^[\w\-\.]+:reference-data\-\-UnitOfMeasure:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_NMRTest[].NMRTestSteps[].CumulativePorosity_| |_object_|_optional_|_CumulativePorosity_|_Cumulative porosity of the core plug_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|NMRTest[].NMRTestSteps[].CumulativePorosity.Value| |number|optional|Value|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|NMRTest[].NMRTestSteps[].CumulativePorosity.UnitOfMeasure<br> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)| |string|optional|Unit Of Measure|(No description)|<code>^[\w\-\.]+:reference-data\-\-UnitOfMeasure:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|NMRTest[].NMRTestSteps[].CumulativePorosity.PorosityType<br> &rarr; [PorosityMeasurementType](../reference-data/PorosityMeasurementType.1.0.1.md)| |string|optional|Porosity Type|(No description)|<code>^[\w\-\.]+:reference-data\-\-PorosityMeasurementType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [PorosityMeasurementType](../reference-data/PorosityMeasurementType.1.0.1.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_NMRTest[].NMRTestSteps[].IncrementalWaterSaturation_| |_object_|_optional_|_IncrementalWaterSaturation_|_Incremental water saturation_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|NMRTest[].NMRTestSteps[].IncrementalWaterSaturation.Value| |number|optional|Value|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|NMRTest[].NMRTestSteps[].IncrementalWaterSaturation.UnitOfMeasure<br> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)| |string|optional|Unit Of Measure|(No description)|<code>^[\w\-\.]+:reference-data\-\-UnitOfMeasure:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_NMRTest[].NMRTestSteps[].IncrementalPorosity_| |_object_|_optional_|_IncrementalPorosity_|_Incremental porosity of the core plug_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|NMRTest[].NMRTestSteps[].IncrementalPorosity.Value| |number|optional|Value|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|NMRTest[].NMRTestSteps[].IncrementalPorosity.UnitOfMeasure<br> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)| |string|optional|Unit Of Measure|(No description)|<code>^[\w\-\.]+:reference-data\-\-UnitOfMeasure:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|NMRTest[].NMRTestSteps[].IncrementalPorosity.PorosityType<br> &rarr; [PorosityMeasurementType](../reference-data/PorosityMeasurementType.1.0.1.md)| |string|optional|Porosity Type|(No description)|<code>^[\w\-\.]+:reference-data\-\-PorosityMeasurementType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [PorosityMeasurementType](../reference-data/PorosityMeasurementType.1.0.1.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_NMRTest[].NMRTestSteps[].IncrementalVolume_| |_object_|_optional_|_IncrementalVolume_|_Incremental volume of fluid calculated based on amplitude measurement_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|NMRTest[].NMRTestSteps[].IncrementalVolume.Value| |number|optional|Value|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|NMRTest[].NMRTestSteps[].IncrementalVolume.UnitOfMeasure<br> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)| |string|optional|Unit Of Measure|(No description)|<code>^[\w\-\.]+:reference-data\-\-UnitOfMeasure:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_NMRTest[].NMRTestSteps[].T2FullySaturated_| |_object_|_optional_|_T2FullySaturated_|_T2 (transverse or spin-spin relaxation) when the sample is fully saturated_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|NMRTest[].NMRTestSteps[].T2FullySaturated.Value| |number|optional|Value|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|NMRTest[].NMRTestSteps[].T2FullySaturated.UnitOfMeasure<br> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)| |string|optional|Unit Of Measure|(No description)|<code>^[\w\-\.]+:reference-data\-\-UnitOfMeasure:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_NMRTest[].NMRTestSteps[].T2PartiallySaturated_| |_object_|_optional_|_T2PartiallySaturated_|_T2 (transverse or spin-spin relaxation) when the sample is partially saturated_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|NMRTest[].NMRTestSteps[].T2PartiallySaturated.Value| |number|optional|Value|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|NMRTest[].NMRTestSteps[].T2PartiallySaturated.UnitOfMeasure<br> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)| |string|optional|Unit Of Measure|(No description)|<code>^[\w\-\.]+:reference-data\-\-UnitOfMeasure:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_NMRTest[].NMRTestSteps[].T1CumulativePorosity_| |_object_|_optional_|_T1CumulativePorosity_|_Cumulative porosity of the core plug based on T1_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|NMRTest[].NMRTestSteps[].T1CumulativePorosity.Value| |number|optional|Value|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|NMRTest[].NMRTestSteps[].T1CumulativePorosity.UnitOfMeasure<br> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)| |string|optional|Unit Of Measure|(No description)|<code>^[\w\-\.]+:reference-data\-\-UnitOfMeasure:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_NMRTest[].NMRTestSteps[].T1CumulativeWaterSaturation_| |_object_|_optional_|_T1CumulativeWaterSaturation_|_Cumulative water saturation of the core plug based on T1_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|NMRTest[].NMRTestSteps[].T1CumulativeWaterSaturation.Value| |number|optional|Value|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|NMRTest[].NMRTestSteps[].T1CumulativeWaterSaturation.UnitOfMeasure<br> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)| |string|optional|Unit Of Measure|(No description)|<code>^[\w\-\.]+:reference-data\-\-UnitOfMeasure:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_NMRTest[].NMRTestSteps[].T1IncrementalPorosity_| |_object_|_optional_|_T1IncrementalPorosity_|_Incremental porosity of the core plug based on T1_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|NMRTest[].NMRTestSteps[].T1IncrementalPorosity.Value| |number|optional|Value|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|NMRTest[].NMRTestSteps[].T1IncrementalPorosity.UnitOfMeasure<br> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)| |string|optional|Unit Of Measure|(No description)|<code>^[\w\-\.]+:reference-data\-\-UnitOfMeasure:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_NMRTest[].NMRTestSteps[].T1IncrementalWaterSaturation_| |_object_|_optional_|_T1IncrementalWaterSaturation_|_Incremental water saturation of the core plug based on T1_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|NMRTest[].NMRTestSteps[].T1IncrementalWaterSaturation.Value| |number|optional|Value|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|NMRTest[].NMRTestSteps[].T1IncrementalWaterSaturation.UnitOfMeasure<br> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)| |string|optional|Unit Of Measure|(No description)|<code>^[\w\-\.]+:reference-data\-\-UnitOfMeasure:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_NMRTest[].NMRSummaryData_| |_object_|_optional_|_NMR Summary Data_|_(No description)_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|_NMRTest[].NMRSummaryData.BoundFluidBVI_| |_object_|_optional_|_BoundFluidBVI_|_Bound fluid following sample desaturation, relative to pore volume_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|NMRTest[].NMRSummaryData.BoundFluidBVI.Value| |number|optional|Value|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|NMRTest[].NMRSummaryData.BoundFluidBVI.UnitOfMeasure<br> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)| |string|optional|Unit Of Measure|(No description)|<code>^[\w\-\.]+:reference-data\-\-UnitOfMeasure:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_NMRTest[].NMRSummaryData.NMRT2BoundFluidRelativetoPoreVolume_| |_object_|_optional_|_NMRT2BoundFluidRelativetoPoreVolume_|_NMR t2 bound fluid relative to pore volume_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|NMRTest[].NMRSummaryData.NMRT2BoundFluidRelativetoPoreVolume.Value| |number|optional|Value|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|NMRTest[].NMRSummaryData.NMRT2BoundFluidRelativetoPoreVolume.UnitOfMeasure<br> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)| |string|optional|Unit Of Measure|(No description)|<code>^[\w\-\.]+:reference-data\-\-UnitOfMeasure:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|NMRTest[].NMRSummaryData.DisplacedFluid| |string|optional|Displaced Fluid|(No description)|<code>^[\w\-\.]+:reference-data\-\-DisplacedFluidType:[\w\-\.\:\%]+:[0-9]*$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_NMRTest[].NMRSummaryData.EchoSpacing_| |_object_|_optional_|_EchoSpacing_|_echo spacing Te_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|NMRTest[].NMRSummaryData.EchoSpacing.Value| |number|optional|Value|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|NMRTest[].NMRSummaryData.EchoSpacing.UnitOfMeasure<br> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)| |string|optional|Unit Of Measure|(No description)|<code>^[\w\-\.]+:reference-data\-\-UnitOfMeasure:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_NMRTest[].NMRSummaryData.FreeFluidFFI_| |_object_|_optional_|_FreeFluidFFI_|_free fluid following sample desaturation, relative to pore volume_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|NMRTest[].NMRSummaryData.FreeFluidFFI.Value| |number|optional|Value|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|NMRTest[].NMRSummaryData.FreeFluidFFI.UnitOfMeasure<br> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)| |string|optional|Unit Of Measure|(No description)|<code>^[\w\-\.]+:reference-data\-\-UnitOfMeasure:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_NMRTest[].NMRSummaryData.NMRT2FreeFluid_| |_object_|_optional_|_NMRT2FreeFluid_|_nmr t2 free fluid expressed relative to pore volume_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|NMRTest[].NMRSummaryData.NMRT2FreeFluid.Value| |number|optional|Value|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|NMRTest[].NMRSummaryData.NMRT2FreeFluid.UnitOfMeasure<br> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)| |string|optional|Unit Of Measure|(No description)|<code>^[\w\-\.]+:reference-data\-\-UnitOfMeasure:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|NMRTest[].NMRSummaryData.InjectedFluid| |string|optional|Injected Fluid|(No description)|<code>^[\w\-\.]+:reference-data\-\-InjectionFluidType:[\w\-\.\:\%]+:[0-9]*$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_NMRTest[].NMRSummaryData.Porosity[]_| |_object_|_optional_|_Porosity_|_-_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|NMRTest[].NMRSummaryData.Porosity[].Value| |number|optional|Value|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|NMRTest[].NMRSummaryData.Porosity[].UnitOfMeasure<br> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)| |string|optional|Unit Of Measure|(No description)|<code>^[\w\-\.]+:reference-data\-\-UnitOfMeasure:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|NMRTest[].NMRSummaryData.Porosity[].PorosityType<br> &rarr; [PorosityMeasurementType](../reference-data/PorosityMeasurementType.1.0.1.md)| |string|optional|Porosity Type|(No description)|<code>^[\w\-\.]+:reference-data\-\-PorosityMeasurementType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [PorosityMeasurementType](../reference-data/PorosityMeasurementType.1.0.1.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_NMRTest[].NMRSummaryData.Permeability[]_| |_object_|_optional_|_Permeability_|_-_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|NMRTest[].NMRSummaryData.Permeability[].Value| |number|optional|Value|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|NMRTest[].NMRSummaryData.Permeability[].UnitOfMeasure<br> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)| |string|optional|Unit Of Measure|(No description)|<code>^[\w\-\.]+:reference-data\-\-UnitOfMeasure:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|NMRTest[].NMRSummaryData.Permeability[].PermeabilityType<br> &rarr; [PermeabilityMeasurementType](../reference-data/PermeabilityMeasurementType.1.0.1.md)| |string|optional|Permeability Type|(No description)|<code>^[\w\-\.]+:reference-data\-\-PermeabilityMeasurementType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [PermeabilityMeasurementType](../reference-data/PermeabilityMeasurementType.1.0.1.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_NMRTest[].NMRSummaryData.Swirr_| |_object_|_optional_|_Swirr_|_irreducible water saturation relative to pore volume_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|NMRTest[].NMRSummaryData.Swirr.Value| |number|optional|Value|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|NMRTest[].NMRSummaryData.Swirr.UnitOfMeasure<br> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)| |string|optional|Unit Of Measure|(No description)|<code>^[\w\-\.]+:reference-data\-\-UnitOfMeasure:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_NMRTest[].NMRSummaryData.NMRT2Swirr_| |_object_|_optional_|_NMRT2Swirr_|_nmr t2 irreducible water saturation relative to pore volume_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|NMRTest[].NMRSummaryData.NMRT2Swirr.Value| |number|optional|Value|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|NMRTest[].NMRSummaryData.NMRT2Swirr.UnitOfMeasure<br> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)| |string|optional|Unit Of Measure|(No description)|<code>^[\w\-\.]+:reference-data\-\-UnitOfMeasure:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_NMRTest[].NMRSummaryData.T2CutOff_| |_object_|_optional_|_T2CutOff_|_t2 cut off time_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|NMRTest[].NMRSummaryData.T2CutOff.Value| |number|optional|Value|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|NMRTest[].NMRSummaryData.T2CutOff.UnitOfMeasure<br> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)| |string|optional|Unit Of Measure|(No description)|<code>^[\w\-\.]+:reference-data\-\-UnitOfMeasure:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_NMRTest[].NMRSummaryData.T2Mean_| |_object_|_optional_|_T2Mean_|_Average of T2 relaxation time_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|NMRTest[].NMRSummaryData.T2Mean.Value| |number|optional|Value|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|NMRTest[].NMRSummaryData.T2Mean.UnitOfMeasure<br> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)| |string|optional|Unit Of Measure|(No description)|<code>^[\w\-\.]+:reference-data\-\-UnitOfMeasure:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_NMRTest[].NMRSummaryData.Temperature_| |_object_|_optional_|_Temperature_|_Test temperature_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|NMRTest[].NMRSummaryData.Temperature.Value| |number|optional|Value|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|NMRTest[].NMRSummaryData.Temperature.UnitOfMeasure<br> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)| |string|optional|Unit Of Measure|(No description)|<code>^[\w\-\.]+:reference-data\-\-UnitOfMeasure:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_NMRTest[].NMRSummaryData.PoreVolume_| |_object_|_optional_|_PoreVolume_|_Pore Volume_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|NMRTest[].NMRSummaryData.PoreVolume.Value| |number|optional|Value|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|NMRTest[].NMRSummaryData.PoreVolume.UnitOfMeasure<br> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)| |string|optional|Unit Of Measure|(No description)|<code>^[\w\-\.]+:reference-data\-\-UnitOfMeasure:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_NMRTest[].NMRSummaryData.NetConfiningStress_| |_object_|_optional_|_NetConfiningStress_|_Net Confining Stress_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|NMRTest[].NMRSummaryData.NetConfiningStress.Value| |number|optional|Value|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|NMRTest[].NMRSummaryData.NetConfiningStress.UnitOfMeasure<br> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)| |string|optional|Unit Of Measure|(No description)|<code>^[\w\-\.]+:reference-data\-\-UnitOfMeasure:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# About the Report

The report presents the un-wrapped schema, i.e. any schema fragment inclusions are chased and included. The nested structure of the schema is represented by a "." notation. Example:
```
{
  "PropertyBlock": {
    "NestedProperty": "Value"
  }
}
```
This results into the "Cumulative Name" `PropertyBlock.NestedProperty`.
The documentation of the `PropertyBlock` object will appear in _italic_.

DEPRECATED properties or sub-structures are marked with ~~strike through text~~.

Arrays are indicated in "Cumulative Name" by `[]`.

In some places the schema uses the `oneOf` JSON schema keyword. The array members represent schema options or alternatives. Only one option is realized in a specific record. For the documentation the alternatives are listed in the "Parent Type" column with the `oneOf[n]` label; "n" represents the running number of the option in the `oneOf` array.


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)

# Copyright Notice
_**Copyright 2024, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._