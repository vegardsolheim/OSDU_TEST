<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# AbstractIjkGridRepresentation [Status: Pending]
Definition of a collection of hexahedra which are organized and indexable by means of 3 (almost orthogonal) directions and called I, J and K. Only an abstract group type in order to be reused in GPGrid.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractIjkGridRepresentation:1.0.0`
* Link to &rarr; [Proposal workbook AbstractIjkGridRepresentation.1.0.0.xlsx](../../Proposals/abstract/AbstractIjkGridRepresentation.1.0.0.xlsx)
* Link to &rarr; [Authoring Schema AbstractIjkGridRepresentation.1.0.0.json](../../Authoring/abstract/AbstractIjkGridRepresentation.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractIjkGridRepresentation.1.0.0.json](../../Generated/abstract/AbstractIjkGridRepresentation.1.0.0.json)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
## 1. Table of AbstractIjkGridRepresentation Properties (Version 1.0.0)
 
|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|InterpretationID|[AbstractColumnLayerGridRepresentation.1.0.0](AbstractColumnLayerGridRepresentation.1.0.0.md) [AbstractGridRepresentation.1.0.0](AbstractGridRepresentation.1.0.0.md) [AbstractRepresentation.1.0.0](AbstractRepresentation.1.0.0.md)|string|optional|ID of the interpretation|Allow to link an interpretation with this representation|<code>^[\w\-\.]+:(work-product-component\-\-FaultInterpretation&#124;work-product-component\-\-GeobodyBoundaryInterpretation&#124;work-product-component\-\-GeobodyInterpretation&#124;work-product-component\-\-HorizonInterpretation&#124;work-product-component\-\-RockFluidUnitInterpretation&#124;work-product-component\-\-StratigraphicUnitInterpretation):[\w\-\.\:\%]+:[0-9]*$</code>|uri-reference|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_TimeSeries_|_[AbstractColumnLayerGridRepresentation.1.0.0](AbstractColumnLayerGridRepresentation.1.0.0.md) [AbstractGridRepresentation.1.0.0](AbstractGridRepresentation.1.0.0.md) [AbstractRepresentation.1.0.0](AbstractRepresentation.1.0.0.md)_|_object_|_optional_|_Time Series_|_Allow to link the geometry of the representation to a particular index of a time series. This is particularly useful for IJK grids used in geomechanical or basin context where the topology and geometry varies against the time._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|TimeSeries.TimeIndex|[AbstractColumnLayerGridRepresentation.1.0.0](AbstractColumnLayerGridRepresentation.1.0.0.md) [AbstractGridRepresentation.1.0.0](AbstractGridRepresentation.1.0.0.md) [AbstractRepresentation.1.0.0](AbstractRepresentation.1.0.0.md)|integer|required|TimeIndices|Index of the timestamp of the representation in the associated TimeSeries|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|3|
|TimeSeries.TimeSeriesID &rarr; [TimeSeries](../work-product-component/TimeSeries.1.0.0.md)|[AbstractColumnLayerGridRepresentation.1.0.0](AbstractColumnLayerGridRepresentation.1.0.0.md) [AbstractGridRepresentation.1.0.0](AbstractGridRepresentation.1.0.0.md) [AbstractRepresentation.1.0.0](AbstractRepresentation.1.0.0.md)|string|required|TimeSeriesID|Time series the representation is associated to|<code>^[\w\-\.]+:work-product-component\-\-TimeSeries:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [TimeSeries](../work-product-component/TimeSeries.1.0.0.md)|uri-reference|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:work-product-component--TimeSeries:85348741-3433-406B-9189-22B298C3E2D2:|
|RealizationIndex|[AbstractColumnLayerGridRepresentation.1.0.0](AbstractColumnLayerGridRepresentation.1.0.0.md) [AbstractGridRepresentation.1.0.0](AbstractGridRepresentation.1.0.0.md) [AbstractRepresentation.1.0.0](AbstractRepresentation.1.0.0.md)|integer|optional|Realization Index|The index of the realization of this representation|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|10|
|_IndexableElementCount[]_|_[AbstractColumnLayerGridRepresentation.1.0.0](AbstractColumnLayerGridRepresentation.1.0.0.md) [AbstractGridRepresentation.1.0.0](AbstractGridRepresentation.1.0.0.md) [AbstractRepresentation.1.0.0](AbstractRepresentation.1.0.0.md)_|_object_|_optional_|_IndexableElementCount_|_Several optional indexable element counts Fragment Description: Defines the count of a particular indexable element in a representation_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|IndexableElementCount[].Count|[AbstractColumnLayerGridRepresentation.1.0.0](AbstractColumnLayerGridRepresentation.1.0.0.md) [AbstractGridRepresentation.1.0.0](AbstractGridRepresentation.1.0.0.md) [AbstractRepresentation.1.0.0](AbstractRepresentation.1.0.0.md)|integer|required|Count|The count os indexable element|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|10000|
|IndexableElementCount[].IndexableElementID &rarr; [IndexableElement](../reference-data/IndexableElement.1.0.0.md)|[AbstractColumnLayerGridRepresentation.1.0.0](AbstractColumnLayerGridRepresentation.1.0.0.md) [AbstractGridRepresentation.1.0.0](AbstractGridRepresentation.1.0.0.md) [AbstractRepresentation.1.0.0](AbstractRepresentation.1.0.0.md)|string|optional|IndexableElementID|Indexable elements are used to link property values and geometry to a representation - for instance a property could be attached to a flow grid's cell or face, or to a Triangulated surface's point|<code>^[\w\-\.]+:reference-data\-\-IndexableElement:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [IndexableElement](../reference-data/IndexableElement.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## 1. Table of AbstractIjkGridRepresentation Data Properties, Section AbstractGridRepresentation

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|ActiveCellCount|[AbstractColumnLayerGridRepresentation.1.0.0](AbstractColumnLayerGridRepresentation.1.0.0.md) [AbstractGridRepresentation.1.0.0](AbstractGridRepresentation.1.0.0.md)|integer|optional|Total count of active cells|Total count of active cells in the grid|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|800000|
|HasNaNGeometry|[AbstractColumnLayerGridRepresentation.1.0.0](AbstractColumnLayerGridRepresentation.1.0.0.md) [AbstractGridRepresentation.1.0.0](AbstractGridRepresentation.1.0.0.md)|boolean|optional|Has NaN Geometry|Indicate that at least on coordinate of one node of the grid is NaN. It is different than a dead cell which may have a geometry while it is disabled.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|False|
|ParentGridID|[AbstractColumnLayerGridRepresentation.1.0.0](AbstractColumnLayerGridRepresentation.1.0.0.md) [AbstractGridRepresentation.1.0.0](AbstractGridRepresentation.1.0.0.md)|string|optional|Parent Grid ID|Reference to the parent grid. If present, it means that this grid is a Local GridRefinement.|<code>^[\w\-\.]+:(work-product-component\-\-GpGridRepresentation&#124;work-product-component\-\-IjkGridRepresentation&#124;work-product-component\-\-UnstructuredColumnLayerGridRepresentation&#124;work-product-component\-\-UnstructuredGridRepresentation):[\w\-\.\:\%]+:[0-9]*$</code>|uri-reference|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:work-product-component--IjkGridRepresentation:85348741-3433-406B-9189-22B298C3E2D2:|
|_StratigraphicUnits_|_[AbstractColumnLayerGridRepresentation.1.0.0](AbstractColumnLayerGridRepresentation.1.0.0.md) [AbstractGridRepresentation.1.0.0](AbstractGridRepresentation.1.0.0.md)_|_object_|_optional_|_Stratigraphic Units_|_Allow to link the K layers (or the "geologic k" property for example in case of K expansion or unstructured grid) of this grid with some stratigraphic units of a stratigraphic organization._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|StratigraphicUnits.StratigraphicUnitsIndices[][]|[AbstractColumnLayerGridRepresentation.1.0.0](AbstractColumnLayerGridRepresentation.1.0.0.md) [AbstractGridRepresentation.1.0.0](AbstractGridRepresentation.1.0.0.md)|integer|required|Stratigraphic Units Indices|For each K layer, indicate the corresponding stratigraphic unit indices within the associated Stratigraphic Organization. A negative value means that a K layer is not related to any stratigraphic unit (salt for example)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|StratigraphicUnits.StratigraphicOrganizationInterpretationID|[AbstractColumnLayerGridRepresentation.1.0.0](AbstractColumnLayerGridRepresentation.1.0.0.md) [AbstractGridRepresentation.1.0.0](AbstractGridRepresentation.1.0.0.md)|string|required|StratigraphicOrganizationInterpretationID|Reference to the stratigraphic organization interpretation (generally a Stratigraphic Column Rank but can also be a StratigraphicOccurrenceInterpretation) which this grid is derived from.|<code>^[\w\-\.]+:work-product-component\-\-[\w\-\.]+:[\w\-\.\:\%]+:[0-9]*$</code>|uri-reference|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:work-product-component--StratigraphicColumnRankInterpretation:85348741-3433-406B-9189-22B298C3E2D2:|
|RockFluidOrganizationInterpretationIDS[] &rarr; [RockFluidOrganizationInterpretation](../work-product-component/RockFluidOrganizationInterpretation.1.0.0.md)|[AbstractColumnLayerGridRepresentation.1.0.0](AbstractColumnLayerGridRepresentation.1.0.0.md) [AbstractGridRepresentation.1.0.0](AbstractGridRepresentation.1.0.0.md)|string|optional|Array of references to RockFluidOrganizationInterpretation|References to the RockFluid organization interpretations which this grid relates to.|<code>^[\w\-\.]+:work-product-component\-\-RockFluidOrganizationInterpretation:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [RockFluidOrganizationInterpretation](../work-product-component/RockFluidOrganizationInterpretation.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|["namespace:work-product-component--RockFluidOrganizationInterpretation:85348741-3433-406B-9189-22B298C3E2D2:"]|
|HasFiniteElementSubnodes|[AbstractColumnLayerGridRepresentation.1.0.0](AbstractColumnLayerGridRepresentation.1.0.0.md) [AbstractGridRepresentation.1.0.0](AbstractGridRepresentation.1.0.0.md)|boolean|optional|Has Finite Element Subnodes|Indicate if the grid has got some finite element subnodes for defining higher order grid geometry and properties. This is mainly used in geomechanical context.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|False|
|HasNoGeometry|[AbstractColumnLayerGridRepresentation.1.0.0](AbstractColumnLayerGridRepresentation.1.0.0.md) [AbstractGridRepresentation.1.0.0](AbstractGridRepresentation.1.0.0.md)|boolean|optional|Has no geometry|Indicate that the grid has no geometry. It is common when one wants a grid only as a collection of cell connections (i.e. pipe network).|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|False|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## 2. Table of AbstractIjkGridRepresentation Data Properties, Section AbstractColumnLayerGridRepresentation

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|Nk|[AbstractColumnLayerGridRepresentation.1.0.0](AbstractColumnLayerGridRepresentation.1.0.0.md)|integer|optional|Count of cells in K direction|Count of cells in the K-direction (aka third and/or slowest and/or vertical direction) in the grid. Must be positive.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|100|
|KDirectionID &rarr; [KDirectionType](../reference-data/KDirectionType.1.0.0.md)|[AbstractColumnLayerGridRepresentation.1.0.0](AbstractColumnLayerGridRepresentation.1.0.0.md)|string|optional|K Direction ID|Indicate in which direction goes the K direction of the grid : up, down or not monotonic|<code>^[\w\-\.]+:reference-data\-\-KDirectionType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [KDirectionType](../reference-data/KDirectionType.1.0.0.md)|uri-reference|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--KDirectionType:Down:|
|HasCollocatedNodeInKDirection|[AbstractColumnLayerGridRepresentation.1.0.0](AbstractColumnLayerGridRepresentation.1.0.0.md)|boolean|optional|Has Collocated Node In K Direction|Indicate if at least two adjacent nodes in K Direction are collocated. Also known as pinched node.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|True|
|PillarShapeID &rarr; [PillarShapeType](../reference-data/PillarShapeType.1.0.0.md)|[AbstractColumnLayerGridRepresentation.1.0.0](AbstractColumnLayerGridRepresentation.1.0.0.md)|string|optional|Pillar Shape ID|Indicate the most complex shape of a pillar which we can find in this grid : vertical, straight, curved|<code>^[\w\-\.]+:reference-data\-\-PillarShapeType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [PillarShapeType](../reference-data/PillarShapeType.1.0.0.md)|uri-reference|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--PillarShapeType:Straight:|
|HasIJGaps|[AbstractColumnLayerGridRepresentation.1.0.0](AbstractColumnLayerGridRepresentation.1.0.0.md)|boolean|optional|Has I and/or J Gaps|Indicate that it exists at least one gap in the whole I and/or J direction of the grid. A gap is really a hole, it is not a slice of dead cells.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|False|
|HasKGaps|[AbstractColumnLayerGridRepresentation.1.0.0](AbstractColumnLayerGridRepresentation.1.0.0.md)|boolean|optional|Has K Gaps|Indicate that it exists at least one gap in the whole K direction of the grid. A gap is really a hole, it is not a layer of dead cells.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|False|
|HasParametricGeometry|[AbstractColumnLayerGridRepresentation.1.0.0](AbstractColumnLayerGridRepresentation.1.0.0.md)|boolean|optional|Has Parametric Geometry|Indicate that the nodes of the grid are given by means of a parameter along the pillar. Otherwise nodes of the grid are explicitly given by means of an XYZ triplet.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|False|
|HasSplitNode|[AbstractColumnLayerGridRepresentation.1.0.0](AbstractColumnLayerGridRepresentation.1.0.0.md)|boolean|optional|Has split node|Indicate that the grid contains some split nodes i.e some node which are not on a pillar.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|False|
|HasTruncations|[AbstractColumnLayerGridRepresentation.1.0.0](AbstractColumnLayerGridRepresentation.1.0.0.md)|boolean|optional|Has Truncations|Indicate that some of the pillars of the grid are truncated (Fault contact in Y shape for example)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|False|
|ExpansionInDirection|[AbstractColumnLayerGridRepresentation.1.0.0](AbstractColumnLayerGridRepresentation.1.0.0.md)|enum string|optional|Expansion in direction|Indicate if a grid has been topologically expanded in a particular dimension (K expansion, J expansion, I expansion)|<code>I&#124;J&#124;K</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|I|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## 3. Table of AbstractIjkGridRepresentation Data Properties, Section AbstractIjkGridRepresentation

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|Ni| |integer|optional|Count of cells in I direction|Count of cells in the I-direction (aka first and/or fastest direction) in the grid. Must be positive.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|25|
|Nj| |integer|optional|Count of cells in J direction|Count of cells in the J-direction (aka second direction) in the grid. Must be positive.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|50|
|IsRightHanded| |boolean|optional|Is Right Handed|Indicates that the IJK grid is right handed, as determined by the triple product of tangent vectors in the I, J, and K directions.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|True|
|IsRadial| |boolean|optional|Is Radial|TRUE if the grid is periodic in J, i.e., has the topology of a complete 360 degree circle.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|False|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# AbstractIjkGridRepresentation.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|
|-----|-----|-----|-----|
| Included by | [GpGridRepresentation.1.0.0](../work-product-component/GpGridRepresentation.1.0.0.md) | IjkGridPatches[] | many (as array) |
| Included by | [IjkGridRepresentation.1.0.0](../work-product-component/IjkGridRepresentation.1.0.0.md) | allOf | one |
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
 
# E-R Diagram AbstractIjkGridRepresentation
 
![AbstractIjkGridRepresentation.1.0.0](../_diagrams/abstract/AbstractIjkGridRepresentation.1.0.0.png)
 
 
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