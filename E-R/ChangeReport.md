[[_TOC_]]

**Note:** Details as reported for each snapshot. The headlines and links to the auto-generated change reports are
auto-appended when the community schema mirror site changes (new snapshot). The community mirror site is located at
https://community.opengroup.org/osdu/data/data-definitions/-/tree/master. Additional comments can be added after the
link to the auto-generated change report.

# Snapshot 2021-04-01

Detailed report of changes _after_ [2021-04-01](./_ChangeReports/ChangeReport-2021-04-01.md).

1. Addressing schema change requests implied by
   [ADR #16 Array of Objects support by Indexer](https://community.opengroup.org/osdu/platform/system/indexer-service/-/issues/16)
1. Removed reference value records with duplicate ids.
    1. Update LogCurveType such that all PWLS values become available. The unique id was constructed by combining
       CompanyName:CurveMnemonic leaving 392 records out because they were dropped. Now duplicate records with the same
       CompanyName:CurveMnemonic are suffixed by a counter, e.g. CompanyName:CurveMnemonic:3 for the third occurrence of
       this CompanyName:CurveMnemonic in the incoming raw "PWLS v3.0 Logs.xlsx" Curves sheet

# Snapshot 2021-04-29

Detailed report of changes _after_ [2021-04-29](./_ChangeReports/ChangeReport-2021-04-29.md).

1. **WellLog** <br>
   Added [`osdu:wks:work-product-component--WellLog:1.1.0`](../E-R/work-product-component/WellLog.1.1.0.md), which
   enables WellLogs to support sampling other than measured depth.
    1. Added [`osdu:wks:reference-data--WellLogSamplingDomainType:1.0.0`](../E-R/reference-data/WellLogSamplingDomainType.1.0.0.md),
       classifying the WellLog sampling type.
2. Correcting the
   [`osdu:wks:work-product-component--TubularUmbilical:1.0.0`](../E-R/work-product-component/TubularUmbilical.1.0.0.md)
   review status to Accepted.
3. **PWLS 3** <br>
   Added [`osdu:wks:reference-data--PropertyType:1.0.0`](../E-R/reference-data/PropertyType.1.0.0.md)
   representing the OPEN Energistics PWLS 3 property types. These reference data records are identified by UUIDs. To
   increase usability via search, [`osdu:wks:AbstractPropertyType:1.0.0`](../E-R/abstract/AbstractPropertyType.1.0.0.md)
   was added, which combines the `id` with the derived `Name` of the referenced record.
4. **Activity Model** <br>
   Major data model contribution informed by Energistics and extended to support workflows. The capabilities are best
   understood via the [WorkedExamples](../Examples/WorkedExamples/Activity/README.md). The main schemas are:
    1. [`osdu:wks:work-product-component--Activity:1.0.0`](../E-R/work-product-component/Activity.1.0.0.md) for normal
       software processing activities,
    1. [`osdu:wks:master-data--ActivityTemplate:1.0.0`](../E-R/master-data/ActivityTemplate.1.0.0.md) for workflows, and
    1. [`osdu:wks:master-data--ActivityTemplateArc:1.0.0`](../E-R/master-data/ActivityTemplateArc.1.0.0.md) to control
       the sequence of activity templates.
5. **WellboreTrajectory** <br>
   Added [`osdu:wks:work-product-component--WellboreTrajectory:1.1.0`](../E-R/work-product-component/WellboreTrajectory.1.1.0.md)
   to support better discoverability about what a trajectory can contribute. This is achieved by an additional array
   of `AvailableTrajectoryStationProperties`.
   <br>**User Story "Trajectory Ingestion and Enrichment"** with detailed instructions on how to use the system services
   to create spatially correct trajectories from raw data:
   [Worked Example for WellboreTrajectory:1.1.0](../Examples/WorkedExamples/WellboreTrajectory/README.md). <br>
   The string property `SurveyToolTypeID` is changed to become a relationship to the reference values SurveyToolType
   populated by the _ISCWSA Set of Generic Tool Codes_. Here the supporting schemas in detail:
    1. Schema
       fragment  [`osdu:wks:AbstractReferencePropertyType:1.0.0`](../E-R/abstract/AbstractReferencePropertyType.1.0.0.md)
       supporting 'columnar' property descriptors, like:
    1. [`osdu:wks:reference-data--TrajectoryStationPropertyType:1.0.0`](../E-R/reference-data/TrajectoryStationPropertyType.1.0.0.md)
       , which is referred to by WellboreTrajectory's `data.AvailableTrajectoryStationProperties`
    1. [`osdu:wks:reference-data--SurveyToolType:1.0.0`](../E-R/reference-data/SurveyToolType.1.0.0.md)
       holding the schema for SurveyToolType reference values.
6. **master-data `XxxID` and reference-data `ID`** <br>
   Updated title and description of the ID properties in master-data and reference-data group-types. These are intended
   to refer to _external IDs_ in e.g., in external master data management systems.
7. ~~**Collection**~~ see PersistedCollection below<br>
    1. ~~Added support for a generic collection entity, which can refer to any master-data, reference-data, work-product
       and/or work-product-component group-type member. Collection is not to be confused with the transient
       [DataCollection](../E-R/data-collection/DataCollection.1.0.0.md). The new entity is documented here:
       [`osdu:wks:master-data--Collection:1.0.0`](work-product-component/PersistedCollection.1.0.0.md).~~
    1. ~~The collection purpose or intent is classified by a new reference value type
       [`osdu:wks:reference-data--CollectionPurpose:1.0.0`](../E-R/reference-data/CollectionPurpose.1.0.0.md).~~
8. **UnitOfMeasureConfiguration** <br>
   A new LOCAL reference value type holding UnitOfMeasure and numeric presentation details - mainly for applications. It
   allows defaulting, customizations and personalization (this is driven by application logic of course) and a common
   persistence mechanism. See
   [`osdu:wks:reference-data--UnitOfMeasureConfiguration:1.0.0`](../E-R/reference-data/UnitOfMeasureConfiguration.1.0.0.md).

# Milestone M9 Tag v0.12.0

Detailed report of changes _after_ [2021-07-29](./_ChangeReports/ChangeReport-2021-07-29.md).

1. **Anonymous object fragments**
    1. The up to now anonymous object in the data `allOf` array is programmatically named `IndividualProperties` to
       assist the schema version validation. Objects will be identified via their `title` to perform matching and
       comparison for schema validation.
    1. Also added a `title` for Well and Wellbore's VerticalMeasurementID element.<br>
    1. Also improved: the large table describing the `data` properties in the E-R markdown are split into sections
       by `allOf` array members.
2. **WellboreMarkerSet** <br>
   Similar modernization as for WellLog;1.1.0 and WellboreTrajectory:1.1.0. The content for the 'bulk' data
   (e.g., in the CSV file) ws worked out earlier by Chris Hough and Daniel Perna,
   [see here](https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/-/wikis/Principles-for-Creating-OSDU-CSV-Templates#approved-templates):
    1. Added [`osdu:wks:reference-data--MarkerPropertyType:1.0.0`](../E-R/reference-data/MarkerPropertyType.1.0.0.md)
       to hold the well-known marker property types - or in context of CSV files column definitions. This type is based
       on [`osdu:wks:AbstractReferencePropertyType:1.0.0`](../E-R/abstract/AbstractReferencePropertyType.1.0.0.md).
    2. Created [`osdu:wks:work-product-component--WellboreMarkerSet:1.1.0`](../E-R/work-product-component/WellboreMarkerSet.1.1.0.md)
       to add
         1. `data.AvailableMarkerProperties[]` The array of MarkerProperty definitions describing the available
            properties for this instance of WellboreMarkerSet
         2. `data.Markers[].MarkerSubSeaVerticalDepth` The Marker's TVD
   converted to a Sub-Sea Vertical depth, i.e., below Mean Sea Level. Note that TVD values above MSL are negative. This
   is the same as true vertical depth referenced to the vertical CRS “MSL depth”.
3. **PersistedCollection** <br>
   Moved `master-data--Collection` (created earlier above) to the work-product-component group-type as
   `osdu:wks:work-product-component--PersistedCollection:1.0.0`.
    1. Added support for a generic collection entity, which can refer to any master-data, reference-data, work-product
       and/or work-product-component group-type member. PersistedCollection is not to be confused with the transient
       [DataCollection](../E-R/data-collection/DataCollection.1.0.0.md). The new entity is documented here:
       [`osdu:wks:work-product-component--PersistedCollection:1.0.0`](work-product-component/PersistedCollection.1.0.0.md).
    2. The collection purpose or intent is classified by a new reference value type
       [`osdu:wks:reference-data--CollectionPurpose:1.0.0`](../E-R/reference-data/CollectionPurpose.1.0.0.md).
4. **Generic Geometry Datasets** <br>
   In preparation of Generic Geometry Representations, we need content descriptions, which are specific enough to let
   consumers understand whether they can parse the data content or not.
    1. [`osdu:wks:dataset--File.GeoJSON:1.0.0`](./dataset/File.GeoJSON.1.0.0.md) for WGS 84 vector geometries.
    2. [`osdu:wks:dataset--FileCollection.Esri.Shape:1.0.0`](./dataset/FileCollection.Esri.Shape.1.0.0.md) for
       shapefiles. Shapefiles can refer to any coordinate reference system (CRS) but not necessarily to a complete
       spatial reference allowing the geometry to be placed on the world map. The full CRS specification is provided in
       the dataset via the schema fragment
       [`osdu:wks:AbstractSpatialReference:1.0.0`](./abstract/AbstractSpatialReference.1.0.0.md)
    3. Reference values for EncodingFormatType and SchemaFormatType are delivered in parallel.
    4. For further details and examples, please refer to
       the [WorkedExamples](../Examples/WorkedExamples/GenericGeometries/README.md)
5. **Governance Change** for `EncodingFormatType`, `SchemaFormatType` `AliasNameTypeClass` <br>
   New reference values have been added to support generic geometries and images.
    1. [`osdu:wks:reference-data--EncodingFormatType:1.0.0`](./reference-data/EncodingFormatType.1.0.0.md) changed from
       LOCAL to OPEN.
    2. [`osdu:wks:reference-data--SchemaFormatType:1.0.0`](./reference-data/SchemaFormatType.1.0.0.md) changed from
       LOCAL to OPEN.
    3. [`osdu:wks:reference-data--AliasNameTypeClass:1.0.0`](./reference-data/AliasNameTypeClass.1.0.0.md) changed from
       LOCAL to OPEN to match the governance model for the related types being merged into `ANT_ANTC_OT_SO.json`
       manifest (reference values).
6. **AbstractFacility** and **FacilityType**
    1. Add a description to `AbstractFacility` clarifying the term facility in OSDU.
    2. Update the description for `FacilityType` accordingly.
7. **WellLog:1.1.0 Corrections**<br>
   Based on issue
   [#255](https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/-/issues/255)
   "Well Log Curve depths and units in WellLog:1.1.0", some deprecated properties (`data.Curves[].TopDepth`,
   `data.Curves[].BaseDepth`, `data.Curves[].DepthUnit`) have been revived. The names stay unchanged to avoid
   disruptions for consumers. The description have been updated to note that the values may refer to other references
   than only depth.
8. **ActivityTemplate**, **ActivityTemplateArc**
    1. Added `data.Name` and `data.Description` to
       [`osdu:wks:master-data--ActivityTemplate:1.0.0`](./master-data/ActivityTemplate.1.0.0.md), which was an oversight
       during the definition phase. It is expected that this type is not in widespread use; therefore the minor version
       is not incremented.
    2. Added `data.Description` to
       [`osdu:wks:master-data--ActivityTemplateArc:1.0.0`](./master-data/ActivityTemplateArc.1.0.0.md). It is expected
       that this type is not in widespread use; therefore the minor version is not incremented.

# Milestone M10 Tag v0.13.0

Detailed report of changes _after_ [2021-11-09](./_ChangeReports/ChangeReport-2021-11-09.md).

1. **VirtualProperties**<br>
   Based on the
   community [search-service ADR #69](https://community.opengroup.org/osdu/platform/system/search-service/-/issues/69)
   the schemas for storable records were extended to carry a JSON extension tag defining virtual properties to resolve
   the following two challenges:
    1. Ambiguous Location information<br>
       A number of schemas offer more than one property with map coordinates.
       The `data.VirtualProperties.DefaultLocation`
       list disambiguates the locations by providing a priority. This way a deterministic map location be achieved.
    2. Default Name<br>
       There is no standard name property for all schemas. While `Name` is present in most of the OSDU schemas there are
       notable exceptions, e.g. Well and Wellbore with `FacilityName` instead. The `data.VirtualProperties.DefaultName`
       definition refers to where the default name property is to be derived from.
2. **VirtualProperties Support**<br>
    1. The script to create new proposal workbooks or proposal workbooks from existing schemas has been modified to
       populate a new fixed sheet 'VirtualPropertiesSpecification'.
    2. The script to parse schema proposals to JSON schema definitions has been updated to create the data block under
       the `x-osdu-virtual-properties` tag.
    3. An overview report about the VirtualProperties has been provided in
       [VirtualPropertiesReport.md](VirtualPropertiesReport.md).
3. **Indexing Hint Changes**<br>
   The following schema fragments were changed such that queries into arrays of objects frequently used return more
   scoped responses. This causes a massive re-indexing of existing records since virtually all storable osdu kinds
   include the following fragments - see more details in the following Migration Guides:
    1. [`osdu:wks:AbstractFacility:1.0.0`](../Guides/MigrationGuides/M10/AbstractFacility.1.0.0.md)
    2. [`osdu:wks:AbstractMaster:1.0.0`](../Guides/MigrationGuides/M10/AbstractMaster.1.0.0.md)
    3. [`osdu:wks:AbstractProject:1.0.0`](../Guides/MigrationGuides/M10/AbstractProject.1.0.0.md)
    4. [`osdu:wks:AbstractReferenceType:1.0.0`](../Guides/MigrationGuides/M10/AbstractReferenceType.1.0.0.md) - also
       adding a new property `CommitDate`, which does not require any migration effort. The population is taken care of
       by the reference-values repository.
    5. [`osdu:wks:AbstractWorkProductComponent:1.0.0`](../Guides/MigrationGuides/M10/AbstractWorkProductComponent.1.0.0.md)
4. **LogCurveType** and **LogCurveFamily** augmented with explicit relationships; the associated OSDU reference value
   manifests for LogCurveType and LogCurveFamily are updated with the new relationships.<br>
    1. `LogCurveType:1.1.0` records now relate to other reference-data types, such as:
        1. &rarr; [`PropertyType`](reference-data/PropertyType.1.0.0.md), via
           [AbstractPropertyType](abstract/AbstractPropertyType.1.0.0.md) `data.PropertyType.PropertyTypeID`
           and `data.PropertyType.Name`
        2. &rarr; [`UnitQuantity`](reference-data/UnitQuantity.1.0.0.md), via `data.UnitQuantityID`
        3. &rarr; [`StandardsOrganisation`](reference-data/StandardsOrganisation.1.0.0.md)
           via `data.AcquisitionCompanyID`
    2. `LogCurveFamily:1.1.0`
        1. &rarr; [`PropertyType`](reference-data/PropertyType.1.0.0.md), via
           [AbstractPropertyType](abstract/AbstractPropertyType.1.0.0.md) `data.PropertyType.PropertyTypeID`
           and `data.PropertyType.Name`
        2. &rarr; [`UnitQuantity`](reference-data/UnitQuantity.1.0.0.md), via `data.UnitQuantityID`
5. **New Schemas for Well Planning DDMS and Drilling Execution**
    1. `abstract`
        1. [`osdu:wks:AbstractContact:1.0.0`](./abstract/AbstractContact.1.0.0.md)
    2. `master-data`
        1. [`osdu:wks:master-data--ActivityPlan:1.0.0`](./master-data/ActivityPlan.1.0.0.md)
        2. [`osdu:wks:master-data--BHARun:1.0.0`](./master-data/BHARun.1.0.0.md)
        3. [`osdu:wks:master-data--CasingDesign:1.0.0`](./master-data/CasingDesign.1.0.0.md)
        4. [`osdu:wks:master-data--EvaluationPlan:1.0.0`](./master-data/EvaluationPlan.1.0.0.md)
        5. [`osdu:wks:master-data--FluidsProgram:1.0.0`](./master-data/FluidsProgram.1.0.0.md)
        6. [`osdu:wks:master-data--FluidsReport:1.0.0`](./master-data/FluidsReport.1.0.0.md) (Execution)
        7. [`osdu:wks:master-data--GeometricTargetSet:1.0.0`](./master-data/GeometricTargetSet.1.0.0.md)
        8. [`osdu:wks:master-data--HoleSection:1.0.0`](./master-data/HoleSection.1.0.0.md)
        9. [`osdu:wks:master-data--OperationsReport:1.0.0`](./master-data/OperationsReport.1.0.0.md) (Execution)
        10. [`osdu:wks:master-data--PlannedCementJob:1.0.0`](./master-data/PlannedCementJob.1.0.0.md)
        11. [`osdu:wks:master-data--Rig:1.0.0`](./master-data/Rig.1.0.0.md)
        12. [`osdu:wks:master-data--RigUtilization:1.0.0`](./master-data/RigUtilization.1.0.0.md)
        13. [`osdu:wks:master-data--Risk:1.0.0`](./master-data/Risk.1.0.0.md)
        14. [`osdu:wks:master-data--SurveyProgram:1.0.0`](./master-data/SurveyProgram.1.0.0.md)
        15. [`osdu:wks:master-data--WellActivityProgram:1.0.0`](./master-data/WellActivityProgram.1.0.0.md)
        16. [`osdu:wks:master-data--WellBarrierElementTest:1.0.0`](./master-data/WellBarrierElementTest.1.0.0.md)
        17. [`osdu:wks:master-data--WellPlanningWell:1.0.0`](./master-data/WellPlanningWell.1.0.0.md)
        18. [`osdu:wks:master-data--WellPlanningWellbore:1.0.0`](./master-data/WellPlanningWellbore.1.0.0.md)
        19. [`osdu:wks:master-data--WellboreArchitecture:1.0.0`](./master-data/WellboreArchitecture.1.0.0.md)
    3. `reference-data`
        1. [`osdu:wks:reference-data--ActivityCode:1.0.0`](./reference-data/ActivityCode.1.0.0.md)
        2. [`osdu:wks:reference-data--ActivityLevel:1.0.0`](./reference-data/ActivityLevel.1.0.0.md)
        3. [`osdu:wks:reference-data--ActivityOutcome:1.0.0`](./reference-data/ActivityOutcome.1.0.0.md) (Execution)
        4. [`osdu:wks:reference-data--ActivityOutcomeDetail:1.0.0`](./reference-data/ActivityOutcomeDetail.1.0.0.md) (
           Execution)
        5. [`osdu:wks:reference-data--AdditiveType:1.0.0`](./reference-data/AdditiveType.1.0.0.md)
        6. [`osdu:wks:reference-data--BhaStatus:1.0.0`](./reference-data/BhaStatus.1.0.0.md)
        7. [`osdu:wks:reference-data--BitDullCode:1.0.0`](./reference-data/BitDullCode.1.0.0.md) (Execution)
        8. [`osdu:wks:reference-data--BitReasonPulled:1.0.0`](./reference-data/BitReasonPulled.1.0.0.md) (Execution)
        9. [`osdu:wks:reference-data--BitType:1.0.0`](./reference-data/BitType.1.0.0.md) (Execution)
        10. [`osdu:wks:reference-data--CementJobType:1.0.0`](./reference-data/CementJobType.1.0.0.md)
        11. [`osdu:wks:reference-data--ChronoStratigraphy:1.0.0`](./reference-data/ChronoStratigraphy.1.0.0.md)
        12. [`osdu:wks:reference-data--ContactRoleType:1.0.0`](./reference-data/ContactRoleType.1.0.0.md)
        13. [`osdu:wks:reference-data--DrillingActivityClassType:1.0.0`](./reference-data/DrillingActivityClassType.1.0.0.md) (
            Execution)
        14. [`osdu:wks:reference-data--FluidPropertyFacetName:1.0.0`](./reference-data/FluidPropertyFacetName.1.0.0.md)
        15. [`osdu:wks:reference-data--FluidPropertyName:1.0.0`](./reference-data/FluidPropertyName.1.0.0.md)
        16. [`osdu:wks:reference-data--FluidRheologicalModelType:1.0.0`](./reference-data/FluidRheologicalModelType.1.0.0.md)
        17. [`osdu:wks:reference-data--FluidRole:1.0.0`](./reference-data/FluidRole.1.0.0.md)
        18. [`osdu:wks:reference-data--FluidType:1.0.0`](./reference-data/FluidType.1.0.0.md)
        19. [`osdu:wks:reference-data--FormationPressureTestType:1.0.0`](./reference-data/FormationPressureTestType.1.0.0.md)
        20. [`osdu:wks:reference-data--GasReadingType:1.0.0`](./reference-data/GasReadingType.1.0.0.md) (Execution)
        21. [`osdu:wks:reference-data--LithoStratigraphy:1.0.0`](./reference-data/LithoStratigraphy.1.0.0.md)
        22. [`osdu:wks:reference-data--LithologyType:1.0.0`](./reference-data/LithologyType.1.0.0.md)
        23. [`osdu:wks:reference-data--MudClass:1.0.0`](./reference-data/MudClass.1.0.0.md) (Execution)
        24. [`osdu:wks:reference-data--PersonnelOrganisationRole:1.0.0`](./reference-data/PersonnelOrganisationRole.1.0.0.md) (
            Execution)
        25. [`osdu:wks:reference-data--PersonnelServiceType:1.0.0`](./reference-data/PersonnelServiceType.1.0.0.md) (
            Execution)
        26. [`osdu:wks:reference-data--PlugType:1.0.0`](./reference-data/PlugType.1.0.0.md)
        27. [`osdu:wks:reference-data--PumpOpType:1.0.0`](./reference-data/PumpOpType.1.0.0.md) (Execution)
        28. [`osdu:wks:reference-data--ReasonTripType:1.0.0`](./reference-data/ReasonTripType.1.0.0.md)
        29. [`osdu:wks:reference-data--RigType:1.0.0`](./reference-data/RigType.1.0.0.md)
        30. [`osdu:wks:reference-data--RiskCategory:1.0.0`](./reference-data/RiskCategory.1.0.0.md)
        31. [`osdu:wks:reference-data--RiskConsequenceCategory:1.0.0`](./reference-data/RiskConsequenceCategory.1.0.0.md)
        32. [`osdu:wks:reference-data--RiskConsequenceSubCategory:1.0.0`](./reference-data/RiskConsequenceSubCategory.1.0.0.md)
        33. [`osdu:wks:reference-data--RiskDiscipline:1.0.0`](./reference-data/RiskDiscipline.1.0.0.md)
        34. [`osdu:wks:reference-data--RiskHierarchyLevel:1.0.0`](./reference-data/RiskHierarchyLevel.1.0.0.md)
        35. [`osdu:wks:reference-data--RiskResponseStatus:1.0.0`](./reference-data/RiskResponseStatus.1.0.0.md)
        36. [`osdu:wks:reference-data--RiskSubCategory:1.0.0`](./reference-data/RiskSubCategory.1.0.0.md)
        37. [`osdu:wks:reference-data--RiskType:1.0.0`](./reference-data/RiskType.1.0.0.md)
        38. [`osdu:wks:reference-data--StratigraphicColumnRankUnitType:1.0.0`](./reference-data/StratigraphicColumnRankUnitType.1.0.0.md)
        39. [`osdu:wks:reference-data--StratigraphicRoleType:1.0.0`](./reference-data/StratigraphicRoleType.1.0.0.md)
        40. [`osdu:wks:reference-data--TargetShape:1.0.0`](./reference-data/TargetShape.1.0.0.md)
        41. [`osdu:wks:reference-data--TargetType:1.0.0`](./reference-data/TargetType.1.0.0.md)
        42. [`osdu:wks:reference-data--TestSubType:1.0.0`](./reference-data/TestSubType.1.0.0.md)
        43. [`osdu:wks:reference-data--TestType:1.0.0`](./reference-data/TestType.1.0.0.md)
        44. [`osdu:wks:reference-data--WeatherType:1.0.0`](./reference-data/WeatherType.1.0.0.md) (Execution)
        45. [`osdu:wks:reference-data--WellActivityPhaseType:1.0.0`](./reference-data/WellActivityPhaseType.1.0.0.md)
        46. [`osdu:wks:reference-data--WellActivityProgramType:1.0.0`](./reference-data/WellActivityProgramType.1.0.0.md)
        47. [`osdu:wks:reference-data--WellSiteProductType:1.0.0`](./reference-data/WellSiteProductType.1.0.0.md) (
            Execution)
    4. `work-product-component`
        1. [`osdu:wks:work-product-component--PlannedLithology:1.0.0`](./work-product-component/PlannedLithology.1.0.0.md)
6. **Technical Assurance**
    * The Schema Usage Guide promised the existence of such a property, which was however never included in the schemas.
      The community found it important enough to add such a governance property to all storable records via
      `AbstractCommonResources`. To avoid disruption it has been decided not to increment the minor version of this
      schema fragment, the usual procedure if schemas are augmented with new properties. There is no record migration
      required since absent values are meant to represent "Unevaluated" technical assurance.<br>
      Changes:
        1. [`osdu:wks:AbstractCommonResources:1.0.0`](./abstract/AbstractCommonResources.1.0.0.md) got `
           referring to
        2. [`osdu:wks:reference-data--TechnicalAssuranceType:1.0.0`](./reference-data/TechnicalAssuranceType.1.0.0.md)
           as a new reference type.
7. **New Schemas related to GeoReferencedImage**<br>
   This milestone adds support for image datasets, generic image and geo-referenced image work-product-components. To
   provide vertical references embedded and shared reference levels are included. The following types are added:
    1. **abstract**
        1. [`osdu:wks:AbstractReferenceLevel:1.0.0`](./abstract/AbstractReferenceLevel.1.0.0.md)
    2. **dataset** group-type:
        1. [`osdu:wks:dataset--File.Image.JPEG:1.0.0`](./dataset/File.Image.JPEG.1.0.0.md)
        2. [`osdu:wks:dataset--File.Image.PNG:1.0.0`](./dataset/File.Image.PNG.1.0.0.md)
        3. [`osdu:wks:dataset--File.Image.TIFF:1.0.0`](./dataset/File.Image.TIFF.1.0.0.md)
        4. [`osdu:wks:dataset--File.Image.WorldFile:1.0.0`](./dataset/File.Image.WorldFile.1.0.0.md)
        5. [`osdu:wks:dataset--File.OGC.GeoTIFF:1.0.0`](./dataset/File.OGC.GeoTIFF.1.0.0.md)
    3. **master-data**
        1. [`osdu:wks:master-data--ReferenceLevel:1.0.0`](./master-data/ReferenceLevel.1.0.0.md)
    4. **reference-data**
        1. [`osdu:wks:reference-data--GeoReferencedImageType:1.0.0`](./reference-data/GeoReferencedImageType.1.0.0.md)
    5. **work-product-component**
        1. [`osdu:wks:work-product-component--GenericImage:1.0.0`](./work-product-component/GenericImage.1.0.0.md)
        2. [`osdu:wks:work-product-component--GeoReferencedImage:1.0.0`](./work-product-component/GeoReferencedImage.1.0.0.md)
8. **Seismic Model Enhancements**
    1. **AbstractProjectActivity** <br>
       The following types include &rarr; `AbstractProjectActivity` enabling these seismic master-data to behave like
       activities:
        1. [`osdu:wks:master-data--Seismic2DInterpretationSet:1.1.0`](./master-data/Seismic2DInterpretationSet.1.1.0.md)
        2. [`osdu:wks:master-data--Seismic3DInterpretationSet:1.1.0`](./master-data/Seismic3DInterpretationSet.1.1.0.md)
        3. [`osdu:wks:master-data--SeismicAcquisitionSurvey:1.1.0`](./master-data/SeismicAcquisitionSurvey.1.1.0.md)
        4. [`osdu:wks:master-data--SeismicProcessingProject:1.1.0`](./master-data/SeismicProcessingProject.1.1.0.md)
    2. **Pre-Stack Support** <br>
       Support pre-stack seismic data in acquisition surveys and trace data with reference values:
        1. [`osdu:wks:master-data--Seismic3DInterpretationSet:1.1.0`](./master-data/Seismic3DInterpretationSet.1.1.0.md)
           also contains additional properties to support pre-stack. In order to clarify the model, a number of
           properties were deprecated in favour of more detailed arrays of objects. This requires some **_attention_**
           for upgrades of `SeismicAcquisitionSurvey:1.0.0` records, which are described in a separate migration guide
           for [`SeismicAcquisitionSurvey:1.0.0`](../Guides/MigrationGuides/M10/SeismicAcquisitionSurvey.1.0.0.md).
        2. [`osdu:wks:work-product-component--SeismicTraceData:1.1.0`](./work-product-component/SeismicTraceData.1.1.0.md)
           now offers a number of new pre-stack related properties. Assuming no pre-stack data exist in the platform
           instances, no migration should be required, see
           [`SeismicTraceData:1.0.0` migration](../Guides/MigrationGuides/M10/SeismicTraceData.1.0.0.md).
        3. Pre-Stack related Reference Value Types/Catalogs<br>
           Four new reference value types have been introduced, together with
            1. [`osdu:wks:reference-data--SeismicAcquisitionType:1.0.0`](./reference-data/SeismicAcquisitionType.1.0.0.md)
            2. [`osdu:wks:reference-data--SeismicGatherType:1.0.0`](./reference-data/SeismicGatherType.1.0.0.md)
            3. [`osdu:wks:reference-data--SeismicReceiverType:1.0.0`](./reference-data/SeismicReceiverType.1.0.0.md)
            4. [`osdu:wks:reference-data--SeismicTraceSortOrder:1.0.0`](./reference-data/SeismicTraceSortOrder.1.0.0.md)
9. **'Live' Schema Usage Guide**
    * The PDF version of
      the [Schema Usage Guide](https://gitlab.opengroup.org/osdu/subcommittees/data-def/docs/-/blob/master/OSDU_Schema_Usage_Guide_V1.0.pdf)
      has been updated to describe the current schema status. Coverage is not complete but more complete than the
      original PDF version, which was written long before the March 24th 2021 R3 release materialised. The link to
      the [Table of Contents of the Schema Usage Guide can be found here](../Guides/README.md).
10. **New Schemas for Earth Modeling/Reservoir**
    1. `abstract`
        1. [`osdu:wks:AbstractColumnLayerGridPatch:1.0.0`](./abstract/AbstractColumnLayerGridPatch.1.0.0.md)
        2. [`osdu:wks:AbstractFacet:1.0.0`](./abstract/AbstractFacet.1.0.0.md)
        3. [`osdu:wks:AbstractGeologicUnitInterpretation:1.0.0`](./abstract/AbstractGeologicUnitInterpretation.1.0.0.md)
        4. [`osdu:wks:AbstractGridRepresentation:1.0.0`](./abstract/AbstractGridRepresentation.1.0.0.md)
        5. [`osdu:wks:AbstractIjkGridPatch:1.0.0`](./abstract/AbstractIjkGridPatch.1.0.0.md)
        6. [`osdu:wks:AbstractInterpretation:1.0.0`](./abstract/AbstractInterpretation.1.0.0.md)
        7. [`osdu:wks:AbstractReferencePropertyType:1.1.0`](./abstract/AbstractReferencePropertyType.1.1.0.md)
        8. [`osdu:wks:AbstractRepresentation:1.0.0`](./abstract/AbstractRepresentation.1.0.0.md)
        9. [`osdu:wks:AbstractUnstructuredColumnLayerGridPatch:1.0.0`](./abstract/AbstractUnstructuredColumnLayerGridPatch.1.0.0.md)
        10. [`osdu:wks:AbstractUnstructuredGridPatch:1.0.0`](./abstract/AbstractUnstructuredGridPatch.1.0.0.md)
    2. `master-data`
        1. [`osdu:wks:master-data--BoundaryFeature:1.0.0`](./master-data/BoundaryFeature.1.0.0.md)
        2. [`osdu:wks:master-data--ModelFeature:1.0.0`](./master-data/ModelFeature.1.0.0.md)
        3. [`osdu:wks:master-data--RockVolumeFeature:1.0.0`](./master-data/RockVolumeFeature.1.0.0.md)
    3. `reference-data`
        1. [`osdu:wks:reference-data--BoundaryRelationType:1.0.0`](./reference-data/BoundaryRelationType.1.0.0.md)
        2. [`osdu:wks:reference-data--CellShapeType:1.0.0`](./reference-data/CellShapeType.1.0.0.md)
        3. [`osdu:wks:reference-data--ColumnBasedTableType:1.0.0`](./reference-data/ColumnBasedTableType.1.0.0.md)
        4. [`osdu:wks:reference-data--ColumnShapeType:1.0.0`](./reference-data/ColumnShapeType.1.0.0.md)
        5. [`osdu:wks:reference-data--DepositionGeometryType:1.0.0`](./reference-data/DepositionGeometryType.1.0.0.md)
        6. [`osdu:wks:reference-data--DomainType:1.0.0`](./reference-data/DomainType.1.0.0.md)
        7. [`osdu:wks:reference-data--FacetRole:1.0.0`](./reference-data/FacetRole.1.0.0.md)
        8. [`osdu:wks:reference-data--FacetType:1.0.0`](./reference-data/FacetType.1.0.0.md)
        9. [`osdu:wks:reference-data--FaultThrowType:1.0.0`](./reference-data/FaultThrowType.1.0.0.md)
        10. [`osdu:wks:reference-data--FluidPhaseType:1.0.0`](./reference-data/FluidPhaseType.1.0.0.md)
        11. [`osdu:wks:reference-data--GeologicUnitShapeType:1.0.0`](./reference-data/GeologicUnitShapeType.1.0.0.md)
        12. [`osdu:wks:reference-data--IndexableElement:1.0.0`](./reference-data/IndexableElement.1.0.0.md)
        13. [`osdu:wks:reference-data--KDirectionType:1.0.0`](./reference-data/KDirectionType.1.0.0.md)
        14. [`osdu:wks:reference-data--OrderingCriteriaType:1.0.0`](./reference-data/OrderingCriteriaType.1.0.0.md)
        15. [`osdu:wks:reference-data--PillarShapeType:1.0.0`](./reference-data/PillarShapeType.1.0.0.md)
        16. [`osdu:wks:reference-data--RepresentationRole:1.0.0`](./reference-data/RepresentationRole.1.0.0.md)
        17. [`osdu:wks:reference-data--RepresentationType:1.0.0`](./reference-data/RepresentationType.1.0.0.md)
        18. [`osdu:wks:reference-data--SequenceStratigraphicSchemaType:1.0.0`](./reference-data/SequenceStratigraphicSchemaType.1.0.0.md)
        19. [`osdu:wks:reference-data--SequenceStratigraphySurfaceType:1.0.0`](./reference-data/SequenceStratigraphySurfaceType.1.0.0.md)
        20. [`osdu:wks:reference-data--StratigraphicColumnValidityAreaType:1.0.0`](./reference-data/StratigraphicColumnValidityAreaType.1.0.0.md)
        21. [`osdu:wks:reference-data--ValueChainStatusType:1.0.0`](./reference-data/ValueChainStatusType.1.0.0.md)
    4. `work-product-component`
        1. [`osdu:wks:work-product-component--ColumnBasedTable:1.0.0`](./work-product-component/ColumnBasedTable.1.0.0.md)
        2. [`osdu:wks:work-product-component--EarthModelInterpretation:1.0.0`](./work-product-component/EarthModelInterpretation.1.0.0.md)
        3. [`osdu:wks:work-product-component--FaultInterpretation:1.0.0`](./work-product-component/FaultInterpretation.1.0.0.md)
        4. [`osdu:wks:work-product-component--GenericProperty:1.0.0`](./work-product-component/GenericProperty.1.0.0.md)
        5. [`osdu:wks:work-product-component--GenericRepresentation:1.0.0`](./work-product-component/GenericRepresentation.1.0.0.md)
        6. [`osdu:wks:work-product-component--GeobodyBoundaryInterpretation:1.0.0`](./work-product-component/GeobodyBoundaryInterpretation.1.0.0.md)
        7. [`osdu:wks:work-product-component--GeobodyInterpretation:1.0.0`](./work-product-component/GeobodyInterpretation.1.0.0.md)
        8. [`osdu:wks:work-product-component--GeologicUnitOccurrenceInterpretation:1.0.0`](./work-product-component/GeologicUnitOccurrenceInterpretation.1.0.0.md)
        9. [`osdu:wks:work-product-component--GpGridRepresentation:1.0.0`](./work-product-component/GpGridRepresentation.1.0.0.md)
        10. [`osdu:wks:work-product-component--GridConnectionSetRepresentation:1.0.0`](./work-product-component/GridConnectionSetRepresentation.1.0.0.md)
        11. [`osdu:wks:work-product-component--HorizonInterpretation:1.0.0`](./work-product-component/HorizonInterpretation.1.0.0.md)
        12. [`osdu:wks:work-product-component--IjkGridRepresentation:1.0.0`](./work-product-component/IjkGridRepresentation.1.0.0.md)
        13. [`osdu:wks:work-product-component--LocalBoundaryFeature:1.0.0`](./work-product-component/LocalBoundaryFeature.1.0.0.md)
        14. [`osdu:wks:work-product-component--LocalModelCompoundCrs:1.0.0`](./work-product-component/LocalModelCompoundCrs.1.0.0.md)
        15. [`osdu:wks:work-product-component--LocalModelFeature:1.0.0`](./work-product-component/LocalModelFeature.1.0.0.md)
        16. [`osdu:wks:work-product-component--LocalRockVolumeFeature:1.0.0`](./work-product-component/LocalRockVolumeFeature.1.0.0.md)
        17. [`osdu:wks:work-product-component--RockFluidOrganizationInterpretation:1.0.0`](./work-product-component/RockFluidOrganizationInterpretation.1.0.0.md)
        18. [`osdu:wks:work-product-component--RockFluidUnitInterpretation:1.0.0`](./work-product-component/RockFluidUnitInterpretation.1.0.0.md)
        19. [`osdu:wks:work-product-component--SealedSurfaceFramework:1.0.0`](./work-product-component/SealedSurfaceFramework.1.0.0.md)
        20. [`osdu:wks:work-product-component--StratigraphicColumn:1.0.0`](./work-product-component/StratigraphicColumn.1.0.0.md)
        21. [`osdu:wks:work-product-component--StratigraphicColumnRankInterpretation:1.0.0`](./work-product-component/StratigraphicColumnRankInterpretation.1.0.0.md)
        22. [`osdu:wks:work-product-component--StratigraphicUnitInterpretation:1.0.0`](./work-product-component/StratigraphicUnitInterpretation.1.0.0.md)
        23. [`osdu:wks:work-product-component--StructuralOrganizationInterpretation:1.0.0`](./work-product-component/StructuralOrganizationInterpretation.1.0.0.md)
        24. [`osdu:wks:work-product-component--SubRepresentation:1.0.0`](./work-product-component/SubRepresentation.1.0.0.md)
        25. [`osdu:wks:work-product-component--TimeSeries:1.0.0`](./work-product-component/TimeSeries.1.0.0.md)
        26. [`osdu:wks:work-product-component--UnsealedSurfaceFramework:1.0.0`](./work-product-component/UnsealedSurfaceFramework.1.0.0.md)
        27. [`osdu:wks:work-product-component--UnstructuredColumnLayerGridRepresentation:1.0.0`](./work-product-component/UnstructuredColumnLayerGridRepresentation.1.0.0.md)
        28. [`osdu:wks:work-product-component--UnstructuredGridRepresentation:1.0.0`](./work-product-component/UnstructuredGridRepresentation.1.0.0.md)

# Milestone M11 Tag v0.14.0

Detailed report of changes _after_ [2022-01-14](./_ChangeReports/ChangeReport-2022-01-14.md).

1. **Earth Modeling/Reservoir**
    1. Minor changes to property descriptions
       of [`osdu:wks:work-product-component--ColumnBasedTable:1.0.0`](./work-product-component/ColumnBasedTable.1.0.0.md)
    2. **Schema Change for Earth Modeling/Reservoir**<br>
       Allow a representation to reference an AquiferInterpretation which is important in case of
       IjkGridNumericalAquiferRepresentation. The change has no impact on existing representations because the newly
       permitted type does not exist in M10.
        1. `abstract`
            1. [`osdu:wks:AbstractRepresentation:1.0.0`](./abstract/AbstractRepresentation.1.0.0.md)
    3. **New Schemas for Earth Modeling/Reservoir**<br>
       Adds support for aquifer. For now, it only allows aquifer to be defined as a numerical one on an IJK Grid
       Representation.
        1. `abstract`
            1. [`osdu:wks:AbstractIjkGridFlowSimulationBoundaryConnection:1.0.0`](./abstract/AbstractIjkGridFlowSimulationBoundaryConnection.1.0.0.md)
        2. `reference-data`
            1. [`osdu:wks:reference-data--IjkCellFace:1.0.0`](./reference-data/IjkCellFace.1.0.0.md)
        3. `work-product-component`
            1. [`osdu:wks:work-product-component--AquiferInterpretation:1.0.0`](./work-product-component/AquiferInterpretation.1.0.0.md)
            2. [`osdu:wks:work-product-component--IjkGridNumericalAquiferRepresentation:1.0.0`](./work-product-component/IjkGridNumericalAquiferRepresentation.1.0.0.md)
2. **Organisation**
    1. A new minor version of Organisation is created to support hierarchical organisation. `Organisation:1.0.0` only
       supports flat organisations. With the self-reference `ParentOrganisationID` in `Organisation:1.1.0` it becomes
       possible to express multi-level hierarchical organisation structures.
        1. `master-data`
            1. [`osdu:wks:master-data--Organisation:1.1.0`](./master-data/Organisation.1.1.0.md)
3. **Drilling Execution**
    1. Minor correction to the `data.Fluid[]` object description,
       see [`osdu:wks:master-data--FluidsReport:1.1.0`](./master-data/FluidsReport.1.1.0.md).
    2. A new minor version of FluidsReport is created to add optional property `data.Fluid[].BrandName`,
       see [`osdu:wks:master-data--FluidsReport:1.1.0`](./master-data/FluidsReport.1.1.0.md).
       [Migration Notes](../Guides/MigrationGuides/M11/FluidsReport.1.0.0.md).
        1. `master-data`
            1. [`osdu:wks:master-data--FluidsReport:1.1.0`](./master-data/FluidsReport.1.1.0.md)
    4. Mark numeric properties subject to Frame of Reference treatment with `x-osdu-frame-of-reference`
       for `osdu:wks:master-data--BHARun:1.0.0`.
    5. Add data.VirtualProperties.DefaultName priority for `osdu:wks:master-data--FluidsReport:1.0.0`,
       `osdu:wks:master-data--FluidsReport:1.1.0`, `osdu:wks:master-data--OperationsReport:1.0.0`.
4. **Reference Values**
    1. [`osdu:wks:reference-data--AzimuthReferenceType:1.0.0`](./reference-data/AzimuthReferenceType.1.0.0.md): Adjusted
       reference value catalog description to the PPDM definition. This is related to the PPDM synchronized content.
    2. [`osdu:wks.:reference-data--OperatingEnvironment:1.0.0`](./reference-data/OperatingEnvironment.1.0.0.md):
       Adjusted reference value catalog description to the PPDM definition. This is related to the PPDM synchronized
       content.
5. **Unit Mapping for Ingestion**<br>
   The following types are added to support selective unit symbol mappings to the Energistics UnitOfMeasure platform
   standard. More details in the [worked examples](../Examples/WorkedExamples/UnitOfMeasureLookUp/README.md) section.
    1. &rarr; [`osdu:wks:reference-data--CatalogMapStateType:1.0.0`](./reference-data/CatalogMapStateType.1.0.0.md) new
       FIXED reference data catalog for mapping quality states.
    2. &rarr; [`osdu:wks:reference-data--ExternalCatalogNamespace:1.0.0`](./reference-data/ExternalCatalogNamespace.1.0.0.md)
   bounded catalog context for the following two catalogs.
    3. &rarr; [`osdu:wks:reference-data--ExternalUnitOfMeasure:1.0.0`](./reference-data/ExternalUnitOfMeasure.1.0.0.md)
       mappings to platform standard UnitOfMeasure.
    4. &rarr; [`osdu:wks:reference-data--ExternalUnitQuantity:1.0.0`](./reference-data/ExternalUnitQuantity.1.0.0.md)
       mappings to platform standard UnitQuantity.
6. **Seismic to Earth Modelling Integration**<br>
   After M10 with all the new Earth Modelling types it became necessary to review the domains and establish optional
   relationships between the domains. See also [migration instructions for M11](../Guides/MigrationGuides/M11/README.md)
   . The following changes were done:
    1. Create a new version of
       SeismicHorizon, [`osdu:wks:work-product-component--SeismicHorizon:1.1.0`](./work-product-component/SeismicHorizon.1.1.0.md)
       which adds [AbstractRepresentation](./abstract/AbstractRepresentation.1.0.0.md) properties as well as
       representation `Type` and `Role` properties to make the seismic horizon interpretation representation equivalent
       to [GenericRepresentation](./work-product-component/GenericRepresentation.1.0.0.md).
       [Migration Notes](../Guides/MigrationGuides/M11/SeismicHorizon.1.0.0.md).
    2. Create a new version of
       FaultSystem [`osdu:wks:work-product-component--FaultSystem:1.1.0`](./work-product-component/FaultSystem.1.0.0.md).
       This version encompasses multiple representations. Each member of the `data.Faults[]` array can refer to a
       FaultInterpretation and declare representation `Type` and `Role`.
       [Migration Notes](../Guides/MigrationGuides/M11/FaultSystem.1.0.0.md).
    3. For full symmetry with SeismicHorizon a
       new  [`osdu:wks:work-product-component--SeismicFault:1.0.0`](./work-product-component/SeismicFault.1.0.0.md) was
       created.
    4. The new version
       of [`osdu:wks:work-product-component--UnsealedSurfaceFramework:1.1.0`](./work-product-component/UnsealedSurfaceFramework.1.1.0.md)
       has been extended to relate to a FaultSystemID or SeismicFaultIDs - only one of the properties should be
       populated. [Migration Notes](../Guides/MigrationGuides/M11/UnsealedSurfaceFramework.1.0.0.md).
7. **Wellbore to Earth Modelling Integration**<br>
   Similar to the **_Seismic to Earth Modelling Integration_** above, here the result of the activity to link from the
   wellbore domain to "interpretations", particularly to HorizonInterpretation and StratigraphicUnitInterpretation.
    1. abstract schema fragment
       1. [`osdu:wks:AbstractColumnBasedTable:1.0.0`](./abstract/AbstractColumnBasedTable.1.0.0.md) used by WellboreIntervalSet. Description: _The ColumnBasedTable is a set of columns, which have equal length (data.ColumnSize) included by types carrying embedded table properties. Columns have a Property Kind, UnitOfMeasure and Facet. There are KeyColumns (index columns) and Columns (for look-up values). Examples are KrPc, PVT and Facies tables._
    2. work-product-component
       1. [`osdu:wks:work-product-component--StratigraphicColumnRankInterpretation:1.1.0`](./work-product-component/StratigraphicColumnRankInterpretation.1.1.0.md) - extending to [`ChronoStratigraphy`](./reference-data/ChronoStratigraphy.1.0.0.md)
       2. [`osdu:wks:work-product-component--WellboreIntervalSet:1.0.0`](./work-product-component/WellboreIntervalSet.1.0.0.md) entirely new type with relationships to earth modelling domain.
       3. [`osdu:wks:work-product-component--WellboreMarkerSet:1.2.0`](./work-product-component/WellboreMarkerSet.1.2.0.md) new minor version with relationships to the earth modelling domain.
8. **DataQuality**<br>Indexing behaviour changes:
    1. The indexing behaviour of `work-product-component--DataQuality` is changed such that the
       arrays `data.BusinessRules.DataRuleSets[]`
       and `data.BusinessRules.DataRules[]` are now indexed as `nested` to enable queries with logical operators.
    2. The indexing behaviour of `reference-data--QualityDataRuleSet` is changed such that `data.DateRules` become
       searchable (`flattened` indexing).
    > **Attention:** Re-indexing required!
9. **WellLog**<br>
   A new version of WellLog is created to be able to support including Log Remark, Curve Description, and different
   Curve Data Formats (from [LAS 3.0 File Structure Specifications](https://www.cwls.org/wp-content/uploads/2014/09/LAS_3_File_Structure.pdf))
   inside the well log.
    1. `work-product-component`
        1. [`osdu:wks:work-product-component--WellLog:1.2.0`](./work-product-component/WellLog.1.2.0.md) with
           [migration instructions here](../Guides/MigrationGuides/M11/WellLog.1.1.0.md).
    2. `reference-data`
        1. [`osdu:wks:reference-data--CurveSampleType:1.0.0`](./reference-data/CurveSampleType.1.0.0.md)
10. **Documentation**<br>
    The following [WorkedExamples](../Examples/WorkedExamples) folders have been renamed, dropping the explicit version
    name. Generally, the worked examples demonstrate the latest schema version. In the following list the previously
    used name is hyperlinked to the new location's README:
    1. [GeoReferencedImage.1.0.0](../Examples/WorkedExamples/GeoReferencedImage/README.md)
    2. [Organisation.1.1.0](../Examples/WorkedExamples/Organisation/README.md)
    3. [WellboreMarkerSet.1.1.0](../Examples/WorkedExamples/WellboreMarkerSet/README.md)
    4. [WellboreTrajectory.1.1.0](../Examples/WorkedExamples/WellboreTrajectory/README.md)
    5. [WellLog.1.1.0](../Examples/WorkedExamples/WellLog/README.md)

# Milestone M12 Tag v0.15.0

Detailed report of changes _after_ [2022-03-18](./_ChangeReports/ChangeReport-2022-03-18.md).

1. **Cross-cutting Changes**<br>
   1. The use of `const` in schemas is problematic.<br>
      The `const` keyword is not supported in Open API Specification (OAS3). The indexer code expects a `type` keyword
      to figure out _what_ to index. This milestone adds a `type` keyword in addition to `const`, which is redundant
      from a schema perspective, however, compatible with non-breaking schema change if the `const` keyword stays. The
      affected schema fragments are
      * [AbstractGeoFieldContext](../Generated/abstract/AbstractGeoFieldContext.1.0.0.json#L22) and
      * [AbstractMetaItem](../Generated/abstract/AbstractMetaItem.1.0.0.json#L15) in four different places.
   2. New Keys properties in [AbstractActivityParameter](abstract/AbstractActivityParameter.1.0.0.md):
      1. `IntegerParameterKey`: Integer value from "ParameterKey" parameter, associated with this parameter. Example: {"ParameterKey": "index", "StringParameterKey: 2}.
      2. `StringParameterKey`: String value from "ParameterKey" parameter, associated with this parameter. Can be used to associate with parameter values of type string or data quantity. In the later case, the string representation of the quantity value will be used. Example: {"ParameterKey": "facies", "StringParameterKey: "shale"}, {"ParameterKey":"depth", "StringParameterKey":"1545.43m"}
   3. `AbstractFacilityVerticalMeasurement`<br> This schema fragment is included as part of the `data.VerticalMeasurements[]` array in Well and Wellbore, as well as in numerous work-product-component and mater-data types, which hold vertical measurements/references.
       1. In order to support **_shared_** vertical references via the `VerticalReferenceID` property,
          a `VerticalReferenceEntityID` has been added to declare the record where the `VerticalReferenceID` is to be
          looked up. For further details
          1. see the fragment documentation [AbstractFacilityVerticalMeasurement](abstract/AbstractFacilityVerticalMeasurement.1.0.0.md)
          2. see the [migration guide](../Guides/MigrationGuides/M12/AbstractFacilityVerticalMeasurement.1.0.0.md),
          3. see [Schema Usage Guide](../Guides/Chapters/03-VerticalMeasurements.md) with updated recommendations.
   4. Revision of **Technical Assurance**<br>It is paramount for the data platform to capture context for further usage
      of data. Originally `data.TechnicalAssuranceID` was added for that purpose in `AbstractCommonResources`. This
      provides insufficient details whether a particular data item is accepted for usage or not. Therefore, the
      TechnicalAssuranceID in `AbstractCommonResources` was deprecated. Instead:
       1. The new [AbstractTechnicalAssurance](abstract/AbstractTechnicalAssurance.1.0.0.md) was created, which combines
          the technical assurance classification with 'acceptable usage' and 'unacceptable usage', including review documentation.
       2. [AbstractWPCGroupType](abstract/AbstractWPCGroupType.1.0.0.md) is then extended to include an array
          of `AbstractTechnicalAssurance` to provide the usage guidance and context.
       3. Considering that 'mastering' master data is different, only a single reference TechnicalAssuranceTypeID is added to [AbstractMaster](abstract/AbstractMaster.1.1.0.md).
       4. Finally, two reference value types are added. The governance for M12 is set to LOCAL because of the lists just
          have example values and no comprehensive list of values. The intended governance for the two reference value
          lists is OPEN to enable sharing accepted and unaccepted usage for workflows and user roles. The two lists are:
          1. [WorkflowUsageType](reference-data/WorkflowUsageType.1.0.0.md) Describes the workflows that the technical
             assurance value is valid or not valid for.
          2. [WorkflowPersonaType](reference-data/WorkflowPersonaType.1.0.0.md) Name of the role or personas that the
             record is technical assurance value is valid or not valid for.
2. **Earth Modeling/Reservoir**
   1. Added support for 'faulted reservoirs' by introducing reservoir compartments and voidage groups. More details in
      the [Worked Examples section](../Examples/WorkedExamples/Reservoir%20Data/ReservoirCompartments/README.md). The
      following new types are introduced:
      1. [`osdu:wks:work-product-component--ReservoirCompartmentInterpretation:1.0.0`](../E-R/work-product-component/ReservoirCompartmentInterpretation.1.0.0.md): defining compartments, which link `StratigraphicUnitInterpretation`s to `RockFluidUnitInterpretation` 'members'.
      2. [`osdu:wks:work-product-component--VoidageGroupInterpretation:1.0.0`](../E-R/work-product-component/VoidageGroupInterpretation.1.0.0.md): a collection of `ReservoirCompartmentInterpretation`, `RockFluidOrganizationInterpretation` and `GeologicUnitOrganizationInterpretationIDs`.
   2. **ETPDataspace**
      1. [osdu:wks:dataset--ETPDataspace:1.0.0](../E-R/dataset/ETPDataspace.1.0.0.md) describes the location and
         attributes of a Dataspace accessible through ETP (Energistics Transfer Protocol) APIs, for ETP 1.2 and above.
3. **Geodetic Catalog**<br>
   New versions for CoordinateReferenceSystem and CoordinateTransformation are created to add missing extent description
   and bounding box Wgs84Coordinates GeoJSON to enable spatial discovery.
   1. [`osdu:wks:reference-data--CoordinateReferenceSystem:1.1.0`](../E-R/reference-data/CoordinateReferenceSystem.1.1.0.md): [change description](../Guides/MigrationGuides/M12/CoordinateReferenceSystem.1.0.0.md).
   1. [`osdu:wks:reference-data--CoordinateTransformation:1.1.0`](../E-R/reference-data/CoordinateTransformation.1.1.0.md): [change description](../Guides/MigrationGuides/M12/CoordinateTransformation.1.0.0.md).
4. **UnitOfMeasure References** from `AbstractAnyCrsFeatureCollection`<br>
   The [ADR - Change of CRS Catalog and Convert Services to dynamically read CRS/CT reference data using Record Id](https://community.opengroup.org/osdu/platform/system/home/-/issues/94)
   plans to use the GeoJSON-like fragment `AbstractAnyCrsFeatureCollection` in the `/convertGeoJson` endpoint.
   The `AbstractAnyCrsFeatureCollection` was missing a relationship to UnitOfMeasure for the vertical unit if the data
   structure contains 3-dimensional data. Such a property, `VerticalUnitID` was added
   to [`AbstractAnyCrsFeatureCollection:1.1.0`](abstract/AbstractAnyCrsFeatureCollection.1.1.0.md). The new version is
   immediately adopted in the CRS Converter API (see ADR). For ordinary data records the adoption is more difficult due
   to the chaining of schema fragments. Example: an ordinary `master-data--Basin` includes `AbstractMaster`, which
   includes `AbstractSpatialLocation`, which finally includes the `AbstractAnyCrsFeatureCollection`. We want to avoid
   unnecessary schema updates (incremental semantic version numbers). Instead, we plan **_opportunistic adoption_**,
   i.e. if a schema extension is carries out, which requires a type to get an incremented version number, the schema is
   then simultaneously changed to include the latest schema fragments.<br>
   This should not stop consumers/operators from starting to populate e.g.
   the `data.SpatialLocation.AsIngestedCoordinates.VerticalUnitID`. This extension is permitted due to the default
   setting for nested dictionaries `"additionalProperties": true`.<br>
   The following fragments are **_prepared_** to be used by opportunistic adoption:
    * [`AbstractAnyCrsFeatureCollection:1.1.0`](abstract/AbstractAnyCrsFeatureCollection.1.1.0.md) - the main cause for
      this change. It is included by:
      * [`AbstractSpatialLocation:1.1.0`](abstract/AbstractSpatialLocation.1.1.0.md), which is included by
        * [`AbstractMasterData:1.1.0`](abstract/AbstractMaster.1.1.0.md)
        * [`AbstractWorkProductComponent:1.1.0`](abstract/AbstractWorkProductComponent.1.1.0.md)
5. **DataQuality** schema changes<br>
   The previously defined Data Quality related schemas in OSDU were very basic, and therefore, have been updated to
   include certain additional attributes to make the Business rule creation, execution, and score generation workflows
   suitable for broader use cases.
   1. `abstract`
       1. [`osdu:wks:AbstractQualityMetric:1.1.0`](./abstract/AbstractQualityMetric.1.1.0.md) schema updated to
           add `data.QualityMetric.MetadataScore` new property to allow storing of the score in % for the evaluated OSDU
           data type record. [Migration Notes](../Guides/MigrationGuides/M12/AbstractQualityMetric.1.0.0.md).
   2. `reference-data`
       1. [`osdu:wks:reference-data--DataRuleDimensionType:1.0.0`](./reference-data/DataRuleDimensionType.1.0.0.md) -
          this is a new reference-data type to be able to assess quality dimensions of the data and clearly distinguish
          different Business rules, such as Accuracy, Availability, Completeness, Conformance, etc.
       2. [`osdu:wks:reference-data--QualityDataRule:1.1.0`](./reference-data/QualityDataRule.1.1.0.md) schema updated
          to support having DataRuleDimensionType associated with each Business rule. [Migration Notes](../Guides/MigrationGuides/M12/QualityDataRule.1.0.0.md).
       3. [`osdu:wks:reference-data--QualityDataRuleSet:2.0.0`](./reference-data/QualityDataRuleSet.2.0.0.md) schema
          updated to add [`osdu:wks:AbstractReferenceType:1.0.0`](./abstract/AbstractReferenceType.1.0.0.md) schema
          fragment, which was missing in
          previous [`osdu:wks:reference-data--QualityDataRuleSet:1.0.0`](./reference-data/QualityDataRuleSet.1.0.0.md).
          It also now supports specifying `data.EvaluatedKind` new property to be able to know
          which OSDU data type this rule-set applies to. [Migration Notes](../Guides/MigrationGuides/M12/QualityDataRuleSet.1.0.0.md).
   3. `work-product-component`
       1. [`osdu:wks:work-product-component--DataQuality:1.1.0`](./work-product-component/DataQuality.1.1.0.md).
          [Migration Notes](../Guides/MigrationGuides/M12/DataQuality.1.0.0.md).
6. **Well Status and Classification V3 (PPDM)**
   1. **_Changed reference-data types_**
      1. [`osdu:wks:reference-data--FacilityStateType:1.0.0`](../E-R/reference-data/FacilityStateType.1.0.0.md) changed
         from LOCAL to OPEN governance and sourced from PPDM. No migration needed since all the codes remain only with
         PPDM quality
         descriptions.
      2. [`osdu:wks:reference-data--PlayType:1.0.0`](../E-R/reference-data/PlayType.1.0.0.md) changed from LOCAL to
         OPEN governance and sourced from PPDM. [Migration notes](../Guides/MigrationGuides/M12/PlayType.1.0.0.md).
      3. [`osdu:wks:reference-data--WellboreTrajectoryType:1.0.0`](../E-R/reference-data/WellboreTrajectoryType.1.0.0.md),
         now sourced from PPDM. [Migration notes](../Guides/MigrationGuides/M12/WellboreTrajectoryType.1.0.0.md).
      4. [`osdu:wks:reference-data--WellInterestType:1.0.0`](../E-R/reference-data/WellInterestType.1.0.0.md) changed
         from LOCAL to OPEN governance and sourced from PPDM.
         [Migration notes](../Guides/MigrationGuides/M12/WellInterestType.1.0.0.md).
   2. **_New Schema Versions_**
      1. [`osdu:wks:reference-data--WellBusinessIntention:1.0.0`](../E-R/reference-data/WellBusinessIntention.1.0.0.md),
         a new reference-data type introduced by Well Status and Classification.
      2. [`osdu:wks:reference-data--WellBusinessIntentionOutcome:1.0.0`](../E-R/reference-data/WellBusinessIntentionOutcome.1.0.0.md),
         a new reference-data type introduced by Well Status and Classification.
      3. [`osdu:wks:reference-data--WellCondition:1.0.0`](../E-R/reference-data/WellCondition.1.0.0.md),
         a new reference-data type introduced by Well Status and Classification.
      4. [`osdu:wks:reference-data--WellProductType:1.0.0`](../E-R/reference-data/WellProductType.1.0.0.md),
         superseding MaterialType, which is now deprecated due to previously mixed usage by well product and tubular
         component types.
      5. [`osdu:wks:reference-data--WellRole:1.0.0`](../E-R/reference-data/WellRole.1.0.0.md),
         a new reference-data type introduced by Well Status and Classification.
      6. [`osdu:wks:reference-data--WellStatusSummary:1.0.0`](../E-R/reference-data/WellStatusSummary.1.0.0.md), a new
         summary configuration, which allows custom combinations of standard Well Status and Classification states.
   3. **_Main master-data changes for Well and Wellbore_**
      1. [`osdu:wks:master-data--Well:1.1.0`](../E-R/master-data/Well.1.1.0.md) with new properties for Well Status
         and Classification V3 (PPDM).
         * `data.VerticalMeasurements[]` got extended by an optional relationship to `Rig`.
      2. [`osdu:wks:master-data--Wellbore:1.1.0`](../E-R/master-data/Wellbore.1.1.0.md) with new properties for Well
         Status and Classification V3 (PPDM).
         * `data.VerticalMeasurements[]` got extended by an optional relationship to `Rig`.
7. **Seismic Domain, VSP Acquisition**
   * Extension of the [`osdu:wks:master-data--SeismicAcquisitionSurvey:1.2.0`](../E-R/master-data/SeismicAcquisitionSurvey.1.2.0.md)
     to record the Wellbore relationships in the SourceConfigurations and ReceiverConfigurations, as well as the
     depth range for sources and receivers. There is no migration effort expected because only new features are
     enabled. Details in the [SeismicAcquisitionSurvey migration page](../Guides/MigrationGuides/M12/SeismicAcquisitionSurvey.1.1.0.md).
8. **ProcessedInSAR** provided by the Carbon Capture and Storage work-stream.<br>
   This milestone introduces a work-product-component for ProcessedInSAR measurements: "Interferometric Synthetic Aperture Radar (InSAR) is a representation of surface or ground deformation from satellite radar image data over time"
   1. [`osdu:wks:work-product-component--ProcessedInSAR:1.0.0`](../E-R/work-product-component/ProcessedInSAR.1.0.0.md)
      as the main new entity type,<br>supported by the following reference value types:
   2. [`osdu:wks:reference-data--InSARApplication:1.0.0`](../E-R/reference-data/InSARApplication.1.0.0.md) (LOCAL governance)
   3. [`osdu:wks:reference-data--InSARFrequencyBand:1.0.0`](../E-R/reference-data/InSARFrequencyBand.1.0.0.md) (FIXED governance)
   4. [`osdu:wks:reference-data--InSARImageMode:1.0.0`](../E-R/reference-data/InSARImageMode.1.0.0.md) (LOCAL governance)
   5. [`osdu:wks:reference-data--InSARPolarisation:1.0.0`](../E-R/reference-data/InSARPolarisation.1.0.0.md) (FIXED governance)
   6. [`osdu:wks:reference-data--InSARProcessingType:1.0.0`](../E-R/reference-data/InSARProcessingType.1.0.0.md) (OPEN governance)
   7. [`osdu:wks:reference-data--SatelliteGeometry:1.0.0`](../E-R/reference-data/SatelliteGeometry.1.0.0.md) (OPEN governance)
   8. [`osdu:wks:reference-data--SatelliteMission:1.0.0`](../E-R/reference-data/SatelliteMission.1.0.0.md) (LOCAL governance)
9. **Rock Sample Analysis**<br>
   This milestone introduces types to support first level of Coring, RockSample and RockSampleAnalysis, focussing on
   supporting Routine Core Analysis (RCA). The following types are introduced:
   1. New **master-data** types
      1. [`osdu:wks:master-data--Coring:1.0.0`](./master-data/Coring.1.0.0.md) _The activity of acquiring a core from
         within a wellbore. The two predominant types are by drilling, or by sidewall. In drilling a cylindrical sample
         of rock is collected using a core bit in conjunction with a core barrel and core catcher. Sidewall cores are
         taken from the side of the borehole, usually by a wireline tool. Sidewall cores may be taken using percussion
         or mechanical drilling._
      2. [`osdu:wks:master-data--RockSample:1.0.0`](./master-data/RockSample.1.0.0.md) _A rock sample retrieved from an
         outcrop or Well. It can be core, sample cut from core, cutting, outcrop, slide etc_
      3. [`osdu:wks:master-data--StorageFacility:1.0.0`](./master-data/StorageFacility.1.0.0.md) _A generic storage
         facility for e.g., core and rock or fluid samples, seismic tapes, etc._
   2. New work-product-component type
       1. [`osdu:wks:work-product-component--RockSampleAnalysis:1.0.0`](./work-product-component/RockSampleAnalysis.1.0.0.md)
          _The meta-data about a rock sample analysis related to core or outcrop rock samples._
   3. New reference-data types
       1. [`osdu:wks:reference-data--ConventionalCoreType:1.0.0`](./reference-data/ConventionalCoreType.1.0.0.md) _A
          reference value type for Conventional Cores._
       2. [`osdu:wks:reference-data--CorePreservationType:1.0.0`](./reference-data/CorePreservationType.1.0.0.md) _The
          core preservation classification type, such as Wax-sealed, Resin-coated, Cling-wrap, etc._
       3. [`osdu:wks:reference-data--GrainDensityMeasurementType:1.0.0`](./reference-data/GrainDensityMeasurementType.1.0.0.md)
          _The kind of grain density measurement, which is applied in, e.g. routine core analysis._
       4. [`osdu:wks:reference-data--PermeabilityMeasurementType:1.0.0`](./reference-data/PermeabilityMeasurementType.1.0.0.md)
          _The kind of permeability measurement applied in, e.g., routine core analysis._
       5. [`osdu:wks:reference-data--PorosityMeasurementType:1.0.0`](./reference-data/PorosityMeasurementType.1.0.0.md)
          _The kind of porosity measurement applied in, e.g., routine core analysis._
       6. [`osdu:wks:reference-data--PressureMeasurementType:1.0.0`](./reference-data/PressureMeasurementType.1.0.0.md)
          _The enumeration for PressureMeasurement types like Ambient or Overburden._
       7. [`osdu:wks:reference-data--RockSampleType:1.0.0`](./reference-data/RockSampleType.1.0.0.md) _The classification
          of rock samples._
       8. [`osdu:wks:reference-data--SampleOrientationType:1.0.0`](./reference-data/SampleOrientationType.1.0.0.md) _The
          sample orientation direction, which describes the core sample's relationship to the bedding or drilling
          direction._
       9. [`osdu:wks:reference-data--SaturationMethodType:1.0.0`](./reference-data/SaturationMethodType.1.0.0.md) _The
          method used to obtain the saturation measurement values, e.g., Dean Stark, Retort, Karl Fischer._
       10. [`osdu:wks:reference-data--SidewallCoreType:1.0.0`](./reference-data/SidewallCoreType.1.0.0.md) _A reference
           value type for Sidewall Cores._
   4. New schema fragment
      1. [`osdu:wks:AbstractStorageLocation:1.0.0`](./abstract/AbstractStorageLocation.1.0.0.md) _A record about the
           storage location of an item, e.g. a rock or fluid sample, seismic tape, where (facility), by whom
           (organisation), when (dates) and how (description)._

# Milestone M13 Tag v0.16.0

Detailed report of changes _after_ [2022-05-20](./_ChangeReports/ChangeReport-2022-05-20.md).

1. **Reference Value Changes/Updates**
    1. `osdu:wks:reference-data--BitType:1.0.1` schema patch to update the entity type description to
       match PPDM's definition. PPDM reference values are also added, earlier OSDU values are deprecated with
       instructions to replacements in the
       respective [migration guide](../Guides/MigrationGuides/M13/BitType.1.0.0.md).
       Migration is voluntary unless PPDM compliance is required. See also
       [documentation](./reference-data/BitType.1.0.1.md).
    2. `osdu:wks:reference-data--OperatingEnvironment:1.0.0` content is updated (no schema changes). The updated
       reference value manifest contains more alias definitions, which were earlier lumped together. See
       [documentation](./reference-data/OperatingEnvironment.1.0.0.md).
    3. `osdu:wks:reference-data--SchemaFormatType:1.0.0` content is augmented with new values to support SEG-Y and SEG-D
       formats.
    4. `osdu:wks:reference-data--SeismicMigrationType:1.0.1` schema patch to update the entity type description to
       match PPDM's definition. PPDM reference values are also added, earlier OSDU values are deprecated with
       instructions to replacements in the
       respective [migration guide](../Guides/MigrationGuides/M13/SeismicMigrationType.1.0.0.md).
       Migration is voluntary unless PPDM compliance is required. See also
       [documentation](./reference-data/SeismicMigrationType.1.0.1.md).
    5. `osdu:wks:reference-data--SeismicPickingType:1.0.1` schema patch to update the entity type description to
       match PPDM's definition. PPDM reference values are also added, earlier OSDU values are deprecated with
       instructions to replacements in the
       respective [migration guide](../Guides/MigrationGuides/M13/SeismicPickingType.1.0.0.md).
       Migration is voluntary unless PPDM compliance is required. See also
       [documentation](./reference-data/SeismicPickingType.1.0.1.md).
    6. `osdu:wks:reference-data--SeismicWaveType:1.0.1` schema patch to update the entity type description to
       match PPDM's definition. PPDM reference values are also added, earlier OSDU values are deprecated with
       instructions to replacements in the
       respective [migration guide](../Guides/MigrationGuides/M13/SeismicWaveType.1.0.0.md).
       Migration is voluntary unless PPDM compliance is required. See also
       [documentation](./reference-data/SeismicWaveType.1.0.1.md).
    7. `osdu:wks:reference-data--VerticalMeasurementType:1.0.1` schema patch to update the entity type description to
       match PPDM's definition. PPDM reference values are also added, earlier OSDU values are deprecated with
       instructions to replacements in the
       respective [migration guide](../Guides/MigrationGuides/M13/VerticalMeasurementType.1.0.0.md).
       Migration is voluntary unless PPDM compliance is required. See also
       [documentation](./reference-data/VerticalMeasurementType.1.0.1.md).

2. **Seismic Domain**
    1. [`osdu:wks:work-product-component--SeismicTraceData:1.2.0`](./work-product-component/SeismicTraceData.1.2.0.md)
        1. Additional property `data.TimeLapse`, which allows an association to
           a [TimeSeries](./work-product-component/TimeSeries.1.0.0.md) record, which holds the different times (or
           rather dates) and sequence of 4D seismic.<br>Migration
           instructions [are provided](../Guides/MigrationGuides/M13/SeismicTraceData.1.1.0.md) but only needed in cases
           of SeismicTraceData being part of a time-lapse series.
        2. [WorkedExamples](../Examples/WorkedExamples/Seismic4D/README.md) demonstrating the combined use of
           activities, seismic projects and seismic trace data.
    2. 2D Support for FaultSystem and VelocityModeling:
        1. [`osdu:wks:work-product-component--FaultSystem:1.2.0`](./work-product-component/FaultSystem.1.2.0.md) got
           augmented by relationships to `SeismicLineGeometries` for the 2D line navigation
           context. [Migration notes](../Guides/MigrationGuides/M13/FaultSystem.1.1.0.md).
        2. [`osdu:wks:work-product-component--VelocityModeling:1.2.0`](./work-product-component/VelocityModeling.1.1.0.md) got
           augmented by relationships to `SeismicLineGeometries` for the 2D line navigation
           context. [Migration notes](../Guides/MigrationGuides/M13/VelocityModeling.1.0.0.md).
    3. `BinGridID` relationship added to [`osdu:wks:master-data--SeismicProcessingProject:1.2.0`](./master-data/SeismicProcessingProject.1.2.0.md)
        with [migrations instructions](../Guides/MigrationGuides/M13/SeismicProcessingProject.1.1.0.md).
3. **External Data Sources, also known as Connected Data Sources**<br>
   Adding the required entities to support connected, external data sources. The way the connection to external data
   source is expected to work and how work-product-component records will refer to connected data sources is described
   in the [WorkedExamples/ExternalDataServices](../Examples/WorkedExamples/ExternalDataServices/README.md).
    1. New master-data entities:
        1. [`osdu:wks:master-data--ConnectedSourceDataJob:1.0.0`](master-data/ConnectedSourceDataJob.1.0.0.md):
           Scheduling, data fetch, and ingestion configuration for automated jobs against a registered connected data
           source.
        2. [`osdu:wks:master-data--ConnectedSourceRegistryEntry:1.0.0`](master-data/ConnectedSourceRegistryEntry.1.0.0.md):
           System-level object containing business and technical metadata for an external OSDU-compliant data source,
           used for registration of that source within the OSDU external data framework.
    2. New dataset:
        1. [`osdu:wks:dataset--ConnectedSource.Generic:1.0.0`](dataset/ConnectedSource.Generic.1.0.0.md): The dataset
           linked to a connected source. This schema may act as a template for more specialized dataset implementations
           requiring more context to the connected source.
    3. New reference-data entities:
        1. [`osdu:wks:reference-data--OAuth2FlowType:1.0.0`](reference-data/OAuth2FlowType.1.0.0.md): Flows, or grants,
           supported within the OAuth 2.0 authorization framework.
        2. [`osdu:wks:reference-data--SecuritySchemeType:1.0.0`](reference-data/SecuritySchemeType.1.0.0.md): A type of
           security scheme, such as OAuth2, used to generate access credentials to a resource.
4. **Perforation Types**<br>
   Extending support to **PerforationJob** and **PerforationInterval** and a large number of reference value types:
    1. New master-data entity types:
        1. [`osdu:wks:master-data--PerforationJob:1.0.0`](./master-data/PerforationJob.1.0.0.md): A Perforation Job
           describes an activity performed on a well for the purpose of firing perforation guns or puncher inside
           Casing, Liner or Tubing to create a flow path between the reservoir outside the pipe and the production
           annulus within the pipe. A Squeeze job is a remedial effort performed to create a temporary flow path to
           allow cement to be pumped outside the casing to repair the annular seal. Perf Intervals result in the
           creation of equivalent Wellbore Openings where they are managed as part of the Completion. A Squeeze job
           would not result in creation of Wellbore Openings as these are temporary to better seal that interval.
        2. [`osdu:wks:master-data--PerforationInterval:1.0.0`](./master-data/PerforationInterval.1.0.0.md): A
           Perforation Interval is associated to a Perforation
           Job. An interval is the Top & Base depth range that a specific Perforating Gun suite was fired in unison to
           produce Openings. An interval should be created for each Gun suite fired. A interval should also be created
           for a specific Tubing Punch firing also.
    2. New reference-data entity-types:
        1. [`osdu:wks:reference-data--AnnularFluidType:1.0.0`](./reference-data/AnnularFluidType.1.0.0.md): Type of
           fluid in wellbore at time of perforation job.
        2. [`osdu:wks:reference-data--BottomHolePressureType:1.0.0`](./reference-data/BottomHolePressureType.1.0.0.md):
           The Method used to calculate or measure bottomhole pressure during perforation job.
        3. [`osdu:wks:reference-data--PerforationCentralizationMethodType:1.0.0`](./reference-data/PerforationCentralizationMethodType.1.0.0.md):
           The Perforating Gun Centralization Method Type used in a perforation interval.
        4. [`osdu:wks:reference-data--PerforationConveyedMethod:1.0.0`](./reference-data/PerforationConveyedMethod.1.0.0.md):
           Equipment type used to run perforation equipment downhole.
        5. [`osdu:wks:reference-data--PerforationGunCarrierCategory:1.0.0`](./reference-data/PerforationGunCarrierCategory.1.0.0.md):
           The Perforating Gun Category used in a perforation interval.
        6. [`osdu:wks:reference-data--PerforationGunCarrierModel:1.0.0`](./reference-data/PerforationGunCarrierModel.1.0.0.md):
           The Perforating Gun Carrier Model used in a perforation interval.
        7. [`osdu:wks:reference-data--PerforationGunCarrierType:1.0.0`](./reference-data/PerforationGunCarrierType.1.0.0.md):
           The Perforating Gun Carrier Type  used in a perforation interval.
        8. [`osdu:wks:reference-data--PerforationGunChargeShape:1.0.0`](./reference-data/PerforationGunChargeShape.1.0.0.md):
           The Perforating Gun Charge Shape used in a perforation interval.
        9. [`osdu:wks:reference-data--PerforationGunChargeSize:1.0.0`](./reference-data/PerforationGunChargeSize.1.0.0.md):
           The Perforating Gun Charge Size used in a perforation interval. The value is a number as string, always
           measured in grams (g = 0.001 kg).
        10. [`osdu:wks:reference-data--PerforationGunChargeType:1.0.0`](./reference-data/PerforationGunChargeType.1.0.0.md):
            The Perforating Gun Charge Type used in a perforation interval.
        11. [`osdu:wks:reference-data--PerforationGunFiringHeadType:1.0.0`](./reference-data/PerforationGunFiringHeadType.1.0.0.md):
            The Perforating Gun Firing Head Type used in a perforation interval.
        12. [`osdu:wks:reference-data--PerforationGunMetallurgyType:1.0.0`](./reference-data/PerforationGunMetallurgyType.1.0.0.md):
            The Perforating Gun Metallurgy Type used in a perforation interval.
        13. [`osdu:wks:reference-data--PerforationGunPhasingType:1.0.0`](./reference-data/PerforationGunPhasingType.1.0.0.md):
            The Perforating Gun Phasing (the angle between perforations), always measured in degrees of arc.
        14. [`osdu:wks:reference-data--PerforationIntervalReason:1.0.0`](./reference-data/PerforationIntervalReason.1.0.0.md):
            Reason why the perforation interval was constructed.
        15. [`osdu:wks:reference-data--PerforationIntervalType:1.0.0`](./reference-data/PerforationIntervalType.1.0.0.md):
            The method type used during the perforation of an interval.
        16. [`osdu:wks:reference-data--PerforationIntervalWLSize:1.0.0`](./reference-data/PerforationIntervalWLSize.1.0.0.md):
            Wireline Diameter as string value, always measured in inches  (=0.0254 m).
        17. [`osdu:wks:reference-data--PerforationPillType:1.0.0`](./reference-data/PerforationPillType.1.0.0.md):
            Liquid pill pumped to optimise perforation job, e.g., debris prevention.


# Milestone M14 Tag v0.17.1

Detailed report of changes _after_ [2022-07-22](./_ChangeReports/ChangeReport-2022-07-22.md).

1. **Reference Value Changes/Updates**
    1. [`osdu:wks:reference-data--SeismicProcessingStageType:1.0.1`](./reference-data/SeismicProcessingStageType.1.0.1.md)
       schema patch to update the entity type description to
       match PPDM's definition. PPDM reference values are also added, earlier OSDU values are deprecated with
       instructions to replacements in the
       respective [migration guide](../Guides/MigrationGuides/M14/SeismicProcessingStageType.1.0.0.md).
       Migration is voluntary unless PPDM compliance is required. See also
       [documentation](./reference-data/SeismicProcessingStageType.1.0.1.md).
    2. [`osdu:wks:reference-data--VerticalMeasurementType:1.0.2`](./reference-data/VerticalMeasurementType.1.0.2.md) -
       new description by PPDM required a new patch version. No value changes.
2. **Activity**
   1. With the new reference value [`osdu:wks:reference-data--ActivityStatus:1.0.0`](./reference-data/ActivityStatus.1.0.0.md)
      the following fragments have been updated to include a new property `ActivityStatusID`:
       1. [`osdu:wks:AbstractActivityState:1.0.0`](./abstract/AbstractActivityState.1.0.0.md), a member of an
          `ActivityStates[]` array for activity state history and the `LastActivityState` in the following two fragments:
       2. [`osdu:wks:AbstractProjectActivity:1.1.0`](./abstract/AbstractProjectActivity.1.1.0.md) and
       3. [`osdu:wks:AbstractWPCActivity:1.1.0`](./abstract/AbstractWPCActivity.1.1.0.md)
   2. [`osdu:wks:work-product-component--Activity:1.1.0`](./work-product-component/Activity.1.1.0.md) was added
      including the [`osdu:wks:AbstractWPCActivity:1.1.0`](./abstract/AbstractWPCActivity.1.1.0.md). See also
      the [migration guide](../Guides/MigrationGuides/M14/Activity.1.0.0.md).
   3. The master-data types including [`osdu:wks:AbstractProjectActivity:1.0.0`](./abstract/AbstractProjectActivity.1.0.0.md) have
      **_not_** been updated yet.
3. **External Data Sources, also known as Connected Data Sources**<br>
    * The [`osdu:wks:master-data--ConnectedSourceRegistryEntry:1.1.0`](./master-data/ConnectedSourceRegistryEntry.1.1.0.md)
      is augmented to contain `SmtpSchemes[]` for the
      email notifications and `AirflowStableAPIUrl`. The `ClientID` is deprecated in favor of `ClientIDKeyName`.
      The temporary storage `ReferenceValueMappings` is added as object without search support.
        * [Documentation](./master-data/ConnectedSourceRegistryEntry.1.1.0.md)
        * [Migration guide](../Guides/MigrationGuides/M14/ConnectedSourceRegistryEntry.1.0.0.md).
    * The [`osdu:wks:master-data--ConnectedSourceDataJob:1.1.0`](./master-data/ConnectedSourceDataJob.1.1.0.md)  is
      augmented with a temporary list of `FailedRecords[]` capturing the record ids, which failed synchronization. This
      list may be kept externally in future releases. No [migration](../Guides/MigrationGuides/M14/ConnectedSourceDataJob.1.0.0.md) required.
4. **RockSampleAnalysis Enhancements**<br>
   M14 extends support to cover GrainSizeAnalysis in addition to the previously supported RoutineCoreAnalysis. This
   introduces a new version of
   * [`osdu:wks:work-product-component--RockSampleAnalysis:1.1.0`](./work-product-component/RockSampleAnalysis.1.1.0.md),
     which has the following [migration instructions ](../Guides/MigrationGuides/M14/RockSampleAnalysis.1.0.0.md)
     (defaulting `data.AnalysisTypeIDs[]`),
     <br>and the following **_new_** reference value lists:
   * [`osdu:wks:reference-data--GrainSizeAnalysisMethod:1.0.0`](./reference-data/GrainSizeAnalysisMethod.1.0.0.md) _A
     reference-value record describing a GrainSizeAnalysis method._
   * [`osdu:wks:reference-data--GrainSizeClassification:1.0.0`](./reference-data/GrainSizeClassification.1.0.0.md) _The
     textual label of a grain size classification interval. GrainSizeClassification codes are referred to by
     GrainSizeClassificationSchemes, which will associate an actual grain size range and optionally ASTM sieve number to
     a GrainSizeClassification._
   * [`osdu:wks:reference-data--GrainSizeClassificationScheme:1.0.0`](./reference-data/GrainSizeClassificationScheme.1.0.0.md) _
     GrainSizeClassificationScheme contains a table of particle size to GrainSizeClassification associations as well as
     optionally ASTM sieve numbers._
   * [`osdu:wks:reference-data--RockSampleAnalysisType:1.0.0`](./reference-data/RockSampleAnalysisType.1.0.0.md) _A
     reference value catalog containing the names of the nested analysis objects in the
     work-product-component--RockSampleAnalysis. Examples are RoutineCoreAnalysis, GrainSizeAnalysis. Using these values
     it will be possible to query for RockSampleAnalysis records containing a specific kind of analysis. This list is
     fixed and governed by OSDU._
5. **Seismic Domain**
   * Improved interoperability by new FIXED governance reference value type and list:
     1. [SeismicPhase](./reference-data/SeismicPhase.1.0.0.md), and
     2. [SeismicPolarity](./reference-data/SeismicPolarity.1.0.0.md), which are used by a revised
     3. [osdu:wks:work-product-component--SeismicTraceData:1.3.0](./work-product-component/SeismicTraceData.1.3.0.md) with new reference value relationships. [Migration details here](../Guides/MigrationGuides/M14/SeismicTraceData.1.2.0.md).
     4. [osdu:wks:work-product-component--SeismicTraceData:1.0.0](./work-product-component/SeismicTraceData.1.0.0.md) was **_updated_** to meet the requirements of the indexer that changes to `x-osdu-indexing` are considered breaking changes. Unfortunately, the ProcessingParameter array was declared to be indexed as flattened structure, while in version 1.1.0 and higher the ProcessingParameter array is indexed just as object and not accessible via search queries. The 1.0.0 version is not changed in existing environments because of the `PUBLISHED` status. New environments will bootstrap the corrected version.
   * Additional two reference values for [SeismicTraceSortOrder](./reference-data/SeismicTraceSortOrder.1.0.0.md) to support Crossline and Inline sort order for completeness.
6. **WellCompletions**<br>
   _PerforationIntervals_ (M13) are now 'connected' to the surrounding reservoir via **_WellboreOpening_** and
   inside the wellbore to the **_IsolatedInterval_**. The usage of the new types is explained in
   the [WorkedExamples/WellCompletions](../Examples/WorkedExamples/WellCompletions/README.md). The new types are:
    1. [`osdu:wks:master-data--IsolatedInterval:1.0.0`](../E-R/master-data/IsolatedInterval.1.0.0.md) _A
       hydraulic/pressure isolated interval in one or more Wellbores that functions to produce or inject fluids. The
       isolated interval must be capable of isolating a fluid flow for continuous measurement._
    2. [`osdu:wks:master-data--WellboreOpening:1.0.0`](../E-R/master-data/WellboreOpening.1.0.0.md) _A measured depth
       range within a Wellbore that is constructed to put the Wellbore annulus in contact with one or more stratigraphic
       zones for the purpose of injection, production or service. WellboreOpening interval ranges are always
       stratigraphically aligned, regardless of type._
    3. **_Experimental, preliminary_** [`osdu:wks:master-data--Reservoir:0.0.0`](../E-R/master-data/Reservoir.0.0.0.md)
       for the purpose of defining a "Reservoir" relationship target for `WellboreOpening`. This version 0.0.0 is
       expected to undergo potentially breaking changes until the first revision is published (Schema status
       DEVELOPMENT).
    4. **_Experimental,
       preliminary_** [`osdu:wks:master-data--ReservoirSegment:0.0.0`](../E-R/master-data/ReservoirSegment.0.0.0.md)
       for the purpose of defining a "ReservoirSegment" relationship target for `WellboreOpening`. This version 0.0.0 is
       expected to undergo potentially breaking changes until the first revision is published (Schema status
       DEVELOPMENT).
    5. [`osdu:wks:reference-data--IsolatedIntervalType:1.0.0`](../E-R/reference-data/IsolatedIntervalType.1.0.0.md)
       _The classification of an IsolatedInterval (aka. Completion). Values are CasedHole.FullString,
       CaseHole.ProductionLiner and OpenHole._
    6. [`osdu:wks:reference-data--WellboreOpeningStateType:1.0.0`](../E-R/reference-data/WellboreOpeningStateType.1.0.0.md)
       _Wellbore Opening State Type describes the physical state history of the Wellbore Opening that is significant for
       monitoring the completion and inform regulators and/or business stakeholders. Values are Open, Closed and
       Squeezed._
7. **Well Execution**
   1. New  [`osdu:wks:master-data--WellActivity:1.0.0`](./master-data/WellActivity.1.0.0.md) _A Well Activity is a operation performed on a well to accomplish a predetermined objective. This may be as short as a few hours in duration, or may last several days, weeks or even months. It will have one or more associated daily Operations Reports, and may have other associated data as well._
   2. Revised [`osdu:wks:master-data--OperationsReport:1.1.0`](./master-data/OperationsReport.1.1.0.md) _A standard report of all drilling, completion or well work events conducted on a well during a given period, usually a 24-hour day._ [Migration information](../Guides/MigrationGuides/M14/OperationsReport.1.0.0.md).
   3. Revised [`osdu:wks:master-data--ActivityPlan:1.1.0`](./master-data/ActivityPlan.1.1.0.md) _Information about a series of planned activities._ [Migration information](../Guides/MigrationGuides/M14/ActivityPlan.1.0.0.md).
   4. New Reference Value Types:
      1. [`osdu:wks:reference-data--WellActivityType:1.0.0`](./reference-data/WellActivityType.1.0.0.md)
      2. [`osdu:wks:reference-data--WellheadConnection:1.0.0`](./reference-data/WellheadConnection.1.0.0.md)
      3. [`osdu:wks:reference-data--WellTechnologyApplied:1.0.0`](./reference-data/WellTechnologyApplied.1.0.0.md)
8. **Patch Changes in Well Domain**
   1. **WellboreMarkerSet** patch: [`osdu:wks:work-product-component--WellboreMarkerSet:1.2.1`](./work-product-component/WellboreMarkerSet.1.2.1.md) was patched with description string (`data.Markers[].Missing`), which was previously absent. In M14 v0.17.0 this schema contained breaking changes, which have been fixed in v0.17.1.
   2. **Wellbore** patch: the duplicate `data.WellboreTrajectoryTypeID` is deprecated in [`osdu:wks:master-data--Wellbore:1.1.1`](./master-data/Wellbore.1.1.1.md). Only the original `data.TrajectoryTypeID` (now with the PPDM description) should be used.



# Milestone M15 Tag v0.18.1

Detailed report of changes _after_ [2022-09-23](./_ChangeReports/ChangeReport-2022-09-23.md).

The E-R diagrams for all the entity reports have been revised and split into two separate views:

1. Given an entity or schema fragment, provide an **_Outgoing Relationships View_** focussing on the entities the entity
   relates to. Reference-data relationships are grouped into a single block.
2. Given an entity or schema fragment, provide a **_Referenced-by View_** focussing on the entities using/referencing
   the entity/fragment in context. The using entities are organized by group-type with the property names holding the
   references listed in the diagram.

Changes to entity schemas:
1. **Reference Value Changes/Updates**
    1. [`osdu:wks:reference-data--BitType:1.0.1`](./reference-data/BitType.1.0.1.md)
       schema patch to update the entity type description to
       match PPDM's definition. PPDM reference values are also added, earlier OSDU values are deprecated with
       instructions to replacements in the
       respective [migration guide](../Guides/MigrationGuides/M15/BitType.1.0.1.md).
       Migration is voluntary unless PPDM compliance is required.
    2. [`osdu:wks:reference-data--SeismicEnergySourceType:1.0.1`](./reference-data/SeismicEnergySourceType.1.0.1.md)
       schema patch to update the entity type description to match PPDM's definition and the governance mode is changed
       to OPEN. New, refined PPDM reference values are also added, earlier OSDU values are deprecated
       with instructions to replacements in the
       respective [migration guide](../Guides/MigrationGuides/M15/SeismicEnergySourceType.1.0.0.md).
       Migration is voluntary unless PPDM compliance is required.
    3. [`osdu:wks:reference-data--VerticalMeasurmentPath:1.0.1`](./reference-data/VerticalMeasurementPath.1.0.1.md)
       schema patch to update the entity type description to match PPDM's definition. PPDM standard reference values are
       added, earlier OSDU values are deprecated with instructions to replacements in the
       respective [migration guide](../Guides/MigrationGuides/M15/VerticalMeasurementPath.1.0.0.md).
       Migration is voluntary unless PPDM compliance is required.
    4. [`osdu:wks:reference-data--AdditiveType:1.0.1`](./reference-data/AdditiveType.1.0.1.md) has been patched to take
       the PPDM definition of the reference list as description. The list is governed by PPDM and is changed to OPEN
       governance. The previously used reference values were considered a mixture of types and roles. As a consequence,
       a new PPDM governed reference list AdditiveRole has been prepared. The upgrade instructions are provided
       in [this migration guide](../Guides/MigrationGuides/M15/AdditiveType.1.0.0.md).
    5. New [`osdu:wks:reference-data--AddditiveRole:1.0.0`](./reference-data/AdditiveRole.1.0.0.md) was added containing
       the role specific values. The list is OPEN governance by PPDM.
    6. The reference value list content
       of [`osdu:wks:reference-data--DrillingReasonType:1.0.0`](./reference-data/DrillingReasonType.1.0.0.md)
       has been deprecated. The codes are transferred to the new
       LaheeClass. [Upgrade information](../Guides/MigrationGuides/M15/DrillingReasonType.1.0.0.md).
    7. New [`osdu:wks:reference-data--LaheeClass:1.0.0`](./reference-data/LaheeClass.1.0.0.md):
       _A traditional, commonly accepted, scheme to categorize wells by the general degree of risk assumed by the
       operator at the time of drilling._ This list replaces DrillingReasonType.
    8. [`osdu:wks:reference-data--TubularAssemblyStatusType:1.0.0`](./reference-data/TubularAssemblyStatusType.1.0.0.md)
       contained by accident a copy of the `TubularAssemblyType` values. The TubularAssemblyStatusType values have been
       reduced to the three values `Planned`, `Installed` and `Pulled`.
2. **External data Sources**
    1. [`osdu:wks:master-data--ConnectedSourceDataJob:1.2.0`](./master-data/ConnectedSourceDataJob.1.2.0.md) got
       augmented by additional properties compared to the previous version 1.1.0. Detailed migration notes explaining
       the changes are provided [here](../Guides/MigrationGuides/M15/ConnectedSourceDataJob.1.1.0.md).
3. **Well Delivery**
    1. [`osdu:wks:master-data--PlannedCementJob:1.1.0`](./master-data/PlannedCementJob.1.1.0.md) has been created with
       an additional `AdditiveRoleID` referring to the new
       [`osdu:wks:reference-data--AddditiveRole:1.0.0`](./reference-data/AdditiveRole.1.0.0.md).
    2. **DrillingReasons, LaheeClass** usage<br>
       Effectively, the DrillingReasonType hs been deprecated and superseded by a new type, LaheeClass. LaheeClass has
       the same codes as DrillingReasonType and a few new codes. As a consequence, Wellbore:1.2.0 is created, including
       the schema fragment with the new LaheeClassID reference.
        1. [`osdu:wks:AbstractWellboreDrillingReason:1.1.0`](./abstract/AbstractWellboreDrillingReason.1.1.0.md)
           got `DrillingReasonTypeID` deprecated and superseded by the new `LaheeClassID`. `Remarks` were also added.
        2. [`osdu:wks:master-data--Wellbore:1.2.0`](./master-data/Wellbore.1.2.0.md) was created to
           include `AbstractWellboreDrillingReason:1.1.0`; this makes the LaheeClassID property available. In the same
           revision, `AbstractFacility:1.1.0` is included making the Remark string in `AbstractFacilityEvent:1.1.0`,
           `AbstractFacilityOperator:1.1.0` and `AbstractFacilityState:1.1.0` available.
    3. **OperationsReport** with value type corrections<br>
       Updated minor version [`osdu-wks-master-data--OperationsReport:1.2.0`](./master-data/OperationsReport.1.2.0.md)
       (non-breaking) enabling the migration of three string properties to number properties. The number properties have
       new property names. Migration instructions and a detailed overview of the changes are given in the
       [M15 migration guides](../Guides/MigrationGuides/M15/OperationsReport.1.1.0.md).
    4. **HoleSection**, augmented<br>
       A VerticalMeasurement was added to [`osdu-wks-master-data--HoleSection:1.1.0`](./master-data/HoleSection.1.1.0.md)
       to provide a firm zero-depth point.
4. **Seismic Domain**
   1. A new [`osdu:wks:reference-data--SEGY-HeaderMappingTemplate:1.0.0`](./reference-data/SEGY-HeaderMappingTemplate.1.0.0.md)
      is added to enable definitions of frequently used header parameter settings for SEG-Y file parsing. The
      template reuses the [AbstractVectorHeaderMapping](./abstract/AbstractVectorHeaderMapping.1.0.0.md), which is
      included in [dataset--FileCollection.SEGY](./dataset/FileCollection.SEGY.1.0.0.md). The
      [worked example](../Examples/WorkedExamples/SeismicLoadingManifests/README.md) has been
      extended to cover the usage of this reference value type.
   2. The recommended usage for BinGrid has been clarified. [AbstractBinGrid:1.1.0](./abstract/AbstractBinGrid.1.1.0.md)
      captures these new usage. The improved bin grid definition is included by new schema versions of:
      1. [`osdu:wks:work-product-component--GeoReferencedImage:1.1.0`](./work-product-component/GeoReferencedImage.1.1.0.md)
      2. [`osdu:wks:work-product-component--SeismicBinGrid:1.1.0`](./work-product-component/SeismicBinGrid.1.1.0.md)
5. **Facilities**<br>
   AbstractFacility includes a number of Facility-specific schema fragments, which carry status, event and operator
   history records. These fragments did not contain a free text `Remark` string capturing additional context. In M15
   `Remark` strings are added. This causes a number if incremental versions for the consuming entity types:
   1. [`osdu:wks:AbstractFacilityEvent:1.1.0`](./abstract/AbstractFacilityEvent.1.1.0.md) with added `Remark` string.
   2. [`osdu:wks:AbstractFacilityOperator:1.1.0`](./abstract/AbstractFacilityOperator.1.1.0.md) with added `Remark` string.
   3. [`osdu:wks:AbstractFacilityState:1.1.0`](./abstract/AbstractFacilityState.1.1.0.md) with added `Remark` string.
   4. [`osdu:wks:AbstractFacility:1.1.0`](./abstract/AbstractFacility.1.1.0.md) including the 1.1.0 fragments from 1. to 3.
   5. [`osdu:wks:master-data--Rig:1.1.0`](./master-data/Rig.1.1.0.md) including AbstractFacility:1.1.0.
   6. [`osdu:wks:master-data--StorageFacility:1.1.0`](./master-data/StorageFacility.1.1.0.md) including AbstractFacility:1.1.0.
   7. [`osdu:wks:master-data--Well:1.2.0`](./master-data/Well.1.2.0.md) including AbstractFacility:1.1.0.
6. **Schema and Reference Value Upgrades**<br>
   In preparation for the schema and reference-value upgrade 'tool' or 'service', Data Definitions paved the way by
   adding reference value types, which can hold the upgrade instructions for records (structural changes) and reference
   value upgrades (reference-value relationship changes). Default resources are generated by OSDU Data Definitions but
   can be augmented by operators 'injecting contextual knowledge'. Thus, the reference value lists are declared under
   LOCAL governance.<br>
   Worked examples are presented in [Examples/WorkedExamples/Upgrades](../Examples/WorkedExamples/Upgrades/README.md).
   <br>The following types are introduced:
   1. Schema Upgrade Support:
      1. [`osdu:wks:reference-data--SchemaUpgradeSpecification:1.0.0`](./reference-data/SchemaUpgradeSpecification.1.0.0.md)
         the reference value list holding the JOLT operations list. Default resources are generated during schema
         generation and located in this [sub-folder tree SchemaUpgradeResources](../SchemaUpgradeResources). By
         convention, the reference-data record gets the target schema kind associated as record id.
      2. [`osdu:wks:reference-data--SchemaUpgradeChain:1.0.0`](./reference-data/SchemaUpgradeChain.1.0.0.md) allows to
         figure out which kinds can be upgraded to a target kind since there can be chains.
   2. Reference Value Upgrade Support:
      1. [`osdu:wks:reference-data--ReferenceValueUpgradeLookUp:1.0.0`](./reference-data/ReferenceValueUpgradeLookUp.1.0.0.md)
         provides reference-data type usage information and look-up tables for deprecated values to be superseded by.
         The main schema component of this reference-data type is :
      2. [`osdu:wks:AbstractReferenceValueUpgrade:1.0.0`](./abstract/AbstractReferenceValueUpgrade.1.0.0.md) documenting
         the reference-value upgrade usages and value look-up tables (deprecated to superseded by).
      3. [`osdu:wks:reference-data--DiscoverabilityBySearch:1.0.0`](./reference-data/DiscoverabilityBySearch.1.0.0.md)
         is a new, FIXED reference list enumerating the discoverability of a given property in the UsingKinds of
         reference-data--ReferenceValueUpgradeLookUp.

# Milestone M16 Tag v0.19.0

Detailed report of changes _after_ [2022-11-09](./_ChangeReports/ChangeReport-2022-11-09.md).

Changes to entity schemas:

1. **Reference Value Changes/Updates**
    1. [`osdu:wks:reference-data--ConventionalCoreType:1.0.1`](./reference-data/ConventionalCoreType.1.0.1.md): PPDM has taken over
       governance for this reference value list. The description has been improved and a revised reference value list
       has been published. Deprecation information is available
       in [this migration note](../Guides/MigrationGuides/M16/ConventionalCoreType.1.0.0.md).
    2. [`osdu:wks:reference-data--MarkerType:1.0.1`](./reference-data/MarkerType.1.0.1.md): PPDM has taken over
       governance for this reference value list. The description has been improved and a revised reference value list
       has been published. Deprecation information is available
       in [this migration note](../Guides/MigrationGuides/M16/MarkerType.1.0.0.md).
    3. [`osdu:wks:reference-data--VelocityAnalysisMethod:1.0.1`](./reference-data/VelocityAnalysisMethod.1.0.1.md): PPDM
       has taken over governance for this value list. The description has been improved and the reference value
       list revised. One value has been
       deprecated. [Details in the migration guide](../Guides/MigrationGuides/M16/VelocityAnalysisMethod.1.0.0.md).
    4. CRS_CT, consisting of CoordinateTransformation and CoordinateReferenceSystem sub-catalogs have been updated to
       IOGP version 10.081 dated
       2023-01-17. [Details are listed here](../ReferenceValues/ChangeLogs/M16/ChangesAfter-2022-11-09.md). No schema
       changes, content changes only.
2. **Connected Source/External Data Services**
    1. New [`osdu:wks:reference-data--ExternalReferenceValueMapping:1.0.0`](./reference-data/ExternalReferenceValueMapping.1.0.0.md)
       enabling re-usable reference value look-ups, scoped by [ExternalCatalogNamespace](./reference-data/ExternalCatalogNamespace.1.0.0.md),
       which can be used both in context of EDS and general ingestion use cases. This mechanism supersedes
       `data.ReferenceValueMappings` in [ConnectedSourceRegistryEntry](./master-data/ConnectedSourceRegistryEntry.1.1.0.md).
    2. [`osdu:wks:master-data--ConnectedSourceDataJob:1.3.0`](./master-data/ConnectedSourceDataJob.1.3.0.md) includes
       now [AbstractProjectActivity:1.1.0](./abstract/AbstractProjectActivity.1.1.0.md) for dynamic extensions and
       governance via ActivityTemplate, see [note](../Guides/MigrationGuides/M16/ConnectedSourceDataJob.1.2.0.md).
    3. [`osdu:wks:master-data--ConnectedSourceRegistryEntry:1.2.0`](./master-data/ConnectedSourceRegistryEntry.1.2.0.md)
       includes now
       [AbstractProjectActivity:1.1.0](./abstract/AbstractProjectActivity.1.1.0.md) for dynamic extensions and
       governance via ActivityTemplate, see [note](../Guides/MigrationGuides/M16/ConnectedSourceRegistryEntry.1.1.0.md).
3. **Earth Modelling/Reservoir**
    1. New work-product-component types:
        1. [`osdu:wks:work-product-component--FluidBoundaryInterpretation:1.0.0`](work-product-component/FluidBoundaryInterpretation.1.0.0.md)
           _FluidBoundary information associated to Fluid boundary-related objects  (planes, triangulated surfaces)._
        2. [`osdu:wks:work-product-component--SealedVolumeFramework:1.0.0`](work-product-component/SealedVolumeFramework.1.0.0.md)
           _Sealed volume model representations associated to geometric elements such as faults, horizons, and
           intrusions on a scale of meters to kilometers._
    2. Reference values for:
        1. [`osdu:wks:reference-data--FluidContactType:1.0.0`](reference-data/FluidContactType.1.0.0.md) _Describes the
           kind of contact of this boundary._
4. **Rock Image**
    1. New [`osdu:wks:work-product-component--RockImage:1.0.0`](./work-product-component/RockImage.1.0.0.md): An image
       taken of a rock sample such as a core, sidewall core or thin section slide. An image could be a photograph, scan,
       etc., representing a visual representation of the rock sample. <br>Worked examples
       are [provided](../Examples/WorkedExamples/RockImage/README.md).<br>RockImage refers to the following new
       reference-data types:
    2. [`osdu:wks:reference-data--ImageLightingCondition:1.0.0`](./reference-data/ImageLightingCondition.1.0.0.md) The
       type of lighting conditions captured in the image.
    3. [`osdu:wks:reference-data--RockImageType:1.0.0`](./reference-data/RockImageType.1.0.0.md) The type of image taken
       of a rock sample. For example a photograph or CT image.
5. **Formation Integrity Test (FIT/LOT)**
    1. A new [`osdu:wks:work-product-component--FormationIntegrityTest:1.0.0`](./work-product-component/FormationIntegrityTest.1.0.0.md)
       has been added: _A downhole pressure test performed in open hole to measure formation strength._<br>
       The new type uses new reference value catalogs:
        1. [FormationIntegritySurfacePressureDataSource.1.0.0](reference-data/FormationIntegritySurfacePressureDataSource.1.0.0.md)
           &mdash;_The measurement source for Formation Integrity Surface Pressure readings._
        2. [FormationIntegrityTestResult.1.0.0](reference-data/FormationIntegrityTestResult.1.0.0.md)&mdash;_The set of
           outcome types from a completed Formation Integrity Test._
        3. [FormationIntegrityTestType.1.0.0](reference-data/FormationIntegrityTestType.1.0.0.md)&mdash;_The list of
           different types of Formation Integrity Tests that can be performed._
        4. [FormationPressureTestType.1.0.0](reference-data/FormationPressureTestType.1.0.0.md)&mdash;_FIT, LOT, XLOT
           etc. Proposed reference values: Formation Integrity Test, Leak Off Test, Extended Leak Off Test_
        5. [MudBaseType.1.0.0](reference-data/MudBaseType.1.0.0.md)&mdash;_The base fluid type of the Mud/Drilling Fluid
           in well at time of the Formation Integrity test._
6. **Well Activity (Well Execution)**
    1. [osdu:wks-master-data--WellActivity:1.1.0](master-data/WellActivity.1.1.0.md) is extended by an array of
       RigAssignments. See also [migration notes](../Guides/MigrationGuides/M16/WellActivity.1.0.0.md).
7. **Wellbore**
    1. [`osdu:wks:master-data--Wellbore:1.3.0`](master-data/Wellbore.1.3.0.md) is extended by a `WellboreReasonID`, an
       informal `FormationNameAtTotalDepth` and an array of `WellboreCosts[]`. Details are listed in
       the [migration notes](../Guides/MigrationGuides/M16/Wellbore.1.2.0.md). The WellboreReasonID refers to a new
       reference value list:
    2. [`osdu:wks:reference-data--WellboreReason:1.0.0`](reference-data/WellboreReason.1.0.0.md)
       with [change notes](../ReferenceValues/ChangeLogs/M16/README.md#wellborereason100). The catalog content is
       subject to change and reviewed by PPDM.


# Milestone M17 Tag v0.20.0

Detailed report of changes _after_ [2023-01-27](./_ChangeReports/ChangeReport-2023-01-27.md).

Changes to entity schemas:

1. **Extensions to work-product-component entities**<br>
   All work-product-component group-type
   entities ([see the list of work-product-component entities impacted](../Guides/MigrationGuides/M17/README.md#work-product-component-changes))
   include [AbstractWPCGroupType](./abstract/AbstractWPCGroupType.1.1.0.md), which has been subject to the following
   extensions:
    1. New `DDMSDatasets[]` property to record 'optimized content' in addition to existing 'original
       content' (`Datasets[]`) and derived artefacts (Artefacts[]). Details are explained in
       the [Schema Usage Guide](../Guides/Chapters/02-GroupType.md#241-content-references).
    2. New `NameAliases[]` referring to [AbstractAliasNames](abstract/AbstractAliasNames.1.0.0.md), adding the same
       support for alias names as for all master-data.
    3. Including the extended version of [AbstractTechnicalAssurance](./abstract/AbstractTechnicalAssurance.1.1.0.md).
2. **Reference Value Changes/Updates**<br>
    1. The following lists have been places under PPDM governance with changes to the description, new reference values
       and deprecations of values previously introduced by OSDU.
        1. [Migration guide for `osdu:wks:reference-data--CorePreservationType:1.0.1`](../Guides/MigrationGuides/M17/CorePreservationType.1.0.0.md)
        2. [Migration guide for `osdu:wks:reference-data--ImageLightingCondition:1.0.1`](../Guides/MigrationGuides/M17/ImageLightingCondition.1.0.0.md)
        3. [Migration guide for `osdu:wks:reference-data--SeismicFaultType:1.0.1`](../Guides/MigrationGuides/M17/SeismicFaultType.1.0.0.md)
        4. [Migration guide for `osdu:wks:reference-data--SeismicHorizonType:1.0.1`](../Guides/MigrationGuides/M17/SeismicHorizonType.1.0.0.md)
        5. [Migration guide for `osdu:wks:reference-data--SidewallCoreType:1.0.1`](../Guides/MigrationGuides/M17/SidewallCoreType.1.0.0.md)
        6. [Migration guide for `osdu:wks:reference-data--VelocityDirectionType:1.0.1`](../Guides/MigrationGuides/M17/VelocityDirectionType.1.0.0.md)
    2. New [`osdu:wks:reference-data--WellboreOpeningType:1.0.0`](./reference-data/WellboreOpeningType.1.0.0.md) with
       the [following values](../ReferenceValues/ChangeLogs/M17/README.md#wellboreopeningtype100) used by the latest
       version of [WellboreOpening:1.1.0](./master-data/WellboreOpening.1.1.0.md)
    3. New [`osdu:wks:reference-data--ConveyanceMethod:1.0.0`](./reference-data/ConveyanceMethod.1.0.0.md) used by
       [osdu:wks:work-product-component--WellLog:1.3.0](./work-product-component/WellLog.1.3.0.md).
    4. New [`osdu:wks:reference-data--WellboreFluidType:1.0.0`](./reference-data/WellboreFluidType.1.0.0.md) used by
       [osdu:wks:work-product-component--WellLog:1.3.0](./work-product-component/WellLog.1.3.0.md).
    5. Governance change to Well Planning related reference value list (from FIXED &rarr: OPEN)
        1. [Migration guide for `osdu:wks:reference-data--ActivityCode:1.0.1`](../Guides/MigrationGuides/M17/ActivityCode.1.0.0.md)
        2. [Migration guide for `osdu:wks:reference-data--FluidRheologicalModelType:1.0.1`](../Guides/MigrationGuides/M17/FluidRheologicalModelType.1.0.0.md)
        3. [Migration guide for `osdu:wks:reference-data--FluidType:1.0.1`](../Guides/MigrationGuides/M17/FluidType.1.0.0.md)
        4. [Migration guide for `osdu:wks:reference-data--PlugType:1.0.1`](../Guides/MigrationGuides/M17/PlugType.1.0.0.md)
        5. [Migration guide for `osdu:wks:reference-data--RiskCategory:1.0.1`](../Guides/MigrationGuides/M17/RiskCategory.1.0.0.md)
        6. [Migration guide for `osdu:wks:reference-data--RiskDiscipline:1.0.1`](../Guides/MigrationGuides/M17/RiskDiscipline.1.0.0.md)
        7. [Migration guide for `osdu:wks:reference-data--RiskHierarchyLevel:1.0.1`](../Guides/MigrationGuides/M17/RiskHierarchyLevel.1.0.0.md)
        8. [Migration guide for `osdu:wks:reference-data--RiskSubCategory:1.0.1`](../Guides/MigrationGuides/M17/RiskSubCategory.1.0.0.md)
3. **New Schema Versions**
    1. [osdu:wks:master-data--WellboreOpening:1.1.0](./master-data/WellboreOpening.1.1.0.md) now offers a
       property `WellboreOpeningType` to classify the opening using the
       [`osdu:wks:reference-data--WellboreOpeningType:1.0.0`](./reference-data/WellboreOpeningType.1.0.0.md). <br>
       &rarr; [Migration guide for `osdu:wks:reference-data--WellboreOpening:1.1.0`](../Guides/MigrationGuides/M17/WellboreOpening.1.0.0.md)
4. **Seismic Domain**<br>
   Support for field data was added:
    1. New [`osdu:wks:dataset--FileCollection.SEGD:1.0.0`](./dataset/FileCollection.SEGD.1.0.0.md), a sibling to
       osdu:wks:dataset--FileCollection.SEGY:1.0.0 for the seismic field data content.
    2. New [`osdu:wks:work-product-component--SeismicAcquisitionDocuments:1.0.0`](./work-product-component/SeismicAcquisitionDocuments.1.0.0.md)
    collecting all acquisition related documents and datasets with the
    3. new [`osdu:wks:work-product-component--SeismicFieldTraceData:1.0.0`](./work-product-component/SeismicFieldTraceData.1.0.0.md),
       representing the business object for the field data.
       The type is modelled similar to the SeismicTraceData, however as a separate type to avoid mixing with the
       processed data.
5. **Well Domain**
    1. Extensions to [`osdu:wks:master-data--HoleSection:1.2.0`](./master-data/HoleSection.1.2.0.md),
       see [migration guide](../Guides/MigrationGuides/M17/HoleSection.1.1.0.md).
    2. Extensions to [`osdu:wks:master-data--SurveyProgram:1.1.0`](./master-data/SurveyProgram.1.1.0.md) allowing survey
       sections to refer to different Wellbores and WellboreTrajectories.
       See [migration guide](../Guides/MigrationGuides/M17/SurveyProgram.1.0.0.md) for details.
    3. Extensions
       to [`osdu:wks:work-product-component--TubularAssembly:1.1.0`](./work-product-component/TubularAssembly.1.1.0.md)
       with an explicit VerticalMeasurement structure as in other wellbore related entities.
       [Migration guide](../Guides/MigrationGuides/M17/TubularAssembly.1.0.0.md).
    4. Extensions
       to [`osdu:wks:work-product-component--WellboreTrajectory:1.2.0`](./work-product-component/WellboreTrajectory.1.2.0.md)
       adding summary information. See [migration guide](../Guides/MigrationGuides/M17/WellboreTrajectory.1.1.0.md).
    5. Extensions to [`osdu:wks:work-product-component--WellLog:1.3.0`](./work-product-component/WellLog.1.3.0.md) to
       disclose mud/fluid and conveyance method during
       logging. [Migration guide for WellLog:1.3.0](../Guides/MigrationGuides/M17/WellLog.1.2.0.md).

# Milestone M18 Tag v0.21.0

Detailed report of changes _after_ [2023-03-17](./_ChangeReports/ChangeReport-2023-03-17.md).

1. **Seismic Domain**<br>
   New schemas for statistical artefacts associated to seismic data:
    1. [`osdu:wks:dataset--File.SeismicHistogram:1.0.0`](./dataset/File.SeismicHistogram.1.0.0.md) as dedicated dataset
       (`ArtefactRole:ContentMetadata`) for histograms, which received their own content schema due to the lack of an
       industry standard:
    2. [`osdu:wks:content--SeismicHistogram:1.0.0`](./content/SeismicHistogram.1.0.0.md) - the content schema.
    3. Separate datasets for legacy tape formats SEGA and SEGB:
        1. [`osdu:wks:dataset--FileCollection.SEGA:1.0.0`](./dataset/FileCollection.SEGA.1.0.0.md)
        2. [`osdu:wks:dataset--FileCollection.SEGB:1.0.0`](./dataset/FileCollection.SEGB.1.0.0.md)
2. **Activity**<br>
   Activity parameter lacked a specification for Boolean values. This has been added
   to [`osdu:wks:AbstractActivityParameter:1.1.0`](./abstract/AbstractActivityParameter.1.1.0.md), which is now included
   by
    1. [`osdu:wks:AbstractWPCActivity:1.2.0`](./abstract/AbstractWPCActivity.1.2.0.md), and
    2. [`osdu:wks:AbstractProjectActivity:1.2.0`](./abstract/AbstractProjectActivity.1.2.0.md)
    3. The [`osdu:wks:work-product-component--Activity:1.3.0`](./work-product-component/Activity.1.3.0.md) refers now to
       the latest AbstractProjectActivity. ([Detailed changes for Activity](../Guides/MigrationGuides/M18/Activity.1.2.0.md))
    4. master-data entities referring to AbstractProjectActivity are **_not_** updated in M18; these changes will be
       combined with other updates.
3. **Well Delivery**
    1. New [`osdu:wks:work-product-component--TubularExternalComponent:1.0.0`](./work-product-component/TubularExternalComponent.1.0.0.md)
       supporting external components, also known as jewellery. The new type refers to three new reference value lists, see below.
    2. Updated [`osdu:wks:work-product-component--TubularAssembly:1.2.0`]()
       with an array of historical TubularAssemblyStates in addition to the current TubularAssemblyStatus.
    3. Correction of [`osdu:wks:master-data--OperationsReport:1.3.0`](./master-data/OperationsReport.1.3.0.md),
       see [migration information](../Guides/MigrationGuides/M18/OperationsReport.1.2.0.md) for details.
4. **Environmental Monitoring**<br>
   New work-product-component [`osdu:wks:work-product-component--SoilGasMonitoring:1.0.0`](./work-product-component/SoilGasMonitoring.1.0.0.md)
   _a type of environmental monitoring. Environment monitoring consists of tools, techniques and processes designed to
   observe an environment and characterise its quality for the purpose of accurately quantifying the impact an activity
   has on an environment. Other environmental monitoring types or techniques include air, water, contamination and
   erosion monitoring. And data is typically comprised of baseline and subsequent temporal data sets._ The new type
   refers to three new reference value lists, see below.
5. **Reference Data**
    1. **PPDM** takes over governance for the following reference value lists by adjusting the list description and the
       correction/augmentation of values:
        1. [`osdu:wks:reference-data--GrainDensityMeasurementType:1.0.1`](./reference-data/GrainDensityMeasurementType.1.0.1.md),
           detailed [list of changes here](../Guides/MigrationGuides/M18/GrainDensityMeasurementType.1.0.0.md).
        2. [`osdu:wks:reference-data--PerforationGunPhasingType:1.0.1`](./reference-data/PerforationGunPhasingType.1.0.1.md),
           detailed [list of changes here](../Guides/MigrationGuides/M18/PerforationGunPhasingType.1.0.0.md).
        3. [`osdu:wks:reference-data--WellboreReason:1.0.1`](./reference-data/WellboreReason.1.0.1.md), the previous
           version was still under 'Authoring', which allows the removal of values not endorsed by
           PPDM. [Detailed list of changes here](../Guides/MigrationGuides/M18/WellboreReason.1.0.0.md).
        4. **Update:** [`osdu:wks:reference-data--QuantitativeAccuracyBand:1.0.0`](./reference-data/QuantitativeAccuracyBand.1.0.0.md)
           with changes to codes documented in [migration instructions](../Guides/MigrationGuides/M18/QuantitativeAccuracyBand.1.0.0.md).
    2. OSDU reference value list augmentations:
        1. [`osdu:wks:reference-data--EncodingFormatType:1.0.0`](../Guides/MigrationGuides/M18/EncodingFormatType.1.0.0.md)
           with new values for datasets previously not explicitly supported.
        2. [`osdu:wks:reference-data--ParameterKind:1.0.0`](../Guides/MigrationGuides/M18/ParameterKind.1.0.0.md) adding
           support for Boolean parameter type.
    3. Supporting index extension configurations
       ([ADR #81](https://community.opengroup.org/osdu/platform/system/indexer-service/-/issues/81)):
        1. [`osdu:wks:reference-data--IndexPropertyPathConfiguration.1.0.0`](./reference-data/IndexPropertyPathConfiguration.1.0.0.md)
           and [worked examples](../Examples/WorkedExamples/IndexExtensions/README.md). No content is currently shipped.
           Content, i.e. de-normalizations, will be defined by the consumer community.
    4. **External Data Sources**<br>
       Support for master data instance mapping by defining matching rules. This is facilitated by the new, LOCAL
       reference value
       list [`osdu:wks:reference-data--ParentMatchingRuleSets:1.0.0`](./reference-data/ParentMatchingRuleSets.1.0.0.md).
    5. Description changes to [`osdu:wks:reference-data--ValueChainStatusType:1.0.1`](./reference-data/ValueChainStatusType.1.0.1.md)
       schema and [values](../Guides/MigrationGuides/M18/ValueChainStatusType.1.0.0.md).
    6. **Environmental Monitoring**<br> introduces the following new reference value lists to support SoilGasMonitoring:
       1. [`osdu:wks:reference-data--SoilGasAnalysisType:1.0.0`](./reference-data/SoilGasAnalysisType.1.0.0.md)
          _Analytical method used by laboratory to complete soil gas analysis testing._
       2. [`osdu:wks:reference-data--SoilGasApplication:1.0.0`](./reference-data/SoilGasApplication.1.0.0.md) _The soil
          gas application or situational setting that the data is being used for or acquired within. Examples include
          carbon capture & storage, depleted oil or gas field, water reservoir, producing oil or gas, fracking, etc._
       3. [`osdu:wks:reference-data--SoilGasSamplingMethod:1.0.0`](./reference-data/SoilGasSamplingMethod.1.0.0.md)
          _Methodology detailing how the soil gas sample was acquired._
    6. Reference lists for **TubularExternalComponent**
       1. [`osdu:wks:reference-data--TubularExtCompAttachMechanism:1.0.0`](./reference-data/TubularExtCompAttachMechanism.1.0.0.md) _List of methods used to attach external components to a tubular assembly._
       2. [`osdu:wks:reference-data--TubularExtCompAttachPattern:1.0.0`](./reference-data/TubularExtCompAttachPattern.1.0.0.md) _List of external component placement patterns which describe frequency of the equipment being installed onto the tubular assembly._
       3. [`osdu:wks:reference-data--TubularExtCompType:1.0.0`](./reference-data/TubularExtCompType.1.0.0.md) _List of tubular assembly external component (equipment) types for drilling, casing/liner and completion assemblies._
7. **New `dataset` Entities (Energistics, HDF)**<br>
    1. [`osdu:wks:dataset--File.EML:1.0.0`](./dataset/File.EML.1.0.0.md)
    2. [`osdu:wks:dataset--File.HDF5:1.0.0`](./dataset/File.HDF5.1.0.0.md)
    3. [`osdu:wks:dataset--File.PRODML:1.0.0`](./dataset/File.PRODML.1.0.0.md)
    4. [`osdu:wks:dataset--FileCollection.EPC:1.0.0`](./dataset/FileCollection.EPC.1.0.0.md)
    5. Additional reference values for `EncodingFormatType` to support `application/json`, `application/x-hdf5`
       and `application/x-epc+zip`

# Milestone M19 Tag v0.22.0

Detailed report of changes _after_ [2023-05-05](./_ChangeReports/ChangeReport-2023-05-05.md).

1. **Changes to abstract, included schema fragments**
    1. **AbstractTechnicalAssurance**<br>
       Changes in the
       [AbstractTechnicalAssurance](../Guides/MigrationGuides/M19/abstract--AbstractTechnicalAssurance.1.1.0.md)
       fragment:
        * The `Reviewers[]` array of AbstractContact was previously not searchable. With M19 this property becomes
          searchable (flattened). Existing records with populated AbstractTechnicalAssurance objects will have to be
          patched. The new fragment version is included by the new AbstractMaster and AbstractWPCGroupType versions,
          see below.
        * New `AcceptableUsage[].DataQualityID` and `UnacceptableUsage[].DataQualityID` relationships to actual
          DataQuality assessment records, the "evidence".
        * Deprecating `WorkflowUsage` &rarr; in favor of `WorkflowUsageTypeID` (naming consistency)
        * Deprecating `WorkflowPersona` &rarr; in favor of `WorkflowPersonaTypeID` (naming consistency)
        * Deprecating `QualityDataRuleSetID` &rarr; in favor of `DataQualityRuleSetID` referring to
          reference-data--DataQualityRuleSet values (new, see below).
    2. **AbstractReferencePropertyType**<br>
       [AbstractReferencePropertyType](../Guides/MigrationGuides/M19/abstract--AbstractReferencePropertyType.1.1.0.md)
       gets augmented by optional `ColumnName` and `UnitOfMeasureID` reference, which permits the definition of a unit
       context in, e.g., column base tables:
        * [AbstractColumnBasedTable](../Guides/MigrationGuides/M19/abstract--AbstractColumnBasedTable.1.0.0.md)
        * [ColumnBasedTable](../Guides/MigrationGuides/M19/work-product-component--ColumnBasedTable.1.1.0.md)
        * [WellboreIntervalSet](../Guides/MigrationGuides/M19/work-product-component--WellboreIntervalSet.1.1.0.md)
2. **Extensions to master-data entities** <br>
   [AbstractMaster:1.2.0](abstract/AbstractMaster.1.2.0.md) is included by **_all_** master-data schemas. Changes are
   listed [here](../Guides/MigrationGuides/M19/abstract--AbstractMaster.1.1.0.md). This, in turn,
   includes the new `AbstractTechnicalAssurance:1.2.0`, which achieves parity with work-product-component
   entities. The links to all changes master-data are available in
   the [migration guide](../Guides/MigrationGuides/M19/README.md#master-data).
3. **Consumption by work-product-component entities** <br>
   [AbstractWPCGroupType:1.2.0](abstract/AbstractWPCGroupType.1.2.0.md) now includes
   [AbstractTechnicalAssurance:1.2.0](abstract/AbstractTechnicalAssurance.1.2.0.md). Detailed changes are listed
   [here](../Guides/MigrationGuides/M19/abstract--AbstractWPCGroupType.1.1.0.md).
   All work-product-component types are updated to offer the same Search behavior in regard to the Reviewers[]. More details in
   the [migration guide](../Guides/MigrationGuides/M19/README.md#work-product-component).
4. **Data Quality**<br>
   Feedback via practical use of DataQuality:1.*.* caused a major revision of the work-product-component--DataQuality.
   The amount of change justified a clean start with a breaking
   change `osdu:wks:work-product-component--DataQuality:2.0.0`. The new record captures evaluated rules and their
   assessment states, as well as the scores by quality dimension.
    * New schema documentation for [`osdu:wks:work-product-component--DataQuality:2.0.0`](./work-product-component/DataQuality.2.0.0.md)
    * Breaking changes between the latest previous version of [DataQuality](../Guides/MigrationGuides/M19/work-product-component--DataQuality.1.3.0.md).
    * New reference lists, see below.
5. **Well Domain**
    1. Numerous repairs to
       [`osdu:wks:work-product-component--FormationIntegrityTest:1.2.0`](./work-product-component/FormationIntegrityTest.1.2.0.md),
       which was originally generated with corrupt assignments for titles, descriptions, examples, etc. Fortunately the
       value types stayed unchanged. The details are summarized in
       the [list of changes](../Guides/MigrationGuides/M19/work-product-component--FormationIntegrityTest.1.1.0.md).
6. **Seismic Domain**<br>
   SeismicTraceData may be associated to multiple datasets, not only the main FileCollection via `data.Datasets[]`.
   Artefact datasets (via `data.Artefacts[]`) may have a different numerical resolution (or compression) than the
   original dataset, which is reflected in the `data.Precision.WordFormat` and `data.Precision.WordWidth`. By
   advertising the precision and, if applicable, compression information, consumers are in a position to select the
   dataset version most suitable for the intended usage.
    1. The precision has now been declared as a re-usable schema
       fragment [AbstractSeismicPrecision](abstract/AbstractSeismicPrecision.1.0.0.md).
    2. An incremental version
       of [AbstractCompressionInfo:1.1.0](../Guides/MigrationGuides/M19/abstract--AbstractCompressionInfo.1.0.0.md) has
       been extended by compressed/uncompressed byte counts.
    3. The new, incremental version
       of [dataset--FileCollection.SEGD:1.1.0](../Guides/MigrationGuides/M19/dataset--FileCollection.SEGD.1.0.0.md)
       includes [AbstractSeismicPrecision](abstract/AbstractSeismicPrecision.1.0.0.md).
    4. The new, incremental version
       of [dataset--FileCollection.SEGY:1.1.0](../Guides/MigrationGuides/M19/dataset--FileCollection.SEGY.1.0.0.md)
       includes [AbstractSeismicPrecision](abstract/AbstractSeismicPrecision.1.0.0.md).
    5. The new, incremental version
       of [dataset--FileCollection.Bluware.OpenVDS:1.1.0](../Guides/MigrationGuides/M19/dataset--FileCollection.Bluware.OpenVDS.1.0.0.md)
       includes [AbstractSeismicPrecision](abstract/AbstractSeismicPrecision.1.0.0.md),
       [AbstractCompressionInfo](../Guides/MigrationGuides/M19/abstract--AbstractCompressionInfo.1.0.0.md)
       and a few new properties.
    6. The new, incremental version
       of [dataset--FileCollection.Slb.OpenZGY:1.1.0](../Guides/MigrationGuides/M19/dataset--FileCollection.Slb.OpenZGY.1.0.0.md)
       includes [AbstractSeismicPrecision](abstract/AbstractSeismicPrecision.1.0.0.md)
       and [AbstractCompressionInfo](../Guides/MigrationGuides/M19/abstract--AbstractCompressionInfo.1.0.0.md)
7. **Reservoir Management**<br>
   The experimental Reservoir:.0.0 and ReservoirSegment:0.0.0 are finally superseded by the first version carrying
   domain specific details:
    1. [`osdu:wks:AbstractGenericReservoirUnit:1.0.0`](./abstract/AbstractGenericReservoirUnit.1.0.0.md) _This abstract
       entity gathers all the properties universally required to describe any kind of reservoir - at any level
       considered (Reservoir, Reservoir Segment,….)_ consumed by the following master-data entities:
    2. [`osdu:wks:master-data--Reservoir:1.0.0`](./master-data/Reservoir.1.0.0.md) _A reservoir is a subsurface rock formation which 1) is a volume of porous and permeable rock and 2) contains an individual and separate natural accumulation of moveable fluids that are confined by impermeable rock formations. Fluids may be produced from a reservoir and injected into a reservoir for increased recovery, storage or disposal._
    3. [`osdu:wks:osdu:wks:master-data--ReservoirSegment:1.0.0`](./master-data/ReservoirSegment.1.0.0.md) _A reservoir segment is an earth volume within a reservoir (e.g., reservoir zone, reservoir pattern, subsidence bowl, drainage region of one or more wells, etc.). Each reservoir segment is a unique and spatially non-overlapping part of a reservoir. A comprehensive set of Segments can be built with a PersistedCollection._
    4. [`osdu:wks:osdu:wks:work-product-component--InPlaceVolumes:1.0.0`](./work-product-component/ReservoirEstimatedVolumes.1.0.0.md)
    5. [`osdu:wks:osdu:wks:work-product-component--ReservoirModelScenario:1.0.0`](./work-product-component/ReservoirModelScenario.1.0.0.md)
8. **Earth Modeling**<br>
   Added an optional `MeanPossibleAge` property
   to [AbstractInterpretation](../Guides/MigrationGuides/M19/abstract--AbstractInterpretation.1.0.0.md). As a
   consequence the following 15 revised schemas include AbstractInterpretation:1.1.0:
    1. [`osdu:wks:work-product-component--AquiferInterpretation.1.2.0`](../Guides/MigrationGuides/M19/work-product-component--AquiferInterpretation.1.1.0.md)
    2. [`osdu:wks:work-product-component--EarthModelInterpretation.1.2.0`](../Guides/MigrationGuides/M19/work-product-component--EarthModelInterpretation.1.1.0.md)
    3. [`osdu:wks:work-product-component--FaultInterpretation.1.2.0`](../Guides/MigrationGuides/M19/work-product-component--FaultInterpretation.1.1.0.md)
    4. [`osdu:wks:work-product-component--FluidBoundaryInterpretation.1.2.0`](../Guides/MigrationGuides/M19/work-product-component--FluidBoundaryInterpretation.1.1.0.md)
    5. [`osdu:wks:work-product-component--GeobodyBoundaryInterpretation.1.2.0`](../Guides/MigrationGuides/M19/work-product-component--GeobodyBoundaryInterpretation.1.1.0.md)
    6. [`osdu:wks:work-product-component--GeobodyInterpretation.1.2.0`](../Guides/MigrationGuides/M19/work-product-component--GeobodyInterpretation.1.1.0.md)
    7. [`osdu:wks:work-product-component--GeologicUnitOccurrenceInterpretation.1.2.0`](../Guides/MigrationGuides/M19/work-product-component--GeologicUnitOccurrenceInterpretation.1.1.0.md)
    8. [`osdu:wks:work-product-component--HorizonInterpretation.1.2.0`](../Guides/MigrationGuides/M19/work-product-component--HorizonInterpretation.1.1.0.md)
    9. [`osdu:wks:work-product-component--ReservoirCompartmentInterpretation.1.2.0`](../Guides/MigrationGuides/M19/work-product-component--ReservoirCompartmentInterpretation.1.1.0.md)
    10. [`osdu:wks:work-product-component--RockFluidOrganizationInterpretation.1.2.0`](../Guides/MigrationGuides/M19/work-product-component--RockFluidOrganizationInterpretation.1.1.0.md)
    11. [`osdu:wks:work-product-component--RockFluidUnitInterpretation.1.2.0`](../Guides/MigrationGuides/M19/work-product-component--RockFluidUnitInterpretation.1.1.0.md)
    12. [`osdu:wks:work-product-component--StratigraphicColumnRankInterpretation.1.3.0`](../Guides/MigrationGuides/M19/work-product-component--StratigraphicColumnRankInterpretation.1.2.0.md)
    13. [`osdu:wks:work-product-component--StratigraphicUnitInterpretation.1.2.0`](../Guides/MigrationGuides/M19/work-product-component--StratigraphicUnitInterpretation.1.1.0.md)
    14. [`osdu:wks:work-product-component--StructuralOrganizationInterpretation.1.2.0`](../Guides/MigrationGuides/M19/work-product-component--StructuralOrganizationInterpretation.1.1.0.md)
    15. [`osdu:wks:work-product-component--VoidageGroupInterpretation.1.2.0`](../Guides/MigrationGuides/M19/work-product-component--VoidageGroupInterpretation.1.1.0.md)
9. **Reference Data**
     1. **PPDM** takes over governance for the following reference value lists by adjusting the list description and the
       correction/augmentation of values:
        1. [`osdu:wks:reference-data--SaturationMethodType:1.0.1`](./reference-data/SaturationMethodType.1.0.1.md),
           detailed [list of changes here](../Guides/MigrationGuides/M19/reference-data--SaturationMethodType.1.0.0.md).
        2. [`osdu:wks:reference-data--SeismicGeometryType:1.0.2`](./reference-data/SeismicGeometryType.1.0.2.md),
           detailed [list of changes here](../Guides/MigrationGuides/M19/reference-data--SeismicGeometryType.1.0.1.md).
    2. Augmented **CRS Catalog**: Projected:EPSG::26799 "NAD27 / California zone VII" and
       BoundProjected:EPSG::26799_EPSG::15851 "NAD27 * OGP-Usa Conus / California zone VII [26799,15851]".
       [Details here](../Guides/MigrationGuides/M19/reference-data--CoordinateReferenceSystem.1.1.0.md).
    3. **Data Quality**<br>Striving for consistency and in the context of the revision of
       work-product-component--DataQuality, the following deprecations and creations of new reference lists have been
       carried out:
        1. [`osdu:wks:reference-data--QualityDataRule:1.1.1`](../Guides/MigrationGuides/M19/reference-data--QualityDataRule.1.1.0.md)
           has been deprecated and superseded
           by [`osdu:wks:reference-data--DataQualityRule:1.0.0`](./reference-data/DataQualityRule.1.0.0.md) (LOCAL) with new
           examples and 'cleaned' PPDM rules, now following OSDU-style record ids.
        2. [`osdu:wks:reference-data--QualityDataRuleSet:2.0.1`](../Guides/MigrationGuides/M19/reference-data--QualityDataRuleSet.2.0.0.md)
           has been deprecated and superseded
           by [`osdu:wks:reference-data--DataQualityRuleSet:1.0.0`](./reference-data/DataQualityRuleSet.1.0.0.md) (LOCAL) with
           one example demonstrating the rule aggregation.
        3. [`osdu:wks:reference-data--DataQualityRuleStatus`](./reference-data/DataQualityRuleStatus.1.0.0.md) (FIXED) like "Active", "Inactive", "Development".
        4. [`osdu:wks:reference-data--QualityAssessmentMethod:1.0.0`](./reference-data/QualityAssessmentMethod.1.0.0.md) (LOCAL) with examples "DimensionWeightedAverageAssessment", "WeightedAverageAssessment".
        5. [`osdu:wks:reference-data--QualityAssessmentState:1.0.0`](./reference-data/QualityAssessmentState.1.0.0.md) (FIXED) with "Passed", "Failed", "Error", "Unevaluated".
    4. **Well Domain**<br>Deprecating reference value lists, which carry too generic names and replacing them by
       context-revealing names:
        1. [`osdu:wks:reference-data--ActivityType.1.0.1`](../Guides/MigrationGuides/M19/reference-data--ActivityType.1.0.0.md)
           is superseded
           by [`osdu:wks:reference-data--TubularAssemblyActivityType:1.0.0`](./reference-data/TubularAssemblyActivityType.1.0.0.md).
           The list values have been migrated. The latest version
           of [`osdu:wks:work-product-component--TubularAssembly:1.3.0`](work-product-component/TubularAssembly.1.3.0.md)
           permits relationships to the deprecated **_and_** superseded reference value
           list `TubularAssemblyActivityType`.
        2. [`osdu:wks:reference-data--SectionType.1.0.1`](../Guides/MigrationGuides/M19/reference-data--SectionType.1.0.0.md)
           is superseded
           by [`osdu:wks:reference-data--TubularSectionType.1.0.0`](./reference-data/TubularSectionType.1.0.0.md). The
           latest version
           of [`osdu:wks:work-product-component--TubularComponent:1.3.0`](work-product-component/TubularComponent.1.3.0.md)
           permits relationships to the deprecated **_and_** superseded reference value list `TubularSectionType`.
        3. **New version**
           of [`osdu:wks:reference-data--TubularComponentType.1.1.0`](./reference-data/TubularComponentType.1.1.0.md)
           with a new `SectionTypeID` property. The existing reference values have been augmented with
           TubularSectionType
           values.
    5. **Preferred Schema Version** configurations<br>
       A new reference value list
       [`osdu:wks:reference-data--PreferredSchemaVersion:1.0.0`](./reference-data/PreferredSchemaVersion.1.0.0.md) is
       made available, which allows platform owners and operators to 'control' the schema version adoption by setting
       guidelines: minimum required schema version, maximum permitted and preferred version. At the moment, there is no
       documented usage. The reference value list is under LOCAL governance, thus under owner/operator control. OSDU
       will default the list with the first and latest major schema versions. The code for the records is defined via
       the kind, stripped by the minor and patch version numbers, e.g. `osdu:wks:master-data--Wellbore:1.`. The current
       OSDU defaults are provided
       in [this manifest](../ReferenceValues/Manifests/reference-data/LOCAL/PreferredSchemaVersion.1.json).
       See also the Schema Usage Guide [Appendix D.5 Schema Version Management/Configuration](../Guides/Chapters/93-OSDU-Schemas.md#appendix-d5-schema-version-managementconfiguration)
    6. **Reservoir Management** related new reference value lists:
       1. [`osdu:wks:reference-data--ReservoirEstimatedVolumePropertyType:1.0.0`](./reference-data/ReservoirEstimatedVolumePropertyType.1.0.0.md) _The list of estimated in-place or technical recoverable volume property types. Used by ReservoirEstimatedVolume._
       2. [`osdu:wks:reference-data--ReservoirEstimatedVolumeType:1.0.0`](./reference-data/ReservoirEstimatedVolumeType.1.0.0.md) _The discriminator type to scope work-product-component--ReservoirEstimatedVolumes to either in-place or technical recoverable volume._
       3. [`osdu:wks:reference-data--ReservoirSegmentType:1.0.0`](./reference-data/ReservoirSegmentType.1.0.0.md) _List of brief reservoir segment description such as intent/purpose/use_
       4. [`osdu:wks:reference-data--ReservoirStatusType:1.0.0`](./reference-data/ReservoirStatusType.1.0.0.md) _List of reservoir status values, describing past and current state of the reservoir entity (Active / Abandoned / First Production / Discovery / First Injection)._
       5. [`osdu:wks:reference-data--ReservoirType:1.0.0`](./reference-data/ReservoirType.1.0.0.md) _The type of hydrocarbon reservoir described (Could be conventional or oil sands deposit - Could also refers to the reason: administrative reasons or for geologic definitions._


# Milestone M20 Tag v0.23.0

Detailed report of changes _after_ [2023-06-30](./_ChangeReports/ChangeReport-2023-06-30.md).

1. **Generic Domain**<br>
    1. New [`osdu:wks:master-data--UserProfile:1.0.0`](./master-data/UserProfile.1.0.0.md) taking the
       existing [AbstractContact](./abstract/AbstractContact.1.1.0.md) further, enabling standalone records, which can
       be reused and referred by other objects.
    2. Updated [`osdu:wks:master-data--Basin:1.2.0`](../Guides/MigrationGuides/M20/master-data--Basin.1.1.0.md) to
       include `EffectiveDate` and `TerminationDate` like all the other master-data entities participating
       in [AbstractGeoContext](./abstract/AbstractGeoContext.1.0.0.md).
    3. New [`osdu:wks:dataset--PhysicalMedia:1.0.0`](./dataset/PhysicalMedia.1.0.0.md) representing content, which is
       not (yet) available in digital form. Intended to be used as placeholders for on-demand retrieval from
       StorageFacility. More details in the [Schema Usage Guide](../Guides/Chapters/02-GroupType.md#233-physical-media).
2. **Seismic Domain**<br>
   Adding support for corrections of SEG-Y trace and binary header values during SEG-Y parsing. Extensions have been
   made to
    1. [AbstractVectorHeaderMapping](./abstract/AbstractVectorHeaderMapping.1.1.0.md) is augmented by two
       arrays, `TraceHeaderOverrides[]` and `BinaryHeaderOverrides[]` allowing corrections. Details are explained in
       the [worked examples SEG-Y Header Challenges](../Examples/WorkedExamples/SeismicLoadingManifests/README.md#seg-y-header-challenges).
    2. The [dataset--FileCollection.SEGY:1.2.0](./dataset/FileCollection.SEGY.1.2.0.md) has been updated to include the
       AbstractVectorHeaderMapping:1.1.0 above. An additional Boolean flag Is3D has been added to ease the parser's
       decision, which header locations to inspect. A relationship to StorageFacility allows references to physical
       storage of e.g. tapes and their tape and box labels. All changes
       are [summarised in the migration guide](../Guides/MigrationGuides/M20/dataset--FileCollection.SEGY.1.1.0.md).
3. **Well Delivery Domain**
    1. The [`osdu:wks:master-data--PlannedCementJob:1.2.0`](./master-data/PlannedCementJob.1.2.0.md) is now followed by
       an actual CementJob [`osdu:wks:work-product-component--CementJob:1.0.0`](./work-product-component/CementJob.1.0.0.md).
    2. CementJob refers to 33 new reference value lists specific to cementing:
        1. [`osdu:wks:reference-data--CementConstantGasMethod:1.0.0`](./reference-data/CementConstantGasMethod.1.0.0.md)
        2. [`osdu:wks:reference-data--CementEvalLogType:1.0.0`](./reference-data/CementEvalLogType.1.0.0.md)
        3. [`osdu:wks:reference-data--CementExcessVolCalcMethod:1.0.0`](./reference-data/CementExcessVolCalcMethod.1.0.0.md)
        4. [`osdu:wks:reference-data--CementFluidProductName:1.0.0`](./reference-data/CementFluidProductName.1.0.0.md)
        5. [`osdu:wks:reference-data--CementFluidType:1.0.0`](./reference-data/CementFluidType.1.0.0.md)
        6. [`osdu:wks:reference-data--CementGasFoamType:1.0.0`](./reference-data/CementGasFoamType.1.0.0.md)
        7. [`osdu:wks:reference-data--CementJobQuality:1.0.0`](./reference-data/CementJobQuality.1.0.0.md)
        8. [`osdu:wks:reference-data--CementMassUnitType:1.0.0`](./reference-data/CementMassUnitType.1.0.0.md)
        9. [`osdu:wks:reference-data--CementMixFluidType:1.0.0`](./reference-data/CementMixFluidType.1.0.0.md)
        10. [`osdu:wks:reference-data--CementMudType:1.0.0`](./reference-data/CementMudType.1.0.0.md)
        11. [`osdu:wks:reference-data--CementPlacementMethod:1.0.0`](./reference-data/CementPlacementMethod.1.0.0.md)
        12. [`osdu:wks:reference-data--CementPlugBaseSupportType:1.0.0`](./reference-data/CementPlugBaseSupportType.1.0.0.md)
        13. [`osdu:wks:reference-data--CementPlugStatusType:1.0.0`](./reference-data/CementPlugStatusType.1.0.0.md)
        14. [`osdu:wks:reference-data--CementPlugType:1.0.0`](./reference-data/CementPlugType.1.0.0.md)
        15. [`osdu:wks:reference-data--CementPumpEquipmentType:1.0.0`](./reference-data/CementPumpEquipmentType.1.0.0.md)
        16. [`osdu:wks:reference-data--CementPumpThroughEquipmentType:1.0.0`](./reference-data/CementPumpThroughEquipmentType.1.0.0.md)
        17. [`osdu:wks:reference-data--CementShoeTestType:1.0.0`](./reference-data/CementShoeTestType.1.0.0.md)
        18. [`osdu:wks:reference-data--CementSlurryClass:1.0.0`](./reference-data/CementSlurryClass.1.0.0.md)
        19. [`osdu:wks:reference-data--CementSlurryMixMethod:1.0.0`](./reference-data/CementSlurryMixMethod.1.0.0.md)
        20. [`osdu:wks:reference-data--CementSlurryType:1.0.0`](./reference-data/CementSlurryType.1.0.0.md)
        21. [`osdu:wks:reference-data--CementSqueezeMethod:1.0.0`](./reference-data/CementSqueezeMethod.1.0.0.md)
        22. [`osdu:wks:reference-data--CementSqueezeObjective:1.0.0`](./reference-data/CementSqueezeObjective.1.0.0.md)
        23. [`osdu:wks:reference-data--CementSqueezeType:1.0.0`](./reference-data/CementSqueezeType.1.0.0.md)
        24. [`osdu:wks:reference-data--CementStageType:1.0.0`](./reference-data/CementStageType.1.0.0.md)
        25. [`osdu:wks:reference-data--CementTOCLocateMethod:1.0.0`](./reference-data/CementTOCLocateMethod.1.0.0.md)
        26. [`osdu:wks:reference-data--CementToolType:1.0.0`](./reference-data/CementToolType.1.0.0.md)
        27. [`osdu:wks:reference-data--FluidAdditiveConcUnitOfMeasure:1.0.0`](./reference-data/FluidAdditiveConcUnitOfMeasure.1.0.0.md)
        28. [`osdu:wks:reference-data--FluidAdditiveConcentrationType:1.0.0`](./reference-data/FluidAdditiveConcentrationType.1.0.0.md)
        29. [`osdu:wks:reference-data--FluidAdditiveFormulationType:1.0.0`](./reference-data/FluidAdditiveFormulationType.1.0.0.md)
        30. [`osdu:wks:reference-data--FluidAdditiveName:1.0.0`](./reference-data/FluidAdditiveName.1.0.0.md)
        31. [`osdu:wks:reference-data--FluidAdditiveUnitOfMeasure:1.0.0`](./reference-data/FluidAdditiveUnitOfMeasure.1.0.0.md)
        32. [`osdu:wks:reference-data--FluidDensityMeasurementMethod:1.0.0`](./reference-data/FluidDensityMeasurementMethod.1.0.0.md)
        33. [`osdu:wks:reference-data--FluidRheometerTempDirection:1.0.0`](./reference-data/FluidRheometerTempDirection.1.0.0.md)
4. **Stratigraphy**
    1. ChronoStratigraphy - to be able to keep multiple schemes in parallel, a new
        1. [`osdu:wks:reference-data--ChronoStratigraphicScheme:1.0.0`](./reference-data/ChronoStratigraphicScheme.1.0.0.md)
           has been added with populated reference values for well-known schemes. New schema versions now refer to ChronoStratigraphicScheme for
        2. [`osdu:wks:reference-data--ChronoStratigraphy:1.1.0`](./reference-data/ChronoStratigraphy.1.1.0.md), and
        3. [`osdu:wks:reference-data--StratigraphicColumnRankUnitType:1.1.0`](./reference-data/StratigraphicColumnRankUnitType.1.1.0.md).
    2. New reference value lists in support of Biostratigraphy:
        1. [`osdu:wks:reference-data--BiostratigraphicCountMethods:1.0.0`](./reference-data/BiostratigraphicCountMethods.1.0.0.md)
        2. [`osdu:wks:reference-data--BiostratigraphicDiscipline:1.0.0`](./reference-data/BiostratigraphicDiscipline.1.0.0.md)
        3. [`osdu:wks:reference-data--BiostratigraphicEventType:1.0.0`](./reference-data/BiostratigraphicEventType.1.0.0.md)
        4. [`osdu:wks:reference-data--Biozone:1.0.0`](./reference-data/Biozone.1.0.0.md)
        5. [`osdu:wks:reference-data--FossilPreservation:1.0.0`](./reference-data/FossilPreservation.1.0.0.md)
        6. [`osdu:wks:reference-data--FossilRecovery:1.0.0`](./reference-data/FossilRecovery.1.0.0.md)
5. **Schema Fragment** (abstract)
    1. [`osdu:wks:AbstractRemark:1.0.0`](./abstract/AbstractRemark.1.0.0.md) is a re-usable fragment, which can be
       included as single object or as part of an array of remarks.
    2. Corrected descriptions
       in [AbstractWPCActivity:1.2.1](../Guides/MigrationGuides/M20/abstract--AbstractWPCActivity.1.2.0.md).
    3. The `ResourceSecurityClassification` property in [AbstractCommonResources.1.0.1](./abstract/AbstractCommonResources.1.0.1.md)
       is deprecated as it is not used by the platform core services. Instead, root properties `legal.legaltags[]` are
       evaluated by platform services.
6. **Reference Data**
    1. [`osdu:wks:reference-data--ParentMatchingRuleSets:1.1.0`](../Guides/MigrationGuides/M20/reference-data--ParentMatchingRuleSets.1.0.0.md)
       is extended with definitions how attribute values are to be replaced during successful matches.
       The [example reference values](../ReferenceValues/Manifests/reference-data/LOCAL/ParentMatchingRuleSets.1.json)
       are updated.
    2. [AliasNameType](../Guides/MigrationGuides/M20/reference-data--AliasNameType.1.0.0.md) was extended by an External
       Data Services specific value `EDSConnectedSourceIdentifier`.
    3. `ReservoirEstimatedVolumePropertyType` and `ReservoirEstimatedVolumeType` were accidentally in DEVELOPMENT state
       but meant to be published. They are now officially PUBLISHED without a change.
    4. A new value set for [`ResourceLifecycleStatus`](./reference-data/ResourceLifecycleStatus.1.0.0.md) with
       recommended usage described in
       the [Schema Usage Guide](../Guides/Chapters/06-LifecycleProperties.md#62-abstract-common-resources).
    5. All PPDM curated reference value lists have been updated to carry the AttributionAuthority "PPDM Association" (52 lists in total).
       [Details here](../Guides/MigrationGuides/M20/README.md#changes-in-attributionauthority-only).


# Milestone M21 Tag v0.24.1

Detailed report of changes _after_ [2023-08-18](./_ChangeReports/ChangeReport-2023-08-18.md).

1. **Generic Domain**
    1. [`osdu:wks:master-data--Risk:1.2.0`](./master-data/Risk.1.2.0.md) can now also relate to responsible parties by
       reference to [master-data--UserProfile](./master-data/UserProfile.1.0.0.md) in addition to the 'by value'
       inclusion of [AbstractContact](./abstract/AbstractContact.1.1.0.md). The alternative
       descriptions of contacts and UserProfiles can be justified by the different purposes of the records: the explicit
       values in the included AbstractContact describe the actual state of the contact at the time of the risk
       evaluation and the 'by reference' UserProfile can relate to the master-data record of the user; the user may move
       on to other roles and responsibilities than recorded in the AbstractContact.
    2. [`osdu:wks:reference-data--ParentMatchingRuleSets:1.2.0`](./reference-data/ParentMatchingRuleSets.1.2.0.md) is
       revised/extended in the data.MatchingRules[].Conditions[] with a new ReplaceProperty,
       [see changes](../Guides/MigrationGuides/M21/reference-data--ParentMatchingRuleSets.1.1.0.md).
    3. [`osdu:wks:reference-data--FacetRole:1.1.0`](./reference-data/FacetRole.1.1.0.md) got extended with a
       relationship to FacetType to clearly express the business rule, which FacetType the FacetRole is
       qualifying, and which values to be paired in [AbstractFacet](./abstract/AbstractFacet.1.0.0.md). The
       [reference values](../ReferenceValues/Published/FacetRole.1.xlsx) are updated with populated
       `FacetTypeID` relationships.
    4. [`osdu:wks:AbstractContactUserProfile:1.0.0`](./abstract/AbstractContactUserProfile.1.0.0.md), a convenience
       schema fragment combining 'by value' AbstractContact with a 'by reference' relationship to UserProfile.
2. **Geophysics Domain**
   1. **Gravity and Magnetics**<br>
      Initial creation of a [`osdu:wks:master-data--GravityMagneticAcquisitionSurvey:1.0.0`](./master-data/GravityMagneticAcquisitionSurvey.1.0.0.md)
      capturing the acquisition of (passive) gravity and or magnetic geophysical measurements. The surveys can be
      further classified via the following reference new value lists:
      1. [`osdu:wks:reference-data--AirborneClearanceMethod:1.0.0`](reference-data/AirborneClearanceMethod.1.0.0.md) &mdash; _The airborne survey ground clearance method, for example, constant or drape._
      2. [`osdu:wks:reference-data--AirborneInstrumentation:1.0.0`](reference-data/AirborneInstrumentation.1.0.0.md) &mdash; _The instruments or equipment used to measure the specified flying height. This can be one or several different types of equipment, for example, laser scanner, GPS, radar altimeter._
      3. [`osdu:wks:reference-data--GravityMagneticAcquisitionPlatform:1.0.0`](reference-data/GravityMagneticAcquisitionPlatform.1.0.0.md) &mdash; _The acquisition platform method for this survey, for example, airborne, marine, land, satellite, borehole, ocean bottom, UAV, etc._
      4. [`osdu:wks:reference-data--GravityMagneticDataAcquisitionType:1.0.0`](reference-data/GravityMagneticDataAcquisitionType.1.0.0.md) &mdash; _The type of gravity and magnetics geophysical data acquired in this survey, for example, gravity, magnetic, full tensor gradiometry/airborne gravity gradiometry.This could be one or several acquisition types that were acquired simultaneously in the same survey._
   2. **Seismic**<br>
      Support for seismic 2D line navigation content. This is achieved by
      1. a specialized [`osdu:wks:dataset--File.SeismicLineGeometry.1.0.0`](./dataset/File.SeismicLineGeometry.1.0.0.md),
         and
      2. a content schema [`osdu:wks:content--SeismicTraceNavigation:1.0.0`](./content/SeismicTraceNavigation.1.0.0.md),
         employing AbstractSpatialLocation with a GeoJSON property schema
      3. [`osdu:wks:AbstractGeoJson.PropertiesSeismic2DLineNavigation:1.0.0`](./abstract/AbstractGeoJson.PropertiesSeismic2DLineNavigation.1.0.0.md)
         to carry seismic trace labels.
3. **Rock and Fluid Sample Analysis**<br>
    1. Partial release of sample analysis entities, with a placeholder for a future `master-data--Sample`:
        1. [`osdu:wks:work-product-component--SamplesAnalysis:1.0.0`](./work-product-component/SamplesAnalysis.1.0.0.md)
           as the fully digital version of the analysis covering one or many samples. This work-product-component entity
           provides generic discoverability via Search; content is queryable via
           the [Rock and Fluids DDMS](https://community.opengroup.org/osdu/platform/domain-data-mgmt-services/rock-and-fluid-sample/rafs-ddms-services/-/blob/main/README.md).
       2. [`osdu:wks:work-product-component--SamplesAnalysesReport:1.0.0`](./work-product-component/SamplesAnalysesReport.1.0.0.md),
          similar to the above, however, primarily a report containing/referring to multiple sample analyses. When
          parsed, the report may produce multiple SamplesAnalysis, which are tied back to the original report.
       3. The analyses refer to samples, however, the
          current `osdu:wks:master-data--Sample:1.0.0` is not completed yet and acts as
          a placeholder, which is extended in a later milestone to cover acquisition and activity details.
       4. Sample analysis comes with classifications, which are captured by reference-data:
          1. OPEN [`osdu:wks:reference-data--SampleAnalysisFamily:1.0.0`](./reference-data/SampleAnalysisFamily.1.0.0.md) and
          2. OPEN [`osdu:wks:reference-data--SampleAnalysisSubFamily:1.0.0`](./reference-data/SampleAnalysisSubFamily.1.0.0.md) are combined in
          3. OPEN [`osdu:wks:reference-data--SampleAnalysisType:1.0.0`](./reference-data/SampleAnalysisType.1.0.0.md) as the ultimate classification of analyses.
          4. LOCAL [`osdu:wks:reference-data--SamplesAnalysisCategoryTag:1.0.0`](./reference-data/SamplesAnalysisCategoryTag.1.0.0.md) allows operator specific tagging of the analyses.
    2. RockImage [`osdu:wks:work-product-component--RockImage:1.3.0`](./work-product-component/RockImage.1.3.0.md):
       Adding a new incremental schema version
       allowing a firm vertical referencing of the image depths as well as the driller's or logger's depth
       classification.
4. **Well Domain**
   1. [`osdu:wks:master-data--Wellbore:1.5.0`](./master-data/Wellbore.1.5.0.md): Correction of
      `data.WellboreCosts[].ActivityTypeID` to refer to [reference-data--WellActivityType](./reference-data/WellActivityType.1.0.0.md).
   2. Extensions to [osdu:wks:master-data--IsolatedInterval:1.2.0](./master-data/IsolatedInterval.1.2.0.md),
      [added properties listed here](../Guides/MigrationGuides/M21/master-data--IsolatedInterval.1.1.0.md) with
      relations to new reference-data types:
      1. [`osdu:wks:reference-data--IsolatedIntervalCementOption:1.0.0`](./reference-data/IsolatedIntervalCementOption.1.0.0.md)
         _Cement option used for the isolated interval, for example, Cemented, Uncemented._
      2. [`osdu:wks:reference-data--IsolatedIntervalClassification:1.0.0`](./reference-data/IsolatedIntervalClassification.1.0.0.md)
         _Isolated interval classification, for example, Single Completion, Dual Completion, Mixed Water Injection,
         Produced Water Injection, Reservoir Surveillance, Sour Gas Producer, Sour Oil Producer, Sweet Gas Producer,
         Sweet Oil Producer._
      3. [`osdu:wks:reference-data--IsolatedIntervalIsolationMechanism:1.0.0`](./reference-data/IsolatedIntervalIsolationMechanism.1.0.0.md)
         _Isolated interval isolation mechanism, for example, Swellable Packers, Cement, Hydraulic Swell Packers,
         Inflatable Packers, etc._
      4. [`osdu:wks:reference-data--IsolatedIntervalZoneAccessMechanism:1.0.0`](./reference-data/IsolatedIntervalZoneAccessMechanism.1.0.0.md)
         _Isolated interval zone access mechanism, for example, Abrasive Jet, Casing Deployed Perforations, Pump down,
         Plug & Perf, Tubing Conveyed Perforation, Sliding Sleeves, etc._
5. **Reservoir Management**<br>
   Increased integration with the Earth Modeling domain by allowing references to data records created by the Reservoir
   DDMS. An interaction scenario is worked out in the
   [WorkedExamples](../Examples/WorkedExamples/ReservoirManagement/ModelByCompartments/README.md) section.
    1. [`osdu:wks:AbstractGenericReservoirUnit:1.1.0`](./abstract/AbstractGenericReservoirUnit.1.1.0.md) has some
       deprecated properties, which were 'moved' to ReservoirSegment. Changes are
       [detailed here](../Guides/MigrationGuides/M21/abstract--AbstractGenericReservoirUnit.1.0.0.md).
    2. [`osdu:wks:master-data--Reservoir:1.1.0`](./master-data/Reservoir.1.1.0.md) is updated to include
       the `AbstractGenericReservoirUnit:1.1.0`. Changes are
       [detailed here](../Guides/MigrationGuides/M21/master-data--Reservoir.1.0.0.md).
    3. [`osdu:wks:master-data--ReservoirSegment:1.1.0`](./master-data/ReservoirSegment.1.1.0.md) is updated to include
       the `AbstractGenericReservoirUnit:1.1.0` and allows now relationships to ReservoirCompartmentInterpretation via
       CompartmentInterpretationID and further identifying a CompartmentMemberIdentifier. Changes are
       [detailed here](../Guides/MigrationGuides/M21/master-data--ReservoirSegment.1.0.0.md).

# Milestone M22 Tag v0.25.1

Detailed report of changes _after_ [2023-10-06](./_ChangeReports/ChangeReport-2023-10-06.md).

1. **Earth Modeling/Reservoir Domain**<br>
   Adding support for detailed lithology and depositional environment classification at the level of geological units:
    1. Reference value lists
       1. Fully revised [reference-data--LithologyType:1.1.0 contents](./reference-data/LithologyType.1.1.0.md) with new property
          `LithologyCategory` ([Change details](../Guides/MigrationGuides/M22/reference-data--LithologyType.1.0.0.md)))
       2. New [reference-data--LithologyQualifier:1.0.0](./reference-data/LithologyQualifier.1.0.0.md) allowing
          geological units to be further qualified in multiple categories.
       3. New [reference-data--DepositionalGrossEnvironment:1.0.0](./reference-data/DepositionalGrossEnvironment.1.0.0.md),
          used by the following depositional environment classifications:
          1. [reference-data--DepositionalEnvironment:1.0.0](./reference-data/DepositionalEnvironment.1.0.0.md), and
          2. [reference-data--DepositionalSubEnvironment:1.0.0](./reference-data/DepositionalSubEnvironment.1.0.0.md)
    2. Extended [AbstractGeologicUnitInterpretation:1.2.0](./abstract/AbstractGeologicUnitInterpretation.1.1.0.md) with
       1. new `LithologyQualifierIDs` referring to the new reference-data--LithologyQualifier
       2. new `DepositionalEnvironmentID` referring to reference-data--DepositionalEnvironment
       3. new `DepositionalSubEnvironmentID` referring to reference-data--DepositionalSubEnvironment
       4. As a consequence, the following types including AbstractGeologicUnitInterpretation are revised:
          1. [work-product-component--GeobodyInterpretation:1.3.0](../Guides/MigrationGuides/M22/work-product-component--GeobodyInterpretation.1.2.0.md)
          2. [work-product-component--RockFluidUnitInterpretation:1.3.0](../Guides/MigrationGuides/M22/work-product-component--RockFluidUnitInterpretation.1.2.0.md)
          3. [work-product-component--StratigraphicUnitInterpretation:1.3.0](../Guides/MigrationGuides/M22/work-product-component--StratigraphicUnitInterpretation.1.2.0.md)
2. **Legal Agreement Domain**<br>
   New schema to support documenting a well license and its life cycle with relationships to business associates.
   The data model has been developed in collaboration with PPDM. The two main types added are:
    1. [`osdu:wks:master-data--WellLicense:1.0.0`](./master-data/WellLicense.1.0.0.md) containing fragments
        1. [AbstractWellLicenseCondition:1.0.0](./abstract/AbstractWellLicenseCondition.1.0.0.md)
        2. [AbstractWellLicenseService:1.0.0](./abstract/AbstractWellLicenseService.1.0.0.md)
        3. [AbstractWellLicenseStatus:1.0.0](./abstract/AbstractWellLicenseStatus.1.0.0.md)
        4. [AbstractWellLicenseViolation:1.0.0](./abstract/AbstractWellLicenseViolation.1.0.0.md)
    2. [`osdu:wks:master-data--BusinessAssociate:1.0.0`](./master-data/BusinessAssociate.1.0.0.md), a legal or
       administrative body, person, institution, or company, or any of its divisions - linking to existing
       [Organisation](./master-data/Organisation.1.2.0.md) and/or
       [UserProfile](./master-data/UserProfile.1.0.0.md).
    3. WellLicense and BusinessAssociate are supported by a number of reference value lists, which have preliminary,
       incomplete content (value descriptions are often missing). The schemas are kept in DEVELOPMENT state to indicate
       the state and to allow updates of the schema descriptions without incremental minor/patch versions.
3. **Reservoir Management**<br>
   [`osdu:wks:master-data--Reservoir:1.2.0`](./master-data/Reservoir.1.2.0.md) has now `data.Remarks[]` added as a way
   to capture knowledge. Changes are [recorded here](../Guides/MigrationGuides/M22/master-data--Reservoir.1.1.0.md).
4. **Rock and Fluid Sample Analysis**<br>
   Completion of the unified sample model, including sample acquisition covering any type of rock or fluids sample.
   The new types are:
    1. [master-data--Sample:2.0.0](./master-data/Sample.2.0.0.md) - This object captures attributes of a sample/
       specimen (rock or fluid) acquired either through an acquisition job, sub-sampling or recombination.
    2. [master-data/SampleAcquisitionJob:1.0.0](./master-data/SampleAcquisitionJob.1.0.0.md) - The activity of acquiring
       a sample.
    3. [master-data--SampleChainOfCustodyEvent:1.0.0](./master-data/SampleChainOfCustodyEvent.1.0.0.md) to capture the
       conditions and lineage of individually tracked samples.
    4. [master-data--SampleContainer:1.0.0](./master-data/SampleContainer.1.0.0.md) to capture details about sample
       storage.
    5. Sites, in which samples are acquired (other than Well and Wellbore):
       1. [master-data----GenericFacility:1.0.0](./master-data/GenericFacility.1.0.0.md) for non-wellbore facilities
       2. [master-data--GenericSite:1.0.0](./master-data/GenericSite.1.0.0.md) for non-facility and non-wellbore sites with
       3. [reference-data--SiteType:1.0.0](./reference-data/SiteType.1.0.0.md) as site classification.
    6. Reference data types supporting rock and fluid samples:
       1. [reference-data--SampleAcquisitionType:1.0.0](./reference-data/SampleAcquisitionType.1.0.0.md)
       2. [reference-data--SampleCompositionComponent:1.0.0](./reference-data/SampleCompositionComponent.1.0.0.md)
       3. [reference-data--SampleContainerServiceType:1.0.0](./reference-data/SampleContainerServiceType.1.0.0.md)
       4. [reference-data--SampleContainerType:1.0.0](./reference-data/SampleContainerType.1.0.0.md)
       5. [reference-data--SampleOriginType:1.0.0](./reference-data/SampleOriginType.1.0.0.md)
       6. [reference-data--SamplePreparationMethod:1.0.0](./reference-data/SamplePreparationMethod.1.0.0.md)
       7. [reference-data--SamplePreparationType:1.0.0](./reference-data/SamplePreparationType.1.0.0.md)
       8. [reference-data--SampleType:1.0.0](./reference-data/SampleType.1.0.0.md)
       9. [reference-data--SamplingPointType:1.0.0](./reference-data/SamplingPointType.1.0.0.md)
5. **Seismic Domain**<br>
   [`osdu:wks:work-product-component--SeismicFault:1.3.0`](./work-product-component/SeismicFault.1.3.0.md) now relates
   to a 2D or 3D seismic interpretation set, just like SeismicHorizon does. This allows grouping a consistent set of
   fault and horizon interpretations on a 2D or 3D interpretation set.
6. **Well Domain**
    1. **Correction** the `TubularUmbilicalType` contained by mistake tubular direction values. Appropriate values for
       TubularUmbilical types have been added instead. The incorrect values are deprecated as documented in
       the [migration instructions](../Guides/MigrationGuides/M22/reference-data--TubularUmbilicalType.1.0.0.md).
    2. **Change of Governance** for `BitType`, which is changed from FIXED to OPEN. The content is derived from PPDM.
7. **Well Delivery** <br>group-type migrations
   1. master-data &rarr; work-product-component
      * [master-data--FluidsReport](./master-data/FluidsReport.1.2.0.md) &rarr; [work-product-component--WellFluidsReport](./work-product-component/WellFluidsReport.2.0.0.md)
      * [master-data--OperationsReport](./master-data/OperationsReport.1.4.0.md) &rarr; [work-product-component--WellOperationsReport](work-product-component/WellOperationsReport.2.0.0.md)
   2. work-product-component &rarr; master-data
      * [work-product-component--TubularAssembly](work-product-component/TubularAssembly.1.3.0.md) &rarr; [master-data--TubularAssembly](master-data/TubularAssembly.2.0.0.md)
      * [work-product-component--TubularComponent](work-product-component/TubularComponent.1.3.0.md) &rarr; [master-data--TubularComponent](master-data/TubularComponent.2.0.0.md)
      * [work-product-component--TubularExternalComponent](work-product-component/TubularExternalComponent.1.1.0.md) &rarr; [master-data--TubularExternalComponent](master-data/TubularExternalComponent.2.0.0.md)
      * [work-product-component--TubularUmbilical](work-product-component/TubularUmbilical.1.2.0.md) &rarr; [master-data--TubularUmbilical](master-data/TubularUmbilical.2.0.0.md)
   3. Reference values
       * Already in M19: [reference-data--ActivityType](reference-data/ActivityType.1.0.1.md)
         &rarr; [reference-data--TubularAssemblyActivityType](reference-data/TubularAssemblyActivityType.1.0.0.md)
       * New [reference-data--TubularDirection](reference-data/TubularDirection.1.0.0.md)
       * Deprecated and
         renamed [reference-data--FluidType](../Guides/MigrationGuides/M22/reference-data--FluidType.1.0.1.md)
         &rarr; [reference-data--WellFluidType](./reference-data/WellFluidType.1.0.0.md). Types previously referring to
         FluidType are updated to also permit relationships to the new WellFluidType.
       * Deprecated and
         renamed [reference-data--FluidRole](../Guides/MigrationGuides/M22/reference-data--FluidRole.1.0.0.md)
         &rarr; [reference-data--WellFluidRole](./reference-data/WellFluidRole.1.0.0.md). Types previously referring to
         FluidRole are updated to also permit relationships to the new WellFluidRole.

<a name="snapshot-2023-11-24-towards-m23"></a>

# Milestone M23.0 Tag v0.26.0

Detailed report of changes _after_ [2023-11-24](./_ChangeReports/ChangeReport-2023-11-24.md).

1. Reference Value Lists
    1. [SeismicPhase](./reference-data/SeismicPhase.1.0.0.md) received improved value descriptions aas well as one more
       value. Details in the [migration report](../Guides/MigrationGuides/M23.0/reference-data--SeismicPhase.1.0.0.md).
    2. Governance for [TubularMaterialType](./reference-data/TubularMaterialType.1.0.0.md) is transferred back to OSDU.
       No changes in the reference values themselves except for setting the
       [attribution authority back to OSDU](../Guides/MigrationGuides/M23.0/reference-data--TubularMaterialType.1.0.0.md).
    3. Patched description for [DataQualityRuleSet](../Guides/MigrationGuides/M23.0/reference-data--DataQualityRuleSet.1.0.0.md).
    4. Reference values for
       [CementConstantGasMethod](../Guides/MigrationGuides/M23.0/reference-data--CementConstantGasMethod.1.0.0.md).
    5. **Full revision of all PPDM curated and governed reference value lists.** PPDM resources are not replicated in
       OSDU's GitLab. The procedure is explained in [Member GitLab resource](../ReferenceValues/Resources/PPDM/README.md).
       [All PPDM curated reference value lists.](PPDM_Lists_Report.md)
   6. Deprecations and additional values for
      [FacetRole](../Guides/MigrationGuides/M23.0/reference-data--FacetRole.1.1.0.md).
   7. Related to [Storage issue #213](https://community.opengroup.org/osdu/platform/system/storage/-/issues/213):
       1. "reference-data--DepositionalEnvironment:MarineSubaqueousVolcaniclastic.Reworked." removed, replaced by
          "reference-data--DepositionalEnvironment:MarineSubaqueousVolcaniclastic.Reworked", see
          [details](../Guides/MigrationGuides/M23.0/reference-data--DepositionalEnvironment.1.0.0.md)
       2. "reference-data--LogCurveType:BakerHughesInteq:OVAL." removed. no replacement because
          "reference-data--LogCurveType:BakerHughesInteq:OVAL" was already defined with the same properties, but
          different descriptions, see [details](../Guides/MigrationGuides/M23.0/reference-data--LogCurveType.1.1.0.md).
       3. reference-data--PreferredSchemaVersion:1.0.0: all record ids had a trailing dot; all are removed and replaced
          with the same ids stripped by the trailing dot, see
          [details](../Guides/MigrationGuides/M23.0/reference-data--PreferredSchemaVersion.1.0.0.md)
       4. reference-data--QualityDataRule:1.1.1 - already a deprecated list replaced by DataQualityRule - contained a
          number of record ids with trailing dots. All such values were removed and replaced by stripped values, see
          [details](../Guides/MigrationGuides/M23.0/reference-data--QualityDataRule.1.1.1.md)
2. **Rock and Fluid Analysis**
    1. [AbstractSampleProperties](./abstract/AbstractSampleProperties.1.1.0.md) - correcting an accidentally empty
       fragment to the original intent.
    2. [master-data--Sample](./master-data/Sample.2.1.0.md) including the corrected AbstractSampleProperties and
       permitting [RockSampleType](./reference-data/RockSampleType.1.0.0.md) as `SampleTypeID`. For all details, see
       the [migration document](../Guides/MigrationGuides/M23.0/master-data--Sample.2.0.0.md).
3. **Reservoir Management**<br>
   Introduction of geo-labels to summarise characteristic basin, field, prospect, reservoir, reservoir segment, well or
   wellbore properties. The usage is demonstrated in the
   [worked examples section](../Examples/WorkedExamples/ReservoirManagement/GeoLabels/README.md). The main
   components are:
    1. [work-product-component--GeoLabelSet](./work-product-component/GeoLabelSet.1.0.0.md), the container of the
       labels, with
    2. [AbstractLabelAndValue](./abstract/AbstractLabelAndValue.1.0.0.md), the `data.LabelAndValues[]` element schema
       fragment.
    3. [reference-data--GeoLabelType](./reference-data/GeoLabelType.1.0.0.md), the GeoLabel specification providing
       value type and value context. These records can use FacetType/FacetRole facets. A number of values have been
       added to FacetRole, see [change details](../Guides/MigrationGuides/M23.0/reference-data--FacetRole.1.1.0.md).
4. **Well Delivery/Well Domain**
    1. New properties were added to
       [osdu:wks:master-data--TubularAssembly:2.1.0](./master-data/TubularAssembly.2.0.0.md); changes are summarised
       [here](../Guides/MigrationGuides/M23.0/master-data--TubularAssembly.2.0.0.md).
    2. Similarly, new properties were added to
       [osdu:wks:master-data--TubularComponent:2.1.0](./master-data/TubularComponent.2.1.0.md); changes are summarized
       [here](../Guides/MigrationGuides/M23.0/master-data--TubularComponent.2.0.0.md).
5. **Generic Domain**
    1. **New [master-data--BusinessDecision:1.0.0](./master-data/BusinessDecision.1.0.0.md)** capturing the
       data foundation of business decisions and decision quality. Please refer to
       the [worked examples section](../Examples/WorkedExamples/BusinessDecisions/README.md). The entity comes with
       three sets of reference value lists:
    2. Business Decision specific reference-data entities:
        1. [reference-data--AssessedDecisionQuality:1.0.0](./reference-data/AssessedDecisionQuality.1.0.0.md)
           _It is a measure of how well a decision is made, taking into account factors such as the information
           available, the logic applied, and the potential consequences._
        2. [reference-data--DecisionApprovalStatus:1.0.0](./reference-data/DecisionApprovalStatus.1.0.0.md)
           _The technical approval level for decisions, e.g., Peer Review, Discipline Expert, Holistic Integration._
        3. [reference-data--DecisionLevel:1.0.0](./reference-data/DecisionLevel.1.0.0.md) _The business
           authority level, e.g., Manager, Portfolio, Strategic._
6. **Production MVP 1**<br>
   Supporting [Production Reporting (worked examples)](../Examples/WorkedExamples/Production/README.md) the following
   production related entities are added:
    1. [work-product-component--ProductionValues:1.0.0](./work-product-component/ProductionValues.1.0.0.md)
    2. [work-product-component--DowntimeEvent:1.0.0](./work-product-component/DowntimeEvent.1.0.0.md)
    3. [work-product-component--FlowTest:1.0.0](./work-product-component/FlowTest.1.0.0.md)
    4. Associated reference data lists:
        1. [reference-data--AmendReason:1.0.0](./reference-data/AmendReason.1.0.0.md)
        2. [reference-data--DispositionType:1.0.0](./reference-data/DispositionType.1.0.0.md)
        3. [reference-data--DowntimeComponentType:1.0.0](./reference-data/DowntimeComponentType.1.0.0.md)
        4. [reference-data--DowntimeEventStatus:1.0.0](./reference-data/DowntimeEventStatus.1.0.0.md)
        5. [reference-data--DowntimeReasonDetailType:1.0.0](./reference-data/DowntimeReasonDetailType.1.0.0.md)
        6. [reference-data--DowntimeReasonType:1.0.0](./reference-data/DowntimeReasonType.1.0.0.md)
        7. [reference-data--DownTimeType:1.0.0](./reference-data/DownTimeType.1.0.0.md)
        8. [reference-data--DurationContext:1.0.0](./reference-data/DurationContext.1.0.0.md)
        9. [reference-data--ProductionPropertyType:1.0.0](./reference-data/ProductionPropertyType.1.0.0.md)
        10. [reference-data--ProductKind:1.0.0](./reference-data/ProductKind.1.0.0.md)
        11. [reference-data--QuantityMethod:1.0.0](./reference-data/QuantityMethod.1.0.0.md)
        12. [reference-data--ReportingPeriod:1.0.0](./reference-data/ReportingPeriod.1.0.0.md)
        13. [reference-data--VolumeFlowMeasurementType:1.0.0](./reference-data/VolumeFlowMeasurementType.1.0.0.md)


# Milestone M23.1 Tag v0.26.1

Detailed report of changes _after_ [2024-02-02](./_ChangeReports/ChangeReport-2024-02-02.md).

1. **Reference Value Lists**
    1. Reference Value workbooks are renamed; **only the major schema version** is kept in the file name, minor and
       patch
       version are dropped. This is more convenient for minor or patch schema changes. OSDU always ships the latest
       schema version. Changing the record `kind` back to the base version does not make the record invalid as the
       schema is defined as extensible.
    2. [WellboreOpeningType:1.0.1](./reference-data/WellboreOpeningType.1.0.1.md) is now moved under PPDM Governance
       using the PPDM description and PPDM curated reference values,
       [migration instructions](../Guides/MigrationGuides/M23.1/reference-data--WellboreOpeningType.1.0.0.md).
    3. [PressureMeasurementType:1.0.1](./reference-data/PressureMeasurementType.1.0.1.md) is now moved under PPDM
       Governance
       using the PPDM description and PPDM curated reference values,
       [migration instructions](../Guides/MigrationGuides/M23.1/reference-data--PressureMeasurementType.1.0.0.md).
    4. PPDM governed lists are now all under OPEN or FIXED governance. The following PPDM governed lists are changed to
       OPEN governance:
        1. [AgreementType:1.0.1](./reference-data/AgreementType.1.0.1.md)
        2. [ArtefactRole:1.0.1](./reference-data/ArtefactRole.1.0.1.md)
        3. [CompressionMethodType:1.0.1](./reference-data/CompressionMethodType.1.0.1.md)
        4. [DocumentType:1.0.1](./reference-data/DocumentType.1.0.1.md)
        5. [ObligationType:1.0.1](./reference-data/ObligationType.1.0.1.md)
        6. [ProcessingParameterType:1.0.1](./reference-data/ProcessingParameterType.1.0.1.md)
        7. [QualitativeSpatialAccuracyType:1.0.1](./reference-data/QualitativeSpatialAccuracyType.1.0.1.md)
    5. [FluidContactType:1.0.0](./reference-data/FluidContactType.1.0.0.md) migration from
       [WaterOilContact to OilWaterContact](../Guides/MigrationGuides/M23.1/reference-data--FluidContactType.1.0.0.md)
       for consistency.
    6. [HeaderKeyName:1.0.0](./reference-data/HeaderKeyName.1.0.0.md) extensions for SEG-Y rev 1 extensions for
       fractional shot point number codes, e.g., SPSCALED. No deprecations, only augmentations and one additional value
       SPSCALED, see [migration information](../Guides/MigrationGuides/M23.1/reference-data--HeaderKeyName.1.0.0.md).
    7. [ExternalUnitOfMeasure](./reference-data/ExternalUnitOfMeasure.1.0.0.md) contained a number of incorrect
       Energistics mappings, which have been corrected. `pH`, which was declared dimensionless, is not supported by
       Energistics.
2. **Enabling successful Indexing**
    1. work-product-component--CementJob records were not indexed at all due to the deprecated, erroneous `const`
       properties. Schemas with M23.1 and later will automatically accompany `const` with a `type` corresponding to the
       constant value. [osdu:wks:work-product-component--CementJob:1.2.0](./work-product-component/CementJob.1.2.0.md)
       was created for this purpose. The schema is identical except for the addition `type` declarations. Record updates
       can be done with the
       [Storage PATCH API](https://community.opengroup.org/osdu/platform/system/storage/-/blob/master/docs/docs/api.md#metadata-update-api).
    2. Dataset size values failed to index if they exceeded the capacity of 32-bit integers. This is recorded as
       [Indexer issue #153](https://community.opengroup.org/osdu/platform/system/indexer-service/-/issues/153). The
       problem is addressed by changing the format from integer to int64 (not JSON schema standard but accepted by the
       OSDU Indexer service). The definitions are located in AbstractDataset, AbstractFileSourceInfo, AbstractFile,
       AbstractFileCollection, which are patch version incremented.
    3. As a consequence **all 26 schemas in the dataset group type are updated**. A few dataset types were incremented
       in the minor version due to the inclusion of newer fragments with higher minor versions. With M23.1 all highest
       version dataset entities include the latest version of fragments. All changes are summarized in the migration
       guides:
        1. Changes for [dataset related schema fragments](../Guides/MigrationGuides/M23.1/README.md#abstract-group-type).
        2. Changes for [dataset group-type schemas](../Guides/MigrationGuides/M23.1/README.md#dataset-group-type).
3. **Well Delivery**<br>
   Initial creation of StimulationJob and StimulationStage based on
   [WITSML StimJob](https://publications.opengroup.org/standards/energistics-standards/v230). StimJob is split into two
   separate entities with individual schemas, which are linked.
    1. [StimulationJob:1.0.0](./work-product-component/StimulationJob.1.0.0.md) &mdash; _Parent object for all the
       information
       for one Frac / Stimulation Job within a Well/Wellbore. A Stimulation Job can be associated to one or more
       Stimulation Stages with each Stage having one or more Job Steps._
    2. [StimulationStage:1.0.0](./work-product-component/StimulationStage.1.0.0.md) &mdash; _A Stage treated during a
       Stimulation Job._ Instances will refer to a StimulationJob.
    3. Reference value lists added specifically for Stimulation:
        1. [StimAdditiveType:1.0.0](reference-data/StimAdditiveType.1.0.0.md)&mdash;_The types of fluid additives that
           may be added to a Stimulation Fluid._
        2. [StimFETestAnalysisMethod:1.0.0](reference-data/StimFETestAnalysisMethod.1.0.0.md) &mdash; _The analysis
           methods used in a Fluid Efficiency Test for a Stimulation Job Pumping Diagnostic Session._
        3. [StimFlowPathType:1.0.0](reference-data/StimFlowPathType.1.0.0.md) &mdash; _The fluid flow path type used
           during a Stimulation Job which describes how where fluid is pumped from surface to the stimulated interval._
        4. [StimJobDiversionMethod:1.0.0](reference-data/StimJobDiversionMethod.1.0.0.md) &mdash; _The Diversion Method
           used within a Stimulation Stage._
        5. [StimJobFluidType:1.0.0](reference-data/StimJobFluidType.1.0.0.md) &mdash; _The Fluid Types and associated
           Sub-types which may be pumped during a Stimulation Job/Stage._
        6. [StimJobStepType:1.0.0](reference-data/StimJobStepType.1.0.0.md) &mdash; _The pumping schedule Step Type that
           may be performed within a Simulation Stage._
        7. [StimJobType:1.0.0](reference-data/StimJobType.1.0.0.md) &mdash; _Stimulation Job Types and associated
           Sub-types._
        8. [StimMaterialType:1.0.0](reference-data/StimMaterialType.1.0.0.md) &mdash; _The types of materials that may
           be pumped during a Stimulation Job/Stage._
        9. [StimPIDXCommodityCode:1.0.0](reference-data/StimPIDXCommodityCode.1.0.0.md) &mdash; _PIDX Commodity Codes
           associated to a Stimulation Job._
        10. [StimProppantAgentType:1.0.0](reference-data/StimProppantAgentType.1.0.0.md) &mdash; _The types of proppant
            used within a Stimulation Job/Stage._


# Milestone M24.0 Tag v0.27.0

Detailed report of changes _after_ [2024-03-29](./_ChangeReports/ChangeReport-2024-03-29.md).

1. **Subsurface**
    1. [reference-data--SampleAnalysisFamily](./reference-data/SampleAnalysisFamily.1.0.0.md): CoreDescription was added
    2. [reference-data--SampleAnalysisType](./reference-data/SampleAnalysisType.1.0.0.md):
        1. CoreDescription was added
        2. Stratigraphy.CoreDescription was deprecated, superseded by CoreDescription
    3. [work-product-component--SampleImage:1.0.0](./work-product-component/SampleImage.1.0.0.md) is intended to supersede
       work-product-component--RockSample, however, still in development mode without schema upgrade support. It
       associates to unified Sample(s) covering the needs of rock **and** fluid samples.
2. **Minor Changes**
    1. correct broken hyperlinks in schema documentation for
       [FileCollection.EPC:1.0.1](../Guides/MigrationGuides/M24.0/dataset--FileCollection.EPC.1.0.1.md) by creating a new
       patch version `osdu:wks:dataset--FileCollection.EPC:1.0.2`.
    2. Similarly, in
       [reference-data--EncodingFormatType](../Guides/MigrationGuides/M24.0/reference-data--EncodingFormatType.1.0.0.md)
       correct the description of `reference-data--EncodingFormatType:application%2Fx-epc%2Bzip`.
    3. Correction of URL references to OSDU platform services. This includes the update of the descriptions in
       [DiscoverabilityBySearch](../Guides/MigrationGuides/M24.0/reference-data--DiscoverabilityBySearch.1.0.0.md).


# Milestone M24.1 Tag v0.27.1

Detailed report of changes _after_ [2024-05-10](./_ChangeReports/ChangeReport-2024-05-10.md).

1. **Subsurface**
    1. [master-data--ReservoirSegment:1.2.0](./master-data/ReservoirSegment.1.2.0.md) has
       been [updated](../Guides/MigrationGuides/M24.1/master-data--ReservoirSegment.1.1.0.md). The use of the reference
       value controlled property `ReservoirSegmentTypeID` has been deprecated in favour of a free
       text `IntentPurposeUseDescription` property.
    2. The use of [reference-data--ReservoirSegmentType](./reference-data/ReservoirSegmentType.1.0.1.md) (used
       by `ReservoirSegmentTypeID`) has been deprecated as list together with all values,
       see [details](../Guides/MigrationGuides/M24.1/reference-data--ReservoirSegmentType.1.0.0.md).
2. **Corrections**
    1. Three schema fragments have been incorrectly tagged in review status _Pending_, which makes the fragments appear
       as schema status `DEVELOPMENT`. This has been corrected in M24.1. The changes have no effect except correcting
       the bootstrap resources to `PUBLISHED` state as originally intended. The corrected fragments are:
        1. [AbstractPTCondition.1.0.0](./abstract/AbstractPTCondition.1.0.0.md) superseded by
        2. [AbstractPTCondition.1.1.0](./abstract/AbstractPTCondition.1.1.0.md)
        3. [AbstractSampleProperties.1.0.0](./abstract/AbstractSampleProperties.1.0.0.md) already superseded by
           Accepted/`PUBLISHED` [AbstractSampleProperties.1.1.0](./abstract/AbstractSampleProperties.1.1.0.md).



# Milestone M24.2 Tag v0.27.2

Detailed report of changes _after_ [2024-06-17](./_ChangeReports/ChangeReport-2024-06-17.md).

1. **Generic**
    1. A new fragment, [AbstractLocationUncertainty:1.0.0](./abstract/AbstractLocationUncertainty.1.0.0.md), has been added as
       a simple, spherical 3D position uncertainty. It is intended to be used in conjunction with single point spatial
       locations, like genericSite and Well.
    2. The [AbstractColumnBasedTable:1.0.0](./abstract/AbstractColumnBasedTable.1.2.0.md) is extended with an optional
       reference to
       a [master-data--ColumnBasedTableTemplate:1.0.0](./master-data/ColumnBasedTableTemplate.1.0.0.md), keeping it
       functionally equivalent
       to [work-product-component--ColumnBasedTable:1.3.0](./work-product-component/ColumnBasedTable.1.3.0.md), see Subsurface
       below.
    3. [master-data--GenericSite:1.1.0](./master-data/GenericSite.1.1.0.md) is extended to include the
       new [AbstractLocationUncertainty](./abstract/AbstractLocationUncertainty.1.0.0.md), [see changes in detail](../Guides/MigrationGuides/M24.2/master-data--GenericSite.1.0.0.md).
    4. Supporting [Project and Workflow Services](https://community.opengroup.org/osdu/platform/system/project-and-workflow/-/tree/main/docs/docs?ref_type=heads),
       the following entities have been added:
        1. **New** [master-data--CollaborationProject](./master-data/CollaborationProject.1.0.0.md), the umbrella entity for an
           instance of a "system of engagement".
        2. **New** [work-product-component--CollaborationProjectCollection](./work-product-component/CollaborationProjectCollection.1.0.0.md),
           a generic collection, however limited to usage in context of a CollaborationProject.
        3. [reference-data--CollaborationProjectLifecycleStatus](./reference-data/CollaborationProjectLifecycleStatus.1.0.0.md)
           to define the reference values for the collaboration lifecycle states.
2. **Connected Source/External Data Services**
    1. [master-data--ConnectedSourceDataJob:1.6.0](./master-data/ConnectedSourceDataJob.1.6.0.md) is
       [augmented with a flag](../Guides/MigrationGuides/M24.2/master-data--ConnectedSourceDataJob.1.5.0.md) to
       control naturalization (creating content copies) in the target platform.
3. **Production**
    1. [work-product-component--ProductionValues:1.1.0](./work-product-component/ProductionValues.1.1.0.md)
       is [updated](../Guides/MigrationGuides/M24.2/work-product-component--ProductionValues.1.0.0.md).
       to include the revised [AbstractColumnBasedTable:1.2.0](./abstract/AbstractColumnBasedTable.1.2.0.md) and enable shared
       column metadata like ColumnBasedTable above. The usage will
       be [similar to the example for ColumnBasedTable](../Examples/WorkedExamples/Reservoir%20Data/ColumnBasedTable/README.md#governance-via-columnbasedtabletemplate).
4. **Subsurface**
    1. A **new** [master-data--ColumnBasedTableTemplate:1.0.0](./master-data/ColumnBasedTableTemplate.1.0.0.md) has been added,
       which offers some governance
       over [work-product-component--ColumnBasedTable:1.3.0](./work-product-component/ColumnBasedTable.1.3.0.md) and entities
       including [AbstractColumnBasedTable:1.2.0](./abstract/AbstractColumnBasedTable.1.2.0.md). The template
       defines the metadata for columns without the column values.
    2. [work-product-component--ColumnBasedTable:1.3.0](./work-product-component/ColumnBasedTable.1.3.0.md) is extended with
       an optional relationship to
       a [master-data--ColumnBasedTableTemplate](./master-data/ColumnBasedTableTemplate.1.0.0.md), `ColumnBasedTableTemplateID`.
       If populated, the table is expected to contain columns matching the template column by `ColumnName`. The change
       is
       indicated [here](../Guides/MigrationGuides/M24.2/work-product-component--ColumnBasedTable.1.2.0.md). [Worked examples are available](../Examples/WorkedExamples/Reservoir%20Data/ColumnBasedTable/README.md#governance-via-columnbasedtabletemplate),
       which explain the mechanics in detail.
    3. [work-product-component--ReservoirEstimatedVolumes:1.1.0](./work-product-component/ReservoirEstimatedVolumes.1.1.0.md)
       is [updated](../Guides/MigrationGuides/M24.2/work-product-component--ReservoirEstimatedVolumes.1.0.0.md).
       to include the revised [AbstractColumnBasedTable:1.2.0](./abstract/AbstractColumnBasedTable.1.2.0.md) and enable shared
       column metadata like ColumnBasedTable above. The usage will
       be [similar to the example for ColumnBasedTable](../Examples/WorkedExamples/Reservoir%20Data/ColumnBasedTable/README.md#governance-via-columnbasedtabletemplate).
    4. [work-product-component--WellboreIntervalSet:1.3.0](./work-product-component/WellboreIntervalSet.1.3.0.md)
       is [updated](../Guides/MigrationGuides/M24.2/work-product-component--WellboreIntervalSet.1.2.0.md).
       to include the revised [AbstractColumnBasedTable:1.2.0](./abstract/AbstractColumnBasedTable.1.2.0.md) and enable shared
       column metadata like ColumnBasedTable above. The usage will
       be [similar to the example for ColumnBasedTable](../Examples/WorkedExamples/Reservoir%20Data/ColumnBasedTable/README.md#governance-via-columnbasedtabletemplate).
       **_Note:_** the association between Intervals and IntervalProperties are done via `IntervalID` in a single key
       column `data.IntervalProperties.ColumnValues[0].StringColumn[]`. The same rule applies to WellboreMarkerSet, see
       below.
    5. [work-product-component--WellboreMarkerSet:1.5.0](./work-product-component/WellboreMarkerSet.1.5.0.md) has undergone a
       larger extension to align with the capabilities
       of [WellboreIntervalSet:1.3.0](./work-product-component/WellboreIntervalSet.1.3.0.md), notably the inclusion of
       the [AbstractColumnBasedTable:1.2.0](./abstract/AbstractColumnBasedTable.1.2.0.md) as `MarkerProperties`
       and [AbstractTimeSeriesLink:1.0.0](./abstract/AbstractTimeSeriesLink.1.0.0.md). The changes are summarized in
       the [migration guide](../Guides/MigrationGuides/M24.2/work-product-component--WellboreMarkerSet.1.4.0.md).
       **_Note:_** the association between Markers and MarkerProperties are done via `MarkerID` in a single key
       column `data.MarkerProperties.ColumnValues[0].StringColumn[]`. The same rule applies to WellboreIntervalSet, see
       above.
       A [worked example](../Examples/WorkedExamples/WellboreMarkerSet/README.md#overview-wellboremarkerset-with-embedded-properties)
       is made available.
    6. **Geophysics**
       1. The legacy FaultSystem is deprecated in favour of the already
          existing [UnsealedSurfaceFramework:1.3.1](./work-product-component/UnsealedSurfaceFramework.1.3.1.md)
          or [PersistedCollection:1.2.0](./work-product-component/PersistedCollection.1.2.0.md)
          aggregating [SeismicFaults:1.3.0](./work-product-component/SeismicFault.1.3.0.md).
       2. As a consequence, [UnsealedSurfaceFramework:1.3.1](./work-product-component/UnsealedSurfaceFramework.1.3.1.md)
          is [updated](../Guides/MigrationGuides/M24.2/work-product-component--UnsealedSurfaceFramework.1.3.0.md) to
          discourage the use of FaultSystem (via `FaultSystemID`).
    7. **Geology & Petrophyics**
         1. A new [master-data--WellLogAcquisition](./master-data/WellLogAcquisition.1.0.0.md) master-data schema has been developed. The purpose of this schema is to capture the information related to a well logging activity, the logging tools run in hole and the details of the specific logging runs and passes. Several new supporting reference value schemas and lists have been developed.
         2. As a consequence The [work-product-component--WellLog](./work-product-component/WellLog.1.5.0.md) schema has been revised. The revision includes references to the new [WellLogAcquisition](./master-data/WellLogAcquisition.1.0.0.md) (see above), revised property descriptions and the deprecation of several properties for clarity and a more streamlined catalogue schema.
    8. [work-product-component--GeoLabelSet:1.1.0](./work-product-component/GeoLabelSet.1.1.0.md) got extended by an optional
       time interval/period of validity. Changes are
       listed [here](../Guides/MigrationGuides/M24.2/work-product-component--GeoLabelSet.1.0.0.md).
5. **Well**
    1. **New** [master-data--WellSiteStructure](./master-data/WellSiteStructure.1.0.0.md) as surface facility, which can act as parent/reference for wells. It can contain individual slots, which can be referenced from wells. Both the site location and the slot locations can carry uncertainty via the new fragment [AbstractLocationUncertainty:1.0.0](./abstract/AbstractLocationUncertainty.1.0.0.md).
    2. [master-data--Well:1.4.0](./master-data/Well.1.4.0.md) is augmented by including the new
       fragment, [AbstractLocationUncertainty:1.0.0](./abstract/AbstractLocationUncertainty.1.0.0.md), adding
       a `LocationUncertainty` object as well as an optional relationship to WellSiteStructure. The changes are
       documented [here](../Guides/MigrationGuides/M24.2/master-data--Well.1.3.0.md).
    3. [work-product-component--WellboreTrajectory:1.4.0](./work-product-component/WellboreTrajectory.1.4.0.md) was extended to record the geomagnetic and gravity model context, which was used during the processing. The WITSML footprint is extended and WITSML source references are added to the schema metadata. A number of descriptions were improved and examples added, which appear in the [auto-generated example](../Examples/work-product-component/WellboreTrajectory.1.4.0.json). The full list of modifications is presented in the [migration guide](../Guides/MigrationGuides/M24.2/work-product-component--WellboreTrajectory.1.3.0.md). The new reference value entities are listed under Reference Data below.
6. **Reference Data**
    1. The reference value content for ReservoirType is now governed by PPDM
       with [changes detailed in the migration page](../Guides/MigrationGuides/M24.2/reference-data--ReservoirType.1.0.0.md).
       PPDM deprecated code `OilSandsDeposit`, however, with ambiguous supersession: Conventional, Unconventional or
       Mineable.
    2. Supporting WellboreTrajectory:
        1. Additional values for [reference-data--TrajectoryStationPropertyType](../Guides/MigrationGuides/M24.2/reference-data--TrajectoryStationPropertyType.1.0.0.md)
        2. New reference value list [reference-data--GeoMagneticModel:1.0.0](./reference-data/GeoMagneticModel.1.0.0.md), and
        3. new reference value list [reference-data--GravityModel:1.0.0](./reference-data/GravityModel.1.0.0.md).
    3. Supporting WellSiteStructure, [reference-data--WellSiteStructureType](./reference-data/WellSiteStructureType.1.0.0.md) has been added.


# Milestone M25.0 Tag v0.28.0

Detailed report of changes _after_ [2024-07-19](./_ChangeReports/ChangeReport-2024-07-19.md).
1. **Subsurface**
    1. **Geophysics**
       1. A **new** [SeismicHorizon.2.0.0](./work-product-component/SeismicHorizon.2.0.0.md) schema added, superseding the previous [SeismicHorizon.1.3.0.](./work-product-component/SeismicHorizon.1.3.0.md) Detailed changes, including **breaking changes**, can be found in the [M25 Migration Guide](../Guides/MigrationGuides/M25.0/work-product-component--SeismicHorizon.1.3.0.md).
2. **Well**
    1. [master-data--PlannedCementJob:1.4.0](./master-data/PlannedCementJob.1.4.0.md) was extended by `CementingFluid`
       properties and an additional AnnularLength in
       CementStages; [details in MigrationGuides](../Guides/MigrationGuides/M25.0/master-data--PlannedCementJob.1.3.0.md).
    2. [work-product-component--CementJob:1.3.0](./work-product-component/CementJob.1.3.0.md) was extended with
       additional properties and improved example values in `CementStages[].CementingFluid[].CementAdditives[]`,
       `CementStages[].CementingFluid[]` and additional AnnularLength in
       `CementStages[]`; [details in MigrationGuides](../Guides/MigrationGuides/M25.0/work-product-component--CementJob.1.2.0.md).


# Milestone M25.1 Tag v0.28.1

Detailed report of changes _after_ [2024-08-30](./_ChangeReports/ChangeReport-2024-08-30.md).

1. **Reference Values**
    1. With M25.1 the distribution of ReferenceValueUpgradeLookUp.1 manifests (using the
       deprecated [ReferenceValueUpgradeLookUp:1.0.0](./reference-data/ReferenceValueUpgradeLookUp.1.0.0.md)) is stopped
       as the record ids would conflict with the version 2.0.0. The last manifest for version 1.0.0 is published
       with [M25.0, tag v0.28.0](https://community.opengroup.org/osdu/data/data-definitions/-/blob/v0.28.0/ReferenceValues/Manifests/reference-data/LOCAL/ReferenceValueUpgradeLookUp.1.json?ref_type=tags).
    2. the new [DocumentTaxonomy](reference-data/DocumentTaxonomy.1.0.0.md) provides the new document classification
       scheme in conjunction with [Document:1.3.0](work-product-component/Document.1.3.0.md), see below.
    3. BlowoutPreventer related reference value types (see also Well, Well Equipment domain below) all under OSDU Open
       governance:
        1. [reference-data--BlowoutPreventerComponentType:1.0.0](./reference-data/BlowoutPreventerComponentType.1.0.0.md)
        2. [reference-data--BlowoutPreventerConnectionType:1.0.0](./reference-data/BlowoutPreventerConnectionType.1.0.0.md)
        3. [reference-data--ChokeManifoldType:1.0.0](./reference-data/ChokeManifoldType.1.0.0.md)
        4. [reference-data--ControlManifoldType:1.0.0](./reference-data/ControlManifoldType.1.0.0.md)
2. **Subsurface**
   1. **Geology & Petrophysics**
      1. `SlicklineConveyance` added as a **new** reference value for [ConveyanceMethod](reference-data/ConveyanceMethod.1.0.0.md)
   2. **Geophysics**
      1. Schema upgrade resource provided for the [SeismicHorizon.1.3.0](work-product-component/SeismicHorizon.1.3.0.md) to [SeismicHorizon.2.0.0](work-product-component/SeismicHorizon.2.0.0.md) migration with the [SeismicHorizon.2.0.0 jolt specification](../SchemaUpgradeResources/work-product-component/SeismicHorizon.2.0.0.json).
3. **Generic**
    1. **[Document.1.3.0](work-product-component/Document.1.3.0.md)** was extended and several new properties added such
       as `RetentionPeriod`, `TableOfContents` and  `DocumentTaxonomyID`. The previous `DocumentTypeID` property and
       associated PPDM governed reference values are **DEPRECATED**. A new
       [DocumentTaxonomy](reference-data/DocumentTaxonomy.1.0.0.md) reference-data schema and references values are
       added as an **OPEN** reference value list.
    2. **Data Quality**<br>A new entity [DataQualitySummary](./work-product-component/DataQualitySummary.1.0.0.md) is
       introduced, which acts as a single, unique sidecar record to the evaluated record (using a deterministic id). The
       summary aggregates the essential results of multiple
       [DataQuality](../Examples/WorkedExamples/DataQuality2/README.md#dataquality) analyses based on
       different [DataQualityRuleSets](../Examples/WorkedExamples/DataQuality2/README.md#5-dataqualityruleset-with-9-different-data-quality-rules),
       potentially performed by different data quality engines.
       A [worked example is provided](../Examples/WorkedExamples/DataQuality2/README.md#dataqualitysummary).
4. **Well**
    1. **Well Plan**
        1. [master-data--WellPlanningWellbore:1.2.0](./master-data/WellPlanningWellbore.1.2.0.md) now contains an
           optional list of `PlannedHoleSections` and an improved description;
           see [details](../Guides/MigrationGuides/M25.1/master-data--WellPlanningWellbore.1.1.0.md).
    2. **Well Equipment**<br>New Blowout Preventer types:
        1. [master-data--BlowoutPreventer:1.0.0](./master-data/BlowoutPreventer.1.0.0.md) _Information related to a
           Blowout Preventer actually or planned to be installed during well operations._
        2. [master-data--BlowoutPreventerComponent:1.0.0](./master-data/BlowoutPreventerComponent.1.0.0.md) _Information
           related to a component associated with a blowout preventer._
        3. Additionally, 4 new reference value lists, see list under Reference Values.


# Milestone M25.2 Tag v0.28.2

Detailed report of changes _after_ [2024-10-04](./_ChangeReports/ChangeReport-2024-10-04.md).

1. **Subsurface**
   1. **Geophysics**
      1. Updated [VelocityModelling.1.4.0](work-product-component/VelocityModeling.1.4.0.md) adding four new properties of `SeismicAcquisitionSurveyID`, `SeismicProcessingProjectID`, `Seismic2DInterpretationSetID` & `Seismic3DInterpretationSetID`.
   2. **Reservoir**
      3. New Well Pressure Tests Capability
         1. [master-data--WellPressureTestAcquisitionJob:1.0.0](./master-data/WellPressureTestAcquisitionJob.1.0.0.md) - capturing definition of WellboreRelated Well Pressure Tests Acquisition
         2. [work-product-component--WellPressureTestRawMeasurement:1.0.0](./work-product-component/WellPressureTestRawMeasurement.1.0.0.md) - indexing station based raw measurements of pressure tests
2. **Well**
   1. **Well Activity**
      1. [master-data--WellBarrierElementTest:1.3.0](./master-data/WellBarrierElementTest.1.3.0.md) is extended by a relationships to well activities and number of new properties in the `data.TestSteps[]` subcomponents. For details, please check [the details](../Guides/MigrationGuides/M25.2/master-data--WellBarrierElementTest.1.2.0.md).
      2. [work-product-component--StimulationJob:1.1.0](./work-product-component/StimulationJob.1.1.0.md) lacked a number of properties defined in the proposal, which had incomplete definitions and thus did not end up in the 1.0.0 schema. The `JobTypeID` was incorrectly declared as a string without constraints, however, as the name indicates, it is supposed to hold a string with the relationship to reference-data--StimJobType; differences are detailed [here](../Guides/MigrationGuides/M25.2/work-product-component--StimulationJob.1.0.0.md). <br>Related to these changes are revisions to the following reference value lists, which have been changed to OPEN governance (from FIXED):
         1. [reference-data--TestType:1.0.1](./reference-data/TestType.1.0.1.md), with cleaned codes, superseding a number of newly deprecated codes. Details [here](../Guides/MigrationGuides/M25.2/reference-data--TestType.1.0.0.md).
         2. [reference-data--TestSubType:1.0.1](./reference-data/TestSubType.1.0.1.md), with cleaned codes, superseding a number of newly deprecated codes. Details [here](../Guides/MigrationGuides/M25.2/reference-data--TestSubType.1.0.0.md).
      3. [work-product.component--WellOperationsReport:2.1.0](./work-product-component/WellOperationsReport.2.1.0.md), now with relationships to IADC reference value lists in `data.BitRecord[]` instead of free text and some new properties and relationships; [details are presented here](../Guides/MigrationGuides/M25.2/work-product-component--WellOperationsReport.2.0.0.md).
         1. Updates to IADC BitDullCode (see Reference Values below).
         2. 5 new IADC reference value lists (see Reference Values below).
   2. **Wellbore**
      1. [master-data--HoleSection:1.4.0](./master-data/HoleSection.1.4.0.md) with added convention to circumvent the unknown yet mandatory `MeasuredDepthBase` during drilling; updated with improved example values and descriptions; differences are detailed [here](../Guides/MigrationGuides/M25.2/master-data--HoleSection.1.3.0.md).
   3. **Well Completions**
      1. [master-data--PerforationInterval:1.2.0](./master-data/PerforationInterval.1.2.0.md) updated with new `ChargeDescription` and `GunCarrierDescription` properties and numerous improved examples; differences are detailed [here](../Guides/MigrationGuides/M25.2/master-data--PerforationInterval.1.1.0.md).
   3. **Well Plan**
      1. [master-data--WellPlanningWellbore:1.3.0](./master-data/WellPlanningWellbore.1.3.0.md) updated with new `PlannedCasingDesigns` and `PlannedWellActivityProgramID` differences are detailed [here](../Guides/MigrationGuides/M25.2/master-data--WellPlanningWellbore.1.2.0.md).
   4. **Well Equipment**
      1. [master-data--TubularComponent:2.2.0](./master-data/TubularComponent.2.2.0.md) updated with new `Nozzle` and `Sensor` nested structure - invokable as arrays from the TubularComponent main schema. Differences are detailed [here](../Guides/MigrationGuides/M25.2/master-data--TubularComponent.2.1.0.md).
3. **Reference Values**
   1. PPDM update (2024-10-15), with changes to [reference-data--SeismicHorizonType:1.0.2](../Guides/MigrationGuides/M25.2/reference-data--SeismicHorizonType.1.0.1.md).
   2. Well Activity related (as mentioned above)
      1. [reference-data--TestType:1.0.1](./reference-data/TestType.1.0.1.md), with cleaned codes, superseding a number of newly deprecated codes. Details [here](../Guides/MigrationGuides/M25.2/reference-data--TestType.1.0.0.md).
      2. [reference-data--TestSubType:1.0.1](./reference-data/TestSubType.1.0.1.md), with cleaned codes, superseding a number of newly deprecated codes. Details [here](../Guides/MigrationGuides/M25.2/reference-data--TestSubType.1.0.0.md).
      3. IADC lists:
         1. [reference-data--BitDullCode:1.0.1](./reference-data/BitDullCode.1.0.1.md), [changes](../Guides/MigrationGuides/M25.2/reference-data--BitDullCode.1.0.0.md)
         2. New [reference-data--BitDullBearingCode:1.0.0](./reference-data/BitDullBearingCode.1.0.0.md)
         3. New [reference-data--BitDullGaugeCode:1.0.0](./reference-data/BitDullGaugeCode.1.0.0.md)
         4. New [reference-data--BitDullInnerOuter:1.0.0](./reference-data/BitDullInnerOuter.1.0.0.md)
         5. New [reference-data--BitDullLocationCode:1.0.0](./reference-data/BitDullLocationCode.1.0.0.md)
         6. New [reference-data--BitReasonPulledCode:1.0.0](./reference-data/BitReasonPulledCode.1.0.0.md)
   3. Well Equipment Related
         1. New [reference-data--TubularComponentNozzleType:1.0.0](./reference-data/TubularComponentNozzleType.1.0.0.md)
         2. New [reference-data--TubularComponentSensorType:1.0.0](./reference-data/TubularComponentSensorType.1.0.0.md), without any defined values yet.
   4. **Reservoir**
         1. New [reference-data--WellPressureTestCategory:1.0.0](./reference-data/WellPressureTestCategory.1.0.0.md)
         2. New [reference-data--WellPressureDetailedTestCategory:1.0.0](./reference-data/WellPressureDetailedTestCategory.1.0.0.md)
         3. New [reference-data--WellPressureTestGaugeType:1.0.0](./reference-data/WellPressureTestGaugeType.1.0.0.md)
         1. New [reference-data--WellPressureTestProbeType:1.0.0](./reference-data/WellPressureTestProbeType.1.0.0.md)
         1. New [reference-data--WellPressureTestValidityStatus:1.0.0](./reference-data/WellPressureTestValidityStatus.1.0.0.md)
         1. New [reference-data--WellPressureTestToolName:1.0.0]() without any value lists yet
         1. New [reference-data--WellTreatmentType:1.0.0](./reference-data/WellTreatmentType.1.0.0.md)



# Milestone M25.3 Tag v0.28.3

Detailed report of changes _after_ [2024-11-15](./_ChangeReports/ChangeReport-2024-11-15.md).

1. **Subsurface**
    1. **Reservoir Management**<br>
       Major revisions of master-data--Reservoir and master-data--ReservoirSegment:
        1. New major version AbstractGenericReservoirUnit:2.0.0, including:
            * Refining the concept of reservoir status (to ReservoirLifeCycleStatus & IsActiveCondition) along with its reference values (deprecating old, adding new)
            * Better capturing current status (deprecating old, adding new)
            * Better capturing the Vertical CRS for relevant reservoir depths
            * Moving certain attributes to this abstract schema fragment for re-use by both Reservoir and ReservoirSegment
            <br>
            Considerable documentation is in [Production Issue 2](https://gitlab.opengroup.org/osdu/subcommittees/data-def/projects/production/docs/-/issues/2) and in the [Worked Examples](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/Examples/WorkedExamples/ReservoirManagement).
           <br> The detailed list of
           removed and added properties is presented
           [here for **AbstractGenericReservoirUnit:2.0.0**](../Guides/MigrationGuides/M25.3/abstract--AbstractGenericReservoirUnit.1.1.0.md), [documentation](./abstract/AbstractGenericReservoirUnit.2.0.0.md).<br>
           As a consequence the following master-data type Reservoir and ReservoirSegment are also upgraded to new major
           version 2.0.0:
        2. Detailed changes for
           [**master-data--Reservoir:2.0.0**](../Guides/MigrationGuides/M25.3/master-data--Reservoir.1.2.0.md), [documentation](./master-data/Reservoir.2.0.0.md).
        3. Detailed changes for
           [**master-data--ReservoirSegment:2.0.0**](../Guides/MigrationGuides/M25.3/master-data--ReservoirSegment.1.2.0.md), [documentation](./master-data/ReservoirSegment.2.0.0.md).
        4. Reference values for ReservoirStatus are superseded by a new reference value list
           [**reference-data--ReservoirLifeCycleStatus:1.0.0**](./reference-data/ReservoirLifeCycleStatus.1.0.0.md),
           migration instructions for the
           deprecated [ReservoirStatusType:1.0.0 here](../Guides/MigrationGuides/M25.3/reference-data--ReservoirStatusType.1.0.0.md)

   2. **Geophysics**<br>
      1. New major version of the [SeismicFault.2.0.0](./work-product-component/SeismicFault.2.0.0.md) work-product-component schema added, superseding the previous [SeismicFault.1.3.0.](./work-product-component/SeismicFault.1.3.0.md) Detailed changes, including **breaking changes**, can be found in the [M25 Migration Guide](../Guides/MigrationGuides/M25.3/work-product-component--SeismicFault.1.3.0.md).
      2. New [FileCollection.TGS.MDIO](./dataset/FileCollection.TGS.MDIO.1.0.0.md) dataset schema added. The dataset representation for optimized seismic access using the Multi-dimensional input-output (MDIO) framework.


   3. **Reservoir**<br>
        1. Revised [FaultInterpretation.1.3.0](./work-product-component/FaultInterpretation.1.3.0.md) schema by adding three new fault description properties:
           * `FaultLength`
           * `MaximumFaultStrikeSlip`
           * `SurfaceArea`

   4. **Geology Petrophysics**
      1. Replaced and deprecated the below reference values from `SampleAnalysisType` and `SampleAnalysisSubFamily` reference value lists, removing the `%252D` encoding from the previous codes. The revised superseded codes are:
         * `NonGas`
         * `EDSMapping`
         * `AmottHarvey`
         * `AmottUSBM`
      2. Deprecated the `Recombined` [SampleOriginType](./reference-data/SampleOriginType.1.0.0.md) reference value, superseded with a new  `Combined` reference value
      3. Added a specialised **Activity Template** developed by the OSDU Forum to support the basic volume of shale calculation process using gamma ray measurements through the [VolumeOfShaleCalculation-GR.1](../OsduStandardRecords/ActivityTemplates/Subsurface.Geology-Petrophysics/VolumeOfShaleCalculation-GR.1.md) Activity Template. A corresponding [WorkedExample](../Examples/WorkedExamples/OsduStandardActivityExamples/Subsurface.Geology-Petrophysics/VolumeOfShaleCalculation-GR_Example.1.json) record has also been included for reference and guidance.

2. **Well**
     1. **Well Equipment**<br>
        Revised Codes and extended coverage for:
        1. [reference-data--TubularSectionType](../Guides/MigrationGuides/M25.3/reference-data--TubularSectionType.1.0.0.md) with deprecations and new codes
        2. [reference-data--TubularComponentType](../Guides/MigrationGuides/M25.3/reference-data--TubularComponentType.1.1.0.md) with deprecations and new codes
        3. and upgrade resources in [reference-data--ReferenceValueUpgradeLookUp](../Guides/MigrationGuides/M25.3/reference-data--ReferenceValueUpgradeLookUp.2.0.0.md).

3. **Generic**
   1. **ProjectActivityStudyLifecycle**<br>
     1. [master-data--ConnectedSourceDataJob:1.7.0](../Guides/MigrationGuides/M25.3/master-data--ConnectedSourceDataJob.1.6.0.md): Added the capability to record post-processing linkage to an external API that will perform the curation/processes related to DDMS. The new object array `data.ExternalProcesses[]` was added.
     2. A new, fixed [reference-data--EdsExternalProcessType](./reference-data/EdsExternalProcessType.1.0.0.md) was added to control the process type `PostIngestion` or `PostNaturalization`.

4. **New: Osdu Standard Records**
   1. Added a [OsduStandardRecords](../OsduStandardRecords) level 1 folder and a [ActivityTemplates](../OsduStandardRecords/ActivityTemplates) level 2 folder to the OSDU Data Definitions GitLab structure to accommodate OSDU Standard records, such as Activity Templates. The [ActivityTemplates](../OsduStandardRecords/ActivityTemplates) folder is further organised using the `<Level 1>.<Level 2>` OSDU Domain hierarchy. For example, the `Subsurface.Geology-Petrophysics` subfolder contains specialised Activity Template records along with their accompanying documentation.
   2. Created a new [OsduStandardActivityExamples](../Examples/WorkedExamples/OsduStandardActivityExamples) folder within the `WorkedExamples` directory. This folder is similarly classified using the `<Level 1>.<Level 2>` OSDU Domain hierarchy and contains worked examples accompanying the specialised Activity Templates.



# Milestone M25.4 Tag v0.28.4

Detailed report of changes _after_ [2025-01-17](./_ChangeReports/ChangeReport-2025-01-17.md).

In [M20](#milestone-m20-tag-v0230) AbstractCommonResources was revised to version 1.0.1 - to deprecate
`ResourceSecurityClassification` since it is not used by the core platform services. This version, however, was
not included by any newer schemas as the 1.0.0 fragment was included programmatically. Newer schema proposals contained
the instruction to include the 1.0.1 version, but this never happened. As a correction, the proposals for schemas
created before M25.4 are changed to refer to the actually included AbstractCommonResources.1.0.0. As a side effect,
the Authoring schemas are augmented with an extension property to determine the AbstractCommonResources version to
include in the final schemas. No final schemas or schema registration resources are changed. From M25.4 on the
AbstractCommonResources.1.0.1 is included. All example records are changed to drop the deprecated
`ResourceSecurityClassification` to avoid confusion.

1. **Generic**
   1. DataQualityRuleSet.1.0.0 revised to [DataQualityRuleSet.1.1.0](../Guides/MigrationGuides/M25.4/reference-data--DataQualityRule.1.0.0.md) with an added `EvaluatedKind` property. EvaluatedKind identifies the kind that a ruleset applies.
   2. **Catalogs:** Content updates for
      1. Energistics Unit of Measure 1.0.1 update for
         [reference-data--UnitQuantity](../Guides/MigrationGuides/M25.4/reference-data--UnitQuantity.1.0.0.md),
         [reference-data--UnitOfMeasure](../Guides/MigrationGuides/M25.4/reference-data--UnitOfMeasure.1.0.0.md) and
         related [reference-data--UnitOfMeasureConfiguration](../Guides/MigrationGuides/M25.4/reference-data--UnitOfMeasureConfiguration.1.0.0.md).
      2. Snapshot update for Energistics PWLS Property 3.1 [reference-data--PropertyType](../Guides/MigrationGuides/M25.4/reference-data--PropertyType.1.0.0.md).
2. **Subsurface Geology Petrophysics**
   1. Added [SampleImage.1.1.0](../E-R/work-product-component/SampleImage.1.1.0.md) following Forum member contributions and feedback, and the schema `STATUS` changed to **PUBLISHED** with the following significant changes:
      1. Added a nested object of `ImageParameters[]` to capture an array of parameters associated with an image
      2. Added the `ImageParameters[].ImageParameterTypeID` property and an **OPEN** reference value list [SampleImageParameters](../E-R/reference-data/SampleImageParameters.1.0.0.md)
      3. Restricted the `ParameterValueType` values to "Numeric", "Boolean" or "String"
      4. Added the related ImageParameterType value fields:
         - `ImageParameters[].NumericParameterValue`
         - `ImageParameters[].BooleanParameterValue`
         - `ImageParameters[].StringParameterValue`
      6. Added a nested object of `ImageReferenceParameters` which contain the below reference value parameters:
         - `ImageReferenceParameters.ResolutionSourceTypeID` property along with an **OPEN** reference value list [SampleImageResolutionSource](../E-R/reference-data/SampleImageResolutionSource.1.0.0.md)
         - `ImageReferenceParameters.ColourSpaceTypeID` property along with an **OPEN** reference value list [SampleImageColourSpace](../E-R/reference-data/SampleImageColourSpace.1.0.0.md)
         - `ImageReferenceParameters.OpticalLightPathTypeID` property along with an **OPEN** reference value list [OpticalLightPathTypeID](../E-R/reference-data/SampleImageOpticalLightPath.1.0.0.md)
         - `ImageReferenceParameters.OpticalLightFilterTypeID` property along with an **OPEN** reference value list [SampleImageOpticalLightFilter](../E-R/reference-data/SampleImageOpticalLightFilter.1.0.0.md)
         - `ImageReferenceParameters.BeamTypeID` property along with an **OPEN** reference value list [SampleImageBeamType](../E-R/reference-data/SampleImageBeamType.1.0.0.md)
         - `ImageReferenceParameters.XRayDetectorTypeID` property along with an **OPEN** reference value list [SampleImageXRayDetector](../E-R/reference-data/SampleImageBeamType.1.0.0.md)
         - `ImageReferenceParameters.LightingConditionTypeID`, existing reference value list
      7. The following image properties (parameters) that were previously located at the `.data` level are **DEPRECATED**:
         - `data.Magnification` - Relocated to the `ImageParameters[].ImageParameterType` reference value of `Magnification` along with the `ImageParameterNumericValue`
         - `data.LightingConditionID` -  Relocated to the `ImageReferenceParameters.LightingConditionTypeID` and added a new (Non PPDM governed) reference value list of [SampleImageLightingCondition](../E-R/reference-data/SampleImageLightingCondition.1.0.0.md)
         - `data.Remark` - Replaced with the more structured `Remarks[]` and the [AbstractRemark](../E-R/abstract/AbstractRemark.1.0.0.md) fragment which is flattened for search
   2. Creation of 49 reference-data lists for the **Rock and Fluid Sample DDMS** content usage. All lists are under OPEN governance:
      1. [`osdu:wks:reference-data--AromaticGCMSCompounds:1.0.0`](./reference-data/AromaticGCMSCompounds.1.0.0.md)
      2. [`osdu:wks:reference-data--BulkPyrolysisMethod:1.0.0`](./reference-data/BulkPyrolysisMethod.1.0.0.md)
      3. [`osdu:wks:reference-data--CompoundSpecificIsotopeComponents:1.0.0`](./reference-data/CompoundSpecificIsotopeComponents.1.0.0.md)
      4. [`osdu:wks:reference-data--CompressibilityMeasurementType:1.0.0`](./reference-data/CompressibilityMeasurementType.1.0.0.md)
      5. [`osdu:wks:reference-data--ConductivityMeasurementMethod:1.0.0`](./reference-data/ConductivityMeasurementMethod.1.0.0.md)
      6. [`osdu:wks:reference-data--ConsolidationType:1.0.0`](./reference-data/ConsolidationType.1.0.0.md)
      7. [`osdu:wks:reference-data--CutFluidType:1.0.0`](./reference-data/CutFluidType.1.0.0.md)
      8. [`osdu:wks:reference-data--DesaturationMethod:1.0.0`](./reference-data/DesaturationMethod.1.0.0.md)
      9. [`osdu:wks:reference-data--DisplacedFluidType:1.0.0`](./reference-data/DisplacedFluidType.1.0.0.md)
      10. [`osdu:wks:reference-data--DrainageCondition:1.0.0`](./reference-data/DrainageCondition.1.0.0.md)
      11. [`osdu:wks:reference-data--ElementalAnalysisMethod:1.0.0`](./reference-data/ElementalAnalysisMethod.1.0.0.md)
      12. [`osdu:wks:reference-data--ElementalMeasurementMethod:1.0.0`](./reference-data/ElementalMeasurementMethod.1.0.0.md)
      13. [`osdu:wks:reference-data--Elements:1.0.0`](./reference-data/Elements.1.0.0.md)
      14. [`osdu:wks:reference-data--EndFaceEstimationMethod:1.0.0`](./reference-data/EndFaceEstimationMethod.1.0.0.md)
      15. [`osdu:wks:reference-data--FluidPhasesPresent:1.0.0`](./reference-data/FluidPhasesPresent.1.0.0.md)
      16. [`osdu:wks:reference-data--FluidResistivityMeasurementMethod:1.0.0`](./reference-data/FluidResistivityMeasurementMethod.1.0.0.md)
      17. [`osdu:wks:reference-data--FluidSaturantType:1.0.0`](./reference-data/FluidSaturantType.1.0.0.md)
      18. [`osdu:wks:reference-data--FluidSystemAnalysisType:1.0.0`](./reference-data/FluidSystemAnalysisType.1.0.0.md)
      19. [`osdu:wks:reference-data--FractionationComponent:1.0.0`](./reference-data/FractionationComponent.1.0.0.md)
      20. [`osdu:wks:reference-data--FractionationMethod:1.0.0`](./reference-data/FractionationMethod.1.0.0.md)
      21. [`osdu:wks:reference-data--GCMSCompoundsRatios:1.0.0`](./reference-data/GCMSCompoundsRatios.1.0.0.md)
      22. [`osdu:wks:reference-data--GCMSMSCompounds:1.0.0`](./reference-data/GCMSMSCompounds.1.0.0.md)
      23. [`osdu:wks:reference-data--GasIsotopeComponents:1.0.0`](./reference-data/GasIsotopeComponents.1.0.0.md)
      24. [`osdu:wks:reference-data--IsotopeRatioElements:1.0.0`](./reference-data/IsotopeRatioElements.1.0.0.md)
      25. [`osdu:wks:reference-data--Minerals:1.0.0`](./reference-data/Minerals.1.0.0.md)
      26. [`osdu:wks:reference-data--NMRTestCondition:1.0.0`](./reference-data/NMRTestCondition.1.0.0.md)
      27. [`osdu:wks:reference-data--NonGasIsotopeComponents:1.0.0`](./reference-data/NonGasIsotopeComponents.1.0.0.md)
      28. [`osdu:wks:reference-data--PHMeasurementMethod:1.0.0`](./reference-data/PHMeasurementMethod.1.0.0.md)
      29. [`osdu:wks:reference-data--PermeabilityMeasurementMethod:1.0.0`](./reference-data/PermeabilityMeasurementMethod.1.0.0.md)
      30. [`osdu:wks:reference-data--SampleInjectionFluidType:1.0.0`](./reference-data/SampleInjectionFluidType.1.0.0.md)
      31. [`osdu:wks:reference-data--SampleOrganicCompositionComponent:1.0.0`](./reference-data/SampleOrganicCompositionComponent.1.0.0.md)
      32. [`osdu:wks:reference-data--SampleStressLoadingMethod:1.0.0`](./reference-data/SampleStressLoadingMethod.1.0.0.md)
      33. [`osdu:wks:reference-data--SampleStressLoadingStage:1.0.0`](./reference-data/SampleStressLoadingStage.1.0.0.md)
      34. [`osdu:wks:reference-data--SampleTestCondition:1.0.0`](./reference-data/SampleTestCondition.1.0.0.md)
      35. [`osdu:wks:reference-data--SaturateGCMSCompounds:1.0.0`](./reference-data/SaturateGCMSCompounds.1.0.0.md)
      36. [`osdu:wks:reference-data--SaturationFluidType:1.0.0`](./reference-data/SaturationFluidType.1.0.0.md)
      37. [`osdu:wks:reference-data--SaturationMeasurementLocation:1.0.0`](./reference-data/SaturationMeasurementLocation.1.0.0.md)
      38. [`osdu:wks:reference-data--SaturationPressureType:1.0.0`](./reference-data/SaturationPressureType.1.0.0.md)
      39. [`osdu:wks:reference-data--SaturationProcessMethod:1.0.0`](./reference-data/SaturationProcessMethod.1.0.0.md)
      40. [`osdu:wks:reference-data--TensileStrengthMethod:1.0.0`](./reference-data/TensileStrengthMethod.1.0.0.md)
      41. [`osdu:wks:reference-data--UniaxialCycleType:1.0.0`](./reference-data/UniaxialCycleType.1.0.0.md)
      42. [`osdu:wks:reference-data--UniaxialTestControlType:1.0.0`](./reference-data/UniaxialTestControlType.1.0.0.md)
      43. [`osdu:wks:reference-data--ViscosityMethod:1.0.0`](./reference-data/ViscosityMethod.1.0.0.md)
      44. [`osdu:wks:reference-data--VitriniteMountTechnique:1.0.0`](./reference-data/VitriniteMountTechnique.1.0.0.md)
      45. [`osdu:wks:reference-data--VitriniteReflectancePopulationType:1.0.0`](./reference-data/VitriniteReflectancePopulationType.1.0.0.md)
      46. [`osdu:wks:reference-data--WOGnCycleNotation:1.0.0`](./reference-data/WOGnCycleNotation.1.0.0.md)
      47. [`osdu:wks:reference-data--WaterSaturationCompositionComponent:1.0.0`](./reference-data/WaterSaturationCompositionComponent.1.0.0.md)
      48. [`osdu:wks:reference-data--WettabilityIndexType:1.0.0`](./reference-data/WettabilityIndexType.1.0.0.md)
      49. [`osdu:wks:reference-data--WettabilityPhaseType:1.0.0`](./reference-data/WettabilityPhaseType.1.0.0.md)
3. OSDU Capability Mapping
    1. Added a content schema [DdmsFootprint](./content/DdmsFootprint.1.0.0.md), which enables eventually DDMS
       implementations to publish their provided content associated to the co-called 'catalog' schemas provided by OSDU
       Data Definitions. Currently, the DDMS footprints are kept as a copy in
       the [WorkedExamples](../Examples/WorkedExamples/Capabilities/records) folder. Eventually, they will be downloaded
       from the DDMS implementation repositories. More details in the
       [WorkedExamples](../Examples/WorkedExamples/Capabilities/README.md) section.


# Milestone M25.5 Tag v0.28.5

Detailed report of changes _after_ [2025-02-14](./_ChangeReports/ChangeReport-2025-02-14.md).

1. **Production Accounting**<br>
   Two reference value types changed governance from OSDU to PPDM requiring a schema version patch. Some values
   originally published by OSDU are superseded. Details are documented in:
   1. [`osdu:wks:reference-data--DurationContext:1.0.1`](../Guides/MigrationGuides/M25.5/reference-data--DurationContext.1.0.0.md)
   2. [`osdu:wks:reference-data--ReportingPeriod:1.0.1`](../Guides/MigrationGuides/M25.5/reference-data--ReportingPeriod.1.0.0.md)
      3. Patched [work-product-component--ProductionValues:1.1.1](../Guides/MigrationGuides/M25.5/work-product-component--ProductionValues.1.1.0.md) due to patched included AbstractReferencePropertyType:1.2.1.
2. **Subsurface**
   1. **Geology Petrophysics**
      1. Deprecates Type Specific Sample Schemas with new patch versions:
         1. master-data--Coring:1.1.1 (use **master-data--Sample:2.1.0** instead),
         2. work-product-component--RockImage:1.3.1 (use **work-product-component--SampleImage:1.0.0** instead)
         3. work-product-component--RockSampleAnalysis:1.3.1 (use **work-product-component--SampleAnalysis:1.0.0** instead)
   2. **Reservoir**
      1. Revised [work-product-component--ColumnBasedTable:1.4.0](../Guides/MigrationGuides/M25.5/work-product-component--ColumnBasedTable.1.3.0.md)
         with additional relationships to the subject (work-product-component or master-data) the table offers context to.
      2. Patched [work-product-componentReservoirEstimatedVolumes:1.1.1](../Guides/MigrationGuides/M25.5/work-product-component--ReservoirEstimatedVolumes.1.1.0.md) due to patched included AbstractReferencePropertyType:1.2.1.
      3. Updated Well Pressure Tests Capability to support Build Ups Pressure Tests
         1. [master-data--WellPressureTestAcquisitionJob:1.1.0](../Guides/MigrationGuides/M25.5/master-data--WellPressureTestAcquisitionJob.1.0.0.md) & [work-product-component--WellPressureTestRawMeasurement:1.1.0](../Guides/MigrationGuides/M25.5/work-product-component--WellPressureTestRawMeasurement.1.0.0.md) - with upgrade of Pre-Test concept to MeasurementPeriod (associated WellPressureTestMeasurementPeriodKind reference data object & list)
         2. Updated and curated reference values lists for WellPressureTestValidityStatus, WellPressureTestToolName, WellPressureTestprobeType & WellPressureTestGaugeType
   2. **Geology/Petrophysics**
      1. Patched [work-product-component--WellboreIntervalSet:1.3.1](../Guides/MigrationGuides/M25.5/work-product-component--WellboreIntervalSet.1.3.0.md) due to patched included AbstractReferencePropertyType:1.2.1.
      2. Patched [work-product-component--WellboreIntervalSet:1.5.1](../Guides/MigrationGuides/M25.5/work-product-component--WellboreMarkerSet.1.5.0.md) due to patched included AbstractReferencePropertyType:1.2.1.
3. **Well**
   1. **Well Equipment**<br>
      1. Acknowledging decommissioning of Well Delivery DDMS - Integration of WITSML 2.1 Tubular schema - and split in "modular definition" through abstract: [master-data--TubularComponent 2.3.0](../Guides/MigrationGuides/M25.5/master-data--TubularComponent.2.2.0.md) with 10 new abstracts - as well as 10 associated reference data:
         - [AbstractTubularComponentBend.1.0.0](./abstract/AbstractTubularComponentBend.1.0.0.md)
         - [AbstractTubularComponentBitRecord.1.0.0](./abstract/AbstractTubularComponentBitRecord.1.0.0.md) & [reference-data--BitFormationType.1.0.0](./reference-data/BitFormationType.1.0.0.md)
         - [AbstractTubularComponentConnection.1.0.0](./abstract/AbstractTubularComponentConnection.1.0.0.md) & [reference-data--TubularComponentCXNPosition.1.0.0](./reference-data/TubularComponentCXNPosition.1.0.0.md)
         - [AbstractTubularComponentHoleOpener.1.0.0](./abstract/AbstractTubularComponentHoleOpener.1.0.0.md) & [reference-data--HoleOpenerType.1.0.0](./reference-data/HoleOpenerType.1.0.0.md)
         - [AbstractTubularComponentJar.1.0.0](./abstract/AbstractTubularComponentJar.1.0.0.md) & [reference-data--JarType.1.0.0](./reference-data/JarType.1.0.0.md) & [reference-data--JarActionType.1.0.0](./reference-data/JarActionType.1.0.0.md)
         - [AbstractTubularComponentMotor.1.0.0](./abstract/AbstractTubularComponentMotor.1.0.0.md) & [reference-data--MudMotorBearingType.1.0.0](./reference-data/MudMotorBearingType.1.0.0.md)
         - [AbstractTubularComponentMWDTool.1.0.0](./abstract/AbstractTubularComponentMWDTool.1.0.0.md) & [reference-data--RotarySteerableDeflectionMethod.1.0.0](./reference-data/RotarySteerableDeflectionMethod.1.0.0.md)
         - [AbstractTubularComponentPressureLoss.1.0.0](./abstract/AbstractTubularComponentPressureLoss.1.0.0.md)
         - [AbstractTubularComponentRSS.1.0.0](./abstract/AbstractTubularComponentRSS.1.0.0.md)
         - [AbstractTubularComponentStabiliser.1.0.0](./abstract/AbstractTubularComponentStabiliser.1.0.0.md) & [reference-data--StabiliserType.1.0.0](./reference-data/StabiliserType.1.0.0.md) & [reference-data--StabiliserBladeDesignType.1.0.0](./reference-data/StabiliserBladeDesignType.1.0.0.md) & [reference-data--StabiliserOperatingDesign.1.0.0](./reference-data/StabiliserOperatingDesign.1.0.0.md)
   2. **Well Activity**
      1. **BREAKING CHANGE** [master-data--BHARun.2.0.0](../Guides/MigrationGuides/M25.5/master-data--BHARun.1.2.0.md)
         - Adoption of Shell's requirements for characterizing booleans (IsLeftInHole & IsNuclearSource) as well as Performance Measurements (Trip Time In, Trip Time Out, Predicted Performance & Actual Performance (string))
         - Schema nesting optimization for better understandability.
      2. **New Entity** [WellOpsNonProductiveTime](./work-product-component/WellOpsNonProductiveTime.1.0.0.md) - to capture details about Non-Productive Time in Well Operations - and its 10 related new reference data:
         - [reference-data--NPTCauseType.1.0.0](./reference-data/NPTCauseType.1.0.0.md)
         - [reference-data--NPTCauseSubType.1.0.0](./reference-data/NPTCauseSubType.1.0.0.md)
         - [reference-data--NPTEquipmentType.1.0.0](./reference-data/NPTEquipmentType.1.0.0.md)
         - [reference-data--NPTInvestigationStatusType.1.0.0](./reference-data/NPTInvestigationStatusType.1.0.0.md)
         - [reference-data--NPTRiskAssessmentType.1.0.0](./reference-data/NPTRiskAssessmentType.1.0.0.md)
         - [reference-data--NPTRootCauseType.1.0.0](./reference-data/NPTRootCauseType.1.0.0.md)
         - [reference-data--NPTSafetyClassificationType.1.0.0](./reference-data/NPTSafetyClassificationType.1.0.0.md)
         - [reference-data--NPTSeverityLevel.1.0.0](./reference-data/NPTSeverityLevel.1.0.0.md)
         - [reference-data--NPTUnplannedEventType.1.0.0](./reference-data/NPTUnplannedEventType.1.0.0.md)
         - [reference-data--WellControlEventClassification.1.0.0](./reference-data/WellControlEventClassification.1.0.0.md)
4. **dataset Group-type**
   1. A new file type [dataset--File.TabularData:1.0.0](./dataset/File.TabularData.1.0.0.md) has been added, which is intended to capture tabular data content with parsing instructions. The schema includes many concepts already known via ColumnBasedTable and ties it to column format specifications. In addition, further guidance for handling tabular data content is provided in the [Worked Examples section under Reservoir Data](../Examples/WorkedExamples/Reservoir%20Data/Content-ColumnBasedTable/README.md).
5. **Schema Fragments**
   1. [AbstractReferencePropertyType](../Guides/MigrationGuides/M25.5/abstract--AbstractReferencePropertyType.1.2.0.md) got patched with a regular expression for the `ValueType` property. Schema validation will now check whether the values are one of the strings mentioned in the description (_either "number" (floating point number), "integer",  "string", or "boolean"_)
   2. [AbstractColumnBasedTable](../Guides/MigrationGuides/M25.5/abstract--AbstractColumnBasedTable.1.2.0.md) got patched by including AbstractReferencePropertyType:1.2.1.


# Milestone M25.6 Tag v0.28.6

Detailed report of changes _after_ [2025-04-11](./_ChangeReports/ChangeReport-2025-04-11.md).

1. **Subsurface**
   1. **Geophysics**
      1. **BREAKING CHANGE:** Superseded [SeismicAcquisitionDocuments.1.1.0](../E-R/work-product-component/SeismicAcquisitionDocuments.1.1.0.md) with a new [SeismicAcquisitionDocuments.2.0.0](../E-R/work-product-component/SeismicAcquisitionDocuments.2.0.0.md) schema version. The revised schema includes updated property descriptions and establishes clear relationships to the `Document` work product component schema for several properties, with _typed_ property relationships and matching available Document types.
    2. **Geology Petrophysics**
       1. Added new [BiostratigraphicStudy.1.0.0](../E-R/work-product-component/BiostratigraphicStudy.1.0.0.md) WPC schema, along with [BiostratigraphicInterpretationType](../E-R/reference-data/BiostratigraphicInterpretationType.1.0.0.md) and [BiostratigraphicDiscipline](../E-R/reference-data/BiostratigraphicDiscipline.1.0.0.md) reference value lists
2. **Generic**
   1.  **Documents**<BR>
       1. Updated DocumentTaxonomy reference values to include additional GEOPHYSICS domain document types required by the revised [SeismicAcquisitionDocuments.2.0.0](../E-R/work-product-component/SeismicAcquisitionDocuments.2.0.0.md) schema


# Milestone M25.7 Tag v0.28.7

Detailed report of changes _after_ [2025-06-09](./_ChangeReports/ChangeReport-2025-06-09.md).

1. **Subsurface**
   1. **Reservoir**
      1. [GenericProperty](../E-R/work-product-component/GenericProperty.1.3.0.md) is updated to the new semantic version **1.3.0**. This update extends the typed `PropertyTopologyID` relationships to include both `SeismicTraceData`, to accommodate **geophysical-related properties** and `WellLog`, to accommodate potential and future use and integration of a Well log within the GenericProperty and RESQML knowledge hierarchy. Refer to the [Earth Modelling Guide](../Guides/Chapters/13-EarthModelling.md) for detailed information. The updated `GenericProperty` work product component also inherits an updated relationship to [AbstractReferencePropertyType.1.2.2](../E-R/abstract/AbstractReferencePropertyType.1.2.2.md).
      2. Updated [AbstractReferencePropertyType.1.2.2](../E-R/abstract/AbstractReferencePropertyType.1.2.2.md) property descriptions, adding  additional clarity for both the `QualityType` and `PropertyType` property types and fixing a typo, resulting in a patch update.


# Milestone M25.8 Tag v0.28.8

Detailed report of changes _after_ [2025-08-01](./_ChangeReports/ChangeReport-2025-08-01.md).

1. **Catalogs**
    1. Correction of anti-meridian wrapping GeoJSON MultiPolygons, specifically for
       1. [CoordinateReferenceSystem](../Guides/MigrationGuides/M25.8/reference-data--CoordinateReferenceSystem.1.1.0.md), and
       2. [CoordinateTransformation](../Guides/MigrationGuides/M25.8/reference-data--CoordinateTransformation.1.1.0.md), as well as
       3. the merged and dependency-sorted ReferenceValues/Manifests/reference-data/LOCAL/CRS_CT.json.
    2. The catalog content for CoordinateReferenceSystem and CoordinateTransformation has been refreshed based on
       IOGP 12.022, August 29, 2025 (version 392). As per IOGP rules, this affects only decorative elements, with no
       behavioural changes.
2. **Well**
    1. **TrajectoryStationProperties** reference value updates:
        1. **Deprecated** ``IsOrginal`` replaced with `IsEstimated`
        2. Updated ``BuildRate`` alias to `RateBuild`
        3. Minor changes to WITSML property attributions v2.0 --> v2.1
    2. **TubularComponent** upgraded from [TubularComponent.2.3.0](../E-R/master-data/TubularComponent.2.3.0.md) to [TubularComponent.2.4.0](../E-R/master-data/TubularComponent.2.4.0.md)
       1. Adding the following **NEW** properties with relationships to the abstract fragments:
          1. `Bend` - AbstractTubularComponentBend
          2. `BitRecord` - AbstractTubularComponentBitRecord
          3. `HoleOpener` -AbstractTubularComponentHoleOpener
          4. `Jar` - AbstractTubularComponentJar
          5. `Motor` - AbstractTubularComponentMotor
          6. `MWDTool` - AbstractTubularComponentJar
          7. `PressureLoss` - AbstractTubularComponentPressureLoss
          8. `RotarySteerableSystem` - AbstractTubularComponentRSS
          9. `Stabiliser`- AbstractTubularComponentStabiliser
       2. Upgraded [AbstractTubularComponentBitRecord.1.0.0](../E-R/abstract/AbstractTubularComponentBitRecord.1.0.0.md) to [AbstractTubularComponentBitRecord.1.1.0](../E-R/abstract/AbstractTubularComponentBitRecord.1.1.0.md) to repair incorrect Unit Quantities for the following properties:
          1. `BitRecord.Cost` changed to `OUM:cost`
          2. `BitRecord.HoursOnBit` changed to `UOM:time`
3. **Generic**
   1. Updates to [DocumentTaxonomy](./reference-data/DocumentTaxonomy.1.0.0.md) reference values, including:
      1.  Addition of various document types identified in the Form and Manner guidance of the UK North Sea Transition Authority, used to classify documents; and reported to the UK's oil and gas regulator.
         1. Addition of Seismic Chaining Report, a document type used in onshore seismic surveys, especially in Canada
         2. **Deprecated** `WELL_ENGINEERING.WellFunctionalSpecifications` superseded by `MULTIDISCPLINARY.WellFunctionalSpecifications`
         3. Minor fixes to the descriptions of GEOPHYSICS.GeophysicalGeneral and PETROPHYSICS.PetrophysicalGeneral


# Milestone M26.0 Tag v0.29.0

Detailed report of changes _after_ [2025-09-29](./_ChangeReports/ChangeReport-2025-09-29.md).

1. **Geomatics Integration**
   1. **EPSGManifestGenerator Improvements**
         1. Performance Enhancement: Implemented caching for dynamically generated ESRI WKT, significantly reducing processing time. Cache stored in `.http_cache/EsriWktCache` directory.
         2. Molodensky-Badekas Transformation: Added automatic compression of 10-parameter Molodensky-Badekas transformations to 7-parameter Helmert transformations (default behavior). Users can preserve original 10-parameter definitions using the `-doNotReduceBadekas` flag.
         3. WKT Generation Improvements: Rewrote `EsriWktDynamicGenerator` class to use OGC WKT2 instead of WKT1, providing more robust unit handling and improved error handling for missing grid files.
         4. Configuration Enhancements: Added support for environment variables via `.env` files for easier configuration of DATA_OWNERS_GROUP, LEGAL_TAG, and other deployment parameters.
         5. Bug Fixes: Fixed schema reference (UnitOfMeasure.1.json), replaced deprecated datetime methods, corrected geocentric CRS warnings, and improved manifest file naming conventions.
         6. Dependencies: Updated Pyproj version constraints to allow versions 3.6.1 and newer.
2. **Subsurface**
   1. **Geology / Petrophysics**
      1. Updates affecting **20 schemas** and **14 reference lists** related to `master-data--Sample` (which primarily represents rock and fluid samples/specimens), with the intent to expand and/or better organize classifications and relationships, especially pertaining to the concept of `SampleType`. The most significant changes include:
         1. Deprecating the following schemas (while moving relevant concepts to `reference-data--SampleType` and other reference lists as conceptually appropriate):
            1. `reference-data--ConventionalCoreType`
            1. `reference-data--SidewallCoreType`
            1. `reference-data--RockSampleType`
         2. Adding reference lists:
            1. `reference-data--ConventionalCoreCatcherType`
            1. `reference-data--ConventionalCoreInnerSleeveMaterial`
            1. `reference-data--SampleAcquisitionToolFamily`
            1. `reference-data--SampleSubstanceFamily`
         3. Various updates to `master-data--Sample` **Note: Major version upgrade**
            1. Add/update attributes and relationships based on the other reference data changes
            1. Update `SampleTypeID`; Add relationships to `WellFLuidType` and `StimJobFluidType`; **Remove** relationships to `ConventionalCoreType`, `SidewallCoreType`, and `RockSampleType`
            1. Add the concept of `IsCommingledProductionFluid`, having removed the concept from `reference-data--SampleOriginType`
            1. Add the concept of `WasCryogenicallyAcquired`
         4. Update `reference-data--FacilityType` and `reference-data--SiteType`, moving many concepts previously on the "sites" list to the "facilities" list where they better fit in OSDU, and taking other clean-up actions
         5. Update `reference-data--SampleOriginType`
            1. Add `Original As-Acquired` and `Derived`
            1. Deprecate `Commingled` and `Slick`
         6. Update `reference-data--MudBaseType` to add `Air`
         7. Update `reference-data--SampleType`
            1. Map each SampleType to a `SampleSubstanceFamily`, which is a new reference list
            1. Add, update, and deprecate various values in tandem with other reference data clean-up
            1. Included the concepts of non-rock and non-fluid samples likes Glass, Metal, etc.
      2. `work-product-component--SamplesAnalysis` was updated to accept only one `SampleAnalysisTypeID`. **Note: Major version upgrade**
      3. `master-data--SampleChainOfCustodyEvent` was updated to use more current abstract schema fragments.
      4. The SampleAnalysis WorkedExample page is updated with guidance
   2. **Geophysics**
      1. Created an Activity templates [folder](../OsduStandardRecords/ActivityTemplates/Subsurface.Geophysics) for future Geophysical Activity Templates
   3. **Reservoir**
      1. Delivery of Dynamc Reservoir Modeling MVP1 "Enabling Reservoir Simulation Initialization from OSDU".
         1. Adding the following Work Product Components:
            1. FluidModel (to index Fluid Models)
            2. SaturationFunctionSet (indexing Saturation Description of Rock Models)
            3. ReservoirSimulationRockPhysicsModel (indexing Rock Physics Description of Rock Models as required for simulation)
            4. ReservoirSimulationEquilibriumModel (indexing Equilibrium Model Description as required for Simulation)
            5. ReservoirSimulationModel (The entity building the complete simulation model - aggregating and assigning different Static & Dynamic Properties in their related region in the 3D Grid Property Set)
            6. ReservoirSimulationRunConfiguration (Capturing the "IT parameters" applied for a specific run)
         2. Adding reference objects:
            1. BlackOilFlashMechanismApplied and its child reference values list
            2. CompressibilityModelType and its child reference values list
            3. EquilibriumModelSaturationType and its child reference values list
            4. FluidModelPropertyFormulationMethod and its child reference values list
            5. FluidModelPropertyPhase and its child reference values list
            6. FluidModelPropertyType and its child reference values list
            7. FluidModelSaturationType and its child reference values list
            8. FluidModelSurfaceSeparationProcessType and its child reference values list
            9. FluidModelType and its child reference values list
            10. PropertyTypeClass and its child reference values list
            11. ReservoirComponentCompositionType and its child reference values list
            12. ReservoirSimulationInitialisationDataType and its child reference values list
            13. ReservoirSimulationInitialisationType and its child reference values list
            14. ReservoirSimulationPhase and its child reference values list
            15. ReservoirSimulationPropertyFacetType and its child reference values list
            16. ReservoirSimulationPropertyType and its child reference values list
            17. ReservoirSimulationRockModelMappingType and its child reference values list
            18. ReservoirSimulationTypeTag and its child reference values list
            19. ReservoirSimulationTypeTagCategory and its child reference values list
            20. RockModelCapillaryPressurePhase and its child reference values list
            21. RockModelRelativePermeabilityPhase and its child reference values list
            22. SaturationFunctionUsageType and its child reference values list
            23. ThermalModelType and its child reference values list
            24. ThreePhaseRelativePermeabilityModelType and its child reference values list
         3.	Providing Standardized Activity Template to describe a specific simulation run (input, output, parameters, errors,...)
            1.	Created an Activity templates folder for future Reservoir Management related Activity Templates
            2.	Added Template ReservoirSimulationRun.json
      2. Well Pressure Test MVP1 Extension
         1. Adding New WPC WellPressureTestInterpretation
         2. Correcting Existing Schemas from last versions generation issues
            3. Master Data WellPressureTestAcquisition v1.2.0
            4. WPC WellPressureTestRawMeasurement v1.1.0
         3. Reference Values Upgrades
            1. New Ref Data Object PressureGradientCalculationMethod with basic list (to be extended with MVP2)
            2. Revised Lists for WellPressureTestToolName, WellPressureTestProbeType, WellPressureTestGaugeType
3. **Well**
   1. [WellPlanningWellbore.1.4.0](../E-R/master-data/WellPlanningWellbore.1.4.0.md) support added to reference to the FluidsProgram in the Well Planning workflow
   2. [FluidsProgram.1.3.0](../E-R/master-data/FluidsProgram.1.3.0.md) updated to include:
      1. FluidInterval.MudClassID to support defining the fluid type as oil, water, etc using the MudClass reference-data.
      2. FluidInterval.FluidIntervalIdentifier to support references to specific Fluid Intervals.
      3. FluidSystem.RheologicalModelID to support definition of the Rehological model used.
   3. [BHARun.2.1.0](../E-R/master-data/BHARun.2.1.0.md)  updated to support references to specific FluidIntervals related to the BHARun, with added FluidsProgramReference object. This object contains a reference to the FluidsProgram object and an array of referenced `FluidIntervalIDs` related to the BHA Run.
      1. `FluidsProgramReference.FluidsProgramID`
      2. `FluidsProgramReference.FluidIntervalIdentifiers[]`
   4. Updated made to FluidProgram reference values. New values added and `type` value **deprecated**, replaced by `Comments` and `6$20rpm` deprecated, replaced by `6rpm`
   5. Changed [AmendReason.1.0.1](../E-R/reference-data/AmendReason.1.0.1.md) and [WellTreatmentType.1.0.1](../E-R/reference-data/WellTreatmentType.1.0.1.md) reference value lists to PPDM Governed Reference value lists
4. **Generic**
   1. Improved table breaks in markdown documentation, creating more sub-tables
   2. Code changes to suppress deprecated properties with explicit examples in the schema and removed deprecated properties from auto-generated examples


# Milestone M26.1 Tag v0.29.1

Detailed report of changes _after_ [2025-11-21](./_ChangeReports/ChangeReport-2025-11-21.md).

1. **Geomatics**
    1. Added OGC WKT2 (Well-Known Text 2) support to OSDU CRS and Coordinate Transformation schemas to improve interoperability with modern open-source geospatial software (PROJ, GDAL, Apache SIS). WKT2 provides enhanced coordinate system definitions aligned with ISO 19111:2019 standards, complementing the existing ESRI WKT1 format.
       1. Schema Updates: Added `OGCWellKnownText2` property to CoordinateReferenceSystem.1.2.0 and CoordinateTransformation.1.2.0 reference value schemas
       2. EpsgManifestGenerator.py improvements:
          * Added OGC WKT2 fetching from EPSG GeoRepository for all CRS and coordinate transformations
          * Implemented support for deprecated records with proper lifecycle management
          * Added alias handling supporting comma-separated naming systems (EPSG, OGP, etc.)
          * Added `InactiveIndicator` property to enable filtering of deprecated/superseded records
          * Enhanced merge summary reporting (now separates horizontal vs. vertical transformations)
       3. EsriWktDynamicGenerator.py enhancements:
          * Added OGC WKT2 caching mechanism for improved performance
          * Implemented WKT2 retrieval methods for dynamic generation scenarios
       4. GeoRepository Integration improvements:
          * Implemented dynamic token refresh for uninterrupted API access
          * Enhanced credential handling for authenticated GeoRepository queries
       5. Generated LOCAL (IOGP) Reference Value Manifests:
          * CoordinateReferenceSystem.1.json (2547 records with OGCWellKnownText2)
          * CoordinateTransformation.1.json (353 records with OGCWellKnownText2)
       6. Updated merged manifest:
          * CRS_CT.json - Combined manifest with proper ingestion ordering (base CRSs → transformations → bound CRSs)
       7. Python Dataclass Updates:
          * Regenerated CoordinateReferenceSystem.py and CoordinateTransformation.py from 1.2.0 self-contained schemas using QuickType
          * Fixed AbstractAliasNames property mapping (alias_name_type_id) to match OSDU schema structure
          * Added revision_date timezone safety handling for ISO 8601 compliance
          * Enhanced serialization robustness for GeoJSON feature collections
       8. Worked Examples:
          * Populated OGCWellKnownText2 property in 12 CRS/CT worked examples
          * Validated examples against current 1.2.0 reference value manifests by EPSG code matching
2. **Subsurface**
   1. **Geology / Petrophysics**
      1. Updated Sample Analysis Reference value lists:
         1. [reference-data--SampleAnalysisFamily](../E-R/reference-data/SampleAnalysisFamily.1.0.0.md): Added Fluid Sensitivity
         2. [reference-data--SampleAnalysisSubFamily](../E-R/reference-data/SampleAnalysisSubFamily.1.0.0.md): Added 4 entries:
            - Roller Oven Test - drilling fluid/shale compatibility testing
            - Capillary Suction Time - drilling fluid shale stabilization effectiveness
            - Proppant Embedment - fracture conductivity loss prediction
            - Pressure Dependent Permeability - stress-dependent permeability characterization
            - Pore Scale Modelling - Starting with scans or photography (e.g. CT) of physical samples, various digital models can be created and run to measure different properties digitally. Measurements often include pore scale modelling. Other existing measured data can be used to calibrate such a digital rock model.
         3. [reference-data--SampleAnalysisType](../E-R/reference-data/SampleAnalysisType.1.0.0.md): Added 4 hierarchical mappings:
            - FluidSensitivity.RollerOvenTest
            - FluidSensitivity.CapillarySuctionTime
            - Geomechanics.ProppantEmbedment
            - BasicRockProperties.PressureDependentPermeability
   2. **Geophysics**
      1. Added [Velocity WorkedExample](../Examples/WorkedExamples/Velocity) record and documentation
      2. [SeismicTraceData.1.6.0](../E-R/work-product-component/SeismicTraceData.1.6.0.md) is updated with the following changes:
         - Deprecated `TimeLapse` due to limitation and superseded by the new `TimeLapseAssociations`
         - Added `TimeLapseAssociations` attribute to include context of one or more time series, and added relationship to AbstractTimeSeriesLink.1.0.0 (Existing). This is a defining the link between a work-product-component (likely a representation in the RESQML sense) and a time series work-product-component holding the entire list of time steps in a series.
         - Added `NotionalSeismicProcessingProductID` attribute as bundling concept used to tie multiple Seismic Trace Data's that are related to the same seismic processing output.
         - Added `IsPreStack` attribute to indicate if the volume has not been stacked
      3. Added [NotionalSeismicProcessingProduct.1.0.0](../E-R/work-product-component/NotionalSeismicProcessingProduct.1.0.0.md) as the set of seismic trace data comprising a singular seismic processing output. This entity encompasses the concept of a logical processing deliverable.
3. **Well**
   1. Added [WellboreHoldUpDepth.1.0.0](../E-R/master-data/WellboreHoldUpDepth.1.0.0.md) and associated reference values to support and identify a depth or depth interval where damage to the outer casing / tubing or other material in the pipe or annulus prevents tool passage to the designed drift diameter.
      1. Reference Values:
         1. [DepthMeasurementType](../E-R/reference-data/DepthMeasurementType.1.0.0.md)
         2. [HoldUpDepthType](../E-R/reference-data/HoldUpDepthType.1.0.0.md)
         3. [HoldUpDepthCategory](../E-R/reference-data/HoldUpDepthCategory.1.0.0.md)
   2. Added [CasingComponentCatalog.1.0.0](../E-R/reference-data/CasingComponentCatalog.1.0.0.md) - standardized catalog for casing products with specifications and properties, enabling consistent product data across vendors and applications for well planning.
      1. Supporting Reference Data Schemas:
         1. [CatalogMaterialGrade](../E-R/reference-data/CatalogMaterialGrade.1.0.0.md)
         2. [MaterialGradeStandardType](../E-R/reference-data/MaterialGradeStandardType.1.0.0.md)
         3. [DriftType](../E-R/reference-data/DriftType.1.0.0.md)
      2. Reference Values:
         1. MaterialGradeStandardType.1
         2. DriftType.1
4. **External data Sources**
    1. [master-data--ConnectedSourceDataJob:1.8.0](../E-R/master-data/ConnectedSourceDataJob.1.8.0.md) augmented with additional properties of; `PreserveOnUpdate`, providing a list of attribute paths to be preserved during updates, and [EdsNotificationPolicy](../E-R/reference-data/EdsNotificationPolicy.1.0.0.md), providing a **FIXED** reference value of the notification policy containing the email preference such as `Always`, `On Error` and `Never`
    2. [ConnectedSourceRegistryEntry.1.5.0](../E-R/master-data/ConnectedSourceRegistryEntry.1.5.0.md) updated with the following properties:
       - Added EmailApiSchemes section to enable Email API integration for sending ingestion run notifications.
       - Added ReportPeriod to the SmtpSchemes section to specify the number of days covered in the emailed report.
       - Created a new reference data [PayloadTemplate](../E-R/reference-data/PayloadTemplate.1.0.0.md) for Data Provider/Operator to define the JSON payload template tailored to the Email API they are making requests to.



# Milestone M27.0 Tag v0.30.0

Detailed report of changes _after_ [2026-01-29](./_ChangeReports/ChangeReport-2026-01-29.md).