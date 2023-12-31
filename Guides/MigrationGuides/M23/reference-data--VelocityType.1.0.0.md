<a name="TOC"></a>

[[_TOC_]]

# Migration to `osdu:wks:reference-data--VelocityType:1.0.0`

Changes between [osdu:wks:reference-data--VelocityType:1.0.0](../../../E-R/reference-data/VelocityType.1.0.0.md) and [osdu:wks:reference-data--VelocityType:1.0.0](../../../E-R/reference-data/VelocityType.1.0.0.md) are listed below.

[//]: # "The Schema property change table contains manual comments, which must be protected? (Yes/No): No"
[//]: # "Please do not add any comments below this line. The following lines are auto-generated."

# Schema Changes

* Changed Description
  * Old Description: _Name describing the statistic represented by the velocity model such as RMS, Average, Interval, Instantaneous._
  * New Description: **_A descriptive term applied to a seismic velocity to indicate the type of calculation applied to the seismic data._**

**_No Schema Changes._**

[//]: # "End of section Schema Changes"

# Reference Data Changes

| `id` | Name | Description | Change Notes |
| ----- | ----- | ----- | ----- |
| partition-id:reference-data--VelocityType:Apparent | Apparent | The phase velocity that a wavefront appears to have along a line of geophones. | Changes in Description, AttributionPublication, AttributionAuthority |
| partition-id:reference-data--VelocityType:Average | Average | The distance traversed divided by the time required, both with respect to some particular travel path and with respect to a datum. | Changes in Description, AttributionPublication, AttributionAuthority |
| partition-id:reference-data--VelocityType:Dix | Dix | Indicates that the Velocity has been computed using Dix formula | Changes in InactiveIndicator, AttributionAuthority |
| partition-id:reference-data--VelocityType:Instantaneous | Instantaneous | The speed at any given moment of a wavefront in the direction of the energy propagation. | Changes in Description, AttributionPublication, AttributionAuthority |
| partition-id:reference-data--VelocityType:Interval | Interval | The average velocity over some interval of travel path. | Changes in Description, AttributionPublication, AttributionAuthority |
| partition-id:reference-data--VelocityType:Migration | Migration | Indicates that the Velocity type is a Migration velocity | Changes in InactiveIndicator, AttributionAuthority |
| partition-id:reference-data--VelocityType:NMO | NMO | DEPRECATED: Please use Code="NormalMoveout" with Name="Normal moveout" instead. Indicates that the Velocity type is a Normal Moveout velocity | **DEPRECATED, superseded by Code: NormalMoveout**<br>Changes in InactiveIndicator, Description, AttributionAuthority |
| partition-id:reference-data--VelocityType:NormalMoveout | Normal moveout | The velocity for the normal-moveout correction in the limit as the source-receiver distance becomes very small. | Value added. |
| partition-id:reference-data--VelocityType:RMS | RMS | DEPRECATED: Please use Code="RootMeanSquare" with Name="Root mean square" instead. Indicates that the Velocity type is a Root Mean Square velocity | **DEPRECATED, superseded by Code: RootMeanSquare**<br>Changes in InactiveIndicator, Description, AttributionAuthority |
| partition-id:reference-data--VelocityType:RootMeanSquare | Root mean square | The square root of the average of the squares of a series of measurements. The autocorrelation value (without normalising) for zero lag is the mean square value. | Value added. |
| partition-id:reference-data--VelocityType:Stacking | Stacking | Indicates that the Velocity type is a Stacking velocity | Changes in InactiveIndicator, AttributionAuthority |

# Value Spreadsheet and Manifest

* &rarr; [PPDM Association URL<br>_(Requires a PPDM member or guest account)_](https://refval.ppdm.org/dist/ReferenceList.php?searchListname=Seismic_Velocity_Type)
* &rarr; [External Reference](https://wiki.seg.org/wiki/Dictionary:Velocity)
* &rarr; [Manifest record VelocityType.1.0.1.json](../../../ReferenceValues/Manifests/reference-data/OPEN/VelocityType.1.0.1.json)

[Back to TOC](#TOC)

---

[//]: # "End of section Reference Data Changes"

# Links

* [Back to Milestone](README.md)
* [Back to Migration Guides](../README.md)
* [Back to Guides](../../README.md)