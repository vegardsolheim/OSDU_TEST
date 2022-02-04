<a name="TOC"></a>**Table of Contents**

[[_TOC_]]

Changes since: 2021-11-16 (first changes by PPDM)

* [Detailed Change Log](ChangesAfter-2021-11-16.md) for reference values.

# M11 Changes

## AzimuthReferenceType

The values are now sourced from PPDM, see
[AzimuthReferenceType.1.0.0.xlsx](../../Published/AzimuthReferenceType.1.0.0.xlsx). The workbook format follows PPDM
standard.

## OperatingEnvironment

The values are now sourced from PPDM, see
[OperatingEnvironment.1.0.0.xlsx](../../Published/OperatingEnvironment.1.0.0.xlsx). The workbook format follows PPDM
standard. The reference values are organized hierarchically, but the hierarchy is not expressed in the schema (no
self-reference). This is per design and agreement with PPDM.

## UnitOfMeasureConfiguration

The contributions from [ExxonMobil (Excel workbook)](../../Resources/OSDU/UnitOfMeasureConfiguration/ExxonMobil.xlsx)
and [Shell (Excel workbook)](../../Resources/OSDU/UnitOfMeasureConfiguration/Shell.xlsx) are now converted into one
example [manifest](../../Manifests/reference-data/LOCAL/UnitOfMeasureConfiguration.1.0.0.json). It doesn't have numeric
display formats populated - this is expected for more scoped configurations created by applications or workflows.

The donations contain a number of unit symbols, which are not directly mappable to OSDU's standard UnitOfMeasure
records. Among others, all standard volumes do not appear in the UnitOfMeasureConfiguration.

## Clean-up

The following manifest files were found orphaned, i.e. there reference lists are not in use **_and_** there are no
corresponding schema definitions in the schema repository. The following manifest files were removed:
1. `InterpretationType.1.0.0` located in `/Manifests/reference-data/LOCAL/InterpretationType.1.0.0.json`
2. `StratigraphicUnitType.1.0.0` located in `/Manifests/reference-data/OPEN/StratigraphicUnitType.1.0.0.json`
3. `FluidContactType.1.0.0` located in `/Manifests/reference-data/FIXED/FluidContactType.1.0.0.json`
4. `HorizonStratigraphicRoleType.1.0.0` located in `/Manifests/reference-data/FIXED/HorizonStratigraphicRoleType.1.0.0.json`
5. `PropertyTableLookupType.1.0.0` located in `/Manifests/reference-data/FIXED/PropertyTableLookupType.1.0.0.json`

The removed manifests did not appear in the overview report [README.md](../../Manifests/README.md)

In addition, an unused workbook `Validation.1.0.0.xlsx` located in `/Published/Validation.1.0.0.xlsx` was deleted.