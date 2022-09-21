[[_TOC_]]

# Migration to `osdu:wks:master-data--ActivityPlan:1.1.0`

For owners and consumers of Activity Plan data, please find below the migration instructions based on changes
from [ActivityPlan.1.0.0](../../../E-R/master-data/ActivityPlan.1.0.0.md)
to [ActivityPlan.1.1.0](../../../E-R/master-data/ActivityPlan.1.1.0.md)

## Deprecated Properties

| Deprecated                                                                                  | Superseded                                                                                  | Superseded Name              | Description                                                                                                                                                                                                                                                           |
|---------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------|------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| partition-id:master-data--ActivityPlan:1.0.0:WellPlanningActivity.PlannedDuration           | partition-id:master-data--ActivityPlan:1.1.0:WellPlanningActivity.EstimatedDuration         | Estimated Duration           | DEPRECATED: PlannedDuration property of type string was replaced with EstimatedDuration property of type number UOM:Time in ActivityPlan1.1.0.  Migrate and use ActivityPlan:1.1.0:WellPlanningActivity.EstimatedDuration for this property.                          |
| partition-id:master-data--ActivityPlan:1.0.0:WellPlanningActivity.ProductiveTimeDuration    | partition-id:master-data--ActivityPlan:1.1.0:WellPlanningActivity.ProductiveTimeDuration    | Productive Time Duration     | DEPRECATED: ProductiveTimeDuration property of type null was replaced with ProductiveTimeDuration property of type number UOM:Time in ActivityPlan1.1.0.  Migrate and use ActivityPlan:1.1.0:WellPlanningActivity.ProductiveTimeDuration for this property.           |
| partition-id:master-data--ActivityPlan:1.0.0:WellPlanningActivity.NonProductiveTimeDuration | partition-id:master-data--ActivityPlan:1.1.0:WellPlanningActivity.NonProductiveTimeDuration | Non Productive Time Duration | DEPRECATED: NonProductiveTimeDuration property of type null was replaced with NonProductiveTimeDuration property of type number UOM:Time in ActivityPlan1.1.0.  Migrate and use ActivityPlan:1.1.0:WellPlanningActivity.NonProductiveTimeDuration  for this property. |




## Application Update

Applications should migrate to Activity Plan v1.1.0 when possible.

# Links

* [Back to Milestone](README.md)
* [Back to Migration Guides](../README.md)
* [Back to Guides](../../README.md)
