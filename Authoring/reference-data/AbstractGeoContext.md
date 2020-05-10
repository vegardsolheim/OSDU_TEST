# AbstractGeoContext

The [AbstractGeoContext](AbstractGeoContext.json) structure aggregates none 
or many geographic contexts. A geographic context is one of:
* `AbstractGeoPoliticalContext`, 
  ([markdown](../../E-R/reference-data/AbstractGeoPoliticalContext.md), 
  [schema](AbstractGeoPoliticalContext.json)), 
  which was previously a nested array item of `GeoContext` property. The 
  `GeoPoliticalEntityTypeID` is renamed to `GeoType`.
* `AbstractGeoBasinContext` 
  ([markdown](../../E-R/reference-data/AbstractGeoBasinContext.md)
  [schema](AbstractGeoBasinContext.json)), modelled after
  `AbstractGeoPoliticalContext` using the [BasinType](BasinType.json) as
  `GeoType`.
* `AbstractGeoFieldContext` 
  ([markdown](../../E-R/reference-data/AbstractGeoFieldContext.md), 
  [schema](AbstractGeoFieldContext.json)) using a constant
  as `GeoType`.
  
The obscure naming is intended to group the abstract definitions together 
when alphabetically sorted.

The usage of explicit schema fragments is motivated by supporting code 
generators. This way the structures can be referred to by named 'classes' 
in code and other schemas.

## E-R for `AbstractGeoContext`
![E-R AbstractGeoContext](../../E-R/reference-data/AbstractGeoContext.png)

## Usage
The `SeismicTraceData` entity definition
([schema](../work-product-component/SeismicTraceData.json))
has been prepared as example:
```json
"GeoContext": {
  "description": "List of area names which provide geographic context to the WPC.  This may include multiple types or multiple values of the same type.",
  "$ref": "https://schema.osdu.opengroup.org/json/smds/reference-data/AbstractGeoContext/1"
}
``` 

## Indexing
As with other arrays of nested structures, `AbstractGeoContext` is not 
indexer friendly. To support search use cases, the array of structures 
needs to be flattened during indexing.

