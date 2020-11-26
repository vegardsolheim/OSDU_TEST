# ISO Resources

## ISO 3166 Country Codes

This [spreadsheet ISO_3166_Country.xlsx](ISO_3166_Country.xlsx) is 
taken from the [ISO search "Country codes"](https://www.iso.org/obp/ui/#search)
and transferred into the Excel workbook. There are two sources:

1. 249 _Officially assigned codes_, which are active;
1. 22 _Other codes_, which are "_Formerly used_". They have been appended.

## ISO 4217 Currency Codes

The [workbook ISO_4217_Currency.xlsx](ISO_4217_Currency.xlsx) is originally
downloaded and renamed from 
[this ISO resource](https://www.currency-iso.org/en/home/tables/table-a1.html).

The OSDU reference data schema for Currency requires a currency symbol, 
which is not provided by ISO. Therefore a CurrencySymbols worksheet 
was added to the workbook. The contents is taken from the table provided 
by [this resource](https://assemblysys.com/iso-4217-currency-codes/). 
This is no official ISO resource. The matching is done by the 
3-character "Alphabetic Code". Some associations failed and have 
been corrected by checking the [Wikipedia](https://en.wikipedia.org/wiki/ISO_4217)
resources.

## Transformation to OSDU Reference Data

The [script ISOResource_converter.py](ISOResource_converter.py)
reads the two workbooks and assembles the contents of the resulting
[Currency.1.0.0.xlsx reference data](../../Authoring/Currency.1.0.0.xlsx).

Country codes are not created as reference data yet. GeoPoliticalEntity
belongs to the master-data group-type. and is therefore out of scope for
this project. 
