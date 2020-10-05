# Reference Values

## Relation to `reference-values` Repository

Reference values are managed in a separate GitLab repository, current location
[here](https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/reference-values/-/tree/master).

Given `AliasNameType.1.0.0` as example the schema repository definitions

* `schema` repository 
  * `Generated`
    * `reference-data
      * `AliasNameType.1.0.0.json`

* `reference-values` repository
  * `Authoring`
    * `AliasNameType.1.0.0.xlsx`
  * `Published
    * `AliasNameType.1.0.0.xlsx`

Published reference values are prioritized over Authoring. This default can be 
changed (i.e. reversed) by the option `-priority` when running the E-R generation/reporting 
`python ErAnalyzer.py -priority "Authoring,Published"` .

## Reporting

### Reference Values
The [ErAnalyzer](../ErAnalyzer.md) script associates reference value types via the 
versioned entity name (e.g. `AliasNameType.1.0.0`) in the reference-values repository.
The sequence is as follows:
1. During the generation of the markdown file for reference value types, the script
   looks for an Excel workbook with the same base name.
1. If found, the workbook is opened and parsed.
1. If and only if the workbook contains data records the markdown file is extended 
   with e.g. a section "Reference Values for AliasNameType.1.0.0" 
   (see [example](../../E-R/reference-data/AliasNameType.1.0.0.md))
1. The source is indicated by "Status: Authoring" or "Status: Published".

### Governance

Reference value types, which include the 
[AbstractReferenceType](../../E-R/abstract/AbstractReferenceType.1.0.0.md),
declare the governance model. There are three defined governance models:
* `FIXED` - The list of reference values cannot be extended or changed, except 
   by the governing authority/authorities itself.
* `OPEN` - An initial list of reference values is delivered by OSDU; values provided 
   by OSDU cannot be changed but the list of reference values can be extended by the 
   operators.
* `LOCAL` - An initial list of reference values *may* by delivered by OSDU; values can 
   be changed, the list of values can be extended or entirely replaced by the 
   operators.

The governance model is declared in the schema via the `x-osdu-governance-model`. Values are
either `FIXED`, `OPEN` or `LOCAL`.

The governance authority i declared in the schema via `x-osdu-governance-authorities`.
Values are provided as a list, default is OSDU , e.g.:
```json
{
"x-osdu-governance-authorities": [
    "srn:<namespace>:reference-data/OrganisationType:osdu"
  ]
}
```

The governance authority and model are determined and set by the OSDU reference data
work group in conjunction with the data definitions, who author the schema.

Through the OsduSchemaComposer script the data are extracted from the schema and 
converted into a _Type Catalog_. 

The _Type Catalog_ provides the governance rules for operators who want to augment the 
reference value 'tables'. The following picture illustrates this:

![Governance for Reference Value Types](ReferenceTypeGovernance.png) 

There are two examples:
* `BinGridDefinitionMethodType` - an example for `FIXED` <br>
  [authoring schema](../../Authoring/reference-data/BinGridDefinitionMethodType.1.0.0.json),
  [generated schema](../../Generated/reference-data/BinGridDefinitionMethodType.1.0.0.json),
  [markdown](../../E-R/reference-data/BinGridDefinitionMethodType.1.0.0.md)
* `UnitQuantity` - an example for `OPEN` and governed by Energistics <br>
  [authoring schema](../../Authoring/reference-data/UnitQuantity.1.0.0.json),
  [generated schema](../../Generated/reference-data/UnitQuantity.1.0.0.json),
  [markdown](../../E-R/reference-data/UnitQuantity.1.0.0.md)
