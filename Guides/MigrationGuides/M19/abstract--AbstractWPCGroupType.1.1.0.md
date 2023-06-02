<a name="TOC"></a>

[[_TOC_]]

# Migration to `osdu:wks:AbstractWPCGroupType:1.2.0`

Changes between [osdu:wks:AbstractWPCGroupType:1.1.0](../../../E-R/abstract/AbstractWPCGroupType.1.1.0.md) and [osdu:wks:AbstractWPCGroupType:1.2.0](../../../E-R/abstract/AbstractWPCGroupType.1.2.0.md) are listed below.

[//]: # "Please do not add any comments below this line. The following lines are auto-generated."

# Schema Changes

|Cumulative Name|Value Type|Title|Description|Migration/Recommendation|
|-----|-----|-----|-----|-----|
|DDMSDatasets[]|string|DDMS Datasets|An array of references to content in Domain Data Management Services represented by this work-product-component. The references are formed as URI following https://www.rfc-editor.org/rfc/rfc3986#page-16. This property is exclusively populated by DDMSs. If a work-product-component is represented in more than one DDMS, DDMSs are obliged to find the specific reference by inspecting the URI's authority values matching the DDMS id.|Changes in Pattern|
|_TechnicalAssurances[]_|_object_|_AbstractTechnicalAssurance_|_Describes a record's overall suitability for general business consumption based on data quality. Clarifications: Since Certified is the highest classification of suitable quality, any further change or versioning of a Certified record should be carefully considered and justified. If a Technical Assurance value is not populated then one can assume the data has not been evaluated or its quality is unknown (=Unevaluated). Technical Assurance values are not intended to be used for the identification of a single "preferred" or "definitive" record by comparison with other records. Fragment Description: Describes a record's overall suitability for general business consumption based on level of trust._|Changes in Parent Type|
|TechnicalAssurances[].TechnicalAssuranceTypeID &rarr; [TechnicalAssuranceType](../../../E-R/reference-data/TechnicalAssuranceType.1.0.0.md)|string|Technical Assurance Type ID|Describes a record's overall suitability for general business consumption based on data quality. Clarifications: Since Certified is the highest classification of suitable quality, any further change or versioning of a Certified record should be carefully considered and justified. If a Technical Assurance value is not populated then one can assume the data has not been evaluated or its quality is unknown (=Unevaluated). Technical Assurance values are not intended to be used for the identification of a single "preferred" or "definitive" record by comparison with other records.|Changes in Parent Type|
|_TechnicalAssurances[].Reviewers[]_|_object_|_Abstract Contact_|_The individuals, or roles, that reviewed and determined the technical assurance value Fragment Description: An object with properties that describe a specific person or other point-of-contact (like an email distribution list) that is relevant in this context (like a given data set or business project). The contact specified may be either internal or external to the organisation (something denoted via the Organisation object that is referenced). Note that some properties contain personally identifiable information, so it might not be appropriate to populate all properties in all scenarios._|Changes in Parent Type, Indexing hint|
|TechnicalAssurances[].Reviewers[].EmailAddress|string|Email Address|Contact email address. Property may be left empty where it is inappropriate to provide personally identifiable information.|Changes in Parent Type|
|TechnicalAssurances[].Reviewers[].PhoneNumber|string|Phone Number|Contact phone number. Property may be left empty where it is inappropriate to provide personally identifiable information.|Changes in Parent Type|
|TechnicalAssurances[].Reviewers[].RoleTypeID &rarr; [ContactRoleType](../../../E-R/reference-data/ContactRoleType.1.0.0.md)|string|Role Type ID|The identifier of a reference value for the role of the contact within the associated organisation, such as Account owner, Sales Representative, Technical Support, Project Manager, Party Chief, Client Representative, Senior Observer.|Changes in Parent Type|
|TechnicalAssurances[].Reviewers[].DataGovernanceRoleTypeID &rarr; [DataGovernanceRoleType](../../../E-R/reference-data/DataGovernanceRoleType.1.0.0.md)|string|DataGovernanceRoleTypeID|The data governance role assigned to this contact if and only if the context has a data governance role (in context of TechnicalAssurance). The value is kept absent in all other cases.|Changes in Parent Type|
|TechnicalAssurances[].Reviewers[].WorkflowPersonaTypeID &rarr; [WorkflowPersonaType](../../../E-R/reference-data/WorkflowPersonaType.1.0.1.md)|string|WorkflowPersonaTypeID|The persona in context of workflows associated with this contact, as used in TechnicalAssurance.|Changes in Parent Type|
|TechnicalAssurances[].Reviewers[].Comment|string|Comment|Additional information about the contact|Changes in Parent Type|
|TechnicalAssurances[].Reviewers[].OrganisationID &rarr; [Organisation](../../../E-R/master-data/Organisation.1.2.0.md)|string|Organisation ID|Reference to the company the contact is associated with.|Changes in Parent Type|
|TechnicalAssurances[].Reviewers[].Name|string|Name|Name of the individual contact. Property may be left empty where it is inappropriate to provide personally identifiable information.|Changes in Parent Type|
|_TechnicalAssurances[].AcceptableUsage[]_|_object_|_AcceptableUsage_|_List of workflows and/or personas that the technical assurance value is valid for (e.g., This data is trusted for Seismic Processing) Fragment Description: Describes the workflows and/or personas that the technical assurance value is valid for (e.g., This data has a technical assurance property of "trusted" and it is suitable for Seismic Interpretation)._|Changes in Parent Type|
|TechnicalAssurances[].AcceptableUsage[].WorkflowUsage &rarr; [WorkflowUsageType](../../../E-R/reference-data/WorkflowUsageType.1.0.1.md)|string|Workflow Usage|Name of the business activities, processes, and/or workflows that the record is technical assurance value is valid for.|Changes in Parent Type|
|TechnicalAssurances[].AcceptableUsage[].WorkflowPersona &rarr; [WorkflowPersonaType](../../../E-R/reference-data/WorkflowPersonaType.1.0.1.md)|string|Workflow Persona|Name of the role or personas that the record is technical assurance value is valid for.|Changes in Parent Type|
|TechnicalAssurances[].AcceptableUsage[].QualityDataRuleSetID &rarr; [QualityDataRuleSet](../../../E-R/reference-data/QualityDataRuleSet.2.0.0.md)|string|Quality Data Rule Set ID|The QualityDataRuleSet, which had to pass successfully to achieve this level of technical assurance.|Changes in Parent Type|
|TechnicalAssurances[].AcceptableUsage[].ValueChainStatusTypeID &rarr; [ValueChainStatusType](../../../E-R/reference-data/ValueChainStatusType.1.0.1.md)|string|Value Chain Status Type ID|The stage of business where the record is acceptable for workflow usage.|Changes in Parent Type|
|_TechnicalAssurances[].UnacceptableUsage[]_|_object_|_UnacceptableUsage_|_List of workflows and/or personas that the technical assurance value is not valid for (e.g., This data is not trusted for seismic interpretation) Fragment Description: Describes the workflows and/or personas that the technical assurance value is not valid for (e.g., This data has a technical assurance property of "trusted", but it is not suitable for Seismic Interpretation)._|Changes in Parent Type|
|TechnicalAssurances[].UnacceptableUsage[].WorkflowUsage &rarr; [WorkflowUsageType](../../../E-R/reference-data/WorkflowUsageType.1.0.1.md)|string|Workflow Usage|Name of the business activities, processes, and/or workflows that the record is technical assurance value is not valid for.|Changes in Parent Type|
|TechnicalAssurances[].UnacceptableUsage[].WorkflowPersona &rarr; [WorkflowPersonaType](../../../E-R/reference-data/WorkflowPersonaType.1.0.1.md)|string|Workflow Persona|Name of the role or personas that the record is technical assurance value is not valid for.|Changes in Parent Type|
|TechnicalAssurances[].UnacceptableUsage[].QualityDataRuleSetID &rarr; [QualityDataRuleSet](../../../E-R/reference-data/QualityDataRuleSet.2.0.0.md)|string|Quality Data Rule Set ID|The QualityDataRuleSet, which did not pass successfully to achieve this level of technical assurance.|Changes in Parent Type|
|TechnicalAssurances[].UnacceptableUsage[].ValueChainStatusTypeID &rarr; [ValueChainStatusType](../../../E-R/reference-data/ValueChainStatusType.1.0.1.md)|string|Value Chain Status Type ID|The stage of business where the record is not acceptable for workflow usage.|Changes in Parent Type|
|TechnicalAssurances[].EffectiveDate|string|Effective Date|Date when the technical assurance determination for this record has taken place|Changes in Parent Type|
|TechnicalAssurances[].Comment|string|Comment|Any additional context to support the determination of technical assurance|Changes in Parent Type|

[Back to TOC](#TOC)

---


[//]: # "End of section Schema Changes"

# Links

* [Back to Milestone](README.md)
* [Back to Migration Guides](../README.md)
* [Back to Guides](../../README.md)