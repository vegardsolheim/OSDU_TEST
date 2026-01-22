<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# AbstractTimeSeriesLink [Status: Accepted]
Defines the link between a work-product-component (likely a representation in the RESQML sense) and a time series work-product-component holding the entire list of time steps in a series.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractTimeSeriesLink:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M24.2, tag v0.27.2
* Link to &rarr; Proposal workbook [AbstractTimeSeriesLink.1.0.0.xlsx](../../Proposals/abstract/AbstractTimeSeriesLink.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema AbstractTimeSeriesLink.1.0.0.json](../../Authoring/abstract/AbstractTimeSeriesLink.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractTimeSeriesLink.1.0.0.json](../../Generated/abstract/AbstractTimeSeriesLink.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource AbstractTimeSeriesLink.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/abstract/AbstractTimeSeriesLink.1.0.0.json)
* Link to worked examples in context &rarr; [Topic: Usage of `work-product-component--WellboreMarkerSet`](../../Examples/WorkedExamples/WellboreMarkerSet/README.md)

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams AbstractTimeSeriesLink


## Outgoing Relationships for AbstractTimeSeriesLink

![AbstractTimeSeriesLink](../_diagrams/abstract/AbstractTimeSeriesLink.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## AbstractTimeSeriesLink Referenced by other Entities

![AbstractTimeSeriesLink](../_diagrams/abstract/AbstractTimeSeriesLink.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractTimeSeriesLink Properties

## Table of AbstractTimeSeriesLink Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|TimeIndex| |integer|required|TimeIndices|Index of the timestamp of the representation in the associated TimeSeries|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|3|
|TimeSeriesID<br> &rarr; [TimeSeries](../work-product-component/TimeSeries.1.2.0.md)| |string|required|TimeSeriesID|Time series the representation is associated to|<code>^[\w\-\.]+:work-product-component\-\-TimeSeries:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [TimeSeries](../work-product-component/TimeSeries.1.2.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:work-product-component--TimeSeries:85348741-3433-406B-9189-22B298C3E2D2:|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractTimeSeriesLink.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Included by | [SeismicTraceData.1.6.0](../work-product-component/SeismicTraceData.1.6.0.md) | TimeLapseAssociations[] | many (as array) |  |
| Included by | [WellboreIntervalSet.1.3.0](../work-product-component/WellboreIntervalSet.1.3.0.md) | TimeSeries | one |  |
| Included by | [WellboreIntervalSet.1.3.1](../work-product-component/WellboreIntervalSet.1.3.1.md) | TimeSeries | one |  |
| Included by | [WellboreMarkerSet.1.5.0](../work-product-component/WellboreMarkerSet.1.5.0.md) | TimeSeries | one |  |
| Included by | [WellboreMarkerSet.1.5.1](../work-product-component/WellboreMarkerSet.1.5.1.md) | TimeSeries | one |  |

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