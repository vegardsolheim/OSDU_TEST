<a name="TOC"></a>**Table of Contents**

[[_TOC_]]

# Subdomain "Wellbore"

**Description:** A unique well path beginning from the top of the outermost casing string and extending to the total drilled depth of an individual hole. A wellbore may have another wellbore as a parent; in this case, the child wellbore includes a common section from the wellhead down to where it exits the parent wellbore and continues to the total depth of the hole.

* This subdomain belongs to the parent [Well](Domain-Well.md).
* Back to [Domain overview](../Domains.md).
* Back to [OSDU Forum Getting Started](https://osduforum.org/getting-started/osdu-data-definition-documentation).

## Types Governed by the "Wellbore" Data Domain

* **master-data--HoleSection** &mdash; [osdu:wks:master-data--HoleSection:1.3.0](../master-data/HoleSection.1.3.0.md)<br>_A section of a wellbore drilled with a constant bit and/or under-reamer diameter_
* **master-data--SurveyProgram** &mdash; [osdu:wks:master-data--SurveyProgram:1.2.0](../master-data/SurveyProgram.1.2.0.md)<br>_The plan for obtaining directional survey data by survey sections, acquired during a drilling campaign or later post-drilling work._
* **master-data--Wellbore** &mdash; [osdu:wks:master-data--Wellbore:1.5.0](../master-data/Wellbore.1.5.0.md)<br>_A hole in the ground extending from a point at the earth's surface to the maximum point of penetration._
* **master-data--WellboreArchitecture** &mdash; [osdu:wks:master-data--WellboreArchitecture:1.1.0](../master-data/WellboreArchitecture.1.1.0.md)<br>_Describes the physical structures for a borehole_
* **work-product-component--WellboreTrajectory** &mdash; [osdu:wks:work-product-component--WellboreTrajectory:1.3.0](../work-product-component/WellboreTrajectory.1.3.0.md)<br>_Work Product Component describing an individual instance of a wellbore trajectory data object. Also called a deviation survey, wellbore trajectory is data that is used to calculate the position and spatial uncertainty of a planned or actual wellbore in 2-dimensional and 3-dimensional space._

[Back to TOC](#TOC)

---

## Types Consumed by the "Wellbore" Data Domain

* **master-data--Basin** &mdash; [osdu:wks:master-data--Basin:1.2.0](../master-data/Basin.1.2.0.md)<br>_A natural geographic area covering a single depositional system._
* **master-data--Field** &mdash; [osdu:wks:master-data--Field:1.1.0](../master-data/Field.1.1.0.md)<br>_A mineral deposit that has been exploited for commercial purposes._
* **master-data--GeometricTargetSet** &mdash; [osdu:wks:master-data--GeometricTargetSet:1.1.0](../master-data/GeometricTargetSet.1.1.0.md)<br>_Targets (in the geometrical point of view) for a drilling plan_
* **master-data--Play** &mdash; [osdu:wks:master-data--Play:1.1.0](../master-data/Play.1.1.0.md)<br>_A named area that likely contains a combination of certain geological factors making it prospective for mineral exploration. It is often considered to be a set of prospects with a common set of characteristics._
* **master-data--Prospect** &mdash; [osdu:wks:master-data--Prospect:1.1.0](../master-data/Prospect.1.1.0.md)<br>_A named area or location, likely containing commercial deposits of a mineral, that is a candidate for extraction.  This normally means a candidate drilling location.._
* **master-data--ReferenceLevel** &mdash; [osdu:wks:master-data--ReferenceLevel:1.1.0](../master-data/ReferenceLevel.1.1.0.md)<br>_A reference level or horizontal reference surface, which can be re-used by many other entities. The area of use is indicated by data.SpatialLocation - as a polygon or as a point if used in context of a Well or Wellbore._
* **master-data--Reservoir** &mdash; [osdu:wks:master-data--Reservoir:0.0.0](../master-data/Reservoir.0.0.0.md)<br>_Preliminary placeholder for the Reservoir schema._
* **master-data--Reservoir** &mdash; [osdu:wks:master-data--Reservoir:1.0.0](../master-data/Reservoir.1.0.0.md)<br>_A reservoir is a subsurface rock formation which 1) is a volume of porous and permeable rock and 2) contains an individual and separate natural accumulation of moveable fluids that are confined by impermeable rock formations. Fluids may be produced from a reservoir and injected into a reservoir for increased recovery, storage or disposal._
* **master-data--ReservoirSegment** &mdash; [osdu:wks:master-data--ReservoirSegment:0.0.0](../master-data/ReservoirSegment.0.0.0.md)<br>_Preliminary placeholder for the ReservoirSegment schema._
* **master-data--ReservoirSegment** &mdash; [osdu:wks:master-data--ReservoirSegment:1.0.0](../master-data/ReservoirSegment.1.0.0.md)<br>_A reservoir segment is an earth volume within a reservoir (e.g., reservoir zone, reservoir pattern, subsidence bowl, drainage region of one or more wells, etc.). Each reservoir segment is a unique and spatially non-overlapping part of a reservoir.A comprehensive set of Segments can be built with a PersistedCollection._
* **master-data--Risk** &mdash; [osdu:wks:master-data--Risk:1.2.0](../master-data/Risk.1.2.0.md)<br>_The exposure to the possibility of loss, injury, or other adverse or unwelcome circumstance; a chance or situation involving such a possibility. For example, the possible loss, injury, or other adverse or unwelcome circumstance encountered during the run of a drilling program or a single drilling string run._
* **reference-data--PropertyType** &mdash; [osdu:wks:reference-data--PropertyType:1.0.0](../reference-data/PropertyType.1.0.0.md)<br>_PropertyType is part of Energistics PWLS 3, which defines a detailed hierarchy of properties linked to the Energistics UnitQuantity/UnitOfMeasure._
* **reference-data--UnitOfMeasure** &mdash; [osdu:wks:reference-data--UnitOfMeasure:1.0.0](../reference-data/UnitOfMeasure.1.0.0.md)<br>_Used to describe the unit of measures._
* **reference-data--UnitOfMeasureConfiguration** &mdash; [osdu:wks:reference-data--UnitOfMeasureConfiguration:1.0.0](../reference-data/UnitOfMeasureConfiguration.1.0.0.md)<br>_A UnitOfMeasure configuration allowing to associate preferred units and default units to specific UnitQuantity values. UnitQuantity provides the full list of units, UnitOfMeasureConfiguration scopes the lists to a domain's/app's/user's requirements._
* **reference-data--UnitQuantity** &mdash; [osdu:wks:reference-data--UnitQuantity:1.0.0](../reference-data/UnitQuantity.1.0.0.md)<br>_A single unit quantity class representing a superclass of mutually comparable quantity kinds. The class may or may not represent a recognized quantity kind (i.e., it may logically be abstract).  Quantities of the same class will have the same quantity dimension.  However, quantities of the same dimension are not necessarily of the same class. The term "unit quantity class" is intended to have the same general  meaning as the term "kind of quantity" as defined by the  "International vocabulary of meteorology - Basic and general concepts and associated terms (VIM)" (JCGM 200:2008) https://www.bipm.org/utils/common/documents/jcgm/JCGM_200_2012.pdf._
* **work-product-component--Activity** &mdash; [osdu:wks:work-product-component--Activity:1.4.0](../work-product-component/Activity.1.4.0.md)<br>_Instance of a given activity_
* **work-product-component--DataQuality** &mdash; [osdu:wks:work-product-component--DataQuality:1.3.0](../work-product-component/DataQuality.1.3.0.md)<br>_This is used to store result from a run of Data Quality Metric Evaluation engine. Captures summary information, such as which Business rule-set(s) and rule(s) have been used, when this was run and by whom. Detailed result (such as which rule failed, for which meta data item and what was offending value causing the rule to fail) is meant to be made available in a file that is linked to this work-product component. Through Lineage Assertion, this can relate to the entities which were used for the run of Evaluation engine, such as a collection of wells whose meta data were inspected by using a set of rules._
* **work-product-component--DataQuality** &mdash; [osdu:wks:work-product-component--DataQuality:2.0.0](../work-product-component/DataQuality.2.0.0.md)<br>_This is used to store the result from a run of a Data Quality Metric Evaluation engine. Captures summary information, such as which rule-set(s) and rule(s) have been used, when this was run and by whom. Detailed results may be associated with a dataset._
* **work-product-component--WellLog** &mdash; [osdu:wks:work-product-component--WellLog:1.4.0](../work-product-component/WellLog.1.4.0.md)<br>_A well log is a data type that correlates a particular measurement or multiple measurements in a wellbore against depth and/or time within that wellbore. When plotted visually, well logs are typically long line graphs (called "curves") but may sometimes be discrete points or intervals. This schema object is intended for digital well logs, not raster log files or raster calibration files, but may be used for the latter in the absence of a defined OSDU schema for these use cases._
* **work-product-component--WellboreIntervalSet** &mdash; [osdu:wks:work-product-component--WellboreIntervalSet:1.2.0](../work-product-component/WellboreIntervalSet.1.2.0.md)<br>_Define the geologic unit (including stratigraphic units) or fluid intervals along the wellbore, independent or based on markers  (defined in one or several WellboreMarkerSets)._
* **work-product-component--WellboreMarkerSet** &mdash; [osdu:wks:work-product-component--WellboreMarkerSet:1.4.0](../work-product-component/WellboreMarkerSet.1.4.0.md)<br>_Wellbore Markers identify the depth in a wellbore, measured below a reference elevation, at which a person or an automated process identifies a noteworthy observation, which is usually a change in the rock that intersects that wellbore. Formation Marker data includes attributes/properties that put these depths in context. Formation Markers are sometimes known as picks or formation tops._

[Back to TOC](#TOC)

---