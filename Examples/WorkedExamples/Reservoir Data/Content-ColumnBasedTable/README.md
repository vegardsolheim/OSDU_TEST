<a name="TOC"></a>
**Table of Contents**

[[_TOC_]]

# content--ColumnBasedTable

This content schema, [content--ColumnBasedTable](../../../../E-R/content/ColumnBasedTable.1.0.0.md), reuses
the [column metadata](../../../../E-R/abstract/AbstractReferencePropertyType.1.2.0.md) from
the [work-product-component--ColumnBasedTable](../../../../E-R/work-product-component/ColumnBasedTable.1.3.0.md) but
simplifies the `ColumnValues[]` to allow embedded absent array values (`null`) and IEEE floating point numbers
including `NaN`, `+Infinity`, `-Infinity`. The arrays are defined via
1. [AbstractBooleanArray.1.0.0.json](../../../../Authoring/abstract/AbstractBooleanArray.1.0.0.json)
2. [AbstractIntegerArray.1.0.0.json](../../../../Authoring/abstract/AbstractIntegerArray.1.0.0.json)
3. [AbstractNumberArray.1.0.0.json](../../../../Authoring/abstract/AbstractNumberArray.1.0.0.json)
4. [AbstractStringArray.1.0.0.json](../../../../Authoring/abstract/AbstractStringArray.1.0.0.json)
5. and all array definitions combined [AbstractColumnValues.1.0.0.json](../../../../Authoring/abstract/AbstractColumnValues.1.0.0.json)

This simplification avoids the use of the separate `UndefinedValueRows[]` as in
work-product-component--ColumnBasedTable.

---

[Back to TOC](#TOC)

# work-product-components addressing Subsets of content-ColumnBasedTable

A single cloud-based content representation may be referred to by multiple work-product-components,
e.g., [GenericRepresentation](../../../../E-R/work-product-component/GenericRepresentation.1.2.0.md)
and/or [GenericProperty](../../../../E-R/work-product-component/GenericProperty.1.2.0.md). The subset selection
mechanism is contained in a
dedicated [dataset--File.ColumnBasedTable](../../../../E-R/dataset/File.ColumnBasedTable.1.0.0.md).

The principle is explained in the instance diagram below:

![work-product-component to dataset to content](./illustrations/wpc-dataset-cbt.drawio.png)

<details>

<summary>File.ColumnBasedTable selecting two columns, Longitude and Latitude — example for GenericRepresentation usage</summary>

<OsduImportJSON>[Full dataset--File.ColumnBasedTable record](./dataset/File.ColumnBasedTable.Representation.json#only.data.DatasetProperties|Selections)</OsduImportJSON>

```json
{
  "data": {
    "DatasetProperties": {
      "FileSourceInfo": {
        "FileSource": "s3://default_bucket/r1/data/provided/documents/NT66-AGG.json",
        "PreloadFilePath": "s3://staging-area/r7/raw-data/provided/documents/NT66-AGG.json",
        "PreloadFileCreateUser": "somebody@acme.org",
        "PreloadFileCreateDate": "2019-12-16T11:46:20.163Z",
        "PreloadFileModifyUser": "somebody.else@acme.org",
        "PreloadFileModifyDate": "2019-12-20T17:20:05.356Z",
        "Name": "NT66-AGG.json",
        "FileSize": "459895122",
        "EncodingFormatTypeID": "namespace:reference-data--EncodingFormatType:application%2Fjson:",
        "Checksum": "d41d8cd98f00b204e9800998ecf8427e",
        "ChecksumAlgorithm": "SHA-256"
      }
    },
    "Selections": [
      {
        "ColumnName": "LONGITUD: WGS84 Longitude"
      },
      {
        "ColumnName": "LATITUDE: WGS84 Latitude"
      }
    ]
  }
}
```
</details>

<details>

<summary>File.ColumnBasedTable selecting a gravity property column,  — example for GenericProperty usage of a single column</summary>

<OsduImportJSON>[Full dataset--File.ColumnBasedTable record](./dataset/File.ColumnBasedTable.Property10.json#only.data.DatasetProperties|Selections)</OsduImportJSON>

```json
{
  "data": {
    "DatasetProperties": {
      "FileSourceInfo": {
        "FileSource": "s3://default_bucket/r1/data/provided/documents/NT66-AGG.json",
        "PreloadFilePath": "s3://staging-area/r7/raw-data/provided/documents/NT66-AGG.json",
        "PreloadFileCreateUser": "somebody@acme.org",
        "PreloadFileCreateDate": "2019-12-16T11:46:20.163Z",
        "PreloadFileModifyUser": "somebody.else@acme.org",
        "PreloadFileModifyDate": "2019-12-20T17:20:05.356Z",
        "Name": "NT66-AGG.json",
        "FileSize": "459895122",
        "EncodingFormatTypeID": "namespace:reference-data--EncodingFormatType:application%2Fjson:",
        "Checksum": "d41d8cd98f00b204e9800998ecf8427e",
        "ChecksumAlgorithm": "SHA-256"
      }
    },
    "Selections": [
      {
        "ColumnName": "gD_EQUIV_2p2_120M_GG: Equivalent source derived vertical gravity (mGal)"
      }
    ]
  }
}
```
</details>

---

[Back to TOC](#TOC)

# Example Content

<details>

<summary>Column Metadata, 37 Columns </summary>

<OsduImportJSON>[Full ColumnBasedTable content record](./content/content--ColumnBasedTable.json#only.SchemaKind|ColumnBasedTableType|Columns)</OsduImportJSON>

```json
{
  "SchemaKind": "osdu:wks:content--ColumnBasedTable:1.0.0",
  "ColumnBasedTableType": "namespace:reference-data--ColumnBasedTableType:ColumnBasedTableTemplateControlled:",
  "Columns": [
    {
      "ColumnName": "RT",
      "ValueType": "string",
      "ValueCount": 1
    },
    {
      "ColumnName": "FLTLINE: Line number",
      "ValueType": "number",
      "ValueCount": 1
    },
    {
      "ColumnName": "ALTITUDE: Sensor Height above WGS84 ellipsoid with Geoid (EGM96) correcti",
      "ValueType": "number",
      "ValueCount": 1,
      "UnitQuantityID": "namespace:reference-data--UnitQuantity:length:",
      "UnitOfMeasureID": "namespace:reference-data--UnitOfMeasure:m:"
    },
    {
      "ColumnName": "Clearance_Bath: Aircraft Clearance above Bathymetry surface (m)",
      "ValueType": "number",
      "ValueCount": 1,
      "UnitQuantityID": "namespace:reference-data--UnitQuantity:length:",
      "UnitOfMeasureID": "namespace:reference-data--UnitOfMeasure:m:"
    },
    {
      "ColumnName": "DEM: Terrain Height above WGS84 ellipsoid with Geoid (EGM96) correct",
      "ValueType": "number",
      "ValueCount": 1,
      "UnitQuantityID": "namespace:reference-data--UnitQuantity:length:",
      "UnitOfMeasureID": "namespace:reference-data--UnitOfMeasure:m:"
    },
    {
      "ColumnName": "DRAPESURFACE_EQUIV_120M: Drape surface for equivalent source construction (m)",
      "ValueType": "number",
      "ValueCount": 1,
      "UnitQuantityID": "namespace:reference-data--UnitQuantity:length:",
      "UnitOfMeasureID": "namespace:reference-data--UnitOfMeasure:m:"
    },
    {
      "ColumnName": "DRAPESURFACE_FOURIER_120M: Drape surface for fourier reconstruction (m)",
      "ValueType": "number",
      "ValueCount": 1,
      "UnitQuantityID": "namespace:reference-data--UnitQuantity:length:",
      "UnitOfMeasureID": "namespace:reference-data--UnitOfMeasure:m:"
    },
    {
      "ColumnName": "EAST: WGS84 SUTM55 Easting",
      "ValueType": "number",
      "ValueCount": 1,
      "UnitQuantityID": "namespace:reference-data--UnitQuantity:length:",
      "UnitOfMeasureID": "namespace:reference-data--UnitOfMeasure:m:"
    },
    {
      "ColumnName": "FIDUCIAL: Fiducial (seconds)",
      "ValueType": "number",
      "ValueCount": 1,
      "UnitQuantityID": "namespace:reference-data--UnitQuantity:time:",
      "UnitOfMeasureID": "namespace:reference-data--UnitOfMeasure:s:"
    },
    {
      "ColumnName": "gD_EQUIV_2p2: Equivalent source derived vertical gravity (mGal)",
      "ValueType": "number",
      "ValueCount": 1,
      "UnitQuantityID": "namespace:reference-data--UnitQuantity:linear%20acceleration:",
      "UnitOfMeasureID": "namespace:reference-data--UnitOfMeasure:mGal:"
    },
    {
      "ColumnName": "gD_EQUIV_2p2_120M_GG: Equivalent source derived vertical gravity (mGal)",
      "ValueType": "number",
      "ValueCount": 1,
      "UnitQuantityID": "namespace:reference-data--UnitQuantity:linear%20acceleration:",
      "UnitOfMeasureID": "namespace:reference-data--UnitOfMeasure:mGal:"
    },
    {
      "ColumnName": "gD_FOURIER_0p0_1000_LWT_C120_ML: Fourier derived vertical Gravity(mGal)",
      "ValueType": "number",
      "ValueCount": 1,
      "UnitQuantityID": "namespace:reference-data--UnitQuantity:linear%20acceleration:",
      "UnitOfMeasureID": "namespace:reference-data--UnitOfMeasure:mGal:"
    },
    {
      "ColumnName": "gD_FOURIER_2p2_1000_LWT_C120_ML: Fourier derived vertical Gravity(mGal)",
      "ValueType": "number",
      "ValueCount": 1,
      "UnitQuantityID": "namespace:reference-data--UnitQuantity:linear%20acceleration:",
      "UnitOfMeasureID": "namespace:reference-data--UnitOfMeasure:mGal:"
    },
    {
      "ColumnName": "GDD_EQUIV_2p2: Equivalent source derived vertical gravity gradient(Eotvos)",
      "ValueType": "number",
      "ValueCount": 1,
      "UnitQuantityID": "namespace:reference-data--UnitQuantity:reciprocal%20time%20squared:",
      "UnitOfMeasureID": "namespace:reference-data--UnitOfMeasure:eotvos:"
    },
    {
      "ColumnName": "GDD_EQUIV_2p2_120M_GG: Equivalent source derived vertical gravity gradient(Eotvos)",
      "ValueType": "number",
      "ValueCount": 1,
      "UnitQuantityID": "namespace:reference-data--UnitQuantity:reciprocal%20time%20squared:",
      "UnitOfMeasureID": "namespace:reference-data--UnitOfMeasure:eotvos:"
    },
    {
      "ColumnName": "GDD_FOURIER_0p0_1000_LWT_C120_ML: Fourier derived vertical gravity gradient(Eotvos)",
      "ValueType": "number",
      "ValueCount": 1,
      "UnitQuantityID": "namespace:reference-data--UnitQuantity:reciprocal%20time%20squared:",
      "UnitOfMeasureID": "namespace:reference-data--UnitOfMeasure:eotvos:"
    },
    {
      "ColumnName": "GDD_FOURIER_2p2_1000_LWT_C120_ML: Fourier derived vertical gravity gradient(Eotvos)",
      "ValueType": "number",
      "ValueCount": 1,
      "UnitQuantityID": "namespace:reference-data--UnitQuantity:reciprocal%20time%20squared:",
      "UnitOfMeasureID": "namespace:reference-data--UnitOfMeasure:eotvos:"
    },
    {
      "ColumnName": "GDD_SPATIAL_2p2_2000x2800: Spatially derived vertical gravity gradient",
      "ValueType": "number",
      "ValueCount": 1,
      "UnitQuantityID": "namespace:reference-data--UnitQuantity:reciprocal%20time%20squared:",
      "UnitOfMeasureID": "namespace:reference-data--UnitOfMeasure:eotvos:"
    },
    {
      "ColumnName": "GDD_SPATIAL_2p2_DT_2000x2800: 1D Detrended Spatially derived vertical gravity gradient",
      "ValueType": "number",
      "ValueCount": 1,
      "UnitQuantityID": "namespace:reference-data--UnitQuantity:reciprocal%20time%20squared:",
      "UnitOfMeasureID": "namespace:reference-data--UnitOfMeasure:eotvos:"
    },
    {
      "ColumnName": "GNE_EQUIV_2p2: Equivalent source derived Gne curvature gradient(Eotvos)",
      "ValueType": "number",
      "ValueCount": 1,
      "UnitQuantityID": "namespace:reference-data--UnitQuantity:reciprocal%20time%20squared:",
      "UnitOfMeasureID": "namespace:reference-data--UnitOfMeasure:eotvos:"
    },
    {
      "ColumnName": "GNE_EQUIV_2p2_120M_GG: Equivalent source derived Gne curvature gradient(Eotvos)",
      "ValueType": "number",
      "ValueCount": 1,
      "UnitQuantityID": "namespace:reference-data--UnitQuantity:reciprocal%20time%20squared:",
      "UnitOfMeasureID": "namespace:reference-data--UnitOfMeasure:eotvos:"
    },
    {
      "ColumnName": "GNE_FOURIER_0p0_1000_LWT_C120_ML: Fourier derived Gne curvature gradient(Eotvos)",
      "ValueType": "number",
      "ValueCount": 1,
      "UnitQuantityID": "namespace:reference-data--UnitQuantity:reciprocal%20time%20squared:",
      "UnitOfMeasureID": "namespace:reference-data--UnitOfMeasure:eotvos:"
    },
    {
      "ColumnName": "GNE_FOURIER_2p2_1000_LWT_C120_ML: Fourier derived Gne curvature gradient(Eotvos)",
      "ValueType": "number",
      "ValueCount": 1,
      "UnitQuantityID": "namespace:reference-data--UnitQuantity:reciprocal%20time%20squared:",
      "UnitOfMeasureID": "namespace:reference-data--UnitOfMeasure:eotvos:"
    },
    {
      "ColumnName": "GUV_EQUIV_2p2: Equivalent source derived Guv curvature gradient(Eotvos)",
      "ValueType": "number",
      "ValueCount": 1,
      "UnitQuantityID": "namespace:reference-data--UnitQuantity:reciprocal%20time%20squared:",
      "UnitOfMeasureID": "namespace:reference-data--UnitOfMeasure:eotvos:"
    },
    {
      "ColumnName": "GUV_EQUIV_2p2_120M_GG: Equivalent source derived Guv curvature gradient(Eotvos)",
      "ValueType": "number",
      "ValueCount": 1,
      "UnitQuantityID": "namespace:reference-data--UnitQuantity:reciprocal%20time%20squared:",
      "UnitOfMeasureID": "namespace:reference-data--UnitOfMeasure:eotvos:"
    },
    {
      "ColumnName": "GUV_FOURIER_0p0_1000_LWT_C120_ML: Fourier derived Guv curvature gradient(Eotvos)",
      "ValueType": "number",
      "ValueCount": 1,
      "UnitQuantityID": "namespace:reference-data--UnitQuantity:reciprocal%20time%20squared:",
      "UnitOfMeasureID": "namespace:reference-data--UnitOfMeasure:eotvos:"
    },
    {
      "ColumnName": "GUV_FOURIER_2p2_1000_LWT_C120_ML: Fourier derived Guv curvature gradient(Eotvos)",
      "ValueType": "number",
      "ValueCount": 1,
      "UnitQuantityID": "namespace:reference-data--UnitQuantity:reciprocal%20time%20squared:",
      "UnitOfMeasureID": "namespace:reference-data--UnitOfMeasure:eotvos:"
    },
    {
      "ColumnName": "LATITUDE: WGS84 Latitude",
      "ValueType": "number",
      "ValueCount": 1,
      "UnitQuantityID": "namespace:reference-data--UnitQuantity:plane%20angle:",
      "UnitOfMeasureID": "namespace:reference-data--UnitOfMeasure:dega:"
    },
    {
      "ColumnName": "LONGITUD: WGS84 Longitude",
      "ValueType": "number",
      "ValueCount": 1,
      "UnitQuantityID": "namespace:reference-data--UnitQuantity:plane%20angle:",
      "UnitOfMeasureID": "namespace:reference-data--UnitOfMeasure:dega:"
    },
    {
      "ColumnName": "NORTH: WGS84 SUTM55 Northing",
      "ValueType": "number",
      "ValueCount": 1,
      "UnitQuantityID": "namespace:reference-data--UnitQuantity:length:",
      "UnitOfMeasureID": "namespace:reference-data--UnitOfMeasure:m:"
    },
    {
      "ColumnName": "ON_LINE: AGG on line indicator",
      "ValueType": "boolean",
      "ValueCount": 1
    },
    {
      "ColumnName": "RADAR: Radar Altimeter (m)",
      "ValueType": "number",
      "ValueCount": 1,
      "UnitQuantityID": "namespace:reference-data--UnitQuantity:length:",
      "UnitOfMeasureID": "namespace:reference-data--UnitOfMeasure:m:"
    },
    {
      "ColumnName": "surf_grv_plus_trend: surf_grv_plus_trend",
      "ValueType": "number",
      "ValueCount": 1
    },
    {
      "ColumnName": "T_DD: SeaLevel Terrain effect calculated for DD(assumes density corre",
      "ValueType": "number",
      "ValueCount": 1,
      "UnitQuantityID": "namespace:reference-data--UnitQuantity:reciprocal%20time%20squared:",
      "UnitOfMeasureID": "namespace:reference-data--UnitOfMeasure:eotvos:"
    },
    {
      "ColumnName": "T_NE: SeaLevel Terrain effect calculated for NE(assumes density corre",
      "ValueType": "number",
      "ValueCount": 1,
      "UnitQuantityID": "namespace:reference-data--UnitQuantity:reciprocal%20time%20squared:",
      "UnitOfMeasureID": "namespace:reference-data--UnitOfMeasure:eotvos:"
    },
    {
      "ColumnName": "T_UV: SeaLevel Terrain effect calculated for UV(assumes density corre",
      "ValueType": "number",
      "ValueCount": 1,
      "UnitQuantityID": "namespace:reference-data--UnitQuantity:reciprocal%20time%20squared:",
      "UnitOfMeasureID": "namespace:reference-data--UnitOfMeasure:eotvos:"
    },
    {
      "ColumnName": "TURBULENCE: Estimated vertical platform turbulence (mg)",
      "ValueType": "number",
      "ValueCount": 1,
      "UnitQuantityID": "namespace:reference-data--UnitQuantity:linear%20acceleration:",
      "UnitOfMeasureID": "namespace:reference-data--UnitOfMeasure:mGal:"
    }
  ]
}
```
</details>

<details>

<summary>ColumnValues, showing only array column index 10 with 5 absent numbers</summary>

<OsduImportJSON>[Full ColumnBasedTable content record](./content/content--ColumnBasedTable.json#only.ColumnSize|ColumnsOfValues[10])</OsduImportJSON>

```json
{
  "ColumnSize": 33,
  "ColumnsOfValues": [
    {
      "ValueType": "NullableFloatArray",
      "Floats": [
        null,
        null,
        null,
        null,
        null,
        -16.4,
        -16.4,
        -16.4,
        -16.39,
        -16.39,
        -16.39,
        -16.38,
        -16.38,
        -16.38,
        -16.37,
        -16.37,
        -16.37,
        -16.36,
        -16.36,
        -16.36,
        -16.36,
        -16.36,
        -16.35,
        -16.35,
        -16.35,
        -16.35,
        -16.35,
        -16.35,
        -16.35,
        -16.35,
        -16.35,
        -16.35,
        -16.35
      ]
    }
  ]
}
```
</details>

---

[Back to TOC](#TOC)