# Frame of Reference in OpenDES

Data records in OpenDES Storage may contain data values with a 
* spatial context
* unit of measure or measurement context
* date or date-time context
* azimuth reference (not yet in use; no schema for persistable
  reference)

In the following section the current way of defining a Frame of
Reference is described. Multiple values may share the same context such
that the reference can be defined in a single `metaItem`. A `metaItem`
contains:

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
`kind`|string|Reference Kind|The kind of reference, unit, measurement, CRS or azimuth reference.|Yes|Enumeration: CRS; Unit; Measurement; AzimuthReference; DateTime|-|-
`name`|string|Name or Symbol|The name of the CRS or the symbol/name of the unit|No|NAD27 * OGP-Usa Conus / North Dakota South [32021,15851]; ft|-|-
`persistableReference`|string|Persistable Reference|The persistable reference string uniquely identifying the CRS or Unit|Yes|{"scaleOffset":{"scale":0.304800609601292, "offset":0.0},"symbol":"ftUS", "baseMeasurement":{ "ancestry":"Length", "type":" UM"}, "type":"USO"}|-|-
`propertyNames`|array of string|Attribute Names|The list of property names, to which this meta data item provides Unit/CRS context to. Data structures, which come in a single frame of reference, can register the property name, others require a full path like "data.structureA.propertyB" to define a unique context.|No|"elevationFromMsl"; "totalDepthMdDriller"; "wellHeadProjected"|-|-
`propertyValues`|array of string|Attribute Names|The list of property values, to which this meta data item provides Unit/CRS context to. Typically a unit symbol is a value to a data structure; this symbol is then registered in this propertyValues array and the persistableReference provides the absolute reference.|No|"F"; "ftUS"; "deg"|-|-

The `meta[]` array contains a list of such `metaItems`.

The most important part of a `metaItem` is the self-contained reference
value. This is a stringified JSON structure. The schema is given in the
[JSON schema persistableReference](./PersistableReference.json), or in
this [documentation](./PersistableReference.md).

Examples for such items and references can be found in the example
records:
*   `seismic3d`
    [example record](../geophysics/json_data/slb_wke_seismic3d.data.json)
*   `seismic2d`
    [example record](../geophysics/json_data/slb_wke_seismic2d.data.json)
*   `binGrid` [example record](../json_data/slb_wke_binGrid.data.json)
*   `lineNavigation`
    [example record](../geophysics/json_data/slb_wke_lineNavigation.data.json)

PersistableReferences do not **depend** on a catalog or reference table,
which may have limited access. Such catalogs or reference tables still
exist but are under governance of the data partition owner. Should the
data be shared with other consumers, potentially across data partitions,
the self contained persistableReference can still provide the full and
exact original context. It is also easy to construct new, custom
definitions using the [JSON schema](./PersistableReference.json) and
serialize it into a string.