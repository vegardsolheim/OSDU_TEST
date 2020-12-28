<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# ConnectedSourceRegistryEntry [Status: Accepted]
System-level object containing business and technical metadata for an external OSDU-compliant data source, used for registration of that source within the OSDU external data framework.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:master-data.ConnectedSourceRegistryEntry:1.0.0`
* Link to &rarr; [Authoring Schema ConnectedSourceRegistryEntry.1.0.0](../../Authoring/master-data/ConnectedSourceRegistryEntry.1.0.0.json)
* Link to &rarr; [Generated Schema ConnectedSourceRegistryEntry.1.0.0](../../Generated/master-data/ConnectedSourceRegistryEntry.1.0.0.json)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
## Table of ConnectedSourceRegistryEntry System Properties (Version 1.0.0)
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Skipped for Indexing|Derived|Natural key|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----
id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:master-data\/ConnectedSourceRegistryEntry:.+$</code>|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|namespace:master-data/ConnectedSourceRegistryEntry:72595be1-a75d-5f8f-9bde-61aa73459ecf
kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|osdu:wks:master-data.ConnectedSourceRegistryEntry:1.0.0
version| |integer|optional|Version Number|The version number of this OSDU resource; set by the framework.|(No pattern)|int64|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|1562066009929332
_acl_|_[AbstractAccessControlList.1.0.0](../abstract/AbstractAccessControlList.1.0.0.md)_|_object_|_required_|_Access Control List_|_The access control tags associated with this entity. This structure is included by the SystemProperties "acl", which is part of all OSDU records. Not extensible._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(Not skipped for indexing)_|_(Not derived)_|_(No natural key)_|_(No example)_
acl.owners[]|[AbstractAccessControlList.1.0.0](../abstract/AbstractAccessControlList.1.0.0.md)|string|required|List of Owners|The list of owners of this data record formatted as an email (core.common.model.storage.validation.ValidationDoc.EMAIL_REGEX).|<code>^[a-zA-Z0-9_+&amp;*-]+(?:\.[a-zA-Z0-9_+&amp;*-]+)*@(?:[a-zA-Z0-9-]+\.)+[a-zA-Z]{2,7}$</code>|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
acl.viewers[]|[AbstractAccessControlList.1.0.0](../abstract/AbstractAccessControlList.1.0.0.md)|string|required|List of Viewers|The list of viewers to which this data record is accessible/visible/discoverable formatted as an email (core.common.model.storage.validation.ValidationDoc.EMAIL_REGEX).|<code>^[a-zA-Z0-9_+&amp;*-]+(?:\.[a-zA-Z0-9_+&amp;*-]+)*@(?:[a-zA-Z0-9-]+\.)+[a-zA-Z]{2,7}$</code>|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
_legal_|_[AbstractLegalTags.1.0.0](../abstract/AbstractLegalTags.1.0.0.md)_|_object_|_required_|_Legal Meta Data_|_Legal meta data like legal tags, relevant other countries, legal status. This structure is included by the SystemProperties "legal", which is part of all OSDU records. Not extensible._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(Not skipped for indexing)_|_(Not derived)_|_(No natural key)_|_(No example)_
legal.legaltags[]|[AbstractLegalTags.1.0.0](../abstract/AbstractLegalTags.1.0.0.md)|string|required|Legal Tags|The list of legal tags, which resolve to legal properties (like country of origin, export classification code, etc.) and rules with the help of the Compliance Service.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
legal.otherRelevantDataCountries[]|[AbstractLegalTags.1.0.0](../abstract/AbstractLegalTags.1.0.0.md)|string|required|Other Relevant Data Countries|The list of other relevant data countries as an array of two-letter country codes, see https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2.|<code>^[A-Z]{2}$</code>|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
legal.status|[AbstractLegalTags.1.0.0](../abstract/AbstractLegalTags.1.0.0.md)|string|optional|Legal Status|The legal status. Set by the system after evaluation against the compliance rules associated with the "legaltags" using the Compliance Service.|<code>^(compliant&#124;uncompliant)$</code>|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
resourceHomeRegionID &rarr; [OSDURegion](../reference-data/OSDURegion.1.0.0.md)| |string|optional|Resource Home Region ID|The name of the home [cloud environment] region for this OSDU resource object.|<code>^[\w\-\.]+:reference-data\/OSDURegion:.+:[0-9]*$</code> &rarr; [OSDURegion](../reference-data/OSDURegion.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
resourceHostRegionIDs[] &rarr; [OSDURegion](../reference-data/OSDURegion.1.0.0.md)| |string|optional|Resource Host Region ID|The name of the host [cloud environment] region(s) for this OSDU resource object.|<code>^[\w\-\.]+:reference-data\/OSDURegion:.+:[0-9]*$</code> &rarr; [OSDURegion](../reference-data/OSDURegion.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
createTime| |string|optional|Resource Object Creation DateTime|Timestamp of the time at which initial version of this OSDU resource object was created. Set by the System. The value is a combined date-time string in ISO-8601 given in UTC.|(No pattern)|date-time|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|2020-12-16T11:46:20.163Z
createUser| |string|optional|Resource Object Creation User Reference|The user reference, which created the first version of this resource object. Set by the System.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|some-user@some-company-cloud.com
modifyTime| |string|optional|Resource Object Version Creation DateTime|Timestamp of the time at which this version of the OSDU resource object was created. Set by the System. The value is a combined date-time string in ISO-8601 given in UTC.|(No pattern)|date-time|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|2020-12-16T11:52:24.477Z
modifyUser| |string|optional|Resource Object Version Creation User Reference|The user reference, which created this version of this resource object. Set by the System.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|some-user@some-company-cloud.com
resourceCurationStatus &rarr; [ResourceCurationStatus](../reference-data/ResourceCurationStatus.1.0.0.md)| |string|optional|Resource Curation Status|Describes the current Curation status.|<code>^[\w\-\.]+:reference-data\/ResourceCurationStatus:.+:[0-9]*$</code> &rarr; [ResourceCurationStatus](../reference-data/ResourceCurationStatus.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
resourceLifecycleStatus &rarr; [ResourceLifecycleStatus](../reference-data/ResourceLifecycleStatus.1.0.0.md)| |string|optional|Resource Lifecycle Status|Describes the current Resource Lifecycle status.|<code>^[\w\-\.]+:reference-data\/ResourceLifecycleStatus:.+:[0-9]*$</code> &rarr; [ResourceLifecycleStatus](../reference-data/ResourceLifecycleStatus.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
resourceSecurityClassification &rarr; [ResourceSecurityClassification](../reference-data/ResourceSecurityClassification.1.0.0.md)| |string|optional|Resource Security Classification|Classifies the security level of the resource.|<code>^[\w\-\.]+:reference-data\/ResourceSecurityClassification:.+:[0-9]*$</code> &rarr; [ResourceSecurityClassification](../reference-data/ResourceSecurityClassification.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
_ancestry_|_[AbstractLegalParentList.1.0.0](../abstract/AbstractLegalParentList.1.0.0.md)_|_object_|_optional_|_Parent List_|_A list of entity IDs in the data ecosystem, which act as legal parents to the current entity. This structure is included by the SystemProperties "ancestry", which is part of all OSDU records. Not extensible._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(Not skipped for indexing)_|_(Not derived)_|_(No natural key)_|_(No example)_
ancestry.parents[]|[AbstractLegalParentList.1.0.0](../abstract/AbstractLegalParentList.1.0.0.md)|string|optional|Parents|An array of none, one or many entity references in the data ecosystem, which identify the source of data in the legal sense. Example: the 'parents' will be queried when e.g. the subscription of source data services is terminated; access to the derivatives is also terminated.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|[]
_meta[]_|_[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_Frame of Reference Meta Data Item_|_A meta data item, which allows the association of named properties or property values to a Unit/Measurement/CRS/Azimuth/Time context._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(Not skipped for indexing)_|_(Not derived)_|_(No natural key)_|_(No example)_
source| |string|optional|Data Source|The entity that produced the record, or from which it is received; could be an organization, agency, system, internal team, or individual. For informational purposes only, the list of sources is not governed.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
existenceKind &rarr; [ExistenceKind](../reference-data/ExistenceKind.1.0.0.md)| |string|optional|Existence Kind|Where does this data resource sit in the cradle-to-grave span of its existence?|<code>^[\w\-\.]+:reference-data\/ExistenceKind:.+:[0-9]*$</code> &rarr; [ExistenceKind](../reference-data/ExistenceKind.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## Table of ConnectedSourceRegistryEntry Data Properties (Version 1.0.0)

Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Skipped for Indexing|Derived|Natural key|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----
data.Name| |string|required|Name|Descriptive label given to the data source. This could be the name of an organisation and/or the name of a specific database or system.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|TGS
data.Description| |string|optional|Description|Additional information/description about the data source|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|Connectivity information for TGS supplier endpoints serving well logs.
data.FullOSDUImplementationIndicator| |boolean|optional|OSDU Implementation Type|Flag that determines whether the external source has a full OSDU implementation (true) or a wrapper facade over proprietary APIs (false)|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|Yes
_data.Contacts[]_|_[AbstractContact.1.0.0](../abstract/AbstractContact.1.0.0.md)_|_object_|_optional_|_Abstract Contact_|_An object with properties that describe a specific person or other point-of-contact (like an email distribution list) that is relevant in this context (like a given data set or business project). The contact specified may be either internal or external to the organisation (something denoted via the Organisation object that is referenced). Note that some properties contain personally identifiable information, so it might not be appropriate to populate all properties in all scenarios._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(Not skipped for indexing)_|_(Not derived)_|_(No natural key)_|_(No example)_
data.Contacts[].EmailAddress|[AbstractContact.1.0.0](../abstract/AbstractContact.1.0.0.md)|string|optional|Email Address|Contact email address. Property may be left empty where it is inappropriate to provide personally identifiable information.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|support@company.com
data.Contacts[].PhoneNumber|[AbstractContact.1.0.0](../abstract/AbstractContact.1.0.0.md)|string|optional|Phone Number|Contact phone number. Property may be left empty where it is inappropriate to provide personally identifiable information.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|1-555-281-5555
data.Contacts[].RoleTypeID &rarr; [ContactRoleType](../reference-data/ContactRoleType.1.0.0.md)|[AbstractContact.1.0.0](../abstract/AbstractContact.1.0.0.md)|string|optional|Role Type ID|The identifier of a reference value for the role of the contact within the associated organisation, such as Account owner, Sales Representative, Technical Support, Project Manager, Party Chief, Client Representative, Senior Observer.|<code>^[\w\-\.]+:reference-data\/ContactRoleType:.+:[0-9]*$</code> &rarr; [ContactRoleType](../reference-data/ContactRoleType.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
data.Contacts[].Comment|[AbstractContact.1.0.0](../abstract/AbstractContact.1.0.0.md)|string|optional|Comment|Additional information about the contact|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
data.Contacts[].OrganisationID &rarr; [Organisation](Organisation.1.0.0.md)|[AbstractContact.1.0.0](../abstract/AbstractContact.1.0.0.md)|string|optional|Organisation ID|Reference to the company the contact is associated with.|<code>^[\w\-\.]+:master-data\/Organisation:.+:[0-9]*$</code> &rarr; [Organisation](Organisation.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
data.Contacts[].Name|[AbstractContact.1.0.0](../abstract/AbstractContact.1.0.0.md)|string|optional|Name|Name of the individual contact. Property may be left empty where it is inappropriate to provide personally identifiable information.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
data.AgreementIDs[] &rarr; [Agreement](Agreement.1.0.0.md)| |string|optional|Agreement IDs|References to applicable agreements governing the use of the data source|<code>^[\w\-\.]+:master-data\/Agreement:.+:[0-9]*$</code> &rarr; [Agreement](Agreement.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
_data.ServiceAccounts[]_|_ _|_object_|_required_|_Service Account_|_Service account credential used to authorize against OSDU-compliant APIs of a connected data source._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(Not skipped for indexing)_|_(Not derived)_|_(No natural key)_|_(No example)_
data.ServiceAccounts[].ServiceAccountName| |string|optional|Service Account Name|Unique name given to service account|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|TGS account
data.ServiceAccounts[].AuthorizationTypeID &rarr; [AuthorizationType](../reference-data/AuthorizationType.1.0.0.md)| |string|optional|Authorization Type ID|The type of authorization this service principal needs to use to access external OSDU APIs.|<code>^[\w\-\.]+:reference-data\/AuthorizationType:.+:[0-9]*$</code> &rarr; [AuthorizationType](../reference-data/AuthorizationType.1.0.0.md)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|client_credentials
data.ServiceAccounts[].AccountName| |string|optional|Account User Name|An user name for logging into the account|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|svc_dataprovider
data.ServiceAccounts[].SecretManagerKey| |string|optional|Account password secret name|Name of the secret in the secret manager that contains the password|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|svc_dataprovider_key
data.ServiceAccounts[].TokenURL| |string|optional|Token URL|The URL where the token will be authenticated.|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|https://login.microsoftonline.com/.../oauth2/v2.0/authorize
data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(Not skipped for indexing)|(Not derived)|(No natural key)|(No example)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# ConnectedSourceRegistryEntry.1.0.0 Usage

Usage Kind|Target Entity|Target Property|Cardinality
-----|-----|-----|-----
referred to by | [ConnectedSourceDataJob.1.0.0](ConnectedSourceDataJob.1.0.0.md) | ConnectedSourceRegistryEntryID | one
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
 
# E-R Diagram ConnectedSourceRegistryEntry
 
![ConnectedSourceRegistryEntry.1.0.0](../_diagrams/master-data/ConnectedSourceRegistryEntry.1.0.0.png)
 
 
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
 
Arrays are indicated in "Cumulative Name" by `[]`.
 
In some places the schema uses the `oneOf` JSON schema keyword. The array members represent schema options or alternatives. Only one option is realized in a specific record. For the documentation the alternatives are listed in the "Parent Type" column with the `oneOf[n]` label; "n" represents the running number of the option in the `oneOf` array.
 
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
# Copyright Notice
_**Copyright 2020, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._