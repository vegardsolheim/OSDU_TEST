<a name="TOC"></a>**Table of Contents**

[[_TOC_]]

# Subdomain "Location"

**Description:** Describes the geodetic data (coordinates, datum, projection system) and the definition and data structures for geographically and/or political bounded areas.

* This subdomain belongs to the parent [Generic](Domain-Generic.md).
* Back to [Domain overview](../Domains.md).
* Back to [OSDU Forum Getting Started](https://osduforum.org/getting-started/osdu-data-definition-documentation).

## Types Governed by the "Location" Data Domain

* **master-data--Basin** &mdash; [osdu:wks:master-data--Basin:1.2.0](../master-data/Basin.1.2.0.md)<br>_A natural geographic area covering a single depositional system._
* **master-data--Field** &mdash; [osdu:wks:master-data--Field:1.1.0](../master-data/Field.1.1.0.md)<br>_A mineral deposit that has been exploited for commercial purposes._
* **master-data--GenericFacility** &mdash; [osdu:wks:master-data--GenericFacility:1.0.1](../master-data/GenericFacility.1.0.1.md)<br>_A facility is a grouping of equipment that is located within a specific geographic boundary or site and that is used in the context of energy-related activities such as exploration, extraction, generation, storage, processing, disposal, supply, or transfer. A generic facility identifies a facility that is not defined by a specialized data schema such as Well, Wellbore, StorageFacility , IsolatedInterval, Rig, etc._<br>DDMS: [Rock and Fluid Sample (RAFS) DDMS](https://community.opengroup.org/osdu/platform/domain-data-mgmt-services/rock-and-fluid-sample/rafs-ddms-services/-/blob/main/README.md) v0.28
* **master-data--GenericSite** &mdash; [osdu:wks:master-data--GenericSite:1.1.1](../master-data/GenericSite.1.1.1.md)<br>_A non-facility location that can be used for energy industry related activities, such as the collection of a rock or fluid sample. In contrast with a facility, a generic site is usually a natural location (e.g. beach, oil seep, outcrop, sinkhole), not a man-made structure or a grouping of equipment. It is classified by Site Type._<br>DDMS: [Rock and Fluid Sample (RAFS) DDMS](https://community.opengroup.org/osdu/platform/domain-data-mgmt-services/rock-and-fluid-sample/rafs-ddms-services/-/blob/main/README.md) v0.28
* **master-data--GeoPoliticalEntity** &mdash; [osdu:wks:master-data--GeoPoliticalEntity:1.1.0](../master-data/GeoPoliticalEntity.1.1.0.md)<br>_A named geographical area which is defined and administered by an official entity._
* **master-data--ReferenceLevel** &mdash; [osdu:wks:master-data--ReferenceLevel:1.1.0](../master-data/ReferenceLevel.1.1.0.md)<br>_A reference level or horizontal reference surface, which can be re-used by many other entities. The area of use is indicated by data.SpatialLocation - as a polygon or as a point if used in context of a Well or Wellbore._
* **master-data--StorageFacility** &mdash; [osdu:wks:master-data--StorageFacility:1.2.0](../master-data/StorageFacility.1.2.0.md)<br>_A generic storage facility for e.g., core and rock or fluid samples, seismic tapes, etc._

[Back to TOC](#TOC)

---

## Types Consumed by the "Location" Data Domain

* **reference-data--CoordinateReferenceSystem** &mdash; [osdu:wks:reference-data--CoordinateReferenceSystem:1.2.0](../reference-data/CoordinateReferenceSystem.1.2.0.md)<br>_Used to describe any kind of coordinate reference system. The type is identified by CoordinateReferenceSystemType (used by the system) and Kind facing the end-user. The Code is according to OSDU standard a string, the EPSG standard number is available via the CodeAsNumber property. Description carries EPSG's Remark. AttributionAuthority carries EPSG's DataSource. AliasNames carry the EPSG Alias contents._
* **reference-data--CoordinateTransformation** &mdash; [osdu:wks:reference-data--CoordinateTransformation:1.2.0](../reference-data/CoordinateTransformation.1.2.0.md)<br>_Used to describe a coordinate operation between two geodetic CRSs. The type is identified by CoordinateTransformationType (used by the system) and Kind facing the end-user. The Code is according to OSDU standard a string, the EPSG standard number is available via the CodeAsNumber property. Description carries EPSG's Remark. AttributionAuthority carries EPSG's DataSource. AliasNames carry the EPSG Alias contents._
* **reference-data--UnitOfMeasure** &mdash; [osdu:wks:reference-data--UnitOfMeasure:1.0.0](../reference-data/UnitOfMeasure.1.0.0.md)<br>_Used to describe the unit of measures._

[Back to TOC](#TOC)

---