<a name="TOC"></a> Previous Chapter: [5 Provenance](05-Provenance.md)

[[_TOC_]]

# 6 Common Properties

This section describes the properties, which are common for all storable records. There are two types of common
properties:

* System Properties or root-level properties, the schema fragment representing the system properties
  is [AbstractSystemProperties](../../E-R/abstract/AbstractSystemProperties.1.0.0.md).
* The second group of common properties are included in the data block
  via [AbstractCommonResources](../../E-R/abstract/AbstractCommonResources.1.0.0.md), which are included by all storable
  entities.

## 6.1 System Properties

The root-level schema is fixed. No additional properties can be added at the root level.

### 6.1.1 Record `id`

The system property `id` is the unique record identifier, independent of different versions. The format consists of
three elements separated by a colon `:`

1. The partition-id or namespace.
2. The entity type identifier, see part 3 of `kind`, see `kind` below.
3. The unique object identifier, typically a UUID or optionally a natural key records with the group-type reference-data
   or master-data.

Example: `"partition-id:work-product-component--WellLog:16461acd-687c-421f-ae08-8628cf7d25ad"`

the Storage API does not require the `id` to be populated in the `PUT /records` request. In such a case the system
assigns a unique `id`. This feature is exploited in the case of surrogate keys in manifest records.

For references to the Storage Service, please refer to [Appendix A.2 OSDU System Services](90-References.md#appendix-a2-osdu-system-services).

### 6.1.2 Record `kind`

This is a required property. The kind declares the schema, to which the record is expected to conform to. The indexer
will use this schema reference to determine, which properties to index. The `kind` is the schema `id`, which is resolved
by the Schema service. A failure to resolve the kind will cause the indexer to fail; no properties in the data block
will be searchable.

The `kind`, or schema id, consists of four parts separated by a colon `:`

1. The schema authority or namespace for `SHARED` schemas, or, the partition-id for `INTERNAL` schemas, which are in
   partition scope only. OSDU canonical schemas use `osdu` as authority. These schemas are bootstrapped as `SHARED`
   schemas and therefore expected to be present in all OSDU deployments.
2. A source or purpose identifier - for the OSDU canonical schemas the code `wks` for well-known-schema is used.
3. The entity type identifier, for example `master-data--GeoPoliticalEntity`. OSDU schemas combine the group-type and
   entity type names, separated by a double-dash `--` separator. This part of the kind appears in the `id` as second
   part, see above. The entity type identifier is used to constrain the target object types in relationships (via a
   regular expression value associated with the `pattern` JSON schema keyword in the schema definition).
4. The semantic version number of the schema. This is a three-part number separated by dots `.`. See also the 
   [semantic version website](https://semver.org).

For references to the Schema Service, please refer to [Appendix A.2 OSDU System Services](90-References.md#appendix-a2-osdu-system-services).

### 6.1.3 Record `version`

The record `version` is a long integer, which is set by the system on record creation or update. The version changes if
any changes to the `data` block are made using Storage `PUT /records`. The version number passed to the PUT request is 
ignored. Using the Storage PATCH API may keep the version `unchanged`.

### 6.1.4 Record `data` Block

The real business content of the record is carried in the `data`. Each schema will contain property definitions specific
to the business object in question. See the [schema documentation](../../E-R/README.md) for further details.

### 6.1.5 Access Control List `acl`

The access control list is a mandatory system property. The usage is described in
the [Storage Service Tutorial](https://community.opengroup.org/osdu/platform/system/storage/-/blob/master/docs/tutorial/StorageService.md#record-structure)
.

The Storage `PATCH` API enables the modification of the `acl` without changing the record version number. For
details, see
the [Storage Service tutorial](https://community.opengroup.org/osdu/platform/system/storage/-/blob/master/docs/tutorial/StorageService.md#patch-api)
.

### 6.1.6 Legal context

Another mandatory root property is `legal` containing the so-called legal tags. These tags are owned by
the [Compliance Service](https://community.opengroup.org/osdu/platform/security-and-compliance/legal/-/blob/master/docs/tutorial/ComplianceService.md)
and bundle a number of legal properties like country of origin, export classification, contract information, potential
expiration dates, and more.

The `legal.status` property is populated by the system and ignored on Storage `PUT`.

The Storage `PATCH` API enables the modification of the legal tags without changing the record version number. For
details, see
the [Storage Service tutorial](https://community.opengroup.org/osdu/platform/system/storage/-/blob/master/docs/tutorial/StorageService.md#patch-api)
.

### 6.1.7 Record Dates and Users

The following properties are set by the system and describe the record version's creation/modification date and users:

* `createTime` - _Timestamp of the time at which initial version of this OSDU resource object was created. Set by the
  System. The value is a combined date-time string in ISO-8601 given in UTC._
* `createUser` - _The user reference, which created the first version of this resource object. Set by the System._
* `modifyTime` - _Timestamp of the time at which this version of the OSDU resource object was created. Set by the
  System. The value is a combined date-time string in ISO-8601 given in UTC._
* `modifyUser` - _The user reference, which created this version of this resource object. Set by the System._

### 6.1.8 Record `ancestry`

This optional system property is relevant for derivatives, i.e. records, which are not directly ingested. The list of
exact `object_id:version_number` determine the sources, from which the current record is derived and therefore is
required to inherit the legal tags. The description for `ancestry.parents[]` reads as follows: 
> _An array of none, one or many entity references
of 'direct parents' in the data platform, which mark the current record as a derivative. In contrast to other
relationships, the source record version is required. During record creation or update the ancestry.parents[]
relationships are used to collect the legal tags from the sources and aggregate them in the legal.legaltags[] array. As
a consequence, should e.g., one or more of the legal tags of the source data expire, the access to the derivatives is
also terminated. For details, see ComplianceService tutorial, 'Creating derivative Records'._

### 6.1.9 Record `tags`

The `tags` property can hold a simple dictionary of string values. Dictionary keys are of type string as well.
The `tags` dictionary is indexed and available for queries through the Search service.

The Storage `PATCH` API enables the modification of the `tags` without changing the record version number. For
details, see
the [Storage Service tutorial](https://community.opengroup.org/osdu/platform/system/storage/-/blob/master/docs/tutorial/StorageService.md#patch-api)
.

The `tags` dictionary values are **_not supposed_** to contain data, which should be located in the `data` block and
cause record version updates if values change. Instead, the dictionary should be used for data management purposes only.
Values are not constrained by OSDU.

### 6.1.10 Frame of Reference `meta[]`

This block defines the unit context of numeric property fields, date and date-time formats for date or time strings. The
meta[] member structure is defined by the [AbstractMetaItem](../../E-R/abstract/AbstractMetaItem.1.0.0.md). Details
about how this works is described in chapter [4 Frame of Reference](04-FrameOfReference.md)

## 6.2 Abstract Common Resources

The OSDU platform tracks numerous types of objects throughout their lifecycle. At any point in time, users need to know
at which stage the objects are at for different purposes. This has led to the creation of several types of properties.
It is not always obvious which properties serve which purposes. This chapter is designed to clarify the meaning and use
of them. The properties are located in the `data` block and thus any change will imply creating a new record version.
All properties in this section are optional and OSDU does not mandate usage. Operators may however define their own
rules.

### 6.2.1 ResourceCurationStatus

The `data.ResourceCurationStatus` property allows a resource to pass through a curation process during ingestion so that
it can be “worked on”. It currently has states of Created, Curating, and Curated. When in the Curating state, it is on
hold while adequate information is gathered to describe the resource. Property values may be altered during this phase
without causing new versions to be created. When it is sufficiently well-defined, it is passed to the Curated state, at
which time the resource is available for consumption.

Resources with a group type of work-product or work product component have an additional flag called `isExtendedLoad`,
which is in conflict with the use of `resourceCurationStatus`, as stated above. It signifies that the resource is in a
state where it may be updated before completing the ingestion process. These properties need to be reconciled and
checked against the behavior of the platform to see if either or both are actually used and what to settle on.

### 6.2.2 ResourceLifecycleStatus

The `data.ResourceLifecycleStatus` property describes where in the ingestion process a resource lies. It currently has
states of Loading, Received, Accepted, and Rescinded. When it is Accepted, it is available for consumption. Resources
that are passing through the curation process must be at the Curated stage before being Accepted.

At this time, there is no active property covering all resources to indicate when a resource is available for search
indexing. The `isDiscoverable` property has been modeled only for group types of work product and work product
components. In the future, new properties can be added to better describe the full resource lifecycle status, cover all
group types, and handle discoverability of metadata **versus** underlying files.

### 6.2.3 ExistenceKind

The `data.ExistenceKind` property explains the status of the resource in the business context, rather than the data
platform view of the two preceding properties. Values have not been finalized, but they will likely be similar to
Proposed, Planned, Active (or Actual), Inactive, and Marked for Disposal. A resource takes on these states depending on
how “real” and usable the data is. Changes may be expected before final release, both in the value list and also in how
the property may apply differently to master data and work product components.

### 6.2.4 Domain Object Lifecycle Status

Some objects may have lifecycles specific to their role in the business. This lifecycle is more appropriate to master
data as it generally reflects the real-world disposition of a physical entity. A good example is
the [FacilityState](../../E-R/abstract/AbstractFacilityState.1.0.0.md)
in `data.FacilityStates[]` of a well. It refers
to [FacilityStateType](../../E-R/reference-data/FacilityStateType.1.0.0.md)
. Values are currently _Planning_, _Constructing_, _Operating_, _Closing_, _Closed_.

There is overlap between this property class and `data.ExistenceKind`. The difference is that this property class
applies to the physical object while the `data.ExistenceKind` property applies to the data record. This is not a clean
separation and suggests that more work is needed to clarify usage.

### 6.2.5 Source

`data.Source` – classifies a data object into a bucket useful for data management and readily recognizing a pool of
information; it can indicate data-providing entities like an organization, a data system, an application, or a
combination of them

### 6.2.6 Technical Assurance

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
