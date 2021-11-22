<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# AbstractSeismicReferenceDatum [Status: Pending]
Schema fragment describing the seismic reference datum, specifically the level, where the vertical time or depth measurement is zero.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractSeismicReferenceDatum:1.0.0`
* Link to &rarr; [Proposal workbook AbstractSeismicReferenceDatum.1.0.0.xlsx](../../Proposals/abstract/AbstractSeismicReferenceDatum.1.0.0.xlsx)
* Link to &rarr; [Authoring Schema AbstractSeismicReferenceDatum.1.0.0.json](../../Authoring/abstract/AbstractSeismicReferenceDatum.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractSeismicReferenceDatum.1.0.0.json](../../Generated/abstract/AbstractSeismicReferenceDatum.1.0.0.json)
* Link to worked examples in context &rarr; [Topic: Geo-References Images](../../Examples/WorkedExamples/GeoReferencedImage.1.0.0/README.md)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
## Table of AbstractSeismicReferenceDatum Properties (Version 1.0.0)
 
|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|SeismicDatumName| |string|optional|Name|Name of Seismic Datum.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|SeismicDatumDescription| |string|optional|Description|Description of Seismic Datum.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|VerticalCRSID &rarr; [CoordinateReferenceSystem](../reference-data/CoordinateReferenceSystem.1.0.0.md)| |string|optional|Vertical CRS ID|The Vertical CRS, from which the SeismicDatumOffset is measured.|<code>^[\w\-\.]+:reference-data\-\-CoordinateReferenceSystem:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [CoordinateReferenceSystem](../reference-data/CoordinateReferenceSystem.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|SeismicDatumOffset| |number|optional|Seismic Datum Offset|Amount shift from geodetic vertical reference surface (Vertical CRS id) to seismic datum, positive up.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|SeismicReplacementVelocity| |number|optional|Seismic Replacement Velocity|Value used to produce vertical static shifts in data|(No pattern)|(No format)|UOM:length per time|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|VerticalMeasurementTypeID &rarr; [VerticalMeasurementType](../reference-data/VerticalMeasurementType.1.0.0.md)| |string|optional|Vertical Measurement Type ID|Identifies a vertical reference datum type. E.g. mean sea level, ground level, mudline.|<code>^[\w\-\.]+:reference-data\-\-VerticalMeasurementType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [VerticalMeasurementType](../reference-data/VerticalMeasurementType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# AbstractSeismicReferenceDatum.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Included by | [GeoReferencedImage.1.0.0](../work-product-component/GeoReferencedImage.1.0.0.md) | VerticalReferenceDatum | one |  |
| Included by | [Image.1.0.0](../work-product-component/Image.1.0.0.md) | SeismicReferenceDatum | one |  |
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
 
# E-R Diagram AbstractSeismicReferenceDatum
 
![AbstractSeismicReferenceDatum.1.0.0](../_diagrams/abstract/AbstractSeismicReferenceDatum.1.0.0.png)
 
 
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