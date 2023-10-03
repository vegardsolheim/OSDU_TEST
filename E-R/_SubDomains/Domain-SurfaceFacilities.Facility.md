<a name="TOC"></a>**Table of Contents**

[[_TOC_]]

# Subdomain "Process Facility"

**Description:** The collection of commonly owned or operated equipment at any life cycle stage that is located within a specific geographic boundary or surface site for the purpose of production, processing, transmission, storage, or distribution of products prior to the point of custody transfer.

* This subdomain belongs to the parent [SurfaceFacilities](Domain-SurfaceFacilities.md).
* Back to [Domain overview](../Domains.md).
* Back to [OSDU Forum Getting Started](https://osduforum.org/getting-started/osdu-data-definition-documentation).

## Types Governed by the "Process Facility" Data Domain

* **master-data--Rig** &mdash; [osdu:wks:master-data--Rig:1.2.0](../master-data/Rig.1.2.0.md)<br>_Definition of a drilling rig._

[Back to TOC](#TOC)

---

## Types Consumed by the "Process Facility" Data Domain

* **master-data--Risk** &mdash; [osdu:wks:master-data--Risk:1.2.0](../master-data/Risk.1.2.0.md)<br>_The exposure to the possibility of loss, injury, or other adverse or unwelcome circumstance; a chance or situation involving such a possibility. For example, the possible loss, injury, or other adverse or unwelcome circumstance encountered during the run of a drilling program or a single drilling string run._
* **master-data--StorageFacility** &mdash; [osdu:wks:master-data--StorageFacility:1.2.0](../master-data/StorageFacility.1.2.0.md)<br>_A generic storage facility for e.g., core and rock or fluid samples, seismic tapes, etc._
* **master-data--Well** &mdash; [osdu:wks:master-data--Well:1.3.0](../master-data/Well.1.3.0.md)<br>_The origin of a set of wellbores._
* **work-product-component--Activity** &mdash; [osdu:wks:work-product-component--Activity:1.4.0](../work-product-component/Activity.1.4.0.md)<br>_Instance of a given activity_
* **work-product-component--DataQuality** &mdash; [osdu:wks:work-product-component--DataQuality:1.3.0](../work-product-component/DataQuality.1.3.0.md)<br>_This is used to store result from a run of Data Quality Metric Evaluation engine. Captures summary information, such as which Business rule-set(s) and rule(s) have been used, when this was run and by whom. Detailed result (such as which rule failed, for which meta data item and what was offending value causing the rule to fail) is meant to be made available in a file that is linked to this work-product component. Through Lineage Assertion, this can relate to the entities which were used for the run of Evaluation engine, such as a collection of wells whose meta data were inspected by using a set of rules._
* **work-product-component--DataQuality** &mdash; [osdu:wks:work-product-component--DataQuality:2.0.0](../work-product-component/DataQuality.2.0.0.md)<br>_This is used to store the result from a run of a Data Quality Metric Evaluation engine. Captures summary information, such as which rule-set(s) and rule(s) have been used, when this was run and by whom. Detailed results may be associated with a dataset._

[Back to TOC](#TOC)

---