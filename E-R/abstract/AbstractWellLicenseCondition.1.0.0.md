<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# AbstractWellLicenseCondition [Status: Accepted]
The Well License Condition subset is necessarily abstract, because it is not possible to explicitly capture every kind of condition that may be imposed on a license by an authority, a partner or other stakeholder.  Conditions may be simple or complex, and are usually triggered by date or activity.  They also may specify requirements for how and when they must be completed.  License conditions are increasingly more rigorous,  and data submissions are  considered critical elements by most regulators. Some conditions are one time, and others are repeating.  In general, repeating conditions are tracked as obligations.

Conditions often have to do with regulatory compliance, environmental stewardship, reporting operations, providing technical or business data, paying fees or obtaining additional approvals under specific circumstances.

Failure to comply with license conditions can result in fines or other penalties, and license suspension or even revocation.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractWellLicenseCondition:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M22, tag v0.25.1
* Link to &rarr; Proposal workbook [AbstractWellLicenseCondition.1.0.0.xlsx](https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/-/tree/master/Proposals/abstract/AbstractWellLicenseCondition.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema AbstractWellLicenseCondition.1.0.0.json](../../Authoring/abstract/AbstractWellLicenseCondition.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractWellLicenseCondition.1.0.0.json](../../Generated/abstract/AbstractWellLicenseCondition.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource AbstractWellLicenseCondition.1.0.0.json](../../SchemaRegistrationResources/shared-schemas/osdu/abstract/AbstractWellLicenseCondition.1.0.0.json)

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams AbstractWellLicenseCondition


## Outgoing Relationships for AbstractWellLicenseCondition

![AbstractWellLicenseCondition](../_diagrams/abstract/AbstractWellLicenseCondition.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## AbstractWellLicenseCondition Referenced by other Entities

![AbstractWellLicenseCondition](../_diagrams/abstract/AbstractWellLicenseCondition.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractWellLicenseCondition Properties

## Table of AbstractWellLicenseCondition Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|IsActive| |boolean|optional|Is Active|A flag indicating whether this condition is currently either active / valid (true) or inactive / invalid (false).|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ContactBusinessAssociateID<br> &rarr; [BusinessAssociate](../master-data/BusinessAssociate.1.0.0.md)| |string|optional|Contact Business Associate Id|The contact person or organization that provides support for this condition.  Normally this would be someone at the agency who imposed the condition.|<code>^[\w\-\.]+:master-data\-\-BusinessAssociate:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [BusinessAssociate](../master-data/BusinessAssociate.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|DueCondition| |string|optional|Due Condition|The state that must be achieved for the condition to become effective. For example, a report may be due 60 days after operations commence (or cease).|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|DueDate| |string|optional|Due Date|The date that this condition must be fulfilled.|(No pattern)|date|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|DueFrequency| |string|optional|Due Frequency|The frequency with which this condition must be met, such as an annual review. Where conditions are cycling in this way, please use the project (for work flow) or obligations ( for payments) module to track completions.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|DueTerm| |number|optional|Due Term|The period within which this condition must be satisfied, usually following completion of operations.|(No pattern)|(No format)|UOM:time|(No indexing hint)|(Not derived)|(No natural key)|60 d|
|EffectiveDate| |string|optional|Effective Date|The date on which this row of data first came into effect from a business perspective.|(No pattern)|date|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|IsExempt| |string|optional|Is Exempt|A Y/N flag indicating that the holder of the license is exempt from this condition.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ExpiryDate| |string|optional|Expiry Date|The date on which this condition is no longer in effect for the well license.|(No pattern)|date|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|FulfilledBy<br> &rarr; [BusinessAssociate](../master-data/BusinessAssociate.1.0.0.md)| |string|optional|Fulfilled By|The business associate who fulfilled this condition.|<code>^[\w\-\.]+:master-data\-\-BusinessAssociate:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [BusinessAssociate](../master-data/BusinessAssociate.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|FulfilledDate| |string|optional|Fulfilled Date|Fulfilled data is the date that this condition was entirely completed or fulfilled.   This date is assigned from the perspective of the business associate who fulfilled the condition.  Some conditions are ongoing, or repeat over time and are tracked as an obligation.|(No pattern)|date|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|IsFulfilled| |boolean|optional|Is Fulfilled|A flag indicating that this condition has been fulfilled. This is applicable when a condition is met once.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|StratigraphicColumnID<br> &rarr; [StratigraphicColumn](../work-product-component/StratigraphicColumn.1.2.0.md)| |string|optional|Stratigraphic Column Id|A stratigraphic column aggregating StratigraphicColumnInterpretations and eventually StratigraphicUnitInterpretations.|<code>^[\w\-\.]+:work-product-component\-\-StratigraphicColumn:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [StratigraphicColumn](../work-product-component/StratigraphicColumn.1.2.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|StratigraphicUnitInterpretationID<br> &rarr; [StratigraphicUnitInterpretation](../work-product-component/StratigraphicUnitInterpretation.1.3.0.md)| |string|optional|Stratigraphic Unit Interpretation Id|The name of a stratigraphic unit that is named in a license condition.  This could be a formation in which aquifers must be protected, formations into which water or other waste disposal is authorized etc.|<code>^[\w\-\.]+:work-product-component\-\-StratigraphicUnitInterpretation:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [StratigraphicUnitInterpretation](../work-product-component/StratigraphicUnitInterpretation.1.3.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|StratigraphicRoleTypeID<br> &rarr; [StratigraphicRoleType](../reference-data/StratigraphicRoleType.1.0.0.md)| |string|optional|Stratigraphic Role Type Id|The type of stratigraphy, such as chronostratigraphic, lithostratigraphic, biostratigraphic or sequence stratigraphic.|<code>^[\w\-\.]+:reference-data\-\-StratigraphicRoleType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [StratigraphicRoleType](../reference-data/StratigraphicRoleType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|StratigraphicColumnRankUnitTypeID<br> &rarr; [StratigraphicColumnRankUnitType](../reference-data/StratigraphicColumnRankUnitType.1.1.0.md)| |string|optional|Stratigraphic Column Rank Unit Type Id|The optional column rank or level of StratigraphicRoleType (see StratigraphicRoleTypeID) that is identified.|<code>^[\w\-\.]+:reference-data\-\-StratigraphicColumnRankUnitType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [StratigraphicColumnRankUnitType](../reference-data/StratigraphicColumnRankUnitType.1.1.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ConditionDescription| |string|optional|Condition Description|Narrative descriptive remarks that accompany the license condition. Could include the definition at which the values apply (such as 101.325 kilopascals and 15 degrees Celsius).|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ConditionNames[]| |string|optional|Condition Names|Names or code values assigned to a well license condition. Can include any type of condition with the exception of values related to stratigraphic units (explicit), Products (explicit) or values (use numeric values).|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ConditionTypeID<br> &rarr; [WellLicenseConditionType](../reference-data/WellLicenseConditionType.1.0.0.md)| |string|optional|Condition Type Id|The type of condition applied to the well license, such as flaring rate, venting rate, production rate, H2S content limit, emissions etc.|<code>^[\w\-\.]+:reference-data\-\-WellLicenseConditionType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [WellLicenseConditionType](../reference-data/WellLicenseConditionType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ConditionValue| |number|optional|Condition Value|The value applied to this condition. For example, an NOX emission limitation may be set at 0.02 kg / hr and the production rate for oil set at 10 m3/day.|(No pattern)|(No format)|UOM|(No indexing hint)|(Not derived)|(No natural key)|10 m3/d|
|SubstanceID<br> &rarr; [WellLicenseSubstance](../reference-data/WellLicenseSubstance.1.0.0.md)| |string|optional|Substance Id|When a product or other substance is named as an element in a well license condition, use this reference list to select the product or products.  Production, disposal, analysis, additives and other substances are valid as necessary to describe the condition.|<code>^[\w\-\.]+:reference-data\-\-WellLicenseSubstance:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [WellLicenseSubstance](../reference-data/WellLicenseSubstance.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ElementIdentifier| |string|optional|Element Identifier|Unique identifier of this element in the parent's list of license conditions.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|SubstanceLossTypeID<br> &rarr; [WellLicenseSubstanceLossType](../reference-data/WellLicenseSubstanceLossType.1.0.0.md)| |string|optional|Substance Loss Type Id|The type of loss experienced.  This may include fuel spills from a vehicle, gas emissions from a wellhead or feeder line, or any other substance.  This is an important part of carbon footprint analysis.|<code>^[\w\-\.]+:reference-data\-\-WellLicenseSubstanceLossType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [WellLicenseSubstanceLossType](../reference-data/WellLicenseSubstanceLossType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|SubstanceLossID<br> &rarr; [WellLicenseSubstanceLoss](../reference-data/WellLicenseSubstanceLoss.1.0.0.md)| |string|optional|Substance Loss Id|The identity of any substance that escapes or spills, particularly when unintended. Intended substances and volumes are recorded as production values.|<code>^[\w\-\.]+:reference-data\-\-WellLicenseSubstanceLoss:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [WellLicenseSubstanceLoss](../reference-data/WellLicenseSubstanceLoss.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractWellLicenseCondition.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Included by | [WellLicense.1.0.0](../master-data/WellLicense.1.0.0.md) | LicenseConditions[] | many (as array) |  |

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
_**Copyright 2023, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._