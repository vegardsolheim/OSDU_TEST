<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# AbstractLabelAndValue [Status: Accepted]
One LabelType, e.g., GeoLabelType, associated with a value. The value type (number, integer, boolean, string, relationship) is implied by the label type (related via LabelTypeID). If the label type's ValueCount is greater than 1, then arrays of number, integer, boolean, string or relationships are expected to be populated.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractLabelAndValue:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M23.0, tag v0.26.0
* Link to &rarr; Proposal workbook [AbstractLabelAndValue.1.0.0.xlsx](https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/-/tree/master/Proposals/abstract/AbstractLabelAndValue.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema AbstractLabelAndValue.1.0.0.json](../../Authoring/abstract/AbstractLabelAndValue.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractLabelAndValue.1.0.0.json](../../Generated/abstract/AbstractLabelAndValue.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource AbstractLabelAndValue.1.0.0.json](../../SchemaRegistrationResources/shared-schemas/osdu/abstract/AbstractLabelAndValue.1.0.0.json)
* Link to worked examples in context &rarr; [Topic: GeoLabelSet Usage](../../Examples/WorkedExamples/ReservoirManagement/GeoLabels/README.md)

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams AbstractLabelAndValue


## Outgoing Relationships for AbstractLabelAndValue

![AbstractLabelAndValue](../_diagrams/abstract/AbstractLabelAndValue.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## AbstractLabelAndValue Referenced by other Entities

![AbstractLabelAndValue](../_diagrams/abstract/AbstractLabelAndValue.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractLabelAndValue Properties

## Table of AbstractLabelAndValue Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|LabelTypeID<br> &rarr; [GeoLabelType](../reference-data/GeoLabelType.1.0.0.md)| |string|required|Label Type ID|The reference to a label type record, e.g., a GeoLabelType, describing the details and facets. The content of the referenced label type determines, which properties are expected to be populated.|<code>^[\w\-\.]+:reference-data\-\-GeoLabelType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [GeoLabelType](../reference-data/GeoLabelType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--GeoLabelType:Thickness.Average.Net.TrueStratigraphic.Sand:|
|ValueAsNumber| |number|optional|Value As Number|A numeric, floating point label value. Only populated if the associated labelType data.ValueType is 'number'. The label type's ValueCount must be 1.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ValueAsInteger| |integer|optional|Value As Integer|An integer label value. Only populated if the associated labelType data.ValueType is 'integer'. The label type's ValueCount must be 1.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ValueAsBoolean| |boolean|optional|Value As Boolean|A Boolean label value. Only populated if the associated labelType data.ValueType is 'boolean'. The label type's ValueCount must be 1.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|Yes|
|ValueAsString| |string|optional|Value As String|A textual label value. Only populated if the associated labelType data.ValueType is 'string'. Not to be used for relationships, see ValueAsRelatedID. The label type's ValueCount must be 1.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|Reef pinnacle|
|ValueAsRelatedID| |string|optional|Value As Related ID|A label relationship to another record via its record id:version, where version is optional. The expected target type is defined in labelType.RelationshipTargetKind. Only populated if the associated labelType data.ValueType is 'string'. The label type's ValueCount must be 1.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.\:\%]+:[0-9]*$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:work-product-component--StratigraphicUnitInterpretation:Volve-NORDLAND-GP.:|
|ValueAsDateTime| |string|optional|Value As Date-Time|A label value as date or date time. Only populated if the associated labelType data.ValueType is 'string'. The label type's ValueCount must be 1.|(No pattern)|date-time|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ValueAsNumberArray[]| |number|optional|Value As Number Array|A numeric, floating point label value. Only populated if the associated labelType data.ValueType is 'number'. The label type's ValueCount is greater than 1.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|[1.2, 3.4, 5.6]|
|ValueAsIntegerArray[]| |integer|optional|Value As Integer Array|An integer label value. Only populated if the associated labelType data.ValueType is 'integer'. The label type's ValueCount is greater than 1.|<code>^[0-9]+$</code>|integer|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|[1, 2, 3]|
|ValueAsBooleanArray[]| |boolean|optional|Value As Boolean Array|A Boolean label value. Only populated if the associated labelType data.ValueType is 'boolean'. The label type's ValueCount is greater than 1.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|[false, true, true]|
|ValueAsStringArray[]| |string|optional|Value As String Array|A textual label value. Only populated if the associated labelType data.ValueType is 'string'. Not to be used for relationships, see ValueAsRelatedID. The label type's ValueCount is greater than 1.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|["Text 1", "Text 2", "Text 3"]|
|ValueAsRelatedIDs[]| |string|optional|Value As Related ID Array|A label relationship to another record via its record id:version, where version is optional. The expected target type is defined in labelType.RelationshipTargetKind. Only populated if the associated labelType data.ValueType is 'string'. The label type's ValueCount is greater than 1.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.\:\%]+:[0-9]*$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|["namespace:work-product-component--StratigraphicUnitInterpretation:Sleipner-:", "namespace:work-product-component--StratigraphicUnitInterpretation:Skagerrak-:", "namespace:work-product-component--StratigraphicUnitInterpretation:Smith-Bank-:"]|
|ValueAsDateTimeArray[]| |string|optional|Value As Date-Time Array|A label value as date or date time. Only populated if the associated labelType data.ValueType is 'string'. The label type's ValueCount is greater than 1.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|["2024-01-02", "2024-01-09", "2024-01-16"]|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractLabelAndValue.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Included by | [GeoLabelSet.1.0.0](../work-product-component/GeoLabelSet.1.0.0.md) | LabelAndValues[] | many (as array) |  |
| Included by | [GeoLabelSet.1.1.0](../work-product-component/GeoLabelSet.1.1.0.md) | LabelAndValues[] | many (as array) |  |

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