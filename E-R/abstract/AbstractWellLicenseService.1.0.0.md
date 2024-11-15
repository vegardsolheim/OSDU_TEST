<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# WellLicenseArea [Status: Accepted]
Services for a well license may involve field work, office work, legal representation and more.  These services are specific to the license and its management.  Avoid using this subset for other services such as logging, coring, testing, drilling and so on.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractWellLicenseService:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M22, tag v0.25.1
* Link to &rarr; Proposal workbook [AbstractWellLicenseService.1.0.0.xlsx](https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/-/tree/master/Proposals/abstract/AbstractWellLicenseService.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema AbstractWellLicenseService.1.0.0.json](../../Authoring/abstract/AbstractWellLicenseService.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractWellLicenseService.1.0.0.json](../../Generated/abstract/AbstractWellLicenseService.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource AbstractWellLicenseService.1.0.0.json](../../SchemaRegistrationResources/shared-schemas/osdu/abstract/AbstractWellLicenseService.1.0.0.json)

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams WellLicenseArea


## Outgoing Relationships for WellLicenseArea

![WellLicenseArea](../_diagrams/abstract/AbstractWellLicenseService.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## WellLicenseArea Referenced by other Entities

![WellLicenseArea](../_diagrams/abstract/AbstractWellLicenseService.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# WellLicenseArea Properties

## Table of WellLicenseArea Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|ContactBusinessAssociateID<br> &rarr; [BusinessAssociate](../master-data/BusinessAssociate.1.0.0.md)| |string|optional|Contact Business Associate Id|The person or organization group who is the primary contact for this service.|<code>^[\w\-\.]+:master-data\-\-BusinessAssociate:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [BusinessAssociate](../master-data/BusinessAssociate.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|Description| |string|optional|Description|Narrative remarks about the service provided for the license.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|EndTime| |string|optional|End Time|The time of day on the end date when the service was completed.|(No pattern)|date-time|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|RepresentedBusinessAssociateID<br> &rarr; [BusinessAssociate](../master-data/BusinessAssociate.1.0.0.md)| |string|optional|Represented Business Associate Id|The business associate on whose behalf the service was provided.|<code>^[\w\-\.]+:master-data\-\-BusinessAssociate:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [BusinessAssociate](../master-data/BusinessAssociate.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ServiceAgentID<br> &rarr; [BusinessAssociate](../master-data/BusinessAssociate.1.0.0.md)| |string|optional|Service Agent Id|The agent through whom a service is brokered or otherwise obtained.  Commonly used where regulations require the use of local agents, or where confidentiality is a concern.|<code>^[\w\-\.]+:master-data\-\-BusinessAssociate:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [BusinessAssociate](../master-data/BusinessAssociate.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ServiceAgentApprovedDate| |string|optional|Service Agent Approved Date|Service agents work on behalf of a licensee, and must be approved by the regulator. The service agent has legal authority, and the relationship between a regulator, a licensee  is formal.  If the service agent changes, the regulator must be notified and approval for the change given. This is the date that the authority who granted the license gave consent to change the service agent.|(No pattern)|date|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ServiceAgentDischargeDate| |string|optional|Service Agent Discharge Date|The relationship between a licensee and service agent is formal.  When a service agent is discharged, regulatory notification, and sometimes approval, is required.|(No pattern)|date|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ServiceByBusinessAssociateID<br> &rarr; [BusinessAssociate](../master-data/BusinessAssociate.1.0.0.md)| |string|optional|Service By Business Associate Id|The business associate who provided the service, generally the supplier.|<code>^[\w\-\.]+:master-data\-\-BusinessAssociate:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [BusinessAssociate](../master-data/BusinessAssociate.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ServiceForBusinessAssociate| |string|optional|Service For Business Associate|The business associate for whom this service was provided, generally the client or customer.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ServiceQualityTypeID<br> &rarr; [WellLicenseServiceQualityType](../reference-data/WellLicenseServiceQualityType.1.0.0.md)| |string|optional|Service Quality Type Id|This attribute can be used to capture information about the quality of service.  Users of this attribute should be aware that this information may be considered private or privileged, and in some situations data may become public, resulting in violation of certain laws.|<code>^[\w\-\.]+:reference-data\-\-WellLicenseServiceQualityType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [WellLicenseServiceQualityType](../reference-data/WellLicenseServiceQualityType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ServiceSequenceNumber| |number|optional|Service Sequence Number|In some cases, it is necessary to order services in the sequence provided, particularly when there are relationships between the services. Use this number to organize services in the order that they were done in.  Note that some services are not necessarily associated with a date sufficiently accurate to allow this sequencing to be reliably derived.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ServiceTypeID<br> &rarr; [WellLicenseServiceType](../reference-data/WellLicenseServiceType.1.0.0.md)| |string|optional|Service Type Id|The service provided for the license.  Examples of services may be field related, such as surveys, or back office services such as address for service, accounting, or legal representative.|<code>^[\w\-\.]+:reference-data\-\-WellLicenseServiceType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [WellLicenseServiceType](../reference-data/WellLicenseServiceType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|StartTime| |string|optional|Start Time|The time of start day when the service started.|(No pattern)|date-time|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ElementIdentifier| |string|optional|Element Identifier|Unique identifier of this element in the parent's list of license services.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractWellLicenseService.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Included by | [WellLicense.1.0.0](../master-data/WellLicense.1.0.0.md) | LicenseServices[] | many (as array) |  |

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