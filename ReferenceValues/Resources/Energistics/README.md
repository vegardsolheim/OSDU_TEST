# Energistics Resources
1. Energistics Unit of Measure Dictionary V1.0
   * Accessible via [Energistics](https://www.energistics.org/energistics-unit-of-measure-standard/).
   * The Energistics Unit of Measure version 1.0.1 is now produced as JSON resource by Energistics (no
     content changes by OSDU). The resulting JSON file 
     [Energistics_Unit_of_Measure_Dictionary.json](Energistics_Unit_of_Measure_Dictionary.json) has been added
     to this repository for further processing and eventually 
     leading to the OSDU reference value ingestion. The content corresponds to commit 
     [82ded9b30c18e0beed0d08461e656623872f8149 in repository energistics/reference-standards/unit-of-measure](https://gitlab.opengroup.org/energistics/reference-standards/unit-of-measure/-/blob/82ded9b30c18e0beed0d08461e656623872f8149/Authoring/json/Energistics_Unit_of_Measure_Dictionary.json) 
   * Energistics also provides mappings from legacy standards. Such names/codes/symbols are added as `NameAlias[]`
     definitions with reference to the legacy standard. They exist as copies in the
     * UnitQuantity [UQ-Mappings](./EnergisticsMappings/UQ-Mappings) folder
     * UnitOfMeasure [UoM-Mappings](./EnergisticsMappings/UoM-Mappings) folder
     * Finally, the OSDU folder contains the resources for alternative unit display symbols (with degree symbol, square
       and cube as superscript, etc.). These are based on OSDU contributions: [OSDU](./EnergisticsMappings/OSDU) folder.
         * For reference, this folder contains an example for an external UoM namespace definition for legacy LAS/LIS
           unit symbols [Slb-UnitDimension.csv](./EnergisticsMappings/OSDU/Slb-UnitDimension.csv)
           and [LIS-Units-OSDD.csv](./EnergisticsMappings/OSDU/LIS-Units-OSDD.csv). These data were the basis for
           the [../../Published/ExternalUnitQuantity.1.xlsx](../../Published/ExternalUnitQuantity.1.xlsx) and
           [../../Published/ExternalUnitOfMeasure.1.xlsx](../../Published/ExternalUnitOfMeasure.1.xlsx). These workbooks have
           been altered due to weaknesses in the original definitions such that the auto-assigned mappings were
           misleading. The definitive sources are therefore the ordinary 
           [../../Published/ExternalUnitQuantity.1.xlsx](../../Published/ExternalUnitQuantity.1.xlsx) and
           [../../Published/ExternalUnitOfMeasure](../../Published/ExternalUnitOfMeasure.1.xlsx) workbooks.
1. The Practical Well Log Standard (PWLS) 3.0
   * It provides an industry-agreed list of logging tool classes and a hierarchy 
     of measurement properties and applies all known log mnemonics to them. 
     When this information is implemented in stores or software, it supports 
     queries over large populations of log data, making it easier for oil 
     and gas professionals to find and use this valuable data.
   * Resources:
     1. [Property List 'PWLS_Properties_v3.1.xlsx'](PWLS_Properties_v3.1.xlsx) - This resource is an artefact generated 
        during continuous integration on the Energistics 
        [energistics/reference-standards/pwls repository](https://gitlab.opengroup.org/energistics/reference-standards/pwls).  
     1. [Log List 'PWLS v3.0 Logs.xlsx'](PWLS v3.0 Logs.xlsx)
     1. [usage Guide](PWLS_Usage_Guide_v3.0_Doc_v1.0.pdf) 
   * Source URL: http://w3.energistics.org/PWLS/PWLS_v3.0_2021-02-25.zip 

# Script

The [EnergisticsPropertyConverter.py](./EnergisticsPropertyConverter.py) script consumes the original resources into
OSDU reference value workbooks. The command line options can be explored by 

```shell
python EnergisticsPropertyConverter.py -h
usage: EnergisticsPropertyConverter.py [-h] [-c] [-f] [-p] [-uq] [-uom]

Convert Energistics resources into OSDU reference-value workbooks.

optional arguments:
  -h, --help  show this help message and exit
  -c          LogCurveType parsing (PWLS 3), default false
  -f          MainFamilies and Families
  -p          PropertyType parsing (PWLS 3)
  -uq         UnitQuantity V1 parsing and workbook generation
  -uom        UnitOfMeasure V1 parsing and workbook generation embedding
              symbol alias map generation
```

