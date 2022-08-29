[[_TOC_]]

# Migration to `osdu:wks:master-data--ActivityPlan:1.1.0`

For owners and consumers of Operations Report data, please find below the migration instructions based on changes
from [ActivityPlan.1.0.0](../../../E-R/master-data/ActivityPlan.1.0.0.md)
to [ActivityPlan.1.1.0](../../../E-R/master-data/ActivityPlan.1.1.0.md)

## Deprecated Properties

|Property|Value Type|Migration Instructions|
|--------|----------|----------------------|
~~WellPlanningActivities->PlannedDuration property~~|~~string~~|In ActivityPlan.1.1.0 EstimatedDuration is numeric with UOM:Time.| 


## Record Migration

Migrate to the new version using a numeric value for Estimated Duration.

## Application Update

Applications should embrace Activity Plan's new version.

# Links

* [Back to Milestone](README.md)
* [Back to Migration Guides](../README.md)
* [Back to Guides](../../README.md)