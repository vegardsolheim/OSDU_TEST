# Examples
This script `Examples.py` has two main purposes:
1. Create semi-realistic examples automatically from the schema definitions
   1. Create a record and save it in the _Examples_ folder (not on GitLab).
   1. Optionally save the by-product self-contained schema in 
      the _SelfContainedSchemas_ folder (not on GitLab).
   1. Validate the created example against the schema (self-test).
   1. if the record is a reference-data `kind`, check whether any manifests are
      found in the local copy of the reference data repository, see `REFERENCE_VALUES_REPO` 
      environment variable. If a manifest is found, validate the individual records
      against the schema.
1. Given a JSON record, validate it either using the internally defined `kind` 
   or against a specified OSDU schema. Supported are:
   1. Single records (JSON file).
   1.JSON file with an array of records.
The output is located in the _Examples_ folder. The other (optional)
output are self-contained schemas, i.e. all `$ref` local file references are replaced 
by internal references to included schema fragments in the `definitions` section.
Self-contained schemas can be useful to predict the behavior of the schemas 
delivered by Schema service queries. Storage location _SelfContainedSchemas_.

The _SelfContainedSchemas_ folder is excluded from GitLab.

Usage:
```
usage: Examples.py [-h] [-e E] [-v V] [-s] [-q] [-file]

Given the generated schemas, create example records, or validate records. If
neither -v nor -e is specified all worked example records are validated as
well.

optional arguments:
  -h, --help  show this help message and exit
  -e E        The entity name to analyze (must match a file name with the same
              name); no argument: create examples for all concrete entities in
              the Generated folder.
  -v V        Validate the given record. The record kind is used to determine
              the schema to validate against unless -e defines a schema.
  -s          Save self-contained schemas (default false)
  -q          Quick, skip reference-value validation (default false)
  -file       print file name prior to validation (default false)
```

## Example generation
Create a specific example:

```
python Examples.py                         # creates examples for all defines OSDU schemas and validates them
python Examples.py -e Well.1.0.0.json      # creates one example 
python Examples.py -e Well.1.0.0.json -s   # creates one example and stores the self-contained schema 

```

## Record Validation

Example usage for record validation:

```
python Examples.py -v SomeRecord.json                     # validate SomeRecord against the schema defined in kind
python Examples.py -v SomeRecord.json -e Well.1.0.0.json  # validate SomeRecord against a specific schema (Well.1.0.0.json) 
```
## Validation Features

The validation includes:

* Testing for record properties, which are **_not_** declared in the schema, with the following exceptions:
   * AbstractFeatureCollection (GeoJSON schema) and AbstractAnyCrsFeatureCollection contain feature `properties`, which
     can contain any object. any content is considered valid unless, `properties` contains a `Kind` referring to
     a `osdu:wks:AbstractGeoJson.Properties*:*.*.*` fragment - then the properties section validated as for ordinary
     OSDU schemas.
   * ExtensionProperties - the extension point for OSDU, no schema available.
  * Dictionary structures as in [AbstractReferenceValueUpgrade](../E-R/abstract/AbstractReferenceValueUpgrade.1.0.0.md)
    are not checked for gratuitous properties.
* Testing for `meta[].propertyNames` paths, which do not exist in the record under validation. `propertyNames` referring
  to `ExtensionProperties` ar excluded from the test.

## Validation Examples

The output of a single record validation run (using 
[worked example SeismicImage-Example-embeddedSRD.json](../Examples/WorkedExamples/GeoReferencedImage/work-product-component/SeismicImage-Example-embeddedSRD.json)) will look like:

### Schema Errors

Changing the value type for `Height` in the record to a string:

```commandline
python .\Examples.py -v .\Examples\WorkedExamples\GeoReferencedImage\work-product-component\SeismicImage-Example-embeddedSRD.json
.\Examples\WorkedExamples\GeoReferencedImage\work-product-component\SeismicImage-Example-embeddedSRD.json... problem: '2000' is not of type 'number' path:data.VerticalLevel
Error in C:\Users\gehrmann\git_repos\PyCharm\osdu-schema\Generated\work-product-component\GeoReferencedImage.1.3.0.json; record id: partition-id:work-product-component--GeoReferencedImage:d1ab7738-7535-56ca-b726-2f95e0e2e522

```

### Extra Properties

Worked examples should not use gratuitous property name, value pairs/structures. Formally, the open OSDU schemas allow
this, however, in examples such additional properties are often mistakes.

When adding to following property to the data block:

`"APropertyNotDeclaredInTheSchema": "A Value"`

running the validation returns the following output:

```commandline
python .\Examples.py -v .\Examples\WorkedExamples\GeoReferencedImage\work-product-component\SeismicImage-Example-embeddedSRD.json
The record partition-id:work-product-component--GeoReferencedImage:d1ab7738-7535-56ca-b726-2f95e0e2e522 was successfully validated against schema GeoReferencedImage.1.3.0.json.

Summary of tested records with gratuitous properties or invalid meta[].propertyNames references:
Example file with gratuitous properties or incorrect meta[].propertyNames: Examples\WorkedExamples\GeoReferencedImage\work-product-component\SeismicImage-Example-embeddedSRD.json
...property not in schema:             data.APropertyNotDeclaredInTheSchema

```

### Incorrect `meta[].PropertyNames` References

If, for example, the propertyNames contain incomplete property paths (without the `data` prefix), like:

`"propertyNames": ["Height"]`

the validation report returns:

```commandline
python .\Examples.py -v .\Examples\WorkedExamples\GeoReferencedImage\work-product-component\SeismicImage-Example-embeddedSRD.json
The record partition-id:work-product-component--GeoReferencedImage:d1ab7738-7535-56ca-b726-2f95e0e2e522 was successfully validated against schema GeoReferencedImage.1.3.0.json.

Summary of tested records with gratuitous properties or invalid meta[].propertyNames references:
Example file with gratuitous properties or incorrect meta[].propertyNames: Examples\WorkedExamples\GeoReferencedImage\work-product-component\SeismicImage-Example-embeddedSRD.json
...meta propertyNames[] not in record: Height
```

Changing back to  `"propertyNames": ["EmbeddedReferenceLevel.Height"]` resolves the issue.

### Empty JSON Objects

If a nested schema proposal is by accident not approved or rejected, the resulting schema ends up with an empty JSON 
object, which is likely an error. The error message is reported like this:

```
Error (likely): Empty object in property data.Addresses[].PrimaryContact, kind: osdu:wks:master-data--BusinessAssociate:1.0.0
```

This validation is only in effect with M23 and later. The above case is now defined as well-known exception in the
code [Scripts/ExampleGenerator.py](../Scripts/ExampleGenerator.py#L21-29). This section also records schema fragments,
which are intentionally empty (intended extension points).

# Features

The example generator tries to add a value for each property defined in the schema.
It will take the following priority:
1. Should the schema itself provide an example, take the example as defined in the schema.
1. Else if the value type is a relationship, and the relation target is a reference-data group-type 
   and the `REFERENCE_VALUES_REPO` has a manifest for that target type, then pick the first record 
   `id` in the manifest.
1. Else if the value is a relationship, use the pattern to create a valid, related record `id`.
1. Else if the value is an `enum`, take the first in the list.
1. Else if the value is const use that value.
1. Else if the value is a string 'Example {PropertyTitle}'
1. Else if the value is a number, use 12345.6
1. Else if the value is an integer, use 2
1. Else if the value is a boolean, use True.


# Environment Variables

| Environment Variable Name | Description                                                                                                                                       |
|---------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------|
| REFERENCE_VALUES_REPO     | path to a local copy of the [OSDU reference value repo](https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/reference-values). |

# Variables in JSON
Manifests are by default created with variables enclosed by double curly braces, e.g. {{VARIABLE}}.

| Variable Symbol in record(s) | Replacement in validation | Descriptions                                              |
|------------------------------|---------------------------|-----------------------------------------------------------|
| `{{NAMESPACE}}`              | `namespace`               | The OSDU instance name or partition ID (globally unique). |
| `{{DATA_OWNERS_GROUP}}`      | `data-owners@osdu.com`    | The data owners group as email address.                   |
| `{{DATA_VIEWERS_GROUP}}`     | `everybody@osdu.com`      | The data viewers group as email address.                  |
| `{{LEGAL_TAG}}`              | `SomeLegalTag`            | The legal tag used for the record                         |
| `{{ISO_3166_ALPHA_2_CODE}}`  | `US`                      | 2-letter country code for `otherRelevantDataCountries`.   |

# Error Messages

| Error message                                                                                                 | Description                                                                                                                                                                                                                   |
|---------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Error: {path} failed validation.                                                                              | The record in {path} failed JSON schema validation. This line is reported below the validator's error dump.                                                                                                                   |
| Error: no schema found.                                                                                       | The `-e` option search did not find any schema file under the [Generated](../Generated) folder                                                                                                                                |
| Error: invalid record path.                                                                                   | The `-v` path does not lead to an existing file.                                                                                                                                                                              |
| Error: kind not found in record.                                                                              | The record supplied with `-v` does not contain a `kind`.                                                                                                                                                                      |
| Error: invalid kind format, must be {namespace}:{context}:{entity}:{semantic-version}                         | The `kind` does not follow the expected pattern.                                                                                                                                                                              |
| Error in {path}; record id: {id}                                                                              | Schema validation failed for the record in {path}. See the detailed schema validation error printout above.                                                                                                                   |
| Error in {kind}: {property} uses an x-osdu-frame-of-reference "UOM:{UnitQuantity}" - no match in UnitQuantity | The `UnitQuantity` used in the `UOM:<value>` does not exist in the `UnitQuantity` manifest. Validation will not work and the generated example will be wrong or misleading in the example `meta[]` values.                    |
| Error (likely): Empty object in property {PropertyName}, kind: {kind}                                         | The `PropertyName` is defined as empty JSON object, which is likely an error in the schema definition.                                                                                                                        |
| Warning: Warning {kind}: Anonymous Object with properties: {list}                                             | Schema validation has challenges with `allOf`, `oneOf`and `anyOf` array element matching. Anonymous objects are to be avoided. Please add a unique `title` to the object (unique within the `allOf`, `oneOf`, `anyOf` array). |
| Warning: kind {kind} did not resolve to a schema definition.                                                  | Validation could not be performed since the {kind} is not one of the OSDU defined canonical kinds.                                                                                                                            |