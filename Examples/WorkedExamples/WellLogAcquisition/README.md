# Workflows involving WellLog

To keep WellLog 'slim' the activities of Acquisition and Processing are separated:
* [master-data--WellLogAcquisition](../../../E-R/master-data/WellLogAcquisition.1.0.0.md)
* [work-product-component--WellLogProcessing](../../../E-R/work-product-component/WellLogProcessing.1.0.0.md)


![](./Illustrations/WellLogWorkflow.png)


# Depth Correction as Special WellLogProcessing

Index transformations are a recurring challenge throughout the acquisition, processing and interpretation sequence, in
particular when data acquired in different contexts have to be correlated.

The [work-product-component--DepthCorrectionActivity](../../../E-R/work-product-component/DepthCorrectionActivity.1.0.0.md)
aggregates references to the inputs of acquired and processed data and allows the assembly of a transformation table (
TransformationCurveSet).

The workflow (activity sequence) is shown in the top part of the following diagram, a hybrid data model/instance diagram
is shown below.

## Depth Correction Context

![DepthCorrection](./Illustrations/DepthCorrection.drawio.png)

The picture above in words:

1. Acquisition activities are recorded (1). One WellLogAcquisition can contain multiple runs and each run can contain
   multiple passes.
2. Each pass may create a WellLog instance(s) (2), all of them will contain some index, e.g., drilling/measurement
   wallclock time, measured depth, measured seismic travel-time.
3. During a DepthCorrectionActivity (3)
   1. the relevant index curves/channels are identified as input (ContributingCurves), together with their
      zero-depth/time reference (re-using
      the [AbstractFacilityVerticalMeasurement](../../../E-R/abstract/AbstractFacilityVerticalMeasurement.1.0.0.md)).
      The content is conveniently stored/available in the Wellbore DDMS and recorded in `data.DDMSDatasets[]`.
   2. The depth correction process (the application aiding in setting up the depth correction) performs a user-guided
      interaction for relative adjustments.
   3. Some adjustments may involve simple shifts (due to different zero depth/time points), others may require expert
      correlations.
   4. In the end each input index value gets associated with a shifted/corrected value in the context of an independent
      zero depth/time point. These zero depth/time points can conveniently refer to 'shared' vertical references defined
      on the parent Wellbore or Well.
4. The TransformationCurveSet is stored as a new WellLog instance (4)
   1. Each of the curves will have its
      own `VerticalMeasurement` ([AbstractFacilityVerticalMeasurement](../../../E-R/abstract/AbstractFacilityVerticalMeasurement.1.0.0.md))
   2. The WellLog's main index is typically the target depth/time to consolidate or correct to,
      with `data.VerticalMeasurement` detailing this as usual for WellLog.
5. Let's assume another activity (WellLogProcessing) creates a composite WellLog from multiple runs/passes, sources or
   vintages. The details are recorded in this activity (5).
   1. The output of this activity is here assumed to be another WellLog instance (6).
   2. One of the elements if data.LineageAssertions[] will refer back to the DepthCorrectionActivity (3) - standard
      lineage record.

## TransformationCurveSet

The usage of the TransformationCurveSet is based on the assumption that
* the curves can be linearly interpolated;
* the curves can be extrapolated using the first and last interval;
* consumers decide whether extrapolation is acceptable or not;
* the sampling is precise enough - or otherwise resampling has to achieve the required precision. 

The most common application is the transformation from an original, e.g., acquisition index to a 'normalized' or preferred index.

The process is shown in the following graph:

![TransformationCurveSet](./Illustrations/TransformationCurveSet.drawio.png)

The left hand side shows the DDMS Dataset representation of the curves. The main index curve is "MD
DefaultVerticalMeasurementID", the measured depth from the Wellbore's default zero depth point. This curve is identified
as the WellLog's `data.ReferenceCurveID`. In our example we need to transform from "MD Rig2-KB-Run2-Pass1" to "MD
DefaultVerticalMeasurementID".

Curve values from (1) "MD Rig2-KB-Run2-Pass1" go on the vertical axis, curve (2) "MD DefaultVerticalMeasurementID" on
the horizontal axis. The first and last intervals are used to extrapolate.

Transformations happen by looking up the interval in which the to-be-transformed **In** value falls and then performing
linear interpolation to read the transformed value **Out** in context of "MD DefaultVerticalMeasurementID".