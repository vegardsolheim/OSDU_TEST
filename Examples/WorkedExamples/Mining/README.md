**Table of Contents**

[[_TOC_]]

# Mining

## Drillhole Collar
This folder contains a WorkExample for a proposed, Mining domain, [Drillhole Collar schema](records/DrillholeCollar.1.0.0.json)

### 1. Spatial Information
The fragment below contains an example record identifying both the **horizontal and vertical** coordinate reference systems (CRS) and the values for this particular drillhole. This approach utilizing GeoJSON and is different approach to the existing oil & gas Well & Wellbore objects. The drillhole is 300m deep from the Australian Height Datum. EPSG Code 5711.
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
The fragment below contains the `.data` block. for an example drillhole collar record. The record still inherits the `AbstractMaster` and `AbstractFacility` fragment but is a simplified approach to the existing oil & gas Well & Wellbore objects.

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

### 3. Complete Drillhole Collar example

<details>
<summary markdown="span">DrillholeCollar - Full Record</summary>
<OsduImportJSON>[Open the full record.](records/DrillholeCollar.1.0.0.json)</OsduImportJSON>

```json
{
  "id": "namespace:master-data--DrillholeCollar:North-1A",
  "kind": "osdu:wks:master-data--DrillholeCollar:1.0.0",
  "version": 1562066009929332,
  "acl": {
    "owners": [
      "someone@company.com"
    ],
    "viewers": [
      "someone@company.com"
    ]
  },
  "legal": {
    "legaltags": [
      "Example legaltags"
    ],
    "otherRelevantDataCountries": [
      "US"
    ],
    "status": "compliant"
  },
  "tags": {
    "NameOfKey": "String value"
  },
  "createTime": "2020-12-16T11:46:20.163Z",
  "createUser": "some-user@some-company-cloud.com",
  "modifyTime": "2020-12-16T11:52:24.477Z",
  "modifyUser": "some-user@some-company-cloud.com",
  "ancestry": {
    "parents": []
  },
  "meta": [
    {
      "kind": "Unit",
      "name": "m",
      "persistableReference": "{\"abcd\":{\"a\":0.0,\"b\":1.0,\"c\":1.0,\"d\":0.0},\"symbol\":\"m\",\"baseMeasurement\":{\"ancestry\":\"L\",\"type\":\"UM\"},\"type\":\"UAD\"}",
      "unitOfMeasureID": "namespace:reference-data--UnitOfMeasure:m:",
      "propertyNames": [
        "FacilitySpecifications[0].FacilitySpecificationQuantity",
        "TotalDepth",
        "DrillTypeIntervals[].TopDepth",
        "DrillTypeIntervals[].BaseDepth"
      ]
    },
    {
      "kind": "Unit",
      "name": "dega",
      "persistableReference": "{\"abcd\":{\"a\":0.0,\"b\":3.141592653589793,\"c\":180.0,\"d\":0.0},\"symbol\":\"dega\",\"baseMeasurement\":{\"ancestry\":\"A\",\"type\":\"UM\"},\"type\":\"UAD\"}",
      "unitOfMeasureID": "namespace:reference-data--UnitOfMeasure:dega:",
      "propertyNames": [
        "Azimuth",
        "Dip"
      ]
    }
  ],
  "data": {
    "ResourceHomeRegionID": "namespace:reference-data--OSDURegion:AWSEastUSA:",
    "ResourceHostRegionIDs": [
      "namespace:reference-data--OSDURegion:AWSEastUSA:"
    ],
    "ResourceCurationStatus": "namespace:reference-data--ResourceCurationStatus:Created:",
    "ResourceLifecycleStatus": "namespace:reference-data--ResourceLifecycleStatus:Loading:",
    "Source": "Example Data Source",
    "ExistenceKind": "namespace:reference-data--ExistenceKind:Prototype:",
    "NameAliases": [
      {
        "AliasName": "Example AliasName",
        "AliasNameTypeID": "namespace:reference-data--AliasNameType:RegulatoryIdentifier:",
        "DefinitionOrganisationID": "namespace:master-data--Organisation:SomeUniqueOrganisationID:",
        "EffectiveDateTime": "2020-02-13T09:13:15.55Z",
        "TerminationDateTime": "2020-02-13T09:13:15.55Z"
      }
    ],
    "GeoContexts": [
      {
        "GeoPoliticalEntityID": "namespace:master-data--GeoPoliticalEntity:SomeUniqueGeoPoliticalEntityID:",
        "GeoTypeID": "namespace:reference-data--GeoPoliticalEntityType:Area:"
      },
      {
        "BasinID": "namespace:master-data--Basin:SomeUniqueBasinID:",
        "GeoTypeID": "namespace:reference-data--BasinType:ArcWrenchOceanContinent:"
      },
      {
        "FieldID": "namespace:master-data--Field:SomeUniqueFieldID:",
        "GeoTypeID": "Field"
      },
      {
        "PlayID": "namespace:master-data--Play:SomeUniquePlayID:",
        "GeoTypeID": "namespace:reference-data--PlayType:CarbonCaptureAndStorage:"
      },
      {
        "ProspectID": "namespace:master-data--Prospect:SomeUniqueProspectID:",
        "GeoTypeID": "namespace:reference-data--ProspectType:Structural.Anticline:"
      }
    ],
    "SpatialLocation": {
      "SpatialLocationCoordinatesDate": "2020-02-13T09:13:15.55Z",
      "QuantitativeAccuracyBandID": "namespace:reference-data--QuantitativeAccuracyBand:Length.LessThan1m:",
      "QualitativeSpatialAccuracyTypeID": "namespace:reference-data--QualitativeSpatialAccuracyType:Assumed:",
      "CoordinateQualityCheckPerformedBy": "Example CoordinateQualityCheckPerformedBy",
      "CoordinateQualityCheckDateTime": "2020-02-13T09:13:15.55Z",
      "CoordinateQualityCheckRemarks": [
        "Example CoordinateQualityCheckRemarks"
      ],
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
                [456789.0, 7654321.0, 312.5],
                [456950.97, 7654321.0, 12.5]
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
      },
      "Wgs84Coordinates": {
        "type": "FeatureCollection",
        "features": [
          {
            "type": "Feature",
            "properties": {},
            "geometry": {
              "type": "LineString",
              "coordinates": [
                [146.9512345, -41.1234567, 312.5],
                [146.9525789, -41.1234567, 12.5]
              ]
            },
            "bbox": [
              146.9512345,
              -41.1234567,
              146.9525789,
              -41.1234567
            ]
          }
        ],
        "bbox": [
          146.9512345,
          -41.1234567,
          146.9525789,
          -41.1234567
        ]
      },
      "AppliedOperations": [
        "transformation GDA94 to WGS84 using GDA94_to_WGS84_1; 1 points successfully transformed"
      ],
      "SpatialParameterTypeID": "namespace:reference-data--SpatialParameterType:Outline:",
      "SpatialGeometryTypeID": "namespace:reference-data--SpatialGeometryType:LineString:"
    },
    "VersionCreationReason": "Example VersionCreationReason",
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
        "EffectiveDate": "2020-02-13",
        "Comment": "This is free form text from reviewer, e.g. restrictions on use"
      }
    ],
    "FacilityID": "Example External Facility Identifier",
    "FacilityTypeID": "namespace:reference-data--FacilityType:Well:",
    "FacilityOperators": [
      {
        "FacilityOperatorID": "Example Facility Operator ID",
        "FacilityOperatorOrganisationID": "namespace:master-data--Organisation:SomeUniqueOrganisationID:",
        "EffectiveDateTime": "2020-02-13T09:13:15.55Z",
        "TerminationDateTime": "2020-02-13T09:13:15.55Z",
        "Remark": "Example Remark"
      }
    ],
    "InitialOperatorID": "namespace:master-data--Organisation:SomeUniqueOrganisationID:",
    "CurrentOperatorID": "namespace:master-data--Organisation:SomeUniqueOrganisationID:",
    "DataSourceOrganisationID": "namespace:master-data--Organisation:SomeUniqueOrganisationID:",
    "OperatingEnvironmentID": "namespace:reference-data--OperatingEnvironment:Onshore:",
    "FacilityName": "North Drillhole 1A",
    "FacilityDescription": "Drillhole Collar for a mining drill hole",
    "FacilityStates": [
      {
        "EffectiveDateTime": "2020-02-13T09:13:15.55Z",
        "TerminationDateTime": "2020-02-13T09:13:15.55Z",
        "FacilityStateTypeID": "namespace:reference-data--FacilityStateType:Closed:",
        "Remark": "Example Remark"
      }
    ],
    "FacilityEvents": [
      {
        "FacilityEventTypeID": "namespace:reference-data--FacilityEventType:Abandon:",
        "EffectiveDateTime": "2020-02-13T09:13:15.55Z",
        "TerminationDateTime": "2020-02-13T09:13:15.55Z",
        "Remark": "Example Remark"
      }
    ],
    "FacilitySpecifications": [
      {
        "EffectiveDateTime": "2020-02-13T09:13:15.55Z",
        "TerminationDateTime": "2020-02-13T09:13:15.55Z",
        "FacilitySpecificationQuantity": 12345.6,
        "FacilitySpecificationDateTime": "2020-02-13T09:13:15.55Z",
        "FacilitySpecificationIndicator": true,
        "FacilitySpecificationText": "Example FacilitySpecificationText",
        "UnitOfMeasureID": "namespace:reference-data--UnitOfMeasure:m:",
        "ParameterTypeID": "namespace:reference-data--ParameterType:SlotName:"
      }
    ],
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
    ],
    "ExtensionProperties": {}
  }
}
```
</details>