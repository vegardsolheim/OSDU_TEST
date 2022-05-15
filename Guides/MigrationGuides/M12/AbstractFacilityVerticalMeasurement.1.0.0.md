# Migration and Adoption of `osdu:wks:AbstractFacilityVerticalMeasurement:1.1.0`

[`AbstractFacilityVerticalMeasurement:1.0.0`](../../../E-R/abstract/AbstractFacilityVerticalMeasurement.1.0.0.md) has
been augmented with a new property `VerticalReferenceEntityID`, which indicates where the 
`data.VerticalMeasurements[]` array element with `VerticalReferenceID` is found.

The new property has the following description: _This relationship identifies the alternative entity the
VerticalReferenceID is found in, when not referencing a measurement contained within its own array; for example, a
wellbore referencing a vertical measurement from its parent well._

The relationships are exemplified by the following figure:

![VerticalReferenceEntity](../../Chapters/Illustrations/03/VerticalReferenceEntity.png)

Further guidance is provided in the [Schema Usage Guide](../../Chapters/03-VerticalMeasurements.md#34-recommendations-best-practice).

---

# Links

* [Back to Milestone](README.md)
* [Back to Migration Guides](../README.md)
* [Back to Guides](../../README.md)
