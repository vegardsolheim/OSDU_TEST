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
