<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# Abstract Generic Reservoir Unit [Status: Pending]
This abstract entity gathers all the properties universally required to describe any kind of reservoir - at any level considered (Reservoir, Reservoir Segment,….)
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractGenericReservoirUnit:1.1.0`
* Schema status: DEVELOPMENT
* **Migration Guide (M21)** [`osdu:wks:AbstractGenericReservoirUnit:1.0.0` &rarr; `osdu:wks:AbstractGenericReservoirUnit:1.1.0`](../../Guides/MigrationGuides/M21/abstract--AbstractGenericReservoirUnit.1.0.0.md)
* Link to &rarr; Proposal workbook [AbstractGenericReservoirUnit.1.1.0.xlsx](../../Proposals/abstract/AbstractGenericReservoirUnit.1.1.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema AbstractGenericReservoirUnit.1.1.0.json](../../Authoring/abstract/AbstractGenericReservoirUnit.1.1.0.json)
* Link to &rarr; [Generated Schema AbstractGenericReservoirUnit.1.1.0.json](../../Generated/abstract/AbstractGenericReservoirUnit.1.1.0.json)
* Link to &rarr; [Community Schema Registration Resource AbstractGenericReservoirUnit.1.1.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/abstract/AbstractGenericReservoirUnit.1.1.0.json)

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams Abstract Generic Reservoir Unit


## Outgoing Relationships for Abstract Generic Reservoir Unit

![Abstract Generic Reservoir Unit](../_diagrams/abstract/AbstractGenericReservoirUnit.1.1.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Abstract Generic Reservoir Unit Referenced by other Entities

![Abstract Generic Reservoir Unit](../_diagrams/abstract/AbstractGenericReservoirUnit.1.1.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Abstract Generic Reservoir Unit Properties

## Table of Abstract Generic Reservoir Unit Properties (Version 1.1.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|Name| |string|optional|Name|Name of the reservoir or reservoir segment.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ReservoirUnitArea| |number|optional|ReservoirUnitArea|The productive area is the measured or estimated total area of the reservoir unit considered, usually the area within the hydrocarbon-water contact.|(No pattern)|(No format)|UOM:area|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ReservoirUnitPressureDatumTVDSS| |number|optional|Reservoir Unit Pressure Datum True Vertical Depth Subsea|This is the true vertical depth of the permanent reservoir unit datum used for pressure. This is measured vertically downwards from mean sea level.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|IsSegmented| |boolean|optional|Is Segmented|This flag indicates that this reservoir is composed of reservoir segments, and that the characteristics of the segments should be aggregated to best describe the characteristics of the reservoir. When not segmented, the single reservoir segment describes the properties of the entire reservoir. If more than one reservoir segment is defined for this reservoir, this flag should be set and the characteristics for the reservoir should be calculated as summary data over all its reservoir segments.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_Status[]_| |_object_|_optional_|_Status_|_Array of Historical Status of a production model element as exploration, appraisal and development. The operational or legal status of the reservoir. Fragment Description: The operational or legal status of the reservoir_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|Status[].StatusTypeID &rarr; [ReservoirStatusType](../reference-data/ReservoirStatusType.1.0.0.md)| |string|optional|Status Type Identifier|Status description, e.g., Discovery, FirstProduction, Active, FirstInjection, Abandonned.|<code>^[\w\-\.]+:reference-data\-\-ReservoirStatusType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [ReservoirStatusType](../reference-data/ReservoirStatusType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--ReservoirStatusType:FirstProduction:|
|Status[].StatusDate| |string|optional|Status Date|Date of a status change|(No pattern)|date|DateTime|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|Status[].EffectiveDateTime| |string|optional|Effective Date Time|The date and time at which the reservoir status type becomes effective.|(No pattern)|date|DateTime|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|Status[].TerminationDateTime| |string|optional|Termination Date Time|The date and time at which the reservoir status type is no longer in effect.|(No pattern)|date|DateTime|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_CurrentStatus_| |_object_|_optional_|_Current Status_|_Currently active Status of a production model element as exploration, appraisal and development. The operational or legal status of the reservoir._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|CurrentStatus.StatusTypeID &rarr; [ReservoirStatusType](../reference-data/ReservoirStatusType.1.0.0.md)| |string|optional|Status Type Identifier|Status description, e.g., Discovery, FirstProduction, Active, FirstInjection, Abandonned.|<code>^[\w\-\.]+:reference-data\-\-ReservoirStatusType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [ReservoirStatusType](../reference-data/ReservoirStatusType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--ReservoirStatusType:FirstProduction:|
|CurrentStatus.StatusDate| |string|optional|Status Date|Date of a status change|(No pattern)|date|DateTime|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|CurrentStatus.EffectiveDateTime| |string|optional|Effective Date Time|The date and time at which the reservoir status type becomes effective.|(No pattern)|date|DateTime|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|CurrentStatus.TerminationDateTime| |string|optional|Termination Date Time|The date and time at which the reservoir status type is no longer in effect.|(No pattern)|date|DateTime|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|SectorID &rarr; [PersistedCollection](../work-product-component/PersistedCollection.1.2.0.md)| |string|optional|Sector Identifier|Identifier of the Persisted Collection in which are referred the whole set of child segments constituting a comprehensive sector. A Persisted Collection is only used when no full-fledged earth model is available. See also ReservoirCompartmentInterpretationID.|<code>^[\w\-\.]+:work-product-component\-\-PersistedCollection:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [PersistedCollection](../work-product-component/PersistedCollection.1.2.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|CompartmentInterpretationID &rarr; [ReservoirCompartmentInterpretation](../work-product-component/ReservoirCompartmentInterpretation.1.2.0.md)| |string|optional|Reservoir Compartment Interpretation Identifier|If a full-fledged earth model is built, this property takes the role of SectorID to refer to a ReservoirCompartmentInterpretation.|<code>^[\w\-\.]+:work-product-component\-\-ReservoirCompartmentInterpretation:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [ReservoirCompartmentInterpretation](../work-product-component/ReservoirCompartmentInterpretation.1.2.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|CompartmentMemberIdentifier| |string|optional|Compartment Member Identifier|If CompartmentInterpretationID is populated, this identifier established the member of the data.ReservoirCompartmentUnits[]. Such a member refers to the intersecting RockFluidUnitInterpretation and StratigraphicUnitInterpretation instances.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ParentReservoirEntityID &rarr; [Reservoir](../master-data/Reservoir.1.1.0.md) &rarr; [ReservoirSegment](../master-data/ReservoirSegment.1.1.0.md)| |string|optional|Parent Reservoir Entity Identifier|Identifier linking to the parent reservoir entity (It could be either a segment or a reservoir)|<code>^[\w\-\.]+:(master-data\-\-Reservoir&#124;master-data\-\-ReservoirSegment):[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [Reservoir](../master-data/Reservoir.1.1.0.md) &rarr; [ReservoirSegment](../master-data/ReservoirSegment.1.1.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractGenericReservoirUnit.1.1.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Included by | [Reservoir.1.1.0](../master-data/Reservoir.1.1.0.md) | allOf | one |  |
| Included by | [ReservoirSegment.1.1.0](../master-data/ReservoirSegment.1.1.0.md) | allOf | one |  |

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
_**Copyright 2023, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._