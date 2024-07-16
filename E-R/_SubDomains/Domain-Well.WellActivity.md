<a name="TOC"></a>**Table of Contents**

[[_TOC_]]

# Subdomain "Well Activity"

**Description:** An operation performed on a well to accomplish a predetermined objective. This may be as short as a few hours in duration, or may last several days, weeks or even months. It will have one or more associated daily Operations Reports, and may have other associated data as well.

* This subdomain belongs to the parent [Well](Domain-Well.md).
* Back to [Domain overview](../Domains.md).
* Back to [OSDU Forum Getting Started](https://osduforum.org/getting-started/osdu-data-definition-documentation).

## Types Governed by the "Well Activity" Data Domain

* **master-data--ActivityPlan** &mdash; [osdu:wks:master-data--ActivityPlan:1.2.0](../master-data/ActivityPlan.1.2.0.md)<br>_Information about a series of well-planning activities._
* **master-data--BHARun** &mdash; [osdu:wks:master-data--BHARun:1.2.0](../master-data/BHARun.1.2.0.md)<br>_A single bottom hole assembly run. This represents the period beginning when the BHA enters the hole until it leaves the hole._
* **master-data--PerforationJob** &mdash; [osdu:wks:master-data--PerforationJob:1.2.0](../master-data/PerforationJob.1.2.0.md)<br>_A Perforation Job describes an activity performed on a well for the purpose of firing perforation guns or puncher inside Casing, Liner or Tubing to create a flow path between the reservoir outside the pipe and the production annulus within the pipe. A Squeeze job is a remedial effort performed to create a temporary flow path to allow cement to be pumped outside the casing to repair the annular seal. Perf Intervals result in the creation of equivalent Wellbore Openings where they are managed as part of the Completion. A Squeeze job would not result in creation of Wellbore Openings as these are temporary to better seal that interval._
* **master-data--RigUtilization** &mdash; [osdu:wks:master-data--RigUtilization:1.1.0](../master-data/RigUtilization.1.1.0.md)<br>_The utilization of a rig during the drilling phase of a section_
* **master-data--WellActivity** &mdash; [osdu:wks:master-data--WellActivity:1.2.0](../master-data/WellActivity.1.2.0.md)<br>_A Well Activity is a operation performed on a well to accomplish a predetermined objective. This may be as short as a few hours in duration, or may last several days, weeks or even months. It will have one or more associated daily Operations Reports, and may have other associated data as well._
* **master-data--WellActivityProgram** &mdash; [osdu:wks:master-data--WellActivityProgram:1.1.0](../master-data/WellActivityProgram.1.1.0.md)<br>_A complete description of an Activity Program for a unique or a set of Well(s) and/or Wellbore(s)_
* **master-data--WellBarrierElementTest** &mdash; [osdu:wks:master-data--WellBarrierElementTest:1.2.0](../master-data/WellBarrierElementTest.1.2.0.md)<br>_Describes a complete sequence to test for the Well Integrity_
* **work-product-component--CementJob** &mdash; [osdu:wks:work-product-component--CementJob:1.2.0](../work-product-component/CementJob.1.2.0.md)<br>_An actual single cement job post-job report/description/summary._
* **work-product-component--FormationIntegrityTest** &mdash; [osdu:wks:work-product-component--FormationIntegrityTest:1.2.0](../work-product-component/FormationIntegrityTest.1.2.0.md)<br>_A downhole pressure test performed in open hole to measure formation strength._
* **work-product-component--StimulationJob** &mdash; [osdu:wks:work-product-component--StimulationJob:1.0.0](../work-product-component/StimulationJob.1.0.0.md)<br>_Parent object for all the information for one Frac / Stimulation Job within a Well/Wellbore. A Stimulation Job can be associated to one or more Stimulation Stages with each Stage having one or more Job Steps._
* **work-product-component--StimulationStage** &mdash; [osdu:wks:work-product-component--StimulationStage:1.0.0](../work-product-component/StimulationStage.1.0.0.md)<br>_A Stage treated during a Stimulation Job._
* **work-product-component--WellFluidsReport** &mdash; [osdu:wks:work-product-component--WellFluidsReport:2.0.0](../work-product-component/WellFluidsReport.2.0.0.md)<br>_Used to capture an analysis of the drilling mud, completion fluid or other fluids pumped during well construction. Printed snapshots, e.g. PDF files, are captured via data.Artefacts[]._
* **work-product-component--WellMAASP** &mdash; [osdu:wks:work-product-component--WellMAASP:1.0.0](../work-product-component/WellMAASP.1.0.0.md)<br>_Calculated Maximum Allowable Annulus Surface Pressures for a set of Wellhead Annuli appropriate for a specific timeframe of the well to support Well integrity Annular pressure management._
* **work-product-component--WellOperationsReport** &mdash; [osdu:wks:work-product-component--WellOperationsReport:2.0.0](../work-product-component/WellOperationsReport.2.0.0.md)<br>_A standard report of all drilling, completion or well work events conducted on a well during a given period, usually a 24-hour day, not necessarily aligned with the local time zone._

[Back to TOC](#TOC)

---

## Types Consumed by the "Well Activity" Data Domain

* **master-data--CollaborationProject** &mdash; [osdu:wks:master-data--CollaborationProject:1.0.0](../master-data/CollaborationProject.1.0.0.md)<br>_The context for a collaboration project, a multi-user collaboration space, also known as "system of engagement" with references to data in the "system of record"._
* **master-data--Coring** &mdash; [osdu:wks:master-data--Coring:1.1.0](../master-data/Coring.1.1.0.md)<br>_The activity of acquiring a core from within a wellbore. The two predominant types are by drilling, or by sidewall. In drilling a cylindrical sample of rock is collected using a core bit in conjunction with a core barrel and core catcher. Sidewall cores are taken from the side of the borehole, usually by a wireline tool. Sidewall cores may be taken using percussion or mechanical drilling._
* **master-data--GeoPoliticalEntity** &mdash; [osdu:wks:master-data--GeoPoliticalEntity:1.1.0](../master-data/GeoPoliticalEntity.1.1.0.md)<br>_A named geographical area which is defined and administered by an official entity._
* **master-data--ReferenceLevel** &mdash; [osdu:wks:master-data--ReferenceLevel:1.1.0](../master-data/ReferenceLevel.1.1.0.md)<br>_A reference level or horizontal reference surface, which can be re-used by many other entities. The area of use is indicated by data.SpatialLocation - as a polygon or as a point if used in context of a Well or Wellbore._
* **master-data--Rig** &mdash; [osdu:wks:master-data--Rig:1.2.0](../master-data/Rig.1.2.0.md)<br>_Definition of a drilling rig._
* **master-data--Risk** &mdash; [osdu:wks:master-data--Risk:1.2.0](../master-data/Risk.1.2.0.md)<br>_The exposure to the possibility of loss, injury, or other adverse or unwelcome circumstance; a chance or situation involving such a possibility. For example, the possible loss, injury, or other adverse or unwelcome circumstance encountered during the run of a drilling program or a single drilling string run._
* **master-data--Well** &mdash; [osdu:wks:master-data--Well:1.4.0](../master-data/Well.1.4.0.md)<br>_The origin of a set of wellbores._
* **reference-data--PropertyType** &mdash; [osdu:wks:reference-data--PropertyType:1.0.0](../reference-data/PropertyType.1.0.0.md)<br>_PropertyType is part of Energistics PWLS 3, which defines a detailed hierarchy of properties linked to the Energistics UnitQuantity/UnitOfMeasure._
* **reference-data--UnitOfMeasure** &mdash; [osdu:wks:reference-data--UnitOfMeasure:1.0.0](../reference-data/UnitOfMeasure.1.0.0.md)<br>_Used to describe the unit of measures._
* **reference-data--UnitOfMeasureConfiguration** &mdash; [osdu:wks:reference-data--UnitOfMeasureConfiguration:1.0.0](../reference-data/UnitOfMeasureConfiguration.1.0.0.md)<br>_A UnitOfMeasure configuration allowing to associate preferred units and default units to specific UnitQuantity values. UnitQuantity provides the full list of units, UnitOfMeasureConfiguration scopes the lists to a domain's/app's/user's requirements._
* **reference-data--UnitQuantity** &mdash; [osdu:wks:reference-data--UnitQuantity:1.0.0](../reference-data/UnitQuantity.1.0.0.md)<br>_A single unit quantity class representing a superclass of mutually comparable quantity kinds. The class may or may not represent a recognized quantity kind (i.e., it may logically be abstract).  Quantities of the same class will have the same quantity dimension.  However, quantities of the same dimension are not necessarily of the same class. The term "unit quantity class" is intended to have the same general  meaning as the term "kind of quantity" as defined by the  "International vocabulary of meteorology - Basic and general concepts and associated terms (VIM)" (JCGM 200:2008) https://www.bipm.org/utils/common/documents/jcgm/JCGM_200_2012.pdf._
* **work-product-component--Activity** &mdash; [osdu:wks:work-product-component--Activity:1.4.0](../work-product-component/Activity.1.4.0.md)<br>_Instance of a given activity_
* **work-product-component--CollaborationProjectCollection** &mdash; [osdu:wks:work-product-component--CollaborationProjectCollection:1.0.0](../work-product-component/CollaborationProjectCollection.1.0.0.md)<br>_A collection of data references used in context of a CollaborationProject, often describing the content of a "system of engagement"._
* **work-product-component--DataQuality** &mdash; [osdu:wks:work-product-component--DataQuality:1.3.0](../work-product-component/DataQuality.1.3.0.md)<br>_This is used to store result from a run of Data Quality Metric Evaluation engine. Captures summary information, such as which Business rule-set(s) and rule(s) have been used, when this was run and by whom. Detailed result (such as which rule failed, for which meta data item and what was offending value causing the rule to fail) is meant to be made available in a file that is linked to this work-product component. Through Lineage Assertion, this can relate to the entities which were used for the run of Evaluation engine, such as a collection of wells whose meta data were inspected by using a set of rules._
* **work-product-component--DataQuality** &mdash; [osdu:wks:work-product-component--DataQuality:2.0.0](../work-product-component/DataQuality.2.0.0.md)<br>_This is used to store the result from a run of a Data Quality Metric Evaluation engine. Captures summary information, such as which rule-set(s) and rule(s) have been used, when this was run and by whom. Detailed results may be associated with a dataset._

[Back to TOC](#TOC)

---