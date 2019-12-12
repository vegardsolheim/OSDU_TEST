# Esri 10.3.1 Round-trip Reference

This folder contains resources capturing the Esri 10.3.1 engine's behavior. 

Given the area of use of each standard EPSG coordinate reference system (CRS), 
the center point is calculated. For all non-WGS 84 CRSs the list of standard EPSG 
transformations is scanned. If the center point of the CRS lies inside the 
transformation's area of use, the CRS and transformation are combined to perform 
the following sequence of coordinate operations:   

1. WGS 84 CRS area of use center point
   1. `WGS84In_Long` longitude WGS 84; unit in degrees
   1. `WGS84In_Lat` latitude WGS 84; unit in degrees
1. Transformation from WGS 84 to local geographic CRS 
(or no-operation for WGS 84 based CRSs)
   1. `RefIn_Long` longitude in local geographic CRS; unit as per CRS definition 
   1. `RefIn_Lat` latitude in local geographic CRS; unit as per CRS definition
1. Conversion from local geographic CRS to projected CRS, provided the CRS is 
projected.
Geographic CRSs skip this operation, values absent in the JSON data file or 
`null` in the Excel spreadsheet.
   1. `Projected_X` X or Easting coordinate; unit as per CRS definition
   1. `Projected_Y` Y or Northing coordinate; unit as per CRS definition
1. Conversion from projected CRS to local geographic CRS, provided the CRS is 
projected. For geographic CRSs the values from `RefIn_Long` and `RefIn_Lat` are
copied.
   1. `RefOut_Long` longitude in local geographic CRS; unit as per CRS definition 
   1. `RefOut_Lat` latitude in local geographic CRS; unit as per CRS definition
1. Transformation from local geographic CRS to WGS 84
(or no-operation for WGS 84 based CRSs)
   1. `WGS84Out_Long` longitude WGS 84; unit in degrees
   1. `WGS84Out_Lat` latitude WGS 84; unit in degrees
   
It is expected that the round-trip closes at the starting point, i.e. the following property 
values should be equal (with some numeric tolerance):

```
WGS84In_Long == WGS84Out_Long
WGS84In_Lat  == WGS84Out_Lat
```

There are two representations, a human-friendly Excel spreadsheet and a machine 
friendly JSON representation
 
## Excel Spreadsheet
The Excel spreadsheet [RoundTripEsri10_3.xlsx](RoundTripEsri10_3.xlsx) contains 
three sheets:
1. `Roundtrip` contains the `CRS` and `TrfToWGS84` codes. The codes can be looked 
up in the following sheets:
1. `CRS-Wkt-Lookup` the code look-up for Esri well-known texts for coordinate 
reference systems
1. `TRF-Wkt-Lookup` the code look-up for Esri well-known texts for 
transformations 

## JSON Representation
The machine readable version [RoundTripEsri10_3.json](RoundTripEsri10_3.json) comes with this structure

```JSON
{
    "CoordinateOperationSequence": {},
    "RoundTripData": {},
    "WktLookupCrsCode": {},
    "WktLookupTrfCode": {}
}
```
* The `CoordinateOperationSequence` lists the property names of the coordinate 
pairs in the coordinate operation sequence.  
* `RoundTripData` contains the reference data set as an array. an array member will 
look like
```JSON
    {
      "CRSName": "ED_1950_UTM_Zone_31N",
      "CrsDefinition": {
        "Crs": "23031",
        "TrfToWGS84": "1612"
      },
      "Projected_X": 500087.04597999,
      "Projected_Y": 7989151.32680374,
      "RefIn_Lat": 72.0000113724141,
      "RefIn_Long": 3.00252364132495,
      "RefOut_Lat": 72.0000113724141,
      "RefOut_Long": 3.00252364132495,
      "TransformName": "ED_1950_To_WGS_1984_23",
      "WGS84In_Lat": 72.0,
      "WGS84In_Long": 3.0,
      "WGS84Out_Lat": 72.0,
      "WGS84Out_Long": 3.0
    }
```


* `WktLookupCrsCode` and `WktLookupTrfCode` contain the code to well-known 
text look-up dictionaries. The `CrsDefinition` codes must be resolved via these
look-up tables.