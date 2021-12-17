# Usage of `work-product-component--StratigraphicColumn:1.0.0`

A Stratigraphic Column is a collection of stratigraphic column ranks.

# Stratigraphic column with 2 ranks
			
![Stratigraphic Column](./Illustrations/StratigraphicColumn.png)

## Stratigraphic Column

```json
  {
    "id": "namespace:work-product-component--StratigraphicColumn:ee7a04b4-e34c-4fd0-9a26-36bde2ce9fdb",
    ...
    "Name": "Gundrun",
    ...
    "StratigraphicColumnRankInterpretationSet": [
      "namespace:work-product-component---StratigraphicColumnRankInterpretation:2923a0f7-af4d-4f61-b767-b0eb1c3dec66",
      "namespace:work-product-component--StratigraphicColumnRankInterpretation:2ff55c33-6ede-421e-a8c1-7987a09f8111",
    ],
    "ValidationDate": "2011-03-01T11:46:20.163Z",
    "ValueChainStatusType": "namespace:reference-data--ValueChainStatusType:Production:",
    "StratigraphicColumnValidityAreaType": "namespace:reference-data--StratigraphicColumnValidityAreaType:field:",
    ...
  }
```

## Stratigraphic Column Ranks

```json
  {
    "id": "namespace:work-product-component--StratigraphicColumnRankInterpretation:2923a0f7-af4d-4f61-b767-b0eb1c3dec66",
    ...
    "Name": "Rank 1",
    ...
    "StratigraphicRoleType": "namespace:reference-data--StratigraphicRoleType:Lithostratigraphic:",
    "StratigraphicColumnRankUnitType": "namespace:reference-data--StratigraphicColumnRankUnitType:Lithostratigraphic.Group:",
    "StratigraphicUnitInterpretationSet": [
      "namespace:work-product-component--StratigraphicUnitInterpretation:StratigraphicUnitInterpretation-uuid:",
      "namespace:work-product-component--StratigraphicUnitInterpretation:StratigraphicUnitInterpretation-uuid:",
      "namespace:work-product-component--StratigraphicUnitInterpretation:StratigraphicUnitInterpretation-uuid:",
      "namespace:work-product-component--StratigraphicUnitInterpretation:StratigraphicUnitInterpretation-uuid:"
    ],
    ...
  }
```

```json
  {
    "id": "namespace:work-product-component--StratigraphicColumnRankInterpretation:2ff55c33-6ede-421e-a8c1-7987a09f8111",
    ...
    "Name": "Rank 2",
    ...
    "StratigraphicRoleType": "namespace:reference-data--StratigraphicRoleType:Lithostratigraphic:",
    "StratigraphicColumnRankUnitType": "namespace:reference-data--StratigraphicColumnRankUnitType:Lithostratigraphic.Formation:",
    "StratigraphicUnitInterpretationSet": [
      "namespace:work-product-component--StratigraphicUnitInterpretation:StratigraphicUnitInterpretation-uuid:",
      "namespace:work-product-component--StratigraphicUnitInterpretation:StratigraphicUnitInterpretation-uuid:",
      "namespace:work-product-component--StratigraphicUnitInterpretation:StratigraphicUnitInterpretation-uuid:",
      "namespace:work-product-component--StratigraphicUnitInterpretation:StratigraphicUnitInterpretation-uuid:",
      "namespace:work-product-component--StratigraphicUnitInterpretation:StratigraphicUnitInterpretation-uuid:",
      "namespace:work-product-component--StratigraphicUnitInterpretation:StratigraphicUnitInterpretation-uuid:",
      "namespace:work-product-component--StratigraphicUnitInterpretation:StratigraphicUnitInterpretation-uuid:",
      "namespace:work-product-component--StratigraphicUnitInterpretation:StratigraphicUnitInterpretation-uuid:",
      "namespace:work-product-component--StratigraphicUnitInterpretation:StratigraphicUnitInterpretation-uuid:"
    ],
    ...
  }
```