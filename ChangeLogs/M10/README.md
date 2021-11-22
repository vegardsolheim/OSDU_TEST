[[_TOC_]]
<a name="TOC"></a>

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

[Back to TOC](#TOC)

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

[Back to TOC](#TOC)

## LogCurveType:1.1.0

The schema `osdu:wks:reference-data--LogCurveType:1.0.0` was created
before [PWLS 3 Logs](../../Resources/Energistics/PWLS%20v3.0%20Logs.xlsx) was published. It lacks explicit relationships
to UnitQuantity, PropertyType and StandardsOrganisation for the `data.AcquisitionCompanyID`. Previously, these
relationships were only described in `data.Description`.

### LogCurveType:1.1.0 New Properties

| LogCurveType:1.1.0 Property Name | Target Type |
|---|---|
|data.PropertyType.PropertyTypeID | `osdu:wks:reference-data--PropertyType:1.0.0`|
|data.PropertyType.Name|The name of the PropertyType, de-normalized, derived from the record referenced in PropertyTypeID.|
|data.UnitQuantityID | `osdu:wks:reference-data--UnitQuantity:1.0.0`| 
|data.AcquisitionCompanyID | `osdu:wks:reference-data--StandardsOrganisation:1.0.0` |

[Back to TOC](#TOC)

### LogCurveType:1.1.0 Population Strategy

1. UnitQuantity Relationship - from PWLS 3 Logs, 'Curves' sheet, column 'Curve Unit Quantity Class':
    1. If the value is `'unitless'`, replace it by `'none'` - a UnitQuantity `'unitless'` is not declared.
    2. Look-up the value in the UnitQuantity manifest by matching the lower-case version of the UnitQuantity data.Code,
       also removing any brackets '(' or ')' from the UnitQuantity `data.Code`.
    3. If no match is found, leave the `data.UnitQuantityID` empty.
2. PropertyType Relationship - from PWLS 3 Logs, 'Curves' sheet, column 'PWLS v3 Property':
    1. Scan the PropertyType `data.Name` for matching names and create a list of candidates.
    2. if no candidates were found, leave the PropertyType relationship empty.
    3. Scan the list of candidates from (1.) and find the first entry with matching UnitQuantity (compared
       case-insensitive and '(' or ')' removed).
    4. If no UnitQuantity match was found in the candidates, return the first candidate.
    5. For the related PropertyType,
        1. populate the `data.PropertyType.PropertyTypeID` with the `id`;
        2. populate the `data.PropertyType.Name` with the PropertyType `data.Name` value.
3. StandardsOrganisation Relationship (AcquisitionCompanyID) - from PWLS 3 Logs, 'Curves' sheet, column 'Company Code'
   looked up in the StandardsOrganisation manifest. All company codes referenced by PWLS 3 Logs are added/present in the
   StandardsOrganisation.1.0.0 manifest.

In total, only one record `Schlumberger:DOC` lacks relationships to UnitQuantity and PropertyType because the quantity
is not (yet) supported and would require an augmentation of the UnitQuantity.1.0.0 manifest - which is not planned.

### Additional Values LogCurveType

Additional values have been added to support checkshots and time-depth curves represented as 
`work-product-component--WellLog`:

Name | Description | Code
---|---|---
Schlumberger:OneWayTime | One Way Time from checkshot | Schlumberger:OneWayTime
Schlumberger:TwoWayTime | Two Way Time from checkshot | Schlumberger:TwoWayTime
Schlumberger:SeismicTimeSmoothed | Smoothed seismic time curve.| Schlumberger:SeismicTimeSmoothed

[Back to TOC](#TOC)

## LogCurveFamily:1.1.0

The schema for LogCurveFamily:1.1.0 was created without UnitQuantity relationship. Similar to LogCurveType, the
LogCurveFamily is augmented with relationships. Previously the relationships were only indicated in `data.Description`.

### LogCurveFamily:1.1.0 New Properties

| LogCurveFamily:1.1.0 Property Name | Target Type |
|---|---|
|data.PropertyType.PropertyTypeID | `osdu:wks:reference-data--PropertyType:1.0.0`|
|data.PropertyType.Name|The name of the PropertyType, de-normalized, derived from the record referenced in PropertyTypeID.|
|data.UnitQuantityID | `osdu:wks:reference-data--UnitQuantity:1.0.0`| 

[Back to TOC](#TOC)

### LogCurveFamily:1.1.0 Population Strategy

The [original resources](../../Resources/Energistics/family_to_main_family_catalog.json) contain a Measurement and a
Unit property, which can be used to establish relationships.

1. Taking the Measurement, scan the for matching PropertyType `data.Name` values by
    1. direct matches
    2. lower case matches
    3. matching the names by replacing the `_` with spaces.<br>
       If a match is found, the `data.PropertyType.PropertyTypeID` is populated with the GUID and
       the `data.PropertyType.Name` with the actual PWLS 3 property name. The UnitQuantity is derived from the
       PropertyType.
2. Using the Unit,
    1. scan the UnitQuantity's `data.MemberUnits[]`, if the unit is found, select the UnitQuantity, to which the unit
       was associated as a member. The `data.PropertyType.PropertyTypeID` stays empty, `data.PropertyType.Name` carries
       the original property name as in the source.
    2. scan the units for matching unit symbol, id a unit is found. select the UnitQuantity (=the dimension), to which
       the unit was associated. The `data.PropertyType.PropertyTypeID` stays empty, `data.PropertyType.Name` carries the
       original property name as in the source.
    3. If no match was found, the family record is dropped.

### Additional Values LogCurveFamily

Additional values have been added to support checkshots and time-depth curves represented as 
`work-product-component--WellLog`:

Name | Description | Code
---|---|---
Checkshot One-way Time | The checkshot one-way time LogCurveFamily. |	CheckshotOneWayTime
Checkshot Two-way Time | The checkshot two-way time LogCurveFamily. |	CheckshotTwoWayTime
One-way Time | General one-way time LogCurveFamily to be used for time-depth relationships. | OneWayTime
Two-way Time | General two-way time LogCurveFamily to be used for time-depth relationships. | TwoWayTime

## LogCurveMainFamily.1.0.0

### Additional Values LogCurveMainFamily

Additional values have been added to support checkshots and time-depth curves represented as 
`work-product-component--WellLog`:

Name | Description | Code
---|---|---
TimeDepth | This Main Family contains CheckshotOneWayTime, CheckshotTwoWayTime, OneWayTime, and TwoWayTime. | TimeDepth

[Back to TOC](#TOC)

