## Table of Contents

[[_TOC_]]

# Object Identities
## Storage Fundamentals
OSDU records in the core Storage service are identified by the system property `id`,
[see AbstractSystemProperties.1.0.0.json](../../Authoring/abstract/AbstractSystemProperties.1.0.0.json#L8).
`id` was previously known as `ResourceID`.
The Storage service requires the `id` to match a particular pattern. 
At the time of documentation the implementation did not yet match the 
presented pattern, see [issue 26](https://community.opengroup.org/osdu/platform/system/storage/-/issues/26)
and [issue 27](https://community.opengroup.org/osdu/platform/system/storage/-/issues/27). 
The actual implementation is found here:
[link to source code](https://community.opengroup.org/osdu/platform/system/lib/core/os-core-common/-/blob/master/src/main/java/org/opengroup/osdu/core/common/model/storage/validation/ValidationDoc.java#L25)
and may not yet reflect the expression required by issue 26.
```regexp
^[\w\-\.]+:[\w\-\.]+:[\w\-\.\:\%]+$
```
``` 
with the following structure
- namespace:EntityType:unique-id
where 
- namespace:  alphanumeric partition identifier or namespace; may include _.- 
              This is intended to be globally unique identifier for a OSDU platform instance. 
- EntityType: alphanumeric entity type identifier; may include _.-
- unique-id:  unique object identifier; alphanumeric identifier may include _.-:%
```

The structure of a record is defined by the system property `kind`,
[see AbstractSystemProperties.1.0.0.json](../../Authoring/abstract/AbstractSystemProperties.1.0.0.json#L15).
`kind` acts as schema identifier (previously known as `ResourceTypeID`). 
The schema for the `kind` can be resolved by the Core Schema Service. 

## OSDU Usage Rules/Recommendations

EntityType schemas defined by OSDU use a `group-type`. the following `group-type`s are in use:
* `master-data`, see [glossary](#master-data)
  * The unique-id part of the `id` is considered "defined by the business" and generally supplied to the platform.<br>
    Example assuming the UWI/API number is used as business id:<br>
    `namespace:master-data--Wellbore:42245-32103-0200` 
* `reference-data`, see [glossary](#reference-data)
  * The unique-id part of the `id` is considered the reference value code.<br>
    Example of the US Dollar Currency reference data record:<br>
    `namespace:reference-data--Currency:USD`
* `work-product` , see [glossary](#work-product)
  * The unique-id part of the `id` is generally system assigned. Example:<br>
    `namespace:work-product--WorkProduct:a0855f68-f8ff-485e-a307-318a20a3deed--1a29d1eb-391a-4da8-8c3a-58bd9f88fab6`
* `work-product-component`, see [glossary](#work-product-component)
  * The unique-id part of the `id` is generally system assigned. However, there are many cases where an ensemble
   of interrelated records already come with unique identifiers, e.g. Energistics WITSML, RESQ; in such cases 
   the unique-id can be provided programmatically. Example:<br>
   `namespace:work-product-component--SeismicTraceData:GOM-WG2015-XX-1ada150c-74c5-41e7-8dde-c2796b238276`
* `datset`, see [glossary](#dataset)
  * The unique-id part of the `id` is generally system assigned. Example:<br>
    `namespace:dataset--FileCollection.SEG-SEGY-Rev0:82264865-1447-4817-8464-a6b03ce2617a`

# Object Relationships

The purpose of the schema is to communicate expectations about relationships, or more 
precisely, the type or kind of the related records. This section describes how this is 
achieved and in turn how schema consumers can decode the expectations of the schema
authors.

## Relationships in the OSDU Schema

Relationships are expressed via string properties or arrays where the items are declared
as string type. The value contains the `id` of the referenced record, followed by a colon, 
and an optional record version number.

OSDU well-known schemas (canonical schemas) only refer to canonical schemas. The 
relation definition in the schema exploits the `id` convention as described in 
[OSDU Usage Rules/Recommendations](#osdu-usage-rulesrecommendations). Effectively
there are two ways to specify a target record:

* to latest versions: <br> `unique-id:` <br> using a trailing colon after the `id`.
  Example: <br>
  `"namespace:master-data/Seismic3DInterpretationSurvey:GulfOfMexico2020Block123:"`
* to an explicit version: <br> `unique-id:version-number` <br> the `id` is 
  followed by the exact `version` number. Example: <br>
  `"namespace:file/File-SEG-SEGY-Rev0:eba9adc4-f274-4cea-9df8-abc9916bb4fd:1605860768554777"`

**Note:** _At the moment the Storage Service does not offer an endpoint, which
resolves the relationship value directly. Currently, the value has to be decomposed
into `id` and `version`. This can be achieved by splitting the relationship value 
by the colon separator:_ 
* _If the last string section is a long integer number, this is the version. 
  the Storage endpoint `GET /records/{id}/{version}` Get record version is used;_ 
* _else if the last string section is empty, this Storage 
  endpoint is used: `GET /records/{id}` Get record_ 
* _else - the reference is malformed: error._

The schema can enforce certain target `id`s through a regex `pattern`. This 
regex pattern must be compatible with the constraints set by the Storage Service, 
see [Storage Fundamentals](#storage-fundamentals). The following sections explain 
the exact definition of relationships in the OSDU schemas.

### Authoring Schemas

The OSDU schema defines relationships as `type` string with a `pattern` identifying 
the target `id`. Example from the 
[Authoring/work-product-component/PPFGDataset.1.0.0](../../Authoring/work-product-component/PPFGDataset.1.0.0.json#L22):

```json
{
  "WellboreID": {
    "type": "string",
    "pattern": "^[\\w\\-\\.]+:master-data\\-\\-Wellbore:[\\w\\-\\.\\:\\%]+:[0-9]*$",
    "description": "ID from the Wellbore where the PPFG Work Product Component was recorded"
  }
}
``` 

### Generated Schemas

During the schema composition, the schemas in the Generated folders are decorated with 
the extension property `x-osdu-relationship`. This is to disambiguate string properties
with pattern definitions other than relationships, URLs, email addresses, ISO country 
codes, etc.

Schema consumers can easily determine, which string properties are expected to contain
references to other entities (`x-osdu-relationship` present) and what kinds they refer to.

#### Simple Target `kind` Definition

In the above `WellboreID` example both GroupType and EntityType are
specified to identify a particular kind relationship target type. 
[See example in schema](../../Generated/work-product-component/PPFGDataset.1.0.0.json#L172).

```json
{
  "WellboreID": {
    "type": "string",
    "pattern": "^[\\w\\-\\.]+:master-data\\-\\-Wellbore:[\\w\\-\\.\\:\\%]+:[0-9]*$",
    "description": "ID from the Wellbore where the PPFG Work Product Component was recorded",
    "x-osdu-relationship": [
      {
        "GroupType": "master-data",
        "EntityType": "Wellbore"
      }
    ]
  }
}
``` 

#### Multiple Target `kind` definitions

It is possible to define target types by `GroupType` and/or by `EntityType`. Relationships
from [Collection](../../Authoring/data-collection/DataCollection.1.0.0.json#L13) would list
a number of group-types, see below. 
[See example in schema](../../Generated/data-collection/DataCollection.1.0.0.json#L155).

```json
{
  "Resources": {
    "description": "List of Resources",
    "type": "array",
    "items": {
      "type": "string",
      "pattern": "^[\\w\\-\\.]+:(?:work-product(?:-component)?|data-collection)\\-\\-[\\w\\-\\.]+:[\\w\\-\\.\\:\\%]+:[0-9]*$",
      "x-osdu-relationship": [
        {"GroupType":  "work-product"},
        {"GroupType":  "work-product-component"},
        {"GroupType":  "data-collection"}
      ]
    }
  }
}
```

#### Target `kind` with Version Constraint

In future schemas it is possible to require a minimum schema version (=`kind`), e.g. 
`Wellbore:2`. There is no example yet.

```json
{
  "WellboreID": {
    "type": "string",
    "pattern": "^[\\w\\-\\.]+:master-data\\-\\-Wellbore:[\\w\\-\\.\\:\\%]+:[0-9]*$",
    "description": "ID from the Wellbore where the PPFG Work Product Component was recorded",
    "x-osdu-relationship": [
      {
        "GroupType": "master-data",
        "EntityType": "Wellbore:2"
      }
    ]
  }
}
```

In this case the property value must refer to a record with kind at least 
major version 2 or higher, e.g. `osdu:wks:Wellbore:3.1.2`.


# Glossary
This is taken from the 
[Schema_ Usage Guide](https://gitlab.opengroup.org/osdu/subcommittees/data-def/docs/-/blob/master/Design%20Documents/Schema_Usage_Guide.pdf):

##	Master Data

When applied to OSDU group types, the term master must not be confused with conventional uses of the term in the industry.  It is not the same as mastering or golden or other such meanings.  Here, master data refers to the information about business objects that we manage in the OSDU record catalog.  These objects tend to be real-world things with natural identifiers.  The function of the schema entity is to collect information about the real-world things so they can be tracked and related to digital objects and which provide the context for the digital objects.  This leads to some characteristics:
* The objects are typically created by a company’s business processes.  The catalog of objects grows steadily over time.
* The id can be created separately from the OSDU platform
* A single version of its truth is desired.  While there may be different understandings about the properties of the
 master object in different source systems, there is only one truth and business processes are established to try to reconcile those differences.  When a single version of truth has been established, the object is referred to as a well known entity.
* Business processes operate on the object over time and may change its properties.  This means that the object is
 versioned while its identity remains the same.
* The objects tend to be physical (e.g. wellbore, oil field) or business activities (e.g. seismic acquisition).

##	Reference Data

Reference data are objects which are similar to master data, but their existence is more static than master data.  Like master data, they provide context to our digital objects, but we are less interested in tracking their properties and more interested in just knowing and standardizing their name.  They tend to refer to concepts that exist outside a company’s business processes.  They have these characteristics:
* The catalog of objects grows very slowly
* They are often “type” concepts
* Their names and identities are often dictated by entities outside the company, such as standards organizations

##	Dataset

The dataset group type has a few example types defined as e.g. [File.Generic](../../E-R/dataset/File.Generic.1.0.0.md).
It is expected that
 there are many specialized schemas for specific file types, e.g. a file schema for seismic files like 
 `operator:SEG:FileCollection.SEG-Y-R2-ProducerX:1.0.0`.
  It is metadata about digital files.  It does not describe the
 business content of the file, only the computer science aspects of the string of bytes that get stored on a computer system.  A key characteristic about files is
* They are immutable.  The underlying binary file is not updated or replaced.  Only new file objects are created.

##	Work Product Component

Work product components are metadata about the logical concept some might call a data set.  Unlike File, work product components describe the business content of a File.  A work product component may describe a set of Files when the individual files are not meant to stand on their own but have information about a single logical concept spread across more than one file.  An example would be a seismic trace data set that separates its headers from the traces into two or more separate files.  These are some of the characteristics of work product components:
* They are typically the output of a business object which is master data.  They may be measurements or observations
 from that business object, or derivatives and interpretations of those original outputs.  Note: files are described by work product components, not master data.  Any file related to a master data object is just that – a relation, not the master data itself.  That is why master data never have their own files.
* As metadata about digital objects, copies and derivatives can be created at will, making identification arbitrary
.  That is, there is not a natural identifier that exists outside the digital world and concepts like GUID are better suited for identification.
* Along with File, work product components are immutable in the sense that if any of the business content is changed
, it is a new work product component, with a new identity.
* A work product component may be versioned if contextual metadata is changed.  Differentiated from the business
 content, contextual metadata are properties that describe how the work product component exists in the platform relative to other objects.  Concepts like status, purpose, or relationship may change without causing a new work product component to be formed.  Rather, the work product component may be versioned and the underlying file remains as is.
* The meaning of well known entity takes on a different sense compared to master data.  Since there is no single
 version of truth for work product components, well known entity designates a work product component that is preferred over similar objects.  This is the case when the object has been through some assurance process that allows it to be labeled as superior.
* Work product components have Artefacts.  These are Files that may be created as part of the ingestion process to
 expand on the original in some helpful way.  Examples are OCR renderings or thumbnail images.  Since these are post-load additions based on the original file, other renderings may be added later without causing a newly identified work product component to be created.  Of course, since all records are immutable, a new version of the work product component record is created.

##	Work Product

A work product is a set of work product components brought to the data platform together for ingestion.  This set may comprise different entity types and with different genesis.  What ties them together is only that they have been delivered together for ingestion.  A close analogy in the physical world is “shipment.”  This entity is helpful for audit purposes and for preventing orphans when business relationships are missing.  There is only one entity type, Work Product. 
