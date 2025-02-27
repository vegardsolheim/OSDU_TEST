<a name="TOC"></a>**Table of Contents**

[[_TOC_]]

# Subdomain "Project/Activity/Study Lifecycle"

**Description:** Represents generic activities, projects, studies including involvements with data, physical facilities, business associates, etc.

* This subdomain belongs to the parent [Generic](Domain-Generic.md).
* Back to [Domain overview](../Domains.md).
* Back to [OSDU Forum Getting Started](https://osduforum.org/getting-started/osdu-data-definition-documentation).

## Types Governed by the "Project/Activity/Study Lifecycle" Data Domain

* **master-data--ActivityTemplate** &mdash; [osdu:wks:master-data--ActivityTemplate:1.1.0](../master-data/ActivityTemplate.1.1.0.md)<br>_Description of one type of activity, e.g., a work-step in a workflow._<br>DDMS: [Reservoir DDMS](https://community.opengroup.org/osdu/platform/domain-data-mgmt-services/reservoir/home/-/blob/main/README.md) DDMS Version 1.1
* **master-data--ActivityTemplateArc** &mdash; [osdu:wks:master-data--ActivityTemplateArc:1.1.0](../master-data/ActivityTemplateArc.1.1.0.md)<br>_An 'arc' establishing a link between ActivityTemplate output and input parameters._
* **master-data--BusinessDecision** &mdash; [osdu:wks:master-data--BusinessDecision:1.0.0](../master-data/BusinessDecision.1.0.0.md)<br>_The record of a technical or business decision capturing the context of the decision._
* **master-data--CollaborationProject** &mdash; [osdu:wks:master-data--CollaborationProject:1.0.0](../master-data/CollaborationProject.1.0.0.md)<br>_The context for a collaboration project, a multi-user collaboration space, also known as "system of engagement" with references to data in the "system of record"._
* **master-data--ConnectedSourceDataJob** &mdash; [osdu:wks:master-data--ConnectedSourceDataJob:1.7.0](../master-data/ConnectedSourceDataJob.1.7.0.md)<br>_Scheduling, data fetch, and ingestion configuration for automated jobs against a registered connected data source._
* **master-data--ConnectedSourceRegistryEntry** &mdash; [osdu:wks:master-data--ConnectedSourceRegistryEntry:1.4.0](../master-data/ConnectedSourceRegistryEntry.1.4.0.md)<br>_System-level object containing business and technical metadata for an external OSDU-compliant data source, used for registration of that source within the OSDU external data framework._
* **work-product-component--Activity** &mdash; [osdu:wks:work-product-component--Activity:1.4.0](../work-product-component/Activity.1.4.0.md)<br>_Instance of a given activity_<br>DDMS: [Reservoir DDMS](https://community.opengroup.org/osdu/platform/domain-data-mgmt-services/reservoir/home/-/blob/main/README.md) DDMS Version 1.1
* **work-product-component--CollaborationProjectCollection** &mdash; [osdu:wks:work-product-component--CollaborationProjectCollection:1.0.0](../work-product-component/CollaborationProjectCollection.1.0.0.md)<br>_A collection of data references used in context of a CollaborationProject, often describing the content of a "system of engagement"._
* **work-product-component--PersistedCollection** &mdash; [osdu:wks:work-product-component--PersistedCollection:1.2.0](../work-product-component/PersistedCollection.1.2.0.md)<br>_A persisted collection of objects ingested in the data platform. The collection can aggregate objects of different nature, including master data, work-product-components and reference data. A PersistedCollection can also contain other PersistedCollection(s)._<br>DDMS: [Reservoir DDMS](https://community.opengroup.org/osdu/platform/domain-data-mgmt-services/reservoir/home/-/blob/main/README.md) DDMS Version 1.1

[Back to TOC](#TOC)

---