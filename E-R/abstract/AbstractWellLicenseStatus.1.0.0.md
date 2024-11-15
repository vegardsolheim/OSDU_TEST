<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# WellLicenseArea [Status: Accepted]
A specific well license status value belonging to a well license status class facet, which is assigned by a business
associate and valid for a time interval. It identifies the facility the license status is valid for.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractWellLicenseStatus:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M22, tag v0.25.1
* Link to &rarr; Proposal workbook [AbstractWellLicenseStatus.1.0.0.xlsx](https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/-/tree/master/Proposals/abstract/AbstractWellLicenseStatus.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema AbstractWellLicenseStatus.1.0.0.json](../../Authoring/abstract/AbstractWellLicenseStatus.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractWellLicenseStatus.1.0.0.json](../../Generated/abstract/AbstractWellLicenseStatus.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource AbstractWellLicenseStatus.1.0.0.json](../../SchemaRegistrationResources/shared-schemas/osdu/abstract/AbstractWellLicenseStatus.1.0.0.json)

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams WellLicenseArea


## Outgoing Relationships for WellLicenseArea

![WellLicenseArea](../_diagrams/abstract/AbstractWellLicenseStatus.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## WellLicenseArea Referenced by other Entities

![WellLicenseArea](../_diagrams/abstract/AbstractWellLicenseStatus.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# WellLicenseArea Properties

## Table of WellLicenseArea Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|LicenseStatusTypeID<br> &rarr; [WellLicenseStatusType](../reference-data/WellLicenseStatusType.1.0.0.md)| |string|optional|License Status Type ID|The specific status that is applicable, which belongs to a status class.  They are selected from values organized in a faceted taxonomy, where the status class is the name of a facet. Each status class should represent an element in a faceted taxonomy that reflects one perspective of the state or condition of a data object.|<code>^[\w\-\.]+:reference-data\-\-WellLicenseStatusType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [WellLicenseStatusType](../reference-data/WellLicenseStatusType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|IsActive| |boolean|optional|Is Active|A flag that indicates whether a particular status is currently in effect.  Historical status information can be retained for legal, administrative or analysis purposes.  Future status information can be projected based on the terms of a license and may also be captured in this data object.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|StatusAssignedByID<br> &rarr; [BusinessAssociate](../master-data/BusinessAssociate.1.0.0.md)| |string|optional|Status Assigned By ID|Identify the business associate who assigned this status.  A status is most commonly assigned by the operator, field contractor, contact for service or the regulatory agency.|<code>^[\w\-\.]+:master-data\-\-BusinessAssociate:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [BusinessAssociate](../master-data/BusinessAssociate.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|StatusEffectiveDate| |string|optional|Status Effective Date|The date on which this status was first valid.  Note that a data object can have more than one status in effect at the same time, provided that there is no conflict or confusion created by doing so.|(No pattern)|date|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|StatusTerminationDate| |string|optional|Status Termination Date|The date on which this status is no longer valid.  A status can become invalid based on events or activities, because they have been superseded by a different status or even because status information is no longer relevant.|(No pattern)|date|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|WellID<br> &rarr; [Well](../master-data/Well.1.4.0.md)| |string|optional|Well ID|Identify the well for which this status is valid, particularly useful when a status is applicable for the entire well configuration . Note that these are not well statuses, but license statuses.|<code>^[\w\-\.]+:master-data\-\-Well:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [Well](../master-data/Well.1.4.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|WellboreID<br> &rarr; [Wellbore](../master-data/Wellbore.1.5.1.md)| |string|optional|Wellbore ID|Identify the wellbore for which this status is valid, particularly useful when a status is not applicable for the entire well configuration.  In the license, each wellbore may have a different status in terms of the license. Note that these are not well statuses, but license statuses.|<code>^[\w\-\.]+:master-data\-\-Wellbore:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [Wellbore](../master-data/Wellbore.1.5.1.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|StatusReason| |string|optional|Status Reason|The reason why this status has been assigned to a well license.  This is particularly important if a license has been cancelled, suspended or terminated by a regulatory authority.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ElementIdentifier| |string|optional|Element Identifier|Unique identifier of this element in the parent's list of license states.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractWellLicenseStatus.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Included by | [WellLicense.1.0.0](../master-data/WellLicense.1.0.0.md) | LicenseStates[] | many (as array) |  |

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