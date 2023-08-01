<a name="TOC"></a>

**Table of Contents**

[[_TOC_]]

# JOLT Transformation Cheat Sheet


## Introduction, Basic Concepts

## Patterns

### Replacing the kind value

We do this all the time.

example : SeismicAcquisitionSurvey.1.0.0.json to SeismicAcquisitionSurvey.1.1.0.json
```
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
```
* "kind": { ... }: This specifies the "kind" property in the output JSON. The value of this property will be defined by the rules inside the curly braces.
* "osdu:wks:master-data--SeismicAcquisitionSurvey:1.0.0": { ... }: This is a key-value pair inside the "kind" property. The key "osdu:wks:master-data--SeismicAcquisitionSurvey:1.0.0" represents the older version of data. The value of this key is an object with transformation rules.
* "#osdu:wks:master-data--SeismicAcquisitionSurvey:1.1.0": "kind": This is a key-value pair inside the object with the key "osdu:wks:master-data--SeismicAcquisitionSurvey:1.0.0". The key "#osdu:wks:master-data--SeismicAcquisitionSurvey:1.1.0" represents a newer version of the data. The value "kind" suggests that it is updating the "kind" property to the newer version.

### Restructure attributes

example : SeismicAcquisitionSurvey.1.0.0.json to SeismicAcquisitionSurvey.1.1.0.json
```
[{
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
* "\*": "&": This rule uses the wildcard "*" to match all keys at the root level and the "&" symbol to copy the original key-value pairs as they are to the output.
* "*": "data.&": This rule matches all keys at the root level of the "data" object and prepends "data." to the key in the output. For example, if the input had a key "foo" under "data," the output will have a key "data.foo."
* next set of instructions within "data": { ... } is as per migration guide - https://community.opengroup.org/osdu/data/data-definitions/-/blob/master/Guides/MigrationGuides/M10/SeismicAcquisitionSurvey.1.0.0.md

### Object to Array of Object

...

---

[Back to TOC](#TOC)
