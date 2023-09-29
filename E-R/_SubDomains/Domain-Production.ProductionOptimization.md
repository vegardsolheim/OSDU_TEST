<a name="TOC"></a>**Table of Contents**

[[_TOC_]]

# Subdomain "Production Optimization"

**Description:** Production optimization focuses on arranging of all forms of material or energy production in a manner that balances efficiency, cost & profits through proper planning and scheduling and operations.

* This subdomain belongs to the parent [Production](Domain-Production.md).
* Back to [Domain overview](../Domains.md).
* Back to [OSDU Forum Getting Started](https://osduforum.org/getting-started/osdu-data-definition-documentation).

## Types Consumed by the "Production Optimization" Data Domain

* **master-data--IsolatedInterval** &mdash; [osdu:wks:master-data--IsolatedInterval:1.2.0](../master-data/IsolatedInterval.1.2.0.md)<br>_A hydraulic/pressure isolated interval in one or more Wellbores that functions to produce or inject fluids. The isolated interval must be capable of isolating a fluid flow for continuous measurement._
* **master-data--PerforationInterval** &mdash; [osdu:wks:master-data--PerforationInterval:1.1.0](../master-data/PerforationInterval.1.1.0.md)<br>_A Perforation Interval is associated to a Perforation Job. An interval is the Top & Base depth range that a specific Perforating Gun suite was fired in unison to produce Openings. An interval should be created for each Gun suite fired. A interval should also be created for a specific Tubing Punch firing also._
* **master-data--Reservoir** &mdash; [osdu:wks:master-data--Reservoir:0.0.0](../master-data/Reservoir.0.0.0.md)<br>_Preliminary placeholder for the Reservoir schema._
* **master-data--Reservoir** &mdash; [osdu:wks:master-data--Reservoir:1.0.0](../master-data/Reservoir.1.0.0.md)<br>_A reservoir is a subsurface rock formation which 1) is a volume of porous and permeable rock and 2) contains an individual and separate natural accumulation of moveable fluids that are confined by impermeable rock formations. Fluids may be produced from a reservoir and injected into a reservoir for increased recovery, storage or disposal._
* **master-data--ReservoirSegment** &mdash; [osdu:wks:master-data--ReservoirSegment:0.0.0](../master-data/ReservoirSegment.0.0.0.md)<br>_Preliminary placeholder for the ReservoirSegment schema._
* **master-data--ReservoirSegment** &mdash; [osdu:wks:master-data--ReservoirSegment:1.0.0](../master-data/ReservoirSegment.1.0.0.md)<br>_A reservoir segment is an earth volume within a reservoir (e.g., reservoir zone, reservoir pattern, subsidence bowl, drainage region of one or more wells, etc.). Each reservoir segment is a unique and spatially non-overlapping part of a reservoir.A comprehensive set of Segments can be built with a PersistedCollection._
* **master-data--Risk** &mdash; [osdu:wks:master-data--Risk:1.2.0](../master-data/Risk.1.2.0.md)<br>_The exposure to the possibility of loss, injury, or other adverse or unwelcome circumstance; a chance or situation involving such a possibility. For example, the possible loss, injury, or other adverse or unwelcome circumstance encountered during the run of a drilling program or a single drilling string run._
* **master-data--Well** &mdash; [osdu:wks:master-data--Well:1.3.0](../master-data/Well.1.3.0.md)<br>_The origin of a set of wellbores._
* **master-data--Wellbore** &mdash; [osdu:wks:master-data--Wellbore:1.5.0](../master-data/Wellbore.1.5.0.md)<br>_A hole in the ground extending from a point at the earth's surface to the maximum point of penetration._
* **master-data--WellboreOpening** &mdash; [osdu:wks:master-data--WellboreOpening:1.2.0](../master-data/WellboreOpening.1.2.0.md)<br>_A measured depth range within a Wellbore that is constructed to put the Wellbore annulus in contact with one or more stratigraphic zones for the purpose of injection, production or service. WellboreOpening interval ranges are always stratigraphically aligned, regardless of type._
* **work-product-component--Activity** &mdash; [osdu:wks:work-product-component--Activity:1.4.0](../work-product-component/Activity.1.4.0.md)<br>_Instance of a given activity_
* **work-product-component--DataQuality** &mdash; [osdu:wks:work-product-component--DataQuality:1.3.0](../work-product-component/DataQuality.1.3.0.md)<br>_This is used to store result from a run of Data Quality Metric Evaluation engine. Captures summary information, such as which Business rule-set(s) and rule(s) have been used, when this was run and by whom. Detailed result (such as which rule failed, for which meta data item and what was offending value causing the rule to fail) is meant to be made available in a file that is linked to this work-product component. Through Lineage Assertion, this can relate to the entities which were used for the run of Evaluation engine, such as a collection of wells whose meta data were inspected by using a set of rules._
* **work-product-component--DataQuality** &mdash; [osdu:wks:work-product-component--DataQuality:2.0.0](../work-product-component/DataQuality.2.0.0.md)<br>_This is used to store the result from a run of a Data Quality Metric Evaluation engine. Captures summary information, such as which rule-set(s) and rule(s) have been used, when this was run and by whom. Detailed results may be associated with a dataset._
* **work-product-component--ReservoirCompartmentInterpretation** &mdash; [osdu:wks:work-product-component--ReservoirCompartmentInterpretation:1.2.0](../work-product-component/ReservoirCompartmentInterpretation.1.2.0.md)<br>_A portion of a reservoir rock which is differentiated laterally from other portions of the same reservoir stratum. This differentiation could be due to being in a different fault block or a different channel or other stratigraphic or structural aspect. A reservoir compartment may or may not be in contact with other reservoir compartments._
* **work-product-component--ReservoirEstimatedVolumes** &mdash; [osdu:wks:work-product-component--ReservoirEstimatedVolumes:1.0.0](../work-product-component/ReservoirEstimatedVolumes.1.0.0.md)<br>_Details on hydrocarbons estimated in place or estimated ultimate technical recoverables at some reservoir entity level. The scope is given by the related ParentObjectID, which is either a Field, Reservoir or ReservoirSegment._
* **work-product-component--ReservoirModelScenario** &mdash; [osdu:wks:work-product-component--ReservoirModelScenario:1.0.0](../work-product-component/ReservoirModelScenario.1.0.0.md)<br>_Represents a comprehensive set of objects – aiming to represent a specific model hypothesis from a real studied reservoir context_

[Back to TOC](#TOC)

---