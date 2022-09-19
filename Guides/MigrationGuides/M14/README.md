# Milestone 14 Migration

## PPDM reference-data Updates

The following schemas have been patched with changed descriptions triggering an incremented patch version 1.0.**1**.
The schema changes are of decorative nature. The values are now sourced from PPDM. PPDM introduces a set of clean 
definitions and Code styles. The previous OSDU values, which often used inconsistent Code style, were deprecated and 
superseding values indicated. If operators want to migrate to the PPDM reference values a migration is required, which 
is presented in the individual migration pages:

1. [SeismicProcessingStageType:1.0.1 Migration](SeismicProcessingStageType.1.0.0.md)
2. [VerticalMeasurementType:1.0.2](VerticalMeasurementType.1.0.1.md) (Schema description changed, no value changes)

# ActivityPlan:1.1.0

Some properties representing time durations have been incorrectly declared as strings in version 1.0.0. These properties
have been deprecated and superseded by properties with different names with type `number` subject to Frame of reference
conversions (time units like days, hours, etc.) if correctly declared in the `meta[]` block.

Detailed migration instructions are listed in the [individual migration page](ActivityPlan.1.0.0.md).

# ConnectedSourceRegistryEntry:1.1.0

ConnectedSourceRegistryEntry:1.1.0 introduces `data.SmtpSchemes[]` for a "_List of SMTP Server schemes available for use in mailing
the detailed eds's report_" and a `data.AirflowStableAPIUrl` specification. Details are listed
in [the individual migration page](ConnectedSourceRegistryEntry.1.0.0.md).

# SeismicTraceData:1.3.0

The free text properties `data.Phase` and `data.Polarity` have been deprecated in favour of reference value lists. More details in the [individual migration page](SeismicTraceData.1.2.0.md).

# RockSampleAnalysis:1.1.0

[RockSampleAnalysis:1.1.0](../../../E-R/work-product-component/RockSampleAnalysis.1.0.0.md) supports additional support for GrainSizeAnalysis in addition to the previously supported RoutineCoreAnalysis. In order to filter search results by analysis type, the migration should consider setting defaults for `data.AnalysisTypeIDs[]`. Details in the migration page [migration page](RockSampleAnalysis.1.0.0.md)

# WellboreMarkerSet:1.2.1

A missing description for a property was added to the schema, which does not change the schema
structure. [No action required](WellboreMarkerSet.1.2.0.md).

---

# Links

* [Back to Migration Guides](../README.md)
* [Back to Guides](../../README.md)
