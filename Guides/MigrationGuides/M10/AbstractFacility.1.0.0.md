[[_TOC_]]

# Indexing Hint Changes

M10 changes the indexing hints for [`osdu:wks:AbstractFacility:1.0.0`](../../../E-R/abstract/AbstractFacility.1.0.0.md):

* `data.FacilityStates[]` changes from `flattened` to `nested` for betters scoped search responses.
* `data.FacilityEvents[]` changes from `flattened` to `nested` for betters scoped search responses.

# Migration

In order to become effective, the records including the `AbstractFacility` fragment must be re-indexed.

## Entities to be Re-indexed

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Included by | [Well.1.0.0](../../../E-R/master-data/Well.1.0.0.md) | allOf | one |  |
| Included by | [Wellbore.1.0.0](../../../E-R/master-data/Wellbore.1.0.0.md) | allOf | one |  |

# Links

* [Back to Milestone](README.md)
* [Back to Migration Guides](../README.md)
* [Back to Guides](../../README.md)