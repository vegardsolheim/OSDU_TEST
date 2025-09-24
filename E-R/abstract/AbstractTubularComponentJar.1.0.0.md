<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# Abstract Tubular Component Jar [Status: Accepted]
Captures information about drilling jars, which are mechanical or hydraulic devices used in the drill stem to deliver an impact load to another component of the drill stem, especially when that component is stuck.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractTubularComponentJar:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M25.5, tag v0.28.5
* Link to &rarr; Proposal workbook [AbstractTubularComponentJar.1.0.0.xlsx](../../Proposals/abstract/AbstractTubularComponentJar.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema AbstractTubularComponentJar.1.0.0.json](../../Authoring/abstract/AbstractTubularComponentJar.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractTubularComponentJar.1.0.0.json](../../Generated/abstract/AbstractTubularComponentJar.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource AbstractTubularComponentJar.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/abstract/AbstractTubularComponentJar.1.0.0.json)

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams Abstract Tubular Component Jar


## Outgoing Relationships for Abstract Tubular Component Jar

![Abstract Tubular Component Jar](../_diagrams/abstract/AbstractTubularComponentJar.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Abstract Tubular Component Jar Referenced by other Entities

![Abstract Tubular Component Jar](../_diagrams/abstract/AbstractTubularComponentJar.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Abstract Tubular Component Jar Properties

## Table of Abstract Tubular Component Jar Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|UpSetForce| |number|optional|Up Set Force|Specifies the force required to set the springs inside a mechanical jar into a position to trip the jar in an upward direction.|(No pattern)|(No format)|UOM:force|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|DownSetForce| |number|optional|Down Set Force|Specifies the force required to set the springs inside a mechanical jar into a position to trip the jar in a downward direction.|(No pattern)|(No format)|UOM:force|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|UpTripForce| |number|optional|Up Trip Force|Specifies the force required to trip the jar upwards.|(No pattern)|(No format)|UOM:force|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|DownTripForce| |number|optional|Down Trip Force|Specifies the force required to trip the jar downward.|(No pattern)|(No format)|UOM:force|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|PumpOpenForce| |number|optional|Pump Open Force|Specifies the force present when jarring while circulating, and if pressure is trapped below the bit.|(No pattern)|(No format)|UOM:force|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|SealFrictionForce| |number|optional|Seal Friction Force|Specifies the force required to move a hydraulic jar from the tripped position to the reset position so it can be tripped again. .|(No pattern)|(No format)|UOM:force|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|JarTypeID<br> &rarr; [JarType](../reference-data/JarType.1.0.0.md)| |string|optional|Jar Type ID|Specifies the type of jar.|<code>^[\w\-\.]+:reference-data\-\-JarType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [JarType](../reference-data/JarType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|JarActionTypeID<br> &rarr; [JarActionType](../reference-data/JarActionType.1.0.0.md)| |string|optional|Jar Action Type ID|Specifies the type of jar action.|<code>^[\w\-\.]+:reference-data\-\-JarActionType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [JarActionType](../reference-data/JarActionType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractTubularComponentJar.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Included by | [TubularComponent.2.4.0](../master-data/TubularComponent.2.4.0.md) | Jar | one |  |
| Included by | [TubularComponent.2.4.0](../master-data/TubularComponent.2.4.0.md) | MWDTool | one |  |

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