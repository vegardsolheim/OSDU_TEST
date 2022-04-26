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
1. `description`
1. `example`
1. `pattern`
1. `$id`
1. `$comment`
1. any JSON extension tag starting with `x-osdu`, **except `x-osdu-indexing`, which is generally regarded as a breaking change**.

## Permitted Changes for MINOR Version Increments

In addition to all permitted changes in PATCH versions, the following
actions are permitted:

1. adding properties to existing data and nested structures
1. adding object structures to 
   1. `allOf` arrays and
   1. `oneOf` arrays.
    
Explicitly not permitted is changing
1. the list of `required` properties
1. the state of `additionalProperties`.

It is permitted to declare existing properties as deprecated, preferable with 
instructions how to migrate from the previous to the next version. The documentation 
will automatically mark properties with ~~strike-through~~ if the description starts 
with `"DEPRECATED: "`.
    
## Permitted Changes for MAJOR Version Increments

Any changes are permitted, specifically
* removal of properties
* removal of structures in `allOf`, `oneOf`
* changing the list of `required` properties
* changing the state of `additionalProperties`.
