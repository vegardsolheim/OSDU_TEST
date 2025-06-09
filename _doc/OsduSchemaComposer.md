<a name="TOC"></a>

[[_TOC_]]

# Prerequisites

Before running the `OsduSchemaComposer.py`, please make sure that the runtime environment is complete and all
prerequisites are satisfied. Details are listed in [this section of the main README.md](./README.md#installation-environment) with important guides about
* [**Python**](./README.md#python) to run the script
  * To run the OsduSchemaComposer from the commandline, it is advised to use a [virtual environment](./README.md#virtualenv-and-requirementstxt).
* [**git**](./README.md#git) (a distributed version control system required to connect to the OSDU GitLab remote server(s)).
* [**Java**](./README.md#java) to run Java packages contained in Java archives, invoked by the OsduSchemaComposer.
  * The installation of [GraphViz](./README.md#graphviz) is needed in addition to produce the E-R diagram graphics.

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
  mirror is set up) The variable to set is: `COMMUNITY_SCHEMA_REPO`

These goals are achieved by running the [OsduSchemaComposer.py](../OsduSchemaComposer.py) 
script. 

Prior to the first execution, it is important to carry out the setup described in the [README.md](README.md). 
Make sure the virtual environment is activated (see [2. Parse Proposals, Compose Schemas, Create Examples, Update Documentation](README.md#2-parse-proposals-compose-schemas-create-examples-update-documentation)) 

Back to the [TOC](#TOC)

# Launching OsduSchemaComposer -app

The script depends on having a local clone of the 
[Community GitLab repository 'data-definitions'](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master) 
available. This is required for proper change computation, where the published last milestone state is used as 
reference. 

## Cloning Community `data-definitions`

The simplest clone command (without embedded authorization) for the community repo (see also [README](./README.md#connections-to-other-repositories)) is:

```shell
git clone https://community.opengroup.org/osdu/data/data-definitions.git community_mirror
cd community_mirror
git fetch
```

The name `community_mirror` is optional and determines the folder name of the clone. By default, it is the same as the
remote repo name, i.e., `data-definitions`. This command takes quite a while to complete because many files need to be
downloaded the first time.

Further git interactions require privileged access (e.g., via a personal access token). The local clone can be connected to the remote repository by this command:

```shell
git remote set-url origin https://<username>:<personal-access-token>@https://community.opengroup.org/osdu/data/data-definitions.git
```

The launch command is (running from the directory of the local member GitLab clone:

```shell
python OsduSchemaComposer.py -app
```

When the program is launched the first time, one 'path' is requested by opening a directory selector:
* Specify the location of the local copy of the [community mirror repository](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master), 
  which is used to compute the changes against.

![OsduSchemaComposer App-Window](_illustrations/OsduSchemaComposer-AppWindow.png)

The top section shows the active branch in the local schema repository. Below the path to a local clone of the 
[OSDU community data definition repo](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master) is
shown. First time this is unset and shows **None** —
please [clone the community repo](#cloning-community-data-definitions) and select the local path; if this is not
defined, it will be impossible to protect already published schemas and keep the overview when schemas were published.

Settings are persisted in a local file `.PairedRepositories.json`, which is ignored by git. 

## On Checking out Branches

**_Note:_**
Changing the local branch may fail due to uncommitted changes in the branch. This can only be repaired manually by rolling back, committing or
shelving the uncommitted changes.

**_Note:_**
On Windows it has been reported that open Excel workbooks, which are modified in a local branch, may prevent rollback or
branch updates. It is therefore strongly recommended to **_close all workbooks in Excel_** prior to checking out branches.

Back to the [TOC](#TOC)

## Controls

The next controls are checkboxes regarding the proposal parsing, example record and reference-value processing:

### 1. Schema Parsing Controls

1. **Re-parse Proposal Workbooks** -
    1. checked means **_all_** workbooks are parsed for schema generation. This option is generally slow and not
       required
       during normal operation.
    2. unchecked means **_only uncommitted workbooks_** are parsed. If a proposal was committed before the schema
       generation was started, the checked option will make sure that the committed workbooks is re-parsed.
    3. This option also forces a thorough testing of **all** schema upgrade resources. 

2. **Proposal parsing is speculative**
    1. checked means that proposed properties with status Pending or blank (=unreviewed) are included in the schema
       definition.
    2. unchecked means only **_Accepted_** properties are included in the schema definition.

### 2. Example Controls

3. **Validate WorkedExamples**
    1. If checked, validate all JSON records against the schema kind.
    2. Report any record properties, which are not declared in the schema.
4. **Create auto-generated examples**
    1. If checked create auto-generated example JSON records filling in values with default/dummy values unless examples
       are specified by the schema.
    2. Given the `x-osdu-frame-of-reference` settings, populate the `meta[]` block with example unit declarations,
       usually using the SI base unit.
    3. Validate the generated records against the schema indicated in the `kind`.
    4. Report any record properties, which are not declared in the schema.

### 3. Reference Values Controls

5. **Re-parse Reference Value Workbooks**
    1. If checked, all reference value workbooks are re-parsed, otherwise, only changed workbooks are parsed.
    2. The local cache of PPDM curated reference value workbooks is emptied (required if, e.g., governance or
       descriptions change and patch versions are required).
6. **Run Integrity Tests on Reference Value Manifests**
    1. If checked, run integrity tests on all records in all manifests. This includes checking that no list refers to
       not-yet-existing records, duplicate record ids and checking the manifests against the schema kinds.

### 4. Documentation Controls

7. **Skip E-R diagram generation**
    1. If checked, the entire generation of E-R diagrams (plantuml) is skipped.
    2. This option should not be checked if new schemas are added or relationships of existing schemas are changed: This
       will impact also diagrams of schemas not changed in this milestone.
8. **Only md new in milestone**
    1. If checked, only markdown pages for new schemas in a given milestone (not yet existing in the community mirror
       site). **Use with care - for incremental schema versions it is required to run unchecked at least once to create
       and link to the migration pages.**
    2. If checked, this option also skips thorough testing of schema upgrade resources, which are not new in this
       milestone.

Back to the [TOC](#TOC)

## Schema Generation Phases

There are 6 phases, which can be enabled or disabled individually by checkboxes.

### 1. Run Schema Generation

is a button, which starts the processing. If the checkbox next to the button is

1. **enabled**, the proposal workbooks are parsed and converted to JSON schemas or schema fragments. Serious errors cause
   the generation to stop. After fixing the root cause of the error, the Run Schema Generation can be restarted.
   Suspected spelling errors are reported, but also saved
   in [`osdu-spelling-error-report.txt`](../osdu-spelling-error-report.txt).
   This file excluded from `git`.
2. **disabled**, the schema generation is skipped (to be used when Worked Examples are created/worked on).

The schema generation is further influenced by the [schema parsing controls](#1-schema-parsing-controls). 

### 2. Reference Values

If the checkbox next to the label is

1. **enabled**, then the [controls](#3-reference-values-controls) determine whether only changed or all workbooks are
   parsed, converted into manifests, and whether an integrity test is executed.<br>
   In any case, if a valid local community repo clone is specified, the current reference values are checked for
   changes. The script reports reference value types with dropped values as warning. Details about added and changed
   values are available in [ChangeDetails.json](../ReferenceValues/CompareToArea/ChangeDetails.json) (this file is not part of the git repository).
2. **disabled**, then no manifests are updated or tested.

Note that [additional controls](#3-reference-values-controls) can invoke thorough re-generation and integrity tests
validating that the sequence of reference values is ordered such that no references to reference-data records are made,
which are not 'added' earlier in the manifests.

Spelling errors in codes, names and descriptions are reported, but also saved
in [`osdu-spelling-error-report.txt`](../osdu-spelling-error-report.txt).

### 3. Examples

If the checkbox next to the label is

1. **enabled**, then the worked examples are validated against the schema defined in the `kind` and the auto-generated
   examples are produced. Detailed documentation in [Examples.md](Examples.md), which can also be run from the command
   line.
2. **disabled**, then the example validation/creation is skipped. This is useful in the early phases of the schema
   proposal work.

Two additional [checkboxes](#2-example-controls) control whether to

* Validate WorkedExamples
* Create auto-generated examples

If both options are selected all auto-generated examples are re-created, otherwise auto-generated examples are only
created for new schemas, which have not been published to the OSDU mirror site (new schemas for the current milestone).

### 4. Documentation

If the checkbox next to the label is

1. **enabled**, then the individual schema documentation pages, the links to examples, worked examples and migration
   guides are updated.<br>
   Missing entity-domain associations are reported as warning.
2. **disabled**, then this step is skipped.

Note that the [**_Documentation Controls_**](#4-documentation-controls) have an impact on the speed of the process,
i.e., if one is sure that the relationships haven't changed then certain steps may be skipped (e.g., E-R diagram 
updates).

### 5. Guides/JSON Injection

If the checkbox next to the label is

1. **enabled**, then the Schema Usage Guide is updated (potentially renumbering chapters), the glossary is re-built and
   JSON schema or record fragments are inserted from example records (which have been validated(!) in step 2).
2. **disabled**, then this step is skipped (This is appropriate if no changes occur in the examples or Usage Guide).

### 6. Schema Upgrades

1. If the checkbox is **enabled** then
    1. default schema upgrade resources are created if they do not exist (JOLT instructions to change the record kind to
       the next version). Manually overwritten JOLT instructions are kept;
    2. the schema update resources are tested and the resulting upgraded record is validated against the (new) schema.
    3. Reference-value look-up tables are created for lists, which contain deprecated values and superseded values.
2. If **disabled**, then this step is skipped.

---

Errors and warnings are written to the terminal. Error and warning _summaries_ are written into the Error and Warning
Messages area. Schema validation failures are typically generating a large output. When such errors occur, it is best to
run `python Examples.py -v <file-to-validate.json>`.

Back to the [TOC](#TOC)

## Logging

There are lots of details being written to the console — for detailed progress. Generally, these can be ignored. In
cases, where malfunctions or bugs are suspected, it may be useful to capture them, e.g., by piping them to a file.

Important messages are recorded in the Error and Warning Messages section. The **Save...** button lets you write the
contents to a text file for further inspection. The scrollable text field can be cleared if desired.

Should an unhandled crash occur, the processing gets interrupted and a traceback will be recorded, indicating the type
of the error and where it occurred. Such errors should be recorded by **Save...** and submitted as OSDU issues with
Label `DD::Script Issues`.

Back to the [TOC](#TOC)

# Menubar 

## Functions

![OsduSchemaComposer App Functions](_illustrations/OsduSchemaComposer-Functions.png)

1. **Report Orphan Types** <br>
   This function lists all types, which are not referred to by any other type. For reference-data types, this is
   considered an error. OSDU should not ship unused reference value types.
2. **Analyse and report reference values schemas/workbooks/manifests** <br>
   Report types, which do not have schema and workbook and manifest. Also report duplicate workbook and manifest files 
   (Authoring/Published or FIXED/OPEN/LOCAL/Missing).
3. **Validate Internal Links** <br>
   This function scans all markdown documents and looks for relative links (inside the repository), including internal
   header references. Broken links are reported.
4. **Validate External Links (takes a long time)** <br>
   This time external urls are attempted to be loaded. This is a slow process and, unfortunately, it also reports errors
   on links to member GitLab urls, which require 2-factor-authentication to open as errors. Nevertheless, it is
   indicated to run this function to avoid users getting 404.
5. **Domain Update: augment Entity - Domain Association CSV and update Domain pages** <br>
   Add new entities to the entity to domain association CSV (`_doc/_Domain/Domains-and-datatypes-Registry.csv.csv`). 
   Please follow the instructions in [_doc/Domain/README.md](./_Domain/README.md); update the Domain pages.
---
6. **Create Reference Values workbooks for new reference-data schemas** <br>
   This will create OSDU style reference value workbooks in the related reference-values repository (Authoring) in the
   case a new reference-data type has been added. No action if no new schemas were created.
---
7. **Report active entities (non-deprecated)** <br>
   This is useful for creating an external inventory, e.g., the assignment of all entity types to domains. The list is
   ordered by group-type and sorted alphabetically. Output into the Error and Warning Messages text field, which can be
   saved to a file.
8. **Report all superseded entities** <br>
   This lists all deprecated kinds, alphabetically sorted. Output into the Error and Warning Messages text field, which
   can be saved to a file.
9. **Update PreferredSchemaVersions.1 with defaults** <br>
   Create default content for osdu:wks:reference-data--PreferredSchemaVersions:1 with preferred (latest), maximum 
   (latest) and minimum schema version numbers. This LOCAL reference value list can be used 
   1. by platform operators to control the desired schema versions (augment/update) and 
   2. by applications and data loaders, which schema version (=`kind`) to create records with (read).
10. **Update AllReferenceValues.xlsx and AllEntitiesProperties.xlsx** <br>
    Update the content for the AllReferenceValues.xlsx and AllEntitiesProperties.xlsx as per current active (=not
    deprecated) schema properties and reference values.
11. **Rework WorkedExample JSON and markdown using superseded entities** <br>
    This function replaces references to older schema versions with the latest schema version available. This changes
    kind values and hyperlinks to mark-down documentation in worked examples. Carefully review the changed files after
    use to make sure that no references were incorrectly changed.
---
12. **Create Bootstrap Resources** <br>
    Create the Schema Service bootstrap resources in ./SchemaRegistrationResources/shared-schemas/osdu (not committed to
    git in the member GitLab but later published as copy into the community GitLab
    [data-definitions/SchemaRegistrationResources/shared-schemas/osdu](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu)).
---
13. **Prepare Milestone Publishing** <br>
    Prepare the Milestone Publishing - switch to master, generate, commit to Community mirror branch. <br>
    **This is only intended to be run at the end of a milestone. — It requires developer privileges on public OSDU
    community repositories.**.<br>
    Details are explained in the dedicated **[MilestonePublishProcedure](./MilestonePublishProcedure.md)**.

Back to the [TOC](#TOC)

## Proposals

![](_illustrations/OsduSchemaComposer-Proposals.png)

1. **Create new proposal** <br>
   Opens a dialog, which allows specifying the group-type and the EntityName with semantic version (like
   EntityName.1.2.3). <br>
   ![CreateProposal](_illustrations/OsduSchemaComposer-CreateProposal.png)<br>
   On OK, a new proposal is created in the group-type sub-folder. **The proposal .xlsx must be saved** before it can be
   subjected to schema generation.
2. **Create new version proposal from an existing schema** <br>
   Opens a dialog, which allows specifying the existing base group-type and EntityType name, including semantic version,
   as well as the incremented semantic version number. <br>
   ![UpgradeProposal](_illustrations/OsduSchemaComposer-UpgradeProposal.png) <br>
   On OK, a new proposal is created in the group-type sub-folder. **The proposal .xlsx must be saved** before it can be
   subjected to schema generation.
---
3. **Delete a work-in-progress proposal/schema** <br>
   During schema work it may become necessary to delete a proposed schema or schema fragment. Since the schema may already be registered with git and a number of derived files been committed, this function offers a consistent clean-up. The delete method is not permitted to be used for published schemas or schema fragments. In such cases the OK button will never become sensitive.  <br> 
   ![DeleteProposal](./_illustrations/OsduSchemaComposer-DeleteProposal.png) <br>
   Errors are indicated with red text colour. In the example, EntityName.1.0.0 does not exist. If the schema osdu:wks:
   reference-data--EntityName:1.0.0 had been published in an earlier milestone, this would also be marked in red text
   colour and the OK button would be disabled. <br>
   A pop-up at the end of the function will provide additional instructions, which need to be followed to complete the
   deletion operation.
4. **Rename a work-in-progress proposal/schema** <br>
   Another convenience method during the schema definition phase is to rename a not yet published, work-in-progress
   proposal workbook and or schemas and documentation.<br>
   ![RenameProposal](./_illustrations/OsduSchemaComposer-RenameProposal.png) <br>
   Errors are indicated with red text colour. In the example, EntityName.1.0.0 does not exist. If the schema
   osdu:wks:reference-data--EntityName:1.0.0 had been published in an earlier milestone, this would also be marked in
   red text colour and the OK button would be disabled. The Rename to Version is not in use, this appearing in default
   colour.<br>
   A pop-up at the end of the function will provide additional instructions, which need to be followed to complete the
   rename operation. There are additional, manual actions required for reference-data group-type entities. 

Back to the [TOC](#TOC)

## Manifest Changes

The function scans all records in all reference value manifests against the community version. For each reference value
list, the changed, added and dropped values are recorded in the file (not committed in GitLab)
´./ReferenceValues/CompareToArea/ChangeDetails.json´

Lists **_should_** be corrected if any values are **_dropped_**. OSDU's policy is to keep all reference value codes and
deprecated them instead, ideally indicating, which code supersedes the deprecated code. Exceptions do exist and are 
automatically recorded in the [Guides/MigrationGuides sub-folders](../Guides/MigrationGuides); values are marked as 
**_Removed_**. 

This function is included in the ordinary [Reference Values](#2-reference-values) generation phase.

## Help

The final item in the menubar is the Help function, which opens the browser with this documentation page.

Back to the [TOC](#TOC)

# Finishing

Finally, add any new entities created in Authoring, Generated, E-R, ReferenceValues, Guides and SchemaUpgradeResources
folders to `git`.

Back to the [TOC](#TOC)

# Command Line Usage

The most common usage is:

```shell script
python OsduSchemaComposer.py -app
```

Historically, a number of other options were available. These options can be reported by `-h`.

```shell script
python OsduSchemaComposer.py -h
usage: OsduSchemaComposer.py [-h] [-app] [-crs_manifest] [-e E] [-speculative] [-force] [-orphans]

Compose complete OSDU compliant production schema(s).

optional arguments:
  -h, --help     show this help message and exit
  -app           Run the OsduComposer via a User Interface.
  -crs_manifest  Merge and order the EpsgManifestGenerator output into the CRS_CT.json manifest.
  -e E           The entity name to compose (must match a file name with the same name); no argument: generate all schemas
  -speculative   Create speculative schema definitions from proposals, independent of review status.
  -force         Force the re-parsing of all proposal workbooks, independent of timestamps.
  -orphans       Report types, which are not referenced by others (potential orphans).
```

## Usage in Context of CRS Catalog Generation

The command line option `-crs_manifest` allows running the OsduSchemaComposer on a clone without connection to a remote
GitLab repository. Generally OsduSchemaComposer requires the connection to a remote git server.

The CRS Catalog manifest generation consists of

1. run `python EpsgManifestGenerator.py` (on path ./ReferenceValues/Resources/IOGP), which augments
    1. ./ReferenceValues/Resources/IOGP/Manifests/reference-data/CoordinateReferenceSystem.1.1.0.json
    2. ./ReferenceValues/Resources/IOGP/Manifests/reference-data/CoordinateTransformation.1.1.0.json
2. run `python OsduSchemaComposer.py -crs_manifest`
    1. copying and merging the results from 1.1 and 1.2 (unchanged records are kept)
    2. merging CRSs and CTs into one file ./ReferenceValues/Manifests/reference-data/LOCAL/CRS_CT.json
    3. ordering such that items referenced by others are first in the array sequence
3. the content in ./ReferenceValues/Manifests/reference-data/LOCAL/CRS_CT.json is ready to be deployed sequentially to
   avoid rejections due to referential integrity errors.

Back to the [TOC](#TOC)

# Environment Variables (only when scripts standalone)

| Environment Variable Name | Description                                                                                                                                      |
|---------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------|
| COMMUNITY_SCHEMA_REPO     | path to a local copy of the [OSDU Community Schema GitLab Repository](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master). |

# Error messages

| Error message                                                                                                                                                                                                                                                                                                   | reason                                                                                                                                                                                                                                                                          |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Error: Proposal workbook does not follow the template.                                                                                                                                                                                                                                                          | The header rows of the proposal spreadsheet could not be read.                                                                                                                                                                                                                  |
| Fatal Error: "{name}" is invalid as entity name, check B2 in {Proposal-Workbook-Name; Sheet Name}                                                                                                                                                                                                               | Abort: The defined entity name in cell B2 of the proposal workbook is invalid, it does not match the required pattern for OSDU kinds (`^[\w\-\.]+$`).                                                                                                                           |
| Essential properties are missing or invalid in the schema {path}                                                                                                                                                                                                                                                | Abort: Any of the following are missing: name, title, description, group-type, derived group-type-folder), entity name not matching required pattern (Proposal cell B2), semantic version numbers.                                                                              |
| Error loading JSON  {path}: {error}.                                                                                                                                                                                                                                                                            | Abort: The schema file contains in valid JSON syntax. The offending file path and the JSON load error is appended to the message.                                                                                                                                               |
| Error: no Type schema found.                                                                                                                                                                                                                                                                                    | Abort: There is no Type entity schema found.                                                                                                                                                                                                                                    |
| Error: relationship pattern for {propertyName} does not resolve: {pattern}                                                                                                                                                                                                                                      | Abort: Relationship 'broken' because the target type identified by the pattern does not resolve to any existing schema.                                                                                                                                                         |
| Error: incorrect schema inclusion reference format: {$ref value}.                                                                                                                                                                                                                                               | Abort: The `$ref`value is malformed. No schema fragment to include is found.                                                                                                                                                                                                    |
| Unexpected schema error: {error}                                                                                                                                                                                                                                                                                | Abort: Expected dictionary key not present; the missing key is reported.                                                                                                                                                                                                        |
| Error: Invalid version {entity} for schema in {path}. {error}                                                                                                                                                                                                                                                   | Abort: version could not be decoded from the file name                                                                                                                                                                                                                          |
| Invalid entity type schema in {path}.                                                                                                                                                                                                                                                                           | Abort: The `$id` is missing or the schema is not a JSON dictionary. The path is given.                                                                                                                                                                                          |
| Error: entities must not exist in multiple folders.                                                                                                                                                                                                                                                             | Abort: An entity with same name is found in different group-type folders.                                                                                                                                                                                                       |
| Error: workbook with unevaluated formulas: open in Excel and save the file.                                                                                                                                                                                                                                     | Abort: the proposal workbook contains unevaluated formulas. To fix, open the workbook in Excel and save it in place. This evaluates the formulas and makes the data parsable.                                                                                                   |
| Error: empty property name.                                                                                                                                                                                                                                                                                     | Abort: a property name is empty or not a string, which is not allowed.                                                                                                                                                                                                          |
| Error: {name} is a reserved name and cannot be used as property name.                                                                                                                                                                                                                                           | Abort: the property name is matching one of the reserved names, e.g., 'VirtualProperties', 'AssociatedIdentities' (defined as `Constants.RESERVED_PROPERTY_NAMES`).                                                                                                             |
| Error: Unable to derive the value type for the array property "{PropertyName}"                                                                                                                                                                                                                                  | In the Proposal workbook row defining the property {PropertyName}, the cell containing the array value type is empty. Most likely the formula copying the value from the original proposal cells is corrupted or missing.                                                       | 
| **Non Fatal Errors or Warnings**                                                                                                                                                                                                                                                                                |                                                                                                                                                                                                                                                                                 |
| Warning: the workbook {path} does not contain the (hidden) {validation} sheet.                                                                                                                                                                                                                                  | The workbook does not contain the required 'Validation' sheet containing the values to validate against.                                                                                                                                                                        |
| Warning {workbook}: no schema version defined for {entity}                                                                                                                                                                                                                                                      | Missing schema version.                                                                                                                                                                                                                                                         |
| Warning {workbook}: this schema version is unexpected: {entity}                                                                                                                                                                                                                                                 | Schema version not as expected.                                                                                                                                                                                                                                                 |
| Failed: {relative-path}:                                                                                                                                                                                                                                                                                        | Dependency chasing failed.                                                                                                                                                                                                                                                      |
| Error: referencing a non existing schema fragment: {dependency}                                                                                                                                                                                                                                                 | Dependency was not found as schema definition.                                                                                                                                                                                                                                  |
| Error: missing or non-string type for entity {}, relation property {}.                                                                                                                                                                                                                                          | Relationships are defined via patterns. The property type must be `string` but isn't defined as such or missing.                                                                                                                                                                |
| Error on entity {entity}, property {property}: target entity {target-entity} is not defined as schema.                                                                                                                                                                                                          | Dependency was not found as schema definition.                                                                                                                                                                                                                                  |
| Warning: no examples matching this pattern: {}'                                                                                                                                                                                                                                                                 | This relationship definition does not refer to a valid entity with an existing schema or enumeration.                                                                                                                                                                           |
| Warning: inconsistent entity name in $id ({id}) and file name ({file}). The generated schema will use the file name derived entity.                                                                                                                                                                             | As explained.                                                                                                                                                                                                                                                                   |
| Warning: inconsistent group name in $id ({id}) and file name({file}). The generated schema will use the file name derived group.                                                                                                                                                                                | As explained.                                                                                                                                                                                                                                                                   |
| Warning: The title property is missing in the schema: {entity}                                                                                                                                                                                                                                                  | Missing title.                                                                                                                                                                                                                                                                  |
| Warning: The entity's description is missing: {entity}                                                                                                                                                                                                                                                          | Missing description.                                                                                                                                                                                                                                                            |
| Error: {entity} in {file-paths}                                                                                                                                                                                                                                                                                 | The same entity name/version exists in multiple group-type folders. This is not recommended.                                                                                                                                                                                    |
| Error: VelocityModeling has "RecordLength" with UOM_via_property, which refers to property "SeismicDomainUoM", which is not found in the schema.                                                                                                                                                                | The `UOM_via_property:SomeOtherProperty` refers to another property with name SomeOtherProperty - but this property is not defined in the schema.                                                                                                                               |
| Warning: VelocityModeling: UOM_via_property reference not same level for "{}" "{}". The normalizer may not support that.                                                                                                                                                                                        | The `UOM_via_property:SomeOtherProperty` _should_ refer to s sibling of the current property. The Normalizer many not know how to navigate to the property. Up to now such complex UnitOfMeasure references have been avoided.                                                  | 
| Error in derived property definition: entity {entity}, derived property {SourcePropertyPath}.                                                                                                                                                                                                                   | The property, which is declared as the source, could not be found.                                                                                                                                                                                                              |
| Error in derived property, mismatching value types: entity {entity}, derived property {PropertyNameAndPath}                                                                                                                                                                                                     | The derived property and the source property use different JSON types.                                                                                                                                                                                                          |  
| Error: {workbook}.xlsx:{ReferencedObjectName} is not in the list of worksheets: {SheetName1, SheetName2}                                                                                                                                                                                                        | A nested schema fragment reference (via pseudo group-type "nested") could not be resolved. A worksheet with that name does not exist.                                                                                                                                           | 
| Error: {workbook}: additional properties in a "oneOf" schema fragment are not permitted.                                                                                                                                                                                                                        | Schema fragments with a `"oneOf"` array can only contain the alternative definitions and not additional properties.                                                                                                                                                             |
| Error: workbook {workbook}; sheet {sheet} missing type for property {property-name}                                                                                                                                                                                                                             | There is no property type defines, which leads to invalid schema definitions.                                                                                                                                                                                                   |
| Error: workbook {workbook}; forgot to set review State in sheet {sheet}?                                                                                                                                                                                                                                        | A sheet did not produce any object properties leading to an empty object. This may be due to missing review state settings.                                                                                                                                                     | 
| Error: could not resolve schema reference {$ref target}                                                                                                                                                                                                                                                         | A `$ref` reference could not be resolved to a file path.                                                                                                                                                                                                                        |
| Warning: Mismatch in name {proposal-workbook}.xlsx versus {schema-name}.json                                                                                                                                                                                                                                    | Warning that the proposal workbook name produces schemas with a different name, which makes it difficult to trace the schemas back to the workbook. Recommended: EntityName.1.2.3 where 1 is major, 2 is minor and 3 is patch version.                                          |
| Warning: Mismatch in group-type/folder {folder} ({proposal-workbook}.xlsx) versus {folder} ({schema-name}.json)                                                                                                                                                                                                 | Warning that the proposal is assigned to one group-type/folder while the produced schema is generated in another group-type/folder. Recommended: The workbook is located in the same folder name as the generated schema.                                                       |
| Warning for {proposal-workbook, sheet}: Incomplete relationship, only one of "Related Object" and "RO Group Type" is populated for {PropertyName}                                                                                                                                                               | Warning - the property may have been intended as a relationship but at the moment it is just a string property because one of the relationship declarators are empty.                                                                                                           |
| Error: record id ending with a dot {{entity-name}} id="{{record-id}}"                                                                                                                                                                                                                                           | A record id with a trailing dot or period ("`.`") is not supported by Azure and should be avoided (since M23).                                                                                                                                                                  |
| Inconsistent group-type in {{group-type}}\{{entity}}.1.0.0.xlsx and Group Type cell: {{cell-group-type}}                                                                                                                                                                                                        | The folder and the main sheet's group-type definition contradict each other.                                                                                                                                                                                                    |
| Error (critical): {{group_type}} {{entity_type}} in cell {{cell}}: {{cell.value}}.                                                                                                                                                                                                                              | The workbook formula to compute the cell value is broken. This is a critical error and must be fixed. Even if the row is marked as "Deferred" or "Rejected" - the errors must be fixed.                                                                                         |
| Error: Creating SchemaToIndexSchema.json failed.                                                                                                                                                                                                                                                                | This resource is dedicated to indexer service consumption. Either the DependencyAndRelationships.json is faulty and/or no `reference-data--ReferenceDataIndexTemplate` schema was found.                                                                                        |
| Error: {{entity-name}} missing type for property cumulative path {{property-name}}                                                                                                                                                                                                                              | The JSON schema property is missing (blank cell in proposal?), the generated schema is invalid.                                                                                                                                                                                 |
| Warning: The Community DD master contains a file {{file-name}}, which is not found in the current working branch.<br>This may be due to a published milestone, which is not merged into the current working branch.                                                                                             | It is best to merge and synchronize the working branch with the latest master branch. The computed differences and changes are likely incorrect and misleading.                                                                                                                 |
| Error: The required column headers in {ReferenceLists.xlsm} could not be found. The PPDM list inventory could not be parsed successfully.                                                                                                                                                                       | The PPDM delivered ReferenceLists.xlsm (or similarly named inventory list shipped via Slack [#wg-data-concepts-ppdm-integration](https://og.enterprise.slack.com/archives/C029F5KJKQQ) does not contain all the header columns required.                                        |
| Error: {ReferenceValueType} contains unresolved references.<br>Original# {}, valid# {}<br>Scratch manifest: {}                                                                                                                                                                                                  | The referential integrity of the manifest is broken; there are children records, which refer to non-existing parents. The original manifest is not overwritten, a scratch manifest file is generated to assist in finding the bad records.                                      |
| Unresolved Reference(s) in record id {id}:<br>{list of references}'                                                                                                                                                                                                                                             | A listing of the non-existing record ids.                                                                                                                                                                                                                                       |
| Error: Catalog {ReferenceValueType} member {id} refers to non-existing {id}                                                                                                                                                                                                                                     | Each reference to non-existing external records is reported like this, followed by a summary of unique `id`s, see next row.                                                                                                                                                     |
| Summary of missing record ids: {List}                                                                                                                                                                                                                                                                           | The referential integrity test found `id`s, which are not found in OSDU reference value manifests.                                                                                                                                                                              |
| Error: missing record id in {ReferenceValueType}                                                                                                                                                                                                                                                                | Reference value records must have a prescribed `id`, which is found missing.                                                                                                                                                                                                    |
| Error: duplicate record id {RecordId} in {ReferenceValueType}<br>or<br>Error: duplicate id: {recordId}                                                                                                                                                                                                          | There are redundant or conflicting records in this manifest.                                                                                                                                                                                                                    |
| Warning: one or more reference value workbooks contain uncommitted changes.<br>- Please commit changed workbooks:<br>- AuthoringOrPublished/{ReferenceValueType.1}.xlsx<br>Then check "Reference Values", run "Schema Generation"<br>- and commit the updated manifests and ReferenceValues/Manifests/README.md. | Follow the instructions, commit the workbooks and re-run the required steps in the OsduSchemaComposer.                                                                                                                                                                          |
| Warning: multiple manifests for same type: {ReferenceValueType}                                                                                                                                                                                                                                                 | Did the governance type change? JSON manifests for the same type are found in different folders.                                                                                                                                                                                |
| Error (likely): the current workbook {ReferenceValueType} produced less records ({#}) then earlier {#}.                                                                                                                                                                                                         | This is often a symptom of a workbook augmentation conflict - the reference value workbook was edited in a local branch but the master branch received augmentations with more values. Git does not merge Excel files. This calls for a detailed investigation and manual merge. |
| Warning: Dropped reference values (consider deprecations)<br> {ReferenceValueType}.1, 3 dropped items<br>Details in ReferenceValues/CompareToArea/ChangeDetails.json                                                                                                                                            | Warning about dropped reference value records — consider deprecation and supersession, or, add the dropped values to the [ReferenceValues/ChangeLogs/KnownIssues.json](../ReferenceValues/ChangeLogs/KnownIssues.json).                                                         |
| Error: Missing mandatory columns in workbook {workbook-name} sheet {sheet-name}: {column-title-1}, {column-title-2}                                                                                                                                                                                             | Parsing of the named workbook with reference values failed. Please add the missing columns to the workbook and try to re-run the _Reference Values_ step once again.                                                                                                            |
| Error: incorrect superseding kind format: "{incorrect-kind}" with "{new-kind}"; please use an exact, existing kind. | The 'Superseding Kind' value must be in kind format, i.e., osdu:wks:group-type--EntityName:1.2.3                                                                                                                                                                                |

Back to the [TOC](#TOC)

# Schema Composition Sequence

This sequence diagram is describing just the initial step of the schema generation.

![Successful sequence diagram for the script](_illustrations/OsduSchemaComposer.png) 
 
Back to the [TOC](#TOC)
