<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# AbstractLocationUncertainty [Status: Accepted]
A simple uncertainty quantification for a point location.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractLocationUncertainty:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M24.2, tag v0.27.2
* Link to &rarr; Proposal workbook [AbstractLocationUncertainty.1.0.0.xlsx](../../Proposals/abstract/AbstractLocationUncertainty.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema AbstractLocationUncertainty.1.0.0.json](../../Authoring/abstract/AbstractLocationUncertainty.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractLocationUncertainty.1.0.0.json](../../Generated/abstract/AbstractLocationUncertainty.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource AbstractLocationUncertainty.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/abstract/AbstractLocationUncertainty.1.0.0.json)
* Link to worked examples in context &rarr; [Topic: Trajectory Usage](../../Examples/WorkedExamples/WellboreTrajectory/README.md)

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
|Radius3D| |number|optional|Radius3D|Position uncertainty refers to the radius around a given location that is likely to contain the true value of the measurement with a specified confidence level. The position is defined in three-dimensional space with x, y, and z coordinates. For instance, if the location uncertainty radius is 1.5 meters and the confidence level is 1 sigma (approximately 61% using Rayleigh distribution), it means that the actual location is expected to be within a sphere of 1.5 meters radius from the reported position 61% of the time.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|1.5|
|ConfidenceLevel| |number|optional|ConfidenceLevel|The confidence level, expressed as sigma and using Rayleigh distribution, indicates the degree of certainty that the predicted three-dimensional location is accurate. For example, if the location uncertainty radius is 1.5 meters and the confidence level is 1 sigma, it means that the actual position is expected to fall within a sphere with a radius of 1.5 meters from the reported position 61% of the time. The radius represents the extent of this sphere, defined by the location uncertainty. For a three-dimensional position given in x, y, and z coordinates, the rule of thumb for sigma levels is as follows when using Rayleigh distribution: 1 sigma corresponds to a 61% confidence level, 2 sigma corresponds to a 99% confidence level and 3 sigma corresponds to nearly a 100% confidence level. In comparison, for a one-dimensional case assuming Gaussian distribution, these sigma levels represent: 1 sigma corresponds to a 68% confidence level, 2 sigma corresponds to a 95% confidence level and 3 sigma corresponds to a 99.7% confidence level.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|1|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractLocationUncertainty.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Included by | [GenericSite.1.1.0](../master-data/GenericSite.1.1.0.md) | LocationUncertainty | one |  |
| Included by | [GenericSite.1.1.1](../master-data/GenericSite.1.1.1.md) | LocationUncertainty | one |  |
| Included by | [Well.1.4.0](../master-data/Well.1.4.0.md) | LocationUncertainty | one |  |
| Included by | [WellSiteStructure.1.0.0](../master-data/WellSiteStructure.1.0.0.md) | LocationUncertainty | one |  |
| Included by | [WellSiteStructure.1.0.0](../master-data/WellSiteStructure.1.0.0.md) | WellSlots[].SlotLocationUncertainty | one |  |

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