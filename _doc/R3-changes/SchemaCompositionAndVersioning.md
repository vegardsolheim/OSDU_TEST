# Schema Versioning
## Goals
1. Schema definitions must be able to evolve. Applications depend on stable 
   schema definitions just like applications depend on stable, yet evolving APIs.
   The concept of [Semantic Versioning](https://semver.org/) has been widely 
   adopted. Schema definitions can become part of API contracts (i.e. payloads, 
   which are sent to and received from 
   [REST methods](https://en.wikipedia.org/wiki/Representational_state_transfer):
    * _Given a version number `MAJOR.MINOR.PATCH`, increment the:_
       * _`MAJOR` version when you make incompatible API **or schema** changes,_
       * _`MINOR` version when you add functionality **or contents** in a backwards compatible manner, and_
       * _`PATCH` version when you make backwards compatible bug fixes **or documentation/decoration changes**._

1. APIs and schemas of multiple versions must be able to coexist. 
   This is to support the transition and data migration.
   
## Implementation and Conventions
1. **Implementation:** The semantic version number is included in the 
   schema file names to enable
   * parallel versions for the same entity type, and
   * selective inclusion of (abstract) schema fragments. 
1. **Conventions** 
   1. Major versions are always _**created**_ as new schema files.
   1. Minor changes, i.e. additional, non-required properties, _**can**_ be
      implemented by _**renaming**_ the schema file to the next minor 
      version number.
   1. Patch numbers _**are not used**_ in OSDU schema definition and 
      set to `0`. The use of patch numbers is left to the registration
      during deployments.
      
 # Schema Composition `$ref`
Schema composition is achieved by the use of the `$ref` keyword. 
* OSDU schema fragments are located in the 
  [Authoring/abstract](../../Authoring/abstract) folder and replicated in
  [Generated/abstract](../../Generated/abstract) folder.
* OSDU schema fragments are included by relative file reference, e.g. <br> 
  `"$ref": "../abstract/AbstractWPCGroupType.1.0.0.json"`

# Schema Identity `$id`
A schema `$id` needs to be an URI 
([uniform resource locator](https://en.wikipedia.org/wiki/Uniform_Resource_Identifier)).

Previously there were two URLs in use:
* `https://schema.osdu.opengroup.org/json/swps/..`
* `https://schema.osdu.opengroup.org/json/smds/..`

The `smds` term was associated with reference-data and master-data while `swps`
appeared with work-product and wor-product-component schemas. `sdms` and 
`swps` do not add any value given the group-type, thus the terms are dropped 
from the `$id`.

# Changes to the E-R Folder
* The [README.md](../../E-R/README.md) lists all versioned schemas alphabetically.
* The group-type sub-folders contain only the markdown documentations.
* The generated plantUML graphs and png images are moved a level down to
  avoid cluttering, see [_diagrams](../../E-R/_diagrams).