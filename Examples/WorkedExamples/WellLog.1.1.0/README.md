# Usage of `work-product-component--WellLog:1.1.0`

The example data sets are inspired by a TNO WellLog manifest content taken from
[here](https://gitlab.opengroup.org/osdu/r3-data-loading/-/blob/master/4-instances/TNO/work-products/well%20logs/load_log_1013_akm11_1978_comp_las.json)
. the list of curves has been augmented by hypothetical elapsed time and seismic travel time channels to demonstrate the
new capabilities in WellLog:1.1.0.

# Changes compared to `work-product-component--WellLog:1.0.0`

The purpose of the changes were

1. Clarify dataset versus frame, and the relationship to a WellLog record.
   ![Dataset vs WellLog](WellLogUsage.png)
   A dataset may contain multiple sets of curves. Each set of curves shares a reference, or an index. Such a multi-frame
   dataset causes the creation of multiple `work-product-component--WellLog`  instances. Each has a common reference
   (or index) curve.</br>
   As a consequence multiple `work-product-component--WellLog` refer to the same dataset, e.g. `dataset--File.LAS`
   . </br>
   **New:**
   This is achieved by a `FrameIdentifier` [string property](WellLog.in-depth.json#L78). If the source dataset only
   contains a single frame, the `FrameIdentifier` is omitted.

1. **New:** Introduce a `ReferenceCurveID`, identifying the CurveID, which represents the 'index'. This is typically the
   MD curve.
    1. Example `"ReferenceCurveID": "DEPT"` [depth indexed log](WellLog.in-depth.json#L79)
    1. Example `"ReferenceCurveID": "ETIM"` [elapsed time indexed log](WellLog.in-elapsed-time.json#L87)
    1. Example `"ReferenceCurveID": "TIME"` [seismic time indexed log](WellLog.in-seismic-time.json#L87)

1. Support multiple indexing domains. This is achieved by the **new**
   `SamplingDomainTypeID` property, which refers to
   [WellLogSamplingDomainType](../../../E-R/reference-data/WellLogSamplingDomainType.1.0.0.md)
    1. Example `"SamplingDomainTypeID"` [depth indexed log](WellLog.in-depth.json#L83)
    1. Example `"SamplingDomainTypeID"` [elapsed time indexed log](WellLog.in-elapsed-time.json#L91)
    1. Example `"SamplingDomainTypeID"` [seismic time indexed log](WellLog.in-seismic-time.json#L91)

1. Replace the depth coding by the new flag `IsRegular`.

1. Given a strict sampling, the following properties have been added:</br>
   **new** `SamplingInterval` (only populated for regular sampling `"IsRegular": true`)</br>
   **new** `SamplingStart`</br>
   **new** `SamplingStop`</br>
   The unit context is associated via the meta[] elements, which refer to the property names.
    1. Example sampling [depth indexed log](WellLog.in-depth.json#L82) with
       [unit context](WellLog.in-depth.json#L41)
    1. Example sampling [elapsed time indexed log](WellLog.in-elapsed-time.json#L90) with
       [unit context](WellLog.in-elapsed-time.json#L49)
    1. Example sampling [seismic time indexed log](WellLog.in-seismic-time.json#L88) with
       [unit context](WellLog.in-seismic-time.json#L49)
1. Indicate multiple index candidates via the new `CandidateReferenceCurveIDs` string array, which lists the `CurveID`s,
   which can act as alternative reference or index curves. The hypothetical [example](WellLog.in-depth.json#L87) lists
   all candidates. In simple, single reference or index curve cases the array can be omitted.

1. Special, extra reference points for index values are clarified.
    1. Vertical references for depth measurements are continued to be defined via the
       `VerticalMeasurement` referring to
       [AbstractFacilityVerticalMeasurement](../../../E-R/abstract/AbstractFacilityVerticalMeasurement.1.0.0.md)
       (unchanged). The [example](WellLog.in-depth.json#L64) uses an absolute reference from NAP as used in the TNO
       dataset. </br>
    1. For elapsed times with offset **new** property `ZeroTime`:
       Example [elapsed time indexed log](WellLog.in-elapsed-time.json#L100). The value is given as date time string.
    1. For elapsed times with absolute reference, the `ZeroTime` is omitted. The absolute reference is implied by
       the `WellLogSamplingDomainType`, </br>e.g.
       `"SamplingDomainTypeID": "...WellLogSamplingDomainType:TimePast-1970-01-01:"`.
       The [unit context](WellLog.in-elapsed-time.json#L49) is provided via `meta[]`.
    1. Seismic travel-times require a separated reference where the travel time is zero. The
       **new** `SeismicReferenceDatum` takes this responsibility, represented by
       [AbstractFacilityVerticalMeasurement](../../../E-R/abstract/AbstractFacilityVerticalMeasurement.1.0.0.md). See
       the [example SRD](WellLog.in-seismic-time.json#L74), which places SRD at NAP.

1. Support multi-channel curves like images or value series. The **new**
   Curve property `NumberOfColumns` can carry e.g. the number of columns in an FMI image.
   See [auto-generated example](../../../Examples/work-product-component/WellLog.1.1.0.json#L322).
1. **New** decoration `CompanyID` to allow recording other relationships that those of the `ServiceCompanyID`.

<details>

<summary markdown="span">Depth Indexed Well Log Example Record</summary>

<OsduImportJSON>[Depth Indexed Well Log Example Record](WellLog.in-depth.json)</OsduImportJSON>

</details>

<details>

<summary markdown="span">Elapsed Time Indexed Well Log Example Record</summary>

<OsduImportJSON>[Elapsed Time Indexed Well Log Example Record](WellLog.in-elapsed-time.json)</OsduImportJSON>

</details>

<details>

<summary markdown="span">Seismic Time Indexed Well Log Example Record</summary>

<OsduImportJSON>[Seismic Time Indexed Well Log Example Record](WellLog.in-seismic-time.json)</OsduImportJSON>

</details>

# Deprecations

1. `data.VerticalMeasurementID` duplicate of data.VerticalMeasurement.VerticalReferenceID
1. `data.Curves[].DepthCoding` - moved out of Curves into boolean `data.IsRegular`
