<a name="TOC"></a> Previous Chapter: [5 Provenance](05-Provenance.md)

[[_TOC_]]

# 6 Common Properties

This section describes the properties in [AbstractCommonResources](../../E-R/abstract/AbstractCommonResources.1.0.0.md),
which are included by all storable entities.

The OSDU platform tracks numerous types of objects throughout their lifecycle. At any point in time, users need to know
at which stage the objects are at for different purposes. This has led to the creation of several types of properties.
It is not always obvious which properties serve which purposes. This chapter is designed to clarify the meaning and use
of them.

Note: This discussion has not been validated by actual system behavior or final architectural design. How the platform
code sets and uses these properties may differ from what is stated below.

## 6.1 ResourceCurationStatus

The `data.ResourceCurationStatus` property allows a resource to pass through a curation process during ingestion so that
it can be “worked on”. It currently has states of Created, Curating, and Curated. When in the Curating state, it is on
hold while adequate information is gathered to describe the resource. Property values may be altered during this phase
without causing new versions to be created. When it is sufficiently well-defined, it is passed to the Curated state, at
which time the resource is available for consumption.

Resources with a group type of work-product or work product component have an additional flag called `isExtendedLoad`,
which is in conflict with the use of `resourceCurationStatus`, as stated above. It signifies that the resource is in a
state where it may be updated before completing the ingestion process. These properties need to be reconciled and
checked against the behavior of the platform to see if either or both are actually used and what to settle on.

## 6.2 ResourceLifecycleStatus

The `data.ResourceLifecycleStatus` property describes where in the ingestion process a resource lies. It currently has
states of Loading, Received, Accepted, and Rescinded. When it is Accepted, it is available for consumption. Resources
that are passing through the curation process must be at the Curated stage before being Accepted.

At this time, there is no active property covering all resources to indicate when a resource is available for search
indexing. The `isDiscoverable` property has been modeled only for group types of work product and work product
components. In the future, new properties can be added to better describe the full resource lifecycle status, cover all
group types, and handle discoverability of metadata **versus** underlying files.

## 6.3 ExistenceKind

The `data.ExistenceKind` property explains the status of the resource in the business context, rather than the data
platform view of the two preceding properties. Values have not been finalized, but they will likely be similar to
Proposed, Planned, Active (or Actual), Inactive, and Marked for Disposal. A resource takes on these states depending on
how “real” and usable the data is. Changes may be expected before final release, both in the value list and also in how
the property may apply differently to master data and work product components.

## 6.4 Domain Object Lifecycle Status

Some objects may have lifecycles specific to their role in the business. This lifecycle is more appropriate to master
data as it generally reflects the real-world disposition of a physical entity. A good example is
the [FacilityState](../../E-R/abstract/AbstractFacilityState.1.0.0.md)
in `data.FacilityStates[]` of a well. It refers
to [FacilityStateType](../../E-R/reference-data/FacilityStateType.1.0.0.md)
. Values are currently _Planning_, _Constructing_, _Operating_, _Closing_, _Closed_.

There is overlap between this property class and `data.ExistenceKind`. The difference is that this property class
applies to the physical object while the `data.ExistenceKind` property applies to the data record. This is not a clean
separation and suggests that more work is needed to clarify usage.

## 6.5 Source

`data.Source` – classifies a data object into a bucket useful for data management and readily recognizing a pool of
information; it can indicate data-providing entities like an organization, a data system, an application, or a
combination of them

## 6.6 Technical Assurance

The property was added in M10. `data.TechnicalAssuranceID` describes the record's overall suitability for general business
consumption based on data quality. Clarifications: Since Certified is the highest classification of suitable quality,
any further change or versioning of a Certified record should be carefully considered and justified. If a Technical
Assurance value is not populated then one can assume the data has not been evaluated or its quality is unknown (
=Unevaluated). Technical Assurance values are not intended to be used for the identification of a single "preferred"
or "definitive" record by comparison with other records. 

The `data.TechnicalAssuranceID` value is a relationship to
an [`osdu:wks:reference-data--TechnicalAssuranceType:1.0.0`](../../E-R/reference-data/TechnicalAssuranceType.1.0.0.md).

---

## Links

1. Return to the [Beginning of the Chapter](#TOC)
2. Next Chapter: [7 History Properties](07-HistoryProperties.md)
3. Browse to the [Schema Usage Guide Table of Contents](../README.md)

---
