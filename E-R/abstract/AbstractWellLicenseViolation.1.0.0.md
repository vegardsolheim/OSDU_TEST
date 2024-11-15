<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# AbstractWellLicenseViolation [Status: Accepted]
Violations of license conditions may have serious consequences, including penalties or suspension or revocation of the license.  Any condition may be violated, and the regulator may provide notice to the address for service that the violation must be remedied. These processes are complex, but this simplified subset of attributes allows basic information to be captured.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractWellLicenseViolation:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M22, tag v0.25.1
* Link to &rarr; Proposal workbook [AbstractWellLicenseViolation.1.0.0.xlsx](https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/-/tree/master/Proposals/abstract/AbstractWellLicenseViolation.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema AbstractWellLicenseViolation.1.0.0.json](../../Authoring/abstract/AbstractWellLicenseViolation.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractWellLicenseViolation.1.0.0.json](../../Generated/abstract/AbstractWellLicenseViolation.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource AbstractWellLicenseViolation.1.0.0.json](../../SchemaRegistrationResources/shared-schemas/osdu/abstract/AbstractWellLicenseViolation.1.0.0.json)

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams AbstractWellLicenseViolation


## Outgoing Relationships for AbstractWellLicenseViolation

![AbstractWellLicenseViolation](../_diagrams/abstract/AbstractWellLicenseViolation.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## AbstractWellLicenseViolation Referenced by other Entities

![AbstractWellLicenseViolation](../_diagrams/abstract/AbstractWellLicenseViolation.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractWellLicenseViolation Properties

## Table of AbstractWellLicenseViolation Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|QuantityLost| |number|optional|Quantity Lost|The liquid or gaseous volume or other quantity that was lost or that escaped.|(No pattern)|(No format)|UOM:volume|(No indexing hint)|(Not derived)|(No natural key)|96 bbl|
|QuantityLostDuration| |number|optional|Quantity Lost Duration|The duration over which the volume loss was recorded, usually in hours or days.|(No pattern)|(No format)|UOM:time|(No indexing hint)|(Not derived)|(No natural key)|10 d|
|ViolatedCondition| |string|optional|Violated Condition|The condition(s) in a license that have been violated.  This may be a relationship to the specific conditions. The ViolatedCondition value refers to an array element in data.LicenseConditions[].|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|IsActive| |boolean|optional|Is Active|Indicates whether this violation is still in effect, or has not been fully resolved.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ViolationConsequenceTypeIDs[]<br> &rarr; [WellLicenseViolationConsequenceType](../reference-data/WellLicenseViolationConsequenceType.1.0.0.md)| |string|optional|Violation Consequence Type I Ds|The consequence of the violation as assigned by the regulatory or other authority.  Consequence may be financial, work to be done, reports to be submitted. In addition, the authority may suspend, terminate or otherwise revise a license by adding new conditions or obligations.  For each violation, there may be more than one consequences.|<code>^[\w\-\.]+:reference-data\-\-WellLicenseViolationConsequenceType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [WellLicenseViolationConsequenceType](../reference-data/WellLicenseViolationConsequenceType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ViolationDate| |string|optional|Violation Date|The date on which the violation was first on record, such as the date that the regulatory agency notified you about a problem, or the date when something such as a report was overdue. Violations may be triggered by operations or events (or failure to complete something) or may be reported by another party.|(No pattern)|date|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ViolationDescription| |string|optional|Violation Description|A supporting narrative that describes the violation.  While in some cases the nature of the violations, others require detailed explanations.  For example, environmental violations often require explanatory text).   In populating descriptions of the violation and the resolution, ensure that the contents are appropriate to the attribute.  Do not put resolution information in the violation description, for example.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ViolationEndDate| |string|optional|Violation End Date|The date on which a violation is determined to have been fully resolved.|(No pattern)|date|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ViolationResolutionDescription| |string|optional|Violation Resolution Description|A short narrative description of the specific resolution of the violation, such as procedures modified, fence repaired, water disposal corrected etc.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ViolationResolutionMethodTypeIDs[]<br> &rarr; [WellLicenseViolationResolutionMethodType](../reference-data/WellLicenseViolationResolutionMethodType.1.0.0.md)| |string|optional|Violation Resolution Method Type I Ds|The method by which a license violation has been resolved.  In some cases, more than one method must be used, so multiple entries may be required, with appropriate dates associated.  Methods may be financial (fines or other payments), operational (procedures altered),  rectification (things fixed or moved) or conciliatory (remedies to citizens or other stakeholders).|<code>^[\w\-\.]+:reference-data\-\-WellLicenseViolationResolutionMethodType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [WellLicenseViolationResolutionMethodType](../reference-data/WellLicenseViolationResolutionMethodType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ViolationResolvedDate| |string|optional|Violation Resolved Date|The date that this violation was resolved by submitting required information, paying fines, amending procedures etc. and necessary release notice provided (usually by the regulator).  This may or may not be the same as the ViolationEndDate.|(No pattern)|date|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ViolationStartDate| |string|optional|Violation Start Date|The date on which this violation was determined to be in effect.  This may not be the same date as the violation actually first began, ViolationDate.|(No pattern)|date|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ViolationTypeID<br> &rarr; [WellLicenseViolationType](../reference-data/WellLicenseViolationType.1.0.0.md)| |string|optional|Violation Type Id|The type of violation of a license that is being recorded. Can be as simple as failure to submit necessary reports or something more difficult such as improper procedures. Grouping these violations by class supports reporting, metrics and analysis.|<code>^[\w\-\.]+:reference-data\-\-WellLicenseViolationType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [WellLicenseViolationType](../reference-data/WellLicenseViolationType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|WellID<br> &rarr; [Well](../master-data/Well.1.4.0.md)| |string|optional|Well Id|Identify the well  that is in violation. The condition violated can be tracked via ViolatedCondition referring to an object in data.LicenseConditions[].|<code>^[\w\-\.]+:master-data\-\-Well:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [Well](../master-data/Well.1.4.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|WellboreID<br> &rarr; [Wellbore](../master-data/Wellbore.1.5.1.md)| |string|optional|Wellbore Id|Identify the wellbore  that is in violation. The condition violated can be tracked via ViolatedCondition referring to an object in data.LicenseConditions[].|<code>^[\w\-\.]+:master-data\-\-Wellbore:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [Wellbore](../master-data/Wellbore.1.5.1.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ElementIdentifier| |string|optional|Element Identifier|Unique identifier of this element in the parent's list of license violations.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractWellLicenseViolation.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Included by | [WellLicense.1.0.0](../master-data/WellLicense.1.0.0.md) | LicenseViolations[] | many (as array) |  |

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