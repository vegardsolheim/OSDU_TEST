<a name="TOC"></a> Previous Chapter: [9 Seismic Projects and Related Data](09-SeismicProjectsAndRelatedData.md)

[[_TOC_]]

# 10 Proposals

This is relevant for Data Definitions workstream(s) in OSDU who intend to create new data types (synonyms: data objects,
entities). Use the Proposal Excel workbook template to define specific properties in the new data type, relationship to
another data type, which Group Type this new data type belongs to, etc.

To create a new master-data--EntityType.1.0.0 Proposal workbook for example, use `ProposalGenerator.py` with the
following option:

```shell
python ProposalGenerator.py -g master-data -e EntityType.1.0.0 
```

This will create new `EntityType.1.0.0.xlsx` Excel workbook in `\Proposals\master-data` directory.

This document explains the use of different Group Types and what properties will be included.

## 10.1 Master Data (Facility)

**Master Data (Facility)** Group Type includes `AbstractFacility` schema fragment. A facility is a grouping of equipment
that is located within a specific geographic boundary or site and that is used in the context of energy-related
activities such as exploration, extraction, generation, storage, processing, disposal, supply, or transfer.
Clarifications: (1) A facility may be surface or subsurface located. (2) Usually facility equipment is commonly owned or
operated. (3)
Industry definitions may vary and differ from this one. This schema fragment is included by Well, Wellbore, Rig, as well
as Tank Batteries, Compression Stations, Storage Facilities, Wind Farms, Wind Turbines, Mining Facilities, etc., once
these types are included in to the OSDU.

In a Proposal Excel workbook, select `master-data/Facility` in the Group Type pull down menu:

![MasterDataFacilityGroupType.png](Illustrations/10/MasterDataFacilityGroupType.png)

<details>

<summary markdown="span">Example of .json schema record of "L15-FA-103" Well (which is a facility) containing <code>AbstractFacility</code> schema fragment:</summary>

<OsduImportJSON>[Well.8816, Full record](../../Examples/WorkedExamples/WellboreTrajectory.1.1.0/master-data/Well.8816.1.json#only.data)</OsduImportJSON>

```json
{
  "data": {
    "Source": "TNO",
    "NameAliases": [
      {
        "AliasName": "L15-FA-103",
        "AliasNameTypeID": "partition_id:reference-data--AliasNameType:WELL_NAME:"
      },
      {
        "AliasName": "8816",
        "AliasNameTypeID": "partition_id:reference-data--AliasNameType:UWI:"
      }
    ],
    "GeoContexts": [
      {
        "GeoPoliticalEntityID": "partition_id:master-data--GeoPoliticalEntity:Netherlands:",
        "GeoTypeID": "partition_id:reference-data--GeoPoliticalEntityType:Country:"
      },
      {
        "GeoPoliticalEntityID": "partition_id:master-data--GeoPoliticalEntity:L15:",
        "GeoTypeID": "partition_id:reference-data--GeoPoliticalEntityType:BlockID:"
      }
    ],
    "SpatialLocation": {
      "AsIngestedCoordinates": {
        "type": "AnyCrsFeatureCollection",
        "CoordinateReferenceSystemID": "partition_id:reference-data--CoordinateReferenceSystem:BoundCRS::OSDU::23031001:",
        "persistableReferenceCrs": "{\"authCode\":{\"auth\":\"OSDU\",\"code\":\"23031001\"},\"lateBoundCRS\":{\"authCode\":{\"auth\":\"EPSG\",\"code\":\"23031\"},\"name\":\"ED_1950_UTM_Zone_31N\",\"type\":\"LBC\",\"ver\":\"PE_10_3_1\",\"wkt\":\"PROJCS[\\\"ED_1950_UTM_Zone_31N\\\",GEOGCS[\\\"GCS_European_1950\\\",DATUM[\\\"D_European_1950\\\",SPHEROID[\\\"International_1924\\\",6378388.0,297.0]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],PROJECTION[\\\"Transverse_Mercator\\\"],PARAMETER[\\\"False_Easting\\\",500000.0],PARAMETER[\\\"False_Northing\\\",0.0],PARAMETER[\\\"Central_Meridian\\\",3.0],PARAMETER[\\\"Scale_Factor\\\",0.9996],PARAMETER[\\\"Latitude_Of_Origin\\\",0.0],UNIT[\\\"Meter\\\",1.0],AUTHORITY[\\\"EPSG\\\",23031]]\"},\"name\":\"ED50 * DMA-mean / UTM zone 31N [23031,1133]\",\"singleCT\":{\"authCode\":{\"auth\":\"EPSG\",\"code\":\"1133\"},\"name\":\"ED_1950_To_WGS_1984_1\",\"type\":\"ST\",\"ver\":\"PE_10_3_1\",\"wkt\":\"GEOGTRAN[\\\"ED_1950_To_WGS_1984_1\\\",GEOGCS[\\\"GCS_European_1950\\\",DATUM[\\\"D_European_1950\\\",SPHEROID[\\\"International_1924\\\",6378388.0,297.0]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],GEOGCS[\\\"GCS_WGS_1984\\\",DATUM[\\\"D_WGS_1984\\\",SPHEROID[\\\"WGS_1984\\\",6378137.0,298.257223563]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],METHOD[\\\"Geocentric_Translation\\\"],PARAMETER[\\\"X_Axis_Translation\\\",-87.0],PARAMETER[\\\"Y_Axis_Translation\\\",-98.0],PARAMETER[\\\"Z_Axis_Translation\\\",-121.0],AUTHORITY[\\\"EPSG\\\",1133]]\"},\"type\":\"EBC\",\"ver\":\"PE_10_3_1\"}",
        "persistableReferenceUnitZ": "{\"scaleOffset\":{\"scale\":1.0,\"offset\":0.0},\"symbol\":\"m\",\"baseMeasurement\":{\"ancestry\":\"Length\",\"type\":\"UM\"},\"type\":\"USO\"}",
        "features": [
          {
            "type": "AnyCrsFeature",
            "properties": {},
            "geometry": {
              "type": "AnyCrsPoint",
              "coordinates": [
                622011.96,
                5910706.37
              ]
            }
          }
        ]
      }
    },
    "FacilityID": "L15-FA-103",
    "FacilityTypeID": "partition_id:reference-data--FacilityType:Well:",
    "FacilityOperators": [
      {
        "FacilityOperatorOrganisationID": "partition_id:master-data--Organisation:NAM:"
      }
    ],
    "OperatingEnvironmentID": "partition_id:reference-data--OperatingEnvironment:OFF:",
    "FacilityStates": [
      {
        "FacilityStateTypeID": "partition_id:reference-data--FacilityStateType:Technisch%20mislukt%20en%20sidetracked:"
      }
    ],
    "FacilityEvents": [
      {
        "FacilityEventTypeID": "partition_id:reference-data--FacilityEventType:SPUD:",
        "EffectiveDateTime": "1992-10-04T00:00:00"
      },
      {
        "FacilityEventTypeID": "partition_id:reference-data--FacilityEventType:DRILLING%20FINISH:",
        "EffectiveDateTime": "1992-11-06T00:00:00"
      }
    ],
    "DefaultVerticalMeasurementID": "Rotary Table",
    "VerticalMeasurements": [
      {
        "VerticalMeasurementID": "Rotary Table",
        "VerticalMeasurement": 42.51,
        "VerticalMeasurementTypeID": "partition_id:reference-data--VerticalMeasurementType:RT:",
        "VerticalMeasurementPathID": "partition_id:reference-data--VerticalMeasurementPath:ELEV:",
        "VerticalMeasurementUnitOfMeasureID": "partition_id:reference-data--UnitOfMeasure:m:",
        "VerticalCRSID": "partition_id:reference-data--CoordinateReferenceSystem:VerticalCRS::EPSG::5714:"
      }
    ]
  }
}
```

</details>

A complete list of `osdu:wks:AbstractFacility:1.0.0` Properties (Version 1.0.0) can be found
at [here](../../E-R/abstract/AbstractFacility.1.0.0.md#table-of-abstractfacility-properties-version-100).

## 10.2 Master Data (Project)

**Master Data (Project)** Group Type includes `AbstractProject` schema fragment. A Project is a business activity that
consumes financial and human resources and produces (digital) work products.`

In a Proposal Excel workbook, select `master-data/Project` in the Group Type pull down menu:

![MasterDataProjectGroupType.png](Illustrations/10/MasterDataProjectGroupType.png)

<details>
<summary markdown="span">Example of .json schema record of project-related data type containing <code>AbstractProject</code> schema fragment:</summary>

```json
{
  "ProjectID": "Example External Project Identifier",
  "ProjectName": "Example ProjectName",
  "Purpose": "Example Purpose",
  "ProjectBeginDate": "2020-02-13T09:13:15.55Z",
  "ProjectEndDate": "2020-02-13T09:13:15.55Z",
  "FundsAuthorizations": [
    {
      "AuthorizationID": "Example AuthorizationID",
      "EffectiveDateTime": "2020-02-13T09:13:15.55Z",
      "FundsAmount": 12345.6,
      "CurrencyID": "partition-id:reference-data--Currency:AFN:"
    }
  ],
  "ContractIDs": [
    "partition-id:master-data--Agreement:SomeUniqueAgreementID:"
  ],
  "Operator": "partition-id:master-data--Organisation:SomeUniqueOrganisationID:",
  "Contractors": [
    {
      "ContractorOrganisationID": "partition-id:master-data--Organisation:SomeUniqueOrganisationID:",
      "ContractorCrew": "Example ContractorCrew",
      "ContractorTypeID": "partition-id:reference-data--ContractorType:Record:"
    }
  ]
}
```

</details>

A complete list of `osdu:wks:AbstractProject:1.0.0` Properties (Version 1.0.0) can be found
at [here](../../E-R/abstract/AbstractProject.1.0.0.md#table-of-abstractproject-properties-version-100).

## 10.3 SideCar

- Reference: [Domain Specific Extensions](../../_doc/DomainSpecificExtensions.md).

Data types such as [`osdu:wks:master-data--Well:1.0.0`](../../E-R/master-data/Well.1.0.0.md)
and [`osdu:wks:master-data--Wellbore:1.0.0`](../../E-R/master-data/Wellbore.1.0.0.md)
are of well-known master-data Group Type in OSDU. They are often used in a shared context for interoperability with
other data types across multiple domains. Some domains may have a requirement to create domain-specific data types that
extend the definition of an existing data type in a specific functional area without necessarily having to modify the
already well-known data type. This is where the concept of "side-car" data type is introduced in OSDU.

The shared context is captured by the 'main', domain-independent data types as schema definition. Bounded context by a
domain is added by a side-car schema. The side-car data type extension refers to the shared context by id. This is
illustrated in the following diagram:

![DomainSpecificExtensionsSideCar.png](Illustrations/10/DomainSpecificExtensions.png)

The center column shows the shared context. Domain-specific extensions are defined by the domains independently. Such
extensions can use domain driven language, which may be ambiguous outside the bounded domain context.

In a Proposal Excel workbook, select `master-data/SideCar` or `work-product-component/SideCar` in the Group Type pull
down menu:

![ProposalWorkbookSideCar.png](Illustrations/10/ProposalWorkbook.png)

The Well Planning donation to OSDU has a couple of side-car data types, which are provided below as examples,
e.g., [`osdu:wks:WellPlanningWell:1.0.0`](../../E-R/master-data/WellPlanningWell.1.0.0.md)
and [`osdu:wks:WellPlanningWellbore:1.0.0`](../../E-R/master-data/WellPlanningWellbore.1.0.0.md).

### 10.3.1 WellPlanningWell Side-Car Example

This side-car data type contains the WellPlanning specific information for a Well. In this case, it is the additional
data for the Well (Geopolitical information and operator information) that is not available from the main OSDU Well
master-data Group Type.

<details>
<summary markdown="span">Example of .json schema record of <code>osdu:wks:WellPlanningWell:1.0.0</code> side-car data type containing the additional data for planning a well:</summary>

```json
{
  "id": "osdu:master-data--WellPlanningWell:wp_well_920c7e6d-1e9f-496d-ba4f-fe5bf5503d57",
  "kind": "osdu:wks:master-data--WellPlanningWell:1.0.0",
  "data": {
    "ExistenceKind": "partition-id:reference-data--ExistenceKind:planned:",
    "FacilityName": "Jorge_Well-01",
    "WellID": "partition-id:master-data--Well:920c7e6d-1e9f-496d-ba4f-fe5bf5503d57:1635454815323",
    "TimeZone": "+00:00",
    "ExtensionProperties": {
      "Name": "Jorge_Well-01",
      "NameLegal": "Jorge_Well-01",
      "Field": "Big Field",
      "Country": "United States of America (the)",
      "Region": "Big Area",
      "TimeZone": "+00:00",
      "Operator": "Big Oil",
      "StatusWell": "partition-id:reference-data--WellStatus:abandoned:",
      "PurposeWell": "partition-id:reference-data--WellPurpose:unknown:",
      "FluidWell": "partition-id:reference-data--WellFluid:oil:",
      "DirectionWell": "partition-id:reference-data--WellDirection:huffnpuff:",
      "GroundElevation": 982.98,
      "WellLocation": [
        {
          "Coordinates": [
            {
              "y": 32.123457532416346,
              "x": -103.98126039256375
            }
          ]
        },
        {
          "Coordinates": [
            {
              "x": 870696.75,
              "y": 912081.0
            }
          ]
        },
        {
          "Coordinates": [
            {
              "y": 32.12358147091861,
              "x": -103.98174563044829
            }
          ]
        }
      ]
    }
  }
}
```

</details>

### 10.3.2 WellPlanningWellbore Side-Car Example

This side-car data type contains the WellPlanning specific information for a Wellbore. In this case, it is the
additional data for the Wellbore that is not available from the main OSDU Wellbore master-data Group Type. This includes
links to the Definitive Trajectory, SurveyProgram, Targets, WellboreGeometry and the PPFGDataset for the job.

<details>
<summary markdown="span">Example of .json schema record of <code>osdu:wks:WellPlanningWellbore:1.0.0</code> side-car data type containing the additional data for planning a wellbore:</summary>

```json
{
  "id": "osdu:master-data--WellPlanningWellbore:wp_wellbore_bfa6c73d-4b12-4980-be91-80ce7cdb3291",
  "kind": "osdu:wks:master-data--WellPlanningWellbore:1.0.0",
  "data": {
    "ExistenceKind": "partition-id:reference-data--ExistenceKind:planned:",
    "WellboreID": "partition-id:master-data--Wellbore:bfa6c73d-4b12-4980-be91-80ce7cdb3291:1635454816654",
    "WellPlanningWellID": "partition-id:master-data--WellPlanningWell:wp_well_920c7e6d-1e9f-496d-ba4f-fe5bf5503d57:1635454816060",
    "DefinitiveTrajectoryID": "partition-id:work-product-component--WellboreTrajectory:4b44b41a-6373-5373-8971-e16c99ec34f0:1635454826926",
    "SurveyProgramIDs": [
      "partition-id:master-data--SurveyProgram:sp_4b44b41a-6373-5373-8971-e16c99ec34f0:1635454828206"
    ],
    "TargetID": "partition-id:master-data--GeometricTargetSet:056af576-8040-4ef9-9c88-f933f02a753a:1635454828841",
    "WellboreMarkerSetID": "partition-id:work-product-component--WellboreMarkerSet:019bf7c3-feb9-49e9-afb5-aa88a7175f3f:1635454827754",
    "WellboreArchitectureID": "partition-id:master-data--WellboreArchitecture:wa_bfa6c73d-4b12-4980-be91-80ce7cdb3291:1635454826101",
    "PPFGDatasetID": "partition-id:work-product-component--PPFGDataset:ppfg_bfa6c73d-4b12-4980-be91-80ce7cdb3291:1635454829421"
  }
}
```

</details>

## 10.4 Master Data

All **master-data** Group Type include `AbstractMaster` schema fragment.

In a Proposal Excel workbook, select `master-data` in the Group Type pull down menu:

![MasterDataGroupType.png](Illustrations/10/MasterDataGroupType.png)

<details>
<summary markdown="span">Example of .json schema record of "L15-FA-103" Well (which Group Type is master-data) containing <code>AbstractMaster</code> schema fragment:</summary>

```json
{
  "id": "partition_id:master-data--Well:8816",
  "kind": "osdu:wks:master-data--Well:1.0.0",
  "data": {
    "Source": "TNO",
    "NameAliases": [
      {
        "AliasName": "L15-FA-103",
        "AliasNameTypeID": "partition_id:reference-data--AliasNameType:WELL_NAME:"
      },
      {
        "AliasName": "8816",
        "AliasNameTypeID": "partition_id:reference-data--AliasNameType:UWI:"
      }
    ],
    "GeoContexts": [
      {
        "GeoPoliticalEntityID": "partition_id:master-data--GeoPoliticalEntity:Netherlands:",
        "GeoTypeID": "partition_id:reference-data--GeoPoliticalEntityType:Country:"
      },
      {
        "GeoPoliticalEntityID": "partition_id:master-data--GeoPoliticalEntity:L15:",
        "GeoTypeID": "partition_id:reference-data--GeoPoliticalEntityType:BlockID:"
      }
    ],
    "SpatialLocation": {
      "AsIngestedCoordinates": {
        "type": "AnyCrsFeatureCollection",
        "CoordinateReferenceSystemID": "partition_id:reference-data--CoordinateReferenceSystem:BoundCRS::OSDU::23031001:",
        "persistableReferenceCrs": "{\"authCode\":{\"auth\":\"OSDU\",\"code\":\"23031001\"},\"lateBoundCRS\":{\"authCode\":{\"auth\":\"EPSG\",\"code\":\"23031\"},\"name\":\"ED_1950_UTM_Zone_31N\",\"type\":\"LBC\",\"ver\":\"PE_10_3_1\",\"wkt\":\"PROJCS[\\\"ED_1950_UTM_Zone_31N\\\",GEOGCS[\\\"GCS_European_1950\\\",DATUM[\\\"D_European_1950\\\",SPHEROID[\\\"International_1924\\\",6378388.0,297.0]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],PROJECTION[\\\"Transverse_Mercator\\\"],PARAMETER[\\\"False_Easting\\\",500000.0],PARAMETER[\\\"False_Northing\\\",0.0],PARAMETER[\\\"Central_Meridian\\\",3.0],PARAMETER[\\\"Scale_Factor\\\",0.9996],PARAMETER[\\\"Latitude_Of_Origin\\\",0.0],UNIT[\\\"Meter\\\",1.0],AUTHORITY[\\\"EPSG\\\",23031]]\"},\"name\":\"ED50 * DMA-mean / UTM zone 31N [23031,1133]\",\"singleCT\":{\"authCode\":{\"auth\":\"EPSG\",\"code\":\"1133\"},\"name\":\"ED_1950_To_WGS_1984_1\",\"type\":\"ST\",\"ver\":\"PE_10_3_1\",\"wkt\":\"GEOGTRAN[\\\"ED_1950_To_WGS_1984_1\\\",GEOGCS[\\\"GCS_European_1950\\\",DATUM[\\\"D_European_1950\\\",SPHEROID[\\\"International_1924\\\",6378388.0,297.0]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],GEOGCS[\\\"GCS_WGS_1984\\\",DATUM[\\\"D_WGS_1984\\\",SPHEROID[\\\"WGS_1984\\\",6378137.0,298.257223563]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],METHOD[\\\"Geocentric_Translation\\\"],PARAMETER[\\\"X_Axis_Translation\\\",-87.0],PARAMETER[\\\"Y_Axis_Translation\\\",-98.0],PARAMETER[\\\"Z_Axis_Translation\\\",-121.0],AUTHORITY[\\\"EPSG\\\",1133]]\"},\"type\":\"EBC\",\"ver\":\"PE_10_3_1\"}",
        "persistableReferenceUnitZ": "{\"scaleOffset\":{\"scale\":1.0,\"offset\":0.0},\"symbol\":\"m\",\"baseMeasurement\":{\"ancestry\":\"Length\",\"type\":\"UM\"},\"type\":\"USO\"}",
        "features": [
          {
            "type": "AnyCrsFeature",
            "properties": {},
            "geometry": {
              "type": "AnyCrsPoint",
              "coordinates": [
                622011.96,
                5910706.37
              ]
            }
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
                4.83073672457101,
                53.32956038067355
              ]
            },
            "properties": {}
          }
        ]
      },
      "AppliedOperations": [
        "conversion from ED_1950_UTM_Zone_31N to GCS_European_1950; 1 points converted",
        "transformation GCS_European_1950 to GCS_WGS_1984 using ED_1950_To_WGS_1984_1; 1 points successfully transformed"
      ]
    }
  }
}
```

</details>

A complete list of `osdu:wks:AbstractMaster:1.0.0` Properties (Version 1.0.0) can be found
at [here](../../E-R/abstract/AbstractMaster.1.0.0.md#table-of-abstract-master-properties-version-100).

## 10.5 Work Product Component

All **work-product-component** Group Type include `AbstractWorkProductComponent` and `AbstractWPCGroupType` schema
fragments.

In a Proposal Excel workbook, select `work-product-component` in the Group Type pull down menu:

![WorkProductComponentGroupType.png](Illustrations/10/WorkProductComponentGroupType.png)

<details>
<summary markdown="span">Example of .json schema record of WellboreMarkerSet (which Group Type is work-product-component) containing <code>AbstractWorkProductComponent</code> schema fragment:</summary>

```json
{
  "id": "partition-id:work-product-component--WellboreMarkerSet:d5303b79-7904-5bfe-9c44-9a3ff41b6d6c",
  "kind": "osdu:wks:work-product-component--WellboreMarkerSet:1.1.0",
  "data": {
    "Datasets": [
      "partition_id:dataset--File.Generic.CSV:4ed93e20-7f2e-4fb7-b265-1bf1e3bd5b36:"
    ],
    "Name": "USA Stratigraphy",
    "Description": "Example Description",
    "CreationDateTime": "2020-02-13T09:13:15.55Z",
    "SpatialArea": {
      "SpatialLocationCoordinatesDate": "2020-02-13T09:13:15.55Z",
      "QuantitativeAccuracyBandID": "partition-id:reference-data--QuantitativeAccuracyBand:Length.LessThan1m:",
      "QualitativeSpatialAccuracyTypeID": "partition-id:reference-data--QualitativeSpatialAccuracyType:Confirmed:",
      "CoordinateQualityCheckPerformedBy": "Example CoordinateQualityCheckPerformedBy",
      "CoordinateQualityCheckDateTime": "2020-02-13T09:13:15.55Z",
      "CoordinateQualityCheckRemarks": [
        "Example CoordinateQualityCheckRemarks"
      ],
      "AsIngestedCoordinates": {
        "type": "AnyCrsFeatureCollection",
        "CoordinateReferenceSystemID": "partition-id:reference-data--CoordinateReferenceSystem:BoundProjected:EPSG::32021_EPSG::15851:",
        "VerticalCoordinateReferenceSystemID": "partition-id:reference-data--CoordinateReferenceSystem:Vertical:EPSG::5714:",
        "persistableReferenceCrs": "{\"authCode\":{\"auth\":\"OSDU\",\"code\":\"32012079\"},\"lateBoundCRS\":{\"authCode\":{\"auth\":\"EPSG\",\"code\":\"32012\"},\"name\":\"NAD_1927_StatePlane_New_Mexico_East_FIPS_3001\",\"type\":\"LBC\",\"ver\":\"PE_10_3_1\",\"wkt\":\"PROJCS[\\\"NAD_1927_StatePlane_New_Mexico_East_FIPS_3001\\\",GEOGCS[\\\"GCS_North_American_1927\\\",DATUM[\\\"D_North_American_1927\\\",SPHEROID[\\\"Clarke_1866\\\",6378206.4,294.9786982]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],PROJECTION[\\\"Transverse_Mercator\\\"],PARAMETER[\\\"False_Easting\\\",500000.0],PARAMETER[\\\"False_Northing\\\",0.0],PARAMETER[\\\"Central_Meridian\\\",-104.333333333333],PARAMETER[\\\"Scale_Factor\\\",0.999909090909091],PARAMETER[\\\"Latitude_Of_Origin\\\",31.0],UNIT[\\\"Foot_US\\\",0.304800609601219],AUTHORITY[\\\"EPSG\\\",32012]]\"},\"name\":\"NAD27 * OGP-Usa Conus / New Mexico CS27 East zone [32012,15851]\",\"singleCT\":{\"authCode\":{\"auth\":\"EPSG\",\"code\":\"15851\"},\"name\":\"NAD_1927_To_WGS_1984_79_CONUS\",\"type\":\"ST\",\"ver\":\"PE_10_3_1\",\"wkt\":\"GEOGTRAN[\\\"NAD_1927_To_WGS_1984_79_CONUS\\\",GEOGCS[\\\"GCS_North_American_1927\\\",DATUM[\\\"D_North_American_1927\\\",SPHEROID[\\\"Clarke_1866\\\",6378206.4,294.9786982]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],GEOGCS[\\\"GCS_WGS_1984\\\",DATUM[\\\"D_WGS_1984\\\",SPHEROID[\\\"WGS_1984\\\",6378137.0,298.257223563]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],METHOD[\\\"NADCON\\\"],PARAMETER[\\\"Dataset_conus\\\",0.0],AUTHORITY[\\\"EPSG\\\",15851]]\"},\"type\":\"EBC\",\"ver\":\"PE_10_3_1\"}",
        "persistableReferenceVerticalCrs": "{\"authCode\":{\"auth\":\"EPSG\",\"code\":\"5714\"},\"name\":\"MSL_Height\",\"type\":\"LBC\",\"ver\":\"PE_10_3_1\",\"wkt\":\"VERTCS[\\\"MSL_Height\\\",VDATUM[\\\"Mean_Sea_Level\\\"],PARAMETER[\\\"Vertical_Shift\\\",0.0],PARAMETER[\\\"Direction\\\",1.0],UNIT[\\\"Meter\\\",1.0],AUTHORITY[\\\"EPSG\\\",5714]]\"}",
        "persistableReferenceUnitZ": "{\"abcd\":{\"a\":0.0,\"b\":1200.0,\"c\":3937.0,\"d\":0.0},\"symbol\":\"ft[US]\",\"baseMeasurement\":{\"ancestry\":\"L\",\"type\":\"UM\"},\"type\":\"UAD\"}",
        "features": [
          {
            "type": "AnyCrsFeature",
            "properties": {},
            "geometry": {
              "type": "AnyCrsMultiPoint",
              "coordinates": [
                [
                  493056.7,
                  493055.811,
                  -9800
                ],
                [
                  766937.22,
                  766939.557,
                  -10000
                ]
              ]
            }
          }
        ],
        "bbox": [
          493055.811,
          766937.22,
          -10000.0,
          493056.7,
          766939.557,
          -9800.0
        ]
      },
      "Wgs84Coordinates": {
        "features": [
          {
            "geometry": {
              "coordinates": [
                [
                  -104.35652742826903,
                  33.10846882734614,
                  -2987.045974091948
                ],
                [
                  -104.35653033329845,
                  33.10847525015146,
                  -3048.006096012192
                ]
              ],
              "type": "MultiPoint",
              "bbox": [
                -104.35653033329845,
                33.10846882734614,
                -3048.006096012192,
                -104.35652742826903,
                33.10847525015146,
                -2987.045974091948
              ]
            },
            "properties": {},
            "type": "Feature",
            "bbox": [
              -104.35653033329845,
              33.10846882734614,
              -3048.006096012192,
              -104.35652742826903,
              33.10847525015146,
              -2987.045974091948
            ]
          }
        ],
        "properties": {},
        "persistableReferenceCrs": null,
        "persistableReferenceUnitZ": "{\"scaleOffset\":{\"scale\":1.0,\"offset\":0.0},\"symbol\":\"m\",\"baseMeasurement\":{\"ancestry\":\"Length\",\"type\":\"UM\"},\"type\":\"USO\"}",
        "type": "FeatureCollection",
        "bbox": [
          -104.35653033329845,
          33.10846882734614,
          -3048.006096012192,
          -104.35652742826903,
          33.10847525015146,
          -2987.045974091948
        ]
      },
      "AppliedOperations": [
        "conversion from NAD_1927_StatePlane_New_Mexico_East_FIPS_3001 to GCS_North_American_1927; 2 points converted",
        "transformation GCS_North_American_1927 to GCS_WGS_1984 using NAD_1927_To_WGS_1984_79_CONUS; 2 points successfully transformed",
        "Z-axis unit conversion from ft[US] to m"
      ],
      "SpatialParameterTypeID": "partition-id:reference-data--SpatialParameterType:Outline:",
      "SpatialGeometryTypeID": "partition-id:reference-data--SpatialGeometryType:Point:"
    },
    "GeoContexts": [
      {
        "BasinID": "partition-id:master-data--Basin:SomeUniqueBasinID:",
        "GeoTypeID": "partition-id:reference-data--BasinType:ArcWrenchOceanContinent:"
      }
    ],
    "SubmitterName": "Example SubmitterName"
  }
}
```

</details>

A complete list of `osdu:wks:AbstractWorkProductComponent:1.0.0` Properties (Version 1.0.0) can be found
at [here](../../E-R/abstract/AbstractWorkProductComponent.1.0.0.md#table-of-abstractworkproductcomponent-properties-version-100)
.

<details>
<summary markdown="span">Example of .json schema record of WellboreTrajectory (which Group Type is work-product-component) containing <code>AbstractWPCGroupType</code> schema fragment:</summary>

```json
{
  "id": "partition_id:work-product-component--WellboreTrajectory:0362ff79-26c2-440f-98a7-7aad2305022b",
  "kind": "osdu:wks:work-product-component--WellboreTrajectory:1.1.0",
  "data": {
    "ResourceSecurityClassification": "partition_id:reference-data--ResourceSecurityClassification:RESTRICTED:",
    "Name": "8816.completed.csv",
    "Description": "Wellbore Trajectory completed.",
    "Datasets": [
      "partition_id:dataset--File.Generic.CSV:77a75f58-ea1d-4f90-a4ba-e93004f81e33:"
    ],
    "Artefacts": [
      {
        "RoleID": "partition_id:reference-data--ArtefactRole:ConvertedContent:",
        "ResourceKind": "osdu:wks:dataset--File.GeoJSON:1.0.0",
        "ResourceID": "partition_id:dataset--File.GeoJSON:ed47e511-0150-441d-b21a-c7c3fdab33bc:"
      },
      {
        "RoleID": "partition_id:reference-data--ArtefactRole:ConvertedContent:",
        "ResourceKind": "osdu:wks:dataset--File.GeoJSON:1.0.0",
        "ResourceID": "partition_id:dataset--File.GeoJSON:6023513a-c5e0-498d-bafa-b77f476c2503:"
      }
    ],
    "WellboreID": "partition-id:master-data--Wellbore:8816:",
    "AvailableTrajectoryStationProperties": [
      {
        "TrajectoryStationPropertyTypeID": "partition_id:reference-data--TrajectoryStationPropertyType:MD:",
        "CurveUnit": "partition_id:reference-data--UnitOfMeasure:m:",
        "Name": "md"
      },
      {
        "TrajectoryStationPropertyTypeID": "partition_id:reference-data--TrajectoryStationPropertyType:AzimuthGN:",
        "CurveUnit": "partition_id:reference-data--UnitOfMeasure:dega:",
        "Name": "azimuthGN"
      },
      {
        "TrajectoryStationPropertyTypeID": "partition_id:reference-data--TrajectoryStationPropertyType:AzimuthTN:",
        "CurveUnit": "partition_id:reference-data--UnitOfMeasure:dega:",
        "Name": "azimuthTN"
      },
      {
        "TrajectoryStationPropertyTypeID": "partition_id:reference-data--TrajectoryStationPropertyType:Inclination:",
        "CurveUnit": "partition_id:reference-data--UnitOfMeasure:dega:",
        "Name": "inclination"
      },
      {
        "TrajectoryStationPropertyTypeID": "partition_id:reference-data--TrajectoryStationPropertyType:DX-TN:",
        "Name": "dxTN"
      },
      {
        "TrajectoryStationPropertyTypeID": "partition_id:reference-data--TrajectoryStationPropertyType:DY-TN:",
        "Name": "dyTN"
      },
      {
        "TrajectoryStationPropertyTypeID": "partition_id:reference-data--TrajectoryStationPropertyType:X:",
        "Name": "x"
      },
      {
        "TrajectoryStationPropertyTypeID": "partition_id:reference-data--TrajectoryStationPropertyType:Y:",
        "Name": "y"
      },
      {
        "TrajectoryStationPropertyTypeID": "partition_id:reference-data--TrajectoryStationPropertyType:ElevationMSL:",
        "Name": "z"
      },
      {
        "TrajectoryStationPropertyTypeID": "partition_id:reference-data--TrajectoryStationPropertyType:Wgs84Longitude:",
        "CurveUnit": "partition_id:reference-data--UnitOfMeasure:dega:",
        "Name": "wgs84Longitude"
      },
      {
        "TrajectoryStationPropertyTypeID": "partition_id:reference-data--TrajectoryStationPropertyType:Wgs84Latitude:",
        "CurveUnit": "partition_id:reference-data--UnitOfMeasure:dega:",
        "Name": "wgs84Latitude"
      },
      {
        "TrajectoryStationPropertyTypeID": "partition_id:reference-data--TrajectoryStationPropertyType:DLS:",
        "CurveUnit": "partition_id:reference-data--UnitOfMeasure:1%2F30%20dega%2Fm:",
        "Name": "dls"
      },
      {
        "TrajectoryStationPropertyTypeID": "partition_id:reference-data--TrajectoryStationPropertyType:IsOriginal:",
        "Name": "original"
      },
      {
        "TrajectoryStationPropertyTypeID": "partition_id:reference-data--TrajectoryStationPropertyType:TVD:",
        "CurveUnit": "partition_id:reference-data--UnitOfMeasure:m:",
        "Name": "dz"
      },
      {
        "TrajectoryStationPropertyTypeID": "partition_id:reference-data--TrajectoryStationPropertyType:DX-GN:",
        "CurveUnit": "partition_id:reference-data--UnitOfMeasure:m:",
        "Name": "DX-GN"
      },
      {
        "TrajectoryStationPropertyTypeID": "partition_id:reference-data--TrajectoryStationPropertyType:DY-GN:",
        "CurveUnit": "partition_id:reference-data--UnitOfMeasure:m:",
        "Name": "DY-GN"
      },
      {
        "TrajectoryStationPropertyTypeID": "partition_id:reference-data--TrajectoryStationPropertyType:TVDSS:",
        "CurveUnit": "partition_id:reference-data--UnitOfMeasure:m:",
        "Name": "TVDSS"
      },
      {
        "TrajectoryStationPropertyTypeID": "partition_id:reference-data--TrajectoryStationPropertyType:Wgs84DeltaLatitude:",
        "CurveUnit": "partition_id:reference-data--UnitOfMeasure:dega:",
        "Name": "Wgs84DeltaLatitude"
      },
      {
        "TrajectoryStationPropertyTypeID": "partition_id:reference-data--TrajectoryStationPropertyType:Wgs84DeltaLongitude:",
        "CurveUnit": "partition_id:reference-data--UnitOfMeasure:dega:",
        "Name": "Wgs84DeltaLongitude"
      },
      {
        "TrajectoryStationPropertyTypeID": "partition_id:reference-data--TrajectoryStationPropertyType:ClosureDistancePrj:",
        "CurveUnit": "partition_id:reference-data--UnitOfMeasure:m:",
        "Name": "ClosureDistanceProjected"
      },
      {
        "TrajectoryStationPropertyTypeID": "partition_id:reference-data--TrajectoryStationPropertyType:ClosureDistanceDirectionPrj:",
        "CurveUnit": "partition_id:reference-data--UnitOfMeasure:dega:",
        "Name": "ClosureDistanceDirectionProjected"
      },
      {
        "TrajectoryStationPropertyTypeID": "partition_id:reference-data--TrajectoryStationPropertyType:ClosureDistanceTrueNorth:",
        "CurveUnit": "partition_id:reference-data--UnitOfMeasure:m:",
        "Name": "ClosureDistanceTrueNorth"
      },
      {
        "TrajectoryStationPropertyTypeID": "partition_id:reference-data--TrajectoryStationPropertyType:ClosureDistanceDirectionTN:",
        "CurveUnit": "partition_id:reference-data--UnitOfMeasure:dega:",
        "Name": "ClosureDistanceDirectionTrueNorth"
      }
    ],
    "AppliedOperations": [
      "derived TN from GN azimuth by grid convergence 359.865323",
      "Using SLB Drilling's trajectory computation engine",
      "Performed trajectory calculation for each of the 117 input survey station.",
      "computation method: AzimuthalEquidistant",
      "conversion from 'Azimuthal Equidistant Lng=4.83209241;Lat=53.33031266' to 'GCS_European_1950'",
      "conversion from 'GCS_European_1950' to 'ED_1950_TM_5_NE'",
      "to WGS 84: conversion from ED_1950_TM_5_NE to GCS_European_1950; 117 points converted",
      "to WGS 84: transformation GCS_European_1950 to GCS_WGS_1984 using ED_1950_To_WGS_1984_1; 117 points successfully transformed"
    ]
  }
}
```

</details>

A complete list of `osdu:wks:AbstractWPCGroupType:1.0.0` Properties (Version 1.0.0) can be found
at [here](../../E-R/abstract/AbstractWPCGroupType.1.0.0.md#table-of-abstractwpcgrouptype-properties-version-100).

### 10.5.1 work-product-component/Activity TODO

TODO - `osdu:wks:Activity:1.0.0` data type, which is of work-product-component Group Type, is a special case. Thomas
will add proper intro about this special WPCActivity.

In a Proposal Excel workbook, select `work-product-component/Activity` in the Group Type pull down menu:

![WorkProductComponentActivityGroupType.png](Illustrations/10/WorkProductComponentActivityGroupType.png)

<details>
<summary markdown="span">Example of .json schema record of Activity:Simple (which Group Type is work-product-component/Activity) containing <code>AbstractWPCActivity</code> schema fragment:</summary>

```json
{
  "id": "partition-id:work-product-component--Activity:SimpleExample-d3ff5ea3-3070-51ec-aba2-d67370b1ed2b",
  "kind": "osdu:wks:work-product-component--Activity:1.0.0",
  "data": {
    "Name": "Volume Above Contact Computation Activity",
    "Description": "Example activity record demonstrating the 'compute volume above contact'.",
    "CreationDateTime": "2021-04-04T09:13:15.55Z",
    "ActivityTemplateID": "partition-id:master-data--ActivityTemplate:NonTrivialExample-778a069c-df38-4c48-bc19-304fd50634d4:",
    "ParentActivityID": "partition-id:work-product-component--AnyActivity:AnyActivity-911bb71f-06ab-4deb-8e68-b8c9229dc76b:",
    "Parameters": [
      {
        "Title": "Horizon Above Contact",
        "Index": 0,
        "Selection": "Selected by end-user",
        "DataObjectParameter": "partition-id:work-product-component--SeismicHorizon:H1-4ed87e4f-9919-4011-aa39-499953051cce:",
        "ParameterKindID": "partition-id:reference-data--ParameterKind:DataObject:",
        "ParameterRoleID": "partition-id:reference-data--ParameterRole:Input:"
      },
      {
        "Title": "Horizon Above Contact",
        "Index": 1,
        "Selection": "Selected by end-user",
        "DataObjectParameter": "partition-id:work-product-component--SeismicHorizon:H2-cf71e25c-2581-4f0f-acfc-06c59b8304c3:",
        "ParameterKindID": "partition-id:reference-data--ParameterKind:DataObject:",
        "ParameterRoleID": "partition-id:reference-data--ParameterRole:Input:"
      },
      {
        "Title": "Horizon Above Contact",
        "Index": 2,
        "Selection": "Selected by end-user",
        "DataObjectParameter": "partition-id:work-product-component--SeismicHorizon:H3-ac47fe1d-c64c-488a-a1ce-051b45666420:",
        "ParameterKindID": "partition-id:reference-data--ParameterKind:DataObject:",
        "ParameterRoleID": "partition-id:reference-data--ParameterRole:Input:"
      },
      {
        "Title": "Contact Depth",
        "Index": 0,
        "Selection": "Selected by end-user",
        "DataQuantityParameter": 1500.0,
        "ParameterKindID": "partition-id:reference-data--ParameterKind:Double:",
        "ParameterRoleID": "partition-id:reference-data--ParameterRole:Input:",
        "DataQuantityParameterUOMID": "partition-id:reference-data--UnitOfMeasure:m:",
        "Keys": [
          {
            "ParameterKey": "GOC"
          }
        ]
      },
      {
        "Title": "Contact Depth",
        "Index": 1,
        "Selection": "Selected by end-user",
        "DataQuantityParameter": 1550.0,
        "ParameterKindID": "partition-id:reference-data--ParameterKind:Double:",
        "ParameterRoleID": "partition-id:reference-data--ParameterRole:Input:",
        "DataQuantityParameterUOMID": "partition-id:reference-data--UnitOfMeasure:m:",
        "Keys": [
          {
            "ParameterKey": "OWC"
          }
        ]
      },
      {
        "Title": "Fluid Volume above Contact",
        "Index": 0,
        "Selection": "Computed by the process",
        "DataQuantityParameter": 8200.0,
        "ParameterKindID": "partition-id:reference-data--ParameterKind:Double:",
        "ParameterRoleID": "partition-id:reference-data--ParameterRole:Output:",
        "DataQuantityParameterUOMID": "partition-id:reference-data--UnitOfMeasure:m3:",
        "Keys": [
          {
            "ParameterKey": "Oil"
          }
        ]
      },
      {
        "Title": "Fluid Volume above Contact",
        "Index": 1,
        "Selection": "Computed by the process",
        "DataQuantityParameter": 8180.0,
        "ParameterKindID": "partition-id:reference-data--ParameterKind:Double:",
        "ParameterRoleID": "partition-id:reference-data--ParameterRole:Output:",
        "DataQuantityParameterUOMID": "partition-id:reference-data--UnitOfMeasure:m3:",
        "Keys": [
          {
            "ParameterKey": "Oil"
          }
        ]
      },
      {
        "Title": "Fluid Volume above Contact",
        "Index": 2,
        "Selection": "Computed by the process",
        "DataQuantityParameter": 8175.0,
        "ParameterKindID": "partition-id:reference-data--ParameterKind:Double:",
        "ParameterRoleID": "partition-id:reference-data--ParameterRole:Output:",
        "DataQuantityParameterUOMID": "partition-id:reference-data--UnitOfMeasure:m3:",
        "Keys": [
          {
            "ParameterKey": "Oil"
          }
        ]
      },
      {
        "Title": "Fluid Volume above Contact",
        "Index": 0,
        "Selection": "Computed by the process",
        "DataQuantityParameter": 320.0,
        "ParameterKindID": "partition-id:reference-data--ParameterKind:Double:",
        "ParameterRoleID": "partition-id:reference-data--ParameterRole:Output:",
        "DataQuantityParameterUOMID": "partition-id:reference-data--UnitOfMeasure:m3:",
        "Keys": [
          {
            "ParameterKey": "Gas"
          }
        ]
      },
      {
        "Title": "Fluid Volume above Contact",
        "Index": 1,
        "Selection": "Computed by the process",
        "DataQuantityParameter": 330.0,
        "ParameterKindID": "partition-id:reference-data--ParameterKind:Double:",
        "ParameterRoleID": "partition-id:reference-data--ParameterRole:Output:",
        "DataQuantityParameterUOMID": "partition-id:reference-data--UnitOfMeasure:m3:",
        "Keys": [
          {
            "ParameterKey": "Gas"
          }
        ]
      },
      {
        "Title": "Fluid Volume above Contact",
        "Index": 2,
        "Selection": "Computed by the process",
        "DataQuantityParameter": 375.0,
        "ParameterKindID": "partition-id:reference-data--ParameterKind:Double:",
        "ParameterRoleID": "partition-id:reference-data--ParameterRole:Output:",
        "DataQuantityParameterUOMID": "partition-id:reference-data--UnitOfMeasure:m3:",
        "Keys": [
          {
            "ParameterKey": "Gas"
          }
        ]
      },
      {
        "Title": "Fluid Statistics",
        "Index": 0,
        "Selection": "Computed by the process",
        "DataObjectParameter": "partition-id:work-product-component--FluidStatistics:Oil-009ff575-b0fa-482d-95ed-a5580c22795e:",
        "ParameterKindID": "partition-id:reference-data--ParameterKind:DataObject:",
        "ParameterRoleID": "partition-id:reference-data--ParameterRole:Output:",
        "DataQuantityParameterUOMID": "partition-id:reference-data--UnitOfMeasure:m3:",
        "Keys": [
          {
            "ParameterKey": "Oil"
          }
        ]
      },
      {
        "Title": "Fluid Statistics",
        "Index": 1,
        "Selection": "Computed by the process",
        "DataObjectParameter": "partition-id:work-product-component--FluidStatistics:Gas-0b1d8bda-12f3-47ba-86d5-5cb28d43c459:",
        "ParameterKindID": "partition-id:reference-data--ParameterKind:DataObject:",
        "ParameterRoleID": "partition-id:reference-data--ParameterRole:Output:",
        "DataQuantityParameterUOMID": "partition-id:reference-data--UnitOfMeasure:m3:",
        "Keys": [
          {
            "ParameterKey": "Gas"
          }
        ]
      }
    ],
    "PriorActivityIDs": [
      "partition-id:work-product-component--AnyActivity:AnyActivity-911bb71f-06ab-4deb-8e68-b8c9229dc76b:"
    ]
  }
}
```

</details>

A complete list of `osdu:wks:AbstractWPCActivity:1.0.0` Properties (Version 1.0.0) can be found
at [here](../../E-R/abstract/AbstractWPCActivity.1.0.0.md#table-of-abstractwpcactivity-properties-version-100).

## 10.6 Reference Data

All **reference-data** Group Type include `AbstractReferenceType` schema fragment.

In a Proposal Excel workbook, select `reference-data` in the Group Type pull down menu:

![ReferenceDataGroupType.png](Illustrations/10/ReferenceDataGroupType.png)

<details>
<summary markdown="span">Example of .json schema record of "Phanerozoic Eon" chronostratigraphic unit (which Group Type is reference-data) containing <code>AbstractReferenceType</code> schema fragment:</summary>

```json
{
  "id": "{{NAMESPACE}}:reference-data--ChronoStratigraphy:Phanerozoic",
  "kind": "osdu:wks:reference-data--ChronoStratigraphy:1.0.0",
  "data": {
    "Name": "Phanerozoic",
    "NameAlias": [
      {
        "AliasName": "Phanerozoic",
        "AliasNameTypeID": "{{NAMESPACE}}:reference-data--AliasNameType:UniqueIdentifier:",
        "DefinitionOrganisationID": "{{NAMESPACE}}:reference-data--StandardsOrganisation:ICS:"
      }
    ],
    "Description": "The Phanerozoic Eon [541.0-0.0]",
    "Code": "Phanerozoic",
    "AttributionAuthority": "ICS https://stratigraphy.org",
    "AttributionPublication": "https://github.com/CSIRO-enviro-informatics/interactive-geological-timescale/tree/master/src/assets",
    "AgeBegin": 541,
    "AgeEnd": 0,
    "ChildCodes": [
      "Phanerozoic.Cenozoic",
      "Phanerozoic.Mesozoic",
      "Phanerozoic.Paleozoic"
    ],
    "Colour": "#A1D4E2",
    "StratigraphicColumnRankUnitTypeID": "{{NAMESPACE}}:reference-data--StratigraphicColumnRankUnitType:Chronostratigraphic.Eonothem:",
    "ParentIDs": [],
    "Source": "Workbook Authoring/ChronoStratigraphy.1.0.0.xlsx; commit SHA 4aad0c73."
  }
}
```

</details>

A complete list of `osdu:wks:AbstractReferenceType:1.0.0` Properties (Version 1.0.0) can be found
at [here](../../E-R/abstract/AbstractReferenceType.1.0.0.md#table-of-abstractreferencetype-properties-version-100).

## 10.7 Dataset

All **dataset** Group Type include `AbstractDataset` schema fragment.

In a Proposal Excel workbook, select `dataset` in the Group Type pull down menu:

![DatasetGroupType.png](Illustrations/10/DatasetGroupType.png)

<details>
<summary markdown="span">Example of .json schema record of "Dataset X221/15" CSV file (which Group Type is dataset) containing <code>AbstractDataset</code> schema fragment:</summary>

```json
{
  "id": "partition-id:dataset--File.Image.PNG:43250e82-9a1a-5f49-87dc-0d0f2c9ac126",
  "kind": "osdu:wks:dataset--File.Image.PNG:1.0.0",
  "data": {
    "ResourceHomeRegionID": "partition-id:reference-data--OSDURegion:AWSEastUSA:",
    "ResourceHostRegionIDs": [
      "partition-id:reference-data--OSDURegion:AWSEastUSA:"
    ],
    "ResourceCurationStatus": "partition-id:reference-data--ResourceCurationStatus:CREATED:",
    "ResourceLifecycleStatus": "partition-id:reference-data--ResourceLifecycleStatus:LOADING:",
    "ResourceSecurityClassification": "partition-id:reference-data--ResourceSecurityClassification:RESTRICTED:",
    "Source": "Example Data Source",
    "ExistenceKind": "partition-id:reference-data--ExistenceKind:Prototype:",
    "TechnicalAssuranceID": "partition-id:reference-data--TechnicalAssuranceType:Certified:",
    "Name": "Dataset X221/15",
    "Description": "As originally delivered by ACME.com.",
    "TotalSize": "13245217273",
    "EncodingFormatTypeID": "partition-id:reference-data--EncodingFormatType:text%2Fcsv:",
    "SchemaFormatTypeID": "partition-id:reference-data--SchemaFormatType:CWLS%20LAS3:",
    "Endian": "BIG",
    "DatasetProperties": {
      "FileSourceInfo": {
        "FileSource": "s3://default_bucket/r1/data/provided/documents/1000.witsml",
        "PreloadFilePath": "s3://staging-area/r7/raw-data/provided/documents/1000.witsml",
        "PreloadFileCreateUser": "somebody@acme.org",
        "PreloadFileCreateDate": "2019-12-16T11:46:20.163Z",
        "PreloadFileModifyUser": "somebody.else@acme.org",
        "PreloadFileModifyDate": "2019-12-20T17:20:05.356Z",
        "Name": "1000.witsml",
        "FileSize": "95463",
        "EncodingFormatTypeID": "partition-id:reference-data--EncodingFormatType:application%2Fgeo%2Bjson:",
        "Checksum": "d41d8cd98f00b204e9800998ecf8427e",
        "ChecksumAlgorithm": "SHA-256"
      }
    },
    "Checksum": "d41d8cd98f00b204e9800998ecf8427e"
  }
}
```

</details>

A complete list of `osdu:wks:AbstractDataset:1.0.0` Properties (Version 1.0.0) can be found
at [here](../../E-R/abstract/AbstractDataset.1.0.0.md#table-of-abstractdataset-properties-version-100).

Depending on whether the dataset is a File or a FileCollection (set of files), properties from respective
dataset-specific schema fragment will also be included, which are provided below as examples.

### 10.7.1 dataset/File

In a Proposal Excel workbook, select `dataset/File` in the Group Type pull down menu:

![DatasetFileGroupType.png](Illustrations/10/DatasetFileGroupType.png)

<details>
<summary markdown="span">Example of .json schema record of "NPD-LithoChartNorthSea" PNG image file (which Group Type is dataset/File) containing <code>AbstractFile</code> schema fragment:</summary>

```json
{
  "id": "partition-id:dataset--File.GenericImage.PNG:22dca0b5-943d-52cb-9312-8e6c6fb9b25d",
  "kind": "osdu:wks:dataset--File.GenericImage.PNG:1.0.0",
  "data": {
    "ExistenceKind": "partition-id:reference-data--ExistenceKind:Actual:",
    "Name": "NPD-LithoChartNorthSea",
    "Description": "As originally delivered by ACME.com.",
    "TotalSize": "13245217273",
    "EncodingFormatTypeID": "partition-id:reference-data--EncodingFormatType:image%2Fpng:",
    "SchemaFormatTypeID": "partition-id:reference-data--SchemaFormatType:Image.PNG:",
    "Endian": "BIG",
    "DatasetProperties": {
      "FileSourceInfo": {
        "FileSource": "s3://default_bucket/r1/data/provided/documents/geo-referenced-curtains/NPD-LithoChartNorthSea.png",
        "PreloadFilePath": "s3://staging-area/r7/raw-data/provided/documents/geo-referenced-curtains/NPD-LithoChartNorthSea.png",
        "PreloadFileCreateUser": "somebody@acme.org",
        "PreloadFileCreateDate": "2019-12-16T11:46:20.163Z",
        "PreloadFileModifyUser": "somebody.else@acme.org",
        "PreloadFileModifyDate": "2019-12-20T17:20:05.356Z",
        "Name": "NPD-LithoChartNorthSea.png",
        "FileSize": "95463",
        "EncodingFormatTypeID": "partition-id:reference-data--EncodingFormatType:image%2Fpng:",
        "Checksum": "d41d8cd98f00b204e9800998ecf8427e",
        "ChecksumAlgorithm": "SHA-256"
      },
      "Checksum": "d41d8cd98f00b204e9800998ecf8427e"
    }
  }
}
```

</details>

A complete list of `osdu:wks:AbstractFile:1.0.0` Properties (Version 1.0.0) can be found
at [here](../../E-R/abstract/AbstractFile.1.0.0.md#table-of-abstractfile-properties-version-100).

### 10.7.2 dataset/FileCollection

In a Proposal Excel workbook, select `dataset/FileCollection` in the Group Type pull down menu:

![DatasetFileCollectionGroupType.png](Illustrations/10/DatasetFileCollectionGroupType.png)

<details>
<summary markdown="span">Example of .json schema record of "Dataset X221/15" with multiple Bluware OpenVDS files (which Group Type is dataset/FileCollection) containing <code>AbstractFileCollection</code> schema fragment:</summary>

```json
{
  "id": "partition-id:dataset--FileCollection.Bluware.OpenVDS:db7e8d3e-4a3f-5007-aa82-a5cf427fb8b4",
  "kind": "osdu:wks:dataset--FileCollection.Bluware.OpenVDS:1.0.0",
  "data": {
    "ResourceHomeRegionID": "partition-id:reference-data--OSDURegion:AWSEastUSA:",
    "ResourceHostRegionIDs": [
      "partition-id:reference-data--OSDURegion:AWSEastUSA:"
    ],
    "ResourceCurationStatus": "partition-id:reference-data--ResourceCurationStatus:CREATED:",
    "ResourceLifecycleStatus": "partition-id:reference-data--ResourceLifecycleStatus:LOADING:",
    "ResourceSecurityClassification": "partition-id:reference-data--ResourceSecurityClassification:RESTRICTED:",
    "Source": "Example Data Source",
    "ExistenceKind": "partition-id:reference-data--ExistenceKind:Prototype:",
    "TechnicalAssuranceID": "partition-id:reference-data--TechnicalAssuranceType:Certified:",
    "Name": "Dataset X221/15",
    "Description": "As originally delivered by ACME.com.",
    "TotalSize": "13245217273",
    "EncodingFormatTypeID": "partition-id:reference-data--EncodingFormatType:text%2Fcsv:",
    "SchemaFormatTypeID": "partition-id:reference-data--SchemaFormatType:CWLS%20LAS3:",
    "Endian": "BIG",
    "DatasetProperties": {
      "FileCollectionPath": "s3://default_bucket/opendes/data/vds-dataset/",
      "IndexFilePath": "s3://default_bucket/opendes/data/vds-dataset/vds-dataset.index",
      "FileSourceInfos": [
        {
          "FileSource": "s3://default_bucket/opendes/data/vds-dataset/vds-file-1",
          "PreloadFilePath": "s3://staging-area/r7/raw-data/provided/documents/vds-file-1",
          "Name": "vds-file-1",
          "PreloadFileCreateUser": "somebody@acme.org",
          "PreloadFileCreateDate": "2019-12-16T11:46:20.163Z",
          "PreloadFileModifyUser": "somebody.else@acme.org",
          "PreloadFileModifyDate": "2019-12-20T17:20:05.356Z",
          "FileSize": "439452464",
          "Checksum": "d41d8cd98f00b204e9800998ecf8427e",
          "ChecksumAlgorithm": "MD5"
        },
        {
          "FileSource": "s3://default_bucket/opendes/data/vds-dataset/vds-file-2",
          "PreloadFilePath": "s3://staging-area/r7/raw-data/provided/documents/vds-file-2",
          "Name": "vds-file-2",
          "PreloadFileCreateUser": "somebody@acme.org",
          "PreloadFileCreateDate": "2019-12-16T11:50:40.321Z",
          "PreloadFileModifyUser": "somebody.else@acme.org",
          "PreloadFileModifyDate": "2019-12-20T17:59:03.456Z",
          "FileSize": "433645463",
          "Checksum": "204e9800998ecf8427ed41d8cd98f00b",
          "ChecksumAlgorithm": "MD5"
        }
      ],
      "Checksum": "d41d8cd98f00b204e9800998ecf8427e"
    },
    "ImportTimeStamp": "2020-12-16T11:52:24.477Z"
  }
}
```

</details>

A complete list of `osdu:wks:AbstractFileCollection:1.0.0` Properties (Version 1.0.0) can be found
at [here](../../E-R/abstract/AbstractFileCollection.1.0.0.md#table-of-abstractfilecollection-properties-version-100).



---

## Links

1. Return to the [Beginning of the Chapter](#TOC)
2. Next Chapter: [Appendix A References](90-References.md)
3. Browse to the [Schema Usage Guide Table of Contents](../README.md)