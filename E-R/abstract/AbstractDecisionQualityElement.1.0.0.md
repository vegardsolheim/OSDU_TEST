<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# AbstractDecisionQualityElement [Status: Accepted]
The context for a decision quality element according to https://www.decisionprofessionals.com, i.e., one of AppropriateFrame, DoableAlternatives, InformationReliability, TradeOffAnalysis, ReasoningCorrectness, CommitmentToAction.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractDecisionQualityElement:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M23.0, tag v0.26.0
* Link to &rarr; Proposal workbook [AbstractDecisionQualityElement.1.0.0.xlsx](https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/-/tree/master/Proposals/abstract/AbstractDecisionQualityElement.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema AbstractDecisionQualityElement.1.0.0.json](../../Authoring/abstract/AbstractDecisionQualityElement.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractDecisionQualityElement.1.0.0.json](../../Generated/abstract/AbstractDecisionQualityElement.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource AbstractDecisionQualityElement.1.0.0.json](../../SchemaRegistrationResources/shared-schemas/osdu/abstract/AbstractDecisionQualityElement.1.0.0.json)

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams AbstractDecisionQualityElement


## Outgoing Relationships for AbstractDecisionQualityElement

![AbstractDecisionQualityElement](../_diagrams/abstract/AbstractDecisionQualityElement.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## AbstractDecisionQualityElement Referenced by other Entities

![AbstractDecisionQualityElement](../_diagrams/abstract/AbstractDecisionQualityElement.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractDecisionQualityElement Properties

## Table of AbstractDecisionQualityElement Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|EvidenceAsText| |string|optional|Evidence as Text|A simple text providing the necessary evidence for this aspect of decision quality.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|EvidenceDocumentID<br> &rarr; [Document](../work-product-component/Document.1.3.0.md)| |string|optional|Evidence Document ID|The related Document holding the evidence for this aspect of decision quality.|<code>^[\w\-\.]+:work-product-component\-\-Document:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [Document](../work-product-component/Document.1.3.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|EvidenceDataCollectionID<br> &rarr; [PersistedCollection](../work-product-component/PersistedCollection.1.2.0.md)| |string|optional|Evidence Data Collection ID|The related PersistedCollection, which keeps the data context for this aspect of decision quality.|<code>^[\w\-\.]+:work-product-component\-\-PersistedCollection:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [PersistedCollection](../work-product-component/PersistedCollection.1.2.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_Remarks[]_|_[AbstractRemark.1.0.0](AbstractRemark.1.0.0.md)_|_object_|_optional_|_AbstractRemark_|_The array of remarks. Fragment Description: A remark object, pairing a remark text with a source, e.g. an author, and a date, which is typically included in an array. The RemarkSequenceNumber acts as unique key in this case._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_flattened_|_(Not derived)_|_(No natural key)_|_(No example)_|
|Remarks[].RemarkSequenceNumber|[AbstractRemark.1.0.0](AbstractRemark.1.0.0.md)|integer|optional|Remark Sequence Number|A unique identifier for each remark record. This identifier is used to uniquely identify a member in an array of remarks.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|1|
|Remarks[].Remark|[AbstractRemark.1.0.0](AbstractRemark.1.0.0.md)|string|optional|Remark|A descriptive comment for this remark.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|Remarks[].RemarkSource|[AbstractRemark.1.0.0](AbstractRemark.1.0.0.md)|string|optional|Remark Source|The person, vendor, interpreter or other provider of information.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|Remarks[].RemarkDate|[AbstractRemark.1.0.0](AbstractRemark.1.0.0.md)|string|optional|Remark Date|The date the remark was issued.|(No pattern)|date|DateTime|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|AssessmentID<br> &rarr; [AssessedDecisionQuality](../reference-data/AssessedDecisionQuality.1.0.0.md)| |string|optional|Assessment ID|The assessed decision quality (Sufficient, within acceptable range and residual risk, insufficient)|<code>^[\w\-\.]+:reference-data\-\-AssessedDecisionQuality:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [AssessedDecisionQuality](../reference-data/AssessedDecisionQuality.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractDecisionQualityElement.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Included by | [BusinessDecision.1.0.0](../master-data/BusinessDecision.1.0.0.md) | DecisionQualities.AppropriateFrame | one |  |
| Included by | [BusinessDecision.1.0.0](../master-data/BusinessDecision.1.0.0.md) | DecisionQualities.DoableAlternatives[] | many (as array) |  |
| Included by | [BusinessDecision.1.0.0](../master-data/BusinessDecision.1.0.0.md) | DecisionQualities.InformationReliability | one |  |
| Included by | [BusinessDecision.1.0.0](../master-data/BusinessDecision.1.0.0.md) | DecisionQualities.TradeOffAnalysis | one |  |
| Included by | [BusinessDecision.1.0.0](../master-data/BusinessDecision.1.0.0.md) | DecisionQualities.ReasoningCorrectness | one |  |
| Included by | [BusinessDecision.1.0.0](../master-data/BusinessDecision.1.0.0.md) | DecisionQualities.CommitmentToAction | one |  |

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