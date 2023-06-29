<a name="TOC"></a>

[[_TOC_]]

# Reservoir Management

## ReservoirEstimatedVolumes

This is an incomplete-worked example, just focussing on the column base table in the [ReservoirEstimatedVolumes](../../../E-R/work-product-component/ReservoirEstimatedVolumes.1.0.0.md).

Here is the simple use case:

![VolumeTableExample.png](Illustrations/VolumeTableExample.png)

ReservoirEstimatedVolumes does not mix In-Place volumes and Estimated Ultimate Recoverable volumes - they are split into different records.

<details>
<summary markdown="span"><code>EstimatedVolumeTypeID</code> Definition in ReservoirEstimatedVolumes</summary>

<OsduImportJSON>[Open the full example record.](work-product-component/ReservoirEstimatedVolumes.json#only.data.EstimatedVolumeTypeID)</OsduImportJSON>

```json
{
  "data": {
    "EstimatedVolumeTypeID": "namespace:reference-data--ReservoirEstimatedVolumeType:EstimatedInPlaceVolumes:"
  }
}
```
</details>

### Column Definition

In the example we declare a string column as key column
 
<details>
<summary markdown="span">Key Column Definition embedded in <code>ReservoirEstimatedVolumes</code></summary>

<OsduImportJSON>[Open the full example record.](work-product-component/ReservoirEstimatedVolumes.json#only.data.Volumes.KeyColumns)</OsduImportJSON>

```json
{
  "data": {
    "Volumes": {
      "KeyColumns": [
        {
          "ValueType": "string",
          "ValueCount": 1,
          "PropertyType": {
            "Name": "ReservoirEstimatedVolumePropertyType"
          },
          "RelationshipTargetKind": "osdu:wks:reference-data--ReservoirEstimatedVolumePropertyType:"
        }
      ]
    }
  }
}
```
</details>

It is referring to reference values declared in [reference-data--ReservoirEstimatedVolumePropertyType](../../../E-R/reference-data/ReservoirEstimatedVolumePropertyType.1.0.0.md)
The 4 value columns are declared
1. The unit of measure references for the values in the row. Note that the example units do not exist as Energistics does not publish standard or reservoir condition volumes
2. The P10 surface condition volume.
2. The P50 surface condition volume.
4. The P90 surface condition volume.

<details>
<summary markdown="span">Value Column Definition embedded in <code>ReservoirEstimatedVolumes</code></summary>

<OsduImportJSON>[Open the full example record.](work-product-component/ReservoirEstimatedVolumes.json#only.data.Volumes.Columns)</OsduImportJSON>

```json
{
  "data": {
    "Volumes": {
      "Columns": [
        {
          "ValueType": "string",
          "ValueCount": 1,
          "PropertyType": {
            "Name": "UnitOfMeasure"
          },
          "RelationshipTargetKind": "osdu:wks:reference-data--UnitOfMeasure:"
        },
        {
          "ValueType": "number",
          "ValueCount": 1,
          "UnitQuantityID": "namespace:reference-data--UnitQuantity:volume:",
          "PropertyType": {
            "PropertyTypeID": "namespace:reference-data--PropertyType:2dc6dc83-e1f9-48f6-87f2-57bcdd42738b:",
            "Name": "volume"
          },
          "FacetIDs": [
            {
              "FacetTypeID": "namespace:reference-data--FacetType:statistics:",
              "FacetRoleID": "namespace:reference-data--FacetRole:P10:"
            },
            {
              "FacetTypeID": "namespace:reference-data--FacetType:condition:",
              "FacetRoleID": "namespace:reference-data--FacetRole:surface:"
            }
          ]
        },
        {
          "ValueType": "number",
          "ValueCount": 1,
          "UnitQuantityID": "namespace:reference-data--UnitQuantity:volume:",
          "PropertyType": {
            "PropertyTypeID": "namespace:reference-data--PropertyType:2dc6dc83-e1f9-48f6-87f2-57bcdd42738b:",
            "Name": "volume"
          },
          "FacetIDs": [
            {
              "FacetTypeID": "namespace:reference-data--FacetType:statistics:",
              "FacetRoleID": "namespace:reference-data--FacetRole:P50:"
            },
            {
              "FacetTypeID": "namespace:reference-data--FacetType:condition:",
              "FacetRoleID": "namespace:reference-data--FacetRole:surface:"
            }
          ]
        },
        {
          "ValueType": "number",
          "ValueCount": 1,
          "UnitQuantityID": "namespace:reference-data--UnitQuantity:volume:",
          "PropertyType": {
            "PropertyTypeID": "namespace:reference-data--PropertyType:2dc6dc83-e1f9-48f6-87f2-57bcdd42738b:",
            "Name": "volume"
          },
          "FacetIDs": [
            {
              "FacetTypeID": "namespace:reference-data--FacetType:statistics:",
              "FacetRoleID": "namespace:reference-data--FacetRole:P90:"
            },
            {
              "FacetTypeID": "namespace:reference-data--FacetType:condition:",
              "FacetRoleID": "namespace:reference-data--FacetRole:surface:"
            }
          ]
        }
      ]
    }
  }
}
```
</details>

### Value Table

The value table below, referring to the `KeyColumns` and `Columns` declarations:

<details>
<summary markdown="span">Value table embedded in <code>ReservoirEstimatedVolumes</code></summary>

<OsduImportJSON>[Open the full example record.](work-product-component/ReservoirEstimatedVolumes.json#only.data.Volumes.ColumnSize|ColumnValues)</OsduImportJSON>

```json
{
  "data": {
    "Volumes": {
      "ColumnSize": 2,
      "ColumnValues": [
        {
          "StringColumn": [
            "namespace:reference-data--ReservoirEstimatedVolumePropertyType:TotalGas:",
            "namespace:reference-data--ReservoirEstimatedVolumePropertyType:Oil:"
          ],
          "UndefinedValueRows": []
        },
        {
          "StringColumn": [
            "namespace:reference-data--UnitOfMeasure:bscf:",
            "namespace:reference-data--UnitOfMeasure:mmsbbl:"
          ],
          "UndefinedValueRows": []
        },
        {
          "NumberColumn": [
            1064.1,
            1753.0
          ],
          "UndefinedValueRows": []
        },
        {
          "NumberColumn": [
            699.0,
            1271.0
          ],
          "UndefinedValueRows": []
        },
        {
          "NumberColumn": [
            424.1,
            773.2
          ],
          "UndefinedValueRows": []
        }
      ]
    }
  }
}
```
</details>

---

[Back to TOC](#TOC)