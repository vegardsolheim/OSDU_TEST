<a name="TOC"></a>**Table of Contents**

[[_TOC_]]

# Subdomain "Data Quality"

**Description:** Covers all management aspects of the degree of usability of the enterprise’s data, including analysis and metrics, accuracy, assurance, governance, completeness and corrective/sustaining actions.

* This subdomain belongs to the parent [Generic](Domain-Generic.md).
* Back to [Domain overview](../Domains.md).
* Back to [OSDU Forum Getting Started](https://osduforum.org/getting-started/osdu-data-definition-documentation).

## Types Governed by the "Data Quality" Data Domain

* **work-product-component--DataQuality** &mdash; [osdu:wks:work-product-component--DataQuality:1.3.0](../work-product-component/DataQuality.1.3.0.md)<br>_This is used to store result from a run of Data Quality Metric Evaluation engine. Captures summary information, such as which Business rule-set(s) and rule(s) have been used, when this was run and by whom. Detailed result (such as which rule failed, for which meta data item and what was offending value causing the rule to fail) is meant to be made available in a file that is linked to this work-product component. Through Lineage Assertion, this can relate to the entities which were used for the run of Evaluation engine, such as a collection of wells whose meta data were inspected by using a set of rules._
* **work-product-component--DataQuality** &mdash; [osdu:wks:work-product-component--DataQuality:2.0.0](../work-product-component/DataQuality.2.0.0.md)<br>_This is used to store the result from a run of a Data Quality Metric Evaluation engine. Captures summary information, such as which rule-set(s) and rule(s) have been used, when this was run and by whom. Detailed results may be associated with a dataset._
* **work-product-component--DataQualitySummary** &mdash; [osdu:wks:work-product-component--DataQualitySummary:1.0.0](../work-product-component/DataQualitySummary.1.0.0.md)<br>_This is used to store the latest summary of data quality evaluation results for each RuleSet and is associated by reference to a work product component or master data object. Only 1 DataQualitySummary per WPC/Master Object_

[Back to TOC](#TOC)

---

## Types Consumed by the "Data Quality" Data Domain

* **reference-data--CoordinateReferenceSystem** &mdash; [osdu:wks:reference-data--CoordinateReferenceSystem:1.2.0](../reference-data/CoordinateReferenceSystem.1.2.0.md)<br>_Used to describe any kind of coordinate reference system. The type is identified by CoordinateReferenceSystemType (used by the system) and Kind facing the end-user. The Code is according to OSDU standard a string, the EPSG standard number is available via the CodeAsNumber property. Description carries EPSG's Remark. AttributionAuthority carries EPSG's DataSource. AliasNames carry the EPSG Alias contents._
* **reference-data--CoordinateTransformation** &mdash; [osdu:wks:reference-data--CoordinateTransformation:1.2.0](../reference-data/CoordinateTransformation.1.2.0.md)<br>_Used to describe a coordinate operation between two geodetic CRSs. The type is identified by CoordinateTransformationType (used by the system) and Kind facing the end-user. The Code is according to OSDU standard a string, the EPSG standard number is available via the CodeAsNumber property. Description carries EPSG's Remark. AttributionAuthority carries EPSG's DataSource. AliasNames carry the EPSG Alias contents._
* **reference-data--PropertyType** &mdash; [osdu:wks:reference-data--PropertyType:1.0.0](../reference-data/PropertyType.1.0.0.md)<br>_PropertyType is part of Energistics PWLS 3, which defines a detailed hierarchy of properties linked to the Energistics UnitQuantity/UnitOfMeasure._<br>DDMS: [Reservoir DDMS](https://community.opengroup.org/osdu/platform/domain-data-mgmt-services/reservoir/home/-/blob/main/README.md) DDMS Version 1.1
* **reference-data--UnitOfMeasure** &mdash; [osdu:wks:reference-data--UnitOfMeasure:1.0.0](../reference-data/UnitOfMeasure.1.0.0.md)<br>_Used to describe the unit of measures._
* **reference-data--UnitOfMeasureConfiguration** &mdash; [osdu:wks:reference-data--UnitOfMeasureConfiguration:1.0.0](../reference-data/UnitOfMeasureConfiguration.1.0.0.md)<br>_A UnitOfMeasure configuration allowing to associate preferred units and default units to specific UnitQuantity values. UnitQuantity provides the full list of units, UnitOfMeasureConfiguration scopes the lists to a domain's/app's/user's requirements._
* **reference-data--UnitQuantity** &mdash; [osdu:wks:reference-data--UnitQuantity:1.0.0](../reference-data/UnitQuantity.1.0.0.md)<br>_A single unit quantity class representing a superclass of mutually comparable quantity kinds. The class may or may not represent a recognized quantity kind (i.e., it may logically be abstract).  Quantities of the same class will have the same quantity dimension.  However, quantities of the same dimension are not necessarily of the same class. The term "unit quantity class" is intended to have the same general  meaning as the term "kind of quantity" as defined by the  "International vocabulary of meteorology - Basic and general concepts and associated terms (VIM)" (JCGM 200:2008) https://www.bipm.org/utils/common/documents/jcgm/JCGM_200_2012.pdf._

[Back to TOC](#TOC)

---