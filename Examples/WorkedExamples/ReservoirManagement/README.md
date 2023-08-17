<a name="TOC"></a>

[[_TOC_]]

# Reservoir Management

## Overview

![OverviewER.png](Illustrations/OverviewER.png)

* [`master-data--Reservoir`](../../../E-R/master-data/Reservoir.1.0.0.md)
  and/or [`master-data--ReservoirSegment`](../../../E-R/master-data/ReservoirSegment.1.0.0.md) are referred to by the
  well domain from [`master-data--WellboreOpening`](../../../E-R/master-data/WellboreOpening.1.2.0.md). The wellbore opening links to perforated interval or isolated intervals.
* The [`work-product-component--ReservoirEstimatedVolumes`](../../../E-R/work-product-component/ReservoirEstimatedVolumes.1.0.0.md) 
  link to the [`master-data--Reservoir`](../../../E-R/master-data/Reservoir.1.0.0.md)
  or [`master-data--ReservoirSegment`](../../../E-R/master-data/ReservoirSegment.1.0.0.md) and are comprised of original
  in-place volumes and technical recoverables.
* The [`work-product-component--ReservoirModelScenario`](../../../E-R/work-product-component/ReservoirModelScenario.1.0.0.md)
  represents a specific model hypothesis from a real studied reservoir context. Using multiple instances of reservoir
  model scenarios can relate one Reservoir to different, 'opinionated' earth model interpretations or evolutions of
  static/dynamic models.
* [`reference-data--ReservoirType`](../../../E-R/reference-data/ReservoirType.1.0.0.md) was added to describe whether
  the reservoir is conventional, or administrative, geological or oil sand deposit.
* The [`reference-data--ReservoirSegmentType`](../../../E-R/reference-data/ReservoirSegmentType.1.0.0.md) is an 
  attribute to elaborate on the intent, purpose for which it is being segmented or to be used.
* Both `master-data--Reservoir` and `master-data--ReservoirSegment` include 
  [`AbstractGenericReservoirUnit`](../../../E-R/abstract/AbstractGenericReservoirUnit.1.0.0.md) containing
  the common properties of a reservoir/reservoir segment:
  * The [`reference-data--ReservoirStatusType`](../../../E-R/reference-data/ReservoirStatusType.1.0.0.md) is 
    a reference type: abandoned, active, discovery, first injection and first production.
  * `SectorID` Property – linked to 
    [work-product-component--PersistedCollection](../../../E-R/work-product-component/PersistedCollection.1.2.0.md) and 
    created when a reservoir segment or reservoir is created, and the equivalent is `ReservoirSegmentCollectionID` 
    (listed in the [`work-product-component--ReservoirModelScenario`](../../../E-R/work-product-component/ReservoirModelScenario.1.0.0.md)).

At this time, the worked examples are in progress, and we have provided the diagram to illustrate the relationships
between data entities along with a summary description.

## ReservoirEstimatedVolumes

This is an incomplete-worked example, just focussing on the column base table in the [ReservoirEstimatedVolumes](../../../E-R/work-product-component/ReservoirEstimatedVolumes.1.0.0.md).

Here is the simple use case:

![VolumeTableExample.png](Illustrations/VolumeTableExample.png)

ReservoirEstimatedVolumes does not mix In-Place volumes and Estimated Ultimate Recoverable volumes - they are split into different records.

### 1. Table "as is"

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

#### 1.1. Column Definition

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

#### 1.2. Value Table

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


#### 1.3 Pro and Con

1. Pro
   1. The table is reflecting the original state of the content spreadsheet.
   2. No additional columns are added.
2. Con
   1. The unit context for the columns is inhomogeneous, thus hard to consume safely
      1. By convention here, the unit context is given by column index 2 and applies to the entire row, contrary to the ColumnBasedTable expectation.
      2. The absent UnitOfMeasureID in Columns[1] may be misunderstood to mean the numbers are unitless.

---

[Back to TOC](#TOC)

### 2. Table UoM Homogenized

The spreadsheet is altered such that the columns have a well-defined unit context. The probability columns are
replicated until all have homogenous unit contexts, in out example 2:

| In-Place Volumes                                                         | P10 bscf | P10 mmsbbl | P50 bscf | P50 mmsbbl | P90 bscf | P90 mmsbbl |
|--------------------------------------------------------------------------|----------|------------|----------|------------|----------|------------|
| namespace:reference-data--ReservoirEstimatedVolumePropertyType:TotalGas: | 1064.1   | absent     | 699.0    | absent     | 424.1    | absent     |
| namespace:reference-data--ReservoirEstimatedVolumePropertyType:Oil:      | absent   | 1753.0     | absent   | 1271.0     | absent   | 773.2      |

#### 2.1. Column Definition 

<details>
<summary markdown="span">2.1 First Column Definition embedded in <code>ReservoirEstimatedVolumes</code></summary>

<OsduImportJSON>[Open the full example record.](work-product-component/ReservoirEstimatedVolumes-homogeneous.json#only.data.Volumes.Columns[0])</OsduImportJSON>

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

Compared to the original table, the unit of measure is now included in the column definition:


<details>
<summary markdown="span">2.1 Value Column P10 with mscf unit embedded in <code>ReservoirEstimatedVolumes</code></summary>

<OsduImportJSON>[Open the full example record.](work-product-component/ReservoirEstimatedVolumes-homogeneous.json#only.data.Volumes.Columns[1])</OsduImportJSON>

```json
{
  "data": {
    "Volumes": {
      "Columns": [
        {
          "ColumnName": "P10 bscf",
          "ValueType": "number",
          "ValueCount": 1,
          "UnitOfMeasureID": "namespace:reference-data--UnitOfMeasure:bscf:",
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
<summary markdown="span">2.1 Value Column P10 with mmsbbl unit embedded in <code>ReservoirEstimatedVolumes</code></summary>

<OsduImportJSON>[Open the full example record.](work-product-component/ReservoirEstimatedVolumes-homogeneous.json#only.data.Volumes.Columns[2])</OsduImportJSON>

```json
{
  "data": {
    "Volumes": {
      "Columns": [
        {
          "ColumnName": "P10 mmsbbl",
          "ValueType": "number",
          "ValueCount": 1,
          "UnitOfMeasureID": "namespace:reference-data--UnitOfMeasure:mmsbbl:",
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

Similar pairs of columns are created for P50 and P90.

#### 2.2. Value Table

Compared to 1. the first value column is identical:

<details>
<summary markdown="span">Value table embedded in <code>ReservoirEstimatedVolumes</code></summary>

<OsduImportJSON>[Open the full example record.](work-product-component/ReservoirEstimatedVolumes-homogeneous.json#only.data.Volumes.ColumnSize|ColumnValues[0])</OsduImportJSON>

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
        }
      ]
    }
  }
}
```
</details>

The number columns, however, appear as replicated with homogeneous unit context and some absent values - here with the example of P10 bscf and P10 mmsbbl:

<details>
<summary markdown="span">Value table column P10 bscf embedded in <code>ReservoirEstimatedVolumes</code></summary>

<OsduImportJSON>[Open the full example record.](work-product-component/ReservoirEstimatedVolumes-homogeneous.json#only.data.Volumes.ColumnSize|ColumnValues[1])</OsduImportJSON>

```json
{
  "data": {
    "Volumes": {
      "ColumnSize": 2,
      "ColumnValues": [
        {
          "NumberColumn": [
            1064.1,
            0
          ],
          "UndefinedValueRows": [
            1
          ]
        }
      ]
    }
  }
}
```
</details>

<details>
<summary markdown="span">Value table column P10 mmsbbl embedded in <code>ReservoirEstimatedVolumes</code></summary>

<OsduImportJSON>[Open the full example record.](work-product-component/ReservoirEstimatedVolumes-homogeneous.json#only.data.Volumes.ColumnSize|ColumnValues[2])</OsduImportJSON>

```json
{
  "data": {
    "Volumes": {
      "ColumnSize": 2,
      "ColumnValues": [
        {
          "NumberColumn": [
            0,
            1753.0
          ],
          "UndefinedValueRows": [
            0
          ]
        }
      ]
    }
  }
}
```
</details>

P50 and P90 are very similar.

#### 2.3. Pro and Con

1. Pro
   1. The columns have now declared a unit context satisfying the ColumnBasedTable design expectations.
   2. The row structure is kept.
2. Con
   1. The table is no longer original, additional columns have been added.
   2. The table contains undefined values - supported by the design though.

---

[Back to TOC](#TOC)

### 3. Table Transposed

When transposing the original table, homogeneous unit contexts for columns are achieved:

| In-Place Volume Probabilities            | TotalGas | Oil    |
|------------------------------------------|----------|--------|
| namespace:reference-data--FacetRole:P10: | 1064.1   | 1753.0 |
| namespace:reference-data--FacetRole:P50: | 699.0    | 1271.0 |
| namespace:reference-data--FacetRole:P90: | 424.1    | 773.2  |

#### 3.1. Column Definition

We end up with a relatively compact column definition:

<details>
<summary markdown="span">3.1 Probability Column Definition embedded in <code>ReservoirEstimatedVolumes</code></summary>

<OsduImportJSON>[Open the full example record.](work-product-component/ReservoirEstimatedVolumes-transposed.json#only.data.Volumes.Columns[0])</OsduImportJSON>

```json
{
  "data": {
    "Volumes": {
      "Columns": [
        {
          "ValueType": "string",
          "ValueCount": 1,
          "ColumnName": "In-Place Volume Probabilities",
          "PropertyType": {},
          "RelationshipTargetKind": "osdu:wks:reference-data--FacetRole:"
        }
      ]
    }
  }
}
```
</details>

We need a hack for the relationship to ReservoirEstimatedVolumePropertyType values. We use the Code as ColumnName and declare RelationshipTargetKind to combine then as the relationship target:

<details>
<summary markdown="span">3.1 TotalGas Column Definition embedded in <code>ReservoirEstimatedVolumes</code></summary>

<OsduImportJSON>[Open the full example record.](work-product-component/ReservoirEstimatedVolumes-transposed.json#only.data.Volumes.Columns[1])</OsduImportJSON>

```json
{
  "data": {
    "Volumes": {
      "Columns": [
        {
          "ValueType": "number",
          "ValueCount": 1,
          "ColumnName": "TotalGas",
          "RelationshipTargetKind": "osdu:wks:reference-data--ReservoirEstimatedVolumePropertyType:",
          "UnitOfMeasureID": "namespace:reference-data--UnitOfMeasure:bscf:",
          "UnitQuantityID": "namespace:reference-data--UnitQuantity:volume:",
          "PropertyType": {
            "PropertyTypeID": "namespace:reference-data--PropertyType:2dc6dc83-e1f9-48f6-87f2-57bcdd42738b:",
            "Name": "volume"
          },
          "FacetIDs": [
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
<summary markdown="span">3.1 Oil Column Definition embedded in <code>ReservoirEstimatedVolumes</code></summary>

<OsduImportJSON>[Open the full example record.](work-product-component/ReservoirEstimatedVolumes-transposed.json#only.data.Volumes.Columns[2])</OsduImportJSON>

```json
{
  "data": {
    "Volumes": {
      "Columns": [
        {
          "ValueType": "number",
          "ValueCount": 1,
          "ColumnName": "Oil",
          "RelationshipTargetKind": "osdu:wks:reference-data--ReservoirEstimatedVolumePropertyType:",
          "UnitOfMeasureID": "namespace:reference-data--UnitOfMeasure:mmsbbl:",
          "UnitQuantityID": "namespace:reference-data--UnitQuantity:volume:",
          "PropertyType": {
            "PropertyTypeID": "namespace:reference-data--PropertyType:2dc6dc83-e1f9-48f6-87f2-57bcdd42738b:",
            "Name": "volume"
          },
          "FacetIDs": [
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


#### 3.2. Value Table

The Value table is straight forward

<details>
<summary markdown="span">Value table (transposed) embedded in <code>ReservoirEstimatedVolumes</code></summary>

<OsduImportJSON>[Open the full example record.](work-product-component/ReservoirEstimatedVolumes-transposed.json#only.data.Volumes.ColumnSize|ColumnValues)</OsduImportJSON>

```json
{
  "data": {
    "Volumes": {
      "ColumnSize": 3,
      "ColumnValues": [
        {
          "StringColumn": [
            "namespace:reference-data--FacetRole:P10:",
            "namespace:reference-data--FacetRole:P50:",
            "namespace:reference-data--FacetRole:P90:"
          ],
          "UndefinedValueRows": []
        },
        {
          "NumberColumn": [
            1064.1,
            699,
            424.1
          ],
          "UndefinedValueRows": []
        },
        {
          "NumberColumn": [
            1753,
            1271,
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



#### 3.3. Pro and Con

1. Pro
   1. Homogeneous unit context for the columns is achieved.
2. Con
   1. The table is transposed and has little in common with the original content.
   2. The relationship to the ReservoirEstimatedVolumePropertyType is broken. The column value type is number, thus the
      use of RelationshipTargetKind is surprisingly creative and may not be understood by the consumers.

---

[Back to TOC](#TOC)