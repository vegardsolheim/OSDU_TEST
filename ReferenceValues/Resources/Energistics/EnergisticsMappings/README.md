# Energistics Mappings to Legacy Standards

The original source is taken from https://www.energistics.org/energistics-unit-of-measure-standard/.

The `Map_*` xml files have been converted to JSON and placed in sub-folders
* [UQ-Mappings](UQ-Mappings) for `UnitQuantity`, and
* [UoM-Mappings](UoM-Mappings) for `UnitQuantity`.

The mappings - where the state declared as `identical` - will be added as NameAliases members for the `UnitQuantity` and `UnitOfMeasure` records.

The script performing this operation is [EnergisticsPropertyConverter.py](../EnergisticsPropertyConverter.py) executed with option -u:
From the terminal:

```shell
python EnergisticsPropertyConverter.py -uq
python EnergisticsPropertyConverter.py -uom_symbols
```