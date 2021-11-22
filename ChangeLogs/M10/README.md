[[_TOC_]]

# M10 Changes

## OSDUJsonExtensions

The code `x-osdu-virtual-properties` was added to the FIXED governance reference value type.

## UnitQuantity

Energistics unit quantity mappings (see [sources](../../Resources/Energistics/EnergisticsMappings/UQ-Mappings)) have
been added as `NameAlias` extensions. The overview is reported
in [the report](UnitQuantity-Differences.md#namealias-changes).

## UnitOfMeasure

A number of non-dimensional units are incorrectly associated with dimension/UnitQuantity none. The changes are
summarized in [this report](UnitOfMeasure-Differences.md). A [CSV version](UnitOfMeasure-Differences.csv) is prepared
for further analysis in Excel.

Energistics unit of measure mappings (see [sources](../../Resources/Energistics/EnergisticsMappings/UoM-Mappings)) have
been added as `NameAlias` extensions. The overview is reported
in [the report](UnitOfMeasure-Differences.md#namealias-changes).

## PropertyType

Changes of matching strategy:

1. When searching for UnitQuantity matches, perform them case-insensitive to catch "api gamma ray" versus "API gamma
   ray". This strategy is confirmed by
   the [PWLS Usage Guide](../../Resources/Energistics/PWLS_Usage_Guide_v3.0_Doc_v1.0.pdf), Glossary page 14, chapter _
   Quantity Class_.
2. Translate PWLS Primary QuantityClass "unitless" to UnitQuantity "none".
3. Stop traversing the PWLS Property hierarchy to find matching UnitQuantity.

The changes are summarized in [this report](PropertyType-Differences.md). A [CSV version](PropertyType-Differences.csv)
is prepared for further analysis in Excel.

In some cases UnitQuantity:dimensionless have been changed to the UnitQuantity:none. A number of such cases are
associated with ratios, which - by name - would better be associated to UnitQuantity:dimensionless. However, it has been
decided to stay true to the [Energistics PWLS definitions](../../Resources/Energistics/PWLS%20v3.0%20Properties.xlsx)
_Primary QuantityClass_, which assigns those properties indeed to a non-dimensional quantity.

## StandardsOrganisation

Added a value for ICS for "International Commission on Stratigraphy" https://stratigraphy.org.

## Well Planning Domain

M10 integrates the reference data support for well planning schemas. The following reference data types are added:

| kind | Description | Number of Records | Governance<br>Model | Workbook | Manifest |
|---|---|---|---|---|---|
| `osdu:wks:reference-data--ActivityCode:1.0.0` | ActivityCode for Well Construction and Intervention (for L1), Construct well (for L2), Intervene well (for L2), … | FIXED | 7394 | [ActivityCode.1.0.0.xlsx](../../Authoring/ActivityCode.1.0.0.xlsx) | [ActivityCode.1.0.0.json](../../Manifests/reference-data/FIXED/ActivityCode.1.0.0.json) |
| `osdu:wks:reference-data--ActivityLevel:1.0.0` | Proposed reference values: L1, L2, L3, L4, L5, L6 | FIXED | 10 | [ActivityLevel.1.0.0.xlsx](../../Authoring/ActivityLevel.1.0.0.xlsx) | [ActivityLevel.1.0.0.json](../../Manifests/reference-data/FIXED/ActivityLevel.1.0.0.json) |
| `osdu:wks:reference-data--AdditiveType:1.0.0` | Items added to cement slurry or cement spacers, washes and fluids | FIXED | 48 | [AdditiveType.1.0.0.xlsx](../../Authoring/AdditiveType.1.0.0.xlsx) | [AdditiveType.1.0.0.json](../../Manifests/reference-data/FIXED/AdditiveType.1.0.0.json) |
| `osdu:wks:reference-data--BhaStatus:1.0.0` | The status of the Bottom Hole Assembly. Proposed reference values: final, progress, plan, unknown | OPEN | 2 | [BhaStatus.1.0.0.xlsx](../../Authoring/BhaStatus.1.0.0.xlsx) | [BhaStatus.1.0.0.json](../../Manifests/reference-data/OPEN/BhaStatus.1.0.0.json) |
| `osdu:wks:reference-data--CementJobType:1.0.0` | A single cement job. Possible Values: Primary, Plug, Squeeze, Unknown | OPEN | 4 | [CementJobType.1.0.0.xlsx](../../Authoring/CementJobType.1.0.0.xlsx) | [CementJobType.1.0.0.json](../../Manifests/reference-data/OPEN/CementJobType.1.0.0.json) |
| `osdu:wks:reference-data--ChronoStratigraphy:1.0.0` | Chronostratigraphic classification | OPEN | 180 | [ChronoStratigraphy.1.0.0.xlsx](../../Authoring/xChronoStratigraphy.1.0.0.xlsx) | [ChronoStratigraphy.1.0.0.json](../../Manifests/reference-data/OPEN/ChronoStratigraphy.1.0.0.json) |
| `osdu:wks:reference-data--ContactRoleType:1.0.0` | Role of the contact within the associated organisation, such as Account owner, Sales Representative, Technical Support, Project Manager, Party Chief, Client Representative, Senior Observer. | OPEN | 7 | [ContactRoleType.1.0.0.xlsx](../../Authoring/ContactRoleType.1.0.0.xlsx) | [ContactRoleType.1.0.0.json](../../Manifests/reference-data/OPEN/ContactRoleType.1.0.0.json) |
| `osdu:wks:reference-data--FluidPropertyFacetName:1.0.0` | Reference list of facet names, includes items such as such as  Minimum, Maximum  and Average | OPEN | 5 | [FluidPropertyFacetName.1.0.0.xlsx](../../Authoring/FluidPropertyFacetName.1.0.0.xlsx) | [FluidPropertyFacetName.1.0.0.json](../../Manifests/reference-data/OPEN/FluidPropertyFacetName.1.0.0.json) |
| `osdu:wks:reference-data--FluidPropertyName:1.0.0` | Fluid properties such as Ph, Pv, Yp, Oil/Water Ratio | OPEN | 21 | [FluidPropertyName.1.0.0.xlsx](../../Authoring/FluidPropertyName.1.0.0.xlsx) | [FluidPropertyName.1.0.0.json](../../Manifests/reference-data/OPEN/FluidPropertyName.1.0.0.json) |
| `osdu:wks:reference-data--FluidRheologicalModelType:1.0.0` | Mathematical model used in cement calculations | FIXED | 4 | [FluidRheologicalModelType.1.0.0.xlsx](../../Authoring/FluidRheologicalModelType.1.0.0.xlsx) | [FluidRheologicalModelType.1.0.0.json](../../Manifests/reference-data/FIXED/FluidRheologicalModelType.1.0.0.json) |
| `osdu:wks:reference-data--FluidRole:1.0.0` | Purpose the fluid will play in the wellbore, such as Cement Displacement, Hole Cleaning, Sweep, Completion Fluid | OPEN | 11 | [FluidRole.1.0.0.xlsx](../../Authoring/FluidRole.1.0.0.xlsx) | [FluidRole.1.0.0.json](../../Manifests/reference-data/OPEN/FluidRole.1.0.0.json) |
| `osdu:wks:reference-data--FluidType:1.0.0` | Type of drilling or completions fluid | FIXED | 27 | [FluidType.1.0.0.xlsx](../../Authoring/FluidType.1.0.0.xlsx) | [FluidType.1.0.0.json](../../Manifests/reference-data/FIXED/FluidType.1.0.0.json) |
| `osdu:wks:reference-data--FormationPressureTestType:1.0.0` | FIT, LOT, XLOT etc. Proposed reference values: Formation Integrity Test, Leak Off Test, Extended Leak Off Test | OPEN | 8 | [FormationPressureTestType.1.0.0.xlsx](../../Authoring/FormationPressureTestType.1.0.0.xlsx) | [FormationPressureTestType.1.0.0.json](../../Manifests/reference-data/OPEN/FormationPressureTestType.1.0.0.json) |
| `osdu:wks:reference-data--LithoStratigraphy:1.0.0` | Name of lithostratigraphy, regionally dependent | OPEN | 5 | [LithoStratigraphy.1.0.0.xlsx](../../Authoring/LithoStratigraphy.1.0.0.xlsx) | [LithoStratigraphy.1.0.0.json](../../Manifests/reference-data/OPEN/LithoStratigraphy.1.0.0.json) |
| `osdu:wks:reference-data--LithologyType:1.0.0` | Geological description for the type of lithology | OPEN | 185 | [LithologyType.1.0.0.xlsx](../../Authoring/LithologyType.1.0.0.xlsx) | [LithologyType.1.0.0.json](../../Manifests/reference-data/OPEN/LithologyType.1.0.0.json) |
| `osdu:wks:reference-data--PlugType:1.0.0` | Purpose of Cement Plug such as wellbore abandonment, side-tracking or kick-off. | FIXED | 4 | [PlugType.1.0.0.xlsx](../../Authoring/PlugType.1.0.0.xlsx) | [PlugType.1.0.0.json](../../Manifests/reference-data/FIXED/PlugType.1.0.0.json) |
| `osdu:wks:reference-data--ReasonTripType:1.0.0` | BHA trip reason such as Change Bottomhole Assembly, Downhole Motor Failure, Drill Stem Failure | OPEN | 20 | [ReasonTripType.1.0.0.xlsx](../../Authoring/ReasonTripType.1.0.0.xlsx) | [ReasonTripType.1.0.0.json](../../Manifests/reference-data/OPEN/ReasonTripType.1.0.0.json) |
| `osdu:wks:reference-data--RigType:1.0.0` | Types of Drilling Rigs. Possible reference values: Barge, Coiled Tubing, Floater, Jackup, Land, Platform, Semi_Submersible, Unknown | OPEN | 40 | [RigType.1.0.0.xlsx](../../Authoring/RigType.1.0.0.xlsx) | [RigType.1.0.0.json](../../Manifests/reference-data/OPEN/RigType.1.0.0.json) |
| `osdu:wks:reference-data--RiskCategory:1.0.0` | Proposed reference values: hydraulics, mechanical, time related, wellbore stability, directional drilling, bit, equipment failure, completion, casing, other, HSE, unknown | FIXED | 11 | [RiskCategory.1.0.0.xlsx](../../Authoring/RiskCategory.1.0.0.xlsx) | [RiskCategory.1.0.0.json](../../Manifests/reference-data/FIXED/RiskCategory.1.0.0.json) |
| `osdu:wks:reference-data--RiskConsequenceCategory:1.0.0` | Consequence category of the risk for possible effects on Asset, Business & Reputation, Environment, Health & Safety… | OPEN | 5 | [RiskConsequenceCategory.1.0.0.xlsx](../../Authoring/RiskConsequenceCategory.1.0.0.xlsx) | [RiskConsequenceCategory.1.0.0.json](../../Manifests/reference-data/OPEN/RiskConsequenceCategory.1.0.0.json) |
| `osdu:wks:reference-data--RiskConsequenceSubCategory:1.0.0` | References the consequence sub-category of the risk. Possible effects arising were a risk event to occur. | OPEN | 38 | [RiskConsequenceSubCategory.1.0.0.xlsx](../../Authoring/RiskConsequenceSubCategory.1.0.0.xlsx) | [RiskConsequenceSubCategory.1.0.0.json](../../Manifests/reference-data/OPEN/RiskConsequenceSubCategory.1.0.0.json) |
| `osdu:wks:reference-data--RiskDiscipline:1.0.0` | Organisational unit accountable for maintaining appropriate focus on a risk and its management and for appropriate consultation with stakeholders | FIXED | 12 | [RiskDiscipline.1.0.0.xlsx](../../Authoring/RiskDiscipline.1.0.0.xlsx) | [RiskDiscipline.1.0.0.json](../../Manifests/reference-data/FIXED/RiskDiscipline.1.0.0.json) |
| `osdu:wks:reference-data--RiskHierarchyLevel:1.0.0` | Area within organisation where risks will be most applicable, includes Well-level, Field-level, Region-level, Global-level | FIXED | 4 | [RiskHierarchyLevel.1.0.0.xlsx](../../Authoring/RiskHierarchyLevel.1.0.0.xlsx) | [RiskHierarchyLevel.1.0.0.json](../../Manifests/reference-data/FIXED/RiskHierarchyLevel.1.0.0.json) |
| `osdu:wks:reference-data--RiskResponseStatus:1.0.0` | Describes the status of the action such as In progress, done, cancelled… | OPEN | 6 | [RiskResponseStatus.1.0.0.xlsx](../../Authoring/RiskResponseStatus.1.0.0.xlsx) | [RiskResponseStatus.1.0.0.json](../../Manifests/reference-data/OPEN/RiskResponseStatus.1.0.0.json) |
| `osdu:wks:reference-data--RiskSubCategory:1.0.0` | The reference values for risk sub-categories following the WITSML standard. | FIXED | 111 | [RiskSubCategory.1.0.0.xlsx](../../Authoring/RiskSubCategory.1.0.0.xlsx) | [RiskSubCategory.1.0.0.json](../../Manifests/reference-data/FIXED/RiskSubCategory.1.0.0.json) |
| `osdu:wks:reference-data--RiskType:1.0.0` | Proposed reference values: risk, event, near miss, best practice, lessons learned, other, unknown | FIXED | 5 | [RiskType.1.0.0.xlsx](../../Authoring/RiskType.1.0.0.xlsx) | [RiskType.1.0.0.json](../../Manifests/reference-data/FIXED/RiskType.1.0.0.json) |
| `osdu:wks:reference-data--SurveyToolType:1.0.0` | Standardized Type of survey tool used. The content is generally derived from the ISCWSA Set of Generic Tool Codes. | OPEN | 101 | [SurveyToolType.1.0.0.xlsx](../../Authoring/SurveyToolType.1.0.0.xlsx) | [SurveyToolType.1.0.0.json](../../Manifests/reference-data/OPEN/SurveyToolType.1.0.0.json) |
| `osdu:wks:reference-data--TargetShape:1.0.0` | Target shape such as point, rectangular etc. | OPEN | 5 | [TargetShape.1.0.0.xlsx](../../Authoring/TargetShape.1.0.0.xlsx) | [TargetShape.1.0.0.json](../../Manifests/reference-data/OPEN/TargetShape.1.0.0.json) |
| `osdu:wks:reference-data--TargetType:1.0.0` | Target Category such as geological target or driller target | OPEN | 5 | [TargetType.1.0.0.xlsx](../../Authoring/TargetType.1.0.0.xlsx) | [TargetType.1.0.0.json](../../Manifests/reference-data/OPEN/TargetType.1.0.0.json) |
| `osdu:wks:reference-data--TestSubType:1.0.0` | Well Barrier Element test sub-types for the barrier component being tested such as Subsea BOP interval test, Surface BOP test, Surface PCE test, Wireline PCE Test | FIXED | 48 | [TestSubType.1.0.0.xlsx](../../Authoring/TestSubType.1.0.0.xlsx) | [TestSubType.1.0.0.json](../../Manifests/reference-data/FIXED/TestSubType.1.0.0.json) |
| `osdu:wks:reference-data--TestType:1.0.0` | Well Barrier Element test types | FIXED | 19 | [TestType.1.0.0.xlsx](../../Authoring/TestType.1.0.0.xlsx) | [TestType.1.0.0.json](../../Manifests/reference-data/FIXED/TestType.1.0.0.json) |
| `osdu:wks:reference-data--WellActivityPhaseType:1.0.0` | Key milestones in a well activity program, usually based on the major sections of the well or non well-related work | OPEN | 23 | [WellActivityPhaseType.1.0.0.xlsx](../../Authoring/WellActivityPhaseType.1.0.0.xlsx) | [WellActivityPhaseType.1.0.0.json](../../Manifests/reference-data/OPEN/WellActivityPhaseType.1.0.0.json) |
| `osdu:wks:reference-data--WellActivityProgramType:1.0.0` | Type of well activity program. Can be "Primary" or "Contingency" | OPEN | 2 | [WellActivityProgramType.1.0.0.xlsx](../../Authoring/WellActivityProgramType.1.0.0.xlsx) | [WellActivityProgramType.1.0.0.json](../../Manifests/reference-data/OPEN/WellActivityProgramType.1.0.0.json) |
