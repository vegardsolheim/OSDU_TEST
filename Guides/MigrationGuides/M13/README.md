# Milestone 13 Migration

## HoleSection:1.1.0

HoleSection was extended by a `VerticalMeasurement` property, [individual migration page](HoleSection.1.0.0.md).

## SeismicTraceData:1.2.0

In case existing SeismicTraceData belong to a time-lapse sequence, the records can be improved to be assigned to a
TimeSeries object. Details in the [individual migration page](SeismicTraceData.1.1.0.md).

## VerticalMeasurementType:1.0.1

OSDU adopted the PPDM description for `VerticalMeasurementType`; the description (decoration) change required a patch
version increment for the schema (1.0.**1**), the schema properties are not changed.

PPDM introduces a set of clean definitions and Code styles. The previous OSDU values, which used abbreviations as Code
were deprecated and superseding values indicated. If operators want to migrate to the PPDM reference values a migration
is required, which is presented in the [individual migration page](VerticalMeasurementType.1.0.0.md).

---

# Links

* [Back to Migration Guides](../README.md)
* [Back to Guides](../../README.md)
