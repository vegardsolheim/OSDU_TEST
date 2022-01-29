<a name="TOC"></a>**Table of Contents**

[[_TOC_]]

Changes since: 2021-11-16 (first changes by PPDM)

* [Detailed Change Log](ChangesAfter-2021-11-16.md) for reference values.

# M11 Changes

## AzimuthReferenceType

The values are now sourced from PPDM, see
[AzimuthReferenceType.1.0.0.xlsx](../../Published/AzimuthReferenceType.1.0.0.xlsx). The workbook format follows PPDM
standard.

## UnitOfMeasureConfiguration

The contributions from [ExxonMobil (Excel workbook)](../../Resources/OSDU/UnitOfMeasureConfiguration/ExxonMobil.xlsx)
and [Shell (Excel workbook)](../../Resources/OSDU/UnitOfMeasureConfiguration/Shell.xlsx) are now converted into one
example [manifest](../../Manifests/reference-data/LOCAL/UnitOfMeasureConfiguration.1.0.0.json). It doesn't have numeric
display formats populated - this is expected for more scoped configurations created by applications or workflows.

The donations contain a number of unit symbols, which are not directly mappable to OSDU's standard UnitOfMeasure
records. Among others, all standard volumes do not appear in the UnitOfMeasureConfiguration.