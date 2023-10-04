<a name="TOC"></a>**Table of Contents**

[[_TOC_]]

# Subdomain "Well Plan"

**Description:** The description of a proposed wellbore including shape, orientation, depth, tubulars, downhole equipment, and evaluation; and the detailed procedure for execution of well construction operations.

* This subdomain belongs to the parent [Well](Domain-Well.md).
* Back to [Domain overview](../Domains.md).
* Back to [OSDU Forum Getting Started](https://osduforum.org/getting-started/osdu-data-definition-documentation).

## Types Governed by the "Well Plan" Data Domain

* **master-data--CasingDesign** &mdash; [osdu:wks:master-data--CasingDesign:1.1.0](../master-data/CasingDesign.1.1.0.md)<br>_The design of the Casing in a wellbore_
* **master-data--EvaluationPlan** &mdash; [osdu:wks:master-data--EvaluationPlan:1.1.0](../master-data/EvaluationPlan.1.1.0.md)<br>_A planned evaluation on a drilling operation_
* **master-data--FluidsProgram** &mdash; [osdu:wks:master-data--FluidsProgram:1.1.0](../master-data/FluidsProgram.1.1.0.md)<br>_The planned or actual drilling fluid program per hole section or depth interval._
* **master-data--PlannedCementJob** &mdash; [osdu:wks:master-data--PlannedCementJob:1.2.0](../master-data/PlannedCementJob.1.2.0.md)<br>_A single cement job description for the purpose of planning._
* **master-data--WellPlanningWell** &mdash; [osdu:wks:master-data--WellPlanningWell:1.1.0](../master-data/WellPlanningWell.1.1.0.md)<br>_Information about a single well. A well is a unique surface location from which wellbores are drilled into the Earth for the purpose of either (1) finding or producing underground resources; or (2) providing services related to the production of underground resources._
* **master-data--WellPlanningWellbore** &mdash; [osdu:wks:master-data--WellPlanningWellbore:1.1.0](../master-data/WellPlanningWellbore.1.1.0.md)<br>_A hole in the ground extending from a point at the earth's surface to the maximum point of penetration._

[Back to TOC](#TOC)

---

## Types Consumed by the "Well Plan" Data Domain

* **master-data--GeometricTargetSet** &mdash; [osdu:wks:master-data--GeometricTargetSet:1.1.0](../master-data/GeometricTargetSet.1.1.0.md)<br>_Targets (in the geometrical point of view) for a drilling plan_
* **master-data--Prospect** &mdash; [osdu:wks:master-data--Prospect:1.1.0](../master-data/Prospect.1.1.0.md)<br>_A named area or location, likely containing commercial deposits of a mineral, that is a candidate for extraction.  This normally means a candidate drilling location.._
* **master-data--ReferenceLevel** &mdash; [osdu:wks:master-data--ReferenceLevel:1.1.0](../master-data/ReferenceLevel.1.1.0.md)<br>_A reference level or horizontal reference surface, which can be re-used by many other entities. The area of use is indicated by data.SpatialLocation - as a polygon or as a point if used in context of a Well or Wellbore._
* **master-data--Risk** &mdash; [osdu:wks:master-data--Risk:1.2.0](../master-data/Risk.1.2.0.md)<br>_The exposure to the possibility of loss, injury, or other adverse or unwelcome circumstance; a chance or situation involving such a possibility. For example, the possible loss, injury, or other adverse or unwelcome circumstance encountered during the run of a drilling program or a single drilling string run._
* **work-product-component--Activity** &mdash; [osdu:wks:work-product-component--Activity:1.4.0](../work-product-component/Activity.1.4.0.md)<br>_Instance of a given activity_
* **work-product-component--DataQuality** &mdash; [osdu:wks:work-product-component--DataQuality:1.3.0](../work-product-component/DataQuality.1.3.0.md)<br>_This is used to store result from a run of Data Quality Metric Evaluation engine. Captures summary information, such as which Business rule-set(s) and rule(s) have been used, when this was run and by whom. Detailed result (such as which rule failed, for which meta data item and what was offending value causing the rule to fail) is meant to be made available in a file that is linked to this work-product component. Through Lineage Assertion, this can relate to the entities which were used for the run of Evaluation engine, such as a collection of wells whose meta data were inspected by using a set of rules._
* **work-product-component--DataQuality** &mdash; [osdu:wks:work-product-component--DataQuality:2.0.0](../work-product-component/DataQuality.2.0.0.md)<br>_This is used to store the result from a run of a Data Quality Metric Evaluation engine. Captures summary information, such as which rule-set(s) and rule(s) have been used, when this was run and by whom. Detailed results may be associated with a dataset._
* **work-product-component--PPFGDataset** &mdash; [osdu:wks:work-product-component--PPFGDataset:1.2.0](../work-product-component/PPFGDataset.1.2.0.md)<br>_Pore Pressure and Fracture (Pressure) Gradient (PPFG) data describes the predicted (Pre-drill) and actual (Post-drill) depth-related variations in overburden stress, pore pressure, fracture pressure and minimum principal stress within a wellbore and conveys the range of uncertainty in these values given various plausible geological scenarios. PPFG predictions are fundamental inputs for well design and construction and estimates of pore and fracture pressure are typically provided to the well planning and execution teams._
* **work-product-component--PlannedLithology** &mdash; [osdu:wks:work-product-component--PlannedLithology:1.2.0](../work-product-component/PlannedLithology.1.2.0.md)<br>_Describes the sequence of expected lithologic intervals for the Wellbore_

[Back to TOC](#TOC)

---