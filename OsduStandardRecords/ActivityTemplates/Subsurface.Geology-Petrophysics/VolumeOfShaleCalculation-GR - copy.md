<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# Volume of Shale (Vsh) Calculation from Gamma ray (GR) Measurements [Status: Accepted]
The Volume of Shale Activity Template defines a structured process for calculating Vsh using GR measurements from selected OSDU Data Platform WellLog sets. It includes clearly defined input and output parameters, along with suggested default values to ensure accurate and consistent calculations. This enables repeatable results, with full data lineage, and facilitates ensembles and sensitivity analysis.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:master-data--ActivityTemplate:1.1.0` 
* Schema status: PUBLISHED
* First deployed with milestone M25, tag v0.28.1
* Governance Authorities: OSDU
---
[Back to Overview README](../../../E-R/README.md) --- [Back to TOC](#TOC)


## Purpose and Benefits of the Activity Template

The OSDU Activity Template for Volume of Shale (Vsh) calculation standardizes workflows, ensuring consistency, accuracy, and adaptability. Key benefits include:

- **Automation**: Reduces manual effort by automating Vsh calculations from gamma ray logs.
- **Standardization**: Ensures adherence to industry methodologies for reliable results.
- **Collaboration**: Facilitates sharing of workflows across teams and organizations.
- **Customization**: Configurable parameters to address diverse geological scenarios.

This template empowers users to derive critical shale volume estimates for improved reservoir characterization and informed decision-making.

---

[Back to Overview README](../../../E-R/README.md) --- [Back to TOC](#TOC)

# Input & Output Parameters and Default values of this Activity Template
Notes:
* Default values can be overwritten by the user
* Minimum Occurrence of `1` is a required property. Infinity is represented by a `-1` 
* Parameters can have either a `UnitQuantity` or a PWLS `PropertyType`


## 1. Table of Input Parameters


| Parameter Name                  | Parameter Kind | Description                                                                                                        | Default Value | Data Object Content Type              | Unit Quantity | PWLS Property Name | Minimum Occurrence [Required] | Maximum Occurrence |
|---------------------------------|----------------|--------------------------------------------------------------------------------------------------------------------|---------------|---------------------------------------|---------------|--------------------|-------------------------------|--------------------|
| `WellLog Set`                   | DataObject     | A user selects the 'WellLog' data set that contains the required Curve ID                                          |               | `work-product-component--WellLog`     |               |                    | 1                             | Infinity           | 
| `Curve ID`                      | String         | A user selected the relevent Curve ID from the OSDU `WellLog`                                                      | `GR`          |                                       |               |                    | 1                             | Infinity           |
| `Lower Percentile Distribution` | Double         | A user enter section of the lower bounds of input measurement distribution, for example  a value of  5%            |               |                                       | Dimensionless |                    | 1                             | Infinity           |
| `Upper Percentile Distribution` | Double         | A user enter section of the upper or higher bounds of input measurement distribution, for example  a value of  95% |               |                                       | Dimensionless |                    | 1                             | Infinity           |
| `Minimum Gamma Ray`             | Double         | A user enter section of the minimum gamma ray value from the distribution                                          |               |                                       |               | gamma ray          | 1                             | Infinity           |
| `Maximum Gamma Ray`             | Double         | A user enter section of the maximum gamma ray value from the distribution                                          |               |                                       |               | max gamma ray      | 1                             | Infinity           |
| `IsClipped`                     | Boolean        | A user enter section to indicate if the distribution of input values i.e. GR have been clipped                     | `true`        |                                       |               |                    | 1                             | Infinity           |
| `Calculation Model`             | DataObject     | The model used to generate the Vsh values. This is an OSDU reference value list `VshCalculationModel`              | `Linear`      | `reference-data--VshCalculationModel` |               |                    | 1                             | 1                  |

[Back to Overview README](../../../E-R/README.md) --- [Back to TOC](#TOC)


---

## 2. Table of Output Parameters

| Parameter Name        | Parameter Kind | Description                                                                     | Default Value | Data Object Content Type          | Unit Quantity | PWLS Property Name | Minimum Occurrence [Required] | Maximum Occurrence |
|-----------------------|----------------|---------------------------------------------------------------------------------|---------------|-----------------------------------|---------------|--------------------|-------------------------------|--------------------|
| `Output WellLog Set`  | DataObject     | Reference to the 'WellLog' data set that contains the calculated `Vsh` Curve ID |               | `work-product-component--WellLog` |               |                    | 1                             | Infinity           | 
| `Output Vsh Curve ID` | String         | The `CurveID` identifier of the resulting calculated Vsh                        | `Vsh`         |                                   |               | Dimensionless      | 1                             | Infinity           |

[Back to Overview README](../../../E-R/README.md) --- [Back to TOC](#TOC)


---

The following parameters are required as inputs to calculate the volume of shale:

#### WellLog Set

- **Purpose**: Provides the input well log data containing gamma ray measurements.
- **Type**: DataObject
- **Details**:
  - Must be of type `work-product-component--WellLog`.
  - At least one instance is required.
  - No maximum limit.

#### Curve ID

- **Purpose**: Identifies the gamma ray curve in the input data.
- **Type**: String
- **Details**:
  - Default value is `GR` (Gamma Ray).
  - At least one value is required.
  - Supports multiple instances if necessary.

#### Lower Percentile Distribution

- **Purpose**: Specifies the lower bound for gamma ray percentile distribution.
- **Type**: Double
- **Details**:
  - Must use a recognized unit quantity ID.
  - At least one value is required.

#### Upper Percentile Distribution

- **Purpose**: Specifies the upper bound for gamma ray percentile distribution.
- **Type**: Double
- **Details**:
  - Must use a recognized unit quantity ID.
  - At least one value is required.

#### Minimum Gamma Ray

- **Purpose**: Represents the minimum gamma ray value considered for the calculation.
- **Type**: Double
- **Details**:
  - Defined by the property type `gamma ray`.
  - At least one value is required.

#### Maximum Gamma Ray

- **Purpose**: Represents the maximum gamma ray value considered for the calculation.
- **Type**: Double
- **Details**:
  - Defined by the property type `max gamma ray`.
  - At least one value is required.

#### IsClipped

- **Purpose**: Determines whether values outside the range should be clipped.
- **Type**: Boolean
- **Details**:
  - Default value is `true`.
  - Users can set it to `false` if clipping is not required.
  - At least one value is required.

#### Calculation Model

- **Purpose**: Specifies the calculation model for Vsh.
- **Type**: DataObject
- **Details**:
  - Must use a content type `reference-data--VshCalculationModel`.
  - Default value is `Linear`.
  - Only one instance is allowed.

---

### Output Parameters

The following parameters represent the outputs of the Vsh calculation:

#### Output WellLog Set

- **Purpose**: Contains the resulting well log data with calculated Vsh values.
- **Type**: DataObject
- **Details**:
  - Must be of type `work-product-component--WellLog`.
  - At least one instance is required.

#### Output Vsh Curve ID

- **Purpose**: Identifies the resulting Vsh curve in the output data.
- **Type**: String
- **Details**:
  - Default value is `Vsh`.
  - Users can customize this value if needed.
  - At least one value is required.

---

