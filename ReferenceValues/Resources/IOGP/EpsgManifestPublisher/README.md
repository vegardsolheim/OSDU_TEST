<a name="TOC"></a>**Table of Contents**

[[_TOC_]]

# EpsgManifestPublisher

This non-commercial Python utility allows a convenient way to load (_Publish_) the `CoordinateReferenceSystem` CRS and
`CoordinateTransformation` CT reference-value manifest records -- as output by `EpsgManifestGenerator` -- to an OSDU instance.
The main purpose is that an Operator can in this way keep the CRS definitions in OSDU aligned with the contents of
an Company internal primary geodetic database.

The source code is located in this sub-folder, i.e., ./ReferenceValues/Resources/IOGP/EpsgManifestPublisher/. The code is independent of the environment of the reference-values repository and does not require GitPython. It does require the EpsgManifestGenerator.py and generated Manifests under ./ReferenceValues/Resources/IOGP/ .
Additionally, OsduSchemaComposer.py to generate the CRS_CT.json uisng the generated Manifests produced by the EpsgManifestGenerator.py


## Installation

Installing Python package requirements (assuming you start with the repository root):

```shell
cd ./Resources/IOGP/EpsgManifestPublisher
pip install -r requirements.txt
```

## Environment settings
See the [EpsgManifestGenerator README](../README.md).  It is best if the Manifests do not contain variables, i.e., that these were defined when the Generator was run initially.


### OSDU environment variables

The `EpsgManifestPublisher` has functionality for requesting an access token from the OSDU. To configure the application to interact with a OSDU instance, you need to set the following environment variables:

- `TOKEN_FETCH_URL`: The URL used to fetch the access token for OSDU services.
- `OSDU_CLIENT_ID`: The client ID for authentication with OSDU services.
- `OSDU_CLIENT_SECRET`: The client secret associated with your client ID, used for authentication.
- `OSDU_SCOPE`: The scope of access requested during authentication.

#### Setting Environment Variables

You can set these variables in your environment before running the application. The way to set environment variables may depend on your operating system. Here are some examples:

**Add the environment variables to a ".env" file:**
```sh
TOKEN_FETCH_URL=https://your-osdu-url
OSDU_CLIENT_ID=your-client-id
OSDU_CLIENT_SECRET=your-client-secret
OSDU_SCOPE=your-scope
```
This file should be placed in the same folder from which the `EpsgManifestPublisher` is running. Python will then be able to pick it up. 

**For Unix-based systems (Linux/macOS)**:

You can set the environment variables temporarily in your current terminal session by using the export command:

```sh
export TOKEN_FETCH_URL='https://your-osdu-url'
export OSDU_CLIENT_ID='your-client-id'
export OSDU_CLIENT_SECRET='your-client-secret'
export OSDU_SCOPE='your-scope'
```
**For Windows**:
```sh
set TOKEN_FETCH_URL=https://your-osdu-url
set OSDU_CLIENT_ID=your-client-id
set OSDU_CLIENT_SECRET=your-client-secret
set OSDU_SCOPE=your-scope
```

or manually defined them in your operating system. 



## Background on CRS mangement in OSDU instances

- CRS (meta) data are centrally managed in OSDU as reference data under LOCAL governance.
- Ingested data should use the standardized record id for CRSs and CTs as described in chapter 4 of the OSDU Guide (Frame of Reference).
- The CRS Catalog and CRS Conversion services as part of the OSDU platform fetch the actionable "Persistable Reference" used in the geodetic engine (enabling a more controlled and convenient way to ingest and work with data, relying on EPSG codes).
- OSDU releases are distributed with a set of approximately 2500 `CoordinateReferenceSystem:1.1.0` and `CoordinateTransformation:1.1.0` entities.
- These definitions were selected with R3.M13 from the ~10,000 entries in the EPSG Dataset by the OSDU Geomatics Integration workstream (i.e., by geodesists of Operator Companies based on countries in which there are activities and selecting the systems in use). An issue in particular is the creating of BoundCRS entities, i.e., combining CRS+CT in a single entity.  The EPSG Dataset does not contain any such combinations because it is to the user what combinations are preferred to be created (with exception of absurd random combinations).
- The manifests of OSDU are generated from this list by the (schema definition) reference-data group, by connecting to the EPSG.  In General Operators have their own implementation of a GeoRepository or other solution to define the CRSs used in company, including naming conventions and custom definitions.

The reason for this EpsgManifestPublisher utility is that some Operators want to have defined on their company OSDU instance only their own "approved" ("in use") CRSs (to eliminate the risk of data being associated with undesired definitions) and require an efficient solution to keep those definitions aligned when changes are made (e.g., additional approved entities). This includes a method to remove definitions and a way to avoid updating records that have not changed.

The overal workflow that an adminstrator can follow to keep the OSDU synchronized with an Operator Registry is shown in the diagram below.

![Flowdiagram](flowdiagram_Epsg2OSDU.png)
Fig. 1: Envisioned flow diagram in Operator Company.

On the top left is the [publicly available EPSG database](https://epsg.org).
If an Operator has an in-house GeoRepository then this can be synchronized with the contents from the EPSG, and the Operator can add custom definitions, including BoundCRS definitions to it.
The `EpsgManifestGenerator` can then connect to the Operator GeoRepository to output the CRS and CT json reference-data Manifests.
Each of these files can be used as input to the `EpsgManifestPublisher` individually, but the airflow publishing process will not publish any manifests that are dependent on records that are not yet published (e.g., a BoundCRS is dependent on a CT, which is dependent on a geog2D CRS, which is dependent on a unit, etc.).

To ensure referential integrity and combine the CRS and CT manifests in a single list, after creating the CRS and CT manifest files with the Generator the `OsduSchemaComposer.py -crs_manifest` should be run.  This outputs the combined file ..schema-master/ReferenceValues/Manifests/reference-data/LOCAL/CRS_CT.json.
That CRS_CT.json Manifest list file should be used as input to the EpsgManifestPublisher, which then will stores these are records in the specified OSDU instance.

The publisher has an option to delete existing CRS and CT records such that the system can be purged and then configured with exactly the intended records that adhere to Company standards (e.g., acl and naming conventions).

A sample end-to-end DOS batch file `Epsg2Osdu.bat` is provided in this folder as an example how a data administrator in an Operating Company can conveniently manage the geodetic definitions in OSDU, e.g., by running this job weekly or every time data is added to the Operator GeoRepository. The script can not yet be ran fully automatically due to manual token generation/authorization requirements. It demonstrates how first Manifests can be generated, which are then pushed into the desired OSDU instance.

## EpsgManifestPublisher design
The Publisher is not dependent on the (EPSG) GeoRepository. It works with kind 1.1.0 manifests as output by EpsgManifestGenerator.py (or any connector to a company primary database that can output OSDU compliant manifests). Such output can contain thousands of records in a list, with files hundreds of thousands of lines.

The program iterates over these records and compares them to data already in OSDU. It determines whether to:
1. Create: The record is not yet in OSDU and should be created.
2. Update: The record is already in OSDU, but it changed and should be updated (the RevisionData in OSDU is older).
3. None: The record is already in OSDU, but it is identical (the RevisionDate is). Do not store.


**EpsgManifestPublisher program flow**
1. Parse input arguments.
2. If the -check "_do not execute_" option is given then only report out, but do not call the OSDU services to make any changes to the OSDU database (no delete or store). This writes a file "records.csv" showing differences between data in OSDU vs. the input manifests.
3. If the requested action is to delete then
    - read the csv file and
    - perform a delete on the platform for given records.
4. Else
    - Fetch the CRS metadata from the specific OSDU instance.
    - Compare the RevisionDate in the manifest vs. OSDU and decide whether to "create", "update" or "do nothing".
    - Use the standard ingest workflow (airflow) to submit manifest to the storage service.
    - Write a log file "records.csv". (this does not seem so)

The script has a "force" option that ignores the RevisionDate.

The script does not delete CRS reference data from OSDU that is not in the manifests.
But the script does have an option to remove CRS records (marked by "delete" in records.csv). This is intended to be used only once to purge the system from OSDU "out-of-the-box" definitions, such that from then onwards the OSDU instance can be kept in sync with an Operator database. This option may also be useful in cases an administrator wants to remove a specific CRS from the system.



## Running EpsgManifestPublisher

It is assumed that the current working directory is `./ReferenceValues/Resources/IOGP/EpsgManifestPublisher` relative to the repository root.

The following command provides the help:

```shell
python EpsgManifestPublisher.py -h

usage: EpsgManifestPublisher.py [-h] [-url URL] [-token TOKEN] [-doRequestToken] [-operation {publish,force_publish,delete}] [-input_manifest_file input_file] [-publish_invalid] [-check] [-SRN_NAMESPACE partion_id] [-DATA_OWNERS_GROUP acl_group] [-DATA_VIEWERS_GROUP acl_group] [-LEGAL_TAG LegalTag] [-ISO_3166_ALPHA_2_CODE Alpha2Code] [-lfn LOG_FILENAME] [-lfl LOG_FILE_LEVEL] [-lsl LOG_SCREEN_LEVEL]

Publish CRS and/or CT manifests to an OSDU instance, or delete CRS or CT reference data from the instance.
This program must be run in the EpsgManifestPublisher folder.
For the publish option, it takes as input a JSON file with a list of CRS and/or CT manifests (as initially output by the EpsgManifestGenerator, and then combined in a single file with referential integrity by OsduSchemaComposer).
The Publisher compares the Revision Date in the given Manifest against that in the OSDU instance for the record.
If the date is newer or the record does not yet exist in OSDU then it will be published using the standard airflow workflow.
If the Revision Date is the same or older it will not create a new version of the record (unless force_publish is specified).
For the delete option, a file ./Records/records.csv is required as input with a list of record ids to be removed from the OSDU instance.
This records.csv file can be generated with the -check option.
This program requires some OSDU parameters such as acl control.
These are defaulted but can be overwritten by environment variables and command line arguments.

optional arguments:
  -h, --help            show this help message and exit
  -url URL              base url for the OSDU instance, for example https://prod.osdu.operator.com
  -token TOKEN          authentication token for the OSDU service using a client ID and client secret.
  -doRequestToken       If enabled, EpsgManifestPublisher will request an access token for the the OSDU service using the OSDU-authentication class. 
                        Requires "TOKEN_FETCH_URL", "OSDU_CLIENT_ID", "OSDU_CLIENT_SECRET" and "OSDU_SCOPE" to be set as environment variables.
  -operation {publish,force_publish,delete}
                        if 'publish' then read file from Manifests/reference-data/LOCAL/CRS_CT.json and use airflow to publish new or updated Manifests of given kind. if
                        'force_publish', then no check will be done whether Manifest is updated. if 'delete', the record id is read from file './Records/records.csv' for rows
                        marked with 'delete'. Use the -check method to create the records file in an initial run.
  -input_manifest_file input_file
                        JSON file with a list of CRS and/or CT manifests to be published. This file should have referential integrity, as created by the OsduSchemaComposer,
                        but direct output of EpsgManifestGenerator can be input as well. However, if the input file has dependencies that are out of order, e.g., a BoundCRS
                        referencing a CT record, while that record occurs later in the list and does not exist (yet) in the OSDU instance, then such record will not be
                        published. By default the file path is set to the CRS_CT.json default output location from EpsgManifestGenerator, relative to the Publisher folder this
                        script is normally run in. (default: ../Manifests/reference-data/CRS_CT.json).
  -publish_invalid      for operation 'publish' or 'force_publish'. By default invalid (deprecated) entities in the input Manifests will not be published to OSDU, unless this
                        option is specified. Invalid (deprecated) records in OSDU are indicated by data.InactiveIndicator=True.
  -check                if specified then no commands are executed that change data in OSDU. This argument shows what data would be deleted or published by writing the record
                        ids to file './Records/records.csv'. To delete records from the osdu instance, first run EpsgManifestPublisher with arguments `-operation delete
                        -check`. Then inspect the records file and ensure that all records to be deleted are marked with 'delete' in the csv file. Then run
                        EpsgManifestPublisher omitting the -check option to actually delete the identified records from the OSDU instance.
  -SRN_NAMESPACE partion_id
                        mandatory for operation publish. Defaults to 'osdu' unless environment variable SRN_NAMESPACE is defined ('NAMESPACE' in the input Manifests).
                        (default: osdu).
  -DATA_OWNERS_GROUP acl_group
                        mandatory for operation publish. Defaults to 'data.rdm.owners@osdu.operator.com' unless environment variable DATA_OWNERS_GROUP is defined. (default:
                        data.rdm.owners@osdu.operator.com).
  -DATA_VIEWERS_GROUP acl_group
                        mandatory for operation publish. Defaults to 'data.default.viewers@osdu.operator.com' unless environment variable DATA_VIEWERS_GROUP is defined.
                        (default: data.default.viewers@osdu.operator.com).
  -LEGAL_TAG LegalTag   mandatory for operation publish. Defaults to 'osdu-ReferenceData' unless environment variable LEGAL_TAG is defined. (default: osdu-ReferenceData).
  -ISO_3166_ALPHA_2_CODE Alpha2Code
                        mandatory for operation publish. Defaults to 'US' unless environment variable ISO_3166_ALPHA_2_CODE is defined. (default: US).
  -chunkSize SIZE       Divides the payload into chunks to prevent a "Payload Too Large" error.
                        For example, when loading 1200 objects, a chunk size of 100 would result in the Publisher ingesting
                        the data in 12 chunks. Defaults to 100.
  -lfn LOG_FILENAME     Set the path/file name of a logging file. If defined, a log file will be created.
  -lfl LOG_FILE_LEVEL   Set the logging level of the logfile. Choices are ['DEBUG', 'INFO', 'WARNING', 'ERROR', 'CRITICAL']. Default is "DEBUG."
  -lsl LOG_SCREEN_LEVEL Set the logging level of the screen. Choices are['DEBUG', 'INFO', 'WARNING', 'ERROR', 'CRITICAL']. Default is "INFO."  
```

### Examples

1. To check OSDU CRS records vs the manifests in input file `../../../Manifests/reference-data/LOCAL/CRS_CT.json`:

> python EpsgManifestPublisher.py -url https://dev.osdu.aws.com -token eyJhbGciOiJSUzI1NiIsImtpZCI6IlNJ -operation publish -check

This will create a file Records/records.csv showing the differences.
The URL should point to an OSDU instance, and the access token may be generated via postman.

2. To execute the publishing remove the `-check` option:

> python EpsgManifestPublisher.py -url %OSDU_URL% -token %TOKEN% -operation publish

Note: use -force_publish to publish all manifests in the input file, ignoring the RevisionDate comparison.

3. To delete all (purge) CRS records from OSDU, first run

> python EpsgManifestPublisher.py -url %OSDU_URL% -token %TOKEN% -operation delete -check

which will create file Records/records.csv, followed by repeating the command omitting `-check`.

Alternative, inspect the records.csv file as output from the first example with `-operation publish`, and change the action to `delete` for those records that should be deleted.

In case of receiving an error message stating "Payload Too Large," set a chunk size using the `-chunkSize` argument. This will divide the payload into smaller parts and ingest it chunk by chunk.

[Back to TOC](#TOC)

### Records\records.csv (output when -check option is specified; input for -operation delete)

| Record_id       | Action    | Name_In_Input_Manifest   | Name_In_OSDU  | RevisionDate_In_Input_Manifest | RevisionDate_In_OSDU | kind |
|-----------------|-----------|--------------------------|---------------|--------------------------------|----------------------|------|
| `record_id_1`   | `Create`  | `crs_name_1`       | `crs_name_OSDU`     |   `2016-12-15`     |   `2016-12-15`   | `osdu:wks:reference-data--CoordinateReferenceSystem:1.1.0`  |
| `record_id_2`   | `Update`  | `crs_name_2`       |      |      |     |    |
| `record_id_3`   | `None`    | `crs_name_3`       |      |      |     |    |
| `record_id_4`   | `delete`  | `crs_name_4`       |      |      |     |    |
| `record_id_5`   | `Create`  | `crs_name_5`       |      |      |     |    |

Example row:


| `osdu:reference-data--CoordinateReferenceSystem:Geographic2D:EPSG::4143`  |  `Update`  |  `Abidjan 1987`  |  `Abidjan 1987`  |  `2016-12-15`  | `2021-02-07`  |  `osdu:wks:reference-data--CoordinateReferenceSystem:1.1.0`   |



[Back to TOC](#TOC)

### Delete Operation

To delete records, first query which records are present on the OSDU instance using the -check option.  This executes a search query, returning all the existing record ids (regardless of schema version). It writes a file that can be inspected in Excel and then executed to perform the actual delete operation. Technical note: The delete records API to delete the records is only available to data owners and admins to purge records. Therefore, the Postman Core Services > Storage > POST Record is used, with the suffix ':delete'.

Example:
1. `python EpsgManifestPublisher.py -url url -token {token} -operation delete -check`
2. `Excel Records\records.csv` (inspect the file records.csv and edit it as desired by replacing the action `delete` with `None`)
3. `python EpsgManifestPublisher.py -url url -token {token} -operation delete`

Note that the check option retrieves all records from OSDU, of any schema version. This is convenient if spurious records were loaded into OSDU (or were distributed/deployed as such).

The intention of the delete option is to enable Operators to purge (wipe out) any existing definitions from the OSDU distribution and replace them with the content of the Operator GeoRepository.


Known issues:
- Records with a blank in the record id cannot be removed (somehow a record id 'WGS84%2084' was created by someone).
- Referential integrity is not checked. It is possible to delete records that are referenced by other records (user beware).

[Back to TOC](#TOC)

### Publishing the records

To publish the records in to the osdu platform we are using the air flow DAG endpoint. Air flow endpoint has its own advantage. Once the manifest is submitted it will go through a series of validation and get published.

Endpoint for ingestion- {{osdu_environment_host}}/api/workflow/v1/workflow/Osdu_ingest/workflowRun

We can check series of jobs executing in  the airflow user interface. If the publishing is failed, then we can check exactly at which step it got failed and the reason for it.

Example:
1. `python EpsgManifestPublisher.py -url url -token {token} -operation publish -check`
2. `Excel Records\records.csv` (inspect the file records.csv.  WARNING: this file is not read and therefore there is no point in editing it.  It only shows what will be executed. To exclude a record from being published remove it from the `input_manifest_file`.
3. `python EpsgManifestPublisher.py -url url -token {token} -operation publish`

### DAG Airflow

To use the airflow interface, we need to get the access first. Then we can login and monitor the jobs for the run id we published.

![Screenshot](DAG_Airflow_Home.png)

Steps to check the logs on the Airflow side:

Note down the runid after triggering the Trigger Workflow and check for the same on airflow side under DAG name : Osdu_ingest and check for the logs associated with the Workflow.

![Screenshot](DAG_Airflow_Search.png)

### DYNATRACE

In order to trace the status of published records for aws cloud.provider, the user needs to be onboarded to Dynatrace first. Then, the user can login to Dynatrace to monitor the logs.

![Screenshot](Dashboard.PNG)

Steps to check the logs on the Dynatrace side:

Note down the runId returned to the response and edit the query accordingly to monitor the logs.

The query is of the following format :

fetch logs //, scanLimitGBytes: 500, samplingRatio: 1000
| filter matchesValue(aws.account.id, "") and matchesValue(aws.region, "") and matchesValue(aws.log_stream, "dag_id=Osdu_ingest/run_id={run_id}/task_id=provide_manifest_integrity_task/attempt=1.log")
| sort timestamp desc

![Screenshot](Query.PNG)

[Back to TOC](#TOC)
