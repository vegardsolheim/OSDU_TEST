<a name="TOC"></a>

[[_TOC_]]

# Seismic Pre-Stack

## Seismic Acquisition Survey Updates

There have been updates to seismic schema to support pre-stack seismic. The updates are :
Seismic Acquisition Survey:
Added arrays Source Configurations and Receiver Configurations. Both are arrays to support multi-source vessel and
receiver vessels. New attributes are added:

### SourceConfiguration:

* VesselName,
* ShotpointSpacing,
* EnergySourceTypeID,
* SourceArrayCount,
* SourceArraySpacing,
* SourceArrayDepth,
* SourceArrayVolume,
* SourceArraySweepFreqMin,
* SourceArraySweepFreqMax,
* SourceArraySweepLength,
* Remarks

### ReceiverConfiguration:

* VesselName,
* CableCount,
* CableLength,
* CableSpacing,
* CableDepth,
* ReceiverTypeID,
* ReceiverCount,
* ReceiverSpacingInterval,
* ReceiverGroupSpacing,
* Remarks

### Deprecated:

These are deprecated in the main body, as they are now in `SourceConfigurations` or `ReceiverConfigurations` arrays:

* ShotpointIncrementDistance,
* EnergySourceTypeID,
* SourceArrayCount,
* SourceArraySeparationDistance,
* CableCount,
* CableLength,
* CableSpacingDistance,
* VesselNames.

For data migration, please see
the [migration guide for SeismicAcquisitionSurvey](../../../Guides/MigrationGuides/M10/SeismicAcquisitionSurvey.1.0.0.md)

[Back to TOC](#TOC)

### Manifest

The Volve acquisition survey manifest shows use of the source and receiver
arrays.   [Volve_acquisition_survey.json](manifests/Volve_acquisition_survey.json)

[Back to TOC](#TOC)

## Seismic Trace Data

### Schema

The [`osdu:wks:work-product-component--SeismicTraceData:1.1.0`](../../../E-R/work-product-component/SeismicTraceData.1.1.0.md)
has added attributes for use with pre-stack. The `GatherTypeID` and `SortOrderID` are specific to pre-stack.

Three arrays have been added to accommodate pre-stack interpretation. These are StackingAngleRanges,
StackingOffsetRanges, and StackingAzimuthRanges are arrays, containing Minimum and Maximum values.

The SeismicTraceData 1.1.0 schema also added values that are used only for post-stack. These are

* StackAngleRangeMax,
* StackAngleRangeMin,
* StackAzimuthRangeMax,
* StackAzimuthRangeMin,
* StackOffsetRangeMax,
* StackOffsetRangeMin.

[Back to TOC](#TOC)

### Manifest - Shot Gathers

The Shot Gathers manifest is used as an example to illustrate a shot gather manifest. The actual shot gathers are not
loaded.

The Volve manifest has the [SeismicGatherType](../../../E-R/reference-data/SeismicGatherType.1.0.0.md) set
to `CommonShot`. The [SeismicTraceSortOrder](../../../E-R/reference-data/SeismicTraceSortOrder.1.0.0.md) is set to
Shot.DetectLine.DetectPoint. (This indicates Traces are sorted by shot number, detect line or cable and detector point
or receiver, depending on land or marine acquisition.)
[Shot_gathers.json](manifests/Shot_gathers.json)

The illustration below shows the live trace outline of the shot gathers with the outline of the post-stack survey
inside. The pre-stack area is extends by 240 bins, which corresponds to 3000 m.

![LiveTraceOutlineVolve.png](Illustrations/LiveTraceOutlineVolve.png)

[Back to TOC](#TOC)

### Manifest - CMP Gathers

This is also a manifest based upon the Volve post-stack volume, but is not associated with an actual volume. The
manifest for CMP gathers has the `GatherTypeID` set to CMP, and the `SortOrderID` set to CMP.AbsoluteOffset. The manifest also
includes a reference to the processing project, and includes the processing parameters.
[CMP_gathers.json](manifests/CMP_gathers.json)

[Back to TOC](#TOC)

### Manifest - Stacked and Migrated Volume

The manifest for the stacked and migrated volume includes a [StackingType](../../../E-R/reference-data/SeismicStackingType.1.0.0.md) 
and a [MigrationType](../../../E-R/reference-data/SeismicMigrationType.1.0.0.md). The processing parameters
include additional steps which include Tau-P filtering, pre-stack depth migration, and then conversion to time.
[stacked_migrated.json](manifests/stacked_migrated.json)

[Back to TOC](#TOC)

### Manifest - Actual Gathers from Volve

The manifest for gathers from Volve is [here](manifests/CIP_prestkZ_PPTime_gathers.json). These gathers were pre-stack
depth-migrated and then converted back to time. The gather type is CIP, Common Image Point. The sorting is set to CMP:
Offset. The gathers are available for testing.

When preparing manifests, the first step is extracting the ebcdic header and trace headers. The header report for the
gathers is [here](manifests/ST0202R08_PZ_PrSDM_CIP_gathers_in_PP_Time.header.txt).

[Back to TOC](#TOC)
