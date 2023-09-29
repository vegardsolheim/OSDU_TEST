<a name="TOC"></a>**Table of Contents**

[[_TOC_]]

# Subdomain "Wellbore"

**Description:** A unique well path beginning from the top of the outermost casing string and extending to the total drilled depth of an individual hole. A wellbore may have another wellbore as a parent; in this case, the child wellbore includes a common section from the wellhead down to where it exits the parent wellbore and continues to the total depth of the hole.

* This subdomain belongs to the parent [Well](Domain-Well.md).
* Back to [Domain overview](../Domains.md).
* Back to [OSDU Forum Getting Started](https://osduforum.org/getting-started/osdu-data-definition-documentation).

## Types Governed by the "Wellbore" Data Domain

* **master-data--SurveyProgram** &mdash; [osdu:wks:master-data--SurveyProgram:1.2.0](../master-data/SurveyProgram.1.2.0.md)<br>_The plan for obtaining directional survey data by survey sections, acquired during a drilling campaign or later post-drilling work._
* **master-data--Wellbore** &mdash; [osdu:wks:master-data--Wellbore:1.5.0](../master-data/Wellbore.1.5.0.md)<br>_A hole in the ground extending from a point at the earth's surface to the maximum point of penetration._
* **master-data--WellboreArchitecture** &mdash; [osdu:wks:master-data--WellboreArchitecture:1.1.0](../master-data/WellboreArchitecture.1.1.0.md)<br>_Describes the physical structures for a borehole_
* **master-data--WellboreOpening** &mdash; [osdu:wks:master-data--WellboreOpening:1.2.0](../master-data/WellboreOpening.1.2.0.md)<br>_A measured depth range within a Wellbore that is constructed to put the Wellbore annulus in contact with one or more stratigraphic zones for the purpose of injection, production or service. WellboreOpening interval ranges are always stratigraphically aligned, regardless of type._
* **work-product-component--WellboreTrajectory** &mdash; [osdu:wks:work-product-component--WellboreTrajectory:1.3.0](../work-product-component/WellboreTrajectory.1.3.0.md)<br>_Work Product Component describing an individual instance of a wellbore trajectory data object. Also called a deviation survey, wellbore trajectory is data that is used to calculate the position and spatial uncertainty of a planned or actual wellbore in 2-dimensional and 3-dimensional space._

[Back to TOC](#TOC)

---

## Types Consumed by the "Wellbore" Data Domain

* **master-data--GeometricTargetSet** &mdash; [osdu:wks:master-data--GeometricTargetSet:1.1.0](../master-data/GeometricTargetSet.1.1.0.md)<br>_Targets (in the geometrical point of view) for a drilling plan_
* **master-data--ReferenceLevel** &mdash; [osdu:wks:master-data--ReferenceLevel:1.1.0](../master-data/ReferenceLevel.1.1.0.md)<br>_A reference level or horizontal reference surface, which can be re-used by many other entities. The area of use is indicated by data.SpatialLocation - as a polygon or as a point if used in context of a Well or Wellbore._
* **master-data--Risk** &mdash; [osdu:wks:master-data--Risk:1.2.0](../master-data/Risk.1.2.0.md)<br>_The exposure to the possibility of loss, injury, or other adverse or unwelcome circumstance; a chance or situation involving such a possibility. For example, the possible loss, injury, or other adverse or unwelcome circumstance encountered during the run of a drilling program or a single drilling string run._
* **work-product-component--Activity** &mdash; [osdu:wks:work-product-component--Activity:1.4.0](../work-product-component/Activity.1.4.0.md)<br>_Instance of a given activity_
* **work-product-component--DataQuality** &mdash; [osdu:wks:work-product-component--DataQuality:1.3.0](../work-product-component/DataQuality.1.3.0.md)<br>_This is used to store result from a run of Data Quality Metric Evaluation engine. Captures summary information, such as which Business rule-set(s) and rule(s) have been used, when this was run and by whom. Detailed result (such as which rule failed, for which meta data item and what was offending value causing the rule to fail) is meant to be made available in a file that is linked to this work-product component. Through Lineage Assertion, this can relate to the entities which were used for the run of Evaluation engine, such as a collection of wells whose meta data were inspected by using a set of rules._
* **work-product-component--DataQuality** &mdash; [osdu:wks:work-product-component--DataQuality:2.0.0](../work-product-component/DataQuality.2.0.0.md)<br>_This is used to store the result from a run of a Data Quality Metric Evaluation engine. Captures summary information, such as which rule-set(s) and rule(s) have been used, when this was run and by whom. Detailed results may be associated with a dataset._

[Back to TOC](#TOC)

---