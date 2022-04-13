# Milestone 12 Migration

## AbstractAnyCrsFeatureCollection

The `AbstractAnyCrsFeatureCollection:1.0.0` lacked a reference value relationship to UnitOfMeasure in case the
GeoJSON-like data structure contained a third coordinate and no VerticalCoordinateReferenceSystemID was providing this
information. Following the semantic versioning rules, a new property requires an incremented minor version number, i.e.,
`AbstractAnyCrsFeatureCollection:1.1.0`.

More details in 

## CoordinateReferenceSystem

1. `CoordinateReferenceSystems:1.0.0` lacks `Extent.Description`, which holds usually the list of countries and areas,
   in which the CRS is applicable. The property is present in `CoordinateTransformation:1.0.0` but was forgotten for CRS
   by mistake. [details here](CoordinateReferenceSystem.1.0.0.md).
2. Since `CoordinateReferenceSystem:1.1.0` is created, the entity can also be enabled for spatial discovery by adding a
   Wgs84Coordinates including the
   GeoJSON [AbstractFeatureCollection](../../../E-R/abstract/AbstractFeatureCollection.1.0.0.md).
   More [details here](CoordinateReferenceSystem.1.0.0.md).

## CoordinateTransformation

[CoordinateTransformation:1.1.0](../../../E-R/reference-data/CoordinateTransformation.1.1.0.md) is created to support
spatial discovery of transformations. More [details here](CoordinateTransformation.1.0.0.md).

## MaterialType Deprecation

MaterialType has been used for different purposes leaving us with a mixture of well product types and tubular materials.
This is cleaned up by adding a new version for `work-product-component--TubularComponent:1.1.0`,
[details here](TubularComponent.1.0.0.md).

## DataQuality schema changes

The previously defined Data Quality related schemas in OSDU have been updated to include certain additional attributes
to make the Business rule creation, execution, and score generation workflows suitable for broader use cases.

1. Migration of [AbstractQualityMetric.1.0.0 to AbstractQualityMetric.1.1.0](AbstractQualityMetric.1.0.0.md)
2. Migration of [QualityDataRule.1.0.0 to QualityDataRule.1.1.0](QualityDataRule.1.0.0.md) with inclusion of NEW reference-data type [DataRuleDimensionType.1.0.0](../../../E-R/reference-data/DataRuleDimensionType.1.0.0.md)
4. Migration of [QualityDataRuleSet.1.0.0 to QualityDataRuleSet.2.0.0](QualityDataRuleSet.1.0.0.md)
5. Migration of [DataQuality.1.0.0 to DataQuality.1.1.0](DataQuality.1.0.0.md)

Details of the overall usage of different Data Quality schemas are available in [WorkedExamples](../../../Examples/WorkedExamples/DataQuality/README.md).

# Links

* [Back to Migration Guides](../README.md)
* [Back to Guides](../../README.md)