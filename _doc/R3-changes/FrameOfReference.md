[[_TOC_]]

# Frame Of Reference

## Principles
### Preserve Original Frame of Reference
Any conversion can compromise the precision of the data. The OSDU ecosystem 
shall preserve data in their native context
* Unit of Measure
* Coordinate Reference System
* Date or Date Time and time zone
* Azimuth Reference

It is the data loader's responsibility to populate data records with this context. 
If this is not possible the data become unavailable to general workflows.

### Enable Cross-computation, Comparability
The first principle is an obstacle to consumers. It is error prone to expect that
consumers remember to convert data before using them. Instead, the ecosystem must
offer a service, which provides a normalized view.
* Unit of Measure &rarr; base unit, usually the SI base unit {scale=1.0, offset=0.0} 
  or {A=0, B=1, C=1, D=0}
* Coordinate Reference System  &rarr; EPSG 4326 (2D) or EPSG 4326 + EPSG 5714 (3D) 
* Date or Date Time and time zone  &rarr; UTC
* Azimuth Reference  &rarr; True North

Indexing and Analytics __must__ consume normalized data.

It is the __Normalizer__'s responsibility to perform this activity. On error, 
consumers, e.g. indexer and analytics, must be protected from consuming 
non-normalized data.

### Low Demand on Ingestion
It shall be possible to load data with incomplete or entirely absent Frame of 
Reference information. The ecosystem must be robust enough to protect consumers 
from incompletely referenced data. Numbers, coordinates, times,... must be 
reliable.

This includes non-OSDU endorsed schemas, which describe source schemas incompatible
with the OSDU governed entity schemas. Enrichment processes must ensure that the 
frame of reference context is carried forward.

## Consequences
1. It must be possible to find the Frame of Reference for a data record's 
   properties unambiguously. Required by __Normalizer__ and consumers operating 
   in non-normalized frame of references. 
1. The __Normalizer__ must know, which record properties are subject to 
   normalization. Required by the __Normalizer__ when the record's 
   frame of reference is incomplete: fail the normalization
   
# Implementation [Proposal]
## Overview
![Sketch](FrameOfReference.png)
1. Schemas contain tags, which identity properties, which are subject to frame of 
   reference conversion. The __Normalizer__ consumes the tags to ensure completeness.
1. The record contains a `FrameOfReference` block outside the Data block, which aggregates 
   the Frame of reference definitions. The definitions 
   ([AbstractMetaItem](../../E-R/abstract/AbstractMetaItem.1.0.0.md)) link to the record
   property names and provide the self-contained `PersistableReference` string.
1. Comparison with the schema's property tags, it is possible to report missing
   items in the `FrameOfReference`.

### Property Tagging
Properties, which are subject to frame of reference conversions are marked.
* Unit of Measure
  * The property is tagged by<br>`"x-osdu-frame-of-reference": "volume per volume"`
  * The value provides the [UnitQuantity](../../E-R/reference-data/UnitQuantity.1.0.0.md) 
    constraint.
  * Unconstrained properties are tagged with<br>
    `"x-osdu-frame-of-reference": "ANY_UNIT_QUANTITY"`
* Coordinate Reference System
  * The property is tagged by<br>
    `"x-osdu-frame-of-reference": "CRS"` for structured spatial structures.
  * Not relevant to OSDU schemas: native schemas may carry coordinates as individual
    properties. In this case the tagging identifies the axis:
    * `"x-osdu-frame-of-reference": "CRS-X"` for first coordinate, e.g.. X, East, Longitude.
    * `"x-osdu-frame-of-reference": "CRS-Y"` for second coordinate, e.g. Y, North, Latitude.
    * `"x-osdu-frame-of-reference": "CRS-Z-Elevation"` for third coordinate, elevation 
      (upwards positive).
    * `"x-osdu-frame-of-reference": "CRS-Z-Depth"` for third coordinate, depth 
      (downwards positive).
* Date or Date Time and time zone
  * The property is tagged by<br>
    `"x-osdu-frame-of-reference": "DateTime"`.
* Azimuth Reference
  * The property is tagged by<br>
    `"x-osdu-frame-of-reference": "AzimuthReference"`.<br>
    This tag implies the unit quantity `plane angle`.
 
 #### Examples
 ```json
{
  "properties": {
    "Porosity": {
      "description": "The porosity estimated at the location.",
      "type": "number",
      "x-osdu-frame-of-reference": "volume per volume"
    },
    "MeasurementTime": {
      "description": "The date and time of the measurement.",
      "type": "string",
      "x-osdu-frame-of-reference": "DateTime"
    },
    "Dip": {
      "description": "The dip of the horizon intersection.",
      "type": "number",
      "x-osdu-frame-of-reference": "plane angle"
    },
    "Azimuth": {
      "description": "The azimuth of the horizon intersection.",
      "type": "number",
      "x-osdu-frame-of-reference": "AzimuthReference"
    },
    "X": {
      "description": "x is Easting or Longitude.",
      "type": "number",
      "x-osdu-frame-of-reference": "CRS-X"
    },
    "Y": {
      "description": "y is Northing or Latitude.",
      "type": "number",
      "x-osdu-frame-of-reference": "CRS-Y"
    },
    "Z": {
      "description": "y is Northing or Latitude.",
      "type": "number",
      "x-osdu-frame-of-reference": "CRS-Z-Elevation"
    },
    "Iterations": {
      "description": "Number of iterations required.",
      "type": "number"
    }
  }
}
```
With this schema the record value example 
```json
{
  "Porosity": 12.3,
  "MeasurementTime": "2019-04-02  17:25",
  "Dip": 5,
  "Azimuth": 225,
  "X": 640738.0298781245,
  "Y": 6542631.853116875,
  "Z": 15,
  "Iterations": 11.5
}
```

enables the __Normalizer__ find the relevant Frame of Reference information in the 
_and_ validate that enough context is provided.

### `FrameOfReference` Block
