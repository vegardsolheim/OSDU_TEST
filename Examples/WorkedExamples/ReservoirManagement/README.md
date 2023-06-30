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

In the example we declare a string column as first column
 
<details>
<summary markdown="span">First Column Definition embedded in <code>ReservoirEstimatedVolumes</code></summary>

<OsduImportJSON>[Open the full example record.](work-product-component/ReservoirEstimatedVolumes.json#only.data.Volumes.Columns[0])</OsduImportJSON>

```json
{
  "data": {
    "Volumes": {
      "Columns": [
        {
          "ValueType": "string",
          "ValueCount": 1,
          "ColumnName": "In-Place Volumes",
          "PropertyType": {},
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

<details>
<summary markdown="span">2. Unit of Measure Column Definition</summary>

<OsduImportJSON>[Open the full example record.](work-product-component/ReservoirEstimatedVolumes.json#only.data.Volumes.Columns[1])</OsduImportJSON>

```json
{
  "data": {
    "Volumes": {
      "Columns": [
        {
          "ValueType": "string",
          "ValueCount": 1,
          "ColumnName": "UoM",
          "PropertyType": {},
          "RelationshipTargetKind": "osdu:wks:reference-data--UnitOfMeasure:"
        }
      ]
    }
  }
}
```
</details>

Note that the example units do not exist as Energistics does not publish standard or reservoir condition volumes

<details>
<summary markdown="span">3. P10 Column Definition</summary>

<OsduImportJSON>[Open the full example record.](work-product-component/ReservoirEstimatedVolumes.json#only.data.Volumes.Columns[2])</OsduImportJSON>

```json
{
  "data": {
    "Volumes": {
      "Columns": [
        {
          "ValueType": "number",
          "ValueCount": 1,
          "ColumnName": "P10",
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
        }
      ]
    }
  }
}
```
</details>

<details>
<summary markdown="span">4. P50 Column Definition</summary>

<OsduImportJSON>[Open the full example record.](work-product-component/ReservoirEstimatedVolumes.json#only.data.Volumes.Columns[3])</OsduImportJSON>

```json
{
  "data": {
    "Volumes": {
      "Columns": [
        {
          "ValueType": "number",
          "ValueCount": 1,
          "ColumnName": "P50",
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
        }
      ]
    }
  }
}
```
</details>

<details>
<summary markdown="span">5. P90 Column Definition</summary>

<OsduImportJSON>[Open the full example record.](work-product-component/ReservoirEstimatedVolumes.json#only.data.Volumes.Columns[4])</OsduImportJSON>

```json
{
  "data": {
    "Volumes": {
      "Columns": [
        {
          "ValueType": "number",
          "ValueCount": 1,
          "ColumnName": "P50",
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

The value table below, referring to the `Columns` declarations:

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

The table of values may **_not_** be embedded the ReservoirEstimatedVolumes record but only stored in content, e.g. in a 
CSV file or spreadsheet associated via `data.Datasets[]`. Then the `data.Volumes[].Columns[].ColumnName` allow the
association between `data.Volumes[].Columns[]` definitions and dataset columns.

---

[Back to TOC](#TOC)