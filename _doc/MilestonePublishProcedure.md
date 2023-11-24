# Milestone Instructions

Publish a Data Definitions Milestone 

## 1. Create a Schema service issue 

1. The standard title for the issue is `OSDU-DD-Delivery-M{{n}} (v0.{{n+3}}.0)`, where n is the milestone number (example for M22: `OSDU-DD-Delivery-M22 (v0.25.0`)). Create the issue here, by pressing New issue (top right).
    1. The issue description is standard "`- [ ] Update to the M{{n}} deliverables from OSDU Data Definitions`", which is checked, when the resources are pushed to the branch.
2. Once created, "Create merge request" on the issue page.

## 2. Create a data-definitions community mirror issue

1. The standard title for the issue is `Publish DD M{{n}} v0.{{n+3}}.0` where n is the milestone number (example for M22: `Publish DD M22 v0.25.0`). Create the issue here, by pressing New issue (top right).
    1. The issue description is "`- [ ] publish the M{{n}} content delivered by OSDU Data Definition`", which is checked, when the resources are pushed to the branch.
2. Once created, "Create merge request" on the issue page.

## 3. Preparations

Typically, after the latest schema/reference value list change, create and checkout a new branch from master:

1. In the OsduSchemaComposer, run Functions → Update PreferredSchemaVersions.1.0.0 with defaults. This updates the reference value list osdu:wks:reference-data—PreferredSchemaVersions:1.0.0 - setting all to the latest version.
    1. commit this workbook and
    2. re-generate Reference Values and Documentation; add potentially new files
    3. commit/push
    4. merge with master branch
2. Checkout master branch
    1. Run OsduSchemaComposer Run Schema Generation,  full suite. 
        1. documentation pages refer to absolute URLs to the proposal workbooks on the member GitLab.
        2. The latest `E-R/_ChangeReports/ChangeReport-yyyy-mm-dd.md` is updated with the commit SHA and the committer. Use the commit SHA in the commit descriptions to the Schema service and data-definitions community repo.
    2. After this the repo content is ready to be published.
3. Clear the folder/sub-folders in the local schema repo `./SchemaRegistrationResources` .
4. In the OsduSchemaComposer run Functions → Create Bootstrap Resources. This updates the bootstrap resources needed for updating the Schema service.

## 4. Copy Schema Service Bootstrap Resources

It is important to execute this step before publishing the full schema definition (step 5.) because the incremental schema registration resources need to be computed against the latest published milestone.

1. Checkout the branch created in step 1.
2. Copy from the schema repo ./SchemaRegistrationResources/shared-schemas/osdu to the Schema service repo ./deployments/shared-schemas and select ‘overwrite all’.
    1. The majority of files should stay unchanged, only schemas previously in DEVELOPMENT can be overwritten/changed. 
    2. The complete load sequence ./deployments/shared-schemas/osdu/load_sequence.1.0.0.json is changed.
    3. Add the new files to the repository (new schemas and one new incremental load sequence).
3. Commit and push.
4. Create a Merge request for the Schema Service branch. Note that the build is immediately failing on the branch - a trusted branch has to be created by a privileged role.
5. Notify reviewers.

## 5. Copy to community data-definitions Repo

Always copy from the member GitLab schema repo to the community data-definitions repo.
It is good practice to chunk the copy operations in multiple commits. I use the following commit descriptions:

`<item>: M{{n}} DD schema repo commit {{commit-SHA}}` 

with item of the list below, `{{n}}` as milestone number and `{{commit-SHA}}` from the member GitLab schema repo, see above. This let’s us refer back to the exact state of the schema repo source.
The list of items with schema repo folders in parentheses, target same relative location:

1. "Schema Registration Resources" (`SchemaRegistrationResources`)
2. "Authoring schemas" (`Authoring` )
3. "Generated schemas" (`Generated`)
4. "Examples, WorkedExamples" (`Examples`)
5. "E-R and Documentation" (`E-R`)
6. More selective copy for "Reference Data"
    1. `ReferenceValues/Authoring` 
    2. `ReferenceValues/ChangeLogs` 
    3. `ReferenceValues/Manifests` 
    4. `ReferenceValues/Published` 
    5. in `ReferenceValues/Resources`  only the ReferenceValues/Resources/IOGP/OSDU/CRS_CT_EBCRS_list_OSDU.xlsx if it was changed

For pushing it is required to use this command:

```shell
git push -o ignoreSecrets 
```

Reason: there are example checksums in the JSON files, which are mistaken as secrets - there are no secrets in the schemas, examples or documentation.

## 6. Merge the milestone branch

* Merge the branch into master.
* Create a new Tag v0.{{n+3}}.0 with n as milestone number, e.g. M22 has tag v0.25.0.

