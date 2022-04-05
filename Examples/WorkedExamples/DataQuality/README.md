<a name="TOC">Table of Contents</a>

[[_TOC_]]

# Usage of `work-product-component--DataQuality`

Identifying the fit-for-purpose data is important for any consumer of a data platform. This can be done by creating
quality rules for the data for performing different quality checks.

OSDU has defined a number of schemas for the creation of Business rule(s) and rule-set(s) as required, and the generated
work-product-component indicating the overall quality of the data for the evaluated OSDU data type record.

- [`work-product-component--DataQuality:1.1.0`](../../../E-R/work-product-component/DataQuality.1.1.0.md) is used to
  store the results from a run of Data Quality Metric Evaluation engine. It captures summary information, such as which
  Business rule-set(s) and rule(s) have been used, when this was run and by whom. It also captures the evaluated quality
  metrics for the evaluated OSDU data type record.
    - [`AbstractBusinessRules:1.0.0`](../../../E-R/abstract/AbstractBusinessRule.1.0.0.md) schema fragment defines the
      Business Rule, which is a collection of one or more data quality rule-sets with their run status, as well as a
      collection of individual data quality rules with their run status.
    - [`AbstractQualityMetric:1.1.0`](../../../E-R/abstract/AbstractQualityMetric.1.1.0.md) schema fragment contains the
      properties for data profiling and data metrics of OSDU data types.
- [`reference-data--QualityDataRule:1.1.0`](../../../E-R/reference-data/QualityDataRule.1.1.0.md) is used to create data
  quality rule(s), and the output of rule(s) execution is stored
  in [work-product-component--DataQuality](../../../E-R/work-product-component/DataQuality.1.1.0.md).
- [`reference-data--QualityDataRuleSet:2.0.0`](../../../E-R/reference-data/QualityDataRuleSet.2.0.0.md) is used as a
  collection of multiple data quality rules.

The entity relationships are shown in the diagram below:

![Entity Relationships](EntityRelationships/OSDU_DataQuality_Entities.png)

The different data elements
of [`work-product-component--DataQuality:1.1.0`](../../../E-R/work-product-component/DataQuality.1.1.0.md) have
undergone revision. This document outlines the specific revision in the different schemas and relationship
to `work-product-component--DataQuality`. This document also provides example of how multiple Business rules can be
created for a specific OSDU data type, and how the data quality metric score is stored in
`work-product-component--DataQuality` record after the rules are executed.

## Changes compared to `work-product-component--DataQuality:1.0.0`

The purpose of the new changes were:

### 1. Update in [`AbstractQualityMetric:1.1.0`](../../../E-R/abstract/AbstractQualityMetric.1.1.0.md) &rarr; `data.QualityMetric.MetadataScore`

`data.QualityMetric.MetadataScore` property is introduced
in [`AbstractQualityMetric:1.1.0`](../../../E-R/abstract/AbstractQualityMetric.1.1.0.md) to allow storing of the score
in % for the evaluated record.

## Changes compared to `reference-data--QualityDataRule:1.0.0`

The purpose of the new changes were:

### 1. DataRuleDimensionTypes

In the Data Quality Management space, there are widely known data quality dimensions, which are important to be able to
assess the specific aspects of the data and clearly distinguish different rule purposes, such as:

- Accuracy
- Availability
- Completeness
- Conformance
- Consistency

<ins>Note</ins>:
OSDU [`reference-data--DataRuleDimensionType:1.0.0`](../../../E-R/reference-data/DataRuleDimensionType.1.0.0.md)
with its Governance Model defined as **Open** adopts the published reference values list from
PPDM [Quality_Data_Rule_Set_PPDM_20220328](https://og.enterprise.slack.com/files/U027UFFRUUA/F038SGPGDRU/quality_data_rule_set_ppdm_20220328.xlsx)
, which list follows Quality dimensions defined in ISO/IEC 25012.

## Changes compared to `reference-data--QualityDataRuleSet:1.0.0`

The purpose of the new changes were:

### 1. AbstractReferenceType

[`AbstractReferenceType:1.0.0`](../../../E-R/abstract/AbstractReferenceType.1.0.0.md), which was missing in
previous `reference-data--QualityDataRuleSet:1.0.0`, is now included
in [`reference-data--QualityDataRuleSet:2.0.0`](../../../E-R/reference-data/QualityDataRuleSet.2.0.0.md).

### 2. EvaluatedKind

`data.DataRules[].DataRule.EvaluatedKind` property is introduced
in [`reference-data--QualityDataRuleSet:2.0.0`](../../../E-R/reference-data/QualityDataRuleSet.2.0.0.md) to be able to
know which OSDU data type this rule-set applies to.

<ins>A few important notes</ins>:

- Version-specific and non-version-specific kind can be defined. For example, osdu:wks:master-data--Well:1 (requiring
  only the major version and permits any minor and patch version); osdu:wks:master-data--Wellbore:1.0.0 (this is
  version-specific); osdu:wks:work-product-component--WellLog (this is unspecific accepting any version).
- A total wildcard would have to end with a `:` like this: `osdu:wks:group-type--EntityType:`.

## Use Case Examples

In the following example use case, multiple Business rules can be created for a `master-data--Wellbore` OSDU data type,
and how the data quality metric score is stored in `work-product-component--DataQuality` record after the rules are
executed.

<details>

<summary markdown="span">Here is a snippet of a data block of a <code>master-data--Wellbore</code> JSON Schema Fragment Example</summary>

<OsduImportJSON>[`master-data--Wellbore`, Full](master-data/wellbore.json#only.data)</OsduImportJSON>

```json
{
  "data": {
    "ResourceHomeRegionID": "namespace:reference-data--OSDURegion:AWSEastUSA:",
    "ResourceHostRegionIDs": [
      "namespace:reference-data--OSDURegion:AWSEastUSA:"
    ],
    "ResourceCurationStatus": "namespace:reference-data--ResourceCurationStatus:CREATED:",
    "ResourceLifecycleStatus": "namespace:reference-data--ResourceLifecycleStatus:LOADING:",
    "ResourceSecurityClassification": "namespace:reference-data--ResourceSecurityClassification:RESTRICTED:",
    "Source": "Example Data Source",
    "ExistenceKind": "namespace:reference-data--ExistenceKind:Prototype:",
    "TechnicalAssuranceID": "namespace:reference-data--TechnicalAssuranceType:Certified:",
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
        "BasinID": "namespace:master-data--Basin:SomeUniqueBasinID:",
        "GeoTypeID": "namespace:reference-data--BasinType:ArcWrenchOceanContinent:"
      }
    ],
    "SpatialLocation": {
      "SpatialLocationCoordinatesDate": "2020-02-13T09:13:15.55Z",
      "QuantitativeAccuracyBandID": "namespace:reference-data--QuantitativeAccuracyBand:Length.LessThan1m:",
      "QualitativeSpatialAccuracyTypeID": "namespace:reference-data--QualitativeSpatialAccuracyType:Confirmed:",
      "CoordinateQualityCheckPerformedBy": "Example CoordinateQualityCheckPerformedBy",
      "CoordinateQualityCheckDateTime": "2020-02-13T09:13:15.55Z",
      "CoordinateQualityCheckRemarks": [
        "Example CoordinateQualityCheckRemarks"
      ],
      "AsIngestedCoordinates": {
        "type": "AnyCrsFeatureCollection",
        "CoordinateReferenceSystemID": "namespace:reference-data--CoordinateReferenceSystem:BoundProjected:EPSG::32021_EPSG::15851:",
        "VerticalCoordinateReferenceSystemID": "namespace:reference-data--CoordinateReferenceSystem:Vertical:EPSG::5714:",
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
    "VersionCreationReason": "Example VersionCreationReason",
    "FacilityID": "Example External Facility Identifier",
    "FacilityTypeID": "namespace:reference-data--FacilityType:Well:",
    "FacilityOperators": [
      {
        "FacilityOperatorID": "Example Facility Operator ID",
        "FacilityOperatorOrganisationID": "namespace:master-data--Organisation:SomeUniqueOrganisationID:",
        "EffectiveDateTime": "2020-02-13T09:13:15.55Z",
        "TerminationDateTime": "2020-02-13T09:13:15.55Z"
      }
    ],
    "InitialOperatorID": "namespace:master-data--Organisation:SomeUniqueOrganisationID:",
    "CurrentOperatorID": "namespace:master-data--Organisation:SomeUniqueOrganisationID:",
    "DataSourceOrganisationID": "namespace:master-data--Organisation:SomeUniqueOrganisationID:",
    "OperatingEnvironmentID": "namespace:reference-data--OperatingEnvironment:Onshore:",
    "FacilityName": "Example FacilityName",
    "FacilityStates": [
      {
        "EffectiveDateTime": "2020-02-13T09:13:15.55Z",
        "TerminationDateTime": "2020-02-13T09:13:15.55Z",
        "FacilityStateTypeID": "namespace:reference-data--FacilityStateType:Planning:"
      }
    ],
    "FacilityEvents": [
      {
        "FacilityEventTypeID": "namespace:reference-data--FacilityEventType:Abandon:",
        "EffectiveDateTime": "2020-02-13T09:13:15.55Z",
        "TerminationDateTime": "2020-02-13T09:13:15.55Z"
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
    "WellID": "namespace:master-data--Well:SomeUniqueWellID:",
    "SequenceNumber": 2,
    "VerticalMeasurements": [
      {
        "VerticalMeasurementID": "Example VerticalMeasurementID1",
        "EffectiveDateTime": "2020-02-13T09:13:15.55Z",
        "VerticalMeasurement": 1456,
        "TerminationDateTime": "2020-02-13T09:13:15.55Z",
        "VerticalMeasurementTypeID": "namespace:reference-data--VerticalMeasurementType:PBD:",
        "VerticalMeasurementPathID": "namespace:reference-data--VerticalMeasurementPath:MD:",
        "VerticalMeasurementSourceID": "namespace:reference-data--VerticalMeasurementSource:DRL:",
        "WellboreTVDTrajectoryID": "namespace:work-product-component--WellboreTrajectory:WellboreTrajectory-911bb71f-06ab-4deb-8e68-b8c9229dc76b:",
        "VerticalMeasurementUnitOfMeasureID": "namespace:reference-data--UnitOfMeasure:m:",
        "VerticalCRSID": "namespace:reference-data--CoordinateReferenceSystem:BoundProjected:EPSG::32021_EPSG::15851:",
        "VerticalReferenceID": "Example VerticalReferenceID",
        "VerticalMeasurementDescription": "Example VerticalMeasurementDescription"
      },
      {
        "VerticalMeasurementID": "Example VerticalMeasurementID2",
        "EffectiveDateTime": "2020-02-13T09:13:15.55Z",
        "VerticalMeasurement": 250,
        "TerminationDateTime": "2020-02-13T09:13:15.55Z",
        "VerticalMeasurementTypeID": "namespace:reference-data--VerticalMeasurementType:KB:",
        "VerticalMeasurementPathID": "namespace:reference-data--VerticalMeasurementPath:MD:",
        "VerticalMeasurementSourceID": "namespace:reference-data--VerticalMeasurementSource:DRL:",
        "WellboreTVDTrajectoryID": "namespace:work-product-component--WellboreTrajectory:WellboreTrajectory-911bb71f-06ab-4deb-8e68-b8c9229dc76b:",
        "VerticalMeasurementUnitOfMeasureID": "namespace:reference-data--UnitOfMeasure:m:",
        "VerticalCRSID": "namespace:reference-data--CoordinateReferenceSystem:BoundProjected:EPSG::32021_EPSG::15851:",
        "VerticalReferenceID": "Example VerticalReferenceID",
        "VerticalMeasurementDescription": "Example VerticalMeasurementDescription"
      }
    ],
    "DrillingReasons": [
      {
        "DrillingReasonTypeID": "namespace:reference-data--DrillingReasonType:Development:",
        "EffectiveDateTime": "2020-02-13T09:13:15.55Z",
        "TerminationDateTime": "2020-02-13T09:13:15.55Z"
      }
    ],
    "KickOffWellbore": "namespace:master-data--Wellbore:SomeUniqueWellboreID:",
    "TrajectoryTypeID": "namespace:reference-data--WellboreTrajectoryType:Vertical:",
    "DefinitiveTrajectoryID": "namespace:work-product-component--WellboreTrajectory:WellboreTrajectory-911bb71f-06ab-4deb-8e68-b8c9229dc76b:",
    "TargetFormation": "namespace:reference-data--GeologicalFormation:Bakken:",
    "PrimaryMaterialID": "namespace:reference-data--MaterialType:Steel:",
    "DefaultVerticalMeasurementID": "Example DefaultVerticalMeasurementID",
    "ProjectedBottomHoleLocation": {
      "SpatialLocationCoordinatesDate": "2020-02-13T09:13:15.55Z",
      "QuantitativeAccuracyBandID": "namespace:reference-data--QuantitativeAccuracyBand:Length.LessThan1m:",
      "QualitativeSpatialAccuracyTypeID": "namespace:reference-data--QualitativeSpatialAccuracyType:Confirmed:",
      "CoordinateQualityCheckPerformedBy": "Example CoordinateQualityCheckPerformedBy",
      "CoordinateQualityCheckDateTime": "2020-02-13T09:13:15.55Z",
      "CoordinateQualityCheckRemarks": [
        "Example CoordinateQualityCheckRemarks"
      ],
      "AsIngestedCoordinates": {
        "type": "AnyCrsFeatureCollection",
        "CoordinateReferenceSystemID": "namespace:reference-data--CoordinateReferenceSystem:BoundProjected:EPSG::32021_EPSG::15851:",
        "VerticalCoordinateReferenceSystemID": "namespace:reference-data--CoordinateReferenceSystem:Vertical:EPSG::5714:",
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
    "GeographicBottomHoleLocation": {
      "SpatialLocationCoordinatesDate": "2020-02-13T09:13:15.55Z",
      "QuantitativeAccuracyBandID": "namespace:reference-data--QuantitativeAccuracyBand:Length.LessThan1m:",
      "QualitativeSpatialAccuracyTypeID": "namespace:reference-data--QualitativeSpatialAccuracyType:Confirmed:",
      "CoordinateQualityCheckPerformedBy": "Example CoordinateQualityCheckPerformedBy",
      "CoordinateQualityCheckDateTime": "2020-02-13T09:13:15.55Z",
      "CoordinateQualityCheckRemarks": [
        "Example CoordinateQualityCheckRemarks"
      ],
      "AsIngestedCoordinates": {
        "type": "AnyCrsFeatureCollection",
        "CoordinateReferenceSystemID": "namespace:reference-data--CoordinateReferenceSystem:BoundProjected:EPSG::32021_EPSG::15851:",
        "VerticalCoordinateReferenceSystemID": "namespace:reference-data--CoordinateReferenceSystem:Vertical:EPSG::5714:",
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
    "ExtensionProperties": {}
  }
}
```

</details>

For such a `master-data--Wellbore` record, **Completeness data quality dimension** rules can be created to check for two
properties not being null.

### 1. **Completeness** QualityDataRule # 1

<details>

<summary markdown="span">Completeness QualityDataRule # 1 to check for "FacilityName should not be null" JSON Schema Fragment Example</summary>

<OsduImportJSON>[Completeness QualityDataRule1, Full](reference-data/QualityDataRule1-Completeness-FacilityNameNotNull.json#only.data)</OsduImportJSON>

```json
{
  "data": {
    "Name": "Completeness rule for FacilityName",
    "ExternalRuleID": "Example ExternalRuleID",
    "DataRuleStatement": "FacilityName should not be null",
    "DataRuleRevision": "Example DataRuleRevision",
    "DataRuleStatus": "Example DataRuleStatus",
    "DataRuleCreatedOn": "2020-02-13T09:13:15.55Z",
    "DataRuleCreatedBy": "Example DataRuleCreatedBy",
    "DataRulePublishedOn": "2020-02-13T09:13:15.55Z",
    "DataRuleUpdatedOn": "2020-02-13T09:13:15.55Z",
    "DataRuleDimensionTypeID": "partition_id:reference-data--DataRuleDimensionType:Completeness:",
    "ExtensionProperties": {}
  }
}
```

</details>

### 2. **Completeness** QualityDataRule # 2

<details>

<summary markdown="span">Completeness QualityDataRule # 2 to check for "FacilityTypeID should not be null" JSON Schema Fragment Example</summary>

<OsduImportJSON>[Completeness QualityDataRule2, Full](reference-data/QualityDataRule2-Completeness-FacilityTypeIDNotNull.json#only.data)</OsduImportJSON>

```json
{
  "data": {
    "Name": "Completeness rule for FacilityTypeID",
    "ExternalRuleID": "Example ExternalRuleID",
    "DataRuleStatement": "FacilityTypeID should not be null",
    "DataRuleRevision": "Example DataRuleRevision",
    "DataRuleStatus": "Example DataRuleStatus",
    "DataRuleCreatedOn": "2020-02-13T09:13:15.55Z",
    "DataRuleCreatedBy": "Example DataRuleCreatedBy",
    "DataRulePublishedOn": "2020-02-13T09:13:15.55Z",
    "DataRuleUpdatedOn": "2020-02-13T09:13:15.55Z",
    "DataRuleDimensionTypeID": "partition_id:reference-data--DataRuleDimensionType:Completeness:",
    "ExtensionProperties": {}
  }
}
```

</details>

Similarly, **Validity data quality dimension** rules can be created to check for two properties having expected values.

### 3. **Validity** QualityDataRule # 1

<details>

<summary markdown="span">Validity QualityDataRule # 1 to check for "VerticalMeasurement should be greater than 1000m" when <code>VerticalMeasurements.VerticalMeasurementTypeID</code> = <code>PBD</code> JSON Schema Fragment Example</summary>

<OsduImportJSON>[Validity QualityDataRule1, Full](reference-data/QualityDataRule1-Validity-VerticalMeasurementGreaterThan1000m.json#only.data)</OsduImportJSON>

```json
{
  "data": {
    "Name": "Validity rule for VerticalMeasurement",
    "ExternalRuleID": "Example ExternalRuleID",
    "DataRuleStatement": "VerticalMeasurements.VerticalMeasurement should be greater than 1000m when VerticalMeasurements.VerticalMeasurementTypeID is namespace:reference-data--VerticalMeasurementType:PBD",
    "DataRuleRevision": "Example DataRuleRevision",
    "DataRuleStatus": "Example DataRuleStatus",
    "DataRuleCreatedOn": "2020-02-13T09:13:15.55Z",
    "DataRuleCreatedBy": "Example DataRuleCreatedBy",
    "DataRulePublishedOn": "2020-02-13T09:13:15.55Z",
    "DataRuleUpdatedOn": "2020-02-13T09:13:15.55Z",
    "DataRuleDimensionTypeID": "partition_id:reference-data--DataRuleDimensionType:Validity:",
    "ExtensionProperties": {}
  }
}
```

</details>

### 4. **Validity** QualityDataRule # 2

<details>

<summary markdown="span">Validity QualityDataRule # 2 to check for "VerticalMeasurement should be less than 200m" when <code>VerticalMeasurements.VerticalMeasurementTypeID</code> = <code>KB</code> JSON Schema Fragment Example</summary>

<OsduImportJSON>[Validity QualityDataRule2, Full](reference-data/QualityDataRule2-Validity-VerticalMeasurementLessThan200m.json#only.data)</OsduImportJSON>

```json
{
  "data": {
    "Name": "Validity rule for VerticalMeasurement",
    "ExternalRuleID": "Example ExternalRuleID",
    "DataRuleStatement": "VerticalMeasurements.VerticalMeasurement should be less than 200m when VerticalMeasurements.VerticalMeasurementTypeID is namespace:reference-data--VerticalMeasurementType:KB",
    "DataRuleRevision": "Example DataRuleRevision",
    "DataRuleStatus": "Example DataRuleStatus",
    "DataRuleCreatedOn": "2020-02-13T09:13:15.55Z",
    "DataRuleCreatedBy": "Example DataRuleCreatedBy",
    "DataRulePublishedOn": "2020-02-13T09:13:15.55Z",
    "DataRuleUpdatedOn": "2020-02-13T09:13:15.55Z",
    "DataRuleDimensionTypeID": "partition_id:reference-data--DataRuleDimensionType:Validity:",
    "ExtensionProperties": {}
  }
}
```

</details>

### 5. QualityDataRuleSet (with different data quality dimension rules)

The above 4 different data quality dimension rules can then be combined into a rule-set
for `data.DataRules[].DataRule.EvaluatedKind` = `osdu:wks:master-data-Wellbore:1.0.0`.

<details>

<summary markdown="span">QualityDataRuleSet to check for <code>data.DataRules[].DataRule.EvaluatedKind</code> = <code>osdu:wks:master-data-Wellbore:1.0.0</code> JSON Schema Fragment Example</summary>

<OsduImportJSON>[QualityDataRuleSet, Full](reference-data/QualityDataRuleSet1-4Rules.json#only.data)</OsduImportJSON>

```json
{
  "data": {
    "Name": "Ruleset for osdu:wks:master-data--Wellbore:1.0.0",
    "DataRules": [
      {
        "DataRuleID": "namespace:reference-data--QualityDataRule:CompletenessRule1",
        "DataRulePurposeClass": "namespace:reference-data--DataRulePurposeType:Information:"
      },
      {
        "DataRuleID": "namespace:reference-data--QualityDataRule:CompletenessRule2",
        "DataRulePurposeClass": "namespace:reference-data--DataRulePurposeType:Information:"
      },
      {
        "DataRuleID": "namespace:reference-data--QualityDataRule:ValidityRule1",
        "DataRulePurposeClass": "namespace:reference-data--DataRulePurposeType:Error:"
      },
      {
        "DataRuleID": "namespace:reference-data--QualityDataRule:ValidityRule2",
        "DataRulePurposeClass": "namespace:reference-data--DataRulePurposeType:Error:"
      }
    ],
    "EvaluatedKind": "osdu:wks:master-data-Wellbore:1.0.0",
    "ExtensionProperties": {}
  }
}
```

</details>

### 6. `work-product-component--DataQuality` record generated with `data.QualityMetric.MetadataScore` for Single QualityDataRuleSet

When those Business rules are executed for the `master-data--Wellbore` evaluated OSDU data type record,
a `work-product-component--DataQuality` record is generated, which contains the details about the rules executed and the
overall quality score for the record as per those rules. In the example of `master-data--Wellbore` evaluated OSDU data
type record, let us say that two of the **Completeness** QualityDataRules and **Validity** QualityDataRule # 1 will
pass. **Validity** QualityDataRule # 2 will fail as VerticalMeasurement in the record is greater than 200m. Since 3
rules out of 4 are passing, therefore `data.QualityMetric.MetadataScore` will be 75%.

<details>

<summary markdown="span"><code>work-product-component--DataQuality</code> record generated with <code>data.QualityMetric.MetadataScore</code> = 75% after rule-set execution JSON Schema Fragment Example</summary>

<OsduImportJSON>[`work-product-component-DataQuality` with `data.QualityMetric.MetadataScore`, Full](work-product-component/DataQuality1.json#only.data.QualityMetric.MetadataScore)</OsduImportJSON>

```json
{
  "data": {
    "BusinessRules": {
      "DataRuleSets": [
        {
          "DataRuleSetID": "namespace:reference-data--QualityDataRuleSet:ddb4a48e-4a6c-5b24-8163-b73157564deb",
          "DataRuleSetRunStatus": true
        }
      ],
      "DataRules": [
        {
            "DataRuleID": "namespace:reference-data--QualityDataRule:CompletenessRule1",
            "DataRuleRunStatus": true
        },
        {
            "DataRuleID": "namespace:reference-data--QualityDataRule:CompletenessRule2",
            "DataRuleRunStatus": true
        },
        {
            "DataRuleID": "namespace:reference-data--QualityDataRule:ValidityRule1",
            "DataRuleRunStatus": true
        },
        {
            "DataRuleID": "namespace:reference-data--QualityDataRule:ValidityRule2",
            "DataRuleRunStatus": false
        }
      ]
    },
    "QualityMetric": {
      "MetadataScore": 75
    }
  }
}
```

</details>

### 7. `work-product-component--DataQuality` record generated with `data.QualityMetric.MetadataScore` for Multiple QualityDataRuleSets


To understand the use case where a single DataQuality record is generated for multiple rulesets, let's create 2 new rules in addition to above rules and add them in a new ruleset.


<details>
<summary markdown="span">Uniqueness QualityDataRule # 1 to check for "NameAliases.AliasName should be Unique" when <code>NameAliases.AliasNameTypeID</code> = <code>namespace:reference-data--AliasNameType:UniqueIdentifier:</code> JSON Schema Fragment Example</summary>

<OsduImportJSON>[Uniqueness QualityDataRule1, Full](reference-data/QualityDataRule1-Uniqueness-AliasNameUnique#only.data)</OsduImportJSON>

```json
{
  "data": {
    "Name": "Uniqueness rule for AliasName",
    "ExternalRuleID": "Example ExternalRuleID",
    "DataRuleStatement": "NameAliases.AliasName should be Unique when NameAliases.AliasNameTypeID is namespace:reference-data--AliasNameType:UniqueIdentifier:",
    "DataRuleRevision": "Example DataRuleRevision",
    "DataRuleStatus": "Example DataRuleStatus",
    "DataRuleCreatedOn": "2020-02-13T09:13:15.55Z",
    "DataRuleCreatedBy": "Example DataRuleCreatedBy",
    "DataRulePublishedOn": "2020-02-13T09:13:15.55Z",
    "DataRuleUpdatedOn": "2020-02-13T09:13:15.55Z",
    "DataRuleDimensionTypeID": "partition_id:reference-data--DataRuleDimensionType:Uniqueness:",
    "ExtensionProperties": {}
  }
}
```
</details>

<details>

<summary markdown="span">Completeness QualityDataRule # 3 to check for "CurrentOperatorID should not be null" JSON Schema Fragment Example</summary>

<OsduImportJSON>[Completeness QualityDataRule3, Full](reference-data/QualityDataRule3-Completeness-CurrentOperatorIDNotNull#only.data)</OsduImportJSON>

```json
{
  "data": {
    "Name": "Completeness rule for CurrentOperatorID",
    "ExternalRuleID": "Example ExternalRuleID",
    "DataRuleStatement": "CurrentOperatorID should not be null",
    "DataRuleRevision": "Example DataRuleRevision",
    "DataRuleStatus": "Example DataRuleStatus",
    "DataRuleCreatedOn": "2020-02-13T09:13:15.55Z",
    "DataRuleCreatedBy": "Example DataRuleCreatedBy",
    "DataRulePublishedOn": "2020-02-13T09:13:15.55Z",
    "DataRuleUpdatedOn": "2020-02-13T09:13:15.55Z",
    "DataRuleDimensionTypeID": "partition_id:reference-data--DataRuleDimensionType:Completeness:",
    "ExtensionProperties": {}
  }
}
```
</details>

<details>
<summary markdown="span">QualityDataRuleSet containing above 2 rules and checking for <code>data.DataRules[].DataRule.EvaluatedKind</code> = <code>osdu:wks:master-data-Wellbore:1.0.0</code> JSON Schema Fragment Example</summary>

<OsduImportJSON>[QualityDataRuleSet, Full](reference-data/QualityDataRuleSet2-2Rules.json#only.data)</OsduImportJSON>

```json
{
  "data": {
    "Name": "Ruleset for osdu:wks:master-data--Wellbore:1.0.0",
    "DataRules": [
       {
        "DataRuleID": "namespace:reference-data--QualityDataRule:CompletenessRule5",
        "DataRulePurposeClass": "namespace:reference-data--DataRulePurposeType:Information:"
      },
      {
        "DataRuleID": "namespace:reference-data--QualityDataRule:UniquenessRule1",
        "DataRulePurposeClass": "namespace:reference-data--DataRulePurposeType:Information:"
      }
    ],
    "EvaluatedKind": "osdu:wks:master-data-Wellbore:1.0.0",
    "ExtensionProperties": {}
  }
}
```
</details>


So now we have 2 rulesets for the same kind <code>osdu:wks:master-data-Wellbore:1.0.0</code>, one containing 4 rules and the other one containing 2 rules.

When both the rulesets are executed for the `master-data--Wellbore` evaluated OSDU data type record,
and a single  `work-product-component--DataQuality` record is generated, it contains the details about all the rules executed from 2 rulesets and the
overall quality score for the record as per those rules. In the example of `master-data--Wellbore` evaluated OSDU data
type record, let us say that three of the **Completeness** QualityDataRules and **Validity** QualityDataRule # 1 will
pass. **Validity** QualityDataRule # 2 will fail as VerticalMeasurement in the record is greater than 200m. Also if the well identifier is not unique, then the Uniquness QualityDataRule #1 will fail. Since 4 rules out of 6 are passing, therefore `data.QualityMetric.MetadataScore` will be 66.67%.

<details>

<summary markdown="span"><code>work-product-component--DataQuality</code> record generated with <code>data.QualityMetric.MetadataScore</code> = 66.67% after 2 rulesets execution JSON Schema Fragment Example</summary>

<OsduImportJSON>[`work-product-component-DataQuality` with `data.QualityMetric.MetadataScore`, Full](work-product-component/DataQuality2.json#only.data.QualityMetric.MetadataScore)</OsduImportJSON>

```json
{
  "data": {
    "BusinessRules": {
      "DataRuleSets": [
        {
          "DataRuleSetID": "namespace:reference-data--QualityDataRuleSet:ddb4a48e-4a6c-5b24-8163-b73157564deb",
          "DataRuleSetRunStatus": true
        },
        {
          "DataRuleSetID": "namespace:reference-data--QualityDataRuleSet:b731578e-5b24-4a6c-8163-ddb4a4564deb",
          "DataRuleSetRunStatus": true
        }
      ],
      "DataRules": [
        {
            "DataRuleID": "namespace:reference-data--QualityDataRule:CompletenessRule1",
            "DataRuleRunStatus": true
        },
        {
            "DataRuleID": "namespace:reference-data--QualityDataRule:CompletenessRule2",
            "DataRuleRunStatus": true
        },
        {
            "DataRuleID": "namespace:reference-data--QualityDataRule:ValidityRule1",
            "DataRuleRunStatus": true
        },
        {
            "DataRuleID": "namespace:reference-data--QualityDataRule:ValidityRule2",
            "DataRuleRunStatus": false
        },
        {
            "DataRuleID": "namespace:reference-data--QualityDataRule:CompletenessRule3",
            "DataRuleRunStatus": true
        },
        {
            "DataRuleID": "namespace:reference-data--QualityDataRule:UniquenessRule1",
            "DataRuleRunStatus": false
        }
      ]
    },
    "QualityMetric": {
      "MetadataScore": 66.67
    }
  }
}
```

</details>
