**Table of Contents**

[[_TOC_]]

# Mining

## Drillhole Collar
This folder contains a WorkExample for a proposed, Mining domain, [Drillhole Collar schema](records/DrillholeCollar.1.0.0.json)

### 1. Spatial Information
The fragment below contains an example record identifying both the **horizontal and vertical** coordinate reference systems (CRS) and the values for this particular drillhole. This approach utilizing GeoJSON and is different approach to OSDU Well & WellBore objects   
<details>

<summary markdown="span">DrillholeCollar - Spatial Location (X,Y,Z) Information </summary>

<OsduImportJSON>[Open the full record.](records/DrillholeCollar.1.0.0.json#only.data.SpatialLocation.AsIngestedCoordinates)</OsduImportJSON>

```json
{
  "data": {
    "SpatialLocation": {
      "AsIngestedCoordinates": {
        "type": "AnyCrsFeatureCollection",
        "CoordinateReferenceSystemID": "namespace:reference-data--CoordinateReferenceSystem:Projected:EPSG::28354:",
        "VerticalCoordinateReferenceSystemID": "namespace:reference-data--CoordinateReferenceSystem:Vertical:EPSG::5711:",
        "VerticalUnitID": "namespace:reference-data--UnitOfMeasure:m:",
        "persistableReferenceCrs": "{\"authCode\":{\"auth\":\"EPSG\",\"code\":\"28354\"},\"lateBoundCRS\":{\"authCode\":{\"auth\":\"EPSG\",\"code\":\"28354\"},\"name\":\"GDA94 / MGA zone 54\",\"type\":\"LBC\",\"ver\":\"PE_10_9_1\",\"wkt\":\"PROJCS[\\\"GDA94 / MGA zone 54\\\",GEOGCS[\\\"GDA94\\\",DATUM[\\\"Geocentric_Datum_of_Australia_1994\\\",SPHEROID[\\\"GRS 1980\\\",6378137,298.257222101,AUTHORITY[\\\"EPSG\\\",\\\"7019\\\"]],TOWGS84[0,0,0,0,0,0,0],AUTHORITY[\\\"EPSG\\\",\\\"6283\\\"]],PRIMEM[\\\"Greenwich\\\",0,AUTHORITY[\\\"EPSG\\\",\\\"8901\\\"]],UNIT[\\\"degree\\\",0.0174532925199433,AUTHORITY[\\\"EPSG\\\",\\\"9122\\\"]],AUTHORITY[\\\"EPSG\\\",\\\"4283\\\"]],PROJECTION[\\\"Transverse_Mercator\\\"],PARAMETER[\\\"latitude_of_origin\\\",0],PARAMETER[\\\"central_meridian\\\",141],PARAMETER[\\\"scale_factor\\\",0.9996],PARAMETER[\\\"false_easting\\\",500000],PARAMETER[\\\"false_northing\\\",10000000],UNIT[\\\"metre\\\",1,AUTHORITY[\\\"EPSG\\\",\\\"9001\\\"]],AXIS[\\\"Easting\\\",EAST],AXIS[\\\"Northing\\\",NORTH],AUTHORITY[\\\"EPSG\\\",\\\"28354\\\"]]\"},\"name\":\"GDA94 / MGA zone 54\",\"singleCT\":{\"authCode\":{\"auth\":\"EPSG\",\"code\":\"15933\"},\"name\":\"GDA94 to WGS 84 (3)\",\"type\":\"ST\",\"ver\":\"PE_10_9_1\",\"wkt\":\"GEOGTRAN[\\\"GDA94_to_WGS_84_3\\\",GEOGCS[\\\"GDA94\\\",DATUM[\\\"Geocentric_Datum_of_Australia_1994\\\",SPHEROID[\\\"GRS 1980\\\",6378137,298.257222101,AUTHORITY[\\\"EPSG\\\",\\\"7019\\\"]],TOWGS84[0,0,0,0,0,0,0],AUTHORITY[\\\"EPSG\\\",\\\"6283\\\"]],PRIMEM[\\\"Greenwich\\\",0,AUTHORITY[\\\"EPSG\\\",\\\"8901\\\"]],UNIT[\\\"degree\\\",0.0174532925199433,AUTHORITY[\\\"EPSG\\\",\\\"9122\\\"]],AUTHORITY[\\\"EPSG\\\",\\\"4283\\\"]],GEOGCS[\\\"WGS 84\\\",DATUM[\\\"WGS_1984\\\",SPHEROID[\\\"WGS 84\\\",6378137,298.257223563,AUTHORITY[\\\"EPSG\\\",\\\"7030\\\"]],AUTHORITY[\\\"EPSG\\\",\\\"6326\\\"]],PRIMEM[\\\"Greenwich\\\",0,AUTHORITY[\\\"EPSG\\\",\\\"8901\\\"]],UNIT[\\\"degree\\\",0.0174532925199433,AUTHORITY[\\\"EPSG\\\",\\\"9122\\\"]],AUTHORITY[\\\"EPSG\\\",\\\"4326\\\"]],METHOD[\\\"Geocentric translations (geog2D domain)\\\"],PARAMETER[\\\"X-axis translation\\\",0],PARAMETER[\\\"Y-axis translation\\\",0],PARAMETER[\\\"Z-axis translation\\\",0],AUTHORITY[\\\"EPSG\\\",\\\"15933\\\"]]\"},\"type\":\"EBC\",\"ver\":\"PE_10_9_1\"}",
        "persistableReferenceVerticalCrs": "{\"authCode\":{\"auth\":\"EPSG\",\"code\":\"5711\"},\"name\":\"Australian Height Datum\",\"type\":\"LBC\",\"ver\":\"PE_10_9_1\",\"wkt\":\"VERTCS[\\\"Australian Height Datum\\\",VDATUM[\\\"Australian Height Datum\\\"],PARAMETER[\\\"Vertical_Shift\\\",0],PARAMETER[\\\"Direction\\\",1],UNIT[\\\"metre\\\",1,AUTHORITY[\\\"EPSG\\\",\\\"9001\\\"]],AXIS[\\\"Gravity-related height\\\",UP],AUTHORITY[\\\"EPSG\\\",\\\"5711\\\"]]\"}",
        "persistableReferenceUnitZ": "{\"scaleOffset\":{\"scale\":1.0,\"offset\":0.0},\"symbol\":\"m\",\"baseMeasurement\":{\"ancestry\":\"Length\",\"type\":\"UM\"},\"type\":\"USO\"}",
        "features": [
          {
            "type": "AnyCrsFeature",
            "properties": {
              "name": "Drill Hole",
              "description": "Drill hole with top and bottom coordinates"
            },
            "geometry": {
              "type": "AnyCrsLineString",
              "coordinates": [
                [
                  456789.0,
                  7654321.0,
                  312.5
                ],
                [
                  456950.97,
                  7654321.0,
                  12.5
                ]
              ]
            },
            "bbox": [
              456789.0,
              7654321.0,
              456950.97,
              7654321.0
            ]
          }
        ],
        "bbox": [
          456789.0,
          7654321.0,
          456950.97,
          7654321.0
        ]
      }
    }
  }
}
```
</details>

### 2. Drillhole Collar. 
The fragment below conatins the `.data` block. for an example drillhole collar record. The record still inherits the `AbstractMaster` and `AbstractFacility` fragment but is a simplified approach to OSDU Well & WellBore objects   

<details>

<summary markdown="span">DrillholeCollar - Data Schema Fragment</summary>

<OsduImportJSON>[Open the full record.](records/DrillholeCollar.1.0.0.json#only.data.TotalDepth|Azimuth|AzimuthReferenceType|Dip|DrillTypeIntervals|Remarks)</OsduImportJSON>

```json
{
  "data": {
    "TotalDepth": 300.0,
    "Azimuth": 45.0,
    "AzimuthReferenceType": "namespace:reference-data--AzimuthReferenceType:Grid:",
    "Dip": 57.01,
    "DrillTypeIntervals": [
      {
        "Sequence": 1.0,
        "DrillTypeID": "Reverse Circulation",
        "TopDepth": 0,
        "BaseDepth": 150.0,
        "StartDateTime": "2020-02-13T09:13:15.55Z",
        "EndDateTime": "2020-02-13T09:13:15.55Z",
        "RigID": "namespace:master-data--Rig:BigRedsRCDrilling:",
        "Remarks": [
          {
            "RemarkSequenceNumber": 1,
            "Remark": "Minor water flows at 80m",
            "RemarkSource": "Rig site geo",
            "RemarkDate": "2020-02-13"
          }
        ]
      },
      {
        "Sequence": 2.0,
        "DrillTypeID": "Diamond",
        "TopDepth": 150,
        "BaseDepth": 300.0,
        "StartDateTime": "2020-02-13T09:13:15.55Z",
        "EndDateTime": "2020-02-13T09:13:15.55Z",
        "RigID": "namespace:master-data--Rig:BigBensDiamondDrilling:",
        "Remarks": [
          {
            "RemarkSequenceNumber": 1,
            "Remark": "Switched to diamond drilling at 150m due to change in lithology",
            "RemarkSource": "Rig site geo",
            "RemarkDate": "2020-02-13"
          },
          {
            "RemarkSequenceNumber": 2,
            "Remark": "Fault zone encountered at 202m",
            "RemarkSource": "Rig site geo",
            "RemarkDate": "2020-02-13"
          }
        ]
      }
    ],
    "Remarks": [
      {
        "RemarkSequenceNumber": 1,
        "Remark": "very successful drill hole overall. On plan",
        "RemarkSource": "Rig site geo",
        "RemarkDate": "2020-02-13"
      }
    ]
  }
}
```
</details>

