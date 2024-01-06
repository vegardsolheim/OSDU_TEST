<a name="TOC"></a> Previous Chapter: [Appendix D OSDU Schemas](93-OSDU-Schemas.md)

[[_TOC_]]

# Appendix E Known Issues

## Appendix E.1 Schema Issues

### Appendix E.1.1 Absent Values, `null`

In JSON records single absent values can be represented as `null` or by omitting the name-value pair, if the property is
declared as optional (OSDU default).

> * **_Issue_**: The schema must permit the `null` explicitly. Generally OSDU does not permit `null` as value.
    Records with null values will fail schema validation.<br>
> * **_Pitfall/Potential Confusion_**: Search results never conform to OSDU Storage record schemas: absent values come
    as `null` value. Property names are typically concatenated with `.` as separator like `RootName.NestedName`.

> * **_Recommendation_**: Omit single properties in the record.

### Appendix E.1.2 `date-time` Validation

OSDU tags properties representing date and/or date time with the following metadata:

```json
{
  "format": "date-time",
  "x-osdu-frame-of-reference": "DateTime"
}
```

> * **_Issue_**:
    The [JSON schema documentation](https://json-schema.org/understanding-json-schema/reference/string#dates-and-times)
    implies [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) - but in the OSDU context, it only means that the
    normalised form is expected to be ISO 8601.

* The OSDU principle to keep data in their original state, as described
  in [4.2 Challenge](04-FrameOfReference.md#42-challenge), breaks with the assumed ISO 8601 standard.
* The additional, OSDU-specific `"x-osdu-frame-of-reference": "DateTime"` tag/value pair indicates that the `meta[]`
  block is expected to provide the exact format definition if the value is not ISO 8601. For details, please refer to
  [4.3.2.3 DateTime as meta Element](04-FrameOfReference.md#4323-datetime-as-meta-element).

> * **_Recommendation for Developers_** Try to avoid running the schema validation in 'strict' mode, as some validators
    permit. See also the Attention in section [4 Frame of Reference](04-FrameOfReference.md#4-frame-of-reference)
> * **_Recommendation for Data Loaders/Data Creators/Application Developers_**: Make sure, the `meta[]` block contains
    an element of `"kind": "DateTime"` with the correct format definition and a reference to the property name
    in `"propertyNames": []` as described
    in [4.3.2.3 DateTime as meta Element](04-FrameOfReference.md#4323-datetime-as-meta-element)

### Appendix E.1.3 GeoContexts

[AbstractMaster](../../E-R/abstract/AbstractMaster.1.2.0.md)
and [AbstractWorkProductComponent](../../E-R/abstract/AbstractWorkProductComponent.1.1.0.md) both include an array
of [AbstractGeoContext](../../E-R/abstract/AbstractGeoContext.1.0.0.md). This standardised structure captures the
'geographical' context of the master-data or work-product-component records and allows to relate to master-data of type
GeoPoliticalEntity, Basin, Field, Play or Prospect.

> * **_Issue_**: Schema validation is easy to fail is the elements are sparsely populated, which is permitted
    (properties of the `oneOf` schema fragment members are all optional and the fragments themselves are by default
    extensible).

The schema fragments
*  [AbstractGeoPoliticalContext](../../E-R/abstract/AbstractGeoPoliticalContext.1.0.0.md)
*  [AbstractGeoBasinContext](../../E-R/abstract/AbstractGeoBasinContext.1.0.0.md)
*  [AbstractGeoFieldContext](../../E-R/abstract/AbstractGeoFieldContext.1.0.0.md)
*  [AbstractGeoPlayContext](../../E-R/abstract/AbstractGeoPlayContext.1.0.0.md)
*  [AbstractGeoProspectContext](../../E-R/abstract/AbstractGeoProspectContext.1.0.0.md)

_**should**_ all have the two defined properties declared as required.

> * **_Recommendation_**: Treat the schema fragment properties as if they were defined as **_required_**.<br>
    In particular, do not omit the constant string value `"GeoTypeID": "Field"` in AbstractGeoFieldContext, even if
    the value is seemingly redundant due to the `master-data--Field` string fragment in the related `FieldID` value.

If the two declared properties are not populated schema validators will report that the incomplete fragment is valid for
more than one of the fragments allowed in the `oneOf`
in [AbstractGeoContext](../../E-R/abstract/AbstractGeoContext.1.0.0.md).

`GeoContexts[]` is supposed to support geographical search use cases, for which searches by `GeoTypeID` and/or the
specific relationship to e.g. a country are desired. For successful searches it is therefore a **_good idea_** to
treat `GeoTypeID` and the master-data relationships to either `GeoPoliticalEntityID`, `BasinID`, `FieldID`, `PlayID`
or `ProspectID`.


---

## Links

1. Return to the [Beginning of the Chapter](#TOC)
2. [Schema Usage Guide Table of Contents](../README.md)
3. Browse to the [Schema Usage Guide Table of Contents](../README.md)