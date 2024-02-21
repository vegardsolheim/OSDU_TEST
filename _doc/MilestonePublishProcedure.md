<a name="TOC"></a>

[[_TOC_]]

# Milestone Instructions

Publish a Data Definitions Milestone 

## 1. Create a Schema service issue (Community GitLab, Schema Service)

The Schema service repository is located at https://community.opengroup.org/osdu/platform/system/schema-service/-/tree/master.

1. The standard title for the issue is `OSDU-DD-Delivery-M{{n}} (v0.{{n+3}}.0)`, where n is the milestone number (example for M22: `OSDU-DD-Delivery-M22 (v0.25.0`)). Create the issue here, by pressing New issue (top right).
    1. The issue description is standard "`- [ ] Update to the M{{n}} deliverables from OSDU Data Definitions`", which is checked, when the resources are pushed to the branch.
2. Once created, "Create merge request" on the issue page.

[Back to TOC](#TOC)

## 2. Create a data-definitions Community Mirror issue (Community GitLab)

The Data Definitions community mirror repository is located at https://community.opengroup.org/osdu/data/data-definitions.

1. The standard title for the issue is `Publish DD M{{n}} v0.{{n+3}}.0` where n is the milestone number (example for M22: `Publish DD M22 v0.25.0`). Create the issue here, by pressing New issue (top right).
    1. The issue description is "`- [ ] publish the M{{n}} content delivered by OSDU Data Definition`", which is checked, when the resources are pushed to the branch.
2. Once created, "Create merge request" on the issue page.

[Back to TOC](#TOC)

## 3. Preparations (Member GitLab)

The member GitLab is located at https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/-/tree/master.

Typically, after the latest schema/reference value list change, create and checkout a new branch from master:

1. In the OsduSchemaComposer, run Functions → Update PreferredSchemaVersions.1.0.0 with defaults. This updates the
   reference value list osdu:wks:reference-data—PreferredSchemaVersions:1.0.0 - setting all to the latest version.
    1. commit this workbook and
    2. re-generate Reference Values and Documentation; add potentially new files
    3. commit/push
    4. merge with master branch
2. Checkout master branch (**_but don't commit the changes_**)
    1. Run OsduSchemaComposer Run Schema Generation,  full suite. 
       1. documentation pages refer to absolute URLs to the proposal workbooks on the member GitLab.
       2. The links to proposal workbooks are changed to absolute URLs to the Member GitLab (instead of relative file paths).
       3. The links to schema deployment resources SchemaRegistrationResources are changed to relative file paths.
       4. The latest `E-R/_ChangeReports/ChangeReport-yyyy-mm-dd.md` is updated with the commit SHA and the committer.
          Use the commit SHA in the commit descriptions to the Schema service and data-definitions community repo; example for M23.0:<br>
          > |Reference Information|Community Repository|Branch|
          > |----|----|----|
          > |Repository|url: [https://community.opengroup.org/osdu/data/data-definitions.git](https://community.opengroup.org/osdu/data/data-definitions.git)|Data Definitions : master</br>url: [https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema.git](https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema.git)|
          > |Last updated|2023-11-24 19:11:02+00:00|2024-02-02 13:51:20+00:00|
          > |Last changed by|Thomas Gehrmann [slb]|Thomas Gehrmann [slb]|
          > |Commit SHA|45bc5bea03e7c15b0afa71f7ab635bc141e05974|7fbdebb7ffcfb7afdd9d98d1d20ac13fde182fb6|
    2. Clear the folder/sub-folders in the local schema repo `./SchemaRegistrationResources` .
    3. In the OsduSchemaComposer run Functions → Create Bootstrap Resources. This updates the bootstrap resources needed for
       updating the Schema service.
    4. After this the repo content is ready to be published.

[Back to TOC](#TOC)

## 4. Copy to Schema Service Bootstrap Resources

It is important to execute this step before publishing the full schema definition (step 5.) because the incremental
schema registration resources need to be computed against the latest published milestone. The target location in the 
Schema Service repo ([repository URL](https://community.opengroup.org/osdu/platform/system/schema-service)) is 
[this folder](https://community.opengroup.org/osdu/platform/system/schema-service/-/tree/master/deployments/shared-schemas): 

1. Checkout the branch created in step 1.
2. Copy from the schema repo ./SchemaRegistrationResources/shared-schemas/osdu to the Schema service repo
   ./deployments/shared-schemas and select ‘overwrite all’.
    1. The majority of files should stay unchanged, only schemas previously in DEVELOPMENT can be overwritten/changed. 
    2. The complete load sequence ./deployments/shared-schemas/osdu/load_sequence.1.0.0.json is changed.
    3. Add the new files to the repository (new schemas and one new incremental load sequence).
3. Commit and push.
4. Create a Merge request for the Schema Service branch. Note that the build is immediately failing on the branch - a
   trusted branch has to be created by a privileged role.
5. Notify reviewers. 

[Back to TOC](#TOC)

## 5. Copy to Community data-definitions Repo

Always copy from the member GitLab schema repo to the community data-definitions repo.
It is good practice to chunk the copy operations in multiple commits. I use the following commit descriptions:

`<item>: M{{n}} DD schema repo commit {{commit-SHA}}` 

with item of the list below, `{{n}}` as milestone number and `{{commit-SHA}}` from the member GitLab schema repo, see
above. This lets us refer back to the exact state of the schema repo source. The list of items with schema repo folders
in parentheses, target same relative location:

1. "Schema Registration Resources" (`SchemaRegistrationResources`)
2. "Authoring schemas" (`Authoring` )
3. "Generated schemas" (`Generated`)
4. "Examples, WorkedExamples" (`Examples`)
5. "E-R and Documentation" (`E-R`)
6. More selective copy for "Reference Data" <br>**Note:** _from M23.1 v0.26.1 on only the major version is encoded in the
   reference value workbooks and manifests. It is important to remove stale files, which are not/no longer in used. This
   can happen when reference value lists are taken over by PPDM. Then such reference value lists become downloadable
   from PPDM and are no longer kept with OSDU. This requires manual file removal._
    1. `ReferenceValues/Authoring` 
    2. `ReferenceValues/ChangeLogs` 
    3. `ReferenceValues/Manifests` 
    4. `ReferenceValues/Published` 
    5. in `ReferenceValues/Resources`  only the ReferenceValues/Resources/IOGP/OSDU/CRS_CT_EBCRS_list_OSDU.xlsx if it was
       changed

For pushing it is required to use this command:

```shell
git push -o ignoreSecrets 
```

Reason: there are example checksums in the JSON files, which are mistaken as secrets - there are no secrets in the schemas, examples or documentation.

[Back to TOC](#TOC)

## 6. Merge the milestone branch (Community GitLab)

* Merge the milestone branch into master.
* Create a new Tag v0.{{n+3}}.0 with n as milestone number, e.g. M22 has tag v0.25.0.

[Back to TOC](#TOC)

## 7. Rollback all changes on Member GitLab master

Roll back all changes made in [step 3 above](#3-preparations-member-gitlab). The master branch should never be
manipulated directly and should not contain explicit links to itself or relative links to content only deployed on the
Community GitLab.

[Back to TOC](#TOC)

## 8. Prepare the Schema Repository (Member GitLab)

1. Create a new housekeeping issue on the Member GitLab to prepare the next milestone. 
2. Create a new branch.
3. On the local clone of the Community GitLab data-definitions mirror, run the command<br>
   ```shell
   {{path-to-the-local-clone-of-the-community-mirror}}> git fetch
   remote: Enumerating objects: 59, done.
   remote: Counting objects: 100% (59/59), done.
   remote: Compressing objects: 100% (11/11), done.
   remote: Total 59 (delta 48), reused 59 (delta 48), pack-reused 0
   Unpacking objects: 100% (59/59), 172.92 KiB | 93.00 KiB/s, done.
   From https://community.opengroup.org/osdu/data/data-definitions
      d15e9e3e..8bc00d44  69-publish-dd-m23-0-v0-26-0 -> origin/69-publish-dd-m23-0-v0-26-0
    * [new tag]           v0.26.0    -> v0.26.0
   ```
   <br>This command takes a while to complete - depending on the total changes to the Community GitLab repository.
4. Launch the OsduSchemaComposer - The new tag, see [step 6.](#6-merge-the-milestone-branch-community-gitlab) will be
   detected and a decision is to be made about the next milestone:
    * Will it be an incremental milestone, then select **_Incremental Milestone_**
     > | ![NewIncrementalMilestone](./_illustrations/NewIncrementalMilestone.png) |
     > |:------------------------------------------------------------------------:|
     > |           Incremental Next Milestone<br>Example: M23.1 v0.26.1           |
   * Was the just published milestone a Platform-synchronized milestone, then the milestone number needs to be 
     incremented. Select **_Platform Milestone_**
     > | ![NewPlatformMilestone](./_illustrations/NewPlatformMilestone.png) |
     > |:------------------------------------------------------------------:|
     > |          New Platform Milestone<br>Example: M24.0 v0.27.0          |
   * In both cases, the decision is recorded in the local repository configuration
     [_doc/_MilestoneSettings.json](_MilestoneSettings.json). Should the decision have to be changed after the fact, the
     doc/_MilestoneSettings.json file can be deleted. This will force a new milestone type decision.
5. Run Schema Generation, Reference Value, Documentation 'checked', which creates the new folders and README documents.
6. Commit and push the changes 
7. Create a Merge request for the branch created in 2. and merge the changes into the master branch.
8. The repository is ready for the next milestone work.
9. Other active branches should be treated by merging the updated master branch into the working branches. In case of
   conflicts, the master branch version should be accepted/preferred. There are a number of regenerated files, which
   will be updated correctly after the next full re-run of the Schema Generation.

[Back to TOC](#TOC)


