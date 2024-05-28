<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# AbstractLocationUncertainty [Status: Pending]
Enter a meaningful description for AbstractLocationUncertainty.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractLocationUncertainty:1.0.0`
* Schema status: DEVELOPMENT
* First deployed with milestone M24.1, tag v0.27.1
* Link to &rarr; Proposal workbook [AbstractLocationUncertainty.1.0.0.xlsx](../../Proposals/abstract/AbstractLocationUncertainty.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema AbstractLocationUncertainty.1.0.0.json](../../Authoring/abstract/AbstractLocationUncertainty.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractLocationUncertainty.1.0.0.json](../../Generated/abstract/AbstractLocationUncertainty.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource AbstractLocationUncertainty.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/abstract/AbstractLocationUncertainty.1.0.0.json)

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams AbstractLocationUncertainty


## Outgoing Relationships for AbstractLocationUncertainty

![AbstractLocationUncertainty](../_diagrams/abstract/AbstractLocationUncertainty.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## AbstractLocationUncertainty Referenced by other Entities

![AbstractLocationUncertainty](../_diagrams/abstract/AbstractLocationUncertainty.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractLocationUncertainty Properties

## Table of AbstractLocationUncertainty Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|HorizontalUncertainty| |number|optional|Horizontal Uncertainty|The radius about a given horizontal position that will contain the true value of the measurement at the indicated confidence level. For example, if horizontal uncertainty is 1.5, the horizontal unit is meter and confidence level is 95, this is indicating that the actual horizontal position is expected to fall within a radius of 1.5 meters of the reported horizontal position 95% of the time.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|1.5|
|VerticalUncertainty| |number|optional|Vertical Uncertainty|The vertical interval about a given depth that will contain the true value of the measurement at the indicated confidence level. For example, if vertical uncertainty is 2, the vertical unit is meter and the confidence level is 95, this is indicating that the actual depth is expected to fall within 2 meters above or below the reported value 95% of the time.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|2|
|ConfidenceLevel| |integer|optional|Confidence Level|Confidence level expressed as percentage and indicates the degree of confidence that the prediction will hold. For example, if horizontal uncertainty is 1.5, the horizontal unit is meter and confidence level is 95, this is indicating that the actual horizontal position is expected to fall within a radius of 1.5 meters of the reported horizontal position 95% of the time.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|95|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractLocationUncertainty.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Included by | [Well.1.4.0](../master-data/Well.1.4.0.md) | LocationUncertainty | one |  |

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