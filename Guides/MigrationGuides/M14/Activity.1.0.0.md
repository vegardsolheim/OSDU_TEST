<a name="TOC"></a>

[[_TOC_]]

# Migration to `osdu:wks:work-product-component--Activity:1.1.0`

A new property is added to classify the status of an activity:

| Cumulative Name        | Value Type                                                                           | Description                                                                                                                   | Migration Instructions                                                                                                                                                                                                                     |
|------------------------|--------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| ActivityStatusID       | string, &rarr; [ActivityStatus](../../../E-R/reference-data/ActivityStatus.1.0.0.md) | The relationship to a ActivityStatus reference value record indicating the status, e.g., Planned, InProgress, Completed, etc. | If it can be assumed that all recorded Activity records are in a certain state, e.g. Completed, the migration can set this to the constant. In the general case the status cannot be defaulted and needs to stay unpopulated (=undefined). |
| data.RetrospectiveDone | boolean                                                                              | Boolean indicator whether a Retrospective after completing/abandoning the activity was done.                                  | Generally, the `RetrospectiveDone` state cannot be assumed, therefore, leve the property absent.                                                                                                                                           |

The following state transitions are possible:

![ActivityStatusStates](../../../Guides/Chapters/Illustrations/05/ActivityStatusStates.png)

After the final state `Completed` or `Abandoned` is reached, a retrospective can be carried out and lessons learned can
be recorded. Once the evaluation of the activity or project is finished, the flag `RetrospectiveDone` is set to `true`.


[Back to TOC](#TOC)

---

# Links

* [Back to Milestone](README.md)
* [Back to Migration Guides](../README.md)
* [Back to Guides](../../README.md)
