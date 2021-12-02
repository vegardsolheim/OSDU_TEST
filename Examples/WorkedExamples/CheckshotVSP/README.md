# Time Depth Curves

[[_TOC_]]

# Time-Depth  Curve Definitions

- **TZ curve**  : A simple time to depth relationship used for conversions of well data (depth) to time  (seismic) domain.  They also form inputs to velocity models time to depth conversions by providing well calibration points.
- **Creation**:   TZ-curves can be generated from a range of data types such as check shot or VSP by picking first break
  times at various receivers, or derived from borehole data such as sonic logs.
- **Units**: Time can be measured in milliseconds, seconds, or microseconds and can represent one-way or two-way times.
  Depths are in feet/inches, or meters/centimeters.

# Travel Time representations in a TZ curve

![TZ_types.png](Illustrations/TZ_types.PNG)

# User Stories

## Data Manager

- Load TZ curve history including
- Data used in derivation
- Processed or unprocessed
- Datum
- Resampled or irregular sampling
- Drift curve values and travel time representation

## User

- Search wells with TZ curves, checkshots
- Deliver the following:

- Raw Checkshots
- Processed TZ curves
- TZ curve processing history
- TZ curve datums
- Smoothed or raw curved

# TZ Curve Properties

- TZ curves are derived from check shot or VSP data,  or from integrated sonic logs
- Check shot data generally has a very sparse and irregular vertical sampling
- VSP can have very fine sampling but generally regular
- Either case needs some processing before use.
    - Seismic well tie in general needs regular sampling but not over sampled.
- Values are edited for bad or erroneous measurements
- Curves are smoothed before use and resampled. Care needs to be taken not to break the time to depth relationship
  during processing.
- There are tools that use a 'least squares' approach to smoothing and resampling that limits the amount of drift from
  the original curve. Drift curves are produced as a QC for this.
- During velocity model building pseudo well locations are often generated to help extrapolation/interpolation from
  sparse locations to a 3D model and may need to be saved for future model building.
- TZ curves contain only 2 columns to establish the time to depth relationship and is attached to a known well or well
  location.
- It is important to understand what the curve is representing.

# Time Depth Curve Resampled and Smoothed

The original and smoothed/resampled curve are compared:

![original_smoothed.png](Illustrations/orig_and_smoothed.PNG)

The smoothed curve is constrained to a misfit of 4 ms.

# Time-Depth curve  Manifests

- The original manifest contains the checkshot times in curve "OWT" (one-way time). The IsRegular flag is false.
  - [load_log.1.1.0_NPD-2105.json](manifests/load_log.1.1.0_NPD-2105.json) .
- The resampled and smoothed curve manifest has the IsRegular flag set true, and has the SamplingIncrement set to 20. 
  - [load_log.1.1.0_NPD-2105_resamp.json](manifests/load_log.1.1.0_NPD-2105_resamp.json)
