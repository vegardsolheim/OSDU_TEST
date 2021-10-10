<a name="TOC"></a>

[[_TOC_]]

# UnitOfMeasure Look-Up/Association

Typical ingestion use cases are challenged by receiving unit symbols, which have to be translated into platform standard
`UnitOfMeasure` references. The well-known OSDU schemas demand relationships to the platform standard
type [`osdu:wks:reference-data--UnitOfMeasure:1.0.0`](../../../E-R/reference-data/UnitOfMeasure.1.0.0.md) kind. The
incoming data may contain only a symbolic reference string, which must be translated.

This guide provides guidance to this user story.

## Select Context

The incoming unit symbols can be ambiguous. Without context the wrong unit relationship may be selected causing data
corruption; in the best case no matching standard unit is found.

In the selected context the unit symbols and unit quantity names are unique keys to a full description, which is
mappable to the standard unit or unit quantity.

![Overview-E-R.png](Illustrations/Overview-E-R.png)

[Back to TOC](#TOC)

## Use Cases

### LAS File with Legacy Unit Symbols

A [LAS 1.2 formatted file](https://www.cwls.org/wp-content/uploads/2014/09/LAS12_Standards.txt) containing well logs is
to be ingested. The unit information for the vertical sampling is contained in the following block:

```
~WELL INFORMATION BLOCK
#MNEM.UNIT       DATA TYPE    INFORMATION
#---------    -------------   ------------------------------
 STRT.F        5479.000000:
 STOP.F        7446.000000:
 STEP.F            -0.5000:
 NULL.           -999.2500:
```

The extracted unit symbol is a capital `F`. A direct look-up in the platform UnitOfMeasure catalog would succeed,
however, associating the SI unit `F` farad for capacitance, which would be wrong.

Instead, the contextual knowledge is exploited: The appropriate namespace for this would be
the [LIS-LAS Catalog namespace](./records/LOCAL/LIS-LAS-namespace.json). Searching through
the [`osdu:wks:reference-data--ExternalUnitOfMeasure:*`](../../../E-R/reference-data/ExternalUnitOfMeasure.1.0.0.md)
records with the following query

```json
{
  "kind": "osdu:wks:reference-data--ExternalUnitOfMeasure:*.*.*",
  "query": "data.NamespaceID:\"partition-id:reference-data--ExternalCatalogNamespace:LIS-LAS:\" AND data.ID:\"LIS-LAS::F\""
}
```

The unique response contains this record describing
the [`partition-id:reference-data--ExternalUnitOfMeasure:LIS-LAS::F`](./records/LOCAL/LIS-LAS--F.json). This record
associates the  [platform standard UnitOfMeasure ft](./records/OPEN/PlatformStandardUoM-ft.json)
with [MapStateID identical](./records/FIXED/MapState-identical.json):

```json
{
  "MapStateID": "partition-id:reference-data--CatalogMapStateType:identical:",
  "UnitOfMeasureID": "partition-id:reference-data--UnitOfMeasure:ft:"
}
```

In other words, the symbol `F` matches exactly the UnitOfMeasure record
with `"id": "partition-id:reference-data--UnitOfMeasure:ft"`; the Energistics platform standard unit can be assigned
without any further effort. The diagram below shows the instance diagram with the codes:
![InstanceDiagram-LIS-LAS--F.png](Illustrations/InstanceDiagram-LIS-LAS--F.png)

[Back to TOC](#TOC)

### Legacy or non-standard Units with corrections/conversions

[Back to TOC](#TOC)

### Unsupported Legacy or non-standard Units

[Back to TOC](#TOC)