<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# Abstract Generic Reservoir Unit [Status: Pending]
This abstract entity gathers all the properties universally required to describe any kind of reservoir - at any level considered (Reservoir, Reservoir Segment,….)
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractGenericReservoirUnit:2.0.0`
* Schema status: DEVELOPMENT
* First deployed with milestone M25.2, tag v0.28.2
* **Migration Guide (M25.2)** [`osdu:wks:AbstractGenericReservoirUnit:1.1.0` &rarr; `osdu:wks:AbstractGenericReservoirUnit:2.0.0`](../../Guides/MigrationGuides/M25.2/abstract--AbstractGenericReservoirUnit.1.1.0.md)
* Link to &rarr; Proposal workbook [AbstractGenericReservoirUnit.2.0.0.xlsx](../../Proposals/abstract/AbstractGenericReservoirUnit.2.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema AbstractGenericReservoirUnit.2.0.0.json](../../Authoring/abstract/AbstractGenericReservoirUnit.2.0.0.json)
* Link to &rarr; [Generated Schema AbstractGenericReservoirUnit.2.0.0.json](../../Generated/abstract/AbstractGenericReservoirUnit.2.0.0.json)
* Link to &rarr; [Community Schema Registration Resource AbstractGenericReservoirUnit.2.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/abstract/AbstractGenericReservoirUnit.2.0.0.json)

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams Abstract Generic Reservoir Unit


## Outgoing Relationships for Abstract Generic Reservoir Unit

![Abstract Generic Reservoir Unit](../_diagrams/abstract/AbstractGenericReservoirUnit.2.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Abstract Generic Reservoir Unit Referenced by other Entities

![Abstract Generic Reservoir Unit](../_diagrams/abstract/AbstractGenericReservoirUnit.2.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Abstract Generic Reservoir Unit Properties

## Table of Abstract Generic Reservoir Unit Properties (Version 2.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|Name| |string|optional|Name|Name of the reservoir or reservoir segment.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ReservoirUnitArea| |number|optional|ReservoirUnitArea|The productive area is the measured or estimated total area of the reservoir unit considered, usually the area within the hydrocarbon-water contact.|(No pattern)|(No format)|UOM:area|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|IsSegmented| |boolean|optional|Is Segmented|This flag indicates that this reservoir is composed of reservoir segments, and that the characteristics of the segments should be aggregated to best describe the characteristics of the reservoir. When not segmented, the single reservoir segment describes the properties of the entire reservoir. If more than one reservoir segment is defined for this reservoir, this flag should be set and the characteristics for the reservoir should be calculated as summary data over all its reservoir segments.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|FirstProductionDate| |string|optional|First Production Date|The date that commercial production first began in the Reservoir or Reservoir Segment.|(No pattern)|date|DateTime|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|FirstCO2StorageInjectionDate| |string|optional|First CO2 Storage Injection Date|The date that CO2 storage injection first began in the Reservoir or Reservoir Segment.|(No pattern)|date|DateTime|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|CurrentLifeCycleStatusID<br> &rarr; [ReservoirLifeCycleStatus](../reference-data/ReservoirLifeCycleStatus.1.0.0.md)| |string|optional|Current Life Cycle Status ID|Indicates the current life cycle status of the reservoir in a simple way for the ease of searching. This same status may also be found in the LifeCycleStatuses array, providing the actual status dates.|<code>^[\w\-\.]+:reference-data\-\-ReservoirLifeCycleStatus:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [ReservoirLifeCycleStatus](../reference-data/ReservoirLifeCycleStatus.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--ReservoirLifeCycleStatus:Abandoned:|
|IsActiveCondition| |boolean|optional|Is Active Condition|Indicates whether the condition of a Reservoir or Reservoir Segment is Active, meaning there is at least one well intentionally and currently interacting with the reservoir or reservoir segment. The absence of a value should not be assumed to mean true (Active) or false (Inactive).|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|OriginalHydrocarbonPoreVolume| |number|optional|Original Hydrocarbon Pore Volume|This is the best estimate of the original hydrocarbon total pore volume of the reservoir segment at initial conditions.|(No pattern)|(No format)|UOM:volume|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_Remarks[]_|_[AbstractRemark.1.0.0](AbstractRemark.1.0.0.md)_|_object_|_optional_|_AbstractRemark_|_An array of remarks that provide more context for this data record. Fragment Description: A remark object, pairing a remark text with a source, e.g. an author, and a date, which is typically included in an array. The RemarkSequenceNumber acts as unique key in this case._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_flattened_|_(Not derived)_|_(No natural key)_|_(No example)_|
|Remarks[].RemarkSequenceNumber|[AbstractRemark.1.0.0](AbstractRemark.1.0.0.md)|integer|optional|Remark Sequence Number|A unique identifier for each remark record. This identifier is used to uniquely identify a member in an array of remarks.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|1|
|Remarks[].Remark|[AbstractRemark.1.0.0](AbstractRemark.1.0.0.md)|string|optional|Remark|A descriptive comment for this remark.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|Remarks[].RemarkSource|[AbstractRemark.1.0.0](AbstractRemark.1.0.0.md)|string|optional|Remark Source|The person, vendor, interpreter or other provider of information.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|Remarks[].RemarkDate|[AbstractRemark.1.0.0](AbstractRemark.1.0.0.md)|string|optional|Remark Date|The date the remark was issued.|(No pattern)|date|DateTime|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ReservoirUnitTopDepthTVD| |number|optional|Reservoir Unit Top Depth True Vertical Depth|The average true vertical depth from the Vertical CRS to the top of the reservoir unit. This is further qualified by the associated Vertical CRS property. If no Vertical CRS is populated, assume Mean Sea Level, and therefore "TVD Subsea".|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ReservoirUnitPressureDatumTVD| |number|optional|Reservoir Unit Pressure Datum True Vertical Depth|The true vertical depth from the Vertical CRS to the permanent reservoir unit datum used for pressure. This is further qualified by the associated Vertical CRS property. If no Vertical CRS is populated, assume Mean Sea Level, and therefore "TVD Subsea".|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|VerticalCRSID<br> &rarr; [CoordinateReferenceSystem](../reference-data/CoordinateReferenceSystem.1.1.0.md)| |string|optional|Vertical Coordinate Reference System ID|The Vertical Coordinate Reference System defining the origin (i.e., zero point) for the vertical measurements on this data record (e.g. PressureDatum and TopDepth). The most common Vertical CRS in this context is Mean Sea Level. Populating this attribute is especially important when the Vertical CRS is not Mean Sea Level but rather a local alternative like Caspian height or a custom Vertical CRS.|<code>^[\w\-\.]+:reference-data\-\-CoordinateReferenceSystem:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [CoordinateReferenceSystem](../reference-data/CoordinateReferenceSystem.1.1.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|VerticalDatumOffsetToMeanSeaLevel| |number|optional|Vertical Datum Offset To Mean Sea Level|If the the vertical measurements on this data record (e.g. PressureDatum and TopDepth) were not referenced from Mean Sea Level, this attribute can capture the difference between the selected Vertical CRS and Mean Sea Level.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_LifeCycleStatuses[]_| |_object_|_optional_|_Life Cycle Status_|_Set of attributes capturing the Life Cycle Statuses of the Reservoir, a concept which is typically chronological. Fragment Description: The operational or legal status of the reservoir_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_nested_|_(Not derived)_|_(No natural key)_|_(No example)_|
|LifeCycleStatuses[].LifeCycleStatusID<br> &rarr; [ReservoirLifeCycleStatus](../reference-data/ReservoirLifeCycleStatus.1.0.0.md)| |string|optional|Life Cycle Status ID|The Life Cycle Status of the Reservoir, a concept which is typically chronological.|<code>^[\w\-\.]+:reference-data\-\-ReservoirLifeCycleStatus:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [ReservoirLifeCycleStatus](../reference-data/ReservoirLifeCycleStatus.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--ReservoirLifeCycleStatus:Abandoned:|
|LifeCycleStatuses[].StatusDate| |string|optional|Status Date|Date of a status change|(No pattern)|date|DateTime|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|LifeCycleStatuses[].EffectiveDateTime| |string|optional|Effective Date Time|The date and time at which the reservoir status type becomes effective.|(No pattern)|date|DateTime|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|LifeCycleStatuses[].TerminationDateTime| |string|optional|Termination Date Time|The date and time at which the reservoir status type is no longer in effect.|(No pattern)|date|DateTime|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractGenericReservoirUnit.2.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Included by | [Reservoir.2.0.0](../master-data/Reservoir.2.0.0.md) | allOf | one |  |
| Included by | [ReservoirSegment.2.0.0](../master-data/ReservoirSegment.2.0.0.md) | allOf | one |  |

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