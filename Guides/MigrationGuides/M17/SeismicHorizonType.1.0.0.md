<a name="TOC"></a>

[[_TOC_]]

# Migration to `osdu:wks:reference-data--SeismicHorizonType:1.0.1`

**_No schema change_**

The content of this reference list 
[`osdu:wks:reference-data--SeismicHorizonType:1.0.1`](../../../E-R/reference-data/SeismicHorizonType.1.0.1.md)
is now governed by PPDM. The description has been changed to _The position on a seismic waveform where a reflection horizon is picked._ One value was deprecated and superseded.

| `id` | Name | Description | Deprecated? |
|---|---|---|---|
|partition-id:reference-data--SeismicHorizonType:Envelope|Envelope|Picked on peak of energy envelope.|-|
|partition-id:reference-data--SeismicHorizonType:Env|Envelope|DEPRECATED: Please use Code="Envelope" with Name="Envelope" instead. Picked on peak of energy envelope.|DEPRECATED|
|partition-id:reference-data--SeismicHorizonType:Peak|Peak|Picked on local maximum.|-|
|partition-id:reference-data--SeismicHorizonType:Trough|Trough|Picked on local minimum.|-|
|partition-id:reference-data--SeismicHorizonType:ZeroDown|Minus to Plus Zero Crossing|Picked on zero crossing, low to high.|-|
|partition-id:reference-data--SeismicHorizonType:ZeroUp|Plus to Minus Zero Crossing|Picked on zero crossing, high to low.|-|

# References

* [Manifest](../../../ReferenceValues/Manifests/reference-data/OPEN/SeismicHorizonType.1.0.1.json)
* [PPDM Value List](../../../ReferenceValues/Published/SeismicHorizonType.1.0.1.xlsx)


[Back to TOC](#TOC)

---

# Links

* [Back to Milestone](README.md)
* [Back to Migration Guides](../README.md)
* [Back to Guides](../../README.md)
