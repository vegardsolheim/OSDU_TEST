<a name="TOC"></a>

[[_TOC_]]

# Upgrades

## Schema Upgrades

OSDU uses JOLT record transformation operations as upgrade specifications. The specifications are defaulted to updating 
the kind. Any further specifications must be hand-crafted.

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

```json
{
  "data": {
    "Name": "osdu:wks:work-product-component--WellboreMarkerSet:1.2.0",
    "Description": "Schema upgrade chain(s) for Storage records from and to kind osdu:wks:work-product-component--WellboreMarkerSet:1.2.0. SourceKinds specify the sourced, from which upgrades are possible (empty for initial versions). SchemaUpgradeSpecificationIDs specify the upgrade record IDs, wo which upgrade specifications are available (empty for latest schema versions).",
    "Code": "osdu:wks:work-product-component--WellboreMarkerSet:1.2.0",
    "SchemaUpgradeSpecificationIDs": [
      "{{NAMESPACE}}:reference-data--SchemaUpgradeSpecification:osdu:wks:work-product-component--WellboreMarkerSet:1.2.1:"
    ],
    "SourceKinds": [
      "osdu:wks:work-product-component--WellboreMarkerSet:1.0.0",
      "osdu:wks:work-product-component--WellboreMarkerSet:1.1.0"
    ],
    "Source": "Workbook Authoring/SchemaUpgradeChain.1.0.0.xlsx; commit SHA c7b28504.",
    "CommitDate": "2022-09-10T13:56:50+02:00"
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
be split into non-overlapping, normalised code sets. In this case, it can be required to migrate an 'old code' to one or
more new values, which need to be assigned to different, likely new properties. An example is the OSDU list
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
      "{{NAMESPACE}}:reference-data--BitType:PDC%20core:": {
        "SupersededBy": "{{NAMESPACE}}:reference-data--BitType:PDC:"
      },
      "{{NAMESPACE}}:reference-data--BitType:diamond%20core:": {
        "SupersededBy": "{{NAMESPACE}}:reference-data--BitType:Core:"
      },
      "{{NAMESPACE}}:reference-data--BitType:insert%20roller%20cone:": {
        "SupersededBy": "{{NAMESPACE}}:reference-data--BitType:RollerCone:"
      },
      "{{NAMESPACE}}:reference-data--BitType:roller%20cone:": {
        "SupersededBy": "{{NAMESPACE}}:reference-data--BitType:RollerCone:"
      },
      "{{NAMESPACE}}:reference-data--BitType:unknown:": {
        "SupersededBy": "{{NAMESPACE}}:reference-data--BitType:Unknown:"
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
        "data.BitRecord[].TypeBit"
      ],
      "osdu:wks:master-data--OperationsReport:1.1.0": [
        "data.BitRecord[].TypeBit"
      ]
    }
  }
}
```
</details>

`BitType` has been selected for its conciseness — other reference types with widespread usage will show as large arrays
of potential usages. In this case the usage is limited to one single entity, `OperationReport`, which exists in version 
1.0.0 and 1.1.0. The property nme is the same, located in the BitRecord array, see 
[Well Execution](../WellExecution/README.md#operations-report-overview).

[Back to TOC](#TOC)

---

### Complex Reference Value Upgrade

Waiting for the AdditiveType/AdditiveRole split by PPDM.
