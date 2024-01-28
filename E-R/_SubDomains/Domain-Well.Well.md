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
* **master-data--GeoPoliticalEntity** &mdash; [osdu:wks:master-data--GeoPoliticalEntity:1.1.0](../master-data/GeoPoliticalEntity.1.1.0.md)<br>_A named geographical area which is defined and administered by an official entity._
* **master-data--Play** &mdash; [osdu:wks:master-data--Play:1.1.0](../master-data/Play.1.1.0.md)<br>_A named area that likely contains a combination of certain geological factors making it prospective for mineral exploration. It is often considered to be a set of prospects with a common set of characteristics._
* **master-data--Prospect** &mdash; [osdu:wks:master-data--Prospect:1.1.0](../master-data/Prospect.1.1.0.md)<br>_A named area or location, likely containing commercial deposits of a mineral, that is a candidate for extraction.  This normally means a candidate drilling location.._
* **master-data--ReferenceLevel** &mdash; [osdu:wks:master-data--ReferenceLevel:1.1.0](../master-data/ReferenceLevel.1.1.0.md)<br>_A reference level or horizontal reference surface, which can be re-used by many other entities. The area of use is indicated by data.SpatialLocation - as a polygon or as a point if used in context of a Well or Wellbore._
* **master-data--Reservoir** &mdash; [osdu:wks:master-data--Reservoir:0.0.0](../master-data/Reservoir.0.0.0.md)<br>_Preliminary placeholder for the Reservoir schema._
* **master-data--Reservoir** &mdash; [osdu:wks:master-data--Reservoir:1.2.0](../master-data/Reservoir.1.2.0.md)<br>_A reservoir is a subsurface rock formation which 1) is a volume of porous and permeable rock and 2) contains an individual and separate natural accumulation of moveable fluids that are confined by impermeable rock formations. Fluids may be produced from a reservoir and injected into a reservoir for increased recovery, storage or disposal._
* **master-data--ReservoirSegment** &mdash; [osdu:wks:master-data--ReservoirSegment:0.0.0](../master-data/ReservoirSegment.0.0.0.md)<br>_Preliminary placeholder for the ReservoirSegment schema._
* **master-data--ReservoirSegment** &mdash; [osdu:wks:master-data--ReservoirSegment:1.1.0](../master-data/ReservoirSegment.1.1.0.md)<br>_A reservoir segment is an earth volume within a reservoir (e.g., reservoir zone, reservoir pattern, subsidence bowl, drainage region of one or more wells, etc.). Each reservoir segment is a unique and spatially non-overlapping part of a reservoir.A comprehensive set of Segments can be built with a PersistedCollection._
* **master-data--Risk** &mdash; [osdu:wks:master-data--Risk:1.2.0](../master-data/Risk.1.2.0.md)<br>_The exposure to the possibility of loss, injury, or other adverse or unwelcome circumstance; a chance or situation involving such a possibility. For example, the possible loss, injury, or other adverse or unwelcome circumstance encountered during the run of a drilling program or a single drilling string run._
* **master-data--WellLicense** &mdash; [osdu:wks:master-data--WellLicense:1.0.0](../master-data/WellLicense.1.0.0.md)<br>_The relationship between a well license and the geographic or geopolitical areas that contain this license provides useful insight into which legislation may be relevant, what environmental controls may be in place, what citizens require notification and more.  This subset primarily provides a place to describe the intersections between the license and areas._
* **reference-data--CoordinateReferenceSystem** &mdash; [osdu:wks:reference-data--CoordinateReferenceSystem:1.1.0](../reference-data/CoordinateReferenceSystem.1.1.0.md)<br>_Used to describe any kind of coordinate reference system. The type is identified by CoordinateReferenceSystemType (used by the system) and Kind facing the end-user. The Code is according to OSDU standard a string, the EPSG standard number is available via the CodeAsNumber property. Description carries EPSG's Remark. AttributionAuthority carries EPSG's DataSource. AliasNames carry the EPSG Alias contents._
* **reference-data--CoordinateTransformation** &mdash; [osdu:wks:reference-data--CoordinateTransformation:1.1.0](../reference-data/CoordinateTransformation.1.1.0.md)<br>_Used to describe a coordinate operation between two geodetic CRSs. The type is identified by CoordinateTransformationType (used by the system) and Kind facing the end-user. The Code is according to OSDU standard a string, the EPSG standard number is available via the CodeAsNumber property. Description carries EPSG's Remark. AttributionAuthority carries EPSG's DataSource. AliasNames carry the EPSG Alias contents._
* **reference-data--PropertyType** &mdash; [osdu:wks:reference-data--PropertyType:1.0.0](../reference-data/PropertyType.1.0.0.md)<br>_PropertyType is part of Energistics PWLS 3, which defines a detailed hierarchy of properties linked to the Energistics UnitQuantity/UnitOfMeasure._
* **reference-data--UnitOfMeasure** &mdash; [osdu:wks:reference-data--UnitOfMeasure:1.0.0](../reference-data/UnitOfMeasure.1.0.0.md)<br>_Used to describe the unit of measures._
* **reference-data--UnitOfMeasureConfiguration** &mdash; [osdu:wks:reference-data--UnitOfMeasureConfiguration:1.0.0](../reference-data/UnitOfMeasureConfiguration.1.0.0.md)<br>_A UnitOfMeasure configuration allowing to associate preferred units and default units to specific UnitQuantity values. UnitQuantity provides the full list of units, UnitOfMeasureConfiguration scopes the lists to a domain's/app's/user's requirements._
* **reference-data--UnitQuantity** &mdash; [osdu:wks:reference-data--UnitQuantity:1.0.0](../reference-data/UnitQuantity.1.0.0.md)<br>_A single unit quantity class representing a superclass of mutually comparable quantity kinds. The class may or may not represent a recognized quantity kind (i.e., it may logically be abstract).  Quantities of the same class will have the same quantity dimension.  However, quantities of the same dimension are not necessarily of the same class. The term "unit quantity class" is intended to have the same general  meaning as the term "kind of quantity" as defined by the  "International vocabulary of meteorology - Basic and general concepts and associated terms (VIM)" (JCGM 200:2008) https://www.bipm.org/utils/common/documents/jcgm/JCGM_200_2012.pdf._
* **work-product-component--Activity** &mdash; [osdu:wks:work-product-component--Activity:1.4.0](../work-product-component/Activity.1.4.0.md)<br>_Instance of a given activity_
* **work-product-component--DataQuality** &mdash; [osdu:wks:work-product-component--DataQuality:1.3.0](../work-product-component/DataQuality.1.3.0.md)<br>_This is used to store result from a run of Data Quality Metric Evaluation engine. Captures summary information, such as which Business rule-set(s) and rule(s) have been used, when this was run and by whom. Detailed result (such as which rule failed, for which meta data item and what was offending value causing the rule to fail) is meant to be made available in a file that is linked to this work-product component. Through Lineage Assertion, this can relate to the entities which were used for the run of Evaluation engine, such as a collection of wells whose meta data were inspected by using a set of rules._
* **work-product-component--DataQuality** &mdash; [osdu:wks:work-product-component--DataQuality:2.0.0](../work-product-component/DataQuality.2.0.0.md)<br>_This is used to store the result from a run of a Data Quality Metric Evaluation engine. Captures summary information, such as which rule-set(s) and rule(s) have been used, when this was run and by whom. Detailed results may be associated with a dataset._

[Back to TOC](#TOC)

---