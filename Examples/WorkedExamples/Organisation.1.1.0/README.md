**DRAFT to be completed...**

This document describes and provides examples for the different data elements
of [`osdu:wks:master-data--Organisation:1.1.0`](../../../E-R/master-data/Organisation.1.0.0.md) and the relationship
to [`osdu:wks:master-data--GeoPoliticalEntity:1.0.0`](../../../E-R/master-data/GeoPoliticalEntity.1.0.0.md).

The important update in `master-data--Organisation:1.1.0` is the introduction of parent-child relationship attribute to
be able to support (which business case?).

Company A has a number of organisations (`LOBId` in LineOfBusiness table), which operate in different
regions (`RegionId` in Regions table). Within each organisation, there are so-called SubUnits (`LOBId` in SubUnits
table). Company A has recently joined OSDU and would like to adopt OSDU schemas.

The entity relationships are shown in the diagram below:

![Model](Illustrations/OrganisationParentChild.png)

In the examples below, see how Company A's entities are properly represented in comformance to OSDU schema definitions.

## Regions representation in `master-data--GeoPoliticalEntity` schema

For each record from the **Regions** table, the `RegionId` is represented in `data.GeoPoliticalEntityID`, the `Name` is
represented in `data.GeoPoliticalEntityName`, and the `Code` is represented in `data.NameAliases[].AliasName`.

#### Example Records

<details>

<summary markdown="span">GeoPoliticalEntity schema fragment for Europe Region "1,Europe,EU"</summary>

<OsduImportJSON>[GeoPoliticalEntity for Europe Region, Full record](./master-data/GeoPoliticalEntity-RegionEU.json#only.data)</OsduImportJSON>

```json
{
  "data": {
    "NameAliases": [
      {
        "AliasName": "EU",
        "AliasNameTypeID": "partition-id:reference-data--AliasNameType:Acronym:"
      }
    ],
    "GeoPoliticalEntityID": "1",
    "GeoPoliticalEntityTypeID": "partition-id:reference-data--GeoPoliticalEntityType:Region:",
    "GeoPoliticalEntityName": "Europe",
    "ExtensionProperties": {}
  }
}
```

</details>

<details>

<summary markdown="span">GeoPoliticalEntity schema fragment for Australia Region "2,Australia,AU"</summary>

<OsduImportJSON>[GeoPoliticalEntity for Australia Region, Full record](./master-data/GeoPoliticalEntity-RegionAU.json#only.data)</OsduImportJSON>

```json
{
  "data": {
    "NameAliases": [
      {
        "AliasName": "AU",
        "AliasNameTypeID": "partition-id:reference-data--AliasNameType:Acronym:"
      }
    ],
    "GeoPoliticalEntityID": "2",
    "GeoPoliticalEntityTypeID": "partition-id:reference-data--GeoPoliticalEntityType:Region:",
    "GeoPoliticalEntityName": "Australia",
    "ExtensionProperties": {}
  }
}
```

</details>

<details>

<summary markdown="span">GeoPoliticalEntity schema fragment for Asia Pacific Region "3,Asia Pacific,APAC"</summary>

<OsduImportJSON>[GeoPoliticalEntity for Asia Pacific Region, Full record](./master-data/GeoPoliticalEntity-RegionAPAC.json#only.data)</OsduImportJSON>

```json
{
  "data": {
    "NameAliases": [
      {
        "AliasName": "APAC",
        "AliasNameTypeID": "partition-id:reference-data--AliasNameType:Acronym:"
      }
    ],
    "GeoPoliticalEntityID": "3",
    "GeoPoliticalEntityTypeID": "partition-id:reference-data--GeoPoliticalEntityType:Region:",
    "GeoPoliticalEntityName": "Asia Pacific",
    "ExtensionProperties": {}
  }
}
```

</details>

## Line of Business representation in `master-data--Organisation` schema

For each record from the **LineOfBusiness** table, the `LOBId` is represented in `data.OrganisationID`, the `Name` is
represented in `data.OrganisationName`, and the `Code` is represented in `data.NameAliases[].AliasName`. Here for the
fact that the Line of Business operates in a Region, the `RegionId` is represented
in `data.GeoContexts[].GeoPoliticalEntityID`, which is where the relationship to `master-data--GeoPoliticalEntity` is
established.

#### Example Records

<details>

<summary markdown="span">Organisation schema fragment for Prelude-xxxx Line of Business in Australia Region "1,Prelude-xxxx,UI,2"</summary>

<OsduImportJSON>[Organisation for Prelude-xxxx Line of Business in Australia Region, Full record](./master-data/Organisation-LOBUI.json#only.data)</OsduImportJSON>

```json
{
  "data": {
    "NameAliases": [
      {
        "AliasName": "UI",
        "AliasNameTypeID": "partition-id:reference-data--AliasNameType:Acronym:"
      }
    ],
    "GeoContexts": [
      {
        "GeoPoliticalEntityID": "partition-id:master-data--GeoPoliticalEntity:AU:",
        "GeoTypeID": "partition-id:reference-data--GeoPoliticalEntityType:Region:"
      }
    ],
    "OrganisationID": "1",
    "OrganisationName": "Prelude-xxxx",
    "InternalOrganisationIndicator": true,
    "OrganisationTypeID": "partition-id:reference-data--OrganisationType:OrganisationUnit:",
    "ExtensionProperties": {}
  }
}
```

</details>

<details>

<summary markdown="span">Organisation schema fragment for Singapore-xxxx Line of Business in Asia Pacific Region "2,Singapore-xxxx,DW,3"</summary>

<OsduImportJSON>[Organisation for Prelude-xxxx Line of Business in Australia Region, Full record](./master-data/Organisation-LOBDW.json#only.data)</OsduImportJSON>

```json
{
  "data": {
    "NameAliases": [
      {
        "AliasName": "DW",
        "AliasNameTypeID": "partition-id:reference-data--AliasNameType:Acronym:"
      }
    ],
    "GeoContexts": [
      {
        "GeoPoliticalEntityID": "partition-id:master-data--GeoPoliticalEntity:APAC:",
        "GeoTypeID": "partition-id:reference-data--GeoPoliticalEntityType:Region:"
      }
    ],
    "OrganisationID": "2",
    "OrganisationName": "Singapore-xxxx",
    "InternalOrganisationIndicator": true,
    "OrganisationTypeID": "partition-id:reference-data--OrganisationType:OrganisationUnit:",
    "ExtensionProperties": {}
  }
}
```
</details>

<details>

<summary markdown="span">Organisation schema fragment for Hazira-xxxx Line of Business in Asia Pacific Region "3,Hazira-xxxx,NOV,3"</summary>

<OsduImportJSON>[Organisation for Prelude-xxxx Line of Business in Australia Region, Full record](./master-data/Organisation-LOBNOV.json#only.data)</OsduImportJSON>

```json
{
  "data": {
    "NameAliases": [
      {
        "AliasName": "NOV",
        "AliasNameTypeID": "partition-id:reference-data--AliasNameType:Acronym:"
      }
    ],
    "GeoContexts": [
      {
        "GeoPoliticalEntityID": "partition-id:master-data--GeoPoliticalEntity:APAC:",
        "GeoTypeID": "partition-id:reference-data--GeoPoliticalEntityType:Region:"
      }
    ],
    "OrganisationID": "3",
    "OrganisationName": "Hazira-xxxx",
    "InternalOrganisationIndicator": true,
    "OrganisationTypeID": "partition-id:reference-data--OrganisationType:OrganisationUnit:",
    "ExtensionProperties": {}
  }
}
```
</details>

## SubUnits of Line of Business representation in `master-data--Organisation` schema with parent-child relationship

...



