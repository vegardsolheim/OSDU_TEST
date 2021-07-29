[[_TOC_]]

# Usage of `work-product-component--WellboreMarkerSet:1.1.0`

## Overview, simplified Model

![WellboreMarkerSetER.png](illustrations/WellboreMarkerSetER.png)

The starting point is a CSV file, which was used during the OSDU CSV template standardization:
[OSDU_WellboreMarkerSet_CSV_template_2021-Feb-19.xlsx](https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/-/wikis/uploads/1562efed22aa56faa743238faceb073f/OSDU_WellboreMarkerSet_CSV_template_2021-Feb-19.xlsx)
. The example sheet has been turned into a

* [CSV file](./dataset_and_wpc/MarkerSet-b8fd398a-5d74-45fa-8ecb-03b1ad927026.csv)

Assuming this CSV file is represented by a `dataset--File.Generic-CSV`. The schema does not exist, but it would look
very much like [`osdu:wks:dataset--File.Generic:1.0.0`](../../../E-R/dataset/File.Generic.1.0.0.md). The example record
referring to the file would look like

* `dataset--File.Generic.CSV` [MarkerSet](dataset_and_wpc/File.Generic.CSV.MarkerSet.raw.json)

To make this dataset discoverable, it needs to be referred to by a

* `work-product-component--WellboreMarkerSet` [record](dataset_and_wpc/MarkerSet-d5303b79-7904-5bfe-9c44-9a3ff41b6d6c.json)
  . This record follows the new
  schema [`osdu:wks:work-product-component--WellboreMarkerSet:1.1.0`](../../../E-R/work-product-component/WellboreMarkerSet.1.1.0.md)

## Wellbore Context
Due to the laziness of the author the `master-data--Wellbore` record is omitted, however, for completeness the record is
assumed to have the following id and data properties
(all others are omitted):

```json
{
  "id": "partition_id:master-data--Wellbore:300251234500",
  "data": {
    "VerticalMeasurements": [
      {
        "VerticalMeasurementID": "KB Feb 2020 New Drill",
        "VerticalMeasurement": 200.0,
        "VerticalMeasurementTypeID": "partition_id:reference-data--VerticalMeasurementType:KB:",
        "VerticalMeasurementPathID": "partition_id:reference-data--VerticalMeasurementPath:ELEV:",
        "VerticalMeasurementUnitOfMeasureID": "partition_id:reference-data--UnitOfMeasure:ft%5BUS%5D:",
        "VerticalCRSID": "partition_id:reference-data--CoordinateReferenceSystem:VerticalCRS::EPSG::5714:"
      }
    ]
  }
}
```

## Vertical References

The CSV column referenced by `"MarkerPropertyTypeID": "partition-id:reference-data--MarkerPropertyType:WellboreVerticalMeasurementID:"` 
identifies the ID of the parent Wellbore's vertical measurement. In the example, this is the 
record with `"VerticalMeasurementID": "KB Feb 2020 New Drill"`.
This one determines the zero point for the MD and TVD measurements in the CSV file. 

For convenience, it is replicated in the `WellboreMarkerSet` record.

The CSV has also projected coordinates. In this example MultiPoint geometry is 
created under `data.SpatialPoint`, both in AsIngestedCoordinates and in normalized Wgs84Coordinates.
The [convertGeoJson request](./geomatics/convert_multi_point_request.json) and 
[response](./geomatics/convert_multi_point_response.json) are added as examples on
how to produce the required structures. The map location appears to be here:

![NewMexicoLocation.png](illustrations/NewMexicoLocation.png)