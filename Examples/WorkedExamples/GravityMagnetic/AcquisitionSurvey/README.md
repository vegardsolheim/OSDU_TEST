<a name="TOC"></a>

[[_TOC_]]

# Gravity Magnetic Acquisition Survey, Falcon NT/P66

## File and Document

The examples are built based on the [Falcon Airborne Gavity Gradiometry Survey](../../GravityMagnetic/AcquisitionSurvey/content/Falcon_Acquisition_Final_Report_1663.pdf)
The document itself is represented by a
generic `work-product-component--Document` referring to a `dataset--File.Generic` as Word .PDF.

<details>

<summary markdown="span">Completion Report, <code>dataset--File.Generic</code> example.</summary>

<OsduImportJSON>[Generic File (PDF), Full record](../../GravityMagnetic/AcquisitionSurvey/records/File.Generic-Falcon-Acquisition-Report.json#only.data)</OsduImportJSON>

```json
{
  "data": {
    "Name": "Falcon Airborne Gravity Gradiometer and Magnetic Geophysical Survey",
    "Description": "Acquisition and Processing Report; NT/P66; Survey Flown June 2004; FAS Job# 1663.",
    "TotalSize": "56939200",
    "EncodingFormatTypeID": "partition-id:reference-data--EncodingFormatType:application%2Fpdf:",
    "DatasetProperties": {
      "FileSourceInfo": {
        "FileSource": "s3://bhp-data/wcr/NT/P66/Falcon_Acquisition_Final_Report_1663.doc",
        "PreloadFilePath": "https://gitlab.opengroup.org/osdu/subcommittees/data-def/projects/seismic/docs/-/blob/master/Design%20Documents/GravityMagnetic/Falcon_Acquisition_Final_Report_1663.pdf",
        "Name": "Falcon_Airborne_Gravity_Gradiometer_Magnetic_Geophysical_SurveyAcquisition_Job1663.pdf",
        "FileSize": "56939200"
      }
    }
  }
}
```
</details>



<details>

<summary markdown="span">Completion Report, <code>work-product-component--Document</code> example.</summary>

<OsduImportJSON>[Document WPC, Full record](../../GravityMagnetic/AcquisitionSurvey/records/Document-SurveyAcquisition-Report-Falcon.json#only.data)</OsduImportJSON>

```json
{
  "data": {
    "TechnicalAssuranceID": "partition-id:reference-data--TechnicalAssuranceType:Certified:",
    "Datasets": [
      "partition-id:dataset--File.Generic:Falcon_SurveyAcquisitionReport_NT-P66:"
    ],
    "Artefacts": [],
    "Name": "Falcon Airborne Gravity Gradiometer and Magnetic Geophysical Survey",
    "Description": "Acquisition and Processing Report; NT/P66; Survey Flown June 2004; FAS Job# 1663",
    "CreationDateTime": "2023-02-13T09:13:15.55Z",
    "Tags": [
      "Example Tags"
    ],
    "SpatialPoint": {
      "AsIngestedCoordinates": {
        "type": "AnyCrsFeatureCollection",
        "CoordinateReferenceSystemID": "partition-id:reference-data--CoordinateReferenceSystem:BoundProjected:EPSG::28349_EPSG::1150:",
        "persistableReferenceCrs": "{\"authCode\":{\"auth\":\"OSDU\",\"code\":\"28349001\"},\"lateBoundCRS\":{\"authCode\":{\"auth\":\"EPSG\",\"code\":\"28349\"},\"name\":\"GDA_1994_MGA_Zone_49\",\"type\":\"LBC\",\"ver\":\"PE_10_9_1\",\"wkt\":\"PROJCS[\\\"GDA_1994_MGA_Zone_49\\\",GEOGCS[\\\"GCS_GDA_1994\\\",DATUM[\\\"D_GDA_1994\\\",SPHEROID[\\\"GRS_1980\\\",6378137.0,298.257222101]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],PROJECTION[\\\"Transverse_Mercator\\\"],PARAMETER[\\\"False_Easting\\\",500000.0],PARAMETER[\\\"False_Northing\\\",10000000.0],PARAMETER[\\\"Central_Meridian\\\",111.0],PARAMETER[\\\"Scale_Factor\\\",0.9996],PARAMETER[\\\"Latitude_Of_Origin\\\",0.0],UNIT[\\\"Meter\\\",1.0],AUTHORITY[\\\"EPSG\\\",28349]]\"},\"name\":\"GDA94 * EPSG-Aus / Map Grid of Australia zone 49 [28349,1150]\",\"singleCT\":{\"authCode\":{\"auth\":\"EPSG\",\"code\":\"1150\"},\"name\":\"GDA_1994_To_WGS_1984\",\"type\":\"ST\",\"ver\":\"PE_10_9_1\",\"wkt\":\"GEOGTRAN[\\\"GDA_1994_To_WGS_1984\\\",GEOGCS[\\\"GCS_GDA_1994\\\",DATUM[\\\"D_GDA_1994\\\",SPHEROID[\\\"GRS_1980\\\",6378137.0,298.257222101]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],GEOGCS[\\\"GCS_WGS_1984\\\",DATUM[\\\"D_WGS_1984\\\",SPHEROID[\\\"WGS_1984\\\",6378137.0,298.257223563]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],METHOD[\\\"Position_Vector\\\"],PARAMETER[\\\"X_Axis_Translation\\\",0.0],PARAMETER[\\\"Y_Axis_Translation\\\",0.0],PARAMETER[\\\"Z_Axis_Translation\\\",0.0],PARAMETER[\\\"X_Axis_Rotation\\\",0.0],PARAMETER[\\\"Y_Axis_Rotation\\\",0.0],PARAMETER[\\\"Z_Axis_Rotation\\\",0.0],PARAMETER[\\\"Scale_Difference\\\",0.0],OPERATIONACCURACY[3.2],AUTHORITY[\\\"EPSG\\\",1150]]\"},\"type\":\"EBC\",\"ver\":\"PE_10_9_1\"}",
        "features": [
          {
            "type": "AnyCrsFeature",
            "geometry": {
              "type": "AnyCrsPoint",
              "coordinates": [
                689960.85,
                7811747.53
              ]
            },
            "properties": {}
          }
        ]
      },
      "Wgs84Coordinates": {
        "type": "FeatureCollection",
        "features": [
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                112.81324757107716,
                -19.7808907610266
              ]
            },
            "properties": {}
          }
        ]
      },
      "AppliedOperations": [
        "conversion from GDA_1994_MGA_Zone_49 to GCS_GDA_1994; 1 points converted",
        "transformation GCS_GDA_1994 to GCS_WGS_1984 using GDA_1994_To_WGS_1984; 1 points successfully transformed"
      ]
    },
    "GeoContexts": [
      {
        "GeoPoliticalEntityID": "partition-id:master-data--GeoPoliticalEntity:P66:",
        "GeoTypeID": "partition-id:reference-data--GeoPoliticalEntityType:BlockID:"
      },
      {
        "BasinID": "partition-id:master-data--Basin:NT:",
        "GeoTypeID": "partition-id:reference-data--BasinType:PassiveMargin:"
      }
    ],
    "SubmitterName": "BHP Billiton",
    "BusinessActivities": [
      "Exploration"
    ],
    "AuthorIDs": [
      "Fugro Airborne Surveys"
    ],
    "LineageAssertions": [
      {
        "ID": "partition-id:master-data--GravityMagneticAcquisitionSurvey:Falcon-FAS1663:",
        "LineageRelationshipType": "partition-id:reference-data--LineageRelationshipType:Direct"
      }
    ],
    "DocumentTypeID": "partition-id:reference-data--DocumentType:SurveyAcquisitionReport:",
    "NumberOfPages": 20,
    "SubTitle": "Acquisition and Processing Report",
    "DocumentSubject": "Falcon Airborne Gravity Gradiometer and Magnetic Geophysical Survey",
    "DatePublished": "2004-06-01",
    "DocumentLanguage": "English",
    "ExtensionProperties": {}
  }
}
```
</details>

[Back to TOC](#TOC)

#### Figure 1. Location Map

![Illustrations/KKS1-location.png](../../GravityMagnetic/AcquisitionSurvey/illustrations/Figure%201%20Survey%20Area%20NT-P66.png)

#### Figure 2. Conceptual Model

The current release of gravity and magnetic geophysical data only supports the survey acquisition as a master-data group type. Future releases are expected to include futher objects such as a processing activity, processed data channels, grids and maps.  

![GravMag_Overview_WorkedExample.png](../../GravityMagnetic/AcquisitionSurvey/illustrations/GravMag_Overview_WorkedExample.png)


[Back to TOC](#TOC)

## Gravity Magnetic Acquisition Survey Schema

The Gravity Magnetic Acquisition Survey schema is of a group type master-data and the schema documentation can be found [here](../../../../E-R/master-data/GravityMagneticAcquisitionSurvey.1.0.0.md). 

A Gravity Magnetic Acquisition Survey record captures the information related to a particular gravity, including gravity gradiometry, and magnetic geophysical acquisition survey. Information captured includes properties related to the overall acquisition project activity, such as financial and human resources information, location, spatial and technical assurance information, and gravity and magnetic survey acquisition specific properties such as; an array of data acquisition types, for example gravity, gradiometry, and magnetic, the platform method, such as land, airborne, marine, satellite and wellbore, the details of all the equipment used to acquire the geophysical data and the flying parameters for airborne surveys.

Relationships to other objects can be seen in figure 2 above and include; [SeismicAcquisitionSurvey](../../../../E-R/master-data/SeismicAcquisitionSurvey.1.4.0.md) record, applicable when gravity and magnetic surveys are carried out at the same time as a seismic survey, typically through a marine platform, and a [Wellbore](../../../../E-R/master-data/Wellbore.1.4.0.md) record, applicable  when gravity and magnetic surveys are acquired from a borehole or wellbore platform. When a wellbore survey is acquired the included wellbore [VerticalMeasurement](../../../../E-R/abstract/AbstractFacilityVerticalMeasurement.1.0.0.md) properties may also be required to be captured to identify the zero datum for that survey. 

Time-lapse or 4D acquisition surveys are accommodated by populating the `PrecedingTimeLapseSurveyID` property. This property identifies the preceding Gravity Magnetic Acquisition Survey by the `GravityMagneticAcquisitionSurveyID`. The first survey record in the sequence has an empty or absent `PrecedingTimeLapseSurveyID` property.


### Below is a schema fragment of the GravityMagneticAcquisitionSurvey .data block with example values

<details>

<summary markdown="span">GravityMagneticAcquisitionSurvey - Data Block, <code>master-data--GravityMagneticAcquisitionSurvey</code> example.</summary>

<OsduImportJSON>[FalconGravityMagneticAcquisitionSurvey.1.0.0](records/FalconGravityMagneticAcquisitionSurvey.1.0.0.json#only.data.Datasets|DataAcquisitionTypeIDs|AcquisitionPlatformMethodID|OperatingEnvironmentIDs|AreaCalculated|AreaNominal|AverageStationDistance|EquipmentDetails|AcquisitionDateRange|ServiceCompanyID|Remarks|VerticalMeasurement|MovingPlatform|PrecedingTimeLapseSurveyID)</OsduImportJSON>

```json
{
  "data": {
    "Datasets": {},
    "DataAcquisitionTypeIDs": [
      "namespace:reference-data--GravityMagneticDataAcquisitionType:GravityGradiometry:",
      "namespace:reference-data--GravityMagneticDataAcquisitionType:Magnetic:"
    ],
    "AcquisitionPlatformMethodID": "namespace:reference-data--GravityMagneticAcquisitionPlatform:Airborne:",
    "OperatingEnvironmentIDs": [
      "namespace:reference-data--OperatingEnvironment:Offshore:"
    ],
    "AreaCalculated": 3742000,
    "AreaNominal": 3742000,
    "AverageStationDistance": 12345.6,
    "EquipmentDetails": [
      {
        "Name": "Falcon Airborne Gravity Gradiometer",
        "Manufacturer": "Lockheed Martin",
        "Model": "Falcon Galileo AGG System",
        "SerialNumber": "Example SerialNumber",
        "Remarks": [
          {
            "RemarkSequenceNumber": 1,
            "Remark": "The AGG System is based on existing gravity gradiometer technology and has\nbeen optimized for airborne mineral exploration. The system is capable of supporting surveying activities in areas ranging from 1,000 ft below sea level to 13,000 ft above sea level with aircraft speeds from 70 to 130 knots. The AGG data streams were digitally recorded at different rates on removable drives installed in the AGG electronics rack.",
            "RemarkSource": "Acquisition Report",
            "RemarkDate": "2023-09-28"
          },
          {
            "RemarkSequenceNumber": 2,
            "Remark": "The FALCON\u00ae Airborne Gravity Gradiometry (AGG) family of technologies has been jointly developed by Xcalibur Multiphysics, BHP, and Lockheed Martin over the last 20 years. This has led to the only AGG instrument that is specifically designed to deal with the rigors of high-resolution data collection in a dynamic airborne environment.",
            "RemarkSource": "Xcalibur Multiphysics",
            "RemarkDate": "2023-09-28"
          }
        ]
      },
      {
        "Name": "Scintrex CS-2",
        "Manufacturer": "Scintrex",
        "Model": "CS-2 cesium",
        "SerialNumber": "Example SerialNumber",
        "Remarks": [
          {
            "RemarkSequenceNumber": 1,
            "Remark": "The ground magnetometer is Geometrics G-823B cesium sensor sampling at 1Hz",
            "RemarkSource": "Acquisition Report",
            "RemarkDate": "2023-09-28"
          },
          {
            "RemarkSequenceNumber": 2,
            "Remark": "The airborne cesium magnetometer mounted within the stinger is a Scintrex CS-2 magnetometer having a noise envelope of 0.002nT pk-pk in 0.01-1Hz bandwidth.  The ground magnetometer is Geometrics G-823B cesium sensor sampling at 1Hz",
            "RemarkSource": "Acquisition Report",
            "RemarkDate": "2023-09-28"
          }
        ]
      }
    ],
    "AcquisitionDateRange": {
      "StartDate": "2004-06-10",
      "EndDate": "2004-06-24"
    },
    "ServiceCompanyID": "namespace:master-data--Organisation:Fugro:",
    "Remarks": [
      {
        "RemarkSequenceNumber": 1,
        "Remark": "Fugro Airborne Surveys Pty Ltd conducted a high-sensitivity aeromagnetic and gravity gradiometer survey over NT/P66 an offshore area on the Western Australia, Northern Territory border, under contract with BHP Billiton. The survey was flown from the Kununurra airport in Western Australia. ",
        "RemarkSource": "Acquisition Report",
        "RemarkDate": "2023-09-28"
      }
    ],
    "VerticalMeasurement": {
      "EffectiveDateTime": "2023-02-13T09:13:15.55Z",
      "VerticalMeasurement": 12345.6,
      "TerminationDateTime": "2020-02-13T09:13:15.55Z",
      "VerticalMeasurementTypeID": "namespace:reference-data--VerticalMeasurementType:ArbitraryPoint:",
      "VerticalMeasurementPathID": "namespace:reference-data--VerticalMeasurementPath:MeasuredDepth:",
      "VerticalMeasurementSourceID": "namespace:reference-data--VerticalMeasurementSource:DRL:",
      "WellboreTVDTrajectoryID": "namespace:work-product-component--WellboreTrajectory:WellboreTrajectory-911bb71f-06ab-4deb-8e68-b8c9229dc76b:",
      "VerticalMeasurementUnitOfMeasureID": "namespace:reference-data--UnitOfMeasure:m:",
      "VerticalCRSID": "namespace:reference-data--CoordinateReferenceSystem:BoundProjected:EPSG::32021_EPSG::15851:",
      "VerticalReferenceID": "Example VerticalReferenceID",
      "VerticalReferenceEntityID": "namespace:master-data--Rig:SomeUniqueRigID:",
      "VerticalMeasurementDescription": "Example VerticalMeasurementDescription"
    },
    "MovingPlatform": {
      "IsMovingPlatformSurvey": true,
      "SamplingIntervalTime": 0.1,
      "CalculatedLineLength": 7485000,
      "NominalLineLength": 7485000,
      "PrimaryLineSpacing": 500,
      "TieLineSpacing": 10000,
      "FlyingHeightParameters": {
        "ClearanceMethodID": "namespace:reference-data--AirborneClearanceMethod:Constant:",
        "MeasurementInstrumentationIDs": [
          "namespace:reference-data--AirborneInstrumentation:Laser:",
          "namespace:reference-data--AirborneInstrumentation:Radar:",
          "namespace:reference-data--AirborneInstrumentation:GPS:"
        ],
        "VerticalCoordinateReferenceSystemID": "namespace::reference-data--CoordinateReferenceSystem:Projected:EPSG::32751:",
        "ExternalTopographicalInformation": "SRTM  v3",
        "AverageFlyingHeight": 120
      },
      "SeismicAcquisitionSurveyID": "namespace:master-data--SeismicAcquisitionSurvey:SomeUniqueSeismicAcquisitionSurveyID:",
      "PlatformName": "Cessna 208B, Grand Caravan, registration VH-FAY"
    },
    "PrecedingTimeLapseSurveyID": "namespace:master-data--GravityMagneticAcquisitionSurvey:SomeUniqueGravityMagneticAcquisitionSurveyID:"
  }
}
```
</details>

[Back to TOC](#TOC)

### Below is a complete, GravityMagneticAcquisitionSurvey generated schema with example values

<details>

<summary markdown="span">GravityMagneticAcquisitionSurvey, <code>master-data--GravityMagneticAcquisitionSurvey</code> example.</summary>

<OsduImportJSON>[FalconGravityMagneticAcquisitionSurvey.1.0.0](records/FalconGravityMagneticAcquisitionSurvey.1.0.0.json#only.data)</OsduImportJSON>

```json
{
  "data": {
    "ResourceHomeRegionID": "namespace:reference-data--OSDURegion:AWSEastUSA:",
    "ResourceHostRegionIDs": [
      "namespace:reference-data--OSDURegion:AWSEastUSA:"
    ],
    "ResourceCurationStatus": "namespace:reference-data--ResourceCurationStatus:Created:",
    "ResourceLifecycleStatus": "namespace:reference-data--ResourceLifecycleStatus:Loading:",
    "ResourceSecurityClassification": "namespace:reference-data--ResourceSecurityClassification:Public:",
    "Source": "Australian NOPTA Database",
    "ExistenceKind": "namespace:reference-data--ExistenceKind:Actual:",
    "NameAliases": [
      {
        "AliasName": "NT/P66",
        "AliasNameTypeID": "namespace:reference-data--AliasNameType:RegulatoryIdentifier:",
        "DefinitionOrganisationID": "namespace:master-data--Organisation:NOPTA:",
        "EffectiveDateTime": "2023-02-13T09:13:15.55Z",
        "TerminationDateTime": "2023-02-13T09:13:15.55Z"
      }
    ],
    "GeoContexts": [
      {
        "GeoPoliticalEntityID": "namespace:master-data--GeoPoliticalEntity:P66:",
        "GeoTypeID": "namespace:reference-data--GeoPoliticalEntityType:Area:"
      },
      {
        "BasinID": "namespace:master-data--Basin:Bonaparte:",
        "GeoTypeID": "namespace:reference-data--BasinType:PassiveMargin:"
      },
      {
        "FieldID": "namespace:master-data--Field:P66:",
        "GeoTypeID": "Field"
      },
      {
        "PlayID": "namespace:master-data--Play:P66A1:",
        "GeoTypeID": "namespace:reference-data--PlayType:CarbonCaptureAndStorage:"
      },
      {
        "ProspectID": "namespace:master-data--Prospect:P66A:",
        "GeoTypeID": "namespace:reference-data--ProspectType:Structural.Anticline:"
      }
    ],
    "SpatialLocation": {
      "SpatialLocationCoordinatesDate": "2004-02-13T09:13:15.55Z",
      "QuantitativeAccuracyBandID": "namespace:reference-data--QuantitativeAccuracyBand:Length.LessThan1m:",
      "QualitativeSpatialAccuracyTypeID": "namespace:reference-data--QualitativeSpatialAccuracyType:Assumed:",
      "CoordinateQualityCheckPerformedBy": "Example CoordinateQualityCheckPerformedBy",
      "CoordinateQualityCheckDateTime": "2023-02-13T09:13:15.55Z",
      "CoordinateQualityCheckRemarks": [
        "Good as Gold"
      ],
      "AsIngestedCoordinates": {
        "type": "AnyCrsFeatureCollection",
        "CoordinateReferenceSystemID": "namespace::reference-data--CoordinateReferenceSystem:Projected:EPSG::32751:",
        "VerticalCoordinateReferenceSystemID": "namespace::reference-data--CoordinateReferenceSystem:Projected:EPSG::32751:",
        "VerticalUnitID": "namespace:reference-data--UnitOfMeasure:m:",
        "persistableReferenceCrs": "{\"authCode\":{\"auth\":\"OSDU\",\"code\":\"32021079\"},\"lateBoundCRS\":{\"authCode\":{\"auth\":\"EPSG\",\"code\":\"32021\"},\"name\":\"NAD_1927_StatePlane_North_Dakota_South_FIPS_3302\",\"type\":\"LBC\",\"ver\":\"PE_10_9_1\",\"wkt\":\"PROJCS[\\\"NAD_1927_StatePlane_North_Dakota_South_FIPS_3302\\\",GEOGCS[\\\"GCS_North_American_1927\\\",DATUM[\\\"D_North_American_1927\\\",SPHEROID[\\\"Clarke_1866\\\",6378206.4,294.9786982]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],PROJECTION[\\\"Lambert_Conformal_Conic\\\"],PARAMETER[\\\"False_Easting\\\",2000000.0],PARAMETER[\\\"False_Northing\\\",0.0],PARAMETER[\\\"Central_Meridian\\\",-100.5],PARAMETER[\\\"Standard_Parallel_1\\\",46.18333333333333],PARAMETER[\\\"Standard_Parallel_2\\\",47.48333333333333],PARAMETER[\\\"Latitude_Of_Origin\\\",45.66666666666666],UNIT[\\\"Foot_US\\\",0.3048006096012192],AUTHORITY[\\\"EPSG\\\",32021]]\"},\"name\":\"NAD27 * OGP-Usa Conus / North Dakota CS27 South zone [32021,15851]\",\"singleCT\":{\"authCode\":{\"auth\":\"EPSG\",\"code\":\"15851\"},\"name\":\"NAD_1927_To_WGS_1984_79_CONUS\",\"type\":\"ST\",\"ver\":\"PE_10_9_1\",\"wkt\":\"GEOGTRAN[\\\"NAD_1927_To_WGS_1984_79_CONUS\\\",GEOGCS[\\\"GCS_North_American_1927\\\",DATUM[\\\"D_North_American_1927\\\",SPHEROID[\\\"Clarke_1866\\\",6378206.4,294.9786982]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],GEOGCS[\\\"GCS_WGS_1984\\\",DATUM[\\\"D_WGS_1984\\\",SPHEROID[\\\"WGS_1984\\\",6378137.0,298.257223563]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],METHOD[\\\"NADCON\\\"],PARAMETER[\\\"Dataset_conus\\\",0.0],OPERATIONACCURACY[5.0],AUTHORITY[\\\"EPSG\\\",15851]]\"},\"type\":\"EBC\",\"ver\":\"PE_10_9_1\"}",
        "persistableReferenceVerticalCrs": "{\"authCode\":{\"auth\":\"EPSG\",\"code\":\"5714\"},\"name\":\"MSL_Height\",\"type\":\"LBC\",\"ver\":\"PE_10_9_1\",\"wkt\":\"VERTCS[\\\"MSL_Height\\\",VDATUM[\\\"Mean_Sea_Level\\\"],PARAMETER[\\\"Vertical_Shift\\\",0.0],PARAMETER[\\\"Direction\\\",1.0],UNIT[\\\"Meter\\\",1.0],AUTHORITY[\\\"EPSG\\\",5714]]\"}",
        "persistableReferenceUnitZ": "{\"scaleOffset\":{\"scale\":1.0,\"offset\":0.0},\"symbol\":\"m\",\"baseMeasurement\":{\"ancestry\":\"Length\",\"type\":\"UM\"},\"type\":\"USO\"}",
        "features": [
          {
            "type": "AnyCrsFeature",
            "properties": {},
            "geometry": {
              "type": "AnyCrsPoint",
              "coordinates": [
                12345.6,
                12345.6
              ],
              "bbox": [
                12345.6,
                12345.6,
                12345.6,
                12345.6
              ]
            },
            "bbox": [
              12345.6,
              12345.6,
              12345.6,
              12345.6
            ]
          }
        ],
        "bbox": [
          12345.6,
          12345.6,
          12345.6,
          12345.6
        ]
      },
      "Wgs84Coordinates": {
        "type": "FeatureCollection",
        "features": [
          {
            "type": "Feature",
            "properties": {},
            "geometry": {
              "type": "Point",
              "coordinates": [
                12345.6,
                12345.6
              ],
              "bbox": [
                12345.6,
                12345.6,
                12345.6,
                12345.6
              ]
            },
            "bbox": [
              12345.6,
              12345.6,
              12345.6,
              12345.6
            ]
          }
        ],
        "bbox": [
          12345.6,
          12345.6,
          12345.6,
          12345.6
        ]
      },
      "AppliedOperations": [
        "conversion from ED_1950_UTM_Zone_31N to GCS_European_1950; 1 points converted",
        "transformation GCS_European_1950 to GCS_WGS_1984 using ED_1950_To_WGS_1984_24; 1 points successfully transformed"
      ],
      "SpatialParameterTypeID": "namespace:reference-data--SpatialParameterType:Outline:",
      "SpatialGeometryTypeID": "namespace:reference-data--SpatialGeometryType:Point:"
    },
    "VersionCreationReason": "Initial loading into the OSDU Data Platform",
    "TechnicalAssuranceTypeID": "namespace:reference-data--TechnicalAssuranceType:Certified:",
    "TechnicalAssurances": [
      {
        "TechnicalAssuranceTypeID": "namespace:reference-data--TechnicalAssuranceType:Trusted:",
        "Reviewers": [
          {
            "RoleTypeID": "namespace:reference-data--ContactRoleType:AccountOwner:",
            "DataGovernanceRoleTypeID": "namespace:reference-data--DataGovernanceRoleType:SME:",
            "WorkflowPersonaTypeID": "namespace:reference-data--WorkflowPersonaType:SeismicProcessor:",
            "OrganisationID": "namespace:master-data--Organisation:SomeUniqueOrganisationID:",
            "Name": "John Smith"
          }
        ],
        "AcceptableUsage": [
          {
            "WorkflowUsageTypeID": "namespace:reference-data--WorkflowUsageType:SeismicProcessing:",
            "WorkflowPersonaTypeID": "namespace:reference-data--WorkflowPersonaType:SeismicProcessor:",
            "DataQualityRuleSetID": "namespace:reference-data--DataQualityRuleSet:SeismicProcessingQCRuleSet:",
            "DataQualityID": "namespace:work-product-component--DataQuality:6a433d16-07c8-4f4d-9ddc-5608e2ec4234:1562066077849221",
            "ValueChainStatusTypeID": "namespace:reference-data--ValueChainStatusType:Exploration:"
          }
        ],
        "UnacceptableUsage": [
          {
            "WorkflowUsageTypeID": "namespace:reference-data--WorkflowUsageType:SeismicInterpretation:",
            "WorkflowPersonaTypeID": "namespace:reference-data--WorkflowPersonaType:SeismicInterpreter:",
            "DataQualityRuleSetID": "namespace:reference-data--DataQualityRuleSet:SeismicInterpretationQCRuleSet:",
            "DataQualityID": "namespace:work-product-component--DataQuality:d79bf97c-ff7c-4b82-89b5-c88520c15017:1562066009929332",
            "ValueChainStatusTypeID": "namespace:reference-data--ValueChainStatusType:FieldDevelopment:"
          }
        ],
        "EffectiveDate": "2023-02-13",
        "Comment": "This is free form text from reviewer, e.g. restrictions on use"
      }
    ],
    "ProjectID": "Falcon NT/P66 FAS1663",
    "ProjectName": "Falcon Airborne Gravity Gradiometry and Magnetic",
    "Purpose": "Salt Modelling",
    "ProjectBeginDate": "2004-06-10T09:13:15.55Z",
    "ProjectEndDate": "2004-06-24T12:22:01.30Z",
    "FundsAuthorizations": [
      {
        "AuthorizationID": "GoSpendBig",
        "EffectiveDateTime": "2004-01-10T09:13:15.55Z",
        "FundsAmount": 5000000,
        "CurrencyID": "namespace:reference-data--Currency:AUD:"
      }
    ],
    "ContractIDs": [
      "namespace:master-data--Agreement:FugroFAS1663:"
    ],
    "Operator": "namespace:master-data--Organisation:BHP:",
    "Contractors": [
      {
        "ContractorOrganisationID": "namespace:master-data--Organisation:Fugro:",
        "ContractorCrew": "Every man and his dog",
        "ContractorTypeID": "namespace:reference-data--ContractorType:Record:"
      }
    ],
    "Personnel": [
      {
        "PersonName": "Fido",
        "CompanyOrganisationID": "namespace:master-data--Organisation:Fugro:",
        "ProjectRoleID": "namespace:reference-data--ProjectRole:ProjMgr:"
      }
    ],
    "ProjectSpecifications": [
      {
        "EffectiveDateTime": "2004-02-13T09:13:15.55Z",
        "TerminationDateTime": "2005-02-13T09:13:15.55Z",
        "ProjectSpecificationQuantity": 12345.6,
        "ProjectSpecificationDateTime": "2020-02-13T09:13:15.55Z",
        "ProjectSpecificationIndicator": true,
        "ProjectSpecificationText": "Example ProjectSpecificationText",
        "UnitOfMeasureID": "namespace:reference-data--UnitOfMeasure:m:",
        "ParameterTypeID": "namespace:reference-data--ParameterType:SlotName:"
      }
    ],
    "ProjectStates": [
      {
        "EffectiveDateTime": "2020-02-13T09:13:15.55Z",
        "TerminationDateTime": "2020-02-13T09:13:15.55Z",
        "ProjectStateTypeID": "namespace:reference-data--ProjectStateType:Prop:"
      }
    ],
    "ActivityTemplateID": "namespace:master-data--ActivityTemplate:SomeUniqueActivityTemplateID:",
    "ParentProjectID": "namespace:master-data--AnyMasterData:SomeUniqueAnyMasterDataID:",
    "Parameters": [
      {
        "Title": "Example Title",
        "Index": 2,
        "Selection": "Example Selection",
        "Keys": [
          {
            "ObjectParameterKey": "namespace:any-group-type--AnyIndividualType:SomeUniqueAnyIndividualTypeID:",
            "TimeIndexParameterKey": "11:13:15.55+02:00",
            "ParameterKey": "Example Internal Parameter Key",
            "IntegerParameterKey": 2,
            "StringParameterKey": "Example String Parameter Key"
          }
        ],
        "DataObjectParameter": "namespace:any-group-type--AnyIndividualType:SomeUniqueAnyIndividualTypeID:",
        "DataQuantityParameter": 12345.6,
        "IntegerQuantityParameter": 2,
        "StringParameter": "Example String Parameter",
        "TimeIndexParameter": "2020-02-13T09:13:15.55Z",
        "BooleanParameter": true,
        "ParameterKindID": "namespace:reference-data--ParameterKind:Integer:",
        "ParameterRoleID": "namespace:reference-data--ParameterRole:Input:",
        "DataQuantityParameterUOMID": "namespace:reference-data--UnitOfMeasure:m:"
      }
    ],
    "ActivityStates": [
      {
        "EffectiveDateTime": "2020-02-13T09:13:15.55Z",
        "TerminationDateTime": "2020-02-13T09:13:15.55Z",
        "ActivityStatusID": "namespace:reference-data--ActivityStatus:Planned:",
        "Remark": "Example Remark"
      }
    ],
    "LastActivityState": {
      "EffectiveDateTime": "2020-02-13T09:13:15.55Z",
      "TerminationDateTime": "2020-02-13T09:13:15.55Z",
      "ActivityStatusID": "namespace:reference-data--ActivityStatus:Planned:",
      "Remark": "Example Remark"
    },
    "DataAcquisitionTypeIDs": [
      "namespace:reference-data--GravityMagneticDataAcquisitionType:GravityGradiometry:",
      "namespace:reference-data--GravityMagneticDataAcquisitionType:Magnetic:"
    ],
    "AcquisitionPlatformMethodID": "namespace:reference-data--GravityMagneticAcquisitionPlatform:Airborne:",
    "OperatingEnvironmentIDs": [
      "namespace:reference-data--OperatingEnvironment:Offshore:"
    ],
    "AreaCalculated": 3742000,
    "AreaNominal": 3742000,
    "AverageStationDistance": 12345.6,
    "EquipmentDetails": [
      {
        "Name": "Falcon Airborne Gravity Gradiometer",
        "Manufacturer": "Lockheed Martin",
        "Model": "Falcon Galileo AGG System",
        "SerialNumber": "Example SerialNumber",
        "Remarks": [
          {
            "RemarkSequenceNumber": 1,
            "Remark": "The AGG System is based on existing gravity gradiometer technology and has\nbeen optimized for airborne mineral exploration. The system is capable of supporting surveying activities in areas ranging from 1,000 ft below sea level to 13,000 ft above sea level with aircraft speeds from 70 to 130 knots. The AGG data streams were digitally recorded at different rates on removable drives installed in the AGG electronics rack.",
            "RemarkSource": "Acquisition Report",
            "RemarkDate": "2023-09-28"
          },
          {
            "RemarkSequenceNumber": 2,
            "Remark": "The FALCON\u00ae Airborne Gravity Gradiometry (AGG) family of technologies has been jointly developed by Xcalibur Multiphysics, BHP, and Lockheed Martin over the last 20 years. This has led to the only AGG instrument that is specifically designed to deal with the rigors of high-resolution data collection in a dynamic airborne environment.",
            "RemarkSource": "Xcalibur Multiphysics",
            "RemarkDate": "2023-09-28"
          }
        ]
      },
      {
        "Name": "Scintrex CS-2",
        "Manufacturer": "Scintrex",
        "Model": "CS-2 cesium",
        "SerialNumber": "Example SerialNumber",
        "Remarks": [
          {
            "RemarkSequenceNumber": 1,
            "Remark": "The ground magnetometer is Geometrics G-823B cesium sensor sampling at 1Hz",
            "RemarkSource": "Acquisition Report",
            "RemarkDate": "2023-09-28"
          },
          {
            "RemarkSequenceNumber": 2,
            "Remark": "The airborne cesium magnetometer mounted within the stinger is a Scintrex CS-2 magnetometer having a noise envelope of 0.002nT pk-pk in 0.01-1Hz bandwidth.  The ground magnetometer is Geometrics G-823B cesium sensor sampling at 1Hz",
            "RemarkSource": "Acquisition Report",
            "RemarkDate": "2023-09-28"
          }
        ]
      }
    ],
    "AcquisitionDateRange": {
      "StartDate": "2004-06-10",
      "EndDate": "2004-06-24"
    },
    "ServiceCompanyID": "namespace:master-data--Organisation:Fugro:",
    "Remarks": [
      {
        "RemarkSequenceNumber": 1,
        "Remark": "Fugro Airborne Surveys Pty Ltd conducted a high-sensitivity aeromagnetic and gravity gradiometer survey over NT/P66 an offshore area on the Western Australia, Northern Territory border, under contract with BHP Billiton. The survey was flown from the Kununurra airport in Western Australia. ",
        "RemarkSource": "Acquisition Report",
        "RemarkDate": "2023-09-28"
      }
    ],
    "VerticalMeasurement": {
      "EffectiveDateTime": "2023-02-13T09:13:15.55Z",
      "VerticalMeasurement": 12345.6,
      "TerminationDateTime": "2020-02-13T09:13:15.55Z",
      "VerticalMeasurementTypeID": "namespace:reference-data--VerticalMeasurementType:ArbitraryPoint:",
      "VerticalMeasurementPathID": "namespace:reference-data--VerticalMeasurementPath:MeasuredDepth:",
      "VerticalMeasurementSourceID": "namespace:reference-data--VerticalMeasurementSource:DRL:",
      "WellboreTVDTrajectoryID": "namespace:work-product-component--WellboreTrajectory:WellboreTrajectory-911bb71f-06ab-4deb-8e68-b8c9229dc76b:",
      "VerticalMeasurementUnitOfMeasureID": "namespace:reference-data--UnitOfMeasure:m:",
      "VerticalCRSID": "namespace:reference-data--CoordinateReferenceSystem:BoundProjected:EPSG::32021_EPSG::15851:",
      "VerticalReferenceID": "Example VerticalReferenceID",
      "VerticalReferenceEntityID": "namespace:master-data--Rig:SomeUniqueRigID:",
      "VerticalMeasurementDescription": "Example VerticalMeasurementDescription"
    },
    "MovingPlatform": {
      "IsMovingPlatformSurvey": true,
      "SamplingIntervalTime": 0.1,
      "CalculatedLineLength": 7485000,
      "NominalLineLength": 7485000,
      "PrimaryLineSpacing": 500,
      "TieLineSpacing": 10000,
      "FlyingHeightParameters": {
        "ClearanceMethodID": "namespace:reference-data--AirborneClearanceMethod:Constant:",
        "MeasurementInstrumentationIDs": [
          "namespace:reference-data--AirborneInstrumentation:Laser:",
          "namespace:reference-data--AirborneInstrumentation:Radar:",
          "namespace:reference-data--AirborneInstrumentation:GPS:"
        ],
        "VerticalCoordinateReferenceSystemID": "namespace::reference-data--CoordinateReferenceSystem:Projected:EPSG::32751:",
        "ExternalTopographicalInformation": "SRTM  v3",
        "AverageFlyingHeight": 120
      },
      "SeismicAcquisitionSurveyID": "namespace:master-data--SeismicAcquisitionSurvey:SomeUniqueSeismicAcquisitionSurveyID:",
      "PlatformName": "Cessna 208B, Grand Caravan, registration VH-FAY"
    },
    "PrecedingTimeLapseSurveyID": "namespace:master-data--GravityMagneticAcquisitionSurvey:SomeUniqueGravityMagneticAcquisitionSurveyID:",
    "ExtensionProperties": {}
  }
}
```
</details>

[Back to TOC](#TOC)

## Schema Usage Guide References (TO DO)

[12.1 Rock Samples](../../../../Guides/Chapters/12-RockAndFluidSampleAnalysis.md#121-rock-samples) in the Schema Usage
Guide.

[12.1.2 Rock Sample Analysis](../../../../Guides/Chapters/12-RockAndFluidSampleAnalysis.md#1212-rocksampleanalysis) in the Schema Usage
Guide.

[12.1.3 Rock Image](../../../../Guides/Chapters/12-RockAndFluidSampleAnalysis.md#1213-rockimage) in the Schema Usage Guide.

[Back to TOC](#TOC)