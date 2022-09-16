[[_TOC_]]   

# Domain Specific Extensions

## Goal 1: "Slim Entities"

It is our goal to keep the shared context  
* relevant to everybody (=domain independent)
* unambiguous

## Goal 2: "Agile Domains"

Domains must be empowered to promote change for the benefit of the domain without impacting 
all other domains. As a consequence schema must be split into,
* a shared context for interoperability, and
* a bounded, domain specific context for the domain.

# Side-Car Pattern for Schemas

The shared context is captured by the 'main', domain-independent entities as schema 
definition. Bounded context by a domain is added by a side-car schema. The side-car 
entity extension refers to the shared context by `id`. This is illustrated in the 
following diagram:

![Domain Specific Extensions using Side-Car Schemas](../Guides/Chapters/Illustrations/90-Appendix/DomainSpecificExtensions.png)

The center column shows the shared context. Generic discoverability is provided via
platform services like Search and GIS.

Domain specific extensions are defined by the domains independently. Such extensions can 
use domain driven language, which may be ambiguous outside the bounded domain context.

Often domains create their own Domain Data Management Services (DDMS). Such services
understand the composition of shared and bounded contexts and can shield applications 
and users from the complexity of the side-car record implementations. This means that 
the DDMSs can return the combination of the bounded and shared contexts on queries.

## Declaration of Domain Specific Extensions

Side-car entities are declared in the **Group Type** selector. 

![ProposalWorkbookSideCar.png](_illustrations/ProposalWorkbookSideCar.png)

This marks the schema as a side-car type and takes the first property holding a 
relationship to mean the entity this side-car is extending.

![ProposalWorkbookRelationship1.png](_illustrations/ProposalWorkbookRelationship1.png)

## Documentation/Visualization
The schema definition following the example above will then contain the following
extra extension-tag:

```json
{
  "x-osdu-side-car-type-to": [
    {
      "GroupType": "master-data",
      "EntityType": "Well"
    }
  ]
}
```

Some side-car relationships may identify many target types - `work-product-component--DataQuality`
is one example. Therefore, the `"x-osdu-side-car-type-to"` tag value is an array. The 
schema for the value of `"x-osdu-side-car-type-to"` is identical to the `"x-osdu-relationship"` 
value.

The side-car entity documentation for entity types associated to a specific 
entity type will then contain the following text:

![SideCarReport1.png](_illustrations/SideCarReport1.png)

Below another side-car example, which extends a number of different target
entity types, in this case the DataQuality side-car type:

![SideCarReport2.png](_illustrations/SideCarReport2.png)

In the Usage section of the shared entity, the side-car entities will be 
reported like this:

![SideCarUsageReport.png](_illustrations/SideCarUsageReport.png)

The side-car relationships are annotated with

```text
[Side-Car relationship via]
      <PropertyName>
```
where `<PropertyName>` contains the name of the relationship establishing the 
side-car.