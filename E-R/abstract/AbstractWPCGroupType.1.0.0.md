<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# AbstractWPCGroupType 
Generic reference object containing the universal group-type properties of a Work Product Component for inclusion in data type specific Work Product Component objects
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractWPCGroupType:1.0.0`
* Link to &rarr; [Authoring Schema AbstractWPCGroupType.1.0.0](../../Authoring/abstract/AbstractWPCGroupType.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractWPCGroupType.1.0.0](../../Generated/abstract/AbstractWPCGroupType.1.0.0.json)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
## Table of AbstractWPCGroupType Properties (Version 1.0.0)
 
|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Skipped for Indexing|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|Datasets[]| |string|optional|Datasets|The SRN which identifies this OSDU File resource.|<code>^[\w\-\.]+:dataset\-\-[\w\-\.]+:[\w\-\.\:\%]+:[0-9]*$</code>|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)|
|_Artefacts[]_| |_object_|_optional_|_Artefacts_|_An array of Artefacts - each artefact has a Role, Resource tuple. An artefact is distinct from the file, in the sense certain valuable information is generated during loading process (Artefact generation process). Examples include retrieving location data, performing an OCR which may result in the generation of artefacts which need to be preserved distinctly_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(Not skipped for indexing)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|Artefacts[].RoleID &rarr; [ArtefactRole](../reference-data/ArtefactRole.1.0.0.md)| |string|optional|Role Id|The SRN of this artefact's role.|<code>^[\w\-\.]+:reference-data\-\-ArtefactRole:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [ArtefactRole](../reference-data/ArtefactRole.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)|
|Artefacts[].ResourceKind| |string|optional|Resource Kind|The kind or schema ID of the artefact. Resolvable with the Schema Service.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)|
|Artefacts[].ResourceID| |string|optional|Resource Id|The SRN which identifies this OSDU Artefact resource.|<code>^[\w\-\.]+:dataset\-\-[\w\-\.]+:[\w\-\.\:\%]+:[0-9]*$</code>|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)|
|IsExtendedLoad| |boolean|optional|Is Extended Load|A flag that indicates if the work product component is undergoing an extended load.  It reflects the fact that the work product component is in an early stage and may be updated before finalization.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)|
|IsDiscoverable| |boolean|optional|Is Discoverable|A flag that indicates if the work product component is searchable, which means covered in the search index.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# AbstractWPCGroupType.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|
|-----|-----|-----|-----|
| included by | [AbstractProperty.1.0.0](../work-product-component/AbstractProperty.1.0.0.md) | allOf | one |
| included by | [BoundaryFeatureInModel.1.0.0](../work-product-component/BoundaryFeatureInModel.1.0.0.md) | allOf | one |
| included by | [ClassificationTable.1.0.0](../work-product-component/ClassificationTable.1.0.0.md) | allOf | one |
| included by | [DataQuality.1.0.0](../work-product-component/DataQuality.1.0.0.md) | allOf | one |
| included by | [Document.1.0.0](../work-product-component/Document.1.0.0.md) | allOf | one |
| included by | [FaultInterpretation.1.0.0](../work-product-component/FaultInterpretation.1.0.0.md) | allOf | one |
| included by | [FaultSystem.1.0.0](../work-product-component/FaultSystem.1.0.0.md) | allOf | one |
| included by | [FluidBoundaryInterpretation.1.0.0](../work-product-component/FluidBoundaryInterpretation.1.0.0.md) | allOf | one |
| included by | [GeobodyBoundaryInterpretation.1.0.0](../work-product-component/GeobodyBoundaryInterpretation.1.0.0.md) | allOf | one |
| included by | [HorizonInterpretation.1.0.0](../work-product-component/HorizonInterpretation.1.0.0.md) | allOf | one |
| included by | [ModelFeature.1.0.0](../work-product-component/ModelFeature.1.0.0.md) | allOf | one |
| included by | [NotionalSeismicLine.1.0.0](../work-product-component/NotionalSeismicLine.1.0.0.md) | allOf | one |
| included by | [PPFGDataset.1.0.0](../work-product-component/PPFGDataset.1.0.0.md) | allOf | one |
| included by | [RockVolumeFeatureInModel.1.0.0](../work-product-component/RockVolumeFeatureInModel.1.0.0.md) | allOf | one |
| included by | [SeismicBinGrid.1.0.0](../work-product-component/SeismicBinGrid.1.0.0.md) | allOf | one |
| included by | [SeismicHorizon.1.0.0](../work-product-component/SeismicHorizon.1.0.0.md) | allOf | one |
| included by | [SeismicLineGeometry.1.0.0](../work-product-component/SeismicLineGeometry.1.0.0.md) | allOf | one |
| included by | [SeismicTraceData.1.0.0](../work-product-component/SeismicTraceData.1.0.0.md) | allOf | one |
| included by | [TimeSeries.1.0.0](../work-product-component/TimeSeries.1.0.0.md) | allOf | one |
| included by | [TubularAssembly.1.0.0](../work-product-component/TubularAssembly.1.0.0.md) | allOf | one |
| included by | [TubularComponent.1.0.0](../work-product-component/TubularComponent.1.0.0.md) | allOf | one |
| included by | [TubularUmbilical.1.0.0](../work-product-component/TubularUmbilical.1.0.0.md) | allOf | one |
| included by | [VelocityModeling.1.0.0](../work-product-component/VelocityModeling.1.0.0.md) | allOf | one |
| included by | [WellLog.1.0.0](../work-product-component/WellLog.1.0.0.md) | allOf | one |
| included by | [WellboreIntervalSet.1.0.0](../work-product-component/WellboreIntervalSet.1.0.0.md) | allOf | one |
| included by | [WellboreMarkerSet.1.0.0](../work-product-component/WellboreMarkerSet.1.0.0.md) | allOf | one |
| included by | [WellboreTrajectory.1.0.0](../work-product-component/WellboreTrajectory.1.0.0.md) | allOf | one |
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
 
# E-R Diagram AbstractWPCGroupType
 
![AbstractWPCGroupType.1.0.0](../_diagrams/abstract/AbstractWPCGroupType.1.0.0.png)
 
 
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