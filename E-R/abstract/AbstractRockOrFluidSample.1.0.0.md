<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# AbstractRockOrFluidSample [Status: Pending]
One-of definition to contain specific RockSample or FluidSample properties
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractRockOrFluidSample:1.0.0`
* Link to &rarr; [Proposal workbook AbstractRockOrFluidSample.1.0.0.xlsx](../../Proposals/abstract/AbstractRockOrFluidSample.1.0.0.xlsx)
* Link to &rarr; [Authoring Schema AbstractRockOrFluidSample.1.0.0.json](../../Authoring/abstract/AbstractRockOrFluidSample.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractRockOrFluidSample.1.0.0.json](../../Generated/abstract/AbstractRockOrFluidSample.1.0.0.json)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
## Table of AbstractRockOrFluidSample Properties (Version 1.0.0)
 
|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|Type|oneOf[0]|enum string|required|Type|The fixed type of sample.|<code>RockSample</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|RockSample|
|_RockSampleProperties_|_oneOf[0]_|_object_|_optional_|_Rock Sample Properties_|_A set of properties for rock sample._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|RockSampleProperties.CondensedSectionInd|oneOf[0]|string|optional|Condensed Section Ind|CONDENSED SECTION INDICATOR: A Y/N flag indicating that this section is a condensed section. In condensed sections, fossils and organic materials tend to be more concentrated than in rapidly deposited sections. May be deposited during transgressions and associated with "maximum flooding surfaces". These form important sequence stratigraphic markers.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|RockSampleProperties.CurrentLength|oneOf[0]|number|optional|Current Length|CURRENT LENGTH: The current length of the sample after any subsamples have been removed from it for analysis or due to loss because of sample crumbling. This value is a running value which is calculated by removing any subsample or loss from the INITIAL_LENGTH. This value should be updated every time the sample length changes. The subsample length being removed can be found in the SAMPLE ORIGIN table and is known as the PORTION_LENGTH.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|RockSampleProperties.CurrentLengthPercent|oneOf[0]|number|optional|Current Length Percent|CURRENT LENGTH PERCENT: The percentage of length remaining from the total length. This is calculated using the current length divided by the total length multiplied by 100%. This percentage should be updated every time the current length changes.This can be compared to the INITIAL_LENGTH_PERCENT for a quick reference to how much sample is left.|(No pattern)|(No format)|UOM:length per length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|RockSampleProperties.CurrentWeight|oneOf[0]|number|optional|Current Weight|CURRENT WEIGHT: The current weight or mass of the sample after processing and preparation. This value is a running value which is calculated by removing any subsample or loss from the initial weight. This value should be updated every time the sample weight changes. The subsample weight being removed can be found in the SAMPLE ORIGIN table and is known as the PORTION_WEIGHT.|(No pattern)|(No format)|UOM:mass|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|RockSampleProperties.CurrentWeightPercent|oneOf[0]|number|optional|Current Weight Percent|CURRENT WEIGHT PERCENT: The percentage of weight remaining from the total weight. This is calculated using the current weight divided by the total weight multiplied by 100%. This percentage should be updated every time the current weight changes. This can be compared to the INITIAL_WEIGHT_PERCENT for a quick reference to how much sample is left.|(No pattern)|(No format)|UOM:mass per mass|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|RockSampleProperties.InitialLength|oneOf[0]|number|optional|Initial Length|INITIAL LENGTH: The initial length is the length of the samples taken from the entire sample before any processing and preparation. This is a representative sample of the TOTAL_LENGTH.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|RockSampleProperties.InitialLengthPercent|oneOf[0]|number|optional|Initial Length Percent|INITIAL LENGTH PERCENT: The initial length percent is the SAMPLE_LENGTH divided by the TOTAL_LENGTH multiplied by 100%. In core drilling, the samples collected are only a small portion of the total length as it would be unreasonable to collect theentire core.|(No pattern)|(No format)|UOM:length per length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|RockSampleProperties.InitialWeight|oneOf[0]|number|optional|Initial Weight|INITIAL WEIGHT: The initial weight of the sample that is procured from the entire sample before any preparation or processing. If using SAMPLE ORIGIN, this value is the sum of the PORTION WEIGHT values.|(No pattern)|(No format)|UOM:mass|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|RockSampleProperties.InitialWeightPercent|oneOf[0]|number|optional|Initial Weight Percent|INITIAL WEIGHT PERCENT: The initial weight percent is the initial weight divided by the total weight multiplied by 100%. This information helps determine how much of the whole sample has been procured for representation.|(No pattern)|(No format)|UOM:mass per mass|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|RockSampleProperties.IntervalPercent|oneOf[0]|number|optional|Interval Percent|PERCENT OF THE INTERVAL COLLECTED: Of the complete interval described by the top and base depths, the percent over which samples were collected.|(No pattern)|(No format)|UOM:length per length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|RockSampleProperties.OilStainedInd|oneOf[0]|string|optional|Oil Stained Ind|OIL STAINED INDICATOR: A Y/N flag indicating whether there are hydrocarbons present or not.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|RockSampleProperties.SampleDiameter|oneOf[0]|number|optional|Sample Diameter|SAMPLE DIAMETER: The diameter of the sample, particularly when created from a core sample. Special core bits are used to remove the cores.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|RockSampleProperties.SampleInterval|oneOf[0]|number|optional|Sample Interval|SAMPLE INTERVAL: The interval at which sample portions are taken. In the particular case of core samples, the intervals are used to reduce the amount of rock core that would be needed to be stored.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|RockSampleProperties.SampleShapeType|oneOf[0]|string|optional|Sample Shape Type|SAMPLE SHAPE TYPE: The shape of the sample, such as cylindrical, square, oblong, amorphous, rectangular, slice, random, etc.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|RockSampleProperties.SampleWidth|oneOf[0]|number|optional|Sample Width|SAMPLE WIDTH: The width of the sample, most commonly used when the sample is a cubic form. For example in maceral analysis the sample is cut into cube before analysis.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|RockSampleProperties.TotalLength|oneOf[0]|number|optional|Total Length|TOTAL LENGTH: The total length is the length of the entire sample before the representative sample is procured from it. The representative sample data is collected as the INITIAL_LENGTH. In well coring, the TOTAL_LENGTH is the length of the core from the based depth to the top depth. In this case the total length can be very long. The INITIAL_LENGTH is the length of the samples that are removed at the sample intervals. These are analyzed or stored.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|Type|oneOf[1]|enum string|required|Type|The fixed type of sample.|<code>FluidSample</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|FluidSample|
|_FluidSampleProperties_|_oneOf[1]_|_object_|_optional_|_FluidSample_|_A set of properties for fluid sample._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|FluidSampleProperties.CollectionPhaseType|oneOf[1]|string|optional|Collection Phase Type|COLLECTION PHASE TYPE: The phase of a sample at collection time, usually solid, gas or liquid. The phase of a sample may change from its original location as it is collected, stored and analyzed (e.g. methane, ethane, propane). Note: During well depletion the pressure will drop which can result in a phase change, this is a phase change at collection. C1 to C3 hydrocarbons may phase change during storage if the temperature and pressure are different from that of the well, this is phase change at storage. Pyrolysis results in a phase change of the sample during analysis.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|FluidSampleProperties.CollectionPress|oneOf[1]|number|optional|Collection Press|COLLECTION PRESSURE: The pressure at which the sample is collected. In well drilling this would be the well pressure.|(No pattern)|(No format)|UOM:pressure|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|FluidSampleProperties.CollectionTemp|oneOf[1]|number|optional|Collection Temp|COLLECTION TEMPERATURE: The temperature at which the sample is collected. In well drilling this would be the well temperature.|(No pattern)|(No format)|UOM:thermodynamic temperature|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|FluidSampleProperties.CurrentVolume|oneOf[1]|number|optional|Current Volume|CURRENT VOLUME: The current volume of the sample after any subsamples have been removed from it for analysis or due to loss because of sample spillage. This value is a running value which is calculated by removing any subsample or loss from the initial volume. This value should be updated every time the sample volume changes. The subsample volume being removed can be found in the SAMPLE ORIGIN table and is known as the PORTION_VOLUME.|(No pattern)|(No format)|UOM:volume|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|FluidSampleProperties.CurrentVolumePercent|oneOf[1]|number|optional|Current Volume Percent|CURRENT VOLUME PERCENT: The percentage of volume remaining from the total volume. This is calculated using the current volume divided by the total volume multiplied by 100%. This percentage should be updated every time the current volume changes. This can be compared to the INITIAL_VOLUME_PERCENT for a quick reference to how much sample is left.|(No pattern)|(No format)|UOM:volume per volume|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|FluidSampleProperties.CylinderPress|oneOf[1]|number|optional|Cylinder Press|CYLINDER PRESSURE: Pressure of the sample storage cylinder. This plays a role in the phase change of the sample.|(No pattern)|(No format)|UOM:pressure|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|FluidSampleProperties.CylinderTemp|oneOf[1]|number|optional|Cylinder Temp|CYLINDER TEMPERATURE: Temperature of the storage cylinder. This plays a role in the phase change of the sample.|(No pattern)|(No format)|UOM:thermodynamic temperature|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|FluidSampleProperties.InitialVolume|oneOf[1]|number|optional|Initial Volume|INITIAL VOLUME: The initial volume is the volume of the samples taken from the entire sample before any processing and preparation. This is a representative sample of the TOTAL_VOLUME.|(No pattern)|(No format)|UOM:volume|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|FluidSampleProperties.InitialVolumePercent|oneOf[1]|number|optional|Initial Volume Percent|INITIAL VOLUME PERCENT: The initial volume percent is initial volume divided by the total volume multiplied by 100%.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|FluidSampleProperties.ReportedMudDesc|oneOf[1]|string|optional|Reported Mud Desc|REPORTED MUD DESCRIPTION: A description of the drilling mud, taking into account the type of mud(clay, polymer or foam), any chemicals used on the mud(Sodium carbonate, sodium hydroxide, lime, etc), viscosity of the mud, etc.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|FluidSampleProperties.ReportedResPress|oneOf[1]|number|optional|Reported Res Press|REPORTED RESEVOIR PRESSURE: The pressure of the reservoir that is reported at the time of collection, there are various methods to measure the pressure. The best measurement is made by bottomhole testing with adequate shut-in time.|(No pattern)|(No format)|UOM:pressure|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|FluidSampleProperties.SeparatorPress|oneOf[1]|number|optional|Separator Press|SEPARATOR PRESSURE: The pressure inside the separator drum. Manipulation of the pressure in the separator could be used to separate the different hydrocarbons in the crude mixture.|(No pattern)|(No format)|UOM:pressure|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|FluidSampleProperties.SeparatorTemp|oneOf[1]|number|optional|Separator Temp|SEPARATOR TEMPERATURE: The temperature inside the separator drum. Manipulation of the temperature in the separator could be used to separate the different hydrocarbons in the crude mixture.|(No pattern)|(No format)|UOM:thermodynamic temperature|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|FluidSampleProperties.StoredPhaseType|oneOf[1]|string|optional|Stored Phase Type|SAMPLE PHASE TYPE: The phase of a sample during storage, usually solid, gas or liquid. The phase of a sample may change from its original location as it is collected, stored and analyzed (e.g. methane, ethane, propane). Note: During well depletion the pressure will drop which can result in a phase change, this is a phase change at collection. C1 to C3 hydrocarbons may phase change during storage if the temperature and pressure are different from that of the well, this is phase change at storage. Pyrolysis results in a phase change of the sampleduring analysis.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|FluidSampleProperties.TotalVolume|oneOf[1]|number|optional|Total Volume|TOTAL VOLUME: The total volume is the volume of the entire sample before the representative sample is procured from it. The representative sample data is collected as the INITIAL_VOLUME. In liquid sampling, the TOTAL_VOLUME is the volume of the entire extracted fluid. In this case the total volume can be very large. The INITIAL_VOLUME is the volume of the samples that are removed at the sample intervals. These are analyzed or stored.|(No pattern)|(No format)|UOM:volume|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# AbstractRockOrFluidSample.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|
|-----|-----|-----|-----|
| Included by | [Sample.1.0.0](../master-data/Sample.1.0.0.md) | allOf | one |
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
 
# E-R Diagram AbstractRockOrFluidSample
 
![AbstractRockOrFluidSample.1.0.0](../_diagrams/abstract/AbstractRockOrFluidSample.1.0.0.png)
 
 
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
_**Copyright 2021, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._