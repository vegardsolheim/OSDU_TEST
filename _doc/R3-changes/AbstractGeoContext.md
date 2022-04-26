# AbstractGeoContext

The [AbstractGeoContext](../../Authoring/abstract/AbstractGeoContext.1.0.0.json) structure contains one 
type of specific geographic contexts. These types of geographic context are defined:
* `AbstractGeoPoliticalContext`, 
  ([markdown](../../E-R/reference-data/AbstractGeoPoliticalContext.md), 
  [schema](../../Authoring/abstract/AbstractGeoPoliticalContext.1.0.0.json)), 
  which was previously a nested array item of `GeoContext` property. The 
  `GeoPoliticalEntityTypeID` is renamed to `GeoType`.
* `AbstractGeoBasinContext` 
  ([markdown](../../E-R/reference-data/AbstractGeoBasinContext.md),
  [schema](../../Authoring/abstract/AbstractGeoBasinContext.1.0.0.json)), modelled after
  `AbstractGeoPoliticalContext` using the [BasinType](../../Authoring/reference-data/BasinType.1.0.0.json) as
  `GeoType`.
* `AbstractGeoFieldContext` 
  ([markdown](../../E-R/reference-data/AbstractGeoFieldContext.md), 
  [schema](../../Authoring/abstract/AbstractGeoFieldContext.1.0.0.json)) using a constant
  as `GeoType`.
* `AbstractGeoPlayContext` 
  ([markdown](../../E-R/reference-data/AbstractGeoPlayContext.md),
  [schema](../../Authoring/abstract/AbstractGeoPlayContext.1.0.0.json)), modelled after
  `AbstractGeoPoliticalContext` using the [PlayType](../../Authoring/reference-data/PlayType.1.0.0.json) as
  `GeoType`.
* `AbstractGeoProspectContext` 
  ([markdown](../../E-R/reference-data/AbstractGeoProspectContext.md),
  [schema](../../Authoring/abstract/AbstractGeoProspectContext.1.0.0.json)), modelled after
  `AbstractGeoPoliticalContext` using the [ProspectType](../../Authoring/reference-data/ProspectType.1.0.0.json) as
  `GeoType`.

Entities will have a property `GeoContexts`, which is an array of 
`AbstractGeoContext` items; see also a usage example below.

The slightly obscure naming is intended to group the abstract definitions together 
when alphabetically sorted.

The usage of explicit schema fragments is motivated by 
1. supporting code generators. This way the structures can be referred to by 
   named 'classes' in code and other schemas.
1. The typed GeoPoliticalEntity, Basin, Field, Prospect, Play are **paired** 
   with an appropriate type; this is impossible via patterns - with patterns it
   would be possible to combine a BasinID with a PlayTypeID.

## E-R for `AbstractGeoContext`
![E-R AbstractGeoContext](../../E-R/_diagrams/abstract/AbstractGeoContext.1.0.0.png)

## Usage
The `SeismicTraceData` entity definition
([schema](../../Authoring/work-product-component/SeismicTraceData.1.0.0.json), 
[markdown](../../E-R/work-product-component/SeismicTraceData.1.0.0.md))
has been prepared as example:

```json
{
  "GeoContexts": {
    "description": "List of area names which provide geographic context to the WPC.  This may include multiple types or multiple values of the same type.",
    "type": "array",
    "items": {
      "$ref": "https://schema.osdu.opengroup.org/json/smds/reference-data/AbstractGeoContext/1"
    }
  }
}
``` 

## Indexing
As with other arrays of nested structures, `AbstractGeoContext` is not 
indexer friendly. To support search use cases, the array of structures 
needs to be flattened during indexing.

