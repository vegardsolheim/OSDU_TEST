<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# AbstractContactUserProfile [Status: Accepted]
A schema fragment, which can hold explicit contact information (contact by value) and a relationship to a UserProfile (contact by reference). Both ways of capturing contact information can be used simultaneously : the 'by value' may capture the state of the contact at the time of recording, while the 'by reference' relationship to UserProfile captures the current state of the contact.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractContactUserProfile:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M21, tag v0.24.1
* Link to &rarr; Proposal workbook [AbstractContactUserProfile.1.0.0.xlsx](https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/-/tree/master/Proposals/abstract/AbstractContactUserProfile.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema AbstractContactUserProfile.1.0.0.json](../../Authoring/abstract/AbstractContactUserProfile.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractContactUserProfile.1.0.0.json](../../Generated/abstract/AbstractContactUserProfile.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource AbstractContactUserProfile.1.0.0.json](../../SchemaRegistrationResources/shared-schemas/osdu/abstract/AbstractContactUserProfile.1.0.0.json)

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams AbstractContactUserProfile


## Outgoing Relationships for AbstractContactUserProfile

![AbstractContactUserProfile](../_diagrams/abstract/AbstractContactUserProfile.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## AbstractContactUserProfile Referenced by other Entities

![AbstractContactUserProfile](../_diagrams/abstract/AbstractContactUserProfile.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractContactUserProfile Properties

## 1. Table of AbstractContactUserProfile Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|EmailAddress|[AbstractContact.1.1.0](AbstractContact.1.1.0.md)|string|optional|Email Address|Contact email address. Property may be left empty where it is inappropriate to provide personally identifiable information.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|support@company.com|
|PhoneNumber|[AbstractContact.1.1.0](AbstractContact.1.1.0.md)|string|optional|Phone Number|Contact phone number. Property may be left empty where it is inappropriate to provide personally identifiable information.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|1-555-281-5555|
|RoleTypeID<br> &rarr; [ContactRoleType](../reference-data/ContactRoleType.1.0.0.md)|[AbstractContact.1.1.0](AbstractContact.1.1.0.md)|string|optional|Role Type ID|The identifier of a reference value for the role of the contact within the associated organisation, such as Account owner, Sales Representative, Technical Support, Project Manager, Party Chief, Client Representative, Senior Observer.|<code>^[\w\-\.]+:reference-data\-\-ContactRoleType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [ContactRoleType](../reference-data/ContactRoleType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|DataGovernanceRoleTypeID<br> &rarr; [DataGovernanceRoleType](../reference-data/DataGovernanceRoleType.1.0.0.md)|[AbstractContact.1.1.0](AbstractContact.1.1.0.md)|string|optional|DataGovernanceRoleTypeID|The data governance role assigned to this contact if and only if the context has a data governance role (in context of TechnicalAssurance). The value is kept absent in all other cases.|<code>^[\w\-\.]+:reference-data\-\-DataGovernanceRoleType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [DataGovernanceRoleType](../reference-data/DataGovernanceRoleType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|WorkflowPersonaTypeID<br> &rarr; [WorkflowPersonaType](../reference-data/WorkflowPersonaType.1.0.1.md)|[AbstractContact.1.1.0](AbstractContact.1.1.0.md)|string|optional|WorkflowPersonaTypeID|The persona in context of workflows associated with this contact, as used in TechnicalAssurance.|<code>^[\w\-\.]+:reference-data\-\-WorkflowPersonaType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [WorkflowPersonaType](../reference-data/WorkflowPersonaType.1.0.1.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|Comment|[AbstractContact.1.1.0](AbstractContact.1.1.0.md)|string|optional|Comment|Additional information about the contact|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|OrganisationID<br> &rarr; [Organisation](../master-data/Organisation.1.2.0.md)|[AbstractContact.1.1.0](AbstractContact.1.1.0.md)|string|optional|Organisation ID|Reference to the company the contact is associated with.|<code>^[\w\-\.]+:master-data\-\-Organisation:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [Organisation](../master-data/Organisation.1.2.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|Name|[AbstractContact.1.1.0](AbstractContact.1.1.0.md)|string|optional|Name|Name of the individual contact. Property may be left empty where it is inappropriate to provide personally identifiable information.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 2. Table of AbstractContactUserProfile Data Properties, Section AbstractContactUserProfile

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|UserProfileID<br> &rarr; [UserProfile](../master-data/UserProfile.1.0.0.md)| |string|optional|User Profile ID|The contact information by reference to a UserProfile record.|<code>^[\w\-\.]+:master-data\-\-UserProfile:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [UserProfile](../master-data/UserProfile.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:master-data--UserProfile:JohnSmith:|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractContactUserProfile.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Included by | [BusinessAssociate.1.0.0](../master-data/BusinessAssociate.1.0.0.md) | Addresses[].PrimaryContact | one |  |
| Included by | [BusinessAssociate.1.0.0](../master-data/BusinessAssociate.1.0.0.md) | Contacts[] | many (as array) |  |
| Included by | [BusinessAssociate.1.0.0](../master-data/BusinessAssociate.1.0.0.md) | Person | one |  |
| Included by | [BusinessDecision.1.0.0](../master-data/BusinessDecision.1.0.0.md) | Contributors[] | many (as array) |  |
| Included by | [BusinessDecision.1.0.0](../master-data/BusinessDecision.1.0.0.md) | DecisionOwners[] | many (as array) |  |
| Included by | [BusinessDecision.1.0.0](../master-data/BusinessDecision.1.0.0.md) | DecisionMakers[] | many (as array) |  |
| Included by | [WellOperationsReport.2.0.0](../work-product-component/WellOperationsReport.2.0.0.md) | JobContact[] | many (as array) |  |
| Included by | [WellOperationsReport.2.1.0](../work-product-component/WellOperationsReport.2.1.0.md) | JobContact[] | many (as array) |  |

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