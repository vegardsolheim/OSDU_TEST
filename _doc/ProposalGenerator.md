[[_TOC_]]

# ProposalGenerator.py

## Purpose

The purpose of this script is

1. Convert existing, Generated JSON schema files into Excel workbooks for schema extensions and reviews.
2. Create (almost) empty Excel proposal workbooks to start defining new entity types.
3. When using the `-update` option, update/upgrade the incoming proposal workbook to the latest proposal template
   standard. With the option `-update_no_override` the final values are restored as formula-computed. By default, the
   override (non-formula generated) final values are kept, but highlighted with a red cell background

## Invoking

```
python ProposalGenerator.py -h
usage: ProposalGenerator.py [-h] [-e E] [-g G] [-v V] [-overwrite] [-update] [-update_no_override] [-status STATUS] [-description DESCRIPTION] [-governance GOVERNANCE]

Create a Schema Review Proposal workbook.

optional arguments:
  -h, --help            show this help message and exit
  -e E                  The entity name to generate the proposal for (without -g it must match an existing schema file name);
  -g G                  The group type or folder to create the new proposal for.
  -v V                  The semantic version number for the new proposal; default "1.0.0".
  -overwrite            Overwrite the proposal file; default: fail on overwrite.
  -update               Update the proposal to latest proposal version; no update.
  -update_no_override   Do not override the final values, use formula only. Default: keep overrides, but mark them with red cell background for easy spotting.
  -status STATUS        The schema review status; default "Pending".
  -description DESCRIPTION
                        The main description for the (new) entity.
  -governance GOVERNANCE
                        The governance mode for the new reference-data entity.
```

Sometimes new reference value lists come in batches. For this the command line option 

```-description "Some text." -governance Fixed```

comes handy. If the list of new reference laue lists, descriptions and governance modes are provided in a spreadsheet,
the command line instructions can be created in the spreadsheet before being pasted into a terminal for execution. The
created schema workbooks must still be opened in Excel and saved to compute the cells with formula.

## Surprising Extras

There are a few special JSON schema decorations, which get merged into a single proposal workbook column:

### Example Column

* `pattern` property values are generally used for relationship constraints and definitions. In exceptional cases,
  however, the `pattern` values **_does not_** describe a relationship. The pattern ends up in the "Example" column.
  <br> Example value in proposal `{"pattern": "^([0-9a-fA-F]{2})+$", "example": "d41d8cd98f00b204e9800998ecf8427e"}`
* `enum` lists end up in the "Example" column. <br> Example value `enum:BIG|LITTLE`
* `default` property values end up in the "Example" column, as part of a JSON serialised string.
  <br>Example value: `{"default":1,"example":1}`

### Constant Column

This column is usually used to declare a type as `const` in the JSON schema. Usage should be kept to a minimum as it is
not supported by e.g. Open API Specification OAS3. A supported workaround is the combined usage of a single `enum` and
a `default` value matching the `enum`.

Some schemas, e.g., the `data.Name` in [AbstractReferenceType](../E-R/abstract/AbstractReferenceType.1.0.0.md) declare
schema decorations `x-osdu-natural-key` to mark certain properties as (ordered) contributions to a natural key for the
given type.

* `const` values end up as simple values,
  see `data.GeoTypeID` [AbstractGeoFieldContext](../E-R/abstract/AbstractGeoFieldContext.1.0.0.md).
* `x-osdu-natural-key` decorations get represented as serialized JSON string; for example see, `data.Code`
  in [AbstractReferenceType](../E-R/abstract/AbstractReferenceType.1.0.0.md). <br> Example in
  Constant `{"x-osdu-natural-key": 0}`

# Warning!

After the workbook generation, please open the workbook(s) and save them. The workbooks contain formulas, which are not
evaluated during the workbook provisioning. It only happens when opening the workbook in Excel. After saving the
workbook(s) in Excel, the workbook(s) are ready for processing by
[OSDUSchemaComposer](OsduSchemaComposer.md).

# Notes

The ProposalGenerator expects a specific style of schemas, which has been in use for OSDU schemas.

The proposal workbooks **_do not_** describe the system properties. They are added in
the [OSDUSchemaComposer](OsduSchemaComposer.md) sequence.

Here JSON keywords, which are currently not supported:

* `oneOf`
* `anyOf`

Supported keywords:

* `allOf` is used to achieve something similar to inheritance.
* custom extension tags starting with `x-osdu-`. The tags are explained in the
  [OsduJsonExtensions](../E-R/reference-data/OSDUJsonExtensions.1.0.0.md)
  reference-data.

# Error Messages

| Error message                                                                                       | reason                                                                                                                                                                                                                                                                                            |
|-----------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Error: no proposal to update.                                                                       | The update option is used, but no proposal is found, which could be updated.                                                                                                                                                                                                                      |
| Error: Cannot find {entity} source in Generated folder or invalid folder/group-type {group-type}.   | The proposal generation cannot succeed. Either the entity (-e) name is not found as Generated JSON schema or the -g option is not one of the allowed 'group-type/specialization' values. Note that for example "master-data/project" _must_ be enclosed in quotes. Error: no argument(s) supplied | At least the option -e must be declared. Error: Proposals do not support "oneOf" JSON keywords. Please edit JSON in Authoring manually. | Unsupported JSON keyword. Error:
| Error loading JSON - source schema does not exist                                                   | The update request requires a matching JSON schema in the Generated folder                                                                                                                                                                                                                        |
| Proposal already exists {entity}                                                                    | Already existing proposals are by default protected. Use `-overwrite` to turn the                                                                                                                                                                                                                 |
| error into a warning. Error: invalid semantic version number "{requested-version}"; expected: 2.3.1 | The semantic version number must be formatted as integer numbers in the format `{major-version}.{minor-version}.{patch}`. Letters are                                                                                                                                                             |
| not permitted and exactly 3 numbers must be provided. Warning: overwrite existing {entity}          | The proposal workbook already exists but `-overwrite` is active. Incorrect entity.version structure {entity.version} - it should be                                                                                                                                                               |
| SomeEntity.2.3.4                                                                                    | The -e option does not identify an entity as expected.                                                                                                                                                                                                                                            |

