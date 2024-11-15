<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# AbstractGeoJson.PropertiesSeismic2DLineNavigation [Status: Pending]
The schema fragment for OSDU seismic 2D line navigation annotation in GeoJSON or GeoJSON like structures.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractGeoJson.PropertiesSeismic2DLineNavigation:1.0.0`
* Schema status: DEVELOPMENT
* First deployed with milestone M21, tag v0.24.1
* Link to &rarr; Proposal workbook [AbstractGeoJson.PropertiesSeismic2DLineNavigation.1.0.0.xlsx](https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/-/tree/master/Proposals/abstract/AbstractGeoJson.PropertiesSeismic2DLineNavigation.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema AbstractGeoJson.PropertiesSeismic2DLineNavigation.1.0.0.json](../../Authoring/abstract/AbstractGeoJson.PropertiesSeismic2DLineNavigation.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractGeoJson.PropertiesSeismic2DLineNavigation.1.0.0.json](../../Generated/abstract/AbstractGeoJson.PropertiesSeismic2DLineNavigation.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource AbstractGeoJson.PropertiesSeismic2DLineNavigation.1.0.0.json](../../SchemaRegistrationResources/shared-schemas/osdu/abstract/AbstractGeoJson.PropertiesSeismic2DLineNavigation.1.0.0.json)

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams AbstractGeoJson.PropertiesSeismic2DLineNavigation


## Outgoing Relationships for AbstractGeoJson.PropertiesSeismic2DLineNavigation

![AbstractGeoJson.PropertiesSeismic2DLineNavigation](../_diagrams/abstract/AbstractGeoJson.PropertiesSeismic2DLineNavigation.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## AbstractGeoJson.PropertiesSeismic2DLineNavigation Referenced by other Entities

![AbstractGeoJson.PropertiesSeismic2DLineNavigation](../_diagrams/abstract/AbstractGeoJson.PropertiesSeismic2DLineNavigation.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractGeoJson.PropertiesSeismic2DLineNavigation Properties

## Table of AbstractGeoJson.PropertiesSeismic2DLineNavigation Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|Kind| |enum string|required|Kind|The actual Kind of schema fragment AbstractGeoJson.PropertiesSeismic2DLineNavigation.|<code>osdu:wks:AbstractGeoJson.PropertiesSeismic2DLineNavigation:1.0.0</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:AbstractGeoJson.PropertiesSeismic2DLineNavigation:1.0.0|
|_PointsProperties_| |_object_|_optional_|_Points Properties_|_Contains trace annotation value arrays for each point each point in the Feature/AnyCrsFeature._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|PointsProperties.ShotPointNumbers[]| |number|optional|Shot Point Numbers|The array of shot point numbers, one number for each coordinate in the LineString or MultiLineString feature.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|[954, 954.5, 955.0, 955.5, 956.0, 956.5, 957.0, 957.5, 958.0, 958.5, 959.0]|
|PointsProperties.CommonMidPointNumbers[]| |number|optional|Common Mid-Point Numbers|The array of common mid-point numbers, one number for each coordinate in the LineString or MultiLineString feature.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|[2100, 2101, 2102, 2103, 2104, 2105, 2106, 2107, 2108, 2109, 2110]|
|PointsProperties.Labels[]| |string|optional|Labels|The array of trace labels one number for each coordinate in the LineString or MultiLineString feature.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_LineStringProperties[]_| |_object_|_optional_|_LineStringProperties_|_Used if the line feature consists of multiple segments (MultiLineString). If only one segment/LineString is present this property is not populated and the content is covered by FeatureProperties. Fragment Description: The object containing the line segment label_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|LineStringProperties[].LineSegmentName| |string|optional|Line Segment Name|The line segment name used as LineString label. For lines consisting of a single LineString, this property group is redundant and can stay absent. The LineName of the FeatureProperties applies instead.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|ST0299-05005|
|_FeatureProperties_| |_object_|_optional_|_Feature Properties_|_The line annotation for the line in the Feature/AnyCrsFeature. If the feature is a MultiLineString, this applies to all parts._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|FeatureProperties.LineName| |string|optional|Line Name|The line name used as label for the entire feature.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|ST0299-05005|
|FeatureProperties.PointTypes[]| |string|optional|PointTypes|The names of the populated PointsProperties arrays.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|["ShotPointNumbers", "CommonMidPointNumbers"]|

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