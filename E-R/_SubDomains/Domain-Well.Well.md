<a name="TOC"></a>**Table of Contents**

[[_TOC_]]

# Subdomain "Well"

**Description:** A proposed, permitted or actual drilled hole in the ground designed to exchange (or facilitate the exchange of) fluids between a subsurface reservoir and the surface (or another reservoir), or to enable the detection and measurement of rock properties. A well consists of one or more wellbores, extending from the bottom of each wellbore up to the top of the Xmas tree on the wellhead.

* This subdomain belongs to the parent [Well](Domain-Well.md).
* Back to [Domain overview](../Domains.md).
* Back to [OSDU Forum Getting Started](https://osduforum.org/getting-started/osdu-data-definition-documentation).

## Types Governed by the "Well" Data Domain

* **master-data--Well** &mdash; [osdu:wks:master-data--Well:1.3.0](../master-data/Well.1.3.0.md)<br>_The origin of a set of wellbores._

[Back to TOC](#TOC)

---

## Types Consumed by the "Well" Data Domain

* **master-data--Basin** &mdash; [osdu:wks:master-data--Basin:1.2.0](../master-data/Basin.1.2.0.md)<br>_A natural geographic area covering a single depositional system._
* **master-data--Field** &mdash; [osdu:wks:master-data--Field:1.1.0](../master-data/Field.1.1.0.md)<br>_A mineral deposit that has been exploited for commercial purposes._
* **master-data--Play** &mdash; [osdu:wks:master-data--Play:1.1.0](../master-data/Play.1.1.0.md)<br>_A named area that likely contains a combination of certain geological factors making it prospective for mineral exploration. It is often considered to be a set of prospects with a common set of characteristics._
* **master-data--Prospect** &mdash; [osdu:wks:master-data--Prospect:1.1.0](../master-data/Prospect.1.1.0.md)<br>_A named area or location, likely containing commercial deposits of a mineral, that is a candidate for extraction.  This normally means a candidate drilling location.._
* **master-data--ReferenceLevel** &mdash; [osdu:wks:master-data--ReferenceLevel:1.1.0](../master-data/ReferenceLevel.1.1.0.md)<br>_A reference level or horizontal reference surface, which can be re-used by many other entities. The area of use is indicated by data.SpatialLocation - as a polygon or as a point if used in context of a Well or Wellbore._
* **master-data--Reservoir** &mdash; [osdu:wks:master-data--Reservoir:0.0.0](../master-data/Reservoir.0.0.0.md)<br>_Preliminary placeholder for the Reservoir schema._
* **master-data--Reservoir** &mdash; [osdu:wks:master-data--Reservoir:1.0.0](../master-data/Reservoir.1.0.0.md)<br>_A reservoir is a subsurface rock formation which 1) is a volume of porous and permeable rock and 2) contains an individual and separate natural accumulation of moveable fluids that are confined by impermeable rock formations. Fluids may be produced from a reservoir and injected into a reservoir for increased recovery, storage or disposal._
* **master-data--ReservoirSegment** &mdash; [osdu:wks:master-data--ReservoirSegment:0.0.0](../master-data/ReservoirSegment.0.0.0.md)<br>_Preliminary placeholder for the ReservoirSegment schema._
* **master-data--ReservoirSegment** &mdash; [osdu:wks:master-data--ReservoirSegment:1.0.0](../master-data/ReservoirSegment.1.0.0.md)<br>_A reservoir segment is an earth volume within a reservoir (e.g., reservoir zone, reservoir pattern, subsidence bowl, drainage region of one or more wells, etc.). Each reservoir segment is a unique and spatially non-overlapping part of a reservoir.A comprehensive set of Segments can be built with a PersistedCollection._
* **master-data--Risk** &mdash; [osdu:wks:master-data--Risk:1.2.0](../master-data/Risk.1.2.0.md)<br>_The exposure to the possibility of loss, injury, or other adverse or unwelcome circumstance; a chance or situation involving such a possibility. For example, the possible loss, injury, or other adverse or unwelcome circumstance encountered during the run of a drilling program or a single drilling string run._
* **work-product-component--Activity** &mdash; [osdu:wks:work-product-component--Activity:1.4.0](../work-product-component/Activity.1.4.0.md)<br>_Instance of a given activity_
* **work-product-component--DataQuality** &mdash; [osdu:wks:work-product-component--DataQuality:1.3.0](../work-product-component/DataQuality.1.3.0.md)<br>_This is used to store result from a run of Data Quality Metric Evaluation engine. Captures summary information, such as which Business rule-set(s) and rule(s) have been used, when this was run and by whom. Detailed result (such as which rule failed, for which meta data item and what was offending value causing the rule to fail) is meant to be made available in a file that is linked to this work-product component. Through Lineage Assertion, this can relate to the entities which were used for the run of Evaluation engine, such as a collection of wells whose meta data were inspected by using a set of rules._
* **work-product-component--DataQuality** &mdash; [osdu:wks:work-product-component--DataQuality:2.0.0](../work-product-component/DataQuality.2.0.0.md)<br>_This is used to store the result from a run of a Data Quality Metric Evaluation engine. Captures summary information, such as which rule-set(s) and rule(s) have been used, when this was run and by whom. Detailed results may be associated with a dataset._

[Back to TOC](#TOC)

---