# Type Catalog
### Goals
1. Deliver a catalog of types describing the *concept* represented by the type. 
   We recognise that the ecosystem can offer multiple representations using
   multiple schemas. A common type indicates that multiple schemas/record instances
   contribute aspects to a an enriched, combined instance if the source records were 
   found to contribute to the same 'well-known entity'. The schema is `type/Type`.
1. Associate a governance organisation (or multiple organizations), which can 
   augment the `Type` catalog record.
1. Provide a list of *natural keys* for a type, if any have been identified.
1. Provide the latest OSDU schema version for the type.
1. For reference value types, which include the 
   [AbstractReferenceType](../../E-R/abstract/AbstractReferenceType.1.0.0.md),
   declare the governance model. There are three defined governance models:
   * `FIXED` - The list of reference values cannot be extended or changed, except 
     by the governing authority/authorities itself.
   * `OPEN` - An initial list of reference values is delivered by OSDU; values provided 
     by OSDU cannot be changed but the list of reference values can be extended by the 
     operators.
   * `LOCAL` - An initial list of reference values *may* by delivered by OSDU; values can 
     be changed, the list of values can be extended or entirely replaced by the 
     operators.
     
### Governance for Reference Value Types
The governance authority and model are determined and set by the OSDU reference data
work group in conjunction with the data definitions, who author the schema.

Through the OsduSchemaComposer script the data are extracted from the schema and 
converted into a Type Catalog. 

The type Catalog provides the governance rules for operators who want to augment the 
reference value 'tables'. The following picture illustrates this:

![Governance for Reference Value Types](ReferenceTypeGovernance.png)   


### Changes to `Type`
`Type.1.0.0` is is extended, see
[schema](../../Generated/type/Type.1.0.0.json) and 
[markdown](../../E-R/type/Type.1.0.0.md).

| R2          | R3                    | Comment                                                                                                                                                                                                                | Addressing<br>Goal No. |
|-------------|-----------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------|
| Description | Description           | Unchanged.                                                                                                                                                                                                             |                        |
| Schema      | Schema                | Type stays `string`. Carries now the expected JSON schema version. Previous meaning unclear.                                                                                                                           |                        |
| RequireKey  | NaturalKeys           | Changed from `boolean`to `string` array. The strings identify the nested property/properties, which act as natural key(s). The sequence is significant.                                                                | 3.                     |
| -           | SchemaID              | The schema id for the OSDU version, the `$id`.                                                                                                                                                                         | 1.                     |
| -           | Name                  | The name of the type, e.g. `Wellbore`                                                                                                                                                                                  | 1.                     |
| -           | SchemaKind            | The latest schema kind as registered with the schema service. The evaluation is based on the semantic version number of the schema.                                                                                    | 4.                     |
| -           | IsReferenceValueType  | The flag indicating that this type is a reference value type.                                                                                                                                                          | 5.                     |
| -           | GovernanceAuthorities | The Authorities (`array`of `string`) governing the contents.                                                                                                                                                           | 2.                     |
| -           | GovernanceModel       | The style of governance (only relevant for IsReferenceValueType==true) - it can be FIXED (content must not be augmented), OPEN (additions and changes allowed) or LOCAL (content is exclusively governed by operator). | 5.                     |

## Tagging in Schemas
Goals 2. (Governance Authorities), 3. (Natural Keys) and 5. (Governance Model)
are achieved by tagging the authoring schemas with custom extension properties:

At top-level schema, for example
```json
  "x-osdu-governance-authorities": [
    "{{NAMESPACE}}:reference-data--OrganisationType:osdu"
  ],
  "x-osdu-governance-model": "FIXED"
```

At property level, i.e. the property representing the natural key:
```json
"Name": {
  "description": "The name of the entity instance.",
  "x-osdu-natural-key": 1,
  "type": "string"
}
```
### Generation of the Type catalog.
The type catalog is created during running the script
[OsduSchemaComposer.py](../OsduSchemaComposer.md). The data collected in
the type catalog is derived from the generated schemas. The output is
presented in a loading manifest `Type.1.0.0.Manifests.json`, which
is placed in the `reference-values` project. The location is defined 
environment variable `REFERENCE_VALUES_REPO`.

# Examples

### Declaration of Governance Authority and Model
There are three examples:
* `BinGridDefinitionMethodType` - an example for `FIXED` <br>
  [authoring schema](../../Authoring/reference-data/BinGridDefinitionMethodType.1.0.0.json),
  [generated schema](../../Generated/reference-data/BinGridDefinitionMethodType.1.0.0.json),
  [markdown](../../E-R/reference-data/BinGridDefinitionMethodType.1.0.0.md)
* `UnitOfMeasure` - an example for `OPEN` and governed by Energistics <br>
  [authoring schema](../../Authoring/reference-data/UnitOfMeasure.1.0.0.json),
  [generated schema](../../Generated/reference-data/UnitOfMeasure.1.0.0.json),
  [markdown](../../E-R/reference-data/UnitOfMeasure.1.0.0.md)
* `UnitQuantity` - an example for `OPEN` and governed by Energistics <br>
  [authoring schema](../../Authoring/reference-data/UnitQuantity.1.0.0.json),
  [generated schema](../../Generated/reference-data/UnitQuantity.1.0.0.json),
  [markdown](../../E-R/reference-data/UnitQuantity.1.0.0.md)

By default, entity types originating from OSDU data definition are
declared to be governed by OSDU.

### Natural Keys
There are two examples:
* `AbstractProject` - declaring `ProjectName` as natural key  <br>
  [authoring schema](../../Authoring/abstract/AbstractProject.1.0.0.json),
  [generated schema](../../Generated/abstract/AbstractProject.1.0.0.json),
  [markdown](../../E-R/abstract/AbstractProject.1.0.0.md)
* `AbstractReferenceType` - declaring `Code` as highest priority and 
  `Name` as second priority key.  <br>
  [authoring schema](../../Authoring/abstract/AbstractReferenceType.1.0.0.json),
  [generated schema](../../Generated/abstract/AbstractReferenceType.1.0.0.json),
  [markdown](../../E-R/abstract/AbstractReferenceType.1.0.0.md)

### Type Catalog
As mentioned above, the loading manifests are stored in
[Type.1.0.0.Manifests.json](https://community.opengroup.org/osdu/data/data-definitions/-/blob/master/ReferenceValues/Manifests/type/Type.1.0.0.Manifests.json) 
published eventually in the [ReferenceTypeManifests Community Mirror](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/ReferenceValues/Manifests/type) folder.

The user-friendly presentation is associated with the `Type` documentation,
see [markdown](../../E-R/type/Type.1.0.0.md).