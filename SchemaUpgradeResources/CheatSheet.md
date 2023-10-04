<a name="TOC"></a>

**Table of Contents**

[[_TOC_]]

# JOLT Transformation Cheat Sheet


## Introduction, Basic Concepts

This document aims to offer insights into crafting JOLT configurations for managing JSON schema transformations within
the context of the OSDU environment.

Frequently encountered transformation patterns within OSDU, along with their corresponding JOLT configurations, are
documented herein.

For in depth view of Jolt process refer to - https://docs.google.com/presentation/d/1sAiuiFC4Lzz4-064sg1p8EQt2ev0o442MfEbvrpD1ls/edit#slide=id.g99aac474_40 

## Patterns

### Replacing the kind value

We do this all the time.

example : SeismicAcquisitionSurvey.1.0.0.json to SeismicAcquisitionSurvey.1.1.0.json
```json
{
  "JoltConfigurations": [
    {
      "operation": "shift",
      "spec": {
        "kind": {
          "osdu:wks:master-data--SeismicAcquisitionSurvey:1.0.0": {
            "#osdu:wks:master-data--SeismicAcquisitionSurvey:1.1.0": "kind"
          }
        }
      }
    }
  ]
}
```

* `"kind": { ... }`: This specifies the "kind" property in the output JSON. The value of this property will be defined by
  the rules inside the curly braces.
* `"osdu:wks:master-data--SeismicAcquisitionSurvey:1.0.0": { ... }`: This is a key-value pair inside the "kind" property.
  The key "osdu:wks:master-data--SeismicAcquisitionSurvey:1.0.0" represents the older version of data. The value of this
  key is an object with transformation rules.
* `"#osdu:wks:master-data--SeismicAcquisitionSurvey:1.1.0": "kind"`: This is a key-value pair inside the object with the
  key "osdu:wks:master-data--SeismicAcquisitionSurvey:1.0.0". The key 
  "#osdu:wks:master-data--SeismicAcquisitionSurvey:1.1.0" represents a newer version of the data. The value "kind" 
  suggests that it is updating the "kind" property to the newer version.

### Restructure attributes

example : SeismicAcquisitionSurvey.1.0.0.json to SeismicAcquisitionSurvey.1.1.0.json

```json
[
  {
    "operation": "shift",
    "spec": {
      "*": "&",
      "data": {
        "*": "data.&",
        "ShotpointIncrementDistance": "data.SourceConfigurations[0].ShotpointSpacing",
        "EnergySourceTypeID": "data.SourceConfigurations[0].EnergySourceTypeID",
        "SourceArrayCount": "data.SourceConfigurations[0].SourceArrayCount",
        "SourceArraySeparationDistance": "data.SourceConfigurations[0].SourceArraySpacing",
        "CableCount": "data.ReceiverConfigurations[0].CableCount",
        "CableLength": "data.ReceiverConfigurations[0].CableLength",
        "CableSpacingDistance": "data.ReceiverConfigurations[0].CableSpacing",
        "VesselNames": {
          "0": [
            "data.ReceiverConfigurations[0].VesselName",
            "data.SourceConfigurations[0].VesselName"
          ]
        }
      }
    }
  }
]
```

* `"\*": "&"`: This rule uses the wildcard `"*"` to match all keys at the root level and the `"&"` symbol to copy the
  original key-value pairs as they are to the output.
* `"*": "data.&"`: This rule matches all keys at the root level of the "data" object and prepends "data." to the key in
  the output. For example, if the input had a key "foo" under "data," the output will have a key "data.foo."
* next set of instructions within "data": { ... } is as per migration
  guide - https://community.opengroup.org/osdu/data/data-definitions/-/blob/master/Guides/MigrationGuides/M10/SeismicAcquisitionSurvey.1.0.0.md

### Reference value update with structural update

For situations where changes are required in both the structure of a schema and the update of reference values within 
it.

example: DataQuality:1.3.0 to DataQuality:2.0.0

```json
[
  {
    "operation": "remove",
    "spec": {
      "kind": "",
      "data": {
        "QualityMetric": ""
      }
    }
  },
  {
    "operation": "shift",
    "spec": {
      "*": "&",
      "data": {
        "*": "data.&",
        "#osdu:wks:work-product-component--DataQuality:2\\.0\\.0": "kind",
        "BusinessRules": {
          "DataRules": {
            "*": {
              "DataRuleID": "data.DataRules[0].DataQualityRuleID"
            }
          }
        }
      }
    }
  },
  {
    "operation": "default",
    "spec": {
      "data": {
        "DimensionMetrics[]": [],
        "MethodID": "",
        "TotalScore": ""
      }
    }
  },
  {
    "operation": "transform.ReferenceValueUpdate",
    "spec": {
      "lookup": [
        {
          "replace": "namespace:reference-data--QualityDataRule:If%20the%20well%20status%20indicates%20production%2C%20the%20on-production%20date%20must%20not%20be%20null:",
          "value": "namespace:reference-data--DataQualityRule:PPDM.SeismicReferenceElevationDefined:"
        },
        {
          "replace": "namespace:reference-data--QualityDataRule:Ground%20elevation%20should%20be%20less%20than%202000%20m.%20Remark:%20Make%20it%20a%20bigger%20number%2C%20to%20be%20on%20the%20safe%20side",
          "value": "namespace:reference-data--DataQualityRule:PPDM.WellGroundLevelIsReasonable:"
        }
      ]
    }
  }
]
```

Refer to migration guide for detailed changes - https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/-/blob/master/Guides/MigrationGuides/M19/work-product-component--DataQuality.1.3.0.md

* Remove operation is used for deprecated attributes, e.g., QualityMetric.
* Shift operation moves data from BusinessRules to DataRules. This is a JSON structural change.
* Default operation adds newly created attributes, e.g., DimensionMetrics
* Operation 'transform.ReferenceValueUpdate' is a custom transformation to handle data manipulation. The lookup
  attribute specifies the reference to be substituted, along with its corresponding value.

[//]: # (### Object to Array of Object)

[//]: # ()
[//]: # (### Remove deprecated attributes)

[//]: # ()
[//]: # (###)

[//]: # ()
[//]: # (...)

---

[Back to TOC](#TOC)
