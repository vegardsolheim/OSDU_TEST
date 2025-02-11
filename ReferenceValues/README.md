<a name="TOC"></a>Table of Contents

[[_TOC_]]

# Reference Data Values

Data Definitions Subcommittee project for the curation of reference data values and generation of loading manifests.

## Directory Structure

The listing below follows the lifecycle of a reference value set. Reference value sets carry the schema name and the
major schema version number. Typically, the workbooks and manifests conform to the **_latest_** minor and patch version
of the schema.

### Resources Folder

This location holds copies of non-OSDU governed reference values, e.g.,
the [Energistics unit of Measure Standard](./Resources/Energistics/Energistics_Unit_of_Measure_Dictionary.json). 
The governing authorities get their separate sub-folders.

### Authoring Folder (Workbook Sources)

The `Authoring` folder hosts the reference value workbooks, which are under construction or curation. Once approved, the
workbooks are transferred to the `Published` folder. **The `Authoring` Folder ought to be empty in the master branch.**
Prior to a merge, the workbooks **_must_** be moved from `Authoring` to `Published`.

### Published Folder (Workbook Sources)

The `Published`folder holds the approved reference value definitions. The workbook file names stay unchanged when they
are moved prior to preparing a merge request.

### Manifest Organisation (Generated JSON Manifests)

The folder [Manifests/reference-data](./Manifests/reference-data) keeps the generated reference value records to be 
loaded during OSDU bootstrapping. The files are organised by OSDU Governance mode, i.e., 
[FIXED](./Manifests/reference-data/FIXED), [OPEN](./Manifests/reference-data/OPEN), [LOCAL](./Manifests/reference-data/LOCAL). 
The loading can be performed after the registration of the reference value schemas.

All reference values using the same schema, i.e., `kind`, are kept in one JSON file.

* The system Storage service size and load limitations may require the contents to be registered in batches. This is the
  responsibility of the ingestion service or the uploader.
* Typically, some deployment specific values have to be replaced prior to loading. Details in the table below.

Before the data are ready to be loaded, the manifest files need to be adapted to the target OSDU environment. The
following table explains the values.

| Placeholder                 | Environment Variable      | Example                           | Description                                                                                                     |
|-----------------------------|---------------------------|-----------------------------------|-----------------------------------------------------------------------------------------------------------------|
| `{{NAMESPACE}}`             | `SRN_NAMESPACE`           | `data-partition-id`               | The first part of the record id, typically the data partition id.                                               |
| Default `osdu:wks`          | `SCHEMA_AUTHORITY_SOURCE` | `osdu:wks`                        | The prefix for the schema identity merged with the reference value type name and version, also known as `kind`. |
| `{{DATA_OWNERS_GROUP}}`     | `DATA_OWNERS_GROUP`       | `reference-value-owners@osdu.com` | The data owner group id in the ACL.                                                                             |
| `{{DATA_VIEWERS_GROUP}}`    | `DATA_VIEWERS_GROUP`      | `everybody@osdu.com`              | The data viewers group id in the ACL.                                                                           |
| `{{ISO_3166_ALPHA_2_CODE}}` | `ISO_3166_ALPHA_2_CODE`   | `US`                              | Used in the `otherRelevantDataCountries` property in the `legal` structure.                                     |
| `{{LEGAL_TAG}}`             | `LEGAL_TAG`               | `SomeLegalTag`                    | The legal tag associates the settings for legal compliance, see Compliance system service.                      |

### ChangeLogs Folder

This folder contains the change documentation organised by OSDU platform milestones, e.g. M7, M9, M10. The entry point
is the [ChangeLogs/README.md](./ChangeLogs/README.md).

One file in the ChangeLog folder is of particular importance:
* [**ReferenceValues/ChangeLogs/KnownIssues.json**](./ChangeLogs/KnownIssues.json)

  This file contains the names of reference value lists, which have dropped (previously existing but now removed
  records). In some cases deprecation of obviously mistaken values can be done without supersession, as in, e.g., the 
  case of FlowTest, which was moved to PPDM governance.

[Back to TOC](#TOC)

## Process

### Starting with Authoring

The 
[`OsduSchemaComposer.py -app` script](../_doc/OsduSchemaComposer.md#functions)
offers an option to _Create Reference Values workbooks for new reference-data schemas_.
This will place empty workbooks for reference value content in the [Authoring folder](./Authoring). If the schema
contains additional properties, these are added as 'named' columns with type specification. It is slightly more
convenient because of the lower number of files in this folder compared to [Published](./Published).

### Editing Iterations

1. Make changes to the Authoring workbook.
2. Commit the workbook.
3. Run `OsduSchemaComposer.py -app` [with step "Reference Values" checked](../_doc/OsduSchemaComposer.md#2-reference-values).
4. It may be necessary to also re-run
   the steps [Examples](../_doc/OsduSchemaComposer.md#3-examples)
   and [Documentation](../_doc/OsduSchemaComposer.md#4-documentation).

### Publishing

1. Move the workbook(s) from [Authoring](./Authoring) to [Published](./Published).
2. Commit the move,
3. Run the `OsduSchemaComposer.py -app` [with step "Reference Values" checked](../_doc/OsduSchemaComposer.md#2-reference-values).
4. Re-run the steps [Examples](../_doc/OsduSchemaComposer.md#3-examples)
   and [Documentation](../_doc/OsduSchemaComposer.md#4-documentation).
5. Run the OsduSchemaComposer's Function menu "_Update AllReferenceValues.xlsx and AllEntitiesProperties.xlsx_" and 
   commit the AllReferenceValues.xlsx if changed.
6. Create the merge request.

### Revision of Published workbooks

OSDU generally recommends to keep reference value records with a given record `id`. Reference value records can be 
**_updated_** in-place with the manifests. 

Reference value records, which are no longer desirable are usually deprecated and ideally superseded by records with a
different `id`. This is done via
1. Setting the `data.InactiveIndicator` to `true` (in Authoring or Published workbooks set the cell in column 
  `InactiveIndicator` to TRUE).
2. Adding `DEPRECATED: Please use Code="{{optional-DifferentType:}}{data.Code-value}" with Name="{data.Name-value}" instead.{optional-other-text}` to the `data.Description`

The augmented `data.Description` will trigger the generation of upgrade look-up resources, which are consumed by the
schema upgrade service. Details and the process sequence are explained in
the [Examples/WorkedExamples|Upgrades](../Examples/WorkedExamples/Upgrades/README.md#how-to-deprecatesupersede-a-reference-value).

[Back to TOC](#TOC)

### Reference Value Documentation

The [schema documentation](../E-R/README.md)
include the reference values (or at least up to 100 example values) in a tabular form as declared in the manifests
located in [Manifests/reference-data](Manifests/reference-data) folder. This is to make the schema documentation more
relevant for data architects and developers.

### Upgrade Resources

If a reference value workbook contains deprecated and superseded record references, it will be required to run
the [Schema Upgrades step](../_doc/OsduSchemaComposer.md#6-schema-upgrades) in the OsduSchemaComposer. Details are explained in the [worked examples about reference value upgrades](../Examples/WorkedExamples/Upgrades/README.md#how-to-deprecatesupersede-a-reference-value).

[Back to TOC](#TOC)

# Manifest  Generation Features

## Reference-Value Relationships

A reference value type referring to another reference-data record will have a `ReferenceValueTypeID`
property. It is only required to enter the Code for this value into the
`ReferenceValueTypeID` column, e.g., `TheActualValue`. The ManifestGenerator will then look up the value as Code (or ID
for PWLS3 `PropertyType`) and replace the Code by the fully qualified relationship in the manifest:

> `"{{NAMESPACE}}:reference-data--ReferenceValueType:TheActualValue:"`

**Note:** this only applies to simple structures and when standard naming is used. Exceptions must specify the
relationships explicitly.

## Spell Checking

The generator also performs spell checking. Please pay attention to the warnings about potential spelling mistakes. when
running the generator the suspicious words and acronyms are reported, in combination with schema spell checking,
__[../Proposals/osdu-spelling.new.dictionary](../Proposals/osdu-spelling.new.dictionary); this file is not uploaded to__
GitLab. Correct acronyms, terms or words can be added to the dictionary located
in [./Proposals/osdu-spelling.dictionary](../Proposals/osdu-spelling.dictionary). The dictionary is part of the 
repository and needs to be committed if new 'accepted words' were added.

[Back to TOC](#TOC)

## Integrity Tests

A complete run of the manifest generator includes integrity tests (option 
[_Run Integrity Tests on Reference Value Manifests_](../_doc/OsduSchemaComposer.md#3-reference-values-controls)), 
which uses the loading sequence defined by
[IngestionSequence.json](./Manifests/reference-data/IngestionSequence.json):

1. Detect references (relationships) to other reference data types or the same type, which do not (yet) exist. This is
   to prevent record validation errors during ingestion. **Note: this is very important to validate correctness of 
   superseded values for deprecated reference values.**
2. Detection of duplicate record `id` values.

## Error Codes

The following table lists error messages and their meaning:

| Error message                                                                                                                                                                                                                                                                                                    | Description                                                                                                                                                                                                                                                                      |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Error: {ReferenceValueType} contains unresolved references.<br>Original# {}, valid# {}<br>Scratch manifest: {}                                                                                                                                                                                                   | The referential integrity of the manifest is broken; there are children records, which refer to non-existing parents. The original manifest is not overwritten, a scratch manifest file is generated to assist in finding the bad records.                                       |
| Unresolved Reference(s) in record id {id}:<br>{list of references}'                                                                                                                                                                                                                                              | A listing of the non-existing record ids.                                                                                                                                                                                                                                        |
| Error: Catalog {ReferenceValueType} member {id} refers to non-existing {id}                                                                                                                                                                                                                                      | Each reference to non-existing external records is reported like this, followed by a summary of unique `id`s, see next row.                                                                                                                                                      |
| Summary of missing record ids: {List}                                                                                                                                                                                                                                                                            | The referential integrity test found `id`s, which are not found in OSDU reference value manifests.                                                                                                                                                                               |
| Error: missing record id in {ReferenceValueType}                                                                                                                                                                                                                                                                 | Reference value records must have a prescribed `id`, which is found missing.                                                                                                                                                                                                     |
| Error: duplicate record id {RecordId} in {ReferenceValueType}<br>or<br>Error: duplicate id: {recordId}                                                                                                                                                                                                           | There are redundant or conflicting records in this manifest.                                                                                                                                                                                                                     |
| Warning: one or more reference value workbooks contain uncommitted changes.<br>- Please commit changed workbooks:<br>- AuthoringOrPublished/{ReferenceValueType.1}.xlsx<br>Then check "Reference Values", run "Schema Generation"<br>- and commit the updated manifests and ReferenceValues/Manifests/README.md. | Follow the instructions, commit the workbooks and re-run the required steps in the OsduSchemaComposer.                                                                                                                                                                           |
| Warning: multiple manifests for same type: {ReferenceValueType}                                                                                                                                                                                                                                                  | Did the governance type change? JSON manifests for the same type are found in different folders.                                                                                                                                                                                 |
| Error (likely): the current workbook {ReferenceValueType} produced less records ({#}) then earlier {#}.                                                                                                                                                                                                          | This is often a symptom of a workbook augmentation conflict - the reference value workbook was edited in a local branch but the master branch received augmentations with more values. Git does not merge Excel files. This calls for a detailed investigation and manual merge. |
| Warning: Dropped reference values (consider deprecations)<br> {ReferenceValueType}.1, 3 dropped items<br>Details in ReferenceValues/CompareToArea/ChangeDetails.json                                                                                                                                             | Warning about dropped reference value records — consider deprecation and supersession, or, add the dropped values to the [ReferenceValues/ChangeLogs/KnownIssues.json](./ChangeLogs/KnownIssues.json).                                                                           |
| Error: Missing mandatory columns in workbook {workbook-name} sheet {sheet-name}: {column-title-1}, {column-title-2}                                                                                                                                                                                              | Parsing of the named workbook with reference values failed. Please add the missing columns to the workbook and try to re-run the _Reference Values_ step once again.                                                                                                             |

[Back to TOC](#TOC)

## Versioning

The manifest files depend on reference value schema version. Newer versions of the reference value workbooks 
**_overwrite_** the previous manifest file. For traceability the manifest records contain a `data.Source` property. This
property is populated with the folder/workbook file reference and the
`git` commit SHA. With this information it is possible to trace a given reference value record back to its source
workbook, and the GitLab version. A `CommitDate` is added to enable selective updates compared to a milestone reference
date. Example

```json
{
  "Source": "Workbook Published/AliasNameType.1.0.0.xlsx; commit SHA a087c15b.",
  "CommitDate": "2021-05-21T07:16:42+00:00"
}
```

The milestone reference date can be found in the [Manifests/README.md](./Manifests/README.md) as in this example
statement above the main table:

> **Youngest commit date for all manifests: 2021-12-10T07:42:03+00:00 UTC**

[Back to TOC](#TOC)

# Generated Manifests

The generated manifests are summarised in the
[README.md](./Manifests/README.md). Each of the `git` registered reference value types is listed with

* its Source Folder, i.e. `Authoring` or `Published` reflecting the review status
* Value Count
* Commit SHA
* `git` Status (committed or uncommitted changes)
* hyperlink to the workbook
* hyperlink to the loading manifest file (or 'Empty manifest file' if the workbook did not contain values). If the
  manifest is part of a merged manifest
  (cyclic schema dependencies) this is indicated and a link to the merged manifest is provided. The loading sequence
  number is indicated behind the loadable manifest in square brackets. The sequence starts at [0].
* Last Commit Date (UTC)

[Back to TOC](#TOC)
