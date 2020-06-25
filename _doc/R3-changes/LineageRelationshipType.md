[[_TOC_]]

# RelationshipType &rarr; LineageRelationshipType

`LineageAssertions`' enumeration `RelationshipType` has been changed to a reference type 
relationship. The type has scoped down to `LineageRelationshipType` to reflect the special, 
limited application.

#### Description
Used by LineageAssertion to describe the nature of the line of descent of a work product 
component from a prior Resource, such as `DIRECT`, `INDIRECT`, `REFERENCE`.  It is not for 
proximity (number of nodes away), it is not to cover all the relationships in a full 
ontology or graph, and it is not to describe the type of activity that created the 
asserting WPC.  LineageAssertion does not encompass a full provenance, process history, 
or activity model.
 
### Values
Previous values: `PREDECESSOR`, `SOURCE`, or `REFERENCE`.

Value|Old|New Description
---|---|---
Direct|A resource which was used to derive the asserting work product component through a set of processes and transformations.  The prior data type is usually the same as the derived data type.  For example, the input well log used in creating a new log curve.|A resource which was used to derive the asserting work product component through a set of processes and transformations.  The prior data type is usually the same as the derived data type.  For example, the input well log used in creating a new log curve.
Indirect|A resource which was used indirectly to derive the asserting work product component.  The prior data type is usually different from the derived data type.  For example, the velocity model used in migrating a seismic volume.|A resource which was used during the derivation of the asserting work product component to control the process, but is not directly transformed.  The prior data type is usually different from the derived data type.  For example, the velocity model used in migrating a seismic volume, the horizons used to constrain a velocity model.
Reference|A resource which is referred to by the asserting work product component.  The prior data type is not a required ancestor of the asserting object.  For example, a bibliography relative to a published paper.|A resource which captures information about the process to create the asserting work product component, but is not used directly in the process.  The prior data type is not a required ancestor of the asserting object.  For example, a bibliography relative to a published paper, a published paper used as the basis for the processing algorithm, a geologic interpretation used to QC a seismic velocity model.

## Changed Schemas

1. `LineageRelationshipType`
    * [LineageRelationshipType Authoring](../../Authoring/reference-data/LineageRelationshipType.1.0.0.json)
    * [LineageRelationshipType Generated](../../Generated/reference-data/LineageRelationshipType.1.0.0.json)
    * [LineageRelationshipType Documentation](../../E-R/reference-data/LineageRelationshipType.1.0.0.md)
1. `AbstractWorkProductComponent`
    * [AbstractWorkProductComponent Authoring](../../Authoring/abstract/AbstractWorkProductComponent.1.0.0.json)
    * [AbstractWorkProductComponent Generated](../../Generated/abstract/AbstractWorkProductComponent.1.0.0.json)
    * [AbstractWorkProductComponent Documentation](../../E-R/abstract/AbstractWorkProductComponent.1.0.0.md)
1. `WorkProduct`
    * [WorkProduct Authoring](../../Authoring/work-product/WorkProduct.1.0.0.json)
    * [WorkProduct Generated](../../Generated/work-product/WorkProduct.1.0.0.json)
    * [WorkProduct Documentation](../../E-R/work-product/WorkProduct.1.0.0.md)
 
