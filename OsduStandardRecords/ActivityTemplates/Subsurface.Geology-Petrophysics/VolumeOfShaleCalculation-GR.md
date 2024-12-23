# `VolumeOfShaleCalculation - GR` - Activity Template Guide

## Table of Contents

1. [Activity Template Metadata](#activity-template-metadata)
2. [Purpose and Benefits of the Activity Template](#purpose-and-benefits-of-the-activity-template)
3. [Overview of the Volume of Shale Activity Template](#overview-of-the-volume-of-shale-activity-template)
   - [Input Parameters](#input-parameters)
   - [Output Parameters](#output-parameters)

## Activity Template Metadata

---

### Overview
| **Attribute**       | **Details**                                                                                                                                            |
|---------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Name**            | Volume of Shale Calculation - GR                                                                                                      |
| **Status**          | Accepted                                                                                                                                               |
| **Description**     | A structured template for calculating the volume of shale (Vsh) using gamma ray (GR) measurements. |
| **Source Kind**     | `osdu:wks:master-data--ActivityTemplate:1.1.0`                                                                                                         |
| **Schema Status**   | Published                                                                                                                                              |
| **First Deployed**  | Milestone M25                                                                                                                                          |

---

## Purpose and Benefits of the Activity Template

The OSDU Activity Template for Volume of Shale (Vsh) calculation standardizes workflows, ensuring consistency, accuracy, and adaptability. Key benefits include:

- **Automation**: Reduces manual effort by automating Vsh calculations from gamma ray logs.
- **Standardization**: Ensures adherence to industry methodologies for reliable results.
- **Collaboration**: Facilitates sharing of workflows across teams and organizations.
- **Customization**: Configurable parameters to address diverse geological scenarios.

This template empowers users to derive critical shale volume estimates for improved reservoir characterization and informed decision-making.

---

## Overview of the Volume of Shale Activity Template

The Volume of Shale Activity Template defines a structured process for calculating Vsh using GR data from well logs. It includes clearly defined input and output parameters to ensure accurate and consistent calculations.

### Input Parameters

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

