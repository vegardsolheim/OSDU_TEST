[[_TOC_]]

# Schema Changes
Schema modifications have to be done with great care as schemas can be 
used to generate code and API specifications. Changes may or may not break
clients consuming the schemas.

The solution to this is the concept of [semantic versioning](https://semver.org).
General rules have been defined during the 
[R3 cycle](R3-changes/SchemaCompositionAndVersioning.md) in this summary:
* _Given a version number `MAJOR.MINOR.PATCH`, increment the:_
   * _`MAJOR` version when you make **incompatible schema** changes,_
   * _`MINOR` version when you add functionality **or contents** in a backwards 
     compatible manner, and_
   * _`PATCH` version when you make backwards compatible bug fixes **or documentation/decoration changes**._

# Schema Service

New schemas are registered with the Schema service. The Schema service checks 
the incoming schema definition against the previous minor and/or patch version
should they exist.

## Permitted Changes for PATCH Version Increments

Changes to the values (text) of the following JSON tags:
1. `title`
2. `description`
3. `example`
4. `pattern`
5. `$id`
6. `$comment`
7. any JSON extension tag starting with `x-osdu`, **except `x-osdu-indexing`: changes from `flattened` to `nested` or vice
   versa impact the indexing structure and are considered as a breaking change**.

## Permitted Changes for MINOR Version Increments

In addition to all permitted changes in PATCH versions, the following
actions are permitted:

1. adding properties to existing data and nested structures
1. adding object structures to 
   1. `allOf`,
   2. `anyOf` and
   3. `oneOf` arrays.
    
Explicitly **not permitted** is changing
1. the list of `required` properties
2. the state of `additionalProperties`
3. **`x-osdu-indexing`: changes from `flattened` to `nested` or vice
   versa impact the indexing structure and are considered as a breaking change**.

It is permitted to declare existing properties as deprecated, preferable with 
instructions how to migrate from the previous to the next version. The documentation 
will automatically mark properties with ~~strike-through~~ if the description starts 
with `"DEPRECATED: "`.
    
## Permitted Changes for MAJOR Version Increments

Any changes are permitted, specifically
* removal of properties
* removal of structures in `allOf`, `anyOf`, `oneOf`
* changing the list of `required` properties - **this includes changing the order**
* changing the state of `additionalProperties`.

# Schema Validation App

When running the [OsduSchemaComposer.py](OsduSchemaComposer.md), the schema-validator application is invoked for new
incremental (patch or minor) schema versions. This is to avoid errors or rejections during the registration of new
schemas already in the authoring phase. 

> **Note:** Unfortunately the validation code is not identical to the Schema
service's; this is due to the schema composition policy: in the OSDU Data Definition context we compose schemas
dynamically while the Schema service creates a self-contained schema with all fragments embedded **_before_** running
the schema validation.

The current [_jar/schema-validator.jar](../_jar) has been built with the 
[schema-validator OSDU project](https://gitlab.opengroup.org/osdu/schema-validator/-/tree/master). 
The current jar file matches the 
[commit 686466b5680b99abc6a3af0321634897013c8ce0](https://gitlab.opengroup.org/osdu/schema-validator/-/tree/686466b5680b99abc6a3af0321634897013c8ce0). 

If changes to the schema-validator.jar are required, the code in the 
[schema-validator project](https://gitlab.opengroup.org/osdu/schema-validator/-/tree/master)
must be changed and the artefact, the self-contained jar-file has to the re-built. After rebuilding the
schema-validator.jar, the file must be copied into the [_jar folder](../_jar) and committed into this project.
