<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# Abstract Tubular Component Bit Record [Status: Accepted]
Tubular Component Bit Record specific properties. Based on WITSML Tubular  Component 'BitRecord' ComplexType.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractTubularComponentBitRecord:1.1.0`
* Schema status: PUBLISHED
* First deployed with milestone M25.8, tag v0.28.8
* **Migration Guide (M25.8)** [`osdu:wks:AbstractTubularComponentBitRecord:1.0.0` &rarr; `osdu:wks:AbstractTubularComponentBitRecord:1.1.0`](../../Guides/MigrationGuides/M25.8/abstract--AbstractTubularComponentBitRecord.1.0.0.md)
* Link to &rarr; Proposal workbook [AbstractTubularComponentBitRecord.1.1.0.xlsx](../../Proposals/abstract/AbstractTubularComponentBitRecord.1.1.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema AbstractTubularComponentBitRecord.1.1.0.json](../../Authoring/abstract/AbstractTubularComponentBitRecord.1.1.0.json)
* Link to &rarr; [Generated Schema AbstractTubularComponentBitRecord.1.1.0.json](../../Generated/abstract/AbstractTubularComponentBitRecord.1.1.0.json)
* Link to &rarr; [Community Schema Registration Resource AbstractTubularComponentBitRecord.1.1.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/abstract/AbstractTubularComponentBitRecord.1.1.0.json)

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams Abstract Tubular Component Bit Record


## Outgoing Relationships for Abstract Tubular Component Bit Record

![Abstract Tubular Component Bit Record](../_diagrams/abstract/AbstractTubularComponentBitRecord.1.1.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Abstract Tubular Component Bit Record Referenced by other Entities

![Abstract Tubular Component Bit Record](../_diagrams/abstract/AbstractTubularComponentBitRecord.1.1.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Abstract Tubular Component Bit Record Properties

## Table of Abstract Tubular Component Bit Record Properties (Version 1.1.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|NumBit| |string|optional|Identifier|Bit number and rerun number e.g. "4.1" for the first rerun of bit 4.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|4.1|
|DiameterBit| |number|optional|Bit Diameter|Diameter of drilled hole.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|8.5 in|
|DiameterPassThrough| |number|optional|Pass Through Diameter|Minimum hole or tubing which bit will pass through (for bi-centre bits).|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|DiameterPilot| |number|optional|Pilot Diameter|Diameter of pilot bit (for bi-centre bits).|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|TypeBitID<br> &rarr; [BitType](../reference-data/BitType.1.0.2.md)| |string|optional|Bit Type Identifier|Type of bit.|<code>^[\w\-\.]+:reference-data\-\-BitType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [BitType](../reference-data/BitType.1.0.2.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--BitType:PDC:|
|Cost| |number|optional|Cost|Bit cost in local currency.|(No pattern)|(No format)|UOM:cost|(No indexing hint)|(Not derived)|(No natural key)|12500|
|MfgCode| |string|optional|Manufacturer Code|The manufacturer's code for the bit e.g. model number|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|QD506HX|
|IADCCode| |string|optional|IADC code|IADC bit code for PDC/Roller Cone Bits|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|837|
|InitialConditionInnerID<br> &rarr; [BitDullInnerOuter](../reference-data/BitDullInnerOuter.1.0.0.md)| |string|optional|Initial Inner Condition Identifier|As run bit IADC Dull Grade (I) Condition of Inner tooth rows (inner 2/3 of bit) (0-8).|<code>^[\w\-\.]+:reference-data\-\-BitDullInnerOuter:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [BitDullInnerOuter](../reference-data/BitDullInnerOuter.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--BitDullInnerOuter:1:|
|InitialConditionOuterID<br> &rarr; [BitDullInnerOuter](../reference-data/BitDullInnerOuter.1.0.0.md)| |string|optional|Initial Outer Condition Identifier|As run bit IADC Dull Grade (O) Condition of Outer tooth rows (outer 1/3 of bit) (0-8).|<code>^[\w\-\.]+:reference-data\-\-BitDullInnerOuter:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [BitDullInnerOuter](../reference-data/BitDullInnerOuter.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--BitDullInnerOuter:0:|
|InitialConditionDullID<br> &rarr; [BitDullCode](../reference-data/BitDullCode.1.0.1.md)| |string|optional|Initial Dull Condition Identifier|As run bit IADC Dull Grade (D) Overall dull condition from IADC bit wear 2 character codes.|<code>^[\w\-\.]+:reference-data\-\-BitDullCode:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [BitDullCode](../reference-data/BitDullCode.1.0.1.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--BitDullCode:WT:|
|InitialConditionLocationID<br> &rarr; [BitDullLocationCode](../reference-data/BitDullLocationCode.1.0.0.md)| |string|optional|Initial Condition Location Identifier|As run bit IADC Dull Grade (L) Location Row and cone numbers where wear located (e.g. Cracked Cone, Lost Cone etc).|<code>^[\w\-\.]+:reference-data\-\-BitDullLocationCode:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [BitDullLocationCode](../reference-data/BitDullLocationCode.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--BitDullLocationCode:A:|
|InitialConditionBearingID<br> &rarr; [BitDullBearingCode](../reference-data/BitDullBearingCode.1.0.0.md)| |string|optional|Initial Condition Bearing Identifier|As run bit IADC Dull Grade (B) Condition of bit Bearings (integer 0-8 or E, F, N or X)).|<code>^[\w\-\.]+:reference-data\-\-BitDullBearingCode:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [BitDullBearingCode](../reference-data/BitDullBearingCode.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--BitDullBearingCode:0:|
|InitialConditionGaugeID<br> &rarr; [BitDullGaugeCode](../reference-data/BitDullGaugeCode.1.0.0.md)| |string|optional|Initial Condition Gauge Identifier|As run bit IADC Dull Grade (G) Condition of bit Gauge in 1/16 of an inch. I = in gauge, else number of 16ths out of gauge.|<code>^[\w\-\.]+:reference-data\-\-BitDullGaugeCode:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [BitDullGaugeCode](../reference-data/BitDullGaugeCode.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--BitDullGaugeCode:I:|
|InitialConditionOtherID<br> &rarr; [BitDullCode](../reference-data/BitDullCode.1.0.1.md)| |string|optional|Initial Condition Other Identifier|As run bit IADC Dull Grade (O) Other comments on bit condition from IADC list (BitDullCode in standard list).|<code>^[\w\-\.]+:reference-data\-\-BitDullCode:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [BitDullCode](../reference-data/BitDullCode.1.0.1.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--BitDullCode:O:|
|InitialConditionReasonID<br> &rarr; [BitReasonPulledCode](../reference-data/BitReasonPulledCode.1.0.0.md)| |string|optional|Initial Condition Reason Identifier|As run bit IADC Dull Grade (R) Reason bit was pulled|<code>^[\w\-\.]+:reference-data\-\-BitReasonPulledCode:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [BitReasonPulledCode](../reference-data/BitReasonPulledCode.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--BitReasonPulledCode:TD:|
|FinalConditionInnerID<br> &rarr; [BitDullInnerOuter](../reference-data/BitDullInnerOuter.1.0.0.md)| |string|optional|Final Condition Inner Identifier|Pulled bit IADC Dull Grade (I) Condition of Inner tooth rows (inner 2/3 of bit) (0-8).|<code>^[\w\-\.]+:reference-data\-\-BitDullInnerOuter:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [BitDullInnerOuter](../reference-data/BitDullInnerOuter.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--BitDullInnerOuter:1:|
|FinalConditionOuterID<br> &rarr; [BitDullInnerOuter](../reference-data/BitDullInnerOuter.1.0.0.md)| |string|optional|Final Condition Outer Identifier|Pulled bit IADC Dull Grade (O) Condition of Outer tooth rows (outer 1/3 of bit) (0-8).|<code>^[\w\-\.]+:reference-data\-\-BitDullInnerOuter:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [BitDullInnerOuter](../reference-data/BitDullInnerOuter.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--BitDullInnerOuter:0:|
|FinalConditionDullID<br> &rarr; [BitDullCode](../reference-data/BitDullCode.1.0.1.md)| |string|optional|Final Condition Dull Identifier|Pulled bit IADC Dull Grade (D) Overall Dull condition from IADC bit wear 2 character codes.|<code>^[\w\-\.]+:reference-data\-\-BitDullCode:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [BitDullCode](../reference-data/BitDullCode.1.0.1.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--BitDullCode:WT:|
|FinalConditionLocationID<br> &rarr; [BitDullLocationCode](../reference-data/BitDullLocationCode.1.0.0.md)| |string|optional|Final Condition Location Identifier|Pulled bit IADC Dull Grade (L) Location Row and cone numbers where wear located (e.g. Cracked Cone, Lost Cone etc).|<code>^[\w\-\.]+:reference-data\-\-BitDullLocationCode:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [BitDullLocationCode](../reference-data/BitDullLocationCode.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--BitDullLocationCode:A:|
|FinalConditionBearingID<br> &rarr; [BitDullBearingCode](../reference-data/BitDullBearingCode.1.0.0.md)| |string|optional|Final Condition Bearing Identifier|Pulled bit IADC Dull Grade (B) Condition of bit Bearings (integer 0-8 or E, F, N or X).|<code>^[\w\-\.]+:reference-data\-\-BitDullBearingCode:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [BitDullBearingCode](../reference-data/BitDullBearingCode.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--BitDullBearingCode:0:|
|FinalConditionGaugeID<br> &rarr; [BitDullGaugeCode](../reference-data/BitDullGaugeCode.1.0.0.md)| |string|optional|Final Condition Gauge Identifier|Pulled bit IADC Dull Grade (G) Condition of bit Gauge in 1/16 of a inch. I = in gauge, else number of 16ths out of gauge.|<code>^[\w\-\.]+:reference-data\-\-BitDullGaugeCode:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [BitDullGaugeCode](../reference-data/BitDullGaugeCode.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--BitDullGaugeCode:I:|
|FinalConditionOtherID<br> &rarr; [BitDullCode](../reference-data/BitDullCode.1.0.1.md)| |string|optional|Final Condition Other Identifier|Pulled bit IADC Dull Grade (O) Other comments on bit condition.|<code>^[\w\-\.]+:reference-data\-\-BitDullCode:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [BitDullCode](../reference-data/BitDullCode.1.0.1.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--BitDullCode:O:|
|FinalConditionReasonID<br> &rarr; [BitReasonPulledCode](../reference-data/BitReasonPulledCode.1.0.0.md)| |string|optional|Final Condition Reason Identifier|Pulled bit  IADC Dull Grade (R) Reason bit was pulled.|<code>^[\w\-\.]+:reference-data\-\-BitReasonPulledCode:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [BitReasonPulledCode](../reference-data/BitReasonPulledCode.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--BitReasonPulledCode:TD:|
|BitDullComments| |string|optional|Bit Dull Comments|Any other Bit Dull comments/description, older T-B-G code or full formatted dull grade e.g.  0-2-WT-N/S-X-I-LN-TD|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|1-0-WT-A-0-I-O-TD|
|DriveType| |string|optional|Drive Type|Bit drive type (Motor, rotary table etc).|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|Motor|
|BitClass| |string|optional|Bit Class|N = new, U = used.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|R|
|ReRunBitNumber| |string|optional|Re-run Bit Number|Re-run Bit Number to describe bit number when previously run|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|1|
|HardAbrasiveFormationID<br> &rarr; [BitFormationType](../reference-data/BitFormationType.1.0.0.md)| |string|optional|Hard/Abrasive Formation Identifier|Hard/Abrasive Formation|<code>^[\w\-\.]+:reference-data\-\-BitFormationType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [BitFormationType](../reference-data/BitFormationType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--BitFormationType:Hard:|
|HoursOnBit| |number|optional|Hours On Bit|Cumulative Hours on Bit|(No pattern)|(No format)|UOM:time|(No indexing hint)|(Not derived)|(No natural key)|266|
|Remarks| |string|optional|Remarks|Remarks|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|Bit 4.1 pulled at 8-1/2 section TD. Bit was clean at surface graded by tool hand.|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractTubularComponentBitRecord.1.1.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Included by | [TubularComponent.2.4.0](../master-data/TubularComponent.2.4.0.md) | BitRecord | one |  |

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