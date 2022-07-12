<a name="TOC"></a>Table of Contents

[[_TOC_]]

# Reference Data Values

Data Definitions Subcommittee project for the curation of reference data values and generation of loading manifests.

## Directory Structure

The listing below follows the lifecycle of a reference value set. Reference value sets carry the schema name and schema
version, which defines the reference value properties. The version number follows the schema versioning (semantic
versioning).

### Resources Folder

This location holds copies of non-OSDU governed reference values, e.g.,
the [Energistics unit of Measure Standard](Resources/Energistics/EnergisticsUoM.json). The governing authorities get
their separate sub-folders.

### Authoring Folder

The `Authoring` folder hosts the reference value workbooks, which are under construction or curation. Once approved, the
workbooks are transferred to the `Published` folder. **The `Authoring` Folder ought to be empty in the master branch.**
Prior to a merge, the workbooks **_must_** be moved from `Authoring` to `Published`.

### Published Folder

The `Published`folder holds the approved reference value definitions. The workbook file names stay unchanged when they
are moved prior to preparing a merge request.

### ChangeLogs Folder

This folder contains the change documentation organised by OSDU platform milestones, e.g. M7, M9, M10. The entry point
is the [ChangeLogs/README.md](./ChangeLogs/README.md).

[Back to TOC](#TOC)

## Process

### Starting with Authoring

The `schema` repository offers with
[`ErAnalyzer.py -ref_val_workbooks`](https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/-/blob/master/_doc/ErAnalyzer.md#eranalyzerpy)
an option to _Create not yet existing reference value workbooks for reference value types_.

This will place empty workbooks for reference value content in the Authoring folder. The authoring process involving the
relevant OSDU workstreams will typically happen a branch paired with the schema repository,
[see below](#the-sibling-repository-schema).

#### Editing Iterations

1. Make changes to the Authoring workbook.
2. Commit the workbook.
3. Run the [ManifestGenerator](#generation).
4. Re-run
   the [ExampleGenerator](https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/-/blob/master/_doc/Examples.md)
   and [ErAnalyzer](https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/-/blob/master/_doc/ErAnalyzer.md)
   in the schema repository.

### Publishing

1. Move the workbook(s) from Authoring to Published. This **_must_** be done before a working branch is merged into
   master.
2. Commit the move,
3. Run the [ManifestGenerator](#generation).
4. Re-run
   the [ExampleGenerator](https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/-/blob/master/_doc/Examples.md)
   and [ErAnalyzer](https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/-/blob/master/_doc/ErAnalyzer.md)
   in the schema repository.
5. Create the merge request.

### Revision of Published workbooks

For larger revisions, which require a longer process with a parallel branch on the schema repository.

1. Move the workbook from Published to Authoring.
2. Commit the move.
3. Run the [ManifestGenerator](#generation).
4. Re-run
   the [ExampleGenerator](https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/-/blob/master/_doc/Examples.md)
   and [ErAnalyzer](https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/-/blob/master/_doc/ErAnalyzer.md)
   in the schema repository.

When the augmented/revised workbooks are accepted, the revised reference values can be re-published,
see [Publishing](#publishing).

[Back to TOC](#TOC)

## The Sibling Repository `schema`

There is coupling between the schema repository and the reference-values repositories. The schema for reference values
is defined by the schema definitions in the schema repository. Most of the time the reference values are just decorated
names like enumerations. In other cases the schema may express relationships to other reference-value types. Such
relationships are built into the schema.

Reference value type declarations, specifically the OSDU Governance mode, are defined in the schema and then published
into the [type/Type.1.0.0.Manifests](./Manifests/type/Type.1.0.0.Manifests.json) - each time
the [OsduSchemaComposer](https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/-/blob/master/_doc/OsduSchemaComposer.md)
is run. The OsduSchemaComposer also manages interdependencies, which allows the manifest generation to figure out the
ingestion sequence and which types have to be merged due to interdependencies. This resource is made available to the
reference-values repository
as [ReferenceValueTypeDependencies.json](./Manifests/reference-data/ReferenceValueTypeDependencies.json)

The [schema](https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/-/tree/master)
repository contains the Python script `ErAnalyzer.py`, which offers the command line option `-ref_val_workbooks`; with
this option activated and the environment set to
> `REFERENCE_VALUES_REPO=<path-to-the-local-reference-values-repository>`

then new, empty workbooks with the columns required by the schema are generated in the `Authoring` folder. They need to
be added using `git`, of course.

[Back to TOC](#TOC)

### Reference Value Documentation

The [schema documentation](https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/-/blob/master/E-R/README.md)
include the reference values (or at least up to 100 example values) in a tabular form as declared in the manifests
located in [Manifests/reference-data](./Manifests/reference-data) folder. This is to make the schema documentation more
relevant for data architects and developers.

[Back to TOC](#TOC)

# Manifests

This folder keeps the generated reference value records to be loaded during OSDU bootstrapping. The loading can be
performed after the registration of the reference value schemas.

All reference values to be loaded are kept in one JSON file.

* Typically, some deployment specific values have to be replaced prior to loading. Details in the section
  _**Generation**_ [below](#generation).
* The system Storage service size and load limitations may require the contents to be registered in batches. This is the
  responsibility of the ingestion service or the uploader.

[Back to TOC](#TOC)

# Generation

The content is generated by the [ManifestGenerator.py](ManifestGenerator.py)
script.

The options are available via `python ManifestGenerator.py -h`:

```shell
python ManifestGenerator.py -h
usage: ManifestGenerator.py [-h] [-r R] [-force]
                            [-report_community REPORT_COMMUNITY] [-no_manifests]
                            [-no_integrity_tests]

Given Authoring and Published workbooks, create reference value load manifests.

optional arguments:
  -h, --help            show this help message and exit
  -r R                  The reference value type name to parse the workbook(s) and
                        generate the manifest(s) for (comma-separated filenames
                        without extension); no argument: generate all manifests.
  -force                Force the re-generation of manifests, ignoring dates.
  -report_community REPORT_COMMUNITY
                        Analyse the current local manifests for dropped/changed
                        value records against the supplied path to the cloned
                        community repo path.
  -no_manifests         Do not generate manifests, just update the README.md
  -no_integrity_tests   Do not run the referential integrity tests
  ```

Typically, the `ManifestGenerator` is executed at least twice in the editing process:

1. Edit one or more reference value workbooks, e.g., Value1Type.1.0.0.xlsx and Value2Type.1.0.0.xlsx.
2. Run `python ManifestGenerator.py -r "Value1Type.1.0.0.xlsx,Value2Type.1.0.0.xlsx"`
3. If no spelling mistakes or other errors are reported, **_commit_** the changed Excel workbooks.
4. Re-run `python ManifestGenerator.py -r "Value1Type.1.0.0.xlsx,Value2Type.1.0.0.xlsx"`, which will put the correct
   commit SHA into the `Source` properties of any added/updated records. This will also update
   the [Manifests/README.md](./Manifests/README.md) report.
5. If the [Manifests/README.md](./Manifests/README.md)  does not contain any uncommitted workbooks and does not contain
   any manifests in the Missing Governance folder - the commits can be pushed to the branch.

[Back to TOC](#TOC)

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
running the generator the suspicious words and acronyms are reported in
[Resources/osdu-spelling-error-report.txt](Resources/osdu-spelling-error-report.txt); this file is not uploaded to
GitLab. Correct words can be added to the dictionary located
in [Resources/osdu-spelling.dictionary](Resources/osdu-spelling.dictionary). The dictionary is part of the repository.

[Back to TOC](#TOC)

## Integrity Tests

A complete run of the ManifestGenerator includes integrity tests, which uses the loading sequence defined by
[IngestionSequence.json](Manifests/reference-data/IngestionSequence.json):

1. Detect references (relationships) to other reference data types or the same type, which do not (yet) exist. This is
   to prevent record validation errors during ingestion.
2. Detection of duplicate record `id` values.

## Error Codes

The following table lists error messages and their meaning:

| Error message                                                                                                                                                                                                                                                                                                            | Description                                                                                                                                                                                                                                                                      |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Error: {ReferenceValueType} contains unresolved references.<br>Original# {}, valid# {}<br>Scratch manifest: {}                                                                                                                                                                                                           | The referential integrity of the manifest is broken; there are children records, which refer to non-existing parents. The original manifest is not overwritten, a scratch manifest file is generated to assist in finding the bad records.                                       |
| Unresolved Reference(s) in record id {id}:<br>{list of references}'                                                                                                                                                                                                                                                      | A listing of the non-existing record ids.                                                                                                                                                                                                                                        |
| Error: Catalog {ReferenceValueType} member {id} refers to non-existing {id}                                                                                                                                                                                                                                              | Each reference to non-existing external records is reported like this, followed by a summary of unique `id`s, see next row.                                                                                                                                                      |
| Summary of missing record ids: {List}                                                                                                                                                                                                                                                                                    | The referential integrity test found `id`s, which are not found in OSDU reference value manifests.                                                                                                                                                                               |
| Error: missing record id in {ReferenceValueType}                                                                                                                                                                                                                                                                         | Reference value records must have a prescribed `id`, which is found missing.                                                                                                                                                                                                     |
| Error: duplicate record id {RecordId} in {ReferenceValueType}<br>or<br>Error: duplicate id: {recordId}                                                                                                                                                                                                                   | There are redundant or conflicting records in this manifest.                                                                                                                                                                                                                     |
| Warning: one or more reference value workbooks contain uncommitted changes.<br>- Please commit changed workbooks and re-run to update the manifests and report:<br>- >>> `python ManifestGenerator.py -r "<ValueType1.1.0.0.xlsx,ValueType2.1.0.0.xlsx>"`<br>- and commit the updated manifests and Manifests/README.md. | Follow the instructions, commit the workbooks and re-run the ManifestGenerator.                                                                                                                                                                                                  |
| Warning: multiple manifests for same type: {ReferenceValueType}                                                                                                                                                                                                                                                          | Did the governance type change? JSON manifests for the same type are found in different folders.                                                                                                                                                                                 |
| Error (likely): the current workbook {ReferenceValueType} produced less records ({#}) then earlier {#}.                                                                                                                                                                                                                  | This is often a symptom of a workbook augmentation conflict - the reference value workbook was edited in a local branch but the master branch received augmentations with more values. Git does not merge Excel files. This calls for a detailed investigation and manual merge. |

[Back to TOC](#TOC)

## Versioning

The manifest files depend on reference value schema version. Newer versions of the reference value workbooks **_
overwrite_** the previous manifest file. For traceability the manifest records contain a `data.Source` property. This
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

[Back to TOC](#TOC)

# Generated Manifests

The generated manifests are summarised in the
[README.md](Manifests/README.md). Each of the `git` registered reference value types is listed with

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

# Set-up for ManifestGenerator.py

It is recommended to use virtual environments, for help to set up, please refer
to [this resource](https://uoa-eresearch.github.io/eresearch-cookbook/recipe/2014/11/26/python-virtual-env/).

## Virtual Environments

When the current working directory is this repo, a virtual environment is created by

```
virtualenv venv
```

where `venv` is the directory name.

## Activation in a shell

### Activate for Mac OS / Linux:

```shell
source venv/bin/activate
```

### Activate for Windows

```shell
venv\Scripts\activate
```

## Dependencies

Install the dependencies:

```shell
pip install -r requirements.txt
```

The code has been developed based on Python 3.7 but is known to run also on Python 3.9.

[Back to TOC](#TOC)
