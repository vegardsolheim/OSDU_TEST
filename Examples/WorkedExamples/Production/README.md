<a name="TOC"></a>

**Table of Contents**

[[_TOC_]]

# Production Reporting

A worked example for production data

## Dataset Description

- This Dataset is an extract from a Public Data - Accessible from the UK North Sea authorities (NSTA) - from the field
  Singleton.
- This has been prepared from HCL.
- The content is shared on the [_HCL-load-prod-data.xlsx_ file](HCL-load-prod-data.xlsx) - we focused on 13 series - for 5 measurements
    * Date-Time [Column N]
    * Oil Production Mass [Column O]
    * Oil Production Volume [Column P]
    * Oil Production Rate [Column Q]
    * Oil Production Density [Column R]
    * Associated Gas Production Mass [Column S]
    * Associated Gas Production Volume in KiloStandardCubicMeter [Column T]
    * Associated Gas Production Rate [Column U]
    * Associated Gas Production Density [Column V]
    * Injection Water Volume [Column AM]
    * Injection Water Rate [Column AN]
    * Production Water Volume [Column AO]
    * Production Water Rate [Column AP]

## Example Records Explained

### 3 Usages

- There are three different example records - as the
  [work-product-component--ProductionValues](../../../E-R/work-product-component/ProductionValues.1.0.0.md) can be used
  in multiple ways:
  1. The content can be stored in the Production DDMS.
  2.  The content can be stored in a report file - attached the work-product-component (WPC).
  3.  In the less favorable case - which may cause performance issues - the content can be directly stored with the WPC
      schema itself.

#### Common ProductionValuesObservationDescription
- For all examples:
  * Properties relevant for Search and Discovery will be filled up within the WPC
  * On the two former cases (1. and 2., content stored outside the WPC) - the description of the recorded series will be hosted
    within the _"ProductionValuesObservationDescription"_
  * In the latter case, 3., - the series themselves will be contained _"
    ProductionValuesObservationDescription.ColumnValues"_ array


<details>
<summary markdown="span">Common ProductionValuesObservationDescription</summary>

<OsduImportJSON>[Open the full record.](./ProductionValues.1.0.0_File.json#only.data.ProductionValuesObservationDescription)</OsduImportJSON>

```json
{
  "data": {
    "ProductionValuesObservationDescription": {
      "KeyColumns": [],
      "Columns": [
        {
          "ValueType": "string",
          "ValueCount": 1,
          "ColumnName": "ProductionValuesStream",
          "PropertyType": {}
        },
        {
          "ColumnName": "DateTime",
          "ValueType": "number",
          "ValueCount": 1,
          "UnitOfMeasureID": "namespace:reference-data--UnitOfMeasure:s:",
          "UnitQuantityID": "namespace:reference-data--UnitQuantity:T:",
          "PropertyType": {
            "PropertyTypeID": "namespace:reference-data--PropertyType:Time:",
            "Name": "TimeStamp"
          },
          "FacetIDs": [
            {
              "FacetTypeID": "namespace:reference-data--FacetType:conditions:",
              "FacetRoleID": "namespace:reference-data--FacetRole:date:"
            }
          ]
        },
        {
          "ColumnName": "OilProductionMass",
          "ValueType": "number",
          "ValueCount": 1,
          "UnitQuantityID": "namespace:reference-data--UnitQuantity:mass:",
          "UnitOfMeasureID": "namespace:reference-data--UnitOfMeasure:t:",
          "PropertyType": {
            "PropertyTypeID": "namespace:reference-data--PropertyType:e770fed8-43e3-4bda-a94e-6bdcdafb43dc:",
            "Name": "OIL Production Mass"
          },
          "FacetIDs": [
            {
              "FacetTypeID": "namespace:reference-data--FacetType:what:",
              "FacetRoleID": "namespace:reference-data--FacetRole:oil:"
            }
          ]
        },
        {
          "ColumnName": "OilProductionVolume",
          "ValueType": "number",
          "ValueCount": 1,
          "UnitQuantityID": "namespace:reference-data--UnitQuantity:volume:",
          "UnitOfMeasureID": "namespace:reference-data--UnitOfMeasure:m3:",
          "PropertyType": {
            "PropertyTypeID": "namespace:reference-data--PropertyType:2dc6dc83-e1f9-48f6-87f2-57bcdd42738b:",
            "Name": "Oil Production Volume"
          },
          "FacetIDs": [
            {
              "FacetTypeID": "namespace:reference-data--FacetType:what:",
              "FacetRoleID": "namespace:reference-data--FacetRole:oil:"
            }
          ]
        },
        {
          "ColumnName": "OilProductionRate",
          "ValueType": "number",
          "ValueCount": 1,
          "UnitQuantityID": "namespace:reference-data--UnitQuantity:volume%20per%20time:",
          "UnitOfMeasureID": "namespace:reference-data--UnitOfMeasure:1E6%20bbl%2Fd:",
          "PropertyType": {
            "PropertyTypeID": "namespace:reference-data--PropertyType:954570a3-d587-454c-8481-bf21657625e2:",
            "Name": "Oil Production Flow Rate"
          },
          "FacetIDs": [
            {
              "FacetTypeID": "namespace:reference-data--FacetType:what:",
              "FacetRoleID": "namespace:reference-data--FacetRole:oil:"
            }
          ]
        },
        {
          "ColumnName": "OilProductionDensity",
          "ValueType": "number",
          "ValueCount": 1,
          "UnitQuantityID": "namespace:reference-data--UnitQuantity:mass%20per%20volume:",
          "UnitOfMeasureID": "namespace:reference-data--UnitOfMeasure:kg%2Fm3:",
          "PropertyType": {
            "PropertyTypeID": "namespace:reference-data--PropertyType:fd8a4e2e-63d7-43d9-926a-a23da337dc6c:",
            "Name": "Oil Production Density"
          },
          "FacetIDs": [
            {
              "FacetTypeID": "namespace:reference-data--FacetType:what:",
              "FacetRoleID": "namespace:reference-data--FacetRole:oil:"
            }
          ]
        },
        {
          "ColumnName": "AssociatedGasProductionMass",
          "ValueType": "number",
          "ValueCount": 1,
          "UnitQuantityID": "namespace:reference-data--UnitQuantity:mass:",
          "UnitOfMeasureID": "namespace:reference-data--UnitOfMeasure:t:",
          "PropertyType": {
            "PropertyTypeID": "namespace:reference-data--PropertyType:e770fed8-43e3-4bda-a94e-6bdcdafb43dc:",
            "Name": "Associated Gas Production Mass"
          },
          "FacetIDs": [
            {
              "FacetTypeID": "namespace:reference-data--FacetType:what:",
              "FacetRoleID": "namespace:reference-data--FacetRole:gas:"
            }
          ]
        },
        {
          "ColumnName": "AssociatedGasProductionVolume - KiloStandardCubicMeter",
          "ValueType": "number",
          "ValueCount": 1,
          "UnitQuantityID": "namespace:reference-data--UnitQuantity:volume:",
          "UnitOfMeasureID": "namespace:reference-data--UnitOfMeasure:m3:",
          "PropertyType": {
            "PropertyTypeID": "namespace:reference-data--PropertyType:2dc6dc83-e1f9-48f6-87f2-57bcdd42738b:",
            "Name": "Associated Gas Production Volume in KiloStandardCubicMeter"
          },
          "FacetIDs": [
            {
              "FacetTypeID": "namespace:reference-data--FacetType:what:",
              "FacetRoleID": "namespace:reference-data--FacetRole:gas:"
            }
          ]
        },
        {
          "ColumnName": "AssociatedGasProductionRate",
          "ValueType": "number",
          "ValueCount": 1,
          "UnitQuantityID": "namespace:reference-data--UnitQuantity:volume%20per%20time:",
          "UnitOfMeasureID": "namespace:reference-data--UnitOfMeasure:1E6%20ft3%2Fd:",
          "PropertyType": {
            "PropertyTypeID": "namespace:reference-data--PropertyType:954570a3-d587-454c-8481-bf21657625e2:",
            "Name": "Associated Gas Production Flow Rate"
          },
          "FacetIDs": [
            {
              "FacetTypeID": "namespace:reference-data--FacetType:what:",
              "FacetRoleID": "namespace:reference-data--FacetRole:gas:"
            }
          ]
        },
        {
          "ColumnName": "AssociatedGasProductionDensity",
          "ValueType": "number",
          "ValueCount": 1,
          "UnitQuantityID": "namespace:reference-data--UnitQuantity:mass%20per%20volume:",
          "UnitOfMeasureID": "namespace:reference-data--UnitOfMeasure:kg%2Fm3:",
          "PropertyType": {
            "PropertyTypeID": "namespace:reference-data--PropertyType:fd8a4e2e-63d7-43d9-926a-a23da337dc6c:",
            "Name": "Associated Gas Production Density"
          },
          "FacetIDs": [
            {
              "FacetTypeID": "namespace:reference-data--FacetType:what:",
              "FacetRoleID": "namespace:reference-data--FacetRole:gas:"
            }
          ]
        },
        {
          "ColumnName": "InjectionWaterVolume",
          "ValueType": "number",
          "ValueCount": 1,
          "UnitQuantityID": "namespace:reference-data--UnitQuantity:volume:",
          "UnitOfMeasureID": "namespace:reference-data--UnitOfMeasure:m3:",
          "PropertyType": {
            "PropertyTypeID": "namespace:reference-data--PropertyType:2dc6dc83-e1f9-48f6-87f2-57bcdd42738b:",
            "Name": "Water Production Volume"
          },
          "FacetIDs": [
            {
              "FacetTypeID": "namespace:reference-data--FacetType:what:",
              "FacetRoleID": "namespace:reference-data--FacetRole:water:"
            }
          ]
        },
        {
          "ColumnName": "InjectionWaterRate",
          "ValueType": "number",
          "ValueCount": 1,
          "UnitQuantityID": "namespace:reference-data--UnitQuantity:volume%20per%20time:",
          "UnitOfMeasureID": "namespace:reference-data--UnitOfMeasure:1E6%20bbl%2Fd:",
          "PropertyType": {
            "PropertyTypeID": "namespace:reference-data--PropertyType:954570a3-d587-454c-8481-bf21657625e2:",
            "Name": "Water Injection Flow Rate"
          },
          "FacetIDs": [
            {
              "FacetTypeID": "namespace:reference-data--FacetType:what:",
              "FacetRoleID": "namespace:reference-data--FacetRole:water:"
            }
          ]
        },
        {
          "ColumnName": "ProductionWaterVolume",
          "ValueType": "number",
          "ValueCount": 1,
          "UnitQuantityID": "namespace:reference-data--UnitQuantity:volume:",
          "UnitOfMeasureID": "namespace:reference-data--UnitOfMeasure:m3:",
          "PropertyType": {
            "PropertyTypeID": "namespace:reference-data--PropertyType:2dc6dc83-e1f9-48f6-87f2-57bcdd42738b:",
            "Name": "Water Production Volume"
          },
          "FacetIDs": [
            {
              "FacetTypeID": "namespace:reference-data--FacetType:what:",
              "FacetRoleID": "namespace:reference-data--FacetRole:water:"
            }
          ]
        },
        {
          "ColumnName": "ProductionWaterRate",
          "ValueType": "number",
          "ValueCount": 1,
          "UnitQuantityID": "namespace:reference-data--UnitQuantity:volume%20per%20time:",
          "UnitOfMeasureID": "namespace:reference-data--UnitOfMeasure:1E6%20bbl%2Fd:",
          "PropertyType": {
            "PropertyTypeID": "namespace:reference-data--PropertyType:954570a3-d587-454c-8481-bf21657625e2:",
            "Name": "Water Production Flow Rate"
          },
          "FacetIDs": [
            {
              "FacetTypeID": "namespace:reference-data--FacetType:what:",
              "FacetRoleID": "namespace:reference-data--FacetRole:water:"
            }
          ]
        }
      ],
      "ColumnBasedTableType": "namespace:reference-data--ColumnBasedTableType:ProductionMeasurements:"
    }
  }
}
```

</details>

- In that case - each individual property will be described individually in the attribute _"ProductionValuesObservationDescription"_ with:
    * Its Name
    * Its Type
    * Its Count (number of value per individual record - in case of storing an array of arrays)
    * Unit Quantity (the physical growth measured)
    * Unit Of Measure
    * Its Type - made of
        + A property type from reference ProductionValues
        + A name (such as 'Oil Production Volume)
    * Its 'Facet' - eg. the "role" description - made of
        + A Type (Here, mainly "What" as we're dealing with measurements of something)
        + A Role (Here the measured fluid)


#### Content stored either in DDMS or in File

<details>
<summary markdown="span">ProductionValues in dataset--File.Generic</summary>

<OsduImportJSON>[Open the full record.](./ProductionValues.1.0.0_File.json#only.data.Datasets)</OsduImportJSON>

```json
{
  "data": {
    "Datasets": [
      "osduprod-opendes:dataset--File.Generic:fc189cd0-3a49-486e-a6da-a38dddaa8433:"
    ]
  }
}
```

</details>

<details>
<summary markdown="span">ProductionValues in DDMS</summary>

<OsduImportJSON>[Open the full record.](./ProductionValues.1.0.0_DDMS.json#only.data.DDMSDatasets)</OsduImportJSON>

```json
{
  "data": {
    "DDMSDatasets": [
      "urn://pddms/uuid:97e1447a-85b7-40c4-bd46-7209caec8203"
    ]
  }
}
```

</details>

#### Content embedded in the Storage Record (WPC)

In this specific case - we'll capture the measurement themselves, per column in the attribute 
_"ProductionValuesObservationDescription"_.


<details>
<summary markdown="span">ProductionValues embedded in record</summary>

<OsduImportJSON>[Open the full record.](./ProductionValues.1.0.0_NoFile_NoDDMS.json#only.data.ProductionValuesObservationDescription.ColumnValues)</OsduImportJSON>

```json
{
  "data": {
    "ProductionValuesObservationDescription": {
      "ColumnValues": [
        {
          "StringColumn": [
            "2023-10-15",
            "2003-11-15",
            "2003-12-15",
            "2004-01-15",
            "2004-02-15"
          ]
        },
        {
          "NumberColumn": [
            1876.82,
            1981.935,
            2150.628,
            2069.6,
            1940.8
          ]
        },
        {
          "NumberColumn": [
            2245,
            2385,
            2588,
            2587,
            2426
          ]
        },
        {
          "NumberColumn": [
            0.45551774,
            0.500055,
            0.52511355,
            0.52491065,
            0.52619103
          ]
        },
        {
          "NumberColumn": [
            836,
            831,
            831,
            800,
            800
          ]
        },
        {
          "NumberColumn": [
            569.22,
            546.165,
            581.94,
            587.505,
            574.785
          ]
        },
        {
          "NumberColumn": [
            716,
            687,
            732,
            739,
            723
          ]
        },
        {
          "NumberColumn": [
            0.81566258,
            0.8087135,
            0.83388968,
            0.84186403,
            0.88043948
          ]
        },
        {
          "NumberColumn": [
            0.795,
            0.795,
            0.795,
            0.795,
            0.795
          ]
        },
        {
          "NumberColumn": [
            627,
            595,
            527,
            721,
            575
          ]
        },
        {
          "NumberColumn": [
            0.12722032,
            0.12475167,
            0.10693,
            0.14629323,
            0.12471552
          ]
        },
        {
          "NumberColumn": [
            541,
            602,
            528,
            515,
            490
          ]
        },
        {
          "NumberColumn": [
            0.10977065,
            0.12621933,
            0.1071329,
            0.10449516,
            0.10627931
          ]
        }
      ]
    }
  }
}
```

</details>