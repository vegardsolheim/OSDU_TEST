<a name="TOC"></a>

[[_TOC_]]

# Preparations (Member GitLab)

The member GitLab is located at https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/-/tree/master.

Typically, after the latest schema/reference value list change, create and checkout a new branch from master:

1. Prepare a thorough re-generation (as it would be enforced during the milestone generation).
   1. Enable the 'Re-parse ProposalWorkbooks' checkbox.
   2. Disable the 'Proposal parsing is speculative' checkbox; this will remove any Pending properties (review mistakes).
      Re-creating the schemas should not cause any schemas to change under [Authoring](../Authoring)
      and [Generated](../Generated) folders.
   3. Enable 'Validate WorkedExamples' and 'Create auto-generated examples' checkboxes.
   4. Enable 'Run Integrity Tests on Reference Value Manifests'
   5. Disable 'Skip E-R diagram' and 'Only md new in milestone' checkboxes
   6. Enable all 6 Generation steps
      1. Run Schema Generation
      2. Reference Values
      3. Examples
      4. Documentation
      5. Guides/JSON Injection
      6. Schema Upgrades
   7. There should be no Errors or warnings. If there are, address them and re-run step 6. 
2. Are all master-data and work-product-component entities included in the domain assignment?
   1. During the Schema Generation, no reports like this should occur:<br>
      Warning: Missing Domain Assignment in __doc/_Domain/Domains-and-datatypes-Registry.csv for...
   2. In such cases, please review the [procedure to complete the domain assignment](./_Domain/README.md).
   3. Commit the changed resources.
3. In the OsduSchemaComposer, run
    1. Functions → Update AllReferenceValues.xlsx and AllEntitiesProperties.xlsx.
    2. Functions → Update PreferredSchemaVersions.1 with defaults. This updates the
       reference value list manifest for osdu:wks:reference-data—PreferredSchemaVersions:1.0.0 - setting all records to
       the latest version.
    3. If any of the workbooks
       [AllEntitiesProperties.xlsx](../E-R/AllEntitiesProperties.xlsx), [AllReferenceValues.xlsx](../ReferenceValues/Manifests/AllReferenceValues.xlsx)
       and [PreferredSchemaVersions.1.xlsx](../ReferenceValues/Authoring/PreferredSchemaVersion.1.xlsx) changed, commit
       them and
    4. using OsduSchemaComposer.py, re-generate Reference Values and Documentation; add potentially new files
    5. commit/push
    6. merge with master branch
4. All worked examples and Schema Usage Guide should refer to the highest schema version for any entities.
    1. Invoke Functions &rarr; Rework WorkedExample JSON and markdown using superseded entities
       * Check the changed files after running this function to avoid unwanted changes.  
    2. using OsduSchemaComposer.py, re-run the 
       1. Documentation generation step
       2. Guides/JSON Injection
5. Update upgrade resources
    1. This can update resources, which in turn require an update of the reference values. 
    2. If so, repeat
       1. using OsduSchemaComposer.py, re-generate Reference Values and Documentation; add potentially new files
       2. commit/push
       3. merge with master branch

[Back to TOC](#TOC)

# Milestone Instructions

To publish a Data Definitions Milestone, invoke Functions &rarr; Prepare Milestone Publishing. This opens a modal selector:

![LocalGitRepoSelector](./_illustrations/LocalGitRepoSelector.png)

Some controls repeat the basic OsduSchemaComposer settings, others allow the selection of local git repository clones:

|            Button/Label            | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
|:----------------------------------:|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|           Local DD Repo            | The current working repository for the OsduSchemaComposer. This repo is connected to the [Data Definitions Member GitLab](https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema.git).                                                                                                                                                                                                                                                                          |
|       System Schema Service        | The button opens a directory selector; select the location of the Schema Service clone.<br>If this is not available yet, run the following command:<br>`git clone https://community.opengroup.org/osdu/platform/system/schema-service.git <target_dir>`<br>`cd <target_dir>`<br>(when using a personal access token) `git remote set-url origin https://<username>:<personal-access-token>@community.opengroup.org/osdu/platform/system/schema-service.git` <br>`git fetch`            |
|        Community DD Master         | This repo should already be defined in the main OsduSchemaComposer window. It **_must_** be set to the master branch and **_must_** be updated to the latest state of the remote.                                                                                                                                                                                                                                                                                                      |                                                                                                                                                                                                                                                                                                                    |
|   Community DD Milestone Branch    | The button opens a directory selector; select the location of the Schema Service clone.<br>If this is not available yet, run the following command:<br>`git clone https://community.opengroup.org/osdu/data/data-definitions.git <target_dir>`<br>`cd <target_dir>`<br>(when using a personal access token) `git remote set-url origin https://community.opengroup.org/osdu/data/data-definitions.git` <br>`git fetch`                                                                 |
| Create Issue System Schema Service | The button launches the [create 'New Issue'](https://community.opengroup.org/osdu/platform/system/schema-service/-/issues/new) window for the Schema service repo. Issue Title and Issue Description are prepared for copy/paste. <br>Once an issue is created, select "Create merge request" with option "Create branch", which creates a branch associated to the issue, automatically closing the issue on merge.                                                                   |
|     Create Issue Community DD      | The button launches the [create 'New Issue'](https://community.opengroup.org/osdu/data/data-definitions/-/issues/new) window for the Community DD Mirror site. Issue Title and Issue Description are prepared for copy/paste. <br>Once an issue is created, select "Create merge request" with option "Create branch", which creates a branch associated to the issue, automatically closing the issue on merge.                                                                       |

## Local Repository Notes

* Both, the 'System Schema Service' and the 'Community DD Milestone Branch' must refer to locally cloned git
  repositories.
* 'Community DD Milestone Branch' and 'Community DD Master' **_must not_** refer to the same directory.
    * 'Community DD Master' serves as the official reference for earlier milestones.
    * 'Community DD Milestone Branch' will be used to stage the new milestone snapshot.
* The 'System Schema Service' repo uses the 'Community DD Master' SchemaRegistrationResources/shared-schemas/osdu as
  earlier milestone reference (content is the same).

[Back to TOC](#TOC)

## Steps after Repo Selection prior to OK

This will be executed automatically. The last commit of the Local DD Repo is determined as variable {{commit-SHA}} and
used in the subsequent commits to the 'System Schema Service' repo and 'Community DD Milestone Branch' repo.

1. Create a [Schema service issue](https://community.opengroup.org/osdu/platform/system/schema-service/-/issues/new) (
   Community GitLab, Schema Service)
    1. Copy the proposed Title and paste it into the required Title field.
    2. Copy the proposed Description and paste it into the required Description field.
    3. Once created, "Create merge request" on the issue page, "Create branch" as proposed.
2. Create a
   data-definitions [Community Mirror issue](https://community.opengroup.org/osdu/data/data-definitions/-/issues/new) (
   Community GitLab)
    1. Copy the proposed Title and paste it into the required Title field.
    2. Copy the proposed Description and paste it into the required Description field.
    3. Once created, "Create merge request" on the issue page, "Create branch" as proposed.

[Back to TOC](#TOC)

## OK the Local Git Repo selector. 

1. This will start the process (M24.1 is just the Milestone example)
    1. 'System Schema Service'
        1. Activate the selected milestone branch for the 'System Schema Service'.
        2. Synchronize content to `deployments/shared-schemas/osdu`.
        3. Commit 'Schema Registration Resources M24.1 DD schema repo commit {{commit-SHA}}'
    2. 'Community DD Milestone Branch'
        1. Activate the selected milestone branch for the 'Community DD Milestone Branch'.
        2. Checkout 'master' on the 'Local DD Repo'.
            1. If the previously active branch had uncommitted changes, this will fail. Commit or shelve the changes.
        3. The script will preset the checkboxes for full regeneration and
        4. Automatically 'Run Schema Generation'.
        5. If there are changed reference value workbooks, the milestone generation will abort.
            1. In such a case, open a new branch on the working 'Local DD Repo' and re-run 'Run Schema Generation' there
               until no more local changes occur.
            2. Follow the [Preparations (Member GitLab)](#preparations-member-gitlab)
        6. If all succeeds, the synchronisation starts. 7 commits are created:
            1. Schema Registration Resources M24.1 DD schema repo commit {{commit-SHA}}
            2. Authoring Schemas M24.1 DD schema repo commit {{commit-SHA}}
            3. Generated Schemas M24.1 DD schema repo commit {{commit-SHA}}
            4. Examples, WorkedExamples M24.1 DD schema repo commit {{commit-SHA}}
            5. E-R and Documentation M24.1 DD schema repo commit {{commit-SHA}}
            6. Reference Data M24.1 DD schema repo commit {{commit-SHA}}
            7. Usage Guide M24.1 DD schema repo commit {{commit-SHA}}
2. On success
    1. Open the local 'System Schema Service' repo and inspect the changes in the commit compared to the master branch.
       The IDE will typically offer a view of the changed files. Look out for unexpected changes.<br>If all looks great,
       push the commit to the remote Schema Service repository.
    2. Open the local 'Community DD Milestone Branch' repo and inspect the changes in the 6 commits compared to the
       master branch. The IDE will typically offer a view of the changed files. Look out for unexpected changes.
    3. If no suspicious changes are detected, push the local commits to the remote branches. <br>**_Important:_** use a
       terminal/command line window and invoke the following git command:<br>`git push -o ignoreSecrets`.<br>The changes
       may contain strings, which are mistaken as secrets by GitLab.
    4. Create merge requests on the remote repositories
        1. In the
           [System Schema Service branch view](https://community.opengroup.org/osdu/platform/system/schema-service/-/branches)
           find the milestone branch (issue number with branch name) and select the New (merge request) button. Assign
           reviewer(s). **_Notify the Schema Service maintainer to create a trusted branch to test the bootstrapping._**
        2. In the
           [Community DD Mirror branch view](https://community.opengroup.org/osdu/data/data-definitions/-/branches)
           find the milestone branch (issue number with branch name) and select the New (merge request) button. Assign
           reviewer(s).
3. Rollback all changes on Local DD Repo master. The changes should be limited to the E-R folder. This is because the
   Community DD Mirror documentation uses relative links for schema registration resources and absolute URLs for the
   proposal workbooks in the member GitLab. **_Never commit any files directly to the master branch — ever!_**

[Back to TOC](#TOC)

## Merge Milestone branch on Community DD Mirror

When there is confidence that all is ok and the trusted branch build for the System Schema Service succeeded, then the Community DD Mirror merge request can be approved and merged.
* Merge the milestone branch into master.
* Create a new Tag v0.{{n+3}}.0 with n as milestone number, e.g. M22 has tag v0.25.0.

[Back to TOC](#TOC)

## Prepare the Schema Repository (Member GitLab) for the next Milestone

1. Create a new housekeeping issue on the Member GitLab to prepare the next milestone. 
2. Create a new branch.
3. On the local clone of the Community GitLab data-definitions mirror 'Community DD Master', run the command<br>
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
4. Launch the OsduSchemaComposer - The new tag, see [Merge Milestone...](#merge-milestone-branch-on-community-dd-mirror) will be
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

# Milestone Patches

Sometimes schema reviews weren't thorough enough or breaking changes were not recognised in time due to other build
failures obscuring the schema registration tests. In such cases it may become necessary to patch the schema registration
resources and create a new milestone tag on the Community DD Mirror.

First, the schema registration must be patched to become successful.

1. For the schema registration resources to be patched, please change `"status": "DEVELOPMENT"` — this allows to change
   the schema in place as many times as required until the schema service successfully registers the patched schema.
2. Try to narrow in on possible breaking changes, this is easiest done by comparing to the previous schema version.
3. Once the schema registered successfully registered, go back to the schema repo and prepare the official changes
4. Add the kind to be patched to the [Proposals/MilestonePatches.json](../Proposals/MilestonePatches.json) file. This
   will alter the message in the automatically created milestone report in the
   [E-R/_ChangeReports](../E-R/_ChangeReports) folder, but avoids listing it as a new or changed schema in the currently
   active milestone.
5. Make the necessary changes to the schema proposal or Authoring schemas to generate the schemas as registered in 
   step 3. above.
6. Create a merge request for the schema repository with the updated schemas and documentation.
7. Generate the schema registration resources (OsduSchemaComposer Function _Create Bootstrap Resources_)
   1. Copy the **_changed_** schema registration resources into the schema service project's branch (typically the one
      associated with the merge request leading to the bootstrap error(s)). This time the status will be reset to 
      `"status": "PUBLISHED"`.
   2. Complete the schema service repository merge request. 
8. After step 6. has been merged with master, check out the schema repository's master branch locally 
   (**_but never push back to master!_**).
   1. Make sure you fetch the latest changes from master locally.
   2. Generate schemas and documentation (this will prepare the URLs in the markdowns for the Community DD Mirror).
9. On the Community DD Mirror repository, create a patch branch from the milestone tag, which has to be patched.
   1. Copy the changed registration resources from schema repo to the local patch branch of Community DD Mirror. This
      should overwrite the resources, which failed to register.
   2. Copy the changed E-R/_ChangeReports/ChangeReport-YYYY-MM-DD.md of the lasted, not yet published milestone, but do not add/commit this file.
   3. Carefully change the latest (to be patched) E-R/_ChangeReports/ChangeReport-YYYY-MM-DD.md with the patch
      information appearing in the next, working milestone. This can be more complicated if the patch occurred mixed
      with additions for the next milestone. This file needs to be hand-edited and copied back to the schema repository.
      As an example, please take a look at the latest commits
      in [patch M25.3 with tag v0.28.3.1](https://community.opengroup.org/osdu/data/data-definitions/-/tags/v0.28.3.1)
   4. Copy changed Authoring, Generated schemas and changed Examples (overwriting the files). 
   5. Copy changed E-R documentation, carefully checking that the links are correct for the Community DD Mirror, e.g.
      absolute paths to proposal workbooks and relative links to schema registration resources.
   6. Commit the changes and push the changes to the remote Community DD Mirror. 
   7. Create a new tag based on that last commit formed like the tag to be patched, suffixed by the incremental patch
      number. Example: let `v0.27.2` be the tag to be patched for the first time, then the new patched tag would
      be `v0.27.2.1` 
   8. Rollback all changes to the schema repository (master branch).
   9. Checkout another working branch to avoid altering master by mistake.
   10. Copy the community patched E-R/_ChangeReports/ChangeReport-YYYY-MM-DD.md from step 9.3 above back to the schema
       repository. This file is no longer updated by the script and should therefore reflect the community patch state.

---

[Back to TOC](#TOC)
