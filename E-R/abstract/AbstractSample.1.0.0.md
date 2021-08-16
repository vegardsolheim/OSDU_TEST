<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# AbstractSample [Status: Pending]
The sample table is used to store the physical properties and the most primary information about the sample. A row in this table may be a complete initial sample or a portion of that sample that is used for analysis. A sample may be collected during onshore or offshore well drilling operations, from a stratigraphic field station (i.e., outcrop), measured section or from any other location. These samples are used in a variety of technical analysis, including chemical, biostratigraphic, geochemical and radiometric.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractSample:1.0.0`
* Link to &rarr; [Proposal workbook AbstractSample.1.0.0.xlsx](../../Proposals/abstract/AbstractSample.1.0.0.xlsx)
* Link to &rarr; [Authoring Schema AbstractSample.1.0.0.json](../../Authoring/abstract/AbstractSample.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractSample.1.0.0.json](../../Generated/abstract/AbstractSample.1.0.0.json)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
## Table of AbstractSample Properties (Version 1.0.0)
 
|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|SampleID| |string|optional|Sample ID|SAMPLE IDENTIFIER: Unique identifier for a sample used in technical analysis.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|RockSampleIdentifier| |string|optional|Rock Sample Identifier|Business key that identifies this RockSample. E.g. CoreLab-PLUG-1 with format: <Source>-<SampleType>-<SampleNo>|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|CoreID &rarr; [Core](../master-data/Core.1.0.0.md)| |string|optional|Core ID|If the sample originates from a Core then CordID Identifies the Core, from which this sample is created from it directly. This property is not populated for Outcrop samples.|<code>^[\w\-\.]+:master-data\-\-Core:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [Core](../master-data/Core.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ParentSampleID &rarr; [RockSample](../master-data/RockSample.1.0.0.md)| |string|optional|Parent Sample ID|Identifies the RockSample from which this sample is created from it directly.|<code>^[\w\-\.]+:master-data\-\-RockSample:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [RockSample](../master-data/RockSample.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|IsActive| |boolean|optional|Is Active|ACTIVE INDICATOR: A Y or N flag indicating whether this row of data is currently either active/valid (true) or inactive/invalid (false).|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|BottomDepth| |number|optional|Bottom Depth|The depth of the base of the rock sample.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|BaseMD| |number|optional|Base MD|BASE MEASURED DEPTH: The bottom or lower depth from which this sample is collected. In well drilling, the bottom of the well is the base measured depth and this depth is used as the lower limit in calculating the total length of the well.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|BaseStratUnitID| |string|optional|Base Strat Unit ID|BASE STRATIGRAPHY UNIT IDENTIFIER: A unique identifier for a stratigraphy unit at the bottom of the well.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|CollectedByOrganisationID &rarr; [Organisation](../master-data/Organisation.1.0.0.md)| |string|optional|Collected By Organisation ID|COLLECTED BY Organisation (BUSINESS ASSOCIATE) IDENTIFIER: A unique identifier that can be used to distinguish the business associate that collected the sample.|<code>^[\w\-\.]+:master-data\-\-Organisation:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [Organisation](../master-data/Organisation.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|CollectedDate| |string|optional|Collected Date|COLLECTED_DATE: The date the sample was collected. In cases where the collection process takes more than one day, the date when the first portion of the sample is collected is used.|(No pattern)|date-time|DateTime|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|CollectedEquipmentID| |string|optional|Collected Equipment ID|COLLECTED EQUIPMENT IDENTIFIER: A unique identifier that distinguishes the particular equipment used in the collection process. Specific information regarding the equipment can be found in the equipment database (equipment service dates, warranties, parts, etc).|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|CollectedForOrganisationID &rarr; [Organisation](../master-data/Organisation.1.0.0.md)| |string|optional|Collected for Organisation ID|COLLECTED FOR Organisation (BUSINESS ASSOCIATE) IDENTIFIER: Identifier for the organisation/business associate that the sample(s) was collected for (e.g. Individual, department, company, government, etc).|<code>^[\w\-\.]+:master-data\-\-Organisation:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [Organisation](../master-data/Organisation.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|CollectedTime| |string|optional|Collected Time|COLLECTED TIME: The time at which the first portion of the sample is collected.|(No pattern)|date-time|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|CollectionType| |string|optional|Collection Type|SAMPLE ANALYSIS COLLECTION TYPE: The type of collection method used for gathering this sample, such as for daily tests, weekly tests, spot analysis, etc.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|CompositeSampleCount| |integer|optional|Composite Sample Count|COMPOSITE SAMPLE COUNT: The number of samples that are blended or used in order to create a single composite sample. This number should always be a whole number.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|CompositeSampleInd| |string|optional|Composite Sample Ind|COMPOSITE SAMPLE INDICATOR: A Y/N flag indicating whether this sample is a composite sample. Composite samples are constructed by combining portions of other samples. Full information about which samples are used as input to this one are derived from SAMPLE ORIGIN.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|DestroyedDate| |string|optional|Destroyed Date|DESTROYED DATE: The date that this sample is physically destroyed.|(No pattern)|date-time|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ExpiryDate| |string|optional|Expiry Date|EXPIRY DATE: The date that the data in this row is no longer active or in effect.|(No pattern)|date-time|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|PhysicalItemID| |string|optional|Physical Item ID|PHYSICAL ITEM IDENTIFIER: A unique identifier for the physical item that contains the actual sample. In some cases, the sample is divided into portions; in this case, each portion is described in SAMPLE_ORIGIN and a foreign key from RM PHYSICAL ITEM identifies the location of the sample itself. Note that these foreign keys are provided as a denormalized column. The nominal location for this information is RM_INFO_ITEM_CONTENT.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|Remark| |string|optional|Remark|REMARK: Narrative remarks about this row of data.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|SampleCount| |integer|optional|Sample Count|SAMPLE COUNT: The quantity of samples collected that the total sample is comprised of.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|SampleQuality| |string|optional|Sample Quality|SAMPLE QUALITY: The overall quality of the sample taken, such as good, fair, poor. Generally, quality decreases in this order: whole core, sidewall core, cuttings or outcrop samples.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|SampleQualityDescription| |string|optional|Sample Quality Description|SAMPLE QUALITY DESCRIPTION: Narrative description of the quality of the sample in general. Note that this observation may or may not be the same as the observation noted during a particular analysis, as the sample itself may have different properties, or the observer may be noting different aspects of the condition of the sample. For example, a sample that is noted to be in good condition in general (appropriate for analysis) may be qualified as biodegraded during geochemical analysis.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|SampleReferenceNum| |string|optional|Sample Reference Num|REFERENCE NUMBER: the number or identifier given to this sample portion in the field for identification purposes. For legal reasons, this number accompanies the sample together with a chain of custody (in PPDM's Record Management module) to show provenance.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|SampleNo| |string|optional|Sample Number|The data vendor assigned sample number.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|SampleTypeID &rarr; [SampleType](../reference-data/SampleType.1.0.0.md)| |string|optional|Sample Type ID|Identifies a rock sample type.  E.g. Core, Cuttings, Core Slab, Core Plug, Core Chip, Slides.|<code>^[\w\-\.]+:reference-data\-\-SampleType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [SampleType](../reference-data/SampleType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|Source| |string|optional|Source|SOURCE: The individual, company, state, or government agency designated as the source of information for this row.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|DataSource| |string|optional|Data Source|The person, vendor or other provider of this information.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|DesignatedSource| |string|optional|Designated Source|The individual, company, state, or government agency designated as the source of information for this record.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|StoredEquipmentID| |string|optional|Stored Equipment ID|STORED EQUIPMENT IDENTIFIER: A unique identifier for the equipment used to store the samples. For example, fridge, cylinder, tank, etc.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|StratNameSetID| |string|optional|Strat Name Set ID|STRAT NAME SET IDENTIFIER: Unique identifier for the stratigraphic name set. A stratigraphic name set is an unordered collection of stratigraphic units, that may be in use for a Lexicon, a geographic area, a project, a company, etc.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|IsSubSample| |boolean|optional|Is SubSample|SUB SAMPLE INDICATOR: A true/false flag indicating that this sample contains a subsample or a portion of an original, parent sample. This information is important, since samples may not be fully homogeneous in form or content. As a consequence, studies done on different subsamples from the same parent sample may result in different analysis results. Information about how samples and sub samples are related to each other is captured in SAMPLE ORIGIN.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|TopMD| |number|optional|Top MD|TOP MEASURED DEPTH: The top or upper depth from which this sample was collected. This depth is used as the upper limit in the total length of the sample.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|TopDepth| |number|optional|Top Depth|The depth of the top of the rock sample.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|TopStratUnitID| |string|optional|Top Strat Unit ID|TOP STRATIGRAPHY UNIT IDENTIFIER: A unique identifier for a stratigraphy unit at the top of the well.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|WellDatumType| |string|optional|Well Datum Type|WELL DATUM TYPE: Identifies the various type of well datums that may be used as elevation reference datums. For example kelly bushing, ground, derrick floor, casing flange or sea level.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|IsDigitallyAvailable| |boolean|optional|Is Digitally Available|Indicates if the rock sample is available in digital form (true or false).|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|SampleAmount| |number|optional|Sample Amount|The measured amount of rock sample.|(No pattern)|(No format)|UOM:|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|SampleAcquiredDate| |string|optional|Sample Acquired Date|The date that the sample was acquired.|(No pattern)|date-time|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_SampleStorageLocations[]_|_[AbstractSampleStorageLocation.1.0.0](AbstractSampleStorageLocation.1.0.0.md)_|_object_|_optional_|_AbstractSampleStorageLocation_|_An array containing the name of the locations where the material sample is stored. It can be stored in more than one location over time. Fragment Description: A schema fragment holding the reference to the sample storage facility and dates when the sample went into and left the storage facility._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_flattened_|_(Not derived)_|_(No natural key)_|_(No example)_|
|SampleStorageLocations[].SampleStorageFacilityID &rarr; [SampleStorageFacility](../master-data/SampleStorageFacility.1.0.0.md)|[AbstractSampleStorageLocation.1.0.0](AbstractSampleStorageLocation.1.0.0.md)|string|optional|Rock Storage Facility ID|The reference to the Rock Storage Facility, where the sample is stored.|<code>^[\w\-\.]+:master-data\-\-SampleStorageFacility:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [SampleStorageFacility](../master-data/SampleStorageFacility.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|SampleStorageLocations[].EffectiveDateTime|[AbstractSampleStorageLocation.1.0.0](AbstractSampleStorageLocation.1.0.0.md)|string|optional|Effective Date Time|The date and time when the sample went into this storage facility.|(No pattern)|date-time|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|SampleStorageLocations[].TerminationDateTime|[AbstractSampleStorageLocation.1.0.0](AbstractSampleStorageLocation.1.0.0.md)|string|optional|Termination Date Time|The data and time when the sample left the storage facility.|(No pattern)|date-time|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_SampleRemarks[]_| |_object_|_optional_|_Sample Remarks_|_An array containing narrative remarks pertaining to a rock sample._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_flattened_|_(Not derived)_|_(No natural key)_|_(No example)_|
|SampleRemarks[].RemarkObservationNo| |integer|optional|Remark Observation No|A sequential counter of remark records.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|SampleRemarks[].Remark| |string|optional|Remark|A descriptive comment for this rock sample|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|SampleRemarks[].DataSource| |string|optional|Data Source|The person, vendor, interpreter or other provider of information.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# AbstractSample.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|
|-----|-----|-----|-----|
| Included by | [FluidSample.1.0.0](../master-data/FluidSample.1.0.0.md) | allOf | one |
| Included by | [RockSample.1.0.0](../master-data/RockSample.1.0.0.md) | allOf | one |
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
 
# E-R Diagram AbstractSample
 
![AbstractSample.1.0.0](../_diagrams/abstract/AbstractSample.1.0.0.png)
 
 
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