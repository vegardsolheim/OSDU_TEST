<a name="TOC"></a>

[[_TOC_]]

# Migration to `osdu:wks:master-data--Wellbore:1.6.0`

Changes between [osdu:wks:master-data--Wellbore:1.5.1](../../../E-R/master-data/Wellbore.1.5.1.md) and [osdu:wks:master-data--Wellbore:1.6.0](../../../E-R/master-data/Wellbore.1.6.0.md) are listed below.

[//]: # "The Schema property change table contains manual comments, which must be protected? (Yes/No): No"
[//]: # "Please do not add any comments below this line. The following lines are auto-generated."

# Schema Changes

|Cumulative Name|Value Type|Title|Description|Migration/Recommendation|
|-----|-----|-----|-----|-----|
|_data.PLSSLocationIdentifiers_|_object_|_AbstractPLSSLocationIdentifiers_|_Associated PLSS location Fragment Description: Enter a meaningful description for AbstractPLSSLocationIdentifiers._|Added property|
|data.PLSSLocationIdentifiers.PrincipalMeridian|string|Principal Meridian|A principal meridian is a meridian used for survey control in a large region.|Added property|
|data.PLSSLocationIdentifiers.Township|string|Township|A square parcel of land of 36 square miles, or a measure of the distance north or south from a referenced baseline, in units of six miles.|Added property|
|data.PLSSLocationIdentifiers.Section|string|Section|An approximately one-square-mile block of land. There are 36 sections in a survey township.|Added property|
|data.PLSSLocationIdentifiers.Range|string|Range|A measure of the distance east or west from a referenced principal meridian, in units of six miles.|Added property|
|data.PLSSLocationIdentifiers.SectionSubdivision|string|Section Subdivision|A terse, hierarchical reference to a piece of land, in which successive subdivisions of some larger area are appended to the beginning of the reference. For example, SW1/4 NW1/4 S19, T16NR93W refers to the southwest quarter of the northwest quarter of section 19 of Township 16 North Range 93 West (a 40-acre parcel).|Added property|

[Back to TOC](#TOC)

---


[//]: # "End of section Schema Changes"

# Links

* [Back to Milestone](README.md)
* [Back to Migration Guides](../README.md)
* [Back to Guides](../../README.md)