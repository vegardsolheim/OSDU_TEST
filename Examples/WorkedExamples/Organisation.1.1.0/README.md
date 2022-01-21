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

## 1    Regions representation in `master-data--GeoPoliticalEntity` schema

### 1.1 Europe region

- `Region Id 1` is represented in `data.GeoPoliticalEntityID`,
- Europe in `data.GeoPoliticalEntityName`,
- Region type in `data.GeoPoliticalEntityTypeID`.

<details>

<summary markdown="span">GeoPoliticalEntity schema fragment for Europe Region example record</summary>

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

### 1.2 Australia region

- `Region Id 2` is represented in `data.GeoPoliticalEntityID`,
- Australia in `data.GeoPoliticalEntityName`, -Region type in `data.GeoPoliticalEntityTypeID`.

<details>

<summary markdown="span">GeoPoliticalEntity schema fragment for Australia Region example record</summary>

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

### 1.3 Asia Pacific region

- `Region Id 3` is represented in `data.GeoPoliticalEntityID`,
- Asia Pacific in `data.GeoPoliticalEntityName`,
- as Region type in `data.GeoPoliticalEntityTypeID`.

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

## 2    Line of Business representation in `master-data--Organisation` schema

## 3    SubUnits of Line of Business representation in `master-data--Organisation` schema with parent-child relationship

...



