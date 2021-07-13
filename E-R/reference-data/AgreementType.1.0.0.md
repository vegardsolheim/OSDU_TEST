<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# AgreementType 
A kind of document, record or other publication containing the terms of an agreed understanding, undertaking, contract or mutual consent between two or more parties.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:reference-data--AgreementType:1.0.0`
* Governance Authorities: None
* Reference value type, governance model: LOCAL
* Link to &rarr; [Authoring Schema AgreementType.1.0.0.json](../../Authoring/reference-data/AgreementType.1.0.0.json)
* Link to &rarr; [Generated Schema AgreementType.1.0.0.json](../../Generated/reference-data/AgreementType.1.0.0.json)
* Link to &rarr; [Example Record AgreementType.1.0.0.json](../../Examples/reference-data/AgreementType.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
## Table of AgreementType System Properties (Version 1.0.0)
 
|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|id| |string|optional|Entity ID|Previously called ResourceID or SRN which identifies this OSDU resource object without version.|<code>^[\w\-\.]+:reference-data\-\-AgreementType:[\w\-\.\:\%]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--AgreementType:7f1c7ea1-4acc-5dc6-ac28-a4edc72651f6|
|kind| |string|required|Entity Kind|The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--AgreementType:1.0.0|
|version| |integer|optional|Version Number|The version number of this OSDU resource; set by the framework.|(No pattern)|int64|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|1562066009929332|
|_acl_|_[AbstractAccessControlList.1.0.0](../abstract/AbstractAccessControlList.1.0.0.md)_|_object_|_required_|_Access Control List_|_The access control tags associated with this entity. Fragment Description: The access control tags associated with this entity. This structure is included by the SystemProperties "acl", which is part of all OSDU records. Not extensible._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|acl.owners[]|[AbstractAccessControlList.1.0.0](../abstract/AbstractAccessControlList.1.0.0.md)|string|required|List of Owners|The list of owners of this data record formatted as an email (core.common.model.storage.validation.ValidationDoc.EMAIL_REGEX).|<code>^[a-zA-Z0-9_+&amp;*-]+(?:\.[a-zA-Z0-9_+&amp;*-]+)*@(?:[a-zA-Z0-9-]+\.)+[a-zA-Z]{2,7}$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|acl.viewers[]|[AbstractAccessControlList.1.0.0](../abstract/AbstractAccessControlList.1.0.0.md)|string|required|List of Viewers|The list of viewers to which this data record is accessible/visible/discoverable formatted as an email (core.common.model.storage.validation.ValidationDoc.EMAIL_REGEX).|<code>^[a-zA-Z0-9_+&amp;*-]+(?:\.[a-zA-Z0-9_+&amp;*-]+)*@(?:[a-zA-Z0-9-]+\.)+[a-zA-Z]{2,7}$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_legal_|_[AbstractLegalTags.1.0.0](../abstract/AbstractLegalTags.1.0.0.md)_|_object_|_required_|_Legal Meta Data_|_The entity's legal tags and compliance status. The actual contents associated with the legal tags is managed by the Compliance Service. Fragment Description: Legal meta data like legal tags, relevant other countries, legal status. This structure is included by the SystemProperties "legal", which is part of all OSDU records. Not extensible._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|legal.legaltags[]|[AbstractLegalTags.1.0.0](../abstract/AbstractLegalTags.1.0.0.md)|string|required|Legal Tags|The list of legal tags, which resolve to legal properties (like country of origin, export classification code, etc.) and rules with the help of the Compliance Service.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|legal.otherRelevantDataCountries[]|[AbstractLegalTags.1.0.0](../abstract/AbstractLegalTags.1.0.0.md)|string|required|Other Relevant Data Countries|The list of other relevant data countries as an array of two-letter country codes, see https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2.|<code>^[A-Z]{2}$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|legal.status|[AbstractLegalTags.1.0.0](../abstract/AbstractLegalTags.1.0.0.md)|string|optional|Legal Status|The legal status. Set by the system after evaluation against the compliance rules associated with the "legaltags" using the Compliance Service.|<code>^(compliant&#124;uncompliant)$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_tags_| |_object_|_optional_|_Tag Dictionary_|_A generic dictionary of string keys mapping to string value. Only strings are permitted as keys and values._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_{"NameOfKey": "String value"}_|
|tags| |object|optional|Tag Dictionary|A generic dictionary of string keys mapping to string value. Only strings are permitted as keys and values.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|{"NameOfKey": "String value"}|
|createTime| |string|optional|Resource Object Creation DateTime|Timestamp of the time at which initial version of this OSDU resource object was created. Set by the System. The value is a combined date-time string in ISO-8601 given in UTC.|(No pattern)|date-time|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|2020-12-16T11:46:20.163Z|
|createUser| |string|optional|Resource Object Creation User Reference|The user reference, which created the first version of this resource object. Set by the System.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|some-user@some-company-cloud.com|
|modifyTime| |string|optional|Resource Object Version Creation DateTime|Timestamp of the time at which this version of the OSDU resource object was created. Set by the System. The value is a combined date-time string in ISO-8601 given in UTC.|(No pattern)|date-time|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|2020-12-16T11:52:24.477Z|
|modifyUser| |string|optional|Resource Object Version Creation User Reference|The user reference, which created this version of this resource object. Set by the System.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|some-user@some-company-cloud.com|
|_ancestry_|_[AbstractLegalParentList.1.0.0](../abstract/AbstractLegalParentList.1.0.0.md)_|_object_|_optional_|_Parent List_|_The links to data, which constitute the inputs. Fragment Description: A list of entity IDs in the data ecosystem, which act as legal parents to the current entity. This structure is included by the SystemProperties "ancestry", which is part of all OSDU records. Not extensible._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|ancestry.parents[]|[AbstractLegalParentList.1.0.0](../abstract/AbstractLegalParentList.1.0.0.md)|string|optional|Parents|An array of none, one or many entity references in the data ecosystem, which identify the source of data in the legal sense. In contract to other relationships, the source record version is required. Example: the 'parents' will be queried when e.g. the subscription of source data services is terminated; access to the derivatives is also terminated.|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.\:\%]+:[0-9]+$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|[]|
|_meta[]_|_[AbstractMetaItem.1.0.0](../abstract/AbstractMetaItem.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_Frame of Reference Meta Data Item_|_The Frame of Reference meta data section linking the named properties to self-contained definitions. Fragment Description: A meta data item, which allows the association of named properties or property values to a Unit/Measurement/CRS/Azimuth/Time context._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## Table of AgreementType Data Properties, Section AbstractCommonResources

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractCommonResources.1.0.0](../abstract/AbstractCommonResources.1.0.0.md) (nested structure, follow link for details)_|_object_|_optional_|_OSDU Common Resources_|_Common resources to be injected at root 'data' level for every entity, which is persistable in Storage. The insertion is performed by the OsduSchemaComposer script._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## Table of AgreementType Data Properties, Section AbstractReferenceType

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_data_|_[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)_|_object_|_optional_|_AbstractReferenceType_|_Generic reference object containing the universal properties of reference data, especially the ones commonly thought of as Types_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.Name|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Name|The name of the entity instance.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|1|(No example)|
|_data.NameAlias[]_|_[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md) [AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)_|_object_|_optional_|_AbstractAliasNames_|_Alternative names, including historical, by which this entity instance is/has been known. Fragment Description: A list of alternative names for an object.  The preferred name is in a separate, scalar property.  It may or may not be repeated in the alias list, though a best practice is to include it if the list is present, but to omit the list if there are no other names.  Note that the abstract entity is an array so the $ref to it is a simple property reference._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_flattened_|_(Not derived)_|_(No natural key)_|_(No example)_|
|data.NameAlias[].AliasName|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md) [AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Alias Name|Alternative Name value of defined name type for an object.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.NameAlias[].AliasNameTypeID &rarr; [AliasNameType](AliasNameType.1.0.0.md)|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md) [AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Alias Name Type Id|A classification of alias names such as by role played or type of source, such as regulatory name, regulatory code, company code, international standard name, etc.|<code>^[\w\-\.]+:reference-data\-\-AliasNameType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [AliasNameType](AliasNameType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.NameAlias[].DefinitionOrganisationID|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md) [AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Definition Organisation Id|The StandardsOrganisation (reference-data) or Organisation (master-data) that provided the name (the source).|<code>^[\w\-\.]+:(reference-data\-\-StandardsOrganisation&#124;master-data\-\-Organisation):[\w\-\.\:\%]+:[0-9]*$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.NameAlias[].EffectiveDateTime|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md) [AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Effective Date Time|The date and time when an alias name becomes effective.|(No pattern)|date-time|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.NameAlias[].TerminationDateTime|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md) [AbstractAliasNames.1.0.0](../abstract/AbstractAliasNames.1.0.0.md)|string|optional|Termination Date Time|The data and time when an alias name is no longer in effect.|(No pattern)|date-time|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.ID|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|External Identifier|Native identifier from a Master Data Management System or other trusted source external to OSDU - stored here in order to allow for multi-system connection and synchronization. If used, the "Source" property should identify that source system.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.InactiveIndicator|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|boolean|optional|Inactive Indicator|By default reference values are considered as 'active'. An absent 'InactiveIndicator' property value means the reference value is in active use. When 'InactiveIndicator' is set true the reverence value is no longer in use and should no longer be offered as a choice.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Description|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Description|The text which describes a NAME TYPE in detail.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.Code|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Code|The abbreviation or mnemonic for a reference type if defined. Example: WELL and WLBR.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|0|(No example)|
|data.AttributionAuthority|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Attribution Authority|Name of the authority, or organisation, which governs the entity value and from which it is sourced.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.AttributionPublication|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Attribution Publication|Name, URL, or other identifier of the publication, or repository, of the attribution source organisation from which the entity value is sourced.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|data.AttributionRevision|[AbstractReferenceType.1.0.0](../abstract/AbstractReferenceType.1.0.0.md)|string|optional|Attribution Revision|The distinct instance of the attribution publication, by version number, sequence number, date of publication, etc., that was used for the entity value.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

## Table of AgreementType Data Properties, Section ExtensionProperties

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|data.ExtensionProperties| |object|optional|Extension Properties|(No description)|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# Reference Values for AgreementType.1.0.0


Status: Published


|Name|AliasName|AliasNameTypeID|Description|Code|AttributionAuthority|AttributionPublication|
|-----|-----|-----|-----|-----|-----|-----|
|Agency Trust|Agency &amp; Trust Agreement|-|Broker company holds beneficial interest in an agreement acquired for Beneficiary until transfer occurs to Beneficiary.|AgencyTrust|PPDM Members|-|
|Amending Working Interest Clarification|Amending Working Interest Clarification Agreement|-|Used to clarify working interests when the chain of title interests in an agreement (e.g. JOA) cannot be accurately determined.|AmendingWorkingInterestClarification|PPDM Members|-|
|Asset Sale and Purchase|Asset Sale and Purchase Agreement, APSA|-|An assignment of all or part of a person&#x27;s interest in a granting instrument relating to an oil or gas concession or part thereof. It is typically used with respect to projects that are in the development and production stage.|AssetSalePurchase|AIPN|https://www.aipn.org/model-contracts/|
|Assignment Novation Amending|Assignment and Novation and Amending Agreement|-|Assigns and novates the interest of the Assignor to the Assignee with all other partners (Third Parties) consenting to the disposition of Assignor&#x27;s interest to Assignee. Third Party(s) are signatories to this agreement.|AssignmentNovationAmending|PPDM Members|-|
|Assignment Novation|Assignment and Novation Agreement, A&amp;N|-|A party (assignor) assigns all or a portion of its interest, rights and obligations under an agreement to another party (assignee). The remaining parties (commonly referred to as &#x27;third parties&#x27;) agree to recognize the assignee in place of the assignor and are required to execute the A&amp;N Agreement.|AssignmentNovation|CAPLA|https://caplacanada.org/wp-content/uploads/2015/02/CAPLA-Glossary-of-Land-Terms-2016.pdf|
|Common Stream Operating|Common Stream Operating Agreement|-|An agreement to support the role of a Common Stream Operator in managing the Product Owner&#x27;s interest in the streams feeding into and through a production facility like a gas plant.|CommonStreamOperating|PJVA|https://pjva.ca/agreements/summaries/commonstream.php|
|Concession|Concession Agreement|-|A contract that gives a company the right to operate a specific business within a government&#x27;s jurisdiction or on another firm&#x27;s property, subject to particular terms.|Concession|Investopedia|https://www.investopedia.com/terms/c/concessionagreement.asp|
|Confidential Disclosure|Confidential Disclosure Agreement|CDA|A legal contract or part of a contract between at least two parties that outlines confidential material, knowledge, or information that the parties wish to share with one another for certain purposes, but wish to restrict access to.|ConfidentialDisclosure|Wikipedia|https://en.wikipedia.org/wiki/Non-disclosure_agreement|
|Confidentiality|Confidentiality Agreement|-|A contract through which the parties agree not to disclose information covered by the agreement.|Confidentiality|AIPN|https://www.aipn.org/model-contracts/|
|Construction, Ownership Operating|Construction, Ownership &amp; Operating Agreement|COO|An agreement that provides for the construction, ownership, and operation of a broad range of facilities.|ConstructionOwnershipOperating|PJVA|https://pjva.ca/agreements/summaries/coo.php|
|Consultant Business Development|Consultant Agreement for Business Development|-|An agreement covering advisory services for business development, often in a region where the operator is not familiar with the local legislation and business practices.|ConsultantBusinessDevelopment|AIPN|https://www.aipn.org/model-contracts/|
|Contract Well Operating|Contract Well Operating Agreement|-|A contract between a party who has a few producing wells in an area with an operator who is very active in the same area.|ContractWellOperating|PPDM Members|-|
|Cross-conveyed Pooling|Cross-conveyed Pooling Agreement|-|An agreement to combine land to complete a spacing unit for drilling and production whereby each party assigns an interest in its portion of the DSU to the other party.|CrossconveyedPooling|PPDM Members|-|
|Data Exchange|Data Exchange Agreement|-|An agreement for the exchanges of seismic and well data, including provisions for use and protection of cores/samples. [It may]...provide for partner and NOC rights, and transfer provisions for data following farm-in/outs.|DataExchange|AIPN|https://www.aipn.org/model-contracts/|
|Data Purchase|Data Purchase Agreement|-|A type of purchase and sale agreement for data (such as related to wells) in which the buyer is granted non-exclusive use of data delivered by the seller.|DataPurchase|PPDM Members|-|
|Data Room|Data Room Agreement|-|A company offering an asset for sale grants to potential buyers access to the relevant data subject to terms including confidentiality and time. The data may not be copied or removed from the premises of the offering company.|DataRoom|PPDM Members|-|
|Data Subscription|Data Subscription|-|A type of purchase and sale agreement for data (such as related to wells) in which the buyer is granted non-exclusive use of data delivered periodically by subscription.|DataSubscription|PPDM Members|-|
|Data Trade|Data Trade, Data Swap|-|A type of confidentiality agreement governing the mutual sharing of confidential data between parties.|DataTrade|PPDM Members|-|
|Data Transfer|Data Transfer Agreement, DTA|-|A type of confidentiality agreement governing the sharing of confidential data.|DataTransfer|PPDM Members|-|
|Data Use|Data Use Agreement, DUA|-|A type of confidentiality agreement governing the sharing of confidential data.|DataUse|PPDM Members|-|
|Emulsion Water Handling|Emulsion and Water Handling Agreement|-|An arrangement with a Provider to handle/dispose of emulsions and water from the production of oil/gas from well(s) for a fee.|EmulsionWaterHandling|PPDM Members|-|
|Exploration License|Exploration License, Exploratory tenure agreement|-|A type of tenure agreement whereby a government give private developers certain rights to petroleum and natural gas resources for a period of time and subject to conditions.|ExplorationLicense|PPDM Members|-|
|Exploration Permit|Exploration Permit, Exploratory tenure agreement|-|A type of  tenure agreement whereby a government give private developers certain rights to petroleum and natural gas resources for a period of time and subject to conditions.|ExplorationPermit|PPDM Members|-|
|Farmin|Farmin Agreement, FI|-|An arrangement whereby an Operator acquires an interest in a lease owned by another Operator.|Farmin|CAPLA|https://caplacanada.org/wp-content/uploads/2015/02/CAPLA-Glossary-of-Land-Terms-2016.pdf|
|Farmout|Farmout Agreement, FO|-|A contract where one party agrees to perform work, usually on the other party&#x27;s land holdings, in exchange for an interest in those land holdings.|Farmout|CAPLA|https://caplacanada.org/wp-content/uploads/2015/02/CAPLA-Glossary-of-Land-Terms-2016.pdf|
|Gas Handling|Gas Handling Agreement|-|The operator of facility agrees to accept Substances at the Facility Inlet, handle them and deliver Producer Outlet Substances to the Facility Outlet acording to conditions and fees.|GasHandling|PPDM Members|-|
|Gas Processing|Gas Processing Agreement|-|A contract for processing raw gas at a facility. The facility operator is paid for it services by the owners of the gas. |GasProcessing|PPDM Members|-|
|Gas Sales|Gas Sales Agreement, GSA|-|An exchange of natural gas at a delivery point for a sum of money. GSAs can also occur along multiple points in the value stream.|GasSales|PPDM Members|-|
|Gas Storage|Gas Storage Agreement|-|A gas storage agreement is an exchange of money for the right to store natural gas in a storage facility (typically a depleted salt dome reservoir or water aquifer) over a period of time. It includes payments to the gas storage operator for gas storage services.|GasStorage|PPDM Members|-|
|Gas Transportation|Gas Transportation Agreement, GTA|-|An exchange of pipeline capacity or pipeline transporting services for money. The transporter will typically charge a tariff.|GasTransportation|PPDM Members|-|
|Horizontal Well Pooling|Horizontal Well Pooling Agreement|-|An an arrangement for common working interests in a drill spacing unit for a single well with no conveyance. A Production Allocation Unit Agreement (PAUA) or Royalty Allocation Agreement (RAA) may be needed.|HorizontalWellPooling|PPDM Members|-|
|International Dispute Resolution|International Dispute Resolution Agreement|-|An enforceable agreement to arbitrate...and a multi-step dispute resolution process that would culminate with arbitration for a binding decision.|InternationalDisputeResolution|AIPN|https://www.aipn.org/model-contracts/|
|International Unitization and Unit Operating|International Unitization and Unit Operating Agreement, IUUOA|-|An agreement for unitizing two blocks under two separate contracts from the same host government. |InternationalUnitizationUnitOperating|AIPN|https://www.aipn.org/forms/store/ProductFormPublic/unitization-and-unit-operating-agreement-2006|
|Joint Operating|Joint Operating Agreement, JOA|-|A contract between two or more parties which identifies each party&#x27;s interest percentage, appoints an Operator and states how maintenance and future operations will be conducted on the jointly-held lands.|JointOperating|CAPLA|https://caplacanada.org/wp-content/uploads/2015/02/CAPLA-Glossary-of-Land-Terms-2016.pdf|
|Joint Venture Business|Joint Venture Business Agreement|-|A business arrangement among parties to maximize and enhance the value of jointly-owned assets.|JointVentureBusiness|PJVA|www.pjva.ca|
|LNG Master Sales|LNG Master Sales Agreement, LNG MSA|-|Used for spot sales of LNG and will accommodate transportation by the Buyer or by the Seller.|LNGMasterSales|AIPN|https://www.aipn.org/model-contracts/|
|Land Lease|Land Lease|-|A lease agreement concerned rights to access and use of surface lands.|LandLease|PPDM Members|-|
|Lease Sharing|Lease Sharing Agreement|-|Sharing use of an existing surface lease area to conduct drill, completion, abandonment operations|LeaseSharing|PPDM Members|-|
|Lifting|Lifting Agreement|-|A supplement to the JOA that sets out rights, obligations and procedures frequently used by companies in the international petroleum industry for discrete lifting of liquid petroleum produced under a granting instrument.|Lifting|AIPN|https://www.aipn.org/model-contracts/|
|Master Data License|Master Data License Agreement, MLA, Data License|-|A non-exclusive License to use the Data solely for the purposes of the Licensee&#x27;s own business operations and not for any other purpose and not for or on behalf of any third party.|DataLicence|CSEG|https://cseg.ca/resources/mla|
|Master Road Use, Canada|Master Road Use Agreement, MRUA|-|The consent given by one company to allow another company access to drive on its roads for the purpose of drilling a well, constructing a pipeline, etc. |MasterRoadUse-Canada|CAPLA|https://caplacanada.org/|
|Master Road Use|Master Road Use Agreement|-|Grants right to Grantee to use roads owned by the Grantor. |MasterRoadUse|PPDM Members|-|
|Master Service|Master Service Agreement, MSA, Framework Agreement|-|A contract... in which the parties agree to most of the terms that will govern future transactions or future agreements. A master agreement permits the parties to quickly enact future transactions or agreements, negotiating only the points specific to the new transactions. |MasterService|Wikipedia|https://en.wikipedia.org/wiki/Master_service_agreement|
|Memorandum of Understanding|Memorandum of Understanding, MOU|-|A type of agreement between two or more parties, indicating an intended common line of action.|MemorandumOfUnderstanding|PPDM Members|https://en.wikipedia.org/wiki/Memorandum_of_understanding|
|Mineral Lease|Mineral Lease|-|An instrument which sets out the terms by which one party leases the right to explore and produce certain minerals within a specific tract or tracts of land.|MineralLease|CAPLA|https://caplacanada.org/wp-content/uploads/2015/02/CAPLA-Glossary-of-Land-Terms-2016.pdf|
|Natural Lease|Natural Gas Lease|-|Tenure agreements with a governnment or private mineral right owners (Lessor) give private developers (Lessee) rights to natural gas resources. The agreement is for a period of time (term, usually renewable) and requires exploration or development, and payment of rents and royalties.|NaturalGasLease|PPDM Members|-|
|Non Cross-conveyed Pooling|Non Cross-conveyed Pooling Agreement|-|An agreement to combine land to complete a spacing unit for the drilling and production of petroleum without the ownership of those rights changing in any way. |NonCrossconveyedPoolingAgreement|CAPLA|https://caplacanada.org/wp-content/uploads/2015/02/CAPLA-Glossary-of-Land-Terms-2016.pdf|
|Non-Disclosure|Non-Disclosure Agreement, NDA|-|A legal contract or part of a contract between at least two parties that outlines confidential material, knowledge, or information that the parties wish to share with one another for certain purposes, but wish to restrict access to.|NonDisclosure|PPDM Members|https://en.wikipedia.org/wiki/Non-disclosure_agreement|
|Notice of Assignment|Notice of Assignment, NOA|-|A notice issued by two or more parties where a party assigns all or a portion of its interest, rights and obligations to another party (assignee). The third parties are required to accept such assignment and do not execute the agreement.|NoticeOfAssignment|CAPLA|https://caplacanada.org/wp-content/uploads/2015/02/CAPLA-Glossary-of-Land-Terms-2016.pdf|
|Option|Option Agreement|-|A legal contract between two parties whereby, in exchange for a fee, one of the parties has the right but not the obligation to buy or sell a specified item at a specified price, at a specified date. |Option|CAPLA|https://caplacanada.org/wp-content/uploads/2015/02/CAPLA-Glossary-of-Land-Terms-2016.pdf|
|Pad Site Sharing|Pad Site Sharing Agreement|-|An arrangement to share well pads where wells and facilities are not held in common interests, usually to mitigate the environmental footprint and to optimize operating efficiencies.|PadSiteSharing|PPDM Members|-|
|Petroleum Natural Gas Lease|Petroleum &amp; Natural Gas Lease|-|Tenure agreements with a governnment or private mineral right owners (Lessor) give private developers (Lessee) rights to natural gas resources. The agreement is for a period of time (term, usually renewable) and requires exploration or development, and payment of rents and royalties.|PetroleumNaturalGasLease|PPDM Members|-|
|Pooling|Pooling Agreement|-|Brings together two or more oil and gas leases covering separately-owned land. |Pooling|PPDM Members|-|
|Production Administration|Production Administration Agreement|-|An agreement to allow one company to do the Production Accounting for another company.|ProductionAdministration|PPDM Members|-|
|Production Sharing|Production Sharing Contract, PSC|-|An agreement between an operator and a government or government agency on how to allocate production.|ProductionSharing|PPDM Members|-|
|Proprietary Information|Proprietary Information Agreement, PIA|-|A legal contract or part of a contract between at least two parties that outlines confidential material, knowledge, or information that the parties wish to share with one another for certain purposes, but wish to restrict access to.|ProprietaryInformation|Wikipedia|https://en.wikipedia.org/wiki/Non-disclosure_agreement|
|Purchase and Sale|Purchase and Sale Agreement, PSA|-|The primary legal contract by which companies exchange oil and gas assets (including stock in an oil and gas business entity) for cash, debt, stock, or other assets.|PurchaseAndSale|Wikipedia|https://en.wikipedia.org/wiki/Purchase_and_sale_agreement|
|Royalty Allocation Lease Amending|Royalty Allocation Lease Amending Agreement|-|An agreement to divide the production from a particular well among the mineral leases in which it resides. |RoyaltyAllocationLeaseAmending|PPDM Members|-|
|Sales Purchase|Sales and Purchase Agreement, SPA|-|A legal contract between two parties that obligates a transaction between a buyer and a seller... The agreement finalizes the terms and conditions of the sale.|SalesPurchase|Investopedia|https://www.investopedia.com/terms/s/salesandpurchase.asp|
|Secondment|Secondment Agreement|-|An attachment to the JOA that sets out rights, obligations and procedures frequently used by companies in the international petroleum industry for non-operating parties to second persons with special expertise to the operator, and to charge the joint account for such secondment.|Secondment|AIPN|https://www.aipn.org/model-contracts/|
|Seismic Option|Seismic Option Agreement|-|Seismic option agreements result from a party obtaining the right to purchase oil and gas interests, conditioned upon the results of a new seismic survey and/or evaluation of existing seismic. Sometimes a cash consideration must be paid for the option.|SeismicOption|PPDM Members|-|
|Service|Service Agreement|-|An agreement covering the provision of services such as advice, information, analysis, maintenance or specialized capability.|Service|PPDM Members|-|
|Shared Right Way|Shared Right of Way Agreement|-|Provides shared access to a pipeline right of way to conduct operations|SharedRightWay|PPDM Members|-|
|Site Surface Lease|Site (Surface) Lease Agreement|-|Surface owner (Lessor) grants Lessee access to lands required (outlined in red on an attached survey plan) for the purpose of operations|SiteSurfaceLease|PPDM Members|-|
|Stand Alone Road Use|Stand Alone Road Use Agreement|-|Grants the exclusive right to use all or a portion of Grantor&#x27;s road as specified.|StandAloneRoadUse|PPDM Members|-|
|Study and Bid Group|Study and Bid Group Agreement|-|Used by parties that wish to agree to do a study and form a bidding group for the purpose of jointly making a bid for a license or contract in response to the opening of a bidding round.|StudyBidGroup|AIPN|https://www.aipn.org/model-contracts/|
|Tie-In|Tie-In Agreement|-|Addresses the activities associated with the connection of a production source, such as a well, to a third party facility. |TieIn|CAPLA|https://caplacanada.org/resources/resource-materials/contract|
|Trust Agreement|Trust Agreement|-|A trust is a right to hold the interest by one party for the benefit of another party. |TrustAgreement|CAPLA|https://caplacanada.org/wp-content/uploads/2015/02/CAPLA-Glossary-of-Land-Terms-2016.pdf|
|Unconventional Resources Operating|Unconventional Resources Operating Agreement|-|An operating agreement covering joint operations in shale oil and gas, tight oil and gas, coalbed methane, and any other unconventional production methodologies involving wellbore operations.|UnconventionalResourcesOperating|AIPN|https://www.aipn.org/model-contracts/|
|Unit Accounting Procedure|Unit Accounting Procedure|-|An agreement, usually part of an overall joint operating agreement, on the rights of a Non-Operator to obtain Joint Account information from the Operator [including]...the audit procedures [and]...the direct charges the Operator may make to the Joint Account.|UnitAccountingProcedure|AIPN|https://www.aipn.org/model-contracts/|
|Unit Operating|Unit Operating Agreement, UOA|-|An agreement made between the working-interest owners and the Unit Operator providing for the apportionment of costs and liabilities incurred in conducting operations and...such other rights and obligations as they deem appropriate. |UnitOperating|BSEE|https://www.bsee.gov/sites/bsee.gov/files/research-guidance-manuals-or-best-practices/safety/model-unit-agreement-for-exploration.pdf|
|Unitization and Operating|Unitization and Unit Operating Agreement, UUOA|-|Unitization conditions and unit operating conditions addressed in one agreement.|UnitizationUnitOperating|AIPN|https://www.aipn.org/model-contracts/|
|Wellbore Liability|Wellbore Liability Agreement|-|Each Party, proportionate to its Working Interest in the Well, acknowledges and agrees that it is liable and responsible for the Well in accordance with the provisions of the Operating Procedure.|WellboreLiability|CAPLA|https://caplacanada.org/|


 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 

# AgreementType.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|
|-----|-----|-----|-----|
| Referred to by | [Agreement.1.0.0](../master-data/Agreement.1.0.0.md) | AgreementTypeID | one |
| Referred to by | [Collection.1.0.0](../master-data/Collection.1.0.0.md) | MemberIDs[] | many (as array) |
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
 
# E-R Diagram AgreementType
 
![AgreementType.1.0.0](../_diagrams/reference-data/AgreementType.1.0.0.png)
 
 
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