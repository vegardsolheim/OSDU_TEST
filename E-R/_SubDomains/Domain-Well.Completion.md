<a name="TOC"></a>**Table of Contents**

[[_TOC_]]

# Subdomain "Completion"

**Description:** Completion is a overloaded term that means many different things depending on context.  It has to do with all the things that have to be done between a borehole being finished drilling to TD, to the well being put on production. We have avoided using the term "Completion" in OSDU, preferring "Perforated Interval", "Isolated Interval", "Wellbore Opening Interval", "Well Equipment" as less ambiguous terms.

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

* **master-data--ReferenceLevel** &mdash; [osdu:wks:master-data--ReferenceLevel:1.1.0](../master-data/ReferenceLevel.1.1.0.md)<br>_A reference level or horizontal reference surface, which can be re-used by many other entities. The area of use is indicated by data.SpatialLocation - as a polygon or as a point if used in context of a Well or Wellbore._
* **master-data--Risk** &mdash; [osdu:wks:master-data--Risk:1.2.0](../master-data/Risk.1.2.0.md)<br>_The exposure to the possibility of loss, injury, or other adverse or unwelcome circumstance; a chance or situation involving such a possibility. For example, the possible loss, injury, or other adverse or unwelcome circumstance encountered during the run of a drilling program or a single drilling string run._
* **work-product-component--Activity** &mdash; [osdu:wks:work-product-component--Activity:1.4.0](../work-product-component/Activity.1.4.0.md)<br>_Instance of a given activity_
* **work-product-component--DataQuality** &mdash; [osdu:wks:work-product-component--DataQuality:1.3.0](../work-product-component/DataQuality.1.3.0.md)<br>_This is used to store result from a run of Data Quality Metric Evaluation engine. Captures summary information, such as which Business rule-set(s) and rule(s) have been used, when this was run and by whom. Detailed result (such as which rule failed, for which meta data item and what was offending value causing the rule to fail) is meant to be made available in a file that is linked to this work-product component. Through Lineage Assertion, this can relate to the entities which were used for the run of Evaluation engine, such as a collection of wells whose meta data were inspected by using a set of rules._
* **work-product-component--DataQuality** &mdash; [osdu:wks:work-product-component--DataQuality:2.0.0](../work-product-component/DataQuality.2.0.0.md)<br>_This is used to store the result from a run of a Data Quality Metric Evaluation engine. Captures summary information, such as which rule-set(s) and rule(s) have been used, when this was run and by whom. Detailed results may be associated with a dataset._

[Back to TOC](#TOC)

---