<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# Abstract Tubular Component Connection [Status: Accepted]
Tubular Connection specific properties. Based on WITSML Tubular  Component 'Connection' ComplexType.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractTubularComponentConnection:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M25.5, tag v0.28.5
* Link to &rarr; Proposal workbook [AbstractTubularComponentConnection.1.0.0.xlsx](../../Proposals/abstract/AbstractTubularComponentConnection.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema AbstractTubularComponentConnection.1.0.0.json](../../Authoring/abstract/AbstractTubularComponentConnection.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractTubularComponentConnection.1.0.0.json](../../Generated/abstract/AbstractTubularComponentConnection.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource AbstractTubularComponentConnection.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/abstract/AbstractTubularComponentConnection.1.0.0.json)

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams Abstract Tubular Component Connection


## Outgoing Relationships for Abstract Tubular Component Connection

![Abstract Tubular Component Connection](../_diagrams/abstract/AbstractTubularComponentConnection.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Abstract Tubular Component Connection Referenced by other Entities

![Abstract Tubular Component Connection](../_diagrams/abstract/AbstractTubularComponentConnection.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Abstract Tubular Component Connection Properties

## Table of Abstract Tubular Component Connection Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|CXNOuterDiameter| |number|optional|Connection Outer Diameter|Outside diameter (OD) of the body of the connection.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|5 in|
|CXNInnerDiameter| |number|optional|Connection Inner Diameter|Inside diameter (ID) of the connection.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|4.276 in|
|OutsideConnectionLength| |number|optional|Outside Connection Length|External length of the connection.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|InsideConnectionLength| |number|optional|Inside Connection Length|Internal length of the connection.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ThreadTypeID<br> &rarr; [TubularComponentConnectionType](../reference-data/TubularComponentConnectionType.1.0.0.md)| |string|optional|Thread Type Identifier|Thread/Connection Type|<code>^[\w\-\.]+:reference-data\-\-TubularComponentConnectionType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [TubularComponentConnectionType](../reference-data/TubularComponentConnectionType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ThreadSize| |number|optional|Thread Size|Thread size/diameter.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|YieldStress| |number|optional|Yield Stress|Tensile yield stress of the connection|(No pattern)|(No format)|UOM:pressure|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|YieldTorque| |number|optional|Yield Torque|Torque limit for the connection|(No pattern)|(No format)|UOM:moment of force|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|PositionID<br> &rarr; [TubularComponentCXNPosition](../reference-data/TubularComponentCXNPosition.1.0.0.md)| |string|optional|Position Identifier|Position of connection|<code>^[\w\-\.]+:reference-data\-\-TubularComponentCXNPosition:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [TubularComponentCXNPosition](../reference-data/TubularComponentCXNPosition.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|CriticalCrossSectionArea| |number|optional|Critical Cross Section Area|Critical Cross Section Area (for bending stiffness ratio).|(No pattern)|(No format)|UOM:area|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|LeakPressure| |number|optional|Leak Pressure|Leak Pressure|(No pattern)|(No format)|UOM:pressure|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|MakeUpTorque| |number|optional|Make Up Torque|Make Up Torque|(No pattern)|(No format)|UOM:moment of force|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractTubularComponentConnection.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Included by | [TubularComponent.2.3.0](../master-data/TubularComponent.2.3.0.md) | Connections[] | many (as array) |  |
| Included by | [TubularComponent.2.4.0](../master-data/TubularComponent.2.4.0.md) | Connections[] | many (as array) |  |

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
_**Copyright 2025, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._