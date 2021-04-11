<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# AbstractBusinessRule 
The business rule is a collection of one or more data rule sets with their run status as well as a collection of individual rules with their run status.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractBusinessRule:1.0.0`
* Link to &rarr; [Authoring Schema AbstractBusinessRule.1.0.0](../../Authoring/abstract/AbstractBusinessRule.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractBusinessRule.1.0.0](../../Generated/abstract/AbstractBusinessRule.1.0.0.json)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
## Table of AbstractBusinessRule Properties (Version 1.0.0)
 
|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Skipped for Indexing|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_DataRuleSets[]_|_ _|_object_|_optional_|_Data Rule Sets_|_The list of data rule sets that is relevant for this business process. Each data rule set reference is associated with a run-status._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(Not skipped for indexing)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|DataRuleSets[].DataRuleSetID &rarr; [QualityDataRuleSet](../reference-data/QualityDataRuleSet.1.0.0.md)| |string|optional|Data Rule Set Id|The relationship to the QualityDataRuleSet.|<code>^[\w\-\.]+:reference-data\-\-QualityDataRuleSet:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [QualityDataRuleSet](../reference-data/QualityDataRuleSet.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)|
|DataRuleSets[].DataRuleSetRunStatus| |boolean|optional|Data Rule Set Run Status|True if data ruleset rule has passed, False if data ruleset rule dit not pass.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)|
|_DataRules[]_|_ _|_object_|_optional_|_Data Rules_|_The list of individual data rules that is relevant for this business process. Each data rule reference is associated with a run-status._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(Not skipped for indexing)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|DataRules[].DataRuleID &rarr; [QualityDataRule](../reference-data/QualityDataRule.1.0.0.md)| |string|optional|Data Rule Id|The relationship to the individual QualityDataRule.|<code>^[\w\-\.]+:reference-data\-\-QualityDataRule:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [QualityDataRule](../reference-data/QualityDataRule.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)|
|DataRules[].DataRuleRunStatus| |boolean|optional|Data Rule Run Status|True if data rule has passed, False if data rule did not pass.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# AbstractBusinessRule.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|
|-----|-----|-----|-----|
| Included by | [DataQuality.1.0.0](../work-product-component/DataQuality.1.0.0.md) | BusinessRules | one |
| Included by | [DataQuality.1.0.1](../work-product-component/DataQuality.1.0.1.md) | BusinessRules | one |
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
 
# E-R Diagram AbstractBusinessRule
 
![AbstractBusinessRule.1.0.0](../_diagrams/abstract/AbstractBusinessRule.1.0.0.png)
 
 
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