<a name="TOC"></a>**Table of Contents**

[[_TOC_]]

# Subdomain "Completion"

**Description:** Completion is a overloaded term that means many different things depending on context.  It has to do with all the things that have to be done between a borehole being finished drilling to TD, to the well being put on production. We have avoided using the term "Completion" in OSDU, preferring "Perforation Interval", "Isolated Interval", "Wellbore Opening" as less ambiguous terms.

* This subdomain belongs to the parent [Well](Domain-Well.md).
* Back to [Domain overview](../Domains.md).
* Back to [OSDU Forum Getting Started](https://osduforum.org/getting-started/osdu-data-definition-documentation).

## Types Governed by the "Completion" Data Domain

* **master-data--IsolatedInterval** &mdash; [osdu:wks:master-data--IsolatedInterval:1.2.0](../master-data/IsolatedInterval.1.2.0.md)<br>_A hydraulic/pressure isolated interval in one or more Wellbores that functions to produce or inject fluids. The isolated interval must be capable of isolating a fluid flow for continuous measurement._
* **master-data--PerforationInterval** &mdash; [osdu:wks:master-data--PerforationInterval:1.1.0](../master-data/PerforationInterval.1.1.0.md)<br>_A Perforation Interval is associated to a Perforation Job. An interval is the Top & Base depth range that a specific Perforating Gun suite was fired in unison to produce Openings. An interval should be created for each Gun suite fired. A interval should also be created for a specific Tubing Punch firing also._
* **master-data--WellboreOpening** &mdash; [osdu:wks:master-data--WellboreOpening:1.2.0](../master-data/WellboreOpening.1.2.0.md)<br>_A measured depth range within a Wellbore that is constructed to put the Wellbore annulus in contact with one or more stratigraphic zones for the purpose of injection, production or service. WellboreOpening interval ranges are always stratigraphically aligned, regardless of type._

[Back to TOC](#TOC)

---

## Types Consumed by the "Completion" Data Domain

* **master-data--CollaborationProject** &mdash; [osdu:wks:master-data--CollaborationProject:1.0.0](../master-data/CollaborationProject.1.0.0.md)<br>_The context for a collaboration project, a multi-user collaboration space, also known as "system of engagement" with references to data in the "system of record"._
* **master-data--GeoPoliticalEntity** &mdash; [osdu:wks:master-data--GeoPoliticalEntity:1.1.0](../master-data/GeoPoliticalEntity.1.1.0.md)<br>_A named geographical area which is defined and administered by an official entity._
* **master-data--ReferenceLevel** &mdash; [osdu:wks:master-data--ReferenceLevel:1.1.0](../master-data/ReferenceLevel.1.1.0.md)<br>_A reference level or horizontal reference surface, which can be re-used by many other entities. The area of use is indicated by data.SpatialLocation - as a polygon or as a point if used in context of a Well or Wellbore._
* **master-data--Risk** &mdash; [osdu:wks:master-data--Risk:1.2.0](../master-data/Risk.1.2.0.md)<br>_The exposure to the possibility of loss, injury, or other adverse or unwelcome circumstance; a chance or situation involving such a possibility. For example, the possible loss, injury, or other adverse or unwelcome circumstance encountered during the run of a drilling program or a single drilling string run._
* **reference-data--PropertyType** &mdash; [osdu:wks:reference-data--PropertyType:1.0.0](../reference-data/PropertyType.1.0.0.md)<br>_PropertyType is part of Energistics PWLS 3, which defines a detailed hierarchy of properties linked to the Energistics UnitQuantity/UnitOfMeasure._
* **reference-data--UnitOfMeasure** &mdash; [osdu:wks:reference-data--UnitOfMeasure:1.0.0](../reference-data/UnitOfMeasure.1.0.0.md)<br>_Used to describe the unit of measures._
* **reference-data--UnitOfMeasureConfiguration** &mdash; [osdu:wks:reference-data--UnitOfMeasureConfiguration:1.0.0](../reference-data/UnitOfMeasureConfiguration.1.0.0.md)<br>_A UnitOfMeasure configuration allowing to associate preferred units and default units to specific UnitQuantity values. UnitQuantity provides the full list of units, UnitOfMeasureConfiguration scopes the lists to a domain's/app's/user's requirements._
* **reference-data--UnitQuantity** &mdash; [osdu:wks:reference-data--UnitQuantity:1.0.0](../reference-data/UnitQuantity.1.0.0.md)<br>_A single unit quantity class representing a superclass of mutually comparable quantity kinds. The class may or may not represent a recognized quantity kind (i.e., it may logically be abstract).  Quantities of the same class will have the same quantity dimension.  However, quantities of the same dimension are not necessarily of the same class. The term "unit quantity class" is intended to have the same general  meaning as the term "kind of quantity" as defined by the  "International vocabulary of meteorology - Basic and general concepts and associated terms (VIM)" (JCGM 200:2008) https://www.bipm.org/utils/common/documents/jcgm/JCGM_200_2012.pdf._
* **work-product-component--Activity** &mdash; [osdu:wks:work-product-component--Activity:1.4.0](../work-product-component/Activity.1.4.0.md)<br>_Instance of a given activity_
* **work-product-component--CollaborationProjectCollection** &mdash; [osdu:wks:work-product-component--CollaborationProjectCollection:1.0.0](../work-product-component/CollaborationProjectCollection.1.0.0.md)<br>_A collection of data references used in context of a CollaborationProject, often describing the content of a "system of engagement"._
* **work-product-component--DataQuality** &mdash; [osdu:wks:work-product-component--DataQuality:1.3.0](../work-product-component/DataQuality.1.3.0.md)<br>_This is used to store result from a run of Data Quality Metric Evaluation engine. Captures summary information, such as which Business rule-set(s) and rule(s) have been used, when this was run and by whom. Detailed result (such as which rule failed, for which meta data item and what was offending value causing the rule to fail) is meant to be made available in a file that is linked to this work-product component. Through Lineage Assertion, this can relate to the entities which were used for the run of Evaluation engine, such as a collection of wells whose meta data were inspected by using a set of rules._
* **work-product-component--DataQuality** &mdash; [osdu:wks:work-product-component--DataQuality:2.0.0](../work-product-component/DataQuality.2.0.0.md)<br>_This is used to store the result from a run of a Data Quality Metric Evaluation engine. Captures summary information, such as which rule-set(s) and rule(s) have been used, when this was run and by whom. Detailed results may be associated with a dataset._
* **work-product-component--DowntimeEvent** &mdash; [osdu:wks:work-product-component--DowntimeEvent:1.0.0](../work-product-component/DowntimeEvent.1.0.0.md)<br>_A downtime event is an event that spans a discrete period that negatively affects the production or processing of hydrocarbon products (e.g. produced oil, processed diesel, etc.) at different levels of the operations (e.g. well, facility, operating unit). The event  information includes a descriptions of the event, why it occurred, etc., and free format comments that further expand on the incident. An associated record recording deferred volumes due to the event may also exist referencing this event._
* **work-product-component--FlowTest** &mdash; [osdu:wks:work-product-component--FlowTest:1.0.0](../work-product-component/FlowTest.1.0.0.md)<br>_A flow measurement captured for a discrete period using a test measurement vessel or other measurement device (well test separator, wellhead MPFM, etc.) to obtain individual flow rates. During the testing period pressure, temperature, and fluid samples may be obtained so that an estimated 24-hour flow rate at standard conditions can be calculated. This theoretical volume will typically be used for hydrocarbon allocation and well surveillance purposes._
* **work-product-component--ProductionValues** &mdash; [osdu:wks:work-product-component--ProductionValues:1.1.0](../work-product-component/ProductionValues.1.1.0.md)<br>_The result of activities or events that result in production metric values, the distinct instances of which reside within the DDMS and/or dataset itself._

[Back to TOC](#TOC)

---