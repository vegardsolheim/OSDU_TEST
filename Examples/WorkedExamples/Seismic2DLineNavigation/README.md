# Seismic Line Geometry 'Content'


## OpenTestData

Taking the Open Test Data for Volve as example case with a SEG-Y file and a separate navigation file:

1. SEG-Y `ST0299-05005+MIG_FIN.segy` 
   ([OpenTestData location](https://community.opengroup.org/osdu/platform/data-flow/data-loading/open-test-data/-/blob/master/rc--3.0.0/4-instances/Volve/work-products/seismics_1_2_0/load_ST0299-05005%2BMIG_FIN-segy.json#L136-142))
   claims to have 1034 traces, in reality there are only 984 when downloading the SEG-Y from s3. First shot point (1001) 
   and first CMP (2100) are correct. The CRS seems correct, Norwegian sector, South of 62 degrees North 
   (BoundProjected:EPSG::23031_EPSG::1613).
2. The matching seismic navigation file is `ST0299-CMP-05005.p190` 
   ([OpenTestData location](https://community.opengroup.org/osdu/platform/data-flow/data-loading/open-test-data/-/blob/master/rc--3.0.0/4-instances/Volve/work-products/seismics_1_2_0/load_ST0299-05005%2BMIG_FIN_segp1.json#L246-251)).
   The advertised FirstCMP is in fact the first shot point (1001) 
   ([OpenTestData](https://community.opengroup.org/osdu/platform/data-flow/data-loading/open-test-data/-/blob/master/rc--3.0.0/4-instances/Volve/work-products/seismics_1_2_0/load_ST0299-05005%2BMIG_FIN_segp1.json#L136-137))
   The coordinate reference system is the one for the UK sector (BoundProjected:EPSG::23031_EPSG::1133) and different 
   from the SEG-Y file's CRS. The navigation file confirms `H1400 GEODETIC DATUM SURVEYED   ED50(NOR)S62` with the 
   7-parameter values for EPSG::1613.

## Initial Ingestion

3. It is possible to use manifest based ingestion to register the work-product-components/dataset pairs using the resources in the OpenTestData for
   1. SEG-Y: [ST0299-05005+MIG_FIN.segy](https://community.opengroup.org/osdu/platform/data-flow/data-loading/open-test-data/-/blob/master/rc--3.0.0/4-instances/Volve/work-products/seismics_1_2_0/load_ST0299-05005%2BMIG_FIN-segy.json#L136-142)
   2. Navigation: [ST0299-CMP-05005.p190](https://community.opengroup.org/osdu/platform/data-flow/data-loading/open-test-data/-/blob/master/rc--3.0.0/4-instances/Volve/work-products/seismics_1_2_0/load_ST0299-05005%2BMIG_FIN_segp1.json)
4. This concludes the initial ingestion as per (1) in the diagram:
   1. a work-product-component--SeismicLineGeometry referring to the p190 (content: [record](records/ST0299-CMP-05005.p190)) file via dataset--File.Generic;
   2. a work-product-component--SeismicTraceData record referring to a dataset--FileCollection.SEGY.

![Workflow](Illustrations/SeismicLineGeometry.Workflow1.png)

## Parsing/Matching

Generally, the navigation provided by the surveyors is the trusted position information and needs to be aligned with the
SeismicTraceData trace numbering and trace locations. Parsing the original files, SEG-Y traces and navigation in step 
(2) achieves this. But first, some conflicts have to be resolved:

5. The p1/90 claims that the numbers are CMP numbers `H0800 CO-ORDINATE LOCATION      CMP Position` - the numbers,
   however match the SEG-Y files' short point numbers (byte 17). The parsing must therefore accept the correction from
   CMP to shot point numbering, i.e., the location card key `C` must be changed to a `S`. Roughly only every 5th shot
   point is represented with a position. Shot point range is 1001-1468, in total 468 shot points. 
6. The SeismicLineGeometry CRS needs to be corrected to the same value as the SEG-Y SeismicTraceData.
   1. Convert/transform the locations to WGS 84 using the OSDU
      [CRS Converter service /v3/ConvertGeoJson](https://community.opengroup.org/osdu/platform/system/reference/crs-conversion-service/-/blob/master/docs/v3/api_spec/crs_converter_openapi.json).
   2. Place the result in Wgs84Coordinates, which is then 'annotated' GeoJSON, consumable by any GIS system.
   3. Upload the content--GeoJSON.TraceNavigation ([record](records/ST0299-CMP-05005.p190.json)) to the File or dataset Service.
   4. Associate the content to dataset--File.SeismicLineGeometry.   
   5. As a result, a GIS/consumer friendly version of the parsed navigation can be created as artefact, referring to a
      dataset--File.SeismicLineGeometry.

Next the SeismicTraceData:

7. Assuming that the navigation data are taken as the basis for the seismic trace locations, the seismic traces have to
   be matched to the navigation trace numbers. This can be done via the shot point numbers.
8. The trace ranges in the seismic and the navigation data, however, do not exactly align. To create locations for the
   traces at the beginning of the line, the navigation data must be extrapolated.
   1. Determine the ShotPoint-to-CommonMidPoint ratio.
   2. Extrapolate and interpolate
   3. Record the settings in NavigationInfo.LineSegments[]. Typically there is only one line segment, except for merged
      seismic lines.
9. Consumers wish to deal with an easy to consume navigation matching the seismic traces 1:1.
   1. Extrapolate line locations for the seismic traces not covered in the navigation
   2. Interpolate trace locations such that each trace has a location and a set of labels, shot point and CMP.
   3. Extrapolations and interpolations are linear in the coordinate reference systems 'as ingested', in our example
      BoundProjected:EPSG::23031_EPSG::1613.
   4. Use the AsIngestedCoordinates data structure to convert/transform the trace locations to WGS 84 using the OSDU
      [CRS Converter service /v3/ConvertGeoJson](https://community.opengroup.org/osdu/platform/system/reference/crs-conversion-service/-/blob/master/docs/v3/api_spec/crs_converter_openapi.json).
   5. Place the result in Wgs84Coordinates, which is then 'annotated' GeoJSON, consumable by any GIS system.
10. Persist the content:
   1. Upload the content--GeoJSON.TraceNavigation to the File or dataset Service 
      ([record](records/TraceNav.ST0299-05005_MIG_FIN.json)).
   2. Associate the content to dataset--File.SeismicLineGeometry.
   3. Record the dataset id as artefact in the SeismicTraceData data.Artefacts[].ResourceID.
11. Seismic viewer and seismic interpretation applications can now simply associate, by index, each trace in the SeismicTraceData to the
    coordinates and labels in the content--GeoJSON.TraceNavigation.
12. An individual trace location can be highlighted on the map and vice versa, a pick on the map can identify the
    closest trace.

# Notes:

Download commands for AWS s3 content:
1. SEG-Y file:<br>`aws s3 cp s3://osdu-seismic-test-data/volve/seismic/st0299/navigation_2D/ST0299-CMP-05005.p190 --no-sign-request`
2. p1/90 navigation:<br>`aws s3 ls s3://osdu-seismic-test-data/volve/seismic/st0299/ST0299-05005+MIG_FIN.p190 --no-sign-request`