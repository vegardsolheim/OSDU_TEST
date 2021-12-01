<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# AbstractSingleValueProperty [Status: Accepted]
A single value of a particular property type. This can be measured or interpreted and represent an entire element with a single value (e.g., sum, average, min, max, standard deviation). Often this property can be used to describe aspects such as gross thickness, porosity, permeability, and reservoir Net to Gross. As one example among others, it applies to wellbore interval properties.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractSingleValueProperty:1.0.0`
* Link to &rarr; [Proposal workbook AbstractSingleValueProperty.1.0.0.xlsx](../../Proposals/abstract/AbstractSingleValueProperty.1.0.0.xlsx)
* Link to &rarr; [Authoring Schema AbstractSingleValueProperty.1.0.0.json](../../Authoring/abstract/AbstractSingleValueProperty.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractSingleValueProperty.1.0.0.json](../../Generated/abstract/AbstractSingleValueProperty.1.0.0.json)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
## Table of AbstractSingleValueProperty Properties (Version 1.0.0)
 
|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_PropertyType_|_[AbstractPropertyType.1.0.0](AbstractPropertyType.1.0.0.md)_|_object_|_required_|_AbstractPropertyType_|_Holding the relationship to the PropertyType reference data item, typically containing an Energistics PWLS 3 uuid. For better traceability and usability the property name is to be populated in the Name property. Fragment Description: A nested object holding the relationship to a PropertyType by id (uuid) and a derived, human-readable name._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|PropertyType.PropertyTypeID &rarr; [PropertyType](../reference-data/PropertyType.1.0.0.md)|[AbstractPropertyType.1.0.0](AbstractPropertyType.1.0.0.md)|string|optional|Property Type ID|The relationship to the PropertyType reference data item, typically containing an Energistics PWLS 3 uuid. For better traceability and usability the property name is to be populated in the Name property.|<code>^[\w\-\.]+:reference-data\-\-PropertyType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [PropertyType](../reference-data/PropertyType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--PropertyType:ace68d4c-7400-431d-9a33-0541b8bfc4b4:|
|PropertyType.Name|[AbstractPropertyType.1.0.0](AbstractPropertyType.1.0.0.md)|string|optional|Name|The name of the PropertyType, de-normalized, derived from the record referenced in PropertyTypeID.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|{"RelationshipPropertyName": "PropertyTypeID", "TargetPropertyName": "Name"}|(No natural key)|dip azimuth|
|Value| |number|required|Value|Value of the property|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# AbstractSingleValueProperty.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Included by | [StratigraphicWellboreIntervalSet.1.0.0](../work-product-component/StratigraphicWellboreIntervalSet.1.0.0.md) | StratigraphicIntervals[].Properties[] | many (as array) |  |
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
 
# E-R Diagram AbstractSingleValueProperty
 
![AbstractSingleValueProperty.1.0.0](../_diagrams/abstract/AbstractSingleValueProperty.1.0.0.png)
 
 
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