# Seismic Line Geometry 'Content'

This user story is based on original Volve data. The data in the published manifests for test data loading show
interesting, real-life data management challenges - read inconsistencies - which need to be resolved before the date can
be consumed by applications. The data have been copied into this example area because the original open test data
manifests contain artefacts confusing in this user story context and may get corrected. 

## OpenTestData

Taking the Open Test Data for Volve as example case with a SEG-Y file and a separate navigation file:

### 1. SEG-Y `ST0299-05005+MIG_FIN.segy` 

   ([OpenTestData location](https://community.opengroup.org/osdu/platform/data-flow/data-loading/open-test-data/-/blob/master/rc--3.0.0/4-instances/Volve/work-products/seismics_1_2_0/load_ST0299-05005%2BMIG_FIN-segy.json#L136-142))
   claims to have 1034 traces, in reality there are only 984 when downloading the SEG-Y from s3. First shot point (1001) 
   and first CMP (2100) are correct. The CRS seems correct, Norwegian sector, South of 62 degrees North 
   (BoundProjected:EPSG::23031_EPSG::1613).

### 2. The matching seismic navigation file is `ST0299-CMP-05005.p190` 

   ([OpenTestData location](https://community.opengroup.org/osdu/platform/data-flow/data-loading/open-test-data/-/blob/master/rc--3.0.0/4-instances/Volve/work-products/seismics_1_2_0/load_ST0299-05005%2BMIG_FIN_segp1.json#L246-251)).
   The advertised FirstCMP is in fact the first shot point (1001) 
   ([OpenTestData](https://community.opengroup.org/osdu/platform/data-flow/data-loading/open-test-data/-/blob/master/rc--3.0.0/4-instances/Volve/work-products/seismics_1_2_0/load_ST0299-05005%2BMIG_FIN_segp1.json#L136-137))
   The coordinate reference system is the one for the UK sector (BoundProjected:EPSG::23031_EPSG::1133) and different 
   from the SEG-Y file's CRS. The navigation file confirms `H1400 GEODETIC DATUM SURVEYED   ED50(NOR)S62` with the 
   7-parameter values for EPSG::1613.

## Initial Ingestion

### 3. Manifest-based ingestion

It is possible to use manifest based ingestion to register the work-product-components/dataset pairs using the resources in the OpenTestData for
   1. SEG-Y: [ST0299-05005+MIG_FIN.segy](https://community.opengroup.org/osdu/platform/data-flow/data-loading/open-test-data/-/blob/master/rc--3.0.0/4-instances/Volve/work-products/seismics_1_2_0/load_ST0299-05005%2BMIG_FIN-segy.json#L136-142)
   2. Navigation: [ST0299-CMP-05005.p190](https://community.opengroup.org/osdu/platform/data-flow/data-loading/open-test-data/-/blob/master/rc--3.0.0/4-instances/Volve/work-products/seismics_1_2_0/load_ST0299-05005%2BMIG_FIN_segp1.json)

### 4. Ingestion Outcome

This concludes the initial ingestion as per (1) in the diagram below:
   1. a [work-product-component--SeismicLineGeometry](work-product-component/SeismicLineGeometry-1.json) referring to the p190 ([content record](content/ST0299-CMP-05005.p190)) file via [dataset--File.Generic](dataset/File.Generic-p190.json);
   2. a [work-product-component--SeismicTraceData record](work-product-component/SeismicTraceData-1.json) referring to a [dataset--FileCollection.SEGY](dataset/FileCollection.SEGY.json).

![Workflow](Illustrations/SeismicLineGeometry.Workflow1.png)

## Parsing/Matching

Generally, the navigation provided by the surveyors is the trusted position information and needs to be aligned with the
SeismicTraceData trace numbering and trace locations. Parsing the original files, SEG-Y traces and navigation in step 
(2) achieves this. But first, some conflicts have to be resolved:

### 5. SeismicLineGeometry CRS

The p1/90 claims that the numbers are CMP numbers `H0800 CO-ORDINATE LOCATION      CMP Position` - the numbers, however
match the SEG-Y files' short point numbers (byte 17). The parsing must therefore accept the correction from CMP to shot
point numbering, i.e., the location card key `C` must be changed to a `S`, or parsed as `S`. Roughly only every 5th shot
point is represented with a position. Shot point range is 1001-1468, in total 468 shot points.

### 6. SeismicLineGeometry CRS Correction

The SeismicLineGeometry CRS needs to be corrected to the same value as the SEG-Y SeismicTraceData.

<details>

<summary markdown="span">SeismicLineGeometry CRS, corrected</summary>

<OsduImportJSON>[SeismicLineGeometry, Full record](work-product-component/SeismicLineGeometry-2.json#only.data.SpatialArea.AsIngestedCoordinates.CoordinateReferenceSystemID|persistableReferenceCrs)</OsduImportJSON>

```json
{
  "data": {
    "SpatialArea": {
      "AsIngestedCoordinates": {
        "CoordinateReferenceSystemID": "partition-id:reference-data--CoordinateReferenceSystem:BoundProjected:EPSG::23031_EPSG::1613:",
        "persistableReferenceCrs": "{\"authCode\":{\"auth\":\"OSDU\",\"code\":\"23031024\"},\"lateBoundCRS\":{\"authCode\":{\"auth\":\"EPSG\",\"code\":\"23031\"},\"name\":\"ED_1950_UTM_Zone_31N\",\"type\":\"LBC\",\"ver\":\"PE_10_9_1\",\"wkt\":\"PROJCS[\\\"ED_1950_UTM_Zone_31N\\\",GEOGCS[\\\"GCS_European_1950\\\",DATUM[\\\"D_European_1950\\\",SPHEROID[\\\"International_1924\\\",6378388.0,297.0]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],PROJECTION[\\\"Transverse_Mercator\\\"],PARAMETER[\\\"False_Easting\\\",500000.0],PARAMETER[\\\"False_Northing\\\",0.0],PARAMETER[\\\"Central_Meridian\\\",3.0],PARAMETER[\\\"Scale_Factor\\\",0.9996],PARAMETER[\\\"Latitude_Of_Origin\\\",0.0],UNIT[\\\"Meter\\\",1.0],AUTHORITY[\\\"EPSG\\\",23031]]\"},\"name\":\"ED50 * EPSG-Nor S62 2001 / UTM zone 31N [23031,1613]\",\"singleCT\":{\"authCode\":{\"auth\":\"EPSG\",\"code\":\"1613\"},\"name\":\"ED_1950_To_WGS_1984_24\",\"type\":\"ST\",\"ver\":\"PE_10_9_1\",\"wkt\":\"GEOGTRAN[\\\"ED_1950_To_WGS_1984_24\\\",GEOGCS[\\\"GCS_European_1950\\\",DATUM[\\\"D_European_1950\\\",SPHEROID[\\\"International_1924\\\",6378388.0,297.0]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],GEOGCS[\\\"GCS_WGS_1984\\\",DATUM[\\\"D_WGS_1984\\\",SPHEROID[\\\"WGS_1984\\\",6378137.0,298.257223563]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],METHOD[\\\"Position_Vector\\\"],PARAMETER[\\\"X_Axis_Translation\\\",-90.365],PARAMETER[\\\"Y_Axis_Translation\\\",-101.13],PARAMETER[\\\"Z_Axis_Translation\\\",-123.384],PARAMETER[\\\"X_Axis_Rotation\\\",0.333],PARAMETER[\\\"Y_Axis_Rotation\\\",0.077],PARAMETER[\\\"Z_Axis_Rotation\\\",0.894],PARAMETER[\\\"Scale_Difference\\\",1.994],OPERATIONACCURACY[1.0],AUTHORITY[\\\"EPSG\\\",1613]]\"},\"type\":\"EBC\",\"ver\":\"PE_10_9_1\"}"
      }
    }
  }
}
```
</details>


### 7. SeismicLineGeometry P1/90 Parsing

With one record, as example, swap the `C` with `S` because the locations are actually shot point locations.

``` text
H2600 -NAME-><->---<-SP-><---LAT--><--LONG---><--EAST-><-NORTH-><-DEP><D><TIME>-
SST0299-05005        1001582613.93N  15046.97E 432642.36478112.9   0.0
```

1. Capture the schema for the AnyCrsFeatureCollection properties in `Kind`, and
2. place the line header essence for GIS use in the FeatureProperties:

<details>

<summary markdown="span">Parsed TraceNavigation, Line Header</summary>

<OsduImportJSON>[TraceNavigation P1/90, Full record](content/ST0299-CMP-05005.p190.json#only.SpatialLocation.AsIngestedCoordinates.features[0].properties.Kind|FeatureProperties)</OsduImportJSON>

```json
{
  "SpatialLocation": {
    "AsIngestedCoordinates": {
      "features": {
        "properties": {
          "Kind": "osdu:wks:AbstractGeoJson.PropertiesSeismic2DLineNavigation:1.0.0",
          "FeatureProperties": {
            "LineName": "ST0299-05005",
            "PointTypes": [
              "ShotPointNumbers"
            ]
          }
        }
      }
    }
  }
}
```
</details>

3. Parse the Easting and Northing and place them as coordinate values into the AsIngestedCoordinates.

<details>

<summary markdown="span">Parsed TraceNavigation, first coordinate</summary>

<OsduImportJSON>[TraceNavigation P1/90, Full record](content/ST0299-CMP-05005.p190.json#only.SpatialLocation.AsIngestedCoordinates.features[0].geometry.coordinates[0])</OsduImportJSON>

```json
{
  "SpatialLocation": {
    "AsIngestedCoordinates": {
      "features": {
        "geometry": {
          "coordinates": [
            [
              432642.3,
              6478112.9
            ]
          ]
        }
      }
    }
  }
}
```
</details>

4. Parse the `C` records of the P1/90 as `S` (shot point) records and place them in PointsProperties.

<details>

<summary markdown="span">Parsed TraceNavigation, first shot-point label</summary>

<OsduImportJSON>[TraceNavigation P1/90, Full record](content/ST0299-CMP-05005.p190.json#only.SpatialLocation.AsIngestedCoordinates.features[0].properties.PointsProperties.ShotPointNumbers[0])</OsduImportJSON>

```json
{
  "SpatialLocation": {
    "AsIngestedCoordinates": {
      "features": {
        "properties": {
          "PointsProperties": {
            "ShotPointNumbers": [
              1001
            ]
          }
        }
      }
    }
  }
}
```
</details>

5. Convert/transform the locations to WGS 84 using the OSDU
      [CRS Converter service /v3/ConvertGeoJson](https://community.opengroup.org/osdu/platform/system/reference/crs-conversion-service/-/blob/master/docs/v3/api_spec/crs_converter_openapi.json).
6. Place the result in Wgs84Coordinates, which is then 'annotated' GeoJSON, consumable by any GIS system.

<details>

<summary markdown="span">Parsed TraceNavigation, converted/transformed first coordinate in WGS 84 GeoJSON</summary>

<OsduImportJSON>[TraceNavigation P1/90, Full record](content/ST0299-CMP-05005.p190.json#only.SpatialLocation.Wgs84Coordinates.features[0].geometry.coordinates[0])</OsduImportJSON>

```json
{
  "SpatialLocation": {
    "Wgs84Coordinates": {
      "features": {
        "geometry": {
          "coordinates": [
            [
              1.844797612319489,
              58.43658689280604
            ]
          ]
        }
      }
    }
  }
}
```
</details>

7. Complete the metadata for the line:
   1. Content `SchemaKind`
   2. Relationship to the `OriginalSeismicLineNavigationID` 
   3. `LineSegment` metadata - commonly only one element; note the captured state of extrapolation/interpolation and the
      shotpoint range summary.

<details>

<summary markdown="span">Parsed TraceNavigation, Metadata</summary>

<OsduImportJSON>[TraceNavigation P1/90, Full record](content/ST0299-CMP-05005.p190.json#only.SchemaKind|OriginalSeismicLineNavigationID|LineSegments)</OsduImportJSON>

```json
{
  "SchemaKind": "osdu:wks:content--TraceNavigation:1.0.0",
  "OriginalSeismicLineNavigationID": "partition-id:work-product-component--SeismicLineGeometry:ST00299-CMP-05005:",
  "LineSegments": [
    {
      "NavigationLineName": "ST00299-CMP-05005",
      "NumberOfLocations": 95,
      "ShotPointRange": {
        "Start": 1001,
        "End": 1486
      },
      "IsExtrapolated": false,
      "IsInterpolated": false
    }
  ]
}
```
</details>

8. Upload the content--TraceNavigation ([content record](content/ST0299-CMP-05005.p190.json)) to the File or dataset Service.
9. Associate the content to [dataset--File.SeismicLineGeometry](dataset/File.SeismicLineGeometry-NavOnly.json).  
10. As a result, a GIS/consumer friendly version of the parsed navigation can be created as artefact in the 
   [work-product-component--SeismicLineGeometry record](work-product-component/SeismicLineGeometry-3.json), referring to a
      dataset--File.SeismicLineGeometry.

<details>

<summary markdown="span">work-product-component--SeismicLineGeometry, updated with Artefact</summary>

<OsduImportJSON>[SeismicLineGeometry, Full record](work-product-component/SeismicLineGeometry-3.json#only.data.Artefacts[0])</OsduImportJSON>

```json
{
  "data": {
    "Artefacts": [
      {
        "RoleID": "partition-id:reference-data--ArtefactRole:ConvertedContent:",
        "ResourceKind": "osdu:wks:dataset--File.SeismicLineGeometry:1.0.0",
        "ResourceID": "partition-id:dataset--File.SeismicLineGeometry:NavOnly-b08e2a77-cc1c-44c3-9fa6-c48f0d33e394:"
      }
    ]
  }
}
```
</details>

Now the generated Wgs84Coordinates can be placed into a GIS viewer or [geojson.io](https://geojson.io/). The resulting
geometry is put into the context of the 3D Volve dataset as background:

![Overview Map](Illustrations/MapVolveOverview.png)
**Overview Map**

![](Illustrations/MapVolveDetail.png)
**Detailed Map**

## SeismicTraceData

Next the SeismicTraceData:

### 8. Merging Navigation and Trace Data

1. Assuming that the navigation data are taken as the basis for the seismic trace locations, the seismic traces have to
   be matched to the navigation trace numbers. This can be done via the shot point numbers.
2. The trace ranges in the seismic and the navigation data, however, do not exactly align. To create locations for the
   traces at the beginning of the line, the navigation data must be extrapolated.
   1. Determine the ShotPoint-to-CommonMidPoint ratio.
   2. Extrapolate and interpolate
   3. Record the settings in NavigationInfo.LineSegments[]. Typically, there is only one line segment, except for merged
      seismic lines.
3. Consumers wish to deal with an easy to consume navigation matching the seismic traces 1:1.
   1. Extrapolate line locations for the seismic traces not covered in the navigation
   2. Interpolate trace locations such that each trace has a location and a set of labels, shot point and CMP.
   3. Extrapolations and interpolations are linear in the coordinate reference systems 'as ingested', in our example
      BoundProjected:EPSG::23031_EPSG::1613.
   4. Use the AsIngestedCoordinates data structure to convert/transform the trace locations to WGS 84 using the OSDU
      [CRS Converter service /v3/ConvertGeoJson](https://community.opengroup.org/osdu/platform/system/reference/crs-conversion-service/-/blob/master/docs/v3/api_spec/crs_converter_openapi.json).
   5. Place the result in Wgs84Coordinates, which is then 'annotated' GeoJSON, consumable by any GIS system.

### 9. Persist and link the TraceNavigation Content

   1. Upload the content--TraceNavigation to the File or dataset Service 
      ([content record](content/TraceNav.ST0299-05005_MIG_FIN.json)).
   2. Associate the content to dataset--File.SeismicLineGeometry.
   3. Record the dataset id as artefact in the SeismicTraceData data.Artefacts[].ResourceID.

## Consumption

Seismic viewer and seismic interpretation applications can now simply associate, by index, each trace in the
SeismicTraceData to the coordinates and labels in the content--TraceNavigation.

An individual trace location can be highlighted on the map and vice versa, a pick on the map can identify the
closest trace.

# Notes:

Download commands for AWS s3 content:
1. SEG-Y file:<br>`aws s3 cp s3://osdu-seismic-test-data/volve/seismic/st0299/ST0299-05005+MIG_FIN.segy ST0299-05005_MIG_FIN.segy --no-sign-request`
2. p1/90 navigation:<br>`aws s3 ls s3://osdu-seismic-test-data/volve/seismic/st0299/ST0299-05005+MIG_FIN.p190 --no-sign-request`