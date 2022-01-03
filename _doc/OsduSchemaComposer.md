# OSDU Schema Composition

OSDU standard records require a number of top-level properties, which are mandated by OSDU. 
At the same time it is desirable to restrict the addition of additional properties at the 
top level. The JSON schema does not allow a central definition and their re-use in 
individual schema definitions.

Goals:
* Parse OSDU review workbooks and extract an `Authoring` schema, see 
  [Proposal](../Proposals) sub-folder structure. This will also parse and process
  not yet approved schemas under development. **Make sure that those are not merged 
  into the master branch - unless approved.**
* Avoid the repeated definition of standard properties in every concrete schema.
* Enable a standardized schema structure via a template.
* Let the schema author focus on the core properties of the domain object in question.
* Minimal quality enforcement
  * Check referential integrity of `$ref` definitions and stop. 
  * Check presence of top-level title, description properties
* Spell checking of property names, titles and descriptions. The dictionary 
  containing the approved words is 
  [located here: `osdu-spelling.dictionary`](../Proposals/osdu-spelling.dictionary).
  All suspected spelling mistakes are 
  [located here: `osdu-spelling.new.dictionary`](../Proposals/osdu-spelling.new.dictionary).
* Change report (provided the environment to a local git clone of the community schema 
  mirror is set up) The variable to set is:`COMMUNITY_SCHEMA_REPO`

These goals are achieved by running the [OsduSchemaComposer.py](../OsduSchemaComposer.py) 
script. 

If the script completes without serious errors, the documentation and E-R 
diagrams can be updated by running the [ErAnalyzer.py](ErAnalyzer.md) script.

Suspected spelling errors are saved in [`osdu-spelling-error-report.txt`](../osdu-spelling-error-report.txt).
This file excluded from `git`.

Finally, add any new entities created in Authoring, Generated and E-R folders to
`git`.

```shell script
python OsduSchemaComposer.py -h
usage: OsduSchemaComposer.py [-h] [-app] [-e E] [-speculative] [-force]
                             [-orphans]

Compose complete OSDU compliant production schema(s).

optional arguments:
  -h, --help    show this help message and exit
  -app          Run the OsduComposer via a User Interface.
  -e E          The entity name to compose (must match a file name with the
                same name); no argument: generate all schemas
  -speculative  Create speculative schema definitions from proposals,
                independent of review status.
  -force        Force the re-parsing of all proposal workbooks, independent of
                timestamps.
  -orphans      Report types, which are not referenced by others (potential
                orphans).
```

# Environment Variables

| Environment Variable Name | Description                                                                                                                                      |
|---------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------|
| COMMUNITY_SCHEMA_REPO     | path to a local copy of the [OSDU Community Schema GitLab Repository](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master). |

### Error messages

| Error message                                                                                                                                     | reason                                                                                                                                                                                                                                 |
|---------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Error: Proposal workbook does not follow the template.                                                                                            | The header rows of the proposal spreadsheet could not be read.                                                                                                                                                                         |
| Essential properties are missing in the schema {path}                                                                                             | Abort: Any of the following are missing: name, title, description, group-type, derived group-type-folder), entity name (from file name), semantic version numbers.                                                                     |
| Error loading JSON  {path}: {error}.                                                                                                              | Abort: The schema file contains in valid JSON syntax. The offending file path and the JSON load error is appended to the message.                                                                                                      |
| Error: no Type schema found.                                                                                                                      | Abort: There is no Type entity schema found.                                                                                                                                                                                           |
| Error: relationship pattern for {propertyName} does not resolve: {pattern}                                                                        | Abort: Relationship 'broken' because the target type identified by the pattern does not resolve to any existing schema.                                                                                                                |
| Error: incorrect schema inclusion reference format: {$ref value}.                                                                                 | Abort: The `$ref`value is malformed. No schema fragment to include is found.                                                                                                                                                           |
| Unexpected schema error: {error}                                                                                                                  | Abort: Expected dictionary key not present; the missing key is reported.                                                                                                                                                               |
| Error: Invalid version {entity} for schema in {path}. {error}                                                                                     | Abort: version could not be decoded from the file name                                                                                                                                                                                 |
| Invalid entity type schema in {path}.                                                                                                             | Abort: The `$id` is missing or the schema is not a JSON dictionary. The path is given.                                                                                                                                                 |
| Error: entities must not exist in multiple folders.                                                                                               | Abort: An entity with same name is found in different group-type folders.                                                                                                                                                              |
| Error: workbook with unevaluated formulas: open in Excel and save the file.                                                                       | Abort: the proposal workbook contains unevaluated formulas. To fix, open the workbook in Excel and save it in place. This evaluates the formulas and makes the data parsable.                                                          |
| Error: empty property name.                                                                                                                       | Abort: a property name is empty, which is not allowed.                                                                                                                                                                                 |
| Error: Unable to derive the value type for the array property "{PropertyName}"                                                                    | In the Proposal workbook row defining the property {PropertyName}, the cell containing the array value type is empty. Most likely the formula copying the value from the original proposal cells is corrupted or missing.              | 
| **Non Fatal Errors or Warnings**                                                                                                                  |                                                                                                                                                                                                                                        |
| Warning: the workbook {path} does not contain the (hidden) {validation} sheet.                                                                    | The workbook does not contain the required 'Validation' sheet containing the values to validate against.                                                                                                                               |
| Warning {workbook}: no schema version defined for {entity}                                                                                        | Missing schema version.                                                                                                                                                                                                                |
| Warning {workbook}: this schema version is unexpected: {entity}                                                                                   | Schema version not as expected.                                                                                                                                                                                                        |
| Failed: {relative-path}:                                                                                                                          | Dependency chasing failed.                                                                                                                                                                                                             |
| Error: referencing a non existing schema fragment: {dependency}                                                                                   | Dependency was not found as schema definition.                                                                                                                                                                                         |
| Error: missing or non-string type for entity {}, relation property {}.                                                                            | Relationships are defined via patterns. The property type must be `string` but isn't defined as such or missing.                                                                                                                       |
| Error on entity {entity}, property {property}: target entity {target-entity} is not defined as schema.                                            | Dependency was not found as schema definition.                                                                                                                                                                                         |
| Warning: no examples matching this pattern: {}'                                                                                                   | This relationship definition does not refer to a valid entity with an existing schema or enumeration.                                                                                                                                  |
| Warning: inconsistent entity name in $id ({id}) and file name ({file}). The generated schema will use the file name derived entity.               | As explained.                                                                                                                                                                                                                          |
| Warning: inconsistent group name in $id ({id}) and file name({file}). The generated schema will use the file name derived group.                  | As explained.                                                                                                                                                                                                                          |
| Warning: The title property is missing in the schema: {entity}                                                                                    | Missing title.                                                                                                                                                                                                                         |
| Warning: The entity's description is missing: {entity}                                                                                            | Missing description.                                                                                                                                                                                                                   |
| Error: {entity} in {file-paths}                                                                                                                   | The same entity name/version exists in multiple group-type folders. This is not recommended.                                                                                                                                           |
| Error: VelocityModeling has "RecordLength" with UOM_via_property, which refers to property "SeismicDomainUoM", which is not found in the schema.  | The `UOM_via_property:SomeOtherProperty` refers to another property with name SomeOtherProperty - but this property is not defined in the schema.                                                                                      |
| Warning: VelocityModeling: UOM_via_property reference not same level for "{}" "{}". The normalizer may not support that.                          | The `UOM_via_property:SomeOtherProperty` _should_ refer to s sibling of the current property. The Normalizer many not know how to navigate to the property. Up to now such complex UnitOfMeasure references have been avoided.         | 
| Error in derived property definition: entity {entity}, derived property {SourcePropertyPath}.                                                     | The property, which is declared as the source, could not be found.                                                                                                                                                                     |
| Error in derived property, mismatching value types: entity {entity}, derived property {PropertyNameAndPath}                                       | The derived property and the source property use different JSON types.                                                                                                                                                                 |  
| Error: {workbook}.xlsx:{ReferencedObjectName} is not in the list of worksheets: {SheetName1, SheetName2}                                          | A nested schema fragment reference (via pseudo group-type "nested") could not be resolved. A worksheet with that name does not exist.                                                                                                  | 
| Error: {workbook}: additional properties in a "oneOf" schema fragment are not permitted.                                                          | Schema fragments with a `"oneOf"` array can only contain the alternative definitions and not additional properties.                                                                                                                    |
| Error: workbook {workbook}; sheet {sheet} missing type for property {property-name}                                                               | There is no property type defines, which leads to invalid schema definitions.                                                                                                                                                          |
| Error: workbook {workbook}; forgot to set review State in sheet {sheet}?                                                                          | A sheet did not produce any object properties leading to an empty object. This may be due to missing review state settings.                                                                                                            | 
| Error: could not resolve schema reference {$ref target}                                                                                           | A `$ref` reference could not be resolved to a file path.                                                                                                                                                                               |
| Warning: Mismatch in name {proposal-workbook}.xlsx versus {schema-name}.json                                                                      | Warning that the proposal workbook name produces schemas with a different name, which makes it difficult to trace the schemas back to the workbook. Recommended: EntityName.1.2.3 where 1 is major, 2 is minor and 3 is patch version. |
| Warning: Mismatch in group-type/folder {folder} ({proposal-workbook}.xlsx) versus {folder} ({schema-name}.json)                                   | Warning that the proposal is assigned to one group-type/folder while the produced schema is generated in another group-type/folder. Recommended: The workbook is located in the same folder name as the generated schema.              |
| Warning for {proposal-workbook, sheet}: Incomplete relationship, only one of "Related Object" and "RO Group Type" is populated for {PropertyName} | Warning - the property may have been intended as a relationship but at the moment it is just a string property because one of the relationship declarators are empty.                                                                  |

# Schema Composition Sequence
![Successful sequence diagram for the script](_illustrations/OsduSchemaComposer.png) 
 