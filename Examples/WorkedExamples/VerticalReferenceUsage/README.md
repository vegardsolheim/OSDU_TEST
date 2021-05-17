### Table of Contents
 
[[_TOC_]]

# Vertical References
## Usage 
### `osdu:wks:master-data--Wellbore:1.0.0`

Below the Wellbore `VerticalMeasurements[]` array. Each array object can have the following properties:

Cumulative Name|Value Type|Description
---------------|----------|-----------
data.VerticalMeasurements[].VerticalMeasurementID|string|The ID for a distinct vertical measurement within the Wellbore VerticalMeasurements array so that it may be referenced by other vertical measurements if necessary.
data.VerticalMeasurements[].EffectiveDateTime|string|The date and time at which a vertical measurement instance becomes effective.
data.VerticalMeasurements[].VerticalMeasurement|number|The value of the elevation or depth. Depth is positive downwards from a vertical reference or geodetic datum along a path, which can be vertical; elevation is positive upwards from a geodetic datum along a vertical path. Either can be negative.
data.VerticalMeasurements[].TerminationDateTime|string|The date and time at which a vertical measurement instance is no longer in effect.
data.VerticalMeasurements[].VerticalMeasurementTypeID &rarr; [VerticalMeasurementType](https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/-/blob/master/E-R/reference-data/VerticalMeasurementType.1.0.0.md)|string|Specifies the type of vertical measurement (TD, Plugback, Kickoff, Drill Floor, Rotary Table...).
data.VerticalMeasurements[].VerticalMeasurementPathID &rarr; [VerticalMeasurementPath](https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/-/blob/master/E-R/reference-data/VerticalMeasurementPath.1.0.0.md)|string|Specifies Measured Depth, True Vertical Depth, or Elevation. key)
data.VerticalMeasurements[].VerticalMeasurementSourceID &rarr; [VerticalMeasurementSource](https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/-/blob/master/E-R/reference-data/VerticalMeasurementSource.1.0.0.md)|string|Specifies Driller vs Logger.
data.VerticalMeasurements[].WellboreTVDTrajectoryID &rarr; [WellboreTrajectory](https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/-/blob/master/E-R/work-product-component/WellboreTrajectory.1.0.0.md)|string|Specifies what directional survey or wellpath was used to calculate the TVD.
data.VerticalMeasurements[].VerticalMeasurementUnitOfMeasureID &rarr; [UnitOfMeasure](https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/-/blob/master/E-R/reference-data/UnitOfMeasure.1.0.0.md)|string|The unit of measure for the vertical measurement. If a unit of measure and a vertical CRS are provided, the unit of measure provided is taken over the unit of measure from the CRS.
data.VerticalMeasurements[].VerticalCRSID &rarr; [CoordinateReferenceSystem](https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/-/blob/master/E-R/reference-data/CoordinateReferenceSystem.1.0.0.md)|string|A vertical coordinate reference system defines the origin for height or depth values. It is expected that either VerticalCRSID or VerticalReferenceID reference is provided in a given vertical measurement array object, but not both.
data.VerticalMeasurements[].VerticalReferenceID|string|The reference point from which the relative vertical measurement is made. This is only populated if the measurement has no VerticalCRSID specified. The value entered must be the VerticalMeasurementID for another vertical measurement array object in this resource, and as a chain of measurements, they must resolve ultimately to a Vertical CRS. It is expected that a VerticalCRSID or a VerticalReferenceID is provided in a given vertical measurement array object, but not both.
data.VerticalMeasurements[].VerticalMeasurementDescription|string|Text which describes a vertical measurement in detail.

### `osdu:wks:work-product-component--WellboreMarkerSet:1.0.0` (as WPC Example)

Traditionally WellboreMarkerSet only carried a pointer `VerticalReferenceID`. When loading data (work-product-components) 
it was assumed that all required vertical references were already recorded with the `Wellbore` so that the references
could be established. 

If this is not the case the Wellbore instance must be augmented prior to loading the work-product-components with new
vertical references.

To overcome this the work-product-components change to include a `AbstractFacilityVerticalMeasurement` named 
`VerticalMeasurement` replacing the `VerticalMeasurementID`. References to Wellbore VerticalMeasurements[] are still
possible via data.`VerticalMeasurement.VerticalMeasurementID`.

Cumulative Name|Parent Type|Value Type|Description
---------------|-----------|----------|-----------
data.VerticalMeasurement.EffectiveDateTime|string|The date and time at which a vertical measurement instance becomes effective.
data.VerticalMeasurement.VerticalMeasurement|number|The value of the elevation or depth. Depth is positive downwards from a vertical reference or geodetic datum along a path, which can be vertical; elevation is positive upwards from a geodetic datum along a vertical path. Either can be negative.
data.VerticalMeasurement.TerminationDateTime|string|The date and time at which a vertical measurement instance is no longer in effect.
data.VerticalMeasurement.VerticalMeasurementTypeID &rarr; [VerticalMeasurementType](https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/-/blob/master/E-R/reference-data/VerticalMeasurementType.1.0.0.md)|string|Specifies the type of vertical measurement (TD, Plugback, Kickoff, Drill Floor, Rotary Table...).
data.VerticalMeasurement.VerticalMeasurementPathID &rarr; [VerticalMeasurementPath](https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/-/blob/master/E-R/reference-data/VerticalMeasurementPath.1.0.0.md)|string|Specifies Measured Depth, True Vertical Depth, or Elevation. key)
data.VerticalMeasurement.VerticalMeasurementSourceID &rarr; [VerticalMeasurementSource](https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/-/blob/master/E-R/reference-data/VerticalMeasurementSource.1.0.0.md)|string|Specifies Driller vs Logger.
data.VerticalMeasurement.WellboreTVDTrajectoryID &rarr; [WellboreTrajectory](https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/-/blob/master/E-R/work-product-component/WellboreTrajectory.1.0.0.md)|string|Specifies what directional survey or wellpath was used to calculate the TVD.
data.VerticalMeasurement.VerticalMeasurementUnitOfMeasureID &rarr; [UnitOfMeasure](https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/-/blob/master/E-R/reference-data/UnitOfMeasure.1.0.0.md)|string|The unit of measure for the vertical measurement. If a unit of measure and a vertical CRS are provided, the unit of measure provided is taken over the unit of measure from the CRS.
data.VerticalMeasurement.VerticalCRSID &rarr; [CoordinateReferenceSystem](https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/-/blob/master/E-R/reference-data/CoordinateReferenceSystem.1.0.0.md)|string|A vertical coordinate reference system defines the origin for height or depth values. It is expected that either VerticalCRSID or VerticalReferenceID reference is provided in a given vertical measurement array object, but not both.
data.VerticalMeasurement.VerticalReferenceID|string|The reference point from which the relative vertical measurement is made. This is only populated if the measurement has no VerticalCRSID specified. The value entered must be the VerticalMeasurementID for another vertical measurement array object in this resource, and as a chain of measurements, they must resolve ultimately to a Vertical CRS. It is expected that a VerticalCRSID or a VerticalReferenceID is provided in a given vertical measurement array object, but not both.
data.VerticalMeasurement.VerticalMeasurementDescription|string|Text which describes a vertical measurement in detail.

### Scope of `VerticalMeasurementPathID`
The `VerticalMeasurementPathID` property carries the notion of a direction. Examples:
* `VerticalMeasurementPath:ELEV` is an Elevation positive upwards (a height), 
* `VerticalMeasurementPath:TVD` is True Vertical Depth positive downwards (a depth).

The direction only applies to the `VerticalMeasurement`. It does not apply to the data referring to this
`AbstractFacilityVerticalMeasurement`.

# Examples

The examples are based on the appendix C in 
[Geomatics Conceptual Technical Solutions Architecture draft](https://gitlab.opengroup.org/osdu/subcommittees/ea/projects/geomatics/docs/-/blob/master/Design%20Documents/TechnicalSolutionArchitecture/Geomatics_Conceptual_Technical_Solution_Architecture_DRAFT.docx0). 
Courtesy Bert Kampes.

## Offshore Example

![Offshore Example](pics/OffshoreExample.png)

### Records

* [Well](Records/WellOffshore.json) only keeps the shared references, in this case only the MSL reference. 
  The internal ID is `MSL EPSG:5714` 
  The [`VerticalCRS::EPSG::5714`](Records/WellOffshore.json#L12) id refers to a CoordinateReferenceSystem record
   describing Mean Sea 
  Level Height reference surface.
* [Wellbore](Records/WellboreOffshore.json)
  contains a list of vertical depths, some of them reusable by work-product-components.
  1. The root element is 
     [`MSL EPSG:5714`](Records/WellboreOffshore.json#L10), 
     which represents the Mean Sea Level height reference.
  1. Drill floor is represented with [`DF 25 m`](Records/WellboreOffshore.json#L17).
  1. Seafloor is represented with [`SF 76.5 m`](Records/WellboreOffshore.json#L25).
  1. TVDSS is represented with [`TD TVDVRS`](Records/WellboreOffshore.json#L33).
  1. TD from DF is represented with [`TD TVDZDP`](Records/WellboreOffshore.json#L41).
* [WellboreMarkerSet](Records/WellboreMarkerOffshoreReferencingWellboreVR.json#L7)
  a well marker set, which refers through the parent `Wellbore` to the 
  [`DF 25 m`](Records/WellboreOffshore.json#L17) 
  named element in the `VerticalMeasurements` array.
* [WellboreMarkerSet](Records/WellboreMarkerOffshoreStandaloneVR.json)
  a well marker set, which is independent of the parent `Wellbore`'s `VerticalMeasurements` array.
  Instead, it contains a [different vertical reference point](Records/WellboreMarkerOffshoreStandaloneVR.json#L7) - 
  with the same vertical position as in the previous example. 
  
### Vertical Reference Chains
  
The following chains are constructed:

1. [`DF 25 m`](Records/WellboreOffshore.json#L18) &rarr; [`MSL EPSG:5714`](Records/WellboreOffshore.json#L10)
1. [`SF 76.5 m`](Records/WellboreOffshore.json#L26) &rarr; [`MSL EPSG:5714`](Records/WellboreOffshore.json#L10) - 
   this is an invented number, not found in the figure above 
1. [`TD TVDVRS`](Records/WellboreOffshore.json#L34) &rarr; [`MSL EPSG:5714`](Records/WellboreOffshore.json#L10) - 
   Total Depth TVD below MSL
1. [`TD TVDZDP`](Records/WellboreOffshore.json#L42) &rarr; [`DF 25 m`](Records/WellboreOffshore.json#L17) 
   &rarr; [`MSL EPSG:5714`](Records/WellboreOffshore.json#L10) - Total Depth TVD
 below DF


## Onshore Example

![Onshore Example](pics/OnshoreExample.png)

### Records

* [Well](Records/WellOnshore.json) only keeps the shared references, in this case only the MSL reference 
  and Ground Level. 
  The internal IDs are `NAVD88 EPSG:5703` and `GL 984.3 ft`. 
  The `VerticalCRS:EPSG:5703` id refers to a CoordinateReferenceSystem record describing Mean Sea 
  Level Height for the North American Vertical Datum of 1988 (vertical reference surface VRS in 
  the figure above). <br> `GL 984.3 ft` is defining the well's reference point WRP. This reference 
  is also expressed as absolute reference.
* [Wellbore](Records/WellboreOffshore.json)
  contains a list of vertical depths, some of them reusable by work-product-components.
  1. The root element is [`NAVD88 EPSG:5703`](Records/WellboreOnshore.json#L11), 
     which represents the NADV88 height reference as 
     in the parent well (VRS in the figure above).
  1. Ground Level [`GL 300 m`](Records/WellboreOnshore.json#L19) (WRP in the figure above).
  1. Rotary Table [`RT 10 m`](Records/WellboreOnshore.json#L27) (ZDP in the figure above).
  1. TD from VRS [`TD TVDVRS`](Records/WellboreOnshore.json#L35). 
  1. TD from RT [`TD TVDZDP`](Records/WellboreOnshore.json#L43).
    
### Vertical Reference Chains

1. [`RT 10 m`](Records/WellboreOnshore.json#L27) &rarr; [`GL 300 m`](Records/WellboreOnshore.json#L19) 
    &rarr; absolutely referencing CRS `EPSG:5703`
1. [`TD TVDVRS`](Records/WellboreOnshore.json#L35) &rarr; [`NAVD88 EPSG:5703`](Records/WellboreOnshore.json#L11) - TVDSS
1. [`TD TVDZDP`](Records/WellboreOnshore.json#L43) &rarr; [`RT 10 m`](Records/WellboreOnshore.json#L27) &rarr; 
   [`NAVD88 EPSG:5703`](Records/WellboreOnshore.json#L11) - Total Depth TVD below RT

