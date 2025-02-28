<a name="TOC"></a>**Table of Contents**

[[_TOC_]]

# Subdomain "Catalogs"

**Description:** Universal reference data that is not specific to a particular domain.

* This subdomain belongs to the parent [Generic](Domain-Generic.md).
* Back to [Domain overview](../Domains.md).
* Back to [OSDU Forum Getting Started](https://osduforum.org/getting-started/osdu-data-definition-documentation).

## Types Governed by the "Catalogs" Data Domain

* **reference-data--ChronoStratigraphicScheme** &mdash; [osdu:wks:reference-data--ChronoStratigraphicScheme:1.0.0](../reference-data/ChronoStratigraphicScheme.1.0.0.md)<br>_ChronoStratigraphicScheme defines a scheme, which groups ChronoStratigraphy records into a consistent set. The schemes are associated to well-known publications._
* **reference-data--ChronoStratigraphy** &mdash; [osdu:wks:reference-data--ChronoStratigraphy:1.1.0](../reference-data/ChronoStratigraphy.1.1.0.md)<br>_The reference value type for Chronostratigraphic classification. The purpose of chronostratigraphic classification is to organize systematically the rocks forming the Earth's crust into named units (chronostratigraphic units) that represent intervals of geologic time (geochronologic units) to serve as references in narratives about Earth history including the evolution of life. Records of this kind represent chronostratigraphic units, i.e., bodies of rocks that include all rocks representative of a specific interval of geologic time, and only this time span. Chronostratigraphic units are bounded by isochronous horizons which mark specific moments of geological time. The rank (via data.ChronostratigraphicHierarchy) and relative magnitude of the units in the chronostratigraphic hierarchy are a function of the durations they represent._
* **reference-data--CoordinateReferenceSystem** &mdash; [osdu:wks:reference-data--CoordinateReferenceSystem:1.1.0](../reference-data/CoordinateReferenceSystem.1.1.0.md)<br>_Used to describe any kind of coordinate reference system. The type is identified by CoordinateReferenceSystemType (used by the system) and Kind facing the end-user. The Code is according to OSDU standard a string, the EPSG standard number is available via the CodeAsNumber property. Description carries EPSG's Remark. AttributionAuthority carries EPSG's DataSource. AliasNames carry the EPSG Alias contents._
* **reference-data--CoordinateTransformation** &mdash; [osdu:wks:reference-data--CoordinateTransformation:1.1.0](../reference-data/CoordinateTransformation.1.1.0.md)<br>_Used to describe a coordinate operation between two geodetic CRSs. The type is identified by CoordinateTransformationType (used by the system) and Kind facing the end-user. The Code is according to OSDU standard a string, the EPSG standard number is available via the CodeAsNumber property. Description carries EPSG's Remark. AttributionAuthority carries EPSG's DataSource. AliasNames carry the EPSG Alias contents._
* **reference-data--PropertyType** &mdash; [osdu:wks:reference-data--PropertyType:1.0.0](../reference-data/PropertyType.1.0.0.md)<br>_PropertyType is part of Energistics PWLS 3, which defines a detailed hierarchy of properties linked to the Energistics UnitQuantity/UnitOfMeasure._<br>DDMS: [Reservoir DDMS](https://community.opengroup.org/osdu/platform/domain-data-mgmt-services/reservoir/home/-/blob/main/README.md) DDMS Version 1.1
* **reference-data--UnitOfMeasure** &mdash; [osdu:wks:reference-data--UnitOfMeasure:1.0.0](../reference-data/UnitOfMeasure.1.0.0.md)<br>_Used to describe the unit of measures._
* **reference-data--UnitOfMeasureConfiguration** &mdash; [osdu:wks:reference-data--UnitOfMeasureConfiguration:1.0.0](../reference-data/UnitOfMeasureConfiguration.1.0.0.md)<br>_A UnitOfMeasure configuration allowing to associate preferred units and default units to specific UnitQuantity values. UnitQuantity provides the full list of units, UnitOfMeasureConfiguration scopes the lists to a domain's/app's/user's requirements._
* **reference-data--UnitQuantity** &mdash; [osdu:wks:reference-data--UnitQuantity:1.0.0](../reference-data/UnitQuantity.1.0.0.md)<br>_A single unit quantity class representing a superclass of mutually comparable quantity kinds. The class may or may not represent a recognized quantity kind (i.e., it may logically be abstract).  Quantities of the same class will have the same quantity dimension.  However, quantities of the same dimension are not necessarily of the same class. The term "unit quantity class" is intended to have the same general  meaning as the term "kind of quantity" as defined by the  "International vocabulary of meteorology - Basic and general concepts and associated terms (VIM)" (JCGM 200:2008) https://www.bipm.org/utils/common/documents/jcgm/JCGM_200_2012.pdf._

[Back to TOC](#TOC)

---