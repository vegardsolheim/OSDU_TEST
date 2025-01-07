<a name="TOC"></a>
**Table of Contents**

[[_TOC_]]

# Tabular Data

## ColumnBasedTable Work Product Component

The [work-product-component--ColumnBasedTable](../../../../E-R/work-product-component/ColumnBasedTable.1.4.0.md) serves
as a 'Swiss army knife' for tabular data. There are multiple ways table content can be represented:

Common for all variants is the complete metadata definition in the `data` block of the work-product-component,
specifically:

* `KeyColumns`, mandatory for look-up tables, absent or empty for generic tabular data.
* `Columns`, all non-key data columns.
* `ColumnSize`, the number of 'rows' in the table.
* Since version 1.4.0, the ColumnBasedTable can refer explicitly to its context, either
    * via `MasterDataID` to projects or surveys or
    * via `WorkProductComponentID` to other work-product-components, e.g., Activity records.

There are significant differences in the way **_content_** is associated. Variants are explored in the following
diagram, all of them using work-product-component--ColumnBasedTable as 'catalog' record type:

![Tabular Data](./illustrations/wpc-cbt-File.TabularData.drawio.png)

The different variants are presented as worked example in the following chapters.

---

[Back to TOC](#TOC)

## 1. Small Look-up Tables

![Tabular Data](./illustrations/wpc-cbt-embedded.drawio.png)

For small tables, often look-up tables, the tabular content can be embedded in the
work-product-component--ColumnBasedTable. A [Facies table](../ColumnBasedTable/README.md#facies-table) is demonstrated
in a related page.

Embedded content is placed inside the Storage record inside the `data` block under the `ColumnValues` array. Here the
columns defined under `KeyColumns` and `Columns` reappear as data arrays.

---

[Back to TOC](#TOC)

## 2. Size-Unlimited, Structured Raw Data

![Tabular Data](./illustrations/wpc-cbt-File.TabularData-ASEG-Raw.drawio.png)

Work product component records (Storage records) are size limited. Large data are then handled by the
[Dataset Service](https://community.opengroup.org/osdu/platform/system/dataset/-/tree/master/docs/docs). Data files in
cloud storage are represented by the dataset group-type in the Storage Service.

Tabular data can conveniently use the [dataset--File.TabularData](../../../../E-R/dataset/File.TabularData.1.0.0.md).
This record repeats the column metadata but adds properties relevant to parsing the raw file data.

This is demonstrated with a Gravity/Magnetic dataset, which is truncated for the purpose of
the [example](./content/NT66-AGG-Data.truncated.dat). This is the file, which is subjected to registering with the
Dataset Service. Originally, the data were accompanied by [metadata](./content/NT66-AGG-Metadata.dfn), here following
the ASEG GDF2 standard.

<details>

<summary>2. File.TabularData Column Metadata</summary>

<OsduImportJSON>[Full TabularData content record](./dataset/File.TabularData.JSON-NT66-AGG.json#only.data.ColumnBasedTableTemplateID|Columns)</OsduImportJSON>

```json
{
  "data": {
    "ColumnBasedTableTemplateID": "namespace:master-data--ColumnBasedTableTemplate:ASEG-GDF2-NT66-AGD:",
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
}
```

</details>

<details>

<summary>2. File.TabularData ColumnSpecifications</summary>

<OsduImportJSON>[Full TabularData content record](./dataset/File.TabularData.ASEG-NT66-AGG.json#only.data.ColumnSpecifications)</OsduImportJSON>

```json
{
  "data": {
    "ColumnSpecifications": [
      {
        "ColumnName": "RT",
        "ColumnFormat": "A4",
        "ColumnSize": 4,
        "ColumnStart": 0
      },
      {
        "ColumnName": "FLTLINE: Line number",
        "ColumnFormat": "F10.1",
        "ColumnSize": 10,
        "ColumnStart": 4
      },
      {
        "ColumnName": "ALTITUDE: Sensor Height above WGS84 ellipsoid with Geoid (EGM96) correcti",
        "ColumnFormat": "F7.2",
        "ColumnSize": 7,
        "ColumnStart": 14,
        "AbsentValue": "-99.99"
      },
      {
        "ColumnName": "Clearance_Bath: Aircraft Clearance above Bathymetry surface (m)",
        "ColumnFormat": "F18.2",
        "ColumnSize": 18,
        "ColumnStart": 21,
        "AbsentValue": "-9999999999999.99"
      },
      {
        "ColumnName": "DEM: Terrain Height above WGS84 ellipsoid with Geoid (EGM96) correct",
        "ColumnFormat": "F8.2",
        "ColumnSize": 8,
        "ColumnStart": 39,
        "AbsentValue": "-999.99"
      },
      {
        "ColumnName": "DRAPESURFACE_EQUIV_120M: Drape surface for equivalent source construction (m)",
        "ColumnFormat": "F7.2",
        "ColumnSize": 7,
        "ColumnStart": 47,
        "AbsentValue": "-99.99"
      },
      {
        "ColumnName": "DRAPESURFACE_FOURIER_120M: Drape surface for fourier reconstruction (m)",
        "ColumnFormat": "F7.2",
        "ColumnSize": 7,
        "ColumnStart": 54,
        "AbsentValue": "-99.99"
      },
      {
        "ColumnName": "EAST: WGS84 SUTM55 Easting",
        "ColumnFormat": "F20.2",
        "ColumnSize": 20,
        "ColumnStart": 61,
        "AbsentValue": "-999999999999999.99"
      },
      {
        "ColumnName": "FIDUCIAL: Fiducial (seconds)",
        "ColumnFormat": "F14.1",
        "ColumnSize": 14,
        "ColumnStart": 81,
        "AbsentValue": "-9999999999.9"
      },
      {
        "ColumnName": "gD_EQUIV_2p2: Equivalent source derived vertical gravity (mGal)",
        "ColumnFormat": "F20.2",
        "ColumnSize": 20,
        "ColumnStart": 95,
        "AbsentValue": "-999999999999999.99"
      },
      {
        "ColumnName": "gD_EQUIV_2p2_120M_GG: Equivalent source derived vertical gravity (mGal)",
        "ColumnFormat": "F20.2",
        "ColumnSize": 20,
        "ColumnStart": 115,
        "AbsentValue": "-999999999999999.99"
      },
      {
        "ColumnName": "gD_FOURIER_0p0_1000_LWT_C120_ML: Fourier derived vertical Gravity(mGal)",
        "ColumnFormat": "F20.2",
        "ColumnSize": 20,
        "ColumnStart": 135,
        "AbsentValue": "-999999999999999.99"
      },
      {
        "ColumnName": "gD_FOURIER_2p2_1000_LWT_C120_ML: Fourier derived vertical Gravity(mGal)",
        "ColumnFormat": "F20.2",
        "ColumnSize": 20,
        "ColumnStart": 155,
        "AbsentValue": "-999999999999999.99"
      },
      {
        "ColumnName": "GDD_EQUIV_2p2: Equivalent source derived vertical gravity gradient(Eotvos)",
        "ColumnFormat": "F20.2",
        "ColumnSize": 20,
        "ColumnStart": 175,
        "AbsentValue": "-999999999999999.99"
      },
      {
        "ColumnName": "GDD_EQUIV_2p2_120M_GG: Equivalent source derived vertical gravity gradient(Eotvos)",
        "ColumnFormat": "F20.2",
        "ColumnSize": 20,
        "ColumnStart": 195,
        "AbsentValue": "-999999999999999.99"
      },
      {
        "ColumnName": "GDD_FOURIER_0p0_1000_LWT_C120_ML: Fourier derived vertical gravity gradient(Eotvos)",
        "ColumnFormat": "F6.2",
        "ColumnSize": 6,
        "ColumnStart": 215,
        "AbsentValue": "-9.99"
      },
      {
        "ColumnName": "GDD_FOURIER_2p2_1000_LWT_C120_ML: Fourier derived vertical gravity gradient(Eotvos)",
        "ColumnFormat": "F20.2",
        "ColumnSize": 20,
        "ColumnStart": 221,
        "AbsentValue": "-999999999999999.99"
      },
      {
        "ColumnName": "GDD_SPATIAL_2p2_2000x2800: Spatially derived vertical gravity gradient",
        "ColumnFormat": "F20.2",
        "ColumnSize": 20,
        "ColumnStart": 241,
        "AbsentValue": "-999999999999999.99"
      },
      {
        "ColumnName": "GDD_SPATIAL_2p2_DT_2000x2800: 1D Detrended Spatially derived vertical gravity gradient",
        "ColumnFormat": "F20.2",
        "ColumnSize": 20,
        "ColumnStart": 261,
        "AbsentValue": "-999999999999999.99"
      },
      {
        "ColumnName": "GNE_EQUIV_2p2: Equivalent source derived Gne curvature gradient(Eotvos)",
        "ColumnFormat": "F17.2",
        "ColumnSize": 17,
        "ColumnStart": 281,
        "AbsentValue": "-999999999999.99"
      },
      {
        "ColumnName": "GNE_EQUIV_2p2_120M_GG: Equivalent source derived Gne curvature gradient(Eotvos)",
        "ColumnFormat": "F20.2",
        "ColumnSize": 20,
        "ColumnStart": 298,
        "AbsentValue": "-999999999999999.99"
      },
      {
        "ColumnName": "GNE_FOURIER_0p0_1000_LWT_C120_ML: Fourier derived Gne curvature gradient(Eotvos)",
        "ColumnFormat": "F6.2",
        "ColumnSize": 6,
        "ColumnStart": 318,
        "AbsentValue": "-9.99"
      },
      {
        "ColumnName": "GNE_FOURIER_2p2_1000_LWT_C120_ML: Fourier derived Gne curvature gradient(Eotvos)",
        "ColumnFormat": "F6.2",
        "ColumnSize": 6,
        "ColumnStart": 324,
        "AbsentValue": "-9.99"
      },
      {
        "ColumnName": "GUV_EQUIV_2p2: Equivalent source derived Guv curvature gradient(Eotvos)",
        "ColumnFormat": "F6.2",
        "ColumnSize": 6,
        "ColumnStart": 330,
        "AbsentValue": "-9.99"
      },
      {
        "ColumnName": "GUV_EQUIV_2p2_120M_GG: Equivalent source derived Guv curvature gradient(Eotvos)",
        "ColumnFormat": "F20.2",
        "ColumnSize": 20,
        "ColumnStart": 336,
        "AbsentValue": "-999999999999999.99"
      },
      {
        "ColumnName": "GUV_FOURIER_0p0_1000_LWT_C120_ML: Fourier derived Guv curvature gradient(Eotvos)",
        "ColumnFormat": "F6.2",
        "ColumnSize": 6,
        "ColumnStart": 356,
        "AbsentValue": "-9.99"
      },
      {
        "ColumnName": "GUV_FOURIER_2p2_1000_LWT_C120_ML: Fourier derived Guv curvature gradient(Eotvos)",
        "ColumnFormat": "F6.2",
        "ColumnSize": 6,
        "ColumnStart": 362,
        "AbsentValue": "-9.99"
      },
      {
        "ColumnName": "LATITUDE: WGS84 Latitude",
        "ColumnFormat": "F10.6",
        "ColumnSize": 10,
        "ColumnStart": 368,
        "AbsentValue": "-9.999999"
      },
      {
        "ColumnName": "LONGITUD: WGS84 Longitude",
        "ColumnFormat": "F10.6",
        "ColumnSize": 10,
        "ColumnStart": 378,
        "AbsentValue": "-9.999999"
      },
      {
        "ColumnName": "NORTH: WGS84 SUTM55 Northing",
        "ColumnFormat": "F11.2",
        "ColumnSize": 11,
        "ColumnStart": 388,
        "AbsentValue": "-999999.99"
      },
      {
        "ColumnName": "ON_LINE: AGG on line indicator",
        "ColumnFormat": "F11.0",
        "ColumnSize": 11,
        "ColumnStart": 399,
        "AbsentValue": "-99999999."
      },
      {
        "ColumnName": "RADAR: Radar Altimeter (m)",
        "ColumnFormat": "F7.2",
        "ColumnSize": 7,
        "ColumnStart": 410,
        "AbsentValue": "-99.99"
      },
      {
        "ColumnName": "surf_grv_plus_trend: surf_grv_plus_trend",
        "ColumnFormat": "F20.2",
        "ColumnSize": 20,
        "ColumnStart": 417,
        "AbsentValue": "-999999999999999.99"
      },
      {
        "ColumnName": "T_DD: SeaLevel Terrain effect calculated for DD(assumes density corre",
        "ColumnFormat": "F5.1",
        "ColumnSize": 5,
        "ColumnStart": 437,
        "AbsentValue": "-9.9"
      },
      {
        "ColumnName": "T_NE: SeaLevel Terrain effect calculated for NE(assumes density corre",
        "ColumnFormat": "F4.1",
        "ColumnSize": 4,
        "ColumnStart": 442,
        "AbsentValue": "-.9"
      },
      {
        "ColumnName": "T_UV: SeaLevel Terrain effect calculated for UV(assumes density corre",
        "ColumnFormat": "F9.1",
        "ColumnSize": 9,
        "ColumnStart": 446,
        "AbsentValue": "-99999.9"
      },
      {
        "ColumnName": "TURBULENCE: Estimated vertical platform turbulence (mg)",
        "ColumnFormat": "F6.2",
        "ColumnSize": 6,
        "ColumnStart": 455,
        "AbsentValue": "-9.99"
      }
    ]
  }
}
```

</details>

<details>

<summary>2. File.TabularData FileSourceInfo referring to original raw file</summary>

<OsduImportJSON>[Full dataset--TabularData content record](./dataset/File.TabularData.ASEG-NT66-AGG.json#only.data.DatasetProperties.FileSourceInfo)</OsduImportJSON>

```json
{
  "data": {
    "DatasetProperties": {
      "FileSourceInfo": {
        "FileSource": "s3://default_bucket/r1/data/provided/documents/Examples/WorkedExamples/Reservoir Data/Content-ColumnBasedTable/content/NT66-AGG-Data.truncated.dat",
        "PreloadFilePath": "s3://staging-area/r7/raw-data/provided/documents/Examples/WorkedExamples/Reservoir Data/Content-ColumnBasedTable/content/NT66-AGG-Data.truncated.dat",
        "PreloadFileCreateUser": "somebody@acme.org",
        "PreloadFileCreateDate": "2024-10-01T11:46:20.163Z",
        "PreloadFileModifyUser": "somebody.else@acme.org",
        "PreloadFileModifyDate": "2024-10-01T17:20:05.356Z",
        "Name": "NT66-AGG-Data.truncated.dat",
        "FileSize": "15281",
        "EncodingFormatTypeID": "namespace:reference-data--EncodingFormatType:text%2Fplain:",
        "Checksum": "068ae640de896024a4a71027e05771c5",
        "ChecksumAlgorithm": "MD5"
      }
    }
  }
}
```

</details>

The example is using a fixed columnar format with format specifications provided by `ColumnSpecifications`. For
datasets, which use a separator, e.g., comma, tab or |, `ColumnSpecifications` can be omitted. in this case
the `ColumnSeparator` becomes mandatory.

If explicit undefined value definitions are used, they must be defined per column in `ColumnSpecifications`.

Elements in the `ColumnSpecifications` are keyed to `KeyColumns[]` and `Columns[]` arrays by `ColumnName`.

<details>

<summary>2. work-product-component--ColumnBaseTable example referring to dataset--File.TabularData above</summary>

<OsduImportJSON>[Full work-product-component--ColumnBasedTable record](./work-product-component/wpc--ColumnBasedTable-ASEG-NT66-AGG-AUSTRALIA.json#only.data.Name|Description|Datasets|MasterDataID)</OsduImportJSON>

```json
{
  "data": {
    "Name": "NT66-AGG-AUSTRALIA, content in File.TabularData, ASEG format",
    "Description": "Example of a Column Based Table using potentially very large data arrays in original ASEG fixed format.",
    "Datasets": [
      "namespace:dataset--File.TabularData:ASEG-0f40da92-921f-48af-9f39-3c045395a45b:"
    ],
    "MasterDataID": "namespace:master-data--GravityMagneticAcquisitionSurvey:Falcon-FAS1663:"
  }
}
```

</details>

---

[Back to TOC](#TOC)

## 3. Size-Unlimited, Structured Data (JSON, XML, HDF5)

### 3.1 Energistics FileCollection.EPC

![Tabular Data FileCollection.EPC](./illustrations/wpc-cbt-FileCollection.EPC.drawio.png)

A RESQML-friendly representation, which is easily consumable in the Reservoir DDMS can be persisted
as [dataset--FileCollection.EPC](../../../../E-R/dataset/FileCollection.EPC.1.0.2.md). This schema holds a reference to
the inventory, the `data.EPCFile` and the 'external' `data.EPCExternalParts[]`. The EPCFile inventory contains in our
case:

![EPC content](./illustrations/epc-file-content.png)

The HDF5 file is viewable in https://myhdf5.hdfgroup.org/.
Our [example can be found here as NT66_AGG_AUSTRALIA.h5](./content/NT66_AGG_AUSTRALIA.h5).

Example [EML 2.3 ColumnBasedTable as XML (File ColumnBasedTable_8174a3e5-4377-40c9-9e02-8196859827dd.xml in the EPC archive)](./content/ColumnBasedTable_EPC-entry.xml)

The content is referred to by the
OSDU [dataset--FileCollection.EPC](../../../../E-R/dataset/FileCollection.EPC.1.0.2.md)
type, which links to the `data.DatasetProperties.EPCFile` and — in this case one —
`data.DatasetProperties.EPCExternalParts`.

<details>

<summary>3.1 FileCollection.EPC referring to EPC and external parts</summary>

<OsduImportJSON>[Full FileCollection.EPC record](./dataset/FileCollection.EPC.NT66-AGG-3col.json#only.data.Name|Description|DatasetProperties)</OsduImportJSON>

```json
{
  "data": {
    "Name": "NT66-AGG-Data",
    "Description": "As originally delivered by GeoSiris.",
    "DatasetProperties": {
      "EPCFile": {
        "FileSource": "s3://default_bucket/r1/data/Examples/WorkedExamples/Reservoir Data/Content-ColumnBasedTable/content/NT66_AGG_AUSTRALIA.epc",
        "PreloadFilePath": "https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/WorkedExamples/Reservoir Data/Content-ColumnBasedTable/content/NT66_AGG_AUSTRALIA.epc",
        "PreloadFileCreateUser": "somebody@acme.org",
        "PreloadFileCreateDate": "2024-11-25T11:46:20.163Z",
        "PreloadFileModifyUser": "somebody.else@acme.org",
        "PreloadFileModifyDate": "2024-11-25T17:20:05.356Z",
        "Name": "NT66_AGG_AUSTRALIA.epc",
        "FileSize": "3795",
        "EncodingFormatTypeID": "namespace:reference-data--EncodingFormatType:application%2Fx-epc%2Bzip:",
        "Checksum": "d4846a3b0b4d06b72508b7a31f0aff46",
        "ChecksumAlgorithm": "MD5"
      },
      "EPCExternalParts": [
        {
          "FileSource": "s3://default_bucket/r1/data/Examples/WorkedExamples/Reservoir Data/Content-ColumnBasedTable/content/NT66_AGG_AUSTRALIA.h5",
          "PreloadFilePath": "https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/Examples/WorkedExamples/Reservoir Data/Content-ColumnBasedTable/content/NT66_AGG_AUSTRALIA.h5",
          "PreloadFileCreateUser": "somebody@acme.org",
          "PreloadFileCreateDate": "2024-11-25T11:46:20.163Z",
          "PreloadFileModifyUser": "somebody.else@acme.org",
          "PreloadFileModifyDate": "2024-11-25T17:20:05.356Z",
          "Name": "NT66_AGG_AUSTRALIA.h5",
          "FileSize": "83296",
          "EncodingFormatTypeID": "namespace:reference-data--EncodingFormatType:application%2Fx-hdf5:",
          "Checksum": "6be6d8a6f309135fd3be8747a08dee25",
          "ChecksumAlgorithm": "MD5"
        }
      ]
    }
  }
}
```

</details>

<details>

<summary>3.1 work-product-component--ColumnBasedTable referring to dataset--FileCollection.EPC</summary>

<OsduImportJSON>[Full work-product-component--ColumnBasedTable record](./work-product-component/wpc--ColumnBasedTable-EPC-NT66-AGG-AUSTRALIA.json#only.data.Name|Description|Datasets|MasterDataID)</OsduImportJSON>

```json
{
  "data": {
    "Name": "NT66-AGG-AUSTRALIA, content in FileCollection.EPC",
    "Description": "Example of a Column Based Table using potentially very large data arrays.",
    "Datasets": [
      "namespace:dataset--FileCollection.EPC:9c8a3989-9dea-490f-b05c-c3e504efeff4:"
    ],
    "MasterDataID": "namespace:master-data--GravityMagneticAcquisitionSurvey:Falcon-FAS1663:"
  }
}
```

</details>

---

[Back to TOC](#TOC)

### 3.2 OSDU File.HDF5

It is also possible to refer directly to individual HDF5 files. We are using the same h5 file example as
in [3.1 Energistics FileCollection.EPC](#31-energistics-filecollectionepc). The HDF5 file is viewable
in https://myhdf5.hdfgroup.org/.
Our [example can be found here as NT66_AGG_AUSTRALIA.h5](./content/NT66_AGG_AUSTRALIA.h5).

![HDF5 content](./illustrations/wpc-cbt-File.HDF5.drawio.png)

<details>

<summary>3.2 File.HDF5 referring to the HDF5 file</summary>

<OsduImportJSON>[Full File.HDF5 record](./dataset/File.HDF5.H5-NT66-AGG.json#only.data.Name|Description|DatasetProperties)</OsduImportJSON>

```json
{
  "data": {
    "Name": "NT66-AGG-Data",
    "Description": "As originally delivered by TerraNexus, converted by Jean Fran\u00e7ois Rainaud.",
    "DatasetProperties": {
      "FileSourceInfo": {
        "FileSource": "s3://default_bucket/r1/data/Examples/WorkedExamples/Reservoir Data/Content-ColumnBasedTable/content/NT66_AGG_AUSTRALIA.h5",
        "PreloadFilePath": "https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/Examples/WorkedExamples/Reservoir Data/Content-ColumnBasedTable/content/NT66_AGG_AUSTRALIA.h5",
        "PreloadFileCreateUser": "somebody@acme.org",
        "PreloadFileCreateDate": "2025-01-06T14:21:49+00:00",
        "PreloadFileModifyUser": "somebody.else@acme.org",
        "PreloadFileModifyDate": "2025-01-06T14:21:49+00:00",
        "Name": "NT66_AGG_AUSTRALIA.h5",
        "FileSize": "83296",
        "EncodingFormatTypeID": "namespace:reference-data--EncodingFormatType:application%2Fx-hdf5:",
        "Checksum": "6be6d8a6f309135fd3be8747a08dee25",
        "ChecksumAlgorithm": "MD5"
      }
    }
  }
}
```

</details>

<details>

<summary>3.2 work-product-component--ColumnBasedTable referring to dataset--File.HDF5</summary>

<OsduImportJSON>[Full work-product-component--ColumnBasedTable record](./work-product-component/wpc--ColumnBasedTable-HDF5-NT66-AGG-AUSTRALIA.json#only.data.Name|Description|Datasets|MasterDataID)</OsduImportJSON>

```json
{
  "data": {
    "Name": "NT66-AGG-AUSTRALIA, content in File.HDF5",
    "Description": "Example of a Column Based Table using potentially very large data arrays.",
    "Datasets": [
      "namespace:dataset--File.HDF5:content--HDF5-acfff0bf-ffd1-4d9f-a11e-c16d1b53095c:"
    ],
    "MasterDataID": "namespace:master-data--GravityMagneticAcquisitionSurvey:Falcon-FAS1663:"
  }
}
```

</details>

**_Note:_** This example **_does not_** follow the
[master-data--ColumnBasedTableTemplate:ASEG-GDF2-NT66-AGD](./master-data/master-data--ColumnBasedTableTemplate-ASEG-GDF2-NT66-AGD.json)
because the ColumnName values and the order are not aligned. If an arbitrary column definition in an HDF5 file needs to
be associated with a ColumnBasedTableTemplate, then the usage of the FileCollection.EPC is indicated. In this case the
EPC file's `PathInExternalFile` maps the ColumnBasedTableTemplate columns and ColumnNames to the structured content.

---

[Back to TOC](#TOC)

### 3.3 OSDU File.TabularData, JSON Content

![Tabular Data](./illustrations/wpc-cbt-File.TabularData-JSON.drawio.png)

#### content--ColumnBasedTable JSON

This content schema, [content--ColumnBasedTable](../../../../E-R/work-product-component/ColumnBasedTable.1.4.0.md), reuses
the [column metadata](../../../../E-R/abstract/AbstractReferencePropertyType.1.2.0.md) from
the [work-product-component--ColumnBasedTable](../../../../E-R/work-product-component/ColumnBasedTable.1.4.0.md) but
simplifies the `ColumnValues[]` to allow embedded absent array values (`null`) and IEEE floating point numbers
including `NaN`, `+Infinity`, `-Infinity`. The arrays are defined via

1. [AbstractBooleanArray:1.0.0](../../../../E-R/abstract/AbstractBooleanArray.1.0.0.md)
2. [AbstractIntegerArray:1.0.0](../../../../E-R/abstract/AbstractIntegerArray.1.0.0.md)
3. [AbstractNumberArray:1.0.0](../../../../E-R/abstract/AbstractNumberArray.1.0.0.md)
4. [AbstractStringArray:1.0.0](../../../../E-R/abstract/AbstractStringArray.1.0.0.md)
5. and all array definitions
   combined [AbstractColumnValues:1.0.0](../../../../E-R/abstract/AbstractColumnValues.1.0.0.md)

This simplification avoids the use of the separate `UndefinedValueRows[]` as in
work-product-component--ColumnBasedTable.

#### content--ColumnBasedTable Usage

Similar to [2. Size-Unlimited, Structured Raw Data](#2-size-unlimited-structured-raw-data) above, platform generated
content can also be persisted in JSON datasets following OSDU schemas, in this
case [content--ColumnBasedTable](../../../../E-R/work-product-component/ColumnBasedTable.1.4.0.md).

<details>

<summary>3.3 content--ColumnBasedTable Column Metadata, 37 Columns </summary>

<OsduImportJSON>[Full ColumnBasedTable content record](./content/content--ColumnBasedTable.json#only.SchemaKind|ColumnBasedTableType|Columns)</OsduImportJSON>

```json
{
  "SchemaKind": "osdu:wks:work-product-component--ColumnBasedTable:1.4.0",
  "ColumnBasedTableType": "namespace:reference-data--ColumnBasedTableType:ColumnBasedTableTemplate:",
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

<summary>3.3 content--ColumnBasedTable ColumnValues,<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;showing only array column index 10 with 5 absent numbers</summary>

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

<details>

<summary>3.3 File.TabularData referring to JSON dataset</summary>

<OsduImportJSON>[Full File.TabularData record](./dataset/File.TabularData.JSON-NT66-AGG.json#only.data.Name|Description|DatasetProperties)</OsduImportJSON>

```json
{
  "data": {
    "Name": "NT66-AGG-Data",
    "Description": "As originally delivered by TerraNexus.",
    "DatasetProperties": {
      "FileSourceInfo": {
        "FileSource": "s3://default_bucket/r1/data/provided/documents/Examples/WorkedExamples/Reservoir Data/Content-ColumnBasedTable/content/content--ColumnBasedTable.json",
        "PreloadFilePath": "s3://staging-area/r7/raw-data/provided/documents/Examples/WorkedExamples/Reservoir Data/Content-ColumnBasedTable/content/content--ColumnBasedTable.json",
        "PreloadFileCreateUser": "somebody@acme.org",
        "PreloadFileCreateDate": "2024-10-01T11:46:20.163Z",
        "PreloadFileModifyUser": "somebody.else@acme.org",
        "PreloadFileModifyDate": "2024-10-01T17:20:05.356Z",
        "Name": "content--ColumnBasedTable.json",
        "FileSize": "32684",
        "EncodingFormatTypeID": "namespace:reference-data--EncodingFormatType:application%2Fjson:",
        "Checksum": "6b8103a251a583e1e703b967615f85df",
        "ChecksumAlgorithm": "MD5"
      }
    }
  }
}
```

</details>

<details>

<summary>3.3 work-product-component--ColumnBasedTable referring to dataset--File.TabularData above</summary>

<OsduImportJSON>[Full work-product-component--ColumnBasedTable record](./work-product-component/wpc--ColumnBasedTable-JSON-NT66-AGG-AUSTRALIA.json#only.data.Name|Description|Datasets|MasterDataID)</OsduImportJSON>

```json
{
  "data": {
    "Name": "NT66-AGG-AUSTRALIA, content in File.TabularData, OSDU content--ColumnBasedTable",
    "Description": "Example of a Column Based Table using potentially very large data arrays in OSDU JSON content--ColumnBasedTable schema.",
    "Datasets": [
      "namespace:dataset--File.TabularData:content--ColumnBasedTable-bca78a84-200b-49fc-b5ec-f9a8ce7f1514:"
    ],
    "MasterDataID": "namespace:master-data--GravityMagneticAcquisitionSurvey:Falcon-FAS1663:"
  }
}
```

</details>

---

[Back to TOC](#TOC)

#### Characteristics of the Content Schema

The content variant of the
[work-product-component--ColumnBasedTable](../../../../E-R/work-product-component/ColumnBasedTable.1.4.0.md)
tries to resolve a few problems with the 'catalog schema version':

##### 1. Simplify Absent Values

The [ColumnsValues](../../../../Authoring/work-product-component/ColumnBasedTable.1.3.0.json#L61)
are defined as arrays of simple types, not permitting `null`.

JSON parsers are generally handling the null and modern languages support nullable types.

For the content schema, schema fragments are created, which use the `anyOf` keyword, e.g. for Strings:

```json
{
  "Strings": {
    "type": "array",
    "title": "Nullable Strings",
    "description": "An array of strings, supporting also absent values as null (nullable strings).",
    "items": {
      "anyOf": [
        {
          "type": "string",
          "title": "String Value",
          "description": "A valid string value."
        },
        {
          "type": "null",
          "title": "Absent String Value",
          "description": "The value null represents an absent value in the Strings array."
        }
      ]
    }
  }
}
```

In the existing schema definitions, the array is simply:

```json
{
  "StringColumn": {
    "type": "array",
    "title": "String Column",
    "description": "A column of only string values",
    "items": {
      "type": "string"
    }
  }
}
```

This does not permit `null` values.

In the catalog schema absent values are defined via indices in a parallel array, see
[schema for work-product-component--ColumnBasedTable](../../../../Authoring/work-product-component/ColumnBasedTable.1.3.0.json#L133-147).
This is complicated to create and consume correctly.

---

[Back to TOC](#TOC)

##### 2. Support IEEE NaN and +Infinity/-Infinity

JSON doesn't support IEEE 754 compatible number representation. JSON does however support a mix of types in arrays. This
is already exploited in [1. Simplify Absent Values above](#1-simplify-absent-values).

Som JSON parsers already support the use of strings for NaN, +Infinity and -Infinity.

```json
{
  "Floats": {
    "type": "array",
    "title": "Floating Point Numbers",
    "description": "An array of IEEE 754 floating point numbers, supporting also absent (nullable floating point numbers).",
    "items": {
      "anyOf": [
        {
          "type": "number",
          "title": "Float Value",
          "description": "A valid JSON floating point number."
        },
        {
          "type": "string",
          "enum": [
            "NaN",
            "+Infinity",
            "-Infinity"
          ],
          "title": "IEEE 754 Exceptions",
          "description": "The placeholders for NaN, +Infinity and -Infinity since JSON does not support specific symbols for those."
        },
        {
          "type": "null",
          "title": "Absent Float Value",
          "description": "The value null represents an absent value in the Floats array."
        }
      ]
    }
  }
}
```

---

[Back to TOC](#TOC)

##### 3. Solid Value Type to Column Binding

This is achieved with a `ValueType` enumeration, which is a required property and contains ony a single `enum` value.
This tag can be used to validate the array content against the specific type. Here the example for the number array.

```json
{
  "ValueType": {
    "type": "string",
    "enum": [
      "NullableFloatArray"
    ],
    "description": "The type discriminator in the AbstractColumnValues structure.",
    "default": "NullableFloatArray"
  }
}
```

---

[Back to TOC](#TOC)

##### 4. Typed arrays in ColumnValues

We get away with only four types of columnar arrays (instead of 5 before, one being the UndefinedValues):

```json
{
  "oneOf": [
    {
      "$ref": "AbstractNumberArray.1.0.0.json"
    },
    {
      "$ref": "AbstractStringArray.1.0.0.json"
    },
    {
      "$ref": "AbstractBooleanArray.1.0.0.json"
    },
    {
      "$ref": "AbstractIntegerArray.1.0.0.json"
    }
  ]
}
```

These arrays are finally combined into the well-known ColumnValues array:

##### 5. ColumnValues Array

```json
{
  "ColumnsOfValues": {
    "type": "array",
    "title": "Columns of Values",
    "description": "An array of columns with homogeneous, nullable value types.",
    "items": {
      "$ref": "../abstract/AbstractColumnValues.1.0.0.json"
    }
  }
}
```

---

[Back to TOC](#TOC)

##### content--ColumnBasedTable Schemas

###### 1. Array Types

1. [AbstractBooleanArray](../../../../E-R/abstract/AbstractBooleanArray.1.0.0.md)
2. [AbstractIntegerArray](../../../../E-R/abstract/AbstractIntegerArray.1.0.0.md)
3. [AbstractNumberArray](../../../../E-R/abstract/AbstractNumberArray.1.0.0.md)
4. [AbstractStringArray](../../../../E-R/abstract/AbstractStringArray.1.0.0.md)

###### 2. Arrays combined

1. [AbstractColumnValues](../../../../E-R/abstract/AbstractColumnValues.1.0.0.md)

###### 3. Final content schema

1. [content--ColumnBasedTable](../../../../E-R/work-product-component/ColumnBasedTable.1.4.0.md)
2. [content--ColumnBasedTable Proposal](../../../../Proposals/content/ColumnBasedTable.1.0.0.xlsx)

###### 4. Existing, used OSDU schema fragments

1. [AbstractContent](../../../../E-R/abstract/AbstractContent.1.0.0.md)
2. [AbstractFacet](../../../../E-R/abstract/AbstractFacet.1.0.0.md)
3. [AbstractPropertyType](../../../../E-R/abstract/AbstractPropertyType.1.0.0.md)
4. [AbstractReferencePropertyType](../../../../E-R/abstract/AbstractReferencePropertyType.1.2.0.md)

---

[Back to TOC](#TOC)