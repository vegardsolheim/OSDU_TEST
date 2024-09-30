<a name="TOC"></a>

[[_TOC_]]

# Upgrades

## Schema Upgrades

OSDU uses JOLT record transformation operations as upgrade specifications. The specifications are defaulted to updating
the kind. Any further specifications must be hand-crafted. The specifications are consumed by the
[**Schema Upgrade** helper service](https://community.opengroup.org/osdu/platform/system/reference/schema-upgrade).

### JOLT Configurations for `WellboreMarkerSet:1.2.0` (Default)

<details>

<summary>Default for <code>WellboreMarkerSet:1.2.0</code> to update the kind.</summary>

<OsduImportJSON>[UpgradeSpecification, WellboreMarkerSet:1.2.0](../../../SchemaUpgradeResources/work-product-component/WellboreMarkerSet.1.2.0.json)</OsduImportJSON>

```json
{
  "SourceKind": "osdu:wks:work-product-component--WellboreMarkerSet:1.1.0",
  "TargetKind": "osdu:wks:work-product-component--WellboreMarkerSet:1.2.0",
  "JoltConfigurations": [
    {
      "operation": "remove",
      "spec": {
        "kind": ""
      }
    },
    {
      "operation": "shift",
      "spec": {
        "*": "&",
        "#osdu:wks:work-product-component--WellboreMarkerSet:1\\.2\\.0": "kind"
      }
    }
  ],
  "ExpectedResults": {
    "kind": "osdu:wks:work-product-component--WellboreMarkerSet:1.2.0"
  }
}
```
</details>

### JOLT Configurations for `RockSampleAnalysis:1.1.0` (Non-Default)

<details>

<summary>Handcrafted example for for <code>RockSampleAnalysis:1.1.0</code> to default a new property..</summary>

<OsduImportJSON>[UpgradeSpecification, RockSampleAnalysis:1.1.0](../../../SchemaUpgradeResources/work-product-component/RockSampleAnalysis.1.1.0.json)</OsduImportJSON>

```json
{
  "SourceKind": "osdu:wks:work-product-component--RockSampleAnalysis:1.0.0",
  "TargetKind": "osdu:wks:work-product-component--RockSampleAnalysis:1.1.0",
  "JoltConfigurations": [
    {
      "operation": "remove",
      "spec": {
        "kind": ""
      }
    },
    {
      "operation": "shift",
      "spec": {
        "*": "&",
        "#osdu:wks:work-product-component--RockSampleAnalysis:1\\.1\\.0": "kind"
      }
    },
    {
      "operation": "default",
      "spec": {
        "data": {
          "AnalysisTypeIDs": [
            "{{NAMESPACE}}:reference-data--RockSampleAnalysisType:RoutineCoreAnalysis:"
          ]
        }
      }
    }
  ],
  "ExpectedResults": {
    "kind": "osdu:wks:work-product-component--RockSampleAnalysis:1.1.0",
    "data": {
      "AnalysisTypeIDs": [
        "{{NAMESPACE}}:reference-data--RockSampleAnalysisType:RoutineCoreAnalysis:"
      ]
    }
  }
}
```
</details>


**Figure 1: One Upgrade Chain Definition and their relations**
![SchemaUpgradeChain-OneChain](Illustrations/SchemaUpgradeChain-OneChain.png)

Figure 1 shows the upgrade chain specification to the kind `osdu:wks:work-product-component--WellboreMarkerSet:1.2.0`:

* Backward link: "previous"  `SourceKinds` lists the kinds, which are sources for upgrades.
* Forward link: "next" `SchemaUpgradeSpecificationIDs` indicates that
  `osdu:wks:work-product-component--WellboreMarkerSet:1.2.0` is not the latest schema version and identifies
  the `SchemaUpgradeSpecification` to the younger versions.

[Back to TOC](#TOC)

---

### Example Chain for `WellboreMarkerSet:1.2.0`

<details>

<summary>Example Chain for <code>WellboreMarkerSet:1.2.0</code>.</summary>

<OsduImportJSON>[SchemaUpgradeChain Specification, WellboreMarkerSet:1.2.0](./records/WellboreMarkerSet-SchemaUpgradeChain.json#only.data)</OsduImportJSON>

```json
{
  "data": {
    "Name": "osdu:wks:work-product-component--WellboreMarkerSet:1.2.0",
    "Description": "Schema upgrade chain(s) for Storage records from and to kind osdu:wks:work-product-component--WellboreMarkerSet:1.2.0. SourceKinds specify the sourced, from which upgrades are possible (empty for initial versions). SchemaUpgradeSpecificationIDs specify the upgrade record IDs, wo which upgrade specifications are available (empty for latest schema versions).",
    "Code": "osdu:wks:work-product-component--WellboreMarkerSet:1.2.0",
    "SchemaUpgradeSpecificationIDs": [
      "partition-id:reference-data--SchemaUpgradeSpecification:osdu:wks:work-product-component--WellboreMarkerSet:1.2.1:",
      "partition-id:reference-data--SchemaUpgradeSpecification:osdu:wks:work-product-component--WellboreMarkerSet:1.3.0:",
      "partition-id:reference-data--SchemaUpgradeSpecification:osdu:wks:work-product-component--WellboreMarkerSet:1.4.0:",
      "partition-id:reference-data--SchemaUpgradeSpecification:osdu:wks:work-product-component--WellboreMarkerSet:1.5.0:"
    ],
    "SourceKinds": [
      "osdu:wks:work-product-component--WellboreMarkerSet:1.0.0",
      "osdu:wks:work-product-component--WellboreMarkerSet:1.1.0"
    ],
    "Source": "Workbook ReferenceValues/Authoring/SchemaUpgradeChain.1.xlsx; commit SHA 100f3dcb.",
    "CommitDate": "2024-09-26T13:12:03+00:00"
  }
}
```

</details>

**Figure 2: All Upgrade Chain and Upgrade Specification instances**
![SchemaUpgradeChain-Instances](Illustrations/SchemaUpgradeChain-Instances.png)

Figure 2 shows all instances of schema versions for WellboreMarkerSet (4), SchemaUpgradeChains (4) and
SchemaUpgradeSpecifications (3).

[Back to TOC](#TOC)

---

## Reference Value Upgrades

Sometimes it happens that reference values change. Typical examples in the OSDU context are original OSDU proposed
reference value lists, which are taken over by PPDM governance. Following such events it happens the previous codes,
names and descriptions are improved. In the process — where applicable — values are deprecated and superseded. This is
the simple case. Typical cases are represented by `BitType`, here with two deprecation examples:

* `partition-id:reference-data--BitType:diamond%20core:` (OSDU) &rarr; superseded by <br>
  `partition-id:reference-data--BitType:Core:` (PPDM)
* `partition-id:reference-data--BitType:insert%20roller%20cone:` (OSDU) &rarr; superseded
  by <br> `partition-id:reference-data--BitType:RollerCone:` (PPDM)

More complex cases arise when PPDM, for example, decides that one reference-value catalog is indeed a mixture and should
be split into non-overlapping, normalised code sets. In this case, it can be required to migrate an 'old code' to a new
value, which need to be assigned to different, likely new properties. An example is the OSDU list
`AdditiveType`, which is split into two lists `AdditiveType` and `AdditiveRole`. A number of values previously
in `AdditiveType` move to `AdditiveRole` instead. Such upgrades are complex as they require the upgrade process to not
only find the values to change but also to figure out **_where_** the updated value needs to be assigned to, should the
reference value **_type_** change.

For both use cases the content for such operations is provided by the
[ReferenceValueUpgradeLookUp](../../../E-R/reference-data/ReferenceValueUpgradeLookUp.1.0.0.md) entity.

### Simple Reference Value Upgrade

The ReferenceValueUpgradeLookUp for BitType (and other reference value types) consists of two parts:

---

#### What?

<details>

<summary>Reference Value Upgrade LookUp for <code>BitType</code> in <code>data.LookUp</code>.</summary>

<OsduImportJSON>[Reference Value Upgrade Specification, BitType](./records/BitType-Upgrade.json#only.data.LookUp)</OsduImportJSON>

```json
{
  "data": {
    "LookUp": {
      "partition-id:reference-data--BitType:PDC%20core:": {
        "SupersededBy": "partition-id:reference-data--BitType:PDC:"
      },
      "partition-id:reference-data--BitType:diamond%20core:": {
        "SupersededBy": "partition-id:reference-data--BitType:Core:"
      },
      "partition-id:reference-data--BitType:insert%20roller%20cone:": {
        "SupersededBy": "partition-id:reference-data--BitType:RollerCone:"
      },
      "partition-id:reference-data--BitType:roller%20cone:": {
        "SupersededBy": "partition-id:reference-data--BitType:RollerCone:"
      },
      "partition-id:reference-data--BitType:unknown:": {
        "SupersededBy": "partition-id:reference-data--BitType:Unknown:"
      }
    }
  }
}
```
</details>

This `LookUp` dictionary is used to look up the 'old' values (as key) to retrieve the new value. The previous examples
can be found as second and third item:

* `partition-id:reference-data--BitType:diamond%20core:` (OSDU) &rarr; superseded by <br>
  `partition-id:reference-data--BitType:Core:` (PPDM)
* `partition-id:reference-data--BitType:insert%20roller%20cone:` (OSDU) &rarr; superseded
  by <br> `partition-id:reference-data--BitType:RollerCone:` (PPDM)

[Back to TOC](#TOC)

---

#### Where?

The `data.UsingKinds` provides a dictionary of entity `kind` (all semantic versions) and the cumulative property names
as they could be found in the record structure. The dot-notation refers to nested object structures and the `[]` symbol
indicates usage in arrays.

<details>

<summary>Reference Value Usage of <code>BitType</code> in <code>data.UsingKinds</code>.</summary>

<OsduImportJSON>[Reference Value Usage, BitType](./records/BitType-Upgrade.json#only.data.UsingKinds)</OsduImportJSON>

```json
{
  "data": {
    "UsingKinds": {
      "osdu:wks:master-data--OperationsReport:1.0.0": [
        {
          "Path": "data.BitRecord[].TypeBit",
          "SearchModeIDs": [
            "partition-id:reference-data--DiscoverabilityBySearch:None:"
          ]
        }
      ],
      "osdu:wks:master-data--OperationsReport:1.1.0": [
        {
          "Path": "data.BitRecord[].TypeBit",
          "SearchModeIDs": [
            "partition-id:reference-data--DiscoverabilityBySearch:None:"
          ]
        }
      ],
      "osdu:wks:master-data--OperationsReport:1.2.0": [
        {
          "Path": "data.BitRecord[].TypeBit",
          "SearchModeIDs": [
            "partition-id:reference-data--DiscoverabilityBySearch:None:"
          ]
        }
      ],
      "osdu:wks:master-data--OperationsReport:1.3.0": [
        {
          "Path": "data.BitRecord[].TypeBit",
          "SearchModeIDs": [
            "partition-id:reference-data--DiscoverabilityBySearch:None:"
          ]
        }
      ],
      "osdu:wks:master-data--OperationsReport:1.4.0": [
        {
          "Path": "data.BitRecord[].TypeBit",
          "SearchModeIDs": [
            "partition-id:reference-data--DiscoverabilityBySearch:None:"
          ]
        }
      ],
      "osdu:wks:work-product-component--WellOperationsReport:2.0.0": [
        {
          "Path": "data.BitRecord[].TypeBit",
          "SearchModeIDs": [
            "partition-id:reference-data--DiscoverabilityBySearch:None:"
          ]
        }
      ]
    }
  }
}
```
</details>

`BitType` has been selected for its conciseness — other reference types with widespread usage will show as large arrays
of potential usages. In this case the usage is limited to one single entity, `OperationReport`, which exists in multiple
minor schema version variants; the example only lists the latest version. The property name is the same, located in the
BitRecord array, see [Well Execution](../WellExecution/README.md#operations-report-overview).

[Back to TOC](#TOC)

---

### Complex Reference Value Upgrade

A complex reference value update is required when, for example, a reference value list is normalized and split into
multiple lists or deprecated and renamed to another reference value list. Such cases carry a flag
`"IsComplexUpgrade": true`, as in this example:

<details>

<summary>Reference Value LookUp of <code>AdditiveType</code>, Complex Reassignment.</summary>

<OsduImportJSON>[Reference Value LookUp, AdditiveType, complex reassignment, full record](./records/AdditiveType-Upgrade.json#only.data.Code|Description|IsComplexUpgrade)</OsduImportJSON>

```json
{
  "data": {
    "Code": "AdditiveType",
    "Description": "Reference value upgrade look-up table and usage references for AdditiveType.",
    "IsComplexUpgrade": true
  }
}
```
</details>

On an individual value level, there can still be simple swaps and complex swap-and-reassign cases or exclusive
swap-and-reassign. Both cases are exercised by PPDM revisions:
1. Reference list normalization: AdditiveType reworked to AdditiveType and AdditiveRole (new).
2. Deprecation of DrillingReasonType to LaheeClass (new).

The following section uses the use case 1 as example. The second use case works exactly the same way.

Here is the sequence of actions given a request to update/translate the reference values for AdditiveType:

#### 1. Search ReferenceValueUpgradeLookUp

Search for a ReferenceValueUpgradeLookUp record containing the upgrade instructions for AdditiveType. Such a record
will have the `"id": "partition-id:reference-data--ReferenceValueUpgradeLookUp:AdditiveType"`.

[Back to TOC](#TOC)

---

#### 2. Inspect `UsingKinds`

The record is then checked for the `UsingKinds`. This section identifies the potential locations where value
designated for upgrade are found.

<details>

<summary>Reference Value Usage of <code>AdditiveType</code> in <code>data.UsingKinds</code>.</summary>

<OsduImportJSON>[Reference Value Usage, AdditiveType](./records/AdditiveType-Upgrade.json#only.data.UsingKinds)</OsduImportJSON>

```json
{
  "data": {
    "UsingKinds": {
      "osdu:wks:master-data--PlannedCementJob:1.0.0": [
        {
          "Path": "data.CementStages[].CementingFluid.CementAdditives[].AdditiveTypeID",
          "SearchModeIDs": [
            "partition-id:reference-data--DiscoverabilityBySearch:None:",
            "partition-id:reference-data--DiscoverabilityBySearch:None:"
          ]
        }
      ],
      "osdu:wks:master-data--PlannedCementJob:1.1.0": [
        {
          "Path": "data.CementStages[].CementingFluid.CementAdditives[].AdditiveTypeID",
          "SearchModeIDs": [
            "partition-id:reference-data--DiscoverabilityBySearch:None:",
            "partition-id:reference-data--DiscoverabilityBySearch:None:"
          ]
        }
      ],
      "osdu:wks:master-data--PlannedCementJob:1.2.0": [
        {
          "Path": "data.CementStages[].CementingFluid.CementAdditives[].AdditiveTypeID",
          "SearchModeIDs": [
            "partition-id:reference-data--DiscoverabilityBySearch:None:",
            "partition-id:reference-data--DiscoverabilityBySearch:None:"
          ]
        }
      ],
      "osdu:wks:master-data--PlannedCementJob:1.3.0": [
        {
          "Path": "data.CementStages[].CementingFluid.CementAdditives[].AdditiveTypeID",
          "SearchModeIDs": [
            "partition-id:reference-data--DiscoverabilityBySearch:None:",
            "partition-id:reference-data--DiscoverabilityBySearch:None:"
          ]
        }
      ],
      "osdu:wks:master-data--PlannedCementJob:1.4.0": [
        {
          "Path": "data.CementStages[].CementingFluid.CementAdditives[].AdditiveTypeID",
          "SearchModeIDs": [
            "partition-id:reference-data--DiscoverabilityBySearch:None:",
            "partition-id:reference-data--DiscoverabilityBySearch:None:"
          ]
        }
      ],
      "osdu:wks:reference-data--FluidAdditiveName:1.0.0": [
        {
          "Path": "data.AdditiveTypeID",
          "SearchModeIDs": [
            "partition-id:reference-data--DiscoverabilityBySearch:QuerySimple:"
          ]
        }
      ],
      "osdu:wks:work-product-component--CementJob:1.0.0": [
        {
          "Path": "data.CementStages[].CementingFluid[].CementAdditives[].AdditiveTypeID",
          "SearchModeIDs": [
            "partition-id:reference-data--DiscoverabilityBySearch:None:",
            "partition-id:reference-data--DiscoverabilityBySearch:None:",
            "partition-id:reference-data--DiscoverabilityBySearch:None:"
          ]
        }
      ],
      "osdu:wks:work-product-component--CementJob:1.1.0": [
        {
          "Path": "data.CementStages[].CementingFluid[].CementAdditives[].AdditiveTypeID",
          "SearchModeIDs": [
            "partition-id:reference-data--DiscoverabilityBySearch:None:",
            "partition-id:reference-data--DiscoverabilityBySearch:None:",
            "partition-id:reference-data--DiscoverabilityBySearch:None:"
          ]
        }
      ],
      "osdu:wks:work-product-component--CementJob:1.2.0": [
        {
          "Path": "data.CementStages[].CementingFluid[].CementAdditives[].AdditiveTypeID",
          "SearchModeIDs": [
            "partition-id:reference-data--DiscoverabilityBySearch:None:",
            "partition-id:reference-data--DiscoverabilityBySearch:None:",
            "partition-id:reference-data--DiscoverabilityBySearch:None:"
          ]
        }
      ],
      "osdu:wks:work-product-component--CementJob:1.3.0": [
        {
          "Path": "data.CementStages[].CementingFluid[].CementAdditives[].AdditiveTypeID",
          "SearchModeIDs": [
            "partition-id:reference-data--DiscoverabilityBySearch:None:",
            "partition-id:reference-data--DiscoverabilityBySearch:None:",
            "partition-id:reference-data--DiscoverabilityBySearch:None:"
          ]
        }
      ]
    }
  }
}
```
</details>

`UsingKinds` is a dictionary (key: value pairs) where the kinds containing AdditiveType references are listed as keys,
the values identify the cumulative `Path` to the property holding the AdditiveType value and a `SearchModeID`. In the
example, the using kinds are two versions of `PlannedCementJob`. The `Path` is the same for both because the property
was part of the initial schema definition. The `[]` symbol denotes usage in arrays. In such cases it becomes critical
to inspect the `SearchModeIDs`. There are four different possible values:

| `id`                                                                | Name            | Description                                                                                                                                                                                                                               |
|---------------------------------------------------------------------|-----------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| partition-id:reference-data--DiscoverabilityBySearch:None           | None            | The property in context is located in an object inside an array, which is not indexed, see https://community.opengroup.org/osdu/platform/system/search-service/-/blob/master/docs/docs/ArrayOfObjects.md#default-1.                   |
| partition-id:reference-data--DiscoverabilityBySearch:QueryFlattened | Query Flattened | The property in context is located in an object inside an array, which is indexed as flattened', see https://community.opengroup.org/osdu/platform/system/search-service/-/blob/master/docs/docs/ArrayOfObjects.md#flattened-queries. |
| partition-id:reference-data--DiscoverabilityBySearch:QueryNested    | Query Nested    | The property in context is located in an object inside an array, which is indexed as 'nested', see https://community.opengroup.org/osdu/platform/system/search-service/-/blob/master/docs/docs/ArrayOfObjects.md#nested-queries.      |
| partition-id:reference-data--DiscoverabilityBySearch:QuerySimple    | Query Simple    | The property in context is not part of an array of objects and is discoverable via simple queries, see https://community.opengroup.org/osdu/platform/system/search-service/-/blob/master/docs/docs/api.md#text-queries.     |

In the AdditiveType example, `SearchModeIDs` is set to `partition-id:reference-data--DiscoverabilityBySearch:None:`,
which means the values to be treated cannot be found via Search at all. The upgrade must crawl through all records of
kind `osdu:wks:master-data--PlannedCementJob:1.0.0` and `osdu:wks:master-data--PlannedCementJob:1.1.0` and check whether
a value in the cumulative path and nested arrays
of `data.CementStages[].CementingFluid.CementAdditives[].AdditiveTypeID` exists.

Any upgrade specifications with `DiscoverabilityBySearch` not equal `None` will allow for direct queries instead of
crawling though all records.

[Back to TOC](#TOC)

---

#### 3. What to Change

The `data.LookUp` dictionary describes what needs to be upgraded. The AdditiveType example has example for simple value
swap and complex replacements. The entire LookUp dictionary has to be iterated through, key by key, in order to check
whether any of the values needs to be replaced anr transformed.

##### 3.1 Simple Swap

<details>

<summary>Reference Value LookUp of <code>AdditiveType</code> in <code>data.LookUp</code>, simple swap.</summary>

<OsduImportJSON>[Reference Value LookUp, AdditiveType, simple swap, full record](./records/AdditiveType-Upgrade.json#only.data.LookUp.partition-id:reference-data--AdditiveType:Mutual%20Solvent:)</OsduImportJSON>

```json
{
  "data": {
    "LookUp": {
      "partition-id:reference-data--AdditiveType:Mutual%20Solvent:": {}
    }
  }
}
```
</details>

##### 3.2 Complex Reassignment

<details>

<summary>Reference Value LookUp of <code>AdditiveType</code> in <code>data.LookUp</code>, Complex Reassignment.</summary>

<OsduImportJSON>[Reference Value LookUp, AdditiveType, complex reassignment, full record](./records/AdditiveType-Upgrade.json#only.data.LookUp.partition-id:reference-data--AdditiveType:Corrosion%20Inhibitor:)</OsduImportJSON>

```json
{
  "data": {
    "LookUp": {
      "partition-id:reference-data--AdditiveType:Corrosion%20Inhibitor:": {
        "MigrateToKind": "osdu:wks:reference-data--AdditiveRole:",
        "SupersededBy": "partition-id:reference-data--AdditiveRole:CorrosionInhibitor:"
      }
    }
  }
}
```
</details>

In this case `MigrateToKind` marks the reference-data kind, wto which this value needs to be transformed.
The `SupersededBy` denotes the value the `AdditiveType:Corrosion%20Inhibitor` needs to be transformed.

[Back to TOC](#TOC)

---

##### 3.3 Target Property Discovery

In complex upgrades the values are **_not_** swapped out in place. Instead, it is necessary to find the exact property
to place the `SupersededBy` value. This is done by looking up the ReferenceValueUpgradeLookUp record with id
`partition-id:reference-data--ReferenceValueUpgradeLookUp:AdditiveRole` — AdditiveRole was given in `MigrateToKind`.

<details>

<summary>Reference Property LookUp of <code>AdditiveRole</code> in <code>data.UsingKinds</code>, Complex Reassignment.</summary>

<OsduImportJSON>[Reference Property LookUp, AdditiveRole, complex reassignment, full record](./records/AdditiveRole-Upgrade.json#only.data.UsingKinds)</OsduImportJSON>

```json
{
  "data": {
    "UsingKinds": {
      "osdu:wks:master-data--PlannedCementJob:1.1.0": [
        {
          "Path": "data.CementStages[].CementingFluid.CementAdditives[].AdditiveRoleID",
          "SearchModeIDs": [
            "partition-id:reference-data--DiscoverabilityBySearch:None:",
            "partition-id:reference-data--DiscoverabilityBySearch:None:"
          ]
        }
      ],
      "osdu:wks:master-data--PlannedCementJob:1.2.0": [
        {
          "Path": "data.CementStages[].CementingFluid.CementAdditives[].AdditiveRoleID",
          "SearchModeIDs": [
            "partition-id:reference-data--DiscoverabilityBySearch:None:",
            "partition-id:reference-data--DiscoverabilityBySearch:None:"
          ]
        }
      ],
      "osdu:wks:master-data--PlannedCementJob:1.3.0": [
        {
          "Path": "data.CementStages[].CementingFluid.CementAdditives[].AdditiveRoleID",
          "SearchModeIDs": [
            "partition-id:reference-data--DiscoverabilityBySearch:None:",
            "partition-id:reference-data--DiscoverabilityBySearch:None:"
          ]
        }
      ],
      "osdu:wks:master-data--PlannedCementJob:1.4.0": [
        {
          "Path": "data.CementStages[].CementingFluid.CementAdditives[].AdditiveRoleID",
          "SearchModeIDs": [
            "partition-id:reference-data--DiscoverabilityBySearch:None:",
            "partition-id:reference-data--DiscoverabilityBySearch:None:"
          ]
        }
      ],
      "osdu:wks:reference-data--FluidAdditiveName:1.0.0": [
        {
          "Path": "data.AdditiveRoleID",
          "SearchModeIDs": [
            "partition-id:reference-data--DiscoverabilityBySearch:QuerySimple:"
          ]
        }
      ],
      "osdu:wks:work-product-component--CementJob:1.0.0": [
        {
          "Path": "data.CementStages[].CementingFluid[].CementAdditives[].AdditiveRoleID",
          "SearchModeIDs": [
            "partition-id:reference-data--DiscoverabilityBySearch:None:",
            "partition-id:reference-data--DiscoverabilityBySearch:None:",
            "partition-id:reference-data--DiscoverabilityBySearch:None:"
          ]
        }
      ],
      "osdu:wks:work-product-component--CementJob:1.1.0": [
        {
          "Path": "data.CementStages[].CementingFluid[].CementAdditives[].AdditiveRoleID",
          "SearchModeIDs": [
            "partition-id:reference-data--DiscoverabilityBySearch:None:",
            "partition-id:reference-data--DiscoverabilityBySearch:None:",
            "partition-id:reference-data--DiscoverabilityBySearch:None:"
          ]
        }
      ],
      "osdu:wks:work-product-component--CementJob:1.2.0": [
        {
          "Path": "data.CementStages[].CementingFluid[].CementAdditives[].AdditiveRoleID",
          "SearchModeIDs": [
            "partition-id:reference-data--DiscoverabilityBySearch:None:",
            "partition-id:reference-data--DiscoverabilityBySearch:None:",
            "partition-id:reference-data--DiscoverabilityBySearch:None:"
          ]
        }
      ],
      "osdu:wks:work-product-component--CementJob:1.3.0": [
        {
          "Path": "data.CementStages[].CementingFluid[].CementAdditives[].AdditiveRoleID",
          "SearchModeIDs": [
            "partition-id:reference-data--DiscoverabilityBySearch:None:",
            "partition-id:reference-data--DiscoverabilityBySearch:None:",
            "partition-id:reference-data--DiscoverabilityBySearch:None:"
          ]
        }
      ]
    }
  }
}
```
</details>

This time there is only one version of PlannedCementJob listed because the AdditiveRoleID was only introduced with
version 1.1.0. The cumulative property path to which the new value
`partition-id:reference-data--AdditiveRole:CorrosionInhibitor` is to be assigned is then
`data.CementStages[].CementingFluid.CementAdditives[].AdditiveRoleID`.

This concludes the upgrade of `AdditiveType` for this particular record. The upgrade can proceed to the next record.

[Back to TOC](#TOC)

---