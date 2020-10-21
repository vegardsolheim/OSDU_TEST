<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# AbstractBusinessRule 
The business rule is a collection of one or more data rule sets with their run status as well as a collection of individual rules with their run status.
* Link to &rarr; [Authoring Schema AbstractBusinessRule.1.0.0](../../Authoring/abstract/AbstractBusinessRule.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractBusinessRule.1.0.0](../../Generated/abstract/AbstractBusinessRule.1.0.0.json)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
## Table of AbstractBusinessRule Properties (Version 1.0.0)
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Skipped for Indexing|Derived|Natural key|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----
DataRuleSets[].DataRuleSetID &rarr; [QualityDataRuleSet](../reference-data/QualityDataRuleSet.1.0.0.md)| |string|optional|Data Rule Set Id|The relationship to the QualityDataRuleSet.|^srn:&lt;namespace&gt;:reference-data\/QualityDataRuleSet:[^:]+:[0-9]*$ &rarr; [QualityDataRuleSet](../reference-data/QualityDataRuleSet.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
DataRuleSets[].DataRuleSetRunStatus| |boolean|optional|Data Rule Set Run Status|True if data ruleset rule has passed, False if data ruleset rule dit not pass.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
DataRules[].DataRuleID &rarr; [QualityDataRule](../reference-data/QualityDataRule.1.0.0.md)| |string|optional|Data Rule Id|The relationship to the individual QualityDataRule.|^srn:&lt;namespace&gt;:reference-data\/QualityDataRule:[^:]+:[0-9]*$ &rarr; [QualityDataRule](../reference-data/QualityDataRule.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
DataRules[].DataRuleRunStatus| |boolean|optional|Data Rule Run Status|True if data rule has passed, False if data rule did not pass.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# AbstractBusinessRule.1.0.0 Usage

Usage Kind|Target Entity|Target Property|Cardinality
-----|-----|-----|-----
included by | [DataQuality.1.0.0](../work-product-component/DataQuality.1.0.0.md) | BusinessRules | one
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
 
# E-R Diagram AbstractBusinessRule
 
![AbstractBusinessRule.1.0.0](../_diagrams/abstract/AbstractBusinessRule.1.0.0.png)
 
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
# Copyright Notice
_**Copyright 2020, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._