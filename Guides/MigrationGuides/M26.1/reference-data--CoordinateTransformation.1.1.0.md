<a name="TOC"></a>

[[_TOC_]]

# Migration to `osdu:wks:reference-data--CoordinateTransformation:1.2.0`

Changes between [osdu:wks:reference-data--CoordinateTransformation:1.1.0](../../../E-R/reference-data/CoordinateTransformation.1.1.0.md) and [osdu:wks:reference-data--CoordinateTransformation:1.2.0](../../../E-R/reference-data/CoordinateTransformation.1.2.0.md) are listed below.

[//]: # "The Schema property change table contains manual comments, which must be protected? (Yes/No): No"
[//]: # "Please do not add any comments below this line. The following lines are auto-generated."

# Schema Changes

|Cumulative Name|Value Type|Title|Description|Migration/Recommendation|
|-----|-----|-----|-----|-----|
|data.Accuracy|number|Transformation Accuracy|The accuracy of the transformation expressed in meters.|Changes in: Example|
|data.ConcatenatedTransformations[].AuthorityCode.Code|integer|Transformation Code|The transformation code assigned by the 'Authority'.|Changes in: Pattern|
|data.CodeAsNumber|integer|Code (int32)|The code as number as opposed to the Code defined as a string.|Changes in: Pattern|
|data.SourceCRS.AuthorityCode.Code|integer|Source CRS Code|The code assigned by the 'Authority'.|Changes in: Pattern|
|data.TargetCRS.AuthorityCode.Code|integer|Target CRS Code|The code assigned by the 'Authority'.|Changes in: Pattern|
|data.Usages[].AuthorityCode.Code|integer|Usage Code|The code assigned by the 'Authority'.|Changes in: Pattern|
|data.Usages[].Extent.AuthorityCode.Code|integer|Extent Code|The code assigned by the 'Authority'.|Changes in: Pattern|
|data.Usages[].Extent.BoundingBoxNorthBoundLatitude|number|North Latitude|Northern latitude limit of the bounding box in degrees based on WGS 84|Changes in: Example|
|_data.Usages[].Scope_|_object_|_Scope_|_(No description)_|Changes in: Description|
|data.Usages[].Scope.AuthorityCode.Code|integer|Scope Code|The code assigned by the 'Authority'.|Changes in: Pattern|
|data.PreferredUsage.AuthorityCode.Code|integer|Preferred Usage Code|The code assigned by the 'Authority'.|Changes in: Pattern|
|data.PreferredUsage.Extent.AuthorityCode.Code|integer|Preferred Extent Code|The code assigned by the 'Authority'.|Changes in: Pattern|
|data.PreferredUsage.Extent.BoundingBoxNorthBoundLatitude|number|Preferred Extent North Latitude|Northern latitude limit of the bounding box in degrees based on WGS 84|Changes in: Example|
|_data.PreferredUsage.Scope_|_object_|_Preferred Scope_|_(No description)_|Changes in: Description|
|data.PreferredUsage.Scope.AuthorityCode.Code|integer|Preferred Scope Code|The code assigned by the 'Authority'.|Changes in: Pattern|
|data.OGCWellKnownText2|string|OGCWellKnownText2|OGC WKT 2 (Well-Known Text 2) OGC Well Known Text (WKT) 2  representation of a Coordinate Reference System (CRS) or coordinate operation, intended for interoperability with geospatial libraries and external systems that consume OGC-compliant WKT2 definitions|Added property|

[Back to TOC](#TOC)

---


[//]: # "End of section Schema Changes"

# Reference Data Changes

**_No Reference Value Changes._**

# Value Spreadsheet and Manifest

* &rarr; [Reference value workbook CRS_CT_EBCRS_list_OSDU.xlsx](../../../ReferenceValues/Resources/IOGP/OSDU/CRS_CT_EBCRS_list_OSDU.xlsx)
* &rarr; [Manifest record CoordinateTransformation.1.json](../../../ReferenceValues/Manifests/reference-data/LOCAL/CoordinateTransformation.1.json)

[Back to TOC](#TOC)

---

[//]: # "End of section Reference Data Changes"

# Links

* [Back to Milestone](README.md)
* [Back to Migration Guides](../README.md)
* [Back to Guides](../../README.md)